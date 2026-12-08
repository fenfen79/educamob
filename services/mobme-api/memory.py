from supabase.client import AsyncClient
import uuid
import re
from tenacity import retry, stop_after_attempt, wait_exponential

# Configuração global de Retry para chamadas de banco de dados
# Tenta 5 vezes, esperando 1s, 2s, 4s, 8s em caso de sobrecarga (Server disconnected / PoolTimeout)
db_retry = retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=1, min=1, max=10),
    reraise=True
)


async def get_or_create_user(supabase: AsyncClient, user_id: str, name: str = "Aluno Teste"):
    response = await supabase.table("users").select("*").eq("id", user_id).execute()
    
    # Se achou o usuário e o nome NÃO for "Aluno Teste", já podemos retornar rápido
    if response.data and response.data[0].get("name") and response.data[0].get("name") != "Aluno Teste":
        user_row = response.data[0]
        # Se grade_level ainda não foi populado, sincroniza com o auth.users uma vez
        if not user_row.get("grade_level"):
            try:
                auth_resp = await supabase.auth.admin.get_user_by_id(user_id)
                if auth_resp and auth_resp.user:
                    meta = auth_resp.user.user_metadata or {}
                    serie = meta.get("serie")
                    if serie:
                        await supabase.table("users").update({"grade_level": serie}).eq("id", user_id).execute()
                        user_row["grade_level"] = serie
            except Exception:
                pass
        return user_row
        
    real_name = name
    grade_level = None
    # Vamos tentar buscar o nome real no auth.users
    try:
        auth_resp = await supabase.auth.admin.get_user_by_id(user_id)
        if auth_resp and auth_resp.user:
            meta = auth_resp.user.user_metadata or {}
            real_name = meta.get("full_name") or meta.get("name") or real_name
            grade_level = meta.get("serie") or grade_level
            # Se ainda for "Aluno Teste", tenta extrair do email
            if real_name == "Aluno Teste" and auth_resp.user.email:
                real_name = auth_resp.user.email.split("@")[0].capitalize()
    except Exception as e:
        print(f"Erro ao buscar nome real do user_id {user_id}: {e}")
        
    if real_name == "Aluno Teste":
        real_name = "Estudante"

    if not response.data:
        # Create user
        payload = {
            "id": user_id,
            "name": real_name,
            "grade_level": grade_level,
            "long_term_memory": "Nenhuma preferência registrada ainda."
        }
        await supabase.table("users").insert(payload).execute()
        return payload
    
    user_data = response.data[0]
    # Atualiza retroativamente quem estava como "Aluno Teste" ou sem série
    updates = {}
    if user_data.get("name") == "Aluno Teste":
        updates["name"] = real_name
        user_data["name"] = real_name
    if not user_data.get("grade_level") and grade_level:
        updates["grade_level"] = grade_level
        user_data["grade_level"] = grade_level
    if updates:
        await supabase.table("users").update(updates).eq("id", user_id).execute()
    return user_data


_STATE_COLUMN_AVAILABLE = None


async def get_or_create_session(supabase: AsyncClient, user_id: str, session_id: str | None = None):
    sess_id, _ = await get_or_create_session_with_state(supabase, user_id, session_id)
    return sess_id


async def get_or_create_session_with_state(supabase: AsyncClient, user_id: str, session_id: str | None = None):
    """
    Recupera ou cria a sessão em `chat_sessions` retornando `(session_id, persisted_state)`.
    Aproveita o mesmo `SELECT *` existente — custo ZERO de query extra ao banco (Pilar 4).
    """
    if session_id:
        response = await supabase.table("chat_sessions").select("*").eq("id", session_id).execute()
        if response.data:
            row = response.data[0]
            persisted_state = row.get("state") if isinstance(row.get("state"), dict) else None
            return row["id"], persisted_state
    
    # Create new session
    new_session_id = str(uuid.uuid4())
    await supabase.table("chat_sessions").insert({
        "id": new_session_id,
        "user_id": user_id,
        "title": "Nova Conversa"
    }).execute()
    return new_session_id, None


async def save_session_state_db(supabase: AsyncClient, session_id: str, state: dict):
    """
    Persiste o estado estruturado da sessão em `chat_sessions.state` (JSONB) de forma
    assíncrona em background. Degrada graciosamente caso a migração SQL ainda não tenha sido aplicada.
    """
    global _STATE_COLUMN_AVAILABLE
    if not supabase or not session_id or _STATE_COLUMN_AVAILABLE is False:
        return
    try:
        # Compacta `praticar_round` para metadados + ponteiro exato (~500 bytes/sessão)
        compact = {
            k: v for k, v in state.items()
            if k not in {"praticar_round", "just_selected_track", "resuming_track", "from_image_interruption"}
        }
        pr = state.get("praticar_round")
        if isinstance(pr, dict):
            compact["praticar_round_meta"] = {
                "topic": pr.get("topic"),
                "chapter_id": pr.get("chapter_id"),
                "source": pr.get("source"),
                "file_path": pr.get("file_path"),
                "current_index": pr.get("current_index", 0),
            }
        await supabase.table("chat_sessions").update({"state": compact}).eq("id", session_id).execute()
        _STATE_COLUMN_AVAILABLE = True
    except Exception as e:
        err_s = str(e).lower()
        if "column" in err_s and "state" in err_s and ("does not exist" in err_s or "pgrst204" in err_s):
            _STATE_COLUMN_AVAILABLE = False
        else:
            print(f"Aviso ao persistir state em chat_sessions ({session_id[:8]}): {e}")


import collections

# Cache em memória para evitar Race Condition entre leitura e escrita assíncrona
TRANSIENT_SESSION_CACHE = collections.defaultdict(list)

def add_to_transient_cache(session_id: str, role: str, content: str, image_base64: str | None = None):
    raw_content = content
    if image_base64:
        content = f"<img_b64>{image_base64}</img_b64>{content}"
        
    optimistic_msg = {
        "session_id": session_id,
        "role": role,
        "content": content
    }
    TRANSIENT_SESSION_CACHE[session_id].append(optimistic_msg)
    return optimistic_msg

async def save_message(supabase: AsyncClient, session_id: str, role: str, content: str, image_base64: str | None = None, optimistic_msg: dict = None):
    if image_base64:
        content = f"<img_b64>{image_base64}</img_b64>{content}"
        
    try:
        await supabase.table("messages").insert({
            "session_id": session_id,
            "role": role,
            "content": content
        }).execute()
    finally:
        # Remove a mensagem específica do cache assim que persistir (ou falhar de vez)
        if optimistic_msg and optimistic_msg in TRANSIENT_SESSION_CACHE[session_id]:
            TRANSIENT_SESSION_CACHE[session_id].remove(optimistic_msg)
        if not TRANSIENT_SESSION_CACHE[session_id]:
            del TRANSIENT_SESSION_CACHE[session_id]

async def get_session_history(supabase: AsyncClient, session_id: str):
    response = await supabase.table("messages").select("*").eq("session_id", session_id).order("created_at").execute()
    db_messages = response.data
    
    # Merge das mensagens do DB com o cache transiente (mensagens em voo)
    in_flight_messages = TRANSIENT_SESSION_CACHE.get(session_id, [])
    
    # Evita duplicação caso a mensagem do DB e do cache cruzem
    merged = list(db_messages)
    db_contents = {m["content"] for m in db_messages}
    for m in in_flight_messages:
        if m["content"] not in db_contents:
            merged.append(m)
            
    for msg in merged:
        if "<img_b64>" in msg["content"]:
            img_match = re.search(r"<img_b64>(.*?)</img_b64>", msg["content"])
            if img_match:
                msg["image_base64"] = img_match.group(1)
                msg["content"] = msg["content"].replace(img_match.group(0), "")
    return merged


async def get_user_sessions(supabase: AsyncClient, user_id: str, limit: int = 20):
    response = await supabase.table("chat_sessions").select("*").eq("user_id", user_id).order("created_at", desc=True).limit(limit).execute()
    return response.data


async def update_session_title(supabase: AsyncClient, session_id: str, new_title: str):
    await supabase.table("chat_sessions").update({"title": new_title}).eq("id", session_id).execute()

import os
import re
from collections import OrderedDict
from typing import Optional, List, Dict, Any, Tuple


def extract_gabarito_letter(text: str) -> str:
    """
    Extrator universal de gabarito (A-E) imune ao bug 'Alternativa' -> 'A'.
    Suporta:
      - **Gabarito:** B
      - **Gabarito:** Alternativa (E). ...
      - **Gabarito:** Alternativa C
      - **Gabarito:** Letra d
      - **Gabarito:** (B)
      - **Gabarito:** **C**
      - Gabarito: E
    """
    if not text:
        return ""
    m = re.search(
        r"(?:\*\*)?Gabarito:?(?:\*\*)?:?\s*(?:(?:Alternativa|Letra|Op[cç][aã]o)\s*)?[\(\[\*]*([A-Ea-e])[\)\]\*]*(?=\b|[\s\.\)\],;:\-]|$)",
        text,
        re.IGNORECASE,
    )
    return m.group(1).upper() if m else ""


def extract_round_items(full_ex_text: str) -> List[Dict[str, Any]]:
    """
    Fatia deterministicamente uma lista oficial -exercicios.md da Educamob em exatamente 15 itens:
    5 Fáceis (de basico), 5 Médios (de intermediario), 5 Difíceis (de dificil).
    Suporta gabarito inline (**Gabarito:** X / Alternativa (X) / Letra X) e seções separadas
    (## Gabaritos e Resoluções), sem jamais confundir a letra 'A' de 'Alternativa'.
    """
    if not full_ex_text:
        return []

    # 1. Extrai gabaritos EXCLUSIVAMENTE das seções dedicadas '## Gabarito...' (evita colisão com enunciados)
    gabaritos_map: Dict[int, Dict[str, str]] = {}
    gab_sections = re.split(r"(?=^##\s+)", full_ex_text, flags=re.MULTILINE)
    for sec in gab_sections:
        if not re.match(r"^##\s+.*Gabarito", sec, re.IGNORECASE):
            continue
        gab_matches = re.finditer(
            r"(?:###\s*Quest[aã]o\s*(\d+)|\*\*Quest[aã]o\s*(\d+)\*\*|^\s*(\d+)[\.\)]\s*[\-\—]?)"
            r"(.*?)(?=(?:###\s*Quest[aã]o\s*\d+|\*\*Quest[aã]o\s*\d+\*\*|\n##\s|\Z))",
            sec,
            re.DOTALL | re.IGNORECASE | re.MULTILINE,
        )
        for gm in gab_matches:
            q_num_str = gm.group(1) or gm.group(2) or gm.group(3)
            if not q_num_str:
                continue
            q_idx = int(q_num_str)
            block = gm.group(4) or ""
            gab_letter = extract_gabarito_letter(block)
            if not gab_letter:
                # Fallback para listas compactas do tipo "**Questão 1** — B: Resolução..."
                m_compact = re.match(r"\s*[\-\—:]?\s*(?:(?:Alternativa|Letra)\s*)?[\(\[\*]*([A-Ea-e])[\)\]\*]*(?=\b|[\s\.\)\],;:\-])", block, re.IGNORECASE)
                if m_compact:
                    gab_letter = m_compact.group(1).upper()
            res_match = re.search(r"\*\*Resolu[cç][aã]o(?:\s+Detalhada)?:\*\*\s*(.*)", block, re.DOTALL | re.IGNORECASE)
            if res_match:
                res_clean = res_match.group(1).strip()
            else:
                res_clean = re.sub(r"^.*?(?:\*\*)?Gabarito:?(?:\*\*)?:?[^\n]*\n?", "", block, count=1, flags=re.IGNORECASE).strip()
            if gab_letter:
                gabaritos_map[q_idx] = {"gabarito": gab_letter, "resolucao": res_clean}

    # 2. Extrai os blocos de questão com tag de telemetria
    q_pattern = re.compile(
        r"<!--\s*id:\s*(q\d+)\s*\|\s*tipo:\s*([^\|]+)\s*\|\s*habilidade:\s*([^\|]+)\s*\|\s*dificuldade:\s*([^\|]+)\s*\|\s*objeto:\s*([^>]+)-->\s*(.*?)(?=(?:<!--\s*id:\s*q|\n##\s|\Z))",
        re.DOTALL,
    )

    by_diff: Dict[str, List[Dict[str, Any]]] = {"basico": [], "intermediario": [], "dificil": []}

    for match in q_pattern.finditer(full_ex_text):
        qid = match.group(1).strip()
        qhab = match.group(3).strip()
        qdiff = match.group(4).strip().lower()
        qobj = match.group(5).strip()
        raw_body = match.group(6).strip()

        q_num_match = re.search(r"\d+", qid)
        q_num = int(q_num_match.group(0)) if q_num_match else 0

        # Checa gabarito inline (suporta blockquote '> **Gabarito:** Alternativa (E)...' e '**Gabarito:** B')
        inline_gab_marker = re.search(r"(?:^|\n)\s*>?\s*(?:\*\*)?Gabarito:?(?:\*\*)?:?", raw_body, re.IGNORECASE)
        gabarito = ""
        resolucao = ""

        if inline_gab_marker:
            gab_tail = raw_body[inline_gab_marker.start():]
            gabarito = extract_gabarito_letter(gab_tail)
            inline_res_match = re.search(r"\*\*Resolu[cç][aã]o(?:\s+Detalhada)?:\*\*\s*(.*)", gab_tail, re.DOTALL | re.IGNORECASE)
            if inline_res_match:
                resolucao = inline_res_match.group(1).strip()
            else:
                # Ex: "> **Gabarito:** Alternativa (E). Regra do Octeto: ..."
                after_letter = re.sub(
                    r"^.*?(?:\*\*)?Gabarito:?(?:\*\*)?:?\s*(?:(?:Alternativa|Letra|Op[cç][aã]o)\s*)?[\(\[\*]*[A-Ea-e][\)\]\*]*[\.\-:\s]*",
                    "",
                    gab_tail.strip(),
                    count=1,
                    flags=re.IGNORECASE | re.DOTALL,
                ).strip()
                resolucao = after_letter
            body_question = raw_body[:inline_gab_marker.start()].strip()
        elif q_num in gabaritos_map:
            gabarito = gabaritos_map[q_num]["gabarito"]
            resolucao = gabaritos_map[q_num]["resolucao"]
            body_question = raw_body.strip()
        else:
            body_question = raw_body.strip()

        # Remove cabeçalho redundante "### Questão N"
        body_question = re.sub(r"^(?:###\s*Quest[aã]o\s*\d+|\*\*Quest[aã]o\s*\d+\*\*)\s*", "", body_question, flags=re.IGNORECASE).strip()

        # Normaliza alternativas "- (A) ..." para "a) ..." e garante quebra dupla entre alternativas
        body_question = re.sub(r"(?:^|\n)\s*-\s*\(([a-eA-E])\)\s*", lambda m: f"\n\n{m.group(1).lower()}) ", body_question)
        body_formatted = re.sub(r"(?:\r?\n)*([a-eA-E]\))", r"\n\n\1", body_question)
        body_formatted = re.sub(r"^\n\n", "", body_formatted).strip()

        item_data = {
            "id": qid,
            "q_num": q_num,
            "habilidade": qhab,
            "dificuldade": qdiff,
            "objeto": qobj,
            "gabarito": gabarito,
            "resolucao": resolucao,
            "body": body_formatted,
        }

        if qdiff in by_diff:
            by_diff[qdiff].append(item_data)

    round_items: List[Dict[str, Any]] = []
    for i, item in enumerate(by_diff["basico"][:5]):
        it = dict(item)
        it["round_q"] = i + 1
        it["level_label"] = "Fácil"
        round_items.append(it)
    for i, item in enumerate(by_diff["intermediario"][:5]):
        it = dict(item)
        it["round_q"] = i + 6
        it["level_label"] = "Médio"
        round_items.append(it)
    for i, item in enumerate(by_diff["dificil"][:5]):
        it = dict(item)
        it["round_q"] = i + 11
        it["level_label"] = "Difícil"
        round_items.append(it)

    return round_items


class ContentRepository:
    """
    Repositório Cloud-Native desacoplado de conteúdo pedagógico (Pilar 3).
    Ordem de resolução:
      1. Cache LRU em RAM (< 0.1ms, suporta milhares de alunos simultâneos)
      2. Supabase `public.curriculum_chapters` (fonte única stateless, atualizável em 1s sem rebuild Docker)
      3. Fallback local seguro no filesystem do container (`/app/content` ou workspace local)
    """

    def __init__(self, max_cache_entries: int = 256):
        self.max_cache_entries = max_cache_entries
        self._ebook_cache: OrderedDict[str, Tuple[str, str]] = OrderedDict()
        self._exercises_cache: OrderedDict[str, Tuple[List[Dict[str, Any]], str]] = OrderedDict()
        self._supabase_table_available: Optional[bool] = None

    def clear_cache(self):
        self._ebook_cache.clear()
        self._exercises_cache.clear()
        self._supabase_table_available = None

    def _put_lru(self, cache: OrderedDict, key: str, value: Any):
        cache[key] = value
        cache.move_to_end(key)
        while len(cache) > self.max_cache_entries:
            cache.popitem(last=False)

    def _resolve_local_path(self, rel_or_abs_path: Optional[str]) -> Optional[str]:
        if not rel_or_abs_path:
            return None
        p = rel_or_abs_path.replace("\\", "/")
        if os.path.exists(p):
            return p
        clean_rel = p.replace("../../", "").lstrip("/")
        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        roots = ["/app", project_root, os.getcwd()]
        for r in roots:
            cand = os.path.join(r, clean_rel)
            if os.path.exists(cand):
                return cand
            if "content/" in clean_rel:
                tail = clean_rel.split("content/", 1)[1]
                cand2 = os.path.join(r, "content", tail)
                if os.path.exists(cand2):
                    return cand2
        return None

    async def get_ebook(
        self,
        chapter_id: Optional[str],
        ebook_path: Optional[str] = None,
        supabase_client=None,
    ) -> Tuple[Optional[str], Optional[str]]:
        """Retorna (ebook_markdown, source_label) deterministicamente pelo chapter_id."""
        cache_key = chapter_id or ebook_path or ""
        if not cache_key:
            return None, None

        if cache_key in self._ebook_cache:
            self._ebook_cache.move_to_end(cache_key)
            return self._ebook_cache[cache_key]

        # 1. Fonte Cloud-Native: Supabase `public.curriculum_chapters`
        if chapter_id and supabase_client and self._supabase_table_available is not False:
            try:
                resp = await supabase_client.table("curriculum_chapters").select("ebook_markdown, ebook_path").eq("chapter_id", chapter_id).limit(1).execute()
                self._supabase_table_available = True
                if resp.data and resp.data[0].get("ebook_markdown"):
                    md = resp.data[0]["ebook_markdown"]
                    src = resp.data[0].get("ebook_path") or f"supabase:{chapter_id}"
                    self._put_lru(self._ebook_cache, cache_key, (md, src))
                    return md, src
            except Exception as e:
                if "PGRST205" in str(e) or "does not exist" in str(e).lower():
                    self._supabase_table_available = False

        # 2. Fallback determinístico no filesystem do container (/app/content)
        local_p = self._resolve_local_path(ebook_path)
        if local_p and os.path.isfile(local_p):
            try:
                with open(local_p, "r", encoding="utf-8") as f:
                    md = f.read()
                src = ebook_path or local_p
                self._put_lru(self._ebook_cache, cache_key, (md, src))
                return md, src
            except Exception:
                pass

        return None, None

    async def get_exercises(
        self,
        chapter_id: Optional[str],
        exercise_path: Optional[str] = None,
        supabase_client=None,
    ) -> Tuple[List[Dict[str, Any]], Optional[str]]:
        """Retorna (round_items_15, source_label) deterministicamente pelo chapter_id."""
        cache_key = chapter_id or exercise_path or ""
        if not cache_key:
            return [], None

        if cache_key in self._exercises_cache:
            self._exercises_cache.move_to_end(cache_key)
            return self._exercises_cache[cache_key]

        # 1. Fonte Cloud-Native: Supabase `public.curriculum_chapters`
        if chapter_id and supabase_client and self._supabase_table_available is not False:
            try:
                resp = await supabase_client.table("curriculum_chapters").select("exercises_json, exercise_path").eq("chapter_id", chapter_id).limit(1).execute()
                self._supabase_table_available = True
                if resp.data and resp.data[0].get("exercises_json"):
                    items = resp.data[0]["exercises_json"]
                    src = resp.data[0].get("exercise_path") or f"supabase:{chapter_id}"
                    self._put_lru(self._exercises_cache, cache_key, (items, src))
                    return items, src
            except Exception as e:
                if "PGRST205" in str(e) or "does not exist" in str(e).lower():
                    self._supabase_table_available = False

        # 2. Fallback determinístico no filesystem do container (/app/content)
        local_p = self._resolve_local_path(exercise_path)
        if local_p and os.path.isfile(local_p):
            try:
                with open(local_p, "r", encoding="utf-8") as f:
                    items = extract_round_items(f.read())
                if items:
                    src = exercise_path or local_p
                    self._put_lru(self._exercises_cache, cache_key, (items, src))
                    return items, src
            except Exception:
                pass

        return [], None


content_repo = ContentRepository(max_cache_entries=256)

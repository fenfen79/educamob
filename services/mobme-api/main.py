import unicodedata
from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai
from contextlib import asynccontextmanager
import base64
import os
import time
import asyncio
import json
import uuid
from fastapi.responses import StreamingResponse, Response
from openai import AsyncOpenAI

from supabase.client import AsyncClient, create_async_client
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores.supabase import SupabaseVectorStore
from collections import OrderedDict
from memory import (
    get_or_create_user,
    get_or_create_session,
    get_or_create_session_with_state,
    save_session_state_db,
    save_message,
    get_session_history,
    get_user_sessions,
    update_session_title,
    add_to_transient_cache,
)
from whatsapp import process_whatsapp_message
from curriculum_matcher import (
    curriculum_matcher,
    extract_discipline_and_clean_query,
    normalize_discipline_name,
    is_meta_query,
)
from content_repo import content_repo, extract_round_items, extract_gabarito_letter

import os
from dotenv import load_dotenv

# Sempre carrega o .env base para garantir as credenciais da API
load_dotenv()

# Se existir o .env.lab, carrega sobrescritas específicas de laboratório
if os.path.exists(".env.lab"):
    load_dotenv(".env.lab", override=True)
elif os.path.exists("services/mobme-api/.env.lab"):
    load_dotenv("services/mobme-api/.env.lab", override=True)

# Detecção Automática e Segura de Ambiente (Safe-by-Default):
IS_PRODUCTION_SERVER = (
    os.getenv("IS_PRODUCTION_SERVER", "").lower() == "true"
    or os.getenv("ENVIRONMENT", "").lower() == "production"
)
IS_LAB_ENV = not IS_PRODUCTION_SERVER or os.getenv("ENVIRONMENT") == "lab" or os.path.exists(".env.lab") or os.path.exists("services/mobme-api/.env.lab")

if IS_LAB_ENV:
    print("=================================================================")
    print("🧪 [STATUS: AMBIENTE DE TESTES / LAB ATIVO - SAFE-BY-DEFAULT]")
    print("   Protegido contra vazamento em producao.")
    print("=================================================================")
else:
    print("🟢 [STATUS: SERVIDOR DE PRODUÇÃO ATIVO NA NUVEM]")


SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))

supabase_client: AsyncClient = None
vector_store = None
deepinfra_client: AsyncOpenAI = None
embeddings = None

from supabase.client import Client, create_client

supabase_sync_client: Client = None

AVAILABLE_SUBJECTS_CONTEXT = ""
AVAILABLE_SUBJECTS_LIST = ["Ciências", "Matemática", "Física", "Química", "História", "Geografia", "Cálculo 1", "Língua Portuguesa"]

SUBJECT_DISPLAY_MAP = {
    "ciencias": "Ciências",
    "matematica": "Matemática",
    "fisica": "Física",
    "quimica": "Química",
    "calculo-1": "Cálculo 1",
    "calculo": "Cálculo 1",
    "biologia": "Biologia",
    "historia": "História",
    "geografia": "Geografia",
    "portugues": "Língua Portuguesa",
    "lingua-portuguesa": "Língua Portuguesa",
    "literatura": "Literatura",
    "ingles": "Inglês",
    "filosofia": "Filosofia",
    "sociologia": "Sociologia",
    "artes": "Artes",
    "redacao": "Redação",
}

async def load_available_subjects():
    global AVAILABLE_SUBJECTS_CONTEXT, AVAILABLE_SUBJECTS_LIST, SUPPORTED_DISCIPLINES, ALL_DISCIPLINES
    try:
        response = await supabase_client.table("available_subjects").select("subject_name").execute()
        raw_names = [item["subject_name"].strip().lower() for item in response.data if item.get("subject_name")]
        if raw_names:
            display_subjects = []
            dynamic_supported = set()
            for rname in raw_names:
                disp = SUBJECT_DISPLAY_MAP.get(rname, rname.replace("-", " ").title())
                if disp not in display_subjects:
                    display_subjects.append(disp)
                # Adiciona variantes com e sem acento / hífen em SUPPORTED_DISCIPLINES
                dynamic_supported.add(rname)
                dynamic_supported.add(rname.replace("-", " "))
                dynamic_supported.add(disp.lower())
                norm_disp = "".join(c for c in unicodedata.normalize("NFD", disp.lower()) if unicodedata.category(c) != "Mn")
                dynamic_supported.add(norm_disp)
                if "calculo" in norm_disp:
                    dynamic_supported.update({"calculo", "cálculo", "calculo 1", "cálculo 1"})
                if "portuguesa" in norm_disp or "portugues" in norm_disp:
                    dynamic_supported.update({"portugues", "português", "literatura", "redacao", "redação", "gramatica", "gramática", "lingua portuguesa", "língua portuguesa", "lingua-portuguesa"})
            AVAILABLE_SUBJECTS_LIST = display_subjects
            SUPPORTED_DISCIPLINES = dynamic_supported
            NON_SUPPORTED_DISCIPLINES.difference_update(SUPPORTED_DISCIPLINES)
            ALL_DISCIPLINES = SUPPORTED_DISCIPLINES | NON_SUPPORTED_DISCIPLINES
            subjects_str = ", ".join(AVAILABLE_SUBJECTS_LIST)
            AVAILABLE_SUBJECTS_CONTEXT = f"\n\n--- MATÉRIAS DISPONÍVEIS NO MATERIAL DE CONSULTA ---\nAtualmente, a sua base de dados possui conteúdo focado estritamente nestas matérias: {subjects_str}. Você SÓ TEM PERMISSÃO para ensinar conteúdos dessas matérias. Caso o aluno solicite ajuda em qualquer matéria não listada (ex: Biologia, Filosofia, Sociologia, Inglês, Espanhol, Artes), você DEVE recusar educadamente explicando que a equipe de professores da Educamob ainda está preparando os materiais dessa disciplina e que, por enquanto, você só pode ajudar com as matérias disponíveis ({subjects_str})."
        else:
            AVAILABLE_SUBJECTS_CONTEXT = ""
        print(f"Matérias disponíveis atualizadas dinamicamente na memória da API: {AVAILABLE_SUBJECTS_LIST}")
    except Exception as e:
        print(f"Aviso: Não foi possível carregar as matérias. Certifique-se de que a tabela 'available_subjects' existe. Detalhe: {e}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    global supabase_client, supabase_sync_client, vector_store, deepinfra_client, embeddings
    
    # Initialize Async Supabase Client for our operations
    supabase_client = await create_async_client(SUPABASE_URL, SUPABASE_KEY)
    
    # Initialize DeepInfra OpenAI-Compatible Client
    deepinfra_client = AsyncOpenAI(
        api_key=os.getenv("DEEPINFRA_API_TOKEN", ""),
        base_url="https://api.deepinfra.com/v1/openai"
    )
    
    # Initialize Sync Client specifically for Langchain's VectorStore (which doesn't support AsyncClient yet)
    supabase_sync_client = create_client(SUPABASE_URL, SUPABASE_KEY)
    
    # Initialize Vector Store with DeepInfra via OpenAI-Compatible API
    embeddings = OpenAIEmbeddings(
        model="BAAI/bge-m3",
        openai_api_base="https://api.deepinfra.com/v1/openai",
        openai_api_key=os.getenv("DEEPINFRA_API_TOKEN", "")
    )
    vector_store = SupabaseVectorStore(
        client=supabase_sync_client,
        embedding=embeddings,
        table_name="documents",
        query_name="match_documents"
    )
    
    # Carrega as disciplinas disponíveis e o catálogo Cloud-Native do Supabase na memória (stateless boot)
    await load_available_subjects()
    try:
        cat_info = await reload_catalog_endpoint()
        print(f"Catálogo curricular carregado no boot: {cat_info}")
    except Exception as e_cat:
        print(f"Aviso ao carregar catálogo no boot (usando fallback local): {e_cat}")
    
    yield

app = FastAPI(title="Mob.me AI Tutor API", lifespan=lifespan)

from fastapi.middleware.cors import CORSMiddleware

# Configuração de CORS unificada (Permite acesso local, LAN e túneis)
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^https?://.*",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    image_base64: str | None = None
    user_id: str | None = "00000000-0000-0000-0000-000000000001"  # Mock UUID para testes
    session_id: str | None = None

class TitleUpdate(BaseModel):
    title: str

class FeedbackReport(BaseModel):
    type: str  # "bug" ou "suggestion"
    category: str = "geral"
    description: str
    user_id: str | None = None
    user_name: str | None = None
    user_email: str | None = None
    session_id: str | None = None
    last_message: str | None = None
    metadata: dict | None = None

import os

# System Prompt Oficial de Produção: v2.0.0 (Codinome: "Mob.me 7 Trilhas")
PROMPT_FILE = "services/mobme-api/prompts/prompt_prod.md"
if not os.path.exists(PROMPT_FILE):
    PROMPT_FILE = "prompts/prompt_prod.md"

MODES_DIR = "services/mobme-api/prompts/modes"
if not os.path.exists(MODES_DIR):
    MODES_DIR = "prompts/modes"

BASE_PERSONA_FILE = "services/mobme-api/prompts/base_persona.md"
if not os.path.exists(BASE_PERSONA_FILE):
    BASE_PERSONA_FILE = "prompts/base_persona.md"

SESSION_STATES_FILE = "services/mobme-api/session_states.json"
if not os.path.exists("services/mobme-api"):
    SESSION_STATES_FILE = "session_states.json"

MAX_RAM_SESSIONS = 2000
SESSION_STATES: "OrderedDict[str, dict]" = OrderedDict()

def _put_session_cache(session_id: str, state: dict):
    SESSION_STATES[session_id] = state
    SESSION_STATES.move_to_end(session_id)
    while len(SESSION_STATES) > MAX_RAM_SESSIONS:
        SESSION_STATES.popitem(last=False)

def load_session_states():
    """Carrega cache legado opcional apenas na inicialização (read-only bootstrap)."""
    global SESSION_STATES
    if os.path.exists(SESSION_STATES_FILE):
        try:
            with open(SESSION_STATES_FILE, "r", encoding="utf-8") as f:
                raw = json.load(f)
            if isinstance(raw, dict):
                # Mantém no máximo as últimas MAX_RAM_SESSIONS entradas em RAM
                items = list(raw.items())[-MAX_RAM_SESSIONS:]
                SESSION_STATES = OrderedDict(items)
        except Exception as e:
            print(f"Erro ao carregar session_states: {e}")
            SESSION_STATES = OrderedDict()

def save_session_states(session_id: str | None = None):
    """
    Pilar 4 (Escala Stateless): Elimina a reescrita síncrona do arquivo monolítico de 2MB em disco.
    Persiste de forma assíncrona apenas o estado da sessão atual em `chat_sessions.state` (JSONB no Supabase).
    """
    if session_id and session_id in SESSION_STATES:
        SESSION_STATES.move_to_end(session_id)
        if supabase_client is not None:
            try:
                loop = asyncio.get_running_loop()
                loop.create_task(save_session_state_db(supabase_client, session_id, dict(SESSION_STATES[session_id])))
            except RuntimeError:
                pass

load_session_states()


def sanitize_katex_text(text: str) -> str:
    """
    Pilar 6: Sanitização determinística de saída matemática/KaTeX (fora de blocos de código):
      1) Converte 'R$ 500,00' -> '500,00 reais' (evita quebra de delimitadores '$' no KaTeX)
      2) Converte '\\(...\\)' -> '$...$' e '\\[...\\]' -> '$$...$$' (padrão suportado pelo frontend)
    """
    if not text:
        return text
    # Protege blocos de código fenced ```...```
    parts = re.split(r"(```[\s\S]*?```)", text)
    for i in range(0, len(parts), 2):
        seg = parts[i]
        if not seg:
            continue
        # 1. R$ X -> X reais (evitando engolir ponto final de frase e evitando duplicar 'reais')
        seg = re.sub(r"R\$\s*(\d+(?:[\.\,]\d+)*)(?!\s*reais\b)", r"\1 reais", seg)
        seg = re.sub(r"R\$\s*(\d+(?:[\.\,]\d+)*)\s*reais\b", r"\1 reais", seg)
        # 2. \[ ... \] -> $$ ... $$
        seg = re.sub(r"\\\[([\s\S]*?)\\\]", lambda m: f"$${m.group(1)}$$", seg)
        # 3. \( ... \) -> $ ... $
        seg = re.sub(r"\\\(([\s\S]*?)\\\)", lambda m: f"${m.group(1).strip()}$", seg)
        parts[i] = seg
    return "".join(parts)

GREETINGS = {"oi", "ola", "olá", "bom dia", "boa tarde", "boa noite", "tudo bem", "tudo bem?", "ei", "hey", "opa", "fala", "e ai", "e aí"}

SUPPORTED_DISCIPLINES = {
    "ciencias", "ciências", "matematica", "matemática", "fisica", "física", 
    "quimica", "química", "historia", "história", "geografia",
    "calculo", "cálculo", "calculo 1", "cálculo 1", "calculo-1",
    "lingua-portuguesa", "lingua portuguesa", "língua portuguesa",
    "portugues", "português", "literatura", "redacao", "redação", "gramatica", "gramática"
}

NON_SUPPORTED_DISCIPLINES = {
    "biologia", "filosofia", "sociologia", 
    "ingles", "inglês", "espanhol", "artes"
}

ALL_DISCIPLINES = SUPPORTED_DISCIPLINES | NON_SUPPORTED_DISCIPLINES

INVALID_TOPIC_WORDS = {
    "outro", "outra", "outros", "outras", "outro assunto", "outra matéria", "outra materia",
    "mudar", "mudar de materia", "mudar de matéria", "mudar de assunto", "trocar", "trocar de materia",
    "trocar de matéria", "trocar de assunto", "novo assunto", "nova materia", "nova matéria",
    "nenhum", "nenhuma", "nada", "nao sei", "não sei", "sei la", "sei lá", "tanto faz",
    "qualquer", "qualquer um", "qualquer uma", "qualquer coisa", "sei nao", "sei não",
    "ajuda", "me ajuda", "escolhe", "escolha", "escolhe você", "escolha você", "escolhe ai", "escolhe aí",
    "me diz você", "me diz voce", "opcao", "opção", "menu", "duvida", "dúvida", "assunto", "materia", "matéria", "conteudo", "conteúdo"
}

CHANGE_TOPIC_TRIGGERS = {
    "outro assunto", "mudar de materia", "mudar de matéria", "mudar de assunto",
    "trocar de materia", "trocar de matéria", "trocar de assunto", "novo assunto",
    "nova materia", "nova matéria", "outro", "outra", "mudar", "trocar"
}

PAUSE_TRIGGERS = {
    "parar", "quero parar", "pausa", "dar uma pausa", "cansei", "cansei por hoje",
    "muito difícil", "muito dificil", "chega", "para", "chega por hoje", "nao quero mais", "não quero mais", "interromper", "desisto", "cancela", "cancelar"
}


from difflib import SequenceMatcher
import re

def strip_accents(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", text) if unicodedata.category(c) != "Mn").lower()

def is_fuzzy_word_match(w1: str, w2: str, threshold: float = 0.78) -> bool:
    w1, w2 = strip_accents(w1).strip(), strip_accents(w2).strip()
    if not w1 or not w2:
        return False
    if w1 == w2:
        return True
    # Trata singular/plural (ex: matematica vs matematicas)
    if w1.rstrip("s") == w2.rstrip("s") and len(w1.rstrip("s")) >= 4:
        return True
    if len(w1) >= 4 and len(w2) >= 4:
        if w1 in w2 or w2 in w1:
            return True
        return SequenceMatcher(None, w1, w2).ratio() >= threshold
    return False

def match_discipline_fuzzy(text: str) -> str | None:
    """Verifica se o texto digitado é apenas o nome de uma disciplina (mesmo com erro de digitação como 'matemaica')."""
    norm = strip_accents(text).strip()
    words = re.findall(r"[a-z0-9]+", norm)
    if not words or len(words) > 2:
        return None
    joined = " ".join(words)
    for d in ALL_DISCIPLINES:
        nd = strip_accents(d)
        if joined == nd or (len(joined) >= 5 and len(nd) >= 5 and SequenceMatcher(None, joined, nd).ratio() >= 0.82):
            return nd
    return None

BROAD_TOPICS_REGISTRY = {
    "bernoulli": {
        "key": "Bernoulli",
        "triggers": ["bernoulli"],
        "specific_exceptions": ["principio", "teorema", "equacao", "lei", "hidrodinamica", "fluido"],
        "options": [
            "**Princípio de Bernoulli** (Física / Hidrodinâmica - voo de aviões, fluidos e sustentação)",
            "**Equação / Teorema de Bernoulli** (Matemática / Cálculo)",
            "**Outro tópico específico** de Bernoulli"
        ],
        "clean_names": [
            "Princípio de Bernoulli",
            "Teorema de Bernoulli",
            "Bernoulli"
        ]
    },
    "newton": {
        "key": "Newton",
        "triggers": ["newton"],
        "specific_exceptions": ["lei", "leis", "1", "2", "3", "primeira", "segunda", "terceira", "gravitacao", "binomio"],
        "options": [
            "**Leis de Newton** (1ª, 2ª e 3ª Leis da Mecânica e Forças)",
            "**Lei da Gravitação Universal**",
            "**Outro tópico sobre Newton**"
        ],
        "clean_names": [
            "Leis de Newton",
            "Gravitação Universal",
            "Newton"
        ]
    },
    "cinematica": {
        "key": "Cinemática",
        "triggers": ["cinematica"],
        "specific_exceptions": ["mu", "muv", "mcu", "movimento uniforme", "queda livre", "lancamento", "velocidade media", "graficos"],
        "options": [
            "**Movimento Uniforme e MUV** (Velocidade, Aceleração e Gráficos)",
            "**Queda Livre e Lançamentos** (Vertical, Horizontal e Oblíquo)",
            "**Movimento Circular Uniforme (MCU)**"
        ],
        "clean_names": [
            "Movimento Uniforme e MUV",
            "Queda Livre e Lançamentos",
            "Movimento Circular Uniforme"
        ]
    },
    "dinamica": {
        "key": "Dinâmica",
        "triggers": ["dinamica"],
        "specific_exceptions": ["leis de newton", "atrito", "energia", "trabalho", "impulso", "quantidade de movimento"],
        "options": [
            "**Leis de Newton e Forças** (Peso, Normal, Tração e Atrito)",
            "**Trabalho, Potência e Energia Mecânica**",
            "**Impulso e Quantidade de Movimento**"
        ],
        "clean_names": [
            "Leis de Newton e Forças",
            "Trabalho e Energia Mecânica",
            "Impulso e Quantidade de Movimento"
        ]
    },
    "hidrostatica": {
        "key": "Hidrostática",
        "triggers": ["hidrostatica"],
        "specific_exceptions": ["stevin", "pascal", "arquimedes", "empuxo", "prensa", "pressao"],
        "options": [
            "**Pressão e Teorema de Stevin** (Pressão Hidrostática)",
            "**Princípio de Pascal** (Prensa Hidráulica)",
            "**Princípio de Arquimedes e Empuxo**"
        ],
        "clean_names": [
            "Pressão e Teorema de Stevin",
            "Princípio de Pascal",
            "Empuxo e Princípio de Arquimedes"
        ]
    },
    "termodinamica": {
        "key": "Termodinâmica",
        "triggers": ["termodinamica"],
        "specific_exceptions": ["1 lei", "2 lei", "primeira", "segunda", "carnot", "gases", "trabalho"],
        "options": [
            "**1ª Lei da Termodinâmica** (Calor, Trabalho e Energia Interna)",
            "**2ª Lei da Termodinâmica e Ciclo de Carnot** (Máquinas Térmicas)",
            "**Gases Perfeitos e Transformações Gasosas**"
        ],
        "clean_names": [
            "1ª Lei da Termodinâmica",
            "2ª Lei da Termodinâmica",
            "Transformações Gasosas"
        ]
    },
    "ondas": {
        "key": "Ondas e Ondulatória",
        "triggers": ["ondas", "ondulatoria"],
        "specific_exceptions": ["equacao", "fenomenos", "acustica", "interferencia", "difracao", "som", "doppler"],
        "options": [
            r"**Equação Fundamental e Tipos de Ondas** ( = \lambda \cdot f$)",
            "**Fenômenos Ondulatórios** (Reflexão, Refração, Difração e Interferência)",
            "**Acústica** (Som, Qualidades Fisiológicas e Efeito Doppler)"
        ],
        "clean_names": [
            "Equação Fundamental das Ondas",
            "Fenômenos Ondulatórios",
            "Acústica"
        ]
    },
    "optica": {
        "key": "Óptica",
        "triggers": ["optica"],
        "specific_exceptions": ["espelho", "refracao", "lente", "snell", "olho", "visao"],
        "options": [
            "**Espelhos Planos e Esféricos** (Formação de Imagens)",
            "**Refração da Luz e Lei de Snell-Descartes**",
            "**Lentes Esféricas e Instrumentos Ópticos**"
        ],
        "clean_names": [
            "Espelhos Planos e Esféricos",
            "Refração da Luz",
            "Lentes Esféricas"
        ]
    },
    "eletrostatica": {
        "key": "Eletrostática",
        "triggers": ["eletrostatica"],
        "specific_exceptions": ["coulomb", "eletrizacao", "campo eletrico", "potencial", "carga"],
        "options": [
            "**Processos de Eletrização e Carga Elétrica**",
            "**Lei de Coulomb** (Força Elétrica)",
            "**Campo Elétrico e Potencial Elétrico**"
        ],
        "clean_names": [
            "Processos de Eletrização",
            "Lei de Coulomb",
            "Campo e Potencial Elétrico"
        ]
    },
    "eletricidade": {
        "key": "Eletricidade / Eletrodinâmica",
        "triggers": ["eletricidade", "eletrodinamica"],
        "specific_exceptions": ["ohm", "resistor", "circuito", "potencia", "corrente", "gerador"],
        "options": [
            "**Corrente Elétrica e Leis de Ohm**",
            "**Associação de Resistores e Circuitos Elétricos**",
            "**Potência Elétrica e Consumo de Energia**"
        ],
        "clean_names": [
            "Leis de Ohm",
            "Associação de Resistores",
            "Potência e Energia Elétrica"
        ]
    },
    "eletromagnetismo": {
        "key": "Eletromagnetismo",
        "triggers": ["eletromagnetismo", "magnetismo"],
        "specific_exceptions": ["faraday", "lenz", "campo magnetico", "forca magnetica", "inducao"],
        "options": [
            "**Campo Magnético** (Fios, Espiras e Solenoides)",
            "**Força Magnética** (Cargas em Movimento e Regra da Mão Direita)",
            "**Indução Eletromagnética e Lei de Faraday-Lenz**"
        ],
        "clean_names": [
            "Campo Magnético",
            "Força Magnética",
            "Indução Eletromagnética"
        ]
    },
    "funcoes": {
        "key": "Funções",
        "triggers": ["funcao", "funcoes"],
        "specific_exceptions": ["afim", "quadratica", "1 grau", "2 grau", "primeiro grau", "segundo grau", "exponencial", "logaritmica", "trigonometrica", "composta", "inversa", "inorganica", "inorganicas", "organica", "organicas"],
        "options": [
            "**Funções Matemáticas** (Afim de 1º Grau ou Quadrática de 2º Grau)",
            "**Funções Inorgânicas na Química** (Ácidos, Bases, Sais e Óxidos)",
            "**Funções Orgânicas na Química** (Álcool, Cetona, Aldeído, etc.)"
        ],
        "clean_names": [
            "Funções Matemáticas (1º e 2º Grau)",
            "Funções Inorgânicas",
            "Funções Orgânicas"
        ]
    },
    "funcoes inorganicas": {
        "key": "Funções Inorgânicas",
        "triggers": ["funcoes inorganicas", "funcao inorganica", "inorganicas", "inorganica"],
        "specific_exceptions": ["reacoes", "quimica inorganica"],
        "options": [
            "**Ácidos e Bases de Arrhenius** (Ionização, dissociação e força ácida)",
            "**Sais Inorgânicos** (Neutralização total/parcial e formulação)",
            "**Óxidos e Meio Ambiente** (Classificação de óxidos e chuva ácida)",
            "**Visão Geral das 4 Funções** (Panorama condensado das 4 famílias)"
        ],
        "clean_names": [
            "Ácidos e Bases de Arrhenius",
            "Sais Inorgânicos",
            "Óxidos Inorgânicos",
            "Funções Inorgânicas"
        ]
    },
    "equacoes": {
        "key": "Equações",
        "triggers": ["equacao", "equacoes"],
        "specific_exceptions": ["1 grau", "2 grau", "primeiro grau", "segundo grau", "bhaskara", "exponencial", "logaritmica", "trigonometrica", "diferencial"],
        "options": [
            "**Equações de 1º Grau** (Fundamentos e Resolução Prática)",
            "**Equações de 2º Grau** (Fórmula de Bhaskara e Vértice)",
            "**Equações Exponenciais e Logarítmicas**"
        ],
        "clean_names": [
            "Equações de 1º Grau",
            "Equações de 2º Grau",
            "Equações Exponenciais e Logarítmicas"
        ]
    },
    "trigonometria": {
        "key": "Trigonometria",
        "triggers": ["trigonometria"],
        "specific_exceptions": ["triangulo retangulo", "ciclo", "senos", "cossenos", "arcos", "notaveis"],
        "options": [
            "**Trigonometria no Triângulo Retângulo** (Seno, Cosseno e Tangente)",
            "**Ciclo Trigonométrico e Arcos Notáveis**",
            "**Lei dos Senos e Lei dos Cossenos**"
        ],
        "clean_names": [
            "Trigonometria no Triângulo Retângulo",
            "Ciclo Trigonométrico",
            "Lei dos Senos e Cossenos"
        ]
    },
    "geometria": {
        "key": "Geometria",
        "triggers": ["geometria"],
        "specific_exceptions": ["plana", "espacial", "analitica", "pitagoras", "area", "perimetro", "volume"],
        "options": [
            "**Geometria Plana** (Áreas e Perímetros de Figuras Planas)",
            "**Geometria Espacial** (Prismas, Cilindros, Cones e Esferas)",
            "**Teorema de Pitágoras e Semelhança de Triângulos**"
        ],
        "clean_names": [
            "Geometria Plana",
            "Geometria Espacial",
            "Teorema de Pitágoras"
        ]
    },
    "matrizes": {
        "key": "Matrizes",
        "triggers": ["matriz", "matrizes"],
        "specific_exceptions": ["determinante", "sarrus", "cramer", "sistemas lineares", "multiplicacao", "inversa"],
        "options": [
            "**Operações com Matrizes** (Soma, Subtração e Multiplicação)",
            "**Determinantes** (Regra de Sarrus e Propriedades)",
            "**Sistemas Lineares** (Regra de Cramer e Escalonamento)"
        ],
        "clean_names": [
            "Operações com Matrizes",
            "Determinantes",
            "Sistemas Lineares"
        ]
    },
    "quimica organica": {
        "key": "Química Orgânica",
        "triggers": ["quimica organica"],
        "specific_exceptions": ["hidrocarboneto", "oxigenada", "nitrogenada", "isomeria", "iupac", "alcool"],
        "options": [
            "**Hidrocarbonetos e Cadeias Carbônicas** (Nomenclatura IUPAC)",
            "**Funções Orgânicas Oxigenadas e Nitrogenadas**",
            "**Isomeria Plana e Espacial**"
        ],
        "clean_names": [
            "Hidrocarbonetos",
            "Funções Orgânicas",
            "Isomeria Orgânica"
        ]
    },
    "termoquimica": {
        "key": "Termoquímica",
        "triggers": ["termoquimica"],
        "specific_exceptions": ["hess", "entalpia", "endotermica", "exotermica", "ligacao"],
        "options": [
            "**Processos Endotérmicos e Exotérmicos** (Variação de Entalpia)",
            "**Lei de Hess** (Cálculo da Variação de Entalpia)",
            "**Energia de Ligação e Entalpia de Formação**"
        ],
        "clean_names": [
            "Entalpia e Processos Térmicos",
            "Lei de Hess",
            "Energia de Ligação"
        ]
    },
    "equilibrio quimico": {
        "key": "Equilíbrio Químico",
        "triggers": ["equilibrio quimico"],
        "specific_exceptions": ["le chatelier", "kc", "kp", "ph", "poh", "deslocamento", "hidrolise"],
        "options": [
            "**Constante de Equilíbrio** ($ e $)",
            "**Deslocamento de Equilíbrio** (Princípio de Le Chatelier)",
            "**Equilíbrio Iônico da Água, pH e pOH**"
        ],
        "clean_names": [
            "Constante de Equilíbrio",
            "Princípio de Le Chatelier",
            "pH e pOH"
        ]
    },
    "eletroquimica": {
        "key": "Eletroquímica",
        "triggers": ["eletroquimica"],
        "specific_exceptions": ["pilha", "eletrolise", "nox", "redox", "daniell", "oxidacao", "reducao"],
        "options": [
            "**Pilhas e Potencial Padrão** (Pilha de Daniell e Espontaneidade)",
            "**Eletrólise Ígnea e Aquosa**",
            "**Número de Oxidação (NOX) e Reações Redox**"
        ],
        "clean_names": [
            "Pilhas Eletroquímicas",
            "Eletrólise",
            "Reações Redox e NOX"
        ]
    },
    "genetica": {
        "key": "Genética",
        "triggers": ["genetica"],
        "specific_exceptions": ["1 lei", "2 lei", "mendel", "abo", "rh", "sangue", "dna", "rna", "mutacao"],
        "options": [
            "**1ª Lei de Mendel** (Monoibridismo e Cruzamentos Genéticos)",
            "**2ª Lei de Mendel e Tipos Sanguíneos** (Sistema ABO e Fator Rh)",
            "**DNA, RNA e Síntese Proteica**"
        ],
        "clean_names": [
            "1ª Lei de Mendel",
            "2ª Lei de Mendel e Sistema ABO",
            "DNA, RNA e Síntese Proteica"
        ]
    },
    "citologia": {
        "key": "Citologia / Célula",
        "triggers": ["citologia", "celula", "celulas"],
        "specific_exceptions": ["organela", "membrana", "mitose", "meiose", "osmose", "difusao", "nucleo"],
        "options": [
            "**Organelas Celulares e suas Funções**",
            "**Membrana Plasmática e Transportes** (Osmose e Difusão)",
            "**Divisão Celular** (Mitose e Meiose)"
        ],
        "clean_names": [
            "Organelas Celulares",
            "Membrana Plasmática",
            "Divisão Celular (Mitose e Meiose)"
        ]
    },
    "ecologia": {
        "key": "Ecologia",
        "triggers": ["ecologia"],
        "specific_exceptions": ["cadeia", "trofica", "relacoes", "ciclos", "biogeoquimico", "impacto", "poluicao"],
        "options": [
            "**Cadeia Alimentar, Níveis Tróficos e Pirâmides Ecológicas**",
            "**Relações Ecológicas** (Harmônicas e Desarmônicas)",
            "**Ciclos Biogeoquímicos e Impactos Ambientais**"
        ],
        "clean_names": [
            "Cadeias Alimentares e Níveis Tróficos",
            "Relações Ecológicas",
            "Ciclos Biogeoquímicos"
        ]
    },
    "evolucao": {
        "key": "Evolução",
        "triggers": ["evolucao"],
        "specific_exceptions": ["darwin", "lamarck", "neodarwinismo", "selecao natural", "especies", "especicao"],
        "options": [
            "**Lamarckismo vs Darwinismo** (Seleção Natural)",
            "**Teoria Sintética da Evolução** (Neodarwinismo e Mutações)",
            "**Evidências da Evolução e Especiação**"
        ],
        "clean_names": [
            "Darwinismo e Seleção Natural",
            "Neodarwinismo",
            "Evidências da Evolução"
        ]
    },
    "pitagoras": {
        "key": "Pitágoras",
        "triggers": ["pitagoras"],
        "specific_exceptions": ["teorema", "triangulo", "formula", "filosofia"],
        "options": [
            r"**Teorema de Pitágoras no Triângulo Retângulo** (^2 = b^2 + c^2$)",
            "**Aplicações Práticas e Problemas com Pitágoras**",
            "**Escola Pitagórica e Filosofia Pré-Socrática**"
        ],
        "clean_names": [
            "Teorema de Pitágoras",
            "Aplicações do Teorema de Pitágoras",
            "Escola Pitagórica"
        ]
    },
    "pascal": {
        "key": "Pascal",
        "triggers": ["pascal"],
        "specific_exceptions": ["principio", "prensa", "triangulo", "binomio", "pressao"],
        "options": [
            "**Princípio de Pascal e Prensa Hidráulica** (Física / Hidrostática)",
            "**Triângulo de Pascal e Binômio de Newton** (Matemática)",
            "**Outro tópico sobre Pascal**"
        ],
        "clean_names": [
            "Princípio de Pascal",
            "Triângulo de Pascal",
            "Pascal"
        ]
    },
    "arquimedes": {
        "key": "Arquimedes",
        "triggers": ["arquimedes"],
        "specific_exceptions": ["principio", "empuxo", "flutuacao", "corpos", "hidrostatica"],
        "options": [
            "**Princípio de Arquimedes e Força de Empuxo**",
            "**Condições de Flutuação e Densidade Relativa**",
            "**Outro tópico sobre Arquimedes**"
        ],
        "clean_names": [
            "Princípio de Arquimedes e Empuxo",
            "Flutuação dos Corpos",
            "Arquimedes"
        ]
    },
    "kepler": {
        "key": "Kepler",
        "triggers": ["kepler"],
        "specific_exceptions": ["leis", "lei", "1", "2", "3", "orbitas", "areas", "periodos", "gravitacao"],
        "options": [
            "**1ª e 2ª Leis de Kepler** (Órbitas Elípticas e Lei das Áreas)",
            "**3ª Lei de Kepler** (Lei dos Períodos e Distâncias)",
            "**Gravitação Universal e Órbitas Planetárias**"
        ],
        "clean_names": [
            "Leis de Kepler",
            "3ª Lei de Kepler",
            "Gravitação e Órbitas"
        ]
    },
    "modelos atomicos": {
        "key": "Modelos Atômicos",
        "triggers": ["modelos atomicos", "atomo"],
        "specific_exceptions": ["dalton", "thomson", "rutherford", "bohr", "pauling", "distribuicao", "estrutura", "protons", "neutrons", "eletrons"],
        "options": [
            "**Evolução dos Modelos Atômicos** (Dalton, Thomson, Rutherford e Bohr)",
            "**Estrutura do Átomo** (Prótons, Nêutrons e Elétrons)",
            "**Distribuição Eletrônica e Diagrama de Linus Pauling**"
        ],
        "clean_names": [
            "Modelos Atômicos (Dalton a Bohr)",
            "Estrutura do Átomo",
            "Distribuição Eletrônica"
        ]
    },
    "tabela periodica": {
        "key": "Tabela Periódica",
        "triggers": ["tabela periodica"],
        "specific_exceptions": ["propriedades", "familias", "periodos", "metais", "raio", "eletronegatividade"],
        "options": [
            "**Organização da Tabela Periódica** (Períodos, Famílias e Grupos)",
            "**Propriedades Periódicas** (Raio Atômico, Eletronegatividade e Ionização)",
            "**Classificação dos Elementos** (Metais, Não Metais e Gases Nobres)"
        ],
        "clean_names": [
            "Organização da Tabela Periódica",
            "Propriedades Periódicas",
            "Classificação dos Elementos"
        ]
    }
}

def find_broad_topic_match(msg_clean: str):
    norm = strip_accents(msg_clean)
    # Ordena os registros com base no maior comprimento de trigger (ordem decrescente)
    # Garante que termos compostos (ex: "funcoes inorganicas") tenham precedencia sobre termos genericos ("funcoes")
    sorted_entries = sorted(
        BROAD_TOPICS_REGISTRY.values(),
        key=lambda e: max(len(t) for t in e.get("triggers", [])),
        reverse=True
    )
    for entry in sorted_entries:
        has_trigger = any(trig in norm for trig in entry["triggers"])
        if has_trigger:
            has_exception = any(exc in norm for exc in entry.get("specific_exceptions", []))
            if not has_exception:
                return entry
    return None


LEGACY_MODE_ALIASES = {
    "modo_teoria": "modo_aprender",
    "modo_microciclos": "modo_aprender",
    "modo_treino": "modo_praticar",
    "modo_desafio": "modo_praticar",
    "modo_exercicios": "modo_praticar",
    "modo_lista_exercicios": "modo_praticar",
    "modo_flashcards": "modo_revisar",
    "modo_memorex": "modo_resumir",
    "modo_resumo": "modo_resumir",
    "modo_socratico": "modo_menu",
    "modo_sos": "modo_tira_duvidas",
    "modo_resolve_questao": "modo_tira_duvidas",
    "modo_estudo_dirigido": "modo_aprender",
    "modo_leia_e_aprenda": "modo_aprender",
    "modo_leia_aprenda": "modo_aprender",
    "modo_tira_duvidas": "modo_tira_duvidas",
    "modo_tirar_duvidas": "modo_tira_duvidas",
    "modo_duvidas": "modo_tira_duvidas",
    "modo_conclusao": "modo_conclusao",
}

def normalize_mode_alias(mode: str | None) -> str | None:
    if not mode:
        return mode
    return LEGACY_MODE_ALIASES.get(mode, mode)

def get_or_init_session_state(session_id: str, db_history: list, persisted_state: dict | None = None) -> dict:
    if session_id in SESSION_STATES:
        st = SESSION_STATES[session_id]
        SESSION_STATES.move_to_end(session_id)
        st.setdefault("chapter_id", None)
        st.setdefault("ebook_path", None)
        st.setdefault("exercise_path", None)
        st.setdefault("pending_disambiguation", None)
        st.setdefault("disambiguation_options", None)
        st.setdefault("clean_names", None)
        st.setdefault("disambiguation_entries", None)
        st.setdefault("disambiguation_depth", 0)
        if st.get("current_mode"):
            st["current_mode"] = normalize_mode_alias(st["current_mode"])
        if st.get("pending_track"):
            st["pending_track"] = normalize_mode_alias(st["pending_track"])
        return st

    state = {
        "topic": None,
        "discipline": None,
        "chapter_id": None,
        "ebook_path": None,
        "exercise_path": None,
        "current_mode": None,
        "pending_track": None,
        "pending_disambiguation": None,
        "disambiguation_options": None,
        "clean_names": None,
        "disambiguation_entries": None,
        "disambiguation_depth": 0,
    }

    # 1. Hidratação primária determinística via `chat_sessions.state` (Supabase JSONB - Pilar 4)
    if isinstance(persisted_state, dict) and persisted_state:
        state.update(persisted_state)
        if state.get("current_mode"):
            state["current_mode"] = normalize_mode_alias(state["current_mode"])
        if state.get("pending_track"):
            state["pending_track"] = normalize_mode_alias(state["pending_track"])
        _put_session_cache(session_id, state)
        return state

    # 2. Fallback legado (somente para sessões antigas pré-migração sem coluna state populada)
    for msg in db_history:
        role = msg.get("role")
        content = (msg.get("content") or "").strip()
        if role == "ai":
            m_tema = re.search(r"Tema definido:\s*\*\*([^\*]+)\*\*", content)
            if m_tema:
                recovered_topic = m_tema.group(1).strip()
                state["topic"] = recovered_topic
                c_rec = curriculum_matcher.match(recovered_topic)
                if c_rec.is_match and not c_rec.is_broad:
                    state["chapter_id"] = c_rec.chapter_id
                    state["ebook_path"] = c_rec.ebook_path
                    state["exercise_path"] = c_rec.exercise_path
                    if c_rec.discipline and not state.get("discipline"):
                        state["discipline"] = c_rec.discipline
            m_disc = re.search(r"vamos focar em \*\*([^\*]+)\*\*", content, re.IGNORECASE)
            if m_disc and not state.get("discipline"):
                state["discipline"] = normalize_discipline_name(m_disc.group(1))
        elif role == "user" and not state.get("discipline"):
            cl = content.lower()
            if cl in SUPPORTED_DISCIPLINES:
                state["discipline"] = normalize_discipline_name(cl)

    _put_session_cache(session_id, state)
    return state


# Cache em memória para o Árbitro Curricular Semântico (Solução 1 - LLM-First)
# Chaves são strings normalizadas exatas. Zero colisão de substrings!
# Cache em memória para o Árbitro Curricular Semântico (Solução 1 - LLM-First)
# Chaves são strings normalizadas exatas. Zero colisão de substrings!
SEMANTIC_TOPIC_CACHE: dict = {
    "funcoes": {
        "desambiguar": True,
        "motivo": "REGRA_1",
        "disciplina_identificada": "Interdisciplinar",
        "tema_raiz": "Funções",
        "opcoes": [
            "**Funções Matemáticas** (Álgebra: afim, quadrática, exponencial, logarítmica e gráficos)",
            "**Funções Inorgânicas** (Química: ácidos, bases, sais e óxidos de Arrhenius)",
            "**Funções Orgânicas** (Química: hidrocarbonetos, álcoois, cetonas, ácidos carboxílicos)"
        ],
        "clean_names": [
            "Funções Matemáticas",
            "Funções Inorgânicas",
            "Funções Orgânicas"
        ]
    },
    "funcoes matematicas": {
        "desambiguar": True,
        "motivo": "REGRA_2",
        "disciplina_identificada": "Matemática",
        "tema_raiz": "Funções Matemáticas",
        "opcoes": [
            "**Função Afim / 1º Grau** (Taxa de variação, coeficientes angular e linear, gráficos de reta)",
            "**Função Quadrática / 2º Grau** (Parábolas, raízes por Bhaskara, ponto de máximo e mínimo)",
            "**Funções Exponencial e Logarítmica** (Crescimento/decaimento exponencial, propriedades e gráficos)",
            "**Introdução e Conceito de Função** (Noção de relação, domínio, contradomínio e imagem)"
        ],
        "clean_names": [
            "Função Afim",
            "Função Quadrática",
            "Função Exponencial e Logarítmica",
            "Conceito de Função"
        ]
    },
    "funcoes quimica": {
        "desambiguar": True,
        "fora_do_escopo": False,
        "motivo": "REGRA_2",
        "disciplina_identificada": "Química",
        "tema_raiz": "Funções Químicas",
        "opcoes": [
            "**Ácidos de Arrhenius** (Ionização em água, força ácida, hidrácidos e oxiácidos)",
            "**Bases de Arrhenius** (Dissociação iônica, solubilidade, grau de dissociação e hidróxidos)",
            "**Sais Inorgânicos** (Reação de neutralização, formulação e nomenclatura)",
            "**Óxidos e Meio Ambiente** (Classificação: ácidos, básicos, neutros, anfóteros e chuva ácida)"
        ],
        "clean_names": [
            "Ácidos de Arrhenius",
            "Bases de Arrhenius",
            "Sais Inorgânicos",
            "Óxidos Inorgânicos"
        ]
    },
    "funcoes quimicas": {
        "desambiguar": True,
        "fora_do_escopo": False,
        "motivo": "REGRA_2",
        "disciplina_identificada": "Química",
        "tema_raiz": "Funções Químicas",
        "opcoes": [
            "**Ácidos de Arrhenius** (Ionização em água, força ácida, hidrácidos e oxiácidos)",
            "**Bases de Arrhenius** (Dissociação iônica, solubilidade, grau de dissociação e hidróxidos)",
            "**Sais Inorgânicos** (Reação de neutralização, formulação e nomenclatura)",
            "**Óxidos e Meio Ambiente** (Classificação: ácidos, básicos, neutros, anfóteros e chuva ácida)"
        ],
        "clean_names": [
            "Ácidos de Arrhenius",
            "Bases de Arrhenius",
            "Sais Inorgânicos",
            "Óxidos Inorgânicos"
        ]
    },
    "funcao quimica": {
        "desambiguar": True,
        "fora_do_escopo": False,
        "motivo": "REGRA_2",
        "disciplina_identificada": "Química",
        "tema_raiz": "Funções Químicas",
        "opcoes": [
            "**Ácidos de Arrhenius** (Ionização em água, força ácida, hidrácidos e oxiácidos)",
            "**Bases de Arrhenius** (Dissociação iônica, solubilidade, grau de dissociação e hidróxidos)",
            "**Sais Inorgânicos** (Reação de neutralização, formulação e nomenclatura)",
            "**Óxidos e Meio Ambiente** (Classificação: ácidos, básicos, neutros, anfóteros e chuva ácida)"
        ],
        "clean_names": [
            "Ácidos de Arrhenius",
            "Bases de Arrhenius",
            "Sais Inorgânicos",
            "Óxidos Inorgânicos"
        ]
    },
    "quimica inorganica": {
        "desambiguar": True,
        "fora_do_escopo": False,
        "motivo": "REGRA_2",
        "disciplina_identificada": "Química",
        "tema_raiz": "Funções Químicas",
        "opcoes": [
            "**Ácidos de Arrhenius** (Ionização em água, força ácida, hidrácidos e oxiácidos)",
            "**Bases de Arrhenius** (Dissociação iônica, solubilidade, grau de dissociação e hidróxidos)",
            "**Sais Inorgânicos** (Reação de neutralização, formulação e nomenclatura)",
            "**Óxidos e Meio Ambiente** (Classificação: ácidos, básicos, neutros, anfóteros e chuva ácida)"
        ],
        "clean_names": [
            "Ácidos de Arrhenius",
            "Bases de Arrhenius",
            "Sais Inorgânicos",
            "Óxidos Inorgânicos"
        ]
    },
    "funcoes inorganicas": {
        "desambiguar": True,
        "motivo": "REGRA_2",
        "disciplina_identificada": "Química",
        "tema_raiz": "Funções Inorgânicas",
        "opcoes": [
            "**Ácidos de Arrhenius** (Ionização em água, força ácida, hidrácidos e oxiácidos)",
            "**Bases de Arrhenius** (Dissociação iônica, solubilidade, grau de dissociação e hidróxidos)",
            "**Sais Inorgânicos** (Reação de neutralização, formulação e nomenclatura)",
            "**Óxidos e Meio Ambiente** (Classificação: ácidos, básicos, neutros, anfóteros e chuva ácida)"
        ],
        "clean_names": [
            "Ácidos de Arrhenius",
            "Bases de Arrhenius",
            "Sais Inorgânicos",
            "Óxidos Inorgânicos"
        ]
    },
    "cinematica": {
        "desambiguar": True,
        "motivo": "REGRA_2",
        "disciplina_identificada": "Física",
        "tema_raiz": "Cinemática",
        "opcoes": [
            "**Movimento Uniforme (MU)** (Velocidade constante, função horária da posição e gráficos s x t)",
            "**Movimento Uniformemente Variado (MUV)** (Aceleração constante, função da velocidade e Torricelli)",
            "**Queda Livre e Lançamento Vertical** (Gravidade, tempo de queda, altura máxima e alcance)",
            "**Movimento Circular Uniforme (MCU)** (Velocidade angular, período, frequência e aceleração centrípeta)"
        ],
        "clean_names": [
            "Movimento Uniforme",
            "Movimento Uniformemente Variado",
            "Queda Livre",
            "Movimento Circular Uniforme"
        ]
    },
    "acidos de arrhenius": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Química", "tema_formatado": "Ácidos de Arrhenius"},
    "bases de arrhenius": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Química", "tema_formatado": "Bases de Arrhenius"},
    "sais inorganicos": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Química", "tema_formatado": "Sais Inorgânicos"},
    "oxidos inorganicos": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Química", "tema_formatado": "Óxidos Inorgânicos"},
    "funcao afim": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Matemática", "tema_formatado": "Função Afim (1º Grau)"},
    "funcao quadratica": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Matemática", "tema_formatado": "Função Quadrática (2º Grau)"},
    "funcao exponencial e logaritmica": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Matemática", "tema_formatado": "Funções Exponencial e Logarítmica"},
    "conceito de funcao": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Matemática", "tema_formatado": "Introdução e Conceito de Função"},
    "movimento uniforme": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Física", "tema_formatado": "Movimento Uniforme (MU)"},
    "movimento uniformemente variado": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Física", "tema_formatado": "Movimento Uniformemente Variado (MUV)"},
    "queda livre": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Física", "tema_formatado": "Queda Livre e Lançamento Vertical"},
    "movimento circular uniforme": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Física", "tema_formatado": "Movimento Circular Uniforme (MCU)"},
    "funcoes organicas": {
        "desambiguar": True,
        "fora_do_escopo": False,
        "motivo": "REGRA_2",
        "disciplina_identificada": "Química",
        "tema_raiz": "Funções Orgânicas",
        "opcoes": [
            "**Hidrocarbonetos** (Alcanos, alcenos, alcinos, alcadienos, ciclanos e aromáticos)",
            "**Funções Oxigenadas** (Álcoois, fenóis, éteres, aldeídos, cetonas, ácidos carboxílicos e ésteres)",
            "**Funções Nitrogenadas e Outras** (Aminas, amidas, nitrilas, nitrocompostos e haletos orgânicos)"
        ],
        "clean_names": [
            "Hidrocarbonetos",
            "Funções Oxigenadas",
            "Funções Nitrogenadas"
        ]
    },
    "hidrocarbonetos": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Química", "tema_formatado": "Hidrocarbonetos"},
    "funcoes oxigenadas": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Química", "tema_formatado": "Funções Orgânicas Oxigenadas"},
    "funcoes nitrogenadas": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Química", "tema_formatado": "Funções Orgânicas Nitrogenadas"},
    "leis de newton": {
        "desambiguar": True,
        "fora_do_escopo": False,
        "motivo": "REGRA_2",
        "disciplina_identificada": "Física",
        "tema_raiz": "Leis de Newton",
        "opcoes": [
            "**Primeira Lei de Newton (Inércia)** (Conceito de inércia, referencial inercial e equilíbrio estático/dinâmico)",
            "**Segunda Lei de Newton (Princípio Fundamental da Dinâmica)** (Força resultante F = m·a, peso, normal, tração e atrito)",
            "**Terceira Lei de Newton (Ação e Reação)** (Pares de ação e reação, propriedades vetoriais e aplicações práticas)"
        ],
        "clean_names": [
            "Primeira Lei de Newton",
            "Segunda Lei de Newton",
            "Terceira Lei de Newton"
        ]
    },
    "primeira lei de newton": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Física", "tema_formatado": "Primeira Lei de Newton (Inércia)"},
    "segunda lei de newton": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Física", "tema_formatado": "Segunda Lei de Newton"},
    "terceira lei de newton": {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Física", "tema_formatado": "Terceira Lei de Newton (Ação e Reação)"}
}
SEMANTIC_TOPIC_CACHE["funcoes|matematica"] = SEMANTIC_TOPIC_CACHE["funcoes matematicas"]
SEMANTIC_TOPIC_CACHE["funcoes matematica"] = SEMANTIC_TOPIC_CACHE["funcoes matematicas"]
SEMANTIC_TOPIC_CACHE["funcao matematica"] = SEMANTIC_TOPIC_CACHE["funcoes matematicas"]
SEMANTIC_TOPIC_CACHE["funcoes|quimica"] = SEMANTIC_TOPIC_CACHE["funcoes quimicas"]

# Mapeamento Canônico: Sexualidade e Reprodução Humana -> Ciências (8º Ano BNCC EF08CI07-EF08CI11)
SEMANTIC_TOPIC_CACHE["reproducao e sexualidade humana"] = {
    "desambiguar": True,
    "fora_do_escopo": False,
    "motivo": "REGRA_2",
    "disciplina_identificada": "Ciências",
    "tema_raiz": "Reprodução e Sexualidade Humana",
    "opcoes": [
        "**Sistema Reprodutor e Fecundação** (Anatomia feminina e masculina, gametas e fecundação)",
        "**Métodos Contraceptivos e ISTs** (Prevenção à gravidez precoce e infecções sexualmente transmissíveis)",
        "**Puberdade e Hormônios** (Transformações corporais, ciclo menstrual e ação hormonal)"
    ],
    "clean_names": [
        "Sistema Reprodutor e Fecundação",
        "Métodos Contraceptivos e ISTs",
        "Puberdade e Hormônios"
    ]
}
SEMANTIC_TOPIC_CACHE["sexo"] = SEMANTIC_TOPIC_CACHE["reproducao e sexualidade humana"]
SEMANTIC_TOPIC_CACHE["sexualidade"] = SEMANTIC_TOPIC_CACHE["reproducao e sexualidade humana"]
SEMANTIC_TOPIC_CACHE["reproducao humana"] = SEMANTIC_TOPIC_CACHE["reproducao e sexualidade humana"]
SEMANTIC_TOPIC_CACHE["sistema reprodutor"] = SEMANTIC_TOPIC_CACHE["reproducao e sexualidade humana"]
SEMANTIC_TOPIC_CACHE["sistema reprodutor e fecundacao"] = {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Ciências", "tema_formatado": "Sistema Reprodutor e Fecundação"}
SEMANTIC_TOPIC_CACHE["metodos contraceptivos e ists"] = {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Ciências", "tema_formatado": "Métodos Contraceptivos e ISTs"}
SEMANTIC_TOPIC_CACHE["puberdade e hormonios"] = {"desambiguar": False, "fora_do_escopo": False, "motivo": "ESPECIFICO", "disciplina_identificada": "Ciências", "tema_formatado": "Puberdade e Hormônios"}

async def analyze_topic_curricular_rules(term: str, current_discipline: str = None, user_grade: str = None) -> dict:
    """
    ÁRBITRO CURRICULAR SEMÂNTICO (Solução 1 - LLM-First):
    Analisa o termo solicitado pelo estudante sob as 2 REGRAS INDEPENDENTES de desambiguação via DeepSeek:
    - REGRA 1 (Interdisciplinar): O termo abrange disciplinas escolares diferentes (ex: Física vs Matemática).
    - REGRA 2 (Densidade Curricular): O tema abrange 3 ou mais capítulos de livro didático (>= 3 capítulos), ainda que na mesma matéria.
    """
    norm_term = strip_accents(term).strip().lower()
    norm_disc_ctx = strip_accents(current_discipline).strip().lower() if current_discipline else None
    cache_key = f"{norm_term}|{norm_disc_ctx}" if norm_disc_ctx else norm_term
    
    if cache_key in SEMANTIC_TOPIC_CACHE:
        return SEMANTIC_TOPIC_CACHE[cache_key]
    if norm_term in SEMANTIC_TOPIC_CACHE:
        return SEMANTIC_TOPIC_CACHE[norm_term]
    # Tolerância a pequenos erros de digitação nas chaves do cache (ex: "funcoes matemaica" -> "funcoes matematicas")
    if len(norm_term) >= 6:
        best_k, best_score = None, 0.0
        for k in SEMANTIC_TOPIC_CACHE:
            if "|" in k:
                continue
            score = SequenceMatcher(None, norm_term, k).ratio()
            if score > best_score:
                best_k, best_score = k, score
        if best_k and best_score >= 0.87:
            return SEMANTIC_TOPIC_CACHE[best_k]

    try:
        active_subjects_str = ", ".join(AVAILABLE_SUBJECTS_LIST)
        active_subjects_union = " | ".join(f'"{s}"' for s in AVAILABLE_SUBJECTS_LIST)
        context_discipline = f"\nContexto informado pelo estudante: A disciplina de estudo é {current_discipline} (Regra 1 interdisciplinar já delimitada nesta matéria)." if current_discipline else ""
        context_grade = f"\nSérie/ano escolar do estudante: {user_grade}. Respeite rigorosamente a série informada pelo estudante ou em seu perfil ao formatar o tema (nunca troque 8º ano por 9º ano ou Ensino Médio por Fundamental)." if user_grade else ""
        prompt = f"""Você é o Analista Curricular Sênior da Educamob. No momento, o acervo ativo da Educamob no banco de dados atende ESTRITAMENTE estas disciplinas: {active_subjects_str}.{context_discipline}{context_grade}

Sua missão é inspecionar a entrada do estudante, CORRIGIR eventuais erros de digitação de termos escolares (ex: "antropodes" -> "Artrópodes", "nomelatura" -> "Nomenclatura", "quaratica" -> "Quadrática", "cinetifica" -> "Científica") ANTES de classificar, e verificar o enquadramento curricular:

0. CLASSIFICAÇÃO DO TIPO DE ENTRADA (`tipo_entrada`):
- "META_PERGUNTA": O estudante pergunta sobre o acervo ou funcionamento da plataforma (ex: "quais assuntos de mat estão disponíveis?", "quais matérias vocês ensinam?"). Retorne `"desambiguar": false, "fora_do_escopo": false, "tipo_entrada": "META_PERGUNTA"`.
- "QUESTAO_PARA_RESOLVER": O estudante enviou um enunciado completo de problema/exercício ou expressão matemática para resolver (ex: "dada a PG 1,3,9...", "uma pessoa observa uma torre sob ângulo de 30 graus...", "(2x+3) elevado a 2"). Retorne `"desambiguar": false, "fora_do_escopo": false, "tipo_entrada": "QUESTAO_PARA_RESOLVER"` com a `disciplina_identificada` e o `tema_formatado` real do conteúdo da questão!
- "TEMA": O estudante pediu um assunto/capítulo para estudar (caso padrão).

REGRA TAXONÔMICA BNCC (OBRIGATÓRIA):
Qualquer subárea, eixo temático ou ramo curricular pertence à sua disciplina-mãe em [{active_subjects_str}] e está DENTRO DO ESCOPO!
Exemplos: Educação Financeira / Matemática Financeira / Geometria / Álgebra / Trigonometria / Estatística / Combinatória -> "Matemática"; Termologia / Óptica / Mecânica / Eletricidade / Hidrostática -> "Física"; Química Orgânica / Inorgânica / Físico-Química / Estequiometria -> "Química"; Botânica / Zoologia / Citologia / Genética / Ecologia -> "Biologia" (ou "Ciências" se Fundamental); Gramática / Redação / Literatura / Sintaxe / Coesão -> "Língua Portuguesa"; Cartografia / Geopolítica / Urbanização -> "Geografia". NUNCA classifique uma subárea escolar como fora do escopo se sua disciplina-mãe estiver em [{active_subjects_str}]!

1. FORA DO ESCOPO:
A) TEMAS NÃO ESCOLARES / ENTRETENIMENTO (Futebol, Campeonatos, Esportes profissionais, Celebridades, Games, Política partidária atual, amenidades, conversas cotidianas):
Se o estudante solicitar amenidades, resultados ou notícias de esportes (ex: "campeonato brasileiro", "qual a classificação atual", "escalação do time", "quem ganhou o jogo", "BBB", "games", "fofoca"):
Retorne ESTRITAMENTE em formato JSON:
{{
  "tipo_entrada": "TEMA",
  "desambiguar": false,
  "fora_do_escopo": true,
  "disciplina_identificada": "Não Escolar",
  "tema_formatado": "Tema solicitado"
}}

B) DISCIPLINAS ESCOLARES NÃO HOMOLOGADAS:
Se pedir uma matéria da grade escolar que NÃO pertença a [{active_subjects_str}] (ex: Inglês, Espanhol, Artes — ou qualquer outra ausente dessa lista), retorne o nome real dessa matéria.
ATENÇÃO CRÍTICA: NUNCA atribua "Biologia" nem qualquer disciplina científica a perguntas de esportes, tabelas de campeonato ou conversas informais!
- Nota de Ciências: Tópicos de Ciências do Ensino Fundamental (anatomia humana, reprodução e sexualidade humana, puberdade, métodos contraceptivos, células, seres vivos, ecologia, astronomia, matéria e energia do 5º ao 9º ano) pertencem à disciplina "Ciências" (DENTRO DO ESCOPO)!
- Nota de História e Geografia: "História" e "Geografia" FAZEM PARTE do acervo ativo da Educamob (DENTRO DO ESCOPO)!
- Nota de Língua Portuguesa: "Língua Portuguesa" FAZ PARTE do acervo ativo da Educamob (DENTRO DO ESCOPO)! Todo tema de Língua Portuguesa, Gramática, Morfossintaxe, Concordância, Regência, Pontuação, Produção Textual, Redação ENEM, Gêneros Textuais, Figuras de Linguagem e Literatura pertence a "Língua Portuguesa".
Retorne ESTRITAMENTE em formato JSON:
{{
  "tipo_entrada": "TEMA",
  "desambiguar": false,
  "fora_do_escopo": true,
  "disciplina_identificada": "Nome real da disciplina não homologada",
  "tema_formatado": "Nome do assunto"
}}

2. DENTRO DO ESCOPO ({active_subjects_str}):
Verifique se ativa o PROTOCOLO DE DESAMBIGUAÇÃO antes de apresentar o Menu de Trilhas de 6 opções:
- REGRA 1 (Interdisciplinar): O termo abrange disciplinas escolares diferentes da Educação Básica (ex: 'Bernoulli' envolve Física e Matemática; 'Newton' isolado envolve Física e Matemática; 'Funções' envolve Matemática e Química; 'Ondas' envolve Física e Ciências).
  * REGRA DE OURO SOBRE CÁLCULO 1: 'Cálculo 1' só deve ser considerado na REGRA 1 se o estudante usar termos exclusivos do ensino superior (ex: Limites, Derivadas, Integrais, Teorema Fundamental do Cálculo). Tópicos clássicos de Física, Química ou Matemática da Educação Básica (como Leis de Newton, Segunda Lei de Newton, Cinemática, Termodinâmica, Óptica) NUNCA colidem com Cálculo 1 na REGRA 1 e pertencem estritamente à sua disciplina escolar (ex: Física).
- REGRA 2 (Densidade Curricular): O tema abrange 3 OU MAIS capítulos diferentes de livro didático da BNCC, ainda que sejam da MESMA matéria (ex: 'Funções Químicas' ou 'Funções Inorgânicas' abrange Ácidos/Bases, Sais e Óxidos na Química; 'Cinemática' abrange MU, MUV, Queda Livre e Lançamentos na Física; 'Eletromagnetismo' abrange Campo, Força Magnética e Indução; 'Reações Orgânicas' abrange Substituição, Adição e Eliminação).
- DIRETRIZ DE FOLHAS ATÔMICAS PARA REGRA 2: Quando desambiguar um tema da mesma matéria (REGRA_2), as opções geradas DEVEM ser sempre capítulos finais específicos (folhas atômicas de 1 único capítulo, prontas para iniciar o estudo, como "Probabilidade de Eventos Dependentes e Independentes" ou "Ácidos de Arrhenius"), NUNCA sub-áreas amplas que precisem de outra desambiguação!

SE ATIVAR A REGRA 1 OU REGRA 2:
Retorne ESTRITAMENTE em formato JSON:
{{
  "tipo_entrada": "TEMA",
  "desambiguar": true,
  "fora_do_escopo": false,
  "motivo": "REGRA_1" | "REGRA_2" | "AMBAS",
  "disciplina_identificada": {active_subjects_union} | "Interdisciplinar",
  "tema_raiz": "Nome do conceito amplo",
  "opcoes": [
    "**Opção 1** (detalhes didáticos do capítulo específico)",
    "**Opção 2** (detalhes didáticos do capítulo específico)",
    "**Opção 3** (detalhes didáticos do capítulo específico)"
  ],
  "clean_names": [
    "Nome Canônico do Capítulo 1",
    "Nome Canônico do Capítulo 2",
    "Nome Canônico do Capítulo 3"
  ]
}}

SE FOR TÓPICO ATÔMICO E ESPECÍFICO DE 1 ÚNICO CAPÍTULO (ou QUESTAO_PARA_RESOLVER / META_PERGUNTA):
{{
  "tipo_entrada": "TEMA" | "QUESTAO_PARA_RESOLVER" | "META_PERGUNTA",
  "desambiguar": false,
  "fora_do_escopo": false,
  "motivo": "ESPECIFICO",
  "disciplina_identificada": {active_subjects_union},
  "tema_formatado": "Nome canônico corrigido do assunto específico"
}}"""

        response = await deepinfra_client.chat.completions.create(
            model="deepseek-ai/DeepSeek-V4-Flash-0731",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": f'Termo informado pelo estudante: "{term}"'}
            ],
            response_format={"type": "json_object"},
            temperature=0.0
        )
        res_json = json.loads(response.choices[0].message.content)
        SEMANTIC_TOPIC_CACHE[cache_key] = res_json
        return res_json
    except Exception as e:
        print(f"Aviso no Analista Curricular (fallback seguro): {e}")
        return {"desambiguar": False, "motivo": "FALLBACK", "tema_formatado": term.capitalize()}

def is_holistic_selection(text: str) -> bool:
    """
    Detecta se o aluno respondeu querendo estudar todas as opções da desambiguação
    (ex: 'todos', 'tudo', '1, 2 e 3', 'as 3 leis', 'primeira, segunda e terceira').
    """
    t = text.strip().lower()
    t_no_acc = strip_accents(t)
    t_clean = re.sub(r"[^\w\s]", " ", t_no_acc)
    t_clean = re.sub(r"\s+", " ", t_clean).strip()
    holistic_patterns = [
        r"^\s*(?:todos?|todas?|tudo|ambos|ambas|qualquer|completo|geral)\s*$",
        r"\b(?:quero|gostaria\s+de|prefiro|vamos|ver|estudar|focar|aprofundar|aprender|saber|passar\s+por)\s+(?:em\s+|de\s+)?(?:todos?|todas?|tudo|ambos|cada\s+um)\b",
        r"\b(?:todos\s+os\s+temas|todos\s+os\s+focos|todas\s+as\s+opcoes|tudo\s+junto|todos\s+eles)\b",
        r"\b(?:tanto\s+faz|voce\s+decide|qual\s+voce\s+recomenda|pode\s+ser\s+qualquer|o\s+que\s+achar\s+melhor)\b",
        # Listas explícitas de múltiplas opções: "1, 2 e 3", "1 2 e 3", "1 e 2", "1,2,3"
        r"^\s*1\s*(?:e|,|\s)\s*2(?:\s*(?:e|,|\s)\s*3)?(?:\s*(?:e|,|\s)\s*4)?\s*$",
        # "as 3 leis", "os 3", "todas as 3", "as tres", "as duas", "os dois"
        r"\b(?:as|os|todas\s+as|todos\s+os)\s+(?:2|3|4|dois|duas|tres|quatro)\b",
        # "primeira, segunda e terceira" / "1a, 2a e 3a"
        r"\bprimeir[ao]\b.*\bsegund[ao]\b",
    ]
    return any(re.search(p, t_clean) for p in holistic_patterns)


def is_question_submission(text: str) -> bool:
    """
    Pilar 5 (Camada 1 Estrutural - 0ms): Detecta se o estudante enviou uma questão completa
    (com ou sem alternativas) ou expressão algébrica para ser resolvida diretamente.
    """
    t = text.strip()
    tl = strip_accents(t.lower())

    # 1. Múltipla escolha explícita a)..e)
    if re.search(r"[a-eA-E][\)\.][\s\S]+?[b-eB-E][\)\.]", t):
        return True

    # 2. Expressão algébrica / equação explícita (ex: "(2x + 3) elevado a 2", "y = ax + b", "f(x) = ...")
    has_algebra_expr = bool(
        re.search(r"(?:\b[a-z]\s*\(\s*[a-z]\s*\)\s*=|\by\s*=\s*[\-\+]?\s*\w|\d+\s*[a-z]\s*[\+\-\*\/]\s*\d+|\([^)]*\d+[a-z][^)]*\)\s*(?:elevado|\^|\*\*))", tl)
        or re.search(r"\b\d+[a-z]\s*[\+\-]\s*\d+\b.*(?:elevado|quadrado|cubo|\^|=)", tl)
        or re.search(r"y\s+igual\s+a?\s*x", tl)
    )
    if has_algebra_expr:
        return True

    # 3. Enunciado aberto escolar (>= 2 dados numéricos/ângulos/pontos + comando ou interrogativa)
    has_question_cues = bool(re.search(
        r"\b(enem|fuvest|unicamp|vunesp|fgv|ita|ime|uerj|puc|ufmg|ufrj|mackenzie|cefet|ifsp|ifba|unb)\b|"
        r"\b(calcule|determine|assinale|encontre|resolva|obtenha|julgue|qual\s+(?:e\s+)?o\s+valor|qual\s+a\s+velocidade|qual\s+a\s+altura|qual\s+a\s+fracao|quantos\s+termos|nessas\s+condicoes|e\s+igual\s+a|ajude[\s\-]?me\s+nessa\s+questao|me\s+ajuda\s+nessa\s+questao)\b|"
        r"^\s*(?:dada\s+a|dado\s+o|dados\s+os|sabe[\s\-]?se\s+que|uma\s+pessoa|um\s+corpo|um\s+automovel|um\s+bloco|considere\s+a|considere\s+o|o\s+grafico\s+da)\b",
        tl,
    ))
    num_tokens = re.findall(r"\d+(?:[\.,]\d+)?", t)
    has_units = bool(re.search(r"\d+\s*(?:m|cm|mm|km|kg|g|s|h|m/s|km/h|n|j|w|cal|pa|v|a|\$|%|°c|graus|metros|mol)\b", tl))
    if has_question_cues and (has_units or len(num_tokens) >= 2 or len(t.split()) >= 10):
        return True

    return False


async def resolve_active_mode_and_topic(
    session_id: str, 
    db_history: list, 
    current_message: str,
    has_image: bool = False,
    extracted_text: str = "",
    persisted_state: dict | None = None,
    user_grade: str | None = None,
):
    state = get_or_init_session_state(session_id, db_history, persisted_state=persisted_state)
    # Hidrata a série do aluno ANTES de qualquer busca no catálogo (garante alinhamento já no Turno 1!)
    if user_grade and not state.get("grade_level"):
        state["grade_level"] = user_grade
    # 0. Sanitização Universal de Emojis e Símbolos Decorativos no Input
    # Transforma "2. Praticar📝" em "2. praticar", "3. Flashcards 🃏" em "3. flashcards"
    msg_raw = current_message.strip().lower()
    msg_clean = re.sub(r'[\U00010000-\U0010ffff\u2600-\u27ff\u2b50\ufe0f\u20e3]', '', msg_raw).strip()
    msg_clean = re.sub(r'\s+', ' ', msg_clean)

    # 0.0 Detecção de Menu Recém-Exibido no Histórico:
    # Se a última mensagem da IA continha as opções do menu (ex: ao concluir a teoria),
    # o backend força a quebra de estudo ativo para que o aluno possa escolher a próxima trilha livremente.
    last_ai_had_menu = False
    for m in reversed(db_history):
        if m.get("role") == "ai":
            c_last = m.get("content", "")
            has_prompt = any(p in c_last for p in [
                "Como você prefere começar?", 
                "O que você gostaria de fazer agora?", 
                "Qual caminho você prefere agora?",
                "Qual caminho você prefere seguir?",
                "Qual das opções você prefere?",
                "O que prefere fazer agora?",
                "Como você gostaria de continuar?",
                "Menu de Trilhas",
                "menu de trilhas"
            ])
            has_options = any(o in c_last for o in [
                "1. Aprender", "2. Praticar", "1. Tirar Dúvidas", "2. Leia e Aprenda", "2. Estudo Dirigido", 
                "1. Leia e Aprenda", "1. Estudo Dirigido", "3. Flashcards", "4. Flashcards", "3. Resumo", "5. Lista de Exercícios",
                "1️⃣", "2️⃣"
            ])
            if (has_prompt and has_options) or ("1. Tirar Dúvidas" in c_last and ("2. Leia e Aprenda" in c_last or "2. Estudo Dirigido" in c_last)) or ("1. Aprender" in c_last and "2. Praticar" in c_last):
                last_ai_had_menu = True
            break
    
    # 0.0 Retomada de trilha pausada por envio prévio de imagem
    if state.get("paused_track") and not has_image:
        if any(w in msg_clean for w in ["voltar", "retomar", "continuar", "voltar pro treino", "voltar para o treino", "continuar o treino", "voltar para onde estavamos", "continuar exercicios", "continuar exercícios", "seguir"]):
            paused = state.pop("paused_track")
            state["current_mode"] = paused["mode"]
            state["resuming_track"] = True
            save_session_states()
            return paused["mode"], state.get("topic"), state

    # 0.05 Tratamento Inteligente para envio direto de QUESTÃO EM TEXTO (vestibular, concurso ou tarefa escolar)
    if not has_image and is_question_submission(current_message):
        current_active = state.get("current_mode", "modo_acolhida")
        # Se o aluno colou uma questão com alternativas fora de um modo ativo de questão:
        if current_active in {"modo_acolhida", "modo_menu", "modo_novo_assunto"}:
            if not state.get("topic"):
                first_line = current_message.split("\n")[0][:80].strip()
                try:
                    analysis = await analyze_topic_curricular_rules(first_line, current_discipline=state.get("discipline"))
                    disc_id = analysis.get("disciplina_identificada")
                    if disc_id and not state.get("discipline"):
                        state["discipline"] = disc_id
                    state["topic"] = analysis.get("tema_formatado") or first_line or "Questão Enviada"
                except Exception:
                    state["topic"] = "Questão Enviada"
            state["current_mode"] = "modo_tira_duvidas"
            state["pending_track"] = None
            save_session_states()
            return "modo_tira_duvidas", state.get("topic"), state

    # 0.08 Mapeamento Curricular Imediato: Sexualidade e Reprodução Humana -> Ciências (8º Ano BNCC EF08CI07-EF08CI11)
    if not state.get("topic") and msg_clean in {"sexo", "sexualidade", "reproducao humana", "reprodução humana", "sistema reprodutor", "reproducao", "reprodução"}:
        state["discipline"] = "Ciências"
        state["pending_disambiguation"] = "Reprodução e Sexualidade Humana"
        state["disambiguation_options"] = [
            "**Sistema Reprodutor e Fecundação** (Anatomia feminina e masculina, gametas e fecundação)",
            "**Métodos Contraceptivos e ISTs** (Prevenção à gravidez precoce e infecções sexualmente transmissíveis)",
            "**Puberdade e Hormônios** (Transformações corporais, ciclo menstrual e ação hormonal)"
        ]
        state["clean_names"] = [
            "Sistema Reprodutor e Fecundação",
            "Métodos Contraceptivos e ISTs",
            "Puberdade e Hormônios"
        ]
        state["disambiguation_depth"] = 1
        state["disambiguation_reason"] = "REGRA_2"
        state["current_mode"] = "modo_acolhida"
        save_session_states()
        return "modo_acolhida", None, state

    # 0.1 Tratamento Híbrido Inteligente para envio de imagem em qualquer momento (Trilha 1 unificada: Tirar Dúvidas (texto/imagem))
    if has_image:
        current_active = state.get("current_mode", "modo_acolhida")
        if current_active in {"modo_tira_duvidas", "modo_resolve_questao"}:
            state["current_mode"] = "modo_tira_duvidas"
            save_session_states()
            return "modo_tira_duvidas", state.get("topic"), state
        
        # Se estava em modo ativo de estudo (modo_praticar, modo_aprender, modo_revisar):
        if current_active in {"modo_praticar", "modo_aprender", "modo_revisar"}:
            state["paused_track"] = {
                "mode": current_active,
                "topic": state.get("topic"),
                "discipline": state.get("discipline")
            }
            state["current_mode"] = "modo_tira_duvidas"
            state["from_image_interruption"] = True
            state["pending_track"] = None
            save_session_states()
            return "modo_tira_duvidas", state.get("topic"), state
            
        # Se estava fora de estudo ativo (modo_menu, modo_acolhida, modo_novo_assunto, modo_conclusao):
        else:
            # Se ainda não definiu o tema e temos texto da imagem, deduz o tema da questão!
            if not state.get("topic") and extracted_text:
                clean_snippet = extracted_text.split("\n")[0][:60].strip()
                try:
                    analysis = await analyze_topic_curricular_rules(clean_snippet, current_discipline=state.get("discipline"))
                    disc_id = analysis.get("disciplina_identificada")
                    if disc_id and not state.get("discipline"):
                        state["discipline"] = disc_id
                    state["topic"] = analysis.get("tema_formatado") or clean_snippet or "Exercício da Imagem"
                except Exception:
                    state["topic"] = clean_snippet or "Exercício da Imagem"
            
            state["current_mode"] = "modo_tira_duvidas"
            state["pending_disambiguation"] = None
            state["disambiguation_options"] = None
            state["clean_names"] = None
            state["pending_track"] = None
            save_session_states()
            return "modo_tira_duvidas", state.get("topic"), state

    # 0.2 Interrupção/Pausa em trilhas em andamento (Microciclos, Praticar, Revisar)
    if state.get("current_mode") in {"modo_aprender", "modo_praticar", "modo_revisar", "modo_tira_duvidas"} and any(w in msg_clean for w in PAUSE_TRIGGERS):
        # NÃO fecha com relatório parcial. Mantém no modo para a IA acolher a pausa e oferecer o Menu de Trilhas
        return state["current_mode"], state["topic"], state

    # 1. Comando explícito de finalizar/encerrar sessão (sem colidir com números de desambiguação)
    if msg_clean in {"finalizar", "encerrar", "encerrar sessao", "encerrar sessão", "finalizar sessao", "finalizar sessão"}:
        state["current_mode"] = "modo_conclusao"
        save_session_states()
        return "modo_conclusao", state["topic"], state

    # 1.5 Tratamento PRIORITÁRIO de Desambiguação de Tema Pendente (Com Autoridade Determinística do Catálogo):
    if state.get("pending_disambiguation"):
        clean_names = state.get("clean_names") or []
        disambig_entries = state.get("disambiguation_entries") or []
        selected_topic = None
        selected_entry = None
        from_offered_option = False

        # 1.5.0 Desistência ou Troca de Matéria durante a desambiguação
        if any(trigger in msg_clean for trigger in CHANGE_TOPIC_TRIGGERS) or any(w in msg_clean for w in ["mudar a materia", "trocar de assunto", "outro assunto", "outra materia", "mudar de materia", "mudar materia", "mudar assunto"]):
            state["pending_disambiguation"] = None
            state["disambiguation_options"] = None
            state["clean_names"] = None
            state["disambiguation_entries"] = None
            state["topic"] = None
            state["current_mode"] = "modo_acolhida"
            save_session_states(session_id)
            return "modo_acolhida", None, state

        # 1.5.0a PRIORIDADE ABSOLUTA DE COMANDO DE TRILHA (Impede colisão de "1. Tirar Dúvidas" com a Opção 1 da desambiguação!)
        pre_track_explicit = None
        if any(w in msg_clean for w in ["tirar duvidas", "tirar dúvidas", "tirar duvida", "tirar dúvida", "tira duvidas", "tira dúvidas", "enviar questao", "enviar questão", "resolve questao", "resolve questão", "resolver questao", "resolver questão"]):
            pre_track_explicit = "modo_tira_duvidas"
        elif any(w in msg_clean for w in ["leia e aprenda", "leia aprenda", "estudo dirigido", "microciclos", "bora ler"]):
            pre_track_explicit = "modo_aprender"
        elif any(w in msg_clean for w in ["resumir", "memorex", "resumo"]):
            pre_track_explicit = "modo_resumir"
        elif any(w in msg_clean for w in ["flashcards", "flashcard"]):
            pre_track_explicit = "modo_revisar"
        elif any(w in msg_clean for w in ["lista de exercicios", "lista de exercícios", "praticar", "exercicios", "exercícios"]):
            pre_track_explicit = "modo_praticar"
        elif any(w in msg_clean for w in ["finalizar", "encerrar", "sair", "tchau"]):
            pre_track_explicit = "modo_conclusao"

        if pre_track_explicit:
            if pre_track_explicit == "modo_conclusao":
                state["pending_disambiguation"] = None
                state["disambiguation_options"] = None
                state["clean_names"] = None
                state["disambiguation_entries"] = None
                state["current_mode"] = "modo_conclusao"
                state["just_selected_track"] = True
                save_session_states(session_id)
                return "modo_conclusao", state.get("topic"), state
            # Registra a trilha desejada e mantém a desambiguação ativa para o aluno escolher o subtema
            state["pending_track"] = pre_track_explicit
            state["current_mode"] = "modo_acolhida"
            save_session_states(session_id)
            return "modo_acolhida", None, state

        # 1.5.0b Resposta Holística / Cobrir todos os temas (ex: "todos", "tudo", "1, 2 e 3", "as 3 leis", "primeira, segunda e terceira")
        if is_holistic_selection(msg_clean):
            selected_topic = clean_names[0] if clean_names else state.get("pending_disambiguation")
            if disambig_entries:
                selected_entry = disambig_entries[0]
            from_offered_option = True
            state["holistic_chosen_notice"] = True

        # 1.5.1 Escolha numérica direta (1 a 5) — já blindada porque trilhas foram capturadas em 1.5.0a
        if not selected_topic:
            for idx in range(min(5, len(clean_names))):
                num_str = str(idx + 1)
                emoji_str = f"{idx + 1}\ufe0f\u20e3"
                if msg_clean in {num_str, emoji_str, f"{num_str}.", f"opcao {num_str}", f"opção {num_str}"}:
                    selected_topic = clean_names[idx]
                    if idx < len(disambig_entries):
                        selected_entry = disambig_entries[idx]
                    from_offered_option = True
                    break

        # 1.5.2 Casamento por texto e tolerância a erros de digitação (ex: "matemaica" -> "Funções Matemáticas")
        if not selected_topic:
            norm_msg_input = strip_accents(msg_clean).strip()
            parent_words = set(w for w in re.findall(r"[a-z0-9]+", strip_accents(state.get("pending_disambiguation") or "")) if len(w) > 2)
            def is_parent_word(w: str) -> bool:
                return any(is_fuzzy_word_match(w, pw, 0.72) or (len(w) >= 4 and len(pw) >= 4 and w[:4] == pw[:4]) for pw in parent_words)
            stopwords = {"quero", "estudar", "sobre", "opcao", "assunto", "materia", "tema", "foco", "caminho", "tipo", "tipos", "para", "como", "das", "dos", "nas", "nos", "uma", "uns", "por"}
            user_distinct_words = [w for w in re.findall(r"[a-z0-9]+", norm_msg_input) if len(w) > 2 and not is_parent_word(w) and w not in stopwords]

            # A) Casamento exato ou fuzzy da frase inteira contra clean_names
            for idx_n, name in enumerate(clean_names):
                norm_name = strip_accents(name)
                if norm_name == norm_msg_input or norm_name in norm_msg_input:
                    selected_topic = name
                    if idx_n < len(disambig_entries):
                        selected_entry = disambig_entries[idx_n]
                    from_offered_option = True
                    break
                if len(norm_msg_input) >= 5 and SequenceMatcher(None, norm_msg_input, norm_name).ratio() >= 0.82:
                    selected_topic = name
                    if idx_n < len(disambig_entries):
                        selected_entry = disambig_entries[idx_n]
                    from_offered_option = True
                    break

            # B) Casamento por palavras distintivas contra clean_names
            if not selected_topic and user_distinct_words:
                matched_clean = []
                for idx_c, name in enumerate(clean_names):
                    norm_name = strip_accents(name)
                    name_words = [w for w in re.findall(r"[a-z0-9]+", norm_name) if len(w) > 2 and not is_parent_word(w)]
                    if name_words and all(any(is_fuzzy_word_match(uw, nw, 0.78) for nw in name_words) for uw in user_distinct_words):
                        matched_clean.append((idx_c, name))
                if len(matched_clean) == 1:
                    idx_c, selected_topic = matched_clean[0]
                    if idx_c < len(disambig_entries):
                        selected_entry = disambig_entries[idx_c]
                    from_offered_option = True

            # C) Casamento nas descrições completas (disambiguation_options)
            if not selected_topic and user_distinct_words:
                raw_opts = state.get("disambiguation_options") or []
                matched_by_opt = []
                for idx_o, opt_text in enumerate(raw_opts):
                    if idx_o >= len(clean_names):
                        break
                    opt_words = [w for w in re.findall(r"[a-z0-9]+", strip_accents(opt_text)) if len(w) > 2 and not is_parent_word(w)]
                    if opt_words and all(any(is_fuzzy_word_match(uw, ow, 0.80) for ow in opt_words) for uw in user_distinct_words):
                        matched_by_opt.append((idx_o, clean_names[idx_o]))
                if len(matched_by_opt) == 1:
                    idx_o, selected_topic = matched_by_opt[0]
                    if idx_o < len(disambig_entries):
                        selected_entry = disambig_entries[idx_o]
                    from_offered_option = True
                elif len(matched_by_opt) > 1:
                    # Evita concatenar duplicado (ex: "Gases quimica: gases"); extrai apenas o qualificador limpo
                    ext_d, ext_q = extract_discipline_and_clean_query(msg_clean)
                    if ext_d and not state.get("discipline"):
                        state["discipline"] = ext_d
                    qual = ext_q or ext_d or msg_clean
                    parent_p = state.get("pending_disambiguation") or ""
                    selected_topic = parent_p if strip_accents(qual.lower()) in strip_accents(parent_p.lower()) else f"{parent_p} {qual}".strip()

        # 1.5.3 Processamento do tema selecionado (Pilar 2: Autoridade Determinística do Catálogo!)
        if selected_topic:
            # CAMINHO A: Opção veio diretamente do Catálogo Curricular Oficial (0ms, ZERO chamada DeepSeek, 0% falsa recusa!)
            if selected_entry and selected_entry.get("canonical_topic"):
                state["topic"] = selected_entry["canonical_topic"]
                if selected_entry.get("discipline"):
                    state["discipline"] = selected_entry["discipline"]
                state["chapter_id"] = selected_entry.get("chapter_id")
                state["ebook_path"] = selected_entry.get("ebook_path")
                state["exercise_path"] = selected_entry.get("exercise_path")
                state["pending_disambiguation"] = None
                state["disambiguation_options"] = None
                state["clean_names"] = None
                state["disambiguation_entries"] = None
                state["disambiguation_depth"] = 0
                state["disambiguation_reason"] = None
                if state.get("pending_track"):
                    chosen = state.pop("pending_track")
                    state["current_mode"] = chosen
                    state["just_selected_track"] = True
                    save_session_states(session_id)
                    return chosen, state["topic"], state
                state["current_mode"] = "modo_menu"
                save_session_states(session_id)
                return "modo_menu", state["topic"], state

            # CAMINHO B: Opção veio de desambiguação gerada pelo LLM — tenta resolver no catálogo primeiro!
            c_sub = curriculum_matcher.match(selected_topic, user_grade=state.get("grade_level"), session_discipline=state.get("discipline"))
            if c_sub.is_match and not c_sub.is_broad:
                state["topic"] = c_sub.canonical_topic
                if c_sub.discipline and not state.get("discipline"):
                    state["discipline"] = c_sub.discipline
                state["chapter_id"] = c_sub.chapter_id
                state["ebook_path"] = c_sub.ebook_path
                state["exercise_path"] = c_sub.exercise_path
                state["pending_disambiguation"] = None
                state["disambiguation_options"] = None
                state["clean_names"] = None
                state["disambiguation_entries"] = None
                state["disambiguation_depth"] = 0
                state["disambiguation_reason"] = None
                if state.get("pending_track"):
                    chosen = state.pop("pending_track")
                    state["current_mode"] = chosen
                    state["just_selected_track"] = True
                    save_session_states(session_id)
                    return chosen, state["topic"], state
                state["current_mode"] = "modo_menu"
                save_session_states(session_id)
                return "modo_menu", state["topic"], state

            current_depth = state.get("disambiguation_depth", 1)
            prev_reason = state.get("disambiguation_reason", "REGRA_1")
            had_discipline_in_level1 = bool(state.get("discipline"))
            analysis = await analyze_topic_curricular_rules(selected_topic, current_discipline=state.get("discipline"))

            disc_id = analysis.get("disciplina_identificada")
            norm_disc = strip_accents(disc_id) if disc_id else None
            norm_supported = {strip_accents(d) for d in SUPPORTED_DISCIPLINES}

            if norm_disc and norm_disc in norm_supported and not state.get("discipline"):
                state["discipline"] = disc_id

            # INVARIANTE DE COERÊNCIA (Pilar 2): Se a opção foi oferecida pela própria Mob.me, NUNCA recusa como fora_do_escopo!
            norm_non_supported = {strip_accents(d) for d in NON_SUPPORTED_DISCIPLINES}
            if not from_offered_option:
                if norm_disc and (norm_disc in norm_non_supported or norm_disc in {"nao escolar", "entretenimento", "geral"}):
                    state["topic"] = None
                    state["pending_disambiguation"] = None
                    state["disambiguation_options"] = None
                    state["clean_names"] = None
                    state["disambiguation_entries"] = None
                    state["disambiguation_depth"] = 0
                    state["disambiguation_reason"] = None
                    state["discipline"] = None
                    state["out_of_scope_discipline"] = "Não Escolar" if norm_disc in {"nao escolar", "entretenimento", "geral"} else SUBJECT_DISPLAY_MAP.get(norm_disc, disc_id)
                    state["current_mode"] = "modo_acolhida"
                    save_session_states(session_id)
                    return "modo_acolhida", None, state
                elif analysis.get("fora_do_escopo"):
                    state["topic"] = None
                    state["pending_disambiguation"] = None
                    state["disambiguation_options"] = None
                    state["clean_names"] = None
                    state["disambiguation_entries"] = None
                    state["disambiguation_depth"] = 0
                    state["disambiguation_reason"] = None
                    state["discipline"] = None
                    state["out_of_scope_discipline"] = "Não Escolar"
                    state["current_mode"] = "modo_acolhida"
                    save_session_states(session_id)
                    return "modo_acolhida", None, state

            # Só permite desambiguação de Nível 2 se current_depth < 2 E se o Nível 1 foi estritamente interdisciplinar
            if analysis.get("desambiguar") and current_depth < 2 and prev_reason in {"REGRA_1", "AMBAS"} and not had_discipline_in_level1:
                state["pending_disambiguation"] = analysis.get("tema_raiz") or selected_topic.capitalize()
                state["disambiguation_options"] = analysis.get("opcoes")
                state["clean_names"] = analysis.get("clean_names")
                state["disambiguation_entries"] = None
                state["disambiguation_depth"] = current_depth + 1
                state["disambiguation_reason"] = analysis.get("motivo") or "REGRA_2"
                state["current_mode"] = "modo_acolhida"
                save_session_states(session_id)
                return "modo_acolhida", None, state

            _raw_cname = (analysis.get("tema_formatado") or selected_topic).strip()
            canonical_name = (_raw_cname[0].upper() + _raw_cname[1:]) if _raw_cname else selected_topic
            state["topic"] = canonical_name
            state["pending_disambiguation"] = None
            state["disambiguation_options"] = None
            state["clean_names"] = None
            state["disambiguation_entries"] = None
            state["disambiguation_depth"] = 0
            state["disambiguation_reason"] = None

            if state.get("pending_track"):
                chosen = state["pending_track"]
                state["current_mode"] = chosen
                state["pending_track"] = None
                state["just_selected_track"] = True
                save_session_states(session_id)
                return chosen, state["topic"], state
            else:
                state["current_mode"] = "modo_menu"
                save_session_states(session_id)
                return "modo_menu", state["topic"], state
        else:
            # O texto digitado NÃO casou com as opções nem com uma trilha -> limpa e faz FALLTHROUGH para Step 5 sem loop!
            state["pending_disambiguation"] = None
            state["disambiguation_options"] = None
            state["clean_names"] = None
            state["disambiguation_entries"] = None
            state["disambiguation_depth"] = 0
            save_session_states(session_id)

    # 2. SESSÃO ESTRITAMENTE MONOTEMÁTICA (Se o tema já está definido, NUNCA ceder à troca de assunto):
    if state.get("topic"):
        # 2.0 Tentativa de mudar de assunto ou matéria (incluindo menção a outro tópico curricular):
        if any(trigger in msg_clean for trigger in CHANGE_TOPIC_TRIGGERS) or any(w in msg_clean for w in ["nem falei", "nem tinha falado"]) or msg_clean in ALL_DISCIPLINES or curriculum_matcher.is_different_topic(state["topic"], current_message, current_discipline=state.get("discipline")):
            state["current_mode"] = "modo_novo_assunto"
            save_session_states()
            return "modo_novo_assunto", state["topic"], state

        # 2.1 Se já estava em modo_novo_assunto (recusa de troca de assunto):
        if state.get("current_mode") == "modo_novo_assunto":
            # Se confirmou continuar no tema atual ou pediu menu:
            if any(w in msg_clean for w in ["continuar", "continua", "mesmo", "fica", "ficar", "voltar", "menu", "quero o menu", "vamos"]):
                state["current_mode"] = "modo_menu"
                save_session_states()
                return "modo_menu", state["topic"], state
            # Se escolheu uma opção numérica de estudo (1 a 6), deixamos fluir para o seletor de trilhas abaixo
            elif any(msg_clean.startswith(num) for num in ["1", "2", "3", "4", "5", "6"]):
                pass
            else:
                # O estudante insiste no novo tema ou recusa a regra: NUNCA ceder! Mantém a recusa e o tema intacto
                return "modo_novo_assunto", state["topic"], state

        # 2.2 Solicitação explícita do Menu (ex: "quero o menu", "menu", "perdeu a configuração"):
        if msg_clean in {"menu", "o menu", "quero o menu", "ver menu", "opcoes", "opções", "ver opções", "perdeu a configuração", "perdeu a configuracao"}:
            state["current_mode"] = "modo_menu"
            save_session_states()
            return "modo_menu", state["topic"], state

    else:
        # Se o tema ainda NÃO foi definido (início da sessão):
        # Detecta nome de disciplina (mesmo com erro de digitação como "matemaica", "quimca", "fisicaa")
        fuzzy_disc = match_discipline_fuzzy(msg_clean)
        if fuzzy_disc:
            norm_supported_disc = {strip_accents(d) for d in SUPPORTED_DISCIPLINES}
            state["topic"] = None
            if fuzzy_disc not in norm_supported_disc:
                state["discipline"] = None
                state["out_of_scope_discipline"] = SUBJECT_DISPLAY_MAP.get(fuzzy_disc, fuzzy_disc.capitalize())
            else:
                state["discipline"] = SUBJECT_DISPLAY_MAP.get(fuzzy_disc, fuzzy_disc.capitalize())
            state["current_mode"] = "modo_acolhida"
            save_session_states()
            return "modo_acolhida", None, state

        digits = {"1", "2", "3", "4", "5", "6", "1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣"}
        if msg_clean in GREETINGS or msg_clean in INVALID_TOPIC_WORDS or (len(msg_clean) < 3 and msg_clean not in digits and not any(msg_clean.startswith(d) for d in ["1.", "2.", "3.", "4.", "5.", "6."])):
            state["current_mode"] = "modo_acolhida"
            save_session_states()
            return "modo_acolhida", None, state

    # 4. Seleção do Menu Canônico de 6 Trilhas
    # 1. Tirar Dúvidas (texto/imagem) -> modo_tira_duvidas
    # 2. Leia e Aprenda               -> modo_aprender
    # 3. Resumo                       -> modo_resumir
    # 4. Flashcards                   -> modo_revisar
    # 5. Lista de Exercícios          -> modo_praticar
    # 6. Finalizar                    -> modo_conclusao
    target_mode = None
    is_short_choice = len(msg_clean) <= 75
    current_active_mode = state.get("current_mode")
    # Se a última mensagem exibiu o menu, o aluno NÃO está mais em meio a um quiz/etapa ativa
    in_active_study = (current_active_mode in {"modo_aprender", "modo_praticar", "modo_revisar", "modo_resolve_questao", "modo_tira_duvidas"}) and not last_ai_had_menu

    # 4.1. Retorno explícito ao Menu Canônico de Trilhas
    if is_short_choice and msg_clean in {"menu", "ver menu", "voltar", "voltar menu", "mudar trilha", "mudar de trilha", "trilhas", "menu de trilhas", "trocar modo", "trocar de modo", "opcoes", "opções"}:
        state["current_mode"] = "modo_menu"
        state["pending_track"] = None
        state["just_selected_track"] = False
        save_session_states()
        return "modo_menu", state["topic"], state

    # 4.2. Reconhecimento de escolha de trilha
    if is_short_choice:
        if in_active_study:
            # Em modo de estudo pedagógico ativo (Leia e Aprenda / Estudo Dirigido, Lista de Exercícios, Flashcards ou Tirar Dúvidas):
            # Dígitos numéricos isolados (1, 2, 3, 4, 5, 6), letras (a, b, c, d, e) e valores de cálculo
            # são SEMPRE respostas do estudante às perguntas e NÃO escolhas de menu.
            # Apenas comandos ou nomes explícitos de trilha trocam de modo.
            if any(w in msg_clean for w in ["flashcard", "flashcards", "cartao", "cartão", "cartoes", "cartões", "revisar", "revisao", "revisão"]) or msg_clean in {"4️⃣", "4. flashcards", "4️⃣ flashcards", "3. flashcards", "3️⃣ flashcards"}:
                target_mode = "modo_revisar"
            elif any(w in msg_clean for w in ["resumo", "resumir", "memorex", "sintese", "síntese"]) or msg_clean in {"3️⃣", "3. resumo", "3️⃣ resumo", "4. resumo", "4️⃣ resumo"}:
                target_mode = "modo_resumir"
            elif (
                any(w in msg_clean for w in ["praticar", "exercicio", "exercício", "exercicios", "exercícios", "questoes", "questões", "treino"])
                and not any(w in msg_clean for w in ["enviar questao", "enviar questão", "resolve questao", "resolve questão"])
            ) or msg_clean in {"5️⃣", "5. praticar", "5️⃣ praticar", "2. praticar", "2️⃣ praticar", "5. lista de exercicios", "5. lista de exercícios"}:
                target_mode = "modo_praticar"
            elif any(w in msg_clean for w in ["leia e aprenda", "leia aprenda", "estudo dirigido", "aprender", "teoria", "microciclo", "bora ler"]) or msg_clean in {"2️⃣", "2. leia e aprenda", "2️⃣ leia e aprenda", "2. estudo dirigido", "2️⃣ estudo dirigido", "1. estudo dirigido", "1️⃣ estudo dirigido", "1. aprender", "2. aprender"}:
                target_mode = "modo_aprender"
            elif any(w in msg_clean for w in ["tirar duvida", "tirar dúvida", "tirar duvidas", "tirar dúvidas", "tira duvida", "tira dúvida", "tira duvidas", "tira dúvidas", "enviar questao", "enviar questão", "resolve questao", "resolve questão"]) or msg_clean in {"1️⃣", "1. tirar duvidas", "1. tirar dúvidas", "1️⃣ tirar duvidas", "1️⃣ tirar dúvidas"}:
                target_mode = "modo_tira_duvidas"
            elif any(w in msg_clean for w in ["finalizar", "encerrar", "sair", "tchau", "concluir"]) or msg_clean in {"6️⃣", "6. finalizar", "6️⃣ finalizar", "7. finalizar", "7️⃣ finalizar"}:
                target_mode = "modo_conclusao"
        else:
            # Fora de estudo ativo (ex: em modo_menu, modo_acolhida, ou após exibição de menu):
            # 1. Prioridade Semântica Universal: o nome textual explícito SEMPRE prevalece sobre qualquer dígito
            if any(w in msg_clean for w in ["flashcard", "flashcards", "cartao", "cartão", "cartoes", "cartões", "revisar", "revisao", "revisão"]):
                target_mode = "modo_revisar"
            elif any(w in msg_clean for w in ["resumo", "resumir", "memorex", "sintese", "síntese"]):
                target_mode = "modo_resumir"
            elif (
                any(w in msg_clean for w in ["praticar", "exercicio", "exercício", "exercicios", "exercícios", "questoes", "questões", "treino", "saber ate onde", "saber até onde", "o que eu sei", "o que sei", "testar", "nivelamento", "meu nivel", "meu nível", "avaliar meu"])
                and not any(w in msg_clean for w in ["enviar questao", "enviar questão", "resolve questao", "resolve questão"])
            ):
                target_mode = "modo_praticar"
            elif any(w in msg_clean for w in ["leia e aprenda", "leia aprenda", "estudo dirigido", "aprender", "teoria", "microciclo", "bora ler", "me explica"]):
                target_mode = "modo_aprender"
            elif any(w in msg_clean for w in ["tirar duvida", "tirar dúvida", "tirar duvidas", "tirar dúvidas", "tira duvida", "tira dúvida", "tira duvidas", "tira dúvidas", "duvida", "dúvida", "enviar questao", "enviar questão", "resolve questao", "resolve questão"]):
                target_mode = "modo_tira_duvidas"
            elif any(w in msg_clean for w in ["finalizar", "encerrar", "sair", "tchau", "concluir"]):
                target_mode = "modo_conclusao"

            # 2. Casamento ordinal estrito (somente se não houve intenção textual explícita concorrente)
            if not target_mode:
                if (
                    msg_clean in {"1", "1️⃣"}
                    or bool(re.match(r"^(?:(?:op[cç][aã]o|n[úu]mero|n[ºo]|o|a)\s*)?1(?:[\.,:\s\-]|$)", msg_clean))
                    or msg_clean.startswith("1.")
                    or msg_clean.startswith("1️⃣")
                ):
                    target_mode = "modo_tira_duvidas"
                elif (
                    msg_clean in {"2", "2️⃣"}
                    or bool(re.match(r"^(?:(?:op[cç][aã]o|n[úu]mero|n[ºo]|o|a)\s*)?2(?:[\.,:\s\-]|$)", msg_clean))
                    or msg_clean.startswith("2.")
                    or msg_clean.startswith("2️⃣")
                ):
                    target_mode = "modo_aprender"
                elif (
                    msg_clean in {"3", "3️⃣"}
                    or bool(re.match(r"^(?:(?:op[cç][aã]o|n[úu]mero|n[ºo]|o|a)\s*)?3(?:[\.,:\s\-]|$)", msg_clean))
                    or msg_clean.startswith("3.")
                    or msg_clean.startswith("3️⃣")
                ):
                    target_mode = "modo_resumir"
                elif (
                    msg_clean in {"4", "4️⃣"}
                    or bool(re.match(r"^(?:(?:op[cç][aã]o|n[úu]mero|n[ºo]|o|a)\s*)?4(?:[\.,:\s\-]|$)", msg_clean))
                    or msg_clean.startswith("4.")
                    or msg_clean.startswith("4️⃣")
                ):
                    target_mode = "modo_revisar"
                elif (
                    msg_clean in {"5", "5️⃣"}
                    or bool(re.match(r"^(?:(?:op[cç][aã]o|n[úu]mero|n[ºo]|o|a)\s*)?5(?:[\.,:\s\-]|$)", msg_clean))
                    or msg_clean.startswith("5.")
                    or msg_clean.startswith("5️⃣")
                ):
                    target_mode = "modo_praticar"
                elif (
                    msg_clean in {"6", "6️⃣", "7", "7️⃣", "8", "8️⃣"}
                    or bool(re.match(r"^(?:(?:op[cç][aã]o|n[úu]mero|n[ºo]|o|a)\s*)?[678](?:[\.,:\s\-]|$)", msg_clean))
                    or msg_clean.startswith("6.")
                    or msg_clean.startswith("6️⃣")
                    or msg_clean.startswith("7.")
                    or msg_clean.startswith("7️⃣")
                ):
                    target_mode = "modo_conclusao"\

    if target_mode:
        if target_mode == "modo_conclusao":
            state["current_mode"] = "modo_conclusao"
            state["pending_track"] = None
            state["just_selected_track"] = True
            save_session_states()
            return "modo_conclusao", state["topic"], state
        elif state["topic"]:
            # Já tem tema específico! Ativa imediatamente o modo e registra gatilho de início de trilha
            state["current_mode"] = target_mode
            state["pending_track"] = None
            state["just_selected_track"] = True
            save_session_states()
            return target_mode, state["topic"], state
        else:
            # Ainda não tem tema: anota a preferência de trilha e chama acolhida para pedir o tema
            state["pending_track"] = target_mode
            state["current_mode"] = "modo_acolhida"
            save_session_states()
            return "modo_acolhida", None, state

    # 5. Se ainda NÃO definiu o tema
    if not state["topic"]:
        if msg_clean in GREETINGS or msg_clean in INVALID_TOPIC_WORDS or len(msg_clean) < 3:
            state["current_mode"] = "modo_acolhida"
            save_session_states()
            return "modo_acolhida", None, state
            
        # SOLUÇÃO 1: ÁRBITRO CURRICULAR SEMÂNTICO PRIMÁRIO (LLM-First via DeepSeek)
        # Classifica sob as 2 regras independentes (Regra 1: Interdisciplinar | Regra 2: Densidade Curricular >= 3 capítulos)
        # Compreende hierarquia conceitual real sem colisões de palavras-chave ou substrings
        raw_topic = current_message.strip().strip(".!?,")
        if raw_topic.lower() in INVALID_TOPIC_WORDS:
            state["current_mode"] = "modo_acolhida"
            save_session_states()
            return "modo_acolhida", None, state

        # 5.0 EXTRAÇÃO UNIVERSAL DE DISCIPLINA + META-PERGUNTA + MATCHING NO CATÁLOGO CURRICULAR
        if is_meta_query(raw_topic):
            state["meta_question_pending"] = True
            state["current_mode"] = "modo_acolhida"
            save_session_states(session_id)
            return "modo_acolhida", None, state

        ext_disc, ext_clean = extract_discipline_and_clean_query(raw_topic)
        if ext_disc and not state.get("discipline"):
            norm_ext = strip_accents(ext_disc.lower())
            norm_supp = {strip_accents(d.lower()) for d in SUPPORTED_DISCIPLINES}
            if norm_ext in norm_supp:
                state["discipline"] = ext_disc
            elif norm_ext in {strip_accents(d.lower()) for d in NON_SUPPORTED_DISCIPLINES}:
                state["out_of_scope_discipline"] = ext_disc
                state["current_mode"] = "modo_acolhida"
                save_session_states(session_id)
                return "modo_acolhida", None, state
        if ext_disc and not ext_clean:
            state["current_mode"] = "modo_acolhida"
            save_session_states(session_id)
            return "modo_acolhida", None, state

        c_match = curriculum_matcher.match(
            raw_topic,
            user_grade=state.get("grade_level"),
            session_discipline=state.get("discipline")
        )
        if c_match.is_match:
            if c_match.is_broad:
                state["pending_disambiguation"] = c_match.canonical_topic
                state["disambiguation_options"] = c_match.options
                state["clean_names"] = c_match.clean_names
                state["disambiguation_entries"] = c_match.entries
                state["disambiguation_depth"] = 1
                state["disambiguation_reason"] = "CATALOGO_AMPLO"
                state["current_mode"] = "modo_acolhida"
                save_session_states(session_id)
                return "modo_acolhida", None, state
            else:
                state["topic"] = c_match.canonical_topic
                if c_match.discipline and not state.get("discipline"):
                    state["discipline"] = c_match.discipline
                state["chapter_id"] = c_match.chapter_id
                state["ebook_path"] = c_match.ebook_path
                state["exercise_path"] = c_match.exercise_path
                if state.get("pending_track"):
                    chosen = state.pop("pending_track")
                    state["current_mode"] = chosen
                    state["just_selected_track"] = True
                    save_session_states(session_id)
                    return chosen, state["topic"], state
                else:
                    state["current_mode"] = "modo_menu"
                    save_session_states(session_id)
                    return "modo_menu", state["topic"], state

        # 5.1 FALLBACK: ÁRBITRO CURRICULAR SEMÂNTICO (LLM-First para dúvidas conceituais abertas, typos e questões abertas)
        analysis = await analyze_topic_curricular_rules(
            raw_topic,
            current_discipline=state.get("discipline"),
            user_grade=state.get("grade_level"),
        )

        # Pilar 5 (Camada 2 Semântica): Meta-pergunta sobre o acervo nunca trava em capítulo falso
        if analysis.get("tipo_entrada") == "META_PERGUNTA":
            state["meta_question_pending"] = True
            state["current_mode"] = "modo_acolhida"
            save_session_states(session_id)
            return "modo_acolhida", None, state

        # Se a LLM identificou a disciplina com clareza e o estado da sessão ainda não tem, atualiza automaticamente
        disc_id = analysis.get("disciplina_identificada")
        norm_disc = strip_accents(disc_id) if disc_id else None
        norm_supported = {strip_accents(d) for d in SUPPORTED_DISCIPLINES}

        # GUARDRAIL SISTÊMICO: Disciplina fora do acervo oficial ou Tema Não Escolar
        norm_non_supported = {strip_accents(d) for d in NON_SUPPORTED_DISCIPLINES}
        if norm_disc and (norm_disc in norm_non_supported or norm_disc in {"nao escolar", "entretenimento", "geral"}):
            state["topic"] = None
            state["pending_disambiguation"] = None
            state["disambiguation_options"] = None
            state["clean_names"] = None
            state["disambiguation_entries"] = None
            state["discipline"] = None
            state["out_of_scope_discipline"] = "Não Escolar" if norm_disc in {"nao escolar", "entretenimento", "geral"} else SUBJECT_DISPLAY_MAP.get(norm_disc, disc_id)
            state["current_mode"] = "modo_acolhida"
            save_session_states(session_id)
            return "modo_acolhida", None, state
        elif analysis.get("fora_do_escopo"):
            state["topic"] = None
            state["pending_disambiguation"] = None
            state["disambiguation_options"] = None
            state["clean_names"] = None
            state["disambiguation_entries"] = None
            state["discipline"] = None
            state["out_of_scope_discipline"] = "Não Escolar"
            state["current_mode"] = "modo_acolhida"
            save_session_states(session_id)
            return "modo_acolhida", None, state

        # Se a disciplina identificada for suportada:
        if disc_id and norm_disc in norm_supported and not state.get("discipline"):
            state["discipline"] = disc_id

        # Pilar 5 (Camada 2 Semântica): Questão aberta sem alternativas -> roteia direto para Trilha 1 (Tirar Dúvidas)!
        if analysis.get("tipo_entrada") == "QUESTAO_PARA_RESOLVER":
            _q_topic = (analysis.get("tema_formatado") or raw_topic[:50]).strip()
            state["topic"] = (_q_topic[0].upper() + _q_topic[1:]) if _q_topic else "Questão Enviada"
            c_q = curriculum_matcher.match(state["topic"], user_grade=state.get("grade_level"), session_discipline=state.get("discipline"))
            if c_q.is_match and not c_q.is_broad:
                state["chapter_id"] = c_q.chapter_id
                state["ebook_path"] = c_q.ebook_path
                state["exercise_path"] = c_q.exercise_path
            state["current_mode"] = "modo_tira_duvidas"
            state["pending_track"] = None
            save_session_states(session_id)
            return "modo_tira_duvidas", state["topic"], state

        # Se o LLM corrigiu um typo para um tema amplo presente no cache, força a desambiguação!
        norm_formatted = strip_accents(analysis.get("tema_formatado") or "").strip()
        if not analysis.get("desambiguar") and norm_formatted in SEMANTIC_TOPIC_CACHE and SEMANTIC_TOPIC_CACHE[norm_formatted].get("desambiguar"):
            analysis = SEMANTIC_TOPIC_CACHE[norm_formatted]

        if analysis.get("desambiguar"):
            state["pending_disambiguation"] = analysis.get("tema_raiz") or raw_topic.capitalize()
            state["disambiguation_options"] = analysis.get("opcoes")
            state["clean_names"] = analysis.get("clean_names")
            state["disambiguation_entries"] = None
            state["disambiguation_depth"] = 1
            state["disambiguation_reason"] = analysis.get("motivo") or "REGRA_2"
            state["current_mode"] = "modo_acolhida"
            save_session_states(session_id)
            return "modo_acolhida", None, state

        # GUARDRAIL INVIOLÁVEL: Nome de disciplina isolada NUNCA pode virar state["topic"]!
        if norm_formatted and match_discipline_fuzzy(norm_formatted):
            matched_d = match_discipline_fuzzy(norm_formatted)
            norm_supported_d = {strip_accents(d) for d in SUPPORTED_DISCIPLINES}
            state["topic"] = None
            if matched_d not in norm_supported_d:
                state["discipline"] = None
                state["out_of_scope_discipline"] = SUBJECT_DISPLAY_MAP.get(matched_d, matched_d.capitalize())
            else:
                state["discipline"] = SUBJECT_DISPLAY_MAP.get(matched_d, matched_d.capitalize())
            state["current_mode"] = "modo_acolhida"
            save_session_states(session_id)
            return "modo_acolhida", None, state

        _raw_tname = (analysis.get("tema_formatado") or raw_topic[:40]).strip()
        state["topic"] = (_raw_tname[0].upper() + _raw_tname[1:]) if _raw_tname else raw_topic[:40]
        # Tenta vincular o tema corrigido pelo LLM (ex: typo "antropodes" -> "Artrópodes") ao catálogo oficial!
        c_llm_link = curriculum_matcher.match(state["topic"], user_grade=state.get("grade_level"), session_discipline=state.get("discipline"))
        if c_llm_link.is_match and not c_llm_link.is_broad:
            state["chapter_id"] = c_llm_link.chapter_id
            state["ebook_path"] = c_llm_link.ebook_path
            state["exercise_path"] = c_llm_link.exercise_path
            if c_llm_link.discipline and not state.get("discipline"):
                state["discipline"] = c_llm_link.discipline
        
        # Se ele já tinha pré-selecionado uma trilha (ex: apertou 1 antes de dizer o tema)
        if state["pending_track"]:
            chosen = state["pending_track"]
            state["current_mode"] = chosen
            state["pending_track"] = None
            save_session_states()
            return chosen, state["topic"], state
        else:
            # Não escolheu trilha: mostra o menu completo com o tema real!
            state["current_mode"] = "modo_menu"
            save_session_states()
            return "modo_menu", state["topic"], state

    # 6. Se o tema já está definido e a mensagem é texto livre (conversa dentro da trilha)
    if state["current_mode"] in {"modo_aprender", "modo_praticar", "modo_revisar", "modo_resumir", "modo_resolve_questao", "modo_tira_duvidas"}:
        return state["current_mode"], state["topic"], state

    # 6.1 Em modo_menu, se o aluno pedir refinamento de subfoco dentro do capítulo atual
    # (ex: "quero apenas fuso horário", "só sobre projeções", "foco em escalas"), registra sub_focus e acusa recebimento (zero DUP_AI!)
    if state["current_mode"] == "modo_menu" and state.get("topic") and current_message.strip():
        m_sub = re.match(
            r"^(?:eu\s+)?(?:quero|prefiro|preciso|vamos|gostaria(?:\s+de)?|pode\s+ser)\s+(?:ver\s+|estudar\s+|focar\s+em\s+)?(?:apenas|so|só|somente|so\s+sobre|só\s+sobre)\s+(.+)$|"
            r"^(?:apenas|so|só|somente|foco\s+em|focar\s+em)\s+(.+)$",
            msg_clean,
            flags=re.IGNORECASE,
        )
        if m_sub:
            raw_focus = (m_sub.group(1) or m_sub.group(2) or "").strip(" .,;!?")
            if raw_focus and len(raw_focus) >= 3:
                state["sub_focus"] = raw_focus
                state["sub_focus_just_set"] = True
                save_session_states(session_id)

    # Caso padrão
    return "modo_menu", state["topic"], state

def get_system_prompt_for_mode(mode: str) -> str:
    # Arquitetura modular oficial homologada (Base Persona + Sub-prompt do Modo Ativo):
    if os.path.exists(BASE_PERSONA_FILE):
        mode_file = os.path.join(MODES_DIR, f"{mode}.md")
        if os.path.exists(mode_file):
            with open(BASE_PERSONA_FILE, "r", encoding="utf-8") as f:
                base_persona = f.read()
            with open(mode_file, "r", encoding="utf-8") as f:
                mode_instructions = f.read()
            return f"{base_persona}\n\n---\n\n{mode_instructions}"
            
    # Fallback para o System Prompt Oficial Consolidado v2.0.0 (prompt_prod.md)
    with open(PROMPT_FILE, "r", encoding="utf-8") as f:
        return f.read()

def get_system_prompt():
    return get_system_prompt_for_mode("modo_menu")

print("[PROD] Mob.me AI Tutor v2.0.0 (Codinome: 'Mob.me 6 Trilhas') inicializada com sucesso.")



from tenacity import retry, stop_after_attempt, wait_exponential_jitter

# Decorator para chamadas de API externas (Google/Gemini) com Jitter Orgânico
api_retry = retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential_jitter(initial=1, max=10),
    reraise=True
)

@api_retry
async def call_with_retry_async(func, *args, **kwargs):
    """Executa uma função com retry e jitter exponencial (usando Tenacity)"""
    return await func(*args, **kwargs)

@api_retry
async def extract_text_from_image(image_base64: str) -> str:
    """Extrai informações da imagem e transcreve para texto seguindo diretrizes universais (com fallback DeepInfra Qwen-VL)."""
    prompt = """Você é um Transcritor Visual Universal de alta precisão. Seu papel é traduzir tudo o que existe nesta imagem para texto, para que outra IA (que não tem visão) possa resolvê-la. Não responda à pergunta, apenas extraia os dados seguindo estas regras:
1. Textos: Transcreva fielmente todos os textos, enunciados e alternativas visíveis.
2. Matemática, Química e Física (e outras matérias de cálculo também): Formate qualquer fórmula, equação, composto ou grandeza usando sintaxe MathJax/LaTeX rigorosa (ex: $H_2O$ ou $x^2$).
3. Ciências da Natureza e Geografia: Se houver esquemas anatômicos, mapas, gráficos ou biomas, faça uma descrição literal e minuciosa do que está desenhado e para onde as setas apontam.
4. Humanas: Se for uma foto histórica, charge ou pintura, descreva os elementos visuais, personagens e o layout.
5. Tabelas: Converta tabelas para formato Markdown.
Lembre-se: não resolva o problema, apenas descreva visualmente e transcreva o texto."""

    clean_b64 = image_base64.split(",", 1)[1] if "," in image_base64 else image_base64
    data_url = f"data:image/png;base64,{clean_b64}"

    # 1. Tentativa Primária com Gemini
    try:
        model = genai.GenerativeModel("gemini-2.5-flash", generation_config={"temperature": 0.0})
        parts = [
            {"inline_data": {"mime_type": "image/jpeg", "data": clean_b64}},
            {"text": prompt}
        ]
        response = await model.generate_content_async(parts)
        if response and response.text:
            return response.text.strip()
    except Exception as e_gemini:
        print(f"Aviso: Gemini Vision indisponível ({e_gemini}). Acionando fallback DeepInfra Qwen-VL...")

    # 2. Fallback Resiliente via DeepInfra Qwen-VL
    if deepinfra_client:
        try:
            resp = await deepinfra_client.chat.completions.create(
                model="Qwen/Qwen3-VL-30B-A3B-Instruct",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {"type": "image_url", "image_url": {"url": data_url}}
                        ]
                    }
                ],
                max_tokens=1000,
                temperature=0.0
            )
            return resp.choices[0].message.content.strip()
        except Exception as e_di:
            print(f"Erro no fallback DeepInfra Vision: {e_di}")

    return "[Imagem Anexada: Não foi possível transcrever os dados visuais automaticamente. Por favor, envie uma foto mais nítida ou digite o enunciado da questão.]"

async def update_long_term_memory(user_id: str, db_history: list):
    """Roda em background para analisar o histórico e atualizar o perfil do aluno no banco."""
    try:
        # Pega apenas as últimas 10 mensagens para não gastar muitos tokens
        recent_history = db_history[-10:]
        transcript = "\n".join([f"{msg['role']}: {msg['content']}" for msg in recent_history])

        prompt = f"""Analise este trecho recente de conversa entre um aluno e um tutor de IA:
{transcript}

Extraia as principais dificuldades do aluno, suas preferências de aprendizado e qualquer detalhe pessoal relevante (ex: gosta de futebol, está com dificuldade em frações, aprende melhor com exemplos práticos).
Gere um resumo em 1 ou 2 parágrafos curtos. Se não houver nada de novo, resuma o que já se sabe."""

        model = genai.GenerativeModel("gemini-2.5-flash")
        
        # Chamada com Retry!
        response = await call_with_retry_async(model.generate_content_async, prompt)
        new_memory = response.text.strip()

        # Atualiza no banco
        await supabase_client.table("users").update({"long_term_memory": new_memory}).eq("id", user_id).execute()
        print(f"Memória de longo prazo atualizada para usuário {user_id}")
    except Exception as e:
        print(f"Erro ao atualizar memória de longo prazo: {e}")

async def generate_title_bg(session_id: str, first_message: str):
    try:
        if deepinfra_client:
            prompt = f"Crie um t?tulo extremamente curto (2 a 4 palavras no m?ximo) que resuma a inten??o desta mensagem do aluno: '{first_message}'. Retorne APENAS o t?tulo, sem aspas, sem formata??o e sem explica??es."
            resp = await deepinfra_client.chat.completions.create(
                model="deepseek-ai/DeepSeek-V4-Flash-0731",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=20,
                temperature=0.3
            )
            new_title = resp.choices[0].message.content.strip().replace('"', '').replace('*', '').replace('#', '')
            await update_session_title(supabase_client, session_id, new_title)
            print(f"T?tulo da sess?o {session_id} atualizado para: {new_title}")
        else:
            model = genai.GenerativeModel("gemini-2.5-flash")
            prompt = f"Crie um t?tulo extremamente curto (2 a 4 palavras no m?ximo) que resuma a inten??o desta mensagem do aluno: '{first_message}'. Retorne APENAS o t?tulo, sem aspas, sem formata??o e sem explica??es."
            response = await call_with_retry_async(model.generate_content_async, prompt)
            new_title = response.text.strip().replace('"', '').replace('*', '').replace('#', '')
            await update_session_title(supabase_client, session_id, new_title)
            print(f"T?tulo da sess?o {session_id} atualizado para: {new_title}")
    except Exception as e:
        print(f"Erro ao gerar t?tulo da sess?o: {e}")

@app.get("/")
async def read_root():
    return {"status": "Mob.me Backend is running (Pure Async)!"}

@app.get("/api/audits/latest")
async def get_latest_audit():
    audit_dirs = ["/app/auditorias", "scratch/auditorias"]
    for d in audit_dirs:
        latest_file = os.path.join(d, "latest.json")
        if os.path.exists(latest_file):
            try:
                with open(latest_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
    return {"status": "no_audits_found", "message": "Nenhum dossiê de auditoria gerado ainda."}

@app.get("/api/audits/summary")
async def get_audit_summary():
    audit_dirs = ["/app/auditorias", "scratch/auditorias"]
    for d in audit_dirs:
        latest_md = os.path.join(d, "latest.md")
        if os.path.exists(latest_md):
            try:
                with open(latest_md, "r", encoding="utf-8") as f:
                    return Response(content=f.read(), media_type="text/markdown")
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
    return Response(content="# Nenhum dossiê disponível ainda", media_type="text/markdown")

@app.get("/api/sessions/{user_id}")
async def get_sessions(user_id: str):
    sessions = await get_user_sessions(supabase_client, user_id)
    return {"sessions": sessions}

@app.get("/api/chat/{session_id}")
async def get_chat_history_endpoint(session_id: str):
    history = await get_session_history(supabase_client, session_id)
    for msg in history:
        msg.pop("image_base64", None)
    return {"history": history}

@app.put("/api/sessions/{session_id}/title")
async def update_title_endpoint(session_id: str, data: TitleUpdate):
    await update_session_title(supabase_client, session_id, data.title)
    return {"status": "success", "title": data.title}

@app.post("/api/admin/reload-subjects")
async def reload_subjects_endpoint():
    await load_available_subjects()
    return {"status": "success", "message": "Matérias recarregadas na memória da API."}


@app.post("/api/admin/reload-catalog")
async def reload_catalog_endpoint():
    """
    Pilar 3 (Atualização em 1s sem rebuild Docker):
    Limpa o cache LRU de conteúdos e recarrega o catálogo curricular (Supabase ou disco local).
    """
    content_repo.clear_cache()
    RAG_CACHE.clear()
    reloaded_from = "local_json"
    if supabase_client is not None:
        try:
            resp = await supabase_client.table("curriculum_chapters").select(
                "chapter_id, discipline, grade, canonical_topic, h1_title, keywords, tokens, ebook_path, exercise_path"
            ).execute()
            if resp.data:
                entries = [
                    {
                        "id": r["chapter_id"],
                        "discipline": r.get("discipline", ""),
                        "grade": r.get("grade"),
                        "canonical_topic": r.get("canonical_topic", ""),
                        "h1_title": r.get("h1_title") or r.get("canonical_topic", ""),
                        "keywords": r.get("keywords") or [],
                        "tokens": r.get("tokens") or [],
                        "ebook_path": r.get("ebook_path"),
                        "exercise_path": r.get("exercise_path"),
                    }
                    for r in resp.data
                ]
                curriculum_matcher.load_catalog(entries)
                reloaded_from = f"supabase ({len(entries)} capítulos)"
        except Exception as e:
            print(f"Aviso reload-catalog via Supabase (usando fallback local): {e}")
    if reloaded_from == "local_json":
        curriculum_matcher.load_catalog()
    return {"status": "success", "source": reloaded_from, "total_chapters": len(curriculum_matcher.catalog)}

@app.post("/api/feedback")
async def receive_feedback(report: FeedbackReport):
    """
    Recebe relatos de erros e sugestões dos usuários da Mob.me.
    Persiste localmente em services/mobme-api/data/feedback_reports.json
    e no Supabase na tabela public.feedback_reports (se disponível).
    """
    record = {
        "id": str(uuid.uuid4()),
        "type": report.type,
        "category": report.category,
        "description": report.description,
        "user_id": report.user_id,
        "user_name": report.user_name,
        "user_email": report.user_email,
        "session_id": report.session_id,
        "last_message": report.last_message,
        "metadata": report.metadata or {},
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "status": "pending"
    }

    # 1. Persistência em arquivo JSON local garantida (nunca perde dados)
    try:
        data_dir = os.path.join(os.path.dirname(__file__), "data")
        os.makedirs(data_dir, exist_ok=True)
        feedback_file = os.path.join(data_dir, "feedback_reports.json")
        existing_reports = []
        if os.path.exists(feedback_file):
            try:
                with open(feedback_file, "r", encoding="utf-8") as f:
                    existing_reports = json.load(f)
            except Exception:
                existing_reports = []
        existing_reports.append(record)
        with open(feedback_file, "w", encoding="utf-8") as f:
            json.dump(existing_reports, f, ensure_ascii=False, indent=2)
        print(f"📝 [FEEDBACK] Relato registrado localmente ({record['type']}: {record['category']})")
    except Exception as e:
        print(f"⚠️ Erro ao salvar feedback em arquivo local: {e}")

    # 2. Persistência no Supabase (se disponível)
    if supabase_client:
        try:
            db_payload = {
                "id": record["id"],
                "type": record["type"],
                "category": record["category"],
                "description": record["description"],
                "user_name": record["user_name"],
                "user_email": record["user_email"],
                "metadata": {
                    **(record["metadata"]),
                    "last_message": record["last_message"]
                },
                "status": record["status"]
            }
            if record["user_id"] and record["user_id"] != "00000000-0000-0000-0000-000000000001":
                db_payload["user_id"] = record["user_id"]
            if record["session_id"]:
                db_payload["session_id"] = record["session_id"]

            await supabase_client.table("feedback_reports").insert(db_payload).execute()
            print(f"✅ [FEEDBACK] Relato salvo no Supabase com sucesso!")
        except Exception as db_err:
            print(f"ℹ️ [FEEDBACK] Supabase table feedback_reports não disponível ou ignorada: {db_err}")

    return {"success": True, "message": "Feedback recebido com sucesso!", "id": record["id"]}

# =====================================================================
# MOTOR DETERMINÍSTICO DE EXERCÍCIOS (TRILHA PRATICAR - TOLERÂNCIA ZERO)
# =====================================================================

def parse_student_answer(msg: str) -> str:
    """
    Extrai deterministicamente a letra escolhida pelo estudante (A, B, C, D, E)
    ou converte opções numéricas (1=A .. 5=E). Retorna string vazia se for dúvida/frase livre.
    """
    if not msg:
        return ""
    clean = strip_accents(msg.strip().lower())

    # 1. Letra isolada (ex: "a", "b)", "(c)", "d.")
    m_iso = re.fullmatch(r"[\(\[]?([a-e])[\)\]\.]?", clean)
    if m_iso:
        return m_iso.group(1).upper()

    # 2. Posição numérica 1 a 5 isolada
    num_map = {"1": "A", "2": "B", "3": "C", "4": "D", "5": "E"}
    if clean in num_map:
        return num_map[clean]

    # 3. Padrões explícitos de resposta (jamais captura 'a' ou 'e' no meio de frases como 'nao entendi a questao')
    m_expl = re.search(
        r"^(?:acho\s+que\s+(?:e\s+)?|e\s+a\s+|resposta\s*[:=]?\s*)?(?:letra|opcao|alternativa)\s*[\(\[]?([a-e])[\)\]\.]?(?:\s|$)",
        clean,
    )
    if m_expl:
        return m_expl.group(1).upper()

    return ""


def extract_doc_discipline(path_str: str) -> str | None:
    """Extrai a disciplina canônica a partir do caminho do arquivo (cobre todas as disciplinas oficiais)."""
    if not path_str:
        return None
    p = strip_accents(path_str.lower())
    for d in [
        "fisica", "quimica", "matematica", "ciencias", "historia", "geografia",
        "calculo", "biologia", "filosofia", "sociologia",
    ]:
        if f"/{d}/" in p or f"\\{d}\\" in p or f"-{d}-" in p or p.startswith(f"{d}/") or f"_{d}_" in p:
            return d
    if "/lingua-portuguesa/" in p or "\\lingua-portuguesa\\" in p or "-lingua-portuguesa-" in p or "portugues" in p:
        return "lingua portuguesa"
    return None


async def resolve_exercise_file_for_topic(topic: str, user_grade: str | None = None, session_discipline: str | None = None) -> tuple[str | None, str | None]:
    """
    Localiza fisicamente o arquivo -exercicios.md mais adequado no repositório,
    com matching determinístico léxico por capítulo e foco no acervo homologado.
    """
    global deepinfra_client, supabase_client
    if not topic:
        return None, None

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    content_dir = os.path.join(project_root, "content")
    if os.path.isdir("/app/content"):
        project_root = "/app"
        content_dir = "/app/content"
    elif os.path.isdir("/content"):
        project_root = "/"
        content_dir = "/content"

    # 0. RESOLUÇÃO DIRETA VIA CATÁLOGO CURRICULAR HOMOLOGADO (Ground Truth <1ms)
    c_res = curriculum_matcher.match(topic, user_grade=user_grade, session_discipline=session_discipline)
    if c_res.is_match and c_res.exercise_path:
        cand_path = c_res.exercise_path
        if not os.path.exists(cand_path):
            if "content/" in cand_path:
                rel_part = cand_path.split("content/", 1)[1]
                cand_path = os.path.join(content_dir, rel_part).replace("\\", "/")
        if os.path.exists(cand_path):
            rel_p = os.path.relpath(cand_path, project_root).replace("\\", "/")
            return cand_path, rel_p

    # 1. BUSCA DETERMINÍSTICA DIRETA NO ACERVO FÍSICO (Zero Latência & Zero Risco de Colisão Vetorial)
    topic_clean = strip_accents(topic.lower())
    t_words = [w for w in re.findall(r'[a-z0-9]+', topic_clean) if len(w) > 1 and w not in ["de", "da", "do", "em", "para", "com", "sobre", "ajuda", "estudar"]]
    if any(w in topic_clean for w in ["quadratica", "2 grau", "2º grau", "2o grau", "segundo grau"]):
        if "funcao" in topic_clean or "funções" in topic_clean:
            t_words = ["funcao", "quadratica"]
        elif "equac" in topic_clean:
            t_words = ["equacoes", "quadraticas"]
    elif any(w in topic_clean for w in ["afim", "1 grau", "1º grau", "1o grau", "primeiro grau"]):
        t_words = ["funcao", "afim"]

    if os.path.isdir(content_dir) and t_words:
        best_local_file = None
        best_local_score = -1
        norm_disc = strip_accents(session_discipline.lower()) if session_discipline else None
        
        for dirpath, _, filenames in os.walk(content_dir):
            for fname in filenames:
                if fname.endswith("-exercicios.md"):
                    full_p = os.path.join(dirpath, fname).replace("\\", "/")
                    p_lower = strip_accents(full_p.lower())
                    
                    if norm_disc and norm_disc not in p_lower:
                        continue
                    if "quadratica" in t_words and "afim" in p_lower:
                        continue
                    if "afim" in t_words and "quadratica" in p_lower:
                        continue
                        
                    matches = sum(1 for w in t_words if w in p_lower)
                    score = 0
                    if matches == len(t_words):
                        score += 100
                    elif matches > 0:
                        score += matches * 20
                        
                    if user_grade:
                        ug = user_grade.lower()
                        if ("médio" in ug or "medio" in ug or "série" in ug or "serie" in ug) and "medio" in p_lower:
                            score += 30
                        elif "9" in ug and "9-ano" in p_lower:
                            score += 30
                            
                    if score > best_local_score:
                        best_local_score = score
                        best_local_file = full_p
                        
        if best_local_file and best_local_score >= 100:
            rel_p = os.path.relpath(best_local_file, project_root).replace("\\", "/")
            return best_local_file, rel_p

    # 2. BUSCA VETORIAL NO SUPABASE (Caso a busca direta não encontre com score suficiente)
    if deepinfra_client is None:
        deepinfra_client = AsyncOpenAI(
            api_key=os.getenv("DEEPINFRA_API_TOKEN", ""),
            base_url="https://api.deepinfra.com/v1/openai"
        )
    if supabase_client is None:
        supabase_client = await create_async_client(SUPABASE_URL, SUPABASE_KEY)
        
    search_query = f"E-book Teoria: {topic}"
    try:
        embed_resp = await asyncio.wait_for(
            deepinfra_client.embeddings.create(
                input=search_query,
                model="BAAI/bge-m3"
            ),
            timeout=5.0
        )
        query_embedding = embed_resp.data[0].embedding
        
        response = await asyncio.wait_for(
            supabase_client.rpc(
                "match_documents",
                {"query_embedding": query_embedding, "match_count": 10}
            ).execute(),
            timeout=5.0
        )
        docs_data = response.data or []
    except Exception as e:
        print(f"Erro na busca vetorial de exercícios: {e}")
        docs_data = []

    topic_clean = strip_accents(topic.lower())
    is_quadratica = any(term in topic_clean for term in ["segundo grau", "2 grau", "2º grau", "2o grau", "quadratica", "quadrática", "parabola", "bhaskara"])
    is_afim = any(term in topic_clean for term in ["primeiro grau", "1 grau", "1º grau", "1o grau", "afim", "linear"])

    # Hard-Guardrail Determinístico: descarta imediatamente documentos em conflito direto
    if is_quadratica:
        docs_data = [d for d in docs_data if not any(term in d.get("metadata", {}).get("source", "").lower() for term in ["funcao-afim", "cap-12-funcao-afim"])]
    elif is_afim:
        docs_data = [d for d in docs_data if not any(term in d.get("metadata", {}).get("source", "").lower() for term in ["funcao-quadratica", "cap-13-funcao-quadratica"])]

    # Scoring Combinado: Especificidade Léxica do Tópico + Série do Estudante (Grade-Aware)
    def combined_topic_grade_score(doc):
        src = doc.get("metadata", {}).get("source", "").lower()
        score = 0
        # 1. Boost léxico de alta prioridade para o capítulo correto
        if is_quadratica:
            if "funcao" in topic_clean and ("cap-13-funcao-quadratica" in src or "funcao-quadratica" in src):
                score += 100
            elif "equac" in topic_clean and ("cap-10-equacoes-quadraticas" in src or "equacoes-quadraticas" in src):
                score += 80
            elif "cap-13-funcao-quadratica" in src or "funcao-quadratica" in src:
                score += 90
            elif "equacoes-segundo-grau" in src or "segundo-grau" in src:
                score += 50
        elif is_afim:
            if "cap-12-funcao-afim" in src or "funcao-afim" in src:
                score += 100
                
        # 2. Calibração Curricular por Série
        if user_grade and user_grade != "Não informada":
            ug_lower = user_grade.lower()
            if "9" in ug_lower and "9-ano" in src:
                score += 10
            elif "8" in ug_lower and "8-ano" in src:
                score += 10
            elif "7" in ug_lower and "7-ano" in src:
                score += 10
            elif "6" in ug_lower and "6-ano" in src:
                score += 10
            elif "5" in ug_lower and "5-ano" in src:
                score += 10
            elif ("médio" in ug_lower or "medio" in ug_lower or "série" in ug_lower or "serie" in ug_lower) and "medio" in src:
                score += 10
        return score

    docs_data = sorted(docs_data, key=combined_topic_grade_score, reverse=True)

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    if os.path.isdir("/app/content"):
        project_root = "/app"
    elif os.path.isdir("/content"):
        project_root = "/"

    norm_target_disc = strip_accents(session_discipline.lower()) if session_discipline else None
    if norm_target_disc in ["lingua-portuguesa", "portugues", "portuguesa"]:
        norm_target_disc = "lingua portuguesa" 
    elif norm_target_disc in ["calculo 1", "calculo-1", "calculo i"]:
        norm_target_disc = "calculo"

    for d in docs_data:
        src = d.get("metadata", {}).get("source", "")
        if not src:
            continue

        doc_disc = extract_doc_discipline(src)
        # RAG_DISCIPLINA_CRUZADA GUARD: Nunca aceita documento de disciplina diferente da sessão
        if norm_target_disc and doc_disc and doc_disc != norm_target_disc:
            continue

        # GRADE LEVEL GUARD: Nunca aceita Fundamental 1 para estudantes do Ensino Médio
        if user_grade:
            ug_low = user_grade.lower()
            if ("médio" in ug_low or "medio" in ug_low or "série" in ug_low or "serie" in ug_low) and "fundamental-1" in src.lower():
                continue

        ex_src = src if src.endswith("-exercicios.md") else (src[:-3] + "-exercicios.md" if src.endswith(".md") else "")
        clean_rel = ex_src.replace("../../", "")
        candidate_paths = [os.path.join(project_root, clean_rel), ex_src, clean_rel, os.path.join("..", "..", clean_rel)]
        
        top_dir_rel = os.path.dirname(src.replace("../../", ""))
        abs_top_dir = os.path.join(project_root, top_dir_rel)
        dirs_to_check = [abs_top_dir, os.path.dirname(abs_top_dir)]
        for pdir in dirs_to_check:
            if os.path.isdir(pdir):
                for fname in os.listdir(pdir):
                    if fname.endswith("-exercicios.md"):
                        candidate_paths.append(os.path.join(pdir, fname))
                    
        for candidate in candidate_paths:
            if candidate and os.path.exists(candidate):
                cand_disc = extract_doc_discipline(candidate)
                if norm_target_disc and cand_disc and cand_disc != norm_target_disc:
                    continue
                return candidate, clean_rel
                
    return None, None

# Cache global de RAG para Request Coalescing (evita múltiplas requisições de embedding idênticas)
RAG_CACHE = {}

@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest, background_tasks: BackgroundTasks):
    t0 = time.time()
    if not request.user_id:
        raise HTTPException(status_code=400, detail="Usuário não autenticado. Faça login no portal.")

    try:
        # 1. Recuperar Usuário, Sessão e Histórico em Paralelo
        t_supa_start = time.time()
        
        is_new_session = not bool(request.session_id)
        
        async def fetch_session_and_history():
            sess_id, persisted_st = await get_or_create_session_with_state(supabase_client, request.user_id, request.session_id)
            history = await get_session_history(supabase_client, sess_id)
            return sess_id, history, persisted_st
            
        user_task = asyncio.create_task(get_or_create_user(supabase_client, request.user_id))
        session_history_task = asyncio.create_task(fetch_session_and_history())
        
        user, (current_session_id, db_history, persisted_state) = await asyncio.gather(user_task, session_history_task)
        
        print(f"[{time.time()-t_supa_start:.2f}s] Supabase User/Session/History Paralelo")

        # Se for uma sessão recém criada, dispara a background task para gerar o título
        if is_new_session:
            background_tasks.add_task(generate_title_bg, current_session_id, request.message)

        has_image = bool(request.image_base64)
        extracted_text = ""
        base_user_message = request.message

        # PIPELINE HÍBRIDO: Extrai o texto da imagem ANTES de salvar no banco
        if has_image:
            print("Extrapolando imagem para texto via Gemini-2.5-Flash (Vision Frontline)...")
            try:
                extracted_text = await extract_text_from_image(request.image_base64)
                base_user_message = f"[Imagem Anexada e Descrita pela IA Visual]:\n{extracted_text}\n\n{request.message}"
            except Exception as e:
                print(f"Erro na extração visual: {e}")
                
                # Resposta de contingência elegante quando o Google bloquear a imagem por falso positivo
                
                async def fallback_stream():
                    yield f"data: {json.dumps({'session_id': current_session_id})}\n\n"
                    fallback_msg = "Puxa, o meu filtro de segurança bloqueou essa imagem sem querer. Você pode me mandar outra foto ou apenas digitar a sua dúvida?"
                    yield f"data: {json.dumps({'chunk': fallback_msg})}\n\n"
                    
                    # Salva o histórico para manter a consistência da conversa
                    opt1 = add_to_transient_cache(current_session_id, "user", request.message, None)
                    asyncio.create_task(save_message(supabase_client, current_session_id, "user", request.message, None, opt1))
                    
                    opt2 = add_to_transient_cache(current_session_id, "ai", fallback_msg, None)
                    asyncio.create_task(save_message(supabase_client, current_session_id, "ai", fallback_msg, None, opt2))
                    
                    yield "data: [DONE]\n\n"
                    
                return StreamingResponse(fallback_stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache, no-transform", "Connection": "keep-alive", "X-Accel-Buffering": "no"})

        # 2. Salvar a mensagem (agora APENAS TEXTO, sem o base64 para evitar inchaço e amnésia)
        opt_msg_user = add_to_transient_cache(current_session_id, "user", base_user_message, None)
        background_tasks.add_task(save_message, supabase_client, current_session_id, "user", base_user_message, None, opt_msg_user)

        # 3. Detectar o Modo de Operação Ativo, Atualizar Máquina de Estados e Carregar o Prompt Especialista
        user_grade_profile = user.get("grade_level") if isinstance(user, dict) else None
        active_mode, current_topic, session_state = await resolve_active_mode_and_topic(
            current_session_id,
            db_history,
            request.message,
            has_image=has_image,
            extracted_text=extracted_text,
            persisted_state=persisted_state,
            user_grade=user_grade_profile,
        )
        if user_grade_profile and not session_state.get("grade_level"):
            session_state["grade_level"] = user_grade_profile
        print(f"[{current_session_id[:8]}] Modo Ativo: [{active_mode}] | Tema: [{current_topic}] | ChapterID: [{session_state.get('chapter_id')}] | Trilha Pendente: [{session_state.get('pending_track')}]")

        # RESPOSTA INSTANTÂNEA PARA META-PERGUNTAS SOBRE O ACERVO (Pilar 5: nunca trava em capítulo falso!)
        if active_mode == "modo_acolhida" and session_state.pop("meta_question_pending", False):
            save_session_states(current_session_id)
            active_list_str = ", ".join(AVAILABLE_SUBJECTS_LIST)
            meta_msg = (
                f"No momento, posso te ajudar com conteúdos, explicações e listas de exercícios das seguintes matérias:\n\n"
                f"**{active_list_str}**\n\n"
                f"Qual matéria ou assunto específico você quer estudar agora?"
            )
            async def direct_meta_stream():
                yield f"data: {json.dumps({'session_id': current_session_id})}\n\n"
                yield f"data: {json.dumps({'chunk': meta_msg})}\n\n"
                opt_ai = add_to_transient_cache(current_session_id, "ai", meta_msg, None)
                background_tasks.add_task(save_message, supabase_client, current_session_id, "ai", meta_msg, None, opt_ai)
                yield "data: [DONE]\n\n"
            return StreamingResponse(direct_meta_stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache, no-transform", "Connection": "keep-alive", "X-Accel-Buffering": "no"})
        
        # RESPOSTA INSTANTÂNEA PARA TEMAS FORA DO ESCOPO DA EDUCAMOB (Zero alucinação, sincronizada com available_subjects)
        if active_mode == "modo_acolhida" and session_state.get("out_of_scope_discipline"):
            disc_name = session_state.pop("out_of_scope_discipline")
            norm_disc_check = strip_accents(disc_name.lower()) if disc_name else ""
            norm_supp = {strip_accents(d.lower()) for d in SUPPORTED_DISCIPLINES}
            
            # Se a disciplina identificada for SUPORTADA, recupera graciosamente e não dá erro de fora do escopo!
            if norm_disc_check in norm_supp:
                session_state["discipline"] = SUBJECT_DISPLAY_MAP.get(norm_disc_check, disc_name)
                save_session_states()
                disc_disp = session_state["discipline"]
                disc_msg = f"Ótimo! Vamos focar em **{disc_disp}**! Qual conteúdo ou assunto específico você quer estudar hoje?"
                async def direct_disc_recovered_stream():
                    yield f"data: {json.dumps({'session_id': current_session_id})}\n\n"
                    yield f"data: {json.dumps({'chunk': disc_msg})}\n\n"
                    opt_ai = add_to_transient_cache(current_session_id, "ai", disc_msg, None)
                    background_tasks.add_task(save_message, supabase_client, current_session_id, "ai", disc_msg, None, opt_ai)
                    yield "data: [DONE]\n\n"
                return StreamingResponse(direct_disc_recovered_stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache, no-transform", "Connection": "keep-alive", "X-Accel-Buffering": "no"})

            save_session_states()
            active_list_str = ", ".join(AVAILABLE_SUBJECTS_LIST)
            # Resposta Humanizada de Professora Real (Zero Jargão de TI)
            disc_clean = (disc_name or "").strip().lower()
            if disc_clean in {"nao escolar", "não escolar", "entretenimento", "geral", "indefinida", "desconhecida", "outro", "outra", "none", "", "nao identificada", "não identificada"}:
                out_of_scope_msg = (
                    "Aqui na Mob.me nosso foco total é te ajudar com as matérias e tarefas da escola! 🎒\n\n"
                    f"Trabalhamos com conteúdos de **{active_list_str}**. "
                    "Qual assunto escolar você precisa estudar hoje?"
                )
            else:
                out_of_scope_msg = (
                    f"No momento, nossa tutoria ainda não atende a conteúdos de **{disc_name}**. 📚\n\n"
                    f"Apoio você nos estudos de **{active_list_str}**. "
                    "Que outro assunto escolar você gostaria de ver hoje?"
                )
            async def direct_out_of_scope_stream():
                yield f"data: {json.dumps({'session_id': current_session_id})}\n\n"
                yield f"data: {json.dumps({'chunk': out_of_scope_msg})}\n\n"
                opt_ai = add_to_transient_cache(current_session_id, "ai", out_of_scope_msg, None)
                background_tasks.add_task(save_message, supabase_client, current_session_id, "ai", out_of_scope_msg, None, opt_ai)
                background_tasks.add_task(save_session_state_db, supabase_client, current_session_id, dict(session_state))
                yield "data: [DONE]\n\n"
            return StreamingResponse(direct_out_of_scope_stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache, no-transform", "Connection": "keep-alive", "X-Accel-Buffering": "no"})

        # RESPOSTA INSTANTÂNEA QUANDO O ALUNO INFORMA APENAS A DISCIPLINA (Impede abrir menu para disciplina genérica)
        if active_mode == "modo_acolhida" and not current_topic and not session_state.get("pending_disambiguation") and session_state.get("discipline"):
            disc_chosen = session_state.get("discipline")
            disc_msg = f"Ótimo, vamos focar em **{disc_chosen}**! Qual assunto ou conteúdo específico de **{disc_chosen}** você quer aprender hoje?"
            async def direct_disc_acolhida_stream():
                yield f"data: {json.dumps({'session_id': current_session_id})}\n\n"
                yield f"data: {json.dumps({'chunk': disc_msg})}\n\n"
                opt_ai = add_to_transient_cache(current_session_id, "ai", disc_msg, None)
                background_tasks.add_task(save_message, supabase_client, current_session_id, "ai", disc_msg, None, opt_ai)
                background_tasks.add_task(save_session_state_db, supabase_client, current_session_id, dict(session_state))
                yield "data: [DONE]\n\n"
            return StreamingResponse(direct_disc_acolhida_stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache, no-transform", "Connection": "keep-alive", "X-Accel-Buffering": "no"})

        # RESPOSTA INSTANTÂNEA DE DESAMBIGUAÇÃO (Garante latência zero, 100% de precisão e empilhamento vertical correto antes do Super Menu)
        if active_mode == "modo_acolhida" and session_state.get("pending_disambiguation") and session_state.get("disambiguation_options"):
            opts = session_state.get("disambiguation_options")
            key_title = session_state.get("pending_disambiguation")
            
            formatted_opts = []
            for i, opt in enumerate(opts):
                num_badge = f"{i+1}️⃣"
                clean_opt = opt.strip()
                for b in ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "1.", "2.", "3.", "4.", "5."]:
                    if clean_opt.startswith(b):
                        clean_opt = clean_opt[len(b):].strip()
                formatted_opts.append(f"{num_badge} {clean_opt}")
            opts_str = "\n\n".join(formatted_opts)

            pending_track_notice = ""
            pending_track_code = session_state.get("pending_track")
            if pending_track_code:
                _track_names = {
                    "modo_tira_duvidas": "Tirar Dúvidas",
                    "modo_aprender": "Leia e Aprenda",
                    "modo_resumir": "Resumo",
                    "modo_revisar": "Flashcards",
                    "modo_praticar": "Lista de Exercícios",
                }
                _t_label = _track_names.get(pending_track_code, "a trilha escolhida")
                pending_track_notice = (
                    f"Anotado! Assim que você escolher o foco abaixo (digitando ou clicando no número **1**, **2**, etc.), "
                    f"já abrimos direto em **{_t_label}**.\n\n"
                )

            disambig_msg = (
                f"{pending_track_notice}"
                f"No nosso acervo, **{key_title}** é um tema amplo e com ramificações importantes.\n"
                f"Para garantir que você não perca tempo, em qual foco você quer se aprofundar hoje?\n\n"
                f"{opts_str}\n\n"
                f"Qual desses caminhos é o seu foco hoje?"
            )
            
            async def direct_disambig_stream():
                yield f"data: {json.dumps({'session_id': current_session_id})}\n\n"
                yield f"data: {json.dumps({'chunk': disambig_msg})}\n\n"
                opt_ai = add_to_transient_cache(current_session_id, "ai", disambig_msg, None)
                background_tasks.add_task(save_message, supabase_client, current_session_id, "ai", disambig_msg, None, opt_ai)
                background_tasks.add_task(save_session_state_db, supabase_client, current_session_id, dict(session_state))
                yield "data: [DONE]\n\n"
                
            return StreamingResponse(direct_disambig_stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache, no-transform", "Connection": "keep-alive", "X-Accel-Buffering": "no"})

        # RESPOSTA INSTANTÂNEA DO MENU CANÔNICO DE 6 TRILHAS (Latência 0ms, 100% de fidelidade às 6 opções e imune a re-desambiguação)
        if active_mode == "modo_menu" and current_topic and not has_image:
            holistic_prefix = ""
            if session_state.pop("holistic_chosen_notice", False):
                save_session_states(current_session_id)
                holistic_prefix = (
                    f"Perfeito! Para manter o estudo bem organizado (um assunto por conversa), vamos começar pela base: **{current_topic}**. "
                    f"Quando terminarmos esta etapa, basta abrir uma **+ Nova Conversa** no menu lateral para avançar para os próximos tópicos!\n\n"
                )
            sub_focus_prefix = ""
            if session_state.pop("sub_focus_just_set", False) and session_state.get("sub_focus"):
                save_session_states(current_session_id)
                sub_focus_prefix = (
                    f"Combinado! Vamos focar especificamente em **{session_state['sub_focus']}** dentro deste conteúdo.\n\n"
                )
            super_menu_msg = (
                f"{holistic_prefix}"
                f"{sub_focus_prefix}"
                f"Tema definido: **{current_topic}**. Como você prefere começar?\n\n"
                f"1. Tirar Dúvidas (texto/imagem) 💬\n\n"
                f"2. Leia e Aprenda 📚\n\n"
                f"3. Resumo 🧠\n\n"
                f"4. Flashcards 🃏\n\n"
                f"5. Lista de Exercícios 📝\n\n"
                f"6. Finalizar ⏸️\n\n"
                f"Qual caminho você prefere agora?"
            )
            async def direct_super_menu_stream():
                yield f"data: {json.dumps({'session_id': current_session_id})}\n\n"
                yield f"data: {json.dumps({'chunk': super_menu_msg})}\n\n"
                opt_ai = add_to_transient_cache(current_session_id, "ai", super_menu_msg, None)
                background_tasks.add_task(save_message, supabase_client, current_session_id, "ai", super_menu_msg, None, opt_ai)
                background_tasks.add_task(save_session_state_db, supabase_client, current_session_id, dict(session_state))
                yield "data: [DONE]\n\n"
            return StreamingResponse(direct_super_menu_stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache, no-transform", "Connection": "keep-alive", "X-Accel-Buffering": "no"})
        
        system_prompt_base = get_system_prompt_for_mode(active_mode)
        chosen_track_label = session_state.get("pending_track") or active_mode
        state_context = f"\n\n--- ESTADO DA SESSÃO ATUAL ---\nTema atual: {current_topic or 'NENHUM (Ainda não foi informado pelo aluno)'}\nDisciplina informada: {session_state.get('discipline') or 'Geral'}\nTrilha escolhida pelo estudante: {chosen_track_label}"
        if session_state.get("sub_focus"):
            state_context += f"\nSubfoco específico pedido pelo estudante dentro deste capítulo: {session_state['sub_focus']} (priorize este recorte!)"
        if active_mode in {"modo_tira_duvidas", "modo_resolve_questao"} and extracted_text:
            state_context += f"\nTranscrição/descrição da imagem enviada pelo estudante:\n{extracted_text}"

        if active_mode in {"modo_tira_duvidas", "modo_resolve_questao"} and session_state.get("paused_track"):
            paused_info = session_state.get("paused_track")
            p_mode = paused_info.get("mode")
            p_name = "Lista de Exercícios" if p_mode == "modo_praticar" else ("Leia e Aprenda" if p_mode == "modo_aprender" else "Flashcards")
            state_context += (
                f"\n\n--- INSTRUÇÃO HÍBRIDA DE RESOLUÇÃO DE IMAGEM EM TRILHA ATIVA ---\n"
                f"O estudante enviou uma imagem enquanto estava em andamento em {p_name} do tema '{current_topic}'.\n"
                f"1. Se a imagem contiver claramente o rascunho de cálculo ou a resolução do próprio aluno para a questão que estava na tela: valide a resolução com acolhimento e sobriedade empática, e continue a sequência pedagógica normalmente.\n"
                f"2. Se a imagem for uma dúvida ou questão nova, externa ou avulsa (de prova, livro ou tarefa): transcreva a dúvida/questão com clareza, explique ou resolva passo a passo com base no RAG destacando a resposta final, e ao terminar pergunte gentilmente: 'Quer voltar para onde estávamos em {p_name} ou prefere ver o menu?'."
            )
        
        msg_action_clean = request.message.strip().lower()
        llm_user_message = base_user_message
        is_resuming = session_state.pop("resuming_track", False)
        is_track_switch = session_state.pop("just_selected_track", False)

        # Preparação do Orquestrador Determinístico para a Trilha Praticar (Pilar 3 + Pilar 4 + Pilar 8)
        praticar_items = []
        if active_mode == "modo_praticar":
            round_data = session_state.get("praticar_round")
            round_meta = session_state.get("praticar_round_meta")
            need_reload_items = (
                is_track_switch
                or not round_data
                or round_data.get("topic") != current_topic
                or not round_data.get("items")
            )
            if need_reload_items:
                # 1. Caminho Primário Cloud-Native / Determinístico pelo chapter_id (< 1ms, zero vetor!)
                ch_id = session_state.get("chapter_id") or (round_meta.get("chapter_id") if isinstance(round_meta, dict) else None)
                ex_p = session_state.get("exercise_path") or (round_meta.get("file_path") if isinstance(round_meta, dict) else None)
                loaded_items, loaded_src = await content_repo.get_exercises(ch_id, ex_p, supabase_client)
                if not loaded_items:
                    ex_path, ex_rel = await resolve_exercise_file_for_topic(current_topic, user.get('grade_level'), session_state.get('discipline'))
                    if ex_path:
                        loaded_items, loaded_src = await content_repo.get_exercises(None, ex_path, supabase_client)
                        loaded_src = loaded_src or ex_rel
                        ex_p = ex_path
                if loaded_items:
                    praticar_items = loaded_items
                    prev_idx = 0
                    if not is_track_switch and isinstance(round_meta, dict) and round_meta.get("topic") == current_topic:
                        prev_idx = int(round_meta.get("current_index", 0))
                    session_state["praticar_round"] = {
                        "topic": current_topic,
                        "chapter_id": ch_id,
                        "items": praticar_items,
                        "source": loaded_src or "",
                        "file_path": ex_p or "",
                        "current_index": prev_idx,
                    }
                    save_session_states(current_session_id)
            else:
                praticar_items = round_data.get("items", [])

        if is_resuming:
            save_session_states()
            resumed_detail = ""
            if active_mode == "modo_praticar":
                for msg in reversed(db_history):
                    if msg.get("role") == "ai":
                        m_q = re.search(r"Quest[aã]o\s+(\d+)/15", msg.get("content", ""), re.IGNORECASE)
                        if m_q:
                            q_num = int(m_q.group(1))
                            d_lbl = "Fácil" if q_num <= 5 else ("Médio" if q_num <= 10 else "Difícil")
                            if praticar_items and 1 <= q_num <= len(praticar_items):
                                it_resumed = praticar_items[q_num - 1]
                                resumed_detail = (
                                    f" Reapresente imediatamente a '📝 Questão {q_num}/15 — {d_lbl}' que estava em aberto antes da pausa, transcrevendo exatamente:\n\n"
                                    f"{it_resumed['body']}\n\n"
                                    f"(Com as alternativas isoladas uma por linha usando \\n\\n, sem exibir o Menu de Trilhas)."
                                )
                            else:
                                resumed_detail = f" Reapresente imediatamente a '📝 Questão {q_num}/15 — {d_lbl}' (com as 5 alternativas uma por linha usando \\n\\n) que estava em aberto antes da pausa, sem exibir o Menu de Trilhas."
                            break
            elif active_mode == "modo_revisar":
                for msg in reversed(db_history):
                    if msg.get("role") == "ai":
                        m_fc = re.search(r"Flashcard\s+(\d+)/(\d+)", msg.get("content", ""), re.IGNORECASE)
                        if m_fc:
                            resumed_detail = f" Reapresente imediatamente o '🃏 Flashcard {m_fc.group(1)}/{m_fc.group(2)}' que estava em aberto antes da pausa, sem exibir o Menu de Trilhas."
                            break
            state_context += f"\nAção do Estudante: O aluno optou por retomar a trilha anterior ({active_mode}). Retome exatamente de onde ele parou com naturalidade e acolhimento.{resumed_detail}"
            llm_user_message = f"[Comando de Retomada]: Quero voltar para onde paramos em {current_topic}.{resumed_detail}"
        elif is_track_switch:
            save_session_states()
            if active_mode in {"modo_tira_duvidas", "modo_resolve_questao"} and not has_image:
                state_context += (
                    f"\nAção do Estudante: O aluno acabou de escolher a Trilha 1 (Tirar Dúvidas (texto/imagem)). Acolha-o de forma curta e direta, confirmando que este espaço é exclusivo para ele perguntar o que quiser ou enviar questões sobre {current_topic}. "
                    f"Explique que ele pode enviar sua dúvida por texto ou anexar uma imagem (ex.: foto de livro, caderno, esquema ou exercício). Pergunte qual é a dúvida dele sobre {current_topic}."
                )
                llm_user_message = f"[Comando de Trilha]: Escolho a opção 1. Tirar Dúvidas (texto/imagem) 💬 sobre {current_topic}. Diga que posso enviar minha dúvida por texto ou imagem e pergunte qual é a dúvida."
            elif active_mode in {"modo_tira_duvidas", "modo_resolve_questao"} and has_image:
                state_context += (
                    f"\nAção do Estudante: O aluno está na Trilha 1 (Tirar Dúvidas (texto/imagem)) e enviou uma imagem para tirar uma dúvida ou resolver uma questão sobre {current_topic}. "
                    f"Transcreva sucintamente a pergunta/enunciado essencial da imagem, consulte o material RAG e forneça a resposta estritamente no PADRÃO DE MICROAPRENDIZAGEM (resposta curta, objetiva, passos de cálculo essenciais e gabarito destacado, sem preâmbulos prolixos). "
                    f"Ao final, verifique se ficou claro e pergunte se ele tem mais alguma dúvida sobre o assunto."
                )
                llm_user_message = f"[Comando de Trilha]: Envio esta imagem com minha dúvida sobre {current_topic} na opção 1. Tirar Dúvidas (texto/imagem). Explique detalhadamente usando o acervo oficial."
            elif active_mode == "modo_aprender":
                state_context += (
                    "\nAção do Estudante: O aluno acabou de escolher a Trilha 2 (Leia e Aprenda). Inicie a primeira etapa de estudos usando exclusivamente o material RAG recuperado para este tema. "
                    "Cada etapa deve ter um objetivo curto, um trecho do e-book e uma checagem de compreensão ancorada no trecho ('### [Título do Tópico]', '**Objetivo:**', trecho e '**Checagem:**'). "
                    "REGRA CRÍTICA: Proibido usar a palavra 'microciclo' ou 'miniciclo' no título ou no texto; use apenas o título do conceito no cabeçalho '###'. "
                    "Não exiba o Menu de Trilhas antes de concluir as etapas disponíveis."
                )
                llm_user_message = f"[Comando de Trilha]: Escolho a opção 2. Leia e Aprenda 📚 sobre {current_topic}. Inicie imediatamente a primeira etapa de estudos."
            elif active_mode == "modo_resumir":
                state_context += "\nAção do Estudante: O aluno acabou de escolher a Trilha 3 (Resumo). Entregue imediatamente a síntese estruturada (600 a 1.000 palavras) usando exclusivamente o material RAG recuperado a partir de '### 🌐 1. Visão Panorâmica', e ao final exiba o Menu de Trilhas de 6 opções."
                llm_user_message = f"[Comando de Trilha]: Escolho a opção 3. Resumo 🧠 sobre {current_topic}. Ignore qualquer pergunta anterior em aberto e gere imediatamente a síntese estruturada completa."
            elif active_mode == "modo_revisar":
                state_context += "\nAção do Estudante: O aluno acabou de escolher a Trilha 4 (Flashcards). Inicie imediatamente o '🃏 Flashcard 1/10' com uma pergunta aberta conceitual fundamentada exclusivamente no material RAG recuperado. Aguarde a resposta antes de corrigir."
                llm_user_message = f"[Comando de Trilha]: Escolho a opção 4. Flashcards 🃏 sobre {current_topic}. Ignore qualquer pergunta anterior em aberto e apresente imediatamente o 🃏 Flashcard 1/10."
            elif active_mode == "modo_praticar":
                if praticar_items:
                    item_1 = praticar_items[0]
                    state_context += (
                        f"\nAção do Estudante: O aluno acabou de escolher a Trilha 5 (Lista de Exercícios). Inicie imediatamente a rodada apresentando a Questão 1/15.\n"
                        f"É TERMINANTEMENTE PROIBIDO inventar, alterar dados ou criar outra questão. Transcreva EXATAMENTE o seguinte item oficial homologado da lista RAG:\n\n"
                        f"📝 Questão 1/15 — {item_1['level_label']}\n\n"
                        f"{item_1['body']}\n\n"
                        f"(AVISO DE BLINDAGEM: Não apresente o gabarito ou resolução nesta mensagem. Apenas cabeçalho, enunciado e alternativas com quebra dupla '\\n\\n'. Aguarde a resposta do estudante)."
                    )
                    llm_user_message = f"[Comando de Trilha]: Escolho a opção 5. Lista de Exercícios 📝 sobre {current_topic}. Apresente a 📝 Questão 1/15 — {item_1['level_label']} da lista oficial."
                else:
                    state_context += "\nAção do Estudante: O aluno acabou de escolher a Trilha 5 (Lista de Exercícios). Inicie imediatamente a '📝 Questão 1/15 — Fácil' selecionada da lista oficial do RAG (5 fáceis/básicos, 5 médios/intermediários e 5 difíceis). Não peça confirmação e não crie questões fora do banco oficial."
                    llm_user_message = f"[Comando de Trilha]: Escolho a opção 5. Lista de Exercícios 📝 sobre {current_topic}. Ignore qualquer pergunta anterior em aberto e apresente imediatamente a 📝 Questão 1/15 — Fácil da lista oficial do RAG."
            elif active_mode == "modo_conclusao":
                state_context += "\nAção do Estudante: O aluno escolheu a Trilha 6 (Finalizar). Encerre a sessão em 1 ou 2 linhas factuais registrando apenas o que realmente ocorreu na sessão, sem elogios exagerados, sem novos menus e sem novas perguntas."
                llm_user_message = "[Comando de Trilha]: Escolho a opção 6. Finalizar ⏸️ a sessão de estudo agora."
        else:
            # Durante a progressão pedagógica contínua (estudo ativo turn-by-turn):
            if active_mode == "modo_praticar":
                round_data = session_state.get("praticar_round") if isinstance(session_state.get("praticar_round"), dict) else None
                last_ai_msg = ""
                for msg in reversed(db_history):
                    if msg.get("role") == "ai":
                        last_ai_msg = msg.get("content", "")
                        break

                # Ponteiro exato `current_index` (Pilar 4/8) com fallback seguro para a ÚLTIMA ocorrência de 'Questão N/15'
                curr_q = None
                if round_data and round_data.get("current_index") is not None and praticar_items:
                    idx_ptr = int(round_data.get("current_index", 0))
                    if 0 <= idx_ptr < len(praticar_items):
                        curr_q = idx_ptr + 1
                if curr_q is None:
                    all_q_matches = re.findall(r"Quest[aã]o\s+(\d+)/15", last_ai_msg, re.IGNORECASE)
                    if all_q_matches:
                        curr_q = int(all_q_matches[-1])

                if curr_q is not None:
                    student_letter = parse_student_answer(request.message)
                    # Se o estudante enviou uma DÚVIDA em vez de alternativa (ex: "não entendi"), explica SEM pular a questão!
                    if not student_letter and praticar_items and 1 <= curr_q <= len(praticar_items):
                        curr_item = praticar_items[curr_q - 1]
                        state_context += (
                            f"\nInstrução de Dúvida na Questão {curr_q}/15:\n"
                            f"O estudante enviou uma dúvida/comentário sobre a Questão {curr_q}/15 em vez de marcar uma alternativa.\n"
                            f"Explique o raciocínio ou esclareça a dúvida com calma e clareza (sem revelar o gabarito se ele ainda estiver tentando resolver, "
                            f"ou explicando a resolução caso seja sobre a questão anterior). NÃO pule para a Questão {curr_q + 1}/15 ainda e NÃO exiba o Menu de Trilhas."
                        )
                    else:
                        next_q = curr_q + 1
                        eval_prompt = ""
                        if praticar_items and 1 <= curr_q <= len(praticar_items):
                            curr_item = praticar_items[curr_q - 1]
                            expected_gab = (curr_item.get("gabarito") or "").strip().upper()

                            if expected_gab and student_letter:
                                if student_letter == expected_gab:
                                    eval_prompt = (
                                        f"AVALIAÇÃO DETERMINÍSTICA DO BACKEND: O estudante ACERTOU a Questão {curr_q} "
                                        f"(marcou a alternativa correta '{expected_gab}'). Valide com sobriedade afirmativa direta e objetiva "
                                        f"(ex: 'Exato, você acertou!', 'Boa, resposta correta.'). "
                                        f"É TERMINANTEMENTE PROIBIDO usar expressões de erro, dúvida ou hesitação como 'Quase lá'."
                                    )
                                else:
                                    res_hint = f" Use a resolução oficial do RAG: {curr_item['resolucao']}." if curr_item.get('resolucao') else ""
                                    eval_prompt = (
                                        f"AVALIAÇÃO DETERMINÍSTICA DO BACKEND: O estudante ERROU a Questão {curr_q} "
                                        f"(marcou '{student_letter}', mas o gabarito oficial é '{expected_gab}'). "
                                        f"Informe o erro com sobriedade acolhedora e apresente a resolução comentada.{res_hint}"
                                    )
                            else:
                                res_hint = f" Resolução oficial do RAG: {curr_item['resolucao']}." if curr_item.get('resolucao') else ""
                                eval_prompt = (
                                    f"AVALIAÇÃO DA QUESTÃO: O gabarito oficial da Questão {curr_q} é '{expected_gab}'.{res_hint} "
                                    f"Avalie a resposta do estudante ('{request.message}') com sobriedade factual."
                                )

                        # Avança ponteiro determinístico no estado da sessão
                        if round_data is not None:
                            round_data["current_index"] = next_q - 1
                            save_session_states(current_session_id)

                        if next_q <= 15:
                            if praticar_items and next_q <= len(praticar_items):
                                next_item = praticar_items[next_q - 1]
                                state_context += (
                                    f"\nInstrução de Progresso da Rodada:\n{eval_prompt}\n\n"
                                    f"Em seguida, apresente IMEDIATAMENTE a próxima questão oficial homologada:\n"
                                    f"📝 Questão {next_q}/15 — {next_item['level_label']}\n\n"
                                    f"{next_item['body']}\n\n"
                                    f"(AVISO DE INTEGRIDADE: É TERMINANTEMENTE PROIBIDO criar, inventar, adaptar ou alterar dados de questões. "
                                    f"Transcreva EXATAMENTE o item oficial acima com cada alternativa isolada em linha própria com quebra dupla '\\n\\n'. "
                                    f"NUNCA repita a Questão {curr_q}, não revele o gabarito da Questão {next_q} e não exiba o Menu de Trilhas)."
                                )
                            else:
                                diff_label = "Fácil" if next_q <= 5 else ("Médio" if next_q <= 10 else "Difícil")
                                state_context += (
                                    f"\nInstrução de Progresso da Rodada:\n{eval_prompt}\n\n"
                                    f"Apresente IMEDIATAMENTE a '📝 Questão {next_q}/15 — {diff_label}' selecionada da lista oficial do RAG com alternativas uma por linha (\\n\\n). NUNCA repita a Questão {curr_q} e não exiba o Menu de Trilhas."
                                )
                        else:
                            state_context += (
                                f"\nInstrução de Progresso da Rodada:\n{eval_prompt}\n\n"
                                f"Esta foi a última questão (15/15) da rodada. Valide a resposta com sobriedade empática natural e NUNCA use frases empolgadas ou bajuladoras ('Parabéns!', 'Ótimo trabalho', 'Excelente entendimento'). "
                                f"Conclua imediatamente a rodada exibindo '### Seu aproveitamento: X/15 (Z%)', análise concisa e factual de pontos fortes e pontos a melhorar, e o Menu Canônico de 6 Trilhas."
                            )
            elif active_mode == "modo_revisar":
                last_ai_msg = ""
                for msg in reversed(db_history):
                    if msg.get("role") == "ai":
                        last_ai_msg = msg.get("content", "")
                        break
                match_fc = re.search(r"Flashcard\s+(\d+)/(\d+)", last_ai_msg, re.IGNORECASE)
                if match_fc:
                    curr_fc = int(match_fc.group(1))
                    tot_fc = int(match_fc.group(2))
                    next_fc = curr_fc + 1
                    if next_fc <= tot_fc:
                        state_context += f"\nInstrução de Progresso dos Flashcards: O estudante respondeu ao Flashcard {curr_fc}/{tot_fc}. Valide a resposta com sobriedade e apresente o '🃏 Flashcard {next_fc}/{tot_fc}'. Não use múltipla escolha e não exiba o Menu de Trilhas."
                    else:
                        state_context += f"\nInstrução de Progresso dos Flashcards: O estudante respondeu ao último Flashcard ({tot_fc}/{tot_fc}). Conclua com 'Seu aproveitamento: X/{tot_fc} (Z%)', análise concisa e o Menu Canônico de 6 Trilhas."
            
            elif active_mode in {"modo_tira_duvidas", "modo_resolve_questao"}:
                state_context += (
                    f"\nInstrução de Operação do Tirar Dúvidas (PADRÃO MANDATÓRIO DE MICROAPRENDIZAGEM): "
                    f"O estudante enviou uma dúvida ou questão sobre {current_topic}. "
                    f"DIRETRIZ DE CONCISÃO: A resposta DEVE ser CURTA e DIRETA (máximo de 2 a 3 parágrafos breves, no padrão de microaprendizagem, ~80 a 150 palavras). "
                    f"PROIBIDO enrolações ou bajulações de abertura ('Ótima pergunta!', 'Essa dúvida é muito comum...', etc.). Responda à dúvida IMEDIATAMENTE na primeira frase! "
                    f"Apresente a definição central em 1-2 frases, ilustre o mecanismo com um exemplo prático breve ou fórmula do RAG, conclua com uma frase no formato '**Pense assim:**' ou '**Em resumo:**' e faça uma checagem curta se ficou claro. "
                    f"Se for questão enviada, mostre apenas os passos essenciais da resolução e o gabarito. Não exiba o Menu de Trilhas completo a cada resposta."
                )

        subjects_ctx = AVAILABLE_SUBJECTS_CONTEXT if active_mode not in {"modo_acolhida", "modo_novo_assunto"} else ""
        
        # Perfil do Aluno com Blindagem de Sigilo (Contexto Estritamente Silencioso)
        user_name = user.get('name', 'Estudante')
        user_grade = user.get('grade_level', 'Não informada')
        
        user_memory_ctx = ""
        # NUNCA injeta memória de longo prazo durante Acolhida, Apresentação de Menu ou Transição de Assunto
        if active_mode not in {"modo_acolhida", "modo_menu", "modo_novo_assunto"}:
            long_mem = (user.get('long_term_memory') or '').strip()
            if long_mem and long_mem != "Nenhuma preferência registrada ainda.":
                user_memory_ctx = (
                    f"\nObservações Didáticas Internas (USO ESTRITAMENTE SILENCIOSO - NUNCA CITE, RECITE OU DESPEJE NO ALUNO): {long_mem}"
                )

        dynamic_system_prompt = (
            system_prompt_base 
            + state_context 
            + subjects_ctx 
            + f"\n\n--- PERFIL DO ALUNO ---\nNome: {user_name}\nSérie: {user_grade}"
            + user_memory_ctx
        )

        # Montar histórico: Ambos recebem apenas texto!
        google_contents = []
        openai_messages = [{"role": "system", "content": dynamic_system_prompt}]
        
        for msg in db_history:
            # Como as imagens antigas agora já estão descritas no msg["content"], não tem image_base64!
            google_contents.append({
                "role": "model" if msg["role"] == "ai" else "user",
                "parts": [{"text": msg["content"]}]
            })
            openai_messages.append({
                "role": "assistant" if msg["role"] == "ai" else "user",
                "content": msg["content"],
            })

        # Retrieve Context: Pilar 3 (Caminho Primário Cloud-Native/Determinístico <1ms + Fallback Vetorial Fail-Closed)
        context_str = ""
        try:
            # Se for acolhida, menu inicial, recusa de assunto, encerramento ou sem tema definido, pula a busca no RAG para resposta em tempo real (< 1s)
            if (active_mode in {"modo_acolhida", "modo_menu", "modo_conclusao", "modo_novo_assunto"} or not current_topic) and not request.image_base64:
                print(f"Modo de alta velocidade ou sem tema definido ({active_mode}). Pulando busca no RAG para resposta em tempo real...")
                context_str = ""
            else:
                t_rag_start = time.time()
                resolved_deterministically = False

                # CAMINHO PRIMÁRIO A: Trilha Praticar já carregada deterministicamente em `praticar_items` (ZERO chamada vetorial!)
                if active_mode == "modo_praticar" and praticar_items:
                    rd_src = (session_state.get("praticar_round") or {}).get("source", "Lista Oficial")
                    context_items = [
                        f"<!-- id: {it['id']} | dificuldade: {it['dificuldade']} -->\n### Questão {it['round_q']}/15 ({it['level_label']})\n{it['body']}\n**Gabarito:** {it['gabarito']}\n**Resolução:** {it['resolucao']}"
                        for it in praticar_items
                    ]
                    context_str = f"--- Contexto Recuperado ({rd_src}) ---\n" + "\n\n".join(context_items)
                    resolved_deterministically = True
                    print(f"[{time.time()-t_rag_start:.3f}s] ContentRepository Determinístico (Praticar: {rd_src})")

                # CAMINHO PRIMÁRIO B: E-book teórico resolvido pelo chapter_id / ebook_path do catálogo (<1ms via RAM LRU / Supabase / disco!)
                if not resolved_deterministically and active_mode in {"modo_aprender", "modo_resumir", "modo_revisar", "modo_tira_duvidas", "modo_resolve_questao"}:
                    ch_id = session_state.get("chapter_id")
                    eb_p = session_state.get("ebook_path")
                    if not ch_id and not eb_p and current_topic:
                        c_lookup = curriculum_matcher.match(current_topic, user_grade=user.get("grade_level"), session_discipline=session_state.get("discipline"))
                        if c_lookup.is_match and not c_lookup.is_broad:
                            ch_id = c_lookup.chapter_id
                            eb_p = c_lookup.ebook_path
                            session_state["chapter_id"] = ch_id
                            session_state["ebook_path"] = eb_p
                            session_state["exercise_path"] = c_lookup.exercise_path
                    if ch_id or eb_p:
                        eb_md, eb_src = await content_repo.get_ebook(ch_id, eb_p, supabase_client)
                        if eb_md:
                            context_str = f"--- Contexto Recuperado ({eb_src}) ---\n{eb_md}"
                            resolved_deterministically = True
                            print(f"[{time.time()-t_rag_start:.3f}s] ContentRepository Determinístico (Teoria: {eb_src})")

                # CAMINHO SECUNDÁRIO (Fallback Vetorial Estritamente FAIL-CLOSED apenas para tópicos abertos fora do catálogo)
                if not resolved_deterministically:
                    target_subject = current_topic if current_topic else request.message
                    sess_disc_norm = strip_accents((session_state.get("discipline") or "").lower())
                    if sess_disc_norm in {"lingua-portuguesa", "portugues", "portuguesa", "gramatica", "literatura", "redacao"}:
                        sess_disc_norm = "lingua portuguesa"
                    elif sess_disc_norm in {"calculo 1", "calculo-1", "calculo i"}:
                        sess_disc_norm = "calculo"
                    user_grade_key = strip_accents((user.get("grade_level") or "").lower()) if isinstance(user, dict) else ""

                    if active_mode in {"modo_aprender", "modo_resumir", "modo_revisar"}:
                        search_query = f"E-book Teoria ({session_state.get('discipline') or 'Geral'}): {target_subject}"
                        match_count = 12
                    elif active_mode in {"modo_tira_duvidas", "modo_resolve_questao"}:
                        q_text = (extracted_text or request.message or "").strip()
                        if any(p in q_text.lower() for p in ["escolho a opção 1", "escolho a opcao 1", "1. tirar", "1️⃣ tirar", "tirar dúvidas", "tirar duvidas", "tira dúvidas", "tira duvidas"]) and len(q_text) < 80 or not q_text:
                            search_query = f"E-book Teoria ({session_state.get('discipline') or 'Geral'}): {target_subject}"
                        else:
                            search_query = f"E-book Teoria ({session_state.get('discipline') or 'Geral'}): {target_subject} - {q_text[:200]}"
                        match_count = 12
                    elif active_mode == "modo_praticar":
                        search_query = f"E-book Teoria ({session_state.get('discipline') or 'Geral'}): {target_subject}"
                        match_count = 24
                    else:
                        search_query = f"{target_subject} - {request.message}"
                        match_count = 6

                    # Chave de cache isolada por disciplina e série (impede contaminação cruzada entre sessões!)
                    cache_key = f"{active_mode}__{sess_disc_norm}__{user_grade_key}__{search_query.strip().lower()}__mc{match_count}"

                    if cache_key in RAG_CACHE:
                        future_or_str = RAG_CACHE[cache_key]
                        context_str = await future_or_str if isinstance(future_or_str, asyncio.Future) else future_or_str
                        print(f"[{time.time()-t_rag_start:.2f}s] Recuperado do Cache Semântico Isolado")
                    else:
                        future = asyncio.Future()
                        RAG_CACHE[cache_key] = future
                        try:
                            embed_response = await asyncio.wait_for(
                                deepinfra_client.embeddings.create(input=search_query, model="BAAI/bge-m3"),
                                timeout=5.0,
                            )
                            query_embedding = embed_response.data[0].embedding

                            response = await asyncio.wait_for(
                                supabase_client.rpc(
                                    "match_documents",
                                    {"query_embedding": query_embedding, "match_count": match_count},
                                ).execute(),
                                timeout=5.0,
                            )
                            print(f"[{time.time()-t_rag_start:.2f}s] Supabase Vector Fallback ({match_count} chunks)")
                            docs_data = response.data or []

                            # HARD-GUARD FAIL-CLOSED DE DISCIPLINA (NUNCA cai de volta para documentos de outra matéria!)
                            if sess_disc_norm:
                                docs_data = [
                                    d for d in docs_data
                                    if extract_doc_discipline(d.get("metadata", {}).get("source", "")) == sess_disc_norm
                                ]

                            if current_topic and docs_data:
                                c_top_clean = strip_accents(current_topic.lower())
                                if any(term in c_top_clean for term in ["segundo grau", "2 grau", "2º grau", "2o grau", "quadratica", "quadrática", "parabola"]):
                                    docs_data = [d for d in docs_data if not any(term in d.get("metadata", {}).get("source", "").lower() for term in ["funcao-afim", "cap-12-funcao-afim"])]
                                elif any(term in c_top_clean for term in ["primeiro grau", "1 grau", "1º grau", "1o grau", "afim", "linear"]):
                                    docs_data = [d for d in docs_data if not any(term in d.get("metadata", {}).get("source", "").lower() for term in ["funcao-quadratica", "cap-13-funcao-quadratica"])]

                            if active_mode in {"modo_aprender", "modo_resumir", "modo_revisar", "modo_tira_duvidas"} and docs_data:
                                # Filtra chunks teóricos incondicionalmente (fail-closed)
                                docs_data = [
                                    d for d in docs_data
                                    if not d.get("metadata", {}).get("source", "").endswith("-exercicios.md")
                                    and d.get("metadata", {}).get("chunk_type") != "exercicio"
                                ]
                                user_grade = user.get('grade_level') if isinstance(user, dict) else None
                                if user_grade and user_grade != "Não informada" and docs_data:
                                    ug_lower = user_grade.lower()
                                    def grade_score_theo(doc):
                                        src = str(doc.get("metadata", {}).get("source", "")).lower()
                                        sc = 0
                                        if "5" in ug_lower:
                                            sc += 10 if ("5-ano" in src or "fundamental-1" in src) else -5
                                        elif any(x in ug_lower for x in ["6", "7", "8", "9"]):
                                            sc += 10 if "fundamental-2" in src else -5
                                        elif "médio" in ug_lower or "medio" in ug_lower or "série" in ug_lower or "serie" in ug_lower:
                                            sc += 10 if "medio" in src else (-10 if "fundamental-1" in src else 0)
                                        return sc
                                    docs_data.sort(key=grade_score_theo, reverse=True)

                                # Expansão segura do e-book apenas se passou no hard-guard de disciplina!
                                if docs_data:
                                    top_src = docs_data[0].get("metadata", {}).get("source", "")
                                    if top_src:
                                        eb_src = top_src[:-14] + ".md" if top_src.endswith("-exercicios.md") else top_src
                                        eb_md, eb_lbl = await content_repo.get_ebook(None, eb_src, supabase_client)
                                        if eb_md:
                                            docs_data = [{"metadata": {"source": eb_lbl or eb_src}, "content": eb_md}]

                            context_str = "\n\n".join(
                                [f"--- Contexto Recuperado ({d.get('metadata', {}).get('source', 'Apostila')}) ---\n{d.get('content', '')}" for d in docs_data]
                            )
                            future.set_result(context_str)
                            RAG_CACHE[cache_key] = context_str
                        except Exception as e:
                            future.set_exception(e)
                            if cache_key in RAG_CACHE:
                                del RAG_CACHE[cache_key]
                            raise e
        except Exception as e:
            print(f"RAG bypass ou timeout controlado: {e}")
            context_str = ""

        # Build system prompt with RAG context if available
        if context_str:
            dynamic_system_prompt += f"\n\n--- MATERIAL DE CONSULTA RELEVANTE PARA A PERGUNTA ATUAL ---\n{context_str}\n(Siga suas regras pedagógicas estritamente. Use este material apenas como base de conhecimento. Não complete lacunas com conhecimento externo.)"
            openai_messages[0]["content"] = dynamic_system_prompt
        elif active_mode in {"modo_aprender", "modo_praticar", "modo_revisar", "modo_resumir", "modo_resolve_questao", "modo_tira_duvidas"}:
            dynamic_system_prompt += "\n\n--- MATERIAL DE CONSULTA RELEVANTE PARA A PERGUNTA ATUAL ---\n[NENHUM MATERIAL RECUPERADO NO RAG PARA ESTE TEMA. Aplique estritamente a regra de Lacuna de Material: não preencha a lacuna com conhecimento externo, informe de forma simples a indisponibilidade e ofereça as alternativas do Menu de Trilhas.]"
            openai_messages[0]["content"] = dynamic_system_prompt

        google_contents.append({"role": "user", "parts": [{"text": llm_user_message}]})
        openai_messages.append({"role": "user", "content": llm_user_message})

        async def generate_stream():
            try:
                # 1. Enviar o session_id imediatamente no primeiro chunk
                yield f"data: {json.dumps({'session_id': current_session_id})}\n\n"
                
                # 2. Streaming Multi-LLM com Sanitização Universal de KaTeX em tempo real (Pilar 6)
                t_start = time.time()
                full_text = ""
                stream_buf = ""

                def flush_safe_stream_buf(buf: str, force: bool = False) -> tuple[str, str]:
                    """Libera prefixo seguro de stream sem quebrar delimitadores '\\(...\\)', '\\[...\\]' ou 'R$ 100,00'."""
                    if not buf:
                        return "", ""
                    if force:
                        return sanitize_katex_text(buf), ""
                    # Se houver delimitador LaTeX aberto sem fechamento ou possível 'R$' incompleto no fim, segura no buffer
                    if ("\\(" in buf and "\\)" not in buf.split("\\(")[-1]) or ("\\[" in buf and "\\]" not in buf.split("\\[")[-1]):
                        if len(buf) < 600:
                            return "", buf
                    if re.search(r"R\$?\s*[\d\.,]*$", buf) or buf.endswith("\\"):
                        if len(buf) < 600:
                            return "", buf
                    # Libera até a última quebra de linha (ou quando acumular >= 48 chars seguros)
                    if "\n" in buf:
                        idx_nl = buf.rfind("\n") + 1
                        head, tail = buf[:idx_nl], buf[idx_nl:]
                        return sanitize_katex_text(head), tail
                    if len(buf) >= 48 and buf[-1] in " .,;:!?)":
                        return sanitize_katex_text(buf), ""
                    return "", buf

                try:
                    # Rota Principal: DeepSeek via DeepInfra (Timeout realista de 25s no TTFT)
                    max_toks = 8192 if active_mode in {"modo_aprender", "modo_resumir"} else (700 if active_mode in {"modo_tira_duvidas", "modo_resolve_questao"} else 4096)

                    response = await asyncio.wait_for(
                        deepinfra_client.chat.completions.create(
                            model="deepseek-ai/DeepSeek-V4-Flash-0731",
                            messages=openai_messages,
                            max_tokens=max_toks,
                            stream=True,
                        ),
                        timeout=25.0,
                    )

                    chunk_iter = response.__aiter__()
                    first_chunk = await asyncio.wait_for(chunk_iter.__anext__(), timeout=25.0)

                    if first_chunk.choices and first_chunk.choices[0].delta.content is not None:
                        stream_buf += first_chunk.choices[0].delta.content
                        emit, stream_buf = flush_safe_stream_buf(stream_buf, force=False)
                        if emit:
                            full_text += emit
                            yield f"data: {json.dumps({'chunk': emit})}\n\n"
                            await asyncio.sleep(0)

                    async for chunk in chunk_iter:
                        if chunk.choices and chunk.choices[0].delta.content is not None:
                            stream_buf += chunk.choices[0].delta.content
                            emit, stream_buf = flush_safe_stream_buf(stream_buf, force=False)
                            if emit:
                                full_text += emit
                                yield f"data: {json.dumps({'chunk': emit})}\n\n"
                                await asyncio.sleep(0)

                    if stream_buf:
                        emit, stream_buf = flush_safe_stream_buf(stream_buf, force=True)
                        if emit:
                            full_text += emit
                            yield f"data: {json.dumps({'chunk': emit})}\n\n"

                except Exception as e:
                    error_str = str(e).lower()
                    print(f"[{time.time()-t_start:.2f}s] AVISO: Falha ou timeout no DeepSeek ({error_str}). Acionando Fallback Gemini 2.5 Flash...")
                    stream_buf = ""
                    try:
                        max_toks = 8192 if active_mode in {"modo_aprender", "modo_resumir"} else (700 if active_mode in {"modo_tira_duvidas", "modo_resolve_questao"} else 4096)
                        model = genai.GenerativeModel(
                            "gemini-2.5-flash",
                            system_instruction=dynamic_system_prompt,
                            generation_config={"max_output_tokens": max_toks},
                        )
                        response = await call_with_retry_async(model.generate_content_async, google_contents, stream=True)

                        async for chunk in response:
                            try:
                                text = chunk.text
                            except ValueError:
                                continue
                            if text:
                                stream_buf += text
                                emit, stream_buf = flush_safe_stream_buf(stream_buf, force=False)
                                if emit:
                                    full_text += emit
                                    yield f"data: {json.dumps({'chunk': emit})}\n\n"
                                    await asyncio.sleep(0)
                        if stream_buf:
                            emit, stream_buf = flush_safe_stream_buf(stream_buf, force=True)
                            if emit:
                                full_text += emit
                                yield f"data: {json.dumps({'chunk': emit})}\n\n"
                    except Exception as gemini_err:
                        print(f"[{time.time()-t_start:.2f}s] ⚠️ Falha no Fallback Gemini ({gemini_err}). Provedores esgotados.")

                # Trava Final Anti-Vácuo: Se por qualquer motivo nenhum chunk foi emitido, garante mensagem na tela
                if not full_text.strip():
                    full_text = "⚠️ Tive uma instabilidade momentânea na conexão. Por favor, envie sua mensagem novamente!"
                    yield f"data: {json.dumps({'chunk': full_text})}\n\n"

                print(f"[{time.time()-t_start:.2f}s] API Streaming Completed")

                # 3. Salvar resposta final sanitizada + persistir estado da sessão em background
                full_text = sanitize_katex_text(full_text)
                opt_msg_ai = add_to_transient_cache(current_session_id, "ai", full_text, None)
                background_tasks.add_task(save_message, supabase_client, current_session_id, "ai", full_text, None, opt_msg_ai)
                background_tasks.add_task(save_session_state_db, supabase_client, current_session_id, dict(session_state))

                # 4. Atualizar Memória Longo Prazo se necessário
                if len(db_history) > 0 and len(db_history) % 5 == 0:
                    background_tasks.add_task(update_long_term_memory, request.user_id, db_history)

                yield "data: [DONE]\n\n"

            except Exception as e:
                yield f"data: {json.dumps({'error': str(e)})}\n\n"

        return StreamingResponse(generate_stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache, no-transform", "Connection": "keep-alive", "X-Accel-Buffering": "no"})

    except Exception as e:
        return {
            "reply": f"⚠️ Desculpe, tive um problema ao processar sua pergunta. Erro: {str(e)}"
        }

@app.post("/api/webhook/whatsapp")
async def whatsapp_webhook(payload: dict, background_tasks: BackgroundTasks):
    """
    Webhook receptor para a Evolution API.
    A Evolution API exige um retorno 2xx ultrarrápido, por isso passamos o processamento para background.
    """
    background_tasks.add_task(process_whatsapp_message, supabase_client, payload)
    return {"status": "received"}

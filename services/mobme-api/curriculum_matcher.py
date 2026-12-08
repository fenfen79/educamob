import os
import json
import math
import re
import unicodedata
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from typing import Optional, List, Dict, Any, Tuple, Set


def clean_text(text: str) -> str:
    if not text:
        return ""
    norm = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in norm if unicodedata.category(c) != "Mn").strip()


IRREGULAR_STEMS = {
    "leis": "lei",
    "sais": "sal",
    "gases": "gas",
    "raizes": "raiz",
    "matrizes": "matriz",
    "vezes": "vez",
    "reais": "real",
    "lineares": "linear",
    "celulares": "celular",
    "moleculares": "molecular",
    "atomos": "atomo",
    "eletrons": "eletron",
    "protons": "proton",
    "neutrons": "neutron",
    "ions": "ion",
}


def stem_pt(w: str) -> str:
    if w in IRREGULAR_STEMS:
        return IRREGULAR_STEMS[w]
    if len(w) > 4 and w.endswith("oes"):
        return w[:-3] + "ao"
    if len(w) > 4 and w.endswith("aes"):
        return w[:-3] + "ao"
    if len(w) > 4 and w.endswith("eis"):
        return w[:-3] + "el"
    if w.endswith("s") and len(w) > 3 and not w.endswith("ss") and not w.endswith("is"):
        return w[:-1]
    return w


# Mapa canônico universal de disciplinas e abreviações (independente de pontuação)
DISCIPLINE_ALIAS_MAP: Dict[str, str] = {
    "matematica": "Matemática",
    "mat": "Matemática",
    "fisica": "Física",
    "fis": "Física",
    "quimica": "Química",
    "qui": "Química",
    "biologia": "Biologia",
    "bio": "Biologia",
    "ciencias": "Ciências",
    "ciencia": "Ciências",
    "historia": "História",
    "his": "História",
    "hist": "História",
    "geografia": "Geografia",
    "geo": "Geografia",
    "lingua portuguesa": "Língua Portuguesa",
    "portugues": "Língua Portuguesa",
    "port": "Língua Portuguesa",
    "gramatica": "Língua Portuguesa",
    "gra": "Língua Portuguesa",
    "literatura": "Língua Portuguesa",
    "redacao": "Língua Portuguesa",
    "calculo 1": "Cálculo 1",
    "calculo i": "Cálculo 1",
    "calculo": "Cálculo 1",
    "filosofia": "Filosofia",
    "fil": "Filosofia",
    "sociologia": "Sociologia",
    "soc": "Sociologia",
}

# Tokens que representam nomes de disciplinas (usados como hard-filter, nunca pontuam títulos)
DISCIPLINE_STOP_TOKENS: Set[str] = {
    stem_pt(clean_text(k))
    for k in DISCIPLINE_ALIAS_MAP
    if " " not in k
}

STOPWORDS: Set[str] = {
    "de", "da", "do", "das", "dos", "em", "no", "na", "nos", "nas", "para", "pra", "pro",
    "com", "sem", "por", "pelo", "pela", "pelos", "pelas", "sobre", "entre", "ate",
    "um", "uma", "uns", "umas", "o", "a", "os", "as", "e", "ou", "se", "mas", "pois",
    "que", "como", "nao", "mais", "menos", "muito", "pouco", "seu", "sua", "seus", "suas",
    "meu", "minha", "nosso", "nossa", "esse", "essa", "isso", "este", "esta", "isto",
    "aqui", "ali", "agora", "hoje", "ainda", "tambem", "so", "apenas", "ja",
    # Conversational / command / filler words (NEVER match catalog chapters!)
    "quero", "queria", "gostaria", "preciso", "vamos", "bora", "pode", "poderia",
    "estudar", "aprender", "ajuda", "ajude", "ajudar", "explicar", "explica", "explicacao",
    "conteudo", "conteudos", "materia", "materias", "assunto", "assuntos", "disciplina",
    "aula", "tema", "temas", "topico", "topicos", "capitulo", "saber", "fale", "falar",
    "ver", "revisar", "revisao", "resumo", "resumir", "praticar", "treino", "treinar",
    "exercicio", "exercicios", "questao", "questoes", "pergunta", "perguntas", "lista",
    "duvida", "duvidas", "flashcard", "flashcards", "menu", "trilha", "trilhas",
    "acho", "acha", "encontro", "calcular", "calcula", "resolva", "resolve", "resolver",
    "qual", "quais", "quanto", "quantos", "quanta", "quantas", "onde", "quando", "quem",
    "porque", "porfavor", "favor", "pfv", "obrigado", "obrigada", "valeu", "ola", "oi",
    "bom", "boa", "dia", "tarde", "noite", "mob", "mobme", "vc", "voce", "vcs",
    "entendi", "entendo", "nada", "tudo", "bulhufas", "errado", "errada", "certo", "certa",
    "acervo", "disponivel", "disponiveis", "estao", "esta", "tem", "existe", "existem",
    "introducao", "basico", "basica", "basicos", "basicas", "conceito", "conceitos",
    "estudo", "geral", "tipo", "tipos", "forma", "parte", "coisa", "coisas",
    "nessa", "nesse", "nisso", "disso", "dessa", "desse", "diga", "me", "te", "nos",
}

QUESTION_MARKERS: Set[str] = {
    "como", "por que", "porque", "qual", "quais", "quanto", "quantos", "onde",
    "quando", "quem", "o que", "oque", "me ajuda", "me explica", "pode explicar"
}

META_QUERY_PATTERNS = [
    r"\bquais\s+(?:assuntos|materias|conteudos|temas|topicos|disciplinas)\b",
    r"\bo\s+que\s+(?:voce|vc|a\s+mob\.?me)\s+(?:ensina|tem|ajuda|oferece)\b",
    r"\bdisponive(?:l|is)\s+no\s+acervo\b",
    r"\bquais\s+sao\s+as\s+materias\b",
    r"\blista\s+de\s+(?:materias|assuntos|conteudos)\b",
]


def is_meta_query(text: str) -> bool:
    c = clean_text(text)
    return any(re.search(pat, c) for pat in META_QUERY_PATTERNS)


def normalize_discipline_name(disc: Optional[str]) -> Optional[str]:
    if not disc:
        return None
    c = clean_text(disc).replace("-", " ").strip()
    c = re.sub(r"\s+", " ", c)
    if c in DISCIPLINE_ALIAS_MAP:
        return DISCIPLINE_ALIAS_MAP[c]
    # Normaliza variações parciais conhecidas (ex: "calculo i", "calculo 1")
    if "calculo" in c:
        return "Cálculo 1"
    if "portugues" in c or "gramatica" in c or "literatura" in c or "redacao" in c:
        return "Língua Portuguesa"
    return disc.strip()


def extract_discipline_and_clean_query(text: str) -> Tuple[Optional[str], str]:
    """
    Extrator universal de disciplina em qualquer posição da frase (independente de ':').
    Exemplos:
      'QUIMICA: gases'                -> ('Química', 'gases')
      'gases em quimica'              -> ('Química', 'gases')
      'gases quimica'                 -> ('Química', 'gases')
      'FISICA - Movimento uniforme'   -> ('Física', 'Movimento uniforme')
      'matematica financeira'         -> ('Matemática', 'financeira')
      'assunto antropodes de biologia'-> ('Biologia', 'assunto antropodes')
      'MAT.ESS- grandezas'            -> ('Matemática', 'grandezas')
    """
    if not text:
        return None, ""
    raw_clean = clean_text(text)
    # Remove prefixos escolares decorativos como "MAT.ESS-", "QUI 1-", "BIO 2-", "HIS -", "FIS:"
    m_prefix = re.match(
        r"^\s*(mat(?:\.ess)?|fis|qui|bio|his|hist|geo|gra|port|fil|soc|matematica|fisica|quimica|biologia|historia|geografia|ciencias|gramatica|portugues|filosofia|sociologia|calculo(?:\s*[1i])?)\s*(?:\d+\s*)?[:\-–—]\s*(.+)$",
        raw_clean
    )
    if m_prefix:
        raw_d = m_prefix.group(1).split(".")[0].strip()
        rest = m_prefix.group(2).strip()
        return normalize_discipline_name(raw_d), rest

    # Detecta disciplina em qualquer posição via fronteiras de palavra
    found_disciplines: List[Tuple[str, str]] = []
    # Checa termos compostos primeiro ("lingua portuguesa", "calculo 1", "calculo i")
    for alias in sorted(DISCIPLINE_ALIAS_MAP.keys(), key=len, reverse=True):
        # Evita abreviações de 3 letras soltas no meio de frases comuns, exigindo contexto de preposição ou início/fim
        if len(alias) <= 3:
            pat = rf"(?:^\s*|\b(?:de|em|da|do)\s+){re.escape(alias)}(?:\s*$|\s*[:\-])"
        else:
            pat = rf"\b{re.escape(alias)}\b"
        if re.search(pat, raw_clean):
            canon = DISCIPLINE_ALIAS_MAP[alias]
            if canon not in [fd[0] for fd in found_disciplines]:
                found_disciplines.append((canon, alias))

    # Só aplica extração automática se houver exatamente 1 disciplina inequívoca mencionada
    if len(found_disciplines) == 1:
        canon_disc, matched_alias = found_disciplines[0]
        # Remove o token da disciplina e preposição imediatamente adjacente
        cleaned = re.sub(
            rf"(?:\b(?:de|em|da|do|sobre)\s+)?\b{re.escape(matched_alias)}\b\s*[:\-–—]?",
            " ",
            raw_clean
        )
        cleaned = re.sub(r"\s+", " ", cleaned).strip(" :-–—.,;!?")
        # Remove preposições órfãs no início após remover a disciplina (ex: "quimica do carbono" -> "carbono")
        cleaned = re.sub(r"^(?:de|da|do|das|dos|em|sobre)\s+", "", cleaned).strip(" :-–—.,;!?")
        # Se a remoção deixou o texto vazio (ex: aluno digitou só "matematica"), retorna vazio
        return canon_disc, cleaned

    return None, text.strip()


VALID_SEGMENTS = {"fundamental-1", "fundamental-2", "medio", "superior"}


def extract_path_segment_and_grade(
    ebook_path: Optional[str] = None,
    chapter_id: Optional[str] = None,
) -> Tuple[Optional[str], Optional[str]]:
    """
    Extrai (segment, grade_slug) deterministicamente da estrutura canônica de pastas do repositório
    (`content/<segment>/<grade_slug>/...`) ou do `chapter_id` (`<segment>__<grade_slug>__...`).
    Zero heurística sobre texto livre de YAML!
    """
    if ebook_path:
        norm = ebook_path.replace("\\", "/")
        if "content/" in norm:
            norm = norm.split("content/", 1)[1].lstrip("/")
        parts = [p for p in norm.split("/") if p]
        if parts and parts[0] in VALID_SEGMENTS:
            seg = parts[0]
            grade_slug = parts[1] if len(parts) > 1 else None
            return seg, grade_slug

    if chapter_id and "__" in chapter_id:
        parts = chapter_id.split("__")
        if parts and parts[0] in VALID_SEGMENTS:
            seg = parts[0]
            grade_slug = parts[1] if len(parts) > 1 else None
            return seg, grade_slug

    return None, None


def parse_user_grade(user_grade: Optional[str]) -> Tuple[Optional[str], Optional[str]]:
    """
    Mapeia 1:1 o `users.grade_level` legível do cadastro do aluno para `(segment, grade_slug)`
    no mesmo enum canônico da árvore oficial do repositório:
      - '1ª série - Ensino Médio'     -> ('medio', '1-serie')
      - '8º ano - Ensino Fundamental' -> ('fundamental-2', '8-ano')
      - '5º ano - Ensino Fundamental' -> ('fundamental-1', '5-ano')
      - 'Nível Superior'              -> ('superior', None)
    """
    if not user_grade:
        return None, None
    ug = clean_text(user_grade)

    m_ano = re.search(r"\b([5-9])\s*(?:o|º)?\s*ano\b", ug)
    if m_ano:
        n = int(m_ano.group(1))
        seg = "fundamental-1" if n <= 5 else "fundamental-2"
        return seg, f"{n}-ano"

    m_serie = re.search(r"\b([1-3])\s*(?:a|ª)?\s*serie\b", ug)
    if m_serie:
        n = int(m_serie.group(1))
        return "medio", f"{n}-serie"

    if "superior" in ug or "graduacao" in ug or "faculdade" in ug:
        return "superior", None
    if "medio" in ug or re.search(r"\be\.?m\.?\b", ug):
        return "medio", None
    if "fundamental 1" in ug or "fundamental i" in ug:
        return "fundamental-1", None
    if "fundamental" in ug:
        return "fundamental-2", None

    return None, None


def clean_display_title(h1_title: Optional[str], canonical_topic: Optional[str] = None) -> str:
    """
    Retorna sempre o título editorial limpo do capítulo (`h1_title`), removendo eventual
    prefixo legado ('Capítulo N: ', 'Módulo N: '). Usa `canonical_topic` apenas como fallback
    se o arquivo não possuir H1.
    """
    raw_h1 = (h1_title or "").strip()
    if raw_h1:
        cleaned = re.sub(
            r"^(?:Cap[ií]tulo|M[oó]dulo|Unidade)\s+\d+\s*[:\-–—]\s*",
            "",
            raw_h1,
            flags=re.IGNORECASE,
        ).strip()
        if cleaned:
            return cleaned
    return (canonical_topic or "").strip()


def extract_ordinals(text: str) -> Set[str]:
    """Extrai modificadores ordinais (1, 2, 3) apenas como contexto de desambiguação, nunca como chave primária."""
    c = clean_text(text)
    ords: Set[str] = set()
    if re.search(r"\b(1o|1a|1º|1ª|primeiro|primeira)\b", c) or re.search(r"\b1\s*(?:grau|lei|guerra|serie|ano)\b", c) or re.search(r"\b(?:grau|lei|guerra|eixo|financeira|morfologia|protoctista)\s*(?:1|i)\b", c):
        ords.add("1")
    if re.search(r"\b(2o|2a|2º|2ª|segundo|segunda)\b", c) or re.search(r"\b2\s*(?:grau|lei|guerra|serie|ano)\b", c) or re.search(r"\b(?:grau|lei|guerra|eixo|financeira|morfologia|protoctista)\s*(?:2|ii)\b", c):
        ords.add("2")
    if re.search(r"\b(3o|3a|3º|3ª|terceiro|terceira)\b", c) or re.search(r"\b3\s*(?:grau|lei|serie|ano)\b", c) or re.search(r"\b(?:grau|lei|eixo|financeira|morfologia)\s*(?:3|iii)\b", c):
        ords.add("3")
    return ords


def tokenize(text: str) -> List[str]:
    """
    Extrai EXCLUSIVAMENTE tokens conceituais (sem dígitos isolados).
    Dígitos puros ('1', '2', '3', '135') NUNCA viram chaves de busca no índice invertido.
    """
    cleaned = clean_text(text)
    # Remove marcas de ordinal (já capturadas por extract_ordinals) para não poluir tokens conceituais
    cleaned = re.sub(r"\b(1o|1a|1º|1ª|2o|2a|2º|2ª|3o|3a|3º|3ª|primeiro|primeira|segundo|segunda|terceiro|terceira)\b", " ", cleaned)
    raw_tokens = [
        w for w in re.findall(r"[a-z0-9]+", cleaned)
        if len(w) > 1 and not w.isdigit()
    ]
    return [stem_pt(w) for w in raw_tokens]


@dataclass
class MatchResult:
    is_match: bool
    is_broad: bool
    canonical_topic: Optional[str] = None
    discipline: Optional[str] = None
    grade: Optional[str] = None
    ebook_path: Optional[str] = None
    exercise_path: Optional[str] = None
    chapter_id: Optional[str] = None
    score: float = 0.0
    coverage: float = 0.0
    options: Optional[List[str]] = None
    clean_names: Optional[List[str]] = None
    entries: Optional[List[Dict[str, Any]]] = None
    reason: Optional[str] = None


class CurriculumMatcher:
    def __init__(self, catalog_path: str = None):
        if not catalog_path:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            catalog_path = os.path.join(current_dir, "curriculum_catalog.json")
        self.catalog_path = catalog_path
        self.catalog: List[Dict[str, Any]] = []
        self.catalog_by_id: Dict[str, Dict[str, Any]] = {}
        self.inverted_index: Dict[str, List[int]] = {}
        self.idf: Dict[str, float] = {}
        self.vocab_by_prefix: Dict[str, List[str]] = {}
        self._entry_cache: List[Dict[str, Any]] = []
        self.load_catalog()

    def load_catalog(self, catalog_entries: Optional[List[Dict[str, Any]]] = None):
        if catalog_entries is not None:
            self.catalog = catalog_entries
        elif not os.path.exists(self.catalog_path):
            from build_catalog import build_catalog
            project_root = os.path.abspath(os.path.join(os.path.dirname(self.catalog_path), "..", ".."))
            content_dir = os.path.join(project_root, "content")
            self.catalog = build_catalog(content_dir, self.catalog_path)
        else:
            with open(self.catalog_path, "r", encoding="utf-8") as f:
                self.catalog = json.load(f)

        self.catalog_by_id = {}
        self.inverted_index = {}
        self._entry_cache = []
        doc_freq: Dict[str, int] = {}

        for idx, entry in enumerate(self.catalog):
            cid = entry.get("id")
            if cid:
                self.catalog_by_id[cid] = entry

            raw_title_tokens = [t for t in tokenize(entry.get("canonical_topic", "")) if t not in STOPWORDS]
            title_tokens = set(raw_title_tokens)
            h1_tokens = {t for t in tokenize(entry.get("h1_title", "")) if t not in STOPWORDS}
            kw_tokens: Set[str] = set()
            for kw in entry.get("keywords", []):
                kw_tokens.update(t for t in tokenize(kw) if t not in STOPWORDS)
            extra_tokens = {
                stem_pt(clean_text(t)) for t in entry.get("tokens", [])
                if t and not str(t).isdigit() and len(str(t)) > 1
            } - STOPWORDS

            all_tokens = (title_tokens | h1_tokens | kw_tokens | extra_tokens) - DISCIPLINE_STOP_TOKENS
            ordinals = extract_ordinals(entry.get("canonical_topic", "")) | extract_ordinals(entry.get("h1_title", ""))
            norm_disc = normalize_discipline_name(entry.get("discipline", "")) or entry.get("discipline", "")
            seg, grade_slug = extract_path_segment_and_grade(entry.get("ebook_path"), entry.get("id"))
            if not seg and entry.get("segment") in VALID_SEGMENTS:
                seg = entry.get("segment")
                grade_slug = entry.get("grade_slug")
            disp_title = clean_display_title(entry.get("h1_title"), entry.get("canonical_topic"))

            self._entry_cache.append({
                "raw_title_tokens": raw_title_tokens,
                "title_tokens": title_tokens - DISCIPLINE_STOP_TOKENS,
                "h1_tokens": h1_tokens - DISCIPLINE_STOP_TOKENS,
                "kw_tokens": kw_tokens - DISCIPLINE_STOP_TOKENS,
                "all_tokens": all_tokens,
                "ordinals": ordinals,
                "norm_disc": clean_text(norm_disc),
                "clean_title": clean_text(entry.get("canonical_topic", "")),
                "clean_h1": clean_text(entry.get("h1_title", "")),
                "segment": seg,
                "grade_slug": grade_slug,
                "display_title": disp_title,
            })

            for token in all_tokens:
                self.inverted_index.setdefault(token, []).append(idx)
                doc_freq[token] = doc_freq.get(token, 0) + 1

        n_docs = max(1, len(self.catalog))
        self.idf = {
            tok: math.log((n_docs + 1.0) / (df + 1.0)) + 1.0
            for tok, df in doc_freq.items()
        }

        # Índice de prefixos para busca fuzzy ultrarrápida em erros de digitação (ex: "quaratica" -> "quadratica")
        self.vocab_by_prefix = {}
        for tok in self.inverted_index:
            if len(tok) >= 4:
                self.vocab_by_prefix.setdefault(tok[0], []).append(tok)

    def get_by_id(self, chapter_id: str) -> Optional[Dict[str, Any]]:
        return self.catalog_by_id.get(chapter_id)

    def _fuzzy_resolve_token(self, token: str) -> Optional[str]:
        """Resolve typos em tokens conceituais (>= 5 chars) com precisão alta (>= 0.82)."""
        if token in self.inverted_index:
            return token
        if len(token) < 5:
            return None
        candidates = self.vocab_by_prefix.get(token[0], [])
        best_tok = None
        best_ratio = 0.0
        t_len = len(token)
        for cand in candidates:
            if abs(len(cand) - t_len) > 2:
                continue
            ratio = SequenceMatcher(None, token, cand).ratio()
            if ratio > best_ratio:
                best_ratio = ratio
                best_tok = cand
        if best_tok and best_ratio >= 0.82:
            return best_tok
        return None

    def _entry_to_dict(self, ent: Dict[str, Any], display_title: Optional[str] = None) -> Dict[str, Any]:
        disp = display_title or clean_display_title(ent.get("h1_title"), ent.get("canonical_topic"))
        seg, grade_slug = extract_path_segment_and_grade(ent.get("ebook_path"), ent.get("id"))
        return {
            "chapter_id": ent.get("id"),
            "canonical_topic": disp,
            "display_title": disp,
            "discipline": normalize_discipline_name(ent.get("discipline")) or ent.get("discipline"),
            "grade": ent.get("grade"),
            "segment": seg,
            "grade_slug": grade_slug,
            "ebook_path": ent.get("ebook_path"),
            "exercise_path": ent.get("exercise_path"),
        }

    def match(self, query: str, user_grade: str = None, session_discipline: str = None) -> MatchResult:
        if not query or not query.strip():
            return MatchResult(is_match=False, is_broad=False)

        # 0. Bloqueio de meta-perguntas sobre o acervo e consultas puramente numéricas
        q_stripped = query.strip()
        if re.fullmatch(r"[\d\s\.,\-\+\*\/\(\)=]+", q_stripped):
            return MatchResult(is_match=False, is_broad=False)
        if is_meta_query(q_stripped):
            return MatchResult(is_match=False, is_broad=False)

        # 1. Extração universal de disciplina em qualquer posição (sem depender de ':')
        extracted_disc, stripped_q = extract_discipline_and_clean_query(q_stripped)
        effective_disc = normalize_discipline_name(session_discipline) or extracted_disc
        effective_disc_clean = clean_text(effective_disc) if effective_disc else None

        # Se após remover o nome da disciplina não sobrou texto conceitual (ex: "matematica"), não casa capítulo
        working_query = stripped_q if (extracted_disc and stripped_q) else q_stripped
        if extracted_disc and not stripped_q:
            return MatchResult(is_match=False, is_broad=False)

        q_ordinals = extract_ordinals(q_stripped)
        raw_q_tokens = [
            t for t in tokenize(working_query)
            if t not in STOPWORDS and t not in DISCIPLINE_STOP_TOKENS
        ]
        # Deduplica preservando ordem
        seen_q: Set[str] = set()
        q_conceptual: List[str] = []
        for t in raw_q_tokens:
            if t not in seen_q:
                seen_q.add(t)
                q_conceptual.append(t)

        if not q_conceptual:
            return MatchResult(is_match=False, is_broad=False)

        # 2. Resolução exata ou fuzzy (>= 0.82) dos tokens da query
        resolved_tokens: List[Tuple[str, Optional[str], float]] = []
        max_idf = math.log(len(self.catalog) + 1.0) + 1.0
        for qt in q_conceptual:
            res_t = self._fuzzy_resolve_token(qt)
            weight = self.idf.get(res_t, max_idf) if res_t else max_idf
            resolved_tokens.append((qt, res_t, weight))

        total_query_idf = sum(w for _, _, w in resolved_tokens)
        if total_query_idf <= 0:
            return MatchResult(is_match=False, is_broad=False)

        # 3. Coleta de candidatos via índice invertido (apenas tokens conceituais reais)
        candidate_indices: Set[int] = set()
        for _, res_t, _ in resolved_tokens:
            if res_t:
                candidate_indices.update(self.inverted_index.get(res_t, []))

        if not candidate_indices:
            return MatchResult(is_match=False, is_broad=False)

        clean_q_working = clean_text(working_query)
        has_phrase_check = len(clean_q_working) >= 4
        phrase_re = re.compile(rf"\b{re.escape(clean_q_working)}\b") if has_phrase_check else None
        user_seg, user_grade_slug = parse_user_grade(user_grade)

        scored_candidates: List[Tuple[float, float, Dict[str, Any], str]] = []
        for idx in candidate_indices:
            entry = self.catalog[idx]
            ec = self._entry_cache[idx]

            # HARD-FILTER DE DISCIPLINA: Nunca vaza capítulo de outra disciplina quando a disciplina já é conhecida!
            if effective_disc_clean:
                e_disc = ec["norm_disc"]
                if not (effective_disc_clean == e_disc or effective_disc_clean in e_disc or e_disc in effective_disc_clean):
                    continue

            matched_idf = 0.0
            matched_count = 0
            matched_in_title_or_kw = 0
            score = 0.0

            for orig_t, res_t, weight in resolved_tokens:
                if not res_t or res_t not in ec["all_tokens"]:
                    continue
                matched_count += 1
                matched_idf += weight
                if res_t in ec["title_tokens"]:
                    matched_in_title_or_kw += 1
                    idx_in_title = ec["raw_title_tokens"].index(res_t) if res_t in ec["raw_title_tokens"] else 10
                    pos_bonus = max(1.0, 2.2 - (idx_in_title * 0.2))
                    score += weight * 3.0 * pos_bonus
                elif res_t in ec["h1_tokens"]:
                    matched_in_title_or_kw += 1
                    score += weight * 2.4
                elif res_t in ec["kw_tokens"]:
                    matched_in_title_or_kw += 1
                    score += weight * 2.2
                else:
                    score += weight * 0.9

            if matched_count == 0:
                continue

            coverage = matched_idf / total_query_idf

            # REGRA DE COBERTURA MÍNIMA (aniquila falsos matches como "progressao geometrica" -> "Figuras geometricas",
            # "reino plantae" -> "Protoctista", "juros simples" -> "Maquinas simples", "regras basicas nomenclatura" -> "Derivacao")
            if len(q_conceptual) >= 3:
                if coverage < 0.78:
                    continue
            elif len(q_conceptual) == 2:
                if coverage < 0.65:
                    continue
            else:
                # Query de 1 palavra: exige presença em título, H1 ou keywords (nunca apenas token perdido no corpo)
                if matched_in_title_or_kw == 0:
                    continue

            # Bônus de frase exata com fronteira de palavra (jamais substring cega!)
            if phrase_re:
                if phrase_re.search(ec["clean_title"]):
                    score += 10.0
                elif phrase_re.search(ec["clean_h1"]):
                    score += 7.0

            # Conflito de ordinais (1 vs 2 vs 3)
            e_ords = ec["ordinals"]
            if q_ordinals and e_ords:
                if q_ordinals.intersection(e_ords):
                    score += 8.0
                else:
                    score -= 25.0

            # Alinhamento Canônico em 2 Níveis (Segmento da pasta oficial + Série exata como desempate)
            if user_seg and ec.get("segment"):
                e_seg = ec["segment"]
                e_gslug = ec.get("grade_slug")
                if user_seg == e_seg:
                    score *= 1.35
                    if user_grade_slug and e_gslug and user_grade_slug == e_gslug:
                        score *= 1.12
                elif user_seg == "medio" and e_seg == "fundamental-1":
                    score *= 0.45
                elif user_seg == "fundamental-1" and e_seg in {"medio", "superior"}:
                    score *= 0.45
                else:
                    # Segmento diferente (ex: aluno do EM vs capítulo de EF2, ou vice-versa):
                    # reduz prioridade quando existe capítulo equivalente no segmento do aluno,
                    # sem jamais bloquear se o tema existir apenas no outro segmento.
                    score *= 0.65

            # Bônus proporcional à cobertura completa da query
            score *= (0.5 + 0.5 * coverage)

            if score >= 8.0:
                scored_candidates.append((score, coverage, entry, ec["display_title"]))

        scored_candidates.sort(key=lambda x: (x[0], x[1]), reverse=True)
        if not scored_candidates:
            return MatchResult(is_match=False, is_broad=False)

        top_score, top_cov, top_entry, top_display = scored_candidates[0]
        if top_score < 10.0:
            return MatchResult(is_match=False, is_broad=False)

        # Checagem de Desambiguação Orgânica (apenas quando múltiplos capítulos distintos empatam no topo)
        distinct_top: List[Tuple[Dict[str, Any], str]] = []
        seen_keys: Set[Tuple[str, str]] = set()
        for sc, cov, ent, disp_t in scored_candidates:
            if sc >= (top_score * 0.78) and sc >= 10.0:
                key = (ent.get("discipline", ""), disp_t)
                if key not in seen_keys:
                    seen_keys.add(key)
                    distinct_top.append((ent, disp_t))
            if len(distinct_top) >= 4:
                break

        # Só abre desambiguação se houver >= 2 capítulos distintos próximos no topo e a query for curta/ampla
        if len(distinct_top) >= 2 and len(q_conceptual) <= 2 and (scored_candidates[1][0] >= top_score * 0.82):
            options = []
            clean_names = []
            entries_meta = []
            for d_ent, d_disp in distinct_top:
                topic_name = d_disp
                disc_name = normalize_discipline_name(d_ent.get("discipline")) or d_ent.get("discipline", "")
                kw_hint = ", ".join(d_ent.get("keywords", [])[:3])
                desc = f"**{topic_name}** ({disc_name}: {kw_hint})" if kw_hint else f"**{topic_name}** ({disc_name})"
                options.append(desc)
                clean_names.append(topic_name)
                entries_meta.append(self._entry_to_dict(d_ent, display_title=d_disp))

            discs = {e["discipline"] for e in entries_meta if e.get("discipline")}
            display_broad = q_stripped if (extracted_disc and len(working_query.split()) == 1 and clean_text(extracted_disc) in clean_text(q_stripped) and ":" not in q_stripped and "-" not in q_stripped) else working_query.strip()
            return MatchResult(
                is_match=True,
                is_broad=True,
                canonical_topic=display_broad.capitalize(),
                discipline="Interdisciplinar" if len(discs) > 1 else (next(iter(discs)) if discs else None),
                score=top_score,
                coverage=top_cov,
                options=options,
                clean_names=clean_names,
                entries=entries_meta,
                reason="MULTIPLE_CURRICULAR_CHAPTERS"
            )

        return MatchResult(
            is_match=True,
            is_broad=False,
            canonical_topic=top_display,
            discipline=normalize_discipline_name(top_entry.get("discipline")) or top_entry.get("discipline"),
            grade=top_entry.get("grade"),
            ebook_path=top_entry.get("ebook_path"),
            exercise_path=top_entry.get("exercise_path"),
            chapter_id=top_entry.get("id"),
            score=top_score,
            coverage=top_cov,
        )

    def is_different_topic(self, current_topic: str, new_message: str, current_discipline: str = None) -> bool:
        """
        Determina se new_message expressa a intenção de trocar para um capítulo curricular
        distinto do current_topic da sessão monotemática.
        """
        if not current_topic or not new_message:
            return False

        msg_clean = clean_text(new_message)

        # 1. Comandos de controle, trilhas ou respostas isoladas NUNCA são troca de assunto
        if msg_clean in {"menu", "o menu", "voltar", "pausa", "continuar", "finalizar", "encerrar"} or msg_clean in {"1", "2", "3", "4", "5", "6"}:
            return False
        if any(msg_clean.startswith(f"{n}.") for n in ["1", "2", "3", "4", "5", "6"]):
            return False

        # 2. Perguntas pontuais de dúvida ou expressões de dificuldade NUNCA são troca de assunto
        if msg_clean.endswith("?") or any(msg_clean.startswith(qm) for qm in QUESTION_MARKERS):
            return False
        if any(w in msg_clean for w in ["nao entendi", "n entendi", "entendi nada", "explica de novo", "explica melhor"]):
            return False

        # 3. Match contra o catálogo (sem filtrar por disciplina para detectar troca de matéria também!)
        res = self.match(new_message, session_discipline=None)
        if not res.is_match:
            return False

        # Se o score for baixo ou difuso, não força troca
        if res.score < 12.0 or res.coverage < 0.70:
            return False

        curr_clean = clean_text(current_topic)
        new_clean = clean_text(res.canonical_topic or "")
        if curr_clean == new_clean:
            return False

        # Conflito explícito entre TODOS os pares de ordinais (1 vs 2 vs 3 — ex: Primeira Lei vs Terceira Lei!)
        c_ords = extract_ordinals(current_topic)
        n_ords = extract_ordinals(res.canonical_topic or "") | extract_ordinals(new_message)
        if c_ords and n_ords and not c_ords.intersection(n_ords):
            return True

        # Se for na mesma disciplina e houver alta sobreposição de termos conceituais, não é troca
        curr_disc_norm = clean_text(normalize_discipline_name(current_discipline) or "")
        new_disc_norm = clean_text(normalize_discipline_name(res.discipline) or "")
        if curr_disc_norm and new_disc_norm and curr_disc_norm == new_disc_norm:
            c_tokens = set(tokenize(current_topic)) - STOPWORDS - DISCIPLINE_STOP_TOKENS
            n_tokens = set(tokenize(res.canonical_topic or "")) - STOPWORDS - DISCIPLINE_STOP_TOKENS
            if len(c_tokens.intersection(n_tokens)) >= 2:
                return False

        if new_clean in curr_clean or curr_clean in new_clean:
            return False

        return True


curriculum_matcher = CurriculumMatcher()

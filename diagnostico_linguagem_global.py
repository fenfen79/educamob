# -*- coding: utf-8 -*-
"""
Diagnóstico Global de Adequação Linguística e Simplicidade Didática (Read-Only)
Abrange TODOS os segmentos da Educamob Escola Digital:
- Ensino Fundamental 1 (5º Ano)
- Ensino Fundamental 2 (6º ao 9º Ano)
- Ensino Médio (1ª a 3ª Série / Volume Único)
"""

import os, sys, re
from collections import defaultdict, Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
CONTENT_DIR = os.path.join(BASE_DIR, "content")

# 1. Termos de "Concursês", Burocráticos, Pedantes ou Desnecessariamente Rebuscados
# Proibidos ou desaconselhados em TODOS os segmentos (inclusive Ensino Médio), pois dificultam a leitura sem agregar valor científico
TERMOS_PEDANTES_UNIVERSAIS = [
    r"\bsupracitad[oa]s?\b", r"\boutrossim\b", r"\bdestarte\b", r"\bprecípu[oa]s?\b",
    r"\bconsubstancia\w*\b", r"\bdepreende-se\b", r"\binfere-se\s+que\s+a\s+assertiva\b",
    r"\bassertiva\b", r"\bmormente\b", r"\bno\s+tocante\s+a\b", r"\batinente\w*\b",
    r"\bconcernente\w*\b", r"\bdirimir\b", r"\benseja\w*\b", r"\bauferir\b",
    r"\bprescind\w*\b", r"\bimprescind\w*\b", r"\binexor\w*\b", r"\bidiossincra\w*\b",
    r"\banátema\b", r"\bprerrogativa\w*\b", r"\bcorrobor\w*\b", r"\bintrínsec[oa]s?\b",
    r"\bextrínsec[oa]s?\b", r"\bdicotomi\w*\b", r"\bsubjacente\w*\b", r"\befêmer[oa]s?\b",
    r"\bmitigar\b", r"\bfomentar\b", r"\bhegemônic\w*\b", r"\bepistemológic\w*\b",
    r"\bontológic\w*\b", r"\baxiológic\w*\b", r"\bteleológic\w*\b", r"\bhermenêutic\w*\b",
    r"\bpropedêutic\w*\b", r"\bvernáculo\b", r"\bqui-la\b", r"\bfi-lo\b", r"\bfizerdes\b",
    r"\baqueloutro\w*\b"
]

# 2. Metalinguagem e Abstrações Inadequadas para o 5º Ano (10 anos)
TERMOS_INADEQUADOS_5ANO = [
    r"\balomorfi\w*\b", r"\bdesinência\w*\b", r"\bvogal\s+temática\b",
    r"\benclític\w*\b", r"\bproclític\w*\b", r"\bmesóclise\b", r"\bênclise\b", r"\bpróclise\b",
    r"\banafóric\w*\b", r"\bcatanfóric\w*\b", r"\bcatafóric\w*\b", r"\bendofóric\w*\b",
    r"\banáfora\b", r"\bcatáfora\b", r"\bdeixis\b", r"\bdêitic\w*\b",
    r"\bmorfossint\w*\b", r"\badjunto\s+adnominal\b", r"\bobjeto\s+direto\b",
    r"\bobjeto\s+indireto\b", r"\bsujeito\s+desinencial\b", r"\btransitividade\b",
    r"\bregência\s+verbal\b", r"\bpredicativo\b", r"\blexical\b", r"\beufoni\w*\b",
    r"\beufônic\w*\b", r"\boração\s+reduzida\b", r"\boração\s+coordenada\b",
    r"\boração\s+subordinada\b", r"\bverbo\s+defectivo\b", r"\bforma\s+defectiva\b",
    r"\bpostulado\b", r"\baxioma\b", r"\bincógnita\b", r"\bpolinômio\b",
    r"\bestamental\b", r"\bantropocêntric\w*\b", r"\bgeocêntric\w*\b", r"\bheliocêntric\w*\b"
]

# 3. Termos excessivamente densos para 6º e 7º Anos (11-12 anos)
TERMOS_INADEQUADOS_6_7_ANO = [
    r"\balomorfi\w*\b", r"\bendofóric\w*\b", r"\bdeixis\b", r"\bdêitic\w*\b",
    r"\boração\s+reduzida\b", r"\bmesóclise\b", r"\bepistemológic\w*\b",
    r"\bestamental\b", r"\bmacroeconômic\w*\b", r"\bgeopolític\w*\s+multipolar\b"
]

all_ex_files = []
for root, dirs, files in os.walk(CONTENT_DIR):
    for f in files:
        if f.endswith("-exercicios.md"):
            all_ex_files.append(os.path.join(root, f))

all_ex_files.sort()
print(f"Total de arquivos de exercícios encontrados no repositório: {len(all_ex_files)}\n")

stats_by_segment = defaultdict(lambda: {
    "files": 0,
    "questions": 0,
    "files_with_pedantic": 0,
    "questions_with_pedantic": 0,
    "files_with_age_mismatch": 0,
    "questions_with_age_mismatch": 0,
    "long_enunciados_count": 0,
    "pedantic_terms_counter": Counter(),
    "age_terms_counter": Counter(),
    "sample_issues": []
})

for fpath in all_ex_files:
    rel = os.path.relpath(fpath, CONTENT_DIR).replace("\\", "/")
    parts = rel.split("/")
    # Ex: fundamental-1/5-ano/matematica/... ou ensino-medio/1-serie/fisica/...
    nivel = parts[0] if len(parts) > 0 else "outros"
    serie = parts[1] if len(parts) > 1 else "outros"
    disc = parts[2] if len(parts) > 2 else "outros"
    
    if nivel == "ensino-medio" and serie not in ["1-serie", "2-serie", "3-serie", "volume-unico"]:
        # As vezes é ensino-medio/fisica/fisica-1/...
        disc = parts[1]
        serie = parts[2] if len(parts) > 2 else "medio"

    seg_key = f"{nivel} | {serie} | {disc}"
    st = stats_by_segment[seg_key]
    st["files"] += 1

    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    blocos = re.split(r"### Questão (\d+)", content)
    file_has_pedantic = False
    file_has_age_mismatch = False

    # blocos[0] é header, depois pares (num, texto_bloco)
    for idx in range(1, len(blocos), 2):
        q_num = blocos[idx]
        q_block = blocos[idx + 1]
        st["questions"] += 1

        # Separa enunciado+alternativas do gabarito
        partes_gab = q_block.split("> **Gabarito:**")
        corpo_visivel = partes_gab[0] if partes_gab else q_block
        texto_total_q = q_block

        # Extrai apenas enunciado para medir comprimento
        bloco_sem_tag = re.sub(r'<!--.*?-->', '', corpo_visivel, flags=re.DOTALL).strip()
        m_enunc = re.search(r'^(.*?)(?=\n\s*(?:\*\*|-)?\s*\(?[aA][\)\.])', bloco_sem_tag, re.DOTALL)
        enunciado = m_enunc.group(1).strip() if m_enunc else bloco_sem_tag.split('\n\n')[0].strip()

        # Checa enunciados excessivamente longos (> 280 chars no 5º ano, > 350 no EF2, > 450 no EM)
        limit_ideal = 260 if "5-ano" in rel else (330 if "fundamental-2" in rel else 420)
        if len(enunciado) > limit_ideal:
            st["long_enunciados_count"] += 1

        # 1. Checa termos pedantes universais
        found_pedantic = []
        for pat in TERMOS_PEDANTES_UNIVERSAIS:
            for m in re.finditer(pat, texto_total_q, re.IGNORECASE):
                termo = m.group(0).lower()
                found_pedantic.append(termo)
                st["pedantic_terms_counter"][termo] += 1

        if found_pedantic:
            file_has_pedantic = True
            st["questions_with_pedantic"] += 1
            if len(st["sample_issues"]) < 5:
                st["sample_issues"].append((os.path.basename(fpath), q_num, "Pedantismo/Rebuscado", list(set(found_pedantic)), enunciado[:110]))

        # 2. Checa inadequação específica de série
        found_age = []
        if "5-ano" in rel:
            for pat in TERMOS_INADEQUADOS_5ANO:
                for m in re.finditer(pat, texto_total_q, re.IGNORECASE):
                    termo = m.group(0).lower()
                    found_age.append(termo)
                    st["age_terms_counter"][termo] += 1
        elif "6-ano" in rel or "7-ano" in rel:
            for pat in TERMOS_INADEQUADOS_6_7_ANO:
                for m in re.finditer(pat, texto_total_q, re.IGNORECASE):
                    termo = m.group(0).lower()
                    found_age.append(termo)
                    st["age_terms_counter"][termo] += 1

        if found_age:
            file_has_age_mismatch = True
            st["questions_with_age_mismatch"] += 1
            if len(st["sample_issues"]) < 8:
                st["sample_issues"].append((os.path.basename(fpath), q_num, "Extrapolação Etária", list(set(found_age)), enunciado[:110]))

    if file_has_pedantic:
        st["files_with_pedantic"] += 1
    if file_has_age_mismatch:
        st["files_with_age_mismatch"] += 1

print("=" * 100)
print(f"{'SEGMENTO / SÉRIE / DISCIPLINA':<45} | {'LISTAS':<6} | {'QUEST.':<6} | {'Q. REBUSC.':<10} | {'Q. IDADE':<9} | {'ENUNC. LONGOS'}")
print("=" * 100)

tot_files = 0
tot_q = 0
tot_ped = 0
tot_age = 0
tot_long = 0

for seg_key in sorted(stats_by_segment.keys()):
    st = stats_by_segment[seg_key]
    tot_files += st["files"]
    tot_q += st["questions"]
    tot_ped += st["questions_with_pedantic"]
    tot_age += st["questions_with_age_mismatch"]
    tot_long += st["long_enunciados_count"]
    print(f"{seg_key:<45} | {st['files']:<6} | {st['questions']:<6} | {st['questions_with_pedantic']:<10} | {st['questions_with_age_mismatch']:<9} | {st['long_enunciados_count']}")

print("=" * 100)
print(f"{'TOTAL GERAL':<45} | {tot_files:<6} | {tot_q:<6} | {tot_ped:<10} | {tot_age:<9} | {tot_long}")
print("=" * 100)

print("\n--> TOP TERMOS REBUSCADOS / PEDANTES ENCONTRADOS EM TODO O ACERVO:")
global_ped = Counter()
global_age = Counter()
for st in stats_by_segment.values():
    global_ped.update(st["pedantic_terms_counter"])
    global_age.update(st["age_terms_counter"])

for termo, cnt in global_ped.most_common(25):
    print(f"  - '{termo}': {cnt} ocorrências")

print("\n--> TOP TERMOS DE EXTRAPOLAÇÃO ETÁRIA (5º ao 7º ANO):")
for termo, cnt in global_age.most_common(25):
    print(f"  - '{termo}': {cnt} ocorrências")

print("\n--> AMOSTRAS POR SEGMENTO COM OCORRÊNCIAS:")
for seg_key in sorted(stats_by_segment.keys()):
    st = stats_by_segment[seg_key]
    if st["sample_issues"]:
        print(f"\n[{seg_key}]")
        for fname, qn, tipo, termos, enunc_preview in st["sample_issues"][:3]:
            print(f"  * {fname} (Q{qn}) [{tipo}: {', '.join(termos)}] -> \"{enunc_preview}...\"")

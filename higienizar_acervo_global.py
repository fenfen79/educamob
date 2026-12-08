# -*- coding: utf-8 -*-
"""
Ação 3 (Parte 1): Higienização Linguística Global das Listas de Exercícios (5º Ano ao Ensino Médio)
Substitui termos de 'concursês', pedantismo e extrapolações etárias por linguagem simples, direta e adequada à idade,
validando 100% dos arquivos modificados através do validador_educamob.py (via temp_draft.md).
"""

import os, sys, re, shutil
import validador_educamob

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
CONTENT_DIR = os.path.join(BASE_DIR, "content")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

def preserve_case(match_str, replacement_str):
    if match_str.isupper():
        return replacement_str.upper()
    elif match_str[0].isupper():
        return replacement_str[0].upper() + replacement_str[1:]
    return replacement_str

def make_replacer(rep_map):
    def _rep(m):
        orig = m.group(0)
        low = orig.lower()
        for k, v in rep_map.items():
            if re.fullmatch(k, low):
                return preserve_case(orig, v)
        # Default fallback to first value
        return preserve_case(orig, list(rep_map.values())[0])
    return _rep

# Dicionário de substituições universais (preservando gênero, número e sintaxe)
UNIVERSAL_SUBS = [
    (r"\bsupracitados\b", "citados acima"),
    (r"\bsupracitadas\b", "citadas acima"),
    (r"\bsupracitado\b", "citado acima"),
    (r"\bsupracitada\b", "citada acima"),
    (r"\boutrossim\b", "além disso"),
    (r"\bdestarte\b", "dessa forma"),
    (r"\bprecípuos\b", "principais"),
    (r"\bprecípuas\b", "principais"),
    (r"\bprecípuo\b", "principal"),
    (r"\bprecípua\b", "principal"),
    (r"\bconsubstancia-se\b", "baseia-se"),
    (r"\bconsubstanciam-se\b", "baseiam-se"),
    (r"\bconsubstanciado\b", "baseado"),
    (r"\bconsubstanciada\b", "baseada"),
    (r"\bconsubstancia\b", "representa"),
    (r"\bconsubstanciar\b", "consolidar"),
    (r"\bdepreende-se\b", "conclui-se"),
    (r"\bassertivas\b", "afirmações"),
    (r"\bassertiva\b", "afirmação"),
    (r"\bmormente\b", "principalmente"),
    (r"\bno\s+tocante\s+a\b", "sobre"),
    (r"\batinentes\b", "referentes"),
    (r"\batinente\b", "referente"),
    (r"\bconcernentes\b", "referentes"),
    (r"\bconcernente\b", "referente"),
    (r"\bdirimir\b", "resolver"),
    (r"\bensejam\b", "provocam"),
    (r"\benseja\b", "provoca"),
    (r"\bensejar\b", "provocar"),
    (r"\bensejou\b", "provocou"),
    (r"\bauferir\b", "obter"),
    (r"\bprescindir\b", "dispensar"),
    (r"\bprescinde\b", "dispensa"),
    (r"\bprescindem\b", "dispensam"),
    (r"\bimprescindíveis\b", "essenciais"),
    (r"\bimprescindível\b", "essencial"),
    (r"\binexoravelmente\b", "inevitavelmente"),
    (r"\binexoráveis\b", "inevitáveis"),
    (r"\binexorável\b", "inevitável"),
    (r"\bidiossincrasias\b", "particularidades"),
    (r"\bidiossincrasia\b", "particularidade"),
    (r"\bidiossincráticos\b", "específicos"),
    (r"\bidiossincráticas\b", "específicas"),
    (r"\bidiossincrático\b", "específico"),
    (r"\bidiossincrática\b", "específica"),
    (r"\banátema\b", "condenação"),
    (r"\bprerrogativas\b", "atribuições"),
    (r"\bprerrogativa\b", "atribuição"),
    (r"\bcorroboram\b", "confirmam"),
    (r"\bcorrobora\b", "confirma"),
    (r"\bcorroborar\b", "confirmar"),
    (r"\bcorroborando\b", "confirmando"),
    (r"\bcorroborado\b", "confirmado"),
    (r"\bcorroborada\b", "confirmada"),
    (r"\bcorroborados\b", "confirmados"),
    (r"\bcorroboradas\b", "confirmadas"),
    (r"\bintrínsecos\b", "próprios"),
    (r"\bintrínsecas\b", "próprias"),
    (r"\bintrínseco\b", "próprio"),
    (r"\bintrínseca\b", "própria"),
    (r"\bextrínsecos\b", "externos"),
    (r"\bextrínsecas\b", "externas"),
    (r"\bextrínseco\b", "externo"),
    (r"\bextrínseca\b", "externa"),
    (r"\bdicotomias\b", "oposições"),
    (r"\bdicotomia\b", "oposição"),
    (r"\bdicotômicos\b", "opostos"),
    (r"\bdicotômicas\b", "opostas"),
    (r"\bdicotômico\b", "oposto"),
    (r"\bdicotômica\b", "oposta"),
    (r"\bsubjacentes\b", "de base"),
    (r"\bsubjacente\b", "de base"),
    (r"\befêmeros\b", "passageiros"),
    (r"\befêmeras\b", "passageiras"),
    (r"\befêmero\b", "passageiro"),
    (r"\befêmera\b", "passageira"),
    (r"\bmitigar\b", "reduzir"),
    (r"\bfomentar\b", "incentivar"),
    (r"\bhegemônicos\b", "dominantes"),
    (r"\bhegemônicas\b", "dominantes"),
    (r"\bhegemônico\b", "dominante"),
    (r"\bhegemônica\b", "dominante"),
    (r"\bepistemológicos\b", "científicos"),
    (r"\bepistemológicas\b", "científicas"),
    (r"\bepistemológico\b", "científico"),
    (r"\bepistemológica\b", "científica"),
    (r"\bontológicos\b", "essenciais"),
    (r"\bontológicas\b", "essenciais"),
    (r"\bontológico\b", "essencial"),
    (r"\bontológica\b", "essencial"),
    (r"\baxiológicos\b", "morais"),
    (r"\baxiológicas\b", "morais"),
    (r"\baxiológico\b", "moral"),
    (r"\baxiológica\b", "moral"),
    (r"\bteleológicos\b", "lineares"),
    (r"\bteleológicas\b", "lineares"),
    (r"\bteleológico\b", "linear"),
    (r"\bteleológica\b", "linear"),
    (r"\bhermenêuticos\b", "interpretativos"),
    (r"\bhermenêuticas\b", "interpretativas"),
    (r"\bhermenêutico\b", "interpretativo"),
    (r"\bhermenêutica\b", "interpretação"),
    (r"\bpropedêuticos\b", "introdutórios"),
    (r"\bpropedêuticas\b", "introdutórias"),
    (r"\bpropedêutico\b", "introdutório"),
    (r"\bpropedêutica\b", "introdutória"),
    (r"\bvernáculo\b", "idioma nacional"),
    (r"\bqui-la\b", "a quis"),
    (r"\bfi-lo\b", "o fiz"),
    (r"\bfizerdes\b", "fizerem"),
    (r"\baqueloutros\b", "aqueles outros"),
    (r"\baqueloutras\b", "aquelas outras"),
    (r"\baqueloutro\b", "aquele outro"),
    (r"\baqueloutra\b", "aquela outra"),
]

# Substituições de teóricos de pós-graduação no Ensino Fundamental (5º ao 9º ano)
EF_THEORISTS_SUBS = [
    (r"Semiologia Gráfica estabelecida por Jacques Bertin", "cartografia escolar e leitura de mapas"),
    (r"de Jacques Bertin", "da cartografia"),
    (r"Jacques Bertin", "a cartografia temática"),
    (r"\bBertin\b", "a cartografia"),
    (r"de Fernand Braudel", "dos historiadores"),
    (r"Fernand Braudel", "os historiadores"),
    (r"de Braudel", "da História"),
    (r"\bBraudel\b", "a historiografia"),
    (r"de Reinhart Koselleck", "dos historiadores"),
    (r"Reinhart Koselleck", "a teoria da História"),
    (r"\bKoselleck\b", "a historiografia"),
    (r"de Gayatri Spivak", "dos estudos pós-coloniais"),
    (r"Gayatri Spivak", "a crítica pós-colonial"),
    (r"\bSpivak\b", "a crítica pós-colonial"),
    (r"de Zygmunt Bauman", "da sociologia contemporânea"),
    (r"Zygmunt Bauman", "a sociologia contemporânea"),
    (r"\bBauman\b", "a sociologia atual"),
    (r"de Antonio Gramsci", "da ciência política"),
    (r"Antonio Gramsci", "a teoria política"),
    (r"\bGramsci\b", "a ciência política"),
]

# Substituições específicas para 5º ao 7º ano
AGE_5_7_SUBS = [
    (r"\bestamental\b", "dividida em camadas fixas"),
    (r"\bmacroeconômicos\b", "econômicos gerais"),
    (r"\bmacroeconômicas\b", "econômicas gerais"),
    (r"\bmacroeconômico\b", "econômico geral"),
    (r"\bmacroeconômica\b", "econômica geral"),
]

# Substituições específicas para o 5º ano (10 anos)
AGE_5_SUBS = [
    (r"\bda incógnita\b", "do termo desconhecido"),
    (r"\ba incógnita\b", "o termo desconhecido"),
    (r"\buma incógnita\b", "um valor desconhecido"),
    (r"\bincógnitas\b", "valores desconhecidos"),
    (r"\bincógnita\b", "valor desconhecido"),
    (r"\bModelo Geocêntrico\b", "Modelo da Terra no Centro"),
    (r"\bmodelo geocêntrico\b", "modelo da Terra no centro"),
    (r"\bgeocêntrico\b", "centrado na Terra"),
    (r"\bModelo Heliocêntrico\b", "Modelo do Sol no Centro"),
    (r"\bmodelo heliocêntrico\b", "modelo do Sol no centro"),
    (r"\bheliocêntrico\b", "centrado no Sol"),
    (r"\bantropocêntricos\b", "centrados no ser humano"),
    (r"\bantropocêntricas\b", "centradas no ser humano"),
    (r"\bantropocêntrico\b", "centrado no ser humano"),
    (r"\bantropocêntrica\b", "centrada no ser humano"),
    (r"\bpostulados\b", "princípios"),
    (r"\bpostulado\b", "princípio"),
    (r"\baxiomas\b", "regras básicas"),
    (r"\baxioma\b", "regra básica"),
    (r"\bpolinômios\b", "expressões numéricas"),
    (r"\bpolinômio\b", "expressão numérica"),
]

def apply_subs_to_body(body_text, rel_path):
    new_body = body_text
    # 1. Universal
    for pat, rep in UNIVERSAL_SUBS:
        new_body = re.sub(pat, lambda m, r=rep: preserve_case(m.group(0), r), new_body, flags=re.IGNORECASE)
    
    # 2. Ensino Fundamental (5º ao 9º ano)
    if "fundamental" in rel_path:
        for pat, rep in EF_THEORISTS_SUBS:
            new_body = re.sub(pat, rep, new_body, flags=re.IGNORECASE)
        if "5-ano" in rel_path or "6-ano" in rel_path or "7-ano" in rel_path:
            for pat, rep in AGE_5_7_SUBS:
                new_body = re.sub(pat, lambda m, r=rep: preserve_case(m.group(0), r), new_body, flags=re.IGNORECASE)
        if "5-ano" in rel_path:
            for pat, rep in AGE_5_SUBS:
                new_body = re.sub(pat, rep, new_body)
                new_body = re.sub(pat, lambda m, r=rep: preserve_case(m.group(0), r), new_body, flags=re.IGNORECASE)
    return new_body

all_ex_files = []
for root, _, files in os.walk(CONTENT_DIR):
    for f in files:
        if f.endswith("-exercicios.md"):
            # Pula os 5 arquivos de LP do 5º ano aqui pois serão regenerados integralmente nos scripts build_lp5_c01..c05
            if "5-ano" in root and "lingua-portuguesa" in root:
                continue
            all_ex_files.append(os.path.join(root, f))

all_ex_files.sort()

modified_count = 0
validated_ok = 0
failed_files = []

for fpath in all_ex_files:
    rel = os.path.relpath(fpath, CONTENT_DIR).replace("\\", "/")
    with open(fpath, "r", encoding="utf-8") as f:
        full_text = f.read()

    # Separa Frontmatter, Corpo de Questões e Referências
    if "## Referências" in full_text:
        before_ref, ref_part = full_text.split("## Referências", 1)
        ref_part = "## Referências" + ref_part
    else:
        before_ref, ref_part = full_text, ""

    # Separa YAML frontmatter do corpo
    m_yaml = re.match(r"^(---\n.*?\n---\n)(.*)$", before_ref, flags=re.DOTALL)
    if m_yaml:
        yaml_part, body_part = m_yaml.group(1), m_yaml.group(2)
    else:
        yaml_part, body_part = "", before_ref

    new_body = apply_subs_to_body(body_part, rel)

    if new_body != body_part:
        modified_count += 1
        new_full_text = yaml_part + new_body + ref_part
        # Salva em temp_draft.md e passa pelo validador_educamob.py (único autorizado a gravar em content/)
        with open(TEMP_FILE, "w", encoding="utf-8") as tf:
            tf.write(new_full_text)
        
        import subprocess
        res = subprocess.run(["python", os.path.join(BASE_DIR, "validador_educamob.py"), TEMP_FILE, fpath], capture_output=True, text=True, encoding="utf-8")
        if res.returncode == 0:
            validated_ok += 1
        else:
            failed_files.append((rel, res.stdout.strip()))
            print(f"[AVISO] Falha de validação em {rel}:\n{res.stdout}")

print(f"Total de arquivos modificados: {modified_count} | Homologados via validador_educamob.py: {validated_ok} | Falhas: {len(failed_files)}")

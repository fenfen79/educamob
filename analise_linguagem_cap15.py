import os
import re

FILE_PATH = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\biologia\cap-15-nucleo-celular-cromossomos-cariotipo\ebooks\em-bio-c15-obj1-nucleo-celular-cromossomos-cariotipo-exercicios.md"

with open(FILE_PATH, "r", encoding="utf-8") as f:
    text = f.read()

# Dividir por questoes
questions = []
# Pegar todas as questoes
q_blocks = re.split(r'### Questão \d+', text)[1:]
q_nums = re.findall(r'### Questão (\d+)', text)

print(f"Total de questoes encontradas: {len(q_nums)}")

stats = {
    "basico": {"enun_lens": [], "alt_lens": [], "words": 0},
    "intermediario": {"enun_lens": [], "alt_lens": [], "words": 0},
    "dificil": {"enun_lens": [], "alt_lens": [], "words": 0}
}

parsed_questions = []

for num_str, block in zip(q_nums, q_blocks):
    num = int(num_str)
    if num <= 20:
        level = "basico"
    elif num <= 40:
        level = "intermediario"
    else:
        level = "dificil"
        
    # separar enunciado das alternativas
    m_enun = re.search(r'^\s*([\s\S]*?)(?=\n[a-e]\))', block)
    enun = m_enun.group(1).strip() if m_enun else ""
    
    # alternativas
    alts = re.findall(r'^[a-e]\)\s*(.*)', block, re.MULTILINE)
    
    # gabarito
    m_gab = re.search(r'\*\*Gabarito:\*\*\s*([A-E])', block)
    gab = m_gab.group(1) if m_gab else ""
    
    # resolucao
    m_res = re.search(r'\*\*Resolução.*?\*\*:?\s*([\s\S]*?)(?=<!-- id:|$)', block)
    res = m_res.group(1).strip() if m_res else ""
    
    stats[level]["enun_lens"].append(len(enun))
    stats[level]["words"] += len(enun.split())
    for a in alts:
        stats[level]["alt_lens"].append(len(a.strip()))
        stats[level]["words"] += len(a.split())
        
    parsed_questions.append({
        "num": num,
        "level": level,
        "enun": enun,
        "alts": alts,
        "gab": gab,
        "res": res
    })

print("\n--- ESTATISTICAS POR NIVEL ---")
for lvl in ["basico", "intermediario", "dificil"]:
    e_lens = stats[lvl]["enun_lens"]
    a_lens = stats[lvl]["alt_lens"]
    print(f"\n[{lvl.upper()}] (20 questoes):")
    print(f"  Enunciados: min={min(e_lens)}, max={max(e_lens)}, media={sum(e_lens)/len(e_lens):.1f} caracteres")
    print(f"  Alternativas: min={min(a_lens)}, max={max(a_lens)}, media={sum(a_lens)/len(a_lens):.1f} caracteres")
    print(f"  Total palavras (enunciados + alts): {stats[lvl]['words']}")

# Buscar termos técnicos específicos e verificar vocabulário
vocab = set(re.findall(r'[a-zA-ZáéíóúâêîôûãõçÁÉÍÓÚÂÊÎÔÛÃÕÇ\-]{4,}', text.lower()))

tech_sample = [w for w in vocab if any(k in w for k in [
    'cario', 'nucleol', 'histon', 'cromatin', 'heterocrom', 'eucrom',
    'cinetoc', 'centrom', 'telomer', 'satelit', 'acrocentr', 'metacentr',
    'submetacentr', 'telocentr', 'colquicin', 'cariotip', 'idiogram',
    'transloc', 'aneuploid', 'trissomi', 'monossomi', 'down', 'turner',
    'klinefelter', 'poro', 'importin', 'exportin', 'lamina', 'lamina'
])]
print(f"\nTotal termos biologicos especializados mapeados: {len(tech_sample)}")
print("Amostra de termos:", sorted(list(tech_sample))[:30])

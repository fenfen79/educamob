import os
import re

FILE_PATH = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\biologia\cap-15-nucleo-celular-cromossomos-cariotipo\ebooks\em-bio-c15-obj1-nucleo-celular-cromossomos-cariotipo-exercicios.md"

with open(FILE_PATH, "r", encoding="utf-8") as f:
    text = f.read()

q_blocks = re.split(r'### Questão \d+', text)[1:]
q_nums = re.findall(r'### Questão (\d+)', text)

for num, block in zip(q_nums, q_blocks):
    m_enun = re.search(r'^\s*([\s\S]*?)(?=\n[a-e]\))', block)
    enun = m_enun.group(1).strip() if m_enun else ""
    first_line = enun.replace("\n", " ")[:120]
    m_gab = re.search(r'\*\*Gabarito:\*\*\s*([A-E])', block)
    gab = m_gab.group(1) if m_gab else "?"
    print(f"Q{int(num):02d} (gab {gab}): {first_line}...")

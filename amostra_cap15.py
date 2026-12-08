import os
import re

FILE_PATH = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\biologia\cap-15-nucleo-celular-cromossomos-cariotipo\ebooks\em-bio-c15-obj1-nucleo-celular-cromossomos-cariotipo-exercicios.md"

with open(FILE_PATH, "r", encoding="utf-8") as f:
    text = f.read()

def show_q(num):
    m = re.search(rf'### Questão {num:02d}|### Questão {num}\b', text)
    if not m:
        m = re.search(rf'### Questão {num}', text)
    if m:
        start = m.start()
        # next questao
        m_next = re.search(r'### Questão \d+', text[start+15:])
        end = start + 15 + m_next.start() if m_next else len(text)
        print(f"==================== QUESTÃO {num} ====================")
        print(text[start:end].strip())
        print()

for q in [1, 5, 10, 18, 21, 28, 35, 40, 41, 45, 50, 58]:
    show_q(q)

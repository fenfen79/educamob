# -*- coding: utf-8 -*-
import re

targets = [
    (r'content\medio\volume-unico\matematica\cap-02-logica\ebooks\logica-exercicios.md', 20),
    (r'content\medio\volume-unico\matematica\cap-07-expressoes-equacoes-inequacoes\ebooks\expressoes-equacoes-inequacoes-exercicios.md', 20),
    (r'content\medio\volume-unico\matematica\cap-19-sistemas-lineares-e-programacao-linear\ebooks\sistemas-lineares-e-programacao-linear-exercicios.md', 40),
    (r'content\medio\volume-unico\matematica\cap-27-triangulos-e-congruencia\ebooks\triangulos-e-congruencia-exercicios.md', 20),
]

for fpath, q_num in targets:
    with open(fpath, 'r', encoding='utf-8') as f:
        text = f.read()
    print("="*50)
    print(f"{fpath.split(chr(92))[-1]} Q{q_num}:")
    
    # Question text
    pat_q = rf'(<!-- id: q{q_num:02d}\b.*?)(?=(?:<!-- id: q\d+|## Gabarito|## N[ií]vel|\Z))'
    m_q = re.search(pat_q, text, re.DOTALL)
    if m_q:
        print("--- QUESTION BLOCK ---")
        print(m_q.group(1).strip())
        
    # Gabarito & Resolucao
    pat_g = rf'(\*\*Quest[^\n]*\s+{q_num}\*\*\s*\n.*?(?=\n\n\*\*Quest|\n##|\Z))'
    m_g = re.search(pat_g, text, re.DOTALL)
    if m_g:
        print("--- GABARITO & RESOLUCAO ---")
        print(m_g.group(1).strip())

# -*- coding: utf-8 -*-
with open('content/fundamental-2/6-ano/matematica/cap-15-retas-paralelas-perpendiculares/ebooks/ef06ma22-ef06ma23-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
q_tags = re.findall(r'<!-- id: q\d+.*?-->', text)
print(f"Total id tags: {len(q_tags)}")

q_heads = re.findall(r'### Questão \d+', text)
print(f"Total Questão headers: {len(q_heads)}")

gabs = re.findall(r'\*\*Gabarito:\*\*', text)
print(f"Total Gabarito headers: {len(gabs)}")

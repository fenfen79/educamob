# -*- coding: utf-8 -*-
with open(r'content\medio\volume-unico\matematica\cap-02-logica\ebooks\logica-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'<!-- id: q20\b.*?(?=(?:<!-- id: q\d+|## Gabarito|## N[ií]vel|\Z))', text, re.DOTALL)
if m:
    print("Q20 in logica:")
    print(m.group(0))

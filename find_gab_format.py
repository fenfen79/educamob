# -*- coding: utf-8 -*-
with open(r'content\medio\volume-unico\matematica\cap-01-conjuntos\ebooks\conjuntos-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'##\s*Gabarito.*', text, re.DOTALL)
if m:
    print("Found ## Gabarito section:")
    print(m.group(0)[:500])
else:
    print("No ## Gabarito section, searching for Gabarito occurrences:")
    for l in text.splitlines():
        if 'Gabarito' in l or 'gabarito' in l:
            print(" ", l[:100])

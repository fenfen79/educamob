# -*- coding: utf-8 -*-
with open('content/fundamental-2/6-ano/matematica/cap-15-retas-paralelas-perpendiculares/ebooks/ef06ma22-ef06ma23-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
tokens = re.split(r'(<!-- id: q\d+[^>]*-->)', text)
b55 = tokens[2*55]
print("All lines in b55:")
for l in b55.splitlines():
    if 'Gabarito' in l or 'Quest' in l or 'a)' in l or 'b)' in l or 'c)' in l:
        print(repr(l))

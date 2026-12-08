# -*- coding: utf-8 -*-
with open(r'content\medio\volume-unico\matematica\cap-01-conjuntos\ebooks\conjuntos-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
tokens = re.split(r'(<!-- id: q\d+[^>]*-->)', text)
print("Q01 in conjuntos:")
print(tokens[2][:400])

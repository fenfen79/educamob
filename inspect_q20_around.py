# -*- coding: utf-8 -*-
with open(r'content\medio\volume-unico\matematica\cap-02-logica\ebooks\logica-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
pos = text.find('<!-- id: q20')
print(text[pos:pos+1000])

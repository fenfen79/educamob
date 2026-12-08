# -*- coding: utf-8 -*-
with open(r'content\medio\volume-unico\matematica\cap-02-logica\ebooks\logica-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'\*\*Quest[^\n]*\s+20\*\*\s*\n.*?(?=\n\n|\Z|##)', text, re.DOTALL)
if m:
    print(m.group(0))
else:
    pos = text.find('Questão 20')
    pos2 = text.find('Questão 20', pos+10)
    print(text[pos2:pos2+500])

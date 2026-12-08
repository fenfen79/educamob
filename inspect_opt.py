# -*- coding: utf-8 -*-
with open('content/fundamental-2/6-ano/matematica/cap-15-retas-paralelas-perpendiculares/ebooks/ef06ma22-ef06ma23-exercicios.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
tokens = re.split(r'(<!-- id: q\d+[^>]*-->)', text)
b55 = tokens[2*55]
m_gab = re.search(r'\n\n\*\*Gabarito:\*\*', b55)
before_gab = b55[:m_gab.start()]
m_opt = re.search(r'\n([ \t]*[aA][\)\.]\s+.*)', before_gab)
print("m_opt found:", bool(m_opt))
if not m_opt:
    # check what options look like
    print("before_gab lines:")
    for l in before_gab.splitlines()[:10]:
        print("  ", repr(l))
    print("before_gab last 10 lines:")
    for l in before_gab.splitlines()[-10:]:
        print("  ", repr(l))

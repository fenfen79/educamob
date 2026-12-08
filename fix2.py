# -*- coding: utf-8 -*-
import re, io

with io.open('temp_draft.md', 'r', encoding='utf-8') as f:
    text = f.read()

text = re.sub(r'(?i)\*\*\s*Quest[ãa]o\s*\d+:\s*\*\*\s*([A-E])', r'**Gabarito:** \1', text)
text = re.sub(r'(?i)\*\*\s*Quest[ãa]o\s*\d+\s*\*\*\s*:\s*([A-E])', r'**Gabarito:** \1', text)

with io.open('temp_draft.md', 'w', encoding='utf-8') as f:
    f.write(text)
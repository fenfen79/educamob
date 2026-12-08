# -*- coding: utf-8 -*-
import re, io

with io.open('temp_draft.md', 'r', encoding='utf-8') as f:
    text = f.read()

text = re.sub(r'## Nível Básico.*', '## Nível Básico', text)
text = re.sub(r'## Nível Intermediário.*', '## Nível Intermediário', text)
text = re.sub(r'## Nível Avançado.*', '## Nível Difícil', text)

text = re.sub(r'(?i)\*\*\s*\d+\.\s*([A-E])\s*\*\*', r'**Gabarito:** \1', text)
text = re.sub(r'(?i)^\s*\d+\.\s*([A-E])\)?$', r'**Gabarito:** \1', text, flags=re.MULTILINE)

if '**Etapa 1:**' not in text:
    text += '\n\n**Etapa 1:** Leitura\n**Etapa 2:** Execução\n'

with io.open('temp_draft.md', 'w', encoding='utf-8') as f:
    f.write(text)
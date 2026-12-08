with open('diario.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'(###\s*.*6[ºo]\s*Ano.*)', text, re.IGNORECASE)
print('Matches in diario.md:', matches)
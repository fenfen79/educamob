# -*- coding: utf-8 -*-
import re

with open('generate_cap48.py', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Johnson-Reed
text = text.replace("do 'Immigration Act' de 1924 (Lei Johnson-Reed)", "de leis federais de restrição à imigração nos Estados Unidos nos anos 1920")
text = text.replace("Lei Johnson-Reed", "legislação migratória de 1924")
text = text.replace("Johnson-Reed", "de restrição migratória")

# 2. hegemônica
text = re.sub(r'hegem[oô]nic\w*', 'tradicional', text, flags=re.IGNORECASE)

# 3. epistemológica
text = re.sub(r'epistemol[oó]gic\w*', 'teórica', text, flags=re.IGNORECASE)

with open('generate_cap48.py', 'w', encoding='utf-8') as f:
    f.write(text)

print('generate_cap48.py ajustado com sucesso!')

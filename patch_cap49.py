# -*- coding: utf-8 -*-
with open('generate_cap49.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# 1. Verde-Amarelismo -> Movimento Verde-Amarelo
text = text.replace("o Verde-Amarelismo:", "o Movimento Verde-Amarelo:")
text = text.replace("Verde-Amarelismo", "Movimento Verde-Amarelo")

# 2. dicotomia -> oposição
text = re.sub(r'dicotomi\w*', 'oposição', text, flags=re.IGNORECASE)

# 3. efêmeras na citacao de Lobato -> passageiras
text = text.replace("teorias efêmeras", "teorias passageiras")
text = re.sub(r'ef[eê]mer\w*', 'passageira', text, flags=re.IGNORECASE)

# 4. epistemológica -> teórica / estética
text = text.replace("uma virada epistemológica e estética fundamental", "uma virada estética fundamental")
text = re.sub(r'epistemol[oó]gic\w*', 'teórica', text, flags=re.IGNORECASE)

# 5. ontológica -> profunda
text = text.replace("uma constatação ontológica e psicológica", "uma constatação profunda e psicológica")
text = re.sub(r'ontol[oó]gic\w*', 'profunda', text, flags=re.IGNORECASE)

with open('generate_cap49.py', 'w', encoding='utf-8') as f:
    f.write(text)

print('generate_cap49.py corrigido com sucesso!')

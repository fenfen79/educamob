import sys
import re

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

for i in range(1, 16):
    fname = f"gerar_ciencias_7ano_cap{i:02d}.py"
    with open(fname, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    basicas = len(re.findall(r'\(\s*"[^"]+"', content))
    print(f"{fname}: approx {basicas} items")

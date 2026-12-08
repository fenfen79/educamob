import glob, os, subprocess, sys

samples = [
    'content/fundamental-2/6-ano/matematica/cap-01-sistema-numeracao-decimal/ebooks/ef06ma01-ef06ma02-exercicios.md',
    'content/fundamental-2/7-ano/matematica/cap-01-numeros-inteiros-adicao-subtracao/ebooks/ef07ma03-ef07ma04-exercicios.md',
    'content/fundamental-2/8-ano/matematica/cap-01-potenciacao-notacao-cientifica/ebooks/ef08ma01-exercicios.md',
    'content/fundamental-2/9-ano/matematica/cap-01-reais-notacao-cientifica/ebooks/ef09ma01-ma02-exercicios.md',
]

for fpath in samples:
    print(f"\n==================== {fpath} ====================")
    res = subprocess.run([sys.executable, '-X', 'utf8', 'validador_educamob.py', fpath, fpath], capture_output=True, text=True, encoding='utf-8')
    for l in res.stdout.splitlines()[:15]:
        print(" ", l)

# -*- coding: utf-8 -*-
import subprocess, re

files = [
    r'content\medio\volume-unico\matematica\cap-01-conjuntos\ebooks\conjuntos-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-02-logica\ebooks\logica-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-05-sequencias-numericas\ebooks\sequencias-numericas-exercicios.md',
]

for f in files:
    res = subprocess.run(['python', '-X', 'utf8', 'validador_educamob.py', f, f], capture_output=True, text=True)
    print("="*40)
    print(f)
    for l in res.stdout.splitlines():
        if re.match(r'^\s*\d+\.\s*', l):
            print(" ", l.strip())

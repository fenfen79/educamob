import glob, os, re, subprocess, sys

files = sorted(glob.glob('content/medio/**/matematica/**/ebooks/*exercicios.md', recursive=True))

for fpath in files:
    fname = os.path.basename(fpath)
    res = subprocess.run([sys.executable, '-X', 'utf8', 'validador_educamob.py', fpath, fpath], capture_output=True, text=True, encoding='utf-8')
    if res.returncode != 0:
        print(f"\n==================== {fname} ====================")
        for l in res.stdout.splitlines():
            if any(k in l for k in ['Violação de Pareamento', 'Pareamento Teórico', 'Desbalanceamento', 'Repetição']):
                print(" ", l)

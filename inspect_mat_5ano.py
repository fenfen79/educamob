import glob, os, subprocess, sys

files = sorted(glob.glob('content/fundamental-1/5-ano/matematica/**/ebooks/*exercicios.md', recursive=True))
print(f"Total de listas no 5º Ano: {len(files)}")

for fpath in files:
    fname = os.path.basename(fpath)
    res = subprocess.run([sys.executable, '-X', 'utf8', 'validador_educamob.py', fpath, fpath], capture_output=True, text=True, encoding='utf-8')
    errs = [l.strip() for l in res.stdout.splitlines() if any(k in l for k in ['Violação de Pareamento', 'Pareamento Teórico', 'Desbalanceamento', 'Repetição'])]
    p_errs = [e for e in errs if 'Pareamento' in e]
    g_errs = [e for e in errs if 'Desbalanceamento' in e or 'Repetição' in e]
    print(f"* {fname}: {len(p_errs)} pareamento, {len(g_errs)} gabarito")
    if p_errs:
        for pe in p_errs:
            print("   ", pe)

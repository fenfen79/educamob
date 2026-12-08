import glob, os, subprocess, sys

files = sorted(glob.glob('content/medio/**/matematica/**/ebooks/*exercicios.md', recursive=True))
print(f"Total de listas no EM: {len(files)}")

passed = []
failed = []

for fpath in files:
    fname = os.path.basename(fpath)
    res = subprocess.run([sys.executable, '-X', 'utf8', 'validador_educamob.py', fpath, fpath], capture_output=True, text=True, encoding='utf-8')
    if res.returncode == 0:
        passed.append(fname)
    else:
        errs = [l.strip() for l in res.stdout.splitlines() if any(k in l for k in ['Violação de Pareamento', 'Pareamento Teórico', 'Desbalanceamento', 'Repetição', 'BLOQUEIO', 'Etapa', 'Referências'])]
        failed.append((fpath, fname, errs))

print(f"\nAprovadas de imediato: {len(passed)}/38")
print(f"Com pendências: {len(failed)}/38\n")

for fp, fn, errs in failed:
    print(f"* {fn} ({len(errs)} erros):")
    for e in errs[:5]:
        print("   ", e)

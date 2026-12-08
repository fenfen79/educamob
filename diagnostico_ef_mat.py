import glob, os, subprocess, sys

files = sorted(glob.glob('content/fundamental-*/**/matematica/**/ebooks/*exercicios.md', recursive=True))
print(f"Total de listas no Ensino Fundamental de Matemática: {len(files)}")

report = {}

for fpath in files:
    fname = os.path.basename(fpath)
    res = subprocess.run([sys.executable, '-X', 'utf8', 'validador_educamob.py', fpath, fpath], capture_output=True, text=True, encoding='utf-8')
    if res.returncode == 0:
        report[fname] = {'status': 'OK', 'errors': []}
    else:
        errs = [l.strip() for l in res.stdout.splitlines() if any(k in l for k in ['Inadequação de Faixa Etária', 'Referências', 'Etapa', 'Pareamento', 'Desbalanceamento', 'Repetição', 'cabeçalhos'])]
        report[fname] = {'status': 'FAIL', 'errors': errs}

oks = [k for k, v in report.items() if v['status'] == 'OK']
fails = [k for k, v in report.items() if v['status'] == 'FAIL']

print(f"\nAPROVADAS ({len(oks)}/{len(files)}):")
for o in oks: print("  [OK]", o)

print(f"\nPENDENTES ({len(fails)}/{len(files)}):")

# Classificar tipos de erros nas pendentes
err_types = {}
for fn in fails:
    errs = report[fn]['errors']
    for e in errs:
        cat = e.split(':')[0] if ':' in e else e[:30]
        err_types[cat] = err_types.get(cat, 0) + 1

print("\nFrequência por tipo de erro:")
for cat, count in sorted(err_types.items(), key=lambda x: -x[1]):
    print(f"  {cat}: {count}")

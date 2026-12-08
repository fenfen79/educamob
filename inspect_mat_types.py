import glob, os, subprocess, sys

files = sorted(glob.glob('content/**/matematica/**/ebooks/*exercicios.md', recursive=True))

by_cat = {'gabarito': 0, 'cifrao': 0, 'pareamento': 0, 'questoes': 0, 'outros': 0}
sample_errs = {}

for fpath in files:
    res = subprocess.run([sys.executable, '-X', 'utf8', 'validador_educamob.py', fpath, fpath], capture_output=True, text=True, encoding='utf-8')
    if res.returncode != 0:
        lines = res.stdout.splitlines()
        for l in lines:
            l_str = l.strip()
            if 'Desbalanceamento' in l_str or 'Repetição' in l_str:
                by_cat['gabarito'] += 1
            elif 'Cifrão' in l_str:
                by_cat['cifrao'] += 1
            elif 'Violação de Pareamento' in l_str or 'Pareamento Teórico' in l_str:
                by_cat['pareamento'] += 1
                fname = os.path.basename(fpath)
                sample_errs[fname] = sample_errs.get(fname, []) + [l_str]
            elif 'Questões Insuficientes' in l_str:
                by_cat['questoes'] += 1

print("Resumo Geral de Tipos de Erro em Matemática:")
for k, v in by_cat.items():
    print(f"  {k}: {v} ocorrências")

print(f"\nTotal de arquivos com problemas de pareamento: {len(sample_errs)}")
for fn, errs in list(sample_errs.items())[:15]:
    print(f"\n* {fn} ({len(errs)} pareamentos):")
    for e in errs[:3]:
        print("   ", e)

import glob, os, subprocess, sys

files = sorted(glob.glob('content/**/matematica/**/ebooks/*exercicios.md', recursive=True))
print(f"===========================================================")
print(f"DIAGNÓSTICO INICIAL - MATEMÁTICA (148 LISTAS)")
print(f"===========================================================\n")

passed = []
failed = []

def re_match_err(line):
    return any(k in line for k in ['Violação de Pareamento', 'Desbalanceamento', 'Repetição', 'Pareamento Teórico', 'Cifrão', 'Questões Insuficientes', 'BLOQUEIO'])

for idx, fpath in enumerate(files, 1):
    fname = os.path.basename(fpath)
    parts = fpath.replace('\\', '/').split('/')
    ciclo = parts[1]
    serie = parts[2] if 'ano' in parts[2] or 'serie' in parts[2] else 'volume-unico'

    cmd = [sys.executable, '-X', 'utf8', 'validador_educamob.py', fpath, fpath]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    if res.returncode == 0:
        passed.append(fpath)
        print(f"[{idx:03d}/148] [OK ✅] ({ciclo}/{serie}) {fname}")
    else:
        err_lines = [l.strip() for l in res.stdout.splitlines() if re_match_err(l)]
        failed.append((fpath, ciclo, serie, fname, err_lines))
        print(f"[{idx:03d}/148] [FALHA ❌] ({ciclo}/{serie}) {fname} -> {len(err_lines)} erros")

print(f"\n===========================================================")
print(f"RESUMO DIAGNÓSTICO MATEMÁTICA:")
print(f"Aprovadas de imediato: {len(passed)}/{len(files)} ({len(passed)/len(files)*100:.1f}%)")
print(f"Com pendências: {len(failed)}/{len(files)}")
print(f"===========================================================")

by_serie_fail = {}
for fp, c, s, fn, errs in failed:
    key = f"{c}/{s}"
    by_serie_fail[key] = by_serie_fail.get(key, 0) + 1

print("\nPendências por Série/Segmento:")
for k, count in sorted(by_serie_fail.items()):
    print(f"  {k}: {count} listas com pendências")

import glob, os, subprocess, sys

files = sorted(glob.glob('content/medio/**/fisica/**/ebooks/*exercicios.md', recursive=True))
print(f"===========================================================")
print(f"AUDITORIA GERAL DE FÍSICA - EDUCAMOB ESCOLA DIGITAL")
print(f"Total de Listas Localizadas: {len(files)}")
print(f"===========================================================\n")

passed = []
failed = []

for idx, fpath in enumerate(files, 1):
    fname = os.path.basename(fpath)
    parts = fpath.replace('\\', '/').split('/')
    serie = [p for p in parts if 'serie' in p][0]
    cap = [p for p in parts if 'cap-' in p][0]

    cmd = [sys.executable, '-X', 'utf8', 'validador_educamob.py', fpath, fpath]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    if res.returncode == 0:
        passed.append(fpath)
        print(f"[{idx:02d}/61] [APROVADO ✅] ({serie} - {cap}) {fname}")
    else:
        failed.append((fpath, res.stdout))
        print(f"[{idx:02d}/61] [REPROVADO ❌] ({serie} - {cap}) {fname}")

print(f"\n===========================================================")
print(f"RESULTADO FINAL DA AUDITORIA:")
print(f"Total de Listas Auditadas: {len(files)}")
print(f"Aprovadas com Exit Code 0: {len(passed)} ({len(passed)/len(files)*100:.1f}%)")
print(f"Reprovadas: {len(failed)}")
print(f"===========================================================")

if failed:
    print("\nFalhas encontradas:")
    for fpath, out in failed:
        print(f"\n--- {fpath} ---")
        print(out[:500])
    sys.exit(1)
else:
    print("\nTODAS AS 61 LISTAS DE FÍSICA HOMOLOGADAS COM SUCESSO ABSOLUTO (100.0%)!")
    sys.exit(0)

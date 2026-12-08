# -*- coding: utf-8 -*-
import os, glob, subprocess, sys

mat_files = []
for root, dirs, files in os.walk('content'):
    for f in files:
        if f.endswith('exercicios.md') and 'matematica' in root.replace('\\', '/').lower():
            mat_files.append(os.path.join(root, f))

mat_files.sort()
print(f"Total Matemática exercise lists found: {len(mat_files)}", flush=True)

passed = 0
failed = []

for idx, fpath in enumerate(mat_files, 1):
    res = subprocess.run(['python', '-X', 'utf8', 'validador_educamob.py', fpath, fpath], capture_output=True, text=True)
    if res.returncode == 0:
        passed += 1
    else:
        failed.append((fpath, res.stdout.strip()))
        print(f"[{idx}/{len(mat_files)}] FAILED: {os.path.basename(fpath)}", flush=True)

print("\n" + "="*50, flush=True)
print(f"AUDITORIA FINAL MATEMÁTICA: {passed}/{len(mat_files)} listas HOMOLOGADAS (Exit Code 0)", flush=True)
if failed:
    print(f"Listas com pendências ({len(failed)}):", flush=True)
    for p, out in failed:
        print(f" - {p}")
else:
    print("100% DAS LISTAS DE MATEMÁTICA ESTÃO HOMOLOGADAS COM EXIT CODE 0!", flush=True)
print("="*50, flush=True)

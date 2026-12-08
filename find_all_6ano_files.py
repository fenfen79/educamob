import os

base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica"
all_files = {}

for r, _, fs in os.walk(base):
    for f in fs:
        rel_folder = os.path.relpath(r, base)
        all_files.setdefault(f, []).append(rel_folder)

for f, folders in sorted(all_files.items()):
    print(f"{f}: in {folders}")
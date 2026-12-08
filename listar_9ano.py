import os
import glob
import re

base_dir = "content/fundamental-2/9-ano/historia"

print("--- CAPÍTULOS E EBOOKS DO 9º ANO DE HISTÓRIA ---")
capitulos = sorted([d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d))])
for cap in capitulos:
    cap_dir = os.path.join(base_dir, cap)
    files = []
    for root, dirs, f_list in os.walk(cap_dir):
        for f in f_list:
            if f.endswith(".md"):
                rel_f = os.path.relpath(os.path.join(root, f), cap_dir)
                files.append(rel_f)
    print(f"\n[{cap}]")
    for f in sorted(files):
        print(f"  - {f}")

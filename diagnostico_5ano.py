import glob, os, re, subprocess, sys

files = sorted(glob.glob('content/fundamental-1/5-ano/matematica/**/ebooks/*exercicios.md', recursive=True))

for f in files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    has_mojibake = 'Ã' in c or 'Â' in c or 'â€”' in c
    has_bom = c.startswith('\ufeff')
    print(f"{os.path.basename(f)}: mojibake={has_mojibake}, bom={has_bom}, length={len(c)}")

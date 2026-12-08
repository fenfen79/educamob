# -*- coding: utf-8 -*-
with open('subs_ef06ma31_32.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if l.strip().startswith('# Q'):
        print(f"Line {i}: {l.strip()}")

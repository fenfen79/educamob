# -*- coding: utf-8 -*-
import os, subprocess

all_exercise_lists = []
for root, dirs, files in os.walk('content'):
    for f in files:
        if f.endswith('exercicios.md'):
            all_exercise_lists.append(os.path.join(root, f))

all_exercise_lists.sort()
print(f"Total geral de listas de exercicios no repositorio: {len(all_exercise_lists)}")

by_subject = {}
for p in all_exercise_lists:
    norm = p.replace('\\', '/')
    subj = 'outros'
    for s in ['matematica', 'quimica', 'fisica', 'ciencias']:
        if s in norm.lower():
            subj = s
            break
    by_subject.setdefault(subj, []).append(p)

for s, lst in sorted(by_subject.items()):
    print(f" - {s.capitalize()}: {len(lst)} listas")

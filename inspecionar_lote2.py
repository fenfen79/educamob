# -*- coding: utf-8 -*-
import os
import re

base_dir = 'content/medio/volume-unico/biologia'
caps = sorted(os.listdir(base_dir))[5:10]

print('=== DIAGNÓSTICO DETALHADO DO LOTE 2 (CAPÍTULOS 06 AO 10) ===')
for cap in caps:
    p = os.path.join(base_dir, cap, 'ebooks')
    files = [f for f in os.listdir(p) if f.endswith('-exercicios.md')]
    if not files:
        continue
    fpath = os.path.join(p, files[0])
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()

    print('='*75)
    print(f'CAPÍTULO: {cap}')
    blocos = re.split(r'### Questão\s+(\d+)', content)
    enunc_longos = []
    alt_longas = []

    for i in range(1, len(blocos), 2):
        q_num = int(blocos[i])
        b = blocos[i+1]
        partes = re.split(r'\n[a-e]\)\s+', b)
        enunc = partes[0].strip() if len(partes) > 1 else ''
        if len(enunc) > 500:
            enunc_longos.append((q_num, len(enunc), enunc[:90]))
        alts = re.findall(r'^[a-e]\)\s*(.+)$', b, re.MULTILINE)
        for a in alts:
            if len(a.strip()) > 250:
                alt_longas.append((q_num, len(a.strip()), a[:80]))

    termos = ['podócito', 'oncótica', 'tetrodotoxina', 'coloidosmótica', 'auerbach', 'meissner']
    achados = [t for t in termos if re.search(r'\b' + t + r'\b', content, re.IGNORECASE)]

    print(f'Total questões: {len(blocos)//2} | Enunciados > 500: {len(enunc_longos)} | Alts > 250: {len(alt_longas)}')
    print(f'Jargões encontrados: {achados}')
    if enunc_longos:
        print('Exemplos de enunciados longos:')
        for q, l, e in enunc_longos[:5]:
            print(f'   Q{q:02d} ({l} chars): {e}...')

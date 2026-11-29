# -*- coding: utf-8 -*-
import glob
import re
import os
from collections import Counter

files = sorted(glob.glob('content/medio/volume-unico/filosofia/eixo-1-epistemologia/**/ebooks/*exercicios.md', recursive=True))
print(f'Total de arquivos de exercícios encontrados: {len(files)}')
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    tags = re.findall(r'<!-- id: q\d{2}', c)
    gabs = re.findall(r'\*\*Gabarito:\*\*\s*(?:\([A-E]\)|[A-E])', c)
    letras = [re.search(r'[A-E]', g).group(0) for g in gabs]
    etapas1 = c.count('**Etapa 1:**')
    etapas2 = c.count('**Etapa 2:**')
    cifrao = len(re.findall(r'R\$\s*\d', c))
    nome = os.path.basename(f)
    print(f'Arquivo: {nome}')
    print(f'  Tags: {len(tags)} | Gabaritos: {len(gabs)} -> {dict(Counter(letras))}')
    print(f'  Etapas Difíceis (1/2): {etapas1}/{etapas2} | Cifrões R$: {cifrao}')

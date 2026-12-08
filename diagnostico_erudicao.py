# -*- coding: utf-8 -*-
"""
Ferramenta Rápida de Diagnóstico de Erudição, Concursês e Jargão Universitário
Acervo Completo de Biologia do Ensino Médio (60 Capítulos)
Educamob Escola Digital
"""

import os
import re

base_dir = 'content/medio/volume-unico/biologia'
caps = sorted(os.listdir(base_dir))

termos_erudicao_raw = {
    'Subunidades / Enzimas Universitárias': [
        r'\bpolimerase\s+alfa\b', r'\bpolimerase\s+delta\b', r'\bpolimerase\s+épsilon\b', r'\bpolimerase\s+gama\b',
        r'\bpol\s+[αδεγ]\b', r'\btopoisomerase\s+iv\b', r'\bfen-?1\b', r'\bpcna\b', r'\brpa\b',
        r'\brfc\b', r'\bcomplexo\s+risc\b', r'\bargonauta\b', r'\bdicer\b', r'\bdrosha\b',
        r'\bsnrnp\b', r'\btfiid\b', r'\btfiih\b',
        r'\bh3k4me3\b', r'\bh3k9me3\b', r'\bh3k27me3\b', r'\blaci\b'
    ],
    'Fisiologia / Histologia Clínica Especializada': [
        r'\bpressão\s+oncótica\b', r'\bpressão\s+coloidosmótica\b', r'\bpodócitos?\b',
        r'\bpedicelos?\b', r'\bendotélio\s+fenestrado\b', r'\barteríola\s+aferente\b',
        r'\barteríola\s+eferente\b', r'\bplexos?\s+mioentéric\w*\b', r'\bauerbach\b',
        r'\bmeissner\b', r'\bmegacólon\b', r'\baganglionar\b',
        r'\bhemostasia\s+secundária\b', r'\bprotrombina\b', r'\btromboplastina\b',
        r'\btetrodotoxina\b', r'\breceptor\s+nmda\b', r'\breceptor\s+gaba\b'
    ],
    'Cladística / Sistemática Avançada': [
        r'\bsinapomorfi\w*\b', r'\bplesiomorfi\w*\b', r'\bapomorfi\w*\b',
        r'\bautapomorfi\w*\b', r'\bhomoplasi\w*\b', r'\bparafilet\w*\b',
        r'\bpolifilet\w*\b', r'\bholofilet\w*\b'
    ],
    'Jargão Pedante / Concursês Geral': [
        r'\bsupracitad\w*\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprecípu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bassertiva\b', r'\bmormente\b',
        r'\bno\s+tocante\s+a\b', r'\batinente\w*\b', r'\bconcernente\w*\b', r'\bdirimir\b',
        r'\benseja\w*\b', r'\bauferir\b', r'\bprescind\w*\b', r'\bimprescind\w*\b',
        r'\binexor\w*\b', r'\bidiossincra\w*\b', r'\banátema\b', r'\bprerrogativa\w*\b',
        r'\bcorrobor\w*\b', r'\bintrínsec\w*\b', r'\bextrínsec\w*\b', r'\bdicotomi\w*\b',
        r'\bsubjacente\w*\b', r'\befêmer\w*\b', r'\bmitig\w*\b', r'\bfomentar\b',
        r'\bhegemônic\w*\b', r'\bepistemológic\w*\b', r'\bontológic\w*\b', r'\baxiológic\w*\b',
        r'\bteleológic\w*\b', r'\bhermenêutic\w*\b', r'\bpropedêutic\w*\b', r'\bvernáculo\b'
    ]
}

compiled_patterns = {}
for cat, pats in termos_erudicao_raw.items():
    compiled_patterns[cat] = [(re.compile(p, re.IGNORECASE), p) for p in pats]

ocorrencias_por_cap = {}
total_questoes = 0
arquivos_analisados = 0

for cap in caps:
    cap_dir = os.path.join(base_dir, cap, 'ebooks')
    if not os.path.isdir(cap_dir):
        continue
    files = [f for f in os.listdir(cap_dir) if f.endswith('-exercicios.md')]
    if not files:
        continue

    fpath = os.path.join(cap_dir, files[0])
    arquivos_analisados += 1

    cap_match = re.search(r'cap-(\d+)-([^/\\]+)', cap)
    cap_num = int(cap_match.group(1)) if cap_match else 0
    cap_slug = cap_match.group(2) if cap_match else cap

    with open(fpath, 'r', encoding='utf-8') as f:
        text = f.read()

    total_questoes += text.count('<!-- id: q')

    achados = {}
    for cat, c_pats in compiled_patterns.items():
        achados_cat = []
        for cp, raw_p in c_pats:
            m = cp.findall(text)
            if m:
                achados_cat.extend(list(set(m)))
        if achados_cat:
            achados[cat] = sorted(list(set(achados_cat)))

    if achados:
        ocorrencias_por_cap[cap_num] = {
            'slug': cap_slug,
            'path': fpath,
            'achados': achados
        }

print("="*90)
print(f"RELATÓRIO DE ERUDIÇÃO E ADEQUAÇÃO AO ENSINO MÉDIO / BNCC (BIOLOGIA)")
print(f"Total de Arquivos Analisados: {arquivos_analisados} | Total de Questões: {total_questoes}")
print(f"Capítulos com Algum Termo de Erudição/Jargão Rastreado: {len(ocorrencias_por_cap)}/60")
print("="*90)

for cap_num in sorted(ocorrencias_por_cap.keys()):
    info = ocorrencias_por_cap[cap_num]
    slug_curto = info['slug'][:35]
    print(f"Capítulo {cap_num:02d} [{slug_curto}]:")
    for cat, termos in info['achados'].items():
        print(f"   * {cat}: {termos}")
    print("-" * 90)

print(f"\nResumo: {60 - len(ocorrencias_por_cap)} capítulos estão 100% livres de qualquer termo mapeado.")

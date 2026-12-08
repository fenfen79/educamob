# -*- coding: utf-8 -*-
import glob
import os
import re
from collections import Counter

bio_files = sorted(glob.glob('content/medio/volume-unico/biologia/**/ebooks/*exercicios.md', recursive=True))

padroes_pedantes = [
    r'\bsupracitad[oa]s?\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprecípu[oa]s?\b',
    r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se\s+que\s+a\s+assertiva\b',
    r'\bassertiva\b', r'\bmormente\b', r'\bno\s+tocante\s+a\b', r'\batinente\w*\b',
    r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
    r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor\w*\b', r'\bidiossincra\w*\b',
    r'\banátema\b', r'\bprerrogativa\w*\b', r'\bcorrobor\w*\b', r'\bintrínsec[oa]s?\b',
    r'\bextrínsec[oa]s?\b', r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\befêmer[oa]s?\b',
    r'\bmitigar\b', r'\bfomentar\b', r'\bhegemônic\w*\b', r'\bepistemológic\w*\b',
    r'\bontológic\w*\b', r'\baxiológic\w*\b', r'\bteleológic\w*\b', r'\bhermenêutic\w*\b',
    r'\bpropedêutic\w*\b', r'\bvernáculo\b'
]

# Termos que indicam medicina universitária / clínica avançada / patologia desproporcional
termos_medicina_universitaria = [
    'ortner', 'megacólon', 'aganglionar', 'hirschsprung', 'cininas',
    'feedback tubuloglomerular', 'pressão oncótica', 'pressão coloidosmótica',
    'podócitos', 'endotélio fenestrado', 'arteríola eferente', 'arteríola aferente',
    'hiperaldosteronismo primário', 'necrose de cabeça', 'displasia torácica',
    'estenose mitral', 'subpopulações cd4', 'retardo sináptico', 'glicoforina a',
    'plexos mioentéricos', 'auerbach e meissner', 'neurofibromas plexiformes',
    'fibrilina-1', 'transposon em sbe1', 'ácido fenilpirúvico', 'fenilcetonúria clássica'
]

resultados = []

for idx_f, fpath in enumerate(bio_files, 1):
    cap_match = re.search(r'cap-(\d+)-([^/\\]+)', fpath)
    cap_num = int(cap_match.group(1)) if cap_match else idx_f
    cap_slug = cap_match.group(2) if cap_match else os.path.basename(fpath)

    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Gabaritos
    gabs = [g.upper() for g in re.findall(r'\*\*Gabarito:\*\*\s*(?:Alternativa\s*)?\(?([A-Ea-e])\)?', content)]
    gab_counts = Counter(gabs)

    # Streak
    streak = 1
    max_streak = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 1

    # Tags e seções
    tags = re.findall(r'<!-- id: q\d{2}', content)
    etapas_count = len(re.findall(r'- \*\*Etapa 1:\*\*', content))

    # Pedantismo
    pedantes_encontrados = []
    content_lower = content.lower()
    for pat in padroes_pedantes:
        m = re.findall(pat, content_lower)
        if m:
            pedantes_encontrados.extend(m)

    # Termos de medicina/universitários
    med_encontrados = []
    for t_med in termos_medicina_universitaria:
        if t_med in content_lower:
            med_encontrados.append(t_med)

    # Medição de tamanhos de enunciados e alternativas
    blocos = re.split(r'### Questão\s+\d+', content)[1:]
    enunc_longos = 0
    alts_longas = 0
    enunc_lens = []
    alt_lens = []

    for b in blocos:
        # Pega o enunciado entre o título da questão e a alternativa a)
        partes = re.split(r'\n[a-e]\)\s+', b)
        if len(partes) > 1:
            enunc = partes[0].strip()
        else:
            enunc = b.strip().split('\n\n')[0]
        enunc_len = len(enunc.strip())
        enunc_lens.append(enunc_len)
        if enunc_len > 500:
            enunc_longos += 1

        alts = re.findall(r'^[a-e]\)\s*(.+)$', b, re.MULTILINE)
        for a in alts:
            a_len = len(a.strip())
            alt_lens.append(a_len)
            if a_len > 250:
                alts_longas += 1

    avg_enunc = sum(enunc_lens)/len(enunc_lens) if enunc_lens else 0
    avg_alt = sum(alt_lens)/len(alt_lens) if alt_lens else 0

    resultados.append({
        'cap': cap_num,
        'slug': cap_slug,
        'path': fpath,
        'total_gabs': len(gabs),
        'gabs': dict(gab_counts),
        'max_streak': max_streak,
        'tags': len(tags),
        'etapas': etapas_count,
        'pedantes': list(set(pedantes_encontrados)),
        'med_termos': list(set(med_encontrados)),
        'avg_enunc': round(avg_enunc, 1),
        'max_enunc': max(enunc_lens) if enunc_lens else 0,
        'enunc_longos': enunc_longos,
        'avg_alt': round(avg_alt, 1),
        'max_alt': max(alt_lens) if alt_lens else 0,
        'alts_longas': alts_longas
    })

print("="*95)
print(f"RELATÓRIO CONSOLIDADO DE AUDITORIA DE CALIBRAÇÃO: BIOLOGIA (ENSINO MÉDIO)")
print(f"Total de Arquivos Analisados: {len(resultados)}")
print("="*95)

for r in resultados:
    alertas = []
    if r['total_gabs'] != 60:
        alertas.append(f"Qtd Gabs={r['total_gabs']}")
    if r['max_streak'] > 3:
        alertas.append(f"Streak={r['max_streak']}")
    for letra in ['A', 'B', 'C', 'D', 'E']:
        cnt = r['gabs'].get(letra, 0)
        if cnt < 8 or cnt > 16:
            alertas.append(f"Desbal {letra}={cnt}")
    if r['etapas'] < 20:
        alertas.append(f"Etapas={r['etapas']}/20")
    if r['pedantes']:
        alertas.append(f"Pedantismo: {r['pedantes']}")
    if r['med_termos']:
        alertas.append(f"Jargão/Med: {r['med_termos']}")
    if r['enunc_longos'] > 5:
        alertas.append(f"Enunc>500: {r['enunc_longos']}")
    if r['alts_longas'] > 10:
        alertas.append(f"Alts>250: {r['alts_longas']}")

    status = "⚠️ DESCALIBRADO" if alertas else "✅ EQUILIBRADO"
    print(f"Cap {r['cap']:02d} [{r['slug'][:30]}]: {status}")
    if alertas:
        for a in alertas:
            print(f"   -> {a}")
    print(f"   [Métricas: Enunc Médio={r['avg_enunc']} (Máx: {r['max_enunc']}) | Alt Média={r['avg_alt']} (Máx: {r['max_alt']}) | Gabaritos: {r['gabs']}]")
    print("-" * 95)

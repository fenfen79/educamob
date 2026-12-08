import os, glob, re

base_dir = r'c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\biologia'
caps = [
    'cap-26-botanica-briofitas-pteridofitas',
    'cap-27-botanica-gimnospermas-angiospermas',
    'cap-28-anatomia-organografia-vegetal',
    'cap-29-fisiologia-vegetal-hormonios-movimentos',
    'cap-30-zoologia-poriferos-cnidarios'
]

blacklist = [
    'podócit', 'oncótic', 'coloidosmótic', 'tetrodotoxina', 'snare', 
    'primase', 'polimerase alfa', 'polimerase delta', 'polimerase epsilon', 
    'eyring'
]

print('======================================================================')
print('                 INSPEÇÃO DIAGNÓSTICA - LOTE 6 (CAP 26 AO 30)          ')
print('======================================================================\n')

for cap in caps:
    files = glob.glob(os.path.join(base_dir, cap, 'ebooks', '*exercicios.md'))
    if not files:
        print(f'❌ ERRO: Arquivo não encontrado para {cap}')
        continue
    fpath = files[0]
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()

    q_blocks = re.findall(r'(### Questão (\d+)\s*\n(.*?))(?=### Questão|\Z)', content, re.DOTALL)
    
    long_enunciados = []
    long_alts = []
    missing_scaffolding = []
    answers = {}
    gabaritos_seq = []
    blacklist_hits = []
    
    for full_block, q_num, body in q_blocks:
        q_int = int(q_num)
        
        m = re.search(r'^\s*[a-e]\)', body, re.MULTILINE)
        if m:
            enunciado = body[:m.start()].strip()
            rest = body[m.start():]
        else:
            enunciado = body.strip()
            rest = ''
            
        if len(enunciado) > 500:
            long_enunciados.append((q_int, len(enunciado)))
            
        alts = re.findall(r'^\s*([a-e]\)\s*.+)$', rest, re.MULTILINE)
        for a in alts:
            if len(a) > 250:
                long_alts.append((q_int, len(a), a[:50]))
                
        if 41 <= q_int <= 60:
            if not ('- **Etapa 1:' in body and '- **Etapa 2:' in body):
                missing_scaffolding.append(q_int)
                
        gab_match = re.search(r'\*\*Gabarito:\*\*\s*([A-E])', body)
        if gab_match:
            ans = gab_match.group(1)
            answers[ans] = answers.get(ans, 0) + 1
            gabaritos_seq.append(ans)
            
        for b in blacklist:
            if b in body.lower():
                blacklist_hits.append((q_int, b))
                
    max_streak = 1
    cur_streak = 1
    for i in range(1, len(gabaritos_seq)):
        if gabaritos_seq[i] == gabaritos_seq[i-1]:
            cur_streak += 1
            if cur_streak > max_streak:
                max_streak = cur_streak
        else:
            cur_streak = 1
            
    r_dollar = len(re.findall(r'R\$', content))
    dollar_count = content.count('$')
    even_dollars = (dollar_count % 2 == 0)
    
    print(f'📌 {cap} ({len(q_blocks)} questões):')
    print(f'   Enunciados > 500 chars: {len(long_enunciados)} -> {long_enunciados}')
    print(f'   Alternativas > 250 chars: {len(long_alts)} -> {long_alts}')
    print(f'   Scaffolding ausente (Q41-60): {len(missing_scaffolding)} -> {missing_scaffolding}')
    print(f'   Gabarito: {answers} (Max streak: {max_streak})')
    print(f'   Hits de Blacklist: {blacklist_hits}')
    print(f'   Ocorrências de R$: {r_dollar}')
    print(f'   Cifrões LaTeX balanceados ($ par): {even_dollars} (Total: {dollar_count})\n')

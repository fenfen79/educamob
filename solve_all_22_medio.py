# -*- coding: utf-8 -*-
import re, random, subprocess, os

files = [
    r'content\medio\volume-unico\matematica\cap-02-logica\ebooks\logica-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-05-sequencias-numericas\ebooks\sequencias-numericas-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-06-representacao-e-calculo-numerico\ebooks\representacao-e-calculo-numerico-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-07-expressoes-equacoes-inequacoes\ebooks\expressoes-equacoes-inequacoes-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-09-razoes-e-proporcoes\ebooks\razoes-e-proporcoes-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-10-equacoes-quadraticas\ebooks\equacoes-quadraticas-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-11-o-conceito-de-funcao\ebooks\o-conceito-de-funcao-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-15-funcao-modular\ebooks\funcao-modular-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-16-funcao-exponencial\ebooks\funcao-exponencial-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-19-sistemas-lineares-e-programacao-linear\ebooks\sistemas-lineares-e-programacao-linear-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-20-educacao-financeira-i-porcentagem\ebooks\educacao-financeira-i-porcentagem-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-21-educacao-financeira-ii-juros-e-acrescimos\ebooks\educacao-financeira-ii-juros-e-acrescimos-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-22-educacao-financeira-iii-vida-real\ebooks\educacao-financeira-iii-vida-real-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-24-estatistica\ebooks\estatistica-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-26-area-e-perimetro\ebooks\area-e-perimetro-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-27-triangulos-e-congruencia\ebooks\triangulos-e-congruencia-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-28-geometria-espacial\ebooks\geometria-espacial-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-32-trigonometria-nos-triangulos\ebooks\trigonometria-nos-triangulos-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-34-teoria-dos-grafos\ebooks\teoria-dos-grafos-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-36-matrizes-e-determinantes\ebooks\matrizes-e-determinantes-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-37-geometria-analitica\ebooks\geometria-analitica-exercicios.md',
]

def rebalance_medio_universal(content, seed_val=777):
    letters = ['A', 'B', 'C', 'D', 'E'] * 12
    rng = random.Random(seed_val)
    for _ in range(1000):
        rng.shuffle(letters)
        max_c = 1
        cur_c = 1
        for i in range(1, len(letters)):
            if letters[i] == letters[i-1]:
                cur_c += 1
                if cur_c > max_c: max_c = cur_c
            else:
                cur_c = 1
        if max_c <= 2:
            break
            
    for i in range(1, 61):
        target_let = letters[i - 1]
        
        # Format: **Questão i**\n**Gabarito:** X
        pat_gab = rf'(\*\*Quest[^\n]*\s+{i}\*\*\s*\n\*\*Gabarito:\*\*\s*(?:Alternativa\s*)?\(?)([a-eA-E])(\)?)'
        m_gab = re.search(pat_gab, content)
        if not m_gab:
            pat_gab2 = rf'(\bQuest[^\n]*\s+{i}\b.*?\*\*Gabarito:\*\*\s*(?:Alternativa\s*)?\(?)([a-eA-E])(\)?)'
            m_gab = re.search(pat_gab2, content, re.DOTALL)
            if not m_gab:
                print(f"ERROR: Gabarito for Q{i} not found!")
                continue
            pat_gab = pat_gab2
            
        cur_let = m_gab.group(2).upper()
        if cur_let == target_let:
            continue
            
        pat_q = rf'(<!-- id: q{i:02d}\b.*?)(?=(?:<!-- id: q\d+|## Gabarito|## N[ií]vel|\Z))'
        m_q = re.search(pat_q, content, re.DOTALL)
        if not m_q:
            print(f"ERROR: Question block Q{i} not found!")
            continue
            
        q_block = m_q.group(1)
        
        opt_pat = re.compile(r'^([ \t]*)([a-eA-E])([\)\.])\s+(.*)$', re.MULTILINE)
        opts = list(opt_pat.finditer(q_block))
        if len(opts) != 5:
            print(f"ERROR: Q{i} options count is {len(opts)}!")
            continue
            
        opt_texts = {m.group(2).upper(): m.group(4) for m in opts}
        prefix = opts[0].group(1)
        is_lower = opts[0].group(2).islower()
        delim = opts[0].group(3)
        
        t_cur = opt_texts[cur_let]
        t_tgt = opt_texts[target_let]
        opt_texts[cur_let] = t_tgt
        opt_texts[target_let] = t_cur
        
        new_opt_lines = []
        for L in ['A', 'B', 'C', 'D', 'E']:
            lbl = L.lower() if is_lower else L
            new_opt_lines.append(f"{prefix}{lbl}{delim} {opt_texts[L]}")
        new_opts_str = '\n'.join(new_opt_lines)
        
        first_pos = opts[0].start()
        last_pos = opts[-1].end()
        new_q_block = q_block[:first_pos] + new_opts_str + q_block[last_pos:]
        
        content = content[:m_q.start()] + new_q_block + content[m_q.end():]
        
        def rep_gab(mg):
            pre = mg.group(1)
            tgt_lbl = target_let.lower() if mg.group(2).islower() else target_let
            post = mg.group(3)
            return f"{pre}{tgt_lbl}{post}"
            
        content = re.sub(pat_gab, rep_gab, content, count=1)
        
    return content

success_count = 0
for idx, fpath in enumerate(files, 1):
    fname = os.path.basename(fpath)
    with open(fpath, 'r', encoding='utf-8') as f:
        text = f.read()
        
    reb = rebalance_medio_universal(text, seed_val=777 + idx)
    with open('temp_draft.md', 'w', encoding='utf-8') as f:
        f.write(reb)
        
    res = subprocess.run(['python', '-X', 'utf8', 'validador_educamob.py', 'temp_draft.md', fpath], capture_output=True, text=True)
    if res.returncode == 0:
        success_count += 1
        print(f"[{idx:02d}/{len(files)}] [OK - Exit Code 0] {fname}", flush=True)
    else:
        print(f"[{idx:02d}/{len(files)}] [FAIL] {fname}", flush=True)
        for l in res.stdout.splitlines():
            if re.match(r'^\s*\d+\.\s*', l):
                print("   ", l.strip(), flush=True)

print(f"\nFinalizado: {success_count}/{len(files)} homologados!", flush=True)

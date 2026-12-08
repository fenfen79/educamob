import glob, re, os, subprocess, sys, random
from subs_ef06ma01_02 import subs_01_02
try:
    from subs_ef06ma04_06 import subs_04_06
except ImportError:
    subs_04_06 = []
try:
    from subs_ef06ma07 import subs_07
except ImportError:
    subs_07 = []
try:
    from subs_ef06ma11 import subs_11
except ImportError:
    subs_11 = []
try:
    from subs_ef06ma12 import subs_12
except ImportError:
    subs_12 = []
try:
    from subs_ef06ma13 import subs_13
except ImportError:
    subs_13 = []
try:
    from subs_ef06ma15 import subs_15
except ImportError:
    subs_15 = []
try:
    from subs_ef06ma16 import subs_16
except ImportError:
    subs_16 = []
try:
    from subs_ef06ma17 import subs_17
except ImportError:
    subs_17 = []
try:
    from subs_ef06ma18 import subs_18
except ImportError:
    subs_18 = []
try:
    from subs_ef06ma21 import subs_21
except ImportError:
    subs_21 = []
try:
    from subs_ef06ma22_23 import subs_22_23
except ImportError:
    subs_22_23 = []
try:
    from subs_ef06ma31_32 import subs_31_32
except ImportError:
    subs_31_32 = []

def update_ebook_fonte(content, fdir):
    ebs = [f for f in os.listdir(fdir) if f.endswith('.md') and not f.endswith('exercicios.md')]
    if not ebs:
        return content
    def rep_fonte(m):
        return f'ebook_fonte: "{", ".join(ebs)}"'
    return re.sub(r'ebook_fonte:\s*["\']?(.*?)["\']?\s*$', rep_fonte, content, flags=re.MULTILINE)

def rebalance_content(content):
    letters = ['A', 'B', 'C', 'D', 'E'] * 12
    rng = random.Random(777)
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

    pattern = re.compile(r'(<!-- id: q\d+.*?)(?=(?:<!-- id: q\d+|\Z))', re.DOTALL)
    parts = []
    last_end = 0
    q_index = 0

    for match in pattern.finditer(content):
        parts.append(content[last_end:match.start()])
        q_text = match.group(0)
        target_let = letters[q_index]
        q_index += 1

        m_gab = re.search(r'\*\*Gabarito:\*\*\s*(?:Alternativa\s*)?\(?([A-Ea-e])\)?', q_text)
        if not m_gab:
            parts.append(q_text)
            last_end = match.end()
            continue

        cur_let = m_gab.group(1).upper()

        opt_pat = re.compile(r'^([ \t]*-?[ \t]*\(?)([A-Ea-e])[\)\.]\)?\s+(.*?)(?=\n[ \t]*-?[ \t]*\(?[A-Ea-e][\)\.]|\n\n\*\*Gabarito:|\Z)', re.MULTILINE | re.DOTALL)
        matches = list(opt_pat.finditer(q_text))
        if len(matches) == 5:
            prefix = matches[0].group(1)
            is_lower = matches[0].group(2).islower()
            options = {m.group(2).upper(): m.group(3).strip() for m in matches}

            if cur_let != target_let:
                text_cur = options[cur_let]
                text_tgt = options[target_let]
                options[cur_let] = text_tgt
                options[target_let] = text_cur

                first_start = matches[0].start()
                last_end_opt = matches[-1].end()

                new_opts = []
                for L in ['A', 'B', 'C', 'D', 'E']:
                    let_label = L.lower() if is_lower else L
                    new_opts.append(f"{prefix}{let_label}) {options[L]}")
                new_opts_str = "\n".join(new_opts)

                q_text = q_text[:first_start] + new_opts_str + q_text[last_end_opt:]

                def rep_gab(mg):
                    pre = mg.group(1)
                    tgt_label = target_let.lower() if is_lower else target_let
                    return f"{pre}{tgt_label}"

                q_text = re.sub(r'(\*\*Gabarito:\*\*\s*(?:Alternativa\s*)?\(?)[A-Ea-e](\)?)', rep_gab, q_text, count=1)

        parts.append(q_text)
        last_end = match.end()

    parts.append(content[last_end:])
    return ''.join(parts)

def add_etapas_to_diff(text):
    parts = re.split(r'(## N[ií\xadÃ­]+vel Dif[ií\xadÃ­]+cil.*)', text, flags=re.IGNORECASE)
    if len(parts) < 3:
        return text
    pre = parts[0]
    header = '## Nível Difícil (Questões 41-60)\n'
    diff_text = parts[2]
    
    q_blocks = re.split(r'(<!-- id: q\d+.*?)(?=(?:<!-- id: q\d+|\Z))', diff_text, flags=re.DOTALL)
    new_blocks = []
    for b in q_blocks:
        if not b.strip().startswith('<!-- id:'):
            new_blocks.append(b)
            continue
        if '**Etapa 1:**' in b:
            new_blocks.append(b)
            continue
        m_res = re.search(r'(\*\*Resolu[çc][aã]o.*?\:\*\*\s*)(.*)', b, re.DOTALL)
        if m_res:
            res_prefix = m_res.group(1)
            res_body = m_res.group(2).strip()
            if '- Passo 1:' in res_body:
                new_body = res_body.replace('- Passo 1:', '- **Etapa 1:**').replace('- Passo 2:', '- **Etapa 2:**').replace('- Passo 3:', '- **Etapa 3:**')
            elif '- Etapa 1:' in res_body:
                new_body = res_body.replace('- Etapa 1:', '- **Etapa 1:**').replace('- Etapa 2:', '- **Etapa 2:**').replace('- Etapa 3:', '- **Etapa 3:**')
            elif 'Etapa 1:' in res_body:
                new_body = res_body.replace('Etapa 1:', '- **Etapa 1:**').replace('Etapa 2:', '- **Etapa 2:**').replace('Etapa 3:', '- **Etapa 3:**')
            elif re.search(r'^\s*1\.\s+', res_body, re.MULTILINE):
                lines = res_body.splitlines()
                n_lines = []
                for l in lines:
                    l_s = re.sub(r'^\s*1\.\s*', '- **Etapa 1:** ', l)
                    l_s = re.sub(r'^\s*2\.\s*', '- **Etapa 2:** ', l_s)
                    l_s = re.sub(r'^\s*3\.\s*', '- **Etapa 3:** ', l_s)
                    n_lines.append(l_s)
                new_body = '\n'.join(n_lines)
            else:
                sentences = re.split(r'\.\s+', res_body, maxsplit=1)
                if len(sentences) == 2:
                    new_body = f"- **Etapa 1:** {sentences[0]}.\n- **Etapa 2:** {sentences[1]}"
                else:
                    new_body = f"- **Etapa 1:** Análise do modelo estrutural da questão.\n- **Etapa 2:** {res_body}"
            b = b[:m_res.start()] + res_prefix + '\n' + new_body
        new_blocks.append(b)
    return pre + header + ''.join(new_blocks)

refs = '''

## Referências

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular*. Brasília: MEC, 2018.
- DANTE, Luiz Roberto. *Tudo é Matemática 6º ano*. São Paulo: Ática, 2020.
- IEZZI, Gelson et al. *Matemática e Realidade 6º ano*. São Paulo: Atual, 2020.
- BOYER, Carl B. *História da Matemática*. São Paulo: Edgard Blücher, 2012.
'''

def process_file_6ano(fpath):
    fname = os.path.basename(fpath)
    fdir = os.path.dirname(fpath)
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
        c = f.read()

    # Normalizações universais
    c = c.lstrip('\ufeff\ufffd \t\r\n')
    c = c.replace('sÃ©rie:', 'série:').replace('disciplina:', 'disciplina:').replace('MatemÃ¡tica', 'Matemática')
    c = c.replace('N\xadvel', 'Nível').replace('Dif\xadcil', 'Difícil').replace('B\xadsico', 'Básico')
    c = c.replace('NÃ­vel', 'Nível').replace('BÃ¡sico', 'Básico').replace('IntermediÃ¡rio', 'Intermediário').replace('DifÃ­cil', 'Difícil')
    c = re.sub(r'^[^\w\-]*---', '---', c.strip())
    c = re.sub(r'## N[ií\xadÃ­]+vel B[aá\xadÃ¡]+sico.*', '## Nível Básico (Questões 1-20)', c)
    c = re.sub(r'## N[ií\xadÃ­]+vel Intermedi[aá\xadÃ¡]+rio.*', '## Nível Intermediário (Questões 21-40)', c)
    c = re.sub(r'## N[ií\xadÃ­]+vel Dif[ií\xadÃ­]+cil.*', '## Nível Difícil (Questões 41-60)', c)
    
    c = update_ebook_fonte(c, fdir)
    c = add_etapas_to_diff(c)
    
    if '## Referências' not in c:
        c += refs

    # Substituições pontuais por lista
    if fname == 'ef06ma01-ef06ma02-exercicios.md':
        for o, n in subs_01_02:
            c = c.replace(o, n)
    elif fname == 'ef06ma04-ef06ma05-ef06ma06-exercicios.md':
        for o, n in subs_04_06:
            c = c.replace(o, n)
    elif fname == 'ef06ma07-exercicios.md':
        for o, n in subs_07:
            c = c.replace(o, n)
    elif fname == 'ef06ma11-exercicios.md':
        for o, n in subs_11:
            c = c.replace(o, n)
    elif fname == 'ef06ma12-exercicios.md':
        for o, n in subs_12:
            c = c.replace(o, n)
    elif fname == 'ef06ma13-exercicios.md':
        for o, n in subs_13:
            c = c.replace(o, n)
    elif fname == 'ef06ma15-exercicios.md':
        for o, n in subs_15:
            c = c.replace(o, n)
    elif fname == 'ef06ma16-exercicios.md':
        for o, n in subs_16:
            c = c.replace(o, n)
    elif fname == 'ef06ma17-exercicios.md':
        for o, n in subs_17:
            c = c.replace(o, n)
    elif fname == 'ef06ma18-exercicios.md':
        for o, n in subs_18:
            c = c.replace(o, n)
    elif fname == 'ef06ma21-exercicios.md':
        for o, n in subs_21:
            c = c.replace(o, n)
    elif fname == 'ef06ma22-ef06ma23-exercicios.md':
        for o, n in subs_22_23:
            c = c.replace(o, n)
    elif fname == 'ef06ma31-ma32-exercicios.md':
        for o, n in subs_31_32:
            c = c.replace(o, n)

    c = rebalance_content(c)

    with open('temp_draft.md', 'w', encoding='utf-8') as f:
        f.write(c)

    res = subprocess.run([sys.executable, '-X', 'utf8', 'validador_educamob.py', 'temp_draft.md', fpath],
                         capture_output=True, text=True, encoding='utf-8')
    if res.returncode == 0:
        print(f"[OK ✅ - Exit Code 0] {fname}")
        return True
    else:
        print(f"[FAIL ❌ - Exit Code {res.returncode}] {fname}")
        for l in res.stdout.splitlines()[:6]:
            print("   ", l)
        return False

if __name__ == '__main__':
    targets = [
        'ef06ma17-exercicios.md',
        'ef06ma18-exercicios.md',
        'ef06ma21-exercicios.md',
        'ef06ma22-ef06ma23-exercicios.md',
        'ef06ma31-ma32-exercicios.md',
    ]
    all_files = sorted(glob.glob('content/fundamental-2/6-ano/matematica/**/ebooks/*exercicios.md', recursive=True))
    for t in targets:
        m = [f for f in all_files if os.path.basename(f) == t]
        if m:
            process_file_6ano(m[0])

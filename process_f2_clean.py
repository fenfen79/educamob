import glob, os, re, random, sys, subprocess

def safe_sub(pattern, repl, text, flags=re.IGNORECASE):
    return re.sub(pattern, lambda m: repl, text, flags=flags)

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

def sanitize_f2(fname, t):
    if fname == 'ef08ma18-exercicios.md':
        t = safe_sub(r'cisalhamento e projeção cônica', 'deformação e projeção cônica', t)
        t = safe_sub(r'cisalhamento e projeção', 'deformação e projeção', t)
        t = safe_sub(r'Cisalhamento puro de cisalhamento\.', 'Deformação angular pura.', t)
        t = safe_sub(r'cisalhamento', 'deformação', t)
    if fname == 'ef06ma04-ef06ma05-ef06ma06-exercicios.md':
        t = safe_sub(r'pelo ciclo de Beta', 'pelo período orbital do cometa Beta', t)
    return t

def run():
    all_f2 = sorted(glob.glob('content/fundamental-2/**/matematica/**/ebooks/*exercicios.md', recursive=True))
    
    # 17 listas que sabemos terem enunciados longos para tratar depois
    skip_files = {
        'ef06ma01-ef06ma02-exercicios.md',
        'ef06ma04-ef06ma05-ef06ma06-exercicios.md',
        'ef06ma07-exercicios.md',
        'ef06ma08-ef06ma09-ef06ma10-exercicios.md',
        'ef06ma11-exercicios.md',
        'ef06ma12-exercicios.md',
        'ef06ma13-exercicios.md',
        'ef06ma14-exercicios.md',
        'ef06ma15-exercicios.md',
        'ef06ma16-exercicios.md',
        'ef06ma17-exercicios.md',
        'ef06ma18-exercicios.md',
        'ef06ma21-exercicios.md',
        'ef06ma22-ef06ma23-exercicios.md',
        'ef06ma31-ma32-exercicios.md',
        'ef09ma21-exercicios.md',
        'ef09ma22-exercicios.md'
    }

    target_files = [f for f in all_f2 if os.path.basename(f) not in skip_files]
    print(f"Processando {len(target_files)} listas do Fundamental 2 sem entraves de extensão...\n")

    passed = 0
    failed = 0

    for fpath in target_files:
        fname = os.path.basename(fpath)
        fdir = os.path.dirname(fpath)

        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()

        content = update_ebook_fonte(content, fdir)
        content = sanitize_f2(fname, content)
        content = rebalance_content(content)

        # Salva em temp_draft.md conforme HARD GUARDRAIL
        with open('temp_draft.md', 'w', encoding='utf-8') as f:
            f.write(content)

        res = subprocess.run([sys.executable, '-X', 'utf8', 'validador_educamob.py', 'temp_draft.md', fpath],
                             capture_output=True, text=True, encoding='utf-8')
        if res.returncode == 0:
            passed += 1
            print(f"[OK ✅ - Exit Code 0] {fname}")
        else:
            failed += 1
            print(f"[FAIL ❌ - Exit Code {res.returncode}] {fname}")
            for l in res.stdout.splitlines()[:5]:
                print("   ", l)

    print(f"\nResultado da Rodada 1: {passed} Aprovadas, {failed} Pendentes.")

if __name__ == '__main__':
    run()

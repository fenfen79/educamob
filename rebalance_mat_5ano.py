import glob, os, re, random, sys, subprocess

def safe_sub(pattern, repl, text, flags=re.IGNORECASE):
    return re.sub(pattern, lambda m: repl, text, flags=flags)

def update_ebook_fonte(content, fdir):
    ebs = [f for f in os.listdir(fdir) if f.endswith('.md') and not f.endswith('exercicios.md')]
    def rep_fonte(m):
        return f'ebook_fonte: "{", ".join(ebs)}"'
    return re.sub(r'ebook_fonte:\s*["\']?(.*?)["\']?\s*$', rep_fonte, content, flags=re.MULTILINE)

def rebalance_content(content):
    letters = ['A', 'B', 'C', 'D', 'E'] * 12
    rng = random.Random(12345)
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

        m_gab = re.search(r'\*\*Gabarito:\*\*\s*([A-Ea-e])', q_text)
        if not m_gab:
            parts.append(q_text)
            last_end = match.end()
            continue

        cur_let = m_gab.group(1).upper()

        opt_pat = re.compile(r'^([ \t]*-?[ \t]*)([A-Ea-e])\)\s+(.*?)(?=\n[ \t]*-?[ \t]*[A-Ea-e]\)|\n\n\*\*Gabarito:|\Z)', re.MULTILINE | re.DOTALL)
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
                    rest = mg.group(2)
                    tgt_label = target_let.lower() if is_lower else target_let
                    if ')' in rest:
                        new_rest = re.sub(r'^[A-Ea-e]\)', f'{tgt_label})', rest.strip())
                        return f"{pre}{new_rest}"
                    else:
                        return f"{pre}{tgt_label}"

                q_text = re.sub(r'(\*\*Gabarito:\*\*\s*)(.*)', rep_gab, q_text, count=1)

        parts.append(q_text)
        last_end = match.end()

    parts.append(content[last_end:])
    return ''.join(parts)

def process_all_5ano():
    files = sorted(glob.glob('content/fundamental-1/5-ano/matematica/**/ebooks/*exercicios.md', recursive=True))
    print(f"Processando {len(files)} arquivos do 5º Ano de Matemática...\n")

    for fpath in files:
        fname = os.path.basename(fpath)
        fdir = os.path.dirname(fpath)

        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()

        if 'ef05ma22' in fname:
            # Saneamento Q27
            content = content.replace('Suco-Coxinha', 'Suco e Coxinha')
            content = content.replace('Suco-Empada', 'Suco e Empada')
            content = content.replace('Água-Coxinha', 'Água e Coxinha')
            content = content.replace('Água-Empada', 'Água e Empada')
            content = content.replace('Chá-Coxinha', 'Chá e Coxinha')
            content = content.replace('Chá-Empada', 'Chá e Empada')

        content = update_ebook_fonte(content, fdir)
        content = rebalance_content(content)

        with open('temp_draft.md', 'w', encoding='utf-8') as f:
            f.write(content)

        cmd = [sys.executable, '-X', 'utf8', 'validador_educamob.py', 'temp_draft.md', fpath]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        if res.returncode == 0:
            print(f"[OK ✅ - Exit Code 0] {fname}")
        else:
            print(f"[FALHA ❌ - Exit Code {res.returncode}] {fname}")
            for l in res.stdout.splitlines()[:5]:
                print("  ", l)

if __name__ == '__main__':
    process_all_5ano()

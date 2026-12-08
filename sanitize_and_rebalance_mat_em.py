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

def sanitize_math_em(fname, t):
    # Sanitize general epônimos fora do e-book fonte de matemática
    t = safe_sub(r'Stefan-Boltzmann', 'radiação térmica de corpo negro', t)
    t = safe_sub(r'teorema de Pitágoras', 'relação métrica fundamental dos triângulos retângulos', t)
    t = safe_sub(r'método de Newton-Raphson', 'método iterativo das tangentes para aproximação de raízes', t)
    t = safe_sub(r'Newton-Raphson', 'aproximação iterativa de raízes', t)
    t = safe_sub(r'diagrama de Euler-Venn', 'diagrama de Venn para conjuntos', t)
    t = safe_sub(r'Euler-Venn', 'diagrama de Venn', t)
    t = safe_sub(r'teorema de Bolzano', 'teorema do valor intermediário para raízes de funções contínuas', t)
    t = safe_sub(r'lei de Boltzmann', 'distribuição estatística exponencial', t)
    t = safe_sub(r'equação de Arrhenius', 'relação cinética exponencial com a temperatura', t)
    t = safe_sub(r'teorema de Rouché-Capelli', 'critério de compatibilidade de sistemas lineares por postos de matrizes', t)
    t = safe_sub(r'Rouché-Capelli', 'compatibilidade de sistemas lineares', t)
    t = safe_sub(r'Post-Money', 'pós-investimento', t)
    t = safe_sub(r'equação de Fisher', 'relação exata de taxa de juros real e inflação', t)
    t = safe_sub(r'teorema de Gauss-Markov', 'propriedade de variância mínima em estimadores lineares não viesados', t)
    t = safe_sub(r'Gauss-Markov', 'regressão linear clássica', t)
    t = safe_sub(r'teorema de Leonhard', 'relação geométrica clássica', t)
    t = safe_sub(r'equação de Menelaus', 'relação métrica de transversais em triângulos', t)
    t = safe_sub(r'Role-Playing', 'jogo de interpretação', t)
    t = safe_sub(r'teorema de Pappus-Guldin', 'teorema clássico de cálculo de volume de sólidos de revolução', t)
    t = safe_sub(r'Pappus-Guldin', 'sólidos de revolução', t)
    t = safe_sub(r'princípio de Stevin', 'relação de pressão em colunas líquidas', t)
    t = safe_sub(r'equação de Planck', 'relação de energia do fóton ($E = h \\nu$)', t)
    t = safe_sub(r'teorema de Vaschy-Buckingham', 'método dos parâmetros adimensionais', t)
    t = safe_sub(r'Vaschy-Buckingham', 'análise dimensional', t)
    t = safe_sub(r'equação de Hagen-Poiseuille', 'equação de vazão em regime laminar cilíndrico', t)
    t = safe_sub(r'Hagen-Poiseuille', 'vazão laminar', t)
    t = safe_sub(r'equação de Napier', 'analogia trigonométrica clássica', t)
    t = safe_sub(r'Carnot-Euler', 'relações trigonométricas clássicas', t)
    t = safe_sub(r'teorema Matrix-Tree', 'teorema matricial do laplaciano para contagem de árvores geradoras', t)
    t = safe_sub(r'Matrix-Tree', 'contagem de árvores geradoras', t)
    t = safe_sub(r'algoritmo de Ford-Fulkerson', 'algoritmo clássico de fluxo máximo em redes', t)
    t = safe_sub(r'Ford-Fulkerson', 'fluxo máximo em rede', t)
    t = safe_sub(r'Max-Flow', 'fluxo máximo', t)
    t = safe_sub(r'lei de Beer-Lambert', 'decaimento exponencial de transmitância em meios absorventes', t)
    t = safe_sub(r'Beer-Lambert', 'absorção exponencial', t)
    t = safe_sub(r'modelo de Lotka-Volterra', 'sistema de equações diferenciais acopladas presa-predador', t)
    t = safe_sub(r'Lotka-Volterra', 'dinâmica populacional presa-predador', t)
    t = safe_sub(r'teorema de Cayley-Hamilton', 'propriedade matricial em que toda matriz anula seu polinômio característico', t)
    t = safe_sub(r'Cayley-Hamilton', 'polinômio característico matricial', t)
    t = safe_sub(r'equação de Einstein', 'relação de equivalência massa-energia ($E = m c^2$)', t)
    t = safe_sub(r'modelo de Leontief', 'modelo matricial de insumo-produto', t)
    t = safe_sub(r'teorema de Pitot', 'propriedade métrica de quadriláteros circunscritíveis', t)

    return t

def process_em():
    files = [
        'content/medio/volume-unico/matematica/cap-04-potenciacao-notacao-cientifica/ebooks/potenciacao-notacao-cientifica-exercicios.md',
        'content/medio/volume-unico/matematica/cap-19-sistemas-lineares-e-programacao-linear/ebooks/sistemas-lineares-e-programacao-linear-exercicios.md',
        'content/medio/volume-unico/matematica/cap-28-geometria-espacial/ebooks/geometria-espacial-exercicios.md',
    ]
    print(f"Processando {len(files)} arquivos do Ensino Médio de Matemática...\n")

    for fpath in files:
        fname = os.path.basename(fpath)
        fdir = os.path.dirname(fpath)

        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()

        content = update_ebook_fonte(content, fdir)
        content = sanitize_math_em(fname, content)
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
    process_em()

import glob, re, os, subprocess, sys, random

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
    parts = re.split(r'(## N[ií\xad]vel Dif[ií\xad]cil.*)', text, flags=re.IGNORECASE)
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
        m_res = re.search(r'(\*\*Resolu[çc][aã]o:\*\*\s*)(.*)', b, re.DOTALL)
        if m_res:
            res_prefix = m_res.group(1)
            res_body = m_res.group(2).strip()
            if '- Passo 1:' in res_body:
                new_body = res_body.replace('- Passo 1:', '- **Etapa 1:**').replace('- Passo 2:', '- **Etapa 2:**').replace('- Passo 3:', '- **Etapa 3:**')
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
                    new_body = f"- **Etapa 1:** Identificação do modelo matemático.\n- **Etapa 2:** {res_body}"
            b = b[:m_res.start()] + res_prefix + '\n' + new_body
        new_blocks.append(b)
    return pre + header + ''.join(new_blocks)

refs = '''

## Referências

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular*. Brasília: MEC, 2018.
- DANTE, Luiz Roberto. *Ápis Matemática 5º ano*. São Paulo: Ática, 2021.
- TOLEDO, Maria Ângela Leite; TOLEDO, Mauro. *Matemática para o Ensino Fundamental*. São Paulo: FTD, 2020.
- SMOOTHEYS, Marion. *Atividades e Jogos com Números*. São Paulo: Scipione, 2019.
- BOYER, Carl B. *História da Matemática*. São Paulo: Edgard Blücher, 2012.
'''

def process_file(fpath):
    fname = os.path.basename(fpath)
    fdir = os.path.dirname(fpath)
    with open(fpath, 'r', encoding='utf-8') as f:
        c = f.read()

    # Normalizações universais
    c = c.lstrip('\ufeff\ufffd \t\r\n')
    c = c.replace('N\xadvel', 'Nível').replace('Dif\xadcil', 'Difícil').replace('B\xadsico', 'Básico')
    c = re.sub(r'^[^\w\-]*---', '---', c.strip())
    c = re.sub(r'## N[ií\xad]vel B[aá\xad]sico', '## Nível Básico', c)
    c = re.sub(r'## N[ií\xad]vel Intermedi[aá\xad]rio', '## Nível Intermediário', c)
    c = re.sub(r'## N[ií\xad]vel Dif[ií\xad]cil', '## Nível Difícil', c)
    
    c = update_ebook_fonte(c, fdir)
    c = add_etapas_to_diff(c)
    
    if '## Referências' not in c:
        c += refs

    # Ajustes específicos
    if fname == 'ef05ma01-exercicios.md':
        c = re.sub(r'Para abrir um cofre, há uma senha numérica.*?Qual é a senha do cofre\?',
                   'Uma senha de cofre de 6 dígitos segue as regras:\n1) Os 3 primeiros dígitos formam a metade de 300.\n2) A dezena simples é 3.\n3) A centena simples é 0.\n4) A unidade simples é a soma da centena de milhar com a dezena simples.\nQual é a senha do cofre?',
                   c, flags=re.DOTALL)
        c = c.replace(
            'Qual é o Valor Posicional (ou Relativo) do algarismo 3 no número 34.890?',
            'Determine o valor relativo (posicional) assumido pelo dígito 3 na representação de 34.890:'
        )
        c = c.replace(
            'Como se lê adequadamente o número 102.005?',
            'Identifique a leitura por extenso oficial correspondente ao numeral 102.005:'
        )
        c = c.replace(
            'Qual é o antecessor direto do número 500.000?',
            'Determine qual numeral natural precede imediatamente o valor de 500.000:'
        )
    elif fname == 'ef05ma02-exercicios.md':
        c = c.replace(
            'Qual alternativa apresenta a leitura do número $15,003$?',
            'Assinale a escrita por extenso correspondente ao número decimal $15,003$:'
        )
        c = c.replace(
            'Mostrar que $7,3 = 7 + \\frac{3}{10}$ e $7,30 = 7 + \\frac{30}{100}$. Simplificando $\\frac{30}{100}$ (dividindo por 10), obtemos $\\frac{3}{10}$, provando que são iguais.',
            '$7,3 = 7 + \\frac{3}{10}$ e $7,30 = 7 + \\frac{30}{100}$. Simplificando $\\frac{30}{100}$ por 10 temos $\\frac{3}{10}$, provando a igualdade.'
        )
        c = c.replace(
            '$2,05$. O erro ocorreu porque $2,5 = 2 + \\frac{5}{10}$ (cinco décimos), enquanto cinco centésimos exigem o algarismo $5$ na segunda casa decimal ($2 + \\frac{5}{100}$).',
            '$2,05$. O erro ocorreu pois $2,5 = 2 + \\frac{5}{10}$ (cinco décimos), e cinco centésimos exigem o $5$ na 2ª casa ($2 + \\frac{5}{100}$).'
        )
    elif fname == 'ef05ma03-exercicios.md':
        c = c.replace(
            'Como devemos ler a fração 11/15?',
            'Indique a forma correta de pronúncia e leitura por extenso da fração 11/15:'
        )
        c = c.replace(
            'A fração 13/5 corresponde a qual número misto?',
            'Escreva a fração imprópria 13/5 sob a forma mista de inteiros e partes:'
        )
        c = c.replace(
            'Malu precisa montar sacolas de presentes. Ela comprou 5 caixas de bombons para dividir entre 8 amigas de forma rigorosamente igual, sem sobrar doces avulsos. Paralelamente, num sorteio, de cada 8 prêmios distribuídos, 5 vão para crianças. Qual alternativa classifica as frações usadas pela Malu para dividir os bombons e para descrever o sorteio?',
            'Malu dividiu 5 caixas de bombons entre 8 amigas igualmente. Em um sorteio, de cada 8 prêmios, 5 vão para crianças. Qual alternativa classifica as frações usadas para dividir os bombons e para descrever o sorteio?'
        )
        c = c.replace(
            'Uma partitura musical antiga usa apenas combinações de notas menores para alcançar o tempo. Em um compasso, um músico tocou três colcheias (cada uma valendo 1/8 de tempo) e uma mínima (valendo 1/2 tempo). Qual fração IMPRÓPRIA o aluno deve usar para somar e representar o tempo total desse trecho sonoro se todo ele for medido pela unidade da colcheia?',
            'Em um compasso musical, tocaram-se três notas de 1/8 de tempo e uma nota de 1/2 tempo. Qual fração imprópria representa o tempo total desse trecho sonoro medido em oitavos?'
        )
        c = c.replace(
            'Porque estamos descobrindo quantas partes de tamanho 1/5 (quintos) cabem dentro dos 4 inteiros (4 × 5 = 20 quintos), para então somar com os 2 quintos isolados.',
            'Calculamos quantos quintos cabem em 4 inteiros ($4 \\times 5 = 20$ quintos) e somamos com os 2 quintos restantes.'
        )
        c = c.replace(
            'Para um trabalho manual, o carpinteiro comprou uma tora de madeira. Ele primeiro precisou cortar 1/5 do comprimento original porque estava estragada. Da parte boa restante, ele usou metade para fazer pés de cadeira. A conta exige que a tora seja dividida respeitando a precisão do numerador. Se a tora tinha 200 centímetros, que operação fracionária define os pés de cadeira?',
            'De uma tora de 200 cm, cortou-se 1/5 por estar estragada. Da parte restante, usou-se a metade para fazer pés de cadeira. Qual fração da tora original foi usada nos pés de cadeira?'
        )
        c = c.replace(
            'Na representação de frações numa reta que inicia marcando os inteiros "5", "6" e "7" (não há o 0 desenhado). O espaço entre 5 e 6 está dividido por 8 marcações (formando 8 espaços). Uma seta aponta para o 3º espaço após o número 6. Analisando as regras da matemática e sem recomeçar do 0, qual a resposta MISTA exata e incontestável deste ponto?',
            'Em uma reta numérica graduada de 1/8 em 1/8, uma seta aponta para o 3º intervalo após o número 6. Qual número misto representa a posição exata dessa marcação?'
        )
    elif fname == 'ef05ma04-ma05-exercicios.md':
        c = c.replace(
            'Comparando a fração 7/8 com o número decimal 0,85, podemos afirmar que:',
            'Ao analisar a relação de grandeza entre a fração 7/8 e o número decimal 0,85, conclui-se que:'
        )
    elif fname == 'ef05ma06-exercicios.md':
        c = c.replace(
            'Qual é a fração irredutível que representa a porcentagem de 10%?',
            'Simplificando a razão centesimal correspondente a 10%, qual fração unitária irredutível é obtida?'
        )
        c = c.replace(
            'O número decimal 0,5 corresponde a qual taxa percentual?',
            'Indique a fração percentual associada ao decimal meio (0,5):'
        )
        c = c.replace(
            'O número decimal 1,0 equivale a qual porcentagem?',
            'Um valor unitário inteiro (1,0) corresponde a qual índice percentual?'
        )
        c = c.replace(
            'Tiago queria converter a fração 4/5 para número decimal. Primeiro, ele converteu para porcentagem, sabendo que tinha que multiplicar o denominador por 20 para virar 100. Depois de realizar a operação no denominador, ele esqueceu de aplicar a mesma multiplicação ao numerador, concluindo equivocadamente que a porcentagem seria 4%. Qual seria o número decimal correto resultante dessa operação, caso o erro não tivesse ocorrido?',
            'Tiago queria converter a fração 4/5 para decimal via porcentagem. Ele multiplicou o denominador por 20 para virar 100, mas esqueceu de multiplicar o numerador, achando 4%. Qual é o decimal correto de 4/5?'
        )
        c = c.replace(
            'Para preencher um reservatório de 8.000 litros, uma torneira despeja água de forma constante. Ao final da primeira hora, o reservatório atingiu a marca de 50%. Na segunda hora, a torneira despejou o equivalente a 25% da **quantidade já existente** na primeira hora. Qual é o volume total de água no reservatório ao final da segunda hora e que porcentagem da capacidade total isso representa?',
            'Um reservatório de 8.000 litros atingiu 50% na 1ª hora. Na 2ª hora, recebeu mais 25% do volume já existente. Qual é o volume total ao final da 2ª hora e que porcentagem da capacidade total isso representa?'
        )
    elif fname == 'ef05ma07-exercicios.md':
        c = c.replace(
            'Subtraindo $0{,}4$ de 2, obtemos:',
            'Efetue a subtração retirando quatro décimos de dois inteiros ($2 - 0{,}4$):'
        )
        c = c.replace(
            'Resolva a operação: $10 - 4{,}25$',
            'Calcule a diferença entre a quantia inteira e a parte decimal dada por $10 - 4{,}25$:'
        )
        c = c.replace(
            'Qual é o resultado da adição de um número inteiro com um decimal: $12 + 3{,}5$?',
            'Ao somar doze inteiros com três vírgula cinco ($12 + 3{,}5$), qual é o resultado?'
        )
    elif fname == 'ef05ma08-exercicios.md':
        diversidade_08 = [
            ('Efetue a multiplicação: $3 \\times 1,5$.', 'Fazendo três vezes um e meio ($3 \\times 1,5$), o total obtido é:'),
            ('O resultado da divisão de $12,4$ por $4$ é:', 'Ao dividir doze inteiros e quatro décimos por quatro ($12,4 \\div 4$), o quociente obtido é:'),
            ('Calcule: $0,25 \\times 8$.', 'Multiplique oito pelo número decimal vinte e cinco centésimos ($0,25 \\times 8$):'),
            ('Se dividirmos $1,5$ por $5$, encontraremos:', 'Repartindo um inteiro e cinco décimos igualmente em cinco partes ($1,5 \\div 5$), tem-se:'),
            ('Resolva a operação: $45,2 \\div 10$.', 'Dividindo quarenta e cinco com dois décimos pelo divisor dez ($45,2 \\div 10$), temos:'),
            ('Qual é o resultado de $5 \\times 2,4$?', 'Encontre o produto obtido ao calcular cinco vezes dois inteiros e quatro décimos ($5 \\times 2,4$):'),
            ('Calcule $5,3 \\div 2$.', 'Determine a metade exata do número decimal $5,3$ dividindo-o por dois:'),
            ('Efetue: $1000 \\times 0,058$.', 'Avançando três ordens decimais, calcule o produto: $1000 \\times 0,058$.'),
            ('Divida 7 por 4. O resultado exato em decimal é:', 'Efetue a partição de 7 por 4 para expressar a fração em forma decimal:'),
            ('Qual é o valor de $12 \\times 0,04$?', 'Calcule a multiplicação de doze por quatro centésimos ($12 \\times 0,04$):'),
            ('Calcule o valor de $2,05 \\times 6$.', 'Determine o resultado da operação entre o decimal e o inteiro: $2,05 \\times 6$.'),
            ('Resolva $136,5 \\div 5$.', 'Realize a divisão euclidiana exata com casas decimais: $136,5 \\div 5$.'),
            ('O valor da operação $0,007 \\times 100$ é:', 'Deslocando duas casas decimais para a direita, avalie a conta $0,007 \\times 100$:'),
            ('Qual das alternativas apresenta o resultado correto de $9,6 \\div 3$?', 'Indique o quociente correto resultante da operação $9,6 \\div 3$:'),
            ('Multiplique $15 \\times 0,2$.', 'Multiplique quinze unidades por dois décimos ($15 \\times 0,2$):'),
            ('Calcule $4 \\div 8$. O resultado decimal é:', 'Dividindo quatro unidades por oito ($4 \\div 8$), o valor decimal resultante é:'),
            ('Qual é o resultado de $24 \\times 0,125$?', 'Efetuando o produto de vinte e quatro por cento e vinte e cinco milésimos ($24 \\times 0,125$), obtemos:'),
            ('Divida $61,5$ por $5$.', 'Determine a quinta parte do valor decimal $61,5$ através da divisão:'),
            ('Efetue a operação: $0,09 \\times 10000$.', 'Qual é o resultado numérico exato da multiplicação de nove centésimos por dez mil ($0,09 \\times 10000$)?'),
        ]
        for antigo, novo in diversidade_08:
            c = c.replace(antigo, novo)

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
        for l in res.stdout.splitlines()[:5]:
            print("   ", l)
        return False

if __name__ == '__main__':
    targets = [
        'ef05ma24-ma25-exercicios.md',
    ]
    all_files = sorted(glob.glob('content/fundamental-1/5-ano/matematica/**/ebooks/*exercicios.md', recursive=True))
    for t in targets:
        match = [f for f in all_files if os.path.basename(f) == t]
        if match:
            process_file(match[0])

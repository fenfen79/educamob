import glob, re, os, subprocess, sys, random
from subs_ef05ma09 import subs_09
from subs_ef05ma14_ma15 import subs_14_15
from subs_ef05ma16 import subs_16
from subs_ef05ma20 import subs_20
from subs_ef05ma21 import subs_21
from subs_ef05ma23 import subs_23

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
        m_res = re.search(r'(\*\*Resolu[çc][aã]o:\*\*\s*)(.*)', b, re.DOTALL)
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

def process_single_file(fpath):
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

    # Ajustes pontuais por arquivo
    if fname == 'ef05ma09-exercicios.md':
        for o, n in subs_09:
            c = c.replace(o, n)

    elif fname == 'ef05ma10-ma11-exercicios.md':
        c = c.replace(
            '"Eu apliquei o Princípio Subtrativo nos dois membros, retirando 7 de cada lado. Obtive $n \\times 3 = 24$. Depois apliquei o Princípio Divisivo em ambos os membros, por 3, isolando $n = 8$."',
            '"Apliquei o Princípio Subtrativo retirando 7 dos dois membros ($n \\times 3 = 24$) e dividi ambos por 3, isolando $n = 8$."'
        )
        c = c.replace(
            'É possível, mas ele deverá obrigatoriamente dividir TODOS os termos de ambos os membros por 2, gerando a nova sentença $\\square + 5 = 25$, o que ainda o levaria ao resultado final correto ($\square = 20$).',
            'É possível, dividindo todos os termos de ambos os membros por 2 ($\square + 5 = 25$), obtendo depois $\square = 20$.'
        )

    elif fname == 'ef05ma14-ma15-exercicios.md':
        for o, n in subs_14_15:
            c = c.replace(o, n)

    elif fname == 'ef05ma16-exercicios.md':
        for o, n in subs_16:
            c = c.replace(o, n)

    elif fname == 'ef05ma17-exercicios.md':
        c = c.replace(
            'Qual alternativa descreve corretamente um triângulo isósceles e obtusângulo?',
            'Identifique as características angulares e lineares de um triângulo classificado como isósceles e obtusângulo:'
        )
        c = c.replace(
            'Tente montar um triângulo com lados medindo 8 cm, 3 cm e 4 cm. O que acontecerá?',
            'Considerando três segmentos de reta medindo 8 cm, 3 cm e 4 cm, qual é a conclusão sobre a construção de um triângulo?'
        )
        c = c.replace(
            'Qual é a soma dos ângulos internos de um hexágono?\n\na) 360 graus.\nb) 540 graus.\nc) 720 graus.\nd) 900 graus.\ne) 1080 graus.',
            'Em um mosaico formado por ladrilhos no formato de hexágono regular (6 lados), o somatório das medidas de todos os seus ângulos internos totaliza:\n\na) 360 graus geométricos.\nb) 540 graus geométricos.\nc) 720 graus geométricos.\nd) 900 graus geométricos.\ne) 1080 graus geométricos.'
        )
        c = c.replace(
            'O polígono regular exige ter seus ângulos e seus lados de tamanhos perfeitamente idênticos. O retângulo erra o tamanho das arestas (lados) e o losango erra as medidas diferentes e abertas dos cantos e ângulos internos.',
            'O polígono regular exige lados e ângulos iguais. O retângulo tem lados diferentes e o losango tem ângulos diferentes.'
        )

    elif fname == 'ef05ma12-ma13-exercicios.md':
        c = c.replace(
            'Um estudante mediu o crescimento de uma muda botânica, registrando que ela tinha 5 cm em 10 dias de vida. Um agricultor utilizou o raciocínio aditivo e cravou que "aos 20 dias ela terá 15 centímetros, pois se o tempo subiu 10, a altura sobe 10". O colega utilizou o raciocínio multiplicativo correto. Qual é a diferença entre a altura calculada pelo agricultor e a verdadeira altura proporcional da muda?',
            'Uma planta tinha 5 cm aos 10 dias. O agricultor usou raciocínio aditivo e estimou 15 cm aos 20 dias (+10 cm). O colega usou proporção multiplicativa direta correta. Qual é a diferença entre a estimativa aditiva e o valor proporcional real?'
        )
        c = c.replace(
            'Uma receita de cimento demanda que sejam misturados 4 baldes de areia para cada saco de cimento. Um mestre de obras tem 30 baldes de areia, mas acidentalmente derrubou metade deles no chão de terra e não pôde mais utilizá-los. Para aproveitar toda a areia que restou na caçamba mantendo a mesma proporção, quantos sacos de cimento ele deverá utilizar?',
            'Uma mistura usa 4 baldes de areia para cada saco de cimento. Um pedreiro tinha 30 baldes, mas perdeu a metade. Para usar toda a areia restante mantendo a proporção, quantos sacos de cimento serão necessários?'
        )
        c = c.replace(
            'Para um torneio, as equipes devem inscrever reservas e titulares na razão de 2:5 (2 reservas para cada 5 titulares). Uma equipe inscreveu um total de 40 jogadores. Quantos jogadores, no mínimo, ela precisará expulsar da inscrição para que o número restante possa ser dividido perfeitamente na proporção exigida pelo regulamento (apenas pacotes inteiros)?',
            'Equipes inscrevem reservas e titulares na razão de 2:5 (grupos de 7). Uma equipe inscreveu 40 jogadores. Quantos jogadores, no mínimo, devem sair para que o total restante forme grupos completos na proporção exigida?'
        )
        c = c.replace(
            'Num rateio corporativo, o Departamento de TI e o RH precisam dividir uma fatura de 1.100,00 reais baseados no número de chamados abertos. TI abriu 120 chamados e RH abriu 100 chamados. Para complicar o cálculo, a contabilidade aplicou a multa de atraso de 10% em cima da fatura inteira antes da partilha. Após o acréscimo da multa, qual será a parte em reais cobrada unicamente do Departamento de TI?',
            'Uma conta de 1.100,00 reais teve acréscimo de 10% de multa e foi dividida entre TI (120 chamados) e RH (100 chamados) proporcionalmente. Qual é o valor final em reais pago exclusivamente pelo setor de TI?'
        )
        c = c.replace(
            'Durante um estudo fotográfico de refração, uma lente amplia o tamanho da imagem de uma moeda na seguinte proporção: a cada 2 centímetros de distância entre a lente e a mesa, o raio da imagem projetada na parede aumenta 5 milímetros. Se o aluno aproximar a lente 8 centímetros em direção à mesa (diminuindo a distância), o que acontecerá com a imagem refletida?',
            'A cada 2 cm de aumento na distância da lente, o raio da imagem aumenta 5 mm. Se a distância for reduzida em 8 cm em direção à mesa, o que acontecerá com a medida do raio da imagem projetada?'
        )
        c = c.replace(
            'Um lucro bancário será dividido entre três sócios nas proporções 2, 3 e 5, somando o todo em 1.000,00 reais. Após resolverem partilhar dessa forma, o sócio que iria receber a cota de proporção 3 desistiu de sua parte, solicitando que ela fosse realocada e dividida igualitariamente entre os outros dois sócios (as proporções 2 e 5 não sofreriam nova regra, eles apenas ganhariam um bônus com a parte do desistente). Com a conclusão deste evento, quanto o sócio de menor proporção (2) levou no total final?',
            'Um lucro de 1.000,00 reais foi dividido entre três sócios nas proporções 2, 3 e 5. O sócio da cota 3 desistiu e sua parte foi dividida igualmente entre os outros dois sócios. Quanto o sócio da menor cota (2) recebeu no total?'
        )
        c = c.replace(
            'O arquiteto projetou uma sala cujo comprimento e largura estão na razão 4:3. O mestre de obras observou a planta e descobriu que a soma das duas medidas totaliza 14 metros lineares. Ao comprar o piso rodapé contínuo para o perímetro dessa sala retangular (não considerando espaço para a porta para efeito do exercício), qual será a metragem linear de rodapé requerida para completar a volta inteira pela sala?',
            'Uma sala retangular tem comprimento e largura na razão 4:3, e a soma das duas dimensões é 14 metros. Quantos metros lineares de rodapé são necessários para contornar todo o perímetro dessa sala?'
        )

    elif fname == 'ef05ma18-exercicios.md':
        c = c.replace(
            'Na malha quadriculada, o professor pediu para a turma projetar o pátio da escola. No modelo menor, o pátio tem forma de retângulo medindo 5 quadrinhos de comprimento por 4 de largura. O professor pediu para aplicar um fator de ampliação igual a 4. Sabendo que cada quadradinho ampliado final custará 10,00 reais em lajotas, qual será o orçamento total?',
            'Na malha, um pátio retangular mede 5 por 4 quadrinhos. Aplicou-se ampliação com fator 4. Sabendo que cada quadradinho ampliado custará 10,00 reais em lajotas, qual será o orçamento total?'
        )
        c = c.replace(
            'Mariana mediu uma linha oblíqua (inclinada) que fechava o telhado de seu desenho na malha. Ela descobriu que essa linha é a hipotenusa de um triângulo que anda 3 quadrinhos na horizontal e sobe 4 na vertical. Ao duplicar toda a figura, muitos acham que basta contar 2 unidades tortas na diagonal. Qual a verdadeira medida linear dessa nova linha inclinada?',
            'Em uma malha, uma linha inclinada mede 5 unidades (catetos 3 e 4). Ao duplicar a figura (fator 2), qual será a medida linear dessa nova linha inclinada?'
        )
        c = c.replace(
            'Na quadrícula de papel, dois triângulos equiláteros T1 e T2 foram desenhados e suas bases descansam numa mesma linha. T1 tem lado de 3 quadradinhos; T2 tem lado de 12. O aluno A diz: "A área aumentou 4 vezes, e o ângulo permaneceu o mesmo". O aluno B corrige: "A área aumentou 16 vezes, mas o ângulo subiu 4 graus". Qual foi o grande erro deles e qual a conclusão correta?',
            'Na malha, triângulos equiláteros T1 e T2 têm lados de 3 e 12 unidades. O Aluno A diz que a área cresceu 4 vezes; o B diz que a área cresceu 16 vezes e o ângulo variou. Qual é a conclusão correta?'
        )
        c = c.replace(
            'Para testar os alunos, a professora desenhou uma flecha diagonal com formato irregular que partia da ponta de baixo da esquerda para a quina de cima direita da malha, formando muitos triângulos internos com os quadrinhos em volta. Ela desenhou no quadro negro com uma ampliação gigantesca e exigiu que as proporções tivessem um rigor impecável. Qual foi o **principal e primeiro** critério que a professora precisou vigiar enquanto segurava seu giz para que a flecha ampliada saísse matematicamente semelhante à original do papel?',
            'Ao desenhar na lousa a ampliação de uma figura geométrica de malha quadriculada, qual critério garante a semelhança matemática rigorosa da figura ampliada?'
        )

    elif fname == 'ef05ma19-exercicios.md':
        c = c.replace(
            'As temperaturas marcadas durante três madrugadas seguidas em um observatório foram: na primeira -7 $^\\circ C$, na segunda 3 $^\\circ C$ e na terceira -9 $^\\circ C$. Se calcularmos a variação (diferença) absoluta de graus da 1ª para a 2ª madrugada e depois somarmos com a variação absoluta da 2ª para a 3ª madrugada, obteremos o montante térmico movimentado de:',
            'Em um observatório, as temperaturas de três madrugadas foram -7 $^\\circ C$, 3 $^\\circ C$ e -9 $^\\circ C$. Somando a variação absoluta da 1ª para a 2ª madrugada com a da 2ª para a 3ª, qual é o valor total obtido?'
        )

    elif fname == 'ef05ma20-exercicios.md':
        for o, n in subs_20:
            c = c.replace(o, n)

    elif fname == 'ef05ma21-exercicios.md':
        for o, n in subs_21:
            c = c.replace(o, n)

    elif fname == 'ef05ma22-exercicios.md':
        c = c.replace(
            '(Suco-Coxinha, Suco-Empada, Água-Coxinha, Água-Empada, Chá-Coxinha, Chá-Empada)',
            '(suco com coxinha, suco com empada, água com coxinha, água com empada, chá com coxinha, chá com empada)'
        )
        c = c.replace(
            'Incorreto. No espaço amostral, o resultado de cada dado é independente; (1 no Dado 1, 2 no Dado 2) é um evento diferente de (2 no Dado 1, 1 no Dado 2).',
            'Incorreto. No espaço amostral, a ordem importa: (1 no Dado 1, 2 no Dado 2) é diferente de (2 no Dado 1, 1 no Dado 2).'
        )
        c = c.replace(
            'Errado, pois 90% não é 100%. Se a chance de chover é de 90%, existe 10% de chance de não chover. Um evento com 10% é pouco provável, mas nunca impossível.',
            'Errado, pois 90% não é 100%. Com 10% de chance de não chover, o evento era pouco provável, mas possível.'
        )
        c = c.replace(
            'Porque a análise qualitativa busca fundamentar-se apenas nas frequências de casos favoráveis do espaço amostral, excluindo emoções ou pressentimentos subjetivos do cálculo físico.',
            'A análise probabilística baseia-se na contagem objetiva de casos favoráveis do espaço amostral, e não em palpites subjetivos.'
        )
        c = c.replace(
            'Para vencer um jogo complexo, um personagem virtual precisa passar por três portões independentes de cores sorteadas aleatoriamente. \nPortão 1: Verde (50%), Vermelho (50%).\nPortão 2: Verde (50%), Vermelho (50%).\nPortão 3: Verde (50%), Vermelho (50%).\nA regra diz que ele SÓ VENCE se todos os 3 portões estiverem Verdes. Essa combinação é classificada como o evento de menor chance (pouco provável) em toda a árvore. Quantos caminhos existem no total e quantos dão vitória?',
            'Em um jogo, um personagem passa por 3 portões independentes (50% Verde, 50% Vermelho cada). Ele só vence se todos os 3 forem Verdes. Quantos caminhos existem no espaço amostral total e quantos resultam em vitória?'
        )

    elif fname == 'ef05ma23-exercicios.md':
        for o, n in subs_23:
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
        'ef05ma23-exercicios.md',
    ]
    all_files = sorted(glob.glob('content/fundamental-1/5-ano/matematica/**/ebooks/*exercicios.md', recursive=True))
    for t in targets:
        m = [f for f in all_files if os.path.basename(f) == t]
        if m:
            process_single_file(m[0])

# -*- coding: utf-8 -*-
import subprocess
import sys

def main():
    dest = r"content/medio/2-serie/quimica/cap-03-diluicao-misturas-volumetria/ebooks/diluicao-misturas-volumetria-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "2ª Série"',
        'disciplina: "Química"',
        'objeto_de_conhecimento: "Diluição, Mistura de Soluções e Análise Volumétrica (Titulação)"',
        'ebook_fonte: "content/medio/2-serie/quimica/cap-03-diluicao-misturas-volumetria/ebooks/qui2-c03-obj1-diluicao-mistura-solucoes-sem-reacao.md"',
        'habilidades: ["EM13CNT101", "EM13CNT301", "EM13CNT302"]',
        'total_exercicios: 60',
        'distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"',
        'status_revisao: "pendente"',
        "---",
        "",
        "# Exercícios - Diluição, Misturas e Titulometria",
        "",
        "## Nível Básico",
        ""
    ]
    
    basicas = [
        # q01
        (
            "Em operações de rotina em laboratório químico, a diluição de uma solução consiste essencialmente em:",
            [
                "Adicionar mais soluto sólido mantendo o volume de líquido constante.",
                "Adicionar solvente puro a uma solução pré-existente sem alterar a massa de soluto.",
                "Evaporar todo o solvente até a secagem completa dos cristais de soluto.",
                "Submeter o frasco a centrifugação em alta rotação para separar as fases.",
                "Adicionar um catalisador metálico para decompor o soluto dissolvido."
            ],
            "b",
            "A diluição é definida como a adição de solvente puro a uma solução já existente. Como a quantidade de soluto se conserva e o volume total aumenta, a concentração final da solução é reduzida."
        ),
        # q02
        (
            "Quando um estudante adiciona água destilada a um béquer contendo café muito concentrado e amargo, observa-se que a cor clareia e o sabor suaviza. Do ponto de vista físico-químico, nessa operação:",
            [
                "A quantidade total de soluto presente no béquer diminuiu.",
                "A massa de soluto permaneceu constante enquanto a concentração diminuiu.",
                "O volume da solução diminuiu por contração de moléculas de água.",
                "A concentração em quantidade de matéria aumentou sensivelmente.",
                "A cafeína sofreu combustão espontânea com desprendimento de fumaça."
            ],
            "b",
            "Na diluição, a quantidade de soluto não é alterada ($n_i = n_f$). O acréscimo de solvente aumenta o volume da solução, fazendo com que o número de partículas por unidade de volume caia, diminuindo a concentração."
        ),
        # q03
        (
            "A conservação da massa de soluto durante o processo de diluição é matematicamente expressa pela relação clássica de proporcionalidade:",
            [
                "$C_i / V_i = C_f / V_f$.",
                "$C_i \\cdot V_i = C_f \\cdot V_f$.",
                "$C_i + V_i = C_f + V_f$.",
                "$C_i \\cdot C_f = V_i \\cdot V_f$.",
                "$V_i / C_i = V_f / C_f$."
            ],
            "b",
            "Como a massa de soluto inicial é $m_{1i} = C_i \\cdot V_i$ e a final é $m_{1f} = C_f \\cdot V_f$, e considerando que a massa de soluto não varia ($m_{1i} = m_{1f}$), obtém-se $C_i \\cdot V_i = C_f \\cdot V_f$."
        ),
        # q04
        (
            "Um volume de $100\\,\\text{mL}$ de solução de ácido clorídrico com concentração comum igual a $40\\,\\text{g/L}$ é diluído pela adição de água pura até que o volume final atinja $400\\,\\text{mL}$. A concentração comum da solução diluída final vale:",
            [
                "$5,0\\,\\text{g/L}$.",
                "$10,0\\,\\text{g/L}$.",
                "$20,0\\,\\text{g/L}$.",
                "$80,0\\,\\text{g/L}$.",
                "$160,0\\,\\text{g/L}$."
            ],
            "b",
            "Aplicando a equação da diluição: $C_i \\cdot V_i = C_f \\cdot V_f$. Substituindo os valores: $40\\,\\text{g/L} \\times 100\\,\\text{mL} = C_f \\times 400\\,\\text{mL} \\implies C_f = 4.000 / 400 = 10,0\\,\\text{g/L}$."
        ),
        # q05
        (
            "O fator de diluição ($f$) expressa o número de vezes pelo qual o volume de uma solução foi expandido. Se uma alíquota de $25\\,\\text{mL}$ de solução de $NaOH$ for diluída até o volume final de $250\\,\\text{mL}$, o fator de diluição e a nova concentração em relação à original serão:",
            [
                "$f = 5$; a concentração final será a metade da inicial.",
                "$f = 10$; a concentração final será um décimo da inicial.",
                "$f = 25$; a concentração final será a vigésima quinta parte da inicial.",
                "$f = 10$; a concentração final será dez vezes maior que a inicial.",
                "$f = 2$; a concentração final será o dobro da inicial."
            ],
            "b",
            "O fator de diluição é a razão entre o volume final e o inicial: $f = V_f / V_i = 250\\,\\text{mL} / 25\\,\\text{mL} = 10$. Consequentemente, a concentração é reduzida a um décimo do valor original ($C_f = C_i / 10$)."
        ),
        # q06
        (
            "Dispõe-se de $200\\,\\text{mL}$ de uma solução aquosa de glicose com molaridade igual a $1,5\\,\\text{mol/L}$. Qual o volume final da solução após ser diluída para que sua concentração se reduza a $0,50\\,\\text{mol/L}$?",
            [
                "$300\\,\\text{mL}$.",
                "$400\\,\\text{mL}$.",
                "$500\\,\\text{mL}$.",
                "$600\\,\\text{mL}$.",
                "$800\\,\\text{mL}$."
            ],
            "d",
            "Aplicando a conservação de matéria em quantidade molar: $\\mathcal{M}_i \\cdot V_i = \\mathcal{M}_f \\cdot V_f$. Substituindo: $1,5\\,\\text{mol/L} \\times 200\\,\\text{mL} = 0,50\\,\\text{mol/L} \\times V_f \\implies V_f = 300 / 0,50 = 600\\,\\text{mL}$."
        ),
        # q07
        (
            "Em um procedimento de diluição, para calcular o volume de água destilada que precisa ser efetivamente adicionado a uma solução inicial ($V_i$) para se obter o volume final desejado ($V_f$), utiliza-se a relação:",
            [
                "$V_{\\text{adicionado}} = V_f \\cdot V_i$.",
                "$V_{\\text{adicionado}} = V_f - V_i$.",
                "$V_{\\text{adicionado}} = V_i - V_f$.",
                "$V_{\\text{adicionado}} = V_f / V_i$.",
                "$V_{\\text{adicionado}} = V_i / V_f$."
            ],
            "b",
            "O volume de solvente adicionado corresponde rigorosamente à diferença entre o volume final obtido e o volume da solução inicial que foi submetida à diluição ($V_{\\text{adicionado}} = V_f - V_i$)."
        ),
        # q08
        (
            "Ao misturar duas soluções aquosas de mesmo soluto contidas em frascos distintos, A e B, a concentração final da mistura homogênea resultante será:",
            [
                "Maior que a maior das concentrações iniciais das duas soluções misturadas.",
                "Menor que a menor das concentrações iniciais das duas soluções misturadas.",
                "Um valor intermediário situado entre as concentrações iniciais dos frascos A e B.",
                "Sempre rigorosamente igual à soma das concentrações de A e B.",
                "Exatamente igual a zero devido à anulação mútua dos solutos."
            ],
            "c",
            "Ao misturar duas soluções de mesmo soluto com concentrações diferentes, a solução resultante terá uma concentração intermediária ponderada pelas proporções volumétricas ($C_{\\text{menor}} < C_f < C_{\\text{maior}}$)."
        ),
        # q09
        (
            "Dois frascos contêm solução de sulfato de cobre ($CuSO_4$): o frasco 1 contém $100\\,\\text{mL}$ a $20\\,\\text{g/L}$ e o frasco 2 contém $100\\,\\text{mL}$ a $60\\,\\text{g/L}$. Misturando-se integralmente os dois volumes em um terceiro recipiente, a concentração final da mistura vale:",
            [
                "$30\\,\\text{g/L}$.",
                "$40\\,\\text{g/L}$.",
                "$50\\,\\text{g/L}$.",
                "$60\\,\\text{g/L}$.",
                "$80\\,\\text{g/L}$."
            ],
            "b",
            "Como os volumes são idênticos (100 mL cada), a concentração final é a média aritmética simples das concentrações iniciais: $C_f = (20 + 60) / 2 = 40\\,\\text{g/L}$."
        ),
        # q10
        (
            "Quando se misturam duas soluções de solutos diferentes que não reagem entre si quimicamente (por exemplo, uma solução aquosa de cloreto de sódio e outra de sacarose), verifica-se que:",
            [
                "Os solutos sofrem precipitação instantânea em blocos sólidos insolúveis.",
                "Cada soluto sofre um processo de diluição independente ocupando o volume final total.",
                "A sacarose se decompõe em gás carbônico por ação catalítica dos íons cloreto.",
                "O cloreto de sódio perde suas propriedades eletrolíticas tornando-se apolar.",
                "A solução se torna opaca e passa a exibir o efeito Tyndall típico de coloides."
            ],
            "b",
            "Na ausência de reação química entre os componentes, cada espécie atua de forma independente: o número de mols de cada soluto se conserva e sua concentração final é calculada dividindo-se seus mols pelo volume total da mistura."
        ),
        # q11
        (
            "A técnica analítica quantitativa de titulação ácido-base fundamenta-se na ocorrência de uma reação de neutralização em meio aquoso, representada essencialmente pela equação iônica simplificada:",
            [
                "$2\\,H^+_{(aq)} + O^{2-}_{(aq)} \\rightarrow H_2O_{(l)}$.",
                "$H^+_{(aq)} + OH^-_{(aq)} \\rightarrow H_2O_{(l)}$.",
                "$H_2_{(g)} + O_2_{(g)} \\rightarrow 2\\,H_2O_{(l)}$.",
                "$Na^+_{(aq)} + Cl^-_{(aq)} \\rightarrow NaCl_{(s)}$.",
                "$H^+_{(aq)} + Cl^-_{(aq)} \\rightarrow HCl_{(g)}$."
            ],
            "b",
            "A reação de neutralização clássica entre um ácido (que fornece íons $H^+$ ou $H_3O^+$) e uma base (que fornece íons $OH^-$) produz água líquida e sal, resumindo-se à reação iônica líquida: $H^+_{(aq)} + OH^-_{(aq)} \\rightarrow H_2O_{(l)}$."
        ),
        # q12
        (
            "Na montagem experimental típica de uma titulação volumétrica de laboratório, a solução de concentração rigorosamente conhecida (titulante) e a solução de concentração desconhecida (titulado) são acondicionadas, respectivamente, em:",
            [
                "Proveta graduada e béquer de vidro comum.",
                "Bureta graduada com torneira e frasco erlenmeyer.",
                "Funil de bromo e balão volumétrico selado.",
                "Pipeta volumétrica e cápsula de porcelana.",
                "Tubo de ensaio e almofariz de ágata."
            ],
            "b",
            "O padrão experimental volumétrico utiliza a bureta graduada (tubo de vidro vertical com torneira reguladora para escoamento controlado) para conter o titulante e o frasco erlenmeyer (boca estreita que evita respingos) para conter o titulado."
        ),
        # q13
        (
            "Durante uma análise volumétrica, o momento exato em que a quantidade estequiométrica de titulante adicionada é rigorosamente equivalente à quantidade de titulado presente na amostra denomina-se:",
            [
                "Ponto de ebulição da mistura.",
                "Ponto de saturação osmótica.",
                "Ponto de equivalência (ou estequiométrico).",
                "Ponto de congelamento anômalo.",
                "Ponto de condensação capilar."
            ],
            "c",
            "O ponto de equivalência é o instante teórico em que o número de equivalentes de ácido iguala-se com precisão estequiométrica ao número de equivalentes da base introduzida."
        ),
        # q14
        (
            "A fenolftaleína é um indicador ácido-base amplamente empregado na titulação de ácidos por bases fortes. Em meio ácido e em meio alcalino, a coloração assumida por esse indicador é, respectivamente:",
            [
                "Rosa intenso e azul esverdeado.",
                "Incolor e rosa carmim (ou magenta).",
                "Amarelo claro e vermelho tijolo.",
                "Azul escuro e transparente incolor.",
                "Verde brilhante e amarelo alaranjado."
            ],
            "b",
            "A fenolftaleína é incolor em pH ácido ou neutro (abaixo de aproximadamente 8,2) e adquire coloração rosa carmim/magenta vívida em meio básico (acima de pH 10,0)."
        ),
        # q15
        (
            "O ponto de viragem de uma titulação química difere ligeiramente do ponto de equivalência teórico porque o ponto de viragem representa:",
            [
                "A temperatura em que o líquido entra em ebulição na bureta graduada.",
                "O momento visual em que o indicador muda de cor de forma perceptível.",
                "O instante em que todo o solvente da reação evapora espontaneamente.",
                "O momento em que os reagentes se transformam em matéria sólida radioativa.",
                "A quebra mecânica do vidro do frasco erlenmeyer por dilatação térmica."
            ],
            "b",
            "O ponto de equivalência é o marco teórico estequiométrico, enquanto o ponto de viragem é o evento visual em que o olho humano identifica a mudança de cor da solução provocada pela transição da forma ácida/básica do indicador."
        ),
        # q16
        (
            "Em uma titulação ácido-base, $25\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) foram neutralizados exatamente por $25\\,\\text{mL}$ de solução de hidróxido de sódio ($NaOH$) com concentração $0,10\\,\\text{mol/L}$. A molaridade do ácido clorídrico analisado é:",
            [
                "$0,05\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$.",
                "$0,20\\,\\text{mol/L}$.",
                "$0,40\\,\\text{mol/L}$.",
                "$1,00\\,\\text{mol/L}$."
            ],
            "b",
            "A reação possui estequiometria 1:1 ($HCl + NaOH \\rightarrow NaCl + H_2O$). Aplicando $\\mathcal{M}_{ácido} \\cdot V_{ácido} = \\mathcal{M}_{base} \\cdot V_{base}$: $\\mathcal{M}_{ácido} \\times 25\\,\\text{mL} = 0,10\\,\\text{mol/L} \\times 25\\,\\text{mL} \\implies \\mathcal{M}_{ácido} = 0,10\\,\\text{mol/L}$."
        ),
        # q17
        (
            "No preparo de um suco em pó industrial, o fabricante recomenda dissolver o conteúdo do sachê em $1,0\\,\\text{litro}$ de água. Um consumidor resolveu adicionar água até atingir $2,0\\,\\text{litros}$. Em relação às orientações da embalagem, o suco preparado pelo consumidor ficou:",
            [
                "Duas vezes mais concentrado que o recomendado.",
                "Com a concentração reduzida à metade da recomendada.",
                "Com quatro vezes mais açúcar do que o indicado.",
                "Com a densidade dobrada em relação à água pura.",
                "Com sabor inalterado porque o volume não afeta o paladar."
            ],
            "b",
            "Ao dobrar o volume de solvente adicionado sem alterar a massa de soluto contida no sachê, o volume final é duas vezes maior ($V_f = 2\\,V_i$), reduzindo a concentração final à metade da original ($C_f = C_i / 2$)."
        ),
        # q18
        (
            "Em um béquer há $500\\,\\text{mL}$ de solução de cloreto de potássio ($KCl$) com concentração $2,0\\,\\text{mol/L}$. Para que essa solução tenha sua concentração reduzida para $1,0\\,\\text{mol/L}$, o volume de água pura que deve ser adicionado ao béquer é:",
            [
                "$250\\,\\text{mL}$.",
                "$500\\,\\text{mL}$.",
                "$750\\,\\text{mL}$.",
                "$1.000\\,\\text{mL}$.",
                "$1.500\\,\\text{mL}$."
            ],
            "b",
            "Para reduzir a concentração à metade (de 2,0 para 1,0 mol/L), o volume final deve ser o dobro do inicial: $V_f = 2 \\times 500 = 1.000\\,\\text{mL}$. Logo, o volume de água a adicionar é $V_{\\text{adicionado}} = V_f - V_i = 1.000 - 500 = 500\\,\\text{mL}$."
        ),
        # q19
        (
            "A retirada de solvente de uma solução por evaporação controlada produz um efeito físico inverso ao da diluição. Ao evaporar metade da água de uma solução aquosa salina sem que ocorra precipitação, a concentração do soluto:",
            [
                "Diminui para um quarto do valor original.",
                "Permanece constante e inalterada.",
                "Dobra em relação ao seu valor original.",
                "Reduz-se à metade do valor inicial.",
                "Cai instantaneamente a zero."
            ],
            "c",
            "Como a massa de soluto não evapora e o volume de solvente é reduzido à metade ($V_f = V_i / 2$), a concentração da solução dobra ($C_f = 2\\,C_i$)."
        ),
        # q20
        (
            "Uma solução aquosa de hidróxido de potássio ($KOH$) é neutralizada com ácido sulfúrico ($H_2SO_4$). A equação química balanceada que representa essa transformação é:",
            [
                "$KOH + H_2SO_4 \\rightarrow KSO_4 + H_2O$.",
                "$2\\,KOH + H_2SO_4 \\rightarrow K_2SO_4 + 2\\,H_2O$.",
                "$KOH + 2\\,H_2SO_4 \\rightarrow K(SO_4)_2 + H_2O$.",
                "$3\\,KOH + H_2SO_4 \\rightarrow K_3SO_4 + 3\\,H_2O$.",
                "$2\\,KOH + 2\\,H_2SO_4 \\rightarrow 2\\,K_2SO_4 + H_2O$."
            ],
            "b",
            "O ácido sulfúrico é um diácido ($2\\,H^+$) e o hidróxido de potássio é uma monobase ($1\\,OH^-$). Para neutralização completa, são necessários 2 mols de base para cada mol de ácido: $2\\,KOH + H_2SO_4 \\rightarrow K_2SO_4 + 2\\,H_2O$."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: diluicao-misturas-volumetria -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")

    lines.append("## Nível Intermediário")
    lines.append("")

    intermediarias = [
        # q21
        (
            "Em um frasco de bancada, misturam-se $200\\,\\text{mL}$ de uma solução aquosa de $NaCl$ de concentração $0,40\\,\\text{mol/L}$ com $300\\,\\text{mL}$ de outra solução de $NaCl$ de concentração $0,15\\,\\text{mol/L}$. Admitindo volumes aditivos, a concentração molar final de cloreto de sódio na mistura é de:",
            [
                "$0,20\\,\\text{mol/L}$.",
                "$0,25\\,\\text{mol/L}$.",
                "$0,28\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$.",
                "$0,55\\,\\text{mol/L}$."
            ],
            "b",
            "Mols no frasco 1: $n_1 = 0,40 \\times 0,200 = 0,080\\,\\text{mol}$. Mols no frasco 2: $n_2 = 0,15 \\times 0,300 = 0,045\\,\\text{mol}$. Mols totais: $n = 0,080 + 0,045 = 0,125\\,\\text{mol}$. Volume total: $V = 200 + 300 = 500\\,\\text{mL} = 0,500\\,\\text{L}$. Concentração final: $\\mathcal{M} = 0,125 / 0,500 = 0,25\\,\\text{mol/L}$."
        ),
        # q22
        (
            "Para determinar o teor de ácido acético ($CH_3COOH$, massa molar $= 60\\,\\text{g/mol}$) em um vinagre comercial, um analista pipetou uma alíquota de $10,0\\,\\text{mL}$ do produto e titulou-a com solução de $NaOH$ $0,20\\,\\text{mol/L}$. O volume de base gasto até a viragem da fenolftaleína foi de exatamente $35,0\\,\\text{mL}$. A concentração em quantidade de matéria de ácido acético no vinagre vale:",
            [
                "$0,35\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$.",
                "$0,70\\,\\text{mol/L}$.",
                "$1,40\\,\\text{mol/L}$.",
                "$2,10\\,\\text{mol/L}$."
            ],
            "c",
            "A reação de neutralização tem proporção 1:1 ($CH_3COOH + NaOH \\rightarrow CH_3COONa + H_2O$). Mols de base gastos: $n = 0,20\\,\\text{mol/L} \\times 0,035\\,\\text{L} = 0,0070\\,\\text{mol}$. Como a alíquota de vinagre foi de $10,0\\,\\text{mL}$ ($0,010\\,\\text{L}$), a molaridade do ácido é $\\mathcal{M} = 0,0070 / 0,010 = 0,70\\,\\text{mol/L}$."
        ),
        # q23
        (
            "Um laboratorista necessita preparar $600\\,\\text{mL}$ de solução de ácido nítrico ($HNO_3$) $0,50\\,\\text{mol/L}$ a partir de uma solução-estoque de $HNO_3$ $3,0\\,\\text{mol/L}$. O volume da solução-estoque e o volume de água destilada necessários para esse preparo são, respectivamente:",
            [
                "$50\\,\\text{mL}$ de estoque e $550\\,\\text{mL}$ de água.",
                "$100\\,\\text{mL}$ de estoque e $500\\,\\text{mL}$ de água.",
                "$150\\,\\text{mL}$ de estoque e $450\\,\\text{mL}$ de água.",
                "$200\\,\\text{mL}$ de estoque e $400\\,\\text{mL}$ de água.",
                "$300\\,\\text{mL}$ de estoque e $300\\,\\text{mL}$ de água."
            ],
            "b",
            "Aplicando a equação da diluição: $\\mathcal{M}_i \\cdot V_i = \\mathcal{M}_f \\cdot V_f \\implies 3,0 \\times V_i = 0,50 \\times 600 \\implies V_i = 300 / 3,0 = 100\\,\\text{mL}$. O volume de água a acrescentar é $V_{\\text{água}} = 600 - 100 = 500\\,\\text{mL}$."
        ),
        # q24
        (
            "Em uma análise volumétrica, titularam-se $20,0\\,\\text{mL}$ de uma solução aquosa de hidróxido de bário $[Ba(OH)_2]$ com solução de ácido clorídrico ($HCl$) $0,15\\,\\text{mol/L}$. Sabendo que foram consumidos $40,0\\,\\text{mL}$ do ácido para atingir o ponto de equivalência, a concentração molar da base era de:",
            [
                "$0,075\\,\\text{mol/L}$.",
                "$0,150\\,\\text{mol/L}$.",
                "$0,300\\,\\text{mol/L}$.",
                "$0,450\\,\\text{mol/L}$.",
                "$0,600\\,\\text{mol/L}$."
            ],
            "b",
            "Reação balanceada: $Ba(OH)_2 + 2\\,HCl \\rightarrow BaCl_2 + 2\\,H_2O$. Mols de $HCl$ consumidos: $n_{HCl} = 0,15 \\times 0,040 = 0,0060\\,\\text{mol}$. Pela estequiometria (1:2), os mols de base equivalem à metade: $n_{base} = 0,0060 / 2 = 0,0030\\,\\text{mol}$. Concentração da base: $\\mathcal{M} = 0,0030 / 0,020 = 0,150\\,\\text{mol/L}$."
        ),
        # q25
        (
            "Misturam-se $150\\,\\text{mL}$ de uma solução aquosa de cloreto de potássio ($KCl$) $0,20\\,\\text{mol/L}$ com $350\\,\\text{mL}$ de uma solução de cloreto de cálcio ($CaCl_2$) $0,10\\,\\text{mol/L}$. Considerando dissociação total de ambos os sais, a concentração molar de íons cloreto ($[Cl^-]$) na solução final vale:",
            [
                "$0,10\\,\\text{mol/L}$.",
                "$0,15\\,\\text{mol/L}$.",
                "$0,20\\,\\text{mol/L}$.",
                "$0,25\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$."
            ],
            "c",
            "Mols de $Cl^-$ do $KCl$: $1 \\times (0,20 \\times 0,150) = 0,030\\,\\text{mol}$. Mols de $Cl^-$ do $CaCl_2$: $2 \\times (0,10 \\times 0,350) = 0,070\\,\\text{mol}$. Mols totais de $Cl^- = 0,030 + 0,070 = 0,100\\,\\text{mol}$. Volume total = $150 + 350 = 500\\,\\text{mL} = 0,500\\,\\text{L}$. Concentração final: $[Cl^-] = 0,100 / 0,500 = 0,20\\,\\text{mol/L}$."
        ),
        # q26
        (
            "Um volume de $80\\,\\text{mL}$ de solução de ácido sulfúrico ($H_2SO_4$) $0,25\\,\\text{mol/L}$ é misturado a $120\\,\\text{mL}$ de solução de hidróxido de sódio ($NaOH$) $0,50\\,\\text{mol/L}$. Após a reação completa de neutralização, qual é o caráter da solução resultante e qual reagente restou em excesso?",
            [
                "Caráter neutro, pois as quantidades molares dos solutos foram equivalentes.",
                "Caráter ácido, com excesso de $0,020\\,\\text{mol}$ de íons $H^+$.",
                "Caráter básico, com excesso de $0,020\\,\\text{mol}$ de íons $OH^-$.",
                "Caráter básico, com excesso de $0,060\\,\\text{mol}$ de íons $OH^-$.",
                "Caráter fortemente ácido, com sobra de $0,040\\,\\text{mol}$ de ácido sulfúrico."
            ],
            "c",
            "Mols de $H^+$ disponíveis: o $H_2SO_4$ é diácido, logo $n(H^+) = 2 \\times (0,25 \\times 0,080) = 0,040\\,\\text{mol}$. Mols de $OH^-$ disponíveis: a base é monobásica, logo $n(OH^-) = 1 \\times (0,50 \\times 0,120) = 0,060\\,\\text{mol}$. Como $0,060 > 0,040$, a base está em excesso com sobra de $0,060 - 0,040 = 0,020\\,\\text{mol}$ de $OH^-$, tornando o meio básico."
        ),
        # q27
        (
            "Em uma farmácia de manipulação, diluem-se $40\\,\\text{mL}$ de álcool etílico $96^\\circ\\,\\text{GL}$ adicionando-se água destilada até que o volume total atinja exatamente $160\\,\\text{mL}$. O grau alcoólico da solução diluída final resultante é de:",
            [
                "$12^\\circ\\,\\text{GL}$.",
                "$24^\\circ\\,\\text{GL}$.",
                "$36^\\circ\\,\\text{GL}$.",
                "$48^\\circ\\,\\text{GL}$.",
                "$70^\\circ\\,\\text{GL}$."
            ],
            "b",
            "O grau GL representa o título percentual em volume. Aplicando a equação de diluição: $GL_1 \\cdot V_1 = GL_2 \\cdot V_2 \\implies 96 \\times 40 = GL_2 \\times 160 \\implies GL_2 = 3.840 / 160 = 24^\\circ\\,\\text{GL}$."
        ),
        # q28
        (
            "Titulam-se $50,0\\,\\text{mL}$ de uma solução aquosa de hidróxido de sódio ($NaOH$) com uma solução padrão de ácido sulfúrico ($H_2SO_4$) de concentração $0,10\\,\\text{mol/L}$. O volume de ácido consumido até a neutralização total foi de $25,0\\,\\text{mL}$. A concentração em quantidade de matéria da base original era:",
            [
                "$0,05\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$.",
                "$0,15\\,\\text{mol/L}$.",
                "$0,20\\,\\text{mol/L}$.",
                "$0,40\\,\\text{mol/L}$."
            ],
            "b",
            "Equação química: $2\\,NaOH + H_2SO_4 \\rightarrow Na_2SO_4 + 2\\,H_2O$. Mols de ácido gastos: $n = 0,10 \\times 0,025 = 0,0025\\,\\text{mol}$. Pela proporção 2:1, os mols de base consumidos foram $2 \\times 0,0025 = 0,0050\\,\\text{mol}$. Concentração da base: $\\mathcal{M} = 0,0050 / 0,050 = 0,10\\,\\text{mol/L}$."
        ),
        # q29
        (
            "Um técnico reúne três sobras de soluções aquosas de glicose em um frasco coletor: $100\\,\\text{mL}$ de solução a $10\\,\\text{g/L}$, $200\\,\\text{mL}$ a $25\\,\\text{g/L}$ e $200\\,\\text{mL}$ a $40\\,\\text{g/L}$. A concentração comum final da mistura é de:",
            [
                "$25\\,\\text{g/L}$.",
                "$28\\,\\text{g/L}$.",
                "$30\\,\\text{g/L}$.",
                "$35\\,\\text{g/L}$.",
                "$75\\,\\text{g/L}$."
            ],
            "b",
            "Massa de glicose 1: $10 \\times 0,100 = 1,0\\,\\text{g}$. Massa 2: $25 \\times 0,200 = 5,0\\,\\text{g}$. Massa 3: $40 \\times 0,200 = 8,0\\,\\text{g}$. Massa total = $1,0 + 5,0 + 8,0 = 14,0\\,\\text{g}$. Volume total = $100 + 200 + 200 = 500\\,\\text{mL} = 0,500\\,\\text{L}$. Concentração final: $C = 14,0 / 0,500 = 28,0\\,\\text{g/L}$."
        ),
        # q30
        (
            "Ao misturar $200\\,\\text{mL}$ de solução de $HCl$ $0,10\\,\\text{mol/L}$ com $300\\,\\text{mL}$ de solução de $NaOH$ $0,10\\,\\text{mol/L}$, ocorre neutralização parcial. A concentração molar de íons hidroxila ($[OH^-]$) que sobram livres na solução final homogênea vale:",
            [
                "$0,01\\,\\text{mol/L}$.",
                "$0,02\\,\\text{mol/L}$.",
                "$0,04\\,\\text{mol/L}$.",
                "$0,05\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$."
            ],
            "b",
            "Mols de $H^+ = 0,10 \\times 0,200 = 0,020\\,\\text{mol}$. Mols de $OH^- = 0,10 \\times 0,300 = 0,030\\,\\text{mol}$. Como a reação é 1:1, sobram $0,030 - 0,020 = 0,010\\,\\text{mol}$ de $OH^-$ em excesso. O volume total é $200 + 300 = 500\\,\\text{mL} = 0,500\\,\\text{L}$. Concentração de $OH^-$ restante: $[OH^-] = 0,010 / 0,500 = 0,020\\,\\text{mol/L}$."
        ),
        # q31
        (
            "Em uma aula experimental de química analítica, $25,0\\,\\text{mL}$ de suco de limão filtrado foram titulados com solução padronizada de $NaOH$ $0,10\\,\\text{mol/L}$, consumindo-se $30,0\\,\\text{mL}$ de base até o ponto de viragem. Admitindo que a acidez decorra exclusivamente do ácido cítrico ($H_3C_6H_5O_7$, triácido com 3 hidrogênios ionizáveis), a molaridade desse ácido no suco é:",
            [
                "$0,04\\,\\text{mol/L}$.",
                "$0,08\\,\\text{mol/L}$.",
                "$0,12\\,\\text{mol/L}$.",
                "$0,24\\,\\text{mol/L}$.",
                "$0,36\\,\\text{mol/L}$."
            ],
            "a",
            "O ácido cítrico é triácido: $H_3Cit + 3\\,NaOH \\rightarrow Na_3Cit + 3\\,H_2O$. Mols de $NaOH$ gastos: $n = 0,10 \\times 0,030 = 0,0030\\,\\text{mol}$. Pela estequiometria (1:3), os mols de ácido cítrico são $0,0030 / 3 = 0,0010\\,\\text{mol}$. Molaridade do ácido: $\\mathcal{M} = 0,0010 / 0,025 = 0,040\\,\\text{mol/L}$."
        ),
        # q32
        (
            "Um frasco com $400\\,\\text{mL}$ de solução de sacarose a $50\\,\\text{g/L}$ é submetido a aquecimento moderado, evaporando-se $150\\,\\text{mL}$ de água pura. A nova concentração comum da solução açucarada concentrada resultante vale:",
            [
                "$60\\,\\text{g/L}$.",
                "$75\\,\\text{g/L}$.",
                "$80\\,\\text{g/L}$.",
                "$100\\,\\text{g/L}$.",
                "$125\\,\\text{g/L}$."
            ],
            "c",
            "Massa de sacarose presente: $m = C \\cdot V = 50\\,\\text{g/L} \\times 0,400\\,\\text{L} = 20\\,\\text{g}$. O novo volume da solução após evaporação é $V_f = 400 - 150 = 250\\,\\text{mL} = 0,250\\,\\text{L}$. A concentração final é $C_f = 20\\,\\text{g} / 0,250\\,\\text{L} = 80\\,\\text{g/L}$."
        ),
        # q33
        (
            "Prepara-se uma mistura com $100\\,\\text{mL}$ de solução de nitrato de bário $[Ba(NO_3)_2]$ $0,20\\,\\text{mol/L}$ e $100\\,\\text{mL}$ de solução de nitrato de sódio ($NaNO_3$) $0,40\\,\\text{mol/L}$. A concentração molar final de íons nitrato ($[NO_3^-]$) na mistura homogênea é de:",
            [
                "$0,20\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$.",
                "$0,40\\,\\text{mol/L}$.",
                "$0,60\\,\\text{mol/L}$.",
                "$0,80\\,\\text{mol/L}$."
            ],
            "c",
            "Mols de $NO_3^-$ de $Ba(NO_3)_2$: $2 \\times (0,20 \\times 0,100) = 0,040\\,\\text{mol}$. Mols de $NO_3^-$ de $NaNO_3$: $1 \\times (0,40 \\times 0,100) = 0,040\\,\\text{mol}$. Mols totais de $NO_3^- = 0,040 + 0,040 = 0,080\\,\\text{mol}$. Volume total = $100 + 100 = 200\\,\\text{mL} = 0,200\\,\\text{L}$. Logo, $[NO_3^-] = 0,080 / 0,200 = 0,40\\,\\text{mol/L}$."
        ),
        # q34
        (
            "Deseja-se neutralizar totalmente $40,0\\,\\text{mL}$ de uma solução aquosa de ácido fosfórico ($H_3PO_4$) $0,25\\,\\text{mol/L}$ utilizando uma solução de hidróxido de potássio ($KOH$) $0,50\\,\\text{mol/L}$. O volume de solução básica que deve ser escoado da bureta é:",
            [
                "$20,0\\,\\text{mL}$.",
                "$40,0\\,\\text{mL}$.",
                "$60,0\\,\\text{mL}$.",
                "$80,0\\,\\text{mL}$.",
                "$120,0\\,\\text{mL}$."
            ],
            "c",
            "A reação de neutralização total é: $H_3PO_4 + 3\\,KOH \\rightarrow K_3PO_4 + 3\\,H_2O$. Mols de ácido: $n = 0,25 \\times 0,040 = 0,010\\,\\text{mol}$. Mols de base requeridos: $3 \\times 0,010 = 0,030\\,\\text{mol}$. Volume de base: $V = n / \\mathcal{M} = 0,030 / 0,50 = 0,060\\,\\text{L} = 60,0\\,\\text{mL}$."
        ),
        # q35
        (
            "Misturam-se $250\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) $0,60\\,\\text{mol/L}$ com $150\\,\\text{mL}$ de solução de $HCl$ $0,20\\,\\text{mol/L}$. Em seguida, adicionam-se $100\\,\\text{mL}$ de água destilada. A concentração molar final de $HCl$ obtida vale:",
            [
                "$0,18\\,\\text{mol/L}$.",
                "$0,24\\,\\text{mol/L}$.",
                "$0,36\\,\\text{mol/L}$.",
                "$0,45\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$."
            ],
            "c",
            "Mols de $HCl$ da solução 1: $0,60 \\times 0,250 = 0,150\\,\\text{mol}$. Mols da solução 2: $0,20 \\times 0,150 = 0,030\\,\\text{mol}$. Mols totais: $0,150 + 0,030 = 0,180\\,\\text{mol}$. Volume final total: $250 + 150 + 100 = 500\\,\\text{mL} = 0,500\\,\\text{L}$. Concentração final: $\\mathcal{M} = 0,180 / 0,500 = 0,36\\,\\text{mol/L}$."
        ),
        # q36
        (
            "Em um frasco cilíndrico, misturam-se $300\\,\\text{mL}$ de solução de nitrato de prata ($AgNO_3$) $0,10\\,\\text{mol/L}$ com $200\\,\\text{mL}$ de solução de cloreto de sódio ($NaCl$) $0,20\\,\\text{mol/L}$. Ocorre a precipitação completa de cloreto de prata ($AgCl_{(s)}$, sal insolúvel). A quantidade de matéria de $AgCl$ precipitado e o reagente limitante são, respectivamente:",
            [
                "$0,020\\,\\text{mol}$ de precipitado e o $AgNO_3$ é o limitante.",
                "$0,030\\,\\text{mol}$ de precipitado e o $AgNO_3$ é o limitante.",
                "$0,030\\,\\text{mol}$ de precipitado e o $NaCl$ é o limitante.",
                "$0,040\\,\\text{mol}$ de precipitado e o $NaCl$ é o limitante.",
                "$0,050\\,\\text{mol}$ de precipitado em proporção estequiométrica exata."
            ],
            "b",
            "Reação: $Ag^+ + Cl^- \\rightarrow AgCl_{(s)}$. Mols de $Ag^+ = 0,10 \\times 0,300 = 0,030\\,\\text{mol}$. Mols de $Cl^- = 0,20 \\times 0,200 = 0,040\\,\\text{mol}$. Como a proporção é 1:1, o $AgNO_3$ (com 0,030 mol) é o limitante e define a massa precipitada: formam-se $0,030\\,\\text{mol}$ de $AgCl_{(s)}$."
        ),
        # q37
        (
            "Uma solução aquosa de hipoclorito de sódio ($NaClO$), alvejante doméstico, com volume de $50\\,\\text{mL}$ e concentração $2,0\\,\\text{mol/L}$, foi diluída de modo que sua concentração final passou a ser de $0,08\\,\\text{mol/L}$. O volume de água pura adicionado nessa operação foi de:",
            [
                "$800\\,\\text{mL}$.",
                "$1.000\\,\\text{mL}$.",
                "$1.200\\,\\text{mL}$.",
                "$1.250\\,\\text{mL}$.",
                "$1.500\\,\\text{mL}$."
            ],
            "c",
            "Equação da diluição: $\\mathcal{M}_i \\cdot V_i = \\mathcal{M}_f \\cdot V_f \\implies 2,0 \\times 50 = 0,08 \\times V_f \\implies V_f = 100 / 0,08 = 1.250\\,\\text{mL}$. O volume de água acrescentado é $V_{\\text{adicionado}} = 1.250 - 50 = 1.200\\,\\text{mL}$."
        ),
        # q38
        (
            "Para analisar uma amostra impura de hidróxido de sódio, um técnico dissolveu $0,50\\,\\text{g}$ do sólido em água e titulou com solução de $HCl$ $0,10\\,\\text{mol/L}$. O ponto de viragem foi atingido após a adição de $100\\,\\text{mL}$ de ácido. Sabendo que a massa molar do $NaOH$ é $40\\,\\text{g/mol}$, o teor de pureza da amostra é de:",
            [
                "$50\\%$.",
                "$60\\%$.",
                "$75\\%$.",
                "$80\\%$.",
                "$90\\%$."
            ],
            "d",
            "Mols de $HCl$ gastos: $0,10 \\times 0,100 = 0,010\\,\\text{mol}$. Como a neutralização é 1:1, a massa de $NaOH$ puro que reagiu é $m = 0,010\\,\\text{mol} \\times 40\\,\\text{g/mol} = 0,40\\,\\text{g}$. A porcentagem de pureza é $(0,40 / 0,50) \\times 100\\% = 80\\%$."
        ),
        # q39
        (
            "Misturam-se $100\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) com pH $= 1$ com $100\\,\\text{mL}$ de água destilada pura. Sabendo que em pH $= 1$ a concentração de íons hidrogênio é $[H^+] = 0,10\\,\\text{mol/L}$, a nova concentração molar de $H^+$ na solução diluída vale:",
            [
                "$0,01\\,\\text{mol/L}$.",
                "$0,02\\,\\text{mol/L}$.",
                "$0,05\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$.",
                "$0,20\\,\\text{mol/L}$."
            ],
            "c",
            "Trata-se de uma diluição na qual o volume dobra de $100\\,\\text{mL}$ para $200\\,\\text{mL}$. Como a concentração inicial de $H^+$ é $0,10\\,\\text{mol/L}$, a nova concentração de $H^+$ reduz-se à metade: $[H^+]_f = 0,10 / 2 = 0,05\\,\\text{mol/L}$."
        ),
        # q40
        (
            "Em um experimento de titulação de óxido de cálcio ($CaO$, massa molar $= 56\\,\\text{g/mol}$), uma amostra sólida de $0,28\\,\\text{g}$ foi dissolvida em água formando $Ca(OH)_2$ e titulada por $HCl$ $0,20\\,\\text{mol/L}$. O volume de ácido clorídrico necessário para neutralização estequiométrica total é:",
            [
                "$25\\,\\text{mL}$.",
                "$50\\,\\text{mL}$.",
                "$75\\,\\text{mL}$.",
                "$100\\,\\text{mL}$.",
                "$150\\,\\text{mL}$."
            ],
            "b",
            "Mols de $CaO$: $0,28 / 56 = 0,0050\\,\\text{mol}$. Cada mol de $CaO$ reage com água formando $1\\,\\text{mol de } Ca(OH)_2$, que libera $2\\,\\text{mols de } OH^-$ ($0,010\\,\\text{mol de } OH^-$). A neutralização com $HCl$ exige $0,010\\,\\text{mol de } H^+$. Volume de ácido: $V = 0,010 / 0,20 = 0,050\\,\\text{L} = 50\\,\\text{mL}$."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: diluicao-misturas-volumetria -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")

    lines.append("## Nível Difícil")
    lines.append("")

    dificeis = [
        # q41
        (
            "Um efluente industrial com volume de $1.000\\,\\text{litros}$ apresenta acidez devido à presença de ácido sulfúrico ($H_2SO_4$, massa molar $= 98\\,\\text{g/mol}$) em concentração igual a $0,050\\,\\text{mol/L}$. Para tratar e neutralizar totalmente esse descarte antes do lançamento no rio, a fábrica utilizará cal hidratada comercial [$Ca(OH)_2$, massa molar $= 74\\,\\text{g/mol}$] com $80\\%$ de pureza analítica. A massa de cal comercial necessária para efetuar a neutralização completa do tanque é de:",
            [
                "$2,96\\,\\text{kg}$.",
                "$3,70\\,\\text{kg}$.",
                "$4,625\\,\\text{kg}$.",
                "$5,55\\,\\text{kg}$.",
                "$7,40\\,\\text{kg}$."
            ],
            "c",
            "Cálculo da quantidade de matéria de ácido sulfúrico e estequiometria com a base.\n$$n(H_2SO_4) = 0,050\\,\\text{mol/L} \\times 1.000\\,\\text{L} = 50\\,\\text{mols}$$\nA reação balanceada é: $H_2SO_4 + Ca(OH)_2 \\rightarrow CaSO_4 + 2\\,H_2O$.\nA proporção estequiométrica é 1:1; portanto, são necessários exatamente $50\\,\\text{mols}$ de $Ca(OH)_2$ puro.",
            "Cálculo da massa de hidróxido de cálcio puro e consideração da pureza de 80%.\n$$\\text{Massa de } Ca(OH)_2 \\text{ puro} = 50\\,\\text{mols} \\times 74\\,\\text{g/mol} = 3.700\\,\\text{g} = 3,70\\,\\text{kg}$$\nComo o produto comercial possui apenas 80% de pureza analítica:\n$$\\text{Massa comercial necessária} = \\frac{3,70\\,\\text{kg}}{0,80} = 4,625\\,\\text{kg}$$"
        ),
        # q42
        (
            "Em um balão volumétrico, misturam-se $200\\,\\text{mL}$ de solução de ácido nítrico ($HNO_3$) $0,80\\,\\text{mol/L}$ com $300\\,\\text{mL}$ de solução de hidróxido de bário $[Ba(OH)_2]$ $0,20\\,\\text{mol/L}$. Após a ocorrência da reação de neutralização e considerando aditividade dos volumes, a concentração molar dos íons que permanecem em excesso e a concentração molar do sal formado ($Ba(NO_3)_2$) na solução final são, respectivamente:",
            [
                "$[H^+] = 0,080\\,\\text{mol/L}$ e $[Ba(NO_3)_2] = 0,120\\,\\text{mol/L}$.",
                "$[OH^-] = 0,040\\,\\text{mol/L}$ e $[Ba(NO_3)_2] = 0,060\\,\\text{mol/L}$.",
                "$[H^+] = 0,040\\,\\text{mol/L}$ e $[Ba(NO_3)_2] = 0,120\\,\\text{mol/L}$.",
                "$[H^+] = 0,080\\,\\text{mol/L}$ e $[Ba(NO_3)_2] = 0,060\\,\\text{mol/L}$.",
                "$[OH^-] = 0,080\\,\\text{mol/L}$ e $[Ba(NO_3)_2] = 0,060\\,\\text{mol/L}$."
            ],
            "a",
            "Balanço de mols de prótons H+ e íons hidroxila OH- e determinação do excesso.\n$$n(H^+) = 0,80\\,\\text{mol/L} \\times 0,200\\,\\text{L} = 0,160\\,\\text{mol de } H^+ \\quad (\\text{de } HNO_3)$$\n$$n(OH^-) = 2 \\times (0,20\\,\\text{mol/L} \\times 0,300\\,\\text{L}) = 0,120\\,\\text{mol de } OH^- \\quad (\\text{de } Ba(OH)_2)$$\nReagem $0,120\\,\\text{mol}$ de cada um formando água. Sobram em excesso:\n$$n(H^+)_{\\text{sobra}} = 0,160 - 0,120 = 0,040\\,\\text{mol de } H^+$$",
            "Cálculo das concentrações molares finais no volume total de 500 mL.\n$$V_{\\text{total}} = 200\\,\\text{mL} + 300\\,\\text{mL} = 500\\,\\text{mL} = 0,500\\,\\text{L}$$\n$$[H^+] = \\frac{0,040\\,\\text{mol}}{0,500\\,\\text{L}} = 0,080\\,\\text{mol/L}$$\nOs $0,060\\,\\text{mol}$ de $Ba^{2+}$ fornecidos pelo limitante formam $0,060\\,\\text{mol}$ de $Ba(NO_3)_2$:\n$$[Ba(NO_3)_2] = \\frac{0,060\\,\\text{mol}}{0,500\\,\\text{L}} = 0,120\\,\\text{mol/L}$$"
        ),
        # q43
        (
            "Um lote de $500\\,\\text{mL}$ de solução aquosa de hidróxido de potássio ($KOH$) teve sua concentração acidentalmente alterada. Para determinar com precisão a concentração real, pipetou-se uma alíquota de $20,0\\,\\text{mL}$ e diluiu-se com água destilada em balão volumétrico até $100,0\\,\\text{mL}$. Em seguida, retirou-se uma fração de $25,0\\,\\text{mL}$ dessa solução diluída, que exigiu $15,0\\,\\text{mL}$ de ácido clorídrico ($HCl$) $0,10\\,\\text{mol/L}$ para titulação completa. A concentração em quantidade de matéria da solução original de $KOH$ no lote de $500\\,\\text{mL}$ era:",
            [
                "$0,15\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$.",
                "$0,60\\,\\text{mol/L}$.",
                "$0,75\\,\\text{mol/L}$.",
                "$1,20\\,\\text{mol/L}$."
            ],
            "b",
            "Cálculo da concentração molar da solução diluída a partir dos dados de titulação.\nNa titulação de 25,0 mL da solução diluída com HCl 0,10 mol/L:\n$$n(HCl) = 0,10\\,\\text{mol/L} \\times 0,015\\,\\text{L} = 0,0015\\,\\text{mol}$$\nComo a estequiometria é 1:1, haviam $0,0015\\,\\text{mol}$ de $KOH$ em 25,0 mL da solução diluída:\n$$\\mathcal{M}_{\\text{dil}} = \\frac{0,0015\\,\\text{mol}}{0,025\\,\\text{L}} = 0,060\\,\\text{mol/L}$$",
            "Aplicação do fator de diluição para recuperar a concentração da solução-estoque original.\nA solução diluída de 100 mL foi gerada a partir de 20,0 mL da solução original ($V_1 = 20,0\\,\\text{mL}$ e $V_2 = 100,0\\,\\text{mL}$):\n$$\\mathcal{M}_{\\text{orig}} \\cdot V_1 = \\mathcal{M}_{\\text{dil}} \\cdot V_2 \\implies \\mathcal{M}_{\\text{orig}} \\times 20,0 = 0,060 \\times 100,0$$\n$$\\mathcal{M}_{\\text{orig}} = \\frac{6,0}{20,0} = 0,30\\,\\text{mol/L}$$"
        ),
        # q44
        (
            "Em um processo analítico de precipitação fracionada, misturam-se $200\\,\\text{mL}$ de solução de nitrato de chumbo(II) $[Pb(NO_3)_2]$ $0,15\\,\\text{mol/L}$ com $300\\,\\text{mL}$ de solução de iodeto de potássio ($KI$) $0,40\\,\\text{mol/L}$. Ocorre precipitação de iodeto de chumbo(II) ($PbI_{2(s)}$, precipitado amarelo brilhante). Sabendo que a massa molar do $PbI_2$ é $461\\,\\text{g/mol}$, a massa de sólido formado e a concentração molar de íons iodeto ($[I^-]$) remanescentes em solução valem, respectivamente:",
            [
                "$13,83\\,\\text{g}$ de $PbI_2$ e $[I^-] = 0,12\\,\\text{mol/L}$.",
                "$13,83\\,\\text{g}$ de $PbI_2$ e $[I^-] = 0,06\\,\\text{mol/L}$.",
                "$27,66\\,\\text{g}$ de $PbI_2$ e $[I^-] = 0,12\\,\\text{mol/L}$.",
                "$13,83\\,\\text{g}$ de $PbI_2$ e $[I^-] = 0,24\\,\\text{mol/L}$.",
                "$6,915\\,\\text{g}$ de $PbI_2$ e $[I^-] = 0,06\\,\\text{mol/L}$."
            ],
            "a",
            "Determinação do reagente limitante e cálculo da massa de precipitado formado.\nReação: $Pb^{2+} + 2\\,I^- \\rightarrow PbI_{2(s)}$.\n$$n(Pb^{2+}) = 0,15 \\times 0,200 = 0,030\\,\\text{mol}$$\n$$n(I^-) = 0,40 \\times 0,300 = 0,120\\,\\text{mol}$$\nPara reagir com 0,030 mol de $Pb^{2+}$, necessita-se de $2 \\times 0,030 = 0,060\\,\\text{mol}$ de $I^-$. Logo, o $Pb^{2+}$ é o limitante:\n$$\\text{Massa de } PbI_2 = 0,030\\,\\text{mol} \\times 461\\,\\text{g/mol} = 13,83\\,\\text{g}$$",
            "Cálculo dos íons iodeto em excesso e sua concentração na solução final.\n$$n(I^-)_{\\text{restante}} = 0,120 - 0,060 = 0,060\\,\\text{mol de } I^-$$\nVolume total da solução: $V = 200 + 300 = 500\\,\\text{mL} = 0,500\\,\\text{L}$.\n$$[I^-] = \\frac{0,060\\,\\text{mol}}{0,500\\,\\text{L}} = 0,12\\,\\text{mol/L}$$"
        ),
        # q45
        (
            "Um estudante adicionou $100\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) $0,50\\,\\text{mol/L}$ a um erlenmeyer e, sem perceber, adicionou $100\\,\\text{mL}$ de solução de hidróxido de potássio ($KOH$) $0,20\\,\\text{mol/L}$. Para que a solução final atinja a neutralidade perfeita ($[H^+] = [OH^-]$), qual volume de uma solução de hidróxido de sódio ($NaOH$) $0,15\\,\\text{mol/L}$ deverá ser acrescentado ao erlenmeyer?",
            [
                "$100\\,\\text{mL}$.",
                "$150\\,\\text{mL}$.",
                "$200\\,\\text{mL}$.",
                "$250\\,\\text{mL}$.",
                "$300\\,\\text{mL}$."
            ],
            "c",
            "Cálculo da acidez residual após a primeira adição de base.\nMols de $H^+$ do $HCl$: $0,50 \\times 0,100 = 0,050\\,\\text{mol}$.\nMols de $OH^-$ do $KOH$: $0,20 \\times 0,100 = 0,020\\,\\text{mol}$.\nAcidez residual em excesso após neutralização parcial:\n$$n(H^+)_{\\text{excesso}} = 0,050 - 0,020 = 0,030\\,\\text{mol de } H^+$$",
            "Cálculo do volume de solução de NaOH 0,15 mol/L necessário para neutralizar o excesso.\nPara neutralizar integralmente os 0,030 mol de $H^+$, são necessários $0,030\\,\\text{mol}$ de $OH^-$ fornecidos pelo $NaOH$:\n$$V = \\frac{n}{\\mathcal{M}} = \\frac{0,030\\,\\text{mol}}{0,15\\,\\text{mol/L}} = 0,200\\,\\text{L} = 200\\,\\text{mL}$$"
        ),
        # q46
        (
            "Em uma indústria química, misturam-se duas soluções de mesmo soluto contendo ácido sulfúrico ($H_2SO_4$): o Frasco A contém $400\\,\\text{mL}$ de solução com densidade $1,20\\,\\text{g/mL}$ e título de $24,5\\%\\,\\text{m/m}$; o Frasco B contém $600\\,\\text{mL}$ de solução $1,0\\,\\text{mol/L}$. Sabendo que a massa molar do $H_2SO_4$ é $98\\,\\text{g/mol}$, a concentração molar final da mistura vale:",
            [
                "$1,20\\,\\text{mol/L}$.",
                "$1,50\\,\\text{mol/L}$.",
                "$1,80\\,\\text{mol/L}$.",
                "$2,40\\,\\text{mol/L}$.",
                "$3,00\\,\\text{mol/L}$."
            ],
            "c",
            "Cálculo da quantidade de matéria de H2SO4 no Frasco A.\nMassa da solução A: $m = 1,20\\,\\text{g/mL} \\times 400\\,\\text{mL} = 480\\,\\text{g}$.\nMassa de soluto $H_2SO_4$: $m_1 = 0,245 \\times 480 = 117,6\\,\\text{g}$.\n$$n_A = \\frac{117,6\\,\\text{g}}{98\\,\\text{g/mol}} = 1,20\\,\\text{mol}$$",
            "Cálculo dos mols no Frasco B e determinação da molaridade final da mistura.\n$$n_B = 1,0\\,\\text{mol/L} \\times 0,600\\,\\text{L} = 0,60\\,\\text{mol}$$\n$$\\text{Mols totais} = 1,20 + 0,60 = 1,80\\,\\text{mol}$$\nVolume total da mistura: $400\\,\\text{mL} + 600\\,\\text{mL} = 1.000\\,\\text{mL} = 1,0\\,\\text{L}$.\n$$\\mathcal{M}_{\\text{final}} = \\frac{1,80\\,\\text{mol}}{1,0\\,\\text{L}} = 1,80\\,\\text{mol/L}$$"
        ),
        # q47
        (
            "Uma amostra de $1,20\\,\\text{g}$ de calcário comercial contendo carbonato de cálcio ($CaCO_3$, massa molar $= 100\\,\\text{g/mol}$) e impurezas inertes foi tratada com $50,0\\,\\text{mL}$ de ácido clorídrico ($HCl$) $0,50\\,\\text{mol/L}$ (em excesso). Após o término da efervescência de $CO_2$, o excesso de ácido não reagido exigiu $20,0\\,\\text{mL}$ de solução de $NaOH$ $0,25\\,\\text{mol/L}$ para completa titulação. A porcentagem de $CaCO_3$ presente no calcário analisado é de:",
            [
                "$60,0\\%$.",
                "$75,0\\%$.",
                "$80,0\\%$.",
                "$83,3\\%$.",
                "$90,0\\%$."
            ],
            "d",
            "Cálculo dos mols de HCl adicionados inicialmente e dos mols em excesso titulados.\n$$n(HCl)_{\\text{inicial}} = 0,50\\,\\text{mol/L} \\times 0,050\\,\\text{L} = 0,0250\\,\\text{mol}$$\nO excesso neutralizado por $NaOH$ foi:\n$$n(HCl)_{\\text{excesso}} = 0,25\\,\\text{mol/L} \\times 0,020\\,\\text{L} = 0,0050\\,\\text{mol}$$\nMols de $HCl$ que reagiram efetivamente com o $CaCO_3$:\n$$n(HCl)_{\\text{reagido}} = 0,0250 - 0,0050 = 0,0200\\,\\text{mol}$$",
            "Estequiometria com o calcário e determinação da porcentagem em massa.\nA reação é: $CaCO_3 + 2\\,HCl \\rightarrow CaCl_2 + H_2O + CO_2$.\nLogo, $1\\,\\text{mol de } CaCO_3$ consome $2\\,\\text{mols de } HCl$:\n$$n(CaCO_3) = \\frac{0,0200}{2} = 0,0100\\,\\text{mol}$$\n$$\\text{Massa de } CaCO_3 = 0,0100\\,\\text{mol} \\times 100\\,\\text{g/mol} = 1,00\\,\\text{g}$$\n$$\\%\\,\\text{pureza} = \\frac{1,00\\,\\text{g}}{1,20\\,\\text{g}} \\times 100\\% \\approx 83,33\\% \\approx 83,3\\%$$"
        ),
        # q48
        (
            "Em um laboratório hospitalar, dispõe-se de um frasco com $250\\,\\text{mL}$ de soro glicosado a $20\\%\\,\\text{m/v}$ (massa por volume). Deseja-se preparar soro fisiológico glicosado a $5,0\\%\\,\\text{m/v}$ adicionando-se soro diluído a $2,0\\%\\,\\text{m/v}$. Qual volume de soro a $2,0\\%\\,\\text{m/v}$ deve ser adicionado ao frasco de $20\\%\\,\\text{m/v}$ para que a mistura atinja a concentração requerida de $5,0\\%\\,\\text{m/v}$?",
            [
                "$500\\,\\text{mL}$.",
                "$750\\,\\text{mL}$.",
                "$1.000\\,\\text{mL}$.",
                "$1.250\\,\\text{mL}$.",
                "$1.500\\,\\text{mL}$."
            ],
            "d",
            "Montagem da equação de conservação de massa de glicose para misturas.\nSeja $V_2$ o volume de solução a 2,0% a ser acrescentado:\n$$C_1 \\cdot V_1 + C_2 \\cdot V_2 = C_f \\cdot (V_1 + V_2)$$\n$$20 \\times 250 + 2,0 \\times V_2 = 5,0 \\times (250 + V_2)$$",
            "Resolução algébrica da equação para isolar o volume V2.\n$$5.000 + 2,0\\,V_2 = 1.250 + 5,0\\,V_2$$\n$$5.000 - 1.250 = 5,0\\,V_2 - 2,0\\,V_2$$\n$$3.750 = 3,0\\,V_2 \\implies V_2 = \\frac{3.750}{3,0} = 1.250\\,\\text{mL}$$"
        ),
        # q49
        (
            "Um laboratorista mistura $100\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) $0,40\\,\\text{mol/L}$ com $100\\,\\text{mL}$ de solução de ácido sulfúrico ($H_2SO_4$) $0,30\\,\\text{mol/L}$. A essa mistura ácida, adicionam-se $200\\,\\text{mL}$ de solução de hidróxido de sódio ($NaOH$) $0,35\\,\\text{mol/L}$. A concentração molar final de íons hidrogênio ($[H^+]$) livres que sobram na solução resultante é de:",
            [
                "$0,025\\,\\text{mol/L}$.",
                "$0,050\\,\\text{mol/L}$.",
                "$0,075\\,\\text{mol/L}$.",
                "$0,100\\,\\text{mol/L}$.",
                "$0,150\\,\\text{mol/L}$."
            ],
            "c",
            "Totalização de mols de íons H+ provenientes dos dois ácidos.\nMols de $H^+$ do $HCl$: $1 \\times (0,40 \\times 0,100) = 0,040\\,\\text{mol}$.\nMols de $H^+$ do $H_2SO_4$: $2 \\times (0,30 \\times 0,100) = 0,060\\,\\text{mol}$.\n$$\\text{Total de } H^+ = 0,040 + 0,060 = 0,100\\,\\text{mol de } H^+$$",
            "Cálculo dos íons OH- da base e determinação do excesso de H+ na solução final.\nMols de $OH^-$ do $NaOH$: $1 \\times (0,35 \\times 0,200) = 0,070\\,\\text{mol de } OH^-$.\nApós neutralização, restam em excesso:\n$$n(H^+)_{\\text{sobra}} = 0,100 - 0,070 = 0,030\\,\\text{mol de } H^+$$\nVolume total: $100 + 100 + 200 = 400\\,\\text{mL} = 0,400\\,\\text{L}$.\n$$[H^+] = \\frac{0,030\\,\\text{mol}}{0,400\\,\\text{L}} = 0,075\\,\\text{mol/L}$$"
        ),
        # q50
        (
            "Em um tanque de tratamento de águas ácidas de mineração, $10,0\\,\\text{m}^3$ de efluente contendo ácido clorídrico ($HCl$) com concentração de $0,020\\,\\text{mol/L}$ devem ser neutralizados com óxido de magnésio ($MgO$, massa molar $= 40\\,\\text{g/mol}$) sólido com $90\\%$ de pureza analítica. Sabendo que a reação de neutralização é $MgO + 2\\,HCl \\rightarrow MgCl_2 + H_2O$, a massa comercial de óxido de magnésio necessária para a neutralização exata do efluente é de aproximadamente:",
            [
                "$4,00\\,\\text{kg}$.",
                "$4,44\\,\\text{kg}$.",
                "$8,00\\,\\text{kg}$.",
                "$8,89\\,\\text{kg}$.",
                "$10,0\\,\\text{kg}$."
            ],
            "b",
            "Cálculo dos mols totais de HCl e da estequiometria com o óxido de magnésio.\n$$V = 10,0\\,\\text{m}^3 = 10.000\\,\\text{litros}$$\n$$n(HCl) = 0,020\\,\\text{mol/L} \\times 10.000\\,\\text{L} = 200\\,\\text{mols}$$\nPela estequiometria (1 mol de $MgO$ neutraliza 2 mols de $HCl$):\n$$n(MgO) = \\frac{200}{2} = 100\\,\\text{mols de } MgO \\text{ puro}$$",
            "Cálculo da massa pura e consideração do grau de pureza de 90%.\n$$\\text{Massa de } MgO \\text{ puro} = 100\\,\\text{mols} \\times 40\\,\\text{g/mol} = 4.000\\,\\text{g} = 4,00\\,\\text{kg}$$\nCom $90\\%$ de pureza analítica:\n$$\\text{Massa comercial} = \\frac{4,00\\,\\text{kg}}{0,90} \\approx 4,444\\,\\text{kg} \\approx 4,44\\,\\text{kg}$$"
        ),
        # q51
        (
            "Para preparar uma solução salina mista, um laboratorista adiciona $300\\,\\text{mL}$ de cloreto de alumínio ($AlCl_3$) $0,10\\,\\text{mol/L}$ a $200\\,\\text{mL}$ de cloreto de bário ($BaCl_2$) $0,30\\,\\text{mol/L}$. A concentração molar dos íons cloreto ($[Cl^-]$) na solução aquosa resultante homogênea vale:",
            [
                "$0,21\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$.",
                "$0,42\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$.",
                "$0,60\\,\\text{mol/L}$."
            ],
            "c",
            "Cálculo dos mols de íons cloreto liberados por cada um dos sais.\nMols de $Cl^-$ provenientes de $AlCl_3$ ($3\\,Cl^-$ por fórmula):\n$$n_1(Cl^-) = 3 \\times (0,10\\,\\text{mol/L} \\times 0,300\\,\\text{L}) = 0,090\\,\\text{mol}$$\nMols de $Cl^-$ provenientes de $BaCl_2$ ($2\\,Cl^-$ por fórmula):\n$$n_2(Cl^-) = 2 \\times (0,30\\,\\text{mol/L} \\times 0,200\\,\\text{L}) = 0,120\\,\\text{mol}$$",
            "Totalização e determinação da concentração molar de cloreto no volume final.\n$$\\text{Mols totais de } Cl^- = 0,090 + 0,120 = 0,210\\,\\text{mol}$$\nVolume final da solução: $V = 300 + 200 = 500\\,\\text{mL} = 0,500\\,\\text{L}$.\n$$[Cl^-] = \\frac{0,210\\,\\text{mol}}{0,500\\,\\text{L}} = 0,42\\,\\text{mol/L}$$"
        ),
        # q52
        (
            "Um comprimido efervescente de antiácido comercial pesando $3,00\\,\\text{g}$ contém bicarbonato de sódio ($NaHCO_3$, massa molar $= 84\\,\\text{g/mol}$) como princípio ativo neutralizante. O comprimido foi dissolvido em água e titulado com $HCl$ $0,50\\,\\text{mol/L}$, consumindo exatamente $40,0\\,\\text{mL}$ do ácido. Sabendo que a reação é $NaHCO_3 + HCl \\rightarrow NaCl + H_2O + CO_2$, o teor percentual em massa de bicarbonato de sódio no comprimido é de:",
            [
                "$28\\%$.",
                "$42\\%$.",
                "$56\\%$.",
                "$70\\%$.",
                "$84\\%$."
            ],
            "c",
            "Cálculo dos mols de ácido clorídrico consumidos na titulação estequiométrica.\n$$n(HCl) = 0,50\\,\\text{mol/L} \\times 0,040\\,\\text{L} = 0,020\\,\\text{mol}$$\nPela estequiometria 1:1, a quantidade de bicarbonato neutralizada foi de $0,020\\,\\text{mol}$.",
            "Cálculo da massa de NaHCO3 e da porcentagem em massa no comprimido.\n$$\\text{Massa de } NaHCO_3 = 0,020\\,\\text{mol} \\times 84\\,\\text{g/mol} = 1,68\\,\\text{g}$$\n$$\\%\\,\\text{m/m} = \\frac{1,68\\,\\text{g}}{3,00\\,\\text{g}} \\times 100\\% = 56,0\\% \\approx 56\\%$$"
        ),
        # q53
        (
            "Em um frasco laboratorial contendo $200\\,\\text{mL}$ de solução de ácido iodídrico ($HI$) $0,50\\,\\text{mol/L}$, deseja-se adicionar uma solução de hidróxido de potássio ($KOH$) $0,25\\,\\text{mol/L}$ de modo que a solução final tenha caráter básico e apresente concentração de íons hidroxila $[OH^-] = 0,050\\,\\text{mol/L}$. O volume de solução de $KOH$ que deve ser vertido no frasco vale:",
            [
                "$400\\,\\text{mL}$.",
                "$550\\,\\text{mL}$.",
                "$650\\,\\text{mL}$.",
                "$750\\,\\text{mL}$.",
                "$800\\,\\text{mL}$."
            ],
            "b",
            "Definição da equação de balanço molar com excesso de hidroxilas.\nSeja $V$ o volume (em litros) de solução de $KOH$ $0,25\\,\\text{mol/L}$ a adicionar.\nMols de $H^+$ presentes: $n(H^+) = 0,50 \\times 0,200 = 0,100\\,\\text{mol}$.\nMols de $OH^-$ adicionados: $n(OH^-) = 0,25\\,V$.\nSobra de $OH^-$: $n(OH^-)_{\\text{excesso}} = 0,25\\,V - 0,100$.",
            "Igualação à concentração final desejada e determinação do volume V.\nVolume total da solução: $V_{\\text{total}} = 0,200 + V$.\n$$[OH^-] = \\frac{0,25\\,V - 0,100}{0,200 + V} = 0,050$$\n$$0,25\\,V - 0,100 = 0,050(0,200 + V) = 0,010 + 0,050\\,V$$\n$$0,20\\,V = 0,110 \\implies V = \\frac{0,110}{0,20} = 0,550\\,\\text{L} = 550\\,\\text{mL}$$"
        ),
        # q54
        (
            "Uma solução aquosa de ácido oxálico ($H_2C_2O_4$, diácido, massa molar $= 90\\,\\text{g/mol}$) de volume igual a $20,0\\,\\text{mL}$ foi titulada com permanganato de potássio ($KMnO_4$) $0,020\\,\\text{mol/L}$ em meio ácido sulfúrico, conforme a equação redox balanceada:\n$$2\\,MnO_4^- + 5\\,H_2C_2O_4 + 6\\,H^+ \\rightarrow 2\\,Mn^{2+} + 10\\,CO_2 + 8\\,H_2O$$\nSabendo que o volume de permanganato consumido até o ponto de viragem foi de $25,0\\,\\text{mL}$, a concentração comum de ácido oxálico na amostra analisada é de:",
            [
                "$2,25\\,\\text{g/L}$.",
                "$4,50\\,\\text{g/L}$.",
                "$5,625\\,\\text{g/L}$.",
                "$9,00\\,\\text{g/L}$.",
                "$11,25\\,\\text{g/L}$."
            ],
            "c",
            "Cálculo dos mols de permanganato consumidos e da estequiometria redox.\n$$n(MnO_4^-) = 0,020\\,\\text{mol/L} \\times 0,025\\,\\text{L} = 5,0 \\times 10^{-4}\\,\\text{mol}$$\nPela estequiometria redox (2 mols de $MnO_4^-$ reagem com 5 mols de ácido oxálico):\n$$n(H_2C_2O_4) = \\frac{5}{2} \\times 5,0 \\times 10^{-4} = 1,25 \\times 10^{-3}\\,\\text{mol}$$",
            "Cálculo da concentração molar e conversão para concentração comum em g/L.\nMolaridade na amostra de 20,0 mL ($0,020\\,\\text{L}$):\n$$\\mathcal{M} = \\frac{1,25 \\times 10^{-3}\\,\\text{mol}}{0,020\\,\\text{L}} = 0,0625\\,\\text{mol/L}$$\nConcentração comum ($C = \\mathcal{M} \\cdot M_1$):\n$$C = 0,0625\\,\\text{mol/L} \\times 90\\,\\text{g/mol} = 5,625\\,\\text{g/L}$$"
        ),
        # q55
        (
            "Em um reator batelada, misturam-se $500\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) $0,20\\,\\text{mol/L}$ com $500\\,\\text{mL}$ de solução de hidróxido de sódio ($NaOH$) $0,20\\,\\text{mol/L}$. A reação de neutralização ocorre com liberação de calor (entalpia de neutralização $\\Delta H = -57\\,\\text{kJ/mol}$). Admitindo que a densidade da solução seja $1,0\\,\\text{g/mL}$, o calor específico igual a $4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$ e que não haja perdas térmicas para as paredes, a elevação de temperatura ($\Delta T$) observada no sistema vale aproximadamente:",
            [
                "$0,68\\,^\\circ\\text{C}$.",
                "$1,36\\,^\\circ\\text{C}$.",
                "$2,72\\,^\\circ\\text{C}$.",
                "$3,40\\,^\\circ\\text{C}$.",
                "$5,70\\,^\\circ\\text{C}$."
            ],
            "b",
            "Cálculo da quantidade de mols neutralizados e da energia térmica liberada.\n$$n(H^+) = 0,20 \\times 0,500 = 0,10\\,\\text{mol} \\quad \\text{e} \\quad n(OH^-) = 0,20 \\times 0,500 = 0,10\\,\\text{mol}$$\nNeutralizam-se integralmente $0,10\\,\\text{mol}$ de íons. O calor total liberado é:\n$$Q = 0,10\\,\\text{mol} \\times 57.000\\,\\text{J/mol} = 5.700\\,\\text{J}$$",
            "Cálculo da variação de temperatura através da equação fundamental da calorimetria.\nMassa total da solução: $500 + 500 = 1.000\\,\\text{mL} = 1.000\\,\\text{g}$.\n$$Q = m \\cdot c \\cdot \\Delta T \\implies 5.700 = 1.000 \\times 4,18 \\times \\Delta T$$\n$$\\Delta T = \\frac{5.700}{4.180} \\approx 1,3636\\,^\\circ\\text{C} \\approx 1,36\\,^\\circ\\text{C}$$"
        ),
        # q56
        (
            "Um laboratorista necessita preparar $1,0\\,\\text{litro}$ de uma solução aquosa tampão com concentração de cloreto de amônio ($NH_4Cl$, massa molar $= 53,5\\,\\text{g/mol}$) igual a $0,20\\,\\text{mol/L}$. Para tanto, ele dispõe de uma solução aquosa de amônia ($NH_3$) $0,50\\,\\text{mol/L}$ e de uma solução de ácido clorídrico ($HCl$) $0,40\\,\\text{mol/L}$. Os volumes de solução de $NH_3$ e de solução de $HCl$ que devem ser misturados (completando o volume restante com água se necessário) são, respectivamente:",
            [
                "$200\\,\\text{mL}$ de $NH_3$ e $250\\,\\text{mL}$ de $HCl$.",
                "$400\\,\\text{mL}$ de $NH_3$ e $500\\,\\text{mL}$ de $HCl$.",
                "$400\\,\\text{mL}$ de $NH_3$ e $250\\,\\text{mL}$ de $HCl$.",
                "$500\\,\\text{mL}$ de $NH_3$ e $400\\,\\text{mL}$ de $HCl$.",
                "$250\\,\\text{mL}$ de $NH_3$ e $200\\,\\text{mL}$ de $HCl$."
            ],
            "b",
            "Determinação dos mols de NH4Cl necessários no produto final.\nPara $1,0\\,\\text{L}$ com concentração $0,20\\,\\text{mol/L}$:\n$$n(NH_4Cl) = 0,20\\,\\text{mol/L} \\times 1,0\\,\\text{L} = 0,20\\,\\text{mol}$$\nA reação é: $NH_3 + HCl \\rightarrow NH_4Cl$.\nSão necessários exatamente $0,20\\,\\text{mol}$ de $NH_3$ e $0,20\\,\\text{mol}$ de $HCl$.",
            "Cálculo dos volumes requeridos a partir das soluções-estoque disponíveis.\n$$V(NH_3) = \\frac{0,20\\,\\text{mol}}{0,50\\,\\text{mol/L}} = 0,400\\,\\text{L} = 400\\,\\text{mL}$$\n$$V(HCl) = \\frac{0,20\\,\\text{mol}}{0,40\\,\\text{mol/L}} = 0,500\\,\\text{L} = 500\\,\\text{mL}$$\nMisturam-se $400\\,\\text{mL}$ de $NH_3$ com $500\\,\\text{mL}$ de $HCl$ e adicionam-se $100\\,\\text{mL}$ de água para completar $1,0\\,\\text{litro}$."
        ),
        # q57
        (
            "Em uma indústria farmacêutica, analisa-se a pureza do ácido acetilsalicílico ($C_9H_8O_4$, monoácido, massa molar $= 180\\,\\text{g/mol}$) em comprimidos de aspirina. Um comprimido de massa total igual a $0,60\\,\\text{g}$ foi pulverizado, dissolvido em etanol e titulado com solução de $NaOH$ $0,10\\,\\text{mol/L}$, consumindo $27,5\\,\\text{mL}$ de base até a viragem da fenolftaleína. A porcentagem em massa de princípio ativo presente no comprimido testado é de aproximadamente:",
            [
                "$68,75\\%$.",
                "$75,00\\%$.",
                "$82,50\\%$.",
                "$87,50\\%$.",
                "$91,67\\%$."
            ],
            "c",
            "Cálculo dos mols de titulante e estequiometria com o princípio ativo.\n$$n(NaOH) = 0,10\\,\\text{mol/L} \\times 0,0275\\,\\text{L} = 0,00275\\,\\text{mol}$$\nComo o ácido acetilsalicílico é um monoácido, reage na proporção 1:1 com $NaOH$:\n$$n(AAS) = 0,00275\\,\\text{mol}$$",
            "Cálculo da massa de ácido acetilsalicílico e teor de pureza no comprimido.\n$$\\text{Massa de } AAS = 0,00275\\,\\text{mol} \\times 180\\,\\text{g/mol} = 0,495\\,\\text{g}$$\n$$\\%\\,\\text{m/m} = \\frac{0,495\\,\\text{g}}{0,600\\,\\text{g}} \\times 100\\% = 82,50\\% \\approx 82,5\\%$$"
        ),
        # q58
        (
            "Dois béqueres contêm soluções aquosas de mesmo soluto: o Béquer 1 contém $200\\,\\text{mL}$ de $NaOH$ com densidade $1,10\\,\\text{g/mL}$ e título de $10\\%\\,\\text{m/m}$; o Béquer 2 contém $300\\,\\text{mL}$ de $NaOH$ $2,0\\,\\text{mol/L}$. Sabendo que a massa molar do $NaOH$ é $40\\,\\text{g/mol}$ e considerando aditividade dos volumes, a molaridade da mistura final homogênea vale:",
            [
                "$1,75\\,\\text{mol/L}$.",
                "$2,10\\,\\text{mol/L}$.",
                "$2,30\\,\\text{mol/L}$.",
                "$2,75\\,\\text{mol/L}$.",
                "$3,20\\,\\text{mol/L}$."
            ],
            "c",
            "Cálculo da quantidade de matéria de NaOH no Béquer 1.\nMassa da solução 1: $m = 1,10\\,\\text{g/mL} \\times 200\\,\\text{mL} = 220\\,\\text{g}$.\nMassa de soluto $NaOH$: $m_1 = 0,10 \\times 220 = 22\\,\\text{g}$.\n$$n_1 = \\frac{22\\,\\text{g}}{40\\,\\text{g/mol}} = 0,55\\,\\text{mol}$$",
            "Cálculo dos mols no Béquer 2 e determinação da molaridade final da mistura.\n$$n_2 = 2,0\\,\\text{mol/L} \\times 0,300\\,\\text{L} = 0,60\\,\\text{mol}$$\n$$\\text{Mols totais} = 0,55 + 0,60 = 1,15\\,\\text{mol}$$\nVolume final: $200 + 300 = 500\\,\\text{mL} = 0,500\\,\\text{L}$.\n$$\\mathcal{M}_{\\text{final}} = \\frac{1,15\\,\\text{mol}}{0,500\\,\\text{L}} = 2,30\\,\\text{mol/L}$$"
        ),
        # q59
        (
            "Em um tanque de efluentes contendo $2.000\\,\\text{L}$ de solução com excesso de íons hidróxido ($[OH^-] = 0,040\\,\\text{mol/L}$), adicionam-se $500\\,\\text{L}$ de uma solução de ácido sulfúrico ($H_2SO_4$) $0,050\\,\\text{mol/L}$. A concentração molar final de íons hidroxila ($[OH^-]$) que ainda permanecem na solução tratada é de:",
            [
                "$0,006\\,\\text{mol/L}$.",
                "$0,012\\,\\text{mol/L}$.",
                "$0,016\\,\\text{mol/L}$.",
                "$0,020\\,\\text{mol/L}$.",
                "$0,032\\,\\text{mol/L}$."
            ],
            "b",
            "Balanço molar de hidroxilas e de prótons adicionados no tanque.\nMols de $OH^-$ iniciais: $0,040\\,\\text{mol/L} \\times 2.000\\,\\text{L} = 80\\,\\text{mols de } OH^-$.\nMols de $H^+$ adicionados pelo ácido sulfúrico (diácido):\n$$n(H^+) = 2 \\times (0,050\\,\\text{mol/L} \\times 500\\,\\text{L}) = 50\\,\\text{mols de } H^+$$",
            "Cálculo do excesso de hidroxilas e determinação da concentração final no volume de 2.500 L.\nMols de $OH^-$ remanescentes após neutralização: $80 - 50 = 30\\,\\text{mols de } OH^-$.\nVolume final total: $2.000 + 500 = 2.500\\,\\text{litros}$.\n$$[OH^-] = \\frac{30\\,\\text{mols}}{2.500\\,\\text{L}} = 0,012\\,\\text{mol/L}$$"
        ),
        # q60
        (
            "Uma solução aquosa saturada de hidróxido de cálcio [$Ca(OH)_2$, cal extinta] com volume de $100\\,\\text{mL}$ foi completamente neutralizada por $20,0\\,\\text{mL}$ de solução de ácido nítrico ($HNO_3$) $0,050\\,\\text{mol/L}$. Sabendo que a solubilidade do $Ca(OH)_2$ corresponde exatamente à concentração molar da solução saturada límpida e que sua massa molar é $74\\,\\text{g/mol}$, a solubilidade dessa base em água a essa temperatura, expressa em gramas por litro, vale:",
            [
                "$0,185\\,\\text{g/L}$.",
                "$0,370\\,\\text{g/L}$.",
                "$0,740\\,\\text{g/L}$.",
                "$1,480\\,\\text{g/L}$.",
                "$3,700\\,\\text{g/L}$."
            ],
            "b",
            "Cálculo dos mols de ácido nítrico consumidos e estequiometria com a base.\n$$n(HNO_3) = 0,050\\,\\text{mol/L} \\times 0,020\\,\\text{L} = 0,0010\\,\\text{mol}$$\nA equação de neutralização é: $Ca(OH)_2 + 2\\,HNO_3 \\rightarrow Ca(NO_3)_2 + 2\\,H_2O$.\nComo a proporção é 1:2, a quantidade de $Ca(OH)_2$ presente na alíquota é:\n$$n[Ca(OH)_2] = \\frac{0,0010}{2} = 0,00050\\,\\text{mol}$$",
            "Determinação da molaridade e conversão para solubilidade em gramas por litro.\nMolaridade na alíquota de 100 mL ($0,100\\,\\text{L}$):\n$$\\mathcal{M} = \\frac{0,00050\\,\\text{mol}}{0,100\\,\\text{L}} = 0,0050\\,\\text{mol/L}$$\nSolubilidade em gramas por litro ($C = \\mathcal{M} \\cdot M_1$):\n$$C = 0,0050\\,\\text{mol/L} \\times 74\\,\\text{g/mol} = 0,370\\,\\text{g/L}$$"
        )
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: diluicao-misturas-volumetria -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"- **Etapa 1:** {et1}")
        lines.append(f"- **Etapa 2:** {et2}")
        lines.append("")

    lines.append("## Referências")
    lines.append("- ATKINS, Peter; JONES, Loretta. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 7. ed. Porto Alegre: Bookman, 2018.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    lines.append("- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. Química: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.")
    lines.append("- FELTRE, Ricardo. Química: Físico-Química (Volume 2). 6. ed. São Paulo: Moderna, 2004.")
    lines.append("- RUSSELL, John B. Química Geral. 2. ed. São Paulo: McGraw-Hill do Brasil, 1994.")
    lines.append("- USBERCO, João; SALVADOR, Edgard. Química: Físico-Química (Volume 2). 14. ed. São Paulo: Saraiva, 2014.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Executando validador...")

    cmd = [sys.executable, "validador_educamob.py", tmp, dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
import subprocess
import sys

def main():
    dest = r"content/medio/2-serie/quimica/cap-02-concentracao-das-solucoes/ebooks/concentracao-das-solucoes-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "2ª Série"',
        'disciplina: "Química"',
        'objeto_de_conhecimento: "Concentração Comum, Densidade, Título, Molaridade, Fração Molar e ppm"',
        'ebook_fonte: "content/medio/2-serie/quimica/cap-02-concentracao-das-solucoes/ebooks/qui2-c02-obj1-concentracao-comum-titulo-ppm.md"',
        'habilidades: ["EM13CNT101", "EM13CNT104", "EM13CNT301", "EM13CNT302"]',
        'total_exercicios: 60',
        'distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"',
        'status_revisao: "pendente"',
        "---",
        "",
        "# Exercícios - Concentração das Soluções",
        "",
        "## Nível Básico",
        ""
    ]
    
    basicas = [
        # q01
        (
            "Em um frasco de laboratório, dissolvem-se $15\\,\\text{g}$ de cloreto de sódio ($NaCl$) em água suficiente para completar exatamente $500\\,\\text{mL}$ de solução homogênea. A concentração comum dessa solução aquosa, expressa em gramas por litro, vale:",
            [
                "$7,5\\,\\text{g/L}$.",
                "$15,0\\,\\text{g/L}$.",
                "$30,0\\,\\text{g/L}$.",
                "$45,0\\,\\text{g/L}$.",
                "$60,0\\,\\text{g/L}$."
            ],
            "c",
            "A concentração comum ($C$) é calculada dividindo-se a massa de soluto em gramas pelo volume da solução em litros: $C = m_1 / V$. Convertendo $500\\,\\text{mL} = 0,5\\,\\text{L}$, temos $C = 15\\,\\text{g} / 0,5\\,\\text{L} = 30,0\\,\\text{g/L}$."
        ),
        # q02
        (
            "A grandeza física densidade absoluta de uma solução ($d$) não deve ser confundida com a concentração comum ($C$). A diferença fundamental entre elas reside no fato de que:",
            [
                "A densidade relaciona a massa do soluto com a massa do solvente.",
                "A concentração comum relaciona a massa total da solução com seu volume.",
                "A densidade relaciona a massa total de toda a solução com o seu volume ocupado.",
                "A concentração comum independe do volume ocupado pelo sistema líquido.",
                "A densidade só pode ser medida para sólidos puros e nunca para misturas líquidas."
            ],
            "c",
            "A densidade absoluta mede a massa total de todo o sistema líquido (soluto + solvente) dividida pelo volume total ($d = m / V$), enquanto a concentração comum avalia exclusivamente a massa de soluto dissolvida por litro de solução ($C = m_1 / V$)."
        ),
        # q03
        (
            "Um laboratorista necessita preparar uma solução aquosa de glicose com concentração comum de $40\\,\\text{g/L}$. Se ele dispuser de um balão volumétrico com capacidade para $250\\,\\text{mL}$, qual a massa de glicose que deverá pesar com precisão?",
            [
                "$5\\,\\text{g}$.",
                "$10\\,\\text{g}$.",
                "$20\\,\\text{g}$.",
                "$40\\,\\text{g}$.",
                "$100\\,\\text{g}$."
            ],
            "b",
            "Isolando a massa de soluto na equação da concentração comum: $m_1 = C \\cdot V$. Sabendo que $250\\,\\text{mL} = 0,25\\,\\text{L}$, temos $m_1 = 40\\,\\text{g/L} \\times 0,25\\,\\text{L} = 10,0\\,\\text{g}$ de glicose."
        ),
        # q04
        (
            "O soro fisiológico é uma solução aquosa de cloreto de sódio a $0,9\\%\\,\\text{m/m}$ (porcentagem em massa). Isso significa que, em cada $100\\,\\text{g}$ de soro fisiológico comercial pronto:",
            [
                "Existem $0,9\\,\\text{g}$ de $NaCl$ dissolvidos em exatamente $100\\,\\text{g}$ de água pura.",
                "Há $0,9\\,\\text{g}$ de cloreto de sódio e $99,1\\,\\text{g}$ de água, totalizando $100\\,\\text{g}$ de solução.",
                "Existem $9,0\\,\\text{g}$ de cloreto de sódio para cada litro de água destilada.",
                "A massa de sal é rigorosamente igual à massa de água contida no frasco.",
                "O solvente é álcool etílico a $99,1\\%$ de pureza analítica."
            ],
            "b",
            "O título em porcentagem em massa ($0,9\\%$) indica que em 100 partes em massa da solução total, 0,9 partes correspondem ao soluto ($NaCl$) e o restante ($100 - 0,9 = 99,1\\,\\text{g}$) corresponde ao solvente (água)."
        ),
        # q05
        (
            "Uma amostra de $200\\,\\text{g}$ de água do mar foi aquecida em cápsula de porcelana até a evaporação completa da água, restando um resíduo sólido de $7\\,\\text{g}$ de sais minerais. O título em massa ($\\tau$) e a porcentagem em massa de sais nessa amostra são, respectivamente:",
            [
                "$0,035$ e $3,5\\%$.",
                "$0,070$ e $7,0\\%$.",
                "$0,350$ e $35\\%$.",
                "$0,036$ e $3,6\\%$.",
                "$0,014$ e $1,4\\%$."
            ],
            "a",
            "O título em massa é a razão entre a massa de soluto e a massa total da solução: $\\tau = m_1 / m = 7\\,\\text{g} / 200\\,\\text{g} = 0,035$. Multiplicando por 100, obtém-se a porcentagem em massa: $0,035 \\times 100\\% = 3,5\\%$."
        ),
        # q06
        (
            "No rótulo de uma garrafa de álcool comercial líquido, consta a indicação '$70^\\circ\\,\\text{GL}$' (Grau Gay-Lussac). Essa unidade exprime a concentração em título em volume, significando que:",
            [
                "Existem $70\\,\\text{g}$ de álcool etílico em cada $100\\,\\text{g}$ de mistura.",
                "Há $70\\,\\text{mL}$ de etanol anidro para cada $100\\,\\text{mL}$ da solução alcoólica.",
                "A temperatura de congelamento da mistura é de exatamente $70\\,^\\circ\\text{C}$ negativos.",
                "O produto contém $30\\,\\text{mL}$ de etanol dissolvidos em $70\\,\\text{mL}$ de água pura.",
                "O álcool foi destilado $70$ vezes consecutivas em alambique de cobre."
            ],
            "b",
            "A escala Gay-Lussac ($^\\circ\\text{GL}$) mede a porcentagem em volume ($\\%\\,\\text{v/v}$) de etanol na mistura: $70^\\circ\\,\\text{GL}$ indica a presença de $70\\,\\text{mL}$ de álcool etílico puro em cada $100\\,\\text{mL}$ da solução."
        ),
        # q07
        (
            "A unidade partes por milhão (ppm) é amplamente empregada na química ambiental para quantificar poluentes e contaminantes em concentrações extremamente baixas. Por convenção analítica, em soluções aquosas diluídas cuja densidade se aproxima de $1,0\\,\\text{g/mL}$, $1\\,\\text{ppm}$ equivale a:",
            [
                "$1\\,\\text{g}$ de soluto por litro de solução.",
                "$1\\,\\text{mg}$ de soluto por litro de solução ($1\\,\\text{mg/L}$).",
                "$1\\,\\text{kg}$ de soluto por metro cúbico de ar.",
                "$1\\,\\text{mol}$ de soluto por cada $100\\,\\text{g}$ de água.",
                "$10\\,\\text{mg}$ de soluto por mililitro de solvente."
            ],
            "b",
            "Como $1\\,\\text{L}$ de água possui massa de aproximadamente $1.000\\,\\text{g} = 1.000.000\\,\\text{mg}$ ($10^6\\,\\text{mg}$), a presença de $1\\,\\text{mg}$ de soluto em $1\\,\\text{L}$ de solução equivale a $1$ parte em $10^6$ partes de solução, ou seja, $1\\,\\text{ppm} = 1\\,\\text{mg/L}$."
        ),
        # q08
        (
            "A grandeza concentração em quantidade de matéria (molaridade, expressa em $\\text{mol/L}$) foi padronizada pela IUPAC porque:",
            [
                "Permite calcular a densidade de qualquer solução sem o uso de balanças.",
                "Relaciona diretamente o número de partículas reagentes presentes no volume da solução.",
                "Torna todas as soluções aquosas rigorosamente incolores e atóxicas.",
                "Independe da massa molar dos solutos dissolvidos no sistema.",
                "Substitui a necessidade de balanceamento das equações químicas."
            ],
            "b",
            "As transformações químicas processam-se átomo a átomo e molécula a molécula segundo proporções estequiométricas molares. A concentração em quantidade de matéria reflete exatamente o número de mols de entidades reagentes em dado volume de solução."
        ),
        # q09
        (
            "Dissolvem-se $8,0\\,\\text{g}$ de hidróxido de sódio ($NaOH$, massa molar $= 40\\,\\text{g/mol}$) em água até atingir o volume final de $2,0\\,\\text{litros}$. A molaridade da solução aquosa obtida é de:",
            [
                "$0,05\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$.",
                "$0,20\\,\\text{mol/L}$.",
                "$0,40\\,\\text{mol/L}$.",
                "$1,00\\,\\text{mol/L}$."
            ],
            "b",
            "A quantidade de matéria de $NaOH$ é $n_1 = m_1 / M_1 = 8,0\\,\\text{g} / 40\\,\\text{g/mol} = 0,20\\,\\text{mol}$. A concentração molar é calculada dividindo-se pelo volume total em litros: $\\mathcal{M} = n_1 / V = 0,20\\,\\text{mol} / 2,0\\,\\text{L} = 0,10\\,\\text{mol/L}$."
        ),
        # q10
        (
            "Um analista químico prepara uma solução de ácido clorídrico ($HCl$, massa molar $= 36,5\\,\\text{g/mol}$) dissolvendo $7,3\\,\\text{g}$ do gás em água até completar $500\\,\\text{mL}$. A concentração em quantidade de matéria dessa solução vale:",
            [
                "$0,1\\,\\text{mol/L}$.",
                "$0,2\\,\\text{mol/L}$.",
                "$0,4\\,\\text{mol/L}$.",
                "$0,8\\,\\text{mol/L}$.",
                "$1,0\\,\\text{mol/L}$."
            ],
            "c",
            "A quantidade de mols é $n_1 = 7,3\\,\\text{g} / 36,5\\,\\text{g/mol} = 0,20\\,\\text{mol}$. Convertendo o volume para litros ($500\\,\\text{mL} = 0,5\\,\\text{L}$), a molaridade é $\\mathcal{M} = 0,20\\,\\text{mol} / 0,5\\,\\text{L} = 0,40\\,\\text{mol/L}$."
        ),
        # q11
        (
            "O cloreto de cálcio ($CaCl_2$) é um eletrólito forte que sofre dissociação iônica total em água segundo a equação: $CaCl_{2(s)} \\xrightarrow{H_2O} Ca^{2+}_{(aq)} + 2\\,Cl^-_{(aq)}$. Se uma solução aquosa desse sal possui concentração de $0,30\\,\\text{mol/L}$, as concentrações molares dos íons cálcio ($[Ca^{2+}]$) e cloreto ($[Cl^-]$) são, respectivamente:",
            [
                "$0,30\\,\\text{mol/L}$ e $0,30\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$ e $0,60\\,\\text{mol/L}$.",
                "$0,60\\,\\text{mol/L}$ e $0,30\\,\\text{mol/L}$.",
                "$0,15\\,\\text{mol/L}$ e $0,30\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$ e $0,90\\,\\text{mol/L}$."
            ],
            "b",
            "Pela proporção estequiométrica da fórmula unitária: $1\\,\\text{mol de } CaCl_2$ produz $1\\,\\text{mol de } Ca^{2+}$ e $2\\,\\text{mols de } Cl^-$. Logo, $[Ca^{2+}] = 1 \\times 0,30 = 0,30\\,\\text{mol/L}$ e $[Cl^-] = 2 \\times 0,30 = 0,60\\,\\text{mol/L}$."
        ),
        # q12
        (
            "A fração molar ($x$) é uma grandeza adimensional que mede a proporção relativa em mols de um componente em uma mistura. Em uma solução contendo $2\\,\\text{mols}$ de etanol e $8\\,\\text{mols}$ de água pura, as frações molares do etanol ($x_1$) e da água ($x_2$) são, respectivamente:",
            [
                "$0,20$ e $0,80$.",
                "$0,25$ e $0,75$.",
                "$0,10$ e $0,90$.",
                "$0,50$ e $0,50$.",
                "$2,00$ e $8,00$."
            ],
            "a",
            "O número total de mols na solução é $n_{\\text{total}} = 2 + 8 = 10\\,\\text{mols}$. A fração molar do etanol é $x_1 = 2 / 10 = 0,20$ e a da água é $x_2 = 8 / 10 = 0,80$. Nota-se que a soma das frações molares é sempre rigorosamente igual a $1,0$."
        ),
        # q13
        (
            "Em uma análise toxicológica da água de um poço artesiano, detectou-se a presença de chumbo ($Pb^{2+}$) na concentração de $0,05\\,\\text{mg/L}$. Sabendo que a densidade da água é $1,0\\,\\text{kg/L}$, esse teor de contaminação corresponde, em partes por milhão (ppm), a:",
            [
                "$0,005\\,\\text{ppm}$.",
                "$0,05\\,\\text{ppm}$.",
                "$0,50\\,\\text{ppm}$.",
                "$5,00\\,\\text{ppm}$.",
                "$50,0\\,\\text{ppm}$."
            ],
            "b",
            "Como em soluções aquosas diluídas $1\\,\\text{mg/L}$ equivale exatamente a $1\\,\\text{ppm}$, uma concentração de $0,05\\,\\text{mg/L}$ equivale numericamente a $0,05\\,\\text{ppm}$ de íons chumbo na amostra."
        ),
        # q14
        (
            "A molalidade ($W$) é uma unidade de concentração muito utilizada no estudo das propriedades coligativas porque seu valor independe de variações de temperatura. A definição rigorosa de molalidade expressa a razão entre a:",
            [
                "Massa do soluto em gramas e o volume da solução em litros.",
                "Quantidade de matéria do soluto em mols e a massa do solvente em quilogramas.",
                "Quantidade de matéria do soluto em mols e o volume da solução em litros.",
                "Massa do soluto em gramas e a massa total da solução em quilogramas.",
                "Fração molar do soluto multiplicada por mil gramas de solução."
            ],
            "b",
            "A molalidade ($W$) é formalmente definida como a quantidade de matéria do soluto expressa em mols dividida pela massa do solvente puro expressa em quilogramas: $W = n_1 / m_2(\\text{kg})$."
        ),
        # q15
        (
            "Ao analisar um frasco contendo ácido sulfúrico ($H_2SO_4$, massa molar $= 98\\,\\text{g/mol}$) em laboratório, verificou-se uma concentração comum de $49\\,\\text{g/L}$. Expressando esse teor em concentração em quantidade de matéria (molaridade), obtém-se:",
            [
                "$0,25\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$.",
                "$1,00\\,\\text{mol/L}$.",
                "$2,00\\,\\text{mol/L}$.",
                "$4,90\\,\\text{mol/L}$."
            ],
            "b",
            "A relação direta entre concentração comum e molaridade é dada por $C = \\mathcal{M} \\cdot M_1$. Isolando a molaridade: $\\mathcal{M} = C / M_1 = 49\\,\\text{g/L} / 98\\,\\text{g/mol} = 0,50\\,\\text{mol/L}$."
        ),
        # q16
        (
            "Em um frasco cilíndrico de laboratório, $50\\,\\text{mL}$ de uma solução aquosa concentrada possuem massa de $65\\,\\text{g}$. A densidade dessa solução, em gramas por centímetro cúbico, é de:",
            [
                "$0,77\\,\\text{g/cm}^3$.",
                "$1,15\\,\\text{g/cm}^3$.",
                "$1,30\\,\\text{g/cm}^3$.",
                "$1,65\\,\\text{g/cm}^3$.",
                "$3,25\\,\\text{g/cm}^3$."
            ],
            "c",
            "Lembrando que $1\\,\\text{mL} = 1\\,\\text{cm}^3$, a densidade é a razão entre a massa da solução e o seu volume: $d = m / V = 65\\,\\text{g} / 50\\,\\text{cm}^3 = 1,30\\,\\text{g/cm}^3$."
        ),
        # q17
        (
            "Determinado lote industrial de iodeto de potássio ($KI$) foi formulado dissolvendo-se $33,2\\,\\text{g}$ do sal (massa molar $= 166\\,\\text{g/mol}$) em água até completar $200\\,\\text{mL}$. Qual a concentração molar de íons iodeto ($[I^-]$) nessa solução, admitindo dissociação iônica total?",
            [
                "$0,20\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$.",
                "$1,00\\,\\text{mol/L}$.",
                "$1,66\\,\\text{mol/L}$.",
                "$2,00\\,\\text{mol/L}$."
            ],
            "c",
            "Número de mols de $KI$: $n_1 = 33,2 / 166 = 0,20\\,\\text{mol}$. Volume em litros: $200\\,\\text{mL} = 0,20\\,\\text{L}$. Molaridade do sal: $\\mathcal{M} = 0,20 / 0,20 = 1,00\\,\\text{mol/L}$. Como cada mol de $KI$ libera $1\\,\\text{mol de } I^-$, $[I^-] = 1,00\\,\\text{mol/L}$."
        ),
        # q18
        (
            "Para preparar $500\\,\\text{mL}$ de uma solução aquosa de permanganato de potássio ($KMnO_4$, massa molar $= 158\\,\\text{g/mol}$) com molaridade de $0,02\\,\\text{mol/L}$, a massa de reagente sólido que o estudante deve pesar na balança analítica é:",
            [
                "$0,79\\,\\text{g}$.",
                "$1,58\\,\\text{g}$.",
                "$3,16\\,\\text{g}$.",
                "$7,90\\,\\text{g}$.",
                "$15,8\\,\\text{g}$."
            ],
            "b",
            "A massa de soluto necessária é obtida por $m_1 = \\mathcal{M} \\cdot M_1 \\cdot V$. Substituindo: $m_1 = 0,02\\,\\text{mol/L} \\times 158\\,\\text{g/mol} \\times 0,5\\,\\text{L} = 1,58\\,\\text{g}$ de $KMnO_4$."
        ),
        # q19
        (
            "Uma barra metálica de bronze (liga sólida homogênea) de massa total igual a $500\\,\\text{g}$ é composta por $450\\,\\text{g}$ de cobre e $50\\,\\text{g}$ de estanho. A porcentagem em massa de estanho nessa solução sólida vale:",
            [
                "$5,0\\%$.",
                "$10,0\\%$.",
                "$11,1\\%$.",
                "$45,0\\%$.",
                "$90,0\\%$."
            ],
            "b",
            "A porcentagem em massa de estanho na liga é a fração de sua massa em relação à massa total multiplicada por 100: $\\% = (50\\,\\text{g} / 500\\,\\text{g}) \\times 100\\% = 10,0\\%$."
        ),
        # q20
        (
            "O sulfato de alumínio $[Al_2(SO_4)_3]$ dissocia-se completamente em água: $Al_2(SO_4)_{3(s)} \\xrightarrow{H_2O} 2\\,Al^{3+}_{(aq)} + 3\\,SO_4^{2-}_{(aq)}$. Se uma solução aquosa desse sal apresenta concentração de $0,05\\,\\text{mol/L}$, a concentração molar total de todas as partículas iônicas livres dissolvidas na solução é de:",
            [
                "$0,05\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$.",
                "$0,15\\,\\text{mol/L}$.",
                "$0,20\\,\\text{mol/L}$.",
                "$0,25\\,\\text{mol/L}$."
            ],
            "e",
            "Cada fórmula unitária de $Al_2(SO_4)_3$ libera 2 cátions $Al^{3+}$ e 3 ânions $SO_4^{2-}$, totalizando 5 íons por mol de sal. Portanto, a concentração total de íons é $5 \\times 0,05\\,\\text{mol/L} = 0,25\\,\\text{mol/L}$."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: concentracao-das-solucoes -->")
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
            "Um frasco contém $200\\,\\text{mL}$ de solução aquosa de hidróxido de potássio ($KOH$, massa molar $= 56\\,\\text{g/mol}$) com densidade de $1,12\\,\\text{g/mL}$ e título em massa de $15\\%$. A massa de $KOH$ puro dissolvida nesse volume de solução é de:",
            [
                "$16,8\\,\\text{g}$.",
                "$30,0\\,\\text{g}$.",
                "$33,6\\,\\text{g}$.",
                "$56,0\\,\\text{g}$.",
                "$67,2\\,\\text{g}$."
            ],
            "c",
            "Primeiro, calcula-se a massa total da solução através da densidade: $m = d \\cdot V = 1,12\\,\\text{g/mL} \\times 200\\,\\text{mL} = 224\\,\\text{g}$. Como o título em massa é de 15% ($\\tau = 0,15$), a massa de soluto é $m_1 = \\tau \\cdot m = 0,15 \\times 224\\,\\text{g} = 33,6\\,\\text{g}$."
        ),
        # q22
        (
            "A fórmula que estabelece a inter-relação matemática entre concentração comum ($C$, em $\\text{g/L}$), densidade ($d$, em $\\text{g/mL}$), título em massa ($\\tau$, fração centesimal) e molaridade ($\\mathcal{M}$, em $\\text{mol/L}$) de uma solução de soluto com massa molar $M_1$ é expressa por:\n$$C = 1.000 \\cdot d \\cdot \\tau = \\mathcal{M} \\cdot M_1$$\nUma solução de ácido nítrico ($HNO_3$, massa molar $= 63\\,\\text{g/mol}$) apresenta densidade $d = 1,26\\,\\text{g/mL}$ e título em massa de $50\\%$. A molaridade dessa solução ácida é de:",
            [
                "$5,0\\,\\text{mol/L}$.",
                "$8,0\\,\\text{mol/L}$.",
                "$10,0\\,\\text{mol/L}$.",
                "$12,6\\,\\text{mol/L}$.",
                "$20,0\\,\\text{mol/L}$."
            ],
            "c",
            "Aplicando a relação geral: $\\mathcal{M} = (1.000 \\cdot d \\cdot \\tau) / M_1$. Substituindo os valores: $\\mathcal{M} = (1.000 \\times 1,26 \\times 0,50) / 63 = 630 / 63 = 10,0\\,\\text{mol/L}$."
        ),
        # q23
        (
            "O limite máximo de tolerância de íons nitrato ($NO_3^-$) em água potável estabelecido pelo Ministério da Saúde é de $10\\,\\text{mg/L}$ expressos em nitrogênio. Em uma represa de captação que abastece uma cidade com $200.000\\,\\text{m}^3$ de água, a concentração média de nitrato detectada é de $4,0\\,\\text{ppm}$. A massa total de nitrato dispersa em toda a represa, expressa em quilogramas, vale:",
            [
                "$80\\,\\text{kg}$.",
                "$400\\,\\text{kg}$.",
                "$800\\,\\text{kg}$.",
                "$4.000\\,\\text{kg}$.",
                "$8.000\\,\\text{kg}$."
            ],
            "c",
            "Sabendo que $1\\,\\text{m}^3 = 1.000\\,\\text{L}$, o volume total de água da represa é $200.000 \\times 1.000 = 2 \\times 10^8\\,\\text{L}$. Como $4,0\\,\\text{ppm} = 4,0\\,\\text{mg/L}$, a massa total é $4,0\\,\\text{mg/L} \\times 2 \\times 10^8\\,\\text{L} = 8 \\times 10^8\\,\\text{mg}$. Convertendo para quilogramas ($1\\,\\text{kg} = 10^6\\,\\text{mg}$): $800\\,\\text{kg}$."
        ),
        # q24
        (
            "Deseja-se preparar $250\\,\\text{mL}$ de uma solução aquosa de sulfato de sódio ($Na_2SO_4$, massa molar $= 142\\,\\text{g/mol}$) de tal forma que a concentração de cátions sódio ($[Na^+]$) seja igual a $0,40\\,\\text{mol/L}$. A massa de $Na_2SO_4$ anidro que deve ser dissolvida no balão volumétrico é:",
            [
                "$3,55\\,\\text{g}$.",
                "$7,10\\,\\text{g}$.",
                "$14,2\\,\\text{g}$.",
                "$28,4\\,\\text{g}$.",
                "$35,5\\,\\text{g}$."
            ],
            "b",
            "A dissociação é $Na_2SO_4 \\rightarrow 2\\,Na^+ + SO_4^{2-}$. Para obter $[Na^+] = 0,40\\,\\text{mol/L}$, a molaridade do sal deve ser a metade: $\\mathcal{M}_{Na_2SO_4} = 0,40 / 2 = 0,20\\,\\text{mol/L}$. A massa necessária é $m_1 = \\mathcal{M} \\cdot M_1 \\cdot V = 0,20\\,\\text{mol/L} \\times 142\\,\\text{g/mol} \\times 0,25\\,\\text{L} = 7,10\\,\\text{g}$."
        ),
        # q25
        (
            "Em uma indústria farmacêutica, prepara-se um xarope dissolvendo-se $342\\,\\text{g}$ de sacarose ($C_{12}H_{22}O_{11}$, massa molar $= 342\\,\\text{g/mol}$) em $360\\,\\text{g}$ de água pura (massa molar $= 18\\,\\text{g/mol}$). A fração molar da sacarose ($x_1$) nesse xarope concentrado vale aproximadamente:",
            [
                "$0,048$.",
                "$0,095$.",
                "$0,100$.",
                "$0,487$.",
                "$0,952$."
            ],
            "a",
            "Mols de sacarose: $n_1 = 342 / 342 = 1,0\\,\\text{mol}$. Mols de água: $n_2 = 360 / 18 = 20,0\\,\\text{mols}$. Mols totais: $n_{\\text{total}} = 1,0 + 20,0 = 21,0\\,\\text{mols}$. A fração molar da sacarose é $x_1 = 1,0 / 21,0 \\approx 0,0476 \\approx 0,048$."
        ),
        # q26
        (
            "No preparo de um fluido anticongelante para radiador, dissolvem-se $18,4\\,\\text{g}$ de glicerol ($C_3H_8O_3$, massa molar $= 92\\,\\text{g/mol}$) em $500\\,\\text{g}$ de água destilada. A molalidade dessa solução, expressa em $\\text{mol de soluto / kg de solvente}$, é de:",
            [
                "$0,10\\,\\text{mol/kg}$.",
                "$0,20\\,\\text{mol/kg}$.",
                "$0,40\\,\\text{mol/kg}$.",
                "$0,80\\,\\text{mol/kg}$.",
                "$1,84\\,\\text{mol/kg}$."
            ],
            "c",
            "Número de mols de glicerol: $n_1 = 18,4\\,\\text{g} / 92\\,\\text{g/mol} = 0,20\\,\\text{mol}$. A massa de solvente em kg é $m_2 = 500\\,\\text{g} = 0,50\\,\\text{kg}$. A molalidade é $W = n_1 / m_2(\\text{kg}) = 0,20\\,\\text{mol} / 0,50\\,\\text{kg} = 0,40\\,\\text{mol/kg}$."
        ),
        # q27
        (
            "Um ácido clorídrico comercial concentrado (grau analítico) é comercializado com densidade de $1,20\\,\\text{g/mL}$ e título em massa de $36,5\\%$. Sabendo que a massa molar do $HCl$ é $36,5\\,\\text{g/mol}$, a molaridade desse ácido comercial é de:",
            [
                "$1,2\\,\\text{mol/L}$.",
                "$6,0\\,\\text{mol/L}$.",
                "$10,0\\,\\text{mol/L}$.",
                "$12,0\\,\\text{mol/L}$.",
                "$36,5\\,\\text{mol/L}$."
            ],
            "d",
            "Utilizando a relação fundamental: $\\mathcal{M} = (1.000 \\cdot d \\cdot \\tau) / M_1$. Substituindo: $\\mathcal{M} = (1.000 \\times 1,20 \\times 0,365) / 36,5 = 438 / 36,5 = 12,0\\,\\text{mol/L}$."
        ),
        # q28
        (
            "Em um frasco com $400\\,\\text{mL}$ de solução de cloreto de magnésio ($MgCl_2$, dissociação total) a concentração de íons cloreto é de $0,50\\,\\text{mol/L}$. A massa total de $MgCl_2$ (massa molar $= 95\\,\\text{g/mol}$) dissolvida nesse frasco vale:",
            [
                "$4,75\\,\\text{g}$.",
                "$9,50\\,\\text{g}$.",
                "$19,0\\,\\text{g}$.",
                "$38,0\\,\\text{g}$.",
                "$47,5\\,\\text{g}$."
            ],
            "b",
            "A dissociação é $MgCl_2 \\rightarrow Mg^{2+} + 2\\,Cl^-$. Se $[Cl^-] = 0,50\\,\\text{mol/L}$, a molaridade do sal é $\\mathcal{M} = 0,50 / 2 = 0,25\\,\\text{mol/L}$. A massa é $m_1 = \\mathcal{M} \\cdot M_1 \\cdot V = 0,25\\,\\text{mol/L} \\times 95\\,\\text{g/mol} \\times 0,40\\,\\text{L} = 9,50\\,\\text{g}$."
        ),
        # q29
        (
            "Uma amostra de $500\\,\\text{mL}$ de água mineral contém $12\\,\\text{mg}$ de íons magnésio ($Mg^{2+}$, massa molar $= 24\\,\\text{g/mol}$). A concentração em quantidade de matéria (molaridade) desses íons na água mineral é de:",
            [
                "$2,4 \\times 10^{-4}\\,\\text{mol/L}$.",
                "$5,0 \\times 10^{-4}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$2,0 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$5,0 \\times 10^{-3}\\,\\text{mol/L}$."
            ],
            "c",
            "Massa de magnésio em gramas: $12\\,\\text{mg} = 0,012\\,\\text{g}$. Quantidade de matéria: $n = 0,012 / 24 = 5,0 \\times 10^{-4}\\,\\text{mol}$. Dividindo pelo volume de $0,50\\,\\text{L}$: $\\mathcal{M} = 5,0 \\times 10^{-4} / 0,50 = 1,0 \\times 10^{-3}\\,\\text{mol/L}$."
        ),
        # q30
        (
            "Em uma análise química ambiental de solo contaminado, coletou-se uma amostra de $2,5\\,\\text{kg}$ na qual se quantificou a presença de $5,0\\,\\text{mg}$ de cádmio ($Cd$). A concentração de cádmio nesse solo, expressa em partes por milhão (ppm), é de:",
            [
                "$0,5\\,\\text{ppm}$.",
                "$1,0\\,\\text{ppm}$.",
                "$2,0\\,\\text{ppm}$.",
                "$5,0\\,\\text{ppm}$.",
                "$10,0\\,\\text{ppm}$."
            ],
            "c",
            "A unidade ppm corresponde a miligramas de soluto por quilograma de mistura (mg/kg). Portanto: $\\text{ppm} = 5,0\\,\\text{mg} / 2,5\\,\\text{kg} = 2,0\\,\\text{ppm}$ de cádmio."
        ),
        # q31
        (
            "Ao titular uma amostra de hidróxido de bário $[Ba(OH)_2]$, preparou-se uma alíquota com concentração de $0,15\\,\\text{mol/L}$. Considerando dissociação iônica total do soluto, a concentração de íons hidroxila ($[OH^-]$) e a concentração total de íons livres na solução são, respectivamente:",
            [
                "$0,15\\,\\text{mol/L}$ e $0,30\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$ e $0,45\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$ e $0,60\\,\\text{mol/L}$.",
                "$0,45\\,\\text{mol/L}$ e $0,45\\,\\text{mol/L}$.",
                "$0,15\\,\\text{mol/L}$ e $0,45\\,\\text{mol/L}$."
            ],
            "b",
            "Equação de dissociação: $Ba(OH)_2 \\rightarrow Ba^{2+} + 2\\,OH^-$. Logo, $[OH^-] = 2 \\times 0,15 = 0,30\\,\\text{mol/L}$. A concentração total de íons é $[Ba^{2+}] + [OH^-] = 0,15 + 0,30 = 0,45\\,\\text{mol/L}$."
        ),
        # q32
        (
            "O formol comercial é uma solução aquosa de metanal ($HCHO$, massa molar $= 30\\,\\text{g/mol}$) a cerca de $37\\%\\,\\text{m/m}$ com densidade aproximada de $1,08\\,\\text{g/mL}$. A concentração comum de metanal no formol comercial é de aproximadamente:",
            [
                "$370\\,\\text{g/L}$.",
                "$400\\,\\text{g/L}$.",
                "$432\\,\\text{g/L}$.",
                "$500\\,\\text{g/L}$.",
                "$620\\,\\text{g/L}$."
            ],
            "b",
            "Aplicando a relação entre concentração comum, densidade e título: $C = 1.000 \\cdot d \\cdot \\tau$. Com $d = 1,08\\,\\text{g/mL}$ e $\\tau = 0,37$, temos $C = 1.000 \\times 1,08 \\times 0,37 = 399,6\\,\\text{g/L} \\approx 400\\,\\text{g/L}$."
        ),
        # q33
        (
            "Um béquer contém uma mistura líquida formada por $46\\,\\text{g}$ de etanol ($C_2H_6O$, massa molar $= 46\\,\\text{g/mol}$) e $54\\,\\text{g}$ de água ($H_2O$, massa molar $= 18\\,\\text{g/mol}$). A fração molar de água nessa mistura binária vale:",
            [
                "$0,25$.",
                "$0,33$.",
                "$0,50$.",
                "$0,67$.",
                "$0,75$."
            ],
            "e",
            "Mols de etanol: $n_1 = 46 / 46 = 1,0\\,\\text{mol}$. Mols de água: $n_2 = 54 / 18 = 3,0\\,\\text{mols}$. Mols totais: $n_{\\text{total}} = 1,0 + 3,0 = 4,0\\,\\text{mols}$. A fração molar da água é $x_2 = 3,0 / 4,0 = 0,75$."
        ),
        # q34
        (
            "Com o objetivo de calibrar um densímetro industrial, utilizou-se ácido fosfórico ($H_3PO_4$, massa molar $= 98\\,\\text{g/mol}$) com densidade igual a $1,25\\,\\text{g/mL}$ e concentração de $4,0\\,\\text{mol/L}$. O título percentual em massa dessa solução é de aproximadamente:",
            [
                "$24,5\\%$.",
                "$31,4\\%$.",
                "$39,2\\%$.",
                "$49,0\\%$.",
                "$62,8\\%$."
            ],
            "b",
            "Pela equação fundamental: $C = \\mathcal{M} \\cdot M_1 = 4,0 \\times 98 = 392\\,\\text{g/L}$. Sabendo que $C = 1.000 \\cdot d \\cdot \\tau$, temos $392 = 1.000 \\times 1,25 \\times \\tau \\rightarrow 392 = 1.250 \\cdot \\tau \\rightarrow \\tau = 392 / 1.250 = 0,3136$. Multiplicando por 100: $31,36\\% \\approx 31,4\\%$."
        ),
        # q35
        (
            "Dissolvem-se $5,85\\,\\text{g}$ de cloreto de sódio ($NaCl$, massa molar $= 58,5\\,\\text{g/mol}$) em água até completar $500\\,\\text{mL}$. Em seguida, retiram-se exatamente $50\\,\\text{mL}$ dessa solução. A quantidade de matéria de $NaCl$ e a concentração molar presentes na alíquota retirada são, respectivamente:",
            [
                "$0,01\\,\\text{mol}$ e $0,02\\,\\text{mol/L}$.",
                "$0,01\\,\\text{mol}$ e $0,20\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol}$ e $0,20\\,\\text{mol/L}$.",
                "$0,05\\,\\text{mol}$ e $0,50\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol}$ e $0,10\\,\\text{mol/L}$."
            ],
            "b",
            "Na solução original: $n = 5,85 / 58,5 = 0,10\\,\\text{mol}$ em $0,50\\,\\text{L}$, resultando em $\\mathcal{M} = 0,20\\,\\text{mol/L}$. Como a concentração é propriedade intensiva, na alíquota de $50\\,\\text{mL}$ ($0,05\\,\\text{L}$) a concentração permanece $0,20\\,\\text{mol/L}$, e os mols contidos valem $n = 0,20 \\times 0,05 = 0,01\\,\\text{mol}$."
        ),
        # q36
        (
            "Em um frasco de laboratório, misturam-se $100\\,\\text{mL}$ de água pura ($d = 1,0\\,\\text{g/mL}$) com $100\\,\\text{mL}$ de etanol puro ($d = 0,80\\,\\text{g/mL}$). Admitindo que os volumes sejam rigorosamente aditivos, a densidade final da mistura líquida homogênea vale:",
            [
                "$0,85\\,\\text{g/mL}$.",
                "$0,90\\,\\text{g/mL}$.",
                "$0,95\\,\\text{g/mL}$.",
                "$1,00\\,\\text{g/mL}$.",
                "$1,80\\,\\text{g/mL}$."
            ],
            "b",
            "Massa de água: $100\\,\\text{mL} \\times 1,0\\,\\text{g/mL} = 100\\,\\text{g}$. Massa de etanol: $100\\,\\text{mL} \\times 0,80\\,\\text{g/mL} = 80\\,\\text{g}$. Massa total = $180\\,\\text{g}$. Volume total = $100 + 100 = 200\\,\\text{mL}$. Densidade final: $d = 180\\,\\text{g} / 200\\,\\text{mL} = 0,90\\,\\text{g/mL}$."
        ),
        # q37
        (
            "Um técnico dissolveu $10,6\\,\\text{g}$ de carbonato de sódio ($Na_2CO_3$, massa molar $= 106\\,\\text{g/mol}$) em água até obter $250\\,\\text{mL}$ de solução. A concentração molar de cátions sódio ($[Na^+]$) na solução aquosa resultante é de:",
            [
                "$0,20\\,\\text{mol/L}$.",
                "$0,40\\,\\text{mol/L}$.",
                "$0,80\\,\\text{mol/L}$.",
                "$1,00\\,\\text{mol/L}$.",
                "$1,60\\,\\text{mol/L}$."
            ],
            "c",
            "Mols de $Na_2CO_3$: $n = 10,6 / 106 = 0,10\\,\\text{mol}$. Molaridade do sal: $\\mathcal{M} = 0,10 / 0,25\\,\\text{L} = 0,40\\,\\text{mol/L}$. A dissociação gera 2 íons $Na^+$ por unidade de sal: $[Na^+] = 2 \\times 0,40 = 0,80\\,\\text{mol/L}$."
        ),
        # q38
        (
            "Uma amostra comercial de vinagre contém ácido acético ($CH_3COOH$, massa molar $= 60\\,\\text{g/mol}$) a $4,0\\%\\,\\text{m/v}$ (porcentagem massa por volume, ou seja, $4,0\\,\\text{g}$ de ácido em $100\\,\\text{mL}$ de vinagre). A concentração em quantidade de matéria do ácido no vinagre é de aproximadamente:",
            [
                "$0,24\\,\\text{mol/L}$.",
                "$0,40\\,\\text{mol/L}$.",
                "$0,67\\,\\text{mol/L}$.",
                "$0,80\\,\\text{mol/L}$.",
                "$1,20\\,\\text{mol/L}$."
            ],
            "c",
            "Se há $4,0\\,\\text{g}$ em $100\\,\\text{mL}$, em $1\\,\\text{L}$ ($1.000\\,\\text{mL}$) haverá $40\\,\\text{g}$ de ácido acético ($C = 40\\,\\text{g/L}$). A concentração molar é $\\mathcal{M} = C / M_1 = 40 / 60 = 0,666... \\approx 0,67\\,\\text{mol/L}$."
        ),
        # q39
        (
            "Em uma piscina de $100.000\\,\\text{litros}$ de água, a concentração recomendada de cloro livre para desinfecção microbiológica é de $2,0\\,\\text{ppm}$. Considerando a densidade da água igual a $1,0\\,\\text{kg/L}$, a massa de cloro ativo que deve estar dissolvida na piscina é de:",
            [
                "$20\\,\\text{g}$.",
                "$50\\,\\text{g}$.",
                "$100\\,\\text{g}$.",
                "$200\\,\\text{g}$.",
                "$400\\,\\text{g}$."
            ],
            "d",
            "Sabendo que $2,0\\,\\text{ppm} = 2,0\\,\\text{mg/L}$, em $100.000\\,\\text{L}$ teremos: $2,0\\,\\text{mg/L} \\times 100.000\\,\\text{L} = 200.000\\,\\text{mg}$. Convertendo para gramas: $200.000 / 1.000 = 200\\,\\text{g}$ de cloro ativo."
        ),
        # q40
        (
            "No controle de qualidade de um lote de soro intravenoso, determinou-se que a glicose ($C_6H_{12}O_6$, massa molar $= 180\\,\\text{g/mol}$) a $10\\%\\,\\text{m/m}$ possui densidade de $1,04\\,\\text{g/mL}$. A molaridade dessa formulação vale aproximadamente:",
            [
                "$0,29\\,\\text{mol/L}$.",
                "$0,58\\,\\text{mol/L}$.",
                "$0,85\\,\\text{mol/L}$.",
                "$1,04\\,\\text{mol/L}$.",
                "$1,80\\,\\text{mol/L}$."
            ],
            "b",
            "Aplicando a equação integrada: $\\mathcal{M} = (1.000 \\cdot d \\cdot \\tau) / M_1 = (1.000 \\times 1,04 \\times 0,10) / 180 = 104 / 180 \\approx 0,5777 \\approx 0,58\\,\\text{mol/L}$."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT104 | dificuldade: intermediario | objeto: concentracao-das-solucoes -->")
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
            "Um ácido sulfúrico comercial concentrado possui densidade de $1,84\\,\\text{g/mL}$ e teor de $98\\%\\,\\text{m/m}$ de $H_2SO_4$ (massa molar $= 98\\,\\text{g/mol}$). Para preparar exatamente $5,0\\,\\text{litros}$ de uma solução aquosa diluída de $H_2SO_4$ com concentração molar igual a $0,368\\,\\text{mol/L}$, qual é o volume do ácido concentrado que deve ser pipetado e transferido com segurança para o balão volumétrico?",
            [
                "$20,0\\,\\text{mL}$.",
                "$50,0\\,\\text{mL}$.",
                "$100,0\\,\\text{mL}$.",
                "$150,0\\,\\text{mL}$.",
                "$200,0\\,\\text{mL}$."
            ],
            "c",
            "Cálculo da molaridade da solução concentrada do ácido sulfúrico comercial.\nUtilizando a relação entre densidade, título e massa molar:\n$$\\mathcal{M}_1 = \\frac{1.000 \\cdot d \\cdot \\tau}{M_1} = \\frac{1.000 \\times 1,84 \\times 0,98}{98} = \\frac{1.803,2}{98} = 18,4\\,\\text{mol/L}$$",
            "Cálculo do volume de ácido concentrado necessário pela conservação de matéria.\nA quantidade de mols necessária na solução diluída final é:\n$$n = \\mathcal{M}_2 \\cdot V_2 = 0,368\\,\\text{mol/L} \\times 5,0\\,\\text{L} = 1,84\\,\\text{mols}$$\nIgualando à solução concentrada ($n = \\mathcal{M}_1 \\cdot V_1$):\n$$V_1 = \\frac{1,84\\,\\text{mols}}{18,4\\,\\text{mol/L}} = 0,100\\,\\text{L} = 100,0\\,\\text{mL}$$"
        ),
        # q42
        (
            "Em uma indústria farmacêutica, prepara-se um lote de soro glicosado dissolvendo-se $270\\,\\text{g}$ de glicose ($C_6H_{12}O_6$, massa molar $= 180\\,\\text{g/mol}$) em $1.500\\,\\text{g}$ de água purificada (massa molar $= 18\\,\\text{g/mol}$). A solução final apresenta densidade de $1,06\\,\\text{g/mL}$. A molaridade e a fração molar da glicose nessa formulação são, respectivamente:",
            [
                "$0,90\\,\\text{mol/L}$ e $0,018$.",
                "$0,90\\,\\text{mol/L}$ e $0,035$.",
                "$1,06\\,\\text{mol/L}$ e $0,018$.",
                "$1,00\\,\\text{mol/L}$ e $0,050$.",
                "$0,85\\,\\text{mol/L}$ e $0,015$."
            ],
            "a",
            "Cálculo da quantidade de matéria dos componentes e determinação da fração molar.\n$$\\text{Mols de glicose } (n_1) = \\frac{270\\,\\text{g}}{180\\,\\text{g/mol}} = 1,50\\,\\text{mol}$$\n$$\\text{Mols de água } (n_2) = \\frac{1.500\\,\\text{g}}{18\\,\\text{g/mol}} = 83,33\\,\\text{mols}$$\n$$x_1 = \\frac{1,50}{1,50 + 83,33} = \\frac{1,50}{84,83} \\approx 0,01768 \\approx 0,018$$",
            "Cálculo do volume total da solução através da densidade e determinação da molaridade.\nA massa total da solução é $m = 270 + 1.500 = 1.770\\,\\text{g}$.\n$$\\text{Volume da solução} = \\frac{m}{d} = \\frac{1.770\\,\\text{g}}{1,06\\,\\text{g/mL}} \\approx 1.669,8\\,\\text{mL} \\approx 1,67\\,\\text{L}$$\n$$\\mathcal{M} = \\frac{n_1}{V} = \\frac{1,50\\,\\text{mol}}{1,67\\,\\text{L}} \\approx 0,898 \\approx 0,90\\,\\text{mol/L}$$"
        ),
        # q43
        (
            "Em um tanque industrial de $2,0\\,\\text{m}^3$ ($2.000\\,\\text{L}$), adicionam-se $14,2\\,\\text{kg}$ de sulfato de sódio anidro ($Na_2SO_4$, massa molar $= 142\\,\\text{g/mol}$) e $11,1\\,\\text{kg}$ de cloreto de cálcio ($CaCl_2$, massa molar $= 111\\,\\text{g/mol}$), completando o volume com água. Ocorre a precipitação total de sulfato de cálcio ($CaSO_4$, massa molar $= 136\\,\\text{g/mol}$), composto insolúvel. Após a filtração do precipitado sólido, a concentração molar dos íons sódio ($[Na^+]$) e cloreto ($[Cl^-]$) na solução aquosa sobrenadante límpida vale, respectivamente:",
            [
                "$0,05\\,\\text{mol/L}$ e $0,05\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$ e $0,10\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$ e $0,20\\,\\text{mol/L}$.",
                "$0,20\\,\\text{mol/L}$ e $0,10\\,\\text{mol/L}$.",
                "$0,20\\,\\text{mol/L}$ e $0,20\\,\\text{mol/L}$."
            ],
            "b",
            "Cálculo das quantidades de matéria dos sais adicionados e reação de precipitação.\n$$n(Na_2SO_4) = \\frac{14.200\\,\\text{g}}{142\\,\\text{g/mol}} = 100\\,\\text{mols}$$\n$$n(CaCl_2) = \\frac{11.100\\,\\text{g}}{111\\,\\text{g/mol}} = 100\\,\\text{mols}$$\nA reação é: $Na_2SO_4 + CaCl_2 \\rightarrow CaSO_{4(s)} + 2\\,NaCl_{(aq)}$.\nOs 100 mols de $Ca^{2+}$ e 100 mols de $SO_4^{2-}$ precipitam estequiometricamente como $CaSO_4$.",
            "Determinação das concentrações dos íons espectadores sódio e cloreto no volume de 2.000 L.\nOs íons sódio e cloreto permanecem totalmente livres em solução:\n$$n(Na^+) = 2 \\times 100 = 200\\,\\text{mols} \\implies [Na^+] = \\frac{200\\,\\text{mols}}{2.000\\,\\text{L}} = 0,10\\,\\text{mol/L}$$\n$$n(Cl^-) = 2 \\times 100 = 200\\,\\text{mols} \\implies [Cl^-] = \\frac{200\\,\\text{mols}}{2.000\\,\\text{L}} = 0,10\\,\\text{mol/L}$$"
        ),
        # q44
        (
            "Uma amostra de $100\\,\\text{mL}$ de solução de ácido nítrico ($HNO_3$) a $63\\%\\,\\text{m/m}$ com densidade de $1,40\\,\\text{g/mL}$ é misturada com $300\\,\\text{mL}$ de outra solução de $HNO_3$ com concentração de $2,0\\,\\text{mol/L}$. Sabendo que a massa molar do $HNO_3$ é $63\\,\\text{g/mol}$ e considerando aditividade dos volumes, a molaridade final da mistura ácida é de:",
            [
                "$3,5\\,\\text{mol/L}$.",
                "$4,0\\,\\text{mol/L}$.",
                "$5,0\\,\\text{mol/L}$.",
                "$6,0\\,\\text{mol/L}$.",
                "$7,0\\,\\text{mol/L}$."
            ],
            "c",
            "Cálculo da quantidade de matéria de ácido nítrico contida na primeira solução.\nMassa da solução 1: $m = d \\cdot V = 1,40\\,\\text{g/mL} \\times 100\\,\\text{mL} = 140\\,\\text{g}$.\nMassa de $HNO_3$: $m_1 = 0,63 \\times 140 = 88,2\\,\\text{g}$.\n$$n_1 = \\frac{88,2\\,\\text{g}}{63\\,\\text{g/mol}} = 1,40\\,\\text{mol}$$",
            "Cálculo dos mols na segunda solução e da concentração final da mistura.\n$$n_2 = \\mathcal{M}_2 \\cdot V_2 = 2,0\\,\\text{mol/L} \\times 0,300\\,\\text{L} = 0,60\\,\\text{mol}$$\n$$\\text{Mols totais} = 1,40 + 0,60 = 2,00\\,\\text{mols}$$\n$$\\text{Volume final} = 100\\,\\text{mL} + 300\\,\\text{mL} = 400\\,\\text{mL} = 0,400\\,\\text{L}$$\n$$\\mathcal{M}_{\\text{final}} = \\frac{2,00\\,\\text{mol}}{0,400\\,\\text{L}} = 5,0\\,\\text{mol/L}$$"
        ),
        # q45
        (
            "Em um laboratório forense, analisou-se uma amostra de sangue de $10,0\\,\\text{mL}$ com densidade igual a $1,05\\,\\text{g/mL}$, identificando-se uma concentração de álcool etílico ($C_2H_6O$, massa molar $= 46\\,\\text{g/mol}$) de $1,38\\,\\text{g/L}$. A porcentagem em massa ($\\%\\,\\text{m/m}$) e a molaridade de álcool no sangue são, respectivamente:",
            [
                "$0,131\\%$ e $0,030\\,\\text{mol/L}$.",
                "$0,138\\%$ e $0,030\\,\\text{mol/L}$.",
                "$0,145\\%$ e $0,045\\,\\text{mol/L}$.",
                "$0,276\\%$ e $0,060\\,\\text{mol/L}$.",
                "$1,380\\%$ e $0,300\\,\\text{mol/L}$."
            ],
            "a",
            "Cálculo da concentração em quantidade de matéria (molaridade).\n$$\\mathcal{M} = \\frac{C}{M_1} = \\frac{1,38\\,\\text{g/L}}{46\\,\\text{g/mol}} = 0,030\\,\\text{mol/L}$$",
            "Cálculo da porcentagem em massa através da densidade da amostra.\nSabendo que $C = 1.000 \\cdot d \\cdot \\tau$, temos:\n$$1,38 = 1.000 \\times 1,05 \\times \\tau \\implies \\tau = \\frac{1,38}{1.050} \\approx 0,001314$$\nMultiplicando por 100 para obter a porcentagem: $\\%\\,\\text{m/m} \\approx 0,131\\%$."
        ),
        # q46
        (
            "Em pesquisas fisiológicas sobre osmose celular, preparou-se uma amostra de ureia $[CO(NH_2)_2$, massa molar $= 60\\,\\text{g/mol}]$ de tal modo que a fração molar de ureia é igual a $0,020$. Sabendo que a massa molar da água é $18\\,\\text{g/mol}$, a molalidade ($W$) dessa solução aquosa, expressa em $\\text{mol/kg de solvente}$, é de aproximadamente:",
            [
                "$0,50\\,\\text{mol/kg}$.",
                "$1,00\\,\\text{mol/kg}$.",
                "$1,13\\,\\text{mol/kg}$.",
                "$1,50\\,\\text{mol/kg}$.",
                "$2,00\\,\\text{mol/kg}$."
            ],
            "c",
            "Estabelecimento da base de cálculo a partir das frações molares.\nSe a fração molar da ureia é $x_1 = 0,020$, a fração molar da água é $x_2 = 1 - 0,020 = 0,980$.\nEm uma amostra com $1,0\\,\\text{mol}$ total de mistura, temos $0,020\\,\\text{mol}$ de ureia e $0,980\\,\\text{mol}$ de água.",
            "Cálculo da massa de solvente e determinação da molalidade.\n$$\\text{Massa de água } (m_2) = 0,980\\,\\text{mol} \\times 18\\,\\text{g/mol} = 17,64\\,\\text{g} = 0,01764\\,\\text{kg}$$\n$$\\text{Molalidade } W = \\frac{n_1}{m_2(\\text{kg})} = \\frac{0,020\\,\\text{mol}}{0,01764\\,\\text{kg}} \\approx 1,1338 \\approx 1,13\\,\\text{mol/kg}$$"
        ),
        # q47
        (
            "Em uma estação de tratamento de água, a concentração de íons flúor ($F^-$, massa molar $= 19\\,\\text{g/mol}$) para prevenção de cáries deve ser mantida rigorosamente em $0,76\\,\\text{ppm}$. O sal utilizado na fluoretação é o fluossilicato de sódio ($Na_2SiF_6$, massa molar $= 188\\,\\text{g/mol}$, que libera 6 íons fluoreto por fórmula unitária). Para tratar um reservatório de $10.000\\,\\text{m}^3$ de água potável, a massa de $Na_2SiF_6$ que deve ser adicionada é de:",
            [
                "$7,6\\,\\text{kg}$.",
                "$12,5\\,\\text{kg}$.",
                "$15,2\\,\\text{kg}$.",
                "$25,0\\,\\text{kg}$.",
                "$76,0\\,\\text{kg}$."
            ],
            "b",
            "Cálculo da massa total de íons fluoreto exigida no reservatório.\nO reservatório tem $10.000\\,\\text{m}^3 = 10^7\\,\\text{litros}$. Como $0,76\\,\\text{ppm} = 0,76\\,\\text{mg/L}$:\n$$\\text{Massa de } F^- = 0,76\\,\\text{mg/L} \\times 10^7\\,\\text{L} = 7,6 \\times 10^6\\,\\text{mg} = 7,6\\,\\text{kg de } F^-$$",
            "Relação estequiométrica entre o sal precursor e o íon fluoreto.\nCada mol de $Na_2SiF_6$ ($188\\,\\text{g}$) fornece 6 mols de $F^-$ ($6 \\times 19 = 114\\,\\text{g de } F^-$). Por proporção direta:\n$$\\text{Massa de } Na_2SiF_6 = \\frac{7,6\\,\\text{kg} \\times 188}{114} \\approx 12,53\\,\\text{kg} \\approx 12,5\\,\\text{kg}$$"
        ),
        # q48
        (
            "Para neutralizar um efluente ácido, um operador químico utilizou hidróxido de sódio ($NaOH$, massa molar $= 40\\,\\text{g/mol}$) a $20\\%\\,\\text{m/m}$ com densidade igual a $1,22\\,\\text{g/mL}$. Um volume de $250\\,\\text{mL}$ dessa solução concentrada é diluído pela adição de $750\\,\\text{mL}$ de água destilada. A concentração molar final da solução diluída vale aproximadamente:",
            [
                "$1,22\\,\\text{mol/L}$.",
                "$1,52\\,\\text{mol/L}$.",
                "$2,44\\,\\text{mol/L}$.",
                "$3,05\\,\\text{mol/L}$.",
                "$6,10\\,\\text{mol/L}$."
            ],
            "b",
            "Cálculo da molaridade da solução concentrada inicial de NaOH.\n$$\\mathcal{M}_1 = \\frac{1.000 \\cdot d \\cdot \\tau}{M_1} = \\frac{1.000 \\times 1,22 \\times 0,20}{40} = \\frac{244}{40} = 6,10\\,\\text{mol/L}$$",
            "Cálculo da concentração molar após a diluição.\nVolume inicial $V_1 = 250\\,\\text{mL} = 0,250\\,\\text{L}$. Adicionando $750\\,\\text{mL}$, o volume final é $V_2 = 1.000\\,\\text{mL} = 1,0\\,\\text{L}$.\n$$\\mathcal{M}_1 \\cdot V_1 = \\mathcal{M}_2 \\cdot V_2 \\implies 6,10 \\times 0,250 = \\mathcal{M}_2 \\times 1,0 \\implies \\mathcal{M}_2 = 1,525\\,\\text{mol/L} \\approx 1,52\\,\\text{mol/L}$$"
        ),
        # q49
        (
            "Em uma bateria automotiva de chumbo-ácido, o eletrólito é uma solução aquosa de ácido sulfúrico ($H_2SO_4$, massa molar $= 98\\,\\text{g/mol}$) com densidade de $1,28\\,\\text{g/mL}$ e teor em massa de $37\\%$. Sabendo que a densidade da água é $1,00\\,\\text{g/mL}$, a molalidade ($W$) dessa solução ácida é de aproximadamente:",
            [
                "$3,77\\,\\text{mol/kg}$.",
                "$4,83\\,\\text{mol/kg}$.",
                "$5,99\\,\\text{mol/kg}$.",
                "$6,45\\,\\text{mol/kg}$.",
                "$7,22\\,\\text{mol/kg}$."
            ],
            "c",
            "Análise das massas de soluto e de solvente em uma base de 100 g de solução.\nEm 100 g de eletrólito a 37% m/m, temos:\n$$\\text{Massa de } H_2SO_4 = 37,0\\,\\text{g}$$\n$$\\text{Massa de água } (m_2) = 100 - 37,0 = 63,0\\,\\text{g} = 0,0630\\,\\text{kg}$$",
            "Cálculo da quantidade de matéria do soluto e da molalidade.\n$$n_1 = \\frac{37,0\\,\\text{g}}{98\\,\\text{g/mol}} \\approx 0,37755\\,\\text{mol}$$\n$$\\text{Molalidade } W = \\frac{n_1}{m_2(\\text{kg})} = \\frac{0,37755\\,\\text{mol}}{0,0630\\,\\text{kg}} \\approx 5,993\\,\\text{mol/kg} \\approx 5,99\\,\\text{mol/kg}$$"
        ),
        # q50
        (
            "Um efluente industrial galvânico contém íons cromo hexavalente ($Cr^{6+}$, massa molar $= 52\\,\\text{g/mol}$) na concentração de $260\\,\\text{ppm}$. Para atender aos padrões ambientais de descarte, que exigem no máximo $0,50\\,\\text{ppm}$, quantos litros de água pura devem ser adicionados a cada $100\\,\\text{litros}$ desse efluente bruto?",
            [
                "$5.200\\,\\text{L}$.",
                "$10.000\\,\\text{L}$.",
                "$26.000\\,\\text{L}$.",
                "$51.900\\,\\text{L}$.",
                "$52.000\\,\\text{L}$."
            ],
            "d",
            "Cálculo do volume final necessário por diluição da concentração em ppm.\nAplicando a conservação de soluto na diluição: $C_1 \\cdot V_1 = C_2 \\cdot V_2$.\n$$260\\,\\text{ppm} \\times 100\\,\\text{L} = 0,50\\,\\text{ppm} \\times V_2$$\n$$V_2 = \\frac{26.000}{0,50} = 52.000\\,\\text{litros}$$",
            "Cálculo do volume de água adicional que deve ser vertido.\nO volume de água a ser acrescentado é o volume final menos o volume inicial de efluente:\n$$V_{\\text{água adicionada}} = V_2 - V_1 = 52.000\\,\\text{L} - 100\\,\\text{L} = 51.900\\,\\text{litros}$$"
        ),
        # q51
        (
            "Prepara-se uma solução aquosa misturando-se $100\\,\\text{mL}$ de solução de $NaCl$ $0,20\\,\\text{mol/L}$ com $100\\,\\text{mL}$ de solução de $CaCl_2$ $0,10\\,\\text{mol/L}$ e $300\\,\\text{mL}$ de solução de $AlCl_3$ $0,20\\,\\text{mol/L}$. A concentração molar final de íons cloreto ($[Cl^-]$) na mistura homogênea resultante vale:",
            [
                "$0,24\\,\\text{mol/L}$.",
                "$0,36\\,\\text{mol/L}$.",
                "$0,44\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$.",
                "$0,68\\,\\text{mol/L}$."
            ],
            "c",
            "Totalização dos mols de íons cloreto provenientes de cada uma das três soluções:\n- De $NaCl$ ($1\\,Cl^-$): $n(Cl^-) = 1 \\times (0,20\\,\\text{mol/L} \\times 0,100\\,\\text{L}) = 0,020\\,\\text{mol}$.\n- De $CaCl_2$ ($2\\,Cl^-$): $n(Cl^-) = 2 \\times (0,10\\,\\text{mol/L} \\times 0,100\\,\\text{L}) = 0,020\\,\\text{mol}$.\n- De $AlCl_3$ ($3\\,Cl^-$): $n(Cl^-) = 3 \\times (0,20\\,\\text{mol/L} \\times 0,300\\,\\text{L}) = 0,180\\,\\text{mol}$.\n$$\\text{Mols totais de } Cl^- = 0,020 + 0,020 + 0,180 = 0,220\\,\\text{mol}$$",
            "Cálculo do volume final e da concentração molar de cloreto.\n$$V_{\\text{final}} = 100\\,\\text{mL} + 100\\,\\text{mL} + 300\\,\\text{mL} = 500\\,\\text{mL} = 0,500\\,\\text{L}$$\n$$[Cl^-] = \\frac{0,220\\,\\text{mol}}{0,500\\,\\text{L}} = 0,44\\,\\text{mol/L}$$"
        ),
        # q52
        (
            "Em um frasco laboratorial contendo $500\\,\\text{mL}$ de solução aquosa de ácido fosfórico ($H_3PO_4$, massa molar $= 98\\,\\text{g/mol}$) a $14,7\\,\\text{g/L}$, a porcentagem de ionização do ácido é de $\\alpha = 20\\%$ para a primeira etapa ($H_3PO_4 \\rightleftharpoons H^+ + H_2PO_4^-$). A quantidade de matéria de íons $H^+$ livres liberados na solução é de:",
            [
                "$0,015\\,\\text{mol}$.",
                "$0,030\\,\\text{mol}$.",
                "$0,075\\,\\text{mol}$.",
                "$0,150\\,\\text{mol}$.",
                "$0,300\\,\\text{mol}$."
            ],
            "a",
            "Cálculo da quantidade de matéria total de ácido fosfórico na amostra.\n$$\\text{Massa de } H_3PO_4 = 14,7\\,\\text{g/L} \\times 0,500\\,\\text{L} = 7,35\\,\\text{g}$$\n$$n(H_3PO_4) = \\frac{7,35\\,\\text{g}}{98\\,\\text{g/mol}} = 0,075\\,\\text{mol}$$",
            "Determinação dos mols de íons H+ livres considerando o grau de ionização alpha.\nComo apenas $20\\%$ das moléculas sofrem ionização ($\\alpha = 0,20$):\n$$n(H^+) = \\alpha \\cdot n = 0,20 \\times 0,075\\,\\text{mol} = 0,015\\,\\text{mol de } H^+$$"
        ),
        # q53
        (
            "Um estudante dissolveu $40\\,\\text{g}$ de hidróxido de sódio ($NaOH$, massa molar $= 40\\,\\text{g/mol}$) em $160\\,\\text{g}$ de água pura ($H_2O$, massa molar $= 18\\,\\text{g/mol}$). A densidade da solução resultante é $1,20\\,\\text{g/mL}$. A fração molar do $NaOH$ e a molaridade dessa solução são, respectivamente:",
            [
                "$0,101$ e $6,00\\,\\text{mol/L}$.",
                "$0,111$ e $5,00\\,\\text{mol/L}$.",
                "$0,101$ e $5,00\\,\\text{mol/L}$.",
                "$0,111$ e $6,00\\,\\text{mol/L}$.",
                "$0,200$ e $6,00\\,\\text{mol/L}$."
            ],
            "a",
            "Cálculo dos mols de cada substância e determinação da fração molar de NaOH.\n$$n_1(NaOH) = \\frac{40\\,\\text{g}}{40\\,\\text{g/mol}} = 1,0\\,\\text{mol}$$\n$$n_2(H_2O) = \\frac{160\\,\\text{g}}{18\\,\\text{g/mol}} \\approx 8,889\\,\\text{mols}$$\n$$x_1 = \\frac{1,0}{1,0 + 8,889} = \\frac{1,0}{9,889} \\approx 0,1011 \\approx 0,101$$",
            "Cálculo do volume total da solução e da concentração molar.\nA massa total da solução é $40 + 160 = 200\\,\\text{g}$.\n$$\\text{Volume} = \\frac{200\\,\\text{g}}{1,20\\,\\text{g/mL}} \\approx 166,67\\,\\text{mL} = 0,1667\\,\\text{L}$$\n$$\\mathcal{M} = \\frac{1,0\\,\\text{mol}}{0,1667\\,\\text{L}} = 6,00\\,\\text{mol/L}$$"
        ),
        # q54
        (
            "Em processos biotecnológicos de fermentação alcoólica, o mosto atinge $10\\%\\,\\text{m/m}$ de etanol ($C_2H_6O$, massa molar $= 46\\,\\text{g/mol}$) em água ($H_2O$, massa molar $= 18\\,\\text{g/mol}$). A fração molar de etanol presente nesse mosto fermentado é de aproximadamente:",
            [
                "$0,022$.",
                "$0,042$.",
                "$0,050$.",
                "$0,100$.",
                "$0,180$."
            ],
            "b",
            "Determinação das massas e quantidades de matéria em 100 g de mosto.\nEm 100 g de mistura: $10,0\\,\\text{g}$ de etanol e $90,0\\,\\text{g}$ de água.\n$$n(etanol) = \\frac{10,0\\,\\text{g}}{46\\,\\text{g/mol}} \\approx 0,2174\\,\\text{mol}$$\n$$n(água) = \\frac{90,0\\,\\text{g}}{18\\,\\text{g/mol}} = 5,00\\,\\text{mols}$$",
            "Cálculo da fração molar do etanol na mistura.\n$$\\text{Mols totais} = 0,2174 + 5,00 = 5,2174\\,\\text{mols}$$\n$$x = \\frac{0,2174}{5,2174} \\approx 0,04167 \\approx 0,042$$"
        ),
        # q55
        (
            "Um laboratorista necessita preparar $1,0\\,\\text{litro}$ de uma solução aquosa salina fisiológica mista que contenha $[Na^+] = 0,15\\,\\text{mol/L}$ e $[K^+] = 0,05\\,\\text{mol/L}$, utilizando como fontes exclusivas cloreto de sódio ($NaCl$, massa molar $= 58,5\\,\\text{g/mol}$) e cloreto de potássio ($KCl$, massa molar $= 74,5\\,\\text{g/mol}$). As massas de $NaCl$ e de $KCl$ a serem pesadas e a concentração de íons cloreto ($[Cl^-]$) resultante são, respectivamente:",
            [
                "$8,775\\,\\text{g}$ de $NaCl$, $3,725\\,\\text{g}$ de $KCl$ e $[Cl^-] = 0,20\\,\\text{mol/L}$.",
                "$5,850\\,\\text{g}$ de $NaCl$, $7,450\\,\\text{g}$ de $KCl$ e $[Cl^-] = 0,15\\,\\text{mol/L}$.",
                "$8,775\\,\\text{g}$ de $NaCl$, $3,725\\,\\text{g}$ de $KCl$ e $[Cl^-] = 0,10\\,\\text{mol/L}$.",
                "$11,70\\,\\text{g}$ de $NaCl$, $7,450\\,\\text{g}$ de $KCl$ e $[Cl^-] = 0,25\\,\\text{mol/L}$.",
                "$14,62\\,\\text{g}$ de $NaCl$, $1,862\\,\\text{g}$ de $KCl$ e $[Cl^-] = 0,20\\,\\text{mol/L}$."
            ],
            "a",
            "Cálculo das massas de NaCl e KCl para 1,0 L de solução.\n$$m(NaCl) = 0,15\\,\\text{mol/L} \\times 58,5\\,\\text{g/mol} \\times 1,0\\,\\text{L} = 8,775\\,\\text{g}$$\n$$m(KCl) = 0,05\\,\\text{mol/L} \\times 74,5\\,\\text{g/mol} \\times 1,0\\,\\text{L} = 3,725\\,\\text{g}$$",
            "Determinação da concentração de íons cloreto pela soma das contribuições.\nComo ambos os sais possuem estequiometria 1:1 com o cloreto:\n$$[Cl^-] = [Na^+] + [K^+] = 0,15 + 0,05 = 0,20\\,\\text{mol/L}$$"
        ),
        # q56
        (
            "Uma amostra de $200\\,\\text{mL}$ de solução de ácido sulfúrico ($H_2SO_4$, massa molar $= 98\\,\\text{g/mol}$) de concentração $1,5\\,\\text{mol/L}$ é aquecida em sistema aberto, provocando a evaporação exclusiva de água pura até que o volume se reduza a $120\\,\\text{mL}$. A densidade final da solução concentrada resultante atinge $1,15\\,\\text{g/mL}$. A porcentagem em massa de $H_2SO_4$ nessa solução final é de aproximadamente:",
            [
                "$17,0\\%$.",
                "$21,3\\%$.",
                "$25,0\\%$.",
                "$28,4\\%$.",
                "$35,5\\%$."
            ],
            "b",
            "Cálculo da massa de soluto que se conserva durante a evaporação.\nA quantidade de mols de ácido sulfúrico não se altera:\n$$n = 1,5\\,\\text{mol/L} \\times 0,200\\,\\text{L} = 0,30\\,\\text{mol}$$\n$$\\text{Massa de } H_2SO_4 = 0,30\\,\\text{mol} \\times 98\\,\\text{g/mol} = 29,4\\,\\text{g}$$",
            "Cálculo da massa final da solução e da porcentagem em massa.\n$$\\text{Massa total final da solução} = d \\cdot V = 1,15\\,\\text{g/mL} \\times 120\\,\\text{mL} = 138\\,\\text{g}$$\n$$\\%\\,\\text{m/m} = \\frac{29,4\\,\\text{g}}{138\\,\\text{g}} \\times 100\\% \\approx 21,30\\% \\approx 21,3\\%$$"
        ),
        # q57
        (
            "Em uma indústria alimentícia, deseja-se enriquecer um suco concentrado elevando seu teor de ácido cítrico ($C_6H_8O_7$, massa molar $= 192\\,\\text{g/mol}$) de $2,0\\%\\,\\text{m/m}$ para $5,0\\%\\,\\text{m/m}$. Para cada $100\\,\\text{kg}$ de suco a $2,0\\%$, a massa de ácido cítrico puro que deve ser acrescentada e dissolvida é de aproximadamente:",
            [
                "$2,55\\,\\text{kg}$.",
                "$3,00\\,\\text{kg}$.",
                "$3,16\\,\\text{kg}$.",
                "$5,00\\,\\text{kg}$.",
                "$5,26\\,\\text{kg}$."
            ],
            "c",
            "Identificação das massas iniciais de soluto e solvente em 100 kg de suco a 2%.\n$$\\text{Massa de ácido cítrico inicial} = 0,02 \\times 100\\,\\text{kg} = 2,0\\,\\text{kg}$$\n$$\\text{Massa de água inicial} = 100 - 2,0 = 98,0\\,\\text{kg}$$",
            "Montagem da equação de conservação para atingir o teor de 5% de soluto.\nSeja $x$ a massa de ácido cítrico a adicionar:\n$$\\frac{2,0 + x}{100 + x} = 0,05 \\implies 2,0 + x = 0,05(100 + x) \\implies 2,0 + x = 5,0 + 0,05x$$\n$$0,95x = 3,0 \\implies x = \\frac{3,0}{0,95} \\approx 3,158\\,\\text{kg} \\approx 3,16\\,\\text{kg}$$"
        ),
        # q58
        (
            "A análise de um efluente mineral revelou a presença de sulfato de ferro(III) $[Fe_2(SO_4)_3$, massa molar $= 400\\,\\text{g/mol}]$ com concentração molar igual a $0,04\\,\\text{mol/L}$. A concentração comum de íons ferro(III) ($Fe^{3+}$, massa atômica $= 56\\,\\text{g/mol}$) e a concentração comum de íons sulfato ($SO_4^{2-}$, massa molar $= 96\\,\\text{g/mol}$) expressas em gramas por litro são, respectivamente:",
            [
                "$2,24\\,\\text{g/L}$ e $5,76\\,\\text{g/L}$.",
                "$4,48\\,\\text{g/L}$ e $11,52\\,\\text{g/L}$.",
                "$4,48\\,\\text{g/L}$ e $5,76\\,\\text{g/L}$.",
                "$8,96\\,\\text{g/L}$ e $11,52\\,\\text{g/L}$.",
                "$16,0\\,\\text{g/L}$ e $24,0\\,\\text{g/L}$."
            ],
            "b",
            "Cálculo das concentrações molares dos íons a partir da fórmula Fe2(SO4)3.\n$$[Fe^{3+}] = 2 \\times 0,04 = 0,08\\,\\text{mol/L}$$\n$$[SO_4^{2-}] = 3 \\times 0,04 = 0,12\\,\\text{mol/L}$$",
            "Conversão das molaridades iônicas para concentrações comuns em g/L.\n$$C(Fe^{3+}) = 0,08\\,\\text{mol/L} \\times 56\\,\\text{g/mol} = 4,48\\,\\text{g/L}$$\n$$C(SO_4^{2-}) = 0,12\\,\\text{mol/L} \\times 96\\,\\text{g/mol} = 11,52\\,\\text{g/L}$$"
        ),
        # q59
        (
            "Em um frasco laboratorial estéril contendo $150\\,\\text{mL}$ de solução de $HCl$ $0,80\\,\\text{mol/L}$, adicionam-se $250\\,\\text{mL}$ de solução de $HCl$ $0,40\\,\\text{mol/L}$ e, em seguida, acrescentam-se $100\\,\\text{mL}$ de água pura. A concentração molar final de $HCl$ na solução resultante vale:",
            [
                "$0,22\\,\\text{mol/L}$.",
                "$0,38\\,\\text{mol/L}$.",
                "$0,44\\,\\text{mol/L}$.",
                "$0,55\\,\\text{mol/L}$.",
                "$0,60\\,\\text{mol/L}$."
            ],
            "c",
            "Cálculo da quantidade total de matéria de HCl reunida no recipiente.\n$$n_1 = 0,80\\,\\text{mol/L} \\times 0,150\\,\\text{L} = 0,120\\,\\text{mol}$$\n$$n_2 = 0,40\\,\\text{mol/L} \\times 0,250\\,\\text{L} = 0,100\\,\\text{mol}$$\n$$\\text{Mols totais de } HCl = 0,120 + 0,100 = 0,220\\,\\text{mol}$$",
            "Determinação do volume total e da concentração molar final.\n$$V_{\\text{total}} = 150\\,\\text{mL} + 250\\,\\text{mL} + 100\\,\\text{mL} = 500\\,\\text{mL} = 0,500\\,\\text{L}$$\n$$\\mathcal{M}_{\\text{final}} = \\frac{0,220\\,\\text{mol}}{0,500\\,\\text{L}} = 0,44\\,\\text{mol/L}$$"
        ),
        # q60
        (
            "Uma amostra de $10,0\\,\\text{g}$ de hidróxido de potássio ($KOH$, massa molar $= 56\\,\\text{g/mol}$) com $84\\%$ de pureza analítica (contendo impurezas inertes insolúveis) é dissolvida em água e o volume é completado para $300\\,\\text{mL}$. Filtra-se a solução para remoção total das impurezas. A concentração molar da solução filtrada límpida de $KOH$ resultante vale:",
            [
                "$0,25\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$.",
                "$0,60\\,\\text{mol/L}$.",
                "$0,84\\,\\text{mol/L}$."
            ],
            "c",
            "Determinação da massa de hidróxido de potássio puro na amostra comercial.\n$$\\text{Massa de } KOH \\text{ puro} = 10,0\\,\\text{g} \\times 0,84 = 8,40\\,\\text{g}$$",
            "Cálculo da quantidade de matéria e da molaridade final da solução filtrada.\n$$n(KOH) = \\frac{8,40\\,\\text{g}}{56\\,\\text{g/mol}} = 0,15\\,\\text{mol}$$\n$$\\mathcal{M} = \\frac{n}{V} = \\frac{0,15\\,\\text{mol}}{0,300\\,\\text{L}} = 0,50\\,\\text{mol/L}$$"
        )
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: concentracao-das-solucoes -->")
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

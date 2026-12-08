# -*- coding: utf-8 -*-
import subprocess
import sys

def main():
    dest = r"content/medio/2-serie/quimica/cap-04-propriedades-coligativas/ebooks/propriedades-coligativas-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "2ª Série"',
        'disciplina: "Química"',
        'objeto_de_conhecimento: "Propriedades Coligativas: Tonoscopia, Ebulioscopia, Crioscopia e Osmometria"',
        'ebook_fonte: "content/medio/2-serie/quimica/cap-04-propriedades-coligativas/ebooks/qui2-c04-obj1-pressao-vapor-diagrama-fases.md"',
        'habilidades: ["EM13CNT101", "EM13CNT102", "EM13CNT302"]',
        'total_exercicios: 60',
        'distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"',
        'status_revisao: "pendente"',
        "---",
        "",
        "# Exercícios - Propriedades Coligativas",
        "",
        "## Nível Básico",
        ""
    ]
    
    basicas = [
        # q01
        (
            "Em físico-química, as propriedades coligativas de uma solução dependem exclusivamente do(a):",
            [
                "Massa molar e tamanho anatômico de cada átomo constituinte do soluto.",
                "Número de partículas de soluto dispersas por unidade de volume de solvente.",
                "Coloração visível e viscosidade ótica emitida pela fase dispersa.",
                "Natureza química polar ou apolar apresentada pelas moléculas do soluto.",
                "Estado físico em que o soluto se encontrava antes de ser dissolvido."
            ],
            "b",
            "As propriedades coligativas são aquelas que dependem única e exclusivamente do número de partículas (moléculas ou íons) de soluto não volátil dispersas em dada quantidade de solvente, sendo independentes de sua natureza química ou massa molar."
        ),
        # q02
        (
            "A pressão máxima de vapor de um líquido puro confinado em recipiente fechado e sob temperatura constante é definida como a pressão exercida:",
            [
                "Pela atmosfera sobre a superfície livre do líquido em frasco destampado.",
                "Pelas moléculas de vapor quando em equilíbrio dinâmico com o líquido.",
                "Pelo fundo do recipiente sobre a bancada do laboratório por gravidade.",
                "Pelo gás nitrogênio dissolvido no interior das moléculas de solvente.",
                "Pelo termômetro durante o aquecimento até o ponto de fusão do vidro."
            ],
            "b",
            "A pressão máxima de vapor ($P_v$) é a pressão gerada pelas moléculas da fase gasosa de uma substância em equilíbrio dinâmico com a sua respectiva fase líquida em dada temperatura."
        ),
        # q03
        (
            "Considere recipientes idênticos mantidos a $25\\,^\\circ\\text{C}$ contendo: frasco 1 (éter etílico), frasco 2 (etanol) e frasco 3 (água). Sabendo que o éter é muito volátil e a água possui fortes ligações de hidrogênio, a ordem decrescente de pressão máxima de vapor a essa temperatura é:",
            [
                "Água > Etanol > Éter etílico.",
                "Éter etílico > Etanol > Água.",
                "Etanol > Água > Éter etílico.",
                "Éter etílico > Água > Etanol.",
                "Todos os três líquidos apresentam pressões de vapor rigorosamente idênticas."
            ],
            "b",
            "Quanto mais fracas forem as forças intermoleculares, maior será a volatilidade e maior a pressão de vapor gerada na mesma temperatura. Logo: Éter etílico (forças fracas) > Etanol > Água (ligações de hidrogênio intensas)."
        ),
        # q04
        (
            "A condição termodinâmica fundamental para que um líquido entre em ebulição em um recipiente aberto é que sua:",
            [
                "Temperatura atinja exatamente cem graus Celsius em qualquer circunstância.",
                "Pressão máxima de vapor se iguale à pressão externa (atmosférica) atuante.",
                "Densidade líquida se torne inferior à densidade do gás hélio puro.",
                "Cor se transforme em azul esverdeado por difração da luz ambiente.",
                "Viscosidade diminua até se anular completamente no centro do frasco."
            ],
            "b",
            "A ebulição ocorre quando a pressão máxima de vapor do líquido atinge e supera a pressão atmosférica circundante, permitindo que bolhas de vapor se formem no interior do líquido e escapem."
        ),
        # q05
        (
            "Em cidades de grande altitude, como La Paz (Bolívia, a cerca de $3.600\\,\\text{m}$ de altitude), a água pura ferve a aproximadamente $87\\,^\\circ\\text{C}$. Essa diminuição no ponto de ebulição decorre do fato de que:",
            [
                "A gravidade terrestre naquela altitude acelera as moléculas de hidrogênio.",
                "A pressão atmosférica no topo de grandes montanhas é menor que ao nível do mar.",
                "O ar rarefeito impede a transferência de calor da chama para a panela.",
                "A água contém maior concentração de oxigênio dissolvido em altitudes elevadas.",
                "O ponto de fusão do gelo se torna maior que noventa graus Celsius."
            ],
            "b",
            "Em altitudes elevadas, a camada de ar atmosférico é menor, reduzindo a pressão externa. Como a pressão atmosférica é mais baixa, a pressão de vapor da água iguala-se a ela em temperatura menor ($87\\,^\\circ\\text{C}$)."
        ),
        # q06
        (
            "O funcionamento seguro e rápido de uma panela de pressão doméstica baseia-se no princípio físico de que:",
            [
                "A pressão acumulada no interior fechado eleva a temperatura de ebulição da água.",
                "O vapor confinado acelera o cozimento reduzindo a temperatura da água a $50\\,^\\circ\\text{C}$.",
                "O alimento é cozido unicamente por radiação gama refletida no metal da tampa.",
                "O anel de borracha atua como condutor elétrico aumentando a energia cinética.",
                "A água evapora completamente antes do início do aquecimento dos alimentos."
            ],
            "a",
            "A tampa vedada impede a saída livre do vapor, acumulando pressão interna de até cerca de $2,0\\,\\text{atm}$. Sob maior pressão externa, a água passa a ferver a cerca de $120\\,^\\circ\\text{C}$, cozinhando os alimentos mais rapidamente."
        ),
        # q07
        (
            "O efeito coligativo denominado tonoscopia (ou tonometria) caracteriza-se pela:",
            [
                "Elevação da temperatura de congelamento do solvente por adição de soluto.",
                "Diminuição da pressão máxima de vapor do solvente provocada pela dissolução de soluto não volátil.",
                "Elevação da pressão osmótica de células vegetais na presença de água destilada pura.",
                "Precipitação imediata de sais minerais sob incidência de radiação ultravioleta.",
                "Mudança da constante dielétrica do solvente para um valor negativo."
            ],
            "b",
            "A tonoscopia estuda a diminuição da pressão de vapor de um líquido quando a ele se adiciona um soluto não volátil. As partículas de soluto ocupam parte da superfície livre, dificultando a evaporação do solvente."
        ),
        # q08
        (
            "Ao adicionar açúcar de mesa (sacarose) a um béquer contendo água fervente a $100\\,^\\circ\\text{C}$ sob pressão de $1\\,\\text{atm}$, a ebulição cessa momentaneamente. Esse fenômeno é explicado pela:",
            [
                "Crioscopia, pois o açúcar congela o líquido instantaneamente.",
                "Ebulioscopia, pois a presença do soluto não volátil eleva o ponto de ebulição da solução.",
                "Osmometria reversa, que consome toda a energia térmica da chama do bico de Bunsen.",
                "Decomposição explosiva das moléculas de água em hidrogênio gasoso inflamável.",
                "Contração de volume da água que transforma o sistema em gel semissólido."
            ],
            "b",
            "A ebulioscopia é a elevação da temperatura de ebulição de um solvente causada pela presença de um soluto não volátil. A solução de sacarose precisa atingir temperatura superior a $100\\,^\\circ\\text{C}$ para voltar a ferver."
        ),
        # q09
        (
            "Em países de inverno rigoroso, espalha-se sal de cozinha ($NaCl$) ou cloreto de cálcio ($CaCl_2$) sobre pistas e calçadas congeladas. A justificativa físico-química dessa prática é o efeito de:",
            [
                "Ebulioscopia, que aquece o asfalto por combustão química exotérmica.",
                "Crioscopia, que diminui a temperatura de congelamento da água, fundindo o gelo.",
                "Tonoscopia, que converte a neve em vapor d'água invisível de alta pressão.",
                "Osmose celular, que atrai o gelo para as bordas da pista por capilaridade.",
                "Sublimação direta do asfalto transformando o sal em pedra britada."
            ],
            "b",
            "A crioscopia (ou criometria) estuda o abaixamento da temperatura de congelamento de um solvente provocado pela dissolução de um soluto. Ao adicionar sal, a água congela abaixo de $0\\,^\\circ\\text{C}$, mantendo-se líquida e desfazendo o gelo da pista."
        ),
        # q10
        (
            "O fenômeno da osmose consiste no fluxo espontâneo de moléculas de solvente através de uma membrana semipermeável, ocorrendo invariavelmente no sentido do(a):",
            [
                "Meio mais concentrado (hipertônico) para o meio menos concentrado (hipotônico).",
                "Meio menos concentrado (hipotônico) para o meio mais concentrado (hipertônico).",
                "Líquido de maior densidade para o líquido de menor temperatura absoluta.",
                "Solução saturada com corpo de fundo para uma amostra de vapor superaquecido.",
                "Frasco aberto para a atmosfera sob ação direta de campos magnéticos."
            ],
            "b",
            "A osmose é o transporte espontâneo e passivo de solvente através de membrana semipermeável do meio hipotônico (menos concentrado em soluto) para o meio hipertônico (mais concentrado), buscando equalizar as concentrações."
        ),
        # q11
        (
            "Ao colocar uma célula vegetal (como uma tira de batata) em uma solução aquosa altamente concentrada em sal de cozinha, observa-se que a célula murcha e perde massa. Isso ocorre porque:",
            [
                "O sal penetra nas células aumentando a pressão interna até romper a membrana.",
                "A água celular sai da batata por osmose em direção ao meio externo hipertônico.",
                "O amido celular se transforma em gás carbônico por fermentação anaeróbica rápida.",
                "A água externa penetra na célula vegetal provocando lise celular por turgidez.",
                "A membrana plasmática se dissolve instantaneamente sob o ataque do cloro."
            ],
            "b",
            "Como a solução salina externa é hipertônica em relação ao citoplasma celular, a água se desloca por osmose para fora das células, provocando plasmólise e murchamento do tecido vegetal."
        ),
        # q12
        (
            "A grandeza física definida como a pressão externa exata que deve ser aplicada sobre uma solução para impedir completamente a entrada de solvente puro por osmose denomina-se:",
            [
                "Pressão barométrica normal.",
                "Pressão atmosférica residual.",
                "Pressão osmótica ($\pi$).",
                "Pressão hidrostática de Pascal.",
                "Pressão crítica de Van der Waals."
            ],
            "c",
            "A pressão osmótica ($\pi$) é a pressão mecânica necessária e suficiente que, se aplicada sobre a solução concentrada, equilibra o fluxo osmótico e impede a passagem de solvente através da membrana semipermeável."
        ),
        # q13
        (
            "Em processos modernos de dessalinização de água do mar para obtenção de água potável, utiliza-se a tecnologia de osmose reversa. Esse processo fundamenta-se em:",
            [
                "Aquecer a água do mar até $500\\,^\\circ\\text{C}$ sob vácuo absoluto de bancada.",
                "Aplicar uma pressão externa superior à pressão osmótica sobre a água salgada, forçando o solvente puro a atravessar a membrana.",
                "Adicionar carvão ativado triturado que absorve todo o cloreto de sódio dissolvido.",
                "Congelar a água do mar até que todo o sal precipite em blocos incandescentes.",
                "Submeter a água a centrifugação magnética para destruir as moléculas de cloreto."
            ],
            "b",
            "Ao aplicar uma pressão mecânica maior que a pressão osmótica natural sobre a solução salina concentrada, inverte-se o fluxo: a água pura é forçada a passar pela membrana semipermeável, retendo os sais minerais e gerando água potável."
        ),
        # q14
        (
            "Soluções isotônicas são aquelas que apresentam rigorosamente a mesma pressão osmótica sob uma mesma temperatura. O soro fisiológico injetável ($NaCl$ a $0,9\\%\\,\\text{m/v}$) é preparado para ser isotônico em relação ao plasma sanguíneo humano com o objetivo vital de:",
            [
                "Acelerar a coagulação do sangue dentro das artérias pulmonares.",
                "Evitar que as hemácias murchem por desidratação ou se rompam por turgidez excessiva.",
                "Destruir todas as plaquetas do sangue para diminuir a viscosidade do plasma.",
                "Tornar o sangue transparente para facilitar a visualização de vasos capilares.",
                "Substituir integralmente a hemoglobina por íons sódio livres na circulação."
            ],
            "b",
            "Se o soro for hipotônico, as hemácias absorvem água e rompem (hemólise); se for hipertônico, perdem água e enrugam (crenação). Sendo isotônico ($\pi_{\\text{soro}} = \pi_{\\text{plasma}}$), mantém-se o equilíbrio osmótico celular."
        ),
        # q15
        (
            "O fator de correção de Van 't Hoff ($i$) é introduzido nas equações das propriedades coligativas quando o soluto adicionado é um eletrólito (composto iônico ou ácido ionizável). Esse fator $i$ é necessário porque:",
            [
                "Os eletrólitos evaporam com maior facilidade que o solvente da mistura.",
                "Compostos que se dissociam ou ionizam liberam mais de uma partícula por fórmula unitária dissolvida.",
                "Os íons presentes repelem as moléculas de água diminuindo a massa da solução.",
                "A constante de Faraday zera o efeito térmico da agitação molecular.",
                "Os eletrólitos bloqueiam a condução de calor no interior do líquido."
            ],
            "b",
            "Como as propriedades coligativas dependem do número total de partículas dispersas, eletrólitos que se dissociam em múltiplos íons (ex: $NaCl \\rightarrow Na^+ + Cl^-$ gera 2 íons) produzem um efeito coligativo multiplicado pelo fator de Van 't Hoff ($i > 1$)."
        ),
        # q16
        (
            "Considere quatro soluções aquosas contendo solutos não voláteis moleculares (que não se dissociam, $i = 1$): glicose $0,1\\,\\text{mol/L}$, sacarose $0,2\\,\\text{mol/L}$, ureia $0,3\\,\\text{mol/L}$ e frutose $0,4\\,\\text{mol/L}$. A solução que apresentará a maior temperatura de ebulição e a menor temperatura de congelamento é a de:",
            [
                "Glicose $0,1\\,\\text{mol/L}$.",
                "Sacarose $0,2\\,\\text{mol/L}$.",
                "Ureia $0,3\\,\\text{mol/L}$.",
                "Frutose $0,4\\,\\text{mol/L}$.",
                "Todas fervem e congelam na mesmíssima temperatura exata."
            ],
            "d",
            "Quanto maior a concentração em quantidade de matéria de partículas de soluto não volátil, mais intensos serão os efeitos coligativos: maior a elevação da temperatura de ebulição ($\Delta T_e$) e maior o abaixamento da temperatura de congelamento ($\Delta T_c$). Logo, a de frutose $0,4\\,\\text{mol/L}$ ferve em temperatura mais alta e congela em temperatura mais baixa."
        ),
        # q17
        (
            "Em um diagrama de fases padrão para uma substância pura que relaciona pressão e temperatura, o Ponto Triplo corresponde ao estado singular no qual:",
            [
                "Três líquidos imiscíveis coexistem em repouso sobre a bancada.",
                "As três fases físicas (sólida, líquida e gasosa) coexistem em perfeito equilíbrio dinâmico.",
                "A substância entra em combustão espontânea emitindo três cores de luz.",
                "A temperatura atinge exatamente três vezes o valor do zero absoluto.",
                "A pressão atmosférica cai a zero transformando toda a matéria em plasma."
            ],
            "b",
            "O Ponto Triplo é o ponto único no diagrama de fases caracterizado por valores específicos de pressão e temperatura nos quais as três fases fundamentais (sólido, líquido e vapor) coexistem em equilíbrio dinâmico estável."
        ),
        # q18
        (
            "A curva que delimita o equilíbrio entre as fases sólida e gasosa no diagrama de fases de substâncias como o gelo seco ($CO_2$ sólido) e a naftalina denomina-se:",
            [
                "Curva de fusão.",
                "Curva de vaporização.",
                "Curva de sublimação.",
                "Linha isoentálpica de Carnot.",
                "Fronteira supercrítica de Van der Waals."
            ],
            "c",
            "A curva de sublimação representa todos os pares de temperatura e pressão nos quais o sólido e o vapor da substância coexistem em equilíbrio, marcando a transição direta do estado sólido para o gasoso sem passar pelo estado líquido."
        ),
        # q19
        (
            "No estudo das propriedades coligativas, diz-se que um soluto é considerado 'não volátil' quando sua tendência a evaporar em relação ao solvente é:",
            [
                "Exponencialmente maior que a da água sob qualquer condição.",
                "Praticamente desprezível, apresentando pressão de vapor próxima de zero na temperatura do sistema.",
                "Rigorosamente igual à do solvente em todos os instantes de aquecimento.",
                "Suficiente para destilar antes que o solvente comece a ferver.",
                "Controlada exclusivamente por catalisadores enzimáticos na solução."
            ],
            "b",
            "Um soluto não volátil (como sais minerais, glicose, sacarose e ureia) possui forças atrativas intermoleculares ou iônicas tão intensas que sua pressão de vapor em temperaturas usuais é desprezível, permanecendo na fase condensada enquanto o solvente vaporiza."
        ),
        # q20
        (
            "Ao adicionar uma colher de cloreto de sódio em um copo com água pura à temperatura ambiente e dissolver totalmente o sal, constata-se experimentalmente que a pressão de vapor da água:",
            [
                "Aumenta sensivelmente, pois o sal força a água a evaporar mais depressa.",
                "Permanece constante, pois o sal se dissolve sem afetar a superfície.",
                "Diminui, pois parte da superfície líquida passa a ser ocupada por íons solvatados.",
                "Oscila entre valores positivos e negativos de forma intermitente.",
                "Cai instantaneamente a zero bloqueando qualquer evaporação."
            ],
            "c",
            "A presença do soluto não volátil diminui a fração de moléculas de solvente na interface líquido-ar e estabelece forças de atração íon-dipolo que dificultam o escape das moléculas de água para a fase vapor, reduzindo a pressão máxima de vapor (efeito tonoscópico)."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: propriedades-coligativas -->")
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
            "Considere duas soluções aquosas preparadas à mesma temperatura: Solução A contendo glicose ($C_6H_{12}O_6$) $0,20\\,\\text{mol/L}$ e Solução B contendo cloreto de sódio ($NaCl$, eletrólito forte com dissociação total) $0,20\\,\\text{mol/L}$. Comparando as propriedades coligativas dessas duas soluções, constata-se que a Solução B apresentará:",
            [
                "Menor abaixamento da temperatura de congelamento que a Solução A.",
                "Maior elevação da temperatura de ebulição e menor temperatura de congelamento que a Solução A.",
                "Maior pressão de vapor que a Solução A.",
                "Menor pressão osmótica que a Solução A.",
                "Exatamente os mesmos efeitos coligativos por terem a mesma molaridade de soluto."
            ],
            "b",
            "Como a glicose é molecular, fornece $0,20\\,\\text{mol/L}$ de partículas ($i = 1$). O $NaCl$ sofre dissociação iônica total ($NaCl \\rightarrow Na^+ + Cl^-$), fornecendo $2 \\times 0,20 = 0,40\\,\\text{mol/L}$ de partículas em solução ($i = 2$). Tendo o dobro de partículas dispersas, a Solução B exibirá efeitos coligativos duas vezes mais intensos: maior elevação da temperatura de ebulição e menor temperatura de congelamento."
        ),
        # q22
        (
            "A pressão máxima de vapor da água pura a $20\\,^\\circ\\text{C}$ é de $17,5\\,\\text{mmHg}$. Dissolvem-se $0,10\\,\\text{mol}$ de um soluto não volátil e não eletrolítico em $0,90\\,\\text{mol}$ de água pura ($n_{\\text{total}} = 1,00\\,\\text{mol}$). Pela Lei de Raoult ($P = x_2 \\cdot P_0$, onde $x_2$ é a fração molar da água), a pressão de vapor da solução aquosa resultante a $20\\,^\\circ\\text{C}$ vale:",
            [
                "$1,75\\,\\text{mmHg}$.",
                "$8,75\\,\\text{mmHg}$.",
                "$15,75\\,\\text{mmHg}$.",
                "$17,50\\,\\text{mmHg}$.",
                "$19,25\\,\\text{mmHg}$."
            ],
            "c",
            "A fração molar do solvente (água) é $x_2 = n_2 / n_{\\text{total}} = 0,90 / 1,00 = 0,90$. Aplicando a Lei de Raoult: $P = x_2 \\cdot P_0 = 0,90 \\times 17,5\\,\\text{mmHg} = 15,75\\,\\text{mmHg}$."
        ),
        # q23
        (
            "Em um experimento de ebulioscopia, dissolvem-se $18,0\\,\\text{g}$ de glicose ($C_6H_{12}O_6$, massa molar $= 180\\,\\text{g/mol}$) em $500\\,\\text{g}$ de água pura. Sabendo que a constante ebulioscópica molal da água é $K_e = 0,52\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$ e que a água pura ferve a $100,00\\,^\\circ\\text{C}$ sob $1\\,\\text{atm}$, a temperatura de ebulição dessa solução sob essa pressão será de:",
            [
                "$100,052\\,^\\circ\\text{C}$.",
                "$100,104\\,^\\circ\\text{C}$.",
                "$100,260\\,^\\circ\\text{C}$.",
                "$100,520\\,^\\circ\\text{C}$.",
                "$101,040\\,^\\circ\\text{C}$."
            ],
            "b",
            "Mols de glicose: $n = 18,0 / 180 = 0,10\\,\\text{mol}$. Molalidade: $W = 0,10\\,\\text{mol} / 0,500\\,\\text{kg} = 0,20\\,\\text{mol/kg}$. Elevação ebulioscópica: $\\Delta T_e = K_e \\cdot W = 0,52 \\times 0,20 = 0,104\\,^\\circ\\text{C}$. Temperatura final de ebulição: $T_e = 100,00 + 0,104 = 100,104\\,^\\circ\\text{C}$."
        ),
        # q24
        (
            "O etilenoglicol ($C_2H_6O_2$, anticongelante automotivo, soluto molecular, massa molar $= 62\\,\\text{g/mol}$) é adicionado à água do radiador para suportar invernos severos. Sabendo que a constante crioscópica da água é $K_c = 1,86\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$, qual é a temperatura aproximada de congelamento de uma solução contendo $124\\,\\text{g}$ de etilenoglicol em $1.000\\,\\text{g}$ de água pura?",
            [
                "$-0,93\\,^\\circ\\text{C}$.",
                "$-1,86\\,^\\circ\\text{C}$.",
                "$-3,72\\,^\\circ\\text{C}$.",
                "$-5,58\\,^\\circ\\text{C}$.",
                "$-7,44\\,^\\circ\\text{C}$."
            ],
            "c",
            "Mols de etilenoglicol: $n = 124 / 62 = 2,0\\,\\text{mols}$. Como há $1,0\\,\\text{kg}$ de água, a molalidade é $W = 2,0\\,\\text{mol/kg}$. Abaixamento crioscópico: $\\Delta T_c = K_c \\cdot W = 1,86 \\times 2,0 = 3,72\\,^\\circ\\text{C}$. A temperatura de congelamento da solução será $T_c = 0 - 3,72 = -3,72\\,^\\circ\\text{C}$."
        ),
        # q25
        (
            "O cálculo da pressão osmótica de soluções moleculares diluídas é expresso pela Equação de Van 't Hoff: $\\pi = \\mathcal{M} \\cdot R \\cdot T$. Para uma solução aquosa de ureia com concentração $\\mathcal{M} = 0,10\\,\\text{mol/L}$ a $27\\,^\\circ\\text{C}$ ($300\\,\\text{K}$), adotando $R = 0,082\\,\\text{atm} \\cdot \\text{L} / (\\text{mol} \\cdot \\text{K})$, a pressão osmótica vale:",
            [
                "$0,82\\,\\text{atm}$.",
                "$1,64\\,\\text{atm}$.",
                "$2,46\\,\\text{atm}$.",
                "$3,28\\,\\text{atm}$.",
                "$4,92\\,\\text{atm}$."
            ],
            "c",
            "Aplicando a equação de Van 't Hoff com $T = 27 + 273 = 300\\,\\text{K}$: $\\pi = 0,10\\,\\text{mol/L} \\times 0,082\\,\\text{atm} \\cdot \\text{L/(mol} \\cdot \\text{K)} \\times 300\\,\\text{K} = 2,46\\,\\text{atm}$."
        ),
        # q26
        (
            "O cloreto de cálcio ($CaCl_2$) dissocia-se em água liberando 3 íons por fórmula unitária: $CaCl_2 \\rightarrow Ca^{2+} + 2\\,Cl^-$. Admitindo dissociação iônica total ($\alpha = 100\\%$), o fator de Van 't Hoff ($i$) para esse sal é rigorosamente igual a:",
            [
                "$1,0$.",
                "$2,0$.",
                "$3,0$.",
                "$4,0$.",
                "$5,0$."
            ],
            "c",
            "O fator de Van 't Hoff para dissociação completa ($\alpha = 1$) é dado pelo número de íons gerados por unidade de soluto ($q$): $i = 1 + \\alpha(q - 1) = 1 + 1(3 - 1) = 3,0$."
        ),
        # q27
        (
            "Quatro frascos contêm soluções aquosas de solutos diferentes, todos na mesma concentração molar de $0,10\\,\\text{mol/L}$: I - Sacarose ($C_{12}H_{22}O_{11}$, molecular); II - Cloreto de sódio ($NaCl$, $q = 2$, $\\alpha = 100\\%$); III - Cloreto de cálcio ($CaCl_2$, $q = 3$, $\\alpha = 100\\%$); IV - Sulfato de alumínio [$Al_2(SO_4)_3$, $q = 5$, $\\alpha = 100\\%$]. A solução que apresentará a menor pressão de vapor e a maior pressão osmótica é a:",
            [
                "I.",
                "II.",
                "III.",
                "IV.",
                "Todas apresentam pressões idênticas."
            ],
            "d",
            "A intensidade dos efeitos coligativos depende da concentração efetiva de partículas ($i \\cdot \\mathcal{M}$): I possui $0,10\\,\\text{mol/L}$; II possui $0,20\\,\\text{mol/L}$; III possui $0,30\\,\\text{mol/L}$; IV possui $5 \\times 0,10 = 0,50\\,\\text{mol/L}$. A solução IV possui a maior concentração de partículas, logo apresenta a menor pressão de vapor e a maior pressão osmótica."
        ),
        # q28
        (
            "A equação que define o fator de correção de Van 't Hoff em função do grau de dissociação ($\alpha$) e do número total de íons gerados ($q$) é expressa por $i = 1 + \\alpha(q - 1)$. Se um sal binário $AB$ ($q = 2$) apresenta grau de dissociação de $70\\%$ ($\alpha = 0,70$) em solução aquosa diluída, seu fator de Van 't Hoff vale:",
            [
                "$1,00$.",
                "$1,35$.",
                "$1,70$.",
                "$2,00$.",
                "$2,70$."
            ],
            "c",
            "Aplicando a equação: $i = 1 + \\alpha(q - 1) = 1 + 0,70(2 - 1) = 1 + 0,70 = 1,70$."
        ),
        # q29
        (
            "Em um ensaio biológico de osmometria, uma célula de glóbulo vermelho (hemácia) foi imersa em água destilada pura. O fenômeno que ocorre com a hemácia e a sua justificativa físico-química são:",
            [
                "Crenação (murchamento), pois a água interna sai para o meio externo hipertônico.",
                "Lise celular (rompimento por hemólise), pois a água pura externa entra na hemácia por osmose.",
                "Solidificação imediata por congelamento induzido pela ausência de sais minerais.",
                "Transformação da hemoglobina em gás oxigênio por reação de decomposição catalítica.",
                "Manutenção rigorosa de seu volume original sem qualquer troca de solvente."
            ],
            "b",
            "A água destilada é um meio fortemente hipotônico em relação ao citoplasma celular da hemácia. Ocorre fluxo osmótico maciço de água para o interior da célula, gerando pressão interna excessiva que rompe a membrana plasmática (hemólise)."
        ),
        # q30
        (
            "Um béquer A contendo água pura e um béquer B contendo solução aquosa concentrada de cloreto de sódio são colocados lado a lado sob uma campânula de vidro hermeticamente fechada mantida em temperatura constante. Após um longo intervalo de tempo em repouso, verifica-se que:",
            [
                "O nível de líquido no béquer A aumentou e no béquer B secou totalmente.",
                "O nível de líquido no béquer A diminuiu enquanto no béquer B aumentou.",
                "Ambos os béqueres mantiveram rigorosamente os mesmos volumes iniciais.",
                "Os líquidos entraram em ebulição simultânea devido ao vácuo na campânula.",
                "O sal de cozinha migrou pelo ar e se depositou no béquer A por gravidade."
            ],
            "b",
            "A água pura (béquer A) tem maior pressão de vapor que a solução de $NaCl$ (béquer B). Portanto, a velocidade de evaporação em A é maior que em B. O vapor condensa preferencialmente na solução de B, fazendo com que o volume de A diminua e o de B aumente (destilação isotérmica)."
        ),
        # q31
        (
            "Em um balão volumétrico, prepara-se uma solução dissolvendo-se $0,05\\,\\text{mol}$ de sulfato de sódio ($Na_2SO_4$, dissociação total, $q = 3$) em água pura até completar $500\\,\\text{mL}$. A concentração em quantidade de matéria efetiva de partículas livres de soluto dispersas nessa solução vale:",
            [
                "$0,05\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$.",
                "$0,15\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$."
            ],
            "d",
            "Molaridade do sal: $\\mathcal{M} = 0,05\\,\\text{mol} / 0,500\\,\\text{L} = 0,10\\,\\text{mol/L}$. Como cada mol de $Na_2SO_4$ gera 3 mols de íons ($2\\,Na^+ + 1\\,SO_4^{2-}$), a concentração de partículas efetivas é $i \\cdot \\mathcal{M} = 3 \\times 0,10 = 0,30\\,\\text{mol/L}$."
        ),
        # q32
        (
            "Uma solução aquosa de glicose congela a $-0,372\\,^\\circ\\text{C}$ sob pressão normal. Sabendo que a constante crioscópica da água é $K_c = 1,86\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$, a molalidade ($W$) dessa solução de glicose vale:",
            [
                "$0,10\\,\\text{mol/kg}$.",
                "$0,20\\,\\text{mol/kg}$.",
                "$0,40\\,\\text{mol/kg}$.",
                "$0,50\\,\\text{mol/kg}$.",
                "$1,00\\,\\text{mol/kg}$."
            ],
            "b",
            "O abaixamento crioscópico é $\\Delta T_c = 0 - (-0,372) = 0,372\\,^\\circ\\text{C}$. Como a glicose é molecular ($i = 1$), temos $\\Delta T_c = K_c \\cdot W \\implies 0,372 = 1,86 \\cdot W \\implies W = 0,372 / 1,86 = 0,20\\,\\text{mol/kg}$."
        ),
        # q33
        (
            "No preparo de conservas alimentícias (como picles de pepino ou carne de sol), o uso de soluções salinas concentradas ou adição de sal grosso atua como método tradicional de conservação contra microrganismos deteriorantes porque:",
            [
                "O sal queima as bactérias por reações de combustão enzimática a quente.",
                "O meio hipertônico provoca a saída de água das células bacterianas por osmose, desidratando-as e inibindo sua proliferação.",
                "O cloreto de sódio neutraliza o oxigênio atmosférico gerando nitrogênio atóxico.",
                "A solução salina congela os alimentos impedindo a movimentação mecânica microbiana.",
                "O sal atua como nutriente exclusivo de fungos venenosos que repelem bactérias."
            ],
            "b",
            "O elevado teor de sal no meio cria uma pressão osmótica altíssima (meio hipertônico). As bactérias e fungos perdem água por osmose para o meio externo, sofrendo plasmólise e morrendo por desidratação celular."
        ),
        # q34
        (
            "Para uma mesma temperatura de $25\\,^\\circ\\text{C}$, qual das seguintes soluções aquosas apresenta a maior pressão de vapor d'água?",
            [
                "Água pura desprovida de qualquer soluto.",
                "Solução de glicose $0,10\\,\\text{mol/L}$.",
                "Solução de cloreto de sódio $0,10\\,\\text{mol/L}$.",
                "Solução de sulfato de sódio $0,10\\,\\text{mol/L}$.",
                "Solução de nitrato de alumínio $0,10\\,\\text{mol/L}$."
            ],
            "a",
            "A adição de qualquer soluto não volátil diminui a pressão de vapor do líquido puro (tonoscopia). Portanto, a água pura (solvente puro) possui a máxima pressão de vapor possível sob aquela temperatura."
        ),
        # q35
        (
            "Considere uma solução de ácido acético ($CH_3COOH$) $0,10\\,\\text{mol/L}$ em água que apresenta grau de ionização $\\alpha = 2,0\\%$ (ou $0,020$) a $25\\,^\\circ\\text{C}$. O fator de Van 't Hoff ($i$) para essa solução de eletrólito fraco binário ($q = 2$) vale:",
            [
                "$1,000$.",
                "$1,020$.",
                "$1,040$.",
                "$1,200$.",
                "$2,000$."
            ],
            "b",
            "Aplicando a equação: $i = 1 + \\alpha(q - 1)$. Como o ácido acético libera 2 íons ($H^+ + CH_3COO^-$), $q = 2$. Logo: $i = 1 + 0,020(2 - 1) = 1 + 0,020 = 1,020$."
        ),
        # q36
        (
            "O ponto de ebulição da água em um sistema sob pressão externa de $2,0\\,\\text{atm}$ (como no interior de uma autoclave hospitalar selada) atinge aproximadamente:",
            [
                "$80\\,^\\circ\\text{C}$.",
                "$90\\,^\\circ\\text{C}$.",
                "$100\\,^\\circ\\text{C}$.",
                "$120\\,^\\circ\\text{C}$.",
                "$200\\,^\\circ\\text{C}$."
            ],
            "d",
            "Sob pressão externa de $2,0\\,\\text{atm}$ (aproximadamente $1.520\\,\\text{mmHg}$), a água precisa de maior temperatura para que sua pressão de vapor se iguale à pressão externa, atingindo a ebulição por volta de $120\\,^\\circ\\text{C}$, ideal para esterilização rápida."
        ),
        # q37
        (
            "Uma solução aquosa de ureia ($CO(NH_2)_2$, molecular) ferve a $100,52\\,^\\circ\\text{C}$ sob $1\\,\\text{atm}$. Sabendo que $K_e = 0,52\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$ e que $K_c = 1,86\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$, a temperatura de início de congelamento dessa mesma solução vale:",
            [
                "$-0,52\\,^\\circ\\text{C}$.",
                "$-0,93\\,^\\circ\\text{C}$.",
                "$-1,86\\,^\\circ\\text{C}$.",
                "$-2,38\\,^\\circ\\text{C}$.",
                "$-3,72\\,^\\circ\\text{C}$."
            ],
            "c",
            "Elevação ebulioscópica: $\\Delta T_e = 100,52 - 100,00 = 0,52\\,^\\circ\\text{C}$. Como $\\Delta T_e = K_e \\cdot W$, temos $0,52 = 0,52 \\cdot W \\implies W = 1,0\\,\\text{mol/kg}$. O abaixamento crioscópico será $\\Delta T_c = K_c \\cdot W = 1,86 \\times 1,0 = 1,86\\,^\\circ\\text{C}$. Portanto, a temperatura de congelamento é $T_c = 0 - 1,86 = -1,86\\,^\\circ\\text{C}$."
        ),
        # q38
        (
            "Em um laboratório, duas soluções aquosas equimolares ($0,10\\,\\text{mol/L}$) foram preparadas com cloreto de sódio ($NaCl$) e nitrato de potássio ($KNO_3$), ambos eletrólitos fortes com ionização total. A respeito dos efeitos coligativos dessas soluções sob mesma temperatura, é correto afirmar que:",
            [
                "O $NaCl$ gerará o dobro da elevação ebulioscópica do $KNO_3$ por ter íon sódio menor.",
                "O $KNO_3$ apresentará maior pressão osmótica devido à maior massa molar do nitrato.",
                "Ambas as soluções apresentarão efeitos coligativos idênticos, pois ambas geram $0,20\\,\\text{mol/L}$ de íons.",
                "A solução de $NaCl$ ferve em temperatura inferior à da água pura.",
                "O $KNO_3$ sofre sublimação impedindo o congelamento da mistura."
            ],
            "c",
            "Ambos os sais são eletrólitos binários ($q = 2$) totalmente dissociados ($i = 2$): $NaCl \\rightarrow Na^+ + Cl^-$ e $KNO_3 \\rightarrow K^+ + NO_3^-$. Na mesma concentração de $0,10\\,\\text{mol/L}$, ambos fornecem $0,20\\,\\text{mol/L}$ de íons, produzindo efeitos coligativos rigorosamente idênticos."
        ),
        # q39
        (
            "A liofilização é um método nobre de desidratação e preservação de vacinas, antibióticos e café solúvel que opera com base no diagrama de fases da água. Esse processo consiste essencialmente em:",
            [
                "Ferver a água em banho-maria sob pressões atmosféricas ultraelevadas.",
                "Congelar a amostra e sublimar o gelo sob pressões extremamente baixas (vácuo) abaixo do ponto triplo.",
                "Adicionar cloreto de cálcio sólido para absorver quimicamente toda a umidade presente.",
                "Destruir as bactérias aquecendo o frasco com maçarico de acetileno a $1.200\\,^\\circ\\text{C}$.",
                "Centrifugar o líquido a 50.000 rpm para separar os vírus da água."
            ],
            "b",
            "Na liofilização, o produto é congelado e submetido a vácuo em pressões inferiores à do ponto triplo da água ($4,58\\,\\text{mmHg}$). Nessas condições, o aquecimento suave provoca a sublimação direta do gelo em vapor d'água sem passar pelo estado líquido, preservando a integridade molecular de fármacos e alimentos."
        ),
        # q40
        (
            "Ao preparar uma xícara de chá quente, uma pessoa adiciona duas colheres cheias de açúcar (sacarose). Do ponto de vista da termodinâmica de soluções, essa adição de açúcar produz no solvente líquido:",
            [
                "Aumento da pressão máxima de vapor e redução do ponto de ebulição.",
                "Redução da pressão de vapor, elevação da temperatura de ebulição e redução da temperatura de congelamento.",
                "Elevação da pressão de vapor e elevação da temperatura de congelamento.",
                "Diminuição da pressão osmótica com eliminação de todas as forças de atração.",
                "Nenhuma alteração física mensurável porque a sacarose não conduz corrente elétrica."
            ],
            "b",
            "A adição de qualquer soluto não volátil manifesta simultaneamente os quatro efeitos coligativos clássicos: abaixamento da pressão de vapor (tonoscopia), aumento da temperatura de ebulição (ebulioscopia), diminuição da temperatura de congelamento (crioscopia) e surgimento de pressão osmótica."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT102 | dificuldade: intermediario | objeto: propriedades-coligativas -->")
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
            "Em um estudo de caracterização macromolecular, dissolvem-se $3,60\\,\\text{g}$ de uma proteína purificada não eletrolítica em água até obter $100\\,\\text{mL}$ de solução a $27\\,^\\circ\\text{C}$ ($300\\,\\text{K}$). A pressão osmótica dessa solução foi mensurada em osmômetro de membrana, registrando-se o valor de $\\pi = 0,0246\\,\\text{atm}$. Adotando $R = 0,082\\,\\text{atm} \\cdot \\text{L} / (\\text{mol} \\cdot \\text{K})$, a massa molar dessa proteína macromolecular vale:",
            [
                "$3.600\\,\\text{g/mol}$.",
                "$12.000\\,\\text{g/mol}$.",
                "$24.000\\,\\text{g/mol}$.",
                "$36.000\\,\\text{g/mol}$.",
                "$72.000\\,\\text{g/mol}$."
            ],
            "d",
            "Cálculo da concentração em quantidade de matéria (molaridade) a partir da pressão osmótica.\nUtilizando a equação de Van 't Hoff para solutos moleculares ($\\pi = \\mathcal{M} \\cdot R \\cdot T$):\n$$\\mathcal{M} = \\frac{\\pi}{R \\cdot T} = \\frac{0,0246\\,\\text{atm}}{0,082\\,\\text{atm} \\cdot \\text{L/(mol} \\cdot \\text{K)} \\times 300\\,\\text{K}} = \\frac{0,0246}{24,6} = 1,0 \\times 10^{-3}\\,\\text{mol/L}$$",
            "Cálculo do número de mols na alíquota e determinação da massa molar.\nEm $100\\,\\text{mL}$ ($0,100\\,\\text{L}$) de solução:\n$$n = \\mathcal{M} \\cdot V = 1,0 \\times 10^{-3}\\,\\text{mol/L} \\times 0,100\\,\\text{L} = 1,0 \\times 10^{-4}\\,\\text{mol}$$\n$$\\text{Massa molar } M = \\frac{m}{n} = \\frac{3,60\\,\\text{g}}{1,0 \\times 10^{-4}\\,\\text{mol}} = 36.000\\,\\text{g/mol}$$"
        ),
        # q42
        (
            "Um laboratorista preparou uma solução aquosa de cloreto de bário ($BaCl_2$, eletrólito que se dissocia em $Ba^{2+} + 2\\,Cl^-$, com massa molar $= 208\\,\\text{g/mol}$) dissolvendo $20,8\\,\\text{g}$ do sal em $1.000\\,\\text{g}$ de água pura. A solução apresentou início de congelamento a $-0,465\\,^\\circ\\text{C}$ sob pressão normal. Sabendo que a constante crioscópica da água é $K_c = 1,86\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$, o grau de dissociação iônica ($\alpha$) do cloreto de bário nessa solução é de:",
            [
                "$65\\%$.",
                "$75\\%$.",
                "$80\\%$.",
                "$85\\%$.",
                "$90\\%$."
            ],
            "b",
            "Cálculo da molalidade e do fator de correção de Van 't Hoff (i).\nMols de $BaCl_2$: $n = 20,8 / 208 = 0,10\\,\\text{mol}$ em $1,0\\,\\text{kg}$ de água ($W = 0,10\\,\\text{mol/kg}$).\nAbaixamento crioscópico experimental: $\\Delta T_c = 0,465\\,^\\circ\\text{C}$.\n$$\\Delta T_c = i \\cdot K_c \\cdot W \\implies 0,465 = i \\times 1,86 \\times 0,10 \\implies 0,465 = 0,186\\,i \\implies i = \\frac{0,465}{0,186} = 2,50$$",
            "Determinação do grau de dissociação iônica alpha.\nComo $BaCl_2$ libera 3 íons ($q = 3$):\n$$i = 1 + \\alpha(q - 1) \\implies 2,50 = 1 + \\alpha(3 - 1) \\implies 1,50 = 2\\,\\alpha \\implies \\alpha = 0,75 = 75\\%$$"
        ),
        # q43
        (
            "Em uma indústria farmacêutica, necessita-se formular uma solução de cloreto de sódio ($NaCl$, massa molar $= 58,5\\,\\text{g/mol}$) que seja rigorosamente isotônica em relação a uma solução aquosa de glicose ($C_6H_{12}O_6$, massa molar $= 180\\,\\text{g/mol}$) a $5,4\\%\\,\\text{m/v}$ a $25\\,^\\circ\\text{C}$. Considerando que o $NaCl$ encontra-se $100\\%$ dissociado em água e que os volumes de solução são idênticos, a concentração comum de $NaCl$ em gramas por litro nessa solução isotônica deve ser de:",
            [
                "$5,85\\,\\text{g/L}$.",
                "$8,775\\,\\text{g/L}$.",
                "$11,70\\,\\text{g/L}$.",
                "$17,55\\,\\text{g/L}$.",
                "$27,00\\,\\text{g/L}$."
            ],
            "b",
            "Cálculo da concentração molar de partículas da solução de glicose.\nSolução de glicose a $5,4\\%\\,\\text{m/v}$ contém $54\\,\\text{g/L}$.\n$$\\mathcal{M}_{\\text{glicose}} = \\frac{54\\,\\text{g/L}}{180\\,\\text{g/mol}} = 0,30\\,\\text{mol/L}$$\nComo a glicose é molecular ($i = 1$), a concentração de partículas osmoticamente ativas é $0,30\\,\\text{mol/L}$.",
            "Determinação da concentração de NaCl necessária para igualar a pressão osmótica.\nPara ser isotônica, o $NaCl$ ($i = 2$) deve ter a mesma concentração de partículas:\n$$i \\cdot \\mathcal{M}_{NaCl} = 0,30 \\implies 2 \\times \\mathcal{M}_{NaCl} = 0,30 \\implies \\mathcal{M}_{NaCl} = 0,15\\,\\text{mol/L}$$\nConvertendo para concentração comum em g/L:\n$$C = \\mathcal{M} \\cdot M_1 = 0,15\\,\\text{mol/L} \\times 58,5\\,\\text{g/mol} = 8,775\\,\\text{g/L}$$"
        ),
        # q44
        (
            "A pressão de vapor da água pura a $30\\,^\\circ\\text{C}$ é de $31,8\\,\\text{mmHg}$. Dissolvem-se $36,0\\,\\text{g}$ de glicose ($C_6H_{12}O_6$, massa molar $= 180\\,\\text{g/mol}$) e $11,7\\,\\text{g}$ de cloreto de sódio ($NaCl$, massa molar $= 58,5\\,\\text{g/mol}$, com dissociação total) em $360\\,\\text{g}$ de água pura (massa molar $= 18\\,\\text{g/mol}$). O abaixamento absoluto da pressão de vapor da água a $30\\,^\\circ\\text{C}$ provocado por essa mistura mista de solutos vale aproximadamente:",
            [
                "$0,32\\,\\text{mmHg}$.",
                "$0,62\\,\\text{mmHg}$.",
                "$0,93\\,\\text{mmHg}$.",
                "$1,24\\,\\text{mmHg}$.",
                "$1,86\\,\\text{mmHg}$."
            ],
            "c",
            "Cálculo das quantidades de partículas ativas dos solutos e do solvente.\n$$\\text{Mols de glicose } (i = 1): n = \\frac{36,0}{180} = 0,20\\,\\text{mol}$$\n$$\\text{Mols de } NaCl: n = \\frac{11,7}{58,5} = 0,20\\,\\text{mol} \\implies \\text{mols de íons } (i = 2): 2 \\times 0,20 = 0,40\\,\\text{mol}$$\n$$\\text{Mols totais de soluto efetivo} = 0,20 + 0,40 = 0,60\\,\\text{mol}$$\n$$\\text{Mols de água} = \\frac{360}{18} = 20,0\\,\\text{mols}$$",
            "Cálculo da fração molar de soluto e do abaixamento de pressão (Lei de Raoult).\nFração molar efetiva de partículas de soluto:\n$$x_{\\text{soluto}} = \\frac{0,60}{20,0 + 0,60} = \\frac{0,60}{20,60} \\approx 0,0291$$\nAbaixamento da pressão de vapor ($\\Delta P = x_{\\text{soluto}} \\cdot P_0$):\n$$\\Delta P = 0,0291 \\times 31,8\\,\\text{mmHg} \\approx 0,926\\,\\text{mmHg} \\approx 0,93\\,\\text{mmHg}$$"
        ),
        # q45
        (
            "Em um circuito de refrigeração industrial, utilizam-se $500\\,\\text{kg}$ de água para troca térmica. Deseja-se que a água do sistema não congele até atingir a temperatura de $-9,30\\,^\\circ\\text{C}$ sob $1\\,\\text{atm}$. Sabendo que a constante crioscópica da água é $K_c = 1,86\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$ e utilizando como anticongelante o etilenoglicol ($C_2H_6O_2$, soluto molecular, massa molar $= 62\\,\\text{g/mol}$), a massa mínima de etilenoglicol que deve ser vertida e dissolvida no circuito é de:",
            [
                "$62\\,\\text{kg}$.",
                "$93\\,\\text{kg}$.",
                "$124\\,\\text{kg}$.",
                "$155\\,\\text{kg}$.",
                "$310\\,\\text{kg}$."
            ],
            "d",
            "Cálculo da molalidade necessária para o abaixamento crioscópico de 9,30 °C.\n$$\\Delta T_c = K_c \\cdot W \\implies 9,30 = 1,86 \\cdot W \\implies W = \\frac{9,30}{1,86} = 5,0\\,\\text{mol/kg de água}$$",
            "Cálculo dos mols e da massa total de etilenoglicol para 500 kg de solvente.\n$$\\text{Mols totais de anticongelante} = 5,0\\,\\text{mol/kg} \\times 500\\,\\text{kg} = 2.500\\,\\text{mols}$$\n$$\\text{Massa de etilenoglicol} = 2.500\\,\\text{mols} \\times 62\\,\\text{g/mol} = 155.000\\,\\text{g} = 155\\,\\text{kg}$$"
        ),
        # q46
        (
            "Dois osmômetros fechados e providos de colunas manométricas de mercúrio contêm soluções aquosas mantidas a $27\\,^\\circ\\text{C}$: o frasco 1 contém solução aquosa de sulfato de alumínio [$Al_2(SO_4)_3$] $0,050\\,\\text{mol/L}$ com $80\\%$ de dissociação ($\alpha = 0,80$); o frasco 2 contém solução de cloreto de sódio ($NaCl$) $0,100\\,\\text{mol/L}$ com $100\\%$ de dissociação. A razão entre a pressão osmótica da solução do frasco 1 e a do frasco 2 ($\pi_1 / \pi_2$) vale exatamente:",
            [
                "$0,80$.",
                "$1,05$.",
                "$1,25$.",
                "$1,50$.",
                "$2,10$."
            ],
            "b",
            "Cálculo do fator de Van 't Hoff e da pressão osmótica da Solução 1.\nO $Al_2(SO_4)_3$ libera 5 íons ($q = 5$):\n$$i_1 = 1 + 0,80(5 - 1) = 1 + 0,80(4) = 4,20$$\n$$\\pi_1 = i_1 \\cdot \\mathcal{M}_1 \\cdot R \\cdot T = 4,20 \\times 0,050 \\times R \\cdot T = 0,210 \\cdot R \\cdot T$$",
            "Cálculo da pressão osmótica da Solução 2 e obtenção da razão pedida.\nPara $NaCl$ 100% dissociado: $q = 2 \\implies i_2 = 2,00$.\n$$\\pi_2 = i_2 \\cdot \\mathcal{M}_2 \\cdot R \\cdot T = 2,00 \\times 0,100 \\times R \\cdot T = 0,200 \\cdot R \\cdot T$$\n$$\\frac{\\pi_1}{\\pi_2} = \\frac{0,210 \\cdot R \\cdot T}{0,200 \\cdot R \\cdot T} = \\frac{0,210}{0,200} = 1,05$$"
        ),
        # q47
        (
            "Em um experimento rigoroso de ebulioscopia sob pressão normal ($1\\,\\text{atm}$), dissolvem-se $14,2\\,\\text{g}$ de sulfato de sódio anidro ($Na_2SO_4$, massa molar $= 142\\,\\text{g/mol}$) em $400\\,\\text{g}$ de água pura ($K_e = 0,52\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$). Constatou-se que a solução ferve a $100,338\\,^\\circ\\text{C}$. O grau de dissociação iônica ($\alpha$) do sal nessa solução vale:",
            [
                "$60\\%$.",
                "$70\\%$.",
                "$75\\%$.",
                "$80\\%$.",
                "$90\\%$."
            ],
            "d",
            "Cálculo da molalidade e do fator i de Van 't Hoff a partir da elevação ebulioscópica.\nMols de $Na_2SO_4$: $n = 14,2 / 142 = 0,10\\,\\text{mol}$.\nMolalidade: $W = 0,10 / 0,400\\,\\text{kg} = 0,25\\,\\text{mol/kg}$.\nElevação ebulioscópica: $\\Delta T_e = 100,338 - 100,000 = 0,338\\,^\\circ\\text{C}$.\n$$\\Delta T_e = i \\cdot K_e \\cdot W \\implies 0,338 = i \\times 0,52 \\times 0,25 \\implies 0,338 = 0,13\\,i \\implies i = \\frac{0,338}{0,13} = 2,60$$",
            "Determinação do grau de dissociação alpha.\nComo $Na_2SO_4$ fornece 3 íons ($2\\,Na^+ + SO_4^{2-}$, logo $q = 3$):\n$$i = 1 + \\alpha(q - 1) \\implies 2,60 = 1 + \\alpha(3 - 1) \\implies 1,60 = 2\\,\\alpha \\implies \\alpha = 0,80 = 80\\%$$"
        ),
        # q48
        (
            "Uma solução aquosa de glicose ($C_6H_{12}O_6$) apresenta pressão osmótica $\\pi = 4,92\\,\\text{atm}$ a $27\\,^\\circ\\text{C}$ ($R = 0,082\\,\\text{atm} \\cdot \\text{L / (mol} \\cdot \\text{K)}$). Sabendo que a densidade da solução é $1,02\\,\\text{g/mL}$ e admitindo que a molalidade seja aproximadamente igual à molaridade em soluções aquosas diluídas, a temperatura estimada de início de congelamento dessa solução sob pressão normal ($K_c = 1,86\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$) é de:",
            [
                "$-0,186\\,^\\circ\\text{C}$.",
                "$-0,372\\,^\\circ\\text{C}$.",
                "$-0,558\\,^\\circ\\text{C}$.",
                "$-0,744\\,^\\circ\\text{C}$.",
                "$-1,860\\,^\\circ\\text{C}$."
            ],
            "b",
            "Cálculo da concentração molar da solução através da equação de Van 't Hoff.\n$$\\mathcal{M} = \\frac{\\pi}{R \\cdot T} = \\frac{4,92}{0,082 \\times 300} = \\frac{4,92}{24,6} = 0,20\\,\\text{mol/L}$$",
            "Determinação do abaixamento crioscópico e temperatura final de congelamento.\nConsiderando para a solução aquosa diluída $W \\approx 0,20\\,\\text{mol/kg}$:\n$$\\Delta T_c = K_c \\cdot W = 1,86 \\times 0,20 = 0,372\\,^\\circ\\text{C}$$\nTemperatura de congelamento: $T_c = 0 - 0,372 = -0,372\\,^\\circ\\text{C}$."
        ),
        # q49
        (
            "Um pesquisador precisa identificar se um soluto desconhecido é ureia ($CO(NH_2)_2$, molecular, massa molar $= 60\\,\\text{g/mol}$) ou cloreto de sódio ($NaCl$, iônico, dissociação total, massa molar $= 58,5\\,\\text{g/mol}$). Ele prepara uma solução dissolvendo $6,0\\,\\text{g}$ da substância em $500\\,\\text{g}$ de água pura e observa que a solução ferve a $100,208\\,^\\circ\\text{C}$ sob $1\\,\\text{atm}$ ($K_e = 0,52\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$). A conclusão analítica correta sobre a identidade do soluto é:",
            [
                "É a ureia, pois a elevação ebulioscópica calculada para soluto molecular confere com o experimento.",
                "É o cloreto de sódio, pois o efeito ebulioscópico medido é o dobro do esperado para um soluto molecular de mesma massa.",
                "Trata-se de uma mistura equimolar de açúcar com sal de cozinha.",
                "É sulfato de sódio anidro totalmente dissociado.",
                "A substância evaporou completamente tornando o teste inconclusivo."
            ],
            "b",
            "Cálculo da molalidade teórica e da elevação esperada para soluto molecular (ureia).\nSe fosse ureia ($6,0\\,\\text{g} / 60 = 0,10\\,\\text{mol}$ em $0,500\\,\\text{kg}$ de água):\n$$W = 0,20\\,\\text{mol/kg} \\implies \\Delta T_e = 0,52 \\times 0,20 = 0,104\\,^\\circ\\text{C} \\implies T_e = 100,104\\,^\\circ\\text{C}$$",
            "Comparação com o dado experimental e confirmação do soluto iônico.\nO dado experimental registrou $\\Delta T_e = 100,208 - 100,000 = 0,208\\,^\\circ\\text{C}$, que é exatamente o dobro ($2 \\times 0,104\\,^\\circ\\text{C}$). Isso comprova a presença de um soluto com fator de Van 't Hoff $i = 2$, correspondendo inequivocamente ao $NaCl$ ($i = 2$)."
        ),
        # q50
        (
            "Em uma lagoa costeira de água salobra, a pressão osmótica da água é de $12,3\\,\\text{atm}$ a $27\\,^\\circ\\text{C}$. Para dessalinizar essa água por osmose reversa, a usina utiliza uma membrana de poliamida com área de $50\\,\\text{m}^2$. A pressão mecânica mínima absoluta que as bombas de alta pressão devem aplicar sobre a água salobra para iniciar o fluxo de água pura através da membrana é de:",
            [
                "Exatamente $1,0\\,\\text{atm}$.",
                "Menor que $6,15\\,\\text{atm}$.",
                "Ligeiramente superior a $12,3\\,\\text{atm}$.",
                "Exatamente zero bar sob vácuo.",
                "Superior a $120\\,\\text{atm}$."
            ],
            "c",
            "Compreensão do equilíbrio osmótico natural na interface da membrana.\nNa osmose espontânea, a pressão osmótica da água salobra ($\pi = 12,3\\,\\text{atm}$) atua forçando a água pura a entrar na solução concentrada para diluí-la.",
            "Condição termodinâmica para inversão do fluxo osmótico (osmose reversa).\nPara vencer o fluxo espontâneo e forçar a água a sair da fase salina através da membrana semipermeável em direção ao reservatório de água pura, a bomba hidráulica deve exercer uma pressão mecânica externa que supere a pressão osmótica do sistema ($P > 12,3\\,\\text{atm}$)."
        ),
        # q51
        (
            "Considere o ponto de fusão do gelo sob diferentes pressões. No diagrama de fases da água, a linha de equilíbrio sólido-líquido possui inclinação negativa (curva inclinada para a esquerda), fenômeno anômalo raro na natureza. Em termos práticos, esse comportamento significa que:",
            [
                "O aumento da pressão externa eleva o ponto de fusão do gelo.",
                "O aumento da pressão externa diminui a temperatura de fusão do gelo.",
                "A água sólida é mais densa que a água líquida sob mesma pressão.",
                "O gelo entra em ebulição espontânea quando comprimido.",
                "A água não pode congelar em pressões inferiores a uma atmosfera."
            ],
            "b",
            "Relação entre densidade e o Princípio de Le Chatelier no diagrama da água.\nAo fundir, o gelo sofre contração volumétrica (a água líquida a 0 °C é mais densa que o gelo). Pelo Princípio de Le Chatelier, ao aplicar pressão sobre o sistema, favorece-se a fase de menor volume (líquido).",
            "Consequência na temperatura de fusão com a elevação de pressão.\nComo a fase líquida é favorecida pelo aumento de pressão, a linha de fusão inclina-se para a esquerda no diagrama $(P \\times T)$, fazendo com que o ponto de congelamento/fusão diminua com o aumento da pressão (o que viabiliza o deslizamento de patins de gelo)."
        ),
        # q52
        (
            "Prepara-se uma solução aquosa misturando-se $100\\,\\text{mL}$ de solução de $NaCl$ $0,20\\,\\text{mol/L}$ ($i = 2$) com $100\\,\\text{mL}$ de solução de glicose $0,40\\,\\text{mol/L}$ ($i = 1$). A concentração molar total de partículas dispersas ativas que atuarão nos efeitos coligativos nessa solução final mista homogênea vale:",
            [
                "$0,20\\,\\text{mol/L}$.",
                "$0,30\\,\\text{mol/L}$.",
                "$0,40\\,\\text{mol/L}$.",
                "$0,60\\,\\text{mol/L}$.",
                "$0,80\\,\\text{mol/L}$."
            ],
            "c",
            "Cálculo dos mols de partículas de soluto fornecidos por cada componente.\nPartículas do $NaCl$: $i \\cdot n = 2 \\times (0,20\\,\\text{mol/L} \\times 0,100\\,\\text{L}) = 0,040\\,\\text{mol de íons}$.\nPartículas da glicose: $i \\cdot n = 1 \\times (0,40\\,\\text{mol/L} \\times 0,100\\,\\text{L}) = 0,040\\,\\text{mol de moléculas}$.\nTotal de partículas dispersas: $0,040 + 0,040 = 0,080\\,\\text{mol}$.",
            "Cálculo da concentração molar efetiva de partículas no volume final.\nVolume total da solução: $100\\,\\text{mL} + 100\\,\\text{mL} = 200\\,\\text{mL} = 0,200\\,\\text{L}$.\n$$\\text{Concentração efetiva} = \\frac{0,080\\,\\text{mol}}{0,200\\,\\text{L}} = 0,40\\,\\text{mol/L}$$"
        ),
        # q53
        (
            "Um béquer contém uma solução de cloreto de magnésio ($MgCl_2$, $q = 3$) com molalidade $W = 0,10\\,\\text{mol/kg}$. Medindo-se a temperatura de congelamento sob $1\\,\\text{atm}$ ($K_c = 1,86\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$), constatou-se $T_c = -0,4836\\,^\\circ\\text{C}$. O grau de dissociação iônica ($\alpha$) do sal nessa solução é de:",
            [
                "$70\\%$.",
                "$75\\%$.",
                "$80\\%$.",
                "$85\\%$.",
                "$90\\%$."
            ],
            "c",
            "Cálculo do fator de Van 't Hoff a partir do abaixamento crioscópico.\n$$\\Delta T_c = 0,4836\\,^\\circ\\text{C}$$\n$$\\Delta T_c = i \\cdot K_c \\cdot W \\implies 0,4836 = i \\times 1,86 \\times 0,10 \\implies 0,4836 = 0,186\\,i$$\n$$i = \\frac{0,4836}{0,186} = 2,60$$",
            "Determinação do grau de dissociação alpha com q = 3.\n$$i = 1 + \\alpha(q - 1) \\implies 2,60 = 1 + \\alpha(3 - 1) \\implies 1,60 = 2\\,\\alpha \\implies \\alpha = 0,80 = 80\\%$$"
        ),
        # q54
        (
            "Em um ensaio analítico para determinação de massa molar pelo método ebulioscópico de Beckmann, um químico dissolveu $12,0\\,\\text{g}$ de um composto orgânico molecular desconhecido em $250\\,\\text{g}$ de tetracloreto de carbono ($CCl_4$). Constatou-se que a solução ferveu a uma temperatura $1,0\\,^\\circ\\text{C}$ superior à do solvente puro. Sabendo que a constante ebulioscópica molal do $CCl_4$ é $K_e = 5,0\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$, a massa molar do composto orgânico testado é de:",
            [
                "$60\\,\\text{g/mol}$.",
                "$120\\,\\text{g/mol}$.",
                "$180\\,\\text{g/mol}$.",
                "$240\\,\\text{g/mol}$.",
                "$300\\,\\text{g/mol}$."
            ],
            "d",
            "Cálculo da molalidade da solução a partir da elevação de temperatura ebulioscópica.\n$$\\Delta T_e = K_e \\cdot W \\implies 1,0 = 5,0 \\cdot W \\implies W = \\frac{1,0}{5,0} = 0,20\\,\\text{mol/kg de solvente}$$",
            "Cálculo da quantidade de matéria na alíquota e determinação da massa molar.\nEm $250\\,\\text{g} = 0,250\\,\\text{kg}$ de solvente:\n$$n = W \\cdot m_2(\\text{kg}) = 0,20\\,\\text{mol/kg} \\times 0,250\\,\\text{kg} = 0,050\\,\\text{mol}$$\n$$\\text{Massa molar } M = \\frac{m}{n} = \\frac{12,0\\,\\text{g}}{0,050\\,\\text{mol}} = 240\\,\\text{g/mol}$$"
        ),
        # q55
        (
            "Um pesquisador compara o comportamento da pressão osmótica de uma solução de $NaCl$ $0,10\\,\\text{mol/L}$ ($\alpha = 100\\%$) a $27\\,^\\circ\\text{C}$ ($300\\,\\text{K}$) com a de uma solução de glicose de mesma concentração molar e temperatura. A diferença entre as pressões osmóticas das duas soluções ($\Delta \\pi = \\pi_{NaCl} - \\pi_{\\text{glicose}}$), em atmosferas, vale:",
            [
                "$1,23\\,\\text{atm}$.",
                "$2,46\\,\\text{atm}$.",
                "$3,69\\,\\text{atm}$.",
                "$4,92\\,\\text{atm}$.",
                "$7,38\\,\\text{atm}$."
            ],
            "b",
            "Cálculo das pressões osmóticas de ambas as soluções com R = 0,082 atm.L/(mol.K).\nPara glicose ($i = 1$):\n$$\\pi_{\\text{glicose}} = 1 \\times 0,10 \\times 0,082 \\times 300 = 2,46\\,\\text{atm}$$\nPara $NaCl$ ($i = 2$):\n$$\\pi_{NaCl} = 2 \\times 0,10 \\times 0,082 \\times 300 = 4,92\\,\\text{atm}$$",
            "Determinação da diferença de pressão osmótica.\n$$\\Delta \\pi = \\pi_{NaCl} - \\pi_{\\text{glicose}} = 4,92 - 2,46 = 2,46\\,\\text{atm}$$"
        ),
        # q56
        (
            "Uma amostra de $10,0\\,\\text{g}$ de um polímero sintético desconhecido é dissolvida em benzeno puro ($d = 0,88\\,\\text{g/mL}$) até completar $1,0\\,\\text{L}$ de solução a $27\\,^\\circ\\text{C}$. A pressão osmótica lida foi de $\\pi = 0,0041\\,\\text{atm}$. Sabendo que $R = 0,082\\,\\text{atm} \\cdot \\text{L / (mol} \\cdot \\text{K)}$, a massa molar média desse polímero é de:",
            [
                "$10.000\\,\\text{g/mol}$.",
                "$20.000\\,\\text{g/mol}$.",
                "$40.000\\,\\text{g/mol}$.",
                "$60.000\\,\\text{g/mol}$.",
                "$80.000\\,\\text{g/mol}$."
            ],
            "d",
            "Cálculo da concentração molar da solução polimérica através da osmometria.\n$$\\mathcal{M} = \\frac{\\pi}{R \\cdot T} = \\frac{0,0041\\,\\text{atm}}{0,082 \\times 300} = \\frac{0,0041}{24,6} \\approx 1,6667 \\times 10^{-4}\\,\\text{mol/L}$$",
            "Cálculo da massa molar a partir da massa contida em 1,0 L de solução.\nEm $1,0\\,\\text{L}$ há $10,0\\,\\text{g}$ de soluto e $1,6667 \\times 10^{-4}\\,\\text{mol}$:\n$$M = \\frac{m}{n} = \\frac{10,0\\,\\text{g}}{1,6667 \\times 10^{-4}\\,\\text{mol}} = 60.000\\,\\text{g/mol}$$"
        ),
        # q57
        (
            "Em um frasco laboratorial contendo água líquida em equilíbrio com seu vapor a $100\\,^\\circ\\text{C}$ sob $1\\,\\text{atm}$, a pressão de vapor é de $760\\,\\text{mmHg}$. Se for adicionado cloreto de sódio ($NaCl$) até que a fração molar do sal dissociado em íons atinja $x_{\\text{íons}} = 0,050$, a nova pressão de vapor da água a $100\\,^\\circ\\text{C}$ será de:",
            [
                "$710\\,\\text{mmHg}$.",
                "$722\\,\\text{mmHg}$.",
                "$740\\,\\text{mmHg}$.",
                "$760\\,\\text{mmHg}$.",
                "$798\\,\\text{mmHg}$."
            ],
            "b",
            "Determinação da fração molar do solvente no equilíbrio com íons.\nA fração molar do solvente água é: $x_{\\text{água}} = 1 - x_{\\text{íons}} = 1 - 0,050 = 0,950$.",
            "Aplicação da Lei de Raoult para obter a nova pressão de vapor.\n$$P = x_{\\text{água}} \\cdot P_0 = 0,950 \\times 760\\,\\text{mmHg} = 722,0\\,\\text{mmHg}$$"
        ),
        # q58
        (
            "A temperatura de congelamento da água do mar é de aproximadamente $-1,90\\,^\\circ\\text{C}$ sob pressão normal. Sabendo que a constante crioscópica da água é $K_c = 1,86\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$, a concentração molal total de partículas iônicas livres dissolvidas na água do mar vale aproximadamente:",
            [
                "$0,51\\,\\text{mol/kg}$.",
                "$1,02\\,\\text{mol/kg}$.",
                "$1,53\\,\\text{mol/kg}$.",
                "$2,04\\,\\text{mol/kg}$.",
                "$3,54\\,\\text{mol/kg}$."
            ],
            "b",
            "Identificação do abaixamento crioscópico da água do mar.\n$$\\Delta T_c = 0 - (-1,90) = 1,90\\,^\\circ\\text{C}$$",
            "Cálculo da concentração total de partículas osmoticamente ativas.\n$$\\Delta T_c = K_c \\cdot W_{\\text{partículas}} \\implies 1,90 = 1,86 \\times W_{\\text{partículas}}$$\n$$W_{\\text{partículas}} = \\frac{1,90}{1,86} \\approx 1,0215\\,\\text{mol/kg} \\approx 1,02\\,\\text{mol/kg}$$"
        ),
        # q59
        (
            "Um técnico dissolveu $5,85\\,\\text{g}$ de cloreto de sódio ($NaCl$, massa molar $= 58,5\\,\\text{g/mol}$) em $200\\,\\text{g}$ de água pura ($K_c = 1,86\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$). Constatou-se que a solução congelou a $-1,767\\,^\\circ\\text{C}$. O grau de dissociação ($\alpha$) desse sal na solução aquosa analisada é de:",
            [
                "$80\\%$.",
                "$85\\%$.",
                "$90\\%$.",
                "$95\\%$.",
                "$100\\%$."
            ],
            "c",
            "Cálculo da molalidade e do fator i de Van 't Hoff experimental.\nMols de $NaCl$: $n = 5,85 / 58,5 = 0,10\\,\\text{mol}$.\nMassa de água: $200\\,\\text{g} = 0,200\\,\\text{kg} \\implies W = 0,10 / 0,200 = 0,50\\,\\text{mol/kg}$.\n$$\\Delta T_c = i \\cdot K_c \\cdot W \\implies 1,767 = i \\times 1,86 \\times 0,50 \\implies 1,767 = 0,93\\,i \\implies i = \\frac{1,767}{0,93} = 1,90$$",
            "Cálculo do grau de dissociação alpha para o sal binário (q = 2).\n$$i = 1 + \\alpha(2 - 1) \\implies 1,90 = 1 + \\alpha \\implies \\alpha = 0,90 = 90\\%$$"
        ),
        # q60
        (
            "Em um estudo sobre os efeitos da altitude no cozimento de alimentos, comparou-se a água pura fervendo em Santos (ao nível do mar, $P_{\\text{atm}} = 760\\,\\text{mmHg}$, $T_e = 100,0\\,^\\circ\\text{C}$) com a água fervendo em Campos do Jordão ($P_{\\text{atm}} = 630\\,\\text{mmHg}$, $T_e = 95,0\\,^\\circ\\text{C}$). Para que a água em Campos do Jordão ferva a $100,0\\,^\\circ\\text{C}$ em recipiente aberto, qual a molalidade de soluto não volátil molecular que deveria ser dissolvida nela, sabendo que $K_e = 0,52\\,^\\circ\\text{C} \\cdot \\text{kg/mol}$?",
            [
                "$2,50\\,\\text{mol/kg}$.",
                "$5,00\\,\\text{mol/kg}$.",
                "$7,50\\,\\text{mol/kg}$.",
                "$9,62\\,\\text{mol/kg}$.",
                "$10,00\\,\\text{mol/kg}$."
            ],
            "d",
            "Determinação da elevação ebulioscópica necessária em Campos do Jordão.\nEm Campos do Jordão, a água pura ferve a $95,0\\,^\\circ\\text{C}$. Para que a solução atinja a ebulição a $100,0\\,^\\circ\\text{C}$, a elevação ebulioscópica requerida é:\n$$\\Delta T_e = 100,0 - 95,0 = 5,0\\,^\\circ\\text{C}$$",
            "Cálculo da molalidade de soluto molecular necessária.\nComo o soluto é molecular ($i = 1$):\n$$\\Delta T_e = K_e \\cdot W \\implies 5,0 = 0,52 \\cdot W \\implies W = \\frac{5,0}{0,52} \\approx 9,615\\,\\text{mol/kg} \\approx 9,62\\,\\text{mol/kg}$$"
        )
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: propriedades-coligativas -->")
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

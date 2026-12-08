# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 45: Ligação Gênica, Linkage e Mapeamento Cromossômico
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess
import difflib

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo direto
    # =========================================================================
    {
        "enunciado": "A Segunda Lei de Mendel estabelece a segregação independente dos fatores. No entanto, quando dois ou mais pares de alelos estão situados no mesmo cromossomo, diz-se que ocorre:",
        "correta": "Ligação gênica ou linkage, transmitindo-se juntos para os mesmos gametas a menos que ocorra permuta.",
        "distratores": [
            "Dominância incompleta com segregação independente em cromossomos diferentes.",
            "Epistasia recessiva que anula a expressão dos alelos homólogos.",
            "Polialelia com produção contínua de novos cromossomos sexuais.",
            "Aneuploidia meiótica com alteração no número total de cromossomos da espécie."
        ],
        "res": "Quando dois ou mais genes situam-se no mesmo cromossomo físico (genes sintênicos), eles tendem a ser herdados conjuntamente, fenômeno denominado ligação gênica ou linkage, que contraria a segregação independente mendeliana."
    },
    {
        "enunciado": "No modelo genético clássico de segregação independente proposto por Mendel, os diferentes pares de alelos avaliados localizam-se obrigatoriamente em:",
        "correta": "Pares distintos de cromossomos homólogos, separando-se de forma livre na anáfase I da meiose.",
        "distratores": [
            "Um único cromossomo metafásico de origem estritamente materna.",
            "Cromossomos idênticos que não formam tétrades na prófase I.",
            "Moléculas extracromossômicas presentes na matriz mitocondrial.",
            "Segmentos idênticos de cromátides irmãs de um mesmo centrômero."
        ],
        "res": "A segregação independente de Mendel só se aplica quando os genes estão situados em cromossomos homólogos distintos, permitindo orientações casuais independentes na placa equatorial na anáfase I."
    },
    {
        "enunciado": "Durante a divisão celular meiótica, o evento físico essencial que permite a quebra do linkage e a recombinação de genes ligados é:",
        "correta": "O crossing-over (ou permutação) ocorrido entre cromátides não irmãs na prófase I.",
        "distratores": [
            "A duplicação semiconservativa do DNA ocorrida durante a telófase II.",
            "O pareamento de centrômeros que se dá exclusivamente na anáfase II.",
            "A cariocinese equatorial final que encerra a telófase I celular.",
            "A citocinese centrípeta de todas as células somáticas na metáfase."
        ],
        "res": "O crossing-over ou permuta gênica é a troca física de segmentos homólogos entre cromátides não irmãs de cromossomos homólogos pareados, ocorrendo especificamente no paquíteno da prófase I da meiose."
    },
    {
        "enunciado": "A visualização microscópica de pontos de cruzamento físico entre cromátides homólogas durante o diplóteno da meiose corresponde aos:",
        "correta": "Quiasmas, que evidenciam visualmente as regiões onde ocorreu a permuta gênica.",
        "distratores": [
            "Centrossomos duplicados que orientam as fibras do fuso mitótico.",
            "Cinetócoros que se ligam diretamente aos nucléolos interfásicos.",
            "Telômeros que selam as pontas cromossômicas contra a degradação.",
            "Cromômeros que condensam apenas a heterocromatina inativa nuclear."
        ],
        "res": "Os quiasmas são as manifestações citológicas microscópicas da ocorrência prévia de crossing-over, onde as cromátides homólogas trocam segmentos e permanecem temporariamente conectadas no diplóteno."
    },
    {
        "enunciado": "Em um organismo duplo-heterozigoto, a presença dos dois alelos dominantes no mesmo cromossomo físico ($AB$) e dos dois recessivos no homólogo ($ab$) caracteriza a configuração:",
        "correta": "Cis (ou acoplamento), representada pela notação AB/ab.",
        "distratores": [
            "Trans (ou repulsão), representada pela notação Ab/aB.",
            "Hemizigótica, típica de genes exclusivos do cromossomo Y.",
            "Codominante, com expressão simultânea dos quatro alelos na meiose.",
            "Pleiotrópica, com controle de múltiplas características por um só loco."
        ],
        "res": "Na configuração cis ou de acoplamento, os alelos dominantes das duas características situam-se no mesmo filamento cromossômico ($AB$), enquanto os respectivos alelos recessivos ocupam o homólogo ($ab$)."
    },
    {
        "enunciado": "Quando um indivíduo diploide apresenta um alelo dominante e um recessivo em cada um dos cromossomos homólogos ($Ab/aB$), diz-se que sua configuração gênica é:",
        "correta": "Trans (ou de repulsão), pois alelos dominantes ocupam cromossomos homólogos opostos.",
        "distratores": [
            "Cis (ou acoplamento), pois todos os alelos situam-se em sintenia direta.",
            "Epistática simples, em que o loco A inibe a presença do loco B.",
            "Homozigótica balanceada, com incapacidade total de formar gametas viáveis.",
            "Aneuploide sexual, decorrente de não disjunção de cromátides na anáfase."
        ],
        "res": "Na configuração trans (ou repulsão), cada cromossomo homólogo carrega um alelo dominante de um gene e um recessivo do outro gene ($Ab$ em um cromossomo e $aB$ no homólogo)."
    },
    {
        "enunciado": "Caso dois locos gênicos situados no mesmo filamento de DNA estejam tão próximos que jamais sofrem permutação durante a meiose, o fenômeno é chamado de:",
        "correta": "Ligação gênica completa (ou absoluta), não gerando nenhum gameta recombinante.",
        "distratores": [
            "Ligação incompleta com segregação livre de todos os alelos parentais.",
            "Interação gênica complementar com proporção clássica de 9:7 na prole.",
            "Herança poligênica com distribuição normal de fenótipos contínuos.",
            "Expressividade variável induzida por fatores térmicos ambientais."
        ],
        "res": "A ligação completa (ou absoluta) ocorre quando a distância entre os genes é tão diminuta que a probabilidade de um quiasma ocorrer entre eles é nula, originando unicamente gametas de arranjo parental."
    },
    {
        "enunciado": "Um animal de genótipo duplo-heterozigoto em configuração cis ($AB/ab$), sob ligação gênica completa (sem crossing-over), formará gametas exclusivamente nas proporções:",
        "correta": "50% com a combinação AB e 50% com a combinação ab.",
        "distratores": [
            "25% AB, 25% Ab, 25% aB e 25% ab, em proporções mendelianas idênticas.",
            "50% com a combinação Ab e 50% com a combinação aB.",
            "100% contendo a combinação alélica dupla dominante AB.",
            "75% contendo o cromossomo AB e 25% contendo o cromossomo ab."
        ],
        "res": "Sem crossing-over, o cromossomo $AB$ segrega intacto para metade dos gametas (50%) e o homólogo $ab$ para a outra metade (50%), sem produção de recombinantes."
    },
    {
        "enunciado": "Considere um organismo duplo-heterozigoto em arranjo trans ($Ab/aB$) em situação de ligação completa. Quais gametas serão gerados por esse espécime?",
        "correta": "Apenas gametas Ab (50%) e aB (50%), sem qualquer gameta recombinante.",
        "distratores": [
            "Apenas gametas AB (50%) e ab (50%), correspondentes à configuração cis.",
            "Quatro tipos balanceados: 25% AB, 25% Ab, 25% aB e 25% ab.",
            "Somente gametas de genótipo aB (100%), devido à dominância de B.",
            "70% de gametas parentais e 30% de gametas com novos arranjos alélicos."
        ],
        "res": "Em ligação completa com configuração trans ($Ab/aB$), não há crossing-over. Logo, apenas os cromossomos parentais originais são herdados: 50% $Ab$ e 50% $aB$."
    },
    {
        "enunciado": "Em estudos de ligação gênica parcial com ocorrência de permuta meiótica, os gametas parentais caracterizam-se por:",
        "correta": "Preservarem os mesmos arranjos de alelos presentes nos cromossomos herdados dos genitores.",
        "distratores": [
            "Apresentarem novas combinações originadas pela troca de segmentos de DNA.",
            "Aparecerem sempre em menor quantidade numérica do que os recombinantes.",
            "Serem gerados unicamente quando ocorre duplo crossing-over na prófase I.",
            "Conterem apenas alelos mutantes deletérios com letalidade embrionária."
        ],
        "res": "Gametas parentais são aqueles que mantêm as combinações alélicas originais dos cromossomos parentais que entraram na meiose (sem recombinação entre os locos estudados)."
    },
    {
        "enunciado": "Ao analisar a prole de um cruzamento envolvendo genes ligados com crossing-over, os gametas recombinantes são definidos como aqueles que:",
        "correta": "Possuem novas associações alélicas geradas pela troca de segmentos entre homólogos.",
        "distratores": [
            "Contêm as mesmas associações alélicas originais dos cromossomos dos pais.",
            "São produzidos por células meióticas que não realizaram nenhum quiasma.",
            "Ocorrem sempre em proporção superior a 50% do total de gametas da prole.",
            "Perdem completamente os genes sintênicos por deleção cromossômica."
        ],
        "res": "Gametas recombinantes contêm novas combinações de alelos que não existiam nos cromossomos individuais dos genitores, resultando diretamente do crossing-over."
    },
    {
        "enunciado": "Ao quantificar a totalidade de gametas gerados em um evento meiótico com linkage parcial, a fração percentual somada das combinações não recombinantes (parentais) será invariavelmente:",
        "correta": "Maior do que a frequência total somada de gametas recombinantes.",
        "distratores": [
            "Exatamente igual à frequência total somada de gametas recombinantes.",
            "Menor do que a frequência total somada de gametas recombinantes.",
            "Sempre nula, pois a meiose recombina 100% dos filamentos cromossômicos.",
            "Constante e estritamente equivalente a 25% de todos os gametas viáveis."
        ],
        "res": "Como o crossing-over ocorre apenas em uma fração das células e envolve apenas duas das quatro cromátides do bivalente, a frequência de gametas parentais é sempre maior que a de recombinantes ($> 50\%$). "
    },
    {
        "enunciado": "O valor máximo teórico de recombinação gênica ($FR$) que pode ser detectado entre dois locos sintênicos situados no mesmo filamento cromossômico é de:",
        "correta": "50%, valor idêntico ao observado em genes de segregação independente.",
        "distratores": [
            "100%, quando todas as células germinativas sofrem permuta no paquíteno.",
            "75%, correspondente à proporção clássica de fenótipos da F2 mendeliana.",
            "25%, pois apenas uma em cada quatro cromátides do bivalente é permutada.",
            "0%, visto que genes no mesmo cromossomo jamais segregam de modo livre."
        ],
        "res": "Mesmo que ocorra permuta em 100% das células meióticas, apenas 2 das 4 cromátides se recombinam a cada evento, gerando no máximo 50% de gametas recombinantes (limite máximo de $FR$)."
    },
    {
        "enunciado": "A distância relativa entre locos gênicos em um cromossomo é mensurada em unidades de recombinação (UR), também conhecidas como:",
        "correta": "Centimorgans (cM), em que 1 cM equivale a 1% de frequência de recombinação.",
        "distratores": [
            "Nanômetros cromossômicos, definidos pela espessura das histonas H1.",
            "Pares de bases nitrogenadas, calculados por espectrometria de massa.",
            "Micrômetros interfásicos, medidos pelo comprimento do fuso mitótico.",
            "Mendels unitários, baseados no diâmetro do núcleo das ervilhas."
        ],
        "res": "1 centimorgan (cM) ou 1 unidade de recombinação (UR) é definido convencionalmente como a distância cromossômica que resulta em 1% de frequência de recombinação ($FR = 1\%$). "
    },
    {
        "enunciado": "Se a taxa de recombinação calculada entre dois genes ligados A e B é de 14%, a distância genética entre esses locos no mapa cromossômico corresponde a:",
        "correta": "14 centimorgans (cM) ou 14 unidades de recombinação (UR).",
        "distratores": [
            "7 centimorgans, correspondendo à metade da frequência de gametas parentais.",
            "28 centimorgans, duplicando a taxa para abranger as cromátides irmãs.",
            "50 centimorgans, que representa o teto máximo de permuta meiótica.",
            "0,14 centimorgans, dividindo a taxa pela quantidade de gametas viáveis."
        ],
        "res": "A relação matemática é direta e linear: uma taxa de recombinação de 14% equivale exatamente a uma distância cartográfica de 14 centimorgans (cM) ou 14 UR."
    },
    {
        "enunciado": "O pioneiro da genética que elaborou o primeiro mapa cromossômico linear com base na frequência de crossing-over foi o pesquisador norte-americano:",
        "correta": "Alfred Henry Sturtevant, enquanto atuava no laboratório de Thomas Hunt Morgan.",
        "distratores": [
            "Gregor Johann Mendel, em seus experimentos originais com ervilhas verdes.",
            "William Bateson, ao estudar o acoplamento gênico inicial.",
            "Reginald Punnett, em seus modelos de segregação alélica.",
            "Thomas Hunt Morgan, antes de iniciar os estudos de cartografia genética."
        ],
        "res": "Alfred Sturtevant, estudante de Thomas Hunt Morgan, percebeu em 1913 que as frequências de recombinação refletiam distâncias físicas e construiu o primeiro mapa genético linear em *Drosophila*."
    },
    {
        "enunciado": "O consagrado organismo biológico modelo escolhido por Thomas Hunt Morgan para demonstrar a ligação gênica e as bases físicas da hereditariedade foi:",
        "correta": "A mosca-das-frutas Drosophila melanogaster, de ciclo curto e fácil cultivo.",
        "distratores": [
            "A bactéria intestinal Escherichia coli, cultivada em placas de ágar.",
            "O camundongo de laboratório Mus musculus, com cariótipo policêntrico.",
            "O nematódeo transparente Caenorhabditis elegans, com linhagens autofecundadas.",
            "A planta de milho Zea mays, de grande porte e grãos multicolores."
        ],
        "res": "Morgan escolheu *Drosophila melanogaster* pelas suas vantagens experimentais: tamanho diminuto, ciclo de vida de apenas 10-12 dias, alta progênie e cariótipo simples ($2n = 8$)."
    },
    {
        "enunciado": "Para determinar a porcentagem de recombinação entre dois genes ligados, o procedimento experimental mandatório consiste em realizar um cruzamento-teste, que cruza o duplo-heterozigoto com:",
        "correta": "Um indivíduo duplo-homozigoto recessivo para ambos os locos analisados.",
        "distratores": [
            "Outro indivíduo duplo-heterozigoto idêntico em configuração cis.",
            "Um indivíduo homozigoto dominante puro para todas as características.",
            "Um espécime hemizigoto portador de cromossomos sexuais invertidos.",
            "Uma linhagem selvagem poliplóide sem marcadores genéticos conhecidos."
        ],
        "res": "No cruzamento-teste (*testcross*), usa-se o duplo-recessivo ($aabb$), pois ele só doa alelos recessivos ($ab$). Assim, o fenótipo de cada filho reflete perfeitamente o alelo que recebeu do progenitor heterozigoto."
    },
    {
        "enunciado": "Em um cruzamento-teste típico ($AaBb \\times aabb$), se os genes apresentassem segregação independente, as quatro classes fenotípicas surgiriam na proporção de:",
        "correta": "1 : 1 : 1 : 1 (25% para cada uma das quatro classes possíveis).",
        "distratores": [
            "9 : 3 : 3 : 1, que é a proporção fenotípica da F2 de autofecundação diíbrida.",
            "3 : 1, característica exclusiva de mono-hibridismo mendeliano de dominância.",
            "9 : 7, decorrente de interação epistática complementar de dois genes.",
            "12 : 3 : 1, clássica de epistasia dominante com supressão alélica total."
        ],
        "res": "Na segregação independente da 2ª Lei, um di-híbrido $AaBb$ produz quatro tipos de gametas em proporções iguais (25% cada), resultando na prole de cruzamento-teste na proporção 1:1:1:1."
    },
    {
        "enunciado": "Se os descendentes de um cruzamento-teste diíbrido surgem nas frequências de 44% AB, 44% ab, 6% Ab e 6% aB, conclui-se obrigatoriamente que:",
        "correta": "Os genes estão ligados no mesmo cromossomo (em linkage), com arranjo cis.",
        "distratores": [
            "Os genes segregam de forma totalmente livre em cromossomos homólogos distintos.",
            "A transmissão é estritamente holândrica ligada ao cromossomo Y parental.",
            "Houve mutação gênica letal que eliminou metade dos indivíduos recessivos.",
            "Os genes estão em ligação completa sem ocorrência de crossing-over."
        ],
        "res": "A disparidade marcante entre parentais (44% + 44% = 88%) e recombinantes (6% + 6% = 12%) comprova linkage incompleto na configuração cis ($AB/ab$), com $FR = 12\\%$."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Uma planta heterozigota de genótipo $AB/ab$ apresenta taxa de crossing-over calculada em 18%. Ao final da microsporogênese, a porcentagem esperada de grãos de pólen com a constituição genética $Ab$ equivale a:",
        "correta": "9% de gametas Ab, correspondendo à metade da frequência de recombinação.",
        "distratores": [
            "18% de gametas Ab, pois toda a taxa de permuta se concentra nessa classe.",
            "41% de gametas Ab, visto que representa a maior frequência observada.",
            "4,5% de gametas Ab, correspondente a um quarto da taxa total calculada.",
            "32% de gametas Ab, por dedução da fração de homozigotos recessivos."
        ],
        "res": "Com $FR = 18\\%$, o total de recombinantes é 18%. Na configuração cis ($AB/ab$), os gametas recombinantes são $Ab$ e $aB$. Dividindo igualmente: $18\\% / 2 = 9\\%$ de gametas $Ab$."
    },
    {
        "enunciado": "Para o mesmo vegetal do caso anterior ($AB/ab$ com taxa de permuta de 18%), qual é a proporção de gametas parentais do tipo AB esperada na sua gametogênese?",
        "correta": "41% de gametas AB, dividindo igualmente a taxa restante de parentais (82%).",
        "distratores": [
            "82% de gametas AB, concentrando toda a fração de não permutados.",
            "9% de gametas AB, igualando a frequência calculada dos recombinantes.",
            "25% de gametas AB, conforme proporção teórica mendeliana básica.",
            "50% de gametas AB, caso ocorresse ligação completa dos genes sintênicos."
        ],
        "res": "A fração total de gametas parentais é $100\\% - 18\\% = 82\\%$. Como a configuração é cis ($AB/ab$), os parentais são $AB$ e $ab$. Logo, $AB = 82\\% / 2 = 41\\%$."
    },
    {
        "enunciado": "Em machos ou fêmeas de insetos portadores da configuração $Ab/aB$, verificou-se que a distância genética entre os locos é de 16 cM. Qual é a probabilidade de um gameta carregar conjuntamente ambos os alelos recessivos $ab$?",
        "correta": "8% de gametas ab, já que na configuração trans ele é uma classe recombinante.",
        "distratores": [
            "42% de gametas ab, visto que classes homozigotas são sempre parentais.",
            "16% de gametas ab, equivalendo à taxa integral de permuta meiótica.",
            "0% de gametas ab, pois alelos recessivos não recombinam em arranjo trans.",
            "25% de gametas ab, seguindo distribuição equiprovável mendeliana."
        ],
        "res": "Na configuração trans ($Ab/aB$), os gametas parentais são $Ab$ e $aB$ (somando $84\\%$), enquanto os recombinantes são $AB$ e $ab$ (somando $16\\%$). Portanto, $ab = 16\\% / 2 = 8\\%$."
    },
    {
        "enunciado": "Em um cruzamento-teste de fêmea duplo-heterozigota ($MmNn \\times mmnn$), obtiveram-se: 420 MN, 420 mn, 80 Mn e 80 mN. A distância cartográfica estimada entre os locos M e N é:",
        "correta": "16 centimorgans (cM), calculada dividindo 160 recombinantes por 1.000 indivíduos.",
        "distratores": [
            "8 centimorgans, considerando apenas uma das classes de recombinantes.",
            "84 centimorgans, baseada na proporção somada de indivíduos parentais.",
            "32 centimorgans, multiplicando os recombinantes por dois pares alélicos.",
            "20 centimorgans, estimada pela diferença entre as classes mais numerosas."
        ],
        "res": "Total de indivíduos $= 420 + 420 + 80 + 80 = 1.000$. Total de recombinantes $= 80 + 80 = 160$. Taxa de recombinação $= (160 / 1.000) \\times 100 = 16\\%$, correspondendo a 16 cM."
    },
    {
        "enunciado": "Com base nos dados do cruzamento anterior (420 MN, 420 mn, 80 Mn e 80 mN), pode-se assegurar que a configuração cromossômica dos alelos na fêmea heterozigota era:",
        "correta": "Cis (MN/mn), pois os fenótipos mais frequentes preservavam os alelos MN e mn.",
        "distratores": [
            "Trans (Mn/mN), pois as classes Mn e mN foram as menos frequentes.",
            "Independente, pois todas as quatro classes fenotípicas foram produzidas.",
            "Codominante, devido à manifestação fenotípica idêntica de ambos os sexos.",
            "Epistática recessiva, em virtude da dominância exercida pelo gene M."
        ],
        "res": "As classes majoritárias (parentais) foram $MN$ e $mn$ (42% cada). Portanto, os cromossomos originais da fêmea continham os alelos dominantes juntos e os recessivos juntos: configuração cis ($MN/mn$)."
    },
    {
        "enunciado": "Um cruzamento-teste de um duplo-heterozigoto gerou: 46 indivíduos Pq, 46 pQ, 4 PQ e 4 pq. A taxa de recombinação e a conformação alélica do genitor são, respectivamente:",
        "correta": "8% de recombinação e arranjo trans (Pq/pQ).",
        "distratores": [
            "8% de recombinação e arranjo cis (PQ/pq).",
            "92% de recombinação e arranjo trans (Pq/pQ).",
            "4% de recombinação e arranjo cis (PQ/pq).",
            "16% de recombinação e segregação independente."
        ],
        "res": "Total $= 46 + 46 + 4 + 4 = 100$ indivíduos. As classes menos numerosas são $PQ$ e $pq$ ($4 + 4 = 8\\%$ recombinantes). Como os parentais são $Pq$ e $pQ$, a configuração é trans ($Pq/pQ$) e a taxa é de 8%."
    },
    {
        "enunciado": "Se em um lote de 200 células germinativas que iniciam a meiose, exatamente 40 delas sofrem permuta no segmento entre dois genes ligados, a frequência de gametas recombinantes será de:",
        "correta": "10%, pois cada célula em permuta gera dois gametas recombinantes e dois parentais.",
        "distratores": [
            "20%, dividindo o número de células em permuta pelo total de células.",
            "40%, visto que toda célula permutada gera gametas totalmente recombinantes.",
            "5%, correspondente a um quarto da porcentagem de células permutadas.",
            "80%, calculando o dobro da porcentagem de células que fizeram quiasma."
        ],
        "res": "Porcentagem de células em permuta $= (40 / 200) \\times 100 = 20\\%$. Como cada célula que sofre crossing-over gera 50% de gametas recombinantes e 50% parentais, $FR = 20\\% / 2 = 10\\%$."
    },
    {
        "enunciado": "Constatou-se que uma linhagem de plantas produz 15% de gametas recombinantes entre dois locos. Qual porcentagem das células-mãe de grãos de pólen realizou crossing-over entre esses genes?",
        "correta": "30% das células meióticas, pois a taxa de células com permuta é o dobro de FR.",
        "distratores": [
            "15% das células meióticas, havendo equivalência direta entre células e gametas.",
            "7,5% das células meióticas, dividindo a frequência de recombinação por dois.",
            "60% das células meióticas, quadruplicando a frequência observada de gametas.",
            "100% das células meióticas, já que a permuta meiótica ocorre em todo o lote."
        ],
        "res": "A relação biológica fundamental estabelece que a porcentagem de células em permuta é o dobro da frequência de gametas recombinantes: $\\%\\text{ células em permuta} = 2 \\times FR = 2 \\times 15\\% = 30\\%$."
    },
    {
        "enunciado": "A distância entre os genes A e B é de 12 cM, e entre B e C é de 16 cM. Sabendo que a distância entre A e C é de 28 cM, a ordem linear dos genes no cromossomo é:",
        "correta": "A — B — C (ou C — B — A), sendo o gene B o loco intermediário.",
        "distratores": [
            "B — A — C, com o gene A situado centralmente entre B e C.",
            "A — C — B, situando-se o gene C no ponto médio entre A e B.",
            "C — A — B, de modo que a distância total seja a subtração dos extremos.",
            "Indeterminada, pois distâncias superiores a 20 cM perdem a aditividade linear."
        ],
        "res": "Pela regra de aditividade linear de Sturtevant: como $dist(A,B) + dist(B,C) = 12 + 16 = 28 = dist(A,C)$, os genes extremos são A e C, ficando B obrigatoriamente no centro: A — B — C."
    },
    {
        "enunciado": "Três genes situam-se no mesmo filamento cromossômico: X, Y e Z. Sabendo que X–Y = 9 cM, Y–Z = 4 cM e X–Z = 5 cM, determine a disposição linear desses locos:",
        "correta": "X — Z — Y (ou Y — Z — X), ocupando o loco Z a posição intermediária.",
        "distratores": [
            "X — Y — Z, estando Y situado exatamente no centro entre X e Z.",
            "Y — X — Z, posicionando o loco X como intermediário da sequência.",
            "Z — X — Y, resultando em distância máxima entre os genes Z e Y.",
            "X e Y no mesmo ponto centromérico e Z em braço cromossômico oposto."
        ],
        "res": "A maior distância é $X–Y = 9$ cM, indicando que X e Y são os genes mais externos. Como $dist(X,Z) + dist(Z,Y) = 5 + 4 = 9$, o gene central é Z: arranjo X — Z — Y."
    },
    {
        "enunciado": "Sabendo que as distâncias cartográficas entre três genes são dist(D,E) = 15 cM, dist(E,F) = 7 cM e dist(D,F) = 22 cM, aponte a extensão total do segmento cromossômico mapeado e qual marcador ocupa o ponto mediano:",
        "correta": "22 cM e gene E no centro.",
        "distratores": [
            "15 cM e gene F no centro.",
            "7 cM e gene D no centro.",
            "37 cM e gene E no centro.",
            "22 cM e gene D no centro."
        ],
        "res": "A distância máxima é entre D e F ($dist(D,F) = 22$ cM), indicando que D e F são as extremidades. O loco intermediário é E, pois $dist(D,E) + dist(E,F) = 15 + 7 = 22$ cM."
    },
    {
        "enunciado": "Em machos de Drosophila melanogaster, NÃO ocorre permuta meiótica (ausência de quiasmas). Portanto, um macho com genótipo AB/ab produzirá gametas na proporção de:",
        "correta": "50% AB e 50% ab, sem formação de qualquer gameta recombinante.",
        "distratores": [
            "25% AB, 25% Ab, 25% aB e 25% ab, como na segregação mendeliana.",
            "50% Ab e 50% aB, invertendo a configuração parental na meiose.",
            "100% de gametas AB, devido à dominância completa de ambos os alelos.",
            "75% de gametas parentais e 25% de gametas recombinantes atípicos."
        ],
        "res": "Como os machos de drosófila não realizam crossing-over, a ligação entre genes autossômicos é absoluta. Um macho $AB/ab$ produz estritamente 50% de gametas $AB$ e 50% de $ab$."
    },
    {
        "enunciado": "Uma fêmea de drosófila com constituição alélica Ab/aB exibe taxa de permuta de 14% entre esses locos. Qual porcentagem de gametas do tipo aB essa fêmea produzirá?",
        "correta": "43% de gametas aB, dividindo a fração de parentais (86%) por dois.",
        "distratores": [
            "7% de gametas aB, correspondente à metade da taxa de recombinação.",
            "14% de gametas aB, equivalendo integralmente ao valor de permuta.",
            "50% de gametas aB, assumindo ligação gênica completa nesta linhagem.",
            "21,5% de gametas aB, dividindo a taxa parental por quatro classes."
        ],
        "res": "A fêmea é trans ($Ab/aB$). Os parentais são $Ab$ e $aB$, somando $100\\% - 14\\% = 86\\%$. Dividindo igualmente entre as duas classes parentais: $86\\% / 2 = 43\\%$ de gametas $aB$."
    },
    {
        "enunciado": "Dois genes autossômicos R e S distam 24 cM em arranjo cis (RS/rs). Ao cruzar esse indivíduo com um duplo-recessivo (rs/rs), qual porcentagem da prole exibirá o genótipo Rs/rs?",
        "correta": "12% da prole, sendo uma classe fenotípica resultante de recombinação.",
        "distratores": [
            "24% da prole, equivalendo à taxa integral de crossing-over do segmento.",
            "38% da prole, correspondente à proporção esperada para classes parentais.",
            "6% da prole, calculando um quarto da taxa de recombinação total.",
            "50% da prole, em conformidade com o princípio do cruzamento-teste."
        ],
        "res": "O genitor produz gametas parentais ($RS$ e $rs$, total 76%) e recombinantes ($Rs$ e $rS$, total 24%). A classe recombinante $Rs$ representa $24\\% / 2 = 12\\%$. Ao unir com $rs$, gera $12\\%$ de $Rs/rs$."
    },
    {
        "enunciado": "A distância entre dois genes sintênicos é de 36 cM. Ao realizar o cruzamento-teste de uma fêmea trans (Ab/aB) com macho duplo-recessivo (ab/ab), qual a chance de nascer prole ab/ab?",
        "correta": "18%, visto que o gameta ab representa metade da fração de recombinantes.",
        "distratores": [
            "32%, correspondente a uma das classes fenotípicas parentais maioritárias.",
            "36%, refletindo a frequência de recombinação total entre os locos.",
            "9%, calculando um quarto do total de indivíduos recombinantes obtidos.",
            "50%, decorrente da segregação independente dos alelos recessivos."
        ],
        "res": "Na fêmea trans ($Ab/aB$), os recombinantes são $AB$ e $ab$, somando 36%. A proporção de óvulos $ab$ é de $36\\% / 2 = 18\\%$. Cruzando com o espermatozoide recessivo $ab$, a chance é de 18%."
    },
    {
        "enunciado": "Dois locos gênicos K e L distam 8 cM no mesmo cromossomo. Ao analisar 1.500 indivíduos descendentes de um cruzamento-teste, a quantidade estimada de recombinantes esperada é:",
        "correta": "120 indivíduos, obtidos multiplicando 8% pelo total de 1.500 descendentes.",
        "distratores": [
            "60 indivíduos, considerando apenas uma classe recombinante singular.",
            "240 indivíduos, duplicando a taxa para cobrir ambos os sexos da prole.",
            "80 indivíduos, confundindo centimorgan com número absoluto de descendentes.",
            "1.380 indivíduos, que equivale ao total de descendentes parentais."
        ],
        "res": "Distância de 8 cM $= 8\\%$ de recombinação. Em 1.500 indivíduos: $1.500 \\times 0,08 = 120$ indivíduos recombinantes somados."
    },
    {
        "enunciado": "Quatro genes hipotéticos situam-se no mesmo cromossomo com as distâncias: A–B = 5 cM, B–C = 3 cM, C–D = 6 cM e A–D = 14 cM. A ordem sequencial correta dos quatro locos é:",
        "correta": "A — B — C — D (ou D — C — B — A).",
        "distratores": [
            "B — A — D — C.",
            "A — C — B — D.",
            "C — A — D — B.",
            "D — B — A — C."
        ],
        "res": "Somando as distâncias contíguas: $dist(A,B) + dist(B,C) + dist(C,D) = 5 + 3 + 6 = 14$ cM, o que coincide perfeitamente com a distância máxima $dist(A,D) = 14$ cM. Ordem: A — B — C — D."
    },
    {
        "enunciado": "Um indivíduo heterozigoto Ab/aB foi cruzado com duplo-recessivo ab/ab, originando 800 descendentes, dos quais 64 exibiam o genótipo ab/ab. A taxa de recombinação entre os locos é:",
        "correta": "16%, pois a classe recombinante ab representa 8%, somando 16% com AB.",
        "distratores": [
            "8%, correspondendo à proporção direta da classe fenotípica observada.",
            "32%, quadruplicando o percentual obtido na classe duplamente recessiva.",
            "84%, que reflete a soma combinada dos descendentes de classe parental.",
            "4%, dividindo a fração obtida pela quantidade total de gametas viáveis."
        ],
        "res": "Na configuração trans ($Ab/aB$), o descendente $ab/ab$ é recombinante. Sua frequência é $64 / 800 = 0,08 = 8\\%$. Como existem duas classes recombinantes ($AB$ e $ab$), a taxa total de permuta é $8\\% \\times 2 = 16\\%$."
    },
    {
        "enunciado": "Por qual razão biológica a frequência de recombinação obtida em cruzamentos-teste jamais ultrapassa o limite de 50%, mesmo entre genes muito afastados?",
        "correta": "Porque cada evento de permutação envolve apenas duas das quatro cromátides do bivalente.",
        "distratores": [
            "Porque os quiasmas se dissolvem antes que ocorra a quebra mecânica do DNA.",
            "Porque os centrômeros impedem a migração de mais de dois alelos por célula.",
            "Porque as enzimas de reparo celular restauram 50% das permutas de modo estrito.",
            "Porque cromossomos homólogos repelem-se fortemente durante toda a meiose II."
        ],
        "res": "Em cada quiasma, apenas duas cromátides não irmãs trocam segmentos, enquanto as outras duas permanecem intactas (parentais). Assim, o teto máximo de gametas recombinantes é de 50%."
    },
    {
        "enunciado": "Dois genes situam-se no mesmo cromossomo longo a uma distância estimada de 70 cM. Em um cruzamento-teste, esses genes se comportarão fenotipicamente como se:",
        "correta": "Estivessem em segregação independente mendeliana, gerando 50% de recombinantes.",
        "distratores": [
            "Estivessem em ligação gênica completa, produzindo zero recombinantes na prole.",
            "Apresentassem 70% de recombinantes e apenas 30% de classes fenotípicas parentais.",
            "Fossem genes letais recessivos com mortalidade pré-natal de 100% dos zigotos.",
            "Manifestassem herança mitocondrial com transmissão unicamente materna."
        ],
        "res": "Quando a distância genética ultrapassa 50 cM, ocorrem múltiplos crossing-overs que randomizam as combinações, resultando em 50% de parentais e 50% de recombinantes (comportamento de segregação independente)."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3 passos cognitivos com Scaffolding
    # =========================================================================
    {
        "enunciado": "Três locos ligados A, B e C apresentam distâncias: A–B = 8 cM, B–C = 22 cM e A–C = 14 cM. Identifique a ordem correta dos genes e calcule a distância entre os locos mais externos.",
        "correta": "Ordem B — A — C (ou C — A — B) e distância de 22 cM entre os extremos B e C.",
        "distratores": [
            "Ordem A — B — C e distância de 30 cM entre os extremos A e C.",
            "Ordem A — C — B e distância de 14 cM entre os extremos A e B.",
            "Ordem B — C — A e distância de 22 cM entre os extremos B e A.",
            "Ordem C — B — A e distância de 8 cM entre os extremos C e A."
        ],
        "res": "- **Etapa 1:** A maior distância observada é $dist(B,C) = 22$ cM, indicando que B e C são os locos situados nas extremidades.\n- **Etapa 2:** Verificando o gene central: $dist(B,A) + dist(A,C) = 8 + 14 = 22$ cM. Portanto, A é o loco central, definindo a ordem linear B — A — C com 22 cM entre os extremos."
    },
    {
        "enunciado": "Em um cruzamento-teste de três pontos com tri-híbrido heterozigoto, a progênie é agrupada em 8 classes fenotípicas. As duas classes fenotípicas com menor número de indivíduos correspondem a:",
        "correta": "Descendentes formados por eventos de duplo crossing-over (duplos recombinantes).",
        "distratores": [
            "Descendentes formados sem nenhuma ocorrência de permutação meiótica (parentais).",
            "Indivíduos originados por permuta simples ocorrida exclusivamente no primeiro intervalo.",
            "Indivíduos originados por permuta simples ocorrida exclusivamente no segundo intervalo.",
            "Descendentes resultantes de aberrações cromossômicas numéricas letais."
        ],
        "res": "- **Etapa 1:** A ocorrência simultânea de duas quebras e trocas meióticas independentes é um evento estatisticamente muito mais raro do que permutas simples ou ausência de permuta.\n- **Etapa 2:** Consequentemente, as duas classes quantitativamente mais raras na prole de três pontos identificam de forma inequívoca os duplos recombinantes (duplo crossing-over)."
    },
    {
        "enunciado": "No mesmo experimento de mapeamento genético de três pontos, as duas classes fenotípicas quantitativamente mais numerosas entre os descendentes correspondem a:",
        "correta": "Descendentes que herdaram os cromossomos parentais sem ocorrência de crossing-over.",
        "distratores": [
            "Descendentes que sofreram dupla permuta meiótica simultânea em ambos os intervalos.",
            "Indivíduos gerados por recombinação simples no intervalo de menor distância física.",
            "Classes cromossômicas aneuploides geradas por não disjunção na anáfase II.",
            "Descendentes que sofreram mutação reversa no loco central durante a fertilização."
        ],
        "res": "- **Etapa 1:** Na meiose de organismos com linkage, a maioria dos gametas não sofre crossing-over na região considerada entre os locos estudados.\n- **Etapa 2:** Por representarem a ausência de recombinação na região, as classes parentais aparecem com frequência amplamente superior a todas as demais classes recombinantes."
    },
    {
        "enunciado": "Em um cruzamento-teste de três pontos, identificaram-se as classes parentais A B c e a b C, e as classes de duplo crossing-over A b c e a B C. O gene situado na posição central é:",
        "correta": "O loco B, pois é o único alelo cuja posição relativa se inverteu entre parentais e duplos.",
        "distratores": [
            "O loco A, por ser o marcador de alelo dominante na primeira classe parental.",
            "O loco C, pois manteve o arranjo alélico inalterado em relação ao centrômero.",
            "Indeterminado, sendo necessário conhecer as classes de permuta simples.",
            "Ambos os locos A e C simultaneamente, formando um segmento invertido."
        ],
        "res": "- **Etapa 1:** Comparam-se as classes parentais ($A B c$ e $a b C$) com as classes de duplo crossing-over ($A b c$ e $a B C$). Observa-se que os alelos $A$ e $c$ continuam associados, assim como $a$ e $C$.\n- **Etapa 2:** O único alelo que trocou de filamento foi o do loco $B$ (de $B$ para $b$ e de $b$ para $B$). Pela regra de Sturtevant, o gene que alterna de posição no duplo crossing é obrigatoriamente o central."
    },
    {
        "enunciado": "Em um cromossomo hipotético com a ordenação gênica A — B — C, os intervalos medem respectivamente 10 cM e 15 cM. Supondo ausência absoluta de interferência cromossômica, qual é a taxa percentual prevista para o duplo crossing-over?",
        "correta": "1,5%, obtida pelo produto das probabilidades de recombinação simples (0,10 × 0,15).",
        "distratores": [
            "25%, correspondendo à soma direta das duas distâncias genéticas calculadas.",
            "0,15%, dividindo o produto das taxas pelo número de cromátides do bivalente.",
            "5%, decorrente da subtração entre as distâncias dos intervalos adjacentes.",
            "3%, duplicando a probabilidade teórica para ambos os sexos do cruzamento."
        ],
        "res": "- **Etapa 1:** As frequências decimais de permuta são $FR(A-B) = 0,10$ e $FR(B-C) = 0,15$.\n- **Etapa 2:** Assumindo independência entre os eventos meióticos (sem interferência), a probabilidade simultânea do duplo crossing-over é calculada por multiplicação: $P = 0,10 \\times 0,15 = 0,015 = 1,5\\%$."
    },
    {
        "enunciado": "Se a frequência esperada de duplos recombinantes era de 2,0%, mas na contagem real da prole obteve-se apenas 1,4%, o coeficiente de coincidência (c) dessa região vale:",
        "correta": "0,70 (ou 70%), obtido pela razão entre os duplos observados e os duplos esperados.",
        "distratores": [
            "0,30 (ou 30%), que representa o valor de interferência cromossômica da região.",
            "1,40, dividindo a frequência observada pela unidade de centimorgan.",
            "0,028, multiplicando as frequências decimais observada e teórica.",
            "0,50, indicando equilíbrio estocástico na formação dos quiasmas meióticos."
        ],
        "res": "- **Etapa 1:** O coeficiente de coincidência ($c$) mensura a proporção de duplos crossing-overs que efetivamente ocorreram em relação ao esperado teoricamente.\n- **Etapa 2:** Aplica-se a fórmula matemática: $c = \\text{Duplos Observados} / \\text{Duplos Esperados} = 1,4\\% / 2,0\\% = 0,70$ (ou $70\\%$)."
    },
    {
        "enunciado": "Ao calcular o coeficiente de coincidência entre três genes ligados, obteve-se c = 0,65. O grau de interferência cromossômica (I) dessa região corresponde a:",
        "correta": "0,35 (ou 35%), obtido subtraindo o coeficiente de coincidência da unidade (I = 1 - c).",
        "distratores": [
            "0,65 (ou 65%), pois o grau de interferência é numericamente idêntico a c.",
            "1,65, somando a unidade básica ao coeficiente de coincidência obtido.",
            "0,15, dividindo o valor de c pelo total de intervalos cromossômicos.",
            "Zero, indicando ausência completa de impedimento físico na meiose."
        ],
        "res": "- **Etapa 1:** A interferência cromossômica ($I$) avalia o quanto a ocorrência de uma permuta impede a formação de uma segunda permuta adjacente.\n- **Etapa 2:** A relação entre as métricas é dada por $I = 1 - c$. Substituindo: $I = 1 - 0,65 = 0,35$ (ou $35\\%$ de interferência)."
    },
    {
        "enunciado": "Em um cruzamento de milho envolvendo três genes ligados com distâncias A–B = 10 cM e B–C = 20 cM, analisaram-se 2.000 sementes. Com interferência nula (I = 0), quantos duplos recombinantes são esperados?",
        "correta": "40 sementes, obtidas multiplicando 0,10 × 0,20 pelo total de 2.000 sementes.",
        "distratores": [
            "20 sementes, considerando apenas um dos sentidos de recombinação gênica.",
            "400 sementes, baseando o cálculo na soma simples das frequências decimais.",
            "80 sementes, duplicando o número estimado para sementes de endosperma 3n.",
            "4 sementes, dividindo o produto das taxas pelo número de classes fenotípicas."
        ],
        "res": "- **Etapa 1:** A frequência esperada de duplos recombinantes com $I = 0$ é $FR_{duplo} = 0,10 \\times 0,20 = 0,02$ ($2\\%$).\n- **Etapa 2:** Aplicando essa taxa ao tamanho total da amostra: $2.000 \\times 0,02 = 40$ sementes duplamente recombinantes esperadas."
    },
    {
        "enunciado": "Em um teste genético de três marcadores, a progênie parental revelou as combinações MNp e mnP, enquanto a progênie de menor incidência (duplo crossing) apresentou Mnp e mNP. O loco intermediário dessa sequência é:",
        "correta": "O loco N, pois foi o único que alterou seu acoplamento em relação aos parentais.",
        "distratores": [
            "O loco M, por apresentar alelo dominante na primeira classe parental.",
            "O loco P, por situar-se na extremidade telomérica do braço cromossômico.",
            "Ambos M e P, que inverteram simultaneamente suas fases de ligação.",
            "Nenhum loco, indicando ocorrência de translocação recíproca prévia."
        ],
        "res": "- **Etapa 1:** Comparam-se os parentais ($M N p$ e $m n P$) com os duplos ($M n p$ e $m N P$). Os alelos $M$ e $p$ permanecem juntos, bem como $m$ e $P$.\n- **Etapa 2:** O alelo que trocou de filamento foi o loco $N$ (passou de $N$ para $n$ e de $n$ para $N$). Logo, o gene central é indiscutivelmente o loco N."
    },
    {
        "enunciado": "Uma planta com genótipo cis AB/ab e taxa de permuta de 20% é autofecundada (AB/ab × AB/ab). Qual é a probabilidade esperada de gerar descendentes duplo-homozigotos recessivos (ab/ab)?",
        "correta": "16%, obtida pela fecundação de gametas parentais ab femininos e masculinos (0,40 × 0,40).",
        "distratores": [
            "4%, multiplicando as taxas totais de recombinação de ambos os genitores.",
            "20%, refletindo a taxa direta de crossing-over verificada na espécie.",
            "25%, de acordo com a proporção de homozigose recessiva da Segunda Lei.",
            "1%, caso os alelos recessivos segregassem exclusivamente por mutação."
        ],
        "res": "- **Etapa 1:** Na configuração cis ($AB/ab$) com $FR = 20\\%$, os gametas parentais somam $80\\%$. Portanto, a frequência de gametas $ab$ produzidos é $80\\% / 2 = 40\\%$ ($0,40$).\n- **Etapa 2:** Como a autofecundação envolve óvulos e grãos de pólen da mesma planta, a chance de encontrar $ab$ com $ab$ é: $0,40 \\times 0,40 = 0,16 = 16\\%$."
    },
    {
        "enunciado": "Realizou-se o cruzamento entre dois vegetais de genótipo em repulsão ($Ab/aB$), cuja frequência de recombinação é de 20%. Qual fração teórica dos descendentes gerados manifestará a condição homozigota recessiva plena ($ab/ab$)?",
        "correta": "1%, resultante do encontro de gametas recombinantes ab de cada genitor (0,10 × 0,10).",
        "distratores": [
            "16%, cálculo idêntico ao obtido para cruzamentos em conformação cis.",
            "10%, correspondente à proporção direta de pólen recombinante produzido.",
            "4%, multiplicando as frações parentais reduzidas de ambos os cruzamentos.",
            "25%, assumindo independência alélica completa na formação das sementes."
        ],
        "res": "- **Etapa 1:** Na configuração trans ($Ab/aB$), o gameta $ab$ é recombinante. Como a taxa total de permuta é $20\\%$, a fração de gametas $ab$ é $20\\% / 2 = 10\\%$ ($0,10$).\n- **Etapa 2:** Para formar o zigoto $ab/ab$, deve haver fecundação entre dois gametas $ab$: $0,10 \\times 0,10 = 0,01 = 1\\%$."
    },
    {
        "enunciado": "Em tomateiros, os genes para cor (R/r) e formato do fruto (D/d) distam 14 cM. Uma planta cis RD/rd é cruzada com rd/rd. Em 600 frutos colhidos, quantos frutos recombinantes são esperados?",
        "correta": "84 frutos recombinantes, calculados multiplicando 14% pelo total de 600 frutos.",
        "distratores": [
            "42 frutos, considerando apenas a classe de frutos recombinantes redondos.",
            "168 frutos, duplicando a estimativa de permuta para contemplar ambos os locos.",
            "516 frutos, que representa o contingente de frutos de fenótipo parental.",
            "28 frutos, dividindo a taxa calculada pela quantidade de classes alélicas."
        ],
        "res": "- **Etapa 1:** A distância de 14 cM indica uma frequência total de recombinação de $FR = 14\\%$.\n- **Etapa 2:** No cruzamento-teste, todos os recombinantes manifestam fenótipos recombinantes. Calculando sobre 600 frutos: $600 \\times 0,14 = 84$ frutos recombinantes esperados."
    },
    {
        "enunciado": "Em um teste de progênie com 1.200 descendentes, obtiveram-se: 510 parentais tipo 1, 510 parentais tipo 2, 90 recombinantes tipo 1 e 90 recombinantes tipo 2. A distância entre os locos é de:",
        "correta": "15 cM, calculada dividindo 180 recombinantes por 1.200 descendentes.",
        "distratores": [
            "7,5 cM, considerando apenas uma classe recombinante de 90 indivíduos.",
            "30 cM, duplicando o percentual de indivíduos de genótipo permutado.",
            "85 cM, calculada pela proporção somada das classes parentais obtidas.",
            "18 cM, baseada no valor absoluto somado dos indivíduos recombinantes."
        ],
        "res": "- **Etapa 1:** Soma-se o contingente de descendentes recombinantes: $90 + 90 = 180$ indivíduos recombinantes sobre um total de 1.200 indivíduos.\n- **Etapa 2:** Frequência de recombinação $= (180 / 1.200) \\times 100 = 15\\%$, o que equivale a uma distância genética de 15 cM."
    },
    {
        "enunciado": "Considere uma região cromossômica com quatro marcadores onde P-Q = 10, Q-R = 6, R-S = 8, P-R = 16 e P-S = 24 unidades de recombinação. Determine o comprimento integral do mapa e o arranjo sequencial dos quatro genes:",
        "correta": "24 cM e ordem P — Q — R — S (ou S — R — Q — P).",
        "distratores": [
            "16 cM e ordem Q — P — S — R.",
            "30 cM e ordem P — R — Q — S.",
            "24 cM e ordem P — S — Q — R.",
            "14 cM e ordem R — P — Q — S."
        ],
        "res": "- **Etapa 1:** A maior distância apresentada é $dist(P,S) = 24$ cM, o que estabelece P e S como as extremidades do mapa cromossômico.\n- **Etapa 2:** Somando os segmentos contíguos: $dist(P,Q) + dist(Q,R) + dist(R,S) = 10 + 6 + 8 = 24$ cM. Isso confirma a disposição linear sequencial P — Q — R — S."
    },
    {
        "enunciado": "Se a interferência cromossômica em determinada região de três genes for total (I = 1,0), a quantidade observada de descendentes de duplo crossing-over na progênie será de:",
        "correta": "Zero, pois a ocorrência de uma permuta anula completamente a chance de uma segunda permuta.",
        "distratores": [
            "Igual ao número esperado teoricamente pela multiplicação das distâncias simples.",
            "O dobro da quantidade de descendentes parentais mais numerosos obtidos.",
            "50% da totalidade de descendentes coletados na amostragem experimental.",
            "Inalterada, pois a interferência atua exclusivamente na segregação cromossômica."
        ],
        "res": "- **Etapa 1:** A fórmula da interferência é $I = 1 - c$, onde $c = \\text{Observados} / \\text{Esperados}$. Se $I = 1,0$, temos $1,0 = 1 - c$, logo $c = 0$.\n- **Etapa 2:** Com coeficiente de coincidência nulo ($c = 0$), os duplos crossing-overs observados são rigorosamente iguais a zero."
    },
    {
        "enunciado": "Em uma progênie de 2.500 moscas de um cruzamento de 3 pontos, observaram-se 15 duplos recombinantes. Sabendo que teoricamente eram esperados 25, calcule o grau de interferência (I):",
        "correta": "0,40 (ou 40%), calculado por I = 1 - (15 / 25).",
        "distratores": [
            "0,60 (ou 60%), que corresponde ao coeficiente de coincidência c calculado.",
            "0,10 (ou 10%), dividindo a diferença pelo número de classes recombinantes.",
            "0,25 (ou 25%), baseado no número de duplos recombinantes teoricamente previstos.",
            "Zero, indicando que os 15 duplos recombinantes validam a independência meiótica."
        ],
        "res": "- **Etapa 1:** Calcula-se primeiramente o coeficiente de coincidência: $c = \\text{Duplos Observados} / \\text{Duplos Esperados} = 15 / 25 = 0,60$.\n- **Etapa 2:** O grau de interferência cromossômica é obtido por: $I = 1 - c = 1 - 0,60 = 0,40$ (ou $40\\%$)."
    },
    {
        "enunciado": "Uma fêmea em conformação trans (Ab/aB) foi cruzada com macho recessivo (ab/ab), gerando prole com 41% de fenótipo Ab. Qual é a distância genética estimada entre esses dois genes?",
        "correta": "18 cM, visto que as classes parentais totalizam 82% e os recombinantes 18%.",
        "distratores": [
            "9 cM, considerando apenas a fração de uma classe recombinante singular.",
            "41 cM, confundindo o percentual fenotípico parental com distância cartográfica.",
            "82 cM, somando as duas classes fenotípicas parentais maioritárias.",
            "25 cM, calculada pela hipótese de segregação independente clássica."
        ],
        "res": "- **Etapa 1:** Na fêmea trans ($Ab/aB$), os genótipos $Ab$ e $aB$ são parentais. Se $Ab = 41\\%$, então $aB$ também equivale a $41\\%$, somando $82\\%$ de parentais.\n- **Etapa 2:** A frequência total de recombinação é a fração restante: $100\\% - 82\\% = 18\\%$. Portanto, a distância cartográfica é de 18 cM."
    },
    {
        "enunciado": "Dois genes E e F distam 26 cM. Ao analisar 100 células germinativas diploides que completaram a meiose, quantas dessas células sofreram evento de crossing-over nesse segmento cromossômico?",
        "correta": "52 células, visto que a taxa meiótica de células com quiasma é o dobro da taxa de recombinação.",
        "distratores": [
            "26 células, assumindo equivalência direta entre permuta celular e gametas formados.",
            "13 células, dividindo a distância genética observada pela metade.",
            "100 células, pois a meiose recombina obrigatoriamente todas as tétrades formadas.",
            "74 células, calculando o complemento percentual dos gametas não permutados."
        ],
        "res": "- **Etapa 1:** Cada célula que realiza crossing-over produz 2 gametas recombinantes e 2 gametas parentais entre os 4 formados (metade de seus gametas são recombinantes).\n- **Etapa 2:** Para produzir $FR = 26\\%$ de gametas recombinantes, a proporção de células com permuta deve ser o dobro: $2 \\times 26\\% = 52\\%$. Em 100 células meióticas, exatamente 52 sofreram crossing-over."
    },
    {
        "enunciado": "Em um mapa cromossômico de 3 pontos M — N — P, as distâncias são M–N = 6 cM e N–P = 10 cM. Sabendo que o coeficiente de coincidência é c = 0,75, qual é a frequência real de duplos recombinantes?",
        "correta": "0,45%, obtida multiplicando 0,06 × 0,10 × 0,75.",
        "distratores": [
            "0,60%, que seria a frequência teórica esperada em ausência de interferência.",
            "4,5%, deslocando incorretamente a vírgula das porcentagens decimais.",
            "1,6%, baseada na soma das distâncias atenuada pelo coeficiente de coincidência.",
            "0,75%, igualando a frequência final ao valor do coeficiente de coincidência."
        ],
        "res": "- **Etapa 1:** A frequência teórica esperada de duplos crossing-overs sem interferência é $FR_{esperada} = 0,06 \\times 0,10 = 0,006$ ($0,60\\%$).\n- **Etapa 2:** Ajustando com o coeficiente de coincidência ($c = 0,75$): $FR_{real} = 0,006 \\times 0,75 = 0,0045 = 0,45\\%$."
    },
    {
        "enunciado": "Com três genes G, H e K, obtiveram-se as taxas simples: G–H = 8%, H–K = 10% e G–K = 18%. Em 4.000 descendentes de cruzamento-teste com interferência I = 25%, quantos duplos recombinantes são esperados?",
        "correta": "24 indivíduos, calculados por 4.000 × (0,08 × 0,10) × (1 - 0,25).",
        "distratores": [
            "32 indivíduos, correspondente ao cálculo sem incidência de interferência meiótica.",
            "8 indivíduos, multiplicando a taxa simples de menor distância pela interferência.",
            "60 indivíduos, somando as probabilidades decimais ajustadas pelo tamanho amostral.",
            "16 indivíduos, deduzindo a fração de interferência diretamente da amostra."
        ],
        "res": "- **Etapa 1:** A frequência esperada sem interferência é $0,08 \\times 0,10 = 0,008$. Com interferência $I = 0,25$, o coeficiente de coincidência é $c = 1 - 0,25 = 0,75$.\n- **Etapa 2:** A frequência real é $0,008 \\times 0,75 = 0,006$ ($0,6\\%$). Em 4.000 indivíduos: $4.000 \\times 0,006 = 24$ descendentes de duplo crossing-over esperados."
    }
]

def validar_regras():
    print(f"[INFO] Total de questões cadastradas: {len(raw_questoes)}")
    assert len(raw_questoes) == 60, f"Erro: esperava 60 questões, obteve {len(raw_questoes)}"
    
    # 1. Checagem de tamanho dos enunciados e alternativas
    for idx, q in enumerate(raw_questoes, 1):
        enun_len = len(q["enunciado"])
        if enun_len > 500:
            print(f"[ALERTA] Q{idx}: Enunciado longo ({enun_len} chars)")
        cor_len = len(q["correta"])
        if cor_len > 250:
            print(f"[ALERTA] Q{idx}: Correta longa ({cor_len} chars): {q['correta'][:60]}")
        for d_i, dist in enumerate(q["distratores"]):
            d_len = len(dist)
            if d_len > 250:
                print(f"[ALERTA] Q{idx}: Distrator {d_i+1} longo ({d_len} chars): {dist[:60]}")
                
    # 2. Checagem de similaridade pairwise entre enunciados
    enunciados = [(i+1, q["enunciado"]) for i, q in enumerate(raw_questoes)]
    max_r = 0.0
    pior_par = None
    for i in range(len(enunciados)):
        for j in range(i+1, len(enunciados)):
            r = difflib.SequenceMatcher(None, enunciados[i][1], enunciados[j][1]).ratio()
            if r > max_r:
                max_r = r
                pior_par = (enunciados[i][0], enunciados[j][0], enunciados[i][1][:50], enunciados[j][1][:50])
                
    print(f"[INFO] Maior similaridade entre enunciados: {max_r:.1%} (Par Q{pior_par[0]} vs Q{pior_par[1]})")
    if max_r >= 0.60:
        print(f"[ERRO CRÍTICO] Similaridade >= 60%! Ajuste os enunciados antes de prosseguir.")
        sys.exit(1)
        
    # 3. Checagem de Scaffolding nas questões 41 a 60
    for idx in range(40, 60):
        res = raw_questoes[idx]["res"]
        if "- **Etapa 1:**" not in res or "- **Etapa 2:**" not in res:
            print(f"[ERRO CRÍTICO] Q{idx+1} não possui Scaffolding obrigatório (Etapa 1 e Etapa 2)!")
            sys.exit(1)
            
    print("[OK] Todas as pré-validações passaram com sucesso!")

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Ligação Gênica (Linkage), Recombinação Homóloga (Crossing-Over) e Mapeamento Genético Cromossômico"')
    linhas.append('ebook_fonte: "em-bio-c45-obj1-ligacao-genica-linkage-mapeamento.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Ligação Gênica, Recombinação e Mapeamento Cromossômico")
    linhas.append("")

    gabarito_contagem = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}

    for i, q in enumerate(raw_questoes):
        idx = i + 1
        if idx == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif idx == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif idx == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        dif = "basico" if idx <= 20 else ("intermediario" if idx <= 40 else "dificil")
        hab = "EM13CNT202" if idx % 2 != 0 else "EM13CNT301"

        target_letra = letras[i % 5]
        target_idx = i % 5
        gabarito_contagem[target_letra] += 1

        alts_lista = [None] * 5
        alts_lista[target_idx] = q["correta"]

        dist_idx = 0
        for pos in range(5):
            if pos != target_idx:
                alts_lista[pos] = q["distratores"][dist_idx]
                dist_idx += 1

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: ligacao-genica-linkage-mapeamento -->")
        linhas.append(f"### Questão {idx}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")
        for l_idx, l in enumerate(["a", "b", "c", "d", "e"]):
            linhas.append(f"{l}) {alts_lista[l_idx]}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {target_letra}")
        if idx <= 40:
            linhas.append(f"**Resolução:** {q['res']}")
        else:
            linhas.append("**Resolução Detalhada:**")
            linhas.append(q["res"])
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("1. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("3. GRIFFITHS, Anthony J. F. et al. *Introdução à Genética*. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("4. MORGAN, Thomas Hunt. *The Theory of the Gene*. New Haven: Yale University Press, 1926.")
    linhas.append("5. STURTEVANT, Alfred Henry. The linear arrangement of six sex-linked factors in Drosophila. *Journal of Experimental Zoology*, v. 14, n. 1, p. 43-59, 1913.")
    linhas.append("")

    print(f"[INFO] Distribuição do gabarito: {gabarito_contagem}")
    return "\n".join(linhas)

if __name__ == "__main__":
    validar_regras()
    markdown_content = gerar_markdown()
    
    draft_path = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c45.md"
    dest_path = r"content/medio/volume-unico/biologia/cap-45-ligacao-genica-linkage-mapeamento/ebooks/em-bio-c45-obj1-ligacao-genica-linkage-mapeamento-exercicios.md"
    
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(markdown_content)
        
    print(f"[OK] Rascunho temporário gerado em: {draft_path}")
    print("[INFO] Executando validador_educamob.py...")
    
    cmd = [sys.executable, "validador_educamob.py", draft_path, dest_path]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
        
    if res.returncode == 0:
        print("[SUCESSO] Capítulo 45 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

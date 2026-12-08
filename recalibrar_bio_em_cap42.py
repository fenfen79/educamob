# -*- coding: utf-8 -*-
"""
Script de Recalibração Pedagógica - Biologia Ensino Médio
Capítulo 42: Genética II - Segunda Lei de Mendel e Variações da Dominância
Adequação rigorosa à faixa etária de 15 a 17 anos (Padrão ENEM / Vestibulares).
Balanceamento perfeito: 12 A, 12 B, 12 C, 12 D, 12 E (ciclo A-B-C-D-E).
"""

import sys
import os
import subprocess

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — TEM QUE SER FÁCIL (1 passo cognitivo)
    # =========================================================================
    {
        "enunciado": "A Segunda Lei de Mendel, também conhecida como Lei da Segregação Independente, estabelece fundamentalmente que:",
        "correta": "Fatores para duas ou mais características se separam de forma independente na formação dos gametas.",
        "distratores": [
            "Dois alelos para o mesmo caráter sempre se fundem no sangue gerando um terceiro gene mutante.",
            "Genes dominantes impedem a ocorrência da meiose em indivíduos com genótipo duplo-heterozigoto.",
            "Todas as características herdadas de um genitor trafegam unidas em um único cromossomo celular.",
            "A cor da semente determina de forma obrigatória a textura da casca em todas as plantas da prole."
        ],
        "res": "A Segunda Lei de Mendel estabelece que os pares de alelos localizados em pares de cromossomos homólogos diferentes se segregam de maneira totalmente independente durante a meiose."
    },
    {
        "enunciado": "Para que dois pares de genes obedeçam rigorosamente à Segunda Lei de Mendel, é condição obrigatória que eles:",
        "correta": "Estejam localizados em pares diferentes de cromossomos homólogos (genes não ligados).",
        "distratores": [
            "Ocupem exatamente o mesmo lócus no mesmo filamento de DNA mitocondrial materno.",
            "Apresentem dominância incompleta e condicionem fenótipos letais embrionários.",
            "Sejam codificados por moléculas de RNA transportador presentes no estroma cloroplastidial.",
            "Manifestem-se exclusivamente em indivíduos homozigotos de linhagens puras estéreis."
        ],
        "res": "A segregação independente só ocorre se os genes estiverem em cromossomos homólogos distintos; caso estejam no mesmo cromossomo, dizemos que estão em ligação gênica (linkage)."
    },
    {
        "enunciado": "No experimento de diibridismo de Mendel com ervilhas puras (VVRR x vvrr), qual é o fenótipo e genótipo das plantas da geração F1?",
        "correta": "100% de sementes amarelas e lisas com genótipo duplo-heterozigoto (VvRr).",
        "distratores": [
            "50% de sementes verdes rugosas e 50% de sementes amarelas lisas homozigotas.",
            "100% de sementes verdes e lisas com genótipo homozigoto recessivo duplo (vvrr).",
            "75% de sementes amarelas lisas e 25% de sementes verdes rugosas parentais puras.",
            "100% de sementes com casca de coloração intermediária marrom e superfície espinhosa."
        ],
        "res": "O cruzamento entre linhagens puras dominantes (VVRR) e recessivas (vvrr) gera 100% de descendentes duplo-heterozigotos (VvRr), manifestando ambos os fenótipos dominantes: amarelo e liso."
    },
    {
        "enunciado": "Quantos tipos geneticamente diferentes de gametas uma planta de ervilha duplo-heterozigota (VvRr) é capaz de produzir?",
        "correta": "Quatro tipos de gametas em proporções iguais de 25%: VR, Vr, vR e vr.",
        "distratores": [
            "Dois tipos de gametas apenas: VR e vr em proporções equivalentes de 50%.",
            "Apenas um único tipo de gameta unificado contendo a totalidade dos alelos (VvRr).",
            "Oito tipos de gametas diferentes com frequências oscilando conforme a estação do ano.",
            "Dezesseis tipos de gametas distintos correspondentes às casas do quadro de Punnett."
        ],
        "res": "Pela fórmula $2^n$ (onde $n=2$ pares heterozigotos), temos $2^2 = 4$ tipos de gametas: VR, Vr, vR e vr, produzidos na proporção de 1:1:1:1 (25% cada)."
    },
    {
        "enunciado": "Ao promover a autofecundação dos híbridos F1 (VvRr x VvRr), qual é a clássica proporção FENOTÍPICA obtida na geração F2?",
        "correta": "9 amarelas/lisas : 3 amarelas/rugosas : 3 verdes/lisas : 1 verde/rugosa (9:3:3:1).",
        "distratores": [
            "1 amarela/lisa : 2 amarelas/rugosas : 1 verde/rugosa com proporção 1:2:1.",
            "3 amarelas/lisas para 1 verde/rugosa sem o aparecimento de classes recombinantes.",
            "1:1:1:1 distribuídas em partes perfeitamente idênticas de 25% para cada fenótipo.",
            "12 amarelas/lisas para 4 verdes/rugosas sem qualquer tipo de semente intermediária."
        ],
        "res": "O cruzamento diíbrido $VvRr \times VvRr$ gera a proporção fenotípica mendeliana 9:3:3:1, correspondente a 9 dominantes nos dois caracteres, 3 dominantes no primeiro e recessivos no segundo, 3 vice-versa e 1 duplo-recessivo."
    },
    {
        "enunciado": "Na geração F2 do diibridismo de Mendel (9:3:3:1), quais são os fenótipos considerados RECOMBINANTES em relação aos genitores puros iniciais?",
        "correta": "Sementes amarelas/rugosas e sementes verdes/lisas.",
        "distratores": [
            "Sementes amarelas/lisas e sementes verdes/rugosas.",
            "Apenas as sementes amarelas e lisas com genótipo duplo-dominante puro.",
            "Apenas as sementes verdes e rugosas com genótipo duplo-recessivo puro.",
            "Sementes de casca cinza e flores púrpuras obtidas por polinização aberta."
        ],
        "res": "Os fenótipos parentais originais eram amarelo-liso e verde-rugoso. Os fenótipos recombinantes são as novas combinações que surgem em F2: amarelo-rugoso (3/16) e verde-liso (3/16)."
    },
    {
        "enunciado": "A base citológica da Segunda Lei de Mendel reside em qual evento específico da divisão meiótica celular?",
        "correta": "Orientação e alinhamento aleatório e independente dos pares de cromossomos homólogos na Metáfase I.",
        "distratores": [
            "Separação das cromátides-irmãs com clivagem dos centrômeros na Anáfase II da meiose.",
            "Duplicação semiconservativa das moléculas de ácido desoxirribonucleico na fase S.",
            "Degradação da carioteca e dos nucléolos pelas enzimas lisossômicas na telófase mitótica.",
            "Condensação forçada dos ribossomos nas proximidades das pontes citoplasmáticas dos gametas."
        ],
        "res": "Na Metáfase I, a disposição dos pares homólogos na placa metafásica é totalmente aleatória e independente para cada par, garantindo que os alelos maternos e paternos se misturem livremente nos gametas."
    },
    {
        "enunciado": "Quantos tipos diferentes de gametas um indivíduo com o genótipo AaBbCc pode produzir, sabendo que os três genes segregam de forma independente?",
        "correta": "8 tipos de gametas, calculados pela regra geral de $2^n$ ($2^3 = 8$).",
        "distratores": [
            "3 tipos de gametas, correspondentes aos três pares de genes herdados dos genitores.",
            "6 tipos de gametas, multiplicando o número de alelos pela quantidade de loci gênicos.",
            "16 tipos de gametas, elevando a quantidade de alelos ao número de divisões meióticas.",
            "Apenas 2 tipos de gametas, contendo unicamente os alelos dominantes ou os recessivos."
        ],
        "res": "A fórmula matemática para o número de gametas formados por um genótipo é $2^n$, onde $n$ é o número de pares heterozigotos. Para AaBbCc, temos $n=3$, portanto $2^3 = 8$ tipos de gametas."
    },
    {
        "enunciado": "Em um cruzamento-teste de um indivíduo duplo-heterozigoto (AaBb x aabb) com genes independentes, qual proporção fenotípica é esperada na prole?",
        "correta": "1:1:1:1 (25% para cada uma das quatro classes fenotípicas possíveis).",
        "distratores": [
            "9:3:3:1, reproduzindo a proporção da autofecundação da geração F1.",
            "3:1, prevalecendo unicamente a relação de dominância do primeiro gene.",
            "1:2:1, correspondente à distribuição típica de dominância incompleta.",
            "100% de indivíduos fenotipicamente dominantes para ambos os caracteres."
        ],
        "res": "Como o genitor recessivo (aabb) só produz gametas ab, a prole reflete diretamente a proporção dos 4 tipos de gametas produzidos pelo heterozigoto (AB, Ab, aB, ab), gerando a razão 1:1:1:1."
    },
    {
        "enunciado": "Na flor maravilha (Mirabilis jalapa), o cruzamento entre plantas de flores vermelhas (VV) e flores brancas (BB) gera plantas de flores rosas (VB). Esse padrão é chamado de:",
        "correta": "Dominância incompleta (ou herança intermediária).",
        "distratores": [
            "Codominância estrita de antígenos.",
            "Epistasia dominante com efeito letal.",
            "Pleiotropia em genes ligados ao sexo.",
            "Segregação independente clássica de Mendel."
        ],
        "res": "Na dominância incompleta, nenhum dos alelos domina totalmente o outro; o heterozigoto manifesta um fenótipo intermediário (rosa) entre os homozigotos parentais (vermelho e branco)."
    },
    {
        "enunciado": "Ao cruzar entre si plantas de flores rosas (VB x VB) de Mirabilis jalapa, qual proporção fenotípica é obtida na geração seguinte?",
        "correta": "1 vermelha : 2 rosas : 1 branca (1:2:1).",
        "distratores": [
            "3 vermelhas : 1 branca (3:1).",
            "1 vermelha : 1 branca (1:1).",
            "100% de plantas com flores rosas híbridas.",
            "9 vermelhas : 3 rosas : 3 brancas : 1 amarela."
        ],
        "res": "Na dominância incompleta, as proporções genotípica e fenotípica são coincidentes: 1/4 VV (vermelha) : 2/4 VB (rosa) : 1/4 BB (branca), resultando na clássica proporção 1:2:1."
    },
    {
        "enunciado": "A codominância difere da dominância incompleta porque, na codominância, o indivíduo heterozigoto:",
        "correta": "Expressa integral e simultaneamente os fenótipos dos dois alelos parentais, sem fenótipo intermediário.",
        "distratores": [
            "Apresenta um fenótipo intermediário com mistura homogênea dos pigmentos originais.",
            "Inativa completamente um dos alelos por metilação em todas as células do corpo.",
            "Morre ainda durante as fases iniciais do desenvolvimento embrionário no útero.",
            "Manifesta apenas o fenótipo do alelo herdado exclusivamente através do pai biológico."
        ],
        "res": "Na codominância, ambos os alelos se expressam plenamente ao mesmo tempo. Exemplo: gado com pelos vermelhos e brancos misturados (pelagem ruã) ou o grupo sanguíneo MN humano."
    },
    {
        "enunciado": "No sistema de grupos sanguíneos MN humano, os indivíduos heterozigotos ($L^M L^N$) exibem em suas hemácias:",
        "correta": "Tanto o antígeno M quanto o antígeno N simultaneamente em sua superfície de membrana.",
        "distratores": [
            "Apenas o antígeno M, sendo o alelo $L^M$ completamente dominante sobre o alelo $L^N$.",
            "Apenas o antígeno N, sendo o alelo $L^N$ epistático sobre o alelo materno $L^M$.",
            "Um antígeno novo e híbrido de formato intermediário inexistente nos genitores.",
            "Nenhum antígeno de membrana, comportando-se exatamente como o sangue tipo O do sistema ABO."
        ],
        "res": "O sistema MN é um exemplo clássico de codominância: heterozigotos ($L^M L^N$) produzem ambas as glicoproteínas de membrana M e N em quantidades equivalentes nas hemácias."
    },
    {
        "enunciado": "A pleiotropia é um fenômeno genético caracterizado pela situação em que:",
        "correta": "Um único gene influencia e altera duas ou mais características fenotípicas distintas no organismo.",
        "distratores": [
            "Vários pares de genes interagem para determinar uma única característica fenotípica contínua.",
            "Um gene localizado em um cromossomo impede a expressão de outro gene em cromossomo diferente.",
            "Apenas genes ligados ao cromossomo sexual masculino conseguem sofrer mutações pontuais.",
            "A taxa de replicação do DNA celular dobra a cada ciclo de mitose no tecido muscular estriado."
        ],
        "res": "Diz-se que há pleiotropia quando uma única mutação ou par de alelos desencadeia múltiplos efeitos fenotípicos em sistemas e órgãos diferentes do corpo."
    },
    {
        "enunciado": "Um exemplo clássico de pleiotropia na espécie humana é a anemia falciforme, na qual uma mutação na cadeia beta da hemoglobina provoca:",
        "correta": "Hemácias em foice, oclusão vascular dolorosa, danos em múltiplos órgãos e proteção contra malária em heterozigotos.",
        "distratores": [
            "Apenas uma leve alteração na cor dos dentes sem nenhum reflexo no sangue ou vasos corporais.",
            "Crescimento longitudinal contínuo dos ossos dos membros superiores após a puberdade adulta.",
            "Hipertrofia da glândula tireoide motivada por carência alimentar crônica de sais de iodo.",
            "Paralisia motora transitória que afeta unicamente os músculos dos dedos indicadores das mãos."
        ],
        "res": "A alteração na hemoglobina HbS altera a forma dos eritrócitos, gerando anemia hemolítica, dores ósseas, infartos esplênicos e, adicionalmente, conferindo resistência à infecção por Plasmodium falciparum."
    },
    {
        "enunciado": "O conceito genético de penetrância incompleta refere-se à situação em que:",
        "correta": "Indivíduos portadores do genótipo correspondente não chegam a manifestar o fenótipo esperado.",
        "distratores": [
            "O fenótipo se manifesta em intensidades variáveis entre os indivíduos afetados de uma família.",
            "O gene mutante é obrigatoriamente transmitido apenas para os descendentes do sexo feminino.",
            "Todos os alelos dominantes são eliminados do núcleo celular pelas enzimas do fuso mitótico.",
            "Os cromossomos homólogos se recusam a parear durante a prófase da primeira divisão meiótica."
        ],
        "res": "Penetrância incompleta ocorre quando uma porcentagem dos portadores de determinado genótipo (como um gene dominante) simplesmente não expressa a característica no fenótipo."
    },
    {
        "enunciado": "A expressividade variável difere da penetrância incompleta porque a expressividade mede:",
        "correta": "O grau ou a intensidade da manifestação clínica do fenótipo entre os indivíduos que o expressam.",
        "distratores": [
            "A proporção de indivíduos que transmitem o alelo através de espermatozoides flagelados.",
            "A capacidade dos cromossomos sexuais em anular anomalias de genes autossômicos celulares.",
            "A velocidade em que a enzima polimerase sintetiza as fitas de RNA durante a interfase.",
            "A frequência estatística com que um par de homólogos sofre permutações na primeira divisão."
        ],
        "res": "Enquanto a penetrância é um fenômeno de 'tudo ou nada' (manifesta ou não manifesta), a expressividade variável quantifica a severidade ou o grau de manifestação do traço fenotípico."
    },
    {
        "enunciado": "Em porquinhos-da-índia, pelo preto (B) domina sobre marrom (b), e pelo curto (S) domina sobre longo (s). Quantos gametas diferentes pode formar um indivíduo BBSS?",
        "correta": "Apenas 1 tipo de gameta (BS), pois o indivíduo é homozigoto para ambos os genes ($2^0 = 1$).",
        "distratores": [
            "2 tipos de gametas distintos (BS e bs) produzidos em partes perfeitamente idênticas.",
            "4 tipos de gametas diferentes correspondentes a todas as combinações de alelos maiúsculos.",
            "8 tipos de gametas gerados por permutações meióticas no interior das células foliculares.",
            "16 tipos de gametas com frequências variáveis dependendo da alimentação do animal."
        ],
        "res": "Por ser homozigoto em ambos os loci (BB e SS), não há pares heterozigotos ($n=0$). Pela regra $2^n = 2^0 = 1$, o indivíduo produz exclusivamente gametas contendo os alelos BS."
    },
    {
        "enunciado": "Ao cruzar duas linhagens puras de porquinhos-da-índia, preto/curto (BBSS) com marrom/longo (bbss), a geração F1 será:",
        "correta": "100% de animais com pelo preto e curto, todos de genótipo heterozigoto BbSs.",
        "distratores": [
            "50% de filhotes pretos de pelo longo e 50% de filhotes marrons de pelo curto.",
            "100% de animais com pelo marrom e longo com genótipo homozigoto recessivo duplo.",
            "75% de animais pretos e curtos e 25% de animais marrons e longos parentais puros.",
            "100% de filhotes com manchas rajadas de pelos marrons, brancos e pretos mesclados."
        ],
        "res": "Os animais parentais puros produzem gametas BS e bs, gerando descendentes F1 100% duplo-heterozigotos (BbSs), com fenótipo dominante (preto e curto)."
    },
    {
        "enunciado": "Qual proporção genotípica é esperada na geração F2 para o genótipo duplo-homozigoto recessivo (vvrr) no cruzamento diíbrido de Mendel?",
        "correta": "1/16 (cerca de 6,25%), correspondendo a um único quadrado entre as 16 combinações de Punnett.",
        "distratores": [
            "1/4 (25%), correspondendo à proporção fenotípica das sementes de coloração verde pura.",
            "3/16 (18,75%), aplicando a proporção de indivíduos com fenótipos recombinantes novos.",
            "9/16 (56,25%), somando a totalidade de indivíduos que manifestam alelos dominantes.",
            "1/8 (12,5%), calculando o produto da segregação meiótica simples de um único par de genes."
        ],
        "res": "O cruzamento $VvRr \times VvRr$ gera 16 combinações possíveis no quadro de Punnett, das quais apenas uma resulta na união de gametas vr com vr, gerando o genótipo vvrr com probabilidade de $1/16$."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — DIFICULDADE MÉDIA (2 passos)
    # =========================================================================
    {
        "enunciado": "Em um cruzamento diíbrido AaBb x AaBb com segregação independente e dominância completa, qual é a probabilidade de um descendente apresentar fenótipo DUPLO-DOMINANTE (A_B_)?",
        "correta": "9/16 (ou 56,25%), multiplicando a chance de ser A_ (3/4) pela chance de ser B_ (3/4).",
        "distratores": [
            "3/16 (ou 18,75%), correspondendo à probabilidade de expressão de apenas um caráter dominante.",
            "1/16 (ou 6,25%), calculando a probabilidade de expressão do fenótipo duplo-recessivo.",
            "1/4 (ou 25%), aplicando a proporção de homozigose dominante esperada no monoibridismo.",
            "1/2 (ou 50%), somando as probabilidades de cada par heterozigoto considerado isoladamente."
        ],
        "res": "Como os genes segregam de forma independente, podemos analisar cada par separadamente: a chance de exibir o fenótipo dominante para o gene A é de $3/4$, e para o gene B também é de $3/4$. Pela regra do E: $3/4 \times 3/4 = 9/16$ (56,25%)."
    },
    {
        "enunciado": "Qual é a probabilidade de o mesmo cruzamento AaBb x AaBb gerar um descendente com o fenótipo dominante para o primeiro caráter E recessivo para o segundo (A_bb)?",
        "correta": "3/16 (ou 18,75%), multiplicando a chance de ser A_ (3/4) pela chance de ser bb (1/4).",
        "distratores": [
            "9/16 (ou 56,25%), calculando a fração de indivíduos que expressam o alelo dominante.",
            "1/16 (ou 6,25%), correspondendo à chance de homozigose recessiva em ambos os loci.",
            "1/8 (ou 12,5%), somando a probabilidade dos dois caracteres e dividindo pelo total.",
            "1/4 (ou 25%), aplicando a fração observada no cruzamento-teste de duplo-híbridos."
        ],
        "res": "Para obter o fenótipo A_bb: $P(A\_) = 3/4$ e $P(bb) = 1/4$. Multiplicando as probabilidades independentes: $3/4 \times 1/4 = 3/16$ (18,75%)."
    },
    {
        "enunciado": "Em cães labradores, a textura do pelo pode ser áspera (W, dominante) ou lisa (w, recessivo), e o porte pode ser grande (G, dominante) ou pequeno (g, recessivo). Do cruzamento entre dois animais duplo-heterozigotos (WwGg x WwGg), qual é a chance de nascer um filhote com pelo liso E porte grande (wwG_)?",
        "correta": "3/16 (ou 18,75%), calculada pelo produto de $P(ww) = 1/4$ por $P(G\_) = 3/4$.",
        "distratores": [
            "9/16 (ou 56,25%), correspondendo à probabilidade de nascer com pelo áspero e grande porte.",
            "1/16 (ou 6,25%), calculando a probabilidade de nascer um filhote com pelo liso e pequeno porte.",
            "1/4 (ou 25%), aplicando a proporção mendeliana esperada para segregação monoíbrida simples.",
            "1/2 (ou 50%), somando a probabilidade de heterozigose para ambos os caracteres analisados."
        ],
        "res": "A análise independente dos dois loci dá: $P(ww) = 1/4$ e $P(G\_) = 3/4$. Aplicando a regra do produto: $1/4 \times 3/4 = 3/16$ (18,75%)."
    },
    {
        "enunciado": "Em um criatório de aves, o cruzamento entre dois galos de plumagem preta e crista em noz (BbNn x BbNn) gerou uma ninhada. Qual é a probabilidade de nascer uma ave duplo-homozigota (seja dominante ou recessiva em cada par: por exemplo, BBNN, BBnn, bbNN ou bbnn)?",
        "correta": "1/4 (ou 25%), pois a chance de ser homozigoto no primeiro par é 1/2 e no segundo par é 1/2 ($1/2 \times 1/2 = 1/4$).",
        "distratores": [
            "1/16 (ou 6,25%), considerando unicamente a formação de descendentes duplo-homozigotos dominantes.",
            "1/8 (ou 12,5%), calculando o produto da segregação de genes com efeito epistático dominante.",
            "9/16 (ou 56,25%), correspondendo à probabilidade de manifestação de caracteres dominantes.",
            "1/2 (ou 50%), somando as frações fenotípicas dos descendentes viáveis do cruzamento."
        ],
        "res": "Para cada par heterozigoto ($Bb \times Bb$), a probabilidade de ser homozigoto ($BB$ ou $bb$) é $1/4 + 1/4 = 1/2$. Como os genes segregam independentemente: $1/2 \times 1/2 = 1/4$ (25%)."
    },
    {
        "enunciado": "Ao analisar a meiose de uma linhagem com o arranjo genotípico AABbCcDdEE distribuído em cinco pares de homólogos autônomos, qual é a diversidade total de combinações gaméticas que pode ser gerada?",
        "correta": "8 tipos de gametas, pois há 3 pares heterozigotos (Bb, Cc, Dd), resultando em $2^3 = 8$.",
        "distratores": [
            "16 tipos de gametas, elevando o número de genes à potência da quantidade de cromossomos.",
            "32 tipos de gametas, aplicando a fórmula $2^n$ sobre a totalidade de alelos da célula.",
            "5 tipos de gametas, correspondentes aos cinco genes descritos no genótipo diploide.",
            "4 tipos de gametas, desconsiderando os pares que possuem alelos dominantes expressos."
        ],
        "res": "O número de gametas diferentes é dado por $2^n$, onde $n$ é apenas a quantidade de pares em heterozigose. No genótipo AABbCcDdEE, os heterozigotos são Bb, Cc e Dd ($n=3$). Os pares AA e EE são homozigotos e não aumentam a diversidade. Assim: $2^3 = 8$ tipos."
    },
    {
        "enunciado": "Do cruzamento entre um indivíduo AaBbCc e outro aabbcc, qual proporção da descendência apresentará o genótipo AaBbCc exatamente igual ao do primeiro genitor?",
        "correta": "1/8 (ou 12,5%), multiplicando a chance de heterozigose em cada um dos três genes ($1/2 \times 1/2 \times 1/2$).",
        "distratores": [
            "1/4 (ou 25%), aplicando a probabilidade direta de segregação de dois pares heterozigotos.",
            "1/16 (ou 6,25%), considerando a prole total esperada em um cruzamento com quatro alelos.",
            "1/64 (cerca de 1,56%), calculando a probabilidade de homozigose em todos os loci gênicos.",
            "100%, pois o genitor recessivo sempre replica integralmente o genótipo do parceiro."
        ],
        "res": "O genitor aabbcc só produz gametas abc. O genitor AaBbCc produz 8 tipos de gametas em frequências iguais de 1/8 cada. O genótipo AaBbCc só se forma quando o gameta ABC do primeiro genitor é fecundado por abc, ocorrendo com probabilidade de $1/8$ (12,5%)."
    },
    {
        "enunciado": "Na herança da cor da pelagem de bovinos da raça Shorthorn, o alelo R determina cor vermelha e o alelo B determina cor branca, ocorrendo codominância. Heterozigotos (RB) possuem pelagem ruã. Ao cruzar dois animais ruãos (RB x RB), qual é a proporção de filhotes de pelagem vermelha, ruã e branca?",
        "correta": "1 vermelho : 2 ruãos : 1 branco (25% vermelhos, 50% ruãos e 25% brancos).",
        "distratores": [
            "3 vermelhos : 1 branco sem a ocorrência de nenhum descendente com pelagem ruã.",
            "1 vermelho : 1 branco com ausência completa de filhotes portadores de manchas.",
            "100% de animais de pelagem ruã idênticos aos genitores da geração parental cruzada.",
            "9 vermelhos : 3 ruãos : 3 claros : 1 branco conforme a Segunda Lei de Mendel."
        ],
        "res": "Na codominância, o cruzamento entre dois heterozigotos ($RB \times RB$) produz: 1/4 RR (vermelho), 2/4 RB (ruão) e 1/4 BB (branco), gerando uma proporção fenotípica de 1:2:1."
    },
    {
        "enunciado": "Em um hospital, um homem do grupo sanguíneo M ($L^M L^M$) casa-se com uma mulher do grupo sanguíneo N ($L^N L^N$). Qual grupo sanguíneo terão todos os filhos desse casal?",
        "correta": "100% pertencerão ao grupo MN ($L^M L^N$), expressando codominantemente ambos os antígenos nas hemácias.",
        "distratores": [
            "50% pertencerão ao grupo M e 50% pertencerão ao grupo N por segregação meiótica direta.",
            "100% pertencerão ao grupo M, pois o alelo $L^M$ é completamente dominante sobre o alelo $L^N$.",
            "75% pertencerão ao grupo MN e 25% pertencerão ao grupo O sem antígenos de membrana.",
            "100% pertencerão a um grupo nulo incapaz de produzir glicoproteínas de superfície celular."
        ],
        "res": "O pai só produz gametas com o alelo $L^M$ e a mãe só produz gametas com o alelo $L^N$. Todos os descendentes herdam $L^M$ do pai e $L^N$ da mãe, sendo 100% do grupo MN ($L^M L^N$)."
    },
    {
        "enunciado": "Se dois indivíduos heterozigotos do grupo MN ($L^M L^N \times L^M L^N$) tiverem 4 filhos, qual é a probabilidade teórica de o primeiro filho pertencer ao grupo M, o segundo ao grupo MN e o terceiro ao grupo N?",
        "correta": "1/32 (cerca de 3,12%), multiplicando as probabilidades sucessivas: $1/4 \times 1/2 \times 1/4 = 1/32$.",
        "distratores": [
            "1/16 (ou 6,25%), somando as probabilidades dos três tipos de sangue obtidos no cruzamento.",
            "1/64 (cerca de 1,56%), multiplicando a chance de heterozigose em todos os eventos sucessivos.",
            "3/4 (ou 75%), aplicando a proporção fenotípica clássica dominante do sistema mendeliano.",
            "1/8 (ou 12,5%), dividindo a quantidade de genótipos possíveis pelo número de filhos gerados."
        ],
        "res": "Do cruzamento $L^M L^N \times L^M L^N$, temos: $P(M) = 1/4$, $P(MN) = 1/2$ e $P(N) = 1/4$. Como a ordem dos nascimentos está estritamente definida: $P = (1/4) \times (1/2) \times (1/4) = 1/32$ (~3,12%)."
    },
    {
        "enunciado": "A polidactilia pós-axial é causada por um alelo dominante que exibe penetrância de 70%. Se um homem heterozigoto casa-se com uma mulher normal (sem o alelo), qual é a probabilidade real de o filho nascer com dedos extras?",
        "correta": "35% (ou 0,35), calculada multiplicando a chance de herdar o alelo (50%) pela taxa de penetrância (70%).",
        "distratores": [
            "70% (ou 0,70), correspondendo à própria taxa de penetrância clínica descrita no enunciado.",
            "50% (ou 0,50), aplicando a segregação mendeliana padrão sem considerar a penetrância.",
            "20% (ou 0,20), subtraindo a chance de normalidade da probabilidade de transmissão meiótica.",
            "100%, pois alelos autossômicos dominantes sempre provocam alterações fenotípicas visíveis."
        ],
        "res": "A probabilidade de herdar o alelo dominante de um genitor heterozigoto é de $1/2$ (50% ou 0,50). A probabilidade de o alelo se expressar no fenótipo é dada pela penetrância de 70% (0,70). Assim: $P = 0,50 \times 0,70 = 0,35$ ou 35%."
    },
    {
        "enunciado": "Em ervilhas, os genes para cor da semente (V/v) e textura da semente (R/r) segregam de forma independente. Uma planta duplo-heterozigota (VvRr) foi cruzada com uma planta de sementes verdes e lisas heterozigota (vvRr). Qual fração da prole terá sementes verdes e lisas?",
        "correta": "3/8 (ou 37,5%), multiplicando $P(vv) = 1/2$ por $P(R\_) = 3/4$.",
        "distratores": [
            "9/16 (ou 56,25%), correspondendo à proporção de plantas duplo-dominantes na geração F2.",
            "1/4 (ou 25%), aplicando a proporção esperada no cruzamento-teste de linhagens puras.",
            "1/8 (ou 12,5%), calculando a probabilidade de homozigose recessiva em ambos os caracteres.",
            "1/2 (ou 50%), somando as frequências de sementes verdes com a proporção de sementes lisas."
        ],
        "res": "Analisando cada locus: $Vv \times vv \rightarrow 1/2$ Vv (amarelas) e $1/2$ vv (verdes). Para o segundo locus: $Rr \times Rr \rightarrow 3/4$ R_ (lisas) e $1/4$ rr (rugosas). A probabilidade de obter sementes verdes e lisas (vvR_) é $1/2 \times 3/4 = 3/8$ (37,5%)."
    },
    {
        "enunciado": "Qual fração da prole do mesmo cruzamento anterior (VvRr x vvRr) terá sementes amarelas e rugosas?",
        "correta": "1/8 (ou 12,5%), multiplicando $P(Vv) = 1/2$ por $P(rr) = 1/4$.",
        "distratores": [
            "3/8 (ou 37,5%), aplicando a proporção de descendentes fenotipicamente recombinantes.",
            "1/16 (ou 6,25%), correspondendo à probabilidade de duplo-homozigotos recessivos.",
            "3/16 (ou 18,75%), calculando a fração de sementes com apenas uma característica dominante.",
            "Zero, pois a planta genitora vvRr não possui alelos para sementes amarelas."
        ],
        "res": "Para sementes amarelas e rugosas (V_rr): $P(Vv) = 1/2$ e $P(rr) = 1/4$. Pela regra do produto: $1/2 \times 1/4 = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Um homem com visão normal e audição normal, heterozigoto para ambos os genes autossômicos recessivos causadores de miopia (m) e surdez congênita (s), casa-se com uma mulher míope e surda (mmss). A chance de terem um filho míope E surdo é:",
        "correta": "1/4 (ou 25%), correspondendo à probabilidade de segregação independente em um cruzamento-teste diíbrido.",
        "distratores": [
            "1/16 (ou 6,25%), multiplicando as chances de homozigose recessiva em ambos os loci.",
            "1/2 (ou 50%), pois a mãe transfere os alelos recessivos para todos os seus óvulos.",
            "9/16 (ou 56,25%), aplicando a proporção fenotípica de indivíduos com traços dominantes.",
            "Zero, pois a transmissão simultânea de duas anomalias sensoriais é letal ao feto."
        ],
        "res": "O cruzamento é $MmSs \times mmss$ (cruzamento-teste diíbrido). A chance de receber os alelos $m$ e $s$ do pai heterozigoto é de $1/2 \times 1/2 = 1/4$. Como a mãe só fornece alelos $m$ e $s$, a probabilidade de a criança ser míope e surda (mmss) é de 1/4 (25%)."
    },
    {
        "enunciado": "Em tomates, fruto vermelho (R) é dominante sobre fruto amarelo (r), e caule alto (D) é dominante sobre caule anão (d). Se uma linhagem pura vermelha e anã (RRdd) for cruzada com uma pura amarela e alta (rrDD), qual será o fenótipo de F1?",
        "correta": "100% de plantas com frutos vermelhos e caules altos, todas duplo-heterozigotas (RrDd).",
        "distratores": [
            "50% de plantas vermelhas anãs e 50% de plantas amarelas altas idênticas aos genitores.",
            "100% de plantas com frutos amarelos e caules anões por efeito de dominância cruzada.",
            "75% de plantas vermelhas altas e 25% de plantas amarelas anãs parentais recombinantes.",
            "100% de plantas com frutos de cor alaranjada intermediária e altura média caulinar."
        ],
        "res": "O genitor RRdd produz gametas Rd e o genitor rrDD produz gametas rD. A fecundação resulta exclusivamente em genótipos RrDd, manifestando ambos os traços dominantes: frutos vermelhos e caules altos."
    },
    {
        "enunciado": "Se as plantas F1 de tomate (RrDd) forem autofecundadas, qual é a proporção de plantas com frutos amarelos e caules anões (rrdd) esperada na geração F2?",
        "correta": "1/16 (cerca de 6,25%), correspondendo à classe duplo-homozigota recessiva na proporção 9:3:3:1.",
        "distratores": [
            "3/16 (cerca de 18,75%), aplicando a proporção de indivíduos fenotipicamente recombinantes.",
            "9/16 (cerca de 56,25%), correspondendo à proporção de plantas duplo-dominantes na prole.",
            "1/4 (25%), calculando a probabilidade de segregação de um único par de genes homólogos.",
            "Zero, pois as linhagens parentais puras originais continham ao menos um alelo dominante."
        ],
        "res": "A autofecundação $RrDd \times RrDd$ resulta na proporção clássica de 9:3:3:1. O fenótipo duplo-recessivo (frutos amarelos e caules anões, rrdd) aparece com probabilidade de $1/16$ (6,25%)."
    },
    {
        "enunciado": "Em uma espécie de flor ornamental, a cor das pétalas exibe dominância incompleta (vermelha: C^R C^R, rosa: C^R C^B, branca: C^B C^B) e a altura exibe dominância completa (alta: A_, anã: aa). Do cruzamento C^R C^B Aa x C^R C^B Aa, quantos fenótipos diferentes podem surgir?",
        "correta": "6 fenótipos diferentes, multiplicando os 3 fenótipos de cor pelos 2 fenótipos de altura ($3 \times 2 = 6$).",
        "distratores": [
            "4 fenótipos diferentes, correspondendo à proporção clássica mendeliana de 9:3:3:1.",
            "9 fenótipos diferentes, correspondentes às combinações de genótipos do quadro de Punnett.",
            "16 fenótipos diferentes, calculando todas as combinações alélicas geradas na fecundação.",
            "2 fenótipos diferentes apenas, pois a dominância incompleta anula os efeitos da altura."
        ],
        "res": "O primeiro locus produz 3 fenótipos (vermelha, rosa e branca) e o segundo locus produz 2 fenótipos (alta e anã). Pelo princípio multiplicativo: $3 \times 2 = 6$ classes fenotípicas possíveis."
    },
    {
        "enunciado": "Do mesmo cruzamento anterior ($C^R C^B Aa \times C^R C^B Aa$), qual é a probabilidade de nascer uma planta de flores ROSAS E de porte ANÃO?",
        "correta": "1/8 (ou 12,5%), multiplicando $P(\text{rosa}) = 1/2$ por $P(\text{anã}) = 1/4$.",
        "distratores": [
            "1/16 (ou 6,25%), calculando a probabilidade de homozigose recessiva em ambos os loci.",
            "3/16 (ou 18,75%), aplicando a proporção de indivíduos fenotipicamente recombinantes.",
            "1/4 (ou 25%), somando as probabilidades de heterozigose para a cor e homozigose para altura.",
            "1/2 (ou 50%), correspondendo à probabilidade direta de obtenção de plantas de flor rosa."
        ],
        "res": "Para a cor, o cruzamento heterozigoto ($C^R C^B \times C^R C^B$) gera $1/2$ de plantas com flores rosas. Para a altura, $Aa \times Aa$ gera $1/4$ de plantas anãs (aa). Pela regra do E: $1/2 \times 1/4 = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Um geneticista estuda um caráter com expressividade variável em camundongos. Todos os animais com o genótipo mutante apresentam manchas brancas na cauda, mas o tamanho das manchas varia de 1 mm a 50 mm. Esse fenômeno demonstra que:",
        "correta": "O gene tem penetrância completa (100%), porém expressividade variável entre os indivíduos.",
        "distratores": [
            "O gene tem penetrância incompleta com taxa inferior a 10% na população de laboratório.",
            "O alelo sofre segregação meiótica irregular dividindo-se em fragmentos de DNA plasmidial.",
            "A característica é determinada unicamente por fatores nutricionais sem base genética.",
            "O fenótipo é causado por uma alteração cromossômica numérica incompatível com a mitose."
        ],
        "res": "Como 100% dos animais com o genótipo exibem a anomalia (mancha branca), a penetrância é completa. Como o grau de manifestação (tamanho da mancha) difere entre eles, há expressividade variável."
    },
    {
        "enunciado": "Em ervilhas de cheiro, se os genes para cor (V/v) e forma (R/r) estivessem localizados muito próximos no mesmo cromossomo (ligação gênica absoluta, sem permutação), qual seria a proporção fenotípica na geração F2 obtida da autofecundação de F1 (VR/vr)?",
        "correta": "3 amarelas/lisas para 1 verde/rugosa (3:1), comportando-se como um único gene monoíbrido.",
        "distratores": [
            "9:3:3:1, reproduzindo integralmente a distribuição esperada na Segunda Lei de Mendel.",
            "1:1:1:1, gerando quatro classes fenotípicas distribuídas em proporções perfeitamente iguais.",
            "1 amarela/lisa para 2 verdes/lisas para 1 amarela/rugosa com proporção clássica de 1:2:1.",
            "100% de sementes verdes e rugosas devido à inativação meiótica dos alelos dominantes."
        ],
        "res": "Na ausência de permutação (crossing-over), os alelos ligados no mesmo cromossomo segregam juntos como uma unidade. A geração F1 só produz gametas VR e vr em proporções de 1:1; o cruzamento $VR/vr \times VR/vr$ resulta na razão fenotípica 3 dominantes para 1 recessivo (3:1), sem classes recombinantes."
    },
    {
        "enunciado": "Qual dos seguintes pares de conceitos biológicos expressa CORRETAMENTE a relação de independência entre penetrância e expressividade?",
        "correta": "Penetrância é a probabilidade estatística de o gene se manifestar; expressividade é o grau de sua intensidade.",
        "distratores": [
            "Penetrância mede a quantidade de cromossomos celulares; expressividade mede a massa de DNA total.",
            "Expressividade indica se a mutação é letal; penetrância indica se a anomalia atinge os dois sexos.",
            "Penetrância ocorre exclusivamente em plantas; expressividade ocorre unicamente em mamíferos.",
            "Ambos os termos são sinônimos perfeitos utilizados de forma intercambiável na genética clínica."
        ],
        "res": "Penetrância avalia a fração percentual de portadores que exibem qualquer manifestação fenotípica (parâmetro qualitativo de frequência); expressividade afere a severidade e graduação dos sintomas (parâmetro quantitativo)."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — SCAFFOLDING ETAPA 1 E ETAPA 2
    # =========================================================================
    {
        "enunciado": "Considerando o acasalamento simultâneo entre organismos heterozigotos para três loci autônomos (AaBbCc x AaBbCc), qual é a chance matemática exata de um descendente nascer expressando apenas os traços recessivos nas três características (aabbcc)?",
        "correta": "1/64 (cerca de 1,56%), calculada pelo produto de $1/4 \times 1/4 \times 1/4 = 1/64$.",
        "distratores": [
            "1/16 (ou 6,25%), correspondendo à probabilidade de homozigose recessiva em dois pares de genes.",
            "3/64 (cerca de 4,69%), somando as probabilidades de recessividade em cada um dos três genes.",
            "1/8 (ou 12,5%), dividindo o número de gametas possíveis pelo total de genótipos gerados.",
            "Zero, pois genitores tri-heterozigotos produzem exclusivamente descendentes com ao menos um traço dominante."
        ],
        "res": "A análise de cruzamentos poli-híbridos decompõe-se na multiplicação de eventos independentes.\n- **Etapa 1:** Para cada par heterozigoto ($Aa \times Aa$, $Bb \times Bb$, $Cc \times Cc$), a probabilidade de gerar a combinação homozigota recessiva ($aa$, $bb$ ou $cc$) é de $1/4$.\n- **Etapa 2:** Pela Segunda Lei de Mendel, como os três genes segregam de forma totalmente autônoma, aplicamos a regra da multiplicação: $P(aabbcc) = (1/4) \times (1/4) \times (1/4) = 1/64 \approx 1,56\%$."
    },
    {
        "enunciado": "Em uma lavoura experimental, colheram-se 1.600 sementes da geração F2 obtidas do cruzamento clássico de diibridismo de Mendel (VvRr x VvRr). Quantas sementes RECOMBINANTES (amarelas/rugosas ou verdes/lisas) são esperadas?",
        "correta": "600 sementes, correspondendo a 6/16 (37,5%) do total de 1.600 sementes colhidas.",
        "distratores": [
            "900 sementes, correspondendo à proporção esperada de sementes com fenótipo duplo-dominante.",
            "100 sementes, correspondendo à fração de sementes verdes e rugosas duplo-recessivas.",
            "300 sementes, calculando apenas a classe recombinante de sementes verdes e lisas.",
            "800 sementes, aplicando a média aritmética das quatro classes fenotípicas observadas."
        ],
        "res": "A identificação das classes fenotípicas não parentais exige duas etapas analíticas.\n- **Etapa 1:** Na proporção 9:3:3:1 de F2, as classes parentais originais são amarelas/lisas (9/16) e verdes/rugosas (1/16). As classes recombinantes são amarelas/rugosas (3/16) e verdes/lisas (3/16), totalizando $3/16 + 3/16 = 6/16$ (37,5%).\n- **Etapa 2:** Multiplicando essa fração recombinante pelo tamanho total da amostra colhida: $1.600 \times (6/16) = 100 \times 6 = 600$ sementes."
    },
    {
        "enunciado": "Em um caso de investigação de paternidade, a mãe pertence ao grupo sanguíneo M ($L^M L^M$) e a criança pertence ao grupo MN ($L^M L^N$). O suposto pai alega não poder ser o genitor por pertencer ao grupo N ($L^N L^N$). A genética forense conclui que:",
        "correta": "O homem não pode ser excluído da paternidade, pois ele é homozigoto $L^N L^N$ e obrigatoriamente transmitiria o alelo $L^N$ necessário para formar a criança MN.",
        "distratores": [
            "O homem está definitivamente excluído, pois pais do grupo N não podem gerar filhos do grupo MN.",
            "A mãe biológica necessariamente cometeu falso testemunho, pois mulheres M só geram filhos M.",
            "A criança não é biologicamente filha daquela mãe por não ter herdado o grupo M puro.",
            "O suposto pai é obrigatoriamente o genitor biológico exclusivo com 100% de certeza absoluta."
        ],
        "res": "A análise de marcadores codominantes na filiação segue etapas rigorosas de dedução alélica.\n- **Etapa 1:** A mãe é do grupo M ($L^M L^M$) e transmitiu obrigatoriamente um alelo $L^M$ para a criança. A criança é MN ($L^M L^N$); portanto, o alelo $L^N$ veio necessariamente do pai biológico.\n- **Etapa 2:** O suposto pai é do grupo N ($L^N L^N$), produzindo 100% de espermatozoides contendo o alelo $L^N$. Portanto, ele possui o alelo requerido e não pode ser excluído da paternidade com base nesse marcador."
    },
    {
        "enunciado": "Considere o cruzamento entre dois tri-híbridos AaBbCc x AaBbCc. Qual é a probabilidade de surgir um descendente que seja HOMOZIGOTO para os três pares de alelos (por exemplo: AABBCC, AAbbcc, aabbcc, etc.)?",
        "correta": "1/8 (ou 12,5%), pois para cada par a chance de ser homozigoto é 1/2 ($1/2 \times 1/2 \times 1/2 = 1/8$).",
        "distratores": [
            "1/64 (cerca de 1,56%), considerando unicamente a formação de descendentes homozigotos recessivos.",
            "1/16 (ou 6,25%), calculando a probabilidade de homozigose em apenas dois pares de genes.",
            "3/8 (ou 37,5%), aplicando a proporção de indivíduos com dois alelos dominantes expressos.",
            "1/4 (ou 25%), somando as frequências genotípicas das classes homozigotas dominantes."
        ],
        "res": "O cálculo da probabilidade de homozigose genômica total segue duas etapas dedutivas.\n- **Etapa 1:** Para cada gene individual ($Aa \times Aa$), os genótipos homozigotos são $AA$ (1/4) e $aa$ (1/4). A probabilidade de ser homozigoto para o gene A é $1/4 + 1/4 = 1/2$. O mesmo vale para o gene B (1/2) e para o gene C (1/2).\n- **Etapa 2:** Como os três genes segregam de forma independente, multiplicamos as probabilidades: $P = (1/2) \times (1/2) \times (1/2) = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Em áreas endêmicas de malária na África subsahariana, a frequência do alelo mutante da anemia falciforme ($Hb^S$) é muito superior à de regiões livres da doença. Qual mecanismo de seleção natural sustenta esse polimorfismo balanceado?",
        "correta": "Vantagem do heterozigoto ($Hb^A Hb^S$), pois eles não desenvolvem anemia falciforme severa e são resistentes à infecção letal por malária.",
        "distratores": [
            "Seleção positiva para homozigotos $Hb^S Hb^S$, que possuem vasos sanguíneos imunes a qualquer parasita.",
            "Taxa de mutação acelerada provocada diretamente pela picada do mosquito vetor Anopheles.",
            "Eliminação seletiva de heterozigotos por competição intrauterina durante as gestações múltiplas.",
            "Inativação do alelo normal $Hb^A$ mediada por toxinas liberadas pelas bactérias intestinais."
        ],
        "res": "O equilíbrio adaptativo do gene da hemoglobina falciforme é explicado em duas etapas evolutivas.\n- **Etapa 1:** Indivíduos homozigotos normais ($Hb^A Hb^A$) são suscetíveis às formas graves e letais da malária falciparum. Indivíduos homozigotos recessivos ($Hb^S Hb^S$) sofrem complicações graves de anemia falciforme com alta mortalidade precoce.\n- **Etapa 2:** Os heterozigotos ($Hb^A Hb^S$) possuem hemácias que se deformam e são fagocitadas quando parasitadas, contendo a proliferação do protozoário sem manifestar anemia grave (sobram mais heterozigotos para reproduzir, mantendo o alelo $Hb^S$ na população)."
    },
    {
        "enunciado": "Em ervilhas, os genes para cor da semente (V/v), forma da semente (R/r) e altura do caule (D/d) segregam de forma independente. Uma planta de genótipo VvRrDd foi autofecundada. Em 640 descendentes cultivados, quantas plantas com fenótipo verde, rugoso e anão (triplo-recessivo) são esperadas?",
        "correta": "10 plantas, correspondendo a 1/64 do total de 640 descendentes cultivados.",
        "distratores": [
            "40 plantas, correspondendo a 1/16 do total populacional de sementes colhidas na lavoura.",
            "80 plantas, calculando a fração de indivíduos heterozigotos presentes no lote agrícola.",
            "20 plantas, decorrente da perda por dessecação de metade dos embriões recessivos viáveis.",
            "270 plantas, correspondendo à fração fenotípica esperada para indivíduos triplo-dominantes."
        ],
        "res": "A determinação quantitativa em cruzamentos tri-híbridos requer duas etapas de cálculo.\n- **Etapa 1:** A probabilidade de obter um descendente triplo-recessivo (vvrrdd) da autofecundação $VvRrDd \times VvRrDd$ é dada por $(1/4) \times (1/4) \times (1/4) = 1/64$.\n- **Etapa 2:** Aplicando essa fração sobre o tamanho total da prole cultivada: $640 \times (1/64) = 10$ plantas com fenótipo verde, rugoso e anão."
    },
    {
        "enunciado": "Em cobaias, pelagem preta (B) domina sobre marrom (b), e pelo curto (S) domina sobre longo (s). Do cruzamento entre dois animais duplo-heterozigotos BbSs x BbSs nasceram 160 filhotes. Quantos filhotes com pelagem preta E pelo longo (B_ss) são estatisticamente esperados?",
        "correta": "30 filhotes, correspondendo a 3/16 (18,75%) do total de 160 filhotes nascidos.",
        "distratores": [
            "90 filhotes, correspondendo à fração esperada para indivíduos com pelagem preta e curta.",
            "10 filhotes, correspondendo à fração de animais com pelagem marrom e longa (bbss).",
            "40 filhotes, correspondendo à proporção observada no cruzamento-teste de híbridos.",
            "60 filhotes, somando as duas classes fenotípicas recombinantes da geração F2."
        ],
        "res": "A resolução envolve a probabilidade da classe recombinante e sua aplicação numérica.\n- **Etapa 1:** A probabilidade de nascer um filhote com pelagem preta ($B\_$) é de $3/4$ e com pelo longo ($ss$) é de $1/4$. A probabilidade combinada é de $3/4 \times 1/4 = 3/16$.\n- **Etapa 2:** Multiplicando pela quantidade total de filhotes da ninhada: $160 \times (3/16) = 10 \times 3 = 30$ filhotes com pelo preto e longo."
    },
    {
        "enunciado": "Um homem heterozigoto para três pares de genes autossômicos independentes com dominância completa (AaBbCc) é cruzado com uma mulher triplo-homozigota recessiva (aabbcc). Em uma prole de 400 indivíduos, quantos apresentarão fenótipo dominante em exatamente UM caráter (e recessivo nos outros dois)?",
        "correta": "150 indivíduos, correspondendo a 3/8 (37,5%) do total de 400 descendentes nascidos.",
        "distratores": [
            "50 indivíduos, correspondendo a apenas 1/8 do total de descendentes da amostra gerada.",
            "100 indivíduos, correspondendo a 1/4 da prole observada no cruzamento-teste triplo.",
            "200 indivíduos, calculando a metade exata de descendentes que herdam alelos maternos.",
            "300 indivíduos, aplicando a soma de todas as classes fenotípicas portadoras de alelos dominantes."
        ],
        "res": "O cruzamento-teste tri-híbrido decompõe-se na contagem das classes gaméticas masculinas.\n- **Etapa 1:** O genitor $AaBbCc$ produz 8 tipos de gametas em frequências iguais de $1/8$. Os genótipos com fenótipo dominante em exatamente um caráter são: $A\_bbcc$ (gameta Abc), $aaB\_cc$ (gameta aBc) e $aabbC\_$ (gameta abC). Cada classe tem chance de $1/8$, totalizando $1/8 + 1/8 + 1/8 = 3/8$.\n- **Etapa 2:** Multiplicando essa fração pelo total de descendentes gerados: $400 \times (3/8) = 50 \times 3 = 150$ indivíduos."
    },
    {
        "enunciado": "Ao cruzar duas linhagens puras de porquinhos-da-índia, uma com pelo preto e liso (PPaa) e outra com pelo branco e áspero (ppAA), obteve-se F1 100% preto e áspero (PpAa). Se os animais de F1 forem cruzados entre si, qual fração da geração F2 terá o MESMO GENÓTIPO dos animais de F1?",
        "correta": "4/16 (ou 1/4, 25%), correspondendo à proporção esperada de indivíduos duplo-heterozigotos (PpAa).",
        "distratores": [
            "9/16 (ou 56,25%), correspondendo à fração de indivíduos com o mesmo fenótipo dominante de F1.",
            "1/16 (ou 6,25%), calculando a probabilidade de ocorrência de homozigose pura em F2.",
            "2/16 (ou 1/8, 12,5%), somando a frequência de heterozigose para apenas um dos loci.",
            "8/16 (ou 1/2, 50%), aplicando a proporção de indivíduos que produzem gametas recombinantes."
        ],
        "res": "A determinação da frequência genotípica específica em F2 segue duas etapas lógicas.\n- **Etapa 1:** No cruzamento $PpAa \times PpAa$, a chance de ser heterozigoto no primeiro locus ($Pp$) é de $2/4$ e no segundo locus ($Aa$) é de $2/4$.\n- **Etapa 2:** Pela independência meiótica dos dois genes: $P(PpAa) = (2/4) \times (2/4) = 4/16 = 1/4$ (25%)."
    },
    {
        "enunciado": "Dois genes autossômicos A e B segregam de forma independente. Uma fêmea de genótipo AaBb foi submetida a um cruzamento-teste com um macho aabb. Se esses dois genes estivessem em ligação gênica absoluta (linkage sem crossing-over) em conformação cis (AB/ab), qual proporção fenotípica seria obtida na prole?",
        "correta": "1 dominante duplo (AaBb) para 1 recessivo duplo (aabb), na proporção de 50% e 50%, sem recombinantes.",
        "distratores": [
            "1:1:1:1, distribuída em partes perfeitamente iguais de 25% para cada classe fenotípica.",
            "9:3:3:1, reproduzindo a clássica proporção da Segunda Lei de Mendel para genes independentes.",
            "3 dominantes para 1 recessivo, comportando-se como uma herança de dominância incompleta.",
            "100% de indivíduos heterozigotos idênticos à fêmea genitora submetida ao cruzamento-teste."
        ],
        "res": "A comparação entre genes ligados e genes independentes elucida a Segunda Lei.\n- **Etapa 1:** Na segregação independente clássica da Segunda Lei, o cruzamento-teste $AaBb \times aabb$ produz a razão 1:1:1:1 (25% de cada classe: parental e recombinante).\n- **Etapa 2:** Se os genes estão em ligação gênica absoluta em conformação cis ($AB/ab$), a fêmea só consegue formar dois tipos de gametas ($AB$ e $ab$, 50% cada). Ao cruzar com o macho que só produz gametas $ab$, surgem apenas dois fenótipos: duplo-dominante ($AaBb$) e duplo-recessivo ($aabb$), na proporção de 1:1 (50% cada), com zero recombinantes."
    },
    {
        "enunciado": "A anemia falciforme é um modelo de herança pleiotrópica e codominante. Em nível molecular, a eletroforese de hemoglobina revela as duas proteínas nos heterozigotos; já em nível clínico sob baixa tensão de oxigênio, a falcização parcial confere resistência à malária. Como se classificam as relações alélicas entre $Hb^A$ e $Hb^S$ nesses dois níveis?",
        "correta": "Codominância em nível molecular (ambas as globinas são expressas) e dominância incompleta em nível de sintomatologia clínica.",
        "distratores": [
            "Dominância completa em ambos os níveis biológicos, sendo o alelo normal estritamente dominante.",
            "Epistasia recessiva no nível molecular e pleiotropia estrita em nível de síntese de DNA.",
            "Ligação gênica absoluta no nível cromossômico e penetrância nula em áreas tropicais.",
            "Herança poligênica contínua sem qualquer interferência de mutações pontuais de aminoácidos."
        ],
        "res": "O conceito de dominância é relativo ao nível fenotípico analisado.\n- **Etapa 1:** Em nível bioquímico e molecular, as hemácias do heterozigoto ($Hb^A Hb^S$) produzem tanto cadeias normais de globina beta quanto cadeias mutantes S; logo, os alelos comportam-se como codominantes.\n- **Etapa 2:** Em nível celular e fisiológico, sob oxigenação fisiológica normal o heterozigoto não desenvolve crises dolorosas graves mas apresenta discreta falcização sob hipóxia severa; logo, o fenótipo clínico do heterozigoto é intermediário (dominância incompleta)."
    },
    {
        "enunciado": "Em um cruzamento diíbrido clássico de Mendel em Pisum sativum (VvRr x VvRr), qual fração exata dos descendentes que exibem fenótipo semente amarela e lisa (V_R_) possui o genótipo DUPLO-HETEROZIGOTO (VvRr)?",
        "correta": "4/9 (cerca de 44,4%), pois há 4 indivíduos VvRr em um total de 9 indivíduos com fenótipo amarelo e liso.",
        "distratores": [
            "4/16 (ou 25%), calculando a probabilidade de duplo-heterozigose sobre a totalidade da prole.",
            "1/9 (cerca de 11,1%), correspondendo à fração de sementes duplo-homozigotas dominantes (VVRR).",
            "2/9 (cerca de 22,2%), somando as classes que possuem heterozigose em apenas um dos genes.",
            "1/2 (ou 50%), aplicando a proporção mendeliana padrão para classes fenotípicas dominantes."
        ],
        "res": "Trata-se de um problema de probabilidade condicional dentro do espaço amostral restrito.\n- **Etapa 1:** O total de descendentes com fenótipo amarelo e liso ($V\_R\_$) na proporção de F2 é de 9/16, distribuídos em: 1 VVRR, 2 VVRr, 2 VvRR e 4 VvRr.\n- **Etapa 2:** Entre esses 9 descendentes fenotipicamente dominantes, exatamente 4 são duplo-heterozigotos ($VvRr$). Portanto, a probabilidade condicional é de $4/9$ (~44,4%)."
    },
    {
        "enunciado": "Qual fração dos descendentes com fenótipo amarelo e liso (V_R_) do mesmo cruzamento diíbrido (VvRr x VvRr) é PURA para ambos os caracteres (VVRR)?",
        "correta": "1/9 (cerca de 11,1%), pois há apenas 1 indivíduo VVRR no total de 9 indivíduos amarelos e lisos.",
        "distratores": [
            "1/16 (cerca de 6,25%), calculando a probabilidade sobre o total das dezesseis casas de Punnett.",
            "4/9 (cerca de 44,4%), correspondendo à fração de sementes com genótipo duplo-heterozigoto.",
            "2/9 (cerca de 22,2%), aplicando a proporção de indivíduos homozigotos para a cor da casca.",
            "3/9 (cerca de 33,3%), somando as linhagens puras que segregam de maneira independente."
        ],
        "res": "A análise condicional sobre o subgrupo fenotipicamente dominante segue duas etapas.\n- **Etapa 1:** O subgrupo de sementes amarelas e lisas ($V\_R\_$) engloba 9/16 da geração F2.\n- **Etapa 2:** Dentro dessa classe de 9 indivíduos, apenas 1 apresenta o genótipo duplo-homozigoto dominante ($VVRR$). Portanto, a fração de plantas puras dentro do grupo amarelo-liso é de $1/9$ (~11,1%)."
    },
    {
        "enunciado": "Uma planta heterozigota para quatro pares de genes autossômicos independentes (AaBbCcDd) foi autofecundada. Quantos genótipos diferentes e quantos fenótipos diferentes com dominância completa são esperados na prole?",
        "correta": "81 genótipos diferentes ($3^4 = 81$) e 16 fenótipos diferentes ($2^4 = 16$).",
        "distratores": [
            "16 genótipos diferentes e 81 fenótipos diferentes decorrentes da segregação dos quatro alelos.",
            "64 genótipos diferentes e 16 fenótipos diferentes aplicando as combinações do tetra-hibridismo.",
            "256 genótipos diferentes e 64 fenótipos diferentes calculados pelo produto de fertilização.",
            "12 genótipos diferentes e 8 fenótipos diferentes somando os alelos dos pares heterozigotos."
        ],
        "res": "As fórmulas gerais para cruzamentos poli-híbridos resolvem a questão em duas etapas.\n- **Etapa 1:** Cada par heterozigoto ($Aa \times Aa$) gera 3 genótipos possíveis (AA, Aa, aa). Para $n=4$ pares independentes, o número total de genótipos diferentes é dado por $3^n = 3^4 = 81$ genótipos.\n- **Etapa 2:** Com dominância completa, cada par gera 2 fenótipos possíveis (dominante ou recessivo). Para $n=4$ pares, o número total de fenótipos diferentes é dado por $2^n = 2^4 = 16$ fenótipos."
    },
    {
        "enunciado": "Em uma espécie de ave, a cor da plumagem é determinada por um gene com codominância (PP: preta, BB: branca, PB: malhada) e o comprimento da cauda por um gene com dominância completa (C_: longa, cc: curta). Do cruzamento PB Cc x PB Cc, qual é a probabilidade de nascer uma ave MALHADA E DE CAUDA CURTA?",
        "correta": "1/8 (ou 12,5%), multiplicando $P(\text{malhada}) = 1/2$ por $P(\text{cauda curta}) = 1/4$.",
        "distratores": [
            "3/16 (ou 18,75%), aplicando a proporção de indivíduos fenotipicamente recombinantes.",
            "1/16 (ou 6,25%), calculando a probabilidade de homozigose recessiva em ambos os caracteres.",
            "1/4 (ou 25%), somando as frações observadas no cruzamento de heterozigotos simples.",
            "9/16 (ou 56,25%), correspondendo à probabilidade de expressão de caracteres dominantes."
        ],
        "res": "A interação entre diferentes padrões de dominância requer duas etapas de análise.\n- **Etapa 1:** Para a cor com codominância, o cruzamento $PB \times PB$ gera $1/4$ PP (preta), $1/2$ PB (malhada) e $1/4$ BB (branca). Logo, $P(\text{malhada}) = 1/2$.\n- **Etapa 2:** Para a cauda com dominância completa, o cruzamento $Cc \times Cc$ gera $3/4$ de cauda longa ($C\_$) e $1/4$ de cauda curta ($cc$). Pela regra do E: $1/2 \times 1/4 = 1/8$ (12,5%)."
    },
    {
        "enunciado": "No mesmo experimento com galináceos (cruzamento PB Cc x PB Cc), qual é a chance de se obter um filhote com plumagem inteiramente PRETA combinada a uma cauda de comprimento LONGO?",
        "correta": "3/16 (ou 18,75%), multiplicando $P(\text{preta}) = 1/4$ por $P(\text{cauda longa}) = 3/4$.",
        "distratores": [
            "9/16 (ou 56,25%), correspondendo à proporção mendeliana de indivíduos duplo-dominantes.",
            "1/8 (ou 12,5%), multiplicando as chances de expressão dos alelos parentais cruzados.",
            "1/16 (ou 6,25%), calculando a probabilidade de homozigose para ambos os caracteres.",
            "1/4 (ou 25%), aplicando a probabilidade de segregação independente em cruzamentos monoíbridos."
        ],
        "res": "O cálculo da probabilidade conjunta segue duas etapas de produto independente.\n- **Etapa 1:** A probabilidade de plumagem preta (PP) originada do cruzamento $PB \times PB$ é de $1/4$.\n- **Etapa 2:** A probabilidade de cauda longa ($C\_$) do cruzamento $Cc \times Cc$ é de $3/4$. Multiplicando as probabilidades: $1/4 \times 3/4 = 3/16$ (18,75%)."
    },
    {
        "enunciado": "Um casal procura aconselhamento genético. O homem é duplo-heterozigoto para albinismo (a) e para fenilcetonúria (f), ambos distúrbios autossômicos recessivos em cromossomos diferentes (AaFf). A mulher é albina mas não tem fenilcetonúria, sendo homozigota dominante para o gene da PKU (aaFF). Qual é a probabilidade de terem uma criança com fenótipo TOTALMENTE NORMAL?",
        "correta": "1/2 (ou 50%), pois a criança terá fenótipo normal se herdar o alelo A do pai ($P=1/2$) e sempre herdará F da mãe.",
        "distratores": [
            "1/4 (ou 25%), multiplicando a chance de heterozigose para albinismo e para fenilcetonúria.",
            "9/16 (ou 56,25%), aplicando a proporção de indivíduos com fenótipos dominantes na prole.",
            "1/16 (ou 6,25%), calculando a probabilidade de herança de duplo-alelos recessivos da mãe.",
            "Zero, pois a mãe biológica é albina e transfere obrigatoriamente a anomalia para todos os filhos."
        ],
        "res": "A resolução analisa a contribuição alélica de cada genitor em duas etapas.\n- **Etapa 1:** Para o albinismo ($Aa \times aa$), o pai fornece o alelo normal $A$ com probabilidade de $1/2$ e o alelo $a$ com $1/2$. A criança terá pigmentação normal se for $Aa$ ($P = 1/2$).\n- **Etapa 2:** Para a fenilcetonúria ($Ff \times FF$), como a mãe é homozigota normal $FF$, 100% dos filhos herdam ao menos um alelo $F$ e nenhum terá PKU ($P = 1$). Logo, a chance de a criança ser fenotipicamente normal para ambas as condições é de $1/2 \times 1 = 1/2$ (50%)."
    },
    {
        "enunciado": "Qual é a probabilidade de esse mesmo casal (homem AaFf x mulher aaFF) ter uma criança que seja portadora de albinismo (fenótipo albino)?",
        "correta": "1/2 (ou 50%), correspondendo à chance de a criança receber o alelo a do pai no cruzamento Aa x aa.",
        "distratores": [
            "1/4 (ou 25%), aplicando a proporção de homozigose recessiva esperada em casais heterozigotos.",
            "3/4 (ou 75%), somando a frequência de alelos recessivos transmitidos pela linhagem materna.",
            "1/8 (ou 12,5%), multiplicando as frações gaméticas geradas pela meiose nos testículos paternos.",
            "100%, pois o pai é portador e a mãe transmite o alelo mutante em todos os seus óvulos."
        ],
        "res": "A determinação do fenótipo albino é direta em duas etapas.\n- **Etapa 1:** Do cruzamento para a pigmentação ($Aa \times aa$), a mãe sempre envia o alelo $a$. O pai envia o alelo $a$ em 50% dos seus espermatozoides e o alelo $A$ nos outros 50%.\n- **Etapa 2:** Portanto, a chance de o zigoto ser homozigoto recessivo ($aa$) e manifestar albinismo é exatamente de $1/2$ (50%), independentemente do gene da fenilcetonúria (para o qual todos são normais)."
    },
    {
        "enunciado": "Em uma espécie vegetal, cruzou-se uma planta diíbrida AaBb com uma duplo-recessiva aabb. O resultado obtido na prole de 1.000 plantas foi: 450 AaBb, 450 aabb, 50 Aabb e 50 aaBb. Por que esses resultados REFUTAM a Segunda Lei de Mendel?",
        "correta": "Porque a Segunda Lei prevê proporções iguais (25% de cada classe); a alta frequência de classes parentais (90%) indica ligação gênica (linkage) com permutação.",
        "distratores": [
            "Porque a Segunda Lei exige que 100% dos descendentes gerados sejam duplo-homozigotos dominantes.",
            "Porque a presença de indivíduos aabb comprova que ocorreu perda cromossômica durante a fertilização.",
            "Porque os genes sofreram mutações pontuais que transformaram alelos recessivos em dominantes.",
            "Porque o cruzamento-teste de híbridos sempre deve produzir a proporção clássica de 9:3:3:1."
        ],
        "res": "O contraste entre segregação independente e ligação gênica é demonstrado em duas etapas.\n- **Etapa 1:** Pela Segunda Lei de Mendel, o cruzamento-teste $AaBb \times aabb$ com segregação independente deveria produzir proporções rigorosamente iguais de 1:1:1:1 (250 plantas de cada um dos quatro fenótipos).\n- **Etapa 2:** O resultado observado (450 parentais de cada tipo e apenas 50 recombinantes de cada tipo) mostra que os alelos parentais permaneceram unidos em 90% dos gametas, comprovando que os genes estão no mesmo cromossomo (ligação gênica com taxa de recombinação de 10%), refutando a segregação independente."
    },
    {
        "enunciado": "Gregor Mendel selecionou sete características em Pisum sativum e todas segregaram de forma aparentemente independente em seus cruzamentos diíbridos. Mais tarde, descobriu-se que a ervilha possui apenas 7 pares de cromossomos. Qual fator biológico explica o sucesso de Mendel?",
        "correta": "Os genes estudados por Mendel estavam situados em cromossomos diferentes ou estavam muito distantes no mesmo cromossomo (sofrendo 50% de recombinação).",
        "distratores": [
            "As ervilhas de Mendel realizavam divisão celular sem sofrer meiose ou separação de homólogos.",
            "Todos os sete genes estudados por Mendel estavam localizados no mesmo filamento de DNA mitocondrial.",
            "A polinização artificial manual alterava a estrutura química dos alelos forçando a independência.",
            "As plantas de mosteiro foram selecionadas geneticamente para não apresentar permutações meióticas."
        ],
        "res": "A explicação citogenética e histórica para os experimentos de Mendel envolve duas etapas.\n- **Etapa 1:** Descobriu-se posteriormente que os 7 pares de caracteres escolhidos por Mendel são codificados por genes distribuídos em 4 dos 7 cromossomos da ervilha (cromossomos 1, 4, 5 e 7).\n- **Etapa 2:** Os genes que ocupavam o mesmo cromossomo (como no cromossomo 4) estavam localizados tão distantes entre si que a frequência de recombinação meiótica por crossing-over atingia o teto de 50%, simulando perfeitamente a segregação independente da Segunda Lei."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    # Cabeçalho Frontmatter e Título
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Genética II: Segunda Lei de Mendel (Segregação Independente), Cruzamento Diíbrido, Dominância Incompleta, Codominância, Penetrância e Pleiotropia"')
    linhas.append('ebook_fonte: "em-bio-c42-obj1-genetica-segunda-lei-interacoes-alelicas.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT208"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Genética II — A Segunda Lei de Mendel e as Variações da Dominância")
    linhas.append("")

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
        hab = "EM13CNT202" if idx % 2 != 0 else "EM13CNT208"

        # Rotação estrita do gabarito: A, B, C, D, E em ciclo
        target_letra = letras[i % 5]
        target_idx = i % 5

        # Montar 5 alternativas
        alts_lista = [None] * 5
        alts_lista[target_idx] = q["correta"]

        dist_idx = 0
        for pos in range(5):
            if pos != target_idx:
                alts_lista[pos] = q["distratores"][dist_idx]
                dist_idx += 1

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: genetica-segunda-lei-interacoes-alelicas -->")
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
    linhas.append("4. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("5. NUSSBAUM, Robert L. et al. *Thompson & Thompson Genética Médica*. 8. ed. Rio de Janeiro: Elsevier, 2016.")
    linhas.append("6. PIERCE, Benjamin A. *Genética: Um Enfoque Conceitual*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2016.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c42_recalib.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-42-genetica-segunda-lei-interacoes-alelicas", "ebooks",
        "em-bio-c42-obj1-genetica-segunda-lei-interacoes-alelicas-exercicios.md"
    )

    md_conteudo = gerar_markdown()
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(md_conteudo)

    print(f"[OK] Rascunho temporário gerado em: {draft_path}")
    print("[INFO] Executando validador_educamob.py...")

    validador_script = os.path.join(caminho_base, "validador_educamob.py")
    res = subprocess.run([sys.executable, validador_script, draft_path, dest_path], capture_output=True, text=True, encoding="utf-8")

    print(res.stdout)
    if res.stderr:
        print("[STDERR]", res.stderr)

    if res.returncode == 0:
        print("[SUCESSO] Capítulo 42 RECALIBRADO e homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

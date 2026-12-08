# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 46: Interação Gênica Não Alélica, Epistasia e Herança Quantitativa (Poligenia)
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
        "enunciado": "O conceito genético de interação gênica define as situações biológicas em que:",
        "correta": "Dois ou mais pares de genes não alélicos atuam conjuntamente na definição de um único fenótipo.",
        "distratores": [
            "Um único par de alelos controla simultaneamente várias características corporais independentes.",
            "Genes homólogos trocam segmentos físicos de DNA exclusivamente durante a telófase II.",
            "Um cromossomo sexual extra inativa a síntese de todas as histonas celulares nucleares.",
            "Alelos codominantes fundem seus centrômeros gerando poliploidia nas células somáticas."
        ],
        "res": "A interação gênica ocorre quando dois ou mais pares de genes independentes (não alélicos) colaboram e interagem bioquimicamente para determinar uma mesma característica fenotípica."
    },
    {
        "enunciado": "Na clássica herança da forma da crista em galináceos, o cruzamento entre indivíduos duplo-heterozigotos para crista noz (RrEe × RrEe) produz a seguinte proporção fenotípica:",
        "correta": "9 noz : 3 rosa : 3 ervilha : 1 simples, preservando as proporções mendelianas clássicas.",
        "distratores": [
            "12 noz : 3 rosa : 1 simples, decorrente de bloqueio epistático no loco R.",
            "9 noz : 7 simples, caracterizando complementariedade estrita de dois genes.",
            "15 noz : 1 simples, com ação duplicada dos alelos dominantes na crista.",
            "1 simples : 2 noz : 1 rosa, típica de herança intermediária sem dominância."
        ],
        "res": "A interação gênica na crista de galináceos mantém as proporções da Segunda Lei de Mendel: 9/16 noz ($R\\_E\\_$), 3/16 rosa ($R\\_ee$), 3/16 ervilha ($rrE\\_$) e 1/16 simples ($rree$)."
    },
    {
        "enunciado": "Em galináceos domésticos, qual constituição genotípica é responsável por condicionar o surgimento do fenótipo de crista simples?",
        "correta": "O duplo-homozigoto recessivo rree.",
        "distratores": [
            "O duplo-homozigoto dominante RREE.",
            "Qualquer genótipo portador do alelo dominante R com ee.",
            "Qualquer genótipo com homozigose recessiva rr e presença de E.",
            "A heterozigose em apenas um dos locos combinada com alelo nulo."
        ],
        "res": "A crista simples manifesta-se unicamente quando ambos os locos encontram-se em recessividade homozigota ($rree$)."
    },
    {
        "enunciado": "O fenômeno genético no qual um gene inibe ou bloqueia a manifestação fenotípica de outro gene não alélico recebe o nome de:",
        "correta": "Epistasia, em que o gene inibidor altera as proporções fenotípicas da prole.",
        "distratores": [
            "Pleiotropia, na qual um único gene dispersa efeitos em múltiplos tecidos.",
            "Linkage completo, impedindo o surgimento de crossing-over meiótico.",
            "Penetrância incompleta, com bloqueio aleatório induzido pelo ambiente térmico.",
            "Herança quantitativa contínua, somando frações fenotípicas aditivas."
        ],
        "res": "Na epistasia, um gene (epistático) anula ou mascara a expressão de alelos em outro loco diferente (hipostático), modificando as proporções fenotípicas tradicionais."
    },
    {
        "enunciado": "Em uma interação epistática, o gene que impede a manifestação de outro é denominado epistático, enquanto o gene que tem sua ação inibida é chamado de:",
        "correta": "Hipostático, sendo ele o loco mascarado pela ação do gene epistático.",
        "distratores": [
            "Hemizigoto, característico de locos em dose única no cromossomo sexual.",
            "Poligênico, responsável por adicionar graduações contínuas de pigmento.",
            "Codominante, expressando seus dois produtos proteicos sem dominância.",
            "Sintênico, localizado obrigatoriamente no mesmo filamento cromossômico."
        ],
        "res": "O gene que sofre a inibição é denominado hipostático, enquanto o gene inibidor é denominado epistático."
    },
    {
        "enunciado": "Uma epistasia é classificada biologicamente como dominante quando:",
        "correta": "A presença de um único alelo dominante no loco epistático basta para impedir a manifestação do loco hipostático.",
        "distratores": [
            "São necessárias duas cópias recessivas no loco inibidor para exercer o bloqueio.",
            "O fenótipo final manifesta gradação contínua em formato de curva de Gauss.",
            "Ambos os locos necessitam estar em homozigose recessiva concomitante.",
            "O gene epistático localiza-se exclusivamente no cromossomo sexual materno."
        ],
        "res": "Na epistasia dominante, a presença de pelo menos um alelo dominante no loco inibidor (ex: $E\\_$) é suficiente para impedir a manifestação fenotípica do loco hipostático."
    },
    {
        "enunciado": "Quando o bloqueio epistático sobre outro loco gênico só ocorre se o gene inibidor estiver em homozigose recessiva, temos um exemplo de:",
        "correta": "Epistasia recessiva, em que o genótipo homozigoto recessivo mascara o outro par alélico.",
        "distratores": [
            "Epistasia dominante com penetrância total em heterozigose.",
            "Codominância estrita com produção concomitante de antígenos eritrocitários.",
            "Segregação independente mendeliana clássica sem desvio fenotípico.",
            "Inativação aleatória do cromossomo X observada em células somáticas."
        ],
        "res": "Na epistasia recessiva, o alelo inibidor só consegue mascarar o outro loco quando se encontra em dose dupla recessiva (ex: genótipo $ee$ mascara a expressão do loco $B$)."
    },
    {
        "enunciado": "Na determinação da pelagem em cães Labradores Retrievers, o loco E é epistático recessivo sobre o loco B. Qual é a coloração de um cão com genótipo B_ee ou bbee?",
        "correta": "Pelagem dourada (amarela), pois a homozigose recessiva ee impede o depósito de pigmento no pelo.",
        "distratores": [
            "Pelagem preta brilhante, decorrente da dominância completa exercida pelo alelo B.",
            "Pelagem marrom chocolate, induzida pela retenção da enzima eumelanina.",
            "Pelagem malhada tricolor com padrão cálico típico de gatas fêmeas.",
            "Pelagem cinza prateada, característica de diluição pigmentar simples."
        ],
        "res": "O genótipo $ee$ impede a deposição de pigmento na haste do pelo, gerando cães com pelagem amarela/dourada, independentemente dos alelos no loco $B$."
    },
    {
        "enunciado": "Em cães da raça Labrador, qual das seguintes combinações genotípicas condiciona de forma inequívoca o surgimento da pelagem marrom (chocolate)?",
        "correta": "bbE_, onde a ausência do dominante B permite o marrom e a presença de E permite a deposição.",
        "distratores": [
            "B_E_, que gera pigmentação preta dominante na pelagem do animal.",
            "B_ee, que resulta em pelagem amarela decorrente de epistasia recessiva.",
            "bbee, que produz pelagem dourada com despigmentação total da trufa.",
            "Bbee, que expressa pelagem preta devido à dominância simples de B."
        ],
        "res": "A pelagem marrom exige que o cão seja recessivo no loco da cor ($bb$) e possua pelo menos um alelo funcional que permita o depósito do pigmento no pelo ($E\\_$), portanto $bbE\\_$"
    },
    {
        "enunciado": "Um cão labrador portador da constituição genética B_E_ exibe qual cor de pelagem?",
        "correta": "Pelagem preta, pois possui o alelo dominante para preto e o alelo E funcional para deposição.",
        "distratores": [
            "Pelagem marrom chocolate, pela incapacidade de expressar feomelanina.",
            "Pelagem amarela clara, devido ao bloqueio promovido pelo alelo dominante B.",
            "Pelagem albina despigmentada, com ausência de coloração na pele e nos olhos.",
            "Pelagem tigrada rajada, típica de alelos múltiplos em dominância incompleta."
        ],
        "res": "Com $B\\_$, o pigmento sintetizado é preto (eumelanina); com $E\\_$, o pigmento é eficientemente depositado na haste capilar, resultando em cão preto."
    },
    {
        "enunciado": "Ao realizar o cruzamento entre dois cães labradores pretos di-híbridos (BbEe × BbEe), a proporção fenotípica esperada na ninhada é de:",
        "correta": "9 pretos : 3 marrons : 4 amarelos, clássica de epistasia recessiva.",
        "distratores": [
            "9 pretos : 3 marrons : 3 amarelos : 1 albino, sem interação epistática.",
            "12 pretos : 3 marrons : 1 amarelo, típica de epistasia dominante clássica.",
            "15 pretos : 1 amarelo, característica de genes duplicados aditivos.",
            "9 amarelos : 7 pretos, em conformidade com genes complementares."
        ],
        "res": "Em epistasia recessiva (9:3:4), os $9/16$ $B\\_E\\_$ são pretos, os $3/16$ $bbE\\_$ são marrons e os $4/16$ ($3/16$ $B\\_ee$ + $1/16$ $bbee$) são amarelos."
    },
    {
        "enunciado": "A epistasia dominante clássica (observada na cor da casca de abóboras) altera a proporção diíbrida mendeliana de 9:3:3:1 na F2 para:",
        "correta": "12 : 3 : 1, em que o alelo epistático dominante mascara a expressão do segundo gene.",
        "distratores": [
            "9 : 3 : 4, correspondente ao modelo de epistasia recessiva de labradores.",
            "9 : 7, gerada pela ação de genes complementares em vias enzimáticas.",
            "13 : 3, típica de epistasia dominante e recessiva simultânea.",
            "15 : 1, decorrente da duplicação de genes com funções idênticas."
        ],
        "res": "Na epistasia dominante (12:3:1), as classes $9/16$ ($W\\_Y\\_$) e $3/16$ ($W\\_yy$) exibem o mesmo fenótipo epistático branco ($12/16$), restando $3/16$ amarelo ($wwY\\_$) e $1/16$ verde ($wwyy$)."
    },
    {
        "enunciado": "Em abóboras, o alelo dominante W inibe a cor e produz frutos brancos, enquanto em plantas ww, o alelo Y produz frutos amarelos e yy frutos verdes. O fenótipo de plantas W_Y_ e W_yy é:",
        "correta": "Frutos brancos em ambos os casos, devido à ação epistática dominante do alelo W.",
        "distratores": [
            "Frutos amarelos em W_Y_ e frutos verdes em W_yy, conforme a Segunda Lei.",
            "Frutos verdes em ambos os genótipos, por inibição direta da clorofila.",
            "Frutos listrados de amarelo e verde, por codominância entre W e Y.",
            "Frutos albinos inviáveis que apodrecem antes da maturação completa."
        ],
        "res": "Qualquer planta portadora do alelo dominante $W$ terá frutos brancos, independentemente de possuir $Y$ ou $yy$, caracterizando epistasia dominante."
    },
    {
        "enunciado": "A herança quantitativa (poligenia ou multifatorial) diferencia-se geneticamente das características qualitativas por apresentar:",
        "correta": "Variação fenotípica contínua governada por múltiplos pares de genes com efeito cumulativo aditivo.",
        "distratores": [
            "Classes fenotípicas discretas e descontínuas com dominância estrita total.",
            "Herança ligada ao cromossomo Y com transmissão exclusivamente paternal.",
            "Inativação completa de todos os alelos recessivos em células embrionárias.",
            "Ausência de qualquer influência ou interação com fatores do meio ambiente."
        ],
        "res": "A herança quantitativa envolve vários pares de genes (poligenes) cujos alelos aditivos acumulam pequenos efeitos quantitativos, originando variação contínua no fenótipo."
    },
    {
        "enunciado": "A representação gráfica clássica da distribuição de frequências fenotípicas de uma característica quantitativa em uma grande população é:",
        "correta": "Uma curva contínua em formato de sino, correspondente à distribuição normal de Gauss.",
        "distratores": [
            "Um gráfico em degraus descontínuos com apenas duas barras de altura igual.",
            "Uma reta ascendente linear com coeficiente de determinação nulo.",
            "Uma parábola invertida assimétrica concentrada nos fenótipos recessivos.",
            "Uma hipérbole decrescente que converge para a letalidade embrionária."
        ],
        "res": "Características poligênicas distribuem-se na população seguindo uma curva normal de Gauss (formato de sino), com a maioria dos indivíduos nos valores médios e poucos nos extremos."
    },
    {
        "enunciado": "Em estudos de herança quantitativa poligênica, os alelos que contribuem incrementalmente para aumentar a intensidade da característica mensurada são denominados:",
        "correta": "Alelos aditivos (ou efetivos), cuja quantidade define o grau fenotípico final.",
        "distratores": [
            "Alelos epistáticos dominantes, que anulam a expressão do loco homólogo.",
            "Alelos letais balanceados, que causam mortalidade em dose homozigótica.",
            "Alelos hipostáticos neutros, que impedem a replicação celular no fuso.",
            "Alelos pleiotrópicos nulos, que atuam isolados sem cooperar com outros locos."
        ],
        "res": "Os alelos aditivos (ou efetivos) contribuem individualmente com uma parcela fixa para a expressão da característica (como tamanho, peso, pigmentação), somando seus efeitos."
    },
    {
        "enunciado": "O fenômeno genético no qual uma única mutação ou par de alelos provoca múltiplos efeitos fenotípicos distintos e aparentemente desconexos no organismo é chamado de:",
        "correta": "Pleiotropia, como na anemia falciforme que gera dores, anemia e lesões em múltiplos órgãos.",
        "distratores": [
            "Poligenia, em que vários genes atuam na construção de um só fenótipo.",
            "Epistasia dominante duplicada, originando proporção de 15:1 na progênie.",
            "Penetrância incompleta induzida por agentes mutagênicos radioativos.",
            "Linkage absoluto, que restringe a formação de gametas recombinantes."
        ],
        "res": "Na pleiotropia, um único gene afeta duas ou mais características fenotípicas não relacionadas diretamente, em contraste com a poligenia, onde muitos genes controlam uma só característica."
    },
    {
        "enunciado": "Nas flores de ervilha-de-cheiro analisadas por Bateson e Punnett, a cor púrpura exige alelos dominantes em dois locos (C_P_), resultando na proporção 9:7 na F2. Essa interação é chamada de:",
        "correta": "Epistasia recessiva duplicada (ou ação de genes complementares).",
        "distratores": [
            "Epistasia dominante simples com supressão de vias pigmentares.",
            "Herança poligênica contínua sem intervenção enzimática sequencial.",
            "Codominância alélica com segregação independente em pares homólogos.",
            "Pleiotropia clássica com letalidade de todos os embriões duplo-recessivos."
        ],
        "res": "Na epistasia recessiva duplicada (9:7), a homozigose recessiva em qualquer um dos locos ($cc$ ou $pp$) interrompe a rota bioquímica, produzindo flores brancas ($7/16$) e apenas $C\\_P\\_$ púrpura ($9/16$)."
    },
    {
        "enunciado": "Em linhagens de galinhas Leghorn, o alelo I inibe a cor da plumagem, enquanto no genótipo ii, o alelo C produz penas coloridas e cc penas brancas, gerando a proporção 13:3. Trata-se de:",
        "correta": "Epistasia dominante e recessiva, com inibição por I dominante ou por cc recessivo.",
        "distratores": [
            "Epistasia recessiva simples com acúmulo de carotenoides na plumagem.",
            "Herança quantitativa aditiva com segregação contínua de quatro alelos.",
            "Interação de genes duplicados aditivos com proporção de 15 coloridas : 1 branca.",
            "Herança estritamente mitocondrial com transmissão maternal de pigmentos."
        ],
        "res": "Na proporção 13 brancas : 3 coloridas, as brancas englobam $I\\_C\\_$ (9), $I\\_cc$ (3) e $iicc$ (1), somando 13/16, enquanto apenas $iiC\\_$ (3/16) manifesta cor."
    },
    {
        "enunciado": "Em uma característica poligênica controlada por 2 pares de genes (n = 2), o número total de classes fenotípicas possíveis geradas pelo cruzamento de duplo-heterozigotos é:",
        "correta": "5 classes fenotípicas, calculadas pela fórmula fundamental 2n + 1.",
        "distratores": [
            "4 classes fenotípicas, de acordo com o quadrado de cruzamentos de Punnett.",
            "3 classes fenotípicas, seguindo a proporção da dominância incompleta.",
            "16 classes fenotípicas, calculadas elevando o número de alelos à quarta potência.",
            "9 classes fenotípicas, decorrente da combinação genotípica mendeliana."
        ],
        "res": "O número de classes fenotípicas em herança quantitativa é dado por $2n + 1$. Para $n = 2$ pares de genes, temos $2(2) + 1 = 5$ classes (com 4, 3, 2, 1 ou 0 alelos aditivos)."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Uma galinha de crista rosa homozigota (RRee) é cruzada com um galo de crista ervilha homozigoto (rrEE). Qual será a morfologia da crista de 100% da sua prole F1?",
        "correta": "Crista noz (genótipo RrEe), resultante da interação entre os alelos dominantes R e E.",
        "distratores": [
            "Crista rosa, devido à dominância epistática do loco R sobre o loco E.",
            "Crista ervilha, por inibição enzimática promovida pelo alelo E.",
            "Crista simples, decorrente de homozigose funcional no genoma F1.",
            "Metade com crista rosa e metade com crista ervilha, em segregação 1:1."
        ],
        "res": "O cruzamento $RRee \\times rrEE$ produz 100% de descendentes duplo-heterozigotos $RrEe$. Pela interação gênica, indivíduos portadores de pelo menos um $R$ e um $E$ exibem crista noz."
    },
    {
        "enunciado": "Uma ave fêmea com crista rosa de genótipo $Rree$ é acasalada com um macho de crista simples ($rree$). A frequência percentual prevista de pintinhos exibindo crista simples na prole é de:",
        "correta": "50% (1/2), pois metade da prole herdará a combinação alélica rree.",
        "distratores": [
            "25% (1/4), seguindo a proporção recessiva da Segunda Lei de Mendel.",
            "75% (3/4), decorrente da expressividade dominante do alelo r simples.",
            "100%, visto que o progenitor paterno doa apenas alelos recessivos.",
            "0%, pois a presença do alelo R em heterozigose impede a crista simples."
        ],
        "res": "O cruzamento é $Rree \\times rree$. No loco R temos $1/2\\ Rr$ (rosa) e $1/2\\ rr$. Como ambos são $ee$, a prole será $1/2\\ Rree$ (crista rosa) e $1/2\\ rree$ (crista simples), ou seja, 50%."
    },
    {
        "enunciado": "Em cães labradores, cruza-se um macho preto duplo-heterozigoto (BbEe) com uma fêmea marrom heterozigota (bbEe). Qual é a probabilidade esperada de nascer um filhote marrom?",
        "correta": "3/8 (37,5%), correspondente ao produto das probabilidades (1/2 bb × 3/4 E_).",
        "distratores": [
            "1/4 (25%), calculando a probabilidade de homozigose recessiva isolada.",
            "1/8 (12,5%), considerando apenas o genótipo duplo-homozigoto bbee.",
            "1/2 (50%), confundindo a dominância do loco E com segregação monoíbrida.",
            "9/16 (56,25%), que é a frequência da classe preta di-híbrida clássica."
        ],
        "res": "Para ser marrom, o cão precisa ser $bbE\\_$. No cruzamento $Bb \\times bb$, a chance de $bb$ é $1/2$. No cruzamento $Ee \\times Ee$, a chance de $E\\_$ é $3/4$. Multiplicando: $1/2 \\times 3/4 = 3/8$ (37,5%)."
    },
    {
        "enunciado": "Considerando o mesmo acasalamento de cães labradores (BbEe × bbEe), qual é a chance de a fêmea parir um filhote com pelagem amarela (dourada)?",
        "correta": "1/4 (25%), visto que a probabilidade de gerar a homozigose recessiva ee é de 1/4.",
        "distratores": [
            "1/8 (12,5%), multiplicando a chance de ee pela homozigose recessiva bb.",
            "3/8 (37,5%), confundindo a fração amarela com a fração de filhotes marrons.",
            "1/2 (50%), dividindo as classes fenotípicas de forma equiprovável.",
            "3/16 (18,75%), proporção restrita a cruzamentos entre duplo-heterozigotos."
        ],
        "res": "Para ser amarelo em epistasia recessiva, o cão precisa ser $\\_\\_ee$. No cruzamento $Ee \\times Ee$, a probabilidade de gerar $ee$ é exatamente $1/4$ (25%), independentemente do loco B."
    },
    {
        "enunciado": "Um criador cruza dois cães labradores de pelagem amarela de genótipos conhecidos BBee e bbee. Qual coloração de pelagem apresentarão todos os filhotes dessa ninhada?",
        "correta": "100% de pelagem amarela, pois todos os filhotes herdarão a homozigose epistática ee.",
        "distratores": [
            "50% pretos e 50% marrons, pela restauração dos alelos dominantes B.",
            "100% de pelagem preta, devido ao genótipo heterozigoto Bb formado na F1.",
            "75% amarelos e 25% marrons, respeitando a segregação do loco B.",
            "100% albinos com ausência completa de melanina na trufa e na íris."
        ],
        "res": "O cruzamento $BBee \\times bbee$ gera filhotes com genótipo $Bbee$. Como possuem a homozigose $ee$, a deposição de pigmento na haste do pelo é totalmente bloqueada, sendo 100% amarelos."
    },
    {
        "enunciado": "Pode um casal legítimo de cães labradores amarelos (dourados) gerar naturalmente um filhote de pelagem preta ou marrom?",
        "correta": "Não, pois ambos os pais amarelos são homozigotos recessivos ee e transmitem apenas o alelo e.",
        "distratores": [
            "Sim, desde que a mãe seja heterozigota para o alelo dominante de depósito E.",
            "Sim, caso o macho possua alelo B em dose dupla na sua linhagem paterna.",
            "Sim, por segregação independente mendeliana clássica de alelos dominantes.",
            "Sim, mediante ativação epigenética induzida por dieta rica em tirosina."
        ],
        "res": "Cães amarelos são obrigatoriamente $ee$. Dois animais $ee$ só podem transmitir gametas $e$ para seus descendentes, que serão sempre $ee$ (amarelos). Logo, é biologicamente impossível gerarem pretos ou marrons."
    },
    {
        "enunciado": "Em abóboras (epistasia dominante, em que W impede cor gerando frutos brancos, wwY_ é amarelo e wwyy é verde), cruza-se WwYy × wwYy. Qual a proporção esperada de frutos verdes?",
        "correta": "1/8 (12,5%), calculada pelo produto das probabilidades (1/2 ww × 1/4 yy).",
        "distratores": [
            "1/16 (6,25%), correspondente ao duplo-homozigoto recessivo da F2 mendeliana.",
            "1/4 (25%), calculando a probabilidade isolada de homozigose recessiva no loco Y.",
            "3/8 (37,5%), confundindo a frequência de frutos verdes com a de frutos amarelos.",
            "1/2 (50%), que representa o total somado de frutos pigmentados da prole."
        ],
        "res": "Para o fruto ser verde, precisa ter genótipo $wwyy$. No cruzamento $Ww \\times ww$, a chance de $ww$ é $1/2$. No cruzamento $Yy \\times Yy$, a chance de $yy$ é $1/4$. Multiplicando: $1/2 \\times 1/4 = 1/8$ (12,5%)."
    },
    {
        "enunciado": "No mesmo cruzamento de abóboras (WwYy × wwYy), qual é a probabilidade de nascer uma abóbora com fruto de coloração amarela?",
        "correta": "3/8 (37,5%), resultante da multiplicação da fração ww (1/2) pela fração Y_ (3/4).",
        "distratores": [
            "3/16 (18,75%), que seria a taxa obtida no cruzamento diíbrido clássico WwYy × WwYy.",
            "1/2 (50%), considerando a proporção total de plantas não brancas na geração.",
            "1/4 (25%), dividindo as classes fenotípicas pigmentadas em partes iguais.",
            "3/4 (75%), equivalente à frequência fenotípica isolada de alelos dominantes Y."
        ],
        "res": "Frutos amarelos exigem o genótipo $wwY\\_$. No cruzamento $Ww \\times ww$, a probabilidade de $ww$ é $1/2$. No cruzamento $Yy \\times Yy$, a probabilidade de $Y\\_$ é $3/4$. Portanto: $1/2 \\times 3/4 = 3/8$ (37,5%)."
    },
    {
        "enunciado": "Em uma planta, a altura do caule é controlada por 3 pares de genes com efeito aditivo (A, B e C). Quantas classes fenotípicas distintas para a altura existirão nessa espécie?",
        "correta": "7 classes fenotípicas, variando de zero a seis alelos aditivos pelo modelo 2n + 1.",
        "distratores": [
            "6 classes fenotípicas, correspondente ao número total de alelos aditivos possíveis.",
            "8 classes fenotípicas, elevando a base dois à quantidade de pares polimórficos.",
            "5 classes fenotípicas, assumindo que os alelos recessivos exercem inibição parcial.",
            "12 classes fenotípicas, duplicando o número de locos cromossômicos envolvidos."
        ],
        "res": "Com $n = 3$ pares de genes, o número de classes fenotípicas é $2n + 1 = 2(3) + 1 = 7$ classes (indivíduos com 6, 5, 4, 3, 2, 1 ou 0 alelos aditivos)."
    },
    {
        "enunciado": "No cruzamento entre duas plantas tri-híbridas (AaBbCc × AaBbCc) para a altura do caule (3 pares de genes), qual é a frequência esperada de indivíduos com a altura mínima extrema (aabbcc)?",
        "correta": "1/64, calculada pela fórmula (1/4)^n para homozigose extrema com n = 3.",
        "distratores": [
            "1/16, confundindo a herança tri-híbrida com o modelo diíbrido de dois pares.",
            "1/8, calculando a chance de homozigose recessiva para apenas um loco gênico.",
            "1/32, multiplicando a frequência de heterozigose pela de homozigose.",
            "1/256, correspondente a uma poligenia controlada por quatro pares de genes."
        ],
        "res": "A proporção dos fenótipos extremos (mínimo ou máximo) em poligenia é dada por $(1/4)^n$. Como $n = 3$, temos $(1/4)^3 = 1/64$."
    },
    {
        "enunciado": "Uma planta com genótipo aabb tem altura mínima de 12 cm e a planta AABB atinge 28 cm. Sabendo que os 2 pares atuam aditivamente, quanto cada alelo dominante acrescenta à altura?",
        "correta": "4 cm por alelo aditivo, dividindo o ganho total de 16 cm pelos 4 alelos aditivos.",
        "distratores": [
            "8 cm por alelo aditivo, dividindo a diferença pelo número de pares gênicos.",
            "2 cm por alelo aditivo, dividindo o valor mínimo pela quantidade de locos.",
            "7 cm por alelo aditivo, subtraindo os alelos recessivos da altura média.",
            "16 cm por alelo aditivo, assumindo que cada alelo dominante expressa o valor total."
        ],
        "res": "A diferença fenotípica total é $28 - 12 = 16$ cm. O número máximo de alelos aditivos em $AABB$ é 4. Dividindo o incremento: $16\\text{ cm} / 4 = 4$ cm por alelo aditivo."
    },
    {
        "enunciado": "Com base nos parâmetros da questão anterior (altura básica de 12 cm e acréscimo de 4 cm por alelo efetivo), qual será a altura de uma planta portadora do genótipo AaBb?",
        "correta": "20 cm, somando 12 cm de base com 8 cm correspondentes aos dois alelos aditivos.",
        "distratores": [
            "16 cm, adicionando apenas o valor de um único alelo dominante mensurável.",
            "24 cm, considerando a presença de três alelos efetivos no genoma vegetal.",
            "28 cm, atribuindo altura máxima em virtude da presença de alelos dominantes.",
            "12 cm, alegando que a heterozigose anula a expressão dos alelos aditivos."
        ],
        "res": "O genótipo $AaBb$ possui 2 alelos aditivos ($A$ e $B$). A altura final será: $\\text{Altura base} + (2 \\times 4\\text{ cm}) = 12 + 8 = 20$ cm."
    },
    {
        "enunciado": "Uma planta de genótipo AAbb (20 cm) é cruzada com outra de genótipo aaBB (20 cm). Qual será a estatura média de 100% das plantas resultantes na geração F1?",
        "correta": "20 cm, visto que todos os indivíduos F1 apresentarão o genótipo AaBb com 2 alelos aditivos.",
        "distratores": [
            "28 cm, em decorrência do vigor híbrido e da heterose gerada no cruzamento.",
            "12 cm, retornando à condição fenotípica mínima dos ancestrais homozigotos.",
            "16 cm, por decaimento na expressão enzimática das giberelinas vegetais.",
            "40 cm, somando diretamente as alturas dos dois exemplares genitores cruzados."
        ],
        "res": "O cruzamento $AAbb \\times aaBB$ produz exclusivamente indivíduos $AaBb$. Como cada indivíduo $AaBb$ possui exatamente 2 alelos aditivos, sua altura será: $12 + (2 \\times 4) = 20$ cm."
    },
    {
        "enunciado": "No modelo clássico de Davenport para pigmentação da pele humana (2 pares de genes aditivos A e B), o cruzamento entre dois mulatos médios di-híbridos (AaBb × AaBb) gera quantos fenótipos?",
        "correta": "5 fenótipos distintos: negro, mulato escuro, mulato médio, mulato claro e branco.",
        "distratores": [
            "3 fenótipos distintos: negro, mulato médio e branco, em dominância incompleta.",
            "4 fenótipos distintos, correspondentes às quatro combinações gaméticas da meiose.",
            "9 fenótipos distintos, acompanhando o número de classes genotípicas formadas.",
            "16 fenótipos distintos, equivalente ao número total de combinações zigóticas."
        ],
        "res": "Para 2 pares de genes ($n = 2$), existem $2(2) + 1 = 5$ classes fenotípicas: 4 alelos aditivos (negro), 3 (mulato escuro), 2 (mulato médio), 1 (mulato claro) e 0 (branco)."
    },
    {
        "enunciado": "Suponha que dois indivíduos com pele mulata média ($AaBb$) tenham um concepto. Qual fração matemática representa a possibilidade de esse filho nascer com a compleição cutânea branca ($aabb$)?",
        "correta": "1/16 (6,25%), correspondente à frequência da classe fenotípica sem nenhum alelo aditivo.",
        "distratores": [
            "1/4 (25%), assumindo herança mendeliana monoíbrida simples de dominância.",
            "1/8 (12,5%), calculando a probabilidade de homozigose em apenas um dos locos.",
            "6/16 (37,5%), que representa a frequência esperada para a classe mulato médio.",
            "0%, sob a premissa incorreta de que pais mulatos não podem ter filhos brancos."
        ],
        "res": "A classe fenotípica branca exige o genótipo $aabb$ (zero alelos aditivos). No cruzamento $AaBb \\times AaBb$, a chance de $aabb$ é de $1/4 (aa) \\times 1/4 (bb) = 1/16$ (6,25%)."
    },
    {
        "enunciado": "Em relação a progenitores heterozigotos para ambos os pares de alelos da pigmentação ($AaBb$), que proporção dos descendentes herdará precisamente dois alelos cumulativos de melanina?",
        "correta": "6/16 ou 3/8 (37,5%), que é a classe fenotípica mais frequente no ponto central da curva.",
        "distratores": [
            "4/16 (25%), que é a probabilidade exclusiva da classe mulato escuro.",
            "1/16 (6,25%), correspondente às classes fenotípicas extremas do triângulo de Pascal.",
            "1/2 (50%), superestimando a proporção de heterozigose na progênie total.",
            "9/16 (56,25%), confundindo herança quantitativa com proporção fenotípica da 2ª Lei."
        ],
        "res": "A classe com 2 alelos aditivos engloba os genótipos: $AAbb$ (1), $aaBB$ (1) e $AaBb$ (4), totalizando $1 + 1 + 4 = 6/16 = 3/8$ (37,5%)."
    },
    {
        "enunciado": "Um homem com fenótipo negro (AABB) casa-se com uma mulher de fenótipo branco (aabb). Qual será a pigmentação da pele de 100% dos seus filhos biológicos?",
        "correta": "Mulato médio (genótipo AaBb), com exatamente dois alelos aditivos de pigmentação.",
        "distratores": [
            "Negro (genótipo AABB), em razão da dominância absoluta dos alelos paternos.",
            "Mulato escuro (genótipo AABb), herdando três alelos efetivos do genoma materno.",
            "Branco (genótipo aabb), devido à inativação mitocondrial de melanócitos fetais.",
            "Metade mulato escuro e metade mulato claro, em distribuição bimodal simétrica."
        ],
        "res": "O pai $AABB$ só produz gametas $AB$, e a mãe $aabb$ só produz gametas $ab$. Todos os filhos serão duplo-heterozigotos $AaBb$ (2 alelos aditivos), fenotipicamente mulatos médios."
    },
    {
        "enunciado": "Considere o matrimônio entre um homem de constituição genética $AaBb$ e uma mulher de genótipo $aabb$. Qual a probabilidade de conceberem um bebê dotado de apenas um único alelo efetivo de melanina?",
        "correta": "50% (2/4 ou 1/2), resultante dos genótipos Aabb e aaBb que somam 2/4 da prole.",
        "distratores": [
            "25% (1/4), considerando apenas a probabilidade isolada do genótipo Aabb.",
            "12,5% (1/8), multiplicando as frações por alelos maternos recessivos nulos.",
            "75% (3/4), assumindo dominância dos alelos herdados do genitor paterno.",
            "6,25% (1/16), correspondente à probabilidade teórica de cruzamentos di-híbridos."
        ],
        "res": "O indivíduo $AaBb$ produz 4 gametas (25% $AB$, 25% $Ab$, 25% $aB$, 25% $ab$), e a mulher só produz $ab$. Os genótipos com 1 alelo aditivo são $Ab/ab$ ($Aabb$) e $aB/ab$ ($aaBb$), totalizando $25\\% + 25\\% = 50\\%$."
    },
    {
        "enunciado": "Em camundongos, o alelo A produz pelagem aguti e a pelagem preta. O alelo c em homozigose (cc) impede qualquer pigmentação (albinismo epistático). Cruzando AaCc × AaCc, qual a fração de albinos?",
        "correta": "4/16 (25%), pois qualquer combinação genotípica com homozigose cc impede a cor.",
        "distratores": [
            "1/16 (6,25%), restrita ao genótipo duplamente homozigoto recessivo aacc.",
            "3/16 (18,75%), correspondente à fração esperada para indivíduos de pelagem preta.",
            "9/16 (56,25%), que representa a frequência dos descendentes de pelagem aguti.",
            "12/16 (75%), confundindo epistasia recessiva com epistasia dominante de cor."
        ],
        "res": "Em epistasia recessiva com genótipos heterozigotos ($AaCc \\times AaCc$), todos os descendentes com $cc$ são albinos: $3/16\\ A\\_cc + 1/16\\ aacc = 4/16$ (25%)."
    },
    {
        "enunciado": "No mesmo cruzamento de camundongos (AaCc × AaCc), qual é a fração esperada de descendentes com pelagem preta (genótipo aaC_)?",
        "correta": "3/16 (18,75%), calculada pela multiplicação de 1/4 aa por 3/4 C_.",
        "distratores": [
            "9/16 (56,25%), correspondente à frequência dos camundongos com pelagem aguti.",
            "4/16 (25%), referente à somatória total de descendentes com fenótipo albino.",
            "1/16 (6,25%), que seria a frequência caso a pelagem preta exigisse aacc.",
            "6/16 (37,5%), calculando erroneamente a heterozigose para ambos os locos."
        ],
        "res": "Para ter pelagem preta, o camundongo deve ser recessivo no loco A ($aa$, chance $1/4$) e funcional no loco C ($C\\_$, chance $3/4$). Portanto: $1/4 \\times 3/4 = 3/16$ (18,75%)."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3 passos cognitivos com Scaffolding
    # =========================================================================
    {
        "enunciado": "Em uma granja, realizou-se a cópula entre espécimes de galináceos com os genótipos $RrEe$ e $Rree$. Aponte a taxa teórica de descendentes que expressarão o fenótipo duplo-recessivo da crista:",
        "correta": "1/8 (12,5%), calculada multiplicando 1/4 rr por 1/2 ee.",
        "distratores": [
            "1/16 (6,25%), que seria a probabilidade obtida entre dois duplo-heterozigotos.",
            "1/4 (25%), calculando apenas a probabilidade de homozigose recessiva no loco R.",
            "3/8 (37,5%), confundindo a frequência de crista simples com a de crista rosa.",
            "1/2 (50%), correspondente à frequência esperada de filhotes com crista noz."
        ],
        "res": "- **Etapa 1:** A crista simples manifesta-se unicamente no genótipo duplo-homozigoto recessivo $rree$. Analisam-se os locos separadamente a partir de $RrEe \\times Rree$.\n- **Etapa 2:** No loco R: $Rr \\times Rr \\rightarrow P(rr) = 1/4$. No loco E: $Ee \\times ee \\rightarrow P(ee) = 1/2$. Multiplicando as probabilidades independentes: $1/4 \\times 1/2 = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Uma labradora amarela gerou ninhada contendo filhotes pretos, marrons e amarelos. Sabendo que o pai dos filhotes possui pelagem marrom, determine com rigor o genótipo da mãe e do pai:",
        "correta": "Mãe Bbee e pai bbEe, permitindo a segregação de todas as três cores de pelagem.",
        "distratores": [
            "Mãe BBee e pai bbEE, gerando filhotes de pelagem exclusivamente preta.",
            "Mãe bbee e pai bbEe, impossibilitando a geração de qualquer filhote preto.",
            "Mãe Bbee e pai BbEe, em desacordo com o fenótipo marrom obrigatório do pai.",
            "Mãe BBee e pai bbEe, incapaz de gerar filhotes marrons com genótipo bb."
        ],
        "res": "- **Etapa 1:** O pai é marrom ($bbE\\_$). Como nasceram filhotes amarelos ($ee$), o pai deve doar um alelo $e$, sendo obrigatoriamente $bbEe$.\n- **Etapa 2:** A mãe é amarela ($\\_\\_ee$). Como nasceram filhotes pretos ($B\\_E\\_$), a mãe deve obrigatoriamente fornecer o alelo dominante $B$. Como também nasceram filhotes marrons ($bb$), a mãe deve doar um alelo $b$. Logo, a mãe é $Bbee$."
    },
    {
        "enunciado": "Dois cães labradores pretos di-híbridos (BbEe × BbEe) tiveram uma ninhada com exatamente 16 filhotes. Quantos filhotes com pelagem marrom são esperados estatisticamente?",
        "correta": "3 filhotes marrons, decorrente da fração esperada de 3/16 aplicada a 16 filhotes.",
        "distratores": [
            "9 filhotes marrons, confundindo a fração marrom com a classe preta majoritária.",
            "4 filhotes marrons, que corresponde à quantidade esperada de filhotes amarelos.",
            "1 filhote marrom, calculando apenas a ocorrência do duplo-recessivo bbee.",
            "6 filhotes marrons, superestimando a heterozigose na pelagem de labradores."
        ],
        "res": "- **Etapa 1:** Em epistasia recessiva (9 pretos : 3 marrons : 4 amarelos), a frequência fenotípica teórica de cães marrons ($bbE\\_$) é de $3/16$.\n- **Etapa 2:** Multiplicando a fração teórica pelo total de filhotes da ninhada: $16 \\times (3/16) = 3$ filhotes marrons esperados."
    },
    {
        "enunciado": "Em abóboras (epistasia dominante de fruto branco W), cruza-se uma planta branca heterozigota (Wwyy) com uma amarela (wwYy). Calcule a proporção de frutos amarelos e verdes esperada na prole:",
        "correta": "25% de frutos amarelos e 25% de frutos verdes (proporção 2 brancos : 1 amarelo : 1 verde).",
        "distratores": [
            "50% de frutos amarelos e zero de frutos verdes, pela dominância do alelo Y.",
            "37,5% de frutos amarelos e 12,5% de frutos verdes, como em cruzamentos di-híbridos.",
            "12,5% de frutos amarelos e 37,5% de frutos verdes, invertendo a segregação alélica.",
            "75% de frutos amarelos e 25% de frutos verdes, desconsiderando a classe branca."
        ],
        "res": "- **Etapa 1:** Analisando a segregação: $Ww \\times ww \\rightarrow 1/2\\ Ww$ (brancos) e $1/2\\ ww$ (coloridos). Para a cor: $yy \\times Yy \\rightarrow 1/2\\ Yy$ (amarelo) e $1/2\\ yy$ (verde).\n- **Etapa 2:** Os frutos brancos somam $1/2$ (50%). Entre os $1/2\\ ww$, metade é amarelo ($1/2 \\times 1/2 = 1/4 = 25\\%$) e metade é verde ($1/2 \\times 1/2 = 1/4 = 25\\%$)."
    },
    {
        "enunciado": "Em tomateiros, a massa do fruto varia de 80 g (aabbcc) a 200 g (AABBCC), governada por 3 pares aditivos. Calcule a contribuição de cada alelo aditivo e o peso de um fruto de planta AaBbCc:",
        "correta": "20 g por alelo aditivo e peso final de 140 g para o fruto tri-heterozigoto.",
        "distratores": [
            "40 g por alelo aditivo e peso final de 160 g para o fruto tri-heterozigoto.",
            "10 g por alelo aditivo e peso final de 110 g para o fruto tri-heterozigoto.",
            "30 g por alelo aditivo e peso final de 170 g para o fruto tri-heterozigoto.",
            "20 g por alelo aditivo e peso final de 200 g para o fruto tri-heterozigoto."
        ],
        "res": "- **Etapa 1:** Ganho total $= 200 - 80 = 120$ g. Como são 3 pares, o número máximo de alelos aditivos é 6. Valor por alelo aditivo $= 120 / 6 = 20$ g.\n- **Etapa 2:** A planta $AaBbCc$ possui 3 alelos aditivos. Seu peso será: $80\\text{ g} + (3 \\times 20\\text{ g}) = 80 + 60 = 140$ g."
    },
    {
        "enunciado": "No cruzamento entre duas plantas tri-híbridas AaBbCc do caso anterior (massa de 80 g a 200 g, com 20 g por alelo), qual é a probabilidade de se obter um fruto pesando exatamente 160 g?",
        "correta": "15/64 (23,4%), correspondente à classe fenotípica portadora de 4 alelos aditivos.",
        "distratores": [
            "20/64 (31,25%), que seria a frequência da classe média central com 3 alelos aditivos.",
            "6/64 (9,37%), confundindo a contagem com o número de combinações para 5 alelos.",
            "1/64 (1,56%), calculando a probabilidade de homozigose extrema de peso máximo.",
            "15/16 (93,75%), somando incorretamente todas as classes que possuem alelos A ou B."
        ],
        "res": "- **Etapa 1:** Para pesar 160 g: $160 = 80 + (k \\times 20) \\rightarrow 20k = 80 \\rightarrow k = 4$ alelos aditivos. Em 6 posições alélicas, o número de maneiras de escolher 4 alelos é dado pelo binômio $\\binom{6}{4} = 15$.\n- **Etapa 2:** O total de combinações zigóticas é $4^3 = 64$. Logo, a probabilidade é de $15/64$ (aproximadamente $23,4\\%$)."
    },
    {
        "enunciado": "Em uma espécie vegetal, dois genes duplicados exibem epistasia dominante duplicada (proporção 15:1 na F2). Em um lote de 480 plantas F2 analisadas, quantas terão o fenótipo duplo-recessivo?",
        "correta": "30 plantas, obtidas aplicando a fração teórica de 1/16 sobre a amostra de 480 plantas.",
        "distratores": [
            "15 plantas, assumindo que a taxa de homozigose equivale ao valor do numerador.",
            "120 plantas, correspondente a um quarto da progênie total colhida na estufa.",
            "60 plantas, duplicando a frequência estimada para cobrir a poliploidia vegetal.",
            "450 plantas, que representa o número esperado de plantas com o fenótipo dominante."
        ],
        "res": "- **Etapa 1:** Em epistasia dominante duplicada (15:1), apenas os indivíduos duplo-homozigotos recessivos ($aabb$) exibem o fenótipo alternativo, em proporção de $1/16$.\n- **Etapa 2:** Aplicando ao total amostrado: $480 \\times (1/16) = 30$ plantas duplo-recessivas."
    },
    {
        "enunciado": "No comprimento de espigas de milho (poligenia), o cruzamento entre linhagens puras de 10 cm e 26 cm gera F1 com 18 cm. Na F2 com 1.024 plantas, 4 espigas tinham 10 cm e 4 tinham 26 cm. Quantos pares de genes atuam?",
        "correta": "4 pares de genes, pois a fração extrema observada de 4/1.024 equivale a 1/256 = (1/4)^4.",
        "distratores": [
            "3 pares de genes, em virtude da simetria verificada na altura média de 18 cm.",
            "2 pares de genes, associando cada extremo a apenas um loco cromossômico isolado.",
            "5 pares de genes, calculando a razão logarítmica sobre o total de progênie F2.",
            "8 pares de genes, multiplicando o número de locos pelo total de alelos homólogos."
        ],
        "res": "- **Etapa 1:** A frequência de cada classe extrema observada na F2 é de $4 / 1.024 = 1 / 256$.\n- **Etapa 2:** Pela regra de Davenport e Nilsson-Ehle, a fração de extremos é dada por $(1/4)^n$. Como $(1/4)^4 = 1/256$, conclui-se que atuam exatamente $n = 4$ pares de genes."
    },
    {
        "enunciado": "Dois genitores com genótipo $AaBb$ consultam um geneticista sobre a gravidez vindoura. Calcule a chance estatística exata de o nascimento resultar em uma garota portadora da tonalidade negra ($AABB$):",
        "correta": "1/32 (3,125%), calculada multiplicando a chance do sexo feminino (1/2) pela de genótipo negro (1/16).",
        "distratores": [
            "1/16 (6,25%), desconsiderando a probabilidade de 50% de determinação sexual feminina.",
            "1/64 (1,56%), calculando a probabilidade como se fossem três pares de genes aditivos.",
            "3/16 (18,75%), confundindo o fenótipo negro com o fenótipo mulato escuro da prole.",
            "1/8 (12,5%), multiplicando 1/4 da heterozigose por 1/2 da probabilidade biológica de sexo."
        ],
        "res": "- **Etapa 1:** A probabilidade de obter o genótipo negro ($AABB$, 4 alelos aditivos) a partir de $AaBb \\times AaBb$ é $1/4 (AA) \\times 1/4 (BB) = 1/16$.\n- **Etapa 2:** Como o casal deseja uma filha menina, multiplica-se pela probabilidade de nascimento do sexo feminino ($1/2$): $1/16 \\times 1/2 = 1/32$ (3,125%)."
    },
    {
        "enunciado": "Em flores com epistasia recessiva duplicada (genes complementares 9 púrpuras : 7 brancas), cruza-se CcPp × CcPp. Qual é a probabilidade de nascer uma planta de flores brancas?",
        "correta": "7/16 (43,75%), somando as classes C_pp (3/16), ccP_ (3/16) e ccpp (1/16).",
        "distratores": [
            "9/16 (56,25%), correspondente à frequência esperada de flores púrpuras na progênie.",
            "1/16 (6,25%), considerando apenas o duplo-homozigoto recessivo ccpp.",
            "3/16 (18,75%), considerando apenas uma das classes de flores de pétalas brancas.",
            "1/4 (25%), estimando segregação independente clássica de dominância incompleta."
        ],
        "res": "- **Etapa 1:** A cor púrpura requer alelos dominantes em ambos os locos ($C\\_P\\_$, $9/16$). Qualquer homozigose recessiva ($cc$ ou $pp$) bloqueia a via da antocianina.\n- **Etapa 2:** As plantas brancas englobam: $3/16\\ C\\_pp + 3/16\\ ccP\\_ + 1/16\\ ccpp = 7/16$ (43,75%)."
    },
    {
        "enunciado": "Em galinhas (epistasia dominante e recessiva 13 brancas : 3 coloridas), cruza-se IiCc × IiCc. Qual é a porcentagem exata de aves com plumagem colorida esperada?",
        "correta": "18,75% (3/16), correspondente aos indivíduos que possuem genótipo iiC_.",
        "distratores": [
            "81,25% (13/16), que representa a proporção de aves com plumagem inteiramente branca.",
            "6,25% (1/16), calculando a frequência exclusiva do duplo-homozigoto iicc.",
            "25% (4/16), agrupando as classes duplo-recessivas e heterozigotas coloridas.",
            "56,25% (9/16), correspondente à fração esperada para o genótipo duplo-dominante I_C_."
        ],
        "res": "- **Etapa 1:** O alelo $I$ inibe a coloração, tornando todos os $I\\_\\_\\_$ brancos ($12/16$). O genótipo $iicc$ também é branco por não possuir o alelo de cor ($1/16$), somando 13/16 brancas.\n- **Etapa 2:** A plumagem colorida exige ausência do inibidor ($ii$) e presença do produtor de cor ($C\\_$), genótipo $iiC\\_$, cuja frequência é $3/16 = 0,1875 = 18,75\\%$."
    },
    {
        "enunciado": "Na cor de grãos de trigo (3 pares aditivos de vermelho escuro a branco), quantos alelos aditivos possui uma planta com grãos vermelhos médios na F2 e qual é a proporção dessa classe?",
        "correta": "3 alelos aditivos e proporção de 20/64 (31,25%), no ponto central do triângulo de Pascal.",
        "distratores": [
            "2 alelos aditivos e proporção de 15/64 (23,4%), situada abaixo da mediana fenotípica.",
            "4 alelos aditivos e proporção de 15/64 (23,4%), com excesso de deposição de pigmento.",
            "6 alelos aditivos e proporção de 1/64 (1,56%), correspondente ao fenótipo máximo.",
            "1 alelo aditivo e proporção de 6/64 (9,37%), típica de grãos quase despigmentados."
        ],
        "res": "- **Etapa 1:** Com 3 pares de genes, os alelos aditivos variam de 0 a 6. A classe fenotípica média central possui exatamente 3 alelos aditivos.\n- **Etapa 2:** Pelo desenvolvimento binomial ou coeficientes de Pascal para $(a+b)^6$: $1, 6, 15, 20, 15, 6, 1$. A frequência da classe com 3 alelos é $20/64 = 31,25\\%$."
    },
    {
        "enunciado": "A partir da cópula entre um cão macho de pelo negro e uma fêmea chocolate, nasceram 8 filhotes exibindo as três tonalidades da raça (pretos, marrons e amarelos). Identifique a constituição alélica do casal:",
        "correta": "Pai preto BbEe e mãe marrom bbEe.",
        "distratores": [
            "Pai preto BBEe e mãe marrom bbEe.",
            "Pai preto BbEE e mãe marrom bbEe.",
            "Pai preto BbEe e mãe marrom bbEE.",
            "Pai preto BBEE e mãe marrom bbee."
        ],
        "res": "- **Etapa 1:** O pai é preto ($B\\_E\\_$) e a mãe é marrom ($bbE\\_$). Como nasceram filhotes amarelos ($ee$), ambos os genitores devem doar o alelo $e$, sendo ambos $Ee$.\n- **Etapa 2:** Como nasceram filhotes marrons ($bb$), o pai preto deve doar um alelo $b$, sendo portanto $Bb$. Assim, o pai é $BbEe$ e a mãe é $bbEe$."
    },
    {
        "enunciado": "O peso de sementes em feijoeiros oscila em gradação contínua entre 150 mg e 450 mg, sob controle de 3 locos polimórficos. Aponte o peso estimado das sementes colhidas de uma planta com genótipo $AABBcc$:",
        "correta": "350 mg, somando 150 mg de base com 200 mg equivalentes aos 4 alelos aditivos.",
        "distratores": [
            "300 mg, calculando apenas a média aritmética simples entre os valores extremos.",
            "250 mg, considerando a contribuição de apenas dois alelos dominantes no cálculo.",
            "400 mg, adicionando incorretamente 50 mg extras decorrentes do loco em homozigose cc.",
            "450 mg, atribuindo a massa máxima pela presença de dois pares homozigotos dominantes."
        ],
        "res": "- **Etapa 1:** Ganho total $= 450 - 150 = 300$ mg. Com 3 pares, temos 6 alelos aditivos máximos. Valor por alelo aditivo $= 300 / 6 = 50$ mg.\n- **Etapa 2:** O genótipo $AABBcc$ possui 4 alelos aditivos ($A, A, B, B$). Massa final: $150\\text{ mg} + (4 \\times 50\\text{ mg}) = 150 + 200 = 350$ mg."
    },
    {
        "enunciado": "Ao acasalar dois labradores pretos di-híbridos (BbEe × BbEe), qual é a probabilidade de um filhote escolhido ao acaso ser um MACHO de pelagem PRETA?",
        "correta": "9/32 (28,125%), obtida multiplicando 1/2 (sexo masculino) por 9/16 (pelagem preta).",
        "distratores": [
            "9/16 (56,25%), desconsiderando a probabilidade de nascimento do sexo masculino.",
            "3/16 (18,75%), confundindo a pelagem preta com a ocorrência de pelagem marrom.",
            "1/2 (50%), assumindo que a dominância de B sobrepõe-se à segregação cromossômica sexual.",
            "3/32 (9,375%), multiplicando erroneamente pela proporção fenotípica da cor marrom."
        ],
        "res": "- **Etapa 1:** A probabilidade de obter pelagem preta ($B\\_E\\_$) no cruzamento $BbEe \\times BbEe$ é de $9/16$.\n- **Etapa 2:** A chance de o filhote ser macho é de $1/2$. Multiplicando: $9/16 \\times 1/2 = 9/32$ (28,125%)."
    },
    {
        "enunciado": "Em camundongos (B preto, b marrom, cc albino epistático recessivo), cruza-se BbCc × bbCc. Qual fração dos filhotes nascerá com pelagem preta?",
        "correta": "3/8 (37,5%), calculada multiplicando a chance de Bb (1/2) pela de C_ (3/4).",
        "distratores": [
            "3/16 (18,75%), que seria a frequência de filhotes pretos caso ambos fossem heterozigotos Bb.",
            "1/4 (25%), calculando a probabilidade isolada de ocorrência de filhotes albinos.",
            "1/2 (50%), desconsiderando o bloqueio epistático imposto pela homozigose cc.",
            "1/8 (12,5%), referente à probabilidade exclusiva da classe de camundongos marrons."
        ],
        "res": "- **Etapa 1:** Para ter pelagem preta, o animal precisa ser $BbC\\_$. Analisam-se os locos independentes do cruzamento $BbCc \\times bbCc$.\n- **Etapa 2:** No loco B: $Bb \\times bb \\rightarrow P(Bb) = 1/2$. No loco C: $Cc \\times Cc \\rightarrow P(C\\_) = 3/4$. Multiplicando: $1/2 \\times 3/4 = 3/8$ (37,5%)."
    },
    {
        "enunciado": "Em uma espécie de flor, a estatura varia de 30 cm a 70 cm por ação de 4 pares aditivos. Quantas classes fenotípicas existem e qual a fração esperada de plantas com 50 cm na F2?",
        "correta": "9 classes fenotípicas e fração de 70/256 (27,3%), correspondente à classe média com 4 alelos.",
        "distratores": [
            "8 classes fenotípicas e fração de 56/256 (21,9%), correspondente à classe com 3 alelos aditivos.",
            "7 classes fenotípicas e fração de 35/128 (27,3%), associando erroneamente a três pares de locos.",
            "16 classes fenotípicas e fração de 1/16 (6,25%), deduzida pelo quadrado de Punnett diíbrido.",
            "9 classes fenotípicas e fração de 1/256 (0,39%), correspondente à homozigose extrema de altura."
        ],
        "res": "- **Etapa 1:** Número de classes $= 2n + 1 = 2(4) + 1 = 9$ classes. Altura de 50 cm representa exatamente o ponto médio entre 30 e 70 cm, exigindo 4 alelos aditivos.\n- **Etapa 2:** O número de combinações para 4 alelos aditivos em 8 posições é $\\binom{8}{4} = 70$. Como o total de combinações na F2 é $4^4 = 256$, a fração é $70/256$ (27,3%)."
    },
    {
        "enunciado": "Dois galináceos duplo-heterozigotos para crista noz (RrEe × RrEe) cruzam-se. Qual é a chance de, em uma ninhada de 2 pintinhos, pelo menos um nascer com crista simples?",
        "correta": "31/256 (12,1%), obtida calculando o complemento da probabilidade de nenhum ser simples (1 - (15/16)^2).",
        "distratores": [
            "1/16 (6,25%), correspondente à probabilidade de crista simples em um único nascimento.",
            "1/256 (0,39%), calculando a probabilidade de ambos os pintinhos terem crista simples.",
            "2/16 (12,5%), somando incorretamente as probabilidades individuais sem ajuste multiplicativo.",
            "15/16 (93,75%), que representa a probabilidade de nenhum filhote apresentar crista simples."
        ],
        "res": "- **Etapa 1:** A probabilidade de um filhote ter crista simples ($rree$) é $1/16$. Logo, a probabilidade de NÃO ter crista simples é $15/16$.\n- **Etapa 2:** Para 2 pintinhos, a chance de nenhum ter crista simples é $(15/16)^2 = 225/256$. O evento complementar (pelo menos um ter crista simples) é: $1 - 225/256 = 31/256$ (12,1%)."
    },
    {
        "enunciado": "Ao estudar a poligenia da cor de bagas em uma videira, verificou-se que a proporção da classe fenotípica mínima na F2 foi de 1/1.024. Quantos pares de genes polimórficos controlam essa herança?",
        "correta": "5 pares de genes, pois a fórmula dos extremos (1/4)^n igualada a 1/1.024 resulta em n = 5.",
        "distratores": [
            "4 pares de genes, pois (1/4)^4 resulta em 1/256 combinações zigóticas totais.",
            "6 pares de genes, superestimando a quantidade de locos cromossômicos envolvidos.",
            "10 pares de genes, confundindo o número de pares com a quantidade total de alelos homólogos.",
            "3 pares de genes, que originaria uma frequência de classes extremas igual a 1/64."
        ],
        "res": "- **Etapa 1:** Na herança quantitativa, a fração de descendentes exibindo o fenótipo extremo na F2 é dada matematicamente pela relação fundamental $(1/4)^n$.\n- **Etapa 2:** Igualando os termos: $(1/4)^n = 1/1.024 \\rightarrow (1/2)^{2n} = (1/2)^{10} \\rightarrow 2n = 10 \\rightarrow n = 5$ pares de genes."
    },
    {
        "enunciado": "Em abóboras (epistasia dominante: W branco, wwY_ amarelo, wwyy verde), uma planta branca cruzada com verde (wwyy) gerou: 50% brancas, 25% amarelas e 25% verdes. Qual é o genótipo da planta branca?",
        "correta": "WwYy, pois a heterozigose em ambos os locos explica as classes pigmentadas obtidas.",
        "distratores": [
            "WWYy, o que impediria o surgimento de descendentes amarelos e verdes na prole.",
            "WwYY, que geraria 50% brancas e 50% amarelas, mas nenhum fruto de coloração verde.",
            "Wwyy, que produziria exclusivamente 50% brancas e 50% verdes, sem nenhuma amarela.",
            "WWyy, que originaria 100% de descendentes com frutos inteiramente brancos."
        ],
        "res": "- **Etapa 1:** O cruzamento com a planta teste verde ($wwyy$) revela os gametas do genitor branco. A prole teve $50\\%$ de frutos brancos ($Ww$), indicando que a planta branca é heterozigota $Ww$.\n- **Etapa 2:** Entre os frutos pigmentados ($ww$), surgiram $25\\%$ amarelos ($Yy$) e $25\\%$ verdes ($yy$) na prole total (proporção 1:1). Isso prova que a planta branca doou gametas $Y$ e $y$ em proporções iguais, sendo portanto $Yy$. Logo, o genótipo é $WwYy$."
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
    linhas.append('objeto_de_conhecimento: "Interação Gênica Não Alélica, Epistasia (Dominante e Recessiva), Herança Quantitativa (Poligenia) e Pleiotropia"')
    linhas.append('ebook_fonte: "em-bio-c46-obj1-interacao-genica-epistasia-poligenia.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Interação Gênica, Epistasia e Herança Quantitativa")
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

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: interacao-genica-epistasia-poligenia -->")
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
    linhas.append("4. BATESON, William; PUNNETT, Reginald C. Experimental studies in the physiology of heredity. *Reports to the Evolution Committee of the Royal Society*, v. 4, p. 1-60, 1908.")
    linhas.append("5. NILSSON-EHLE, Herman. Kreuzungsuntersuchungen an Hafer und Weizen. *Lunds Universitets Årsskrift*, v. 5, p. 1-122, 1909.")
    linhas.append("")

    print(f"[INFO] Distribuição do gabarito: {gabarito_contagem}")
    return "\n".join(linhas)

if __name__ == "__main__":
    validar_regras()
    markdown_content = gerar_markdown()
    
    draft_path = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c46.md"
    dest_path = r"content/medio/volume-unico/biologia/cap-46-interacao-genica-epistasia-poligenia/ebooks/em-bio-c46-obj1-interacao-genica-epistasia-poligenia-exercicios.md"
    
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
        print("[SUCESSO] Capítulo 46 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 04: Ligações Químicas e Propriedades das Substâncias
Habilidade: EF09CI04
Série: 9º Ano do Ensino Fundamental
"""

import subprocess
import sys

DESTINO_FINAL = "content/fundamental-2/9-ano/ciencias/cap-04-ligacoes-quimicas-substancias/ebooks/ef09ci04-exercicios.md"
HABILIDADE = "EF09CI04"
OBJETO = "Estrutura da matéria e ligações químicas"

# 20 Questões Básicas (q01 a q20)
basicas = [
    (
        "De acordo com a 'Regra do Octeto' formulada por Lewis e Kossel, qual objetivo energético move os átomos a formarem ligações químicas?",
        [
            "Alcançar estabilidade eletrônica semelhante à dos gases nobres, completando 8 elétrons na camada de valência (ou 2 elétrons na camada K).",
            "Eliminar todos os elétrons de suas órbitas para transformar o átomo em um bloco de prótons isolados.",
            "Multiplicar o número de nêutrons nucleares para aumentar a atração da gravidade sobre o núcleo.",
            "Absorver radiação solar visível até atingir o dobro de sua massa atômica original.",
            "Fundir seus núcleos atômicos para criar novos elementos químicos superpesados."
        ],
        "A",
        "Regra do Octeto: Átomos tendem a doar, receber ou compartilhar elétrons de valência até adquirirem a configuração estável de gás nobre com 8 elétrons na camada mais externa (ou 2 no caso do hélio)."
    ),
    (
        "Qual mecanismo eletrônico fundamental caracteriza a ocorrência de uma 'ligação iônica'?",
        [
            "A transferência definitiva de um ou mais elétrons de um átomo de baixa eletronegatividade (metal) para um átomo de alta eletronegatividade (ametal).",
            "O compartilhamento simétrico de elétrons livres entre dois átomos gasosos idênticos.",
            "A fusão das camadas eletrônicas formando uma nuvem molecular que envolve ambos os núcleos.",
            "A atração gravitacional estática exercida por átomos que possuem número atômico par.",
            "O desaparecimento espontâneo de elétrons periféricos durante o resfriamento da mistura."
        ],
        "A",
        "Mecanismo da ligação iônica: Ocorre entre espécies de acentuada diferença de eletronegatividade; o metal doa elétrons tornando-se cátion positivo e o ametal recebe elétrons tornando-se ânion negativo, unindo-se por forte atração eletrostática."
    ),
    (
        "Em qual tipo de ligação química ocorre o 'compartilhamento mútuo' de pares de elétrons entre átomos que precisam receber elétrons para atingir o octeto?",
        [
            "Ligação covalente (molecular).",
            "Ligação iônica (eletrovalente).",
            "Ligação metálica por mar de elétrons.",
            "Ligação nuclear por força forte.",
            "Ligação gravitacional interatômica."
        ],
        "A",
        "Ligação covalente: Típica entre ametais ou entre ametais e hidrogênio; por terem ambos alta eletronegatividade, nenhum átomo arranca elétrons do outro, ocorrendo a sobreposição de orbitais com compartilhamento de pares eletrônicos."
    ),
    (
        "Qual modelo científico explica com sucesso a elevada condutibilidade elétrica e térmica dos metais em estado sólido?",
        [
            "O Modelo do 'Mar de Elétrons Livres', no qual cátions metálicos fixos em um retículo cristalino encontram-se imersos em uma nuvem deslocalizada fluida de elétrons.",
            "A hipótese das órbitas planetárias elípticas onde os elétrons orbitam em alta velocidade no vácuo.",
            "O modelo da bola de bilhar maciça que impede a penetração de correntes térmicas.",
            "A teoria da repulsão de cargas elétricas que empurra o calor para fora da barra metálica.",
            "O modelo dos anéis concêntricos que giram em sentidos opostos produzindo eletricidade estática."
        ],
        "A",
        "Modelo do mar de elétrons: Nos metais, os elétrons de valência deslocalizam-se da esfera de cada átomo individual, movendo-se com extrema liberdade através de toda a rede cristalina, transportando carga e calor com facilidade."
    ),
    (
        "Por que o cloreto de sódio sólido (sal de cozinha puro) NÃO conduz corrente elétrica em temperatura ambiente?",
        [
            "Porque no retículo cristalino sólido os íons positivos e negativos encontram-se rigidamente travados em posições fixas, sem mobilidade de carga.",
            "Porque os átomos de sódio e cloro perdem suas cargas elétricas quando entram no estado sólido.",
            "Porque o sal absorve todos os elétrons do ambiente transformando-os em fótons invisíveis.",
            "Porque o cloro atua como uma barreira plástica que impede a passagem de ondas magnéticas.",
            "Porque as ligações iônicas só existem no interior de substâncias em fase gasosa."
        ],
        "A",
        "Imobilidade no retículo iônico: A condução elétrica exige portadores de carga com mobilidade física; no cristal sólido, os íons Na+ e Cl- estão fixos nas posições da rede cúbica, impedindo a passagem de corrente."
    ),
    (
        "O que acontece com a capacidade de condução elétrica do sal de cozinha (NaCl) quando ele é dissolvido em água pura?",
        [
            "Torna-se um excelente condutor elétrico, pois a água promove a dissociação iônica, liberando os cátions Na+ e os ânions Cl- para se moverem livremente pela solução.",
            "Continua sendo um isolante elétrico perfeito, pois a água destrói os íons de sódio.",
            "Perde a condutividade térmica e congela a solução aquosa instantaneamente.",
            "Passa a conduzir apenas calor, mantendo a corrente elétrica permanentemente bloqueada.",
            "Transforma-se em um gás inflamável que evapora sem deixar resíduos no béquer."
        ],
        "A",
        "Dissociação eletrolítica em água: As moléculas polares de água solvatam os íons Na+ e Cl-, quebrando a rede cristalina sólida; os íons hidratados móveis atuam como eficientes portadores de carga fechando o circuito elétrico."
    ),
    (
        "Quantos pares de elétrons são mutuamente compartilhados na formação da ligação tripla que une os dois átomos na molécula de gás nitrogênio (N2)?",
        [
            "3 pares de elétrons (totalizando 6 elétrons compartilhados).",
            "1 par de elétrons (totalizando 2 elétrons compartilhados).",
            "2 pares de elétrons (totalizando 4 elétrons compartilhados).",
            "4 pares de elétrons (totalizando 8 elétrons compartilhados).",
            "Zero pares de elétrons, pois o nitrogênio é um gás nobre inerte."
        ],
        "A",
        "Ligação tripla no N2: O átomo de nitrogênio (Grupo 15) possui 5 elétrons de valência e necessita de 3 para o octeto; ao interagirem, dois átomos de N compartilham 3 pares de elétrons (N≡N), gerando uma ligação extremamente forte."
    ),
    (
        "Qual propriedade mecânica dos metais permite que eles sejam moldados em lâminas finíssimas (como a folha de alumínio de cozinha) sem se quebrarem?",
        [
            "Maleabilidade.",
            "Ductilidade.",
            "Fragilidade vítrea.",
            "Elasticidade térmica.",
            "Porosidade superficial."
        ],
        "A",
        "Maleabilidade metálica: Capacidade de um metal ser martelado ou prensado em lâminas delgadas; como os cátions estão imersos em um mar fluido de elétrons, os planos atômicos deslizam uns sobre os outros sem romper a coesão."
    ),
    (
        "Como se denomina a capacidade dos metais de serem estirados e puxados na forma de fios contínuos e delgados (como os fios elétricos de cobre)?",
        [
            "Ductilidade.",
            "Maleabilidade.",
            "Volatilidade.",
            "Solubilidade.",
            "Higroscopicidade."
        ],
        "A",
        "Ductilidade: Propriedade física de deformação plástica sob tração mecânica que viabiliza a trefilação de metais em fios finos contínuos sem fratura."
    ),
    (
        "Por que as substâncias moleculares covalentes (como a água, o etanol e o açúcar) apresentam pontos de fusão e de ebulição substancialmente menores do que os sais iônicos?",
        [
            "Porque para fundir ou ferver uma substância molecular rompem-se apenas as fracas forças intermoleculares que unem as moléculas vizinhas, mantendo intactas as ligações covalentes intramoleculares.",
            "Porque as moléculas não possuem massa atômica real em temperatura ambiente.",
            "Porque os elétrons das ligações covalentes evaporam assim que o líquido é aquecido.",
            "Porque a gravidade do ar impede que os líquidos atinjam temperaturas superiores a cem graus.",
            "Porque as substâncias covalentes são formadas exclusivamente por metais fundidos a frio."
        ],
        "A",
        "Termodinâmica das substâncias moleculares: Na fusão do gelo ou ebulição da água, não se quebram as fortes ligações covalentes H-O dentro da molécula, mas apenas se vencem as ligações de hidrogênio intermoleculares, demandando muito menor energia térmica que quebrar a rede de um sal."
    ),
    (
        "Qual é a fórmula química do composto iônico formado pela combinação entre o metal cálcio (Ca, que doa 2 elétrons formando Ca^2+) e o ametal flúor (F, que recebe 1 elétron formando F^-)?",
        [
            "CaF2.",
            "CaF.",
            "Ca2F.",
            "Ca2F3.",
            "CaF3."
        ],
        "A",
        "Princípio da eletroneutralidade: Cada cátion Ca^2+ necessita de dois ânions F^- para neutralizar a carga (+2 - 1 - 1 = 0), estabelecendo a proporção estequiométrica 1:2 na fórmula CaF2 (Fluoreto de cálcio)."
    ),
    (
        "Qual é a natureza predominante da ligação química presente em uma barra pura de ferro metálico utilizada na construção civil?",
        [
            "Ligação metálica.",
            "Ligação iônica eletrovalente.",
            "Ligação covalente simples.",
            "Ligação de hidrogênio dipolar.",
            "Ligação de van der Waals dispersiva."
        ],
        "A",
        "Ligação metálica no ferro: Entre átomos do mesmo elemento metálico atua a ligação metálica, onde os elétrons de valência deslocalizam-se formando uma nuvem que confere rigidez, ductilidade e condutividade à barra."
    ),
    (
        "Em relação aos estados físicos das substâncias sob temperatura e pressão ambientes (25 °C e 1 atm), qual generalização é rigorosamente verdadeira para os compostos iônicos?",
        [
            "São todos sólidos cristalinos à temperatura ambiente devido às fortes atrações eletrostáticas multidirecionais de seu retículo.",
            "Apresentam-se predominantemente no estado gasoso com altíssima volatilidade no ar.",
            "São todos líquidos incolores que fervem espontaneamente sem necessidade de aquecimento.",
            "Podem ser gasosos ou líquidos de acordo com o número de nêutrons nucleares presentes.",
            "Encontram-se no estado de plasma de alta temperatura no interior de rochas basálticas."
        ],
        "A",
        "Estado físico dos compostos iônicos: As imensas energias de rede (atração coulombiana tridimensional entre cátions e ânions) exigem temperaturas elevadíssimas (tipicamente de 400 °C a mais de 2.000 °C) para fundir, garantindo estado sólido a 25 °C."
    ),
    (
        "Qual tipo de ligação química mantém unidos os átomos de hidrogênio e oxigênio no interior de uma única molécula de água (H2O)?",
        [
            "Ligação covalente (com compartilhamento de pares eletrônicos entre ametais).",
            "Ligação iônica com transferência total de elétrons do hidrogênio para o oxigênio.",
            "Ligação metálica estabelecida por elétrons livres que circulam entre as gotas.",
            "Ligação radioativa nuclear gerada por decaimento alfa espontâneo.",
            "Ligação de atrito mecânico gerada pela rotação do oxigênio gasoso."
        ],
        "A",
        "Ligações intramoleculares da água: O oxigênio (ametal) compartilha um par de elétrons com cada um dos dois hidrogênios por meio de duas ligações covalentes simples (H-O-H)."
    ),
    (
        "Por que uma amostra de sal gema (NaCl cristalino) se esfarela e quebra facilmente quando atingida por uma pancada de martelo, enquanto uma moeda de cobre apenas se deforma?",
        [
            "A pancada no cristal iônico desloca camadas de íons, fazendo cargas de mesmo sinal se confrontarem (repulsão violenta imediata que fende o cristal); no metal, o mar de elétrons absorve o deslizamento sem romper a ligação.",
            "O sal gema é composto de ar comprimido que estoura sob pressão física.",
            "O cobre possui ligações covalentes triplas que impedem qualquer alteração no formato da peça.",
            "O cloreto de sódio evapora instantaneamente em contato com a ponta de aço do martelo.",
            "Os metais não possuem átomos físicos em seu interior permitindo que o martelo atravesse a moeda."
        ],
        "A",
        "Fragilidade iônica vs tenacidade metálica: O impacto sobre o retículo cristalino iônico desalinha os planos atômicos, colocando cátion contra cátion (+ com +) e ânion contra ânion (- com -); a repulsão eletrostática mútua fratura o cristal. No metal, a nuvem fluida acomoda o deslizamento."
    ),
    (
        "Quantos elétrons de valência o átomo de oxigênio (Z = 8, distribuição 2, 6) possui e de quantos elétrons ele necessita para completar a regra do octeto?",
        [
            "Possui 6 elétrons na camada de valência e necessita de 2 elétrons para completar 8.",
            "Possui 8 elétrons na camada de valência e não necessita de nenhum elétron adicional.",
            "Possui 2 elétrons na camada de valência e necessita de 6 elétrons para completar o octeto.",
            "Possui 4 elétrons na camada de valência e precisa perder 4 elétrons para estabilizar-se.",
            "Possui 1 elétron na camada de valência e necessita de 7 elétrons para formar um ânion."
        ],
        "A",
        "Valência do oxigênio: Com 6 elétrons no nível L (2s² 2p⁴), faltam 2 elétrons para atingir a configuração estável de gás nobre do neônio (8 elétrons de valência)."
    ),
    (
        "O que representa a 'fórmula eletrônica de Lewis' para uma molécula covalente?",
        [
            "A representação gráfica onde os elétrons da camada de valência de cada átomo são desenhados como pontos ou cruzes ao redor dos símbolos químicos, evidenciando os pares compartilhados e os pares isolados.",
            "A indicação exclusiva do peso em gramas de uma única molécula de gás nobre.",
            "Uma lista numérica com os horários de início e término das reações em laboratório.",
            "A velocidade de translação dos elétrons expressa em quilômetros por hora no vácuo.",
            "A coloração que a solução assume quando aquecida na presença de indicadores ácidos."
        ],
        "A",
        "Estrutura de Lewis: Método didático e teórico criado por G. N. Lewis que ilustra a geometria dos elétrons de valência, pares ligantes (compartilhados) e pares não-ligantes de uma molécula ou íon."
    ),
    (
        "O que é uma 'liga metálica' e por que ela é amplamente produzida na indústria em substituição aos metais puros?",
        [
            "Uma mistura homogênea sólida contendo dois ou mais elementos (sendo pelo menos um metal), desenvolvida para aprimorar propriedades como dureza, resistência à corrosão e durabilidade mecânica.",
            "Uma substância pura formada exclusivamente por átomos de ouro e platina sem outros componentes.",
            "Um composto orgânico volátil utilizado para limpar equipamentos odontológicos.",
            "Um plástico sintético transparente obtido pela queima de combustíveis fósseis refinados.",
            "Um mineral radioativo que atrai oxigênio atmosférico para resfriar os motores de veículos."
        ],
        "A",
        "Conceito de liga metálica: Materiais como o bronze (cobre + estanho), o latão (cobre + zinco) e o aço (ferro + carbono) combinam diferentes diâmetros atômicos para dificultar o escorregamento de planos cristalinos, conferindo propriedades mecânicas superiores às dos metais isolados."
    ),
    (
        "Qual é a fórmula do composto iônico estável formado pelo metal magnésio (Mg^2+) e pelo ametal oxigênio (O^2-)?",
        [
            "MgO.",
            "Mg2O2.",
            "MgO2.",
            "Mg2O.",
            "Mg2O3."
        ],
        "A",
        "Simplificação estequiométrica: Como as cargas são de igual magnitude (+2 e -2), a proporção de anulação de cargas é de 1 para 1 (Mg^2+ + O^2- -> MgO, óxido de magnésio)."
    ),
    (
        "Qual das seguintes substâncias do nosso cotidiano é um clássico exemplo de composto formado por LIGAÇÕES COVALENTES?",
        [
            "Gás carbônico (CO2) expelido na nossa respiração.",
            "Cloreto de potássio (KCl) utilizado como fertilizante de solo.",
            "Barra de ferro puro utilizada em grades de proteção.",
            "Óxido de cálcio (CaO) utilizado na caiação de paredes.",
            "Fio de cobre metálico utilizado em instalações residenciais."
        ],
        "A",
        "Substância covalente: O dióxido de carbono (CO2) é formado por ametais (carbono e oxigênio) que compartilham elétrons por meio de ligações duplas covalentes (O=C=O), formando moléculas discretas gasosas a 25 °C."
    )
]

# 20 Questões Intermediárias (q21 a q40)
intermediarias = [
    (
        "Considere os seguintes compostos: I. Cloreto de potássio (KCl); II. Gás metano (CH4); III. Latão (liga de Cobre e Zinco); IV. Sacarose (C12H22O11). Quais tipos de ligações químicas predominam, respectivamente, em cada uma dessas substâncias?",
        [
            "I. Iônica; II. Covalente; III. Metálica; IV. Covalente.",
            "I. Covalente; II. Iônica; III. Metálica; IV. Iônica.",
            "I. Metálica; II. Covalente; III. Iônica; IV. Covalente.",
            "I. Iônica; II. Metálica; III. Covalente; IV. Iônica.",
            "I. Covalente; II. Covalente; III. Iônica; IV. Metálica."
        ],
        "A",
        "Classificação dos tipos de ligação: KCl une metal (K) e ametal (Cl) -> ligação iônica. CH4 une ametal (C) e hidrogênio -> ligação covalente molecular. Latão une metais (Cu e Zn) -> ligação metálica. Sacarose é formada por C, H e O (ametais) -> ligação covalente molecular."
    ),
    (
        "Analise a estrutura eletrônica do átomo de alumínio (Al, Z = 13) e do enxofre (S, Z = 16). Ao reagirem para formar o sulfeto de alumínio, qual será a fórmula estequiométrica mínima desse composto iônico?",
        [
            "Al2S3.",
            "AlS.",
            "Al3S2.",
            "AlS2.",
            "Al2S."
        ],
        "A",
        "Dedução da fórmula do sulfeto de alumínio: O Alumínio (2, 8, 3) doa 3 elétrons formando o cátion Al^3+. O Enxofre (2, 8, 6) recebe 2 elétrons formando o ânion sulfeto S^2-. Cruzando as cargas para eletroneutralidade: 2 * (+3) + 3 * (-2) = +6 - 6 = 0, gerando a fórmula Al2S3."
    ),
    (
        "Ao aquecer um frasco contendo água líquida a 100 °C sob pressão de 1 atm, observa-se a ebulição vigorosa com desprendimento de vapor. Durante essa mudança de estado físico, o que acontece microscopicamente com as ligações químicas?",
        [
            "Rompe-se apenas as interações intermoleculares (ligações de hidrogênio) entre as moléculas de água vizinhas; as ligações covalentes intramoleculares H-O permanecem perfeitamente intactas.",
            "Todas as ligações covalentes H-O são rompidas separando a água em gás hidrogênio e oxigênio livres.",
            "Ocorre a destruição dos núcleos atômicos do oxigênio gerando radiação térmica de alta energia.",
            "Os átomos de hidrogênio se fundem em partículas de hélio por reação termonuclear no fundo do frasco.",
            "As moléculas de água perdem seus elétrons transformando-se em um metal alcalino sólido."
        ],
        "A",
        "Vaporização vs dissociação química: A ebulição é um fenômeno físico; a energia térmica fornecida supera apenas a atração intermolecular (pontes de hidrogênio) que unia as moléculas no estado líquido, liberando moléculas de H2O inteiras para a fase de vapor sem quebra de ligações covalentes."
    ),
    (
        "Um composto hipotético formado por dois elementos químicos A e B funde a 1.200 °C, dissolve-se facilmente em água gerando uma solução que acende intensamente uma lâmpada em um circuito de teste, e no estado sólido quebra-se ao ser percutido. O que se pode inferir sobre as características dos elementos A e B?",
        [
            "Um dos elementos é um metal e o outro é um ametal, e a substância formada é um sólido iônico com forte retículo cristalino.",
            "Ambos os elementos são gases nobres que se fundiram sob alta gravidade no vácuo.",
            "Ambos os elementos são metais que formaram uma liga de baixíssimo ponto de fusão.",
            "Ambos são ametais voláteis que se uniram por ligações covalentes simples apolares.",
            "Trata-se de um composto molecular orgânico constituído unicamente por carbono e hidrogênio."
        ],
        "A",
        "Diagnóstico de composto iônico: Alto ponto de fusão (>1.000 °C), solubilidade com condução eletrolítica em água e fragilidade mecânica por repulsão eletrostática são evidências diagnósticas inequívocas de compostos formados por ligações iônicas entre metais e ametais."
    ),
    (
        "Analise a molécula de dióxido de carbono (CO2). Sabendo que o carbono (Z = 6) possui 4 elétrons de valência e o oxigênio (Z = 8) possui 6 elétrons de valência, como se organizam as ligações covalentes nessa molécula linear?",
        [
            "O carbono estabelece duas ligações duplas com os dois átomos de oxigênio (O = C = O), permitindo que todos os três átomos completem o octeto.",
            "O carbono estabelece uma ligação simples com um oxigênio e uma ligação tripla com o outro oxigênio.",
            "O carbono doa definitivamente seus 4 elétrons transformando a molécula em um retículo cristalino iônico.",
            "Os dois átomos de oxigênio se ligam entre si por ligação dupla, deixando o carbono isolado sem ligar.",
            "Ocorre transferência de elétrons do oxigênio para o carbono formando cátions C^4-."
        ],
        "A",
        "Estrutura do CO2: O carbono precisa de 4 elétrons e cada oxigênio precisa de 2. O átomo central de carbono compartilha 2 pares de elétrons com o primeiro oxigênio e 2 pares com o segundo oxigênio: O=C=O (duas ligações duplas covalentes com geometria linear estável)."
    ),
    (
        "A molécula de gás metano (CH4) é o principal componente do gás natural veicular e de aterros sanitários. Sabendo que o carbono possui 4 elétrons de valência e o hidrogênio possui 1 elétron, qual é a fórmula eletrônica de Lewis e a geometria espacial dessa molécula?",
        [
            "O carbono situa-se no centro compartilhando 4 pares de elétrons simples com 4 átomos de hidrogênio (H - C - H), adotando geometria tetraédrica regular.",
            "O carbono doa 4 elétrons para os hidrogênios formando o sal iônico metaneto de hidrogênio.",
            "Os 4 hidrogênios ligam-se em anel circular fechado sem encostar no átomo de carbono central.",
            "A molécula é perfeitamente plana em forma de quadrado com ligações metálicas fluídas.",
            "O carbono estabelece duas ligações duplas com dois hidrogênios e nenhuma com os outros dois."
        ],
        "A",
        "Geometria do metano: O carbono compartilha seus 4 elétrons de valência com quatro átomos de hidrogênio (cada H estabiliza-se com 2 e o C com 8); os 4 pares ligantes repelem-se mutuamente no espaço tridimensional adotando arranjo tetraédrico simétrico com ângulos de 109,5°."
    ),
    (
        "O gás cloro (Cl2) é um agente bactericida utilizado no tratamento de água de piscinas e saneamento. Como os dois átomos de cloro atingem a estabilidade eletrônica ao formarem essa molécula diatômica?",
        [
            "Compartilham mutuamente 1 par de elétrons (ligação covalente simples Cl - Cl), ficando ambos com 8 elétrons na camada de valência.",
            "Um átomo de cloro arranca o elétron do outro átomo de cloro formando íons Cl+ e Cl- em retículo.",
            "Ambos os átomos perdem seus elétrons de valência gerando um mar de elétrons metálicos gasoso.",
            "Os núcleos dos átomos se fundem criando um átomo de argônio de alta densidade.",
            "A molécula atinge estabilidade sem compartilhar elétrons devido à gravidade do meio aquoso."
        ],
        "A",
        "Ligação na molécula Cl2: Cada átomo de cloro (Grupo 17) possui 7 elétrons de valência e precisa de apenas 1 elétron para completar o octeto; o compartilhamento de um único par eletrônico (ligação covalente simples) satura a eletrosfera de ambos os átomos."
    ),
    (
        "Em relação à eletronegatividade, o que diferencia fundamentalmente uma ligação covalente 'apolar' de uma ligação covalente 'polar'?",
        [
            "Na ligação covalente apolar a diferença de eletronegatividade entre os átomos é nula ou insignificante (densidade eletrônica simétrica); na polar existe diferença de eletronegatividade, acumulando carga parcial negativa sobre o átomo mais ávido.",
            "A ligação apolar ocorre exclusivamente dentro da água e a polar ocorre apenas no vácuo do espaço.",
            "A ligação polar conduz eletricidade com alta potência no estado gasoso e a apolar é radioativa.",
            "Na ligação apolar ocorre transferência de nêutrons e na polar ocorre destruição de prótons.",
            "Não existe nenhuma distinção física entre os dois termos sendo rigorosamente idênticos."
        ],
        "A",
        "Polaridade da ligação: Quando os átomos têm a mesma eletronegatividade (ex: Cl-Cl, O=O, H-H), o par de elétrons é igualmente compartilhado (apolar); quando há diferença de eletronegatividade (ex: H-Cl, H-O), o elétron é mais atraído pelo átomo mais eletronegativo, criando polos parciais delta+ e delta- (polar)."
    ),
    (
        "Por que a substância diamante (carbono puro) é o material natural mais duro conhecido na Terra, enquanto o grafite (também carbono puro) é macio, quebradiço e utilizado em minas de lápis?",
        [
            "No diamante, cada átomo de carbono forma 4 ligações covalentes tetraédricas tridimensionais rígidas compactas; no grafite, o carbono forma camadas hexagonais planas que deslizam facilmente umas sobre as outras.",
            "O diamante possui átomos com núcleos de ferro e o grafite é constituído apenas por nêutrons soltos.",
            "O grafite é uma substância iônica solúvel em água e o diamante é uma liga metálica forjada no frio.",
            "No diamante não existem elétrons de valência e no grafite os elétrons evaporam na escrita.",
            "O diamante foi criado artificialmente por meteoritos e o grafite é um tecido orgânico animal."
        ],
        "A",
        "Alotropia do carbono: No diamante, a hibridização sp³ gera uma rede tridimensional contínua e indeformável de altíssima dureza; no grafite, os carbonos sp² ligam-se em lâminas hexagonais com elétrons pi deslocalizados (o que permite conduzir eletricidade), unidas entre si por fracas forças de van der Waals que se rompem com facilidade ao escrever no papel."
    ),
    (
        "O elemento químico Bário (Ba, Z = 56, Grupo 2) e o elemento Iodo (I, Z = 53, Grupo 17) combinam-se para formar um sal. Qual será a fórmula estequiométrica mínima desse composto e qual é o nome oficial do produto formado?",
        [
            "BaI2, iodeto de bário.",
            "BaI, iodeto de bário.",
            "Ba2I, iodeto dibárico.",
            "BaI3, tri-iodeto de bário.",
            "Ba2I3, sesqui-iodeto de bário."
        ],
        "A",
        "Dedução da fórmula do iodeto de bário: O Bário é um metal alcalinoterroso do Grupo 2 e forma o cátion divalente Ba^2+. O Iodo é um halogênio do Grupo 17 e forma o ânion monovalente I^-. Para neutralizar as cargas: Ba^2+ + 2 I^- -> BaI2 (Iodeto de bário)."
    ),
    (
        "A água pura destilada (H2O isenta de íons minerais) é um péssimo condutor de corrente elétrica. Qual é a explicação atômica e molecular para esse comportamento isolante?",
        [
            "As moléculas de água pura são unidas por ligações covalentes e não possuem íons livres nem elétrons deslocalizados em trânsito capazes de transportar corrente.",
            "A água pura congela instantaneamente assim que os fios elétricos são mergulhados no recipiente.",
            "O oxigênio da molécula de água destrói a voltagem das tomadas por absorção de energia atômica.",
            "O hidrogênio presente na água pura atua como um metal supercondutor que anula o circuito elétrico.",
            "A gravidade da água desmineralizada empurra os elétrons para o fundo do frasco de vidro."
        ],
        "A",
        "Isolamento da água pura: A condução elétrica requer portadores de carga móveis; como a autoionização da água pura é minúscula (K_w = 10^-14, gerando apenas 10^-7 mol/L de H+ e OH- a 25 °C), a densidade de portadores de carga é desprezível, tornando a água pura um isolante elétrico eficaz."
    ),
    (
        "Na análise de adubos especiais para o solo, avalia-se um composto binário inorgânico cristalino constituído por íons potássio (K+) e íons nitreto (N^3-). Para que a rede cristalina atinja a neutralidade elétrica estrita, qual razão entre cátions e ânions deve ser estabelecida e qual a fórmula correspondente?",
        [
            "Três cátions K+ para cada ânion N^3-, originando a fórmula estequiométrica K3N.",
            "Um cátion K+ para cada ânion N^3-, originando a fórmula KN.",
            "Dois cátions K+ para cada ânion N^3-, originando a fórmula K2N.",
            "Quatro cátions K+ para três ânions N^3-, originando a fórmula K4N3.",
            "Um cátion K+ para três ânions N^3-, originando a fórmula KN3."
        ],
        "A",
        "Neutralidade eletrostática no nitreto de potássio: O ânion nitreto possui carga -3 (N^3-); a anulação eletrostática requer exatamente três cátions monovalentes K+ (3 * +1 = +3), resultando na proporção 3:1 expressa pela fórmula empírica K3N."
    ),
    (
        "Por que as ligas metálicas (como o bronze ou o aço) são frequentemente mais duras e resistentes à deformação mecânica do que os metais puros que as compõem?",
        [
            "A introdução de átomos de diferentes tamanhos na rede cristalina distorce a regularidade dos planos atômicos, dificultando o deslizamento das camadas quando submetidas a tensões mecânicas.",
            "A mistura de metais elimina completamente o mar de elétrons transformando a liga em um gás sólido.",
            "Os átomos da liga passam a realizar ligações de hidrogênio que colam as peças metálicas com resina.",
            "A liga metálica é mais leve que o ar permitindo flutuar sobre ferramentas pesadas.",
            "A presença de carbono destrói os elétrons de valência do ferro aumentando sua gravidade molecular."
        ],
        "A",
        "Mecanismo de endurecimento em ligas (endurecimento por solução sólida): Em um metal puro, os planos de cátions idênticos deslizam suavemente uns sobre os outros; ao intercalar átomos com raios atômicos distintos (como o carbono intersticial no ferro do aço), a rede cristalina sofre distorção elástica, bloqueando a propagação de discordâncias e elevando a resistência mecânica."
    ),
    (
        "A queima do gás hidrogênio em presença de oxigênio é uma reação vigorosa e exotérmica: 2 H2(g) + O2(g) -> 2 H2O(l). Analisando as ligações das espécies reagentes e produtos, como se explica a liberação de tanta energia na forma de calor e explosão?",
        [
            "A energia liberada na formação das novas ligações covalentes H-O na molécula de água é substancialmente maior do que a energia absorvida para romper as ligações H-H e O=O dos reagentes.",
            "O calor provém da destruição irreversível dos prótons de hidrogênio que evaporam como radiação.",
            "A água formada é um composto metálico que emite calor contínuo por condução estática.",
            "A reação consome a gravidade do ar liberando energia mecânica armazenada na atmosfera.",
            "A energia é gerada pela fricção das moléculas que entram em congelamento instantâneo."
        ],
        "A",
        "Termoquímica das energias de ligação: O rompimento de ligações químicas é sempre um processo endotérmico (absorve energia); a formação de novas ligações é sempre exotérmica (libera energia). Como a energia liberada na formação de 4 ligações H-O (cerca de 4 * 463 = 1852 kJ) supera a consumida na quebra de 2 H-H e 1 O=O (2 * 436 + 498 = 1370 kJ), o balanço líquido é fortemente exotérmico (Delta H < 0)."
    ),
    (
        "Ao analisar a condutibilidade elétrica de quatro materiais sob diferentes condições físicas, obtiveram-se os seguintes resultados: Material W conduz apenas dissolvido em água ou fundido; Material X conduz tanto no estado sólido quanto no líquido; Material Y não conduz em nenhuma fase física; Material Z conduz apenas no estado gasoso ionizado por plasma. Como se classificam os materiais W, X e Y quanto ao tipo de ligação química?",
        [
            "W é iônico, X é metálico e Y é covalente molecular.",
            "W é covalente, X é iônico e Y é metálico.",
            "W é metálico, X é iônico e Y é covalente molecular.",
            "W é iônico, X é covalente e Y é metálico.",
            "Todos os três materiais possuem o mesmo tipo de ligação metálica."
        ],
        "A",
        "Associação de condutibilidade e ligação: Conduzir apenas fundido ou em solução (íons livres pós-dissociação) é a assinatura do composto iônico (W). Conduzir no estado sólido e líquido (mar de elétrons deslocalizados) define o metal (X). Não conduzir em nenhuma fase (sem íons nem elétrons livres) caracteriza o composto covalente molecular típico (Y)."
    ),
    (
        "O elemento químico Boro (B, Z = 5) reage com o flúor formando o trifluoreto de boro (BF3). Sabendo que o boro possui 3 elétrons de valência e compartilha cada um deles com 3 átomos de flúor, quantos elétrons o boro possui ao final da ligação e qual exceção teórica ele representa?",
        [
            "Possui 6 elétrons na camada de valência, constituindo um clássico caso de contração do octeto (octeto incompleto estável).",
            "Possui 8 elétrons na camada de valência, cumprindo perfeitamente a regra do octeto tradicional.",
            "Possui 10 elétrons na camada de valência, representando uma expansão extrema do octeto.",
            "Possui apenas 2 elétrons na camada de valência, estabilizando-se como o átomo de hélio.",
            "O boro perde todos os elétrons transformando-se em um metal de transição pesado."
        ],
        "A",
        "Contração do octeto no boro: O boro (1s² 2s² 2p¹) possui 3 elétrons de valência; ao formar 3 ligações covalentes simples com átomos de flúor no BF3, ele atinge 6 elétrons de valência em uma geometria trigonal plana estável, demonstrando que a regra do octeto é um modelo com exceções conhecidas."
    ),
    (
        "No composto iônico fluoreto de magnésio (MgF2), como se organizam as transferências de elétrons entre os átomos participantes?",
        [
            "Um átomo de magnésio cede 2 elétrons de sua camada de valência, transferindo 1 elétron para cada um dos dois átomos de flúor presentes.",
            "Dois átomos de magnésio doam 1 elétron cada para um único átomo de flúor que acumula carga 2-.",
            "O magnésio compartilha mutuamente 4 pares de elétrons com os dois átomos de flúor por orbitais moleculares.",
            "O flúor doa seus 7 elétrons para o magnésio transformando o sal em um metal alcalino.",
            "Os elétrons permanecem livres no ar sem encostar em nenhum dos núcleos dos átomos."
        ],
        "A",
        "Mecanismo de transferência no MgF2: O magnésio (2, 8, 2) doa seus 2 elétrons periféricos formando Mg^2+; cada átomo de flúor (2, 7) recebe 1 elétron completando seu octeto e formando dois ânions fluoreto (2 F^-), atingindo neutralidade eletrostática rigorosa."
    ),
    (
        "A molécula de gás oxigênio (O2) que respiramos é apolar, enquanto a molécula de monóxido de carbono (CO) — gás altamente tóxico emitido por queima incompleta de combustíveis — é polar. Qual é a causa físico-química dessa diferença de polaridade?",
        [
            "No O2 a ligação une dois átomos com idêntica eletronegatividade (diferença nula); no CO o oxigênio é consideravelmente mais eletronegativo que o carbono, atraindo a densidade eletrônica e criando um dipolo elétrico permanente.",
            "O oxigênio molecular é formado por três ligações iônicas e o monóxido de carbono por ligações metálicas.",
            "O monóxido de carbono é um composto sólido enquanto o gás oxigênio é líquido a 25 °C.",
            "O carbono do CO perde seus elétrons de valência desintegrando a nuvem eletrônica da molécula.",
            "Não existe diferença de polaridade entre os dois gases sendo ambos perfeitamente apolares."
        ],
        "A",
        "Polaridade molecular: Na molécula diatômica homonuclear O2, o vetor momento dipolar é nulo (mu = 0, apolar); no CO, o oxigênio (eletronegatividade 3,5) atrai os elétrons mais fortemente que o carbono (eletronegatividade 2,5), gerando um momento dipolar resultante não nulo (mu > 0, molécula polar)."
    ),
    (
        "Qual é a fórmula química do composto formado pela união de íons amônio (NH4+) com íons sulfato (SO4^2-), amplamente utilizado como fertilizante nitrogenado na agricultura?",
        [
            "(NH4)2SO4 (sulfato de amônio).",
            "NH4SO4 (sulfato de amônio).",
            "(NH4)3SO4 (sulfato triamônico).",
            "NH4(SO4)2 (dissulfato de amônio).",
            "(NH4)2(SO4)3 (polissulfato de amônio)."
        ],
        "A",
        "Compostos com íons poliatômicos: O cátion amônio possui carga +1 (NH4+) e o ânion sulfato possui carga -2 (SO4^2-); para anular as cargas eletrostáticas, necessita-se de dois cátions amônio para cada ânion sulfato: 2 * (+1) + 1 * (-2) = 0, gerando a fórmula correta (NH4)2SO4."
    ),
    (
        "O gás nobre neônio (Ne) possui ponto de ebulição extremamente baixo (-246 °C). Qual força física mantém os átomos de neônio unidos quando condensados na fase líquida a temperaturas criogênicas?",
        [
            "Forças interatômicas de dispersão de London (dipolo induzido - dipolo induzido transitório), extremamente fracas decorrentes de flutuações quânticas momentâneas na nuvem eletrônica.",
            "Ligações covalentes triplas rígidas que se formam espontaneamente no frio extremo.",
            "Ligações iônicas geradas pela perda de prótons do núcleo em baixas temperaturas.",
            "Ligações metálicas fluidas que transformam o gás nobre em ouro líquido criogênico.",
            "Atração gravitacional entre as massas dos átomos que supera a repulsão dos elétrons."
        ],
        "A",
        "Dispersão de London em gases nobres: Em átomos isolados apolares, o movimento contínuo dos elétrons gera assimetrias instantâneas de carga (dipolos instantâneos); esses dipolos induzem polarizações opostas em átomos vizinhos (dipolos induzidos), gerando forças atrativas débeis de dispersão de London que mantêm o líquido coeso a temperaturas ultrabaixas."
    )
]

# 20 Questões Difíceis (q41 a q60) com Etapa 1 e Etapa 2
dificeis = [
    (
        "A energia reticular (U) de um cristal iônico representa a quantidade de energia liberada na formação de um mol do retículo sólido a partir de seus íons gasosos isolados: M+(g) + X-(g) -> MX(s). Analise comparativamente os valores teóricos de energia de rede para os seguintes compostos: Fluoreto de Sódio (NaF, dist = 2,31 A), Cloreto de Sódio (NaCl, dist = 2,82 A) e Óxido de Magnésio (MgO, dist = 2,12 A). Estabeleça a ordem CRESCENTE de energia reticular e explique a correlação com os pontos de fusão desses sólidos.",
        [
            "NaCl < NaF < MgO; a energia de rede é proporcional ao produto das cargas dos íons (|q1 * q2|) e inversamente proporcional à distância internuclear (r); como o MgO possui íons bivalentes (+2 e -2), sua energia reticular é cerca de quatro vezes superior à dos haletos alcalinos, justificando seu ponto de fusão altíssimo de 2.852 °C.",
            "MgO < NaF < NaCl; o cloreto de sódio possui a maior energia por apresentar maior massa molar que os óxidos.",
            "NaF < MgO < NaCl; a energia de rede depende unicamente da temperatura ambiente do laboratório de pesagem.",
            "MgO < NaCl < NaF; os compostos de magnésio fundem em temperaturas mais baixas devido à fragilidade do cátion Mg^2+.",
            "Todos os três compostos possuem rigorosamente a mesma energia reticular por serem sólidos cúbicos iônicos."
        ],
        "A",
        "Aplicação da equação de Born-Landé e Lei de Coulomb para retículos cristalinos: U é diretamente proporcional ao módulo do produto das cargas elétricas (|z_+ * z_-|) e inversamente proporcional à distância interiônica (r_0 = r_+ + r_-). Comparando NaF e NaCl, ambos possuem íons monovalentes (+1 e -1), mas o ânion F- é muito menor que o Cl- (r_0 de NaF = 2,31 angstroms vs 2,82 angstroms em NaCl), conferindo maior atração e maior energia reticular ao NaF (910 kJ/mol vs 788 kJ/mol no NaCl).",
        "Impacto das cargas múltiplas no MgO e propriedades térmicas: No MgO, a atração envolve cátion bivalente Mg^2+ e ânion bivalente O^2-; o produto de cargas é |(+2) * (-2)| = 4 (quatro vezes superior a |(+1) * (-1)| = 1), e como os raios são pequenos (r_0 = 2,12 angstroms), a energia reticular atinge formidáveis 3.795 kJ/mol; esse valor colossal exige temperaturas extremas para desestabilizar o cristal, conferindo ao MgO ponto de fusão refratário de 2.852 °C (contra 993 °C do NaF e 801 °C do NaCl)."
    ),
    (
        "O gás fosgênio (COCl2), agente de guerra química letal e intermediário na indústria de polímeros de policarbonato, é formado por 1 átomo de carbono, 1 de oxigênio e 2 de cloro unidos por ligações covalentes. Sabendo que o carbono é o átomo central, monte a estrutura de Lewis da molécula, determine as cargas formais de todos os átomos e indique a geometria molecular predita pela teoria de repulsão dos pares eletrônicos da camada de valência (VSEPR).",
        [
            "O carbono forma uma ligação dupla com o oxigênio e duas ligações simples com os cloros (O = C(Cl)2); todas as cargas formais dos átomos são iguais a zero e a geometria molecular é trigonal plana com ângulos próximos a 120°.",
            "O carbono forma três ligações simples com os cloros e o oxigênio, adotando geometria piramidal trigonal com carga formal +2 no carbono.",
            "O oxigênio é o átomo central formando ligações simples com o carbono e com os dois cloros em geometria linear perfeita.",
            "A molécula é puramente iônica com transferência de elétrons do carbono para o oxigênio e para os cloros.",
            "A estrutura apresenta geometria tetraédrica regular com ângulos de 109,5° e cargas formais fracionárias em todos os átomos."
        ],
        "A",
        "Determinação dos elétrons de valência e estrutura de Lewis: Contagem total de elétrons de valência = 4 (do C) + 6 (do O) + 2 * 7 (dos Cl) = 24 elétrons (12 pares). Com o carbono central: 1 ligação dupla C=O (4 elétrons) e 2 ligações simples C-Cl (2 * 2 = 4 elétrons), restando 2 pares isolados no O (4 elétrons) e 3 pares isolados em cada Cl (2 * 6 = 12 elétrons), totalizando 24 elétrons com todos os átomos satisfazendo o octeto.",
        "Cálculo das cargas formais e geometria VSEPR: Carga formal (CF = V - L - B/2): CF(C) = 4 - 0 - 8/2 = 0; CF(O) = 6 - 4 - 4/2 = 0; CF(Cl) = 7 - 6 - 2/2 = 0. A estrutura mais estável possui todas as cargas formais nulas. Como o carbono central possui 3 nuvens eletrônicas (1 dupla e 2 simples) e nenhum par isolado, a geometria molecular é trigonal plana com ângulos de ligação de aproximadamente 120°."
    ),
    (
        "A teoria dos orbitais moleculares (TOM) descreve a ligação química em termos de sobreposição de funções de onda atômicas gerando orbitais moleculares ligantes (sigma e pi) e antiligantes (sigma* e pi*). Considere a molécula diatômica paramagnética de gás oxigênio (O2) que possui 12 elétrons de valência distribuídos nos orbitais moleculares: sigma_2s² sigma*_2s² sigma_2pz² pi_2px² pi_2py² pi*_2px¹ pi*_2py¹. Calcule a ordem de ligação da molécula e explique com base na regra de Hund por que o oxigênio líquido é atraído pelos polos de um ímã forte (paramagnetismo).",
        [
            "A ordem de ligação é 2 (ligação dupla) e o paramagnetismo decorre da presença de 2 elétrons desemparelhados com spins paralelos nos orbitais antiligantes pi* degenerados, fato que a teoria clássica de Lewis não conseguia prever.",
            "A ordem de ligação é 3 (ligação tripla) e a atração magnética provém da presença de prótons desemparelhados no núcleo do átomo.",
            "A ordem de ligação é 1 (ligação simples) e o oxigênio é repelido por campos magnéticos por ser diamagnético.",
            "A ordem de ligação é nula indicando que o oxigênio molecular se desfaz espontaneamente na presença de ímãs.",
            "A ordem de ligação é 4 e o magnetismo é causado exclusivamente pelo atrito das moléculas com o vácuo."
        ],
        "A",
        "Cálculo da ordem de ligação molecular: A ordem de ligação é dada por OL = (Nº de elétrons nos orbitais ligantes - Nº de elétrons nos orbitais antiligantes) / 2. Na molécula de O2: Elétrons ligantes = 2 (sigma_2s) + 2 (sigma_2pz) + 4 (pi_2px, pi_2py) = 8 elétrons. Elétrons antiligantes = 2 (sigma*_2s) + 2 (pi*_2px, pi*_2py) = 4 elétrons. OL = (8 - 4) / 2 = 4 / 2 = 2 (comprovando a formação de uma ligação dupla estável).",
        "Fundamento físico do paramagnetismo do O2: Pela Regra de Hund, os dois últimos elétrons de valência ocupam orbitais degenerados pi*_2px e pi*_2py com spins paralelos desemparelhados (um elétron em cada orbital); elétrons desemparelhados geram um momento magnético de spin líquido permanente, fazendo com que o oxigênio líquido seja visivelmente capturado e sustentado entre os polos de um ímã de neodímio, falha que a teoria de Lewis (que previa todos os elétrons emparelhados) não explicava."
    ),
    (
        "O hexafluoreto de enxofre (SF6) é um gás inerte de alta densidade utilizado como isolante elétrico em subestações de alta tensão e disjuntores industriais. Com base na teoria de ligação de valência e na expansão do octeto (hipervalência), determine a hibridização do átomo central de enxofre (Z = 16), a geometria molecular do SF6 e explique por que esse gás é atóxico e extraordinariamente resistente à hidrólise e ataques químicos.",
        [
            "O enxofre possui hibridização sp³d² com geometria octaédrica regular perfeita; a altíssima estabilidade e inércia química decorrem do impedimento estérico imposto por seis átomos de flúor hiper-eletronegativos que blindam completamente o átomo de enxofre central.",
            "O enxofre possui hibridização sp³ com geometria tetraédrica regular, reagindo violentamente com a água em temperatura ambiente.",
            "O enxofre possui hibridização sp com geometria linear, sendo uma molécula instável que explode em contato com o ar.",
            "O SF6 é um composto iônico formado por cátions S^6+ e ânions fluoreto livres em fase gasosa contínua.",
            "A molécula é formada exclusivamente por forças de dispersão de London sem nenhuma ligação covalente real."
        ],
        "A",
        "Configuração e hibridização hipervalente sp³d²: O enxofre no 3º período possui orbitais 3d vazios de energia acessível; a excitação de um elétron do subnível 3s e de um elétron do subnível 3p para dois orbitais 3d gera seis elétrons desemparelhados, que se hibridizam na combinação sp³d²; esses seis orbitais híbridos formam 6 ligações covalentes simples idênticas com 6 átomos de flúor em arranjo octaédrico com ângulos de 90°.",
        "Fundamento cinético e termodinâmico da inércia do SF6: Embora a hidrólise do SF6 para formar ácido sulfúrico e ácido fluorídrico seja termodinamicamente favorável (Delta G negativo), ela é cineticamente bloqueada; os seis átomos de flúor compactos formam uma barreira estérica impenetrável que cerca o átomo central de enxofre, impedindo que moléculas de água ou nucleófilos se aproximem para atacar o centro reativo, conferindo ao gás atoxidade biológica e excepcional estabilidade dielétrica."
    ),
    (
        "A síntese do nitreto de gálio (GaN) viabilizou o desenvolvimento dos LEDs azuis de alta eficiência energética (Prêmio Nobel de Física de 2014) e chips de potência para carregadores ultrarrápidos. Sabendo que o Gálio situa-se no Grupo 13 (Z = 31) e o Nitrogênio no Grupo 15 (Z = 7), analise a natureza mista iônico-covalente da ligação química no GaN utilizando a escala de eletronegatividade de Pauling (chi_Ga = 1,81 e chi_N = 3,04) e a equação de Hannay-Smyth para o percentual de caráter iônico: % Caráter Iônico = [16 * |chi_A - chi_B| + 3,5 * |chi_A - chi_B|²].",
        [
            "O percentual de caráter iônico é de aproximadamente 24,98%, confirmando que o GaN é um semicondutor predominantemente covalente polar (cerca de 75% covalente) de rede cristalina tridimensional de wurtzita com banda de energia proibida direta (bandgap de 3,4 eV).",
            "O composto é 100% iônico desprovido de qualquer compartilhamento de orbitais eletrônicos.",
            "O composto é uma liga puramente metálica que conduz eletricidade livre como o cobre metálico.",
            "O caráter iônico calculado é de 90%, caracterizando um sal altamente solúvel em água mineral gelada.",
            "A diferença de eletronegatividade é nula, gerando uma substância molecular volátil que ferve a -50 °C."
        ],
        "A",
        "Cálculo quantitativo do caráter iônico pela fórmula de Hannay-Smyth: Diferença de eletronegatividade Delta chi = |3,04 - 1,81| = 1,23. Substituindo: % Iônico = 16 * (1,23) + 3,5 * (1,23)² = 19,68 + 3,5 * (1,5129) = 19,68 + 5,295 = 24,975% ≈ 24,98% de caráter iônico.",
        "Interpretação da física do estado sólido do GaN: Como o caráter iônico é de cerca de 25% e o caráter covalente é dominante (~75%), o nitreto de gálio organiza-se em rede tetraédrica covalente com polarização mista; essa estrutura quântica confere ao cristal uma largura de faixa proibida direta (direct bandgap) de 3,4 eV na região do ultravioleta/azul, permitindo a recombinação radiativa elétron-buraco ultraeficiente que gerou a revolução da iluminação por estado sólido."
    ),
    (
        "Em um processo de controle de qualidade mineralógico, uma amostra de gesso (CaSO4·2H2O) é aquecida a 150 °C para a produção de gesso de estuque (plaster of Paris, CaSO4·0,5H2O) pela desidratação parcial: CaSO4·2H2O(s) -> CaSO4·0,5H2O(s) + 1,5 H2O(g). Se forem aquecidos 344 kg de gesso bi-hidratado puro, qual a massa teórica de gesso de estuque hemi-hidratado obtida e qual a massa de vapor d'água perdida? (Massas molares: CaSO4·2H2O = 172 g/mol; CaSO4·0,5H2O = 145 g/mol; H2O = 18 g/mol).",
        [
            "290 kg de gesso de estuque hemi-hidratado e 54 kg de vapor de água liberados.",
            "300 kg de gesso de estuque hemi-hidratado e 44 kg de vapor de água liberados.",
            "250 kg de gesso de estuque hemi-hidratado e 94 kg de vapor de água liberados.",
            "320 kg de gesso de estuque hemi-hidratado e 24 kg de vapor de água liberados.",
            "200 kg de gesso de estuque hemi-hidratado e 144 kg de vapor de água liberados."
        ],
        "A",
        "Cálculo da quantidade de matéria inicial: Massa de CaSO4·2H2O = 344 kg. Com massa molar de 172 g/mol (172 kg/kmol), temos: n = 344 / 172 = 2 kmols de gesso bi-hidratado processados.",
        "Estequiometria mássica e balanço de Lavoisier: Pela equação estequiométrica de proporção 1:1, a desidratação de 2 kmols de reagente produz 2 kmols de CaSO4·0,5H2O e 2 * 1,5 = 3 kmols de H2O gasoso. Massa de estuque = 2 kmols * 145 kg/kmol = 290 kg. Massa de água liberada = 3 kmols * 18 kg/kmol = 54 kg de vapor. Verificação de Lavoisier: 290 kg + 54 kg = 344 kg de reagente original."
    ),
    (
        "A molécula de ozônio (O3), vital na estratosfera para a absorção da radiação ultravioleta prejudicial, apresenta geometria angular com ângulo de ligação de aproximadamente 117° e comprimentos de ligação O-O rigorosamente idênticos (1,28 angstroms), intermediários entre uma ligação simples (1,48 A) e uma ligação dupla (1,21 A). Como o conceito mecânico-quântico de 'Ressonância' explica essa simetria e estabilidade?",
        [
            "A molécula de ozônio é um híbrido de ressonância entre duas estruturas de Lewis equivalentes, onde o par de elétrons pi encontra-se deslocalizado uniformemente sobre os três átomos de oxigênio (ordem de ligação fracionária de 1,5 para ambas as ligações).",
            "A molécula de ozônio alterna fisicamente a ligação dupla de um lado para o outro a cada segundo em velocidade mecânica visível.",
            "O ozônio é um composto iônico onde dois oxigênios transferem seus prótons para o terceiro oxigênio central.",
            "A ligação entre os átomos de oxigênio é puramente metálica com mar de elétrons em fase gasosa.",
            "O ozônio possui ligações que se quebram e refazem aleatoriamente de acordo com a temperatura ambiente."
        ],
        "A",
        "Formulação das estruturas canônicas de Lewis: O ozônio possui 18 elétrons de valência (3 * 6); desenhando a molécula, temos duas estruturas limites: [O=O-O^- <-> ^-O-O=O]; em nenhuma dessas duas representações clássicas isoladas a molécula é perfeitamente descrita, pois uma sugeriria ligação dupla curta e a outra ligação simples longa.",
        "Conceito do híbrido de ressonância quântica: A verdadeira estrutura eletrônica do ozônio não é uma oscilação mecânica entre duas formas, mas uma superposição quântica estática permanente; a nuvem de elétrons pi está deslocalizada sobre os três núcleos (orbital molecular deslocalizado), conferindo ordem de ligação idêntica de 1,5 e comprimentos de ligação rigorosamente iguais de 1,28 angstroms para ambas as ligações O-O."
    ),
    (
        "Em materiais cerâmicos avançados como o carbeto de silício (SiC, carborundum), utilizado em coletes à prova de balas, freios de carros esportivos e blindagens de reatores, a dureza é comparável à do diamante (grau 9,5 na escala de Mohs). Com base nas teorias de ligação química, explique a origem dessa colossal resistência mecânica e térmica.",
        [
            "O SiC é uma macromolécula de rede tridimensional covalente contínua onde cada átomo de silício está ligado tetraedricamente a quatro átomos de carbono por fortes ligações covalentes sp³, com ausência de planos fáceis de clivagem.",
            "O SiC é formado por uma liga metálica onde elétrons livres absorvem a energia de projéteis balísticos.",
            "O carbeto de silício possui ligações iônicas puras que se dissolvem na água formando cristais flexíveis.",
            "A dureza decorre da presença de bolsas de ar microscópicas comprimidas que atuam como amortecedores quânticos.",
            "O material é constituído exclusivamente por nêutrons de alta densidade sem nenhum elétron."
        ],
        "A",
        "Rede covalente tridimensional e estequiometria do SiC: Tanto o silício quanto o carbono pertencem ao Grupo 14 (4 elétrons de valência); no SiC cristalino, a hibridização sp³ estabelece um retículo tetraédrico infinito análogo à estrutura cristalina do diamante, onde cada átomo de C é circundado por 4 átomos de Si e cada Si por 4 átomos de C.",
        "Energia de coesão e propriedades refratárias: As ligações covalentes curtas Si-C possuem alta energia de dissociação (~318 kJ/mol); a destruição mecânica da peça ou sua fusão (que ocorre apenas acima de 2.700 °C por sublimação/decomposição) exige romper simultaneamente um número astronômico de ligações covalentes fortes orientadas no espaço tridimensional, conferindo módulo de elasticidade extremo e resistência excepcional à abrasão."
    ),
    (
        "O elemento químico titânio (Ti, Z = 22) é largamente empregado em próteses ósseas e implantes odontológicos devido à sua extraordinária 'biocompatibilidade' e resistência à corrosão em fluidos biológicos. Sob o ponto de vista da química de materiais, qual processo espontâneo na superfície do titânio metálico é responsável por torná-lo quimicamente inerte no corpo humano?",
        [
            "A formação espontânea e instantânea de uma finíssima e aderente camada nanométrica passivadora de dióxido de titânio (TiO2) na superfície, que blinda o metal contra o ataque de cloretos e proteínas corporais.",
            "A dissolução do titânio no sangue humano que transforma os glóbulos vermelhos em células metálicas resistentes.",
            "A atração gravitacional do titânio que absorve todo o cálcio da saliva mineralizando o implante em osso puro.",
            "A ausência de elétrons livres na superfície do titânio tornando o metal um gás nobre no organismo.",
            "A liberação contínua de ácido clorídrico pelo titânio que extermina todas as bactérias da cavidade bucal."
        ],
        "A",
        "Termodinâmica da passivação do titânio: O titânio possui altíssima afinidade química pelo oxigênio; ao entrar em contato com o ar ambiente ou fluidos aquosos oxigenados, os átomos da superfície metálica oxidam-se em frações de segundo segundo a reação: Ti(s) + O2(g) -> TiO2(s).",
        "Estrutura protetora da camada de óxido: A camada de TiO2 formada possui espessura de apenas 2 a 10 nanômetros, mas é termodinamicamente ultraestável, amorfa ou nanocristalina, eletricamente isolante, insolúvel em pH biológico e fortemente aderida ao metal subjacente; essa barreira física e eletroquímica impede qualquer troca de elétrons ou liberação de íons metálicos tóxicos no tecido vivo, promovendo a osseointegração direta."
    ),
    (
        "Analise a molécula de pentafluoreto de fósforo (PF5). Sabendo que o fósforo (Grupo 15, Z = 15) possui 5 elétrons de valência e que o flúor possui 7 elétrons de valência, determine a geometria espacial da molécula predita pela teoria VSEPR, identifique os dois tipos de posições de ligação que os átomos de flúor ocupam e analise a polaridade resultante da molécula.",
        [
            "A geometria é bipirâmide trigonal (hibridização sp³d do fósforo); 3 átomos de flúor ocupam posições equatoriais (ângulos de 120°) e 2 ocupam posições axiais (ângulos de 180° entre si e 90° com os equatoriais); os momentos dipolares vetoriais se cancelam perfeitamente tornando a molécula apolar.",
            "A geometria é octaédrica perfeita e a molécula é altamente polar com dipolo elétrico resultante permanente.",
            "A geometria é piramidal quadrada e o fósforo forma ligações iônicas com todos os cinco átomos de flúor.",
            "A molécula é perfeitamente plana pentagonal com ângulos regulares de 72° entre todas as ligações P-F.",
            "A geometria é tetraédrica deformada com um elétron desemparelhado provocando rotação contínua."
        ],
        "A",
        "Hibridização e geometria bipirâmide trigonal: O fósforo expande sua camada de valência para acomodar 10 elétrons através da hibridização sp³d; os cinco pares ligantes organizam-se espacialmente para minimizar a repulsão eletrostática, adotando o arranjo de bipirâmide trigonal; as três ligações equatoriais situam-se em um plano coplanar com ângulos de 120°, enquanto as duas ligações axiais alinham-se perpendicularmente ao plano equatorial (ângulos ax-eq de 90° e ax-ax de 180°).",
        "Cancelamento vetorial do momento dipolar: Embora cada ligação P-F individual seja fortemente polar em razão da alta eletronegatividade do flúor, a simetria espacial rigorosa da bipirâmide trigonal faz com que os três vetores momentos dipolares equatoriais se anulem coplanarmente (soma vetorial = 0) e os dois vetores axiais opostos se cancelem linearmente (soma = 0); o momento dipolar resultante da molécula inteira é estritamente nulo (mu = 0), classificando o PF5 como uma molécula globalmente apolar."
    ),
    (
        "O cloreto de amônio (NH4Cl) é um sal inorgânico utilizado em baterias secas de Leclanché e na indústria têxtil. Quais tipos de ligações químicas coexistem simultaneamente na estrutura dessa substância sólida?",
        [
            "Ligações covalentes polares no interior do cátion amônio (entre o nitrogênio e os hidrogênios) e ligação iônica eletrostática entre o cátion poliatômico NH4+ e o ânion cloreto Cl-.",
            "Apenas ligações metálicas puras formadas por elétrons livres que circulam entre o nitrogênio e o cloro.",
            "Exclusivamente ligações covalentes apolares que formam uma rede tridimensional contínua como o diamante.",
            "Apenas forças de dispersão de London sem nenhuma ligação intermolecular estável.",
            "Ligações iônicas entre todos os hidrogênios e ligações metálicas entre o nitrogênio e o cloro."
        ],
        "A",
        "Estrutura intramolecular do cátion amônio: No cátion amônio (NH4+), o átomo de nitrogênio compartilha pares de elétrons com quatro átomos de hidrogênio através de ligações covalentes polares (sendo uma delas formalmente concebida como coordenada/dativa pelo par isolado do NH3 reagindo com H+), mantendo a unidade molecular coesa.",
        "Estrutura reticular do sal: O cátion amônio como um todo possui carga líquida positiva (+1) e atrai eletrostaticamente o ânion cloreto de carga negativa (-1, Cl-); no estado sólido, milhões dessas unidades organizam-se em um retículo cristalino cúbico do tipo CsCl, demonstrando a coexistência de fortes ligações covalentes intramoleculares com a ligação iônica inter-iônica no mesmo material."
    ),
    (
        "A condutividade elétrica de um semicondutor intrínseco (como o silício puro) AUMENTA com o aumento da temperatura, enquanto a condutividade elétrica de um metal (como o cobre puro) DIMINUI com o aumento da temperatura. Qual é o fundamento da física do estado sólido que explica esse comportamento rigorosamente oposto?",
        [
            "No semicondutor, o calor fornece energia para elétrons vencerem o gap de energia proibida (bandgap) da banda de valência para a banda de condução (multiplicando os portadores livres); no metal, a banda de condução já está cheia e o calor apenas intensifica a vibração dos cátions na rede (fônons), aumentando a taxa de colisões que espalham os elétrons livres.",
            "No metal o calor destrói os elétrons de valência transformando a barra metálica em um isolante térmico.",
            "No semicondutor o aquecimento destrói as ligações covalentes transformando o silício em gás inflamável.",
            "A temperatura altera o sinal elétrico dos prótons no silício enquanto no cobre ela congela a eletrosfera.",
            "Os metais não conduzem eletricidade quando aquecidos acima de zero grau Celsius."
        ],
        "A",
        "Mecanismo de condução em metais (espalhamento por rede): Nos metais, a banda de condução é parcialmente preenchida por elétrons livres; o aumento da temperatura aumenta a energia cinética vibracional dos cátions do retículo cristalino (fônons); essa agitação atômica intensificada atua como obstáculos físicos que colidem com os elétrons em fluxo ordenado, aumentando a resistividade elétrica (coeficiente de temperatura positivo, rho = rho_0 * [1 + alpha * Delta T]).",
        "Mecanismo em semicondutores (geração de pares elétron-buraco): No silício, a banda de valência está totalmente preenchida e separada da banda de condução vazia por um bandgap de cerca de 1,1 eV; à temperatura ambiente, poucos elétrons possuem energia térmica para cruzar essa barreira; com o aumento da temperatura, a taxa de excitação térmica salta exponencialmente (distribuição de Fermi-Dirac), gerando massiva quantidade de elétrons livres na banda de condução e buracos na banda de valência, superando o efeito das colisões e aumentando acentuadamente a condutividade elétrica."
    ),
    (
        "A molécula de tetracloreto de carbono (CCl4) possui quatro ligações simples carbono-cloro fortemente polares (diferença de eletronegatividade chi_Cl - chi_C = 3,0 - 2,5 = 0,5). No entanto, o CCl4 é um solvente rigorosamente apolar e imiscível em água. Explique como a simetria molecular da teoria de Lewis e VSEPR resolve esse paradoxo.",
        [
            "As quatro ligações polares C-Cl estão orientadas simetricamente nos vértices de um tetraedro regular perfeito (ângulos de 109,5°); a soma vetorial de seus quatro momentos dipolares elétricos é rigorosamente igual a zero, anulando a polaridade global da molécula.",
            "O cloro perde sua eletronegatividade quando está ligado ao carbono em compostos orgânicos.",
            "As ligações polares no CCl4 se neutralizam porque os elétrons giram em velocidade infinita.",
            "O tetracloreto de carbono é um composto iônico que se recobre de uma película metálica insolúvel.",
            "A molécula de CCl4 possui geometria planar quadrada que bloqueia as atrações com a água."
        ],
        "A",
        "Polaridade de ligação versus polaridade molecular: Uma molécula pode possuir ligações químicas individuais fortemente polarizadas e, ainda assim, apresentar momento dipolar resultante nulo se sua geometria espacial for altamente simétrica; cada ligação C-Cl possui um vetor momento dipolar direcionado para o cloro mais eletronegativo.",
        "Geometria tetraédrica e cancelamento vetorial: O carbono central sp³ com quatro ligantes idênticos distribui os pares de elétrons nos quatro vértices de um tetraedro tridimensional (geometria de máxima simetria T_d); pela álgebra vetorial tridimensional, a resultante da soma de quatro vetores de igual módulo dispostos em ângulos de 109°28' é rigorosamente o vetor nulo (vetor mu_total = 0); sem polos elétricos permanentes, o CCl4 não interage com a água dipolar, comportando-se como líquido apolar imiscível."
    ),
    (
        "A reação de formação da amônia gasosa pelo processo Haber-Bosch é: N2(g) + 3 H2(g) -> 2 NH3(g). Sabendo que as entalpias médias de ligação são N≡N = 945 kJ/mol, H-H = 436 kJ/mol e N-H = 391 kJ/mol, calcule a variação de entalpia da reação (Delta H) por mol de amônia formado e classifique a reação em endotérmica ou exotérmica.",
        [
            "Delta H = -46,5 kJ por mol de NH3 formado (reação exotérmica com liberação de calor).",
            "Delta H = +93,0 kJ por mol de NH3 formado (reação endotérmica com absorção de calor).",
            "Delta H = -186,0 kJ por mol de NH3 formado (reação exotérmica de alta temperatura).",
            "Delta H = +46,5 kJ por mol de NH3 formado (reação endotérmica de equilíbrio).",
            "Delta H = zero kJ por mol de NH3 formado (reação atérmica sem variação energética)."
        ],
        "A",
        "Cálculo da energia necessária para romper as ligações dos reagentes (endotérmica, Delta H > 0): Quebra de 1 mol de N≡N (+945 kJ) + Quebra de 3 mols de H-H (3 * +436 = +1308 kJ). Total absorvido na quebra = 945 + 1308 = +2253 kJ.",
        "Cálculo da energia liberada na formação dos produtos (exotérmica, Delta H < 0) e balanço final: Na formação de 2 mols de NH3, formam-se 2 * 3 = 6 mols de ligações N-H: 6 * (-391 kJ) = -2346 kJ. Variação de entalpia global: Delta H = +2253 - 2346 = -93 kJ para a formação de 2 mols de NH3. Por mol de NH3 formado: Delta H = -93 / 2 = -46,5 kJ/mol de NH3 (processo exotérmico)."
    ),
    (
        "Na análise de materiais cerâmicos e refratários de alta temperatura, compara-se o ponto de fusão do nitreto de boro cúbico (c-BN, rede covalente tridimensional, PF > 3.000 °C) com o ponto de fusão do fluoreto de sódio (NaF, retículo iônico, PF = 993 °C). Qual é o fundamento termodinâmico que explica a superioridade térmica de redes covalentes tridimensionais frente aos retículos iônicos convencionais?",
        [
            "A fusão da rede covalente tridimensional exige romper um número contínuo colossal de ligações covalentes direcionais localizadas de altíssima energia de ligação por volume atômico, enquanto na rede iônica os íons conseguem passar ao estado líquido por deslizamento e deformação do retículo sem ruptura de ligações moleculares direcionais.",
            "O nitreto de boro é um metal pesado radioativo que impede a transmissão de calor ambiente.",
            "O fluoreto de sódio evapora espontaneamente na presença de ar por não possuir energia reticular.",
            "Nas redes covalentes não existem elétrons de valência permitindo resistir ao calor cósmico.",
            "O ponto de fusão independe da força das ligações químicas sendo determinado pela cor do mineral."
        ],
        "A",
        "Mecânica de fusão de cristais iônicos: Em sais como NaF, o retículo iônico é coeso por forças eletrostáticas adirecionais (coulombianas); a fusão ocorre quando a energia térmica de vibração da rede é suficiente para desordenar os cátions e ânions em uma fase líquida fluida móvel de íons (líquido iônico), sem demandar separação infinita de átomos isolados.",
        "Mecânica de fusão de sólidos macromoleculares covalentes: Em cristais de rede covalente tridimensional infinita (como c-BN ou diamante), todo o sólido cristalino funciona formalmente como uma única macromolécula interconectada; a fusão requer necessariamente a quebra mecânico-quântica irreversível de milhares de ligações covalentes altamente direcionais com energias de ligação da ordem de 350 a 500 kJ/mol, demandando energias térmicas colossais acima de 3.000 °C."
    ),
    (
        "A molécula de trifluoreto de cloro (ClF3) é um agente oxidante e incendiário hiperbólico tão agressivo que é capaz de queimar amianto, cinzas e vidro. Sabendo que o cloro (Grupo 17) possui 7 elétrons de valência e forma ligações simples com 3 átomos de flúor, determine o número de pares de elétrons isolados (não ligantes) no átomo de cloro central, a geometria molecular resultante e a explicação da distorção dos ângulos de ligação pela teoria VSEPR.",
        [
            "O cloro possui 2 pares de elétrons isolados e 3 pares ligantes (totalizando 5 pares na camada de valência, arranjo bipirâmide trigonal); a geometria molecular é em 'Forma de T' com os pares isolados ocupando posições equatoriais para minimizar repulsões, comprimindo os ângulos F-Cl-F para cerca de 87,5°.",
            "O cloro possui 1 par de elétrons isolado e a geometria molecular é tetraédrica regular de 109,5°.",
            "O cloro não possui nenhum par isolado e a geometria é trigonal plana simétrica de 120°.",
            "A molécula é perfeitamente linear apolar com ângulos rígidos de 180° entre todos os átomos de flúor.",
            "O cloro forma ligações iônicas com os três átomos de flúor mantendo o composto no estado sólido cúbico."
        ],
        "A",
        "Determinação dos pares de elétrons de valência no Cl central: O cloro tem 7 elétrons de valência; ao ligar-se com 3 átomos de flúor (usando 3 elétrons em ligações simples), sobram 7 - 3 = 4 elétrons não ligantes, correspondentes a exatamente 2 pares isolados (lone pairs); o total de pares de elétrons na camada de valência do cloro é de 3 + 2 = 5 pares, definindo um arranjo bipirâmide trigonal (hibridização sp³d).",
        "Posicionamento equatorial dos pares isolados e geometria em forma de T: Pela teoria VSEPR, repulsões par isolado - par isolado (LP-LP) são as mais vigorosas; para minimizar essa repulsão, os dois pares isolados alojam-se nas posições equatoriais onde dispõem de ângulos de 120° em relação aos outros ligantes equatoriais; os átomos restantes (três flúores) ocupam duas posições axiais e uma equatorial, resultando na geometria molecular visual em 'Forma de T'; a forte repulsão exercida pelos dois volumosos pares isolados equatoriais empurra as duas ligações axiais para trás, comprimindo o ângulo axial-equatorial de 90° para aproximadamente 87,5°."
    ),
    (
        "Em química forense de incêndios criminosos, investiga-se a queima de polímeros sintéticos como o PVC (policloreto de vinila, constituído por unidades repetitivas -[CH2-CHCl]n-). Ao queimar em um incêndio, o PVC sofre decomposição térmica liberando cloreto de hidrogênio gasoso (HCl) e dioxinas cloradas. Sabendo que o HCl é um composto covalente polar gasoso tóxico, explique o que acontece quando esse gás entra em contato com a umidade das vias aéreas e pulmões de uma vítima.",
        [
            "O gás HCl dissolve-se instantaneamente na água do muco pulmonar sofrendo ionização completa em íons H+ (H3O+) e Cl-, transformando-se em ácido clorídrico concentrado que corrói e desnatura as proteínas celulares dos alvéolos por queimadura química ácida severa.",
            "O gás HCl se solidifica em cristais de sal de cozinha inofensivo que não produzem nenhuma lesão biológica.",
            "O cloro do HCl é transformado em oxigênio puro pelos glóbulos brancos do sistema imunológico.",
            "O gás atua como um anestésico geral que resfria os pulmões impedindo a passagem de calor.",
            "O cloreto de hidrogênio forma uma camada de ouro metálico protetora sobre as membranas mucosas."
        ],
        "A",
        "Polaridade e solubilidade do HCl em meio aquoso: A ligação H-Cl é fortemente polarizada (Delta chi = 3,0 - 2,2 = 0,8); embora em fase gasosa seja uma substância molecular covalente isolada, a molécula de água possui momento dipolar permanente intenso e atrai o próton H+ com formidável energia de solvatação/hidratação.",
        "Mecanismo de ionização ácida e patologia respiratória: Ao atingir o epitélio úmido dos brônquios e alvéolos pulmonares, ocorre a reação de ionização heterolítica quantitativa: HCl(g) + H2O(l) -> H3O+(aq) + Cl-(aq); a liberação massiva de cátions hidrônio (H+) despenca o pH dos tecidos a valores inferiores a 1,0, desencadeando coagulação e necrose química aguda de proteínas de membrana, destruição do surfactante pulmonar, broncoespasmo severo e edema pulmonar agudo não cardiogênico potencialmente fatal."
    ),
    (
        "A eletronegatividade dos átomos determina o tipo de ligação através do 'Triângulo de Van Arkel-Ketelaar', que mapeia a natureza das ligações químicas com base na diferença de eletronegatividade (Delta chi = |chi_A - chi_B|) versus a eletronegatividade média (chi_médio = (chi_A + chi_B)/2). Analise o comportamento de um material posicionado no vértice inferior do triângulo, caracterizado por baixa diferença de eletronegatividade (Delta chi próximo de zero) e baixa eletronegatividade média (chi_médio baixo, em torno de 1,0 a 1,5).",
        [
            "O material é uma substância com ligação predominantemente metálica, onde os átomos possuem baixa tendência a reter elétrons, formando uma rede compacta de cátions envolvida pelo mar de elétrons livres deslocalizados.",
            "O material é um cristal iônico de altíssimo ponto de fusão formado por cátions e ânions rigidamente empacotados.",
            "O material é um gás molecular volátil formado exclusivamente por ligações covalentes triplas rígidas.",
            "O material é um semicondutor de silício dopado que atua apenas na presença de luz ultravioleta.",
            "Trata-se de uma substância hipotética instável que não pode existir na matéria ordinária do Universo."
        ],
        "A",
        "Geometria do Triângulo de van Arkel-Ketelaar: O triângulo organiza os três tipos ideais de ligação química em seus três vértices fundamentais: 1. Vértice Superior (Alto Delta chi, chi_médio intermediário) -> Ligação Iônica (ex: CsF, NaCl); 2. Vértice Direito (Baixo Delta chi, Alto chi_médio) -> Ligação Covalente (ex: F2, CH4, diamante); 3. Vértice Esquerdo/Inferior (Baixo Delta chi, Baixo chi_médio) -> Ligação Metálica (ex: Na, Fe, ligas metálicas).",
        "Interpretação do vértice metálico: Quando ambos os átomos participantes possuem baixa eletronegatividade (metais alcalinos, alcalinoterrosos ou de transição), nenhum deles possui energia de atração para reter elétrons periféricos nem para transferi-los unidirecionalmente para o parceiro; a única conformação termodinâmica de menor energia é a delocalização cooperativa dos elétrons na banda de condução (mar de elétrons), conferindo maleabilidade, ductilidade, brilho e alta condutividade térmica e elétrica."
    ),
    (
        "A quebra homolítica de uma ligação covalente gera radicais livres neutros com elétrons desemparelhados (A:B -> A· + B·), enquanto a quebra heterolítica gera íons com cargas elétricas completas (A:B -> A+ + :B-). Em fase aquosa celular, radiações ionizantes (como raios X e gama) promovem a radiólise da água gerando o temido radical hidroxila (·OH). Por que os radicais livres apresentam reatividade química e agressividade biológica tão extremas frente ao DNA e às membranas celulares?",
        [
            "Porque possuem um elétron desemparelhado em sua camada de valência (octeto incompleto de alta energia livre), atacando e oxidando instantaneamente moléculas vizinhas para capturar um elétron e restabelecer a estabilidade de pares emparelhados.",
            "Porque os radicais livres possuem carga elétrica positiva gigantesca que destrói a gravidade das células humanas.",
            "Porque transformam o citoplasma celular em um bloco sólido de mercúrio metálico em frações de segundo.",
            "Porque os radicais livres realizam fusão nuclear espontânea com os núcleos de fósforo dos ossos.",
            "Porque são substâncias radioativas artificiais que emitem partículas alfa contínuas no interior do núcleo celular."
        ],
        "A",
        "Termodinâmica da quebra homolítica e instabilidade do radical: A radiólise da água por radiação de alta frequência rompe a ligação covalente O-H de forma homolítica: H2O -> H· + ·OH; o radical hidroxila formado possui 7 elétrons em sua eletrosfera (um elétron ímpar desemparelhado no orbital 2p); essa configuração de camada aberta confere ao radical hidroxila um potencial de redução padrão colossal (+2,80 V, superando o ozônio e o peróxido de hidrogênio).",
        "Cinética do dano oxidativo celular e estresse oxidativo: O radical livre possui tempo de meia-vida nanoscópico (~10^-9 segundos); para satisfazer a regra do octeto e emparelhar seu elétron solitário, ele reage à taxa de difusão colidindo e arrancando átomos de hidrogênio ou elétrons da primeira biomolécula que encontrar: arranca elétrons de ácidos graxos insaturados das membranas plasmáticas (deflagrando a peroxidação lipídica em cascata) ou oxida a desoxirribose e bases nitrogenadas do DNA (especialmente a guanina formando 8-oxo-dG), gerando quebras de fita dupla e mutações carcinogênicas."
    ),
    (
        "Um técnico químico prepara uma solução dissolvendo 0,1 mol de glicose (C6H12O6, substância molecular) em 1 litro de água pura no Frasco 1, e 0,1 mol de cloreto de sódio (NaCl, substância iônica) em 1 litro de água pura no Frasco 2. Ao medir a condutividade elétrica e o abaixamento da temperatura de congelamento (crioscopia) de ambas as soluções, quais resultados comparativos são rigorosamente observados?",
        [
            "O Frasco 1 não conduz eletricidade e congela a cerca de -0,186 °C; o Frasco 2 é um excelente condutor elétrico e congela a aproximadamente -0,372 °C (o dobro do abaixamento crioscópico em razão da dissociação do NaCl em 2 mols de íons por mol de sal: Na+ e Cl-).",
            "Ambas as soluções conduzem eletricidade com idêntica intensidade e congelam na mesma temperatura de -0,186 °C.",
            "O Frasco 1 conduz eletricidade e o Frasco 2 não conduz porque o cloro é um isolante térmico universal.",
            "O Frasco 2 congela na temperatura de zero grau Celsius inalterada porque os íons cancelam a crioscopia.",
            "A glicose se decompõe em carvão mineral sólido aumentando a temperatura de ebulição para quinhentos graus."
        ],
        "A",
        "Comportamento eletrolítico: A glicose é um composto covalente molecular com grupos hidroxila polares; ao dissolver em água, suas moléculas apenas se dispersam e são solvatadas (C6H12O6(s) -> C6H12O6(aq)), mantendo-se como espécies neutras sem íons livres; portanto, o Frasco 1 é não eletrolítico (lâmpada apagada). O NaCl é iônico e sofre dissociação eletrolítica total: NaCl(s) -> Na+(aq) + Cl-(aq), gerando abundantes íons livres portadores de corrente (lâmpada acesa com brilho intenso).",
        "Propriedades coligativas e fator de Van 't Hoff: O abaixamento crioscópico depende exclusivamente do número total de partículas de soluto dispersas por volume de solvente (Delta T_c = K_c * m * i). Para a glicose molecular, o fator de Van 't Hoff é i = 1 (0,1 mol de partículas/L, gerando Delta T_c = 1,86 * 0,1 = 0,186 °C, congelando a -0,186 °C). Para o cloreto de sódio que se dissocia em dois íons (Na+ e Cl-), o fator de Van 't Hoff teórico é i = 2 (0,1 mol de NaCl gera 0,1 mol de Na+ e 0,1 mol de Cl- = 0,2 mol de partículas/L); logo, o efeito coligativo é duplicado: Delta T_c = 1,86 * 0,1 * 2 = 0,372 °C, fazendo a solução do Frasco 2 congelar a -0,372 °C."
    )
]

def gerar_markdown():
    linhas = [
        "---",
        'série: "9º Ano"',
        'disciplina: "Ciências"',
        'unidade_temática: "Matéria e energia"',
        f'objeto_de_conhecimento: "{OBJETO}"',
        'habilidades:',
        f'  - "{HABILIDADE}"',
        'ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-04-ligacoes-quimicas-substancias/ebooks/ef09ci04.md"',
        'total_exercicios: 60',
        'distribuicao: "20 básicos, 20 intermediários, 20 difíceis"',
        'nivel_dificuldade: "Gradual (Básico ao Difícil)"',
        'tempo_estimado_resolucao: "120 minutos"',
        'status_de_revisao: "Homologado"',
        'palavras_chave:',
        '  - "ligações químicas"',
        '  - "regra do octeto"',
        '  - "ligação iônica"',
        '  - "ligação covalente"',
        '  - "ligação metálica"',
        '  - "mar de elétrons"',
        '  - "retículo cristalino"',
        'fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), Atkins, Brown e Russell"',
        "---\n",
        f"# Lista de Exercícios: Ligações Químicas e Propriedades das Substâncias\n",
        "## Nível Básico (Questões 01 a 20)\n"
    ]
    
    total = 0
    
    # 20 Básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, start=1):
        total += 1
        linhas.append(f"<!-- id: q{total:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: basico | objeto: {OBJETO} -->")
        linhas.append(f"### Questão {total}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for idx, alt in enumerate(alts):
            linhas.append(f"- ({letras[idx]}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}). {exp}")
        linhas.append("")
        
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    
    # 20 Intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, start=1):
        total += 1
        linhas.append(f"<!-- id: q{total:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: intermediario | objeto: {OBJETO} -->")
        linhas.append(f"### Questão {total}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for idx, alt in enumerate(alts):
            linhas.append(f"- ({letras[idx]}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}). {exp}")
        linhas.append("")
        
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    
    # 20 Difíceis
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, start=1):
        total += 1
        linhas.append(f"<!-- id: q{total:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: dificil | objeto: {OBJETO} -->")
        linhas.append(f"### Questão {total}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for idx, alt in enumerate(alts):
            linhas.append(f"- ({letras[idx]}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> - **Etapa 1:** {et1}")
        linhas.append(">")
        linhas.append(f"> - **Etapa 2:** {et2}")
        linhas.append("")
        
    linhas.append("## Referências\n")
    linhas.append("- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 7. ed. Porto Alegre: Bookman, 2018.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- BROWN, Theodore L. et al. Química: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.")
    linhas.append("- KOTZ, John C.; TREICHEL, Paul M.; TOWNSEND, John R. Química Geral e Reações Químicas. 9. ed. São Paulo: Cengage Learning, 2015. v. 1.")
    linhas.append("- RUSSELL, John B. Química Geral. 2. ed. São Paulo: Makron Books, 1994. v. 1.\n")
    
    return "\n".join(linhas)

if __name__ == "__main__":
    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")
    assert len(basicas) == 20
    assert len(intermediarias) == 20
    assert len(dificeis) == 20
    
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("Rascunho salvo em temp_draft.md. Total de questões escritas: 60")
    
    cmd = ["python", "validador_educamob.py", "temp_draft.md", DESTINO_FINAL]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

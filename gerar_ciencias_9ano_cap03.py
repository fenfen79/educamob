# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 03: A Tabela Periódica dos Elementos Químicos
Habilidade: EF09CI03
Série: 9º Ano do Ensino Fundamental
"""

import subprocess
import sys

DESTINO_FINAL = "content/fundamental-2/9-ano/ciencias/cap-03-tabela-periodica-elementos-quimicos/ebooks/ef09ci03-exercicios.md"
HABILIDADE = "EF09CI03"
OBJETO = "Estrutura da matéria e Tabela Periódica"

# 20 Questões Básicas (q01 a q20)
basicas = [
    (
        "Como os elementos químicos encontram-se rigorosamente ordenados na Tabela Periódica moderna chancelada pela IUPAC?",
        [
            "Em ordem crescente de seus números atômicos (Z), correspondente à quantidade de prótons no núcleo.",
            "Em ordem decrescente de suas massas atômicas calculadas pelos alquimistas medievais.",
            "Em ordem alfabética de seus nomes em latim e grego clássico.",
            "De acordo com a data exata em que foram descobertos em laboratórios científicos.",
            "Pela temperatura média de ebulição medida sob pressão atmosférica normal."
        ],
        "A",
        "Lei periódica de Moseley: Formulada em 1913, estabeleceu que as propriedades físicas e químicas dos elementos são funções periódicas de seus números atômicos Z, substituindo a ordenação por massas de Mendeleev."
    ),
    (
        "O que o número do 'período' (linha horizontal da Tabela Periódica) informa diretamente sobre a estrutura eletrônica do átomo?",
        [
            "Indica o número de camadas eletrônicas (níveis de energia) ocupadas por elétrons na eletrosfera.",
            "Indica a quantidade de nêutrons presentes no interior do núcleo atômico.",
            "Informa o número total de isótopos conhecidos para aquele elemento na natureza.",
            "Determina a dureza mecânica do elemento quando moldado na forma de lâminas finas.",
            "Indica a quantidade de prótons que o átomo deve perder para virar um gás nobre."
        ],
        "A",
        "Significado dos 7 períodos: O período em que o elemento reside corresponde ao número de níveis quânticos principais (camadas K, L, M, N, O, P, Q) com elétrons (ex: elementos do 3º período têm 3 camadas)."
    ),
    (
        "Por que os elementos químicos situados na mesma coluna vertical (mesmo 'grupo' ou 'família') apresentam comportamentos químicos notavelmente semelhantes?",
        [
            "Porque apresentam a mesma quantidade de elétrons em sua camada de valência (camada mais externa).",
            "Porque possuem rigorosamente a mesma massa atômica e o mesmo número de nêutrons.",
            "Porque todos foram sintetizados artificialmente no mesmo laboratório de pesquisa.",
            "Porque possuem a mesma densidade e a mesma coloração metálica sob luz visível.",
            "Porque seus núcleos atômicos possuem a mesma quantidade total de nucleons."
        ],
        "A",
        "Configuração de valência: Os elétrons da camada externa são os responsáveis diretos pela reatividade e formação de ligações; por compartilharem idêntica configuração de valência (ex: ns1 nos alcalinos), os elementos do mesmo grupo exibem propriedades análogas."
    ),
    (
        "Qual é a denominação consagrada da família de elementos que ocupa o Grupo 1 da Tabela Periódica (com exceção do hidrogênio)?",
        [
            "Metais alcalinos.",
            "Metais alcalinoterrosos.",
            "Halogênios.",
            "Calcogênios.",
            "Gases nobres."
        ],
        "A",
        "Metais alcalinos (Grupo 1): Lítio, sódio, potássio, rubídio, césio e frâncio; possuem 1 elétron na camada de valência e reagem energicamente com a água formando hidróxidos solúveis (álcalis)."
    ),
    (
        "Como são denominados os elementos químicos pertencentes ao Grupo 17 da Tabela Periódica (como flúor, cloro, bromo e iodo)?",
        [
            "Halogênios.",
            "Calcogênios.",
            "Gases raros.",
            "Lantanídeos.",
            "Actinídeos."
        ],
        "A",
        "Halogênios (Grupo 17): Do grego hals (sal) e gen (gerador), significando formadores de sais; possuem 7 elétrons de valência e forte tendência a receber 1 elétron formando ânions monovalentes (fluoreto, cloreto, etc.)."
    ),
    (
        "Qual característica química singular explica por que os 'gases nobres' (Grupo 18) são considerados praticamente inertes nas condições ambientes?",
        [
            "Apresentam a camada de valência completamente preenchida com 8 elétrons (ou 2 no caso do hélio), conferindo-lhes máxima estabilidade energética intrínseca.",
            "Não possuem elétrons em suas eletrosferas, sendo formados exclusivamente por núcleos nus.",
            "Apresentam temperaturas internas que impedem a aproximação de outros átomos gasosos.",
            "Possuem carga elétrica positiva concentrada que repele qualquer tipo de ligação química.",
            "São substâncias sintetizadas exclusivamente no manto da Terra sem capacidade de reação."
        ],
        "A",
        "Estabilidade dos gases nobres: Com a camada de valência saturada (regra do octeto / dupleto no He), esses elementos não têm tendência espontânea a doar, receber ou compartilhar elétrons, existindo como gases monoatômicos estáveis."
    ),
    (
        "Por que o elemento químico Hidrogênio (H) está posicionado no topo da primeira coluna da tabela, embora NÃO seja um metal alcalino?",
        [
            "Porque possui apenas 1 elétron em sua única camada eletrônica, compartilhando a configuração 1s1, mas possuindo propriedades químicas e físicas singulares.",
            "Porque foi o primeiro elemento químico a ser congelado em estado sólido por Lavoisier.",
            "Porque possui o maior raio atômico e a maior densidade de todos os elementos conhecidos.",
            "Porque conduz eletricidade com maior eficiência do que o cobre e o ouro metálicos.",
            "Porque é um metal pesado radioativo extraído de minas de carvão mineral."
        ],
        "A",
        "Singularidade do hidrogênio: O hidrogênio não se enquadra perfeitamente em nenhuma família; fica no Grupo 1 unicamente pela configuração eletrônica 1s1, mas quimicamente comporta-se de forma distinta de qualquer metal alcalino."
    ),
    (
        "Qual das seguintes propriedades físicas e mecânicas é típica e predominante na maioria dos 'metais' da Tabela Periódica?",
        [
            "Excelente condutibilidade elétrica e térmica, brilho característico, maleabilidade e ductilidade.",
            "Aspecto fosco quebradiço com baixíssima capacidade de condução de calor.",
            "Estado físico obrigatoriamente gasoso sob temperatura e pressão ambientes normais.",
            "Densidade inferior à do ar atmosférico e ausência completa de elétrons livres.",
            "Incapacidade absoluta de formar ligas ou reagir com compostos oxigenados."
        ],
        "A",
        "Propriedades metálicas: A presença de uma nuvem deslocalizada de elétrons livres (ligação metálica) confere aos metais alta condutividade térmica/elétrica, ductilidade (fios), maleabilidade (lâminas) e brilho metálico."
    ),
    (
        "Qual é o único metal da Tabela Periódica que se encontra no estado LÍQUIDO em temperatura ambiente normal (25 °C e 1 atm)?",
        [
            "Mercúrio (Hg).",
            "Chumbo (Pb).",
            "Cobre (Cu).",
            "Prata (Ag).",
            "Ferro (Fe)."
        ],
        "A",
        "Mercúrio líquido: O mercúrio metálico possui ponto de fusão extraordinariamente baixo (-38,8 °C) devido a efeitos relativísticos na contração de seus orbitais 6s, permanecendo líquido à temperatura ambiente."
    ),
    (
        "Os elementos químicos do Grupo 16 desempenham funções biológicas vitais no metabolismo celular, como o oxigênio na respiração aeróbica e o enxofre na estrutura de proteínas essenciais. Qual designação etimológica grega, alusiva à formação de minérios naturais de cobre e sulfetos, nomeia essa família?",
        [
            "Calcogênios.",
            "Pnictogênios.",
            "Lantanídeos.",
            "Actinídeos.",
            "Metais nobres."
        ],
        "A",
        "Calcogênios (Grupo 16): Do grego chalcos (minério/cobre) e gen (formador); compreende oxigênio, enxofre, selênio, telúrio e polônio, possuindo 6 elétrons na camada de valência (ns2 np4)."
    ),
    (
        "O que representa a 'eletronegatividade' de um elemento químico em uma ligação química covalente?",
        [
            "A tendência ou capacidade relativa que o átomo possui de atrair para si o par de elétrons compartilhado na ligação.",
            "A quantidade de elétrons livres que o átomo perde quando é aquecido ao rubro.",
            "A força gravitacional que a Terra exerce sobre a massa do núcleo atômico isolado.",
            "A velocidade máxima com que o átomo se desloca em um tubo de descarga elétrica.",
            "O número de camadas eletrônicas que o átomo perde durante o processo de fusão."
        ],
        "A",
        "Conceito de eletronegatividade: Proposto por Linus Pauling, expressa a força atrativa que um núcleo atômico exerce sobre a nuvem eletrônica compartilhada com outro átomo participante da molécula."
    ),
    (
        "Qual elemento químico é consagrado como o mais eletronegativo de toda a Tabela Periódica dos elementos químicos?",
        [
            "Flúor (F).",
            "Frâncio (Fr).",
            "Oxigênio (O).",
            "Cloro (Cl).",
            "Césio (Cs)."
        ],
        "A",
        "Campeão de eletronegatividade: O flúor (F) possui eletronegatividade de 4,0 na escala de Pauling; por ser um átomo muito pequeno (2 camadas) com 9 prótons no núcleo, atrai elétrons com intensidade máxima."
    ),
    (
        "Como varia o 'raio atômico' ao longo de um mesmo período (da esquerda para a direita) na Tabela Periódica?",
        [
            "O raio atômico diminui, pois o aumento da carga nuclear positiva atrai mais fortemente as camadas eletrônicas para perto do núcleo.",
            "O raio atômico aumenta, pois o ganho de massa torna o átomo necessariamente mais volumoso.",
            "O raio atômico permanece perfeitamente idêntico para todos os elementos da mesma linha.",
            "O raio atômico duplica de tamanho a cada casa avançada em direção aos gases nobres.",
            "O raio atômico diminui apenas durante a noite em decorrência do resfriamento térmico."
        ],
        "A",
        "Contração no período: No mesmo período, o número de camadas eletrônicas é constante, mas o número de prótons aumenta gradualmente; a maior carga nuclear efetiva puxa os elétrons periféricos, contraindo o raio atômico."
    ),
    (
        "Ao descer pelas colunas verticais da Tabela Periódica, constata-se que os átomos dos elementos tornam-se sucessivamente mais volumosos (como se observa ao confrontar o lítio com o césio no Grupo 1). Qual fator da estrutura eletrônica determina diretamente esse crescimento espacial da eletrosfera?",
        [
            "A ocupação sucessiva de novos níveis de energia quânticos principais (adição de camadas eletrônicas inteiras), que posiciona os elétrons periféricos a distâncias médias progressivamente maiores do núcleo.",
            "O decaimento radioativo contínuo dos prótons nucleares que diminui a atração elétrica sobre o vácuo.",
            "A dilatação térmica espontânea dos elétrons provocada pela temperatura ambiente do laboratório.",
            "A incorporação de moléculas de oxigênio gasoso diretamente no interior dos nêutrons.",
            "A atração gravitacional da Lua que puxa as órbitas atômicas para fora do átomo."
        ],
        "A",
        "Efeito do número de camadas: A cada período descido em uma família, os elétrons de valência passam a ocupar uma camada mais externa (n maior); essa expansão geométrica dos orbitais atômicos sobrepuja o aumento da carga nuclear, ampliando consideravelmente o raio atômico."
    ),
    (
        "Qual elemento químico metálico situa-se no canto inferior esquerdo da Tabela Periódica e apresenta o maior raio atômico dentre os elementos estáveis/naturais?",
        [
            "Césio (Cs) / Frâncio (Fr).",
            "Lítio (Li).",
            "Hélio (He).",
            "Ouro (Au).",
            "Flúor (F)."
        ],
        "A",
        "Maior raio atômico: Situados no Grupo 1 nos períodos 6 e 7, o Césio e o Frâncio possuem muitas camadas eletrônicas blindadas sob baixa carga nuclear efetiva, ostentando os maiores raios atômicos da tabela."
    ),
    (
        "O silício (Si) e o germânio (Ge) são classicamente conhecidos como 'semimetais' (metaloides) e revolucionaram o mundo moderno porque:",
        [
            "Apresentam propriedades elétricas intermediárias de semicondutividade, permitindo a fabricação de transistores, microprocessadores e células solares.",
            "São os únicos elementos químicos capazes de gerar ouro por aquecimento doméstico.",
            "Substituem o ferro na construção de grandes navios de guerra sem sofrer oxidação marinha.",
            "Eliminam completamente a gravidade em circuitos elétricos de computadores portáteis.",
            "São gases combustíveis que abastecem foguetes espaciais com emissão zero de calor."
        ],
        "A",
        "Semicondutores e informática: A condutividade elétrica do silício e do germânio pode ser modulada por temperatura, luz ou dopagem química, constituindo o alicerce fundamental de toda a microeletrônica moderna."
    ),
    (
        "Qual é a localização do gás nobre Argônio (Z = 18, distribuição 2, 8, 8) na Tabela Periódica?",
        [
            "3º Período e Grupo 18.",
            "2º Período e Grupo 8.",
            "4º Período e Grupo 18.",
            "3º Período e Grupo 2.",
            "1º Período e Grupo 18."
        ],
        "A",
        "Posicionamento do argônio: Possui elétrons ocupando 3 camadas (K, L, M) -> 3º Período; possui 8 elétrons na camada de valência M -> Grupo 18 (gases nobres)."
    ),
    (
        "O que são os elementos de 'transição' na Tabela Periódica e em qual região do mapa eles se situam?",
        [
            "São metais que ocupam os Grupos 3 a 12 (bloco d central), caracterizados pelo preenchimento de subníveis d internos e formação de compostos coloridos.",
            "São gases inertes que ocupam as duas primeiras colunas da extrema esquerda.",
            "São ametais venenosos localizados exclusivamente na linha inferior dos actinídeos.",
            "São substâncias que mudam espontaneamente de estado físico a cada hora do dia.",
            "São elementos químicos que não possuem prótons nem nêutrons em seus núcleos."
        ],
        "A",
        "Metais de transição: Compreendem elementos como ferro, cobre, ouro, prata, níquel e titânio; preenchem o bloco central da tabela e exibem valências múltiplas decorrentes da proximidade energética entre orbitais s e d."
    ),
    (
        "Ao reagir um metal alcalino como o sódio (Na) com água pura, qual gás inflamável é liberado vigorosamente na reação química?",
        [
            "Gás hidrogênio (H2).",
            "Gás oxigênio (O2).",
            "Gás carbônico (CO2).",
            "Gás nitrogênio (N2).",
            "Gás hélio (He)."
        ],
        "A",
        "Reação com água: 2 Na(s) + 2 H2O(l) -> 2 NaOH(aq) + H2(g); o desprendimento do gás hidrogênio altamente inflamável gera o borbulhamento e eventuais chamas alaranjadas características."
    ),
    (
        "Quantos períodos horizontais e quantos grupos verticais compõem oficialmente a estrutura da Tabela Periódica chancelada pela IUPAC?",
        [
            "7 períodos horizontais e 18 grupos verticais.",
            "8 períodos horizontais e 16 grupos verticais.",
            "5 períodos horizontais e 20 grupos verticais.",
            "10 períodos horizontais e 12 grupos verticais.",
            "7 períodos horizontais e 8 grupos verticais."
        ],
        "A",
        "Estrutura canônica da IUPAC: A Tabela Periódica moderna é constituída rigorosamente por 7 períodos (linhas horizontais) e 18 grupos numerados consecutivamente de 1 a 18 (colunas verticais)."
    )
]

# 20 Questões Intermediárias (q21 a q40)
intermediarias = [
    (
        "Um elemento químico fictício E possui número atômico Z = 19. A partir de sua distribuição eletrônica em camadas, determine a qual período e a qual grupo da Tabela Periódica ele pertence e qual a sua classificação geral.",
        [
            "Pertence ao 4º Período e Grupo 1 (Metais alcalinos), sendo classificado como um metal altamente reativo.",
            "Pertence ao 3º Período e Grupo 9 (Metais de transição), sendo um metal nobre e inerte.",
            "Pertence ao 4º Período e Grupo 17 (Halogênios), sendo classificado como um ametal formador de sais.",
            "Pertence ao 2º Período e Grupo 18 (Gases nobres), sendo um gás monoatômico não reativo.",
            "Pertence ao 5º Período e Grupo 2 (Metais alcalinoterrosos), sendo insolúvel em água."
        ],
        "A",
        "Localização de Z = 19 (Potássio, K): Distribuição eletrônica: K = 2, L = 8, M = 8, N = 1. Possui 4 camadas preenchidas -> 4º Período; possui 1 elétron na camada de valência N -> Grupo 1 (Metal alcalino)."
    ),
    (
        "Analise os elementos Flúor (F, Z = 9), Cloro (Cl, Z = 17) e Bromo (Br, Z = 35), todos pertencentes ao Grupo 17. Qual é a ordem DECRESCENTE correta de suas eletronegatividades e como ela se correlaciona com o tamanho atômico?",
        [
            "F > Cl > Br; o flúor é o mais eletronegativo porque tem menor raio atômico, exercendo maior atração sobre elétrons de valência.",
            "Br > Cl > F; o bromo é o mais eletronegativo por possuir maior quantidade de prótons no núcleo.",
            "Cl > F > Br; o cloro supera o flúor devido ao preenchimento completo de sua camada intermediária.",
            "F > Br > Cl; a eletronegatividade independe do raio e varia aleatoriamente na família.",
            "Todos possuem rigorosamente a mesma eletronegatividade por pertencerem ao mesmo grupo."
        ],
        "A",
        "Variação da eletronegatividade no Grupo 17: A eletronegatividade cresce de baixo para cima (Br < Cl < F). O flúor tem apenas 2 camadas contra 3 do cloro e 4 do bromo; a proximidade do núcleo com a borda eletrônica confere ao flúor a máxima força atrativa sobre elétrons de ligação."
    ),
    (
        "Considere os elementos do 3º período da Tabela Periódica: Sódio (Na, Z = 11), Magnésio (Mg, Z = 12), Silício (Si, Z = 14) e Cloro (Cl, Z = 17). Qual desses átomos apresenta o MENOR raio atômico e qual a razão física dessa contração?",
        [
            "O Cloro (Cl) possui o menor raio atômico, pois apresenta a maior carga nuclear (17 prótons) atraindo as mesmas 3 camadas eletrônicas.",
            "O Sódio (Na) possui o menor raio atômico, pois tem menos prótons e elétrons ocupando espaço.",
            "O Silício (Si) possui o menor raio atômico, por ser um semimetal que divide a tabela ao meio.",
            "O Magnésio (Mg) possui o menor raio atômico, por possuir orbitais perfeitamente simétricos.",
            "Todos possuem rigorosamente o mesmo raio atômico porque pertencem ao 3º período."
        ],
        "A",
        "Raio no 3º período: Todos possuem 3 camadas (K, L, M). O cloro tem Z = 17 prótons contra 11 do sódio; a carga nuclear efetiva maior do cloro atrai fortemente a eletrosfera para perto do núcleo, tornando o Cl o menor átomo do grupo."
    ),
    (
        "O elemento químico cálcio (Ca, Z = 20) reage com o elemento cloro (Cl, Z = 17) para formar cloreto de cálcio. Com base em suas posições na Tabela Periódica e tendências de ionização, qual é a fórmula e a natureza da ligação formada?",
        [
            "CaCl2, ligação iônica (o cálcio do Grupo 2 perde 2 elétrons formando Ca^2+ e dois cloros do Grupo 17 recebem 1 elétron cada formando Cl^-).",
            "CaCl, ligação covalente por compartilhamento simétrico de elétrons livres entre dois ametais.",
            "Ca2Cl, ligação metálica gerada por elétrons deslocalizados em solução aquosa.",
            "CaCl3, ligação de hidrogênio gerada pela polarização do solvente aquoso.",
            "Ca2Cl3, ligação dipolar instantânea entre moléculas apolares inertes."
        ],
        "A",
        "Formação de ligação iônica: O cálcio (metal alcalinoterroso, Grupo 2, baixa eletronegatividade) doa 2 elétrons atingindo a configuração de argônio: Ca^2+. O cloro (halogênio, Grupo 17, alta eletronegatividade) recebe 1 elétron: Cl^-. A neutralidade exige a proporção 1 Ca^2+ para 2 Cl^-, resultando em CaCl2."
    ),
    (
        "Por que a primeira energia de ionização (energia necessária para remover o elétron mais externo de um átomo gasoso no estado fundamental) tende a ser extraordinariamente alta nos gases nobres e muito baixa nos metais alcalinos?",
        [
            "Os gases nobres possuem configuração de octeto estável com forte atração nuclear efetiva, enquanto os metais alcalinos possuem 1 elétron periférico fracamente preso e distante do núcleo.",
            "Os gases nobres não possuem elétrons de valência para doar em temperaturas ambientes.",
            "Os metais alcalinos são formados exclusivamente por prótons que repelem os elétrons para fora.",
            "A energia de ionização independe da posição na tabela, sendo igual para todos os elementos.",
            "Os gases nobres absorvem energia da luz visível enquanto os alcalinos emitem calor estático."
        ],
        "A",
        "Energia de ionização periódica: Nos metais alcalinos, o elétron de valência (ns1) sofre blindagem dos orbitais internos e tem baixa energia de ligação (fácil ejeção); nos gases nobres (ns2 np6), a camada fechada e a atração nuclear maximizada exigem energias colossais para arrancar um elétron."
    ),
    (
        "Um estudante precisa identificar uma amostra sólida desconhecida que conduz corrente elétrica apenas quando fundida (líquida) ou dissolvida em água, mas que no estado sólido é quebradiça e isolante elétrica. Esse material é provavelmente:",
        [
            "Um composto iônico formado pela combinação de um metal com um ametal (como o cloreto de sódio, NaCl).",
            "Uma barra de metal puro como o cobre ou alumínio eletrolítico.",
            "Um bloco de plástico polimérico derivado de petróleo cru.",
            "Um cristal de grafite formado por átomos de carbono puro.",
            "Um pedaço de gelo seco formado por gás carbônico congelado."
        ],
        "A",
        "Propriedades de compostos iônicos: No estado sólido, os íons estão rigidamente aprisionados no retículo cristalino sem mobilidade de carga (isolantes); ao fundir ou dissolver em água, os íons tornam-se livres para migrar, conduzindo corrente com alta eficiência."
    ),
    (
        "Em relação aos chamados 'metais nobres' (como ouro, platina e prata), qual característica química ligada à sua posição na Tabela Periódica explica seu uso milenar em joias e contatos elétricos de computadores?",
        [
            "Apresentam baixíssima reatividade química e elevado potencial de redução, não oxidando nem sofrendo corrosão na presença de ar e umidade.",
            "Possuem densidade nula flutuando naturalmente no ar atmosférico sem sofrer atrito mecânico.",
            "Transformam-se em gases combustíveis quando aquecidos acima de cinquenta graus Celsius.",
            "São substâncias sintetizadas artificialmente em usinas de energia atômica durante a Guerra Fria.",
            "Apresentam dureza molecular inferior à do plástico permitindo serem derretidos com as mãos."
        ],
        "A",
        "Nobreza química: Situados no bloco d dos metais de transição, ouro (Au), platina (Pt) e prata (Ag) possuem potenciais de oxidação muito negativos (altos potenciais de redução padrão), resistindo tenazmente ao ataque do oxigênio e da umidade ambiente."
    ),
    (
        "O elemento oxigênio (O, Z = 8) e o elemento enxofre (S, Z = 16) pertencem ambos ao Grupo 16 (calcogênios). Apesar dessa semelhança, a água (H2O) é líquida a 25 °C, enquanto o sulfeto de hidrogênio (H2S) é um gás tóxico na mesma temperatura. Qual fenômeno explica essa discrepância?",
        [
            "A alta eletronegatividade e o diminuto raio atômico do oxigênio possibilitam a formação de intensas ligações de hidrogênio intermoleculares na água, ausentes no H2S.",
            "O enxofre possui menor massa atômica que o oxigênio, evaporando em temperaturas muito mais baixas.",
            "O oxigênio reage com o hidrogênio formando ligações metálicas que solidificam o líquido.",
            "A molécula de H2S possui geometria linear apolar enquanto a água é perfeitamente esférica.",
            "O sulfeto de hidrogênio é destruído pela luz ambiente tornando-se invisível no estado gasoso."
        ],
        "A",
        "Ligações de hidrogênio na água: O pequeno tamanho e a alta eletronegatividade do oxigênio (3,5) polarizam fortemente a ligação O-H, gerando forças intermoleculares (ligações de hidrogênio) muito mais fortes que as interações dipolo-dipolo fracas do H2S, elevando expressivamente o ponto de ebulição da água."
    ),
    (
        "Ao comparar o raio do átomo neutro de sódio (Na) com o raio de seu cátion (Na+), e o raio do átomo neutro de cloro (Cl) com o de seu ânion (Cl-), constata-se experimentalmente que:",
        [
            "O cátion Na+ é menor que o átomo neutro Na, e o ânion Cl- é maior que o átomo neutro Cl.",
            "O cátion Na+ é maior que o átomo neutro Na, e o ânion Cl- é menor que o átomo neutro Cl.",
            "Ambos os íons possuem exatamente o mesmo tamanho de seus respectivos átomos neutros.",
            "A perda ou ganho de elétrons não altera o volume da eletrosfera atômica.",
            "O cátion e o ânion formados colapsam para o tamanho exato de um nêutron isolado."
        ],
        "A",
        "Raios iônicos: Ao perder o elétron de valência, o cátion Na+ perde uma camada inteira e a carga nuclear atrai mais fortemente os elétrons restantes (raio diminui: r_cátion < r_neutro). Ao ganhar 1 elétron, o ânion Cl- sofre maior repulsão intereletrônica na mesma camada, expandindo a nuvem eletrônica (raio aumenta: r_ânion > r_neutro)."
    ),
    (
        "A descoberta dos gases nobres no final do século XIX exigiu a criação de uma coluna inteiramente nova na Tabela Periódica de Mendeleev (o chamado Grupo Zero, hoje Grupo 18). Qual propriedade desses elementos retardou seu isolamento em laboratório?",
        [
            "Por serem quimicamente inertes e incolores, não formavam minérios nem precipitavam em reações de análise qualitativa convencionais.",
            "Por possuírem massa infinita que quebrava as balanças dos químicos da época.",
            "Porque só existem na natureza sob a forma de rochas sólidas incrustadas em vulcões ativos.",
            "Porque os gases nobres se desintegram em contato com qualquer traço de luz solar visível.",
            "Porque eram proibidos de serem manipulados devido à sua extrema inflamabilidade explosiva."
        ],
        "A",
        "Inércia dos gases nobres: Sem formar compostos com outros elementos e presentes em frações minúsculas no ar atmosférico (como gases monoatômicos incolores e inodoros), hélio, argônio e neônio passaram despercebidos até o desenvolvimento de técnicas de destilação fracionada do ar líquido e espectroscopia por William Ramsay e Lord Rayleigh."
    ),
    (
        "Qual elemento químico possui configuração eletrônica terminando em 4p5? Determine seu número atômico (Z) e seu grupo e período na Tabela Periódica.",
        [
            "Z = 35 (Bromo, Br), situado no 4º Período e Grupo 17 (Halogênio).",
            "Z = 33 (Arsênio, As), situado no 4º Período e Grupo 15.",
            "Z = 36 (Criptônio, Kr), situado no 4º Período e Grupo 18.",
            "Z = 53 (Iodo, I), situado no 5º Período e Grupo 17.",
            "Z = 17 (Cloro, Cl), situado no 3º Período e Grupo 17."
        ],
        "A",
        "Distribuição eletrônica: 1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d¹⁰ 4p⁵ totaliza 2 + 2 + 6 + 2 + 6 + 2 + 10 + 5 = 35 elétrons (Z = 35, Bromo). Como a camada mais externa é n = 4 com 4s² 4p⁵ (7 elétrons de valência), situa-se no 4º período e Grupo 17."
    ),
    (
        "Por que o potássio (K, Z = 19) reage com a água de forma muito mais enérgica e explosiva do que o lítio (Li, Z = 3), se ambos pertencem à mesma família dos metais alcalinos?",
        [
            "O raio atômico do potássio é consideravelmente maior, mantendo seu elétron de valência mais distante do núcleo e com menor atração eletrostática, facilitando sua perda imediata.",
            "O potássio possui carga nuclear negativa que repele violentamente as moléculas de água.",
            "O lítio não possui elétrons em sua camada de valência sendo um elemento praticamente inerte.",
            "A densidade do potássio é dez vezes maior que a da água fazendo o metal afundar até o fundo da cuba.",
            "O lítio dissolve o oxigênio da água enquanto o potássio consome todo o hidrogênio do ar."
        ],
        "A",
        "Reatividade nos metais alcalinos: Descendo no Grupo 1 (Li < Na < K < Rb < Cs), o número de camadas aumenta (K tem 4 camadas contra 2 do Li); o aumento do raio atômico e da blindagem diminui a primeira energia de ionização, tornando a perda do elétron de valência muito mais veloz e exotérmica."
    ),
    (
        "Qual elemento químico do 2º período da Tabela Periódica apresenta 4 elétrons na camada de valência e constitui a base estrutural de toda a química orgânica e da vida na Terra?",
        [
            "Carbono (C, Z = 6).",
            "Silício (Si, Z = 14).",
            "Nitrogênio (N, Z = 7).",
            "Oxigênio (O, Z = 8).",
            "Boro (B, Z = 5)."
        ],
        "A",
        "Tetravalência do carbono: O carbono (1s² 2s² 2p²) possui 4 elétrons na camada de valência (Grupo 14, 2º período); sua capacidade ímpar de formar 4 ligações covalentes estáveis e longas cadeias moleculares sustenta a arquitetura de todas as biomoléculas orgânicas conhecidas."
    ),
    (
        "O flúor é o elemento químico mais reativo de todos os halogênios. Qual propriedade periódica quantitativa fundamenta essa extrema avidez em capturar elétrons de outras substâncias?",
        [
            "Apresenta a maior afinidade eletrônica e maior eletronegatividade combinadas ao menor raio atômico entre os elementos que necessitam de apenas 1 elétron para o octeto.",
            "Possui a menor carga nuclear de todos os elementos químicos existentes no planeta.",
            "Apresenta sete camadas de elétrons que atraem partículas positivas do ambiente.",
            "É o único elemento ametálico que se solidifica em temperaturas acima de cem graus.",
            "Possui núcleo instável que sofre fissão espontânea ao entrar em contato com o ar."
        ],
        "A",
        "Reatividade do flúor: Sendo o halogênio mais leve e menor (apenas camadas K e L), a distância entre seu núcleo com 9 prótons e a órbita externa é minúscula; ao atrair 1 elétron para completar o octeto, a liberação de energia e a força eletrostática são máximas."
    ),
    (
        "Um técnico de laboratório encontra quatro frascos sem rótulo contendo amostras dos seguintes elementos: Ferro, Enxofre, Cobre e Iodo. Para separar os metais dos ametais utilizando métodos físicos simples e não destrutivos, ele deve testar:",
        [
            "Condutibilidade elétrica no estado sólido e maleabilidade (metais conduzem e deformam sem quebrar; ametais são isolantes e quebram).",
            "A solubilidade das peças metálicas em água mineral pura gelada a zero grau.",
            "A capacidade dos materiais de mudarem de cor quando expostos à luz da Lua cheia.",
            "O cheiro desprendido pelas amostras quando mantidas em recipientes fechados.",
            "A atração gravitacional exercida por ímãs comuns sobre todas as quatro substâncias."
        ],
        "A",
        "Diferenciação física metal vs ametal: Metais (Fe e Cu) conduzem eletricidade com facilidade em estado sólido graças aos elétrons livres e apresentam ductilidade/maleabilidade; ametais (S e I) são isolantes elétricos no estado sólido e friáveis (esfarelam-se sob impacto mecânico)."
    ),
    (
        "Em relação aos metais de transição interna (as duas linhas destacadas na parte inferior da tabela), como são denominadas essas duas séries específicas?",
        [
            "Lantanídeos (iniciados após o Lantânio, no 6º período) e Actinídeos (iniciados após o Actínio, no 7º período).",
            "Halogênios pesados e Calcogênios radioativos de alta densidade.",
            "Metais alcalinos inferiores e Metais alcalinoterrosos do vácuo.",
            "Série dos gases solares e Série dos elementos voláteis primários.",
            "Bloco dos semimetais basálticos e Bloco dos ametais terrosos."
        ],
        "A",
        "Lantanídeos e Actinídeos: Séries que preenchem subníveis f internos (metais de transição interna); os lantanídeos (terras raras) são essenciais em ímãs de neodímio e lasers; os actinídeos englobam elementos pesados e radioativos como tório, urânio e plutônio."
    ),
    (
        "Qual elemento químico possui maior raio atômico: o Sódio (Na, 3º período, Grupo 1) ou o Cloro (Cl, 3º período, Grupo 17)? Justifique a resposta com base na carga nuclear efetiva.",
        [
            "O Sódio possui maior raio atômico, pois tem menor carga nuclear (11 prótons contra 17 do cloro), exercendo menor atração sobre a mesma quantidade de camadas eletrônicas.",
            "O Cloro possui maior raio atômico, pois possui maior número de elétrons e maior massa atômica.",
            "Ambos possuem o mesmo raio atômico porque pertencem ao 3º período da Tabela Periódica.",
            "O Cloro possui maior raio atômico porque os halogênios são mais pesados que os metais alcalinos.",
            "O Sódio possui menor raio atômico porque os metais perdem volume ao contato com o ar."
        ],
        "A",
        "Comparação de raios Na vs Cl: Ambos têm elétrons em 3 níveis (K, L, M). O núcleo do cloro (Z = 17) atrai a camada M com muito mais força do que o núcleo do sódio (Z = 11); essa contração eletrostática faz com que o átomo de cloro seja significativamente menor que o de sódio."
    ),
    (
        "Por que a Tabela Periódica moderna é considerada uma ferramenta preditiva fundamental para os cientistas, e não apenas um catálogo de registro estático?",
        [
            "Porque permite prever a reatividade, fórmulas de compostos, pontos de fusão e comportamentos de novos elementos antes mesmo de serem sintetizados em laboratório.",
            "Porque determina a cotação monetária de minerais preciosos nas bolsas de mercadorias internacionais.",
            "Porque impede a ocorrência de reações químicas perigosas sem a autorização prévia da IUPAC.",
            "Porque foi escrita de forma imutável sem a possibilidade de adição de novos elementos.",
            "Porque indica os locais exatos onde jazidas minerais estão enterradas na crosta terrestre."
        ],
        "A",
        "Caráter preditivo da periodicidade: A regularidade da lei periódica permite deduzir propriedades de elementos químicos e compostos inéditos com base em sua posição na malha (número de camadas e elétrons de valência), orientando o desenvolvimento de novos materiais tecnológicos."
    ),
    (
        "Considere os íons isoeletrônicos N^3-, O^2-, F^-, Na+, Mg^2+ e Al^3+, todos com 10 elétrons (configuração do neônio). Qual dessas espécies apresenta o MENOR raio iônico?",
        [
            "O cátion Al^3+, pois apresenta a maior carga nuclear positiva (13 prótons) atraindo fortemente os 10 elétrons.",
            "O ânion N^3-, pois possui menor quantidade de prótons no núcleo.",
            "O íon F^-, por ser o elemento mais eletronegativo da tabela periódica.",
            "O cátion Na+, por ser derivado de um metal alcalino hiper-reativo.",
            "Todas as espécies possuem exatamente o mesmo raio por serem isoeletrônicas."
        ],
        "A",
        "Raio em séries isoeletrônicas: Como todas possuem 10 elétrons, o tamanho depende exclusivamente do número atômico Z: N^3- (Z=7), O^2- (Z=8), F^- (Z=9), Na+ (Z=11), Mg^2+ (Z=12), Al^3+ (Z=13). O alumínio com 13 prótons atrai os 10 elétrons com a maior força coulombiana, resultando no menor raio iônico."
    ),
    (
        "O gás nobre Hélio (He, Z = 2) situa-se no Grupo 18 junto aos elementos que possuem 8 elétrons de valência (octeto). Por que o hélio é colocado nessa família com apenas 2 elétrons?",
        [
            "Porque sua única camada eletrônica (camada K, n=1) atinge a capacidade máxima de saturação com apenas 2 elétrons, conferindo-lhe estabilidade e inércia química idêntica aos demais gases nobres.",
            "Porque foi colocado nessa posição por equívoco de impressão que nunca foi corrigido pela IUPAC.",
            "Porque o hélio se transforma em neônio quando submetido a baixas temperaturas no laboratório.",
            "Porque o hélio é um ametal pesado que se comporta como um halogênio de alta reatividade.",
            "Porque o hélio reage vigorosamente com o oxigênio atmosférico gerando água oxigenada."
        ],
        "A",
        "Estabilidade de dupleto do hélio: Para n = 1, o número máximo de elétrons permitido pela mecânica quântica é 2 (orbital 1s²). Com sua camada de valência 100% preenchida, o hélio exibe inércia química completa e elevada energia de ionização, enquadrando-se perfeitamente no Grupo 18."
    )
]

# 20 Questões Difíceis (q41 a q60) com Etapa 1 e Etapa 2
dificeis = [
    (
        "Considere quatro elementos químicos genéricos designados por A, B, C e D cujas configurações eletrônicas nos estados fundamentais terminam, respectivamente, em: A: 3s1; B: 3s2; C: 3p5; D: 4s1. Analise comparativamente o raio atômico, a primeira energia de ionização e a natureza das ligações químicas resultantes entre essas espécies, determinando qual afirmação é rigorosamente exata à luz da física atômica.",
        [
            "O elemento D possui maior raio atômico que A; o elemento C possui a maior primeira energia de ionização e maior eletronegatividade; a reação entre A e C forma um composto iônico de fórmula AC com retículo cristalino estável.",
            "O elemento B possui maior raio atômico que D; o elemento A possui a maior eletronegatividade; a combinação entre B e C gera um composto gasoso apolar de fórmula BC.",
            "O elemento A possui maior primeira energia de ionização que C; o elemento D é um gás nobre inerte; a união de A e B forma uma molécula diatômica covalente.",
            "Todos os quatro elementos pertencem ao mesmo período da Tabela Periódica e possuem massas atômicas rigorosamente equivalentes.",
            "O elemento C é um metal alcalinoterroso dúctil e o elemento D é um halogênio formador de ácidos fortes."
        ],
        "A",
        "Identificação das espécies e suas posições periódicas: A (3s1 = Na, Grupo 1, 3º período); B (3s2 = Mg, Grupo 2, 3º período); C (3s² 3p⁵ = Cl, Grupo 17, 3º período); D (4s1 = K, Grupo 1, 4º período). Entre A (3 camadas) e D (4 camadas), D possui maior raio atômico por ter uma camada quântica a mais.",
        "Análise energética e de reatividade química: No 3º período, a energia de ionização cresce para a direita, atingindo valor máximo no halogênio C (Cloro), que tem forte afinidade por elétrons. O metal alcalino A (Sódio) doa facilmente 1 elétron para o halogênio C (Cloro), formando o sal iônico NaCl (AC), de altíssimo ponto de fusão."
    ),
    (
        "Um composto binário iônico de alta dureza é formado por um cátion metálico M^2+ e um ânion ametálico X^3-. Sabendo que o cátion M^2+ é isoeletrônico do gás nobre neônio (Z = 10) e que o ânion X^3- possui 10 elétrons e 7 nêutrons em seu núcleo, deduza a fórmula estequiométrica mínima desse composto, as identidades dos elementos M e X e a quantidade total de prótons presentes em uma unidade formular dessa substância.",
        [
            "A fórmula é Mg3N2 (nitreto de magnésio), M é o Magnésio (Z = 12), X é o Nitrogênio (Z = 7) e a unidade formular contém 50 prótons no total.",
            "A fórmula é Ca3P2 (fosfeto de cálcio), M é o Cálcio (Z = 20), X é o Fósforo (Z = 15) e a unidade formular contém 90 prótons no total.",
            "A fórmula é Mg2N3, M é o Manganês (Z = 25), X é o Neônio (Z = 10) e a unidade formular contém 60 prótons no total.",
            "A fórmula é Al2O3 (óxido de alumínio), M é o Alumínio (Z = 13), X é o Oxigênio (Z = 8) e a unidade formular contém 42 prótons no total.",
            "A fórmula é Na3N, M é o Sódio (Z = 11), X é o Nitrogênio (Z = 7) e a unidade formular contém 40 prótons no total."
        ],
        "A",
        "Identificação dos elementos a partir das relações nucleares e iônicas: Cátion M^2+ isoeletrônico do neônio (10 e-) significa que o átomo neutro M possui 10 + 2 = 12 elétrons, logo Z = 12 (Magnésio, Mg). Ânion X^3- com 10 elétrons significa que o átomo neutro X possui 10 - 3 = 7 elétrons, logo Z = 7 (Nitrogênio, N, com A = 7 + 7 = 14).",
        "Montagem da fórmula mínima e contagem de prótons: Para atingir a neutralidade de cargas entre Mg^2+ e N^3-, a proporção estequiométrica mínima é de 3 íons Mg^2+ para 2 íons N^3-, resultando na fórmula Mg3N2. Contagem total de prótons na unidade formular: 3 * (Z_Mg) + 2 * (Z_N) = 3 * 12 + 2 * 7 = 36 + 14 = 50 prótons."
    ),
    (
        "A eletronegatividade dos elementos na escala de Mulliken é calculada como a média aritmética entre a primeira energia de ionização (EI) e a afinidade eletrônica (AE): chi = (EI + AE) / 2. Explique com base nas forças coulombianas atômicas por que átomos com pequeno raio atômico e alta carga nuclear efetiva (como o flúor) apresentam tanto altíssima energia de ionização quanto elevadíssima afinidade eletrônica, gerando valores máximos de eletronegatividade.",
        [
            "O pequeno raio aproxima os elétrons externos do núcleo positivo; a forte atração coulombiana exige gigantesca energia para remover um elétron (alta EI) e libera grande quantidade de energia ao capturar um elétron externo no orbital 2p disponível (alta AE).",
            "O flúor possui núcleo formado exclusivamente por elétrons pesados que repelem qualquer átomo vizinho.",
            "A eletronegatividade alta decorre da baixa temperatura do flúor que congela as órbitas dos átomos reagentes.",
            "Átomos pequenos não possuem repulsão intereletrônica permitindo que infinitos elétrons entrem no núcleo.",
            "A escala de Mulliken só é válida para metais alcalinos do primeiro período da tabela periódica."
        ],
        "A",
        "Interpretação física da Primeira Energia de Ionização no flúor: Pela Lei de Coulomb (F proporcional a Z_efetivo / r²), no flúor o valor de r é mínimo (apenas camadas K e L) e Z_efetivo é alto (+7 no caroço); arrancar um elétron de valência contra essa colossal atração requer enorme trabalho energético (EI = 17,4 eV = 1681 kJ/mol).",
        "Interpretação física da Afinidade Eletrônica e síntese de Mulliken: Ao adicionar um elétron na camada L para completar o octeto (formando F^-), o elétron incidente é fortemente atraído pelo núcleo a curta distância, liberando vultosa quantidade de energia (AE = 3,4 eV = 328 kJ/mol); como ambos os termos da média de Mulliken são elevados, a eletronegatividade chi atinge o topo de toda a Tabela Periódica."
    ),
    (
        "Na análise de elementos radioativos sintéticos superpesados do 7º período da Tabela Periódica (como Tennesso, Z = 117 e Oganessônio, Z = 118), os físicos nucleares observam efeitos relativísticos que modificam o comportamento esperado das famílias. Sabendo que em átomos de elevadíssimo Z os elétrons das camadas mais internas viajam a frações apreciáveis da velocidade da luz, qual é o impacto relativístico na massa do elétron e na geometria dos orbitais s e p?",
        [
            "A massa relativística dos elétrons mais internos aumenta significativamente, provocando a contração e estabilização dos orbitais s e p1/2, alterando a reatividade esperada desses elementos superpesados.",
            "Os elétrons perdem sua carga elétrica negativa transformando-se em fótons de luz branca permanente.",
            "A velocidade extrema dos elétrons anula a gravidade do laboratório e faz a amostra levitar no vácuo.",
            "Os orbitais atômicos se expandem em dez mil vezes transformando o átomo em um bloco visível a olho nu.",
            "O núcleo atômico é forçado a girar no sentido horário invertendo o sinal dos prótons para neutro."
        ],
        "A",
        "Mecânica relativística em átomos superpesados: Pela teoria de Einstein, m = m_0 / sqrt(1 - v²/c²); com Z > 100, os elétrons 1s atingem velocidades da ordem de 0,8c; o aumento da massa inercial efetiva reduz o raio de Bohr (a_0 proporcional a 1/m), contraindo espacialmente as funções de onda com densidade no núcleo (orbitais s e p).",
        "Impacto na periodicidade química (spin-orbit coupling): A contração dos orbitais s e p blinda mais intensamente os orbitais d e f (que se expandem); no Oganessônio (Z=118), o desdobramento espin-órbita é tão pronunciado que o gás nobre pode apresentar afinidade eletrônica positiva e comportar-se como um sólido semicondutor à temperatura ambiente, desafiando a inércia típica do Grupo 18."
    ),
    (
        "Um elemento químico X possui as seguintes energias de ionização sucessivas em kJ/mol: 1ª EI = 578; 2ª EI = 1.817; 3ª EI = 2.745; 4ª EI = 11.577; 5ª EI = 14.842. A partir do salto abrupto de energia observado entre a 3ª e a 4ª ionização, deduza a quantidade de elétrons de valência do elemento, a família da Tabela Periódica a que pertence e a fórmula de seu óxido mais estável.",
        [
            "Possui 3 elétrons de valência, pertence ao Grupo 13 (Família do Boro/Alumínio) e forma o óxido X2O3.",
            "Possui 4 elétrons de valência, pertence ao Grupo 14 (Família do Carbono) e forma o óxido XO2.",
            "Possui 2 elétrons de valência, pertence ao Grupo 2 (Metais alcalinoterrosos) e forma o óxido XO.",
            "Possui 1 elétron de valência, pertence ao Grupo 1 (Metais alcalinos) e forma o óxido X2O.",
            "Possui 5 elétrons de valência, pertence ao Grupo 15 (Pnictogênios) e forma o óxido X2O5."
        ],
        "A",
        "Diagnóstico do salto quântico de ionização: As três primeiras remoções exigem energias moderadas (578, 1817 e 2745 kJ/mol), compatíveis com elétrons situados na camada de valência periférica; a 4ª energia de ionização salta drasticamente para 11.577 kJ/mol (mais de quatro vezes a 3ª EI).",
        "Identificação da família e estequiometria do óxido: O salto abrupto atesta que o 4º elétron foi extraído de uma camada interna completa fechada mais próxima do núcleo (nível de gás nobre do caroço); portanto, o átomo possui exatamente 3 elétrons de valência (Grupo 13, como o Alumínio). Na combinação com o oxigênio (O^2-), o cátion trivalente X^3+ origina o óxido anfótero estável X2O3."
    ),
    (
        "A fabricação de chips de silício para semicondutores envolve o processo de 'dopagem' com elementos vizinhos na Tabela Periódica. A introdução de traços de Fósforo (P, Grupo 15) no retículo cristalino de Silício (Si, Grupo 14) gera um semicondutor tipo n, enquanto a introdução de Boro (B, Grupo 13) gera um tipo p. Explique a física dos elétrons de valência subjacente a essa tecnologia.",
        [
            "O fósforo (5 elétrons de valência) fornece um elétron extra desemparelhado livre para condução (tipo n, portador negativo); o boro (3 elétrons de valência) deixa uma lacuna ou 'buraco' na rede de quatro ligações (tipo p, portador positivo).",
            "O fósforo transforma o silício em um metal alcalino que queima na presença de eletricidade.",
            "O boro retira todos os prótons do silício tornando o chip um supercondutor magnético.",
            "A dopagem é um processo puramente estético que altera a coloração dos processadores de computador.",
            "O fósforo e o boro anulam os elétrons do silício fazendo a corrente elétrica parar de fluir."
        ],
        "A",
        "Estrutura de bandas do silício dopado tipo n: O silício cristaliza em rede tetraédrica de diamante compartilhando 4 elétrons de valência com 4 vizinhos; o átomo de fósforo substitui o silício utilizando 4 elétrons nas ligações covalentes e deixando o 5º elétron fracamente ligado em um nível doador logo abaixo da banda de condução, promovendo portadores de carga negativos (tipo n).",
        "Mecanismo de lacunas no tipo p: O boro possui apenas 3 elétrons de valência; ao ocupar um sítio na rede cristalina, falta 1 elétron para completar as quatro ligações tetraédricas com os silícios vizinhos, criando um estado aceptor com uma vacância eletrônica (buraco ou lacuna positiva); a migração de elétrons vizinhos para essa lacuna gera condutividade mediada por portadores de carga positivos (tipo p)."
    ),
    (
        "Considere a reação endotérmica de quebra da molécula diatômica de nitrogênio: N2(g) -> 2 N(g). A entalpia de ligação é extraordinariamente elevada (Delta H = +945 kJ/mol), tornando o gás nitrogênio quase inerte à temperatura ambiente. Com base na configuração eletrônica de valência do Nitrogênio (Grupo 15, 2º período), explique por que essa molécula possui estabilidade tão extrema comparada à do oxigênio (O2, Delta H = +498 kJ/mol).",
        [
            "O nitrogênio possui 5 elétrons de valência e necessita de 3 elétrons para atingir o octeto, formando entre os dois átomos uma ligação tripla covalente extremamente forte e curta (1 ligação sigma e 2 ligações pi), enquanto o O2 forma apenas ligação dupla.",
            "O nitrogênio é um gás nobre que não realiza nenhum tipo de ligação química covalente.",
            "O oxigênio possui maior raio atômico impedindo qualquer atração entre seus átomos no estado gasoso.",
            "O nitrogênio possui núcleos atômicos de chumbo que se atraem por gravidade quântica.",
            "A molécula de N2 é instável e se quebra espontaneamente ao entrar em contato com a luz visível."
        ],
        "A",
        "Ordem de ligação e orbitais moleculares no N2: O átomo de nitrogênio (1s² 2s² 2p³) possui 3 elétrons desemparelhados em seus orbitais 2p; ao interagir com outro átomo de N, ocorre a sobreposição frontal de orbitais formando 1 ligação sigma forte e a sobreposição lateral de dois pares de orbitais p formando 2 ligações pi perpendiculares estáveis, totalizando uma ligação tripla (ordem de ligação = 3).",
        "Comparação energética com a ligação dupla do O2: A molécula de oxigênio (O2) possui 6 elétrons de valência e forma uma ligação dupla (1 sigma e 1 pi, ordem de ligação = 2 com elétrons em orbitais antiligantes pi*); a ligação tripla curta do N2 (distância internuclear de apenas 1,09 angstroms) concentra colossal densidade eletrônica entre os núcleos, demandando 945 kJ/mol para ser rompida, o que confere ao N2 o papel de gás bioprotetor inerte na atmosfera."
    ),
    (
        "Os elementos químicos Césio (Cs, Z = 55) e Flúor (F, Z = 9) situam-se em extremos diametralmente opostos na Tabela Periódica. Analise a formação do fluoreto de césio (CsF) sob a ótica do ciclo de Born-Haber, determinando qual fator termodinâmico é o principal motor para a estabilidade espontânea desse sal de elevadíssimo ponto de fusão.",
        [
            "A formidável Energia Reticular (energia de rede cristalina liberada na atração eletrostática tridimensional entre os cátions Cs+ e os ânions F-), que supera com folga a energia gasta na sublimação e ionização do césio.",
            "A atração gravitacional entre as massas dos núcleos atômicos de césio e flúor no estado sólido.",
            "A evaporação de todos os nêutrons do flúor que transforma o composto em um metal líquido.",
            "O calor solar absorvido pela amostra que impede a quebra espontânea das ligações metálicas.",
            "A repulsão magnética entre os elétrons do flúor que mantém os átomos afastados no cristal."
        ],
        "A",
        "Etapas endotérmicas do Ciclo de Born-Haber: A formação teórica dos íons gasosos isolados consome energia: sublimação do césio metálico (+76 kJ/mol), dissociação da molécula de F2 (+79 kJ/mol) e a primeira ionização do césio (+376 kJ/mol); a afinidade eletrônica do flúor devolve parte dessa energia (-328 kJ/mol), mas o balanço preliminar ainda é desfavorável.",
        "Energia reticular como estabilizadora termodinâmica: A aproximação e condensação dos íons gasosos Cs+ e F- no arranjo cristalino cúbico ordenado libera a colossal Energia Reticular de rede (cerca de -747 kJ/mol pela Lei de Coulomb integrada na constante de Madelung); essa liberação massiva de energia livre torna a entalpia de formação global altamente exotérmica (Delta H_f = -553 kJ/mol), gerando um cristal iônico de estabilidade extrema."
    ),
    (
        "A 'Regra das Diagonais' na Tabela Periódica refere-se a semelhanças químicas anômalas observadas entre certos pares de elementos situados em posições diagonais adjacentes no 2º e 3º períodos: Lítio/Magnésio, Berílio/Alumínio e Boro/Silício. Qual grandeza físico-química explica por que o Berílio (Be, Grupo 2) apresenta comportamento químico muito mais parecido com o Alumínio (Al, Grupo 13) do que com o próprio Cálcio de seu grupo?",
        [
            "A densidade de carga iônica (razão carga/raio, q/r): o pequeno cátion Be^2+ e o cátion Al^3+ possuem densidades de carga e poderes polarizantes muito semelhantes, conferindo caráter covalente aos seus compostos e anfótero aos seus hidróxidos.",
            "O fato de ambos possuírem rigorosamente o mesmo número de nêutrons e prótons em seus núcleos atômicos.",
            "A capacidade exclusiva de ambos sofrerem fusão nuclear espontânea em temperatura ambiente.",
            "O fato de o berílio ser um gás nobre e o alumínio ser um halogênio da mesma família periódica.",
            "A cor idêntica que ambos apresentam quando queimados na presença de gás metano puro."
        ],
        "A",
        "Origem da relação diagonal: Ao descer no grupo, o raio aumenta (diminuindo a densidade de carga); ao avançar para a direita no período, a carga nuclear aumenta e o raio diminui (aumentando a densidade de carga); esses dois vetores opostos cancelam-se na diagonal, resultando em potenciais iônicos (Phi = carga / raio) praticamente idênticos.",
        "Manifestação química prática do par Be/Al: Devido à alta densidade de carga, tanto Be^2+ quanto Al^3+ polarizam fortemente as nuvens eletrônicas de ânions vizinhos (Regras de Fajans); consequentemente, cloretos como BeCl2 e AlCl3 são substâncias covalentes moleculares que sublimam com facilidade, e seus hidróxidos Be(OH)2 e Al(OH)3 são anfóteros (dissolvem-se tanto em ácidos quanto em bases fortes), diferindo radicalmente dos hidróxidos fortemente alcalinos dos demais membros do Grupo 2."
    ),
    (
        "Em um laboratório forense, uma amostra mineral desconhecida é submetida a ensaios químicos e espectroscópicos para identificação: I. O elemento metálico principal forma um cátion divalente M^2+ que queima em chama conferindo intensa cor vermelha tijolo; II. Reage com água liberando gás hidrogênio; III. Situa-se no 4º período da Tabela Periódica. Identifique o elemento químico, sua família e justifique por que ele é indispensável na biologia dos vertebrados.",
        [
            "O elemento é o Cálcio (Ca, Z = 20), pertencente aos Metais Alcalinoterrosos (Grupo 2); é indispensável para a mineralização óssea na forma de hidroxiapatita, contração muscular e coagulação sanguínea.",
            "O elemento é o Ferro (Fe, Z = 26), pertencente aos Metais de Transição; é indispensável para transportar nitrogênio no sangue dos peixes.",
            "O elemento é o Sódio (Na, Z = 11), pertencente aos Metais Alcalinos; é utilizado apenas para salgar alimentos sem função biológica no organismo.",
            "O elemento é o Potássio (K, Z = 19), pertencente aos Metais Alcalinos; atua exclusivamente na formação dos dentes de leite de mamíferos.",
            "O elemento é o Estrôncio (Sr, Z = 38), pertencente aos Halogênios; é tóxico e impede a circulação de oxigênio no cérebro."
        ],
        "A",
        "Dedução sistemática a partir das propriedades químicas: Cátion divalente M^2+ no 4º período com elétrons terminando em 4s² aponta inequivocamente para o Cálcio (Z = 20, Grupo 2, metais alcalinoterrosos). O ensaio de chama com cloreto de cálcio produz a clássica coloração vermelho-tijolo pela emissão quântica dos elétrons excitados.",
        "Integração bioquímica do cálcio: O cálcio é o mineral mais abundante no corpo humano (~1 kg em um adulto); cerca de 99% está estocado no tecido ósseo como fosfato de cálcio cristalino [Ca10(PO4)6(OH)2 - hidroxiapatita]; o 1% restante circula na forma de íon livre Ca^2+ no plasma, atuando como segundo mensageiro intracelular vital para o acoplamento excitação-contração nos sarcômeros musculares e na cascata enzimática da trombina para coagulação sanguínea."
    ),
    (
        "A primeira energia de afinidade eletrônica do oxigênio é exotérmica (O(g) + e^- -> O^-(g), Delta H = -141 kJ/mol), porém a segunda afinidade eletrônica para formar o íon óxido é fortemente endotérmica (O^-(g) + e^- -> O^2-(g), Delta H = +744 kJ/mol). Por que, apesar dessa barreira energética positiva desfavorável, a imensa maioria dos óxidos metálicos sólidos (como CaO e Na2O) contém o íon O^2- estável em vez do íon O^-?",
        [
            "Porque a energia reticular liberada quando o ânion bivalente O^2- se empacota com cátions no retículo cristalino é quadruplicada (U proporcional a q1 * q2), superando com folga o custo energético da segunda adição eletrônica.",
            "Porque o oxigênio perde seus prótons no estado sólido tornando a reação exotérmica de forma artificial.",
            "Porque os metais aquecem o oxigênio fazendo a barreira de energia se transformar em frio absoluto.",
            "Porque o íon O^- evapora para fora da Terra devido à força da rotação planetária.",
            "Porque a Lei de Lavoisier proíbe a existência de íons monovalentes no estado gasoso."
        ],
        "A",
        "Análise eletrostática da segunda afinidade eletrônica: Adicionar um elétron a um átomo neutro de oxigênio é energeticamente favorável pela atração nuclear; porém, forçar um segundo elétron a entrar em um ânion O^- já negativo exige vencer fortíssima repulsão coulombiana elétron-elétron, tornando o processo endotérmico em fase gasosa isolada (+744 kJ/mol).",
        "Compensação pela Energia Reticular de Madelung: Pela Lei de Coulomb, a energia de rede de um cristal iônico depende do produto das cargas iônicas (U proporcional a |q_+ * q_-|); ao utilizar O^2- em vez de O^-, a atração com cátions Ca^2+ envolve cargas (+2) * (-2) = -4, liberando uma energia reticular quatro vezes superior à que seria obtida com O^-; essa colossal liberação de energia no retículo sólido compensa com ampla sobra o custo da ionização gasosa, conferindo estabilidade termodinâmica absoluta aos óxidos comuns."
    ),
    (
        "Dois frascos contêm gases nobres puros: Frasco A contém Hélio (He) e Frasco B contém Xenônio (Xe). Embora ambos possuam camadas completas, químicos conseguiram em 1962 sintetizar compostos estáveis de xenônio (como o tetrafluoreto de xenônio, XeF4), mas jamais conseguiram sintetizar compostos estáveis de hélio. Qual é o fundamento físico e periódico dessa reatividade excepcional do xenônio?",
        [
            "O xenônio possui raio atômico muito grande (5 camadas) e orbitais 5d vazios de baixa energia acessíveis; seus elétrons de valência estão fracamente presos pelo núcleo blindado, permitindo que o flúor (hiper-eletronegativo) promova a expansão do octeto.",
            "O xenônio possui carga nuclear negativa que atrai metais pesados em temperaturas criogênicas.",
            "O hélio é um metal radioativo que sofre desintegração quando exposto a ametais.",
            "O xenônio possui elétrons em número ímpar que violam a regra de Hund e a regra do octeto.",
            "O flúor destrói o núcleo atômico do xenônio fundindo os dois elementos em uma nova substância simples."
        ],
        "A",
        "Barreira intransponível do hélio: O hélio possui o menor raio atômico da tabela e a maior primeira energia de ionização de todos os elementos (24,6 eV); nenhum elemento químico conhecido possui eletronegatividade suficiente para atrair ou compartilhar elétrons com o He no estado fundamental.",
        "Hipervalência do xenônio (Neil Bartlett, 1962): No xenônio (5s² 5p⁶), a distância nuclear e a blindagem de 54 elétrons reduzem a energia de ionização para apenas 12,1 eV (valor comparável ao da molécula de O2); a presença de orbitais 5d vazios de energia acessível permite a hibridização sp³d² com emparelhamento de ligantes com extrema eletronegatividade (como Flúor e Oxigênio), formando compostos estáveis como XeF2, XeF4 e XeO3."
    ),
    (
        "Um sal desconhecido foi aquecido em tubo de ensaio sob bico de Bunsen, ocorrendo decomposição térmica com liberação de um gás incolor que reacende uma ponta de fósforo em brasa (comburente O2) e deixando um resíduo sólido branco que, em ensaio de chama, produz intensa coloração lilás/violeta. Identifique o sal precursor e a explicação atômica da cor observada na chama.",
        [
            "Nitrato de potássio (KNO3); a cor lilás decorre do salto quântico e desexcitação de elétrons do cátion K+ emitindo fótons na faixa do violeta/azul do espectro visível.",
            "Cloreto de sódio (NaCl); a cor lilás é causada pela queima do cloro gasoso tóxico.",
            "Sulfato de cobre (CuSO4); a cor lilás decorre da sublimação de cristais de cobre no estado sólido.",
            "Carbonato de cálcio (CaCO3); a cor lilás é uma ilusão de óptica provocada pela fumaça branca do giz.",
            "Nitrato de bário (Ba(NO3)2); a cor lilás prova que o bário não possui elétrons de valência livres."
        ],
        "A",
        "Reconhecimento das evidências analíticas: O teste da brasa incandescente que reacende comprova a liberação de oxigênio gasoso puro (O2), reação típica da decomposição térmica de nitratos alcalinos: 2 KNO3(s) -> 2 KNO2(s) + O2(g).",
        "Física do espectro de emissão do potássio: O sal residual sólido contém o cátion potássio (K+); a energia térmica da chama excita elétrons periféricos para subníveis superiores; no retorno espontâneo para níveis de menor energia, a emissão radiativa ocorre em comprimentos de onda de 404 nm e 766 nm, cuja síntese visual aos olhos humanos resulta na coloração violeta/lilás característica dos compostos de potássio."
    ),
    (
        "A eletronegatividade do Hidrogênio (2,2) é intermediária, situando-se entre os metais e os ametais mais fortes. Ao reagir com o sódio metálico forma o hidreto de sódio (NaH), e ao reagir com o cloro forma o cloreto de hidrogênio (HCl). Determine o número de oxidação (Nox) do hidrogênio em cada um desses compostos e a natureza de sua interação.",
        [
            "Em NaH o hidrogênio atua como ânion hidreto (Nox = -1, composto iônico); em HCl o hidrogênio atua com caráter positivo (Nox = +1, composto covalente polar).",
            "Em ambos os compostos o hidrogênio possui rigorosamente o mesmo Nox = +1 e ligação exclusivamente covalente.",
            "Em NaH o hidrogênio possui Nox = +2 e em HCl possui Nox = -2 por ser um gás inerte.",
            "No hidreto de sódio a ligação é metálica e no cloreto de hidrogênio o hidrogênio evapora como plasma.",
            "O hidrogênio atua como cátion em NaH com Nox = +1 e como ânion livre em HCl com Nox = -1."
        ],
        "A",
        "Comportamento anfótero redox do hidrogênio frente a metais: O sódio (metais alcalinos, Grupo 1) possui eletronegatividade baixíssima (0,9); frente a ele, o hidrogênio (2,2) é mais eletronegativo, atraindo completamente o elétron de valência do sódio para formar o ânion hidreto H^- (composto iônico cristalino Na^+ H^- com Nox do H = -1).",
        "Comportamento frente a ametais eletronegativos: O cloro (Grupo 17) possui eletronegatividade muito superior (3,0); frente a ele, o par de elétrons compartilhado na ligação covalente é atraído para a proximidade do cloro (densidade de carga delta-), deixando o hidrogênio com carga parcial positiva delta+, correspondendo formalmente ao Nox = +1 na molécula polar gasosa de HCl."
    ),
    (
        "Analise a variação do caráter ácido/básico dos óxidos formados pelos elementos do 3º período da Tabela Periódica em água: Na2O (fortemente básico), Al2O3 (anfótero) e SO3 (fortemente ácido). Qual é o fundamento periódico subjacente a essa transição de propriedades ao longo do período?",
        [
            "A transição gradual do caráter metálico (baixa eletronegatividade, formação de ligações iônicas com liberação de íons OH-) para o caráter ametálico (alta eletronegatividade, formação de ligações covalentes polares com liberação de íons H+).",
            "O aumento da temperatura interna dos átomos que quebra as moléculas de água ao meio.",
            "A redução da quantidade de oxigênio presente na atmosfera terrestre durante a dissolução.",
            "O fato de o sódio ser um elemento sintético e o enxofre ser um elemento de origem vulcânica.",
            "A interferência do campo magnético da Terra que polariza as soluções em sentidos opostos."
        ],
        "A",
        "Óxidos básicos de metais alcalinos: O sódio tem baixa eletronegatividade e raio grande; a ligação Na-O em Na2O é tipicamente iônica; o íon óxido livre (O^2-) reage avidamente com a água retirando prótons: O^2- + H2O -> 2 OH^-, gerando solução altamente alcalina de NaOH.",
        "Óxidos anfóteros e ácidos de ametais: No Al2O3, o potencial iônico intermediário do Al^3+ gera caráter covalente parcial, comportando-se como base frente a ácidos fortes e como ácido frente a bases fortes (anfoterismo); no SO3, a altíssima eletronegatividade do enxofre (Z=16) e seu alto estado de oxidação (+6) atraem fortemente os elétrons, polarizando a molécula de modo que, ao reagir com água, forma o ácido sulfúrico (SO3 + H2O -> H2SO4 -> 2 H+ + SO4^2-), liberando íons H+ e conferindo acidez extrema."
    ),
    (
        "A abundância cósmica dos elementos químicos (nucleossíntese estelar) mostra que o Hélio e o Hidrogênio compõem mais de 98% da matéria bariônica do Universo, seguidos por Oxigênio e Carbono, enquanto elementos pesados como Ouro e Platina são extremamente raros. Como a evolução estelar nas estrelas explica essa distribuição da Tabela Periódica?",
        [
            "Elementos leves (H e He) originaram-se na nucleossíntese primordial do Big Bang; elementos até o Ferro são forjados por fusão nuclear termonuclear no coração de estrelas massivas; elementos mais pesados que o ferro exigem eventos cataclísmicos como supernovas e colisão de estrelas de nêutrons (processo r).",
            "Elementos pesados foram destruídos pelo resfriamento cósmico após a formação da Terra.",
            "O hidrogênio e o hélio foram sintetizados nos oceanos da Terra antes da formação do Sol.",
            "O ferro é o único elemento químico que não possui estabilidade nuclear no Universo.",
            "A Tabela Periódica cósmica não possui nenhuma relação com reações nucleares de estrelas."
        ],
        "A",
        "Nucleossíntese primordial e estelar ordinária: O Big Bang forjou praticamente apenas núcleos de Hidrogênio (^1H), Hélio (^4He) e traços de Lítio; durante bilhões de anos, as estrelas queimam hidrogênio pela cadeia próton-próton e ciclo CNO, gerando hélio; ao esgotarem o combustível, estrelas gigantes fundem hélio em carbono (processo triplo-alfa), oxigênio, neônio, silício até atingirem o núcleo de Ferro-56, que possui a máxima energia de ligação por nucleon de toda a física nuclear.",
        "A barreira do ferro e a captura rápida de nêutrons (processo r): A fusão além do ferro é endotérmica (consome energia em vez de liberar), interrompendo a sustentação termonuclear da estrela e deflagrando o colapso gravitacional catastrófico; a síntese de elementos trans-ferro (como ouro, platina, chumbo e urânio) requer fluxos colossais de nêutrons livres que só ocorrem durante explosões de supernovas ou colisões violentas de estrelas de nêutrons (quilonovas), justificando sua extrema escassez cósmica e alto valor comercial na crosta terrestre."
    ),
    (
        "Um estudante de química analisa quatro substâncias cristalinas brancas e anota os seguintes pontos de fusão (PF): Substância I: PF = 801 °C; Substância II: PF = 1.414 °C; Substância III: PF = -101 °C; Substância IV: PF = 186 °C. Associe corretamente esses pontos de fusão aos seguintes compostos: Silício metálico de rede covalente (Si), Cloreto de sódio (NaCl), Açúcar sacarose (C12H22O11) e Cloro molecular (Cl2).",
        [
            "Substância I: NaCl (rede iônica); Substância II: Si (rede covalente atômica macromolecular); Substância III: Cl2 (molecular apolar volátil); Substância IV: Sacarose (molecular polar com ligações de hidrogênio).",
            "Substância I: Cl2; Substância II: Sacarose; Substância III: NaCl; Substância IV: Si.",
            "Substância I: Si; Substância II: NaCl; Substância III: Sacarose; Substância IV: Cl2.",
            "Substância I: Sacarose; Substância II: Cl2; Substância III: Si; Substância IV: NaCl.",
            "Todas as quatro substâncias fundem no mesmo intervalo por serem compostos inorgânicos."
        ],
        "A",
        "Relação entre tipo de ligação química e energia de coesão reticular: Redes covalentes atômicas gigantes (como o Silício puro, similar ao diamante) exigem o rompimento de milhões de ligações covalentes direcionais fortes para fundir, apresentando altíssimo ponto de fusão (Si = 1.414 °C, Substância II). Redes iônicas (NaCl) demandam quebrar atrações eletrostáticas multidirecionais de alta energia (PF = 801 °C, Substância I).",
        "Interações intermoleculares em cristais moleculares: Cristais moleculares mantêm-se unidos apenas por forças intermoleculares secundárias fracas; na sacarose molecular orgânica, a multiplicidade de grupos hidroxila (-OH) forma pontes de hidrogênio densas, exigindo aquecimento moderado antes de fundir e caramelizar (PF = 186 °C, Substância IV); o cloro molecular (Cl2) forma moléculas apolares unidas unicamente por fracas forças de dispersão de London, sendo um gás à temperatura ambiente que só se solidifica em temperaturas criogênicas (PF = -101 °C, Substância III)."
    ),
    (
        "A regra de Slater permite calcular numericamente a constante de blindagem (S) e a Carga Nuclear Efetiva (Z_efetivo = Z - S) experimentada por um elétron periférico. Sabendo que os elétrons das camadas mais internas exercem efeito de blindagem parcial sobre a carga positiva do núcleo, explique por que, ao descer em um mesmo grupo da Tabela Periódica, o aumento no número de prótons NÃO compensa a expansão do raio atômico.",
        [
            "Porque os elétrons adicionados ocupam novas camadas quânticas com número quântico principal (n) maior, com funções de onda com nós radiais mais distantes e densidade eletrônica mais periférica, blindados pelas camadas fechadas subjacentes.",
            "Porque os prótons adicionados no núcleo perdem a carga elétrica positiva por decaimento radioativo.",
            "Porque a gravidade do átomo se anula quando o número atômico ultrapassa vinte unidades.",
            "Porque os elétrons periféricos passam a girar no sentido contrário repelindo a luz visível.",
            "Porque o raio atômico diminui à medida que o número de camadas aumenta em qualquer família."
        ],
        "A",
        "Mecânica quântica da distância média radial: Pela equação de Schrödinger, o raio médio de um orbital atômico cresce aproximadamente proporcional a n² / Z_efetivo; ao descer no grupo (ex: de Li para Cs), o número quântico principal salta de n=2 para n=6; o termo n² cresce de 4 para 36 (fator 9), expandindo dramaticamente a distância do elétron mais externo em relação ao núcleo.",
        "Eficácia da blindagem de caroço (Slater): Embora Z aumente (de 3 para 55), cada camada eletrônica interna intermediária completamente preenchida atua como uma barreira eletrostática esférica de blindagem (S cresce quase na mesma proporção que Z); como consequência, a Carga Nuclear Efetiva Z_efetivo experimentada pelo elétron de valência permanece aproximadamente constante em torno de +1 a +2, permitindo que o efeito geométrico das novas camadas domine e expanda o raio atômico."
    ),
    (
        "Considere o teste pirotécnico clássico de identificação mineral por ensaio de chama. Se uma amostra sólida desconhecida contiver simultaneamente íons Sódio (Na+) e Potássio (K+), a observação visual direta da chama revela apenas uma cor amarelo-ouro brilhante e ofuscante, ocultando a cor violeta característica do potássio. Qual dispositivo óptico de laboratório os químicos utilizam para filtrar a luz do sódio e visualizar a chama do potássio?",
        [
            "Um vidro de cobalto azul, que absorve seletivamente o comprimento de onda amarelo brilhante emitido pelo sódio (dupleto de 589 nm), permitindo a transmissão da radiação azul/violeta característica do potássio.",
            "Uma lente de aumento transparente comum que amplia a velocidade dos elétrons na chama.",
            "Um prisma de plástico fosco que transforma toda a luz visível em radiação infravermelha.",
            "Um espelho côncavo de prata polida que reflete exclusivamente os núcleos de nêutrons.",
            "Uma folha de papel vegetal preto que bloqueia todas as cores de temperatura inferior a mil graus."
        ],
        "A",
        "Fundamento espectral do dupleto de emissão do sódio: O sódio possui emissão atômica de altíssima intensidade radiativa em 589,0 nm e 589,6 nm (transições 3p -> 3s); o olho humano possui sensibilidade máxima nessa faixa do amarelo, fazendo com que até traços mínimos de contaminação por sódio ofusquem as emissões mais discretas de outros cátions.",
        "Princípio óptico do vidro de cobalto: O vidro dopado com óxido de cobalto possui uma banda de absorção larga e intensa centrada exatamente na região do espectro visível entre 550 nm e 620 nm (amarelo), ao mesmo tempo em que apresenta alta transmitância na faixa espectral abaixo de 450 nm (azul/violeta) e acima de 700 nm (vermelho escuro); ao interpor o vidro de cobalto entre a chama e os olhos do observador, a intensa luz amarela do sódio é totalmente extinta por absorção, permitindo enxergar com nitidez a radiação violeta emitida pelos elétrons excitados do potássio."
    ),
    (
        "Um elemento químico X do 3º período da Tabela Periódica forma com o cloro um composto de fórmula XCl3. O mesmo elemento forma com o oxigênio um óxido anfótero de fórmula X2O3 que é a matéria-prima industrial para a obtenção de um metal leve e resistente utilizado na fuselagem de aviões e em latas de refrigerante. A partir do processo Hall-Héroult de eletrólise ígnea desse óxido, identifique o elemento X e calcule quantos mols de elétrons são necessários para produzir 2 mols desse metal puro a partir de seus cátions.",
        [
            "O elemento X é o Alumínio (Al, Z = 13); são necessários exatamente 6 mols de elétrons (pois cada mol de Al^3+ consome 3 mols de elétrons: 2 * 3 = 6 mols de elétrons).",
            "O elemento X é o Ferro (Fe, Z = 26); são necessários 4 mols de elétrons para a redução.",
            "O elemento X é o Magnésio (Mg, Z = 12); são necessários 2 mols de elétrons para a redução.",
            "O elemento X é o Silício (Si, Z = 14); são necessários 8 mols de elétrons para a redução.",
            "O elemento X é o Titânio (Ti, Z = 22); são necessários 12 mols de elétrons para a redução."
        ],
        "A",
        "Identificação do elemento Alumínio e sua posição: No 3º período, o elemento que forma tricloreto XCl3 e sesquióxido X2O3 é o Alumínio (Z = 13, Grupo 13, distribuição 2, 8, 3). Seu minério principal é a bauxita (Al2O3 hidratado), de onde se extrai a alumina purificada.",
        "Cálculo estequiométrico da semi-reação de redução catódica: No processo industrial Hall-Héroult, a alumina é dissolvida em criolita fundida (Na3AlF6) a cerca de 950 °C; no cátodo da cuba eletrolítica, os cátions alumínio sofrem redução: Al^3+ + 3 e^- -> Al(l). A proporção estequiométrica de Faraday é de 3 mols de elétrons consumidos para cada 1 mol de alumínio metálico líquido produzido. Para produzir 2 mols de Al puro: n_elétrons = 2 mols * 3 = 6 mols de elétrons (correspondentes a 6 Faradays de carga elétrica)."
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
        'ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-03-tabela-periodica-elementos-quimicos/ebooks/ef09ci03.md"',
        'total_exercicios: 60',
        'distribuicao: "20 básicos, 20 intermediários, 20 difíceis"',
        'nivel_dificuldade: "Gradual (Básico ao Difícil)"',
        'tempo_estimado_resolucao: "120 minutos"',
        'status_de_revisao: "Homologado"',
        'palavras_chave:',
        '  - "Tabela Periódica"',
        '  - "elementos químicos"',
        '  - "número atômico"',
        '  - "períodos e famílias"',
        '  - "metais e ametais"',
        '  - "gases nobres"',
        '  - "propriedades periódicas"',
        'fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), Atkins, Brown e IUPAC"',
        "---\n",
        f"# Lista de Exercícios: A Tabela Periódica dos Elementos Químicos\n",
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
    linhas.append("- IUPAC. International Union of Pure and Applied Chemistry. Periodic Table of the Elements. Research Triangle Park: IUPAC, 2022.")
    linhas.append("- KOTZ, John C.; TREICHEL, Paul M.; TOWNSEND, John R. Química Geral e Reações Químicas. 9. ed. São Paulo: Cengage Learning, 2015. v. 1.\n")
    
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

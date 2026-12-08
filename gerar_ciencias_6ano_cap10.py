import os
import subprocess
import random

def create_cap10_questions():
    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('unidade_temática: "Terra e Universo"')
    lines.append('objeto_de_conhecimento: "Camadas da Terra (crosta, manto, núcleo) e estratificação atmosférica"')
    lines.append('habilidades: "EF06CI11"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-10-estrutura-interna-terra-atmosfera/ebooks/ef06ci11.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    lines.append('tempo_estimado_resolucao: "120 minutos"')
    lines.append('status_de_revisao: "Homologado"')
    lines.append('palavras_chave: ["Estrutura da Terra", "Crosta", "Manto", "Núcleo", "Litosfera", "Astenosfera", "Troposfera", "Estratofosfera", "Mesosfera", "Termosfera", "Sismologia"]')
    lines.append('fonte_bibliografica: "Teixeira et al. (2009), Press et al. (2006), Tarbuck et al. (2012), Lutgens & Tarbuck (2014), Brasil/MEC - BNCC (2018)"')
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios Homologada: Camadas da Terra e Estratificação Atmosférica")
    lines.append("")
    lines.append("## Nível Básico (Questões 01-20)")
    lines.append("")

    basicas = [
        (
            "O planeta Terra possui uma estrutura interna estratificada em camadas concêntricas. Qual é o nome da camada rochosa sólida mais externa, onde habitam os seres vivos e se formam os solos?",
            [
                "Crosta terrestre (ou litosfera superficial).",
                "Manto astenosférico profundo.",
                "Núcleo externo líquido.",
                "Mesosfera interna sólida.",
                "Troposfera gasosa inferior."
            ],
            "A",
            "A crosta terrestre é a camada sólida superficial rochosa e mais delgada do planeta, compreendendo os continentes e as bacias oceânicas onde se desenvolve a biosfera."
        ),
        (
            "Qual camada geológica ocupa a maior parte do volume interno do globo terrestre (cerca de 84% do volume planetário), situada logo abaixo da crosta e acima do núcleo?",
            [
                "Manto terrestre.",
                "Crosta continental.",
                "Núcleo interno metálico.",
                "Estratopausa intermediária.",
                "Câmara magmática superficial."
            ],
            "A",
            "O manto terrestre é a volumosa camada intermediária que se estende da base da crosta até 2.900 km de profundidade, perfazendo cerca de 84% do volume e 67% da massa da Terra."
        ),
        (
            "O núcleo da Terra é composto predominantemente por uma liga metálica de dois elementos químicos densos. Quais são esses dois elementos principais?",
            [
                "Ferro e Níquel.",
                "Silício e Alumínio.",
                "Cálcio e Fósforo.",
                "Oxigênio e Nitrogênio.",
                "Hélio e Hidrogênio."
            ],
            "A",
            "O núcleo terrestre (antigamente chamado de NIFE) é composto por aproximadamente 85% a 90% de ferro e 10% de níquel metálicos, concentrados pela diferenciação gravitacional no início do planeta."
        ),
        (
            "Em relação ao estado físico da matéria, em qual estado se encontra o núcleo externo da Terra, responsável pela geração do campo magnético planetário?",
            [
                "Estado líquido (fluido metálico em fusão).",
                "Estado sólido cristalino puro.",
                "Estado gasoso pressurizado.",
                "Estado de vapor superaquecido.",
                "Estado gelatinoso orgânico."
            ],
            "A",
            "O núcleo externo encontra-se em estado estritamente líquido entre 2.900 e 5.150 km de profundidade, gerando correntes de convecção de ferro fundido que alimentam o geodínamo."
        ),
        (
            "Apesar de atingir temperaturas superiores a 6000 graus Celsius, comparáveis à superfície solar, o núcleo interno da Terra encontra-se em estado sólido devido:",
            [
                "À pressão esmagadora extrema que força os átomos metálicos a se unirem em uma rede rígida.",
                "Ao frio congelante que penetra do espaço sideral pelos polos da Terra.",
                "À ausência total de ferro metálico em sua composição química.",
                "À presença de grandes blocos de gelo subterrâneo não fundido.",
                "À passagem de correntes elétricas que resfriam o centro da Terra a zero absoluto."
            ],
            "A",
            "A pressão confinante no centro do planeta é colossal (mais de 3,6 milhões de atmosferas), elevando o ponto de fusão do ferro acima da temperatura local e mantendo o núcleo interno em estado sólido."
        ),
        (
            "A crosta terrestre apresenta duas porções com espessuras e composições distintas. Como se denomina a crosta que forma o assoalho dos oceanos, composta predominantemente por rochas basálticas?",
            [
                "Crosta oceânica.",
                "Crosta continental.",
                "Astenosfera magmática.",
                "Plataforma granítica.",
                "Núcleo superficial."
            ],
            "A",
            "A crosta oceânica é mais fina (5 a 10 km de espessura) e mais densa que a continental, sendo formada por rochas vulcânicas máficas, essencialmente basalto e gabro (camada SIMA)."
        ),
        (
            "Qual camada da atmosfera terrestre está em contato direto com a superfície do planeta e abriga praticamente todos os fenômenos meteorológicos como chuvas, ventos e nuvens?",
            [
                "Troposfera.",
                "Estratofosfera.",
                "Mesosfera.",
                "Termosfera.",
                "Exosfera."
            ],
            "A",
            "A troposfera estende-se do solo até cerca de 12 a 15 km de altitude e contém a maior parte do vapor d'água e da massa de ar, sendo o cenário onde ocorre a dinâmica climática diária."
        ),
        (
            "A camada de ozônio desempenha um papel ecológico insubstituível para a manutenção da vida terrestre. Em qual camada da atmosfera situa-se a camada de ozônio?",
            [
                "Estratofosfera.",
                "Troposfera.",
                "Mesosfera.",
                "Termosfera.",
                "Exosfera."
            ],
            "A",
            "A camada de ozônio localiza-se na estratosfera, entre 20 e 35 km de altitude, onde absorve a maior parte da radiação ultravioleta nociva (UVB e UVC) emitida pelo Sol."
        ),
        (
            "Qual é a função biológica primordial exercida pela camada de ozônio na atmosfera terrestre?",
            [
                "Absorver e filtrar a perigosa radiação solar ultravioleta nociva à saúde dos seres vivos.",
                "Produzir vapor d'água para irrigar lavouras por meio de tempestades tropicais.",
                "Impedir que os aviões caiam por falta de oxigênio gasoso na queima de combustível.",
                "Prender o gás oxigênio dentro do manto rochoso para alimentar os vulcões.",
                "Gerar ventos fortes para movimentar os moinhos de energia eólica no litoral."
            ],
            "A",
            "O ozônio estratosférico absorve fótons ultravioleta de alta energia emitidos pelo Sol, protegendo o DNA das células vivas contra mutações prejudiciais e câncer de pele."
        ),
        (
            "Ao subir uma montanha muito alta na troposfera, o que acontece tipicamente com a temperatura do ar e com a pressão atmosférica à medida que a altitude aumenta?",
            [
                "A temperatura diminui e a pressão atmosférica também diminui.",
                "A temperatura aumenta e a pressão atmosférica diminui.",
                "A temperatura e a pressão atmosférica aumentam juntas exponencialmente.",
                "A temperatura permanece constante em 100 graus e a pressão duplica.",
                "A pressão torna-se infinita enquanto a temperatura cai ao zero absoluto."
            ],
            "A",
            "Na troposfera, a coluna de ar sobre o observador diminui com a subida, reduzindo a pressão atmosférica, e o afastamento do solo aquecido pelo Sol faz a temperatura cair cerca de 6,5 °C a cada quilômetro."
        ),
        (
            "Qual camada da atmosfera terrestre é caracterizada por registrar as temperaturas mais baixas de todo o envoltório gasoso do planeta (podendo atingir cerca de 90 a 100 graus Celsius negativos)?",
            [
                "Mesosfera.",
                "Troposfera.",
                "Estratofosfera.",
                "Termosfera.",
                "Exosfera."
            ],
            "A",
            "A mesosfera, situada entre 50 e 85 km de altitude, é a camada mais fria da atmosfera terrestre, pois não possui vapor d'água nem ozônio em concentrações capazes de reter calor."
        ),
        (
            "O fenômeno luminoso popularmente conhecido como 'estrela cadente' corresponde a fragmentos rochosos do espaço que se incendeiam ao entrar na atmosfera. Em qual camada ocorre a queima da imensa maioria desses meteoroides?",
            [
                "Mesosfera.",
                "Troposfera.",
                "Crosta continental.",
                "Manto astenosférico.",
                "Núcleo interno."
            ],
            "A",
            "Na mesosfera, os meteoroides colidem com moléculas de ar rarefeito em altíssima velocidade, gerando intensa fricção e compressão térmica que os incinera, criando os rastros luminosos dos meteoros."
        ),
        (
            "Em qual camada da atmosfera ocorrem as deslumbrantes Auroras Polares (Boreal no Norte e Austral no Sul) e orbita a Estação Espacial Internacional (ISS)?",
            [
                "Termosfera.",
                "Troposfera.",
                "Estratofosfera.",
                "Mesosfera profunda.",
                "Litosfera continental."
            ],
            "A",
            "A termosfera (85 a 600 km) abriga a ionosfera onde partículas eletrizadas do vento solar canalizadas pelo campo magnético colidem com gases atmosféricos, produzindo as auroras boreais e austrais."
        ),
        (
            "A fronteira mais externa e rarefeita da atmosfera, que se dissipa gradativamente no vácuo do espaço interplanetário e onde orbitam satélites de telecomunicações, é a:",
            [
                "Exosfera.",
                "Troposfera.",
                "Mesosfera.",
                "Litosfera.",
                "Endosfera."
            ],
            "A",
            "A exosfera situa-se acima de cerca de 600 km de altitude, onde gases levíssimos como hidrogênio e hélio encontram-se extremamente dispersos e podem escapar para o espaço sideral."
        ),
        (
            "Como os cientistas e geofísicos conseguem conhecer a composição e o estado físico das camadas profundas da Terra, já que a perfuração mais profunda da história atingiu apenas cerca de 12 km?",
            [
                "Pelo estudo indireto da propagação das ondas sísmicas geradas por terremotos.",
                "Por viagens tripuladas ao centro da Terra realizadas em submarinos subterrâneos.",
                "Pela observação direta do magma através de microscópios ópticos espaciais.",
                "Por raios X lançados por satélites artificiais que atravessam todo o planeta de lado a lado.",
                "Pela coleta de amostras do núcleo trazidas à superfície por formigas cortadeiras."
            ],
            "A",
            "A sismologia analisa a velocidade, refração e bloqueio de ondas sísmicas (P e S) geradas por sismos naturais, permitindo mapear tomograficamente todas as camadas internas do planeta."
        ),
        (
            "A zona plástica do manto superior situada logo abaixo da litosfera rígida, onde rochas semiderretidas movimentam-se em lentas correntes de convecção, denomina-se:",
            [
                "Astenosfera.",
                "Estratofosfera.",
                "Núcleo interno.",
                "Crosta oceânica rígida.",
                "Descontinuidade de Lehmann."
            ],
            "A",
            "A astenosfera é a porção dúctil e termicamente móvel do manto superior (entre 100 e 400 km) cujas correntes convectivas arrastam as placas tectônicas sobrepostas."
        ),
        (
            "O campo magnético da Terra (magnetosfera) funciona como um verdadeiro escudo protetor para o planeta. Qual é o principal perigo espacial do qual o campo magnético nos protege?",
            [
                "Do vento solar e radiações cósmicas ionizantes letais provenientes do espaço.",
                "Da queda de luz solar visível, impedindo que os oceanos congelem no verão.",
                "Do oxigênio do espaço que poderia sufocar as plantas e animais terrestres.",
                "Do choque mecânico diário da Lua contra a crosta continental.",
                "Da atração gravitacional do Sol, impedindo que a Terra caia dentro dele."
            ],
            "A",
            "O campo magnético terrestre desvia o fluxo contínuo de partículas carregadas de alta energia emitidas pelo Sol (vento solar), impedindo que elas destruam a atmosfera e esterilizem a biosfera."
        ),
        (
            "A linha de fronteira sísmica que separa a crosta terrestre do manto superior subjacente é denominada:",
            [
                "Descontinuidade de Mohorovičić (Moho).",
                "Descontinuidade de Gutenberg.",
                "Descontinuidade de Lehmann.",
                "Tropopausa climática.",
                "Estratopausa térmica."
            ],
            "A",
            "A Descontinuidade de Mohorovičić (ou Moho) marca a transição entre as rochas da crosta e as rochas mais densas do manto superior, indicada pela aceleração repentina das ondas sísmicas."
        ),
        (
            "Em uma analogia clássica muito utilizada em aulas de Ciências, a estrutura interna da Terra pode ser comparada geometricamente a um ovo cozido cortado ao meio. Nesse modelo, qual parte do ovo representa o manto terrestre?",
            [
                "A clara branca espessa e sólida.",
                "A casca fina mineral e quebradiça.",
                "A gema amarela esférica central.",
                "A película transparente sob a casca.",
                "A bolsa de ar da extremidade do ovo."
            ],
            "A",
            "Na analogia do ovo cozido, a casca fina representa a crosta terrestre, a clara volumosa representa o manto, e a gema densa no centro representa o núcleo da Terra."
        ),
        (
            "Qual gás é o componente mais abundante da atmosfera da Terra atual, correspondendo a aproximadamente 78% do volume de todo o ar seco?",
            [
                "Gás Nitrogênio ($N_2$).",
                "Gás Oxigênio ($O_2$).",
                "Gás Carbônico ($CO_2$).",
                "Gás Ozônio ($O_3$).",
                "Gás Hélio ($He$)."
            ],
            "A",
            "O ar seco da atmosfera é composto por cerca de 78% de nitrogênio ($N_2$), 21% de oxigênio ($O_2$), 0,93% de argônio e pequenas frações de gás carbônico e outros gases nobres."
        )
    ]

    intermediarias = [
        (
            "Durante a formação primordial da Terra há cerca de 4,5 bilhões de anos, o calor proveniente de impactos meteoríticos e decaimento radioativo fundiu o planeta em um oceano de magma. Como o processo físico de diferenciação planetária organizou a matéria do globo?",
            [
                "Os elementos químicos mais densos (ferro e níquel) afundaram gravitacionalmente para o centro formando o núcleo, enquanto silicatos e compostos menos densos ascenderam para formar o manto e a crosta.",
                "Todos os metais pesados foram empurrados para a atmosfera por centrifugação e congelaram no topo.",
                "A Terra permaneceu uma mistura homogênea inalterada com as mesmas proporções em todas as profundidades.",
                "Os gases leves desceram para o centro da Terra formando uma enorme bolha oca de ar pressurizado.",
                "O silício e o alumínio afundaram para o núcleo expulsando todo o ferro para as praias oceânicas."
            ],
            "A",
            "A diferenciação gravitacional separou os materiais com base em suas densidades relativas no estado líquido: elementos siderófilos densos (Fe, Ni) concentraram-se no núcleo, e silicatos menos densos geraram o manto e a crosta."
        ),
        (
            "Na sismologia planetária, a constatação de que o núcleo externo da Terra é composto por matéria em estado líquido baseia-se em qual evidência experimental incontestável?",
            [
                "As ondas sísmicas transversais S (secundárias) são completamente bloqueadas e não se propagam através dele, gerando uma zona de sombra sísmica S.",
                "As ondas sísmicas longitudinais P dobram de velocidade ao penetrar nele por ausência de matéria.",
                "Os astronautas da estação espacial conseguem enxergar o ferro líquido fluindo por crateras do polo.",
                "As sondas espaciais colheram amostras de magma líquido a 4.000 quilômetros de profundidade em poços russos.",
                "O núcleo externo emite vapor de água fervente continuamente pelas dorsais oceânicas submersas."
            ],
            "A",
            "Ondas secundárias (S) são ondas de cisalhamento transversais que exigem rigidez mecânica elástica da rede molecular sólida para se propagarem. Como fluidos e líquidos não sustentam forças de cisalhamento, as ondas S são interrompidas na interface manto-núcleo (descontinuidade de Gutenberg)."
        ),
        (
            "A crosta continental e a crosta oceânica possuem propriedades geológicas distintas. Assinale a alternativa que compara corretamente as densidades e composições dessas duas porções da crosta:",
            [
                "A crosta continental é mais espessa (30 a 70 km), menos densa ($\approx 2{,}7 \\text{ g/cm}^3$) e rica em rochas graníticas (SIAL); a oceânica é mais fina (5 a 10 km), mais densa ($\approx 3{,}0 \\text{ g/cm}^3$) e rica em basaltos (SIMA).",
                "A crosta continental é puramente metálica de ferro e níquel, enquanto a oceânica é formada por placas de calcário vegetal leve.",
                "A crosta oceânica é dez vezes mais espessa que a continental e flutua sobre os continentes formando as geleiras.",
                "Ambas possuem exatamente a mesma espessura de 100 metros e composição idêntica de quartzo puro incolor.",
                "A crosta continental é renovada a cada dez anos pelas marés, enquanto a oceânica nunca sofreu alterações tectônicas."
            ],
            "A",
            "A crosta continental é composta predominantemente por rochas félsicas (granito e riolito) ricas em silício e alumínio (SIAL), sendo espessa e leve. A crosta oceânica é constituída por rochas máficas (basalto e gabro) ricas em silício e magnésio (SIMA), sendo fina e mais densa."
        ),
        (
            "O motor dinâmico que provoca o movimento das placas tectônicas, o vulcanismo global e a formação de cordilheiras montanhosas na superfície da Terra tem origem em qual mecanismo físico do manto?",
            [
                "Correntes de convecção térmica na astenosfera impulsionadas pelo gradiente de calor entre as profundezas do manto e a base fria da crosta.",
                "Ventos huracanados subterrâneos que circulam por cavernas ocas entre o núcleo e a praia.",
                "Atração gravitacional exclusiva da Lua que puxa os continentes como se fossem marés secas.",
                "Explosões nucleares diárias na mesosfera que sacodem os alicerces de granito continental.",
                "Evaporação da água dos oceanos que penetra em fissuras e empurra os continentes com vapor."
            ],
            "A",
            "O calor residual primordial e a desintegração radioativa no interior da Terra aquecem a base do manto. O material aquecido torna-se menos denso e sobe lentamente, enquanto o material resfriado próximo à crosta desce, gerando células de convecção que arrastam a litosfera."
        ),
        (
            "Na estratosfera, a temperatura do ar inverte o comportamento observado na troposfera e passa a aumentar com a altitude. Qual é a causa biofísica e química desse aquecimento térmico com a altitude?",
            [
                "A absorção da radiação ultravioleta emitida pelo Sol pelas moléculas de ozônio ($\text{O}_3$), reação exotérmica que converte energia radiante em calor.",
                "O calor que sobe diretamente do magma e se acumula acima das nuvens de chuva da troposfera.",
                "A queima contínua de milhões de meteoros que explodem nessa camada aquecendo os gases circundantes.",
                "A presença de vapor de água em ebulição que condensa em vapor quente nos polos terrestres.",
                "A alta densidade de dióxido de carbono lançado por motores de jatos comerciais em voo de cruzeiro."
            ],
            "A",
            "Na estratosfera, o ciclo fototérmico de Chapman (formação e quebra de ozônio por radiação UV de alta frequência) absorve radiação energética e converte grande fração em energia cinética molecular (calor), elevando a temperatura de cerca de -60 °C na base até aproximadamente 0 °C no topo."
        ),
        (
            "Por que os aviões comerciais de passageiros realizam voos de longa distância preferencialmente na baixa estratosfera (por volta de 10 a 12 km de altitude), logo acima do topo da troposfera?",
            [
                "Porque encontram ar mais estável e rarefeito, com ausência de tempestades convectivas e turbulências severas, reduzindo o atrito aerodinâmico e o consumo de combustível.",
                "Porque o oxigênio puro da estratosfera duplica a potência das turbinas a jato sem exigir combustível.",
                "Porque nessa altitude o avião flutua sozinho devido à ausência total de gravidade terrestre.",
                "Para poderem desviar de meteoros que caem exclusivamente dentro da troposfera inferior.",
                "Porque a camada de ozônio amolece a fuselagem de metal permitindo manobras em ângulo reto."
            ],
            "A",
            "A baixa estratosfera é termicamente estratificada e estável (inversão térmica que impede correntes verticais convectivas), livre de nuvens de tempestade (cumulonimbus), oferecendo ar rarefeito de menor arrasto aerodinâmico para voos econômicos e seguros."
        ),
        (
            "A fronteira de descontinuidade sísmica que marca a transição entre o manto rochoso inferior sólido e o núcleo metálico externo líquido a 2.900 km de profundidade denomina-se:",
            [
                "Descontinuidade de Gutenberg.",
                "Descontinuidade de Mohorovičić.",
                "Descontinuidade de Lehmann.",
                "Tropopausa estratosférica.",
                "Mesopausa mesosférica."
            ],
            "A",
            "A Descontinuidade de Gutenberg separa a mesosfera sólida do manto do núcleo externo fluido metálico, provocando drástica queda na velocidade das ondas P e extinção completa das ondas S."
        ),
        (
            "A camada atmosférica conhecida como Ionosfera (localizada na termosfera) possui vital importância para a história das telecomunicações mundiais porque:",
            [
                "Reflete ondas de rádio de alta frequência (ondas curtas), permitindo a transmissão de sinais de radiodifusão além da curvatura do horizonte terrestre.",
                "Armazena oxigênio comprimido para que satélites artificiais possam abastecer foguetes espaciais.",
                "Bloqueia completamente os raios de luz visível permitindo que as cidades fiquem escuras à noite.",
                "Transforma todo o dióxido de carbono em blocos de gelo seco que caem nos oceanos polares.",
                "Gera um vácuo magnético que impede que meteoros se aproximem dos polos terrestres."
            ],
            "A",
            "A ionosfera é densamente povoada por íons e elétrons livres gerados pela fotoionização solar. Esses elétrons livres refratam e refletem ondas de rádio em frequências HF de volta à superfície da Terra, possibilitando comunicação intercontinental antes da era dos satélites."
        ),
        (
            "Um grupo de alpinistas inicia a subida do Monte Everest (altitude aproximada de 8.848 metros). À medida que sobem em direção ao topo, sentem falta de ar e utilizam cilindros de oxigênio suplementar. Por que o ar torna-se rarefeito em altitudes elevadas da troposfera?",
            [
                "Porque a pressão atmosférica cai com a altitude, fazendo com que as moléculas de gás se afastem e a quantidade de oxigênio por volume de ar inspirado diminua proporcionalmente.",
                "Porque a fração de oxigênio no ar cai de 21% para 0% acima de 3.000 metros de altitude.",
                "Porque a gravidade do Everest atrai todo o nitrogênio expulsando o oxigênio para o nível do mar.",
                "Porque a neve derretida das montanhas absorve quimicamente todo o oxigênio gasoso atmosférico.",
                "Porque o ozônio substitui integralmente as moléculas de nitrogênio e oxigênio na montanha."
            ],
            "A",
            "A proporção volumétrica de oxigênio mantém-se constante em cerca de 20,9% em toda a troposfera. Todavia, a queda na pressão barométrica reduz a densidade molecular do ar; com isso, a pressão parcial de oxigênio ($pO_2$) diminui, reduzindo a saturação da hemoglobina e exigindo aclimatação ou oxigênio suplementar."
        ),
        (
            "O Poço Superprofundo de Kola, escavado na península de Kola na Rússia, foi a perfuração mais profunda já realizada pelo ser humano em rochas terrestres. Qual foi a profundidade máxima alcançada por essa obra de engenharia?",
            [
                "Aproximadamente 12,2 quilômetros (12.262 metros).",
                "Aproximadamente 6.371 quilômetros (atingindo o centro do núcleo interno).",
                "Aproximadamente 2.900 quilômetros (chegando à borda do núcleo externo).",
                "Aproximadamente 500 metros (parando no primeiro lençol freático).",
                "Aproximadamente 100 quilômetros (atravessando totalmente a astenosfera)."
            ],
            "A",
            "O Poço de Kola atingiu 12.262 metros em 1989. Apesar de monumental, essa profundidade corresponde a apenas cerca de 0,2% do raio terrestre (6.371 km), evidenciando que todo o conhecimento das camadas profundas provém de métodos indiretos como a sismologia."
        ),
        (
            "Na termosfera, a temperatura calculada para os gases atinge valores impressionantes superiores a 1500 graus Celsius. No entanto, se um astronauta colocasse a mão desprotegida nessa camada, ele não sentiria o calor típico de um forno quente. Qual é a explicação física para esse aparente paradoxo?",
            [
                "A densidade do ar é tão extraordinariamente baixa que quase não há moléculas para colidir com a pele e transferir calor por condução térmica.",
                "As moléculas da termosfera são feitas de gelo estelar especial que neutraliza a radiação solar.",
                "O campo gravitacional da Terra anula a temperatura das partículas tornando-as frias ao toque.",
                "O termômetro do astronauta está calibrado incorretamente por interferência de satélites russos.",
                "A velocidade das partículas nessa camada é nula, existindo apenas luz sem energia cinética."
            ],
            "A",
            "A temperatura termodinâmica mede a energia cinética média das partículas, que é altíssima na termosfera devido à radiação solar extrema. Entretanto, a quantidade de calor total transferível depende do número de moléculas: como o ar é quase vácuo, as colisões térmicas moleculares são ínfimas, impedindo o aquecimento sensível."
        ),
        (
            "O fenômeno da 'inversão térmica' na baixa troposfera ocorre frequentemente no inverno em grandes metrópoles como São Paulo, concentrando poluentes próximos ao solo. Em termos de perfil de temperatura, como se caracteriza a inversão térmica?",
            [
                "Uma camada de ar quente se sobrepõe a uma camada de ar frio próximo à superfície, bloqueando os movimentos convectivos verticais normais e aprisionando fumaça e particulados.",
                "O calor do centro da Terra irrompe pela crosta transformando a água dos rios em vapor ácido.",
                "A estratosfera desce até o nível do mar expulsando todo o ar oxigenado para o espaço.",
                "Os ventos solares resfriam o topo dos edifícios fazendo a temperatura subir a 80 graus no asfalto.",
                "A camada de ozônio dissolve-se temporariamente permitindo a entrada direta de poeira lunar."
            ],
            "A",
            "Em condições normais, o ar aquecido no solo sobe por convecção. Na inversão térmica invernal, o solo irradia calor e resfria a camada de ar imediatamente acima; o ar frio e denso fica retido sob uma camada de ar mais quente, impedindo a convecção vertical e concentrando poluentes."
        ),
        (
            "Como se denomina o efeito físico e termodinâmico no qual o ferro líquido condutor do núcleo externo da Terra, ao circular em convecção combinada com a rotação planetária, sustenta um campo magnético contínuo?",
            [
                "Efeito Geodínamo.",
                "Efeito Estufa troposférico.",
                "Efeito Fotoelétrico mineral.",
                "Efeito Doppler sísmico.",
                "Efeito Joule astenosférico."
            ],
            "A",
            "A teoria do geodínamo explica a geração do campo geomagnético: o movimento turbulento do ferro fundido condutor elétrico no núcleo externo, combinado com a força de Coriolis da rotação terrestre, gera correntes elétricas que sustentam o dipolo magnético planetário."
        ),
        (
            "O manto superior e a crosta terrestre comportam-se mecanicamente como uma unidade rígida e quebradiça fragmentada em placas móveis. Essa camada mecânica sólida é denominada:",
            [
                "Litosfera.",
                "Astenosfera.",
                "Mesosfera profunda.",
                "Endosfera líquida.",
                "Barisfera pura."
            ],
            "A",
            "A litosfera é a casca mecânica externa rígida da Terra, englobando toda a crosta e a porção superior do manto rígido, com espessura variável de 50 a 200 km, segmentada nas grandes placas tectônicas."
        ),
        (
            "Ao analisar um sismograma após a ocorrência de um terremoto a 1.000 km de distância, qual tipo de onda sísmica chega primeiro à estação sismográfica devido à sua maior velocidade de propagação?",
            [
                "Ondas P (primárias longitudinais).",
                "Ondas S (secundárias transversais).",
                "Ondas de Rayleigh superficiais.",
                "Ondas de Love acústicas.",
                "Ondas de maré gravitacional."
            ],
            "A",
            "As ondas P (primárias) são ondas de compressão longitudinal de alta velocidade (entre 5 e 8 km/s na crosta) e atingem os sismógrafos antes de qualquer outra onda, seguidas pelas ondas S e pelas ondas superficiais."
        ),
        (
            "Em que camada da geosfera ocorrem as maiores transformações petrológicas e minerais que geram as rochas metamórficas por ação combinada de calor e pressão litostática sem atingir a fusão total?",
            [
                "Na porção média e inferior da crosta terrestre.",
                "No núcleo externo líquido a 4.000 km.",
                "Na troposfera sobre as cordilheiras montanhosas.",
                "Na ionosfera sob radiação gama solar.",
                "No núcleo interno sólido a 6.000 graus."
            ],
            "A",
            "O metamorfismo regional e de contato ocorre nos níveis intermediários e profundos da crosta terrestre continental e oceânica, onde tensões tectônicas e gradientes térmicos recristalizam minerais no estado sólido."
        ),
        (
            "Qual é a altitude aproximada da Tropopausa (fronteira entre a troposfera e a estratosfera) nas regiões equatoriais da Terra em comparação com os polos?",
            [
                "Mais alta no Equador (cerca de 16 a 18 km) e mais baixa nos polos (cerca de 8 a 9 km) devido ao maior aquecimento térmico convectivo equatorial.",
                "Idêntica em todas as latitudes em exatamente 30 quilômetros verticais.",
                "Mais baixa no Equador (2 km) e atingindo 50 km nos polos pelo acúmulo de gelo.",
                "Inexistente no Equador, pois a troposfera funde-se diretamente com a exosfera.",
                "Varia apenas de acordo com as fases da Lua sem relação com a temperatura."
            ],
            "A",
            "O aquecimento solar intenso na zona equatorial gera forte convecção ascendente de massas de ar quente e expansão térmica da troposfera, elevando a tropopausa a cerca de 17 km no Equador contra apenas 8 km nos polos frios."
        ),
        (
            "A queima de combustíveis fósseis e o desmatamento têm elevado a concentração de gases de efeito estufa na troposfera. Qual é o papel natural benéfico do efeito estufa para a biosfera terrestre antes das perturbações antrópicas?",
            [
                "Reter parte da radiação infravermelha emitida pela superfície terrestre aquecida, mantendo a temperatura média global em cerca de 15 graus Celsius, compatível com a água líquida e a vida.",
                "Bloquear 100% da luz solar para impedir o aquecimento diurno dos continentes.",
                "Transformar a atmosfera em um domo de chumbo protetor contra cometas velozes.",
                "Eliminar o oxigênio do ar para que as florestas não sofram queimadas naturais.",
                "Resfriar o planeta até 50 graus abaixo de zero para conservar os fósseis."
            ],
            "A",
            "Sem o efeito estufa natural gerado pelo vapor d'água, dióxido de carbono e metano, a energia infravermelha escaparia livremente para o espaço e a temperatura média da Terra seria de gélidos -18 °C, inviabilizando a maior parte dos ecossistemas."
        ),
        (
            "A Descontinuidade de Lehmann situa-se a aproximadamente 5.150 km de profundidade no interior da Terra. O que essa fronteira sísmica delimita fisicamente?",
            [
                "A transição entre o núcleo externo líquido e o núcleo interno sólido.",
                "O limite entre a crosta continental e o manto superior.",
                "A divisão entre a astenosfera plástica e a mesosfera rígida.",
                "A passagem da troposfera para a estratosfera de ozônio.",
                "A borda final da atmosfera com o espaço cósmico interplanetário."
            ],
            "A",
            "Descoberta pela sismóloga dinamarquesa Inge Lehmann em 1936, essa descontinuidade marca a transição entre o núcleo externo líquido de ferro-níquel e o núcleo interno sólido e altamente denso."
        ),
        (
            "Por que os elementos voláteis mais leves, como o gás hélio ($He$) e o gás hidrogênio ($H_2$), são extremamente raros na troposfera da Terra, concentrando-se apenas nas camadas ultra-altas da exosfera?",
            [
                "Porque sua baixa massa molecular confere-lhes alta velocidade térmica, superando a velocidade de escape gravitacional da Terra nas altas altitudes.",
                "Porque são absorvidos pelas raízes de todas as árvores para produzir celulose óssea.",
                "Porque o oxigênio troposférico destrói os átomos de hidrogênio e hélio instantaneamente.",
                "Porque eles pesam mais que o ferro e afundaram para o centro do núcleo durante a diferenciação.",
                "Porque são repelidos magneticamente pela ionosfera de volta para o fundo dos oceanos."
            ],
            "A",
            "Gases de peso molecular muito baixo possuem alta velocidade de agitação térmica sob a temperatura ambiente. Ao alcançarem a exosfera e termosfera, átomos de hidrogênio e moléculas de hélio superam a velocidade de escape planetária ($\approx 11{,}2 \\text{ km/s}$) e dispersam-se continuamente no espaço."
        )
    ]

    dificeis = [
        (
            "Em uma análise sismológica de um terremoto de grande magnitude cujo foco tectônico situa-se a profundidade superficial, sismógrafos instalados em um arco angular entre 103 graus e 143 graus de distância epicentral registram a ausência completa de ondas sísmicas P diretas (Zona de Sombra de Ondas P). Paralelamente, em distâncias angulares superiores a 103 graus até 180 graus (no antípoda do planeta), não se registra nenhuma chegada de ondas S diretas. Explique fisicamente as razões geofísicas para a formação da zona de sombra das ondas P e para a zona de sombra monumental das ondas S:",
            [
                "A zona de sombra das ondas P (103° a 143°) é provocada pela brusca refração descendente das ondas longitudinais ao penetrarem no núcleo externo de menor velocidade acústica; a zona de sombra total das ondas S (> 103°) decorre do bloqueio físico completo das ondas transversais pelo estado líquido do núcleo externo.",
                "A zona de sombra de ambas as ondas é gerada pela rotação da Terra que sopra as ondas sonoras para longe das estações receptoras.",
                "As ondas P somem porque colidem com cavernas de ar na astenosfera, enquanto as ondas S transformam-se em raios gama espaciais.",
                "A zona de sombra decorre da absorção eletromagnética de todas as vibrações mecânicas pela camada de ozônio polar.",
                "As ondas P e S desaparecem simultaneamente porque a Terra é completamente oca a partir de 100 quilômetros de profundidade."
            ],
            "A",
            "**Etapa 1: Formação da Zona de Sombra de Ondas P (103° a 143°).**\nAs ondas P são ondas longitudinais de compressão que se propagam em sólidos e líquidos. Contudo, ao cruzarem a Descontinuidade de Gutenberg (2.900 km), passando do manto rochoso denso e rígido para o núcleo externo fluido metálico, sua velocidade despenca bruscamente de cerca de $13{,}7 \\text{ km/s}$ para $8{,}0 \\text{ km/s}$. Essa desaceleração drástica provoca uma refração severa dos feixes de raios sísmicos para dentro, desviando as trajetórias de modo que nenhuma onda P direta consegue emergir na superfície terrestre no anel angular compreendido entre $103^\\circ$ e $143^\\circ$ em relação ao epicentro.",
            "**Etapa 2: Formação da Zona de Sombra de Ondas S (103° a 180°).**\nAs ondas S são ondas mecânicas de cisalhamento que dependem do módulo de elasticidade transversal (rigidez ao cisalhamento, $\\mu$). Como os fluidos e líquidos não oferecem resistência mecânica à deformação por cisalhamento ($\\mu = 0$), a velocidade teórica das ondas secundárias torna-se zero ($v_S = \\sqrt{\\mu/\\rho} = 0$). Consequentemente, as ondas S incidentes são totalmente incapazes de penetrar e propagar-se através do núcleo externo líquido, sendo inteiramente refletidas ou convertidas, criando uma colossal zona de sombra que se estende por mais de 154 graus de arco por todo o hemisfério oposto da Terra."
        ),
        (
            "Considere que um balão meteorológico instrumentado é lançado ao nível do mar (altitude $z_0 = 0 \\text{ m}$), onde a temperatura do ar é de $25^\\circ\\text{C}$ ($298{,}15 \\text{ K}$) e a pressão atmosférica é de $101{,}3 \\text{ kPa}$. O balão ascende verticalmente na troposfera, onde a temperatura decresce a uma taxa média de gradiente térmico de $\\Gamma = 6{,}5^\\circ\\text{C/km}$ ($0{,}0065^\\circ\\text{C/m}$). Determine a temperatura registrada pelo termômetro do balão ao atingir a altitude de cruzeiro de aviões comerciais de $10 \\text{ km}$ ($10.000 \\text{ metros}$) e discuta o comportamento termodinâmico dos gases do balão durante essa ascensão:",
            [
                "Temperatura de -40 graus Celsius; o balão expande seu volume à medida que sobe porque a pressão atmosférica externa diminui mais rapidamente que a temperatura.",
                "Temperatura de +40 graus Celsius; o balão encolhe até implodir pelo aquecimento contínuo da radiação solar.",
                "Temperatura de zero absoluto (-273 graus Celsius); o balão congela instantaneamente transformando-se em pedra sólida.",
                "Temperatura de 100 graus Celsius; a água dos sensores entra em ebulição espontânea devido à alta pressão da troposfera.",
                "Temperatura de 25 graus Celsius inalterada; o calor do solo acompanha o balão por condução através da carcaça plástica."
            ],
            "A",
            "**Etapa 1: Cálculo da temperatura na altitude de 10 km.**\nA variação de temperatura em função da altitude $z$ no perfil padrão da troposfera é dada por:\n$$T(z) = T_0 - \\Gamma \\cdot z$$\nSubstituindo os valores conhecidos:\n$$T(10 \\text{ km}) = 25^\\circ\\text{C} - (6{,}5^\\circ\\text{C/km} \\times 10 \\text{ km}) = 25 - 65 = -40^\\circ\\text{C}$$\nEm escala absoluta Kelvin: $T = 273{,}15 - 40 = 233{,}15 \\text{ K}$.",
            "**Etapa 2: Comportamento do volume pela equação dos gases ideais.**\nPela lei dos gases ideais aplicada ao invólucro elástico do balão: $P \\cdot V = n \\cdot R \\cdot T \\implies V = \\frac{n \\cdot R \\cdot T}{P}$. A 10 km de altitude, a pressão atmosférica cai para cerca de $26 \\text{ kPa}$ (aproximadamente um quarto do valor ao nível do mar). Como a queda percentual da pressão barométrica externa é imensamente mais acentuada que a redução da temperatura absoluta (que caiu de 298 K para 233 K, redução de apenas cerca de 22%), a razão $T/P$ cresce substancialmente, forçando o gás interno a se expandir significativamente até estufar o balão ao seu volume máximo."
        ),
        (
            "Em uma simulação laboratorial de diferenciação magmática em escala de bancada, um geólogo insere em um cadinho cerâmico uma mistura triturada de três minerais característicos do interior do planeta: Ferro metálico puro (densidade $\\rho_1 = 7{,}87 \\text{ g/cm}^3$), Olivina rica em magnésio do manto peridotítico (densidade $\\rho_2 = 3{,}32 \\text{ g/cm}^3$) e Quartzo/Feldspato granítico da crosta continental (densidade $\\rho_3 = 2{,}65 \\text{ g/cm}^3$). A mistura é aquecida a 1600 graus Celsius até fusão completa e mantida em repouso gravitacional. Descreva a estratificação final obtida no tubo após o resfriamento e correlacione-a com a arquitetura das camadas sólidas da Terra:",
            [
                "Três fases imiscíveis superpostas: no fundo o ferro metálico (análogo ao núcleo), na fase intermediária a olivina ultrabásica (análogo ao manto), e no topo o silicato leve de quartzo/feldspato (análogo à crosta continental).",
                "Uma rocha homogênea indistinguível, pois o ferro dissolve o quartzo transformando todos os minerais em chumbo.",
                "O quartzo afunda para o fundo por ser mais cristalino, a olivina flutua no topo e o ferro evapora em gás carbônico.",
                "Três camadas horizontais idênticas em densidade e cor cinzenta sem separação de fases químicas.",
                "O ferro flutua na superfície repelido pela gravidade terrestre, e a olivina deposita-se no fundo cerâmico."
            ],
            "A",
            "**Etapa 1: Princípio físico da segregação por empuxo e densidade relativa.**\nEm um sistema fluido sob campo gravitacional constante, as frações de maior densidade sofrem força resultante descendente superior ao empuxo hidrostático de Arquimedes, deslocando-se para o fundo do recipiente, enquanto as fases de menor densidade ascendem até atingirem o equilíbrio mecânico no topo.",
            "**Etapa 2: Correlação com as camadas da geosfera terrestre.**\nApós a separação gravitacional completa:\n1. Camada inferior basal: Ferro fundido denso ($\approx 7{,}87 \\text{ g/cm}^3$), reproduzindo perfeitamente a formação do Núcleo da Terra (NIFE).\n2. Camada intermediária: Peridotito / Olivina de média densidade ($\approx 3{,}32 \\text{ g/cm}^3$), correspondendo à mineralogia dominante do Manto terrestre.\n3. Camada superior superficial: Silicatos félsicos de quartzo e feldspato de baixa densidade ($\approx 2{,}65 \\text{ g/cm}^3$), reproduzindo a composição granítica leve da Crosta Continental (SIAL). O experimento comprova a diferenciação planetária por densidade."
        ),
        (
            "A pressão litostática $P$ no interior da Terra cresce linearmente com a profundidade $h$ segundo a aproximação hidrostática $P = \\rho_{\\text{médio}} \\cdot g \\cdot h$. Estime a pressão exercida na base da crosta continental sob uma grande cordilheira montanhosa com $50 \\text{ km}$ ($50.000 \\text{ m}$) de espessura de rochas graníticas, assumindo densidade média da crosta de $\\rho = 2.800 \\text{ kg/m}^3$ e aceleração da gravidade $g = 10 \\text{ m/s}^2$. Compare o valor encontrado com a pressão atmosférica padrão ao nível do mar ($1 \\text{ atm} = 100.000 \\text{ Pa}$):",
            [
                "Pressão de 1,4 bilhão de Pascais (14.000 atmosferas).",
                "Pressão de 140 Pascais (0,0014 atmosfera).",
                "Pressão de 14 milhões de Pascais (140 atmosferas).",
                "Pressão de 1,4 trilhão de Pascais (14.000.000 atmosferas).",
                "Pressão nula, pois a rocha sólida não exerce peso para baixo."
            ],
            "A",
            "**Etapa 1: Aplicação da equação da pressão hidrostática litostática.**\nUtilizando os dados fornecidos no modelo:\n- Densidade: $\\rho = 2.800 \\text{ kg/m}^3$\n- Aceleração gravitacional: $g = 10 \\text{ m/s}^2$\n- Profundidade: $h = 50.000 \\text{ metros}$\n$$P = \\rho \\cdot g \\cdot h = 2.800 \\times 10 \\times 50.000 = 1.400.000.000 \\text{ Pascais} = 1{,}4 \\times 10^9 \\text{ Pa} = 1{,}4 \\text{ GPa}$$",
            "**Etapa 2: Conversão e comparação com a pressão atmosférica.**\nConvertendo a pressão calculada para unidades de atmosfera padrão ($1 \\text{ atm} \\approx 10^5 \\text{ Pa}$):\n$$P_{\\text{atm}} = \\frac{1{,}4 \\times 10^9 \\text{ Pa}}{10^5 \\text{ Pa/atm}} = 14.000 \\text{ atmosferas}$$\nPortanto, a rocha sólida na raiz da cordilheira suporta uma compressão confinante esmagadora equivalente a quatorze mil vezes a pressão do ar ao nível do mar, justificando o metamorfismo das rochas profundas."
        ),
        (
            "O ciclo catalítico de destruição da camada de ozônio por clorofluorcarbonetos (CFCs) lançado na atmosfera foi elucidado pelos químicos Molina e Rowland. Uma vez liberados na troposfera, os gases estáveis de CFC ascendem lentamente até a estratosfera. Descreva a sequência de reações fotoquímicas pelas quais um único radical livre de cloro ($\text{Cl}^\\bullet$) é capaz de destruir milhares de moléculas de ozônio ($\text{O}_3$):",
            [
                "A radiação ultravioleta C cliva a ligação C-Cl do CFC liberando cloro radicalar; o cloro reage com $\\text{O}_3$ gerando $\\text{ClO}$ e $\\text{O}_2$; em seguida, o $\\text{ClO}$ reage com oxigênio atômico livre regenerando o radical $\\text{Cl}^\\bullet$ para iniciar novo ciclo catalítico contínuo.",
                "O CFC une-se ao ozônio formando uma molécula sólida gigante e inerte que precipita como granizo de cloro nos oceanos.",
                "O cloro transforma as moléculas de ozônio em água potável que desce na forma de chuva ácida nos trópicos.",
                "O radical livre de cloro absorve todos os fótons de luz visível deixando a estratosfera permanentemente preta.",
                "O CFC quebra o núcleo atômico do oxigênio provocando explosões termonucleares no topo das nuvens."
            ],
            "A",
            "**Etapa 1: Fotodissociação dos CFCs por radiação ultravioleta.**\nNa estratosfera superior, fótons UV de alta energia ($\\lambda < 240 \\text{ nm}$) quebram a molécula de CFC (ex: freon-12), rompendo a ligação covalente e liberando um átomo altamente reativo de cloro com elétron desemparelhado:\n$$\\text{CF}_2\\text{Cl}_2 + h\\nu \\rightarrow \\text{CF}_2\\text{Cl}^\\bullet + \\text{Cl}^\\bullet$$",
            "**Etapa 2: Ciclo catalítico em cadeia de propagação e regeneração.**\nO radical livre de cloro ataca o ozônio, gerando monóxido de cloro e oxigênio molecular:\n$$\\text{Cl}^\\bullet + \\text{O}_3 \\rightarrow \\text{ClO}^\\bullet + \\text{O}_2$$\nNa etapa seguinte, o monóxido de cloro reage com o oxigênio atômico presente naturalmente na camada:\n$$\\text{ClO}^\\bullet + \\text{O} \\rightarrow \\text{Cl}^\\bullet + \\text{O}_2$$\nA reação global líquida é $\\text{O}_3 + \\text{O} \\rightarrow 2\\,\\text{O}_2$. Como o radical $\\text{Cl}^\\bullet$ atua como catalisador e sai intacto ao final do ciclo, um único átomo de cloro pode destruir mais de 100.000 moléculas de ozônio antes de ser aprisionado em reservatórios estáveis (como $\\text{HCl}$ ou $\\text{ClONO}_2$)."
        ),
        (
            "Em relação ao equilíbrio isostático da crosta terrestre (Teoria da Isostasia segundo o modelo de Airy), blocos de crosta continental espessos com altas montanhas mantêm seu topo elevado sobre o nível do mar porque:",
            [
                "Possuem raízes crustais profundas de baixa densidade que penetram profundamente no manto astenosférico mais denso, operando por empuxo de flutuação análogo a um iceberg no oceano.",
                "São puxados para cima por campos magnéticos gerados pela ionosfera na termosfera.",
                "Contêm enormes bolsões de hélio e hidrogênio gasoso no interior de suas minas de ouro.",
                "Estão colados rigidamente no núcleo externo líquido sem tocar no manto rochoso.",
                "A gravidade não atua sobre rochas de granito devido à presença de cristais de mica."
            ],
            "A",
            "**Etapa 1: Fundamento físico da hipótese de Airy de compensação isostática.**\nO modelo de George Airy postula que a crosta possui densidade aproximadamente uniforme ($\\approx 2{,}7 \\text{ g/cm}^3$) e flutua hidrostaticamente sobre o manto superior mais denso e plástico ($\\approx 3{,}3 \\text{ g/cm}^3$), obedecendo ao princípio do empuxo de Arquimedes.",
            "**Etapa 2: Relação entre elevação topográfica e raiz crustal profunda.**\nPara que uma cordilheira montanhosa se projete a vários quilômetros de altitude na superfície, ela necessita de uma volumosa 'raiz' de rochas graníticas leves mergulhada no manto subjacente (cerca de 5 a 8 vezes a altura da montanha visível). A massa de manto denso deslocada pela raiz profunda gera um empuxo hidrostático ascendente que sustenta o peso da montanha no equilíbrio isostático."
        ),
        (
            "Na termosfera, ocorre a colisão de partículas eletricamente carregadas do vento solar (elétrons e prótons) canalizadas pelas linhas do campo magnético terrestre com átomos de oxigênio e nitrogênio, gerando as auroras polares. Qual é a física atômica responsável pela emissão das cores verde e vermelha características da aurora?",
            [
                "A excitação dos elétrons dos átomos de oxigênio por impacto de partículas solares e seu posterior decaimento quântico para o estado fundamental emitindo fótons de comprimento de onda específico.",
                "A queima de combustíveis de foguetes antigos que vazam na termosfera produzindo labaredas verdes.",
                "A reflexão da luz de florestas e oceanos equatoriais na superfície espelhada dos satélites.",
                "A fusão nuclear contínua de ferro e níquel na estratosfera gerando centelhas coloridas.",
                "A ionização de poeira de meteoros de sílica que brilham ao esfriar na água polar."
            ],
            "A",
            "**Etapa 1: Transferência de energia cinética por colisão inelástica.**\nElétrons velozes do vento solar acelerados na magnetocauda colidem com átomos e moléculas atmosféricas neutras na termosfera (entre 100 e 300 km de altitude), transferindo energia e excitando os elétrons orbitais para níveis de energia quântica mais elevados.",
            "**Etapa 2: Relaxamento radiativo e linhas espectrais específicas.**\nAo retornarem ao seu estado fundamental, os átomos desexcitam-se emitindo radiação eletromagnética visível característica:\n- O oxigênio atômico a cerca de 100-150 km emite fótons em $\\lambda = 557{,}7 \\text{ nm}$, originando o verde brilhante mais comum das auroras.\n- Em altitudes superiores (> 200 km), transições quânticas proibidas mais lentas do oxigênio atômico emitem em $\\lambda = 630{,}0 \\text{ nm}$ (vermelho profundo).\n- O nitrogênio molecular ionizado contribui com tonalidades azuladas e violetas."
        ),
        (
            "A velocidade de uma onda sísmica longitudinal P em um meio rochoso contínuo é dada pela relação elástica $v_P = \\sqrt{\\frac{K + \\frac{4}{3}\\mu}{\\rho}}$, onde $K$ é o módulo de incompressibilidade volumétrica, $\\mu$ é o módulo de cisalhamento e $\\rho$ é a densidade de massa. Se no núcleo externo o módulo de cisalhamento torna-se nulo ($\mu = 0$) devido ao seu estado físico líquido, qual se torna a expressão matemática exata da velocidade das ondas P e por que as ondas S têm velocidade nula ($v_S = 0$)?",
            [
                "$v_P = \\sqrt{\\frac{K}{\\rho}}$, comportando-se como uma onda puramente acústica compressiva em um fluido; e $v_S = \\sqrt{\\frac{\\mu}{\\rho}} = 0$ porque fluidos ideais não possuem rigidez ao cisalhamento.",
                "$v_P = 0$ e $v_S = \\infty$, pois os líquidos aceleram as ondas transversais à velocidade da luz.",
                "$v_P = K \\cdot \\rho$ e $v_S = K / \\mu$, gerando rotação magnética contínua sem velocidade finita.",
                "Ambas as velocidades tornam-se infinitas devido à ausência de gravidade no centro do planeta.",
                "A velocidade das ondas P duplica para compensar o desaparecimento do módulo volumétrico de incompressibilidade."
            ],
            "A",
            "**Etapa 1: Dedução da velocidade das ondas P no meio líquido.**\nAs ondas P são ondas mecânicas mistas que envolvem compressão volumétrica ($K$) e deformação por cisalhamento ($\\mu$). No estado líquido, os átomos possuem mobilidade translacional e o meio não sustenta esforços estáticos de cisalhamento ($\\mu = 0$). Substituindo $\\mu = 0$ na equação geral:\n$$v_P = \\sqrt{\\frac{K + \\frac{4}{3}(0)}{\\rho}} = \\sqrt{\\frac{K}{\\rho}}$$\nA onda P propaga-se no núcleo externo como uma onda acústica puramente longitudinal através da compressibilidade elástica do ferro líquido.",
            "**Etapa 2: Inviabilidade física da onda transversal S.**\nA velocidade das ondas secundárias é dada exclusivamente pela elasticidade de rigidez ao cisalhamento:\n$$v_S = \\sqrt{\\frac{\\mu}{\\rho}}$$\nComo $\\mu = 0$ no ferro em fusão líquida, $v_S = 0$. As partículas não encontram forças restauradoras perpendiculares para oscilar, impedindo a formação e propagação de ondas transversais."
        ),
        (
            "A atmosfera primordial da Terra (há 4,5 bilhões de anos) era composta por hidrogênio, metano, amônia e vapor d'água. Como ocorreu a grande transição para a atmosfera oxidante rica em oxigênio molecular ($O_2$) há aproximadamente 2,4 bilhões de anos (a Grande Oxigenação)?",
            [
                "Pela evolução e proliferação massiva de cianobactérias fotossintetizantes nos oceanos primitivos, que clivavam água utilizando luz solar e liberavam oxigênio gasoso como subproduto.",
                "Pelo derretimento das calotas de gelo de Marte que vazaram oxigênio para a órbita da Terra.",
                "Pelo decaimento radioativo espontâneo do ferro do núcleo que se transformou em gás oxigênio puro.",
                "Pelo impacto de cometas gigantes compostos por oxigênio líquido estelar puro.",
                "Pela respiração celular intensa de animais vertebrados e dinossauros aquáticos."
            ],
            "A",
            "**Etapa 1: Origem biológica do oxigênio biogênico.**\nMicro-organismos ancestrais semelhantes às cianobactérias atuais desenvolveram a fotossíntese oxigênica, capturando dióxido de carbono e água sob a luz do Sol para sintetizar carboidratos, liberando $O_2$ livre nos oceanos arcaicos:\n$$6\\,\\text{CO}_2 + 6\\,\\text{H}_2\\text{O} + h\\nu \\rightarrow \\text{C}_6\\text{H}_{12}\\text{O}_6 + 6\\,\\text{O}_2$$",
            "**Etapa 2: Saturação dos sumidouros geoquímicos e escape para a atmosfera.**\nInicialmente, todo o oxigênio liberado reagiu com íons de ferro dissolvidos nos mares ($Fe^{2+}$), precipitando óxidos de ferro em monumentais formações ferríferas bandadas (BIFs). Há cerca de 2,4 a 2,2 bilhões de anos, esgotados os sumidouros minerais oceânicos, o oxigênio gasoso acumulou-se na atmosfera, permitindo a formação da camada de ozônio e a futura evolução da respiração aeróbia multicelular."
        ),
        (
            "Considere uma coluna atmosférica vertical estática na qual o ar comporta-se como gás ideal ($P = \\rho \\cdot R_{\\text{esp}} \\cdot T$). A variação de pressão com a altitude obedece à equação barométrica hidrostática $dP = -\\rho \\cdot g \\cdot dz$. Se a temperatura da atmosfera fosse rigorosamente isotérmica ($T = T_0 = \\text{constante}$), deduza qual seria o perfil analítico da pressão atmosférica $P(z)$ com a altitude e explique o significado físico da 'altura de escala' ($H$):",
            [
                "$P(z) = P_0 \\cdot e^{-z/H}$, exibindo decaimento exponencial onde $H = \\frac{R_{\\text{esp}} \\cdot T_0}{g}$ representa a altitude na qual a pressão atmosférica é reduzida pelo fator $e$ (cerca de 37% de seu valor original).",
                "$P(z) = P_0 - g \\cdot z$, demonstrando decaimento linear até atingir zero aos 10 quilômetros de altitude.",
                "$P(z) = P_0 \\cdot \\ln(z/H)$, fazendo a pressão crescer infinitamente com a altitude.",
                "$P(z) = \\frac{P_0}{z^2}$, decaindo com o quadrado da distância sem dependência com a temperatura.",
                "$P(z) = \\text{constante}$, mantendo a pressão atmosférica inalterada até a órbita da Lua."
            ],
            "A",
            "**Etapa 1: Integração da equação diferencial hidrostática.**\nIsolando a densidade $\\rho$ pela equação dos gases ideais: $\\rho = \\frac{P}{R_{\\text{esp}} \\cdot T_0}$. Substituindo na equação hidrostática:\n$$dP = -\\left(\\frac{P}{R_{\\text{esp}} \\cdot T_0}\\right) g \\cdot dz \\implies \\frac{dP}{P} = -\\frac{g}{R_{\\text{esp}} \\cdot T_0} dz$$\nIntegrando de $z = 0$ (pressão $P_0$) até a altitude $z$ (pressão $P$):\n$$\\ln\\left(\\frac{P}{P_0}\\right) = -\\frac{g}{R_{\\text{esp}} \\cdot T_0} z \\implies P(z) = P_0 \\cdot e^{-\\frac{g}{R_{\\text{esp}} \\cdot T_0} z}$$",
            "**Etapa 2: Definição da altura de escala ($H$).**\nDefinindo a constante $H = \\frac{R_{\\text{esp}} \\cdot T_0}{g}$ (que na Terra vale aproximadamente $8{,}4 \\text{ km}$ para $T_0 \\approx 288 \\text{ K}$), a equação assume a forma clássica:\n$$P(z) = P_0 \\cdot e^{-z/H}$$\nEsse modelo matemático prova que a pressão atmosférica e a densidade do ar não caem de modo linear, mas sofrem decaimento exponencial estrito: a cada $8{,}4 \\text{ km}$ de subida, a pressão do ar cai para cerca de $36{,}8\\%$ do valor do nível imediatamente anterior."
        ),
        (
            "Em uma análise geofísica comparativa entre o planeta Terra e a Lua, constata-se que a Lua não possui campo magnético dipolar global significativo e praticamente não possui atmosfera, enquanto a Terra possui ambos. Quais são as causas geológicas e dinâmicas internas fundamentais dessa discrepância?",
            [
                "A Lua, por possuir massa muito menor, resfriou-se rapidamente e solidificou quase inteiramente seu pequeno núcleo metálico, extinguindo o efeito geodínamo; além disso, sua baixa gravidade não conseguiu reter gases contra a velocidade térmica de escape e o vento solar desprotegido.",
                "A Lua é feita exclusivamente de gelo puro sem nenhum metal e flutua no campo magnético da Terra.",
                "O campo magnético da Terra atrai e rouba todo o magnetismo e gases da Lua a cada eclipse.",
                "A Lua gira rápido demais expulsando toda a matéria gasosa e líquida por força centrífuga.",
                "O núcleo da Lua é composto por ouro maciço, metal que não conduz eletricidade nem gera dipolos."
            ],
            "A",
            "**Etapa 1: Relação entre tamanho planetário, taxa de resfriamento e geodínamo.**\nA taxa de perda de calor de um corpo planetário esférico é proporcional à sua área superficial ($r^2$), enquanto seu estoque térmico é proporcional ao volume ($r^3$). Corpos menores (como a Lua) apresentam alta razão área/volume, resfriando-se e perdendo calor primordial rapidamente. O núcleo metálico lunar congelou e paralisou as correntes convectivas de metal líquido condutor, desativando qualquer geodínamo duradouro.",
            "**Etapa 2: Gravidade, velocidade de escape e perda atmosférica.**\nCom massa cerca de 81 vezes menor que a Terra, a gravidade lunar na superfície é de apenas $1{,}6 \\text{ m/s}^2$ e a velocidade de escape é de apenas $2{,}4 \\text{ km/s}$ (contra $11{,}2 \\text{ km/s}$ na Terra). Os gases superficiais sofriam velocidades térmicas médias superiores à velocidade de escape e, somado à ausência de magnetosfera para defletir o vento solar ionizante, qualquer atmosfera primitiva foi varrida e erodida para o vácuo espacial."
        ),
        (
            "A Descontinuidade de Gutenberg situa-se a 2.900 km de profundidade. Ao passar por essa interface vindo do manto para o núcleo externo, a densidade do material dá um salto abrupto de cerca de $5{,}5 \\text{ g/cm}^3$ para quase $10{,}0 \\text{ g/cm}^3$. Qual é o significado químico e mineralógico dessa descontinuidade em termos de transição de elementos da tabela periódica?",
            [
                "Marca a transição de um domínio rochoso dominado por silicatos oxigenados de ferro e magnésio para um domínio estritamente metálico composto por liga líquida de ferro e níquel.",
                "Marca a fronteira onde o granito da superfície se transforma em ouro puro no centro do planeta.",
                "Representa a passagem de rochas secas para uma gigantesca bacia subterrânea de água mineral doce.",
                "Indica a transição de elementos radioativos para blocos de carbono cristalizado em diamante amorfo.",
                "Delimita a camada onde o oxigênio líquido se transforma em hidrogênio gasoso superaquecido."
            ],
            "A",
            "**Etapa 1: Composição química do manto rochoso profundo.**\nO manto inferior é formado por silicatos densos de magnésio e ferro com estrutura cristalina compacta (perovskita de silicato de magnésio / bridgmanita e ferropericlásio), onde o oxigênio e o silício representam os maiores constituintes atômicos volumétricos, conferindo densidade máxima de cerca de $5{,}5 \\text{ g/cm}^3$.",
            "**Etapa 2: Composição da liga metálica densa do núcleo.**\nAbaixo de 2.900 km, cruza-se a fronteira manto-núcleo e adentra-se uma liga densa essencialmente metálica (composta por $85\\%-90\\%$ de ferro e $10\\%$ de níquel com traços de solutos leves como enxofre, silício e oxigênio). Por ser uma liga de metais de transição do grupo do ferro sob pressões superiores a 130 GPa, a densidade salta instantaneamente para quase $10 \\text{ g/cm}^3$, constituindo a maior descontinuidade de densidade e composição química de todo o planeta."
        ),
        (
            "Em um estudo de geomagnetismo histórico (paleomagnetismo), geólogos analisam o fundo oceânico basáltico que se expande a partir da Dorsal Mesoatlântica e encontram faixas simétricas paralelas de anomalias magnéticas com polaridades normais e invertidas alternadas. Qual é a correlação direta entre o registro paleomagnético do assoalho oceânico e a dinâmica do núcleo externo da Terra?",
            [
                "Comprova que o campo magnético dipolar gerado pelo núcleo externo líquido sofre inversões periódicas espontâneas de polaridade (Norte magnético vira Sul magnético) ao longo dos milhões de anos, congelando sua orientação nas rochas basálticas durante o resfriamento.",
                "Mostra que o fundo do oceano é feito de ímãs artificiais instalados por civilizações antigas submersas.",
                "Indica que a Lua muda de polo magnético a cada ciclo de maré cheia e vazante.",
                "Prova que os continentes nunca se moveram e que o campo magnético é gerado pelas algas marinhas.",
                "Demonstra que o núcleo da Terra gira de ponta-cabeça no espaço todos os anos no solstício de verão."
            ],
            "A",
            "**Etapa 1: Magnetização remanescente no resfriamento do magma basáltico.**\nO magma basáltico que ascende nas dorsais meso-oceânicas é rico em minerais ferromagnéticos (especialmente a magnetita, $\\text{Fe}_3\\text{O}_4$). Ao resfriar-se abaixo de seu ponto de Curie (cerca de $580^\\circ\\text{C}$), os dipolos magnéticos da magnetita alinham-se rigorosamente com as linhas de força do campo magnético terrestre vigente naquele período geológico, registrando de forma indelével a polaridade da época na rocha sólida.",
            "**Etapa 2: A dinâmica caótica das inversões do geodínamo.**\nAs correntes de convecção turbulenta no núcleo externo líquido operam em regime dinâmico caótico não linear acoplado ao efeito Coriolis. Simulações magnetohidrodinâmicas e evidências paleomagnéticas comprovam que, a intervalos irregulares de centenas de milhares a milhões de anos, o geodínamo enfraquece, desorganiza-se e reorganiza-se com polaridade magnética invertida. O padrão de listras simétricas registradas no assoalho oceânico ao afastar-se da dorsal constitui a prova cabal da expansão do fundo oceânico e da dinâmica profunda do núcleo."
        ),
        (
            "Na mesosfera terrestre (50 a 85 km), apesar das temperaturas extremamente baixas, ocorrem nuvens extraordinariamente raras conhecidas como Nuvens Mesosféricas Polares (ou Nuvens Noctilucentes), visíveis apenas no crepúsculo profundo de latitudes altas. Qual é a composição físico-química dessas nuvens e de onde provêm os núcleos de condensação em uma altitude tão seca e desprovida de vapor d'água?",
            [
                "Cristais microscópicos de gelo de água que se formam sobre minúsculas partículas de poeira de fumaça meteórica deixada pela queima de meteoroides.",
                "Gotículas de ácido sulfúrico concentrado emitidas exclusivamente por fábricas de plástico no polo sul.",
                "Bolhas de ferro líquido que escaparam do núcleo da Terra através de fendas vulcânicas.",
                "Partículas de fuligem de motores de aviões comerciais que voam regularmente na mesosfera.",
                "Placas de ozônio sólido congelado que caem da termosfera em direção ao solo antártico."
            ],
            "A",
            "**Etapa 1: Condições higrométricas e térmicas extremas na mesopausa polar de verão.**\nA mesopausa no verão polar atinge as temperaturas mais gélidas de toda a Terra (podendo cair abaixo de $-130^\\circ\\text{C}$ ou $140 \\text{ K}$). Embora a umidade relativa seja ínfima em termos absolutos (algumas partes por milhão de vapor d'água carreadas por circulação vertical ou oxidação do metano), a baixíssima temperatura torna o ponto de congelamento extremamente baixo, atingindo supersaturação do vapor d'água.",
            "**Etapa 2: Poeira de fumaça meteórica como sítios de nucleação.**\nPara a nucleação de cristais de gelo sob baixíssimas pressões na ausência de aerossóis comuns da troposfera, atuam como núcleos de condensação os fragmentos de cinza e fumaça micrometeórica residual (silicatos e óxidos de ferro) produzidos continuamente pela ablação de meteoroides na mesosfera. Os cristais de gelo dispersam a luz solar quando o solo já está na sombra da noite terrestre, emitindo um brilho azulado característico."
        ),
        (
            "Se considerarmos que o raio médio da Terra é de $R = 6.371 \\text{ km}$ e que o núcleo (externo e interno combinados) possui um raio de $r_{\\text{núcleo}} = 3.470 \\text{ km}$, calcule qual fração percentual aproximada do volume total do planeta Terra é ocupada pelo núcleo terrestre, tratando o globo e o núcleo como esferas geométricas perfeitas ($V = \\frac{4}{3}\\pi r^3$):",
            [
                "Aproximadamente 16% do volume total da Terra.",
                "Aproximadamente 54% do volume total da Terra.",
                "Aproximadamente 84% do volume total da Terra.",
                "Aproximadamente 1% do volume total da Terra.",
                "Aproximadamente 99% do volume total da Terra."
            ],
            "A",
            "**Etapa 1: Relação cúbica entre volumes esféricos.**\nA razão entre o volume ocupado pelo núcleo ($V_{\\text{núcleo}}$) e o volume total da Terra ($V_{\\text{Terra}}$) é dada pelo cubo da razão entre seus respectivos raios, cancelando a constante geométrica $\\frac{4}{3}\\pi$:\n$$\\frac{V_{\\text{núcleo}}}{V_{\\text{Terra}}} = \\frac{\\frac{4}{3}\\pi r_{\\text{núcleo}}^3}{\\frac{4}{3}\\pi R_{\\text{Terra}}^3} = \\left(\\frac{r_{\\text{núcleo}}}{R_{\\text{Terra}}}\\right)^3$$",
            "**Etapa 2: Cálculo numérico da fração volumétrica.**\nSubstituindo os raios dados:\n$$\\frac{r_{\\text{núcleo}}}{R_{\\text{Terra}}} = \\frac{3.470 \\text{ km}}{6.371 \\text{ km}} \\approx 0{,}54465$$\nElevando ao cubo:\n$$\\left(0{,}54465\\right)^3 \\approx 0{,}1615 \\implies 16{,}15\\%$$\nEmbora o raio do núcleo represente cerca de $54\\%$ do raio da Terra, seu volume corresponde a apenas cerca de $16\\%$ do volume total do planeta (enquanto o manto ocupa quase $84\\%$ e a crosta menos de $1\\%$). Contudo, devido à sua densidade extrema, o núcleo responde por quase um terço (32%) da massa do planeta."
        ),
        (
            "Em um experimento hipotético, perfura-se um túnel cilíndrico reto diametral que atravessa toda a Terra passando exatamente pelo centro do planeta, do Polo Norte ao Polo Sul, sem ar e sem atrito. Ao soltar uma esfera de teste da superfície a partir do repouso, ela descreve um Movimento Harmônico Simples (MHS). Sob a aproximação de densidade média uniforme da Terra ($\\rho_{\\text{médio}} = 5.515 \\text{ kg/m}^3$), determine o tempo de viagem (em minutos) para a esfera atingir o Polo Sul oposto:",
            [
                "Aproximadamente 42 minutos.",
                "Aproximadamente 24 horas.",
                "Aproximadamente 365 dias.",
                "Aproximadamente 5 minutos.",
                "Aproximadamente 120 minutos."
            ],
            "A",
            "**Etapa 1: Determinação da força restauradora gravitacional interna.**\nPelo Teorema das Cascas de Newton, para um corpo a uma distância radial $r$ do centro dentro de uma esfera de densidade uniforme $\\rho$, apenas a massa interna à esfera de raio $r$ ($M(r) = \\frac{4}{3}\\pi r^3 \\rho$) exerce atração gravitacional líquida:\n$$F_g(r) = -\\frac{G \\cdot M(r) \\cdot m}{r^2} = -\\left(\\frac{4}{3}\\pi G \\rho m\\right) r$$\nComo a força é proporcional ao deslocamento $r$ com sentido oposto, a esfera executa um MHS com constante de mola gravitacional $k = \\frac{4}{3}\\pi G \\rho m$. A frequência angular é $\\omega = \\sqrt{\\frac{k}{m}} = \\sqrt{\\frac{4}{3}\\pi G \\rho}$.",
            "**Etapa 2: Cálculo do período e do tempo de travessia.**\nSubstituindo os valores numéricos ($G = 6{,}674 \\times 10^{-11} \\text{ N}\\cdot\\text{m}^2/\\text{kg}^2$, $\\rho = 5.515 \\text{ kg/m}^3$):\n$$\\omega = \\sqrt{\\frac{4}{3}\\pi \\times (6{,}674 \\times 10^{-11}) \\times 5.515} \\approx 1{,}24 \\times 10^{-3} \\text{ rad/s}$$\nO período completo de oscilação de ida e volta é:\n$$T = \\frac{2\\pi}{\\omega} = \\frac{2\\pi}{1{,}24 \\times 10^{-3}} \\approx 5.060 \\text{ segundos} \\approx 84{,}3 \\text{ minutos}$$\nComo a viagem de um polo até o polo oposto representa meia oscilação completa ($\\Delta t = T/2$):\n$$\\Delta t = \\frac{84{,}3}{2} \\approx 42{,}2 \\text{ minutos}$$\nAssim, a travessia completa de ponta a ponta do planeta duraria aproximadamente 42 minutos."
        ),
        (
            "A crosta terrestre continental mais antiga já datada (como os zircões de Jack Hills na Austrália e os gnaisses de Acasta no Canadá) possui idades superiores a 4,0 bilhões de anos, enquanto as rochas mais antigas da crosta oceânica têm no máximo cerca de 180 a 200 milhões de anos (Jurássico). Qual é o motivo geodinâmico de placas que explica por que a crosta oceânica é tão jovem em comparação com a continental?",
            [
                "A crosta oceânica é ciclicamente reciclada de volta para o manto nas zonas de subducção devido à sua maior densidade, enquanto a crosta continental, sendo mais leve e flutuante, não sofre subducção e é preservada.",
                "A crosta oceânica é dissolvida pela água salgada dos oceanos a cada duzentos milhões de anos.",
                "A crosta continental foi criada no espaço e caiu inteira na Terra há apenas duzentos anos.",
                "As bactérias do fundo marinho consom todas as rochas de basalto impedindo sua conservação geológica.",
                "A crosta oceânica é empurrada para fora da Terra pelo campo magnético do núcleo externo."
            ],
            "A",
            "**Etapa 1: Dinâmica da crosta oceânica nas fossas e subducção.**\nA crosta oceânica basáltica é gerada nas dorsais oceânicas por descompressão magmática. Ao afastar-se da dorsal, ela resfria-se ao longo de dezenas de milhões de anos, tornando-se progressivamente mais fria, espessa e densa que a astenosfera subjacente. Ao colidir com uma placa menos densa, a placa oceânica densa mergulha nas fossas oceânicas (zonas de subducção), afundando de volta no manto superior e sendo reciclada, com ciclo de vida médio inferior a 200 milhões de anos.",
            "**Etapa 2: Sobrevivência e preservação da crosta continental.**\nEm contraste, a crosta continental possui composição predominantemente félsica/granítica com densidade média consideravelmente menor ($\\approx 2{,}7 \\text{ g/cm}^3$). Devido à sua flutuabilidade isostática intransponível, os blocos continentais não conseguem afundar permanentemente no manto; eles colidem, deformam-se, sofrem orogênese e consolidam-se em crátons estáveis que persistem intactos por bilhões de anos, preservando a história primordial da biosfera e da geosfera."
        ),
        (
            "Em relação ao balanço de radiação planetário da Terra, a irradiância solar total no topo da atmosfera é de aproximadamente $S_0 = 1.361 \\text{ W/m}^2$ (Constante Solar). A Terra intercepta essa radiação através de uma seção transversal de área $\\pi R^2$, enquanto redistribui a energia por toda a sua superfície esférica de área $4\\pi R^2$. Se o albedo planetário médio da Terra (fração de radiação refletida por nuvens, aerossóis e gelo de volta ao espaço sem aquecer o solo) é de $A = 0{,}30$ ($30\\%$), calcule a potência solar líquida média absorvida por metro quadrado da superfície terrestre:",
            [
                "Aproximadamente 238 W/m².",
                "Aproximadamente 1.361 W/m².",
                "Aproximadamente 953 W/m².",
                "Aproximadamente 50 W/m².",
                "Aproximadamente 4.000 W/m²."
            ],
            "A",
            "**Etapa 1: Geometria de redistribuição da irradiação solar na esfera.**\nA energia solar total interceptada pela Terra por segundo é dada pelo produto da constante solar pela área do disco que bloqueia a luz: $P_{\\text{incidente}} = S_0 \\cdot (\\pi R^2)$. Como a Terra é esférica e gira sobre o próprio eixo, essa energia total distribui-se pela área de toda a esfera planetária ($4\\pi R^2$). A irradiância média por metro quadrado de superfície antes da reflexão é:\n$$I_{\\text{média}} = \\frac{S_0 \\cdot \\pi R^2}{4\\pi R^2} = \\frac{S_0}{4} = \\frac{1.361}{4} = 340{,}25 \\text{ W/m}^2$$",
            "**Etapa 2: Dedução da fração de albedo refletida.**\nComo o albedo médio é $A = 0{,}30$, trinta por cento dessa radiação média ($340{,}25 \\times 0{,}30 \\approx 102 \\text{ W/m}^2$) é refletida diretamente de volta ao espaço por nuvens, geleiras e atmosfera. A potência solar líquida média absorvida pelo sistema climático da Terra é:\n$$I_{\\text{absorvida}} = I_{\\text{média}} \\times (1 - A) = 340{,}25 \\times (1 - 0{,}30) = 340{,}25 \\times 0{,}70 \\approx 238{,}17 \\text{ W/m}^2$$\nEsse aporte de energia absorvida de cerca de $238 \\text{ W/m}^2$ é a forçante primária que move todos os ventos, as correntes marítimas e o ciclo hidrológico da biosfera."
        ),
        (
            "A Descontinuidade de Gutenberg (manto-núcleo) apresenta em sua base uma camada ultra-delgada e altamente heterogênea conhecida em sismologia como Camada D'' (D duplo primo), com espessura variável entre 100 e 300 km. Por que os geofísicos consideram a camada D'' como a fronteira térmica e dinâmica mais extrema do interior da Terra?",
            [
                "Porque abriga o maior gradiente térmico de todo o planeta (temperatura salta mais de 1.000 graus em poucos quilômetros) e atua como o 'cemitério de placas tectônicas' e nascedouro das superplumas mantélicas ascendentes.",
                "Porque nela encontra-se um oceano subterrâneo de petróleo fóssil que alimenta as refinarias de mineração.",
                "Porque é a camada onde os satélites de navegação GPS se conectam fisicamente aos polos magnéticos.",
                "Porque nela o ferro se transforma em diamante puro que flutua para a astenosfera superior.",
                "Porque ali o oxigênio e o nitrogênio congelam em blocos que amortecem a rotação do núcleo interno."
            ],
            "A",
            "**Etapa 1: Gradiente térmico extremo e zona de transição de fase.**\nA Camada D'' é uma zona de fronteira térmica de altíssima turbulência situada entre o manto de silicato sólido e o núcleo metálico líquido em convecção vigorosa. Nela ocorre uma variação térmica colossal (mais de $1.000^\\circ\\text{C}$ de descontinuidade em menos de 200 km de espessura vertical), onde a bridgmanita (perovskita de silicato) sofre transição de fase para pós-perovskita sob altíssima pressão.",
            "**Etapa 2: Papel geodinâmico na tectônica global e plumas mantélicas.**\nA camada D'' atua como um 'cemitério termomecânico' para os restos de antigas placas litosféricas oceânicas subduzidas e resfriadas que afundaram por todo o manto. O imenso fluxo de calor proveniente do núcleo superaquece essas heterogeneidades basais, gerando instabilidades térmicas de baixa densidade que originam as monumentais 'Superplumas Mantélicas' (grandes províncias de baixa velocidade de cisalhamento, LLSVPs). Essas plumas ascendem como jatos térmicos gigantes por todo o manto, alimentando pontos quentes (hotspots) como o do Havaí e da Islândia na superfície da Terra."
        ),
        (
            "Em relação à propagação de ondas eletromagnéticas nas camadas atmosféricas, por que as emissões de rádio em frequência modulada (FM, 88 a 108 MHz) e os sinais de telefonia celular e televisão viajam em linha de visada direta sem contornar a Terra, enquanto sinais de rádio em ondas curtas (HF, 3 a 30 MHz) alcançam ouvintes situados no outro lado do planeta?",
            [
                "Porque ondas com frequências acima de cerca de 30 MHz superam a frequência plasmática máxima da ionosfera e a atravessam em direção ao espaço, enquanto ondas na faixa de HF (3 a 30 MHz) sofrem refração e reflexão total pela densidade de elétrons livres da camada ionosférica de volta ao solo.",
                "Porque a antena de transmissão FM aponta sempre para a Lua, enquanto a antena de ondas curtas é enterrada no manto rochoso.",
                "Porque o sinal de FM é absorvido quimicamente pela camada de ozônio transformando-se em oxigênio puro.",
                "Porque as ondas curtas viajam através do ferro líquido do núcleo da Terra de polo a polo.",
                "Porque a troposfera congela as ondas eletromagnéticas de baixa frequência impedindo sua propagação."
            ],
            "A",
            "**Etapa 1: Interação entre ondas eletromagnéticas e o plasma ionosférico.**\nA ionosfera comporta-se como um plasma fracamente ionizado com densidade de elétrons livres $N_e$. A frequência de plasma da ionosfera é dada aproximadamente por $f_p \\approx 9\\sqrt{N_e}$ (em Hz). Para uma dada frequência de rádio $f$, o índice de refração do plasma diminui à medida que a frequência se aproxima de $f_p$.",
            "**Etapa 2: Condição de reflexão e escape no espaço.**\n- Ondas na faixa de HF (ondas curtas, 3 a 30 MHz): Possuem frequência abaixo da frequência de corte ou de plasma da camada F da ionosfera para incidência oblíqua. Ao penetrarem na camada ionizada, sofrem refração gradual até que o ângulo se torna crítico, ocorrendo reflexão interna total de volta à superfície da Terra. Pelo mecanismo de saltos múltiplos (reflexão sucessiva no solo e na ionosfera), o sinal circunda todo o globo.\n- Ondas em VHF e UHF (FM e televisão, > 88 MHz): A frequência é ordens de grandeza superior à frequência de ressonância do plasma de elétrons livres da ionosfera. Os elétrons não conseguem responder com rapidez suficiente para refletir a frente de onda; a onda atravessa a ionosfera quase imune e propaga-se em linha de visada para o espaço (motivo pelo qual essa faixa é utilizada para comunicação com satélites espaciais)."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")

    # Geração das questões
    # Nível Básico
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI11 | dificuldade: basico | objeto: camadas-da-terra-estratificacao-atmosferica -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")

    # Nível Intermediário
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI11 | dificuldade: intermediario | objeto: camadas-da-terra-estratificacao-atmosferica -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")

    # Nível Difícil
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI11 | dificuldade: dificil | objeto: camadas-da-terra-estratificacao-atmosferica -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append("- **Etapa 1:** " + et1)
        lines.append("- **Etapa 2:** " + et2)
        lines.append("")

    lines.append("## Referências")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- LUTGENS, Frederick K.; TARBUCK, Edward J. Fundamentos de Meteorologia. 11. ed. São Paulo: Pearson, 2014.")
    lines.append("- PRESS, Frank; SIEVER, Raymond; GROTZINGER, John; JORDAN, Thomas H. Para Entender a Terra. 4. ed. Porto Alegre: Bookman, 2006.")
    lines.append("- TARBUCK, Edward J.; LUTGENS, Frederick K.; TASA, Dennis. Earth: An Introduction to Physical Geology. 11. ed. Boston: Pearson, 2012.")
    lines.append("- TEIXEIRA, Wilson; FAIRCHILD, Thomas Rich; TOLEDO, Maria Cristina Motta de; TAIOLI, Fabio. Decifrando a Terra. 2. ed. São Paulo: Companhia Editora Nacional, 2009.")
    lines.append("")

    # Salva no arquivo temporário
    draft_path = "temp_draft.md"
    content = "\n".join(lines) + "\n"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Rascunho salvo em {draft_path}. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

    # Executa o validador oficial Educamob
    target_path = "content/fundamental-2/6-ano/ciencias/cap-10-estrutura-interna-terra-atmosfera/ebooks/ef06ci11-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_path, target_path]
    print(f"Executando validador: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print("OUTPUT DO VALIDADOR:")
    print(result.stdout)
    if result.stderr:
        print("ERRO / STDERR:")
        print(result.stderr)
        
    print(f"Exit code: {result.returncode}")
    return result.returncode

if __name__ == "__main__":
    create_cap10_questions()

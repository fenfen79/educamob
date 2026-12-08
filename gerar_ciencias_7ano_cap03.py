# -*- coding: utf-8 -*-
"""
Script de geração e homologação da lista de exercícios de Ciências - 7º Ano:
Capítulo 03: Formas de Propagação do Calor e Materiais Isolantes e Condutores (EF07CI03)
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis)
"""

import subprocess
import os

def gerar_lista():
    # 20 Questões Básicas (q01 a q20)
    basicas = [
        (
            "Em física termodinâmica e engenharia térmica, quais são os três mecanismos fundamentais e independentes pelos quais o calor pode se propagar através da matéria e do espaço?",
            [
                "Condução térmica, convecção térmica e irradiação térmica.",
                "Fissão nuclear, fusão atômica e condensação magnética.",
                "Evaporação química, dilatação capilar e combustão espontânea.",
                "Refração luminosa, reflexão quântica e difração estática.",
                "Sublimação de gases, flotação centrífuga e atrito cinético."
            ],
            "A",
            "A transferência de calor ocorre universalmente por três modos físicos: condução (de partícula a partícula em sólidos/fluidos em repouso), convecção (transporte macroscópico de matéria em fluidos) e irradiação (ondas eletromagnéticas no vácuo ou meios transparentes)."
        ),
        (
            "Qual processo de transferência de calor ocorre preferencialmente no interior dos corpos sólidos através da transferência de energia cinética de partícula para partícula sem transporte macroscópico de matéria?",
            [
                "Condução térmica.",
                "Convecção térmica forçada.",
                "Irradiação eletromagnética pura.",
                "Empuxo hidrostático de Arquimedes.",
                "Efeito fotoelétrico de Einstein."
            ],
            "A",
            "A condução térmica é o mecanismo pelo qual a energia cinética de vibração molecular e elétrons livres viaja através da matéria sólida sem que os átomos mudem de posição macroscópica na rede cristalina."
        ),
        (
            "Por qual razão microscópica os metais (como cobre, alumínio e prata) conduzem o calor com velocidade e eficiência centenas de vezes superior à da madeira e dos plásticos?",
            [
                "Porque possuem uma nuvem densa de elétrons livres na ligação metálica que se deslocam rapidamente pelo retículo transferindo energia térmica.",
                "Porque os átomos metálicos possuem temperatura permanente de cem graus Celsius.",
                "Porque os metais não possuem massa inercial o que anula a resistência atômica.",
                "Porque os metais atraem gravitacionalmente fótons infravermelhos da atmosfera.",
                "Porque o metal absorve frio do ar e o destrói por reação nuclear expontânea."
            ],
            "A",
            "A excepcional condutividade térmica dos metais decorre do gás de elétrons livres deslocalizados, que viajam longas distâncias entre os íons metálicos transportando calor rapidamente por colisão."
        ),
        (
            "O mecanismo de convecção térmica é exclusivo de quais estados físicos da matéria e exige qual condição física para acontecer?",
            [
                "Exclusivo de fluidos (líquidos e gases), exigindo o deslocamento macroscópico de massas de matéria induzido por diferenças de densidade.",
                "Exclusivo de sólidos metálicos rígidos sob altíssima pressão mecânica.",
                "Exclusivo do vácuo absoluto interestelar onde não há nenhuma molécula.",
                "Exclusivo de rochas ígneas durante a fase de resfriamento cristalino.",
                "Exclusivo de substâncias no estado de plasma a milhões de graus Kelvin."
            ],
            "A",
            "A convecção só pode ocorrer em fluidos (líquidos e gases), pois necessita do movimento macroscópico de porções de matéria: porções quentes expandem-se, tornam-se menos densas e sobem, enquanto porções frias e mais densas descem."
        ),
        (
            "Qual é o único mecanismo de transferência de calor capaz de propagar energia térmica através do vácuo absoluto do espaço cósmico?",
            [
                "Irradiação térmica (por meio de ondas eletromagnéticas infravermelhas e visíveis).",
                "Condução atômica por contato direto de partículas.",
                "Convecção livre impulsionada por gravidade centrífuga.",
                "Efusão gasosa molecular em regime molecular livre.",
                "Osmose reversa através de membranas semipermeáveis."
            ],
            "A",
            "A irradiação térmica dá-se pela emissão e propagação de ondas eletromagnéticas (especialmente na faixa do infravermelho), as quais não dependem de nenhum meio material para viajar no espaço."
        ),
        (
            "Por qual mecanismo físico o calor emitido pelo Sol viaja cerca de 150 milhões de quilômetros pelo vácuo espacial até aquecer a superfície do planeta Terra?",
            [
                "Exclusivamente por irradiação térmica através de ondas eletromagnéticas.",
                "Por condução direta através de pontes de ar que ligam a Terra ao Sol.",
                "Por correntes de convecção de oxigênio que circulam no vácuo solar.",
                "Por partículas de poeira lunar empurradas pelo vento de meteoros.",
                "Por indução magnética estática que aquece o magma dos oceanos."
            ],
            "A",
            "Entre o Sol e a atmosfera terrestre estende-se o vácuo quase perfeito do espaço interplanetário. Toda a colossal energia solar atinge nosso planeta exclusivamente sob a forma de irradiação eletromagnética."
        ),
        (
            "No projeto de instalações residenciais, por qual razão física os aparelhos de ar-condicionado devem ser instalados preferencialmente próximos ao teto da sala?",
            [
                "Porque o ar frio insuflado é mais denso que o ar quente e desce naturalmente, criando uma corrente de convecção eficiente que resfria todo o ambiente.",
                "Porque o ar quente do teto queima o motor do aparelho se ele for colocado no chão.",
                "Porque o aparelho de ar-condicionado precisa da luz das lâmpadas para funcionar.",
                "Porque o chão das casas é feito de materiais que anulam a eletricidade do motor.",
                "Porque a convecção só existe em direções horizontais paralelas ao piso."
            ],
            "A",
            "O ar resfriado pelo aparelho sofre contração térmica, aumentando sua massa específica (densidade). Sendo mais pesado, desce em direção ao piso, empurrando o ar quente do solo para cima em um ciclo de convecção contínua."
        ),
        (
            "Em contrapartida ao ar-condicionado, os aquecedores residenciais de ambientes frios (lareiras, radiadores e estufas) são tradicionalmente instalados no nível do piso porque:",
            [
                "O ar aquecido próximo ao solo dilata-se, torna-se menos denso e sobe espontaneamente por convecção, homogeneizando o calor da sala de baixo para cima.",
                "O chão das casas absorve toda a energia luminosa transformando-a em vácuo.",
                "O ar frio do ambiente pesa menos que o ar quente e desce para o porão.",
                "As lareiras precisam da gravidade do solo para liberar gás carbônico limpo.",
                "O calor do aquecedor só viaja por condução através da madeira do assoalho."
            ],
            "A",
            "O ar em contato com o aquecedor no piso ganha calor, expande-se e sua densidade diminui ($\rho = m/V$). Ele sobe criando uma corrente ascendente de convecção que aquece todo o ar da sala de forma homogênea."
        ),
        (
            "Durante os dias ensolarados no litoral marítimo, a brisa sopra tipicamente do mar em direção à praia (brisa marítima). Qual é a explicação termodinâmica para esse fenômeno natural?",
            [
                "A areia da praia possui menor calor específico que a água e esquenta mais rápido durante o dia; o ar quente sobre a areia sobe e o ar mais fresco e denso do oceano move-se para a costa.",
                "O oceano empurra as ondas para a praia provocando um vento mecânico contínuo.",
                "A areia da praia esfria durante o dia porque o silício absorve a luz do Sol.",
                "O Sol atrai a água do mar diminuindo a gravidade sobre a linha de costa.",
                "A brisa marítima resulta exclusivamente do movimento de translação anual da Terra."
            ],
            "A",
            "O calor específico da areia ($c \\approx 0{,}20$) é 5 vezes menor que o da água ($c = 1{,}00$): a praia esquenta velozmente sob o sol, o ar sobre ela sobe por convecção e o ar fresco do mar sopra em direção à praia (brisa marítima diurna)."
        ),
        (
            "Durante a noite no litoral, o sentido da brisa inverte-se, soprando da terra em direção ao oceano (brisa terrestre). Por que ocorre essa inversão noturna do vento?",
            [
                "A terra resfria muito mais rápido que o oceano à noite; a água do mar permanece mais morna, o ar aquecido sobre ela sobe e o ar mais frio e denso da terra sopra para o mar.",
                "A Lua atrai o vento noturno empurrando as moléculas de ar para o fundo do mar.",
                "A areia da praia esquenta durante a madrugada devido à queima de algas fósseis.",
                "A rotação da Terra inverte o sentido de giro das massas de ar toda meia-noite.",
                "A água do mar congela na linha da praia expelindo o ar para o interior continental."
            ],
            "A",
            "À noite, sem a radiação solar, a areia da praia resfria rapidamente, enquanto o oceano retém calor por muito mais tempo. O ar sobre o mar torna-se mais quente que o ar continental, sobe, e a brisa sopra da terra para o mar (brisa terrestre)."
        ),
        (
            "Em uma garrafa térmica (frasco de Dewar), por qual motivo existe uma câmara de vácuo entre as paredes duplas de vidro que envolvem o líquido quente ou gelado?",
            [
                "Para eliminar as perdas de calor por condução térmica e por convecção térmica através das paredes laterais, uma vez que esses dois processos exigem meio material para ocorrer.",
                "Para sugar as bactérias do café destruindo qualquer risco de fermentação biológica.",
                "Para criar uma gravidade negativa que impede o líquido de derramar se a garrafa virar.",
                "Para permitir que a luz do Sol entre na garrafa e mantenha o café a cem graus.",
                "Para reduzir o peso do vidro de modo que a garrafa possa flutuar na água."
            ],
            "A",
            "A condução exige colisão atômica direta e a convecção exige correntes de fluido. Ao remover todo o ar entre as duas paredes de vidro (vácuo elevado), extingue-se a matéria condutora, bloqueando esses dois modos de propagação."
        ),
        (
            "Além do vácuo entre as paredes, as faces internas do vidro da garrafa térmica são recobertas por uma fina camada espelhada prateada. Qual é o papel físico dessa superfície espelhada?",
            [
                "Refletir de volta para o interior a radiação térmica infravermelha emitida pelo líquido, impedindo perdas de calor por irradiação.",
                "Permitir que o usuário enxergue o nível do líquido sem precisar abrir a garrafa.",
                "Aquecer o café por reação química exotérmica entre a prata e o oxigênio.",
                "Impedir a passagem de ondas de rádio e sinais de telefonia celular no líquido.",
                "Evitar que o vidro se quebre se a garrafa for derrubada em piso de pedra."
            ],
            "A",
            "A radiação térmica viaja pelo vácuo. O revestimento espelhado de prata ou alumínio atua como refletor de alta eficiência, fazendo com que os raios infravermelhos emitidos pelo café quente ricocheteiem e permaneçam retidos no líquido."
        ),
        (
            "Por qual razão física uma colher com cabo de madeira ou de silicone é preferida pelos cozinheiros para mexer panelas ferventes em vez de uma colher inteiramente de alumínio?",
            [
                "A madeira e o silicone são péssimos condutores térmicos (isolantes), impedindo que o calor da sopa fervente se propague rapidamente até a mão do cozinheiro.",
                "O alumínio destrói o sabor dos alimentos ao reagir com o sal de cozinha.",
                "A madeira e o silicone esfriam a comida instantaneamente impedindo que ela queime.",
                "A colher de metal atrai eletricidade estática da chama azul do gás encanado.",
                "O metal se desintegra quando submetido a temperaturas acima de cinquenta graus."
            ],
            "A",
            "A condutividade térmica da madeira ($k \\approx 0{,}15\\text{ W/mK}$) e do silicone é centenas de vezes menor que a do alumínio ($k \\approx 205\\text{ W/mK}$). O cabo de madeira conduz o calor com extrema lentidão, protegendo as mãos de queimaduras."
        ),
        (
            "Em relação ao isolamento térmico oferecido pelo poliestireno expandido (isopor), por que uma caixa de isopor consegue manter bebidas geladas por muitas horas mesmo sob sol forte?",
            [
                "Porque o isopor é constituído por cerca de 98% de ar estagnado aprisionado em microcélulas fechadas, e o ar confinado em repouso é um dos melhores isolantes térmicos da natureza.",
                "Porque o isopor fabrica gelo atômico internamente consumindo a umidade do ar.",
                "Porque a cor branca do isopor atrai as correntes de convecção frias do polo sul.",
                "Porque o isopor anula a Primeira Lei da Termodinâmica criando energia fria.",
                "Porque o plástico do isopor conduz o calor para a terra através da gravidade."
            ],
            "A",
            "O isopor possui baixa condutividade ($k \\approx 0{,}033\\text{ W/mK}$) porque quase todo o seu volume é composto por ar imóvel aprisionado em pequenas cavidades esféricas plásticas, que impedem a condução e bloqueiam a convecção interna."
        ),
        (
            "No projeto de um coletor solar térmico residencial para aquecimento de água de banho, por qual motivo a serpentina metálica por onde a água circula é pintada de cor preta fosca?",
            [
                "Corpos escuros e foscos são excelentes absorvedores de radiação térmica, absorvendo quase 100% da radiação solar incidente para aquecer a água com máxima eficiência.",
                "A tinta preta impede que a água de dentro dos canos evapore e queime a tubulação.",
                "A cor preta repele a luz ultravioleta evitando que a água fique ácida com o tempo.",
                "Tubos claros ou brancos derretem sob a luz do Sol devido ao peso dos fótons.",
                "A tinta preta contém ímãs microscópicos que aceleram a velocidade da água."
            ],
            "A",
            "Na física da radiação térmica, superfícies pretas e foscas aproximam-se do comportamento do corpo negro ideal, apresentando altíssima absortividade ($\alpha \\approx 0{,}95$) para toda a faixa do espectro solar, minimizando reflexões de energia."
        ),
        (
            "Em países de clima frio extremo, as janelas de casas e edifícios utilizam com frequência o sistema de vidro duplo (*double glazing*), composto por duas lâminas de vidro separadas por uma câmara estreita de ar seco selado ou gás argônio. Qual é o fundamento mecânico dessa tecnologia?",
            [
                "O ar ou argônio confinado na câmara estreita atua como uma barreira isolante de baixíssima condutividade, e a pequena espessura impede a formação de correntes internas de convecção.",
                "O vidro duplo serve apenas para impedir que ladrões quebrem a janela com martelo.",
                "A camada de ar duplo filtra o oxigênio da rua transformando-o em hidrogênio aquecido.",
                "O vidro duplo aumenta a gravidade interna da sala mantendo os tapetes imóveis.",
                "A câmara de gás argônio absorve o frio da neve e o transforma em luz fluorescente."
            ],
            "A",
            "O ar estagnado tem condutividade térmica extremamente baixa ($k \\approx 0{,}026\\text{ W/mK}$). Mantendo o vão milimétrico pequeno (cerca de 12 a 16 mm), o ar não consegue entrar em convecção celular, gerando uma resistência térmica colossal contra o frio externo."
        ),
        (
            "Por que ao estender a mão a cerca de 30 centímetros acima de uma panela fervendo sentimos um calor muito mais intenso do que se colocarmos a mão à mesma distância ao lado da panela?",
            [
                "Porque o ar aquecido pela panela sobe diretamente em direção à mão por corrente ascendente de convecção térmica; ao lado da panela, a propagação dá-se apenas por irradiação e fraca condução pelo ar.",
                "Porque a gravidade terrestre empurra os raios infravermelhos exclusivamente para o teto.",
                "Porque a convecção lateral resfria as moléculas de oxigênio antes que atinjam a mão.",
                "Porque o vapor d'água atrai a mão para baixo por magnetismo estático da água.",
                "Porque as panelas metálicas emitem radiação térmica exclusivamente na vertical."
            ],
            "A",
            "Acima da panela atuam conjuntamente a irradiação e uma vigorosa corrente ascendente de convecção de ar aquecido e vapor d'água; ao lado da panela, como o ar quente sobe, a mão recebe predominantemente apenas a irradiação infravermelha lateral."
        ),
        (
            "Nas aves que habitam regiões gélidas (como os pinguins na Antártica) e em mamíferos com pelagem espessa, qual é o mecanismo anatômico fundamental que mantém o corpo dos animais aquecido no gelo?",
            [
                "Eles eriçam as penas ou pelos, aprisionando uma espessa camada de ar estagnado junto à pele que funciona como um formidável isolante térmico contra o vento e o gelo.",
                "Eles realizam combustão nuclear espontânea de suas reservas de gordura saturada.",
                "As penas dos pinguins possuem pequenos motores celulares que giram gerando atrito.",
                "A pele dos animais polares atinge a temperatura de cem graus Celsius no inverno.",
                "Eles absorvem calor do gelo antártico por convecção subterrânea de magma."
            ],
            "A",
            "O eriçamento das penas (piloereção) aprisiona uma camada de ar estático entre os filamentos. Como o ar imóvel é um mau condutor de calor, a taxa de perda térmica do corpo para o ambiente glacial despenca dramaticamente."
        ),
        (
            "Em relação ao fenômeno do efeito estufa observado em estufas agrícolas de plantas e no interior de automóveis expostos ao sol com os vidros fechados, qual é a explicação física precisa para o aquecimento acentuado?",
            [
                "A radiação solar de ondas curtas (luz visível) atravessa o vidro transparente e aquece o interior; os objetos aquecidos emitem radiação infravermelha de ondas longas, a qual o vidro é opaco e não consegue atravessar, ficando retida no interior junto com o ar sem convecção externa.",
                "O vidro transforma a luz solar em gás carbônico líquido que pega fogo espontâneo.",
                "Os bancos do carro fabricam energia atômica quando entram em contato com a sombra.",
                "O vidro atrai os elétrons do asfalto aquecendo o volante por indução eletrostática.",
                "O ar dentro do carro para de respirar oxigênio e atinge o ponto crítico da água."
            ],
            "A",
            "O vidro é transparente à radiação solar de alta energia (visível), mas altamente opaco à radiação infravermelha de baixa energia reemitida pelo interior aquecido. Essa energia retida, somada ao aprisionamento físico do ar que não pode convectar com a rua, superaquece o habitáculo."
        ),
        (
            "Se você envolver uma garrafa de refrigerante gelada em um cobertor grosso de lã e deixá-la sobre a mesa em um dia de verão, o que acontecerá com o refrigerante em comparação a outra garrafa deixada descoberta ao ar livre?",
            [
                "A garrafa envolvida no cobertor permanecerá gelada por muito mais tempo, pois a lã é isolante térmico e dificulta a entrada de calor do ambiente para o refrigerante.",
                "A garrafa envolvida esquentará imediatamente e ferverá porque cobertores fabricam calor ativo.",
                "A lã sugará todo o gás carbônico do refrigerante fazendo a garrafa murchar.",
                "Ambas esquentarão no mesmíssimo minuto, pois roupas não funcionam em objetos inanimados.",
                "O refrigerante congelará espontaneamente porque a lã atrai o frio da atmosfera."
            ],
            "A",
            "O cobertor não aquece nem resfria nada por si mesmo: ele é simplesmente uma barreira de alta resistência térmica (isolante). Como o refrigerante está mais frio que o ar ambiente, o cobertor reduz a taxa de calor que tenta entrar na garrafa."
        )
    ]

    # 20 Questões Intermediárias (q21 a q40)
    intermediarias = [
        (
            "Uma barra cilíndrica de cobre de condutividade térmica $k = 400\\text{ W/(m}\\cdot\\text{K)}$, com comprimento de $L = 0{,}50 \\text{ metro}$ e área de secção reta transversal de $A = 0{,}0020 \\text{ m}^2$ ($20 \\text{ cm}^2$), conecta um reservatório térmico a $100^\\circ\\text{C}$ a outro reservatório a $0^\\circ\\text{C}$. Aplicando a Lei de Fourier da condução ($\Phi = k \\cdot A \\cdot \\frac{\\Delta T}{L}$), qual é o fluxo contínuo de calor (potência térmica em Watts) que atravessa a barra em regime estacionário?",
            [
                "$\Phi = 160 \\text{ Watts}$ (Joules por segundo).",
                "$\Phi = 800 \\text{ Watts}$.",
                "$\Phi = 40 \\text{ Watts}$.",
                "$\Phi = 1.600 \\text{ Watts}$.",
                "$\Phi = 80 \\text{ Watts}$."
            ],
            "A",
            "Aplicando a Lei de Fourier: $\Phi = \frac{k \cdot A \cdot \Delta T}{L} = \frac{400 \times 0{,}0020 \times (100 - 0)}{0{,}50} = \frac{0{,}80 \times 100}{0{,}50} = \frac{80}{0{,}50} = 160 \\text{ Watts}$."
        ),
        (
            "Em relação à barra de cobre da questão anterior que conduz calor a uma taxa constante de $160 \\text{ Watts}$, qual é a quantidade total de energia térmica (em Joules e em calorias, considerando $1\\text{ cal} = 4{,}18\\text{ J}$) transferida de uma ponta para a outra durante 5 minutos ininterruptos?",
            [
                "$48.000 \\text{ Joules}$ (aproximadamente $11.483 \\text{ calorias}$).",
                "$800 \\text{ Joules}$ (aproximadamente $191 \\text{ calorias}$).",
                "$96.000 \\text{ Joules}$ (aproximadamente $22.966 \\text{ calorias}$).",
                "$16.000 \\text{ Joules}$ (aproximadamente $3.827 \\text{ calorias}$).",
                "$240.000 \\text{ Joules}$ (aproximadamente $57.416 \\text{ calorias}$)."
            ],
            "A",
            "Tempo em segundos: $\Delta t = 5 \\times 60 = 300 \\text{ s}$. Calor transferido: $Q = \Phi \cdot \Delta t = 160 \\text{ W} \\times 300 \\text{ s} = 48.000 \\text{ Joules}$. Em calorias: $Q = \frac{48.000 \\text{ J}}{4{,}184 \\text{ J/cal}} \\approx 11.472 \\text{ cal} \\approx 11.483 \\text{ calorias}$."
        ),
        (
            "Considere duas barras de mesmo comprimento e mesma secção transversal: a barra 1 é feita de alumínio ($k_1 = 200\\text{ W/(m}\\cdot\\text{K)}$) e a barra 2 é feita de ferro ($k_2 = 50\\text{ W/(m}\\cdot\\text{K)}$). Sob a mesma diferença de temperatura aplicada nas extremidades, qual é a razão matemática entre o fluxo de calor na barra de alumínio e o fluxo na barra de ferro ($\\Phi_{\\text{Al}} / \\Phi_{\\text{Fe}}$)?",
            [
                "$\\Phi_{\\text{Al}} / \\Phi_{\\text{Fe}} = 4{,}0$.",
                "$\\Phi_{\\text{Al}} / \\Phi_{\\text{Fe}} = 0{,}25$.",
                "$\\Phi_{\\text{Al}} / \\Phi_{\\text{Fe}} = 2{,}0$.",
                "$\\Phi_{\\text{Al}} / \\Phi_{\\text{Fe}} = 10{,}0$.",
                "$\\Phi_{\\text{Al}} / \\Phi_{\\text{Fe}} = 1{,}0$."
            ],
            "A",
            "Pela Lei de Fourier, para mesma geometria e gradiente de temperatura, o fluxo de calor é estritamente proporcional à condutividade térmica: $\\frac{\\Phi_{\\text{Al}}}{\\Phi_{\\text{Fe}}} = \\frac{k_{\\text{Al}}}{k_{\\text{Fe}}} = \\frac{200}{50} = 4{,}0$. O alumínio conduz calor 4 vezes mais rápido que o ferro."
        ),
        (
            "Uma parede de tijolos maciços de área $A = 10{,}0 \\text{ m}^2$, condutividade térmica $k = 0{,}60\\text{ W/(m}\\cdot\\text{K)}$ e espessura de $L = 0{,}15 \\text{ metro}$ separa uma casa mantida a $20^\\circ\\text{C}$ de um ambiente externo a $5^\\circ\\text{C}$. Qual é a taxa de perda de calor que atravessa a parede por condução térmica?",
            [
                "$600 \\text{ Watts}$.",
                "$900 \\text{ Watts}$.",
                "$300 \\text{ Watts}$.",
                "$150 \\text{ Watts}$.",
                "$1.200 \\text{ Watts}$."
            ],
            "A",
            "Gradiente térmico: $\Delta T = 20 - 5 = 15^\circ\text{C} = 15\text{ K}$. Aplicando a Lei de Fourier: $\Phi = \frac{k \cdot A \cdot \Delta T}{L} = \frac{0{,}60 \times 10{,}0 \times 15}{0{,}15} = \frac{90}{0{,}15} = 600 \\text{ Watts}$."
        ),
        (
            "Se os proprietários da casa da questão anterior decidirem revestir a parede com uma camada de $5{,}0 \\text{ cm}$ de poliestireno expandido (isopor, $k = 0{,}030\\text{ W/(m}\\cdot\\text{K)}$), qual será a resistência térmica isolada dessa camada de isolante ($R = L / k$)?",
            [
                "$R \\approx 1{,}67\\text{ m}^2\\cdot\\text{K/W}$.",
                "$R = 0{,}15\\text{ m}^2\\cdot\\text{K/W}$.",
                "$R = 6{,}00\\text{ m}^2\\cdot\\text{K/W}$.",
                "$R = 0{,}0015\\text{ m}^2\\cdot\\text{K/W}$.",
                "$R = 3{,}33\\text{ m}^2\\cdot\\text{K/W}$."
            ],
            "A",
            "A resistência térmica unitária de condução é dada pela razão entre a espessura e a condutividade: $R = \frac{L}{k} = \frac{0{,}050 \\text{ m}}{0{,}030 \\text{ W/(m}\cdot\text{K)}} \approx 1{,}667 \\approx 1{,}67\\text{ m}^2\\cdot\text{K/W}$."
        ),
        (
            "Um coletor solar térmico residencial possui placa absorvedora com área de $A = 2{,}0 \\text{ m}^2$. A irradiância solar que incide perpendicularmente sobre a placa ao meio-dia é de $I = 1.000 \\text{ W/m}^2$. Se a eficiência global de captação e transferência de calor para a água é de $\\eta = 70\\%$, qual é a potência térmica útil entregue à água?",
            [
                "$1.400 \\text{ Watts}$ (Joules por segundo).",
                "$2.000 \\text{ Watts}$.",
                "$700 \\text{ Watts}$.",
                "$2.800 \\text{ Watts}$.",
                "$1.000 \\text{ Watts}$."
            ],
            "A",
            "A potência solar total incidente é $P_{\\text{incidente}} = I \\cdot A = 1.000 \\text{ W/m}^2 \\times 2{,}0 \\text{ m}^2 = 2.000 \\text{ Watts}$. Com eficiência de $70\\%$: $P_{\\text{útil}} = 2.000 \\times 0{,}70 = 1.400 \\text{ Watts}$."
        ),
        (
            "Com a potência térmica de $1.400 \\text{ Watts}$ da questão anterior, se o coletor operar ininterruptamente durante 1 hora ($3.600 \\text{ s}$), quanto calor útil (em Joules e em calorias) terá sido transferido para a água do boiler?",
            [
                "$5.040.000 \\text{ Joules}$ (aproximadamente $1.205 \\text{ kcal}$).",
                "$1.400.000 \\text{ Joules}$ (aproximadamente $335 \\text{ kcal}$).",
                "$2.520.000 \\text{ Joules}$ (aproximadamente $602 \\text{ kcal}$).",
                "$10.080.000 \\text{ Joules}$ (aproximadamente $2.410 \\text{ kcal}$).",
                "$504.000 \\text{ Joules}$ (aproximadamente $120 \\text{ kcal}$)."
            ],
            "A",
            "Energia útil transferida: $Q = P \\cdot \Delta t = 1.400 \\text{ W} \\times 3.600 \\text{ s} = 5.040.000 \\text{ Joules} = 5{,}04 \\text{ MJ}$. Em calorias: $Q = \frac{5.040.000 \\text{ J}}{4{,}184 \\text{ J/cal}} \\approx 1.204.588 \\text{ cal} \\approx 1.205 \\text{ kcal}$."
        ),
        (
            "Em uma panela de ferro com fundo plano de área $A = 0{,}040 \\text{ m}^2$ ($400 \\text{ cm}^2$) e espessura de $L = 5{,}0 \\text{ mm}$ ($0{,}0050 \\text{ m}$), a face inferior está em contato com a chama a $120^\\circ\\text{C}$ e a face interna está em contato com água fervendo a $100^\\circ\\text{C}$. Sabendo que a condutividade térmica do ferro é $k = 50\\text{ W/(m}\\cdot\\text{K)}$, qual é o fluxo de calor por condução que atravessa o fundo da panela?",
            [
                "$8.000 \\text{ Watts}$.",
                "$4.000 \\text{ Watts}$.",
                "$2.000 \\text{ Watts}$.",
                "$16.000 \\text{ Watts}$.",
                "$800 \\text{ Watts}$."
            ],
            "A",
            "Diferença de temperatura através do metal: $\Delta T = 120 - 100 = 20^\circ\text{C}$. Pela Lei de Fourier: $\Phi = \frac{k \cdot A \cdot \Delta T}{L} = \frac{50 \times 0{,}040 \times 20}{0{,}0050} = \frac{40}{0{,}0050} = 8.000 \\text{ Watts}$."
        ),
        (
            "Com base no fluxo térmico de $8.000 \\text{ Watts}$ que entra na água da panela da questão anterior, se cada grama de água consome $L_v = 2.260 \\text{ J/g}$ ($540 \\text{ cal/g}$) para vaporizar, calcule a massa de água líquida que se transforma em vapor a cada minuto:",
            [
                "Aproximadamente $212 \\text{ gramas}$ de água vaporizada por minuto.",
                "Aproximadamente $50 \\text{ gramas}$ de água vaporizada por minuto.",
                "Aproximadamente $500 \\text{ gramas}$ de água vaporizada por minuto.",
                "Aproximadamente $100 \\text{ gramas}$ de água vaporizada por minuto.",
                "Aproximadamente $1.000 \\text{ gramas}$ de água vaporizada por minuto."
            ],
            "A",
            "Energia fornecida em 1 minuto ($60 \\text{ s}$): $Q = \Phi \cdot 60 = 8.000 \\text{ W} \\times 60 \\text{ s} = 480.000 \\text{ Joules}$. A massa vaporizada é: $m = \\frac{Q}{L_v} = \\frac{480.000 \\text{ J}}{2.260 \\text{ J/g}} \\approx 212{,}39 \\text{ g} \\approx 212 \\text{ gramas por minuto}$."
        ),
        (
            "Em um experimento de radiação térmica, uma placa quadrada de $0{,}50 \\text{ m} \\times 0{,}50 \\text{ m}$ (área $A = 0{,}25 \\text{ m}^2$) de corpo negro ideal (emissividade $\\epsilon = 1{,}0$) encontra-se a uma temperatura absoluta de $T = 400 \\text{ K}$. Sendo a constante de Stefan-Boltzmann $\\sigma = 5{,}67 \\times 10^{-8}\\text{ W/(m}^2\\text{K}^4)$, qual é a potência total de radiação eletromagnética emitida pela placa ($P = \\epsilon \\cdot \\sigma \\cdot A \\cdot T^4$)?",
            [
                "Aproximadamente $362{,}9 \\text{ Watts}$.",
                "Aproximadamente $725{,}8 \\text{ Watts}$.",
                "Aproximadamente $181{,}4 \\text{ Watts}$.",
                "Aproximadamente $1.451{,}5 \\text{ Watts}$.",
                "Aproximadamente $90{,}7 \\text{ Watts}$."
            ],
            "A",
            "Aplicando a Lei de Stefan-Boltzmann: $P = \epsilon \cdot \sigma \cdot A \cdot T^4 = 1{,}0 \times (5{,}67 \times 10^{-8}) \times 0{,}25 \times (400)^4$. Como $(400)^4 = 2{,}56 \times 10^{10} \\text{ K}^4$: $P = (5{,}67 \times 10^{-8}) \times 0{,}25 \times (2{,}56 \times 10^{10}) = 5{,}67 \times 0{,}25 \times 256 = 5{,}67 \times 64 = 362{,}88 \\text{ Watts} \\approx 362{,}9 \\text{ W}$."
        ),
        (
            "Ao analisar a condutividade térmica de tecidos biológicos, a gordura subcutânea humana possui $k \\approx 0{,}20\\text{ W/(m}\\cdot\\text{K)}$ e o músculo irrigado possui $k \\approx 0{,}50\\text{ W/(m}\\cdot\\text{K)}$. Em mamíferos marinhos como focas e baleias, uma espessa camada de gordura (blubber) com mais de $10 \\text{ cm}$ de espessura recobre o corpo. Qual é o papel dessa adaptação anatômica nas águas polares a zero grau?",
            [
                "A baixa condutividade e grande espessura da gordura impõem uma resistência térmica colossal, reduzindo drasticamente as perdas de calor por condução e mantendo os órgãos internos a cerca de 37°C.",
                "A gordura atua como motor de combustão que reage com a água salgada gerando calor nuclear.",
                "A gordura anula a força de empuxo permitindo que a foca durma no fundo do mar.",
                "A camada de gordura atrai os raios solares através da água para iluminar os órgãos.",
                "A gordura serve exclusivamente para armazenar oxigênio líquido para mergulhos longos."
            ],
            "A",
            "A água fria conduz calor cerca de 25 vezes mais rápido que o ar. A espessa camada de tecido adiposo ($L > 10\\text{ cm}$) com baixo $k$ atua como uma barreira térmica de alta resistência ($\Delta T / \Phi = L / kA$), viabilizando a endotermia estável em águas congelantes."
        ),
        (
            "Em uma noite de inverno sem vento e com céu perfeitamente limpo e estrelado, o orvalho sobre a grama de um campo aberto pode congelar e formar geada, mesmo que os termômetros de abrigo meteorológico registrem temperatura do ar de $+3^\\circ\\text{C}$. Qual mecanismo de transferência de calor é responsável por esse fenômeno?",
            [
                "A irradiação térmica para o céu limpo: a grama emite continuamente radiação infravermelha para o espaço cósmico frio e, sem nuvens para refletir calor de volta, resfria por perda radiativa líquida abaixo de 0°C.",
                "A condução de gelo que sobe espontaneamente do centro da Terra em noites claras.",
                "A convecção descendente de nitrogênio que congela a umidade da terra.",
                "O reflexo da luz da Lua que diminui a temperatura molecular da clorofila.",
                "O ar a três graus que absorve todo o hidrogênio da água líquida das folhas."
            ],
            "A",
            "O céu aberto noturno comporta-se como um sumidouro radiativo a temperaturas muito baixas. Corpos na superfície perdem calor por irradiação líquida para o espaço mais rápido do que o ar circundante consegue repor por condução/convecção, caindo abaixo de $0^\circ\text{C}$ e deflagrando geada com ar positivo."
        ),
        (
            "Em uma residência bioclimática com paredes de tijolo furado duplo, a câmara de ar interna possui espessura de $3{,}0 \\text{ cm}$. Por que projetistas de isolamento térmico evitam câmaras de ar excessivamente largas (maiores que 5 cm) entre duas paredes paralelas?",
            [
                "Porque em vãos largos o ar deixa de ficar estagnado e passa a circular espontaneamente em células de convecção natural, acelerando drasticamente o transporte de calor entre a parede quente e a fria.",
                "Porque o ar em excesso perde sua densidade e se transforma em vácuo instável.",
                "Porque paredes com vãos maiores que 5 cm desmoronam sob a pressão da luz do Sol.",
                "Porque o oxigênio acumulado no vão pega fogo espontaneamente no verão.",
                "Porque a condutividade térmica do ar dobra de valor quando o vão aumenta."
            ],
            "A",
            "Em vãos muito pequenos, a viscosidade do ar bloqueia o movimento convectivo, funcionando como excelente isolante ($k_{\\text{ar}} \\approx 0{,}026$). Em vãos grandes, a convecção natural entra em regime turbulento, criando um 'atalho' de transporte de calor que anula o benefício do isolamento."
        ),
        (
            "Por qual razão os radiadores de aquecimento e os dissipadores térmicos de processadores de computador (coolers) são projetados com dezenas de finas lâminas ou aletas metálicas estendidas?",
            [
                "Para maximizar a área superficial de contato ($A$) com o ar circundante, ampliando enormemente a taxa de transferência de calor por convecção e irradiação sem aumentar o volume do bloco.",
                "Para que os circuitos eletrônicos recebam mais eletricidade dos elétrons do ar.",
                "Para produzir som em alta frequência que afasta a poeira microscópica.",
                "Para que o peso do metal diminua permitindo que o computador flutue na mesa.",
                "Para canalizar a gravidade em direção ao núcleo de silício do chip."
            ],
            "A",
            "Tanto pela Lei do Resfriamento de Newton ($Q/t = h \\cdot A \\cdot \Delta T$) quanto pela de Fourier, o calor transferido para o ar é diretamente proporcional à área superficial ($A$). As aletas multiplicam a área exposta por dezenas de vezes, acelerando a dissipação térmica."
        ),
        (
            "Em um frigorífico industrial, as paredes da câmara fria são construídas com painéis isotérmicos do tipo 'sanduíche', compostos por duas chapas externas de aço e um núcleo espesso de espuma rígida de poliuretano expandido ($k = 0{,}022\\text{ W/(m}\\cdot\\text{K)}$) de $11 \\text{ cm}$ de espessura ($L = 0{,}11 \\text{ m}$). Calcule a taxa de calor que penetra por metro quadrado de parede quando a câmara está a $-20^\\circ\\text{C}$ e o ambiente externo a $+30^\\circ\\text{C}$:",
            [
                "Taxa de fluxo de calor de 10,0 Watts por metro quadrado.",
                "Taxa de fluxo de calor de 50,0 Watts por metro quadrado.",
                "Taxa de fluxo de calor de 2,2 Watts por metro quadrado.",
                "Taxa de fluxo de calor de 100,0 Watts por metro quadrado.",
                "Taxa de fluxo de calor de 0,5 Watt por metro quadrado."
            ],
            "A",
            "Diferença de temperatura: $\Delta T = 30 - (-20) = 50^\circ\text{C} = 50\text{ K}$. Fluxo por unidade de área ($q = \Phi / A$): $q = \frac{k \cdot \Delta T}{L} = \frac{0{,}022 \\text{ W/(m}\cdot\text{K)} \times 50 \text{ K}}{0{,}11 \text{ m}} = \frac{1{,}10}{0{,}11} = 10{,}0 \\text{ W/m}^2$."
        ),
        (
            "Uma pessoa segura uma barra de vidro em uma ponta e introduz a outra ponta em uma fogueira. Ela consegue segurar a barra por minutos sem queimar a mão. Se fizesse o mesmo com uma barra de cobre de mesmo tamanho, queimaria os dedos em poucos segundos. O que justifica esse comportamento?",
            [
                "A condutividade térmica do cobre é cerca de 400 vezes maior que a do vidro, propagando o calor por vibração e elétrons livres em segundos; o vidro conduz apenas por fônons lentos na rede desordenada.",
                "O vidro absorve todo o calor da fogueira transformando-o em luz transparente inofensiva.",
                "O cobre queima a mão por eletricidade estática acumulada pela fumaça da lenha.",
                "A fogueira não consegue aquecer o vidro porque o silício é imune a chamas.",
                "A pele da mão repele o calor do vidro por forças de repulsão atômica."
            ],
            "A",
            "O vidro é um sólido amorfo mau condutor ($k \\approx 1{,}0\\text{ W/mK}$) sem elétrons livres, demorando muito tempo para conduzir o calor; o cobre ($k \\approx 400\\text{ W/mK}$) propaga a onda térmica em velocidade altíssima via elétrons livres."
        ),
        (
            "Em relação ao mecanismo de funcionamento do termossifão em aquecedores solares térmicos, por qual razão o reservatório térmico (boiler de água quente) deve ser obrigatoriamente instalado em um nível físico superior ao das placas coletoras solares?",
            [
                "Para permitir a circulação espontânea por convecção natural: a água aquecida nas placas torna-se menos densa e sobe naturalmente para o boiler, enquanto a água mais fria e densa do fundo do boiler desce para as placas.",
                "Para evitar que a gravidade empurre a água quente de volta para os canos da rua.",
                "Para que o boiler receba luz solar direta através de sua tampa metálica.",
                "Porque a água quente evapora se for mantida abaixo da linha do horizonte.",
                "Para diminuir a pressão hidrostática sobre as torneiras e chuveiros do imóvel."
            ],
            "A",
            "O termossifão opera por convecção em circuito fechado sem bomba elétrica. A água aquecida na placa solar fica menos densa e sobe para o boiler posicionado acima; a água fria mais densa desce pela tubulação de retorno até o fundo da placa, gerando circulação perpétua durante o dia."
        ),
        (
            "Um cobertor térmico de emergência de folha de alumínio metalizada e polietileno (manta aluminizada de resgate), de espessura micrométrica e peso ínfimo, é utilizado para socorrer vítimas de hipotermia em montanhas e acidentes. Qual é o princípio físico que torna essa fina folha brilhante tão incrivelmente eficaz?",
            [
                "Sua superfície metalizada de alta refletividade reflete mais de 90% da radiação térmica infravermelha emitida pelo corpo da vítima de volta para ela, e a barreira impermeável bloqueia correntes de ar e convecção.",
                "A folha de alumínio gera calor atômico ativo ao entrar em contato com o sangue da vítima.",
                "O plástico fino atrai o calor do sol convertendo os raios ultravioleta em fogo líquido.",
                "A manta funciona como condutora que transfere calor da terra para o corpo por gravidade.",
                "Ela não possui efeito real, sendo utilizada apenas para sinalização visual de helicópteros."
            ],
            "A",
            "O corpo de uma vítima perde enorme quantidade de calor por radiação infravermelha ($\sim 100\\text{ W}$) e por convecção do vento. A película metalizada atua como um espelho refletor térmico que rebate o infravermelho e bloqueia a evaporação do suor e o vento convectivo."
        ),
        (
            "Em um estudo de termodinâmica de fogões, uma chaleira metálica sem tampa contendo água fervente perde calor em ritmo acelerado para o ar ambiente da cozinha. Quais são as duas principais formas de perda térmica que ocorrem pela abertura superior desprovida de tampa?",
            [
                "Convecção térmica de ar úmido e perda massiva de calor latente por evaporação e escape de vapor d'água.",
                "Condução térmica do metal para a fumaça e dilatação molecular centrípeta.",
                "Radiação nuclear espontânea e reflexão eletrostática de nêutrons.",
                "Fissão molecular de hidrogênio e empuxo de gases nobres.",
                "Sublimação de cristais de ferro e fusão anômala da água."
            ],
            "A",
            "Pela boca aberta da chaleira, a perda dominante dá-se por convecção livre de massas de vapor ascendente e, sobretudo, pela remoção colossal de calor latente de vaporização ($L_v \\approx 2.260\\text{ J/g}$) que escapa continuamente para o ambiente."
        ),
        (
            "Considere que um iglu construído com blocos compactos de neve pelos inuítes no Ártico consegue manter o ambiente interno a cerca de $+10^\\circ\\text{C}$ a $+15^\\circ\\text{C}$ mesmo quando a temperatura externa atinge tórridos $-40^\\circ\\text{C}$ com ventos uivantes. Qual propriedade física da neve compactada viabiliza esse milagre térmico?",
            [
                "A neve compactada é composta por cerca de 90% a 95% de minúsculas bolsas de ar estagnado presas entre os cristais de gelo, constituindo um extraordinário isolante térmico que retém o calor corporal dos habitantes.",
                "O gelo da neve queima quimicamente ao reagir com a respiração humana liberando calor.",
                "A neve atrai a gravidade da Terra aquecendo o chão do iglu por compressão magmática.",
                "O formato hemisférico do iglu atua como uma lente parabólica que foca a luz das estrelas.",
                "Não é verdade, o interior do iglu permanece rigorosamente a menos quarenta graus."
            ],
            "A",
            "A neve recém-compactada não é um bloco maciço de gelo cristalino, mas uma matriz porosa que retém ar estático em abundância ($k \\approx 0{,}10\\text{ W/mK}$). O calor metabólico liberado pelos corpos humanos e por lamparinas de óleo fica confinado no interior da cúpula, incapaz de escapar pela espessa barreira isolante de neve."
        )
    ]

    # 20 Questões Difíceis (q41 a q60) com Etapas 1 e 2
    dificeis = [
        (
            "Uma parede composta de isolamento de um forno industrial é formada por duas camadas justapostas em série perfeitamente aderidas: uma camada interna de tijolos refratários de espessura $L_1 = 0{,}10 \\text{ metro}$ e condutividade $k_1 = 1{,}00\\text{ W/(m}\\cdot\\text{K)}$ e uma camada externa de manta de lã de rocha de espessura $L_2 = 0{,}050 \\text{ metro}$ e condutividade $k_2 = 0{,}040\\text{ W/(m}\\cdot\\text{K)}$. A face interna do tijolo está em contato com os gases do forno a $T_{\\text{int}} = 800^\\circ\\text{C}$ e a face externa da manta está a $T_{\\text{ext}} = 50^\\circ\\text{C}$. Em regime estacionário unidimensional, calcule a resistência térmica total de condução por unidade de área ($R_{\\text{total}} = R_1 + R_2$), o fluxo de calor por metro quadrado ($q$) e determine a temperatura na interface de contato ($T_{\\text{interface}}$) entre o tijolo e a lã de rocha:",
            [
                "Resistência total de 1,35 m²·K/W, Fluxo de 555,6 W/m² e Temperatura na interface de aproximadamente 744,4°C.",
                "Resistência total de 0,50 m²·K/W, Fluxo de 1.500 W/m² e Temperatura na interface de 400,0°C.",
                "Resistência total de 2,00 m²·K/W, Fluxo de 375,0 W/m² e Temperatura na interface de 650,0°C.",
                "Resistência total de 1,00 m²·K/W, Fluxo de 750,0 W/m² e Temperatura na interface de 500,0°C.",
                "Resistência total de 3,25 m²·K/W, Fluxo de 230,8 W/m² e Temperatura na interface de 780,0°C."
            ],
            "A",
            r"**Etapa 1: Cálculo das resistências térmicas individuais e da resistência total.**" + "\n" + r"A resistência térmica condutiva por unidade de área ($R = L / k$) para cada camada é:" + "\n" + r"1. Camada de tijolo refratário:" + "\n" + r"$$R_1 = \frac{L_1}{k_1} = \frac{0{,}10 \text{ m}}{1{,}00 \text{ W/(m}\cdot\text{K)}} = 0{,}10 \text{ m}^2\cdot\text{K/W}$$" + "\n" + r"2. Camada de lã de rocha:" + "\n" + r"$$R_2 = \frac{L_2}{k_2} = \frac{0{,}050 \text{ m}}{0{,}040 \text{ W/(m}\cdot\text{K)}} = 1{,}25 \text{ m}^2\cdot\text{K/W}$$" + "\n" + r"A resistência térmica total em série é:" + "\n" + r"$$R_{\text{total}} = R_1 + R_2 = 0{,}10 + 1{,}25 = 1{,}35 \text{ m}^2\cdot\text{K/W}$$",
            r"**Etapa 2: Determinação do fluxo contínuo de calor e temperatura da interface.**" + "\n" + r"A diferença global de temperatura através da parede composta é:" + "\n" + r"$$\Delta T = T_{\text{int}} - T_{\text{ext}} = 800^\circ\text{C} - 50^\circ\text{C} = 750^\circ\text{C} = 750\text{ K}$$" + "\n" + r"O fluxo contínuo de calor por unidade de área em regime estacionário é:" + "\n" + r"$$q = \frac{\Delta T}{R_{\text{total}}} = \frac{750 \text{ K}}{1{,}35 \text{ m}^2\cdot\text{K/W}} \approx 555{,}56 \text{ W/m}^2 \approx 555{,}6 \text{ W/m}^2$$" + "\n" + r"O fluxo que atravessa a primeira camada (tijolo) é o mesmo $q$:" + "\n" + r"$$q = \frac{T_{\text{int}} - T_{\text{interface}}}{R_1} \implies 555{,}56 = \frac{800 - T_{\text{interface}}}{0{,}10}$$" + "\n" + r"$$800 - T_{\text{interface}} = 555{,}56 \times 0{,}10 = 55{,}56^\circ\text{C} \implies T_{\text{interface}} = 800 - 55{,}56 = 744{,}44^\circ\text{C} \approx 744{,}4^\circ\text{C}$$" + "\n" + r"A interface permanece a altíssimos $744{,}4^\circ\text{C}$ porque a lã de rocha oferece mais de $92\%$ de toda a resistência térmica da parede composta, justificando seu uso em isolamento industrial."
        ),
        (
            "Em uma análise analítica do Vaso de Dewar (garrafa térmica), um café quente a $T_1 = 90^\\circ\\text{C} = 363\\text{ K}$ está contido em um frasco cilíndrico de área superficial $A = 0{,}080 \\text{ m}^2$. A parede externa da garrafa está a $T_2 = 20^\\circ\\text{C} = 293\\text{ K}$. O vácuo perfeito entre as paredes anula a condução e a convecção, restando apenas a irradiação térmica. As duas paredes opostas de vidro possuem revestimento espelhado com emissividade $\\epsilon = 0{,}050$ cada (fórmula de superfícies paralelas infinitas: $\\epsilon_{\\text{efetivo}} = \\frac{\\epsilon}{2 - \\epsilon}$). Sendo $\\sigma = 5{,}67 \\times 10^{-8}\\text{ W/(m}^2\\text{K}^4)$, calcule a emissividade efetiva do sistema espelhado e a taxa líquida de perda de calor por irradiação (em Watts):",
            [
                "Emissividade efetiva de aproximadamente 0,0256 e Taxa de perda por irradiação de aproximadamente 1,16 Watts.",
                "Emissividade efetiva de 0,0500 e Taxa de perda de 50,0 Watts.",
                "Emissividade efetiva de 0,1000 e Taxa de perda de 12,5 Watts.",
                "Emissividade efetiva de 0,0100 e Taxa de perda de 0,10 Watt.",
                "Emissividade efetiva de 0,5000 e Taxa de perda de 120,0 Watts."
            ],
            "A",
            r"**Etapa 1: Cálculo da emissividade efetiva do sistema de reflexões mútuas.**" + "\n" + r"Para duas superfícies paralelas com emissividades idênticas $\epsilon = 0{,}050$:" + "\n" + r"$$\epsilon_{\text{efetivo}} = \frac{1}{\frac{1}{\epsilon} + \frac{1}{\epsilon} - 1} = \frac{\epsilon}{2 - \epsilon} = \frac{0{,}050}{2 - 0{,}050} = \frac{0{,}050}{1{,}950} \approx 0{,}02564 \approx 0{,}0256$$",
            r"**Etapa 2: Determinação da taxa líquida de irradiação em Watts.**" + "\n" + r"A perda líquida por irradiação através da área $A = 0{,}080 \text{ m}^2$ é:" + "\n" + r"$$\Phi_{\text{rad}} = \epsilon_{\text{efetivo}} \cdot \sigma \cdot A \cdot \left( T_1^4 - T_2^4 \right)$$" + "\n" + r"Calculando as temperaturas absolutas elevadas à quarta potência:" + "\n" + r"$$T_1^4 = (363)^4 \approx 1{,}7364 \times 10^{10} \text{ K}^4$$" + "\n" + r"$$T_2^4 = (293)^4 \approx 7{,}3698 \times 10^9 \text{ K}^4$$" + "\n" + r"$$\Delta(T^4) = 1{,}7364 \times 10^{10} - 0{,}7370 \times 10^{10} \approx 9{,}994 \times 10^9 \text{ K}^4 \approx 1{,}00 \times 10^{10} \text{ K}^4$$" + "\n" + r"Substituindo os valores na equação:" + "\n" + r"$$\Phi_{\text{rad}} = 0{,}02564 \times (5{,}67 \times 10^{-8}) \times 0{,}080 \times (9{,}994 \times 10^9) \approx 1{,}162 \text{ Watts} \approx 1{,}16 \text{ W}$$" + "\n" + r"A garrafa térmica dissipa míseros $1{,}16 \text{ Joules por segundo}$, permitindo que 1 litro de café perca menos de $1^\circ\text{C}$ por hora, comprovando o triunfo de seu design termodinâmico."
        ),
        (
            "Em uma estufa solar de vidro de alto desempenho (efeito estufa técnico), o teto de vidro possui área de $A = 50{,}0 \\text{ m}^2$. A irradiância solar que incide e atravessa o vidro é de $I = 600 \\text{ W/m}^2$, sendo $80\\%$ absorvida pelo piso e plantas do interior ($P_{\\text{absorvida}} = 24.000 \\text{ Watts}$). A perda de calor da estufa para o ar externo ocorre exclusivamente por condução e convecção através do teto de vidro com coeficiente global de transferência de calor $U = 4{,}0\\text{ W/(m}^2\\cdot\\text{K)}$. Se a temperatura externa do ar é de $T_{\\text{ext}} = 10^\\circ\\text{C}$, qual será a temperatura interna de equilíbrio da estufa no regime estacionário?",
            [
                "Temperatura interna de equilíbrio de 130,0°C (elevação de 120°C acima do ambiente).",
                "Temperatura interna de equilíbrio de 40,0°C.",
                "Temperatura interna de equilíbrio de 25,0°C.",
                "Temperatura interna de equilíbrio de 70,0°C.",
                "Temperatura interna de equilíbrio de 55,0°C."
            ],
            "A",
            r"**Etapa 1: Equilíbrio térmico entre ganho solar e perda convectiva/condutiva.**" + "\n" + r"Em regime permanente estacionário, a potência solar líquida absorvida no interior da estufa deve ser rigorosamente igual à potência perdida através do vidro para o exterior:" + "\n" + r"$$P_{\text{ganho}} = P_{\text{perda}} \implies 24.000 \text{ W} = U \cdot A \cdot (T_{\text{int}} - T_{\text{ext}})$$",
            r"**Etapa 2: Determinação da temperatura interna estacionária.**" + "\n" + r"Substituindo a área $A = 50{,}0 \text{ m}^2$ e o coeficiente global $U = 4{,}0 \text{ W/(m}^2\cdot\text{K)}$:" + "\n" + r"$$24.000 = (4{,}0 \times 50{,}0) \cdot (T_{\text{int}} - 10) \implies 24.000 = 200 \cdot (T_{\text{int}} - 10)$$" + "\n" + r"$$T_{\text{int}} - 10 = \frac{24.000}{200} = 120^\circ\text{C} \implies T_{\text{int}} = 120 + 10 = 130{,}0^\circ\text{C}$$" + "\n" + r"Se não houver ventilação forçada de janelas para descarregar o calor por convecção livre, a estufa superaqueceria a letais $130^\circ\text{C}$, ilustrando por que estufas agrícolas requerem aberturas automáticas de exaustão."
        ),
        (
            "Em um estudo de engenharia criogênica, um tanque esférico de raio interno $r_1 = 0{,}50 \\text{ metro}$ que armazena oxigênio líquido a $-183^\\circ\\text{C}$ ($90\\text{ K}$) é isolado termicamente com uma camada esférica concêntrica de aerogel de sílica de raio externo $r_2 = 0{,}60 \\text{ metro}$ (espessura de $10 \\text{ cm}$) e condutividade térmica extraordinariamente baixa $k = 0{,}015\\text{ W/(m}\\cdot\\text{K)}$. A superfície externa do aerogel está a $+27^\\circ\\text{C}$ ($300\\text{ K}$). Para uma casca esférica, a resistência térmica condutiva é dada por $R_{\\text{esfera}} = \\frac{1}{4\\pi k} \\left( \\frac{1}{r_1} - \\frac{1}{r_2} \\right)$. Calcule a resistência térmica da casca de aerogel e a taxa de calor (em Watts) que entra no oxigênio líquido:",
            [
                "Resistência térmica de aproximadamente 1,768 K/W e Taxa contínua de calor de aproximadamente 118,8 Watts.",
                "Resistência térmica de 0,500 K/W e Taxa contínua de calor de 420,0 Watts.",
                "Resistência térmica de 5,000 K/W e Taxa contínua de calor de 42,0 Watts.",
                "Resistência térmica de 0,100 K/W e Taxa contínua de calor de 2.100,0 Watts.",
                "Resistência térmica de 10,000 K/W e Taxa contínua de calor de 21,0 Watts."
            ],
            "A",
            r"**Etapa 1: Cálculo da resistência térmica condutiva da geometria esférica concêntrica.**" + "\n" + r"Substituindo os raios $r_1 = 0{,}50 \text{ m}$ e $r_2 = 0{,}60 \text{ m}$ e $k = 0{,}015 \text{ W/(m}\cdot\text{K)}$:" + "\n" + r"$$\frac{1}{r_1} - \frac{1}{r_2} = \frac{1}{0{,}50} - \frac{1}{0{,}60} = 2{,}000 - 1{,}667 = 0{,}3333 \text{ m}^{-1}$$" + "\n" + r"$$4\pi k = 4 \times 3{,}14159 \times 0{,}015 \approx 0{,}1885 \text{ W/(m}\cdot\text{K)}$$" + "\n" + r"$$R_{\text{esfera}} = \frac{0{,}3333}{0{,}1885} \approx 1{,}7682 \text{ K/W}$$",
            r"**Etapa 2: Determinação da taxa de penetração de calor no oxigênio criogênico.**" + "\n" + r"O gradiente térmico da superfície externa para o oxigênio líquido é:" + "\n" + r"$$\Delta T = 300 \text{ K} - 90 \text{ K} = 210 \text{ K}$$" + "\n" + r"A taxa contínua de fluxo de calor que atravessa o isolante é:" + "\n" + r"$$\Phi = \frac{\Delta T}{R_{\text{esfera}}} = \frac{210 \text{ K}}{1{,}7682 \text{ K/W}} \approx 118{,}76 \text{ Watts} \approx 118{,}8 \text{ W}$$" + "\n" + r"A camada de apenas 10 cm de aerogel mantém a taxa de ebulição do oxigênio líquido incrivelmente baixa em um ambiente externo quente."
        ),
        (
            "Um aquecedor solar com termossifão eleva a temperatura de um tanque de $200 \\text{ litros}$ de água ($200 \\text{ kg}$, $c = 4.184\\text{ J/(kg}\\cdot^\\circ\\text{C)}$) de $20^\\circ\\text{C}$ para $55^\\circ\\text{C}$ ao longo de 6 horas de insolação diária. A área total de placas coletoras é de $A = 3{,}0 \\text{ m}^2$ e a irradiância solar média incidente durante as 6 horas é de $I = 750 \\text{ W/m}^2$. Calcule a quantidade de calor útil armazenada na água em megajoules e determine a eficiência térmica média global ($\\eta$) do sistema de aquecimento solar:",
            [
                "Calor útil armazenado de 29,29 MJ e Eficiência média global de aproximadamente 60,3%.",
                "Calor útil armazenado de 15,00 MJ e Eficiência média global de 35,0%.",
                "Calor útil armazenado de 48,60 MJ e Eficiência média global de 100%.",
                "Calor útil armazenado de 20,00 MJ e Eficiência média global de 41,2%.",
                "Calor útil armazenado de 58,58 MJ e Eficiência média global de 80,5%."
            ],
            "A",
            r"**Etapa 1: Cálculo da energia térmica útil absorvida pela massa de água.**" + "\n" + r"A elevação de temperatura da água é $\Delta T = 55 - 20 = 35^\circ\text{C}$." + "\n" + r"O calor útil acumulado no boiler é:" + "\n" + r"$$Q_{\text{útil}} = m \cdot c \cdot \Delta T = 200 \text{ kg} \times 4.184 \text{ J/(kg}\cdot^\circ\text{C)} \times 35^\circ\text{C} = 29.288.000 \text{ Joules} \approx 29{,}29 \text{ MJ}$$",
            r"**Etapa 2: Determinação da energia solar total incidente e eficiência do sistema.**" + "\n" + r"O tempo de insolação em segundos é $\Delta t = 6 \times 3.600 \text{ s} = 21.600 \text{ segundos}$." + "\n" + r"A potência solar média incidente é $P_{\text{solar}} = I \cdot A = 750 \text{ W/m}^2 \times 3{,}0 \text{ m}^2 = 2.250 \text{ Watts}$." + "\n" + r"A energia solar total disponibilizada pelo Sol no período é:" + "\n" + r"$$E_{\text{incidente}} = P_{\text{solar}} \cdot \Delta t = 2.250 \text{ W} \times 21.600 \text{ s} = 48.600.000 \text{ Joules} = 48{,}60 \text{ MJ}$$" + "\n" + r"A eficiência térmica média do coletor solar é:" + "\n" + r"$$\eta = \frac{Q_{\text{útil}}}{E_{\text{incidente}}} = \frac{29{,}288 \text{ MJ}}{48{,}600 \text{ MJ}} \approx 0{,}6026 \approx 60{,}3\%$$"
        ),
        (
            "Em uma residência no Alasca com temperatura interna de $20^\\circ\\text{C}$ e externa de $-20^\\circ\\text{C}$ (gradiente $\\Delta T = 40\\text{ K}$), compara-se a perda de calor de uma janela de vidro simples ($L = 4{,}0 \\text{ mm}$, $k = 0{,}80\\text{ W/(m}\\cdot\\text{K)}$, resistência superficial desprezada para simplificar) com uma janela de vidro duplo composta por duas lâminas de $4{,}0 \\text{ mm}$ de vidro separadas por uma câmara de ar estagnado de $12{,}0 \\text{ mm}$ ($k_{\\text{ar}} = 0{,}024\\text{ W/(m}\\cdot\\text{K)}$). Sendo a área da janela $A = 2{,}0 \\text{ m}^2$, calcule o fluxo de calor perdido pela janela simples e o fluxo de calor perdido pela janela dupla:",
            [
                "Janela simples perde 16.000 Watts; Janela dupla perde apenas cerca de 156,9 Watts (redução de mais de 99% na perda de calor).",
                "Janela simples perde 2.000 Watts; Janela dupla perde 1.000 Watts.",
                "Janela simples perde 8.000 Watts; Janela dupla perde 4.000 Watts.",
                "Janela simples perde 500 Watts; Janela dupla perde 50 Watts.",
                "Ambas as janelas perdem exatamente a mesma quantidade de calor."
            ],
            "A",
            r"**Etapa 1: Cálculo da perda na janela de vidro simples.**" + "\n" + r"Resistência do vidro simples de 4 mm: $R_{\text{simples}} = \frac{L}{k} = \frac{0{,}004 \text{ m}}{0{,}80 \text{ W/mK}} = 0{,}0050 \text{ m}^2\text{K/W}$." + "\n" + r"A perda de calor na janela simples de $2{,}0 \text{ m}^2$ seria:" + "\n" + r"$$\Phi_{\text{simples}} = \frac{A \cdot \Delta T}{R_{\text{simples}}} = \frac{2{,}0 \text{ m}^2 \times 40 \text{ K}}{0{,}0050 \text{ m}^2\text{K/W}} = \frac{80}{0{,}0050} = 16.000 \text{ Watts}$$",
            r"**Etapa 2: Cálculo da resistência e perda na janela com vidro duplo e câmara de ar.**" + "\n" + r"A resistência total é a soma das resistências dos dois vidros e da lâmina de ar:" + "\n" + r"$$R_{\text{ar}} = \frac{L_{\text{ar}}}{k_{\text{ar}}} = \frac{0{,}012 \text{ m}}{0{,}024 \text{ W/mK}} = 0{,}5000 \text{ m}^2\text{K/W}$$" + "\n" + r"$$R_{\text{duplo}} = R_{\text{vidro1}} + R_{\text{ar}} + R_{\text{vidro2}} = 0{,}0050 + 0{,}5000 + 0{,}0050 = 0{,}5100 \text{ m}^2\text{K/W}$$" + "\n" + r"A perda de calor na janela dupla é:" + "\n" + r"$$\Phi_{\text{duplo}} = \frac{A \cdot \Delta T}{R_{\text{duplo}}} = \frac{2{,}0 \text{ m}^2 \times 40 \text{ K}}{0{,}5100 \text{ m}^2\text{K/W}} = \frac{80}{0{,}5100} \approx 156{,}86 \text{ Watts} \approx 156{,}9 \text{ W}$$" + "\n" + r"A câmara de ar de apenas 12 mm reduz a perda de calor de avassaladores 16 kW para apenas cerca de 157 W, comprovando a eficácia revolucionária do ar confinado na arquitetura ártica."
        ),
        (
            "Em uma linha de transmissão de vapor superaquecido a $250^\\circ\\text{C}$, um tubo cilíndrico de aço de raio externo $r_1 = 5{,}0 \\text{ cm}$ ($0{,}050 \\text{ m}$) e comprimento $L = 20{,}0 \\text{ metros}$ deve ser revestido com isolamento térmico de lã de rocha ($k = 0{,}040\\text{ W/(m}\\cdot\\text{K)}$) até um raio externo de $r_2 = 10{,}0 \\text{ cm}$ ($0{,}100 \\text{ m}$). A superfície externa do isolamento fica exposta ao ar a $25^\\circ\\text{C}$. A resistência térmica radial de um cilindro oco é dada por $R_{\\text{cilindro}} = \\frac{\\ln(r_2 / r_1)}{2\\pi k L}$. Calcule a resistência térmica do isolamento cilíndrico e a taxa contínua de perda de calor ao longo dos 20 metros de tubulação:",
            [
                "Resistência térmica de aproximadamente 0,1379 K/W e Taxa de perda de aproximadamente 1.631 Watts.",
                "Resistência térmica de 0,5000 K/W e Taxa de perda de 450 Watts.",
                "Resistência térmica de 0,0500 K/W e Taxa de perda de 4.500 Watts.",
                "Resistência térmica de 1,0000 K/W e Taxa de perda de 225 Watts.",
                "Resistência térmica de 0,0100 K/W e Taxa de perda de 22.500 Watts."
            ],
            "A",
            r"**Etapa 1: Aplicação da resistência térmica condutiva para geometria cilíndrica.**" + "\n" + r"Razão entre os raios externo e interno: $r_2 / r_1 = 10{,}0 / 5{,}0 = 2{,}0$." + "\n" + r"O logaritmo natural de 2 é $\ln(2) \approx 0{,}69315$." + "\n" + r"O denominador da fórmula é:" + "\n" + r"$$2\pi \cdot k \cdot L = 2 \times 3{,}14159 \times 0{,}040 \text{ W/(m}\cdot\text{K)} \times 20{,}0 \text{ m} \approx 5{,}0265 \text{ W/K}$$" + "\n" + r"A resistência térmica do cilindro isolante é:" + "\n" + r"$$R_{\text{cilindro}} = \frac{\ln(r_2/r_1)}{2\pi k L} = \frac{0{,}69315}{5{,}0265} \approx 0{,}13789 \text{ K/W} \approx 0{,}1379 \text{ K/W}$$",
            r"**Etapa 2: Determinação da taxa de fluxo de calor dissipado.**" + "\n" + r"O gradiente térmico entre o vapor no interior e a superfície externa é:" + "\n" + r"$$\Delta T = 250^\circ\text{C} - 25^\circ\text{C} = 225^\circ\text{C} = 225\text{ K}$$" + "\n" + r"A taxa de calor que escapa continuamente é:" + "\n" + r"$$\Phi = \frac{\Delta T}{R_{\text{cilindro}}} = \frac{225 \text{ K}}{0{,}13789 \text{ K/W}} \approx 1.631{,}7 \text{ Watts} \approx 1.631 \text{ W}$$" + "\n" + r"A tubulação dissipa cerca de $1{,}63 \text{ kW}$ ao longo de seus 20 metros, evitando perdas energéticas gigantescas que ocorreriam no tubo de aço sem revestimento."
        ),
        (
            "Um satélite de telecomunicações em órbita geoestacionária possui corpo esférico de raio $R = 1{,}00 \\text{ metro}$ (área total da esfera $A = 4\pi R^2 \\approx 12{,}57 \\text{ m}^2$). No espaço, sem atmosfera, as únicas trocas térmicas dão-se por irradiação: o satélite intercepta radiação solar em sua secção transversal ($A_{\\text{sombra}} = \pi R^2 \\approx 3{,}14 \\text{ m}^2$) com constante solar de $S_0 = 1.360 \\text{ W/m}^2$, e seus equipamentos eletrônicos internos dissipam $P_{\\text{eletr}} = 500 \\text{ Watts}$. A superfície externa do satélite possui absortividade solar $\\alpha = 0{,}20$ e emissividade infravermelha $\\epsilon = 0{,}80$. Calcule a potência térmica total de entrada e a temperatura média de equilíbrio radiativo do satélite ($T_e$) no espaço pela Lei de Stefan-Boltzmann:",
            [
                "Potência total absorvida de 1.354 Watts e Temperatura de equilíbrio de aproximadamente 221,4 K (cerca de -51,8°C).",
                "Potência total absorvida de 4.770 Watts e Temperatura de equilíbrio de 350,0 K (+77,0°C).",
                "Potência total absorvida de 500 Watts e Temperatura de equilíbrio de 150,0 K (-123,0°C).",
                "Potência total absorvida de 2.000 Watts e Temperatura de equilíbrio de 273,1 K (0,0°C).",
                "Potência total absorvida de 1.000 Watts e Temperatura de equilíbrio de 190,0 K (-83,0°C)."
            ],
            "A",
            r"**Etapa 1: Balanço de potência térmica de entrada no satélite.**" + "\n" + r"Potência solar absorvida na secção reta projetada:" + "\n" + r"$$P_{\text{solar}} = \alpha \cdot S_0 \cdot (\pi R^2) = 0{,}20 \times 1.360 \text{ W/m}^2 \times (3{,}14159 \times 1{,}0^2) \approx 0{,}20 \times 1.360 \times 3{,}1416 \approx 854{,}5 \text{ Watts}$$" + "\n" + r"Potência total gerada e absorvida (solar + eletrônica interna):" + "\n" + r"$$P_{\text{entrada}} = P_{\text{solar}} + P_{\text{eletr}} = 854{,}5 + 500 = 1.354{,}5 \text{ Watts} \approx 1.354 \text{ W}$$",
            r"**Etapa 2: Determinação da temperatura de equilíbrio radiativo em toda a área esférica.**" + "\n" + r"O satélite irradia calor para o espaço frio ($0\text{ K}$) através de toda a sua área superficial esférica ($A = 4\pi R^2 = 12{,}566 \text{ m}^2$):" + "\n" + r"$$P_{\text{emitida}} = \epsilon \cdot \sigma \cdot A \cdot T_e^4$$" + "\n" + r"Igualando entrada e saída ($P_{\text{entrada}} = P_{\text{emitida}}$):" + "\n" + r"$$1.354{,}5 = 0{,}80 \times (5{,}67 \times 10^{-8}) \times 12{,}566 \times T_e^4$$" + "\n" + r"$$1.354{,}5 = 5{,}70 \times 10^{-7} \cdot T_e^4 \implies T_e^4 = \frac{1.354{,}5}{5{,}70 \times 10^{-7}} \approx 2{,}376 \times 10^9 \text{ K}^4$$" + "\n" + r"Extraindo a raiz quarta:" + "\n" + r"$$T_e = \sqrt[4]{2{,}376 \times 10^9} \approx 221{,}4 \text{ K}$$" + "\n" + r"Convertendo para Celsius: $T_C = 221{,}4 - 273{,}15 = -51{,}8^\circ\text{C}$. Engenheiros espaciais utilizam aquecedores e mantas multicamadas (MLI) para manter os circuitos dentro de faixas operacionais seguras entre $0^\circ\text{C}$ e $+40^\circ\text{C}$."
        ),
        (
            "Em um dissipador de calor de alumínio com microaletas acoplado sobre a CPU de um servidor de inteligência artificial, o chip gera uma potência térmica dissipada de $P = 150 \\text{ Watts}$. A base do dissipador tem área de $A = 0{,}0025 \\text{ m}^2$ ($25 \\text{ cm}^2$) e as aletas aumentam a área superficial total em contato com o ar forçado da ventoinha para $A_{\\text{total}} = 0{,}10 \\text{ m}^2$. O coeficiente de convecção forçada do ar é $h = 60\\text{ W/(m}^2\\cdot\\text{K)}$. Se o ar no interior do gabinete do servidor está a $T_{\\text{ar}} = 35^\\circ\\text{C}$, qual será a temperatura da superfície das aletas do dissipador em regime permanente pela Lei do Resfriamento de Newton ($P = h \\cdot A_{\\text{total}} \\cdot (T_{\\text{aleta}} - T_{\\text{ar}})$)?",
            [
                "Temperatura das aletas de 60,0°C (elevação de 25°C acima do ar interno).",
                "Temperatura das aletas de 95,0°C.",
                "Temperatura das aletas de 45,0°C.",
                "Temperatura das aletas de 110,0°C.",
                "Temperatura das aletas de 35,0°C."
            ],
            "A",
            r"**Etapa 1: Aplicação da Lei de Resfriamento de Newton para convecção forçada.**" + "\n" + r"A taxa contínua de remoção de calor por convecção forçada de fluido em movimento é dada por:" + "\n" + r"$$P = h \cdot A_{\text{total}} \cdot \Delta T$$" + "\n" + r"Substituindo a potência de $150 \text{ W}$, a área aletada de $0{,}10 \text{ m}^2$ e $h = 60 \text{ W/(m}^2\cdot\text{K)}$:" + "\n" + r"$$150 = 60 \times 0{,}10 \times \Delta T \implies 150 = 6{,}0 \cdot \Delta T$$",
            r"**Etapa 2: Determinação da elevação e temperatura final da CPU.**" + "\n" + r"Calculando a diferença de temperatura necessária:" + "\n" + r"$$\Delta T = \frac{150}{6{,}0} = 25{,}0^\circ\text{C} = 25{,}0\text{ K}$$" + "\n" + r"A temperatura estável atingida pelas aletas do cooler é:" + "\n" + r"$$T_{\text{aleta}} = T_{\text{ar}} + \Delta T = 35{,}0^\circ\text{C} + 25{,}0^\circ\text{C} = 60{,}0^\circ\text{C}$$" + "\n" + r"Graças à convecção forçada e à grande área das aletas, a CPU opera confortavelmente a $60^\circ\text{C}$, bem abaixo de seu limite crítico de estrangulamento térmico ($95^\circ\text{C}$)."
        ),
        (
            "Em um estudo de eficiência energética residencial em Curitiba, uma casa possui laje de teto de concreto de área $A = 100{,}0 \\text{ m}^2$ e espessura de $L = 0{,}12 \\text{ metro}$ ($k_{\\text{concreto}} = 1{,}20\\text{ W/(m}\\cdot\\text{K)}$). Durante o inverno, a casa é mantida a $20^\\circ\\text{C}$ e o forro a $0^\\circ\\text{C}$ ($\Delta T = 20\\text{ K}$). Compare o custo energético do aquecimento por hora (em kWh) em duas situações: 1) laje sem isolamento; 2) laje recoberta por uma camada de manta de lã de vidro de $L_v = 0{,}080 \\text{ metro}$ ($k_v = 0{,}040\\text{ W/(m}\\cdot\\text{K)}$):",
            [
                "Sem isolamento a perda é de 20,0 kW (20,0 kWh por hora); com lã de vidro a perda cai para 0,95 kW (0,95 kWh por hora), economizando mais de 95% de energia.",
                "Sem isolamento a perda é de 5,0 kW; com lã de vidro a perda cai para 2,5 kW.",
                "Sem isolamento a perda é de 50,0 kW; com lã de vidro a perda cai para 10,0 kW.",
                "Sem isolamento a perda é de 10,0 kW; com lã de vidro a perda cai para 5,0 kW.",
                "Sem isolamento e com isolamento as perdas são idênticas em 15,0 kW."
            ],
            "A",
            r"**Etapa 1: Cálculo da perda de calor na laje de concreto sem isolamento.**" + "\n" + r"Resistência da laje de concreto de $12 \text{ cm}$:" + "\n" + r"$$R_c = \frac{L_c}{k_c} = \frac{0{,}12 \text{ m}}{1{,}20 \text{ W/mK}} = 0{,}10 \text{ m}^2\text{K/W}$$" + "\n" + r"Fluxo contínuo de calor perdido através dos $100 \text{ m}^2$:" + "\n" + r"$$\Phi_{\text{sem}} = \frac{A \cdot \Delta T}{R_c} = \frac{100 \times 20}{0{,}10} = \frac{2.000}{0{,}10} = 20.000 \text{ Watts} = 20{,}0 \text{ kW}$$" + "\n" + r"A perda horária é de $20{,}0 \text{ kWh}$ a cada hora de aquecimento.",
            r"**Etapa 2: Cálculo da perda de calor após a instalação da manta de lã de vidro.**" + "\n" + r"Resistência da camada de lã de vidro de $8 \text{ cm}$:" + "\n" + r"$$R_v = \frac{L_v}{k_v} = \frac{0{,}080 \text{ m}}{0{,}040 \text{ W/mK}} = 2{,}00 \text{ m}^2\text{K/W}$$" + "\n" + r"Resistência total da laje isolada:" + "\n" + r"$$R_{\text{total}} = R_c + R_v = 0{,}10 + 2{,}00 = 2{,}10 \text{ m}^2\text{K/W}$$" + "\n" + r"Novo fluxo contínuo de calor:" + "\n" + r"$$\Phi_{\text{com}} = \frac{A \cdot \Delta T}{R_{\text{total}}} = \frac{100 \times 20}{2{,}10} = \frac{2.000}{2{,}10} \approx 952 \text{ Watts} \approx 0{,}95 \text{ kW}$$" + "\n" + r"A perda de energia despenca de $20{,}0 \text{ kWh/h}$ para apenas $0{,}95 \text{ kWh/h}$, proporcionando uma redução drástica de mais de $95\%$ nos gastos de eletricidade e emissões de carbono."
        ),
        (
            "Em um experimento de calorimetria para determinar a condutividade térmica de um novo material biocompósito, uma placa quadrada de lado $L = 0{,}20 \\text{ m}$ e espessura $e = 0{,}010 \\text{ m}$ é posicionada entre uma fonte quente mantida a $80^\\circ\\text{C}$ e um bloco de gelo a $0^\\circ\\text{C}$. Ao longo de 10 minutos ($600 \\text{ s}$), observa-se que exatamente $150 \\text{ gramas}$ de gelo são fundidos pelo calor transmitido através da placa (calor latente de fusão do gelo $L_f = 334 \\text{ J/g}$). Determine a taxa de fluxo térmico em Watts e a condutividade térmica $k$ do biocompósito pela Lei de Fourier:",
            [
                "Taxa de fluxo de 83,5 Watts e Condutividade térmica de aproximadamente 0,261 W/(m·K).",
                "Taxa de fluxo de 150 Watts e Condutividade térmica de 1,50 W/(m·K).",
                "Taxa de fluxo de 33,4 Watts e Condutividade térmica de 0,050 W/(m·K).",
                "Taxa de fluxo de 500 Watts e Condutividade térmica de 0,800 W/(m·K).",
                "Taxa de fluxo de 10,0 Watts e Condutividade térmica de 0,010 W/(m·K)."
            ],
            "A",
            r"**Etapa 1: Determinação do calor total transmitido e da taxa de fluxo térmico.**" + "\n" + r"Energia necessária para fundir $150\text{ g}$ de gelo:" + "\n" + r"$$Q = m \cdot L_f = 150 \text{ g} \times 334 \text{ J/g} = 50.100 \text{ Joules}$$" + "\n" + r"A taxa média de transferência de calor em 600 segundos é:" + "\n" + r"$$\Phi = \frac{Q}{\Delta t} = \frac{50.100 \text{ J}}{600 \text{ s}} = 83{,}5 \text{ Watts}$$",
            r"**Etapa 2: Cálculo da condutividade térmica pela Lei de Fourier.**" + "\n" + r"A área de secção reta é $A = 0{,}20 \times 0{,}20 = 0{,}040 \text{ m}^2$, com espessura $e = 0{,}010 \text{ m}$ e $\Delta T = 80 - 0 = 80\text{ K}$." + "\n" + r"Pela Lei de Fourier: $\Phi = \frac{k \cdot A \cdot \Delta T}{e} \implies k = \frac{\Phi \cdot e}{A \cdot \Delta T}$." + "\n" + r"$$k = \frac{83{,}5 \times 0{,}010}{0{,}040 \times 80} = \frac{0{,}835}{3{,}20} \approx 0{,}2609 \approx 0{,}261 \text{ W/(m}\cdot\text{K)}$$" + "\n" + r"O valor obtido ($k \approx 0{,}26\text{ W/mK}$) posiciona o biocompósito como um isolante térmico moderado, muito superior à madeira maciça ou polímeros não expandidos."
        ),
        (
            "Um coletor solar térmico residencial plano de área de captação $A = 4{,}0 \\text{ m}^2$ recebe radiação solar incidente com irradiação de $I = 800 \\text{ W/m}^2$. A placa absorvedora é coberta por um vidro transparente com transmitância de $90\%$ ($\tau = 0{,}90$) e possui absortividade solar $\\alpha = 0{,}95$. As perdas térmicas totais por convecção e radiação da placa para o ambiente a $20^\\circ\\text{C}$ são estimadas pelo coeficiente global de perda $U = 5{,}0 \\text{ W/(m}^2\\cdot\\text{K)}$. Se a placa está operando a uma temperatura média de $60^\\circ\\text{C}$, qual é a potência térmica líquida transferida para a água do boiler e o rendimento térmico instantâneo do coletor?",
            [
                "Potência útil de 1.936 Watts e Rendimento térmico de aproximadamente 60,5%.",
                "Potência útil de 3.200 Watts e Rendimento térmico de 100,0%.",
                "Potência útil de 800 Watts e Rendimento térmico de 25,0%.",
                "Potência útil de 1.200 Watts e Rendimento térmico de 40,0%.",
                "Potência útil de 2.500 Watts e Rendimento térmico de 78,0%."
            ],
            "A",
            r"**Etapa 1: Cálculo da potência solar efetivamente absorvida pela placa.**" + "\n" + r"Potência solar incidente total:" + "\n" + r"$$P_{\text{incidente}} = I \cdot A = 800 \text{ W/m}^2 \times 4{,}0 \text{ m}^2 = 3.200 \text{ Watts}$$" + "\n" + r"A radiação que passa pelo vidro e é absorvida pela placa escura é:" + "\n" + r"$$P_{\text{abs}} = P_{\text{incidente}} \cdot (\tau \cdot \alpha) = 3.200 \times (0{,}90 \times 0{,}95) = 3.200 \times 0{,}855 = 2.736 \text{ Watts}$$",
            r"**Etapa 2: Determinação das perdas térmicas e do rendimento global.**" + "\n" + r"Diferença de temperatura com o ambiente: $\Delta T = 60 - 20 = 40^\circ\text{C}$." + "\n" + r"Taxa de perda térmica contínua do coletor:" + "\n" + r"$$P_{\text{perda}} = U \cdot A \cdot \Delta T = 5{,}0 \times 4{,}0 \times 40 = 800 \text{ Watts}$$" + "\n" + r"Potência útil transferida para o aquecimento da água:" + "\n" + r"$$P_{\text{útil}} = P_{\text{abs}} - P_{\text{perda}} = 2.736 - 800 = 1.936 \text{ Watts}$$" + "\n" + r"O rendimento instantâneo do sistema coletor é:" + "\n" + r"$$\eta = \frac{P_{\text{útil}}}{P_{\text{incidente}}} = \frac{1.936 \text{ W}}{3.200 \text{ W}} = 0{,}605 = 60{,}5\%$$" + "\n" + r"O coletor converte mais de $60\%$ da radiação solar bruta incidente em energia térmica útil para aquecimento d'água."
        ),
        (
            "Em uma câmara fria industrial para armazenamento de carnes a $-18^\\circ\\text{C}$, a parede externa mede $6{,}0 \\text{ m} \\times 3{,}0 \\text{ m}$ (área de $18{,}0 \\text{ m}^2$) e é composta por painéis sanduíche de poliuretano expandido (PIR, $k = 0{,}022 \\text{ W/(m}\\cdot\\text{K)}$) com espessura de $e = 15{,}0 \\text{ cm}$ ($0{,}15 \\text{ m}$). A temperatura ambiente externa é de $+32^\\circ\\text{C}$. Calcule a resistência térmica unitária da parede, a taxa de entrada de calor por condução que o compressor deve remover continuamente e o consumo diário de energia elétrica dessa transferência térmica em quilowatts-hora (kWh/dia):",
            [
                "Resistência unitária de aproximadamente 6,82 m²·K/W, Taxa de calor de 132 Watts e Consumo diário de aproximadamente 3,17 kWh/dia.",
                "Resistência unitária de 1,50 m²·K/W, Taxa de calor de 500 Watts e Consumo diário de 12,0 kWh/dia.",
                "Resistência unitária de 10,0 m²·K/W, Taxa de calor de 50 Watts e Consumo diário de 1,20 kWh/dia.",
                "Resistência unitária de 0,22 m²·K/W, Taxa de calor de 2.000 Watts e Consumo diário de 48,0 kWh/dia.",
                "Resistência unitária de 3,40 m²·K/W, Taxa de calor de 264 Watts e Consumo diário de 6,34 kWh/dia."
            ],
            "A",
            r"**Etapa 1: Determinação da resistência térmica e do fluxo de calor contínuo.**" + "\n" + r"Resistência térmica condutiva por unidade de área do painel de PIR:" + "\n" + r"$$R = \frac{e}{k} = \frac{0{,}15 \text{ m}}{0{,}022 \text{ W/(m}\cdot\text{K)}} \approx 6{,}818 \text{ m}^2\cdot\text{K/W}$$" + "\n" + r"O gradiente térmico entre o exterior quente e o interior congelado é:" + "\n" + r"$$\Delta T = 32 - (-18) = 50^\circ\text{C} = 50\text{ K}$$" + "\n" + r"A taxa contínua de fluxo de calor que entra pela parede é:" + "\n" + r"$$\Phi = \frac{A \cdot \Delta T}{R} = \frac{18{,}0 \text{ m}^2 \times 50 \text{ K}}{6{,}818 \text{ m}^2\text{K/W}} \approx 132{,}0 \text{ Watts}$$",
            r"**Etapa 2: Cálculo da energia térmica total acumulada em 24 horas.**" + "\n" + r"Em um período diário de $24 \text{ horas}$ ($86.400 \text{ segundos}$):" + "\n" + r"$$E = \Phi \cdot \Delta t = 132{,}0 \text{ W} \times 24 \text{ h} = 3.168 \text{ Wh/dia} \approx 3{,}17 \text{ kWh/dia}$$" + "\n" + r"Graças à alta resistência térmica do isolamento espesso de PIR, a penetração de calor é minúscula ($132\text{ W}$), aliviando dramaticamente a carga sobre os compressores de refrigeração."
        ),
        (
            "Em um estudo aerodinâmico de reentrada atmosférica de uma cápsula espacial, a onda de choque frontal comprime violentamente o gás rarefeito, gerando plasma a temperaturas da ordem de $6.000\\text{ K}$. Analise os mecanismos dominantes de transferência térmica para o escudo de ablação da nave e explique por que materiais cerâmicos porosos à base de sílica e compósitos de carbono-fenólico são empregados como barreira térmica:",
            [
                "A irradiação do plasma e o atrito cinético gasoso geram fluxos térmicos colossais; os escudos utilizam baixa condutividade térmica associada à ablação endotérmica que vaporiza camadas superficiais absorvendo e ejetando calor.",
                "O calor entra unicamente por condução estática através do ar que se mantém frio ao redor da fuselagem de alumínio polido.",
                "A convecção do vento a Mach 25 resfria instantaneamente o escudo térmico, dispensando qualquer isolamento especial.",
                "O plasma espacial transfere energia por fusão nuclear controlada, exigindo apenas placas pesadas de chumbo.",
                "Os escudos térmicos atuam apenas refletindo luz visível, já que o calor no vácuo orbital não afeta sólidos em alta velocidade."
            ],
            "A",
            r"**Etapa 1: Caracterização dos regimes extremos de transferência térmica na reentrada.**" + "\n" + r"Na reentrada hipersônica ($\approx 28.000\text{ km/h}$), o ar frontal não tem tempo de escoar e sofre compressão adiabática extrema, gerando uma onda de choque onde a temperatura atinge milhares de Kelvins." + "\n" + r"O calor atinge a cápsula por irradiação violenta do plasma incandescente ($\propto T^4$) e convecção turbulenta de gás altamente ionizado.",
            r"**Etapa 2: Mecanismo de blindagem por baixa condutividade e ablação endotérmica.**" + "\n" + r"Os materiais ablativos (como PICA - Phenolic Impregnated Carbon Ablator) possuem condutividade térmica minúscula ($k < 0{,}1\text{ W/mK}$), impedindo o avanço rápido do calor para a estrutura metálica interna." + "\n" + r"Simultaneamente, a resina fenólica sofre pirólise e sublimação na superfície: essas reações químicas absorvem megajoules de calor de forma endotérmica, e os gases liberados criam uma contra-camada limite de sopro que desvia o plasma para longe da estrutura."
        ),
        (
            "Em um sistema de aquecimento central por piso radiante, tubos de polietileno reticulado (PEX) transportando água quente a $45^\\circ\\text{C}$ são embutidos em uma camada de contrapiso de argamassa de $5{,}0 \\text{ cm}$ ($0{,}050 \\text{ m}$, $k = 1{,}40 \\text{ W/(m}\\cdot\\text{K)}$). Sob os tubos, instala-se uma placa de poliestireno extrudado (XPS) de $3{,}0 \\text{ cm}$ ($0{,}030 \\text{ m}$, $k = 0{,}035 \\text{ W/(m}\\cdot\\text{K)}$) apoiada sobre a laje de fundação a $15^\\circ\\text{C}$. Compare o fluxo térmico ascendente útil (em direção ao ambiente a $20^\\circ\\text{C}$) com o fluxo térmico descendente indesejado (em direção à terra):",
            [
                "O fluxo ascendente útil é de aproximadamente 700 W/m² e o descendente é contido em cerca de 35 W/m², direcionando 95% do calor para o conforto do ambiente.",
                "O fluxo descendente é de 500 W/m² e o ascendente é de 50 W/m², perdendo a maior parte do calor para o solo.",
                "Ambos os fluxos são idênticos em 200 W/m² porque o calor se espalha em todas as direções sem interferência dos materiais.",
                "O piso radiante não transmite calor por condução através da argamassa, apenas por convecção de vapores.",
                "A placa de XPS atua como excelente condutor, acelerando o aquecimento da terra sob o imóvel."
            ],
            "A",
            r"**Etapa 1: Cálculo da transferência condutiva ascendente para o piso habitado.**" + "\n" + r"Resistência da camada de contrapiso acima dos tubos:" + "\n" + r"$$R_{\text{up}} = \frac{e_{\text{arg}}}{k_{\text{arg}}} = \frac{0{,}050 \text{ m}}{1{,}40 \text{ W/mK}} \approx 0{,}0357 \text{ m}^2\text{K/W}$$" + "\n" + r"Gradiente térmico entre a água dos tubos e a superfície do piso ($45 - 20 = 25\text{ K}$):" + "\n" + r"$$q_{\text{up}} = \frac{\Delta T_{\text{up}}}{R_{\text{up}}} = \frac{25 \text{ K}}{0{,}0357 \text{ m}^2\text{K/W}} \approx 700 \text{ W/m}^2$$",
            r"**Etapa 2: Cálculo da transferência condutiva descendente contida pelo isolamento.**" + "\n" + r"Resistência do isolante térmico de XPS sob os tubos:" + "\n" + r"$$R_{\text{down}} = \frac{e_{\text{xps}}}{k_{\text{xps}}} = \frac{0{,}030 \text{ m}}{0{,}035 \text{ W/mK}} \approx 0{,}857 \text{ m}^2\text{K/W}$$" + "\n" + r"Gradiente térmico entre a água e o solo ($45 - 15 = 30\text{ K}$):" + "\n" + r"$$q_{\text{down}} = \frac{\Delta T_{\text{down}}}{R_{\text{down}}} = \frac{30 \text{ K}}{0{,}857 \text{ m}^2\text{K/W}} \approx 35 \text{ W/m}^2$$" + "\n" + r"A placa isolante de XPS possui resistência cerca de 24 vezes maior que a argamassa, garantindo que aproximadamente $95\%$ do calor gerado flua para cima aquecendo a casa, minimizando o desperdício para as fundações."
        ),
        (
            "Em uma usina termossolar de concentração por calhas parabólicas, o tubo receptor por onde flui o fluido de transferência térmica a $400^\\circ\\text{C}$ é envolvido por um tubo de vidro borossilicato transparente mantido em vácuo de alta intensidade ($P < 10^{-4}\\text{ Torr}$). Qual é o objetivo termodinâmico fundamental desse encapsulamento a vácuo e qual o único mecanismo de perda térmica que permanece ativo?",
            [
                "Eliminar completamente as perdas por condução e convecção gasosa através do vácuo, restando apenas as perdas residuais por irradiação térmica infravermelha.",
                "Evitar a reflexão solar pelo vidro e acelerar o esfriamento da água por evaporação forçada.",
                "Maximizar a convecção de ar para que o tubo não derreta com a radiação solar concentrada.",
                "Bloquear a radiação eletromagnética e forçar o calor a fluir exclusivamente por condução no vidro.",
                "Manter o fluido aquecido através de ondas sonoras que ressoam dentro da câmara de vácuo."
            ],
            "A",
            r"**Etapa 1: Análise da supressão dos mecanismos dependentes de meio material.**" + "\n" + r"A condução térmica e a convecção requerem a colisão ou o deslocamento de partículas materiais (átomos e moléculas) para transportar energia cinética." + "\n" + r"Ao criar um vácuo no espaço anular entre o tubo metálico quente e a cobertura de vidro externo, o número de moléculas de gás torna-se desprezível, eliminando as trocas térmicas condutivas e convectivas para a atmosfera exterior.",
            r"**Etapa 2: Equacionamento da perda por irradiação e tratamentos de superfície.**" + "\n" + r"A única forma de calor atravessar o vácuo é por irradiação térmica através de ondas eletromagnéticas infravermelhas:" + "\n" + r"$$P_{\text{irrad}} = \epsilon \cdot \sigma \cdot A \cdot (T_{\text{tubo}}^4 - T_{\text{vidro}}^4)$$" + "\n" + r"Para minimizar essa perda remanescente, o tubo absorvedor de aço recebe um revestimento óptico seletivo especial (cermet) que possui alta absortividade solar no espectro visível ($\alpha > 0{,}96$) e baixíssima emissividade no infravermelho térmico ($\epsilon < 0{,}08$ a $400^\circ\text{C}$), garantindo máxima eficiência térmica."
        ),
        (
            "Um atleta de alta performance corre uma maratona de 42 km sob sol intenso e temperatura ambiente de $32^\\circ\\text{C}$, com umidade relativa do ar de $85\\%$. Seu metabolismo gera uma potência térmica interna de $1.000 \\text{ Watts}$ que precisa ser dissipada para evitar o golpe de calor letal. Analise os quatro mecanismos biológicos de termorregulação (condução, convecção, radiação e evaporação) e explique por que a alta umidade compromete criticamente o mecanismo de resfriamento principal:",
            [
                "Com o ar a 32°C e solo quente, convecção e radiação perdem calor a taxas baixíssimas; a evaporação do suor torna-se a via vital exclusiva, mas a alta umidade do ar bloqueia o gradiente de pressão de vapor d'água, impedindo a evaporação do suor e retendo o calor.",
                "A alta umidade acelera a convecção térmica, fazendo o atleta congelar durante a corrida intensa.",
                "A radiação térmica é potencializada pela umidade, dissipando 100% do calor metabólico sem necessidade de sudorese.",
                "A condução pelo ar úmido é tão eficiente quanto na água líquida, resfriando o corredor por contato molecular direto.",
                "O metabolismo humano cessa a produção de calor quando a temperatura atinge valores superiores a 30°C."
            ],
            "A",
            r"**Etapa 1: Balanço dos mecanismos físicos de perda de calor em ambiente quente.**" + "\n" + r"A temperatura cutânea humana é tipicamente de cerca de $34^\circ\text{C}$ a $35^\circ\text{C}$. Com o ar ambiente a $32^\circ\text{C}$ e o asfalto aquecido por irradiação solar a mais de $40^\circ\text{C}$, o gradiente de temperatura ($\Delta T$) é minúsculo ou desfavorável." + "\n" + r"Isso anula praticamente qualquer dissipação por condução, convecção ou radiação líquida, restando à evaporação do suor suportar praticamente $100\%$ da carga térmica de $1.000\text{ W}$.",
            r"**Etapa 2: Efeito inibitório da saturação de vapor d'água atmosférico.**" + "\n" + r"A evaporação consome $2.420 \text{ Joules}$ de calor por grama de suor vaporizado. Contudo, a taxa de evaporação é proporcional à diferença entre a pressão de vapor de saturação na pele e a pressão parcial de vapor na atmosfera ($P_{\text{vapor,pele}} - P_{\text{vapor,ar}}$)." + "\n" + r"Com umidade de $85\%$, o ar já está saturado de umidade: o suor escorre pela pele sem conseguir vaporizar. Como o calor só é retirado na mudança de fase líquido-gás, o suor que escorre não resfria o corpo, provocando retenção térmica, hipertermia severa e risco iminente de colapso orgânico."
        ),
        (
            "Em uma residência em região de clima frio, as paredes externas têm área de $120{,}0 \\text{ m}^2$ e foram construídas com tijolo maciço de $20{,}0 \\text{ cm}$ de espessura ($k = 0{,}80 \\text{ W/(m}\\cdot\\text{K)}$). O proprietário decide aplicar pelo lado externo um sistema de isolamento térmico tipo EIFS (capoto) composto por placas de poliestireno expandido (EPS, $k = 0{,}036 \\text{ W/(m}\\cdot\\text{K)}$) com espessura de $6{,}0 \\text{ cm}$ ($0{,}060 \\text{ m}$). Se a diferença de temperatura entre o interior aquecido e o exterior é $\Delta T = 25\\text{ K}$, qual a redução percentual no fluxo contínuo de perda de calor através das paredes?",
            [
                "Redução de aproximadamente 87,0% na taxa contínua de perda térmica.",
                "Redução de 25,0%.",
                "Redução de 50,0%.",
                "Redução de 10,0%.",
                "Redução de 99,9%."
            ],
            "A",
            r"**Etapa 1: Cálculo da resistência e fluxo da parede original sem isolamento.**" + "\n" + r"Resistência da alvenaria de tijolo maciço de $20\text{ cm}$:" + "\n" + r"$$R_1 = \frac{e_{\text{tijolo}}}{k_{\text{tijolo}}} = \frac{0{,}20 \text{ m}}{0{,}80 \text{ W/mK}} = 0{,}25 \text{ m}^2\text{K/W}$$" + "\n" + r"Taxa de fluxo de perda da parede original:" + "\n" + r"$$\Phi_1 = \frac{A \cdot \Delta T}{R_1} = \frac{120 \times 25}{0{,}25} = \frac{3.000}{0{,}25} = 12.000 \text{ Watts} = 12{,}0 \text{ kW}$$",
            r"**Etapa 2: Cálculo da nova resistência composta e da redução percentual obtida.**" + "\n" + r"Resistência da camada adicional de $6\text{ cm}$ de EPS:" + "\n" + r"$$R_2 = \frac{e_{\text{eps}}}{k_{\text{eps}}} = \frac{0{,}060 \text{ m}}{0{,}036 \text{ W/mK}} \approx 1{,}667 \text{ m}^2\text{K/W}$$" + "\n" + r"Resistência total da parede composta:" + "\n" + r"$$R_{\text{total}} = R_1 + R_2 = 0{,}25 + 1{,}667 = 1{,}917 \text{ m}^2\text{K/W}$$" + "\n" + r"Nova taxa contínua de perda térmica:" + "\n" + r"$$\Phi_2 = \frac{A \cdot \Delta T}{R_{\text{total}}} = \frac{120 \times 25}{1{,}917} = \frac{3.000}{1{,}917} \approx 1.565 \text{ Watts} \approx 1{,}565 \text{ kW}$$" + "\n" + r"Redução percentual de calor perdido:" + "\n" + r"$$\text{Redução} = \frac{\Phi_1 - \Phi_2}{\Phi_1} \times 100\% = \frac{12.000 - 1.565}{12.000} \times 100\% = \frac{10.435}{12.000} \times 100\% \approx 86{,}96\% \approx 87{,}0\%$$" + "\n" + r"A aplicação de apenas $6\text{ cm}$ de EPS reduz o consumo de combustível e a conta de aquecimento em quase $87\%$."
        ),
        (
            "Em uma indústria farmacêutica de biotecnologia, um biorreator de vacinas deve ser mantido rigorosamente a $37{,}0^\\circ\\text{C} \\pm 0{,}1^\\circ\\text{C}$. O tanque metálico cilíndrico de aço inoxidável possui área externa de $10{,}0 \\text{ m}^2$ e está em uma sala limpa climatizada a $22{,}0^\\circ\\text{C}$ ($\Delta T = 15{,}0\\text{ K}$). Para dimensionar os trocadores térmicos e o controle PID, os engenheiros precisam calcular a taxa total de dissipação de calor em estado estacionário, considerando que o coeficiente combinado de convecção natural e radiação na superfície externa do tanque é $h_c = 8{,}0 \\text{ W/(m}^2\\cdot\\text{K)}$ e o tanque possui isolamento de lã mineral com $R = 2{,}5 \\text{ m}^2\\cdot\\text{K/W}$. Calcule a resistência térmica global do sistema e a taxa total de perda de calor que o sistema de aquecimento deve fornecer continuamente:",
            [
                "Resistência total de 2,625 m²·K/W e Taxa de perda contínua de aproximadamente 57,1 Watts.",
                "Resistência total de 0,125 m²·K/W e Taxa de perda contínua de 1.200 Watts.",
                "Resistência total de 10,50 m²·K/W e Taxa de perda contínua de 14,3 Watts.",
                "Resistência total de 1,250 m²·K/W e Taxa de perda contínua de 120 Watts.",
                "Resistência total de 0,500 m²·K/W e Taxa de perda contínua de 300 Watts."
            ],
            "A",
            r"**Etapa 1: Equacionamento do circuito térmico em série (condução do isolante + convecção externa).**" + "\n" + r"A resistência térmica condutiva do isolamento é $R_{\text{cond}} = 2{,}50 \text{ m}^2\text{K/W}$." + "\n" + r"A resistência convectiva/radiativa na superfície externa em contato com o ar ambiente é:" + "\n" + r"$$R_{\text{conv}} = \frac{1}{h_c} = \frac{1}{8{,}0 \text{ W/(m}^2\cdot\text{K)}} = 0{,}125 \text{ m}^2\cdot\text{K/W}$$" + "\n" + r"A resistência térmica total por unidade de área é a soma das resistências em série:" + "\n" + r"$$R_{\text{total}} = R_{\text{cond}} + R_{\text{conv}} = 2{,}50 + 0{,}125 = 2{,}625 \text{ m}^2\cdot\text{K/W}$$",
            r"**Etapa 2: Determinação da taxa total de perda térmica contínua.**" + "\n" + r"Com área $A = 10{,}0 \text{ m}^2$ e gradiente térmico $\Delta T = 37{,}0 - 22{,}0 = 15{,}0\text{ K}$:" + "\n" + r"$$\Phi = \frac{A \cdot \Delta T}{R_{\text{total}}} = \frac{10{,}0 \text{ m}^2 \times 15{,}0 \text{ K}}{2{,}625 \text{ m}^2\text{K/W}} = \frac{150{,}0}{2{,}625} \approx 57{,}14 \text{ Watts} \approx 57{,}1 \text{ W}$$" + "\n" + r"O biorreator perde apenas cerca de $57\text{ W}$, exigindo uma potência mínima de aquecimento elétrico contínuo de precisão para manter a cultura biológica perfeitamente estável."
        ),
        (
            "Um cabo submarino de fibra óptica para transmissão intercontinental de dados contém amplificadores ópticos submarinos submersos na fossa oceânica a $4.000 \\text{ metros}$ de profundidade, onde a água do mar encontra-se a $2{,}0^\\circ\\text{C}$ sob pressão hidrostática de 400 atmosferas. Cada repetidor eletrônico consome e dissipa $80 \\text{ Watts}$ de potência em um invólucro estanque de titânio de área superficial $A = 0{,}50 \\text{ m}^2$. Sabendo que o coeficiente de transferência de calor por convecção natural da água marinha é de aproximadamente $h = 120 \\text{ W/(m}^2\\cdot\\text{K)}$, calcule a elevação de temperatura da carcaça do amplificador ($\Delta T$) em relação à água oceânica e a temperatura final da carcaça operando no leito do oceano:",
            [
                "Elevação térmica de 1,33°C e Temperatura final da carcaça de aproximadamente 3,33°C.",
                "Elevação térmica de 15,0°C e Temperatura final da carcaça de 17,0°C.",
                "Elevação térmica de 0,10°C e Temperatura final da carcaça de 2,10°C.",
                "Elevação térmica de 30,0°C e Temperatura final da carcaça de 32,0°C.",
                "Elevação térmica de 5,0°C e Temperatura final da carcaça de 7,0°C."
            ],
            "A",
            r"**Etapa 1: Aplicação da Lei de Convecção Térmica no fluido submarino.**" + "\n" + r"A taxa contínua de calor dissipada pelos componentes eletrônicos deve se igualar ao fluxo convectivo cedido à água do mar em regime permanente:" + "\n" + r"$$\Phi = h \cdot A \cdot \Delta T$$" + "\n" + r"Substituindo a potência $\Phi = 80 \text{ W}$, área $A = 0{,}50 \text{ m}^2$ e $h = 120 \text{ W/(m}^2\cdot\text{K)}$:" + "\n" + r"$$80 = 120 \times 0{,}50 \times \Delta T \implies 80 = 60 \cdot \Delta T$$",
            r"**Etapa 2: Determinação da temperatura operacional estável.**" + "\n" + r"Calculando o gradiente térmico necessário:" + "\n" + r"$$\Delta T = \frac{80}{60} = \frac{4}{3} \approx 1{,}333^\circ\text{C} \approx 1{,}33^\circ\text{C}$$" + "\n" + r"A temperatura final da superfície da carcaça metálica em contato com a água abissal será:" + "\n" + r"$$T_{\text{carcaça}} = T_{\text{água}} + \Delta T = 2{,}0^\circ\text{C} + 1{,}33^\circ\text{C} \approx 3{,}33^\circ\text{C}$$" + "\n" + r"A enorme capacidade térmica da água oceânica e o elevado coeficiente de transferência líquida garantem um ambiente de dissipação térmica ideal para os semicondutores submarinos."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")

    # Geração do arquivo Markdown
    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Formas de propagação do calor e materiais isolantes e condutores"')
    linhas.append('habilidades: "EF07CI03"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-03-propagacao-calor-isolantes/ebooks/ef07ci03.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["Condução térmica", "Convecção térmica", "Irradiação térmica", "Garrafa térmica", "Coletor solar", "Isolantes e condutores", "Lei de Fourier"]')
    linhas.append('fonte_bibliografica: "Halliday & Resnick (2016), Hewitt (2015), Incropera et al. (2014), Tipler & Mosca (2019), Brasil/MEC - BNCC (2018)"')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios Homologada: Formas de Propagação do Calor e Materiais Isolantes e Condutores")
    linhas.append("")
    linhas.append("## Nível Básico (Questões 01-20)")
    linhas.append("")

    q_idx = 1
    letras = ["a", "b", "c", "d", "e"]

    # Básicas
    for enunciado, alts, gab, resolucao in basicas:
        linhas.append(f"<!-- id: q{q_idx:02d} | tipo: multipla-escolha | habilidade: EF07CI03 | dificuldade: basico | objeto: propagacao-calor-isolantes-condutores -->")
        linhas.append(f"### Questão {q_idx}")
        linhas.append(enunciado)
        linhas.append("")
        for l, alt in zip(letras, alts):
            linhas.append(f"{l}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab.upper()}")
        linhas.append(f"**Resolução:** {resolucao}")
        linhas.append("")
        q_idx += 1

    linhas.append("## Nível Intermediário (Questões 21-40)")
    linhas.append("")

    # Intermediárias
    for enunciado, alts, gab, resolucao in intermediarias:
        linhas.append(f"<!-- id: q{q_idx:02d} | tipo: multipla-escolha | habilidade: EF07CI03 | dificuldade: intermediario | objeto: propagacao-calor-isolantes-condutores -->")
        linhas.append(f"### Questão {q_idx}")
        linhas.append(enunciado)
        linhas.append("")
        for l, alt in zip(letras, alts):
            linhas.append(f"{l}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab.upper()}")
        linhas.append(f"**Resolução:** {resolucao}")
        linhas.append("")
        q_idx += 1

    linhas.append("## Nível Difícil (Questões 41-60)")
    linhas.append("")

    # Difíceis
    for enunciado, alts, gab, et1, et2 in dificeis:
        linhas.append(f"<!-- id: q{q_idx:02d} | tipo: multipla-escolha | habilidade: EF07CI03 | dificuldade: dificil | objeto: propagacao-calor-isolantes-condutores -->")
        linhas.append(f"### Questão {q_idx}")
        linhas.append(enunciado)
        linhas.append("")
        for l, alt in zip(letras, alts):
            linhas.append(f"{l}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab.upper()}")
        
        limpo_et1 = et1.replace("**Etapa 1:**", "").replace("**Etapa 1:", "").strip()
        if limpo_et1.endswith("**"):
            limpo_et1 = limpo_et1[:-2].strip()
        limpo_et2 = et2.replace("**Etapa 2:**", "").replace("**Etapa 2:", "").strip()
        if limpo_et2.endswith("**"):
            limpo_et2 = limpo_et2[:-2].strip()
            
        linhas.append("- **Etapa 1:** " + limpo_et1)
        linhas.append("- **Etapa 2:** " + limpo_et2)
        linhas.append("")
        q_idx += 1

    linhas.append("## Referências")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016. v. 2.")
    linhas.append("- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.")
    linhas.append("- INCROPERA, Frank P.; DEWITT, David P.; BERGMAN, Theodore L.; LAVINE, Adrienne S. Fundamentos de Transferência de Calor e de Massa. 7. ed. Rio de Janeiro: LTC, 2014.")
    linhas.append("- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2019. v. 1.")
    linhas.append("")

    conteudo_final = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em temp_draft.md. Total de questões escritas: {q_idx - 1}")

    # Executar o validador oficial
    destino = "content/fundamental-2/7-ano/ciencias/cap-03-propagacao-calor-isolantes/ebooks/ef07ci03-exercicios.md"
    cmd = f"python validador_educamob.py temp_draft.md {destino}"
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")

if __name__ == "__main__":
    gerar_lista()

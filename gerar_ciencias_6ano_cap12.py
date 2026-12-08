import os
import subprocess
import random

def create_cap12_questions():
    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('unidade_temática: "Terra e Universo"')
    lines.append('objeto_de_conhecimento: "Formato e esfericidade da Terra: evidências históricas e científicas"')
    lines.append('habilidades: "EF06CI13"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-12-esfericidade-da-terra/ebooks/ef06ci13.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    lines.append('tempo_estimado_resolucao: "120 minutos"')
    lines.append('status_de_revisao: "Homologado"')
    lines.append('palavras_chave: ["Esfericidade da Terra", "Formato Geoide", "Eratóstenes", "Eclipses Lunares", "Circunavegação", "Gravitação", "Curvatura Terrestre", "Horizonte"]')
    lines.append('fonte_bibliografica: "Boczko (1984), Oliveira Filho & Saraiva (2014), Sagan (1980), Fraknoi et al. (2016), Brasil/MEC - BNCC (2018)"')
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios Homologada: Formato e Esfericidade da Terra")
    lines.append("")
    lines.append("## Nível Básico (Questões 01-20)")
    lines.append("")

    basicas = [
        (
            "Em termos pedagógicos e de aproximação geométrica primária, afirmamos que a Terra tem forma esférica. Contudo, em nível de rigor geodésico supremo, qual é o nome técnico dado à forma real e física da Terra, definida como a superfície equipotencial da gravidade média dos mares?",
            [
                "Geoide.",
                "Cubo regular.",
                "Cilindro reto.",
                "Disco plano circular.",
                "Pirâmide quadrangular."
            ],
            "A",
            "O geoide é a definição física precisa da forma da Terra: uma superfície equipotencial gravimétrica que coincide com o nível médio dos oceanos em repouso estendido sob os continentes, considerando variações de densidade e massa rochosa."
        ),
        (
            "Devido à força inercial centrífuga gerada pelo movimento de rotação em torno de seu próprio eixo ao longo de bilhões de anos, a forma geométrica da Terra sofreu uma leve deformação caracterizada por:",
            [
                "Um ligeiro abaulamento na região do Equador e um leve achatamento nas regiões polares (elipsoide de revolução).",
                "O estiramento do planeta em um cone pontiagudo voltado para o Sol.",
                "A transformação da Terra em um anel oco semelhante a um pneu de automóvel.",
                "A criação de cantos vivos em forma de cubo perfeito de oito vértices.",
                "O achatamento total da face sul até transformar o Hemisfério Sul em uma mesa."
            ],
            "A",
            "A rotação diária da Terra produz aceleração centrífuga máxima no equador e nula nos polos, gerando um elipsoide oblato de revolução: o raio equatorial (6.378 km) é cerca de 21 km maior que o raio polar (6.357 km)."
        ),
        (
            "Ao observar um navio de grande porte que se afasta da costa em direção ao alto-mar em um dia claro, o que o observador enxerga através de uma luneta?",
            [
                "O casco do navio desaparece primeiro sob a linha do horizonte e a ponta do mastro desaparece por último.",
                "O navio encolhe de tamanho por igual permanecendo 100% visível até virar um ponto que some.",
                "O mastro do navio desaparece primeiro e o casco fica flutuando no ar para sempre.",
                "O navio quebra-se ao meio caindo em uma cachoeira no fim do oceano.",
                "O navio voa para o céu impulsionado pela evaporação da água salgada."
            ],
            "A",
            "Devido à convexidade esférica da superfície da Terra, a curvatura das águas interpõe-se gradualmente entre os olhos do observador e a embarcação em afastamento, ocultando primeiro a base (casco) e por fim o topo (mastro)."
        ),
        (
            "Durante um eclipse lunar, a Terra posiciona-se exatamente entre o Sol e a Lua Cheia, projetando sua sombra no espaço sobre o disco lunar. O filósofo Aristóteles observou que o contorno dessa sombra projetada na Lua é invariavelmente:",
            [
                "Um arco de círculo perfeitamente curvo.",
                "Uma linha reta perfeitamente afiada.",
                "Um quadrado de quatro cantos retos de 90 graus.",
                "Um triângulo equilátero pontiagudo.",
                "Uma estrela de cinco pontas com bordas denteadas."
            ],
            "A",
            "Aristóteles demonstrou que a sombra da Terra na Lua durante os eclipses é sempre circular; o único corpo tridimensional sólido que projeta uma sombra invariavelmente circular sob qualquer ângulo de incidência de luz é a esfera."
        ),
        (
            "Por que a constelação do Cruzeiro do Sul, facilmente visível em todo o território brasileiro, é completamente invisível para um observador situado na Europa ou no Canadá (altas latitudes do Hemisfério Norte)?",
            [
                "Porque a curvatura esférica da Terra obstrui a linha de visada para as estrelas do sul conforme o observador se desloca para o norte.",
                "Porque as estrelas do Cruzeiro do Sul apagam-se durante o verão europeu por falta de energia cósmica.",
                "Porque a atmosfera do Hemisfério Norte é feita de chumbo opaco que bloqueia a luz das constelações.",
                "Porque o Cruzeiro do Sul viaja junto com os pássaros migratórios e só vive na América do Sul.",
                "Porque a Terra é plana e as estrelas ficam presas no teto da cúpula antártica."
            ],
            "A",
            "Como a Terra é curva, o horizonte local de um observador gira conforme ele muda de latitude. Ao viajar para o norte, as estrelas do polo sul celeste descem progressivamente em relação ao horizonte até ficarem permanentemente ocultas sob o bojo terrestre."
        ),
        (
            "Qual navegador comandou a célebre expedição marítima histórica (1519–1522) que realizou a primeira circunavegação do planeta, partindo para o Oeste e retornando pelo Leste, provando empiricamente a continuidade esférica do globo?",
            [
                "Fernão de Magalhães e Juan Sebastián Elcano.",
                "Cristóvão Colombo.",
                "Pedro Álvares Cabral.",
                "Vasco da Gama.",
                "Marco Polo."
            ],
            "A",
            "A expedição de Fernão de Magalhães (concluída por Juan Sebastián Elcano na nau *Victoria*) navegou continuamente no sentido oeste cruzando os oceanos Atlântico, Pacífico e Índico até retornar à Espanha pelo leste, completando a primeira circum-navegação terrestre."
        ),
        (
            "No século III a.C., o polímata grego Eratóstenes calculou a circunferência da Terra com espantosa precisão utilizando a sombra de hastes verticais (gnômons) no mesmo dia e horário nas cidades de:",
            [
                "Siena (atual Assuã) e Alexandria, no Egito.",
                "Roma e Atenas, na Europa mediterrânea.",
                "Paris e Londres, no norte da França e Inglaterra.",
                "Pequim e Tóquio, na Ásia oriental.",
                "Babilônia e Cartago, no Oriente Médio."
            ],
            "A",
            "Eratóstenes comparou o ângulo das sombras ao meio-dia solar do solstício de verão em Siena (onde o Sol estava no zênite e não projetava sombra) e em Alexandria (onde a haste projetava sombra com ângulo de 7,2 graus)."
        ),
        (
            "Qual foi a medida aproximada para a circunferência total da Terra calculada por Eratóstenes de Cirene há mais de 2.200 anos atrás, extremamente próxima dos valores modernos aferidos por satélites espaciais?",
            [
                "Aproximadamente 40.000 quilômetros.",
                "Aproximadamente 1.000 quilômetros.",
                "Aproximadamente 500.000 quilômetros.",
                "Aproximadamente 400 quilômetros.",
                "Aproximadamente 10 milhões de quilômetros."
            ],
            "A",
            "Eratóstenes obteve o valor de 250.000 estádios, equivalente a aproximadamente 40.000 km, errando por uma margem ínfima inferior a 1% em relação à circunferência equatorial real do planeta (40.075 km)."
        ),
        (
            "Qual força fundamental da física é a responsável direta por moldar planetas grandes, luas e estrelas na forma de esferas tridimensionais no espaço sideral?",
            [
                "Força gravitacional (gravidade atrativa central).",
                "Força magnética de ímãs polares.",
                "Força nuclear forte intramolecular.",
                "Força de atrito com a poeira cósmica.",
                "Força elástica de molas minerais."
            ],
            "A",
            "A gravidade atrai a matéria uniformemente em direção ao centro de massa do corpo. Quando a massa do objeto celeste é suficientemente grande, suas próprias forças gravitacionais superam a resistência das rochas (equilíbrio hidrostático), forçando o corpo a assumir o formato esférico."
        ),
        (
            "Em 1961, o cosmonauta soviético Yuri Gagarin tornou-se o primeiro ser humano a orbitar a Terra a bordo da nave Vostok 1. Ao contemplar o planeta a partir do espaço exterior, qual foi sua célebre declaração histórica que atestou a esfericidade e cor da Terra?",
            [
                "'A Terra é azul!'",
                "'A Terra é um disco quadrado e seco!'",
                "'A Terra não tem fim e cai no abismo!'",
                "'A Terra é amarela e plana como papel!'",
                "'A Terra é feita de fogo e queima os olhos!'"
            ],
            "A",
            "Ao orbitar o planeta pela primeira vez a mais de 300 km de altitude, Yuri Gagarin maravilhou-se com a visão direta da curvatura do planeta e com a cor predominante de nossos oceanos e atmosfera, exclamando: 'A Terra é azul!'."
        ),
        (
            "Se você estiver em pé em uma praia ao nível do mar (olhos a cerca de 1,70 m de altura), a linha do horizonte marinho parece encontrar-se a uma distância de aproximadamente:",
            [
                "Cerca de 4,6 a 5 quilômetros.",
                "Cerca de 100 metros apenas.",
                "Cerca de 5.000 quilômetros de distância.",
                "Distância infinita sem limite geométrico.",
                "Cerca de 10 centímetros dos pés."
            ],
            "A",
            "Pela equação da curvatura esférica $d \\approx \\sqrt{2 R h}$, um observador com os olhos a 1,70 m vê a superfície da água curvar-se e o horizonte fechar-se a aproximadamente 4,65 km de distância."
        ),
        (
            "Quando subimos ao topo de um edifício alto ou de um farol costeiro de 40 metros de altura, o que acontece com a distância da linha do horizonte visual que nossos olhos conseguem enxergar?",
            [
                "A distância do horizonte aumenta significativamente (passando de cerca de 4,6 km para mais de 22 km).",
                "A distância do horizonte diminui tornando impossível ver qualquer coisa no mar.",
                "A distância do horizonte não se altera em absolutamente nada.",
                "O horizonte desaparece e vemos a Terra virar um buraco negro infinito.",
                "A água do mar sobe e inunda os olhos do observador na torre."
            ],
            "A",
            "O fato de que subir em locais mais altos amplia o raio do horizonte visível é uma propriedade geométrica exclusiva de superfícies esféricas convexas; em uma superfície plana, a distância da linha de visão até o fim do solo seria idêntica em qualquer altura."
        ),
        (
            "Qual famosa fotografia tirada em dezembro de 1972 pelos astronautas da missão Apollo 17 da NASA tornou-se um dos maiores ícones da história da ciência ao registrar o disco esférico completo da Terra iluminado pelo Sol no espaço?",
            [
                "The Blue Marble (A Bola de Gude Azul).",
                "The Dark Side of the Moon.",
                "Pale Blue Dot da sonda Voyager.",
                "Eagle Has Landed de Neil Armstrong.",
                "Pillars of Creation do telescópio Hubble."
            ],
            "A",
            "A fotografia *The Blue Marble* (AS17-148-22727), tirada a cerca de 29.000 km da Terra a caminho da Lua, capturou pela primeira vez a face inteira iluminada do globo esférico terrestre com oceanos, desertos e nuvens circulares da atmosfera."
        ),
        (
            "A existência dos diferentes Fusos Horários ao redor do globo (por exemplo, quando é meio-dia ensolarado em Brasília, já é meia-noite escura no Japão) decorre de qual combinação de fatores astronômicos?",
            [
                "Da esfericidade tridimensional da Terra combinada com seu movimento de rotação constante em torno de seu eixo axial.",
                "Do fato de que o Sol apaga suas chamas todos os dias quando passa sobre o Oceano Pacífico.",
                "Da rotação da Lua ao redor das montanhas mais altas da Cordilheira dos Andes.",
                "De uma convenção puramente política criada por fabricantes de relógios de pulso.",
                "De nuvens artificiais lançadas pelos governos para escurecer as cidades à noite."
            ],
            "A",
            "Como a Terra é uma esfera que gira de oeste para leste, a luz solar incide progressivamente sobre diferentes meridianos ao longo de 24 horas: metade do globo está invariavelmente iluminada pelo dia enquanto a metade oposta encontra-se na sombra da noite."
        ),
        (
            "Por que asteroides e pequenos fragmentos rochosos do espaço (com diâmetros menores que 200 a 400 km) possuem formatos irregulares e angulosos parecidos com batatas, enquanto a Terra e a Lua são redondas?",
            [
                "Porque esses corpos celestes menores não possuem massa suficiente para que sua própria gravidade esmague e molde as rochas na forma esférica de equilíbrio hidrostático.",
                "Porque os asteroides são feitos de borracha sintética e mudam de forma no calor.",
                "Porque a Terra e a Lua foram polidas com lixas gigantes por astronautas do passado.",
                "Porque os asteroides viajam tão rápido que o vento do vácuo espacial rasga suas bordas.",
                "Porque os planetas foram soprados pelo fogo dos cometas que queimaram suas pontas."
            ],
            "A",
            "A esfericidade planetária exige o limiar de equilíbrio hidrostático, onde a auto-gravitação vence a resistência mecânica dos materiais do corpo. Pequenos asteroides não têm massa necessária e sua forma é ditada pela coesão estrutural rígida das fraturas de impactos."
        ),
        (
            "Durante a construção de pontes suspensas gigantescas com muitos quilômetros de extensão (como a Ponte Humber na Inglaterra ou a Ponte Verrazzano-Narrows em Nova York), os engenheiros civis precisam projetar as torres de sustentação de modo que:",
            [
                "A distância entre o topo das duas torres seja alguns centímetros maior que a distância entre as bases das torres no solo, acompanhando a curvatura esférica da Terra.",
                "As duas torres fiquem inclinadas para dentro formando um triângulo que se toca no topo.",
                "As duas torres sejam construídas exatamente de cabeça para baixo dentro do mar.",
                "Uma torre seja de ferro fundido e a outra de madeira mole para absorver terremotos.",
                "Não haja nenhuma preocupação geométrica, pois o planeta é perfeitamente reto em grandes obras."
            ],
            "A",
            "Como as torres seguem as linhas verticais de prumo que apontam em direção ao centro de gravidade da Terra esférica (linhas radiais divergentes), o topo das torres na Ponte Verrazzano dista cerca de 4,1 cm a mais que suas bases fixadas na água a mais de 1 km de distância."
        ),
        (
            "Como a constelação de satélites do Sistema de Posicionamento Global (GPS) em órbita ao redor da Terra comprova em tempo real a esfericidade do nosso planeta?",
            [
                "Pela triangulação de sinais de rádio emitidos por mais de 30 satélites que orbitam a esfera terrestre a cada 12 horas, calculando latitude, longitude e altitude com precisão milimétrica.",
                "Por espelhos instalados na borda do disco plano da Terra que refletem feixes de lanternas.",
                "Por cabos de fibra de vidro físicos que ligam os telefones celulares diretamente ao Sol.",
                "Pelo fato de que o GPS só funciona se o usuário estiver parado exatamente no Polo Norte.",
                "Pela queima contínua de fósforo na ionosfera gerando fumaça visível no horizonte."
            ],
            "A",
            "O GPS baseia-se em equações de relatividade geral e mecânica orbital newtoniana de satélites em órbitas elípticas ao redor de um geoide esférico; os cálculos de trilateração temporal só funcionam porque a geometria tridimensional do planeta é esférica."
        ),
        (
            "Ao observar uma transmissão ao vivo pela televisão ou internet, constata-se que, enquanto em Sydney na Austrália os cidadãos celebram o Réveillon debaixo de forte sol de verão, no Reino Unido é noite gélida de inverno. Esse fato geográfico comprova que:",
            [
                "A Terra é esférica e seu eixo de rotação é inclinado em relação ao plano de translação orbital ao redor do Sol.",
                "Existem dois planetas Terra diferentes orbitando no mesmo espaço sideral.",
                "O Reino Unido fica no fundo de uma caverna subterrânea onde a luz do Sol nunca chega.",
                "O tempo geológico congela os relógios dos países de língua inglesa no mês de dezembro.",
                "O Sol apaga-se na Europa para economizar energia térmica nas usinas hidrelétricas."
            ],
            "A",
            "A alternância simultânea de dia e noite em meridianos opostos e a inversão das estações do ano (verão no sul e inverno no norte em dezembro) só podem ocorrer em um planeta esférico com rotação axial e inclinação orbital de cerca de 23,5 graus."
        ),
        (
            "Na Idade Média, ao contrário do mito popular moderno de que as pessoas acreditavam que a Terra era plana, filósofos cristãos escolásticos como São Tomás de Aquino e navegadores de época:",
            [
                "Já sabiam plenamente que a Terra era esférica, baseando-se nos conhecimentos astronômicos herdados dos gregos antigos e na observação astronômica.",
                "Acreditavam que a Terra era sustentada por quatro elefantes gigantes sobre uma tartaruga cósmica.",
                "Proibiam qualquer pessoa de viajar mais de dez metros longe de casa por medo de cair no vácuo.",
                "Queimavam em praça pública qualquer livro que mencionasse a palavra esfera ou círculo.",
                "Ensinavam que a Terra era um cubo de madeira flutuando em uma banheira de azeite de oliva."
            ],
            "A",
            "A tese de que os medievais acreditavam na Terra plana é um mito historiográfico criado no século XIX (o 'Mito da Terra Plana'). Teólogos medievais renomados (como Santo Isidoro de Sevilha, Beda e Tomás de Aquino) ensinavam explicitamente a esfericidade da Terra."
        ),
        (
            "Qual fenômeno óptico e atmosférico comum pode, em certas condições de temperatura do ar sobre superfícies de água gelada, desviar a luz para baixo e fazer com que objetos situados além do horizonte geométrico normal pareçam flutuar no ar (a ilusão de óptica da miragem superior ou Fata Morgana)?",
            [
                "Refração atmosférica anômala gerada por uma forte inversão térmica.",
                "Reflexão em espelhos gigantescos instalados na estratosfera por satélites.",
                "Fusão nuclear espontânea de moléculas de sal na superfície das ondas marinhas.",
                "Interrupção da força de gravidade sobre os navios em alto-mar durante o inverno.",
                "Condensação de vapor de ferro líquido que atua como lentes convergentes naturais."
            ],
            "A",
            "A miragem superior (*Fata Morgana*) ocorre quando o ar próximo à água gelada é muito mais denso e frio que o ar quente logo acima (inversão térmica). O gradiente de índice de refração curva os raios de luz para baixo acompanhando a curvatura da Terra, projetando imagens duplicadas ou flutuantes de objetos distantes além do horizonte geométrico."
        )
    ]

    intermediarias = [
        (
            "Sob o ponto de vista da geodesia teórica e física, por que dizemos que o planeta Terra é um 'elipsoide de revolução oblato' e qual é a causa física do descompasso de aproximadamente 21 quilômetros entre seu raio equatorial e seu raio polar?",
            [
                "Porque a aceleração centrífuga associada à rotação da Terra atinge valor máximo no equador (opondo-se parcialmente à gravidade e empurrando a massa para fora) e torna-se nula nos polos (onde o raio de rotação é zero), provocando deformação elástica do manto e crosta.",
                "Porque o calor do Sol queima a crosta polar fazendo os polos evaporarem e encolherem 21 quilômetros.",
                "Porque a Lua puxa os polos da Terra para dentro através de fortes tempestades magnéticas diárias.",
                "Porque a gravidade no equador é dez vezes maior que nos polos devido à presença de florestas tropicais densas.",
                "Porque as rochas do polo norte são feitas de gelo esponjoso que se compacta com a respiração humana."
            ],
            "A",
            "A aceleração centrífuga inercial dada por $a_c = \\omega^2 \\cdot r$ é nula nos polos geométricos de rotação ($r = 0$) e máxima na linha equatorial ($r = R$). Ao longo dos éons, sob comportamento viscoelástico, o material planetário acomodou-se em equilíbrio rotacional com um raio equatorial de $6.378 \\text{ km}$ e polar de $6.357 \\text{ km}$ ($a - c \\approx 21 \\text{ km}$)."
        ),
        (
            "O método utilizado por Eratóstenes para calcular o raio e a circunferência da Terra há mais de 2.200 anos baseou-se em postulados geométricos rigorosos de Euclides. Qual foi a premissa fundamental adotada por Eratóstenes a respeito dos raios de luz solar que atingem a Terra?",
            [
                "Como o Sol está a uma distância colossal da Terra, os feixes de raios solares que atingem regiões diferentes do planeta viajam praticamente paralelos entre si.",
                "Os raios de luz saem de uma lâmpada pequena localizada a apenas 100 metros de altitude e espalham-se em leque cônico.",
                "A luz solar viaja em curvas fechadas circulares sem nunca se propagar em linha reta no vácuo.",
                "O Sol é menor que a cidade de Alexandria e ilumina apenas um poço de água por vez no Egito.",
                "A velocidade da luz solar no Egito é zero, permitindo que a sombra permaneça estática o ano inteiro."
            ],
            "A",
            "Eratóstenes compreendeu que, devido à distância gigantesca do Sol em relação ao diâmetro terrestre (cerca de 150 milhões de km), as frentes de onda solar chegam à Terra com curvatura quase nula, podendo ser tratadas rigorosamente como retas paralelas incidentes."
        ),
        (
            "Considere que um observador está situado na praia na linha do Equador e observa a estrela Polaris (Estrela Polar do Norte) exatamente sobre a linha do horizonte norte (altitude angular de zero grau). Se esse observador viajar em linha reta para o norte por uma distância de $3.330 \\text{ quilômetros}$, qual será a nova altura angular da estrela Polaris acima do horizonte norte?",
            [
                "Aproximadamente 30 graus acima do horizonte norte.",
                "Aproximadamente 90 graus (no zênite vertical absoluto).",
                "Zero grau inalterado, pois a posição das estrelas independe da latitude do viajante.",
                "A estrela Polaris desaparecerá permanentemente sob o chão do oceano.",
                "Aproximadamente 180 graus, ficando atrás das costas do observador."
            ],
            "A",
            "Na esfera terrestre, a altura angular da estrela Polaris acima do horizonte corresponde rigorosamente à latitude geográfica do local. Como a circunferência polar da Terra é de aproximadamente $40.000 \\text{ km}$ correspondendo a $360^\\circ$, cada grau de latitude equivale a cerca de $40.000 / 360 \\approx 111 \\text{ km}$. Uma viagem de $3.330 \\text{ km}$ rumo ao norte corresponde a $3.330 / 111 = 30^\\circ$ de latitude norte; logo, Polaris estará a $30^\\circ$ de elevação angular."
        ),
        (
            "Por que os eclipses solares totais só são visíveis a partir de uma faixa estreita e móvel da superfície da Terra (geralmente com menos de 200 km de largura), enquanto os eclipses lunares totais podem ser contemplados simultaneamente por qualquer pessoa em todo o hemisfério noturno do planeta?",
            [
                "Porque no eclipse solar é a pequena sombra da Lua (cone de umbra) que varre uma estreita faixa da Terra; no eclipse lunar, é a gigantesca Terra que projeta sua sombra colossal sobre a Lua, tornando o eclipse visível para toda a face da Terra voltada para a Lua.",
                "Porque o eclipse solar só ocorre dentro de telescópios espaciais da agência espacial americana.",
                "Porque a Lua é dez vezes maior que a Terra e cobre o planeta inteiro em trevas absolutas.",
                "Porque a luz do Sol só atinge o Hemisfério Sul durante os meses de inverno boreal.",
                "Porque os governos desligam as luzes das cidades durante o eclipse solar para proteger o asfalto."
            ],
            "A",
            "No eclipse solar, o cone de sombra umbral projetado pela diminuta Lua ($r \\approx 1.737 \\text{ km}$) mal toca a superfície da Terra em uma mancha estreita que corre a milhares de km/h. No eclipse lunar, a Terra projeta um cone de sombra monumental no qual a Lua mergulha por inteiro; como a Lua reflete essa sombra no espaço, qualquer pessoa que esteja na metade noturna da Terra enxerga a Lua eclipsada."
        ),
        (
            "A aceleração da gravidade efetiva ($g$) não é perfeitamente idêntica em todos os pontos da superfície da Terra, variando de cerca de $9{,}78 \\text{ m/s}^2$ no Equador a cerca de $9{,}83 \\text{ m/s}^2$ nos polos. Quais são os dois fatores geofísicos que explicam essa variação de gravidade com a latitude?",
            [
                "O achatamento polar da Terra (os polos estão cerca de 21 km mais próximos do centro de massa gravitacional) e a aceleração centrífuga máxima no equador (que reduz o peso aparente).",
                "A presença de gelo congelado nos polos que atrai os objetos com força magnética dupla.",
                "A proximidade do Sol em relação ao Equador que anula a gravidade dos continentes tropicais.",
                "A rotação da Lua que puxa apenas os países da América do Sul e da África para o alto.",
                "O oxigênio mais denso nos polos que empurra os corpos para baixo com pressão aerodinâmica."
            ],
            "A",
            "Pela Lei da Gravitação ($g = G M / r^2$), como o raio polar ($6.357 \\text{ km}$) é menor que o equatorial ($6.378 \\text{ km}$), a atração newtoniana é intrinsecamente mais forte nos polos. Além disso, a aceleração centrífuga da rotação ($a_c = \\omega^2 R$) atua no equador em sentido oposto à gravidade, reduzindo a gravidade líquida medida para $9{,}78 \\text{ m/s}^2$ contra $9{,}83 \\text{ m/s}^2$ nos polos."
        ),
        (
            "Em 1851, no Panteão de Paris, o físico francês Léon Foucault realizou uma demonstração científica pública célebre utilizando um pêndulo com uma esfera de chumbo de 28 kg suspensa por um cabo de aço de 67 metros de comprimento (o Pêndulo de Foucault). O que o movimento desse pêndulo provou experimentalmente de forma definitiva?",
            [
                "A rotação da Terra em torno de seu próprio eixo, demonstrada pela rotação aparente contínua do plano de oscilação do pêndulo em relação ao chão do edifício.",
                "Que a gravidade terrestre é nula no centro da Europa durante o outono.",
                "Que o ar atmosférico viaja na velocidade da luz quando comprimido por chumbo.",
                "Que os ponteiros dos relógios giram devido a tempestades de areia no Saara.",
                "Que a Terra é uma superfície estática que nunca se moveu no Universo."
            ],
            "A",
            "O plano de oscilação de um pêndulo livre permanece fixo no espaço inercial. Como o edifício e a Terra sob o pêndulo giram, o plano de oscilação parece girar lentamente para um observador na Terra (uma rotação completa a cada $24 / \\sin(\\text{latitude})$ horas), provando a rotação intrínseca do planeta."
        ),
        (
            "O efeito de Coriolis é uma aparente deflexão na trajetória de projéteis, mísseis, ventos e correntes oceânicas em movimento observada a partir de um referencial em rotação na Terra. Como o efeito de Coriolis desvia as massas de ar nos hemisférios Norte e Sul e por que isso comprova a esfericidade e rotação do planeta?",
            [
                "Desvia as massas em movimento para a direita no Hemisfério Norte e para a esquerda no Hemisfério Sul, devido à variação contínua da velocidade linear tangencial de rotação da superfície terrestre conforme a latitude.",
                "Empurra todas as nuvens do planeta exclusivamente em direção ao Polo Sul magnético.",
                "Gera um vácuo no oceano que faz todos os navios girarem no sentido horário no mundo inteiro.",
                "Faz os aviões comerciais voarem de ré quando cruzam a linha do Equador.",
                "Anula a força dos furacões impedindo que tempestades girem na troposfera."
            ],
            "A",
            "Como a Terra é uma esfera em rotação, a velocidade linear de um ponto na superfície varia com a latitude: $v = \\omega \\cdot R \\cdot \\cos(\\text{lat})$, sendo de cerca de $1.670 \\text{ km/h}$ no equador e zero nos polos. Massas de ar que se movem de norte a sul conservam seu momento angular inercial, sendo defletidas para a direita no Norte e para a esquerda no Sul, gerando o sentido de rotação oposto dos ciclones nos dois hemisférios."
        ),
        (
            "Na geodesia moderna, a separação entre o 'Geoide' e o 'Elipsoide de Referência' em qualquer ponto do planeta é denominada 'Ondulação Geoidal' ($N$). Em que faixa de magnitude varia essa ondulação no mundo real?",
            [
                "Em uma faixa modesta de aproximadamente -106 metros (mínimo no Oceano Índico) a +85 metros (máximo no Atlântico Norte), demonstrando que o desvio da Terra em relação a uma forma lisa é minúsculo.",
                "Em variações astronômicas de mais de 5.000 quilômetros entre continentes e oceanos.",
                "Em exatamente zero milímetro em todos os pontos do planeta sem nenhuma variação.",
                "Em mais de 500 quilômetros sob as cordilheiras do Himalaia e dos Andes.",
                "Em variações de centenas de metros que mudam de sinal a cada hora do dia."
            ],
            "A",
            "As anomalias de massa na crosta e manto geram ondulações na superfície equipotencial do geoide de apenas cerca de $-106 \\text{ m}$ a $+85 \\text{ m}$ em relação ao elipsoide biaxial médio WGS84, confirmando que a Terra é extraordinariamente lisa em escala planetária."
        ),
        (
            "Quando observamos o pôr do sol em uma praia ao nível do mar e, exatamente no instante em que o disco solar acaba de desaparecer no horizonte, levantamo-nos rapidamente ou subimos ao topo de uma duna ou edifício alto, o que acontece com a visão do Sol?",
            [
                "É possível contemplar o Sol se pondo uma segunda vez pela elevação da linha do horizonte visual.",
                "O Sol explode no espaço emitindo raios gama em direção à duna.",
                "O Sol começa a nascer pelo sentido Oeste voltando para o meio-dia.",
                "A noite chega instantaneamente em um milésimo de segundo em todo o país.",
                "A escuridão se torna permanente e o observador perde a visão por completo."
            ],
            "A",
            "Ao elevar a altitude dos olhos, o observador amplia seu alcance angular sobre a curvatura convexa da Terra, permitindo que a linha de visada alcance novamente os raios solares que já haviam sido obstruídos para quem permaneceu embaixo, assistindo a um segundo pôr do sol consecutivo."
        ),
        (
            "A transmissão de feixes de micro-ondas em torres de telecomunicações terrestres de longa distância para telefonia e dados exige a instalação de torres repetidoras intermediárias a cada 40 a 60 quilômetros. Por que essas torres repetidoras são indispensáveis mesmo em áreas de relevo perfeitamente plano como grandes planícies agrícolas?",
            [
                "Porque as micro-ondas propagam-se em linha reta (visada direta desobstruída) e a curvatura esférica da Terra curva o terreno para baixo, bloqueando o feixe de sinal eletromagnético entre antenas muito distantes.",
                "Porque os pássaros da planície consomem a eletricidade dos cabos de transmissão a cada 50 km.",
                "Porque as micro-ondas dissolvem o ar transformando o oxigênio em poeira de vidro.",
                "Porque o relevo plano acumula magnetismo que puxa o sinal de rádio para o centro da Terra.",
                "Porque as leis internacionais de telefonia proíbem a transmissão de dados por mais de dez minutos."
            ],
            "A",
            "Ondas eletromagnéticas na faixa de SHF e micro-ondas viajam em linha reta quase geométrica. Como a superfície da Terra abaixa cerca de $8 \\text{ cm}$ pelo quadrado da distância em quilômetros ($h \\approx d^2 / (2R)$), a uma distância de 50 km o solo curva-se quase 200 metros em relação à reta tangente, exigindo torres altas e repetidoras para manter a linha de visada desobstruída."
        ),
        (
            "Durante a circunavegação pioneira da esquadra de Fernão de Magalhães e Elcano (1519–1522), os navegadores registraram minuciosamente em seu diário de bordo astronômico todos os dias de navegação. Ao aportarem de volta na Europa em Cabo Verde, qual foi a espantosa discrepância cronológica que descobriram em seu diário em relação aos calendários de terra firme?",
            [
                "O diário da nau marcava exatamente um dia a menos (perderam 24 horas no cômputo) em relação à data registrada na Europa, devido à navegação contínua no sentido Oeste a favor da rotação terrestre.",
                "O diário marcava exatamente dez anos a mais, pois o tempo no mar corre dez vezes mais rápido.",
                "O calendário marítimo coincidia perfeitamente no mesmo segundo sem nenhum desvio temporal.",
                "Descobriram que haviam voltado ao passado no dia anterior à partida da Espanha.",
                "O diário de bordo desintegrou-se espontaneamente devido ao excesso de calor no Equador."
            ],
            "A",
            "Ao navegar continuamente no sentido Oeste (acompanhando o movimento aparente do Sol), cada dia solar vivenciado pelos marinheiros era ligeiramente mais longo do que um dia de 24 horas em terra firme. Ao completarem uma volta completa de 360 graus no globo, a soma desses pequenos atrasos acumulou exatamente um dia solar inteiro a menos no calendário de bordo (o que motivou a futura criação da Linha Internacional de Mudança de Data no meridiano de 180°)."
        ),
        (
            "No planejamento de rotas da aviação comercial intercontinental, por que o trajeto de menor distância e menor tempo de voo entre cidades distantes do Hemisfério Norte (como Londres e Tóquio) é traçado como uma curva arqueada que passa próximo às regiões polares em um mapa de Mercator?",
            [
                "Porque a menor distância geométrica entre dois pontos sobre uma esfera é o arco de círculo máximo (rota ortodrômica), que parece uma curva quando projetada na superfície plana de um mapa de Mercator.",
                "Porque os aviões precisam voar no frio polar para resfriar os motores que esquentam demais.",
                "Porque a linha reta no mapa plano de Mercator faria o avião colidir com a borda do planeta.",
                "Porque a rota polar é financiada por fábricas de roupas de neve para turistas aéreos.",
                "Porque as bússolas dos jatos comerciais só conseguem girar em ângulos retos perfeitos."
            ],
            "A",
            "Na geometria riemanniana da esfera, o caminho mais curto entre dois pontos é a geodésica, que coincide com o arco de um círculo máximo cujo centro é o centro da Terra (ortodromia). Mapas planos cilíndricos conformes (como o de Mercator) distorcem grandemente as áreas em altas latitudes, fazendo com que o círculo máximo pareça uma curva encurvada para o norte, embora no espaço tridimensional seja a menor distância retilínea."
        ),
        (
            "Em um experimento de rádio e radar marítimo costeiro, um transmissor instalado a uma altura $h_1 = 20 \\text{ metros}$ sobre uma falésia transmite sinais eletromagnéticos de radar para um navio petroleiro cuja superestrutura metálica atinge $h_2 = 20 \\text{ metros}$ acima da água. Qual é a distância máxima de alcance geométrico de radar desobstruído entre a estação costeira e o topo do navio antes que a curvatura da Terra bloqueie o feixe direto ($R \\approx 6371 \\text{ km}$)?",
            [
                "Aproximadamente 32 quilômetros (soma dos horizontes ópticos das duas elevações).",
                "Aproximadamente 200 metros apenas.",
                "Aproximadamente 1.000 quilômetros de alcance.",
                "Aproximadamente 5 quilômetros.",
                "Distância infinita sem bloqueio pela curvatura das águas."
            ],
            "A",
            "A distância máxima de visada mútua entre duas estruturas elevadas acima da água curva é a soma dos alcances de horizonte geométrico de cada uma: $d_{\\text{máx}} = \\sqrt{2 R h_1} + \\sqrt{2 R h_2}$.\nPara cada altura de 20 m ($0{,}02 \\text{ km}$):\n$$d_1 = d_2 = \\sqrt{2 \\times 6371 \\times 0{,}02} = \\sqrt{254{,}84} \\approx 15{,}96 \\text{ km}$$\nA distância total de visada direta é $d_{\\text{máx}} = 15{,}96 + 15{,}96 \\approx 31{,}92 \\text{ km}$ (cerca de 32 km)."
        ),
        (
            "Qual é a relação matemática entre a aceleração da gravidade na superfície de um planeta rochoso esférico ($g$), sua massa total ($M$) e seu raio médio ($R$), segundo a Teoria da Gravitação de Isaac Newton?",
            [
                "$g = \\frac{G \\cdot M}{R^2}$, onde a gravidade é diretamente proporcional à massa e inversamente proporcional ao quadrado do raio planetário.",
                "$g = G \\cdot M \\cdot R^2$, aumentando exponencialmente com o tamanho do raio do planeta.",
                "$g = \\frac{R^2}{G \\cdot M}$, onde corpos gigantescos possuem gravidade igual a zero.",
                "$g = \\text{constante universal}$ idêntica em qualquer planeta sem depender de sua massa.",
                "$g = \\frac{G}{M \\cdot R}$, diminuindo com o aumento da massa do planeta."
            ],
            "A",
            "A lei newtoniana da gravitação universal estabelece que a força peso na superfície de uma esfera homogênea de massa $M$ e raio $R$ sobre uma partícula de massa $m$ é $P = G M m / R^2$. Igualando à segunda lei ($P = m g$), obtém-se a intensidade do campo gravitacional na superfície: $g = G M / R^2$."
        ),
        (
            "Em uma noite de céu límpido, um astrônomo amador no Rio Grande do Sul (latitude de cerca de $30^\\circ$ Sul) aponta sua câmera fotográfica com obturador aberto por quatro horas para o polo sul celeste, registrando o rastro circular das estrelas ao redor de um ponto central. Simultaneamente, um colega no Canadá (latitude $45^\\circ$ Norte) faz o mesmo apontando para a estrela Polaris no polo norte celeste. O que esses dois registros fotográficos de trilhas estelares provam conjuntamente?",
            [
                "Provam que o céu possui dois centros de rotação astronômica opostos (dois polos celestes distintos), o que é geometricamente compatível exclusivamente com um planeta esférico em rotação axial.",
                "Provam que as estrelas do céu giram em círculos presas por cabos mecânicos no polo norte.",
                "Demonstram que a Terra não se move e que o Universo é um disco plano de gelo estático.",
                "Comprovam que no Hemisfério Sul a noite não tem estrelas e é preenchida por poeira atômica.",
                "Provam que as câmeras fotográficas sofrem ilusão de óptica causada pela luz da Lua cheia."
            ],
            "A",
            "A existência de dois polos celestes independentes e simétricos (o Polo Norte Celeste com rotação anti-horária aparente e o Polo Sul Celeste com rotação horária aparente) em torno dos quais a abóbada estelar parece girar é uma evidência astronômica incontestável de que o observador encontra-se em lados opostos de um globo esférico em rotação contínua."
        ),
        (
            "Por que todas as gotas de chuva líquida que caem das nuvens e todas as bolhas de sabão que flutuam no ar tendem a assumir espontaneamente a forma esférica?",
            [
                "Porque a tensão superficial atua para minimizar a energia livre do sistema, e a esfera é a forma geométrica tridimensional que possui a menor área superficial para um determinado volume fixo.",
                "Porque o vento atmosférico aperta as gotas até quebrar todas as suas pontas quadradas.",
                "Porque a água da chuva é magnética e atrai elétrons do solo em círculos concêntricos.",
                "Porque a gravidade do Sol puxa as bordas da gota transformando a água em gelo cúbico.",
                "Porque o oxigênio do ar possui moléculas em formato de bolas de bilhar redondas."
            ],
            "A",
            "Pelo princípio físico da minimização da energia potencial interfacial (tensão superficial), as forças de coesão molecular intermolecular atraem as moléculas da superfície para o interior do fluido. A forma geométrica que confere a menor razão área superficial/volume é a esfera perfeita."
        ),
        (
            "O chamado 'Experimento do Nível de Bedford', realizado no século XIX em um canal reto e longo na Inglaterra por defensores da Terra plana, tentou provar que a água de um canal não apresentava curvatura. Contudo, experimentos científicos rigorosos conduzidos por Alfred Russel Wallace no mesmo local comprovaram a curvatura da água. Qual erro óptico sistemático causou a ilusão no primeiro teste e como Wallace o corrigiu?",
            [
                "O primeiro teste ignorou a refração atmosférica tangencial junto à superfície da água gelada; Wallace corrigiu o experimento elevando os alvos e a linha de visada a vários metros acima da água para evitar a camada de gradiente térmico anômalo.",
                "O canal de Bedford estava seco e não continha água durante os experimentos de Wallace.",
                "Wallace utilizou satélites de GPS artificiais para medir a altura do canal de Bedford.",
                "O primeiro teste foi realizado de noite no escuro sem nenhuma lanterna ou instrumento.",
                "Wallace provou que a água dos rios não obedece à gravidade quando corre para o norte."
            ],
            "A",
            "Próximo à lâmina d'água, o ar em repouso forma fortes gradientes verticais de temperatura e densidade, provocando refração atmosférica que curva os raios de luz para baixo e levanta imagens aparentes de objetos distantes. Ao elevar os marcadores a 4 metros acima da água e utilizar um teodolito com nível de precisão, Wallace demonstrou que o alvo intermediário elevava-se cerca de 1,5 metro sobre a linha que unia as duas extremidades, provando a curvatura esférica terrestre prevista pela geometria."
        ),
        (
            "Em um mapa mundi de Projeção Azimutal Equidistante centrada no Polo Norte (símbolo utilizado na bandeira da Organização das Nações Unidas - ONU), as distâncias ao longo dos meridianos são preservadas a partir do centro, mas as áreas e distâncias no Hemisfério Sul sofrem distorções monumentais. O que o Teorema Egrégio de Carl Friedrich Gauss (1828) prova matematicamente a respeito da impossibilidade de fazer um mapa plano perfeito da Terra?",
            [
                "Uma superfície com curvatura gaussiana positiva não nula (como uma esfera tridimensional) não pode ser desdobrada ou projetada sobre um plano euclidiano (curvatura zero) sem sofrer distorção de áreas, ângulos ou distâncias.",
                "Qualquer mapa plano de papel é matematicamente perfeito e idêntico a um globo esférico de vidro.",
                "A Terra pode ser esticada em uma folha de papel sem nenhuma alteração métrica nas fronteiras.",
                "Os matemáticos não sabem calcular a área de um círculo e inventaram a curvatura por engano.",
                "O teorema de Gauss provou que a Terra é um toroide com um grande buraco oco no meio."
            ],
            "A",
            "O *Theorema Egregium* de Gauss demonstra que a curvatura gaussiana ($K = k_1 \\cdot k_2$) é um invariante intrínseco sob isometrias locais. Como uma esfera de raio $R$ possui curvatura gaussiana intrínseca positiva ($K = 1/R^2 > 0$) e um plano possui curvatura nula ($K = 0$), é matematicamente impossível mapear uma esfera sobre um plano sem distorcer métricas locais (teorema da impossibilidade cartográfica de projeções perfeitas)."
        ),
        (
            "Por que os eclipses solares anulares ocorrem quando a Lua nova passa na frente do disco solar, deixando uma borda externa brilhante conhecida como 'Anel de Fogo'?",
            [
                "Porque a órbita da Lua ao redor da Terra é elíptica e, quando o eclipse ocorre com a Lua no apogeu (ponto mais distante da Terra), seu diâmetro angular aparente no céu é ligeiramente menor que o do Sol.",
                "Porque a Lua derrete com o calor solar deixando apenas suas bordas de ferro sólido.",
                "Porque o Sol gira de costas para a Terra durante a passagem da Lua na troposfera.",
                "Porque a Lua é quadrada e não consegue tampar os cantos circulares do Sol.",
                "Porque a atmosfera terrestre projeta um anel de chamas de oxigênio sobre a Lua."
            ],
            "A",
            "A distância Terra-Lua varia entre 363.000 km (perigeu) e 405.000 km (apogeu) devido à excentricidade orbital lunar ($e \\approx 0{,}055$). Quando a Lua está próxima do apogeu, seu diâmetro aparente é de cerca de 29 minutos de arco, insuficiente para cobrir totalmente o disco solar de 32 minutos de arco, projetando o antumbra na Terra e gerando o eclipse anular."
        ),
        (
            "No sistema global de navegação por satélites (GNSS), um receptor de GPS de celular necessita captar simultaneamente sinais codificados no tempo de no mínimo quantos satélites independentes para determinar com exatidão a sua posição tridimensional no espaço (latitude, longitude e altitude)?",
            [
                "No mínimo 4 satélites (três para determinar as três coordenadas espaciais $x, y, z$ e um quarto para corrigir o erro de sincronismo do relógio do receptor).",
                "Exatamente 1 único satélite posicionado a pino sobre a cabeça do usuário.",
                "Mais de 5.000 satélites conectados por fios invisíveis de alta tensão.",
                "No mínimo 2 satélites espelhados na face escura da Lua cheia.",
                "O GPS não usa satélites, funcionando por ondas sonoras subterrâneas emitidas pelo manto."
            ],
            "A",
            "O processo de trilateração tridimensional necessita de 3 equações de distância de esferas ($r_i = c \\cdot \\Delta t_i$) para encontrar as coordenadas cartesianas $(x, y, z)$. Uma quarta equação e um quarto satélite são indispensáveis para eliminar a incógnita do erro de polarização temporal (bias) do relógio de quartzo do receptor em relação ao tempo dos relógios atômicos dos satélites."
        )
    ]

    dificeis = [
        (
            "No célebre experimento histórico de Eratóstenes de Cirene (240 a.C.), a haste vertical fincada em Alexandria no meio-dia solar do solstício de verão formou com a linha dos raios solares incidentes um ângulo de $\\alpha = 7{,}2^\\circ$. A distância geodésica ao longo do meridiano terrestre entre Alexandria e a cidade de Siena (onde os raios solares desciam perfeitamente verticais sem sombra) foi aferida em $d = 5.000 \\text{ estádios}$. Sabendo que a medida do estádio egípcio adotado equivalia a aproximadamente $160 \\text{ metros}$ ($0{,}160 \\text{ km}$), reconstrua matematicamente o cálculo de Eratóstenes para determinar o raio médio da Terra ($R$) e a circunferência polar total ($C$), comparando os resultados com os parâmetros modernos do elipsoide WGS84 ($C_{\\text{real}} \\approx 40.008 \\text{ km}$, $R_{\\text{médio}} \\approx 6.371 \\text{ km}$):",
            [
                "Circunferência de 40.000 km e Raio de aproximadamente 6.366 km; erro relativo inferior a 0,1% em relação aos parâmetros geodésicos reais da Terra.",
                "Circunferência de 10.000 km e Raio de 1.500 km; erro de 75% devido à falta de satélites no Egito.",
                "Circunferência de 400.000 km e Raio de 63.000 km; superestimou a Terra em dez vezes.",
                "Circunferência de 800 km e Raio de 127 km; calculou apenas a distância do Rio Nilo.",
                "Circunferência infinita, pois a divisão de um ângulo por 360 gera uma reta euclidiana."
            ],
            "A",
            r"**Etapa 1: Conversão da distância linear e cálculo da circunferência total ($C$).**" + "\n" + r"A distância medida entre Alexandria e Siena em unidades métricas modernas é:" + "\n" + r"$$d = 5.000 \text{ estádios} \times 0{,}160 \text{ km/estádio} = 800 \text{ quilômetros}$$" + "\n" + r"Como o ângulo medido na haste em Alexandria foi de $\alpha = 7{,}2^\circ$, e uma circunferência completa compreende $360^\circ$:" + "\n" + r"$$\text{Fração da circunferência} = \frac{360^\circ}{7{,}2^\circ} = 50$$" + "\n" + r"Pela regra de proporcionalidade direta de arcos de círculo:" + "\n" + r"$$C = 50 \times d = 50 \times 800 \text{ km} = 40.000 \text{ quilômetros}$$",
            r"**Etapa 2: Determinação do raio da Terra ($R$) e análise de precisão.**" + "\n" + r"Sabendo que $C = 2\pi R$, isolamos o raio médio da Terra:" + "\n" + r"$$R = \frac{C}{2\pi} = \frac{40.000 \text{ km}}{2 \times 3{,}14159} = \frac{40.000}{6{,}28318} \approx 6.366{,}2 \text{ quilômetros}$$" + "\n" + r"Comparando com os parâmetros modernos do elipsoide WGS84 (raio médio de $6.371{,}0 \text{ km}$ e circunferência meridional de $40.008 \text{ km}$):" + "\n" + r"$$\text{Erro relativo} = \frac{|40.000 - 40.008|}{40.008} \times 100\% = \frac{8}{40.008} \times 100\% \approx 0{,}02\%$$" + "\n" + r"O cálculo de Eratóstenes obteve uma exatidão estarrecedora há mais de dois milênios, comprovando a eficácia e a beleza do método geométrico científico."
        ),
        (
            "Em uma análise trigonométrica da curvatura da Terra considerada como uma esfera de raio $R = 6.371 \\text{ km}$, deduza a fórmula exata da queda vertical da curvatura do solo ($h$) em função da distância geodésica tangencial percorrida ao longo do horizonte ($d$), aplicando o Teorema de Pitágoras no triângulo retângulo formado pelo centro da Terra, o observador e o ponto tangente. Em seguida, demonstre a aproximação parabólica clássica $h \\approx \\frac{d^2}{2R}$ e calcule a queda vertical da curvatura (em metros) para uma distância tangencial de $d = 100 \\text{ km}$:",
            [
                "Queda vertical de aproximadamente 785 metros; demonstrando que a 100 km de distância a curvatura da Terra abaixa o terreno em quase oitocentos metros em relação à linha tangente reta.",
                "Queda vertical de exatamente 8 centímetros; demonstrando que a Terra é quase perfeitamente reta.",
                "Queda vertical de 10.000 metros; demonstrando que a Terra cai em um abismo a 100 km de distância.",
                "Queda vertical nula (zero metro); em qualquer distância horizontal não há inclinação.",
                "Queda vertical de 50 metros; a curvatura da Terra é linear e independe do quadrado da distância."
            ],
            "A",
            r"**Etapa 1: Dedução geométrica exata pelo Teorema de Pitágoras e aproximação de Taylor.**" + "\n" + r"No triângulo retângulo com vértices no centro da Terra ($O$), no ponto de tangência da linha de visão ($T$) e no observador a uma distância $d$:" + "\n" + r"A hipotenusa é $R + h$, o cateto radial é $R$ e o cateto tangencial é $d$:" + "\n" + r"$$(R + h)^2 = R^2 + d^2 \implies R^2 + 2Rh + h^2 = R^2 + d^2 \implies 2Rh + h^2 = d^2$$" + "\n" + r"Como a queda vertical $h$ é ordens de grandeza menor que o raio da Terra ($h \ll R$), o termo quadrático $h^2$ é infinitesimalmente desprezível em relação a $2Rh$ ($h^2 \approx 0$):" + "\n" + r"$$2Rh \approx d^2 \implies h \approx \frac{d^2}{2R}$$",
            r"**Etapa 2: Cálculo numérico da queda vertical para 100 km.**" + "\n" + r"Substituindo os valores conhecidos ($d = 100 \text{ km} = 100.000 \text{ m}$, $R = 6.371 \text{ km} = 6.371.000 \text{ m}$):" + "\n" + r"$$h \approx \frac{(100.000 \text{ m})^2}{2 \times 6.371.000 \text{ m}} = \frac{1{,}0 \times 10^{10}}{1{,}2742 \times 10^7} \approx 784{,}8 \text{ metros}$$" + "\n" + r"Portanto, a uma distância de 100 quilômetros, a superfície da Terra curva-se para baixo em aproximadamente $785 \text{ metros}$ abaixo da linha do plano tangente horizontal de partida, justificando a invisibilidade de montanhas inteiras e edifícios situados além do horizonte."
        ),
        (
            "Sob o prisma astrofísico do Teorema do Equilíbrio Hidrostático, a pressão central ($P_c$) no núcleo de um planeta rochoso homogêneo e esférico de densidade uniforme $\\rho$, raio $R$ e massa total $M$ obedece à equação de equilíbrio hidrostático $\\frac{dP}{dr} = -\\frac{G \\cdot M(r) \\cdot \\rho}{r^2}$. Ao integrar essa equação diferencial do centro ($r = 0$) até a superfície ($r = R$, onde $P = 0$), demonstre que a pressão central é dada por $P_c = \\frac{3 G M^2}{8\\pi R^4}$ e explique por que a gravidade molda inexoravelmente qualquer corpo celeste rochoso massivo em uma esfera tridimensional perfeita:",
            [
                "$P_c = \\frac{3 G M^2}{8\\pi R^4}$; a pressão gravitacional interna colossal atua uniformemente em todas as direções espaciais isotrópicas, superando o limite elástico de escoamento e resistência ao cisalhamento das rochas e forçando o corpo a colapsar plasticamente na geometria esférica de energia potencial mínima.",
                "$P_c = 0$; a gravidade não atua no interior dos planetas, existindo apenas vácuo no centro do globo.",
                "$P_c = G \\cdot M \\cdot R$; a pressão empurra as bordas do planeta para o espaço transformando-o em um disco.",
                "$P_c = \\infty$; a pressão infinita faz a Terra explodir em centenas de luas quadradas periodicamente.",
                "A equação não pode ser integrada porque as rochas da Terra não obedecem às leis da gravitação de Newton."
            ],
            "A",
            r"**Etapa 1: Integração da equação hidrostática para densidade uniforme.**" + "\n" + r"A massa contida no interior de uma esfera de raio $r$ é $M(r) = \frac{4}{3}\pi r^3 \rho$. Substituindo na equação hidrostática:" + "\n" + r"$$\frac{dP}{dr} = -\frac{G \left(\frac{4}{3}\pi r^3 \rho\right) \rho}{r^2} = -\left(\frac{4}{3}\pi G \rho^2\right) r$$" + "\n" + r"Integrando de $r = 0$ (pressão central $P_c$) até $r = R$ (pressão superficial nula, $P(R) = 0$):" + "\n" + r"$$\int_{P_c}^{0} dP = -\left(\frac{4}{3}\pi G \rho^2\right) \int_{0}^{R} r \, dr$$" + "\n" + r"$$-P_c = -\left(\frac{4}{3}\pi G \rho^2\right) \frac{R^2}{2} \implies P_c = \frac{2}{3}\pi G \rho^2 R^2$$" + "\n" + r"Como a massa total é $M = \frac{4}{3}\pi R^3 \rho \implies \rho = \frac{3M}{4\pi R^3}$, substituindo $\rho$ na expressão:" + "\n" + r"$$P_c = \frac{2}{3}\pi G \left(\frac{9M^2}{16\pi^2 R^6}\right) R^2 = \frac{3 G M^2}{8\pi R^4}$$",
            r"**Etapa 2: A mecânica do colapso no equilíbrio esférico.**" + "\n" + r"A resistência máxima ao cisalhamento das rochas de silicato (limite de deformação plástica) é de cerca de $10^8 \text{ Pa}$ (100 MPa). Quando um corpo celeste cresce por acreção gravitacional além de um raio crítico de $R > 300-400 \text{ km}$, a pressão litostática interna $P_c$ supera amplamente a resistência mecânica da rocha mais dura em ordens de grandeza. As rochas deformam-se plasticamente por fluência viscosa, eliminando qualquer elevação assimétrica e redistribuindo a massa até que todas as superfícies equipotenciais se tornem esferas concêntricas de energia potencial gravitacional mínima."
        ),
        (
            "Em um experimento de transmissão de rádio marítimo na linha costeira, uma antena transmissora de radar emite sinais eletromagnéticos a partir do topo de uma torre de altura $h_1 = 45 \\text{ metros}$ sobre um penhasco costeiro. No mar aberto calmo, um navio cargueiro possui sua antena de rádio instalada no topo do mastro a uma altura de $h_2 = 20 \\text{ metros}$ acima do nível do mar. Considerando o raio médio da Terra como $R = 6.371 \\text{ km}$ e aplicando a fórmula da distância ao horizonte geométrico desobstruído ($d \\approx \\sqrt{2 R h}$), calcule a distância máxima em linha reta (em quilômetros) em que essas duas antenas podem se comunicar por sinal de visada direta antes que a curvatura da água oceânica bloqueie o feixe eletromagnético:",
            [
                "Aproximadamente 39,9 quilômetros.",
                "Aproximadamente 12,5 quilômetros.",
                "Aproximadamente 150 quilômetros.",
                "Aproximadamente 4,6 quilômetros.",
                "Aproximadamente 500 metros."
            ],
            "A",
            r"**Etapa 1: Determinação do horizonte geométrico da antena transmissora costeira ($d_1$).**" + "\n" + r"Convertendo a altura da torre para quilômetros: $h_1 = 45 \text{ m} = 0{,}045 \text{ km}$." + "\n" + r"Aplicando a relação geométrica da tangente esférica:" + "\n" + r"$$d_1 = \sqrt{2 \cdot R \cdot h_1} = \sqrt{2 \times 6.371 \times 0{,}045} = \sqrt{573{,}39} \approx 23{,}945 \text{ quilômetros}$$",
            r"**Etapa 2: Determinação do horizonte geométrico da antena do navio ($d_2$) e alcance total.**" + "\n" + r"Convertendo a altura da antena do navio: $h_2 = 20 \text{ m} = 0{,}020 \text{ km}$." + "\n" + r"$$d_2 = \sqrt{2 \cdot R \cdot h_2} = \sqrt{2 \times 6.371 \times 0{,}020} = \sqrt{254{,}84} \approx 15{,}964 \text{ quilômetros}$$" + "\n" + r"A distância máxima de comunicação direta por linha de visada desobstruída ($d_{\text{total}}$) ocorre quando o feixe óptico tangencia suavemente a linha d'água no ponto médio do horizonte entre os dois pontos:" + "\n" + r"$$d_{\text{total}} = d_1 + d_2 = 23{,}945 + 15{,}964 = 39{,}909 \text{ quilômetros} \approx 39{,}9 \text{ quilômetros}$$" + "\n" + r"Qualquer distância superior a 40 km colocará a antena receptora abaixo da sombra geométrica provocada pela curvatura convexa do mar."
        ),
        (
            "Na mecânica orbital de corpos celestes artificiais que circundam a Terra (como a Estação Espacial Internacional - ISS), a força de atração gravitacional centrípeta é responsável por manter a nave em órbita circular estável a uma altitude média de $h = 400 \\text{ km}$ ($400.000 \\text{ metros}$) acima da superfície terrestre. Utilizando a constante gravitacional $G = 6{,}674 \\times 10^{-11} \\text{ N}\\cdot\\text{m}^2/\\text{kg}^2$, a massa da Terra $M = 5{,}972 \\times 10^{24} \\text{ kg}$ e o raio terrestre $R = 6.371 \\text{ km}$ ($6.371.000 \\text{ m}$), calcule a velocidade orbital tangencial necessária ($v$) e o período orbital ($T$, em minutos) para a ISS completar uma volta completa ao redor do globo esférico:",
            [
                "Velocidade orbital de aproximadamente 7,67 km/s (27.600 km/h) e Período orbital de aproximadamente 92,6 minutos.",
                "Velocidade orbital de 100 km/h e Período orbital de 24 horas.",
                "Velocidade orbital de 300.000 km/s e Período orbital de 1 segundo.",
                "Velocidade orbital de 1,0 km/s e Período orbital de 365 dias.",
                "Velocidade orbital nula e Período orbital estático."
            ],
            "A",
            r"**Etapa 1: Cálculo da velocidade orbital tangencial ($v$).**" + "\n" + r"O raio total da órbita a partir do centro da Terra é:" + "\n" + r"$$r = R + h = 6.371 \text{ km} + 400 \text{ km} = 6.771 \text{ km} = 6{,}771 \times 10^6 \text{ metros}$$" + "\n" + r"Igualando a força gravitacional newtoniana à força resultante centrípeta ($F_g = F_c$):" + "\n" + r"$$\frac{G M m}{r^2} = \frac{m v^2}{r} \implies v = \sqrt{\frac{G M}{r}}$$" + "\n" + r"Substituindo os valores conhecidos:" + "\n" + r"$$v = \sqrt{\frac{(6{,}674 \times 10^{-11}) \times (5{,}972 \times 10^{24})}{6{,}771 \times 10^6}} = \sqrt{\frac{3{,}986 \times 10^{14}}{6{,}771 \times 10^6}} = \sqrt{58{,}868 \times 10^6} \approx 7.672{,}5 \text{ m/s} \approx 7{,}67 \text{ km/s}$$" + "\n" + r"Em quilômetros por hora: $v \approx 7{,}67 \times 3.600 \approx 27.620 \text{ km/h}$.",
            r"**Etapa 2: Determinação do período orbital ($T$) em minutos.**" + "\n" + r"O comprimento da órbita circular é $C_{\text{órbita}} = 2\pi r = 2 \times 3{,}14159 \times 6.771 \text{ km} \approx 42.543{,}5 \text{ km}$." + "\n" + r"O período para completar uma volta completa é:" + "\n" + r"$$T = \frac{2\pi r}{v} = \frac{42.543.500 \text{ m}}{7.672{,}5 \text{ m/s}} \approx 5.545 \text{ segundos}$$" + "\n" + r"Convertendo para minutos:" + "\n" + r"$$T = \frac{5.545 \text{ s}}{60 \text{ s/min}} \approx 92{,}4 \text{ minutos}$$" + "\n" + r"A cada cerca de 92 minutos, a ISS dá uma volta completa ao redor da Terra esférica, permitindo que os astronautas a bordo testemunhem 16 nasceres e 16 pores do sol a cada 24 horas terrestres."
        ),
        (
            "Considerando o modelo geodésico internacional do elipsoide WGS84, o achatamento geométrico polar do planeta Terra é quantificado pelo parâmetro $f = \\frac{a - b}{a}$, onde $a$ representa o semi-eixo maior equatorial e $b$ o semi-eixo menor polar. Sabendo que os parâmetros internacionais oficiais do elipsoide WGS84 são $a = 6.378.137{,}0 \\text{ metros}$ e $b = 6.356.752{,}3 \\text{ metros}$, determine o achatamento polar $f$ (expresso na forma fracionária $1/k$) e a excentricidade linear primeira da elipse meridiana terrestre ($e = \\sqrt{1 - b^2/a^2}$):",
            [
                "Achatamento $f \\approx 1 / 298{,}257$ e Excentricidade $e \\approx 0{,}0818$; confirmando que a elipse meridiana é quase indistinguível de um círculo perfeito.",
                "Achatamento $f = 1 / 2$ e Excentricidade $e = 0{,}99$; demonstrando que a Terra tem formato de charuto esticado.",
                "Achatamento $f = 1$ e Excentricidade $e = 0$; indicando que a Terra é um plano reto de dois lados.",
                "Achatamento $f = 1 / 10$ e Excentricidade $e = 0{,}50$; indicando achatamento severo visível a olho nu.",
                "Achatamento $f = 0$ e Excentricidade $e = 1$; demonstrando que a Terra é uma linha unidimensional infinita."
            ],
            "A",
            r"**Etapa 1: Determinação do achatamento geométrico polar ($f$).**" + "\n" + r"A diferença entre os semi-eixos equatorial e polar é:" + "\n" + r"$$a - b = 6.378.137{,}0 - 6.356.752{,}3 = 21.384{,}7 \text{ metros} \approx 21{,}385 \text{ km}$$" + "\n" + r"O achatamento $f$ é a razão dessa diferença pelo semi-eixo equatorial $a$:" + "\n" + r"$$f = \frac{a - b}{a} = \frac{21.384{,}7}{6.378.137{,}0} \approx 0{,}00335281$$" + "\n" + r"Invertendo a fração para expressar no formato clássico $1/k$:" + "\n" + r"$$k = \frac{1}{f} = \frac{1}{0{,}00335281} \approx 298{,}257 \implies f = \frac{1}{298{,}257}$$",
            r"**Etapa 2: Cálculo da primeira excentricidade orbital meridiana ($e$).**" + "\n" + r"Pela relação analítica da geometria analítica de elipses:" + "\n" + r"$$e = \sqrt{1 - \frac{b^2}{a^2}} = \sqrt{1 - (1 - f)^2} = \sqrt{2f - f^2}$$" + "\n" + r"Substituindo o valor numérico de $f$:" + "\n" + r"$$e^2 \approx 2 \times 0{,}00335281 - (0{,}00335281)^2 \approx 0{,}00669438$$" + "\n" + r"$$e = \sqrt{0{,}00669438} \approx 0{,}08182$$" + "\n" + r"Como a excentricidade de um círculo perfeito é zero ($e = 0$) e a excentricidade da Terra meridiana é de apenas $0{,}0818$, a silhueta da Terra no espaço desvia-se de uma esfera por menos de um terço de um por cento, sendo imperceptível a olho nu sem equipamentos de altimetria de satélite."
        ),
        (
            "Em um experimento de triangulação geodésica em grande escala sobre a superfície da Terra, medem-se com teodolitos de alta precisão os três ângulos internos de um triângulo gigantesco formado por três estações geodésicas situadas no topo de montanhas afastadas centenas de quilômetros entre si. Ao somar os três ângulos internos medidos pelo operador ($\\alpha + \\beta + \\gamma$), o resultado obtido é de $180^\\circ 02' 15''$ (ou seja, superior a 180 graus). Explique com base na geometria esférica e no Teorema de Girard o motivo desse 'excesso esférico' e por que esse resultado é uma prova matemática definitiva da curvatura da Terra:",
            [
                "Em superfícies esféricas com curvatura gaussiana positiva, a soma dos ângulos internos de qualquer triângulo geodésico é estritamente superior a 180 graus, sendo o excesso esférico ($E = \\alpha + \\beta + \\gamma - 180^\\circ$) diretamente proporcional à área do triângulo ($E = \\text{Área} / R^2$); em um plano euclidiano, a soma seria impreterivelmente igual a 180 graus.",
                "O resultado decorre exclusivamente de um erro de digitação do operador do teodolito nas três montanhas.",
                "Em qualquer plano da física moderna a soma dos ângulos de um triângulo é de 360 graus.",
                "O calor do sol derreteu as réguas dos teodolitos entortando os ângulos medidos na montanha.",
                "O excesso de ângulos decorre da passagem de aviões comerciais entre os vértices do triângulo."
            ],
            "A",
            r"**Etapa 1: A geometria diferencial de superfícies e o excesso esférico de Girard.**" + "\n" + r"Na geometria euclidiana plana (curvatura nula), o quinto postulado de Euclides garante que a soma dos ângulos internos de qualquer triângulo é rigorosamente igual a $180^\circ$ ($\pi$ radianos)." + "\n" + r"Em contraste, sobre uma superfície esférica de raio $R$ (curvatura gaussiana positiva constante $K = 1/R^2$), os lados dos triângulos são arcos de círculos máximos. O matemático Albert Girard (1629) formulou que a soma dos ângulos internos excede sempre $180^\circ$:" + "\n" + r"$$E = (\alpha + \beta + \gamma) - 180^\circ > 0$$",
            r"**Etapa 2: A proporcionalidade direta com a área do triângulo na Terra.**" + "\n" + r"Pelo Teorema de Girard, o excesso esférico $E$ (em radianos) é diretamente proporcional à área superficial ($A$) delimitada pelo triângulo esférico:" + "\n" + r"$$E = \frac{A}{R^2}$$" + "\n" + r"Durante as grandes triangulações geodésicas nacionais (como a Carta Geral da França de Cassini e o *Great Trigonometrical Survey* da Índia), a mensuração rotineira de excessos esféricos de minutos de arco em redes triangulares com centenas de quilômetros quadrados forneceu a prova geométrica matemática inquestionável de que a superfície do nosso planeta possui curvatura esférica positiva contínua em toda a sua extensão."
        ),
        (
            "Analisando a cinemática tangencial na superfície do globo terrestre em função da latitude geográfica ($\\phi$), deduza a equação da velocidade linear $v(\\phi) = \\omega \\cdot R \\cdot \\cos(\\phi)$, sabendo que a velocidade angular de rotação diária da Terra é $\\omega = \\frac{2\\pi}{86.164 \\text{ s}} \\approx 7{,}292 \\times 10^{-5} \\text{ rad/s}$ (dia sideral) e o raio equatorial médio é $R = 6.378 \\text{ km}$. Calcule a velocidade linear de rotação (em km/h) para uma base de lançamento espacial na linha do Equador ($\phi = 0^\\circ$) e compare com a velocidade linear no Centro Espacial de Baikonur, no Cazaquistão (latitude $\phi = 45^\\circ$ Norte):",
            [
                "Velocidade no Equador de aproximadamente 1.670 km/h; Velocidade a 45° Norte de aproximadamente 1.181 km/h; demonstrando por que bases de lançamento de foguetes próximas ao Equador (como Alcântara no Brasil) economizam imensas quantidades de combustível espacial.",
                "Velocidade no Equador de 100 km/h e a 45° de zero km/h; a Terra quase não gira nos trópicos.",
                "Velocidade idêntica de 5.000 km/h em todas as latitudes sem nenhuma dependência do cosseno.",
                "Velocidade no Equador de zero km/h e nos polos de 100.000 km/h devido ao gelo centrífugo.",
                "A velocidade independe da rotação e decorre do vento dos oceanos soprando as antenas."
            ],
            "A",
            r"**Etapa 1: Dedução geométrica do raio do paralelo em função da latitude.**" + "\n" + r"Para uma latitude geográfica $\phi$, a distância radial perpendicular do ponto na superfície até o eixo axial de rotação da Terra é o raio do paralelo circular local: $r(\phi) = R \cdot \cos(\phi)$." + "\n" + r"A velocidade linear tangencial de rotação da superfície é o produto da velocidade angular pelo raio do paralelo:" + "\n" + r"$$v(\phi) = \omega \cdot r(\phi) = \omega \cdot R \cdot \cos(\phi)$$",
            r"**Etapa 2: Cálculo numérico e vantagem aeroespacial na linha do Equador.**" + "\n" + r"1. Na Linha do Equador ($\phi = 0^\circ$, onde $\cos(0^\circ) = 1$):" + "\n" + r"$$v(0^\circ) = (7{,}292 \times 10^{-5} \text{ rad/s}) \times (6.378.137 \text{ m}) \approx 465{,}1 \text{ m/s}$$" + "\n" + r"Em quilômetros por hora:" + "\n" + r"$$v(0^\circ) = 465{,}1 \times 3{,}6 \approx 1.674 \text{ km/h} \approx 1.670 \text{ km/h}$$" + "\n" + r"2. Na latitude de $45^\circ$ Norte ($\cos(45^\circ) = \frac{\sqrt{2}}{2} \approx 0{,}7071$):" + "\n" + r"$$v(45^\circ) = 1.674 \text{ km/h} \times 0{,}7071 \approx 1.183 \text{ km/h}$$" + "\n" + r"Ao lançar um foguete espacial no sentido leste a partir de uma base equatorial (como o Centro de Lançamento de Alcântara, no Maranhão, Brasil, situado a apenas $2^\circ$ do Equador), o veículo espacial já parte da plataforma com um 'empurrão inercial gratuito' de quase $1.670 \text{ km/h}$, permitindo transportar cargas úteis muito mais pesadas para a órbita da Terra esférica com menor queima de propelente."
        ),
        (
            "Considere que um navio cruza o Oceano Pacífico navegando exatamente ao longo da linha do Equador com velocidade constante de $v_n = 20 \\text{ nós}$ (aproximadamente $10{,}3 \\text{ m/s}$). Devido à rotação da Terra ($\omega = 7{,}292 \\times 10^{-5} \\text{ rad/s}$), o navio experimenta uma aparente alteração em seu peso gravimétrico efetivo conhecida na geofísica e gravimetria marinha como o 'Efeito Eötvös', cuja aceleração vertical adicional é dada por $a_E = 2 \\cdot \\omega \\cdot v_n \\cdot \\cos(\\phi)$. Calcule a alteração na aceleração da gravidade efetiva (em $\\text{m/s}^2$ e em miligals, onde $1 \\text{ Gal} = 1 \\text{ cm/s}^2 = 0{,}01 \\text{ m/s}^2$) experimentada por uma carga de teste de 1.000 kg a bordo quando o navio navega para Leste em comparação com quando navega para Oeste:",
            [
                "Uma variação de aceleração de aproximadamente 0,0015 m/s² (150 miligals); o navio fica mais leve quando navega para o Leste e mais pesado quando navega para o Oeste, constituindo uma prova gravimétrica dinâmica incontestável da rotação e esfericidade da Terra.",
                "Uma variação de 100 m/s²; o navio flutua no ar como um balão ao navegar para o leste.",
                "Variação zero; a gravidade é imutável e independe da direção de deslocamento na água.",
                "Uma variação de 10 m/s²; o peso do navio é duplicado ao navegar para o norte polar.",
                "O efeito só ocorre em aviões supersônicos e não afeta corpos que navegam nos oceanos."
            ],
            "A",
            r"**Etapa 1: A física do Efeito Eötvös na gravimetria em movimento.**" + "\n" + r"Um objeto em repouso no equador da Terra possui velocidade inercial tangencial de rotação $v_0 = \omega R$, gerando aceleração centrífuga para cima $a_{c0} = v_0^2 / R$. Se o navio navega para o Leste com velocidade relativa $v_n$, sua velocidade inercial total aumenta para $v = v_0 + v_n$, aumentando a aceleração centrífuga para cima:" + "\n" + r"$$a_c = \frac{(v_0 + v_n)^2}{R} = \frac{v_0^2 + 2 v_0 v_n + v_n^2}{R} = a_{c0} + \frac{2 (\omega R) v_n}{R} + \frac{v_n^2}{R} \approx a_{c0} + 2\omega v_n$$" + "\n" + r"A componente vertical adicional da aceleração de Coriolis que reduz a gravidade medida pelo gravímetro é $a_E = 2\omega v_n \cos(\phi)$." ,
            r"**Etapa 2: Cálculo da variação gravimétrica e comparação entre Leste e Oeste.**" + "\n" + r"No equador ($\phi = 0^\circ$, $\cos(0^\circ) = 1$):" + "\n" + r"$$a_E = 2 \times (7{,}292 \times 10^{-5} \text{ rad/s}) \times (10{,}3 \text{ m/s}) \approx 1{,}502 \times 10^{-3} \text{ m/s}^2 = 0{,}0015 \text{ m/s}^2$$" + "\n" + r"Como $1 \text{ Gal} = 0{,}01 \text{ m/s}^2$ e $1 \text{ mGal} = 10^{-5} \text{ m/s}^2$:" + "\n" + r"$$a_E = \frac{1{,}502 \times 10^{-3} \text{ m/s}^2}{10^{-5} \text{ m/s}^2/\text{mGal}} \approx 150 \text{ miligals (mGal)}$$" + "\n" + r"Ao navegar para o Leste (mesmo sentido da rotação da Terra), a aceleração centrífuga cresce e o navio fica cerca de 150 mGal mais leve (perda aparente de cerca de 1,5 kg em uma carga de 10 toneladas). Ao navegar para o Oeste (sentido oposto), a velocidade inercial cai e o navio fica 150 mGal mais pesado. A detecção rotineira desse efeito por gravímetros marinhos comprova a rotação da Terra esférica."
        ),
        (
            "Em um estudo astronômico de eclipses lunares, Aristóteles e astrônomos posteriores calcularam a proporção entre o tamanho angular da sombra da Terra projetada na distância da órbita lunar e o diâmetro do disco da Lua cheia. Sabendo que o diâmetro angular da Lua no céu é de aproximadamente $0{,}5^\\circ$ e que a largura da umbra da Terra na órbita lunar é de aproximadamente $1{,}33^\\circ$ (cerca de 2,7 vezes o diâmetro da Lua), qual é a dedução geométrica sobre as dimensões relativas entre o diâmetro da Terra e o diâmetro da Lua?",
            [
                "A Terra possui um diâmetro físico de aproximadamente 3,7 vezes o diâmetro da Lua, demonstrando que a Terra é quase quatro vezes maior que seu satélite natural.",
                "A Lua é dez vezes maior que o planeta Terra e o Sol é menor que uma montanha terrestre.",
                "A Terra e a Lua possuem rigorosamente o mesmo tamanho em quilômetros cúbicos.",
                "A Lua é uma ilusão de óptica plana sem diâmetro físico mensurável no espaço.",
                "A Terra possui um diâmetro um milhão de vezes menor que a Lua cheia."
            ],
            "A",
            r"**Etapa 1: A geometria cônica da umbra da Terra projetada no espaço.**" + "\n" + r"Como o Sol é uma esfera gigantesca e muito mais massiva que a Terra ($R_{\text{Sol}} \approx 109 R_{\text{Terra}}$), os raios de luz tangentes aos dois corpos convergem em um cone de sombra convergente no espaço cósmico. Na distância da órbita da Lua (cerca de 60 raios terrestres), o cone de umbra da Terra já estreitou-se parcialmente em relação ao diâmetro físico do nosso planeta.",
            r"**Etapa 2: A dedução das dimensões pelo método de Aristarco e Hiparco.**" + "\n" + r"Geometrizando o feixe de sombra e compensando a convergência angular do cone de sombra solar (cerca de $0{,}5^\circ$ de afunilamento):" + "\n" + r"$$\text{Largura da sombra na órbita} \approx D_{\text{Terra}} - D_{\text{Sol}} \times \left(\frac{d_{\text{Terra-Lua}}}{d_{\text{Terra-Sol}}}\right)$$" + "\n" + r"Sabendo que a sombra na distância lunar é de $2{,}7$ diâmetros lunares ($2{,}7 D_{\text{Lua}}$) e que o cone encolheu o equivalente a cerca de $1$ diâmetro lunar desde a Terra:" + "\n" + r"$$D_{\text{Terra}} \approx 2{,}7 D_{\text{Lua}} + 1{,}0 D_{\text{Lua}} = 3{,}7 D_{\text{Lua}}$$" + "\n" + r"Como o diâmetro da Terra é $12.742 \text{ km}$ e o diâmetro da Lua é $3.474 \text{ km}$:" + "\n" + r"$$\frac{12.742}{3.474} \approx 3{,}67$$" + "\n" + r"A estimativa astronômica dos sábios gregos através da observação de eclipses lunares bateu com precisão espetacular com a razão real (3,7 vezes), fornecendo a primeira medição fidedigna da escala do sistema Terra-Lua no cosmos."
        ),
        (
            "Em uma simulação de voo de longa distância sem escalas de Sydney (Austrália) até Santiago (Chile), ambas cidades situadas no Hemisfério Sul em latitudes de aproximadamente $33^\\circ$ Sul, a rota de voo comercial mais rápida e curta cruza as gélidas águas do Oceano Antártico próximo à borda do continente antártico, percorrendo uma distância de cerca de $11.300 \\text{ km}$ em aproximadamente 12 a 13 horas de voo contínuo. Demonstre por que a realização regular desse voo comercial no mundo real constitui uma refutação geométrica factual intransponível contra o modelo da Terra plana:",
            [
                "No modelo da Terra plana (onde o Polo Norte é o centro e a Antártida é uma muralha de gelo periférica de 100.000 km de perímetro), a distância em linha reta entre Sydney e Santiago ultrapassaria 25.000 km e exigiria mais de 30 horas de voo sem escalas (impossível para um jato comercial); no globo esférico, a rota pelo círculo máximo antártico tem apenas 11.300 km e é percorrida em 12 horas.",
                "Porque os aviões que voam no Hemisfério Sul precisam de asas de madeira para não congelar.",
                "Porque o modelo da Terra plana não permite a existência de água líquida nos oceanos.",
                "Porque o tempo de voo entre qualquer duas cidades do mundo é sempre fixo em uma hora.",
                "Porque na Terra plana a gravidade puxa todos os aviões diretamente para a Lua cheia."
            ],
            "A",
            r"**Etapa 1: A geometria do Hemisfério Sul no modelo do disco plano.**" + "\n" + r"No modelo pseudocientífico do mapa azimutal da Terra plana (com o Polo Norte no centro do disco), os meridianos divergem continuamente em direção à periferia. O paralelo de $33^\circ$ Sul torna-se um círculo gigantesco com circunferência quase o dobro da linha do Equador ($C > 70.000 \text{ km}$). Em tal mapa, uma linha ligando Sydney ao Chile precisaria contornar o disco ou cortar o centro passando pelos Estados Unidos e Ártico, totalizando uma distância teórica superior a $25.000 \text{ km}$ (exigindo mais de 28 a 30 horas de voo a $900 \text{ km/h}$).",
            r"**Etapa 2: A realidade da rota geodésica no globo esférico tridimensional.**" + "\n" + r"Na Terra esférica, os paralelos convergem em direção aos polos em ambos os hemisférios com simetria perfeitamente idêntica. A menor distância entre Sydney e Santiago é o arco de círculo máximo ortodrômico que passa a cerca de $60^\circ$ de latitude sul no Oceano Antártico, medindo exatamente $11.340 \text{ km}$. Voos comerciais regulares (como o voo Qantas QF27 realizado por jatos Boeing 787 e Airbus A380) realizam esse trajeto rotineiramente em cerca de 12 horas e meia de voo direto sobre o mar polar, confirmando de forma factual e empírica a geometria esférica do planeta."
        ),
        (
            "Ao realizar de forma colaborativa o 'Experimento de Eratóstenes Reverso', imagine que dois estudantes em escolas parceiras no Brasil e no Canadá realizam medições com hastes verticais idênticas no mesmo meridiano geográfico de longitude ($W 50^\circ$) ao meio-dia solar exato em um equinócio de primavera. A escola em Macapá (latitude $0^\circ$, linha do Equador) mede ângulo de sombra nulo ($\alpha_1 = 0^\circ$). A escola canadense na latitude de $50^\circ$ Norte mede ângulo de sombra de $\alpha_2 = 50^\circ$. A distância geodésica ao longo da rodovia e mapa entre as duas escolas é de $d = 5.555 \\text{ quilômetros}$. Calcule o raio da Terra obtido por esses estudantes e explique por que a hipótese de um Sol próximo em uma Terra plana falha catastroficamente ao tentar reconciliar medições em três ou mais latitudes simultâneas:",
            [
                "Raio de 6.365 km; no modelo da Terra plana, a triangulação do Sol para duas cidades dá uma altura aparente de 4.660 km, mas ao incluir uma terceira cidade (como a 30° Norte) a altura calculada do Sol varia absurdamente para cada observador, provando a inconsistência matemática do modelo plano.",
                "Raio de 100 km; no modelo plano o Sol fica a 10 metros da cabeça do estudante.",
                "Raio de 1 milhão de quilômetros; a gravidade anula a sombra no Canadá.",
                "Raio nulo; a luz solar não viaja em linha reta durante os equinócios terrestres.",
                "O experimento é impossível porque não há luz solar no Canadá durante o equinócio."
            ],
            "A",
            r"**Etapa 1: Cálculo do raio da Terra pela esfericidade.**" + "\n" + r"A diferença angular de latitude entre os dois pontos de observação é $\Delta\theta = 50^\circ - 0^\circ = 50^\circ$." + "\n" + r"Convertendo para radianos: $\Delta\theta = 50 \times \frac{\pi}{180} = \frac{5\pi}{18} \approx 0{,}87266 \text{ rad}$." + "\n" + r"Pela relação de comprimento de arco de circunferência ($d = R \cdot \Delta\theta$):" + "\n" + r"$$R = \frac{d}{\Delta\theta} = \frac{5.555 \text{ km}}{0{,}87266 \text{ rad}} \approx 6.365{,}4 \text{ quilômetros}$$" + "\n" + r"O resultado bate com extraordinária fidelidade com o raio real da Terra.",
            r"**Etapa 2: A falha matemática fatal do modelo do Sol próximo na Terra plana.**" + "\n" + r"Se a Terra fosse plana e o Sol fosse uma fonte pontual luminosa a uma altura $H$ sobre o Equador:" + "\n" + r"- Para a cidade no Equador ($0^\circ$), o Sol a pino confirma que o Sol estaria na vertical acima dela." + "\n" + r"- Para a cidade canadense a $d = 5.555 \text{ km}$ com sombra de $50^\circ$, a trigonometria plana exigiria: $\tan(90^\circ - 50^\circ) = \tan(40^\circ) = \frac{H}{d} \implies H = 5.555 \times \tan(40^\circ) \approx 5.555 \times 0{,}8391 \approx 4.661 \text{ km}$." + "\n" + r"- Contudo, ao adicionar uma terceira cidade intermediária (como a latitude $30^\circ$ Norte, a $d = 3.333 \text{ km}$, com sombra de $30^\circ$): a mesma trigonometria plana exigiria que a altura do Sol fosse $H = 3.333 \times \tan(60^\circ) = 3.333 \times 1{,}732 \approx 5.773 \text{ km}$!" + "\n" + r"O Sol precisaria estar simultaneamente a $4.661 \text{ km}$ e a $5.773 \text{ km}$ de altitude (uma contradição física insolúvel de mais de 1.100 km). Apenas na geometria esférica com raios solares paralelos todas as infinitas latitudes convergem rigorosamente para o mesmo raio planetário constante."
        ),
        (
            "Contrastando a aceleração centrífuga rotacional com a atração newtoniana ($g_0 = G M / R^2$), considere que a Terra gira com velocidade angular $\\omega = 7{,}292 \\times 10^{-5} \\text{ rad/s}$ e que seu raio equatorial é de $R = 6.378 \\text{ km}$ ($6.378.000 \\text{ m}$). Calcule o valor numérico exato da aceleração centrífuga máxima na linha do Equador ($a_c$) e determine qual deveria ser a velocidade angular teórica de rotação da Terra para que um objeto situado no Equador ficasse completamente sem peso aparente (gravidade efetiva nula, $g_{\\text{efetivo}} = g_0 - a_c = 0$, com $g_0 = 9{,}81 \\text{ m/s}^2$):",
            [
                "Aceleração centrífuga real de aproximadamente 0,034 m/s² (apenas 0,34% da gravidade); a Terra precisaria girar cerca de 17 vezes mais rápido (com um dia durando apenas cerca de 84 minutos) para que objetos no equador flutuassem sem peso.",
                "Aceleração centrífuga real de 9,81 m/s²; os objetos já flutuam no Equador atualmente.",
                "Aceleração centrífuga real de 100 m/s²; a Terra precisaria parar de girar completamente.",
                "Aceleração centrífuga de zero m/s²; a rotação não produz nenhuma aceleração física.",
                "Aceleração centrífuga de 1 milhão de m/s²; a Terra explode a cada solstício de verão."
            ],
            "A",
            r"**Etapa 1: Cálculo da aceleração centrífuga real na linha equatorial.**" + "\n" + r"Utilizando a velocidade angular de rotação diária da Terra e o raio equatorial:" + "\n" + r"$$a_c = \omega^2 \cdot R = (7{,}292 \times 10^{-5} \text{ rad/s})^2 \times (6.378.000 \text{ m})$$" + "\n" + r"$$a_c = (5{,}3173 \times 10^{-9}) \times 6.378.000 \approx 0{,}0339 \text{ m/s}^2 \approx 0{,}034 \text{ m/s}^2$$" + "\n" + r"Como a gravidade gravitacional é de cerca de $9{,}81 \text{ m/s}^2$, o efeito centrífugo real reduz o peso aparente na linha equatorial em apenas cerca de $0{,}34\%$ ($0{,}034 / 9{,}81 \approx 0{,}0034$), sendo perfeitamente imperceptível na locomoção humana normal.",
            r"**Etapa 2: Determinação da velocidade angular para ausência de peso aparente.**" + "\n" + r"Para que a gravidade aparente torne-se nula no equador ($g_{\text{efetivo}} = g_0 - a_c = 0$):" + "\n" + r"$$\omega_{\text{crítico}}^2 \cdot R = g_0 \implies \omega_{\text{crítico}} = \sqrt{\frac{g_0}{R}} = \sqrt{\frac{9{,}81 \text{ m/s}^2}{6.378.000 \text{ m}}} = \sqrt{1{,}538 \times 10^{-6}} \approx 1{,}24 \times 10^{-3} \text{ rad/s}$$" + "\n" + r"Comparando com a velocidade angular atual da Terra:" + "\n" + r"$$\text{Razão} = \frac{\omega_{\text{crítico}}}{\omega_{\text{atual}}} = \frac{1{,}24 \times 10^{-3}}{7{,}292 \times 10^{-5}} \approx 17{,}0 \text{ vezes mais rápido}$$" + "\n" + r"O período do dia terrestre nessa velocidade de rotação crítica seria:" + "\n" + r"$$T_{\text{crítico}} = \frac{2\pi}{\omega_{\text{crítico}}} = \frac{2\pi}{1{,}24 \times 10^{-3}} \approx 5.066 \text{ segundos} \approx 84{,}4 \text{ minutos}$$" + "\n" + r"Se a Terra girasse 17 vezes mais rápido (com o Sol nascendo e se pondo a cada 84 minutos), a força centrífuga igualaria a atração gravitacional no equador e qualquer pessoa ou veículo flutuaria na órbita rente ao solo, demonstrando o equilíbrio fino das forças inerciais e gravitacionais no globo esférico."
        ),
        (
            "Na cartografia náutica renascentista, a célebre Projeção de Mercator (desenvolvida pelo geógrafo Gerhard Mercator em 1569) tornou-se a ferramenta de navegação mais revolucionária da história por ser uma projeção conforme que preserva com perfeição os ângulos e as direções de bússola na forma de linhas retas (linhas de rumo constante ou loxodromias). Qual é o custo geométrico distorcional inevitável que a projeção de Mercator impõe às áreas terrestres conforme a latitude se aproxima dos polos, e por que a Groenlândia parece no mapa do mesmo tamanho que todo o continente da África (quando na realidade a África é cerca de 14 vezes maior que a Groenlândia)?",
            [
                "Para manter as linhas de rumo retas e os ângulos conformes, o espaçamento entre os paralelos de latitude é esticado matematicamente pelo fator secante da latitude ($1 / \\cos\\phi$), fazendo com que a escala de área infle pelo fator quadrático $\\sec^2\\phi$, distorcendo desproporcionalmente as massas de terra de altas latitudes polares em relação às regiões equatoriais.",
                "Porque a Groenlândia foi derretida pelo aquecimento global e diminuiu de tamanho recentemente.",
                "Porque a África é uma ilha pequena no Oceano Índico que flutua em direção ao Polo Sul.",
                "Porque Gerhard Mercator errou os cálculos de multiplicação por falta de calculadoras digitais.",
                "Porque as rochas da Groenlândia são dez vezes mais densas que o granito da África."
            ],
            "A",
            r"**Etapa 1: A condição de conformidade na Projeção Cilíndrica de Mercator.**" + "\n" + r"Para que um mapa seja conforme (preservando a forma local dos objetos e garantindo que as linhas de rumo de bússola constante sejam segmentos de reta em uma carta náutica), a escala em qualquer direção infinitesimal precisa ser isotrópica. Como os meridianos em uma esfera real convergem nos polos com espaçamento proporcional a $\cos\phi$, ao forçá-los a serem retas paralelas verticais no mapa plano, Mercator esticou a escala longitudinal pelo fator $\sec\phi = 1 / \cos\phi$.",
            r"**Etapa 2: A distorção hiperbólica de área nas altas latitudes.**" + "\n" + r"Para preservar os ângulos locais retos, a escala vertical de latitude precisou ser esticada pelo mesmo fator $\sec\phi$. Consequentemente, o fator de ampliação de área local ($k_A$) cresce com o quadrado da secante da latitude:" + "\n" + r"$$k_A = \sec^2(\phi) = \frac{1}{\cos^2(\phi)}$$" + "\n" + r"- Na linha do Equador ($\phi = 0^\circ$): $k_A = 1$ (área sem distorção métrica)." + "\n" + r"- Na latitude da Groenlândia ($\phi \approx 70^\circ-80^\circ$, onde $\cos(70^\circ) \approx 0{,}34$ e $\cos(80^\circ) \approx 0{,}17$): o fator de ampliação de área varia de $9$ a mais de $30$ vezes!" + "\n" + r"Isso faz com que a Groenlândia (área real de $2{,}16 \text{ milhões de km}^2$) pareça no mapa ter o mesmo tamanho visual gigantesco de todo o continente africano (área real de $30{,}37 \text{ milhões de km}^2$), comprovando o Teorema de Gauss: nenhuma projeção de uma esfera em um plano pode preservar simultaneamente ângulos e áreas sem distorções."
        ),
        (
            "Durante um eclipse lunar total, quando a Lua penetra completamente no cone de sombra da umbra da Terra, ela não desaparece por completo em escuridão negra absoluta, mas adquire uma coloração avermelhada ou cobreada escura conhecida popularmente como 'Lua de Sangue'. Sob o ponto de vista da óptica física e da atmosfera planetária, explique por que a Lua continua iluminada com luz avermelhada mesmo estando inteiramente imersa na sombra da Terra:",
            [
                "Os raios de sol que tangenciam a Terra atravessam a espessa camada da atmosfera terrestre (troposfera e estratosfera); o espalhamento de Rayleigh espalha os comprimentos de onda azuis mais curtos para fora, enquanto os comprimentos de onda vermelhos mais longos sofrem refração atmosférica para dentro do cone de sombra, projetando a luz de todos os entardeceres e auroras da Terra simultaneamente sobre a superfície lunar.",
                "A Lua esquenta até entrar em combustão térmica transformando suas crateras em lava vermelha.",
                "O ferro do núcleo interno da Terra reflete raios X cósmicos que pintam a Lua de vermelho.",
                "A cor vermelha é gerada por lasers disparados por observatórios astronômicos da NASA.",
                "A Lua reflete a luz dos automóveis e cidades das capitais do hemisfério sul na escuridão."
            ],
            "A",
            r"**Etapa 1: O Espalhamento de Rayleigh na atmosfera terrestre.**" + "\n" + r"Conforme formulado por Lord Rayleigh, a intensidade da dispersão da luz solar por moléculas gasosas da atmosfera ($\text{N}_2$ e $\text{O}_2$) é inversamente proporcional à quarta potência do comprimento de onda da radiação eletromagnética ($I \propto 1/\lambda^4$). Ao atravessar centenas de quilômetros de ar tangencial no limbo da Terra, a luz de menor comprimento de onda (azul e violeta) é massivamente dispersada em todas as direções, permitindo que apenas a fração espectral de maior comprimento de onda (tons avermelhados e alaranjados, $\lambda \approx 650-700 \text{ nm}$) sobreviva à travessia com atenuação mínima.",
            r"**Etapa 2: Refração e projeção no cone de umbra lunar.**" + "\n" + r"Ao mesmo tempo, o gradiente vertical de densidade da atmosfera opera como uma colossal lente cilíndrica convergente curva: a refração atmosférica desvia esses feixes solares vermelhos em um ângulo de cerca de $1^\circ$ para dentro do cone de sombra geométrica da Terra. Essa luz residual filtrada — correspondente à soma de todos os pores do sol e alvoreceres que estão ocorrendo no perímetro do planeta naquele instante — incide sobre a poeira e regolito lunar e é refletida de volta aos olhos dos observadores na Terra, conferindo à Lua eclipsada o característico tom avermelhado da 'Lua de Sangue'."
        ),
        (
            "Avaliando a linha do horizonte em fotografias de grande angular tiradas de aviões comerciais de passageiros em altitude de cruzeiro ($h = 10 \\text{ km}$ a $12 \\text{ km}$ de altitude), a curvatura da linha do horizonte terrestre mal é perceptível ao olho humano desarmado, exigindo um campo de visão angular (FOV) muito amplo ($> 60^\circ$) para ser distinguida com precisão. Demonstre geometricamente por que a curvatura da Terra é sutil a $10 \\text{ km}$ de altitude calculando o ângulo de depressão do horizonte ($\theta = \\arccos(R / (R + h))$) e a fração do raio planetário correspondente à altitude do voo:",
            [
                "A altitude de 10 km corresponde a apenas cerca de 0,16% do raio colossal da Terra (6.371 km), gerando um ângulo de depressão do horizonte de apenas aproximadamente 3,2 graus; o horizonte permanece extremamente próximo do plano horizontal, tornando a curvatura imperceptível em janelas estreitas de cabine sem instrumentos de nivelamento óptico.",
                "A curvatura não é vista porque a Terra é perfeitamente plana até 500 quilômetros de altitude.",
                "O ângulo de depressão é de 90 graus fazendo o avião voar apontado para baixo em direção ao mar.",
                "A curvatura só aparece para quem viaja no assento do piloto com óculos polarizados especiais.",
                "O vidro da janela do avião possui uma lente que desentorta o planeta deixando tudo reto."
            ],
            "A",
            r"**Etapa 1: Proporção de escala geométrica entre a altitude do avião e o raio da Terra.**" + "\n" + r"A altitude de um voo comercial regular é de cerca de $h = 10 \text{ km} = 10.000 \text{ metros}$." + "\n" + r"O raio da Terra é $R = 6.371 \text{ km}$." + "\n" + r"A razão dimensional entre a altura do observador e o raio do planeta é:" + "\n" + r"$$\text{Proporção} = \frac{h}{R} = \frac{10 \text{ km}}{6.371 \text{ km}} \approx 0{,}00157 \implies 0{,}157\%$$" + "\n" + r"O avião encontra-se a míseros $0{,}16\%$ de distância em relação ao centro de curvatura do planeta (uma espessura relativa menor do que a película de tinta sobre uma bola de basquete).",
            r"**Etapa 2: Cálculo trigonométrico do ângulo de depressão do horizonte ($\theta$).**" + "\n" + r"No triângulo retângulo formado pelo centro da Terra ($O$), o ponto de tangência do horizonte visual ($H$) e o avião ($A$):" + "\n" + r"$$\cos(\theta) = \frac{R}{R + h} = \frac{6.371}{6.371 + 10} = \frac{6.371}{6.381} \approx 0{,}998433$$" + "\n" + r"Calculando o arco cosseno:" + "\n" + r"$$\theta = \arccos(0{,}998433) \approx 0{,}0560 \text{ radianos} \approx 3{,}21^\circ$$" + "\n" + r"O horizonte visual situa-se a uma depressão angular de apenas cerca de $3{,}2$ graus abaixo do nível reto dos olhos. Como o cérebro humano utiliza a cabine e o solo local como referências horizontais e as janelas dos aviões comerciais oferecem um campo de visão lateral estreito (FOV $< 40^\circ$), o arco circular de 3 graus parece praticamente indistinguível de uma linha horizontal reta sem uma régua ou instrumento de nível teodolítico, confirmando por que a constatação da esfericidade exigiu a genialidade da geometria dedutiva dos gregos antigos."
        ),
        (
            "No contexto dos ciclos astronômicos orbitais de Milankovitch formulados na década de 1920, o eixo de rotação da Terra esférica sofre um movimento cônico lento no espaço cósmico com período de aproximadamente $25.770 \\text{ anos}$ conhecido como 'Precessão dos Equinócios'. Qual é a causa física newtoniana dessa precessão axial e qual alteração ela provoca no céu noturno ao longo dos milênios em relação às estrelas polares de referência?",
            [
                "É causada pelo torque gravitacional diferencial exercido pela atração da Lua e do Sol sobre o bojo equatorial abaulado da Terra em rotação; a precessão faz o eixo axial descrever um círculo no espaço celestial, alterando periodicamente a estrela que atua como Estrela Polar do Norte (hoje é Polaris, mas há 4.000 anos foi Thuban e daqui a 12.000 anos será a brilhante Vega).",
                "É provocada pelo atrito da crosta terrestre com os anéis de poeira da atmosfera de Marte.",
                "É causada pela queima de carvão mineral nas bacias sedimentares durante a Idade Média.",
                "Faz o Polo Norte e o Polo Sul trocarem de lugar a cada 24 horas todos os anos no Natal.",
                "Não possui causa física, sendo uma ilusão óptica gerada pelo reflexo do Sol nos oceanos."
            ],
            "A",
            r"**Etapa 1: A física do torque gravitacional diferencial sobre o bojo equatorial.**" + "\n" + r"Como a Terra não é uma esfera perfeitamente rígida, mas um elipsoide com um bojo equatorial saliente ($21 \text{ km}$ a mais de raio no equador), e como seu plano equatorial está inclinado cerca de $23{,}44^\circ$ em relação ao plano da órbita lunar e da eclíptica solar, as forças de atração gravitacional do Sol e da Lua sobre a metade do bojo mais próxima são ligeiramente maiores que sobre a metade mais distante. Essa assimetria gera um torque resultante não nulo que tende a puxar o equador em direção ao plano da eclíptica.",
            r"**Etapa 2: A resposta giroscópica da precessão axial.**" + "\n" + r"Por ser um corpo maciço em alta rotação com enorme momento angular inercial ($L$), o planeta responde ao torque externo exatamente como um pião de brinquedo infantil que gira inclinado: em vez de tombar, o eixo de rotação executa uma precessão cônica lenta no sentido horário com período de cerca de $25.770 \text{ anos}$. Consequentemente, o polo norte celeste traça um círculo no firmamento com raio angular de $23{,}4^\circ$, mudando lentamente a estrela apontada como referência de navegação polar (ao tempo da construção das Pirâmides de Gizé no Egito era a estrela Thuban da constelação do Dragão; no presente é Polaris da Ursa Menor; e por volta do ano 14.000 d.C. será a estrela Vega da constelação da Lira)."
        ),
        (
            "No experimento de gravimetria e relatividade geral com os satélites gêmeos LAGEOS e LAGEOS 2 da NASA, feixes de raio laser emitidos de estações terrestres são refletidos por prismas de canto cúbico a cada órbita com precisão milimétrica. O experimento mediu o Efeito Lense-Thirring (arrasto do referencial inercial do espaço-tempo em torno de um corpo esférico girante previsto pela teoria da relatividade geral de Albert Einstein). Como a medição empírica desse efeito comprova conjuntamente a rotação, a massa e a geometria esférica tridimensional do planeta Terra?",
            [
                "A rotação de uma esfera massiva curva e arrasta o próprio tecido do espaço-tempo ao seu redor em um vórtice métrico quadridimensional, provocando uma precessão orbital dos nós dos satélites de cerca de 31 milissegundos de arco por ano, confirmando a geometria métrica de Kerr em torno da Terra.",
                "Os satélites LAGEOS provaram que a Terra é mantida no espaço por cabos de fibra de vidro esticados até o Sol.",
                "O experimento demonstrou que a gravidade da Terra não existe, sendo substituída pelo vento dos oceanos.",
                "Os prismas de vidro do LAGEOS derreteram ao cruzar a linha do Equador devido ao calor do vácuo cósmico.",
                "A medição comprovou que a Terra é estática e que o espaço-tempo é uma folha de papel rígida."
            ],
            "A",
            r"**Etapa 1: A métrica de Kerr e o arrasto do referencial inercial.**" + "\n" + r"Na teoria da relatividade geral de Einstein, um corpo esférico dotado de momento angular $J$ e massa $M$ não apenas curva o espaço-tempo pela sua massa (métrica estática de Schwarzschild), mas 'arrasta' as linhas de coordenadas inerciais no sentido da sua rotação (gravitomagnetismo / arrasto de referencial ou efeito Lense-Thirring).",
            r"**Etapa 2: Confirmação empírica pelos satélites LAGEOS.**" + "\n" + r"O tensor métrico de Kerr gera uma força gravitomagnética análoga ao campo magnético de uma carga elétrica girante. Nos satélites LAGEOS orbitando a 5.900 km de altitude, essa distorção do espaço-tempo em torno da Terra esférica faz o plano orbital precessar cerca de 31 milissegundos de arco a cada ano. A concordância de 99% entre a medição a laser e a previsão teórica para uma esfera em rotação fornece a prova física mais sofisticada da geometria tridimensional e dinâmica da Terra no espaço."
        ),
        (
            "Em 1798, o cientista britânico Henry Cavendish realizou o célebre experimento da balança de torção para 'pesar a Terra'. Medindo a atração gravitacional minúscula entre esferas de chumbo de massas calibradas em laboratório ($m_1$ e $m_2$) e determinando a constante da gravitação universal ($G = 6{,}67 \times 10^{-11} \\text{ N}\\cdot\\text{m}^2/\\text{kg}^2$), Cavendish calculou a massa total da Terra ($M \\approx 5{,}97 \\times 10^{24} \\text{ kg}$) e sua densidade volumétrica média ($\\rho_{\\text{médio}} = \\frac{M}{\\frac{4}{3}\\pi R^3} \\approx 5{,}515 \\text{ g/cm}^3$). Sabendo que a densidade média das rochas da crosta terrestre na superfície (como granitos e basaltos) varia de apenas $2{,}7 \\text{ a } 3{,}0 \\text{ g/cm}^3$, qual foi a dedução geofísica revolucionária derivada do experimento de Cavendish?",
            [
                "A densidade média da Terra (5,5 g/cm³) é quase o dobro da densidade das rochas da crosta superficial (2,7 g/cm³), provando que o interior profundo do planeta não é oco nem homogêneo, mas deve conter materiais extraordinariamente densos e metálicos concentrados no núcleo.",
                "Cavendish provou que a Terra é completamente oca por dentro e cheia de ar pressurizado.",
                "O experimento demonstrou que a Terra é feita de madeira leve que flutua no éter cósmico.",
                "Cavendish calculou que o centro da Terra é feito de gás hélio comprimido mais leve que a atmosfera.",
                "O experimento provou que todas as rochas do planeta possuem exatamente a mesma densidade da água doce."
            ],
            "A",
            r"**Etapa 1: A medição de G pela balança de torção.**" + "\n" + r"Através da balança de torção de alta sensibilidade com fio de quartzo, Cavendish mediu a deflexão angular causada pela atração newtoniana direta entre esferas de chumbo suspensas, determinando experimentalmente o valor da constante $G$. Conhecendo o raio da Terra ($R \approx 6.371 \text{ km}$) e a aceleração gravitacional na superfície ($g \approx 9{,}81 \text{ m/s}^2$), ele calculou a massa da Terra: $M = \frac{g R^2}{G} \approx 5{,}97 \times 10^{24} \text{ kg}$.",
            r"**Etapa 2: A descoberta da densidade e estrutura interna diferenciada.**" + "\n" + r"Dividindo a massa total pelo volume esférico planetário ($V = \frac{4}{3}\pi R^3 \approx 1{,}083 \times 10^{12} \text{ km}^3$), Cavendish obteve a densidade média global: $\rho_{\text{Terra}} \approx 5.515 \text{ kg/m}^3 = 5{,}515 \text{ g/cm}^3$. Ao constatar que esse valor é mais que o dobro da densidade dos granitos continentais ($2{,}7 \text{ g/cm}^3$), ele provou pela primeira vez que as camadas internas da geosfera tornam-se progressivamente mais densas em direção ao centro, antecipando em mais de um século a descoberta sismológica do monumental núcleo metálico de ferro-níquel."
        ),
        (
            "Em um levantamento gravimétrico geodésico regional realizado no platô de uma cordilheira montanhosa a uma altitude de $h = 2.000 \\text{ metros}$ acima do nível do mar, a leitura do gravímetro deve ser corrigida pela 'Correção de Ar Livre' ($\\Delta g_{\\text{AL}} = +0{,}3086 \\text{ mGal/m} \\cdot h$) e pela 'Correção de Bouguer' ($\\Delta g_B = -2\\pi G \\rho h = -0{,}1119 \\text{ mGal/m} \\cdot h$, considerando rochas com densidade média $\\rho = 2{,}67 \\text{ g/cm}^3$). Calcule a variação líquida combinada esperada (em miligals) para a gravidade teórica de referência nessa altitude e explique como a anomalia de Bouguer negativa observada sob grandes cadeias de montanhas comprova o modelo da isostasia da Terra esférica:",
            [
                "Variação líquida de aproximadamente +393,4 mGal na redução de placa; a anomalia de Bouguer fortemente negativa sob montanhas decorre da presença de raízes crustais profundas de baixa densidade imersas no manto mais denso, confirmando a compensação isostática sob o geoide da Terra.",
                "Variação nula; a gravidade é absolutamente idêntica no topo do Everest e no fundo da Fossa das Marianas.",
                "Variação de 10.000 mGal; no topo das montanhas a gravidade é invertida empurrando as pessoas para o céu.",
                "Variação negativa de 500 Gal; a montanha atrai a Lua anulando o campo magnético local.",
                "A correção de Bouguer não se aplica à Terra porque montanhas são feitas de ar comprimido."
            ],
            "A",
            r"**Etapa 1: Aplicação das correções de Ar Livre e de Bouguer.**" + "\n" + r"A Correção de Ar Livre compensa a maior distância em relação ao centro da Terra esférica ($+0{,}3086 \text{ mGal}$ a cada metro de elevação): $\Delta g_{\text{AL}} = 0{,}3086 \times 2.000 = +617{,}2 \text{ mGal}$. A Correção de Placa de Bouguer desconta a atração gravitacional adicional da massa rochosa da montanha situada entre o observador e o nível do mar ($-0{,}1119 \text{ mGal/m}$ para rocha padrão de $2{,}67 \text{ g/cm}^3$): $\Delta g_B = -0{,}1119 \times 2.000 = -223{,}8 \text{ mGal}$. A correção combinada de gravidade teórica na altitude é: $\Delta g_{\text{líquido}} = +617{,}2 - 223{,}8 = +393{,}4 \text{ mGal}$.",
            r"**Etapa 2: A prova da isostasia na anomalia de Bouguer.**" + "\n" + r"Quando se aplica essa correção aos dados de campo em grandes cordilheiras montanhosas (como os Andes ou os Alpes), o valor de gravidade medido é substancialmente menor do que o previsto (Anomalia de Bouguer fortemente negativa, atingindo $-200$ a $-300 \text{ mGal}$). Essa deficiência de massa subterrânea comprova a hipótese da Isostasia de Airy: a alta montanha não é sustentada pela rigidez mecânica da crosta, mas flutua hidrostaticamente sobre o manto astenosférico denso através de uma profunda 'raiz' de rochas graníticas leves. Essa dinâmica de equilíbrio isostático hidrostático é uma característica intrínseca do comportamento físico de um geoide planetário esférico."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")

    # Geração das questões
    # Nível Básico
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI13 | dificuldade: basico | objeto: esfericidade-da-terra-evidencias-cientificas -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI13 | dificuldade: intermediario | objeto: esfericidade-da-terra-evidencias-cientificas -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI13 | dificuldade: dificil | objeto: esfericidade-da-terra-evidencias-cientificas -->")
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
    lines.append("- BOCZKO, Roberto. Conceitos de Astronomia. São Paulo: Edgard Blücher, 1984.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- FRAKNOI, Andrew; MORRISON, David; WOLFF, Sidney C. Astronomy. Houston: OpenStax, 2016.")
    lines.append("- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 3. ed. São Paulo: Livraria da Física, 2014.")
    lines.append("- SAGAN, Carl. Cosmos. New York: Random House, 1980.")
    lines.append("")

    # Salva no arquivo temporário
    draft_path = "temp_draft.md"
    content = "\n".join(lines) + "\n"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Rascunho salvo em {draft_path}. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

    # Executa o validador oficial Educamob
    target_path = "content/fundamental-2/6-ano/ciencias/cap-12-esfericidade-da-terra/ebooks/ef06ci13-exercicios.md"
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
    create_cap12_questions()

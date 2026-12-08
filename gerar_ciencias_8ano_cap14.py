# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 8º Ano
Capítulo 14: Circulação Atmosférica e Oceânica e Climas Regionais
Código BNCC: EF08CI14
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import os
import random
import re
import subprocess

questoes_basicas = [
    (
        "Qual é o motor térmico primário que impulsiona os ventos na atmosfera e as correntes nos oceanos em escala planetária?",
        [
            "O aquecimento desigual da superfície terrestre pelo Sol, que aquece mais intensamente a região equatorial do que as regiões polares.",
            "O atrito constante dos aviões a jato que voam nas rotas comerciais internacionais.",
            "A gravidade da Lua que puxa o ar da atmosfera para fora do planeta.",
            "A queima de florestas e pastagens pelas populações rurais em todos os continentes.",
            "O calor emitido pelas lâmpadas de iluminação pública das grandes cidades industriais."
        ],
        "A",
        "Motor da circulação planetária: A geometria esférica e a inclinação axial da Terra concentram a energia solar no equador (superávit radiativo) e a dispersam nos polos (déficit radiativo), criando gradientes térmicos e de pressão que movem a atmosfera e os oceanos."
    ),
    (
        "O que é a 'convecção térmica' no ar atmosférico?",
        [
            "O movimento em que o ar aquecido na superfície se expande, torna-se menos denso e sobe, enquanto o ar frio das camadas superiores, mais denso, desce para ocupar o seu lugar.",
            "A solidificação instantânea dos gases atmosféricos quando expostos à luz solar.",
            "A transformação do gás oxigênio em vapor d'água líquido sob alta pressão.",
            "O congelamento das moléculas de ar durante os dias quentes de verão.",
            "A perda total de massa do ar quando ele entra em contato com o solo seco."
        ],
        "A",
        "Mecanismo da convecção: A variação de densidade gerada por diferenças de temperatura cria correntes convectivas ascendentes de ar quente e descendentes de ar frio, estruturando as células de circulação atmosférica."
    ),
    (
        "Como a força inercial aparente de Coriolis, decorrente da rotação da Terra de oeste para leste, desvia a trajetória dos ventos globais?",
        [
            "Desvia os ventos para a direita no Hemisfério Norte e para a esquerda no Hemisfério Sul.",
            "Desvia todos os ventos exclusivamente para cima em direção ao espaço sideral.",
            "Desvia os ventos para o sul no Hemisfério Norte e para o norte no Hemisfério Sul.",
            "Impede que o ar se desloque, paralisando os ventos em todo o planeta.",
            "Desvia os ventos para a esquerda no Hemisfério Norte e para a direita no Hemisfério Sul."
        ],
        "A",
        "Efeito de Coriolis: Em um referencial em rotação (a Terra), corpos em movimento retilíneo parecem sofrer uma deflexão lateral aparente: para a direita da trajetória no hemisfério Norte e para a esquerda no hemisfério Sul."
    ),
    (
        "O que são os 'Ventos Alísios' na circulação geral da atmosfera?",
        [
            "Ventos constantes que sopram das zonas de alta pressão subtropicais (por volta de 30° N e S) em direção à zona de baixa pressão equatorial (de leste para oeste).",
            "Ventos tempestuosos de inverno que sopram exclusivamente do polo sul em direção a Brasília.",
            "Brisas marítimas fracas que ocorrem apenas durante a madrugada nas praias desertas.",
            "Massas de ar seco que se movem de oeste para leste sobre as geleiras da Antártica.",
            "Furacões destrutivos que destroem cidades costeiras todos os finais de semana."
        ],
        "A",
        "Ventos alísios: Feixes de vento persistentes gerados no ramo inferior da Célula de Hadley; a deflexão de Coriolis os faz soprar de nordeste no hemisfério Norte (alísios de NE) e de sudeste no hemisfério Sul (alísios de SE)."
    ),
    (
        "O que caracteriza a 'Zona de Convergência Intertropical' (ZCIT)?",
        [
            "Uma faixa equatorial de baixa pressão atmosférica onde os ventos alísios de ambos os hemisférios se encontram, favorecendo a ascensão de ar quente e úmido e a formação de chuvas abundantes.",
            "A região mais fria e seca do planeta Terra localizada exatamente sobre o polo norte.",
            "Um deserto de areia gigante que corta o meio do oceano Atlântico de ponta a ponta.",
            "Uma cadeia de montanhas rochosas que divide a América do Norte da América do Sul.",
            "Uma área onde os ventos sopram para baixo congelando todas as nuvens da atmosfera."
        ],
        "A",
        "Zona de Convergência Intertropical (ZCIT): Cinturão de calmaria e convecção profunda equatorial; a convergência dos alísios alimenta nuvens cumulonimbus de grande desenvolvimento vertical, sendo o principal sistema meteorológico indutor de chuvas no norte e nordeste do Brasil."
    ),
    (
        "Por que a maioria dos grandes desertos do mundo (como o Saara, o deserto da Arábia e o deserto australiano) localiza-se próximo às latitudes de 30 graus Norte e Sul?",
        [
            "Porque nessas latitudes subtropicais ocorre a descida (subsidência) de massas de ar seco das Células de Hadley, criando zonas de alta pressão que inibem a formação de nuvens e chuvas.",
            "Porque os animais dessas regiões bebem toda a água da chuva antes que ela toque o solo.",
            "Porque o solo nessas latitudes é feito de carvão que atrai calor solar destrutivo.",
            "Porque o oxigênio desaparece nessas regiões impedindo a condensação do vapor d'água.",
            "Porque a gravidade nessas latitudes é tão forte que puxa as nuvens para o centro da Terra."
        ],
        "A",
        "Cinturão de desertos subtropicais: O ar quente que ascendeu no equador desidratou-se por precipitação; ao atingir ~30° de latitude, ele desce (subside); a compressão adiabática o aquece e reduz sua umidade relativa, dissipando nuvens e gerando perene aridez."
    ),
    (
        "Como a Corrente do Golfo (Gulf Stream), uma corrente marítima quente superficial do Atlântico Norte, influencia o clima da Europa Ocidental?",
        [
            "Transporta águas aquecidas do Golfo do México para a costa europeia, amenizando os invernos da Europa Ocidental e tornando-os muito mais amenos do que os de outras regiões na mesma latitude.",
            "Congela os portos da Noruega e do Reino Unido durante todo o ano letivo.",
            "Transforma a Europa em um deserto árido e arenoso idêntico ao deserto do Saara.",
            "Provoca erupções vulcânicas submarinas que aquecem as praias até cem graus Celsius.",
            "Impede a navegação de barcos comerciais por transformar a água do mar em gelo seco."
        ],
        "A",
        "Papel climático da Corrente do Golfo: Ao liberar calor sensível e latente para os ventos de oeste que sopram sobre a Europa, essa corrente marítima quente impede o congelamento de portos em latitudes boreais elevadas (como na Noruega e Reino Unido)."
    ),
    (
        "Qual é a relação direta entre a passagem da corrente marítima fria de Humboldt (ou Corrente do Peru) e a hiperaridez observada no Deserto do Atacama, no Chile?",
        [
            "A água fria resfria a camada inferior de ar litorânea, impedindo a evaporação vigorosa e criando uma inversão térmica que bloqueia a subida do ar e a formação de chuvas convectivas.",
            "A corrente de Humboldt transporta lava vulcânica que queima todas as gotas de chuva.",
            "A corrente de Humboldt evapora todo o oceano Pacífico transformando a água em sal seco.",
            "Os peixes da corrente de Humboldt absorvem todas as nuvens de chuva da atmosfera chilena.",
            "A corrente fria empurra o ar quente para o espaço impedindo a chegada de oxigênio."
        ],
        "A",
        "Correntes frias e desertos costeiros: O ar que sopra sobre águas oceânicas frias torna-se frio e estável na base; essa inversão térmica estanca a convecção; com a Cordilheira dos Andes bloqueando a umidade do leste, o Atacama consolida-se como o deserto não polar mais seco do planeta."
    ),
    (
        "O que são os chamados 'Rios Voadores' da Amazônia e qual é a sua importância para o regime de chuvas no Brasil?",
        [
            "Enormes fluxos aéreos de vapor d'água produzidos pela transpiração da Floresta Amazônica, que são transportados pelos ventos alísios até a Cordilheira dos Andes e desviados para o Centro-Oeste, Sudeste e Sul do Brasil, alimentando as chuvas nessas regiões.",
            "Canais de água líquida que flutuam no céu a cinco mil metros de altitude sem cair no solo.",
            "Pássaros aquáticos gigantes que transportam água nos bicos para irrigar as plantações do Sul.",
            "Dutos de metal instalados por engenheiros para bombear água dos rios da Amazônia para São Paulo.",
            "Nuvens carregadas de chuva que se movem exclusivamente à noite de leste para oeste."
        ],
        "A",
        "Rios voadores amazônicos: As árvores da floresta bombeiam centenas de milhões de litros de água por evapotranspiração para a atmosfera; a barreira andina canaliza esse vapor para o centro-sul do continente sul-americano, abastecendo bacias hidrográficas cruciais para a agricultura e geração hidrelétrica."
    ),
    (
        "Qual é o motor que move a 'Circulação Termohalina' profunda nos oceanos globais (a grande fita transportadora oceânica)?",
        [
            "Diferenças de densidade da água do mar, causadas por variações de temperatura (termo) e de salinidade (halina).",
            "A força magnética emitida pelos cabos de fibra óptica submarinos instalados no oceano.",
            "O nado sincronizado de cardumes de baleias e tubarões nos mares polares.",
            "A atração elétrica exercida pelos minerais de ferro presentes no fundo das fossas marinhas.",
            "O vento fraco que sopra sobre as profundezas escuras dos oceanos a quatro mil metros."
        ],
        "A",
        "Circulação termohalina profunda: Águas polares superficiais muito frias e salinas tornam-se densas e afundam nos mares do Atlântico Norte e da Antártica, iniciando um circuito abissal lento que percorre todos os oceanos do planeta ao longo de séculos."
    ),
    (
        "Como a maritimidade afeta a amplitude térmica (diferença entre a temperatura máxima e a temperatura mínima) de cidades litorâneas como o Rio de Janeiro ou Salvador?",
        [
            "Reduz a amplitude térmica diária e anual, mantendo as temperaturas mais amenas e estáveis devido ao alto calor específico da água do mar.",
            "Aumenta a amplitude térmica fazendo a cidade congelar de noite e ferver de dia.",
            "Faz com que a temperatura da cidade seja idêntica à temperatura do topo do Monte Everest.",
            "Impede a ocorrência de vento tornando o ar da praia perfeitamente imóvel o ano inteiro.",
            "Transforma a água da praia em vapor d'água a cem graus Celsius durante a madrugada."
        ],
        "A",
        "Efeito termorregulador da maritimidade: Como a água aquece e resfria muito lentamente em relação ao solo terrestre, massas de ar marítimas amortecem os picos de calor diurno e o resfriamento noturno, comprimindo a amplitude térmica."
    ),
    (
        "Como a brisa marítima e a brisa terrestre são formadas ao longo de um dia típico nas praias litorâneas?",
        [
            "De dia, a terra aquece mais rápido que o mar, o ar sobre ela sobe e o ar fresco do mar sopra em direção à praia (brisa marítima); de noite, a terra resfria mais rápido que o mar e o vento sopra da terra para o mar (brisa terrestre).",
            "De dia o mar congela empurrando ar frio para a cidade e de noite o mar ferve emitindo vapor.",
            "A brisa marítima é produzida pelo motor dos navios que navegam próximos da praia durante a tarde.",
            "O vento sopra sempre na mesma direção da terra para o mar durante todas as vinte e quatro horas do dia.",
            "As brisas ocorrem apenas quando a maré está completamente seca sem nenhuma gota de água na praia."
        ],
        "A",
        "Mecanismo termocirulatória da brisa litorânea: O contraste térmico diurno solo-oceano gera uma minicélula convectiva local; de dia a baixa pressão sobre a terra atrai a brisa marítima; de noite a inversão de temperatura inverte a circulação (brisa terrestre)."
    ),
    (
        "O que são os 'Giros Oceânicos' superficiais e em qual sentido eles giram no Hemisfério Sul?",
        [
            "Grandes sistemas circulares de correntes marinhas impulsionados pelos ventos e desviados por Coriolis; no Hemisfério Sul giram no sentido anti-horário.",
            "Redemoinhos violentos que engolem navios inteiros puxando-os para o centro da Terra.",
            "Canais retos de água doce que atravessam os mares polares sem sofrer desvios.",
            "Grandes sistemas circulares que giram exclusivamente no sentido horário em ambos os hemisférios.",
            "Camadas de gelo sólido que giram no ar acima da atmosfera marinha."
        ],
        "A",
        "Giros subtropicais oceânicos: O acoplamento entre os ventos alísios (de leste), os ventos de oeste e a força de Coriolis estabelece giros oceânicos subtropicais fechados que giram no sentido horário no hemisfério Norte e anti-horário no hemisfério Sul."
    ),
    (
        "Qual é o impacto da altitude no clima de cidades serranas brasileiras como Campos do Jordão (SP) ou Petrópolis (RJ) quando comparadas a cidades litorâneas na mesma latitude?",
        [
            "Apresentam temperaturas médias consideravelmente mais baixas, pois a atmosfera em maiores altitudes é menos densa e retém menos calor emitido pela superfície.",
            "Apresentam temperaturas dez graus mais altas porque estão mais próximas do Sol.",
            "Apresentam ausência total de chuvas tornando-se desertos áridos de areia branca.",
            "Não sofrem nenhuma influência climática porque a altitude não afeta a atmosfera terrestre.",
            "Apresentam pressão atmosférica mais elevada do que o nível do mar."
        ],
        "A",
        "Efeito da altitude: A troposfera é aquecida de baixo para cima pela radiação da superfície; à medida que a altitude se eleva, a pressão cai, o ar torna-se rarefeito e a temperatura decresce a uma taxa média de aproximadamente 6,5 °C a cada 1.000 metros de elevação."
    ),
    (
        "O que acontece com uma massa de ar úmida quando ela encontra uma barreira de montanhas (como a Serra do Mar no Brasil) e é forçada a subir?",
        [
            "O ar sobe pela encosta da montanha, sofre resfriamento adiabático, condensa seu vapor d'água e provoca chuvas orográficas (de relevo) na encosta voltada para o vento (barlavento).",
            "O ar queima instantaneamente liberando fumaça cinzenta sobre o topo da montanha.",
            "O ar é empurrado de volta para o oceano sem sofrer nenhuma alteração de temperatura.",
            "A montanha se desfaz e é arrastada pela força do vento em direção aos rios.",
            "O vapor d'água se transforma em petróleo cru líquido que escorre pelas pedras."
        ],
        "A",
        "Chuva orográfica e relevo: O aclive forçado (barlavento) induz expansão e condensação adiabática com precipitação intensa; ao transpor o cume e descer a encosta oposta (sotavento), o ar desce seco e aquece (efeito Föhn), criando áreas de sombra de chuva."
    ),
    (
        "Qual corrente marítima fria banha a costa ocidental da África do Sul e da Namíbia, contribuindo para a formação do Deserto da Namíbia?",
        [
            "Corrente de Benguela.",
            "Corrente do Golfo.",
            "Corrente do Brasil.",
            "Corrente das Agulhas quentes.",
            "Corrente Equatorial do Norte."
        ],
        "A",
        "Corrente de Benguela e aridez costeira: Flui para o norte ao longo da costa atlântica sudoeste africana; suas águas subantárticas geladas inibem a convecção e produzem nevoeiros litorâneos sem chuva, gerando o deserto hiperárido da Namíbia."
    ),
    (
        "O que é a 'Ressurgência' (upwelling) marinha e qual é a sua importância econômica e ecológica para a costa de cidades como Cabo Frio, no Rio de Janeiro?",
        [
            "A subida de águas profundas, frias e ricas em nutrientes minerais para a superfície marinha, estimulando a proliferação de fitoplâncton e transformando a região em uma das mais piscosas e produtivas para a pesca.",
            "A saída de lava vulcânica fervente do fundo do mar que mata todas as espécies de peixes.",
            "O surgimento de icebergs gigantes na praia que congelam a areia durante o verão.",
            "O desaparecimento repentino de toda a água do mar durante as marés de lua nova.",
            "A poluição da água por esgoto doméstico não tratado que afasta os animais marinhos."
        ],
        "A",
        "Fenômeno da ressurgência costeira: Ventos favoráveis (como os ventos de nordeste em Cabo Frio) empurram a camada superficial de água para longe da costa (transporte de Ekman); para compensar, águas abissais frias e repletas de nitratos e fosfatos sobem, fertilizando a cadeia alimentar marinha."
    ),
    (
        "Como a vegetação de grandes florestas tropicais atua como moderador do clima regional e da umidade atmosférica?",
        [
            "Retira água do solo profundo através de suas raízes e a transfere ativamente para o ar na forma de vapor pela evapotranspiração foliar, resfriando a temperatura local e mantendo a umidade do ar elevada.",
            "Consome todo o oxigênio da atmosfera impedindo a sobrevivência de outros seres vivos.",
            "Aquece o ar como se fosse um aquecedor elétrico gigante instalado nas árvores.",
            "Impede que os raios solares toquem o solo transformando a floresta em um bloco de gelo.",
            "Seca os rios da região por evaporar a água antes que ela chegue ao mar."
        ],
        "A",
        "Balanço hídrico e florestas tropicais: A copa contínua dissipa a radiação incidente convertendo calor sensível em calor latente de evapotranspiração, agindo como um gigantesco ar-condicionado biofísico e bomba biótica que atrai umidade do oceano."
    ),
    (
        "Por que as regiões polares da Terra são classificadas climatologicamente como desertos frios?",
        [
            "Porque, devido às temperaturas extremamente baixas, a evaporação é mínima e o ar frio retém pouquíssima quantidade de vapor d'água, resultando em taxas anuais de precipitação extremamente baixas.",
            "Porque as regiões polares são cobertas por areia amarela idêntica à do deserto do Saara.",
            "Porque não existem ventos nas regiões polares em nenhum mês do ano.",
            "Porque o solo polar é formado exclusivamente por lava vulcânica recém-resfriada.",
            "Porque a luz solar não atinge as regiões polares sob nenhuma hipótese."
        ],
        "A",
        "Aridez polar: O ar muito frio tem baixíssima capacidade de saturação de vapor d'água (baixa umidade específica); além disso, sistemas persistentes de alta pressão polar inibem convecção, fazendo a Antártica e o Ártico receberem menos de 100 a 200 mm de precipitação líquida equivalente/ano."
    ),
    (
        "Em qual camada da atmosfera terrestre ocorrem praticamente todos os fenômenos meteorológicos que afetam o clima e a vida humana (como nuvens, ventos, chuvas e frentes frias)?",
        [
            "Troposfera.",
            "Termosfera.",
            "Exosfera.",
            "Mesosfera superior.",
            "Magnetosfera profunda."
        ],
        "A",
        "Troposfera: Camada basal da atmosfera (estendendo-se do solo até cerca de 8-12 km nos polos e 16-18 km no equador) que concentra mais de 75% da massa de ar do planeta e quase 99% de todo o vapor d'água."
    )
]

questoes_intermediarias = [
    (
        "A circulação geral da atmosfera é dividida em três células meridionais acopladas em cada hemisfério. Quais são os nomes corretos dessas três células da linha do Equador em direção aos polos terrestres?",
        [
            "Célula de Hadley (de 0° a 30°), Célula de Ferrel (de 30° a 60°) e Célula Polar (de 60° a 90°).",
            "Célula de Newton, Célula de Galileu e Célula de Einstein.",
            "Célula Eclíptica, Célula Equatorial e Célula Antártica.",
            "Célula de Coriolis, Célula do Golfo e Célula de Humboldt.",
            "Célula Magmática, Célula Litosférica e Célula Hidroelétrica."
        ],
        "A",
        "Modelo tricelular de circulação meridional: A Célula de Hadley é termicamente direta (ascensão no equador, descida nos trópicos); a Célula Polar também é direta (ar frio descendo no polo); a Célula de Ferrel intermediária é termicamente indireta, movida como engrenagem mecânica pelo atrito entre Hadley e a frente polar."
    ),
    (
        "O 'Transporte de Ekman' na oceanografia física descreve a resposta da coluna de água superficial ao atrito persistente exercido pelos ventos sobre a superfície do mar. Devido à combinação do atrito viscoso com o efeito de Coriolis, qual é a direção do fluxo de transporte líquido total da camada de água superficial de Ekman em relação à direção do vento?",
        [
            "O transporte líquido total de água ocorre a 90 graus à DIREITA da direção do vento no Hemisfério Norte e a 90 graus à ESQUERDA da direção do vento no Hemisfério Sul.",
            "O transporte de água ocorre exatamente na mesma direção paralela do vento sem nenhum desvio lateral.",
            "A água se move a 180 graus no sentido contrário ao vento como se estivesse voltando para trás.",
            "A água é empurrada para baixo em linha reta vertical em direção ao centro da Terra.",
            "O transporte líquido varia aleatoriamente entre zero e trezentos e sessenta graus a cada minuto."
        ],
        "A",
        "Espiral e transporte líquido de Ekman: O vento arrasta a camada superficial de água; Coriolis desvia essa camada superior a 45°; camadas inferiores sucessivas sofrem maior deflexão com velocidade decrescente (espiral de Ekman); a integração vetorial em profundidade (até ~50-100m) gera transporte líquido perpendicular (90°) à direção do vento."
    ),
    (
        "A Circulação de Revolvimento Meridional do Atlântico (AMOC - Atlantic Meridional Overturning Circulation) é um componente vital da circulação oceânica global. Qual impacto climático severo tem sido projetado pela comunidade científica internacional caso o derretimento acelerado das geleiras da Groenlândia injete volumes massivos de água doce na bacia do Atlântico Norte?",
        [
            "A diluição de água doce diminui a densidade da água superficial, inibindo seu afundamento (convecção profunda) e enfraquecendo a AMOC, o que pode resfriar severamente o noroeste da Europa e desregular os padrões mundiais de monções tropicais.",
            "O Atlântico Norte ferve e evapora completamente transformando o oceano em um vale de sal seco.",
            "A água doce aumenta a salinidade do mar tornando o oceano duas vezes mais salgado em dez dias.",
            "O clima da Europa se transforma no clima do deserto do Saara com calor de cinquenta graus o ano inteiro.",
            "O eixo de rotação da Terra se inverte fazendo o Sol nascer no polo sul geográfico."
        ],
        "A",
        "Vulnerabilidade e 'tipping point' da AMOC: A água doce possui densidade consideravelmente inferior à água salina; o aporte excessivo de água de degelo na Groenlândia impede que as águas superficiais do Atlântico Norte atinjam a densidade crítica para afundar na região subpolar, enfraquecendo a fita transportadora que traz calor para o Atlântico Norte."
    ),
    (
        "O fenômeno do 'Vento Föhn' (ou Vento Chinook) ocorre quando uma massa de ar úmida transpõe uma cadeia de montanhas elevada. Qual processo termodinâmico explica por que o ar atinge o sotavento (lado oposto da montanha) consideravelmente mais quente e seco do que quando iniciou a subida?",
        [
            "O ar sobe resfriando-se pela taxa adiabática úmida (cerca de 5 a 6 °C/km) e perde vapor pela precipitação orográfica; ao descer pelo sotavento já desprovido de umidade, ele é comprimido e aquece pela taxa adiabática seca (cerca de 10 °C/km), chegando à base muito mais quente e seco.",
            "O ar entra em contato com o magma das rochas vulcânicas do pico da montanha que o queima diretamente.",
            "A montanha emite radiação laser que destrói as moléculas de água do ar durante a descida.",
            "O oxigênio do ar é convertido em gás hélio comprimido que ferve em baixas altitudes.",
            "A velocidade extrema da descida gera atrito contra o solo transformando a areia em vidro quente."
        ],
        "A",
        "Termodinâmica do efeito Föhn: Na subida a condensação libera calor latente que compensa parte do resfriamento (gradiente úmido menor); na descida, sem condensação, todo o trabalho mecânico de compressão barométrica converte-se em calor sensível à taxa seca máxima, produzindo ventos quentes e ressecantes."
    ),
    (
        "A 'Teoria da Bomba Biótica' de umidade, formulada pelos físicos russos Victor Gorshkov e Anastassia Makarieva, propõe um papel revolucionário das grandes florestas continentais contínuas (como a Floresta Amazônica) na circulação atmosférica. O que estabelece essa teoria sobre a manutenção dos ventos úmidos para o interior do continente?",
        [
            "A intensa evapotranspiração da floresta cria um gradiente sustentado de condensação de vapor d'água na baixa atmosfera, reduzindo a pressão atmosférica local sobre a floresta e transformando o continente em uma bomba que atrai massas de ar úmidas do oceano para o interior.",
            "A floresta atua como um ventilador mecânico cujos troncos de árvores empurram fisicamente o ar para as cidades.",
            "As árvores sugam o oxigênio do oceano e o liberam nos rios para acelerar o fluxo das águas.",
            "A umidade amazônica é produzida pela queima de gases combustíveis presentes nas raízes dos cipós.",
            "A bomba biótica é uma técnica de engenharia espacial utilizada para irrigar o solo lunar."
        ],
        "A",
        "Mecanismo da Bomba Biótica de condensação: A condensação massiva do vapor d'água transpirado pelas árvores provoca queda brusca na pressão parcial do vapor e na densidade do ar na coluna atmosférica; esse vácuo relativo induz convecção sustentada e puxa ventos úmidos do Atlântico contra o gradiente térmico convencional."
    ),
    (
        "A Zona de Convergência do Atlântico Sul (ZCAS) é um dos principais sistemas meteorológicos indutores de precipitação no verão da América do Sul. Quais são as características estruturais e os impactos meteorológicos da ZCAS no Brasil?",
        [
            "Uma faixa persistente de nebulosidade e chuvas orientada no sentido noroeste-sudeste, que se estende do sul da Amazônia até o Sudeste e o oceano Atlântico subtropical, provocando dias consecutivos de chuvas volumosas e riscos de deslizamentos e enchentes.",
            "Uma onda de frio polar seco que atinge exclusivamente o litoral do estado do Ceará no verão.",
            "Um tornado gigante que gira em sentido horário no meio da floresta amazônica durante o inverno.",
            "Uma massa de ar seco que impede a ocorrência de chuvas no estado de Minas Gerais por seis meses.",
            "Um fenômeno marinho que transforma a água da Baía de Guanabara em água mineral com gás."
        ],
        "A",
        "Estrutura da ZCAS: Acopla o escoamento de umidade amazônica canalizado pelo Jato de Baixos Níveis (JBN) a cavados baroclínicos em médios níveis e à convecção subtropical; a persistência de sua banda de convergência por mais de 4 a 7 dias é a grande causadora de desastres geológicos de verão no Sudeste (Rio de Janeiro, Minas Gerais, São Paulo)."
    ),
    (
        "O fenômeno da 'Oscilação Decadal do Pacífico' (PDO) e suas fases quente e fria afetam as condições climáticas de diversas partes do globo em escalas decenais (20 a 30 anos). Como a fase positiva (quente) da PDO no Pacífico Norte se manifesta e como ela modula os eventos de El Niño?",
        [
            "Manifesta-se por anomalias de aquecimento nas águas costeiras do leste do Pacífico e resfriamento no Pacífico central/oeste, criando um ambiente oceano-atmosférico favorável que potencializa a intensidade e a frequência de episódios de El Niño.",
            "Manifesta-se pelo congelamento instantâneo do Mar do Japão durante a estação da primavera.",
            "Manifesta-se pelo aumento da velocidade da luz sobre o oceano Pacífico durante a noite.",
            "Inibe completamente a ocorrência de qualquer El Niño ou La Niña por até cem anos consecutivos.",
            "Transforma a atmosfera do Pacífico em uma câmara de gás metano sem circulação de vento."
        ],
        "A",
        "Teleconexões da PDO: A fase positiva da PDO assemelha-se a um padrão espacial amplificado de El Niño estendido por décadas; a concordância entre uma PDO positiva e um evento de El Niño intensifica os impactos pluviométricos (como enchentes severas no Sul do Brasil e secas graves na Amazônia)."
    ),
    (
        "As florestas tropicais e as savanas da África Ocidental e da Índia são fortemente dependentes do regime de 'Monções'. Qual é o mecanismo térmico e sazonal que desencadeia a Monção de Verão na Ásia Meridional?",
        [
            "No verão, o continente asiático (especialmente o Planalto do Tibete) aquece muito mais rápido que o Oceano Índico circundante, gerando um centro massivo de baixa pressão sobre a terra que 'suga' ventos oceânicos carregados de umidade extrema, provocando meses de chuvas torrenciais ininterruptas.",
            "A queda de meteoros incandescentes no Oceano Índico que ferve a água e empurra vapor para o continente.",
            "O vento alísio polar que desce do Polo Norte congelando todas as plantações de arroz da Índia.",
            "O fechamento dos poros das árvores da Índia que expulsa o ar atmosférico para fora do país.",
            "A atração gravitacional do planeta Saturno durante o mês de julho sobre os rios asiáticos."
        ],
        "A",
        "Termodinâmica das monções asiáticas: O gigantesco contraste térmico continente-oceano gera uma brisa marítima em macroescala continental; o Planalto Tibetano atua como fonte térmica elevada no verão, atraindo o fluxo monçônico do sudoeste (SW monsoon) que descarrega precipitações volumosas essenciais para a rizicultura de bilhões de pessoas."
    ),
    (
        "A 'Oscilação do Atlântico Norte' (NAO - North Atlantic Oscillation) baseia-se na diferença de pressão ao nível do mar entre dois centros de ação meteorológica permanentes no Atlântico Norte. Quais são esses dois centros barométricos fundamentais?",
        [
            "A Alta Subtropical dos Açores e a Baixa Subpolar da Islândia.",
            "A Baixa Equatorial do Brasil e a Alta Polar de Darwin.",
            "A Alta Continental de Moscou e a Baixa Marítima de Cabo Verde.",
            "A Alta Polar de Tóquio e a Baixa Desértica do Atacama.",
            "A Baixa Vulcânica de Roma e a Alta Glacial da Groenlândia."
        ],
        "A",
        "Centros de ação da NAO: O índice NAO mede o gradiente barométrico entre a Alta dos Açores e a Baixa da Islândia; na fase NAO positiva (+), o forte gradiente acelera os ventos de oeste e desloca a corrente de jato para o norte, trazendo tempestades amenas e chuvosas para o norte da Europa e tempo seco para o Mediterrâneo."
    ),
    (
        "O que é a 'Vorticidade Potencial' de uma massa de ar e por que ela é um conceito central na dinâmica meteorológica de escoamentos de grande escala na atmosfera?",
        [
            "É uma quantidade física conservada para parcelas de ar em escoamento adiabático e sem atrito, que combina a rotação absoluta do ar (vorticidade relativa + parâmetro de Coriolis) com a estratificação térmica e a espessura da camada.",
            "É a velocidade máxima com que um tornado consegue destruir casas de alvenaria em uma cidade.",
            "É o peso em gramas do ar atmosférico quando comprimido no interior de um botijão de gás.",
            "É a quantidade de radiação solar refletida pelas folhas secas caídas no chão da floresta.",
            "É uma medida da densidade da água dos rios que deságuam no oceano Atlântico."
        ],
        "A",
        "Conservação da Vorticidade Potencial (PV de Ertel/Rossby): PV = (ζ + f) / H = constante; se uma coluna de ar cruza uma cadeia montanhosa e sua espessura H é comprimida, sua vorticidade absoluta (ζ + f) deve diminuir proporcionalmente, forçando a massa de ar a mudar de latitude ou adquirir curvatura anticiclônica, explicando a formação de ondas de Rossby a sotavento."
    ),
    (
        "A 'Corrente Circumpolar Antártica' (ACC) é a corrente marítima mais volumosa e potente do planeta Terra, transportando mais de 130 a 150 Sverdrups (milhões de metros cúbicos de água por segundo). Por que essa corrente consegue fluir continuamente ao redor de todo o globo terrestre sem encontrar barreiras continentais?",
        [
            "Porque corre ininterruptamente de oeste para leste através da Passagem de Drake e do Oceano Austral ao redor de toda a Antártica, onde não existem massas de terra conectando o polo aos demais continentes nessa faixa de latitude.",
            "Porque os peixes da Antártica empurram a água com suas nadadeiras dia e noite.",
            "Porque ela flui por túneis subterrâneos escavados no magma por baixo dos continentes da Terra.",
            "Porque a gravidade do polo sul empurra a água do mar para fora do planeta continuamente.",
            "Porque o continente antártico é feito de gelo oco que flutua permitindo a passagem da água por baixo."
        ],
        "A",
        "Oceanografia da Corrente Circumpolar Antártica: A abertura das passagens de Drake e da Tasmânia há ~30 milhões de anos isolou termicamente a Antártica; impulsionada pelos furiosos ventos de oeste ('Roaring Forties' e 'Furious Fifties'), a ACC conecta os oceanos Atlântico, Índico e Pacífico em um fluxo anular contínuo."
    ),
    (
        "Em meteorologia sinótica, como se caracteriza a estrutura de uma 'Frente Fria' clássica em superfície e em altitude?",
        [
            "A borda dianteira de uma massa de ar frio e denso que avança como uma cunha pontiaguda, forçando o ar quente e úmido preexistente a subir vigorosamente à sua frente, gerando queda de pressão, nuvens cumuliformes densas com trovoadas e acentuada queda de temperatura e vento após sua passagem.",
            "Uma camada de ar quente que desce do espaço e cobre a cidade impedindo a respiração humana.",
            "Um canal de vácuo onde a pressão do ar cai a zero e os carros flutuam no asfalto.",
            "Uma parede de gelo que se move sobre o mar a cem quilômetros por hora em direção às praias.",
            "Um fenômeno meteorológico silencioso que não produz nuvens nem alteração na temperatura."
        ],
        "A",
        "Termodinâmica e cinemática de frentes frias: O ar frio polar, sendo mais denso, rasteja junto ao solo com alta inclinação frontal (1:50 a 1:100); a ascensão convectiva rápida do ar quente pré-frontal deflagra instabilidade baroclínica, linhas de instabilidade (squall lines) e virada de vento (de NW/N para S/SW no Brasil)."
    ),
    (
        "O 'Índice de Aridez de De Martonne' e a classificação climática de Köppen-Geiger utilizam a relação entre precipitação anual e temperatura para caracterizar os biomas mundiais. Na classificação de Köppen, o que define um clima do tipo 'Af' (Clima Tropical Chuvoso de Floresta, característico da Amazônia ocidental)?",
        [
            "Temperatura média de todos os meses do ano superior a 18 °C, ausência de estação seca verdadeira e precipitação do mês mais seco superior a 60 mm.",
            "Temperatura média anual abaixo de zero grau com neve permanente o ano inteiro.",
            "Precipitação anual total inferior a dez milímetros com aridez desértica absoluta.",
            "Presença de apenas uma estação do ano que dura trezentos e sessenta dias consecutivos.",
            "Ocorrência de chuva exclusivamente nos anos bissextos durante as noites de lua nova."
        ],
        "A",
        "Critérios do clima equatorial Af de Köppen: Letra 'A' (tropical megatérmico, sem inverno, T_mês > 18 °C) e sufixo 'f' (fehlt, sem período seco / chuvoso o ano todo com P_mês_seco ≥ 60 mm); assegura balanço hídrico com superávit hídrico perene que sustenta a biomassa exuberante da hiléia amazônica."
    ),
    (
        "O fenômeno da 'Camada de Mistura Oceânica' superficial (Mixed Layer) é modulado diretamente pelas estações do ano e pelo atrito dos ventos. Como a profundidade da camada de mistura se comporta entre o verão e o inverno em latitudes temperadas?",
        [
            "No verão, a intensa insolação aquece a superfície e cria uma termoclina rasa e estratificada, tornando a camada de mistura fina (10 a 30 metros); no inverno, o resfriamento superficial gera convecção densa e os ventos fortes aprofundam a camada de mistura para mais de 100 a 200 metros.",
            "No verão a camada de mistura afunda para o centro da Terra e no inverno ela desaparece completamente.",
            "A profundidade da camada de mistura é rigorosamente constante e igual a dois metros em todos os oceanos.",
            "No inverno a água do mar se divide em camadas de azeite e vinagre que não se misturam.",
            "A camada de mistura só existe nos rios de água doce, sendo inexistente nos mares salgados."
        ],
        "A",
        "Termodinâmica sazonal da camada de mistura oceânica: No verão, a flutuabilidade positiva das águas quentes estabiliza a coluna d'água contra o atrito mecânico do vento; no outono/inverno, o resfriamento superficial induz instabilidade convectiva vertical e ventos de tempestades cisalham o mar, aprofundando a camada de mistura homogênea."
    ),
    (
        "A 'Onda de Kelvin Equatorial' desempenha um papel chave na deflagração do fenômeno El Niño no Oceano Pacífico. Como uma onda de Kelvin oceânica se propaga ao longo da linha do Equador e qual alteração na profundidade da termoclina ela provoca na costa da América do Sul?",
        [
            "Propaga-se de oeste para leste ao longo do guia de ondas equatorial (onde o efeito Coriolis atua como barreira natural restauradora), aprofundando a termoclina e suprimindo a ressurgência de águas frias quando atinge a costa do Equador e do Peru.",
            "Propaga-se de norte para sul congelando a água do mar ao longo de todas as praias brasileiras.",
            "Move-se a noventa quilômetros por hora pelo ar atmosférico quebrando as ondas do mar.",
            "É uma onda sonora subaquática emitida pelo canto dos golfinhos durante o acasalamento.",
            "Permanece imóvel no meio do Pacífico e evapora todo o sal da água do mar."
        ],
        "A",
        "Dinâmica das ondas de Kelvin oceânicas: Pulsos de ventos de oeste anômalos no Pacífico ocidental desovam ondas internas de Kelvin equatoriais que viajam a ~2-3 m/s; a onda afunda a termoclina na costa leste do Pacífico, impedindo que a ressurgência traga águas frias, aquecendo a superfície do mar (início do El Niño)."
    ),
    (
        "Como a Cordilheira dos Andes atua como uma colossal barreira orográfica que molda assimetricamente os padrões climáticos da América do Sul em ambos os seus flancos?",
        [
            "Bloqueia a passagem dos ventos alísios úmidos do leste em direção ao oeste na faixa tropical (contribuindo para a hiperaridez do Atacama a oeste e mantendo as chuvas amazônicas a leste), e bloqueia os ventos do oeste úmidos na Patagônia temperada (criando o deserto patagônico frio e seco a leste).",
            "Aquece o continente americano por meio de condutores de eletricidade estática instalados nas pedras.",
            "Impede que a Terra gire na velocidade normal reduzindo a duração dos dias na América do Sul.",
            "Faz com que todos os rios do continente corram para o oceano Pacífico em vez do Atlântico.",
            "Os Andes não exercem nenhuma influência no clima da América do Sul, sendo apenas um detalhe cênico."
        ],
        "A",
        "Efeito barreira dos Andes e reversão de barlavento/sotavento: Nos trópicos (ventos de leste), o barlavento é a Amazônia (floresta úmida) e o sotavento é o Atacama/costa peruana (deserto); nas latitudes médias (ventos de oeste da Patagônia), o barlavento é o sul do Chile (floresta pluvial temperada valdiviana) e o sotavento é a estepe patagônica árida na Argentina."
    ),
    (
        "Em climatologia urbana, o que é o fenômeno da 'Ilha de Calor Urbana' (ICU) e quais alterações microclimáticas locais ele produz nas grandes metrópoles como São Paulo?",
        [
            "Elevação da temperatura do ar nas áreas centrais e densamente urbanizadas em relação às áreas rurais periféricas, decorrente da substituição da vegetação por asfalto/concreto (menor albedo e perda de evapotranspiração), emissão de calor antropogênico e aprisionamento de radiação por cânions urbanos.",
            "A transformação do centro da cidade em uma praia oceânica com areia e água salgada.",
            "O congelamento das ruas asfaltadas durante os horários de pico de trânsito de automóveis.",
            "A ausência total de poluição do ar gerada pela queima de combustíveis limpos.",
            "O surgimento de árvores gigantescas que produzem oxigênio puro no meio dos prédios."
        ],
        "A",
        "Gênese biofísica da Ilha de Calor Urbana: Superfícies impermeabilizadas têm alta inércia térmica e convertem a radiação em calor sensível em vez de calor latente; a geometria dos edifícios restringe o fator de visão do céu (Sky View Factor), aprisionando radiação de onda longa noturna e elevando as mínimas urbanas em até 5 a 10 °C."
    ),
    (
        "O 'Monóxido de Carbono' e outros poluentes emitidos na queima de biomassa na Amazônia e no Cerrado podem ser transportados a milhares de quilômetros de distância. Qual sistema atmosférico de baixos níveis é responsável por transportar essa pluma de fumaça e fuligem até o Sul e Sudeste do Brasil e bacia do Prata?",
        [
            "O Jato de Baixos Níveis (JBN) a leste dos Andes, uma corrente de ventos velozes que sopra de noroeste para sudeste em altitudes de cerca de 1.500 a 2.000 metros.",
            "A Corrente de Jato Polar que sopra a quinze mil metros de altitude sobre a Antártica.",
            "As brisas terrestres que sopram apenas nas praias do estado da Bahia.",
            "Os ventos alísios de nordeste que se movem em direção ao Polo Norte.",
            "A circulação termohalina profunda que transporta fumaça pelo fundo dos oceanos."
        ],
        "A",
        "Dinâmica do Jato de Baixos Níveis (Low-Level Jet - LLJ): O escoamento dos alísios convergentes na bacia amazônica é barrado pelos Andes e defletido para sul/sudeste ao longo da encosta oriental andina; esse canal de alta velocidade de vento em 850 hPa funciona como uma esteira transportadora tanto de vapor d'água quanto de aerossóis de queimadas (black carbon) para o centro-sul."
    ),
    (
        "Na circulação atmosférica das latitudes médias, o que são as 'Ondas de Rossby' (ondas planetárias) e qual é a sua importância na alternância entre massas de ar quente e frentes frias?",
        [
            "Grandes meandros horizontais ondulatórios que se propagam na Corrente de Jato em altos níveis da troposfera, cujas cristas (altas pressões) transportam ar quente subtropical para o norte e cujos cavados (baixas pressões) trazem ar polar frio para o sul.",
            "Ondas sonoras emitidas pelo atrito das montanhas contra as nuvens de chuva.",
            "Ondas de maré gigantescas que inundam as cidades costeiras a cada dez minutos.",
            "Ondas elétricas produzidas pelos satélites de telecomunicações no vácuo do espaço.",
            "Ondas de choque térmico provocadas pela queda de pequenos meteoros na atmosfera."
        ],
        "A",
        "Ondas de Rossby planetárias: Resultam da conservação de vorticidade potencial em uma Terra esférica rotacional (efeito beta: variação do parâmetro de Coriolis com a latitude); esses meandros de comprimento de onda de milhares de quilômetros governam o tempo sinótico, alternando ondas de calor em cristas e invasões polares em cavados."
    ),
    (
        "Como a Corrente de Humboldt (Peru) favorece a ocorrência do fenômeno biológico marinho da ressurgência costeira no litoral peruano e chileno?",
        [
            "Os ventos costeiros que sopram paralelos à costa em direção ao equador combinados com o Transporte de Ekman afastam as águas superficiais em direção ao oeste, forçando a ascensão de águas profundas geladas ricas em fosfatos e nitratos.",
            "Os peixes do Peru nadam em círculos agitando a água do mar até o fundo.",
            "As correntes marítimas afundam toda a água da superfície e deixam o fundo do mar exposto ao ar.",
            "O oxigênio da água evapora e transforma os nutrientes em pedras preciosas.",
            "A ressurgência ocorre apenas quando os pescadores jogam sal mineral na água da praia."
        ],
        "A",
        "Ressurgência de Humboldt e pesca costeira: O vento soprando em direção ao equador no hemisfério Sul induz transporte de Ekman para a esquerda (oeste, mar aberto); para conservar a massa incompressível do oceano, a água profunda da camada termoclina ascende (upwelling), sustentando a maior pescaria de anchoveta do mundo."
    )
]

questoes_dificeis = [
    (
        "A equação fundamental do vento térmico na dinâmica atmosférica expressa o cisalhamento vertical do vento geostrófico (∂v_g / ∂z) em função do gradiente horizontal de temperatura da camada de ar. Pela relação matemática: ∂v_g / ∂z = (g / (f * T)) * (k x ∇_p T), onde f é o parâmetro de Coriolis e T é a temperatura média da camada. O que essa equação do vento térmico prevê fisicamente sobre a intensidade e localização da 'Corrente de Jato' (Jet Stream) no topo da troposfera?",
        [
            "A corrente de jato de oeste atinge sua velocidade máxima nas latitudes de transição onde o gradiente horizontal meridional de temperatura entre o equador quente e o polo frio é mais intenso (na frente polar), fazendo a velocidade do vento de oeste aumentar fortemente com a altitude até a tropopausa.",
            "A corrente de jato sopra em direção ao solo com velocidade zero devido ao atrito das árvores.",
            "A velocidade do vento térmico diminui com a altitude até congelar a atmosfera no zênite.",
            "O vento sopra exclusivamente de leste para oeste na linha do Equador com força nula.",
            "A equação do vento térmico prova que a atmosfera não possui gradientes de temperatura."
        ],
        "A",
        "Dedução da Corrente de Jato via Vento Térmico: A integração vertical do vento geostrófico a partir da superfície (onde o atrito desacelera o escoamento) acumula o cisalhamento térmico proporcional a -∂T/∂y; como as latitudes médias concentram o maior gradiente térmico horizontal equator-polo (frente polar baroclínica), o vento de oeste atinge velocidades de pico (> 150 a 250 km/h) nas proximidades da tropopausa (~250-300 hPa).",
        "Sazonalidade do jato: No inverno de cada hemisfério, o contraste térmico entre o polo na escuridão contínua e os trópicos insolarizados amplifica dramaticamente o gradiente horizontal de temperatura (∇T); consequentemente, a corrente de jato torna-se muito mais veloz, desce para latitudes ligeiramente mais baixas e comanda a ciclogênese extratropical mais agressiva da estação fria."
    ),
    (
        "O Modelo de Célula de Hadley desenvolvido analiticamente por Norman Phillips e aperfeiçoado por Brian Hoskins baseia-se na conservação do momento angular absoluto de parcelas de ar em ascensão no equador que se deslocam em direção aos polos. O momento angular por unidade de massa é M = u * r + Ω * r², onde r = a * cos φ. Por que o ramo superior da Célula de Hadley não consegue se estender continuamente do Equador até os Polos terrestres, colapsando em instabilidade baroclínica por volta de 30 graus de latitude?",
        [
            "À medida que o ar se move para latitudes mais altas, r diminui (cos φ decresce); para conservar o momento angular, a velocidade zonal de oeste (u) teria que aumentar para valores irrealistas superiores a 130 m/s em 30°, tornando o escoamento dinamicamente instável (instabilidade hidrodinâmica e baroclínica) e forçando a subsidência do ar e a quebra em ondas de Rossby.",
            "Porque o oxigênio do ar se esgota na latitude de trinta graus impedindo o voo dos pássaros.",
            "Porque a gravidade do planeta Júpiter puxa o ar da Célula de Hadley para o espaço exterior.",
            "Porque a Célula de Hadley colide com os picos do Monte Everest e se desfaz em fumaça.",
            "Porque o atrito da água do mar com o fundo arenoso freia a circulação em menos de vinte minutos."
        ],
        "A",
        "Limite dinâmico da conservação de momento angular (Teorema de Hide): Em uma atmosfera sem atrito no equador (φ=0, u=0), M = Ω a²; na latitude φ, u(φ) = Ω a (sen² φ / cos φ); para φ = 30°, sen 30° = 0,5 e cos 30° = 0,866 => u ≈ (7,29x10⁻⁵)(6,37x10⁶)(0,25 / 0,866) ≈ 134 m/s (~480 km/h).",
        "Subsidência subtropical e transição baroclínica: Esse cisalhamento zonal colossal gera violenta instabilidade inercial e baroclínica; o ar não consegue progredir mais para o norte/sul sem colapsar, sendo forçado a convergir e afundar nas latitudes dos cavalos (~30°), alimentando as zonas de alta pressão subtropical semipermanentes que sustentam os maiores desertos da Terra."
    ),
    (
        "A 'Instabilidade Baroclínica', formulada pelo meteorologista Jule Charney e por Eric Eady no final da década de 1940, é o principal mecanismo gerador dos ciclones extratropicais nas latitudes médias. Qual é a fonte primária de energia que alimenta o crescimento das perturbações baroclínicas e como ocorre a conversão energética durante a ciclogênese?",
        [
            "A Energia Potencial Disponível (APE - Available Potential Energy) armazenada no gradiente horizontal meridional de temperatura é convertida em Energia Cinética (KE) através do afundamento do ar polar frio e denso e da ascensão do ar tropical quente e leve ao longo de superfícies isentrópicas inclinadas.",
            "A energia nuclear liberada pela quebra de átomos de hidrogênio presentes na água do mar.",
            "O calor produzido pelas queimadas florestais na Amazônia que aquece a alta atmosfera.",
            "A energia mecânica das marés oceânicas que empurra as nuvens para os polos da Terra.",
            "O atrito da poeira cósmica contra a camada de ozônio na mesosfera superior."
        ],
        "A",
        "Termodinâmica da conversão de APE em KE no ciclo de Lorenz: Em uma atmosfera baroclínica, as superfícies de pressão constante (isóbaras) cruzam as superfícies de densidade constante (isósteras); o gradiente meridional de temperatura inclina as superfícies isentrópicas.",
        "Mecanismo de escorregamento inclinado: Quando uma perturbação ondulatória se desenvolve com inclinação vertical retrógrada (para oeste com a altitude), o ar quente sobe enquanto se desloca para o polo e o ar frio desce enquanto se desloca para o equador; esse rebaixamento do centro de massa do fluido dissipa energia potencial e gera gigantescos vórtices ciclônicos extratropicais de escala sinótica."
    ),
    (
        "A teoria da 'Espiral de Ekman' na camada limite oceânica deduz que a velocidade da corrente diminui exponencialmente com a profundidade e seu vetor gira progressivamente com o ângulo. Sendo z a profundidade e D_E a profundidade da camada de Ekman, a velocidade horizontal tem a forma: u(z) = V_0 * exp(z/D_E) * cos(45° + z/D_E) e v(z) = V_0 * exp(z/D_E) * sen(45° + z/D_E). Em qual profundidade a direção da corrente marítima induzida pelo vento atinge exatamente o sentido OPOSTO (180 graus de defasagem) à direção da corrente superficial de superfície?",
        [
            "Na profundidade z = -π * D_E (onde a fase da espiral atinge 180 graus de rotação e sua magnitude decai para exp(-π) ≈ 4,3% do valor da velocidade superficial).",
            "Na profundidade de dez mil metros dentro da Fossa das Marianas.",
            "Exatamente na superfície da água do mar em z = 0 metro.",
            "A corrente nunca gira em profundidade, mantendo direção retilínea até o fundo rochoso.",
            "A rotação atinge 180 graus apenas quando a água do mar ferve durante o verão polar."
        ],
        "A",
        "Bases matemáticas da Espiral de Ekman: O equilíbrio entre a tensão de cisalhamento viscoso turbulento (A_z * ∂²u/∂z²) e o efeito de Coriolis (-f*v) no hemisfério Norte fornece soluções com fator angular z / D_E, onde D_E = √(2 A_z / |f|).",
        "Decaimento e rotação completa: Para que a corrente aponte no sentido oposto ao da superfície (diferença angular de π radianos ou 180°), é necessário que z / D_E = -π; nessa cota profunda, a magnitude da velocidade é amortecida pelo fator de atenuação exponencial exp(-π) ≈ 0,043, marcando a base inferior prática da camada sob influência direta do estresse do vento."
    ),
    (
        "O fenômeno do dipolo da Oscilação Sul (ENOS) no Oceano Pacífico envolve uma complexa retroalimentação atmosfera-oceano acoplada denominada 'Feedback de Bjerknes'. Qual é o mecanismo de retroalimentação positiva instável que deflagra e amplifica a fase madura do El Niño no Pacífico Equatorial?",
        [
            "O enfraquecimento inicial dos ventos alísios no oeste reduz o gradiente leste-oeste da termoclina; as águas quentes avançam para o Pacífico central/leste, diminuindo o contraste térmico leste-oeste do oceano; essa redução do gradiente térmico enfraquece ainda mais a circulação de Walker e os ventos alísios, realimentando ciclicamente o aquecimento.",
            "A explosão de vulcões submarinos no Japão que aquece a água do mar até cinquenta graus Celsius.",
            "O congelamento das águas da Califórnia que expulsa peixes para o meio do oceano.",
            "A absorção de oxigênio pelas algas do fundo do mar que desliga a gravidade na linha do Equador.",
            "A atração magnética exercida pelo polo magnético da Terra sobre as correntes de maré."
        ],
        "A",
        "Dinâmica do Feedback de Bjerknes (1969): Na condição neutra, os alísios empilham água quente no Pacífico Oeste ('warm pool' a ~30 °C) e mantêm ressurgência fria no leste ('cold tongue' a ~22 °C); a circulação de Walker responde a esse gradiente térmico leste-oeste de TSM.",
        "Instabilidade do acoplamento oceano-atmosférico: Uma perturbação estocástica de vento (jatos de oeste - westerly wind bursts) relaxa os alísios; o reservatório quente oscila para leste; a subsidência no leste é enfraquecida, atenuando a diferença de pressão de Walker (índice SOI despenca); ventos mais fracos provocam maior avanço da água quente, consolidando o El Niño maduro."
    ),
    (
        "Na teoria da circulação geral dos oceanos impulsionada pelo vento, o célebre modelo de 'Intensificação da Borda Ocidental' de Henry Stommel (1948) explicou fisicamente por que todas as correntes das bordas ocidentais dos oceanos (como a Corrente do Golfo no Atlântico e a Corrente de Kuroshio no Pacífico) são extremamente rápidas, estreitas e profundas, enquanto as correntes das bordas orientais são lentas e difusas. Qual fator dinâmico fundamental quebra a simetria leste-oeste dos giros oceânicos?",
        [
            "A variação do parâmetro de Coriolis com a latitude (o chamado efeito beta: β = df/dy), que exige a formação de uma camada limite estreita e altamente dissipativa por atrito no bordo oeste da bacia para balancear o torque de vento negativo injetado no interior do oceano.",
            "A rotação do fundo do mar que gira no sentido oposto à crosta dos continentes.",
            "A atração gravitacional da Cordilheira dos Andes que puxa a água dos oceanos para a esquerda.",
            "A maior profundidade dos oceanos no lado leste em relação ao lado oeste.",
            "A evaporação da água exclusivamente no litoral oeste da África e da América do Sul."
        ],
        "A",
        "Modelo de Stommel e o balanço de vorticidade: O estresse do vento sobre o giro subtropical injeta vorticidade ciclônica ou anticiclônica contínua (curl do vento < 0 no HN); para manter um estado estacionário, o oceano precisa dissipar essa vorticidade injetada.",
        "O papel do gradiente beta planetário: O transporte de Sverdrup interior move a água para o sul, onde a vorticidade planetária f é menor; no bordo oeste, para fechar o circuito retornando para o norte em direção a f maior, a conservação de vorticidade só é possível com forte atrito de fundo/lateral em uma corrente de fronteira intensificada (Gulf Stream / Kuroshio), conferindo-lhe velocidades superiores a 2 m/s."
    ),
    (
        "A 'Monção Sul-Americana' (SAMS - South American Monsoon System) regula o ciclo hidrológico da América do Sul entre a primavera e o outono. Durante o pico da monção no verão austral (dezembro a fevereiro), qual sistema anticiclônico troposférico em altos níveis (200 hPa) posiciona-se sobre o centro-oeste do continente, funcionando como exaustor da convecção profunda amazônica?",
        [
            "A Alta da Bolívia, associada a jusante ao Cavado do Nordeste (um vórtice ciclônico de altos níveis - VCAN sobre o Atlântico tropical).",
            "A Baixa Subpolar da Islândia, associada a furacões congelados no mar de Weddell.",
            "O Ciclone Extratropical de Darwin, associado à corrente de jato polar ártica.",
            "O Vórtice Polar da Groenlândia, que resfria a bacia do rio Amazonas.",
            "A Alta dos Açores, que se desloca para o interior do estado do Mato Grosso."
        ],
        "A",
        "Dinâmica de altos níveis da SAMS (Alta da Bolívia): A intensa liberação de calor latente da condensação na convecção profunda da Amazônia e da ZCAS aquece a média e alta troposfera; por expansão hidrostática da coluna de ar, forma-se um anticiclone dinâmico quase-estacionário em 200 hPa centrado sobre a Bolívia/oeste do Brasil.",
        "Acoplamento com o VCAN do Nordeste: A conservação de vorticidade potencial a jusante do escoamento divergente da Alta da Bolívia induz a formação de um vórtice ciclônico de altos níveis (VCAN) sobre o Nordeste do Brasil e Atlântico adjacente; a periferia do VCAN favorece chuvas, enquanto seu centro subsidente impõe tempo seco e céu claro."
    ),
    (
        "O transporte de calor meridional da Terra atinge um pico de cerca de 5 a 6 Petawatts (1 PW = 10¹⁵ Watts) em torno de 35 a 40 graus de latitude. Em termos de partição desse transporte de calor entre os dois fluidos geofísicos do planeta (atmosfera e oceanos), qual é a contribuição relativa aproximada de cada um deles nas latitudes tropicais e subtropicais?",
        [
            "Nas baixas latitudes (tropicais), os oceanos desempenham um papel dominante ou comparável ao da atmosfera, transportando grande parte do calor através dos giros e correntes de contorno oeste; nas latitudes médias e altas (além de 35°), a atmosfera assume a liderança esmagadora (mais de 75% a 80% do transporte total) através de tempestades e ciclones baroclínicos.",
            "Os oceanos transportam 100% de todo o calor do planeta e a atmosfera não transporta calor.",
            "A atmosfera transporta calor exclusivamente de polo a polo sem passar pelo Equador.",
            "O calor é transportado exclusivamente por satélites em órbita geoestacionária.",
            "Não existe transporte de calor entre as latitudes porque o calor solar é destruído à noite."
        ],
        "A",
        "Partição meridional de calor de Trenberth e Caron (2001): Entre 0° e 20° de latitude, as correntes oceânicas superficiais e a circulação de revolvimento carregam até ~2 PW de calor, correspondendo a quase metade do fluxo meridional total.",
        "Predominância atmosférica extratropical: À medida que os giros oceânicos encontram os limites continentais em latitudes temperadas, o fluxo de calor oceânico decai bruscamente; a atmosfera, através das ondas de Rossby e ciclones extratropicais (transportando calor sensível e latente na frente polar), passa a responder por mais de 4 PW de transporte meridional líquido em direção aos polos."
    ),
    (
        "A equação de conservação da massa incompressível aplicada à camada superficial do oceano expressa que a divergência do transporte horizontal de Ekman induz uma velocidade vertical de bombeamento de água (w_E) na base da camada de mistura: w_E = (1 / (ρ_0 * f)) * [ (∂τ_y / ∂x) - (∂τ_x / ∂y) ] = (1 / (ρ_0 * f)) * (∇ x τ)_z. O que ocorre com a circulação vertical da água quando o rotacional do estresse do vento (curl de τ) for negativo no Hemisfério Norte (como no interior dos giros subtropicais)?",
        [
            "Ocorre bombeamento de Ekman descendente (Ekman Pumping / convergência superficial de água com subsidência profunda), empurrando a termoclina para baixo e criando uma 'colina' de água dinâmica que mantém a circulação geostrófica anticiclônica do giro.",
            "Ocorre sucção de Ekman ascendente que esvazia toda a água do oceano Pacífico.",
            "A água do mar congela instantaneamente transformando o giro em terra firme.",
            "A velocidade vertical é nula e a água para de se mover em todas as profundidades.",
            "A água é ejetada para fora da atmosfera em direção à órbita da Lua."
        ],
        "A",
        "Física do Bombeamento de Ekman (Ekman Pumping): Em giros subtropicais do HN, o vento tem rotacional negativo (horário); o transporte de Ekman converge para o centro do giro (90° à direita do vento); o acúmulo de água eleva a superfície livre em até 1 a 2 metros de altura dinâmica.",
        "Subsidência e oligotrofia das bacias subtropicais: A convergência força w_E < 0 (afundamento contínuo de água na base da camada de Ekman), empurrando a termoclina para profundidades superiores a 500-800 metros; sem a subida de nutrientes do fundo, o centro dos giros subtropicais converte-se em desertos biológicos oceânicos (regiões oligotróficas de águas azuis cristalinas e baixa produtividade primária)."
    ),
    (
        "A 'Dipolo do Oceano Índico' (IOD - Indian Ocean Dipole) é um fenômeno de acoplamento oceano-atmosfera análogo ao El Niño, caracterizado pela oscilação térmica entre o setor ocidental e oriental do Oceano Índico tropical. O que caracteriza a fase positiva do IOD e quais são seus impactos climáticos na África Oriental e na Austrália?",
        [
            "Águas anipicamente mais quentes no Mar da Arábia e costa leste da África associadas a águas anipicamente mais frias na costa da Indonésia e noroeste da Austrália; provocando inundações devastadoras no leste africano e secas extremas com incêndios florestais catastróficos na Austrália.",
            "Congelamento de todos os portos marítimos da Índia durante o verão monçônico.",
            "Aumento da velocidade da rotação da Terra em dez minutos durante as marés de quadratura.",
            "Desaparecimento do vento em todos os países da Ásia Central por vinte anos.",
            "Inversão do fluxo dos rios da China que passam a correr para o topo do Himalaia."
        ],
        "A",
        "Termodinâmica e teleconexões da fase positiva do IOD (+IOD): O relaxamento dos ventos de oeste equatoriais no Índico desloca o reservatório de águas quentes para o lado ocidental (África), fortalecendo a convecção e gerando tempestades e cheias severas no Quênia e Somália.",
        "Aridez no leste do Índico: Ao mesmo tempo, águas frias anômalas no sudeste do Índico e Indonésia induzem subsidência atmosférica e supressão de chuvas; essa subsidência afeta a circulação sobre o continente australiano, gerando estiagens severas e temporadas recordes de queimadas florestais (como os megaincêndios australianos de 2019-2020)."
    ),
    (
        "Em estudos de micrometeorologia da biosfera, a 'Razão de Bowen' (β = H / LE) quantifica a partição da energia líquida disponível à superfície (R_n - G) entre o fluxo de calor sensível (H, que aquece o ar diretamente) e o fluxo de calor latente (LE, consumido na evapotranspiração de água). Qual é o comportamento típico da Razão de Bowen comparando-se a Floresta Amazônica intacta com uma área desmatada e convertida em pastagem degradada na estação seca?",
        [
            "Na floresta amazônica a Razão de Bowen é baixa (β ≈ 0,2 a 0,4), pois a transpiração florestal mantém o fluxo de calor latente dominante; na pastagem degradada na estação seca, a falta de raízes profundas esgota a umidade superficial, despencando LE e elevando a Razão de Bowen (β > 1,5 a 3,0), aquecendo muito mais a baixa atmosfera.",
            "A Razão de Bowen é idêntica a zero em todas as superfícies da Terra.",
            "Na pastagem a Razão de Bowen cai para valores negativos de calor infinito.",
            "Na floresta amazônica não existe calor latente porque as árvores não transpiram água.",
            "A Razão de Bowen mede a velocidade do vento polar e não tem relação com calor e umidade."
        ],
        "A",
        "Partição energética e impacto do desmatamento: Árvores da floresta tropical com raízes de até 10 a 15 metros de profundidade continuam acessando o lençol freático mesmo no período sem chuvas; a maior parte da radiação líquida é convertida em LE (calor latente), mantendo a floresta úmida e o dossel fresco.",
        "Savana térmica e aquecimento local: Com o desmatamento, gramíneas superficiais secam rapidamente no inverno; a ausência de transpiração força a energia solar a ser convertida em H (calor sensível), elevando a temperatura da superfície em até 4 °C a 7 °C, reduzindo a umidade do ar e elevando a base das nuvens, inibindo a reciclagem regional de chuvas."
    ),
    (
        "A circulação de 'Brisa Marítima' clássica desenvolve uma frente de mesoescala denominada 'Frente de Brisa' (Sea Breeze Front). Qual é a dinâmica termodinâmica dessa frente ao avançar continente adentro durante a tarde e qual fenômeno meteorológico severo ela frequentemente deflagra em metrópoles litorâneas como São Paulo?",
        [
            "A massa de ar marítimo fresca e densa avança como uma mini-frente fria forçando a ascensão rápida do ar quente e instável acumulado sobre o continente (especialmente intensificado pela ilha de calor urbana), deflagrando tempestades convectivas severas com raios, granizo e inundações urbanas no final da tarde.",
            "A brisa congela o asfalto e impede a ocorrência de qualquer tipo de tempestade.",
            "A frente de brisa reverte a rotação da Terra fazendo os aviões voarem para trás.",
            "A brisa marítima dissolve o concreto dos edifícios por conter cloreto de sódio gasoso.",
            "A frente de brisa marítima ocorre exclusivamente nos dias em que não há presença de vento."
        ],
        "A",
        "Estrutura da Frente de Brisa Marítima (SBF): Com o aquecimento continental vespertino, a descontinuidade térmica de até 4 a 8 °C entre o mar e a terra gera um gradiente barométrico mesoescala que empurra a cunha marítima densa por dezenas de quilômetros para o interior (como em São Paulo, a ~70 km da costa).",
        "Convecção severa induzida por convergência: Ao colidir com a ilha de calor urbana quente e seca, a SBF induz forçante dinâmica de convergência de umidade na vanguarda da frente; essa ascensão forçada rompe camadas de inibição convectiva (CIN), deflagrando células de tempestades (cumulonimbus) violentas com granizo, rajadas de vento e alagamentos severos."
    ),
    (
        "Na teoria da dinâmica de fluidos geofísicos, o 'Número de Rossby' (Ro = U / (f * L)) é um parâmetro adimensional fundamental que compara a magnitude da aceleração inercial advectiva com a magnitude da força de Coriolis. O que indica um escoamento atmosférico ou oceânico com Número de Rossby muito menor que 1 (Ro << 1)?",
        [
            "Indica que a força de Coriolis é dominante sobre as acelerações inerciais locais, caracterizando escoamentos de grande escala geográfica (escala sinótica e planetária) em equilíbrio geostrófico quase-estacionário.",
            "Indica que o vento se move com velocidade superior à velocidade da luz no vácuo.",
            "Indica que a rotação da Terra não tem nenhum efeito sobre o movimento do fluido.",
            "Indica que o fluido perdeu sua viscosidade e se transformou em vapor d'água superaquecido.",
            "Indica a formação instantânea de pequenos redemoinhos de poeira que duram dois segundos."
        ],
        "A",
        "Significado físico do Número de Rossby: Ro mede a razão entre o termo advectivo (u · ∇u ~ U²/L) e o termo de Coriolis (f U); quando Ro << 1 (como em ciclones extratropicais onde U ~ 20 m/s, L ~ 10⁶ m, f ~ 10⁻⁴ s⁻¹ => Ro ≈ 0,2), o escoamento é dominado pelo balanço geostrófico entre Coriolis e o gradiente horizontal de pressão.",
        "Transição para regimes não geostróficos: Em fenômenos de mesoescala e microescala onde L é pequeno (como tornados onde L ~ 100 m => Ro >> 1) ou na linha do Equador (onde f → 0 => Ro → ∞), a força de Coriolis torna-se irrelevante, prevalecendo equilíbrios ciclostróficos ou de arrasto puramente inerciais."
    ),
    (
        "A 'Oscilação Antártica' (AAO - Antarctic Oscillation, ou Modo Anular Sul - SAM) comanda a variabilidade atmosférica no Hemisfério Sul. Como a fase positiva da SAM (+SAM, caracterizada pela contração do vórtice polar e deslocamento da corrente de jato de oeste em direção ao polo sul) afeta o clima e as frentes frias no Sul do Brasil?",
        [
            "O deslocamento do cinturão de tempestades e da corrente de jato para latitudes mais altas (mais ao sul) reduz a frequência de passagens frontais frias sobre o Sul do Brasil, tendendo a diminuir a precipitação no Rio Grande do Sul e manter temperaturas mais elevadas.",
            "Provoca nevascas diárias em todos os municípios do estado do Paraná e de Santa Catarina.",
            "Aumenta a ocorrência de furacões no litoral de São Paulo e do Rio de Janeiro.",
            "Inverte o fluxo do rio Paraná que passa a correr em direção à Cordilheira dos Andes.",
            "Elimina a evaporação da água do mar em toda a extensão do Atlântico Sul subtropical."
        ],
        "A",
        "Dinâmica do Modo Anular Sul (SAM / AAO): O índice SAM quantifica a anomalia do gradiente de pressão zonal entre 40° S e 65° S; na fase positiva (+SAM), as altas pressões subtropicais expandem-se para sul e o jato de oeste polar intensifica-se colado na costa antártica.",
        "Teleconexão com a Bacia do Prata: Com o trilho das tempestades extratropicais confinado em latitudes subpolares austrais, as frentes frias têm maior dificuldade de penetrar pelo interior do continente sul-americano, resultando em estiagens relativas no Sul do Brasil e Uruguai e temperaturas acima da média histórica."
    ),
    (
        "O 'Acoplamento Barotrópico' em oceanografia física ocorre quando as superfícies de pressão constante são paralelas às superfícies de densidade constante em toda a coluna d'água (∇ρ x ∇p = 0). O que caracteriza uma corrente oceânica predominantemente barotrópica em relação ao cisalhamento vertical da velocidade com a profundidade?",
        [
            "A velocidade da corrente é praticamente uniforme em toda a coluna de água, desde a superfície até as proximidades do leito oceânico, exibindo ausência ou mínimo cisalhamento vertical induzido por gradientes horizontais de densidade.",
            "A corrente oceânica acelera com a profundidade atingindo a velocidade de um avião supersônico no fundo.",
            "A água da superfície flui para o norte e a água do fundo flui para o sul com velocidades astronômicas.",
            "A densidade da água torna-se nula e os peixes afundam sem controle no fundo do mar.",
            "O escoamento cessa completamente e a água oceânica congela em bloco maciço de gelo."
        ],
        "A",
        "Diferença entre escoamento barotrópico e baroclínico: No escoamento barotrópico puro, a densidade depende exclusivamente da pressão ρ = ρ(p); não há gradiente horizontal de densidade sobre superfícies isobáricas (∇_p T = 0), anulando o vento térmico na coluna d'água.",
        "Estrutura vertical homogênea: Consequentemente, o vetor velocidade da corrente não varia com a profundidade z (∂v_g / ∂z = 0); correntes oceânicas de grande volume como a Corrente Circumpolar Antártica (ACC) possuem expressivo componente barotrópico profundo, movimentando toda a lâmina de água de 4.000 metros de profundidade em bloco unificado contra o relevo do assoalho marinho."
    ),
    (
        "A 'Bacia Semidrenada' do Pantanal Mato-Grossense exibe uma dinâmica hidrológica sazonal singular onde a onda de cheia atinge seu pico com defasagem de até 3 a 5 meses após o pico da estação chuvosa no planalto circunvizinho. Qual fator geomorfológico e hidrográfico governa esse atraso sazonal dramático no escoamento das águas pantaneiras?",
        [
            "A declividade extremamente suave da planície pantaneira (gradiente altimétrico de poucos centímetros por quilômetro) associada ao gargalo de estrangulamento geológico do rio Paraguai no Maciço de Fecho dos Morros, que represa as águas e força o alagamento lateral lento de milhares de quilômetros quadrados de planície.",
            "A presença de geleiras subterrâneas que derretem apenas durante o inverno no estado de Mato Grosso.",
            "O consumo de toda a água dos rios pelas florestas de eucalipto plantadas nas margens pantaneiras.",
            "A inversão magnética do solo que empurra a água dos rios para cima em direção às nuvens.",
            "A formação de tsunamis marinhos que entram pelo rio Paraguai vindos do oceano Atlântico."
        ],
        "A",
        "Geomorfologia e hidrodinâmica do Pantanal: A bacia sedimentar quaternária do Pantanal possui declividade quase nula (~1 a 2 cm/km no sentido norte-sul); as chuvas caem nas cabeceiras do planalto entre novembro e março, mas a lentidão hidráulica do escoamento e a restrição de vazão no estreito rochoso de Fecho dos Morros acumulam o pulso de inundação.",
        "Sazonalidade invertida da vazante/cheia: Como resultado dessa inércia hidrodinâmica de amortecimento, enquanto o planalto já está na estação seca de inverno (junho/julho), o baixo Pantanal sul atinge o ápice de sua cheia anual, regulando ciclos biológicos extraordinários de reprodução de peixes e aves aquáticas."
    ),
    (
        "Em micrometeorologia florestal, o fluxo turbulento de calor e vapor d'água entre o dossel vegetal e a atmosfera livre é governado pela resistência estomática da folha (r_s) e pela resistência aerodinâmica da camada limite (r_a). Pela equação de Penman-Monteith, o que acontece com a taxa de evapotranspiração da vegetação quando as plantas sofrem estresse hídrico severo no solo?",
        [
            "A produção de ácido abscísico (ABA) nas raízes sinaliza o fechamento dos estômatos foliares, elevando drasticamente a resistência estomática (r_s) e suprimindo a transpiração (queda do fluxo de calor latente LE), forçando a radiação absorvida a aquecer as folhas e o ar local através do fluxo de calor sensível (H).",
            "As folhas se abrem completamente e a transpiração aumenta em dez vezes para esgotar toda a água da planta.",
            "A resistência estomática cai a zero e a planta passa a absorver nitrogênio gasoso no lugar de água.",
            "As raízes das árvores quebram as pedras do solo e evaporam a água por calor nuclear espontâneo.",
            "A equação de Penman-Monteith prova que as plantas não dependem de água no solo para transpirar."
        ],
        "A",
        "Controle estomático do balanço de energia vegetal: Em condições de dessecação hídrica do solo, o potencial hídrico foliar cai; a síntese de ABA fecha as células-guarda estomáticas, elevando r_s de valores basais (~50-100 s/m) para mais de 1.000 a 5.000 s/m.",
        "Repercussão microclimática: A equação de Penman-Monteith mostra que com r_s → ∞, LE → 0; como o balanço de energia deve ser conservado (R_n - G = H + LE), quase toda a energia líquida remanescente é canalizada para H = ρ c_p (T_folha - T_ar) / r_a; as folhas aquecem até 5 a 10 °C acima do ar, transferindo calor sensível que resseca e aquece a camada limite atmosférica."
    ),
    (
        "A 'Circulação Termoalina' no Mar Mediterrâneo exibe um modelo de bacia de concentração com balanço hídrico negativo. Como a alta taxa de evaporação do Mediterrâneo (superior à soma da precipitação e do aporte dos rios) altera a densidade de sua água e como essa massa d'água escoa através do Estreito de Gibraltar?",
        [
            "A intensa evaporação eleva a salinidade da água (> 38,5 PSU), tornando-a muito densa; essa Água Profunda Mediterrânea afunda e escoa para o Oceano Atlântico como uma corrente profunda e quente de alta salinidade pelo fundo do Estreito de Gibraltar, enquanto água atlântica mais fria e menos salina entra pela superfície.",
            "A água do Mediterrâneo torna-se doce como água de chuva e congela o Estreito de Gibraltar.",
            "O Mar Mediterrâneo esvazia completamente a cada dez anos e é preenchido com água do rio Nilo.",
            "A água mediterrânea afunda e viaja pelo interior do manto da Terra até o oceano Índico.",
            "Não existe troca de água através do Estreito de Gibraltar porque existe uma muralha de pedra que veda o canal."
        ],
        "A",
        "Oceanografia física do Estreito de Gibraltar: O Mediterrâneo é uma bacia evaporativa onde a evaporação excede a chuva e rios em ~1 m/ano; a salinidade sobe para ~38,4 - 39,0 PSU.",
        "Circulação de troca em duas camadas: Pelo fundo do estreito (soleira de Camarinal a ~300 m de profundidade), a Água Mediterrânea de Saída (MOW - Mediterranean Outflow Water) verte para o Atlântico a ~1-2 Sverdrups como uma pluma densa e salina que se estabiliza a cerca de 1.000 metros de profundidade, espalhando uma língua salina característica em toda a bacia do Atlântico Norte."
    ),
    (
        "O fenômeno da 'Brisa de Montanha e Vale' (ventos anabáticos e catabáticos locais) é um clássico exemplo de circulação termocirulatória forçada pelo relevo em escala diurna. Qual é a dinâmica dos ventos catabáticos de drenagem noturna em encostas íngremes e vales fechados?",
        [
            "À noite, o solo da encosta montanhosa perde calor rapidamente por radiação infravermelha, resfriando o ar em contato com ele; esse ar frio, tornando-se mais denso e pesado que o ar na mesma altitude sobre o vale aberto, desce a encosta por gravidade como um vento catabático frio, acumulando-se no fundo do vale.",
            "À noite, o ar do vale aquece até cinquenta graus e sobe como uma labareda de fogo para o topo das montanhas.",
            "O vento sopra para cima durante a noite puxado pela atração da Lua em quarto minguante.",
            "A circulação noturna cessa completamente e a densidade do ar torna-se igual a zero.",
            "O vento catabático sopra apenas nos oceanos e nunca sobre superfícies montanhosas continentais."
        ],
        "A",
        "Termodinâmica de ventos anabáticos e catabáticos: De dia, as encostas recebem insolação direta e aquecem o ar adjacente mais que o ar livre do vale, gerando ascensão térmica encosta acima (vento anabático / brisa de vale).",
        "Drenagem e inversão térmica de fundo de vale: De noite, a perda radiativa superficial gera resfriamento intenso; o ar frio escoa pela força gravitacional encosta abaixo (vento catabático / drenagem de montanha); o ar gelado deposita-se no fundo do vale, criando inversões térmicas noturnas severas com formação de geadas severas e neblinas de radiação no fundo dos vales."
    ),
    (
        "O conceito de 'Sombra de Chuva' (Rain Shadow) explica a aridez de extensas bacias continentais do planeta situadas a sotavento de grandes cadeias orográficas. Em uma perspectiva global integrada, qual dos seguintes desertos mundiais é um exemplo clássico primariamente formado pelo efeito de sombra de chuva de uma cordilheira montanhosa?",
        [
            "O Deserto da Grande Bacia e do Vale da Morte nos Estados Unidos (situados a sotavento da Sierra Nevada) e o Deserto Patagônico na Argentina (situado a sotavento da Cordilheira dos Andes).",
            "A Floresta Equatorial do Congo na África Central.",
            "As florestas tropicais de encosta da Serra do Mar no estado de São Paulo.",
            "Os manguezais pantanosos da foz do rio Amazonas no litoral do Pará.",
            "O arquipélago das ilhas britânicas no oceano Atlântico Norte."
        ],
        "A",
        "Geografia física da Sombra de Chuva: Massas de ar úmidas impulsionadas pelos ventos predominantes de oeste do Pacífico chocam-se contra a Sierra Nevada (EUA) ou Andes Meridionais (Chile); ao subir a encosta de barlavento, descarregam quase toda a sua umidade em precipitações orográficas copiosas.",
        "Aridez a sotavento: Ao cruzar a crista e descer para o lado oriental (sotavento), o ar desce seco e aquece adiabaticamente (efeito Föhn); a umidade relativa despenca para menos de 10% a 15%, criando ambientes áridos e hiperáridos continentais como a Great Basin/Death Valley e as estepes frias semiáridas da Patagônia argentina."
    )
]

def embaralhar_alternativas(questoes):
    questoes_embaralhadas = []
    letras = ["A", "B", "C", "D", "E"]
    for q in questoes:
        enunciado = q[0]
        alternativas = list(q[1])
        alt_correta = alternativas[0] # a primeira era a A original
        explicacao = q[3]
        etapa2 = q[4] if len(q) > 4 else None
        
        # shuffle alternatives
        random.shuffle(alternativas)
        novo_idx = alternativas.index(alt_correta)
        nova_letra = letras[novo_idx]
        
        if etapa2:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao, etapa2))
        else:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao))
            
    return questoes_embaralhadas

def gerar_lista():
    random.seed(42) # reprodutibilidade
    q_basicas = embaralhar_alternativas(questoes_basicas)
    q_intermediarias = embaralhar_alternativas(questoes_intermediarias)
    q_dificeis = embaralhar_alternativas(questoes_dificeis)

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-14-circulacao-atmosferica-oceanica-climas/ebooks/ef08ci14-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Terra e Universo"')
    linhas.append('objeto_de_conhecimento: "Circulação atmosférica e oceânica"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI14"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-14-circulacao-atmosferica-oceanica-climas/ebooks/ef08ci14.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "circulação atmosférica"')
    linhas.append('  - "circulação oceânica"')
    linhas.append('  - "células de Hadley, Ferrel e Polar"')
    linhas.append('  - "força de Coriolis"')
    linhas.append('  - "ventos alísios"')
    linhas.append('  - "correntes marítimas"')
    linhas.append('  - "circulação termohalina"')
    linhas.append('  - "climas regionais"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), Wallace & Hobbs e Hartmann"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Circulação Atmosférica e Oceânica: Células Globais, Coriolis, Correntes e Climas\n")

    # Básicas (1 a 20)
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for idx, q in enumerate(q_basicas, start=1):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI14 | dificuldade: basico | objeto: Circulação atmosférica e oceânica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Intermediárias (21 a 40)
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for idx, q in enumerate(q_intermediarias, start=21):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI14 | dificuldade: intermediario | objeto: Circulação atmosférica e oceânica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Difíceis (41 a 60)
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for idx, q in enumerate(q_dificeis, start=41):
        i = idx
        enunciado, alts, gab, etapa1, etapa2 = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI14 | dificuldade: dificil | objeto: Circulação atmosférica e oceânica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- HARTMANN, Dennis L. Global Physical Climatology. 2. ed. Amsterdã: Elsevier, 2016.")
    linhas.append("- STEWART, Robert H. Introduction to Physical Oceanography. College Station: Texas A&M University, 2008.")
    linhas.append("- VAREJÃO-SILVA, M. A. Meteorologia e Climatologia. Versão Digital 2. Recife: [s.n.], 2006.")
    linhas.append("- WALLACE, John M.; HOBBS, Peter V. Atmospheric Science: An Introductory Survey. 2. ed. Burlington: Academic Press, 2006.\n")

    conteudo_final = "\n".join(linhas)

    print(f"Básicas: {len(q_basicas)}, Intermediárias: {len(q_intermediarias)}, Difíceis: {len(q_dificeis)}")

    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em {arquivo_temporario}. Total de questões escritas: {len(q_basicas) + len(q_intermediarias) + len(q_dificeis)}")

    cmd = ["python", "validador_educamob.py", arquivo_temporario, caminho_final]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"Validador falhou com código {res.returncode}")

if __name__ == "__main__":
    gerar_lista()

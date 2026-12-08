# -*- coding: utf-8 -*-
"""
Script de geração da Lista de Exercícios para Ciências - 9º Ano - Cap 15:
Ordens de grandeza e distâncias astronômicas (EF09CI15)
60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis em duas etapas)
"""

hab = "EF09CI15"
obj = "Ordens de grandeza e distâncias astronômicas"
ebook_rel = "content/fundamental-2/9-ano/ciencias/cap-15-ordens-grandeza-distancias-astronomicas/ebooks/ef09ci15.md"

basicas = [
    (
        "Ao medir distâncias relativas entre os planetas do nosso próprio sistema planetário, o quilômetro torna-se uma unidade de manejo excessivamente volumoso e impraticável para cálculos orbitais. Qual unidade de medida astronômica é convencionada como a distância média entre o centro da Terra e o centro do Sol?",
        "Ano-luz.",
        "Unidade Astronômica (UA).",
        "Parsec.",
        "Quiloparsec galáctico.",
        "B",
        "A Unidade Astronômica (UA) equivale a aproximadamente 149,6 milhões de quilômetros (1,496 x 10^8 km), correspondendo à distância média entre o planeta Terra e o Sol."
    ),
    (
        "No estudo da astrofísica observacional e da propagação de radiações eletromagnéticas no vácuo interestelar, define-se uma unidade fundamental de comprimento para mapear as estrelas. O que é exatamente um 'ano-luz'?",
        "O tempo cronológico que a Terra leva para completar uma translação ao redor do Sol.",
        "A distância linear percorrida pela luz no vácuo ao longo de um ano sideral/juliano.",
        "A intensidade do brilho máximo gerado por uma estrela anã durante seu ápice luminoso.",
        "O intervalo temporal gasto pela luz solar para atingir a órbita de Netuno.",
        "B",
        "O ano-luz é uma unidade estritamente de comprimento/distância, representando os cerca de 9,46 trilhões de quilômetros que um fóton percorre no vácuo durante um ano à velocidade de ~300.000 km/s."
    ),
    (
        "Sabendo que a velocidade de propagação da luz no vácuo é de aproximadamente 300.000 km/s e que a separação média entre a Terra e o Sol é de cerca de 150 milhões de quilômetros, quanto tempo leva a luz emitida pela fotosfera solar para alcançar a superfície terrestre?",
        "Cerca de 1,3 segundos.",
        "Aproximadamente 8 minutos e 20 segundos.",
        "Exatamente 24 horas consecutivas.",
        "Cerca de 365 dias ininterruptos.",
        "B",
        "Dividindo 150.000.000 km por 300.000 km/s obtém-se 500 segundos, o que equivale a 8 minutos e 20 segundos de viagem fotônica."
    ),
    (
        "Excluindo-se o próprio astro-rei de nosso sistema, astrônomos do Observatório Europeu do Sul mapearam com alta precisão a vizinha estelar mais próxima do Sistema Solar, situada a aproximadamente 4,24 anos-luz. Qual é essa estrela?",
        "Betelgeuse.",
        "Próxima Centauri.",
        "Sírius A.",
        "Vega.",
        "B",
        "Próxima Centauri, uma estrela anã vermelha componente do sistema estelar triplo de Alfa Centauri, situa-se a 4,24 anos-luz do Sistema Solar, sendo nossa vizinha estelar mais próxima."
    ),
    (
        "A astrometria profissional utiliza com muita frequência uma unidade de medida de distância estelar fundamentada na trigonometria do semi-ângulo de paralaxe anual, correspondendo a aproximadamente 3,26 anos-luz. Qual é a denominação dessa unidade?",
        "Angstrom cósmico.",
        "Parsec (pc).",
        "Milha espacial.",
        "Raio de Schwarzschild.",
        "B",
        "O parsec (paralaxe de um segundo de arco) equivale a aproximadamente 3,26 anos-luz ou 206.265 unidades astronômicas (3,086 x 10^13 km)."
    ),
    (
        "Quando observadores apontam seus binóculos para a grande galáxia espiral de Andrômeda em uma noite escura e límpida, captam fótons que viajaram pelo espaço intergaláctico por 2,5 milhões de anos. Isso significa filosoficamente e fisicamente que estamos enxergando Andrômeda:",
        "Como ela será daqui a 2,5 milhões de anos no futuro.",
        "Como ela era exatamente há 2,5 milhões de anos no passado.",
        "Em tempo real instantâneo, pois a visão humana não sofre atraso temporal.",
        "Como uma imagem virtual gerada pelo reflexo do campo gravitacional da Lua.",
        "B",
        "Como a luz possui velocidade finita no vácuo, a imagem recebida hoje partiu da galáxia há 2,5 milhões de anos; portanto, telescópios e olhos funcionam literalmente como janelas para o passado cósmico."
    ),
    (
        "No imenso arquipélago cósmico constituído por bilhões de galáxias espirais, elípticas e irregulares, nossa estrela-mãe encontra-se ancorada em uma gigantesca cidade de estrelas em rotação. Em qual estrutura cósmica em espiral o nosso Sistema Solar está fisicamente localizado no espaço sideral?",
        "Na Grande Nuvem de Magalhães.",
        "Na Via Láctea.",
        "Na Nebulosa de Órion isolada.",
        "No Aglomerado Globular de Hércules.",
        "B",
        "O Sistema Solar é um dos bilhões de subsistemas que integram a Via Láctea, uma galáxia espiral barrada com centenas de bilhões de estrelas."
    ),
    (
        "Mapeamentos astrofísicos com ondas de rádio e telescópios espaciais estimaram a largura física total da porção luminosa do disco da nossa galáxia espiral. Qual é a ordem de grandeza do diâmetro estimado do disco estelar principal da nossa galáxia, a Via Láctea?",
        "Cerca de 100 Unidades Astronômicas.",
        "Aproximadamente 100.000 anos-luz.",
        "Exatamente 8 minutos-luz.",
        "Cerca de 2 trilhões de parsecs.",
        "B",
        "O disco estelar luminoso da Via Láctea possui um diâmetro aproximado de 100.000 anos-luz (cerca de 30 quiloparsecs), contendo de 200 a 400 bilhões de estrelas."
    ),
    (
        "Ao examinar a cartografia dos braços de densidade que formam o disco espiral da Via Láctea, astrônomos posicionam o Sol a cerca de 26.000 anos-luz do núcleo galáctico central. Em qual braço espiral secundário da Via Láctea nosso Sol e os planetas encontram-se localizados?",
        "Braço de Sagitário.",
        "Braço de Órion (ou Esporão de Órion).",
        "Braço de Perseus externo.",
        "Braço da Norma.",
        "B",
        "O Sistema Solar reside na borda interna do Braço de Órion, uma estrutura espiral intermediária localizada entre os braços maiores de Sagitário e Perseus."
    ),
    (
        "Na vizinhança extragaláctica imediata, a força da gravidade mantém unidas cerca de cinquenta galáxias dominadas pelos dois gigantes Via Láctea e Andrômeda. Como os astrônomos denominam esse conjunto gravitacionalmente ligado de galáxias?",
        "Superaglomerado de Coma.",
        "Grupo Local de Galáxias.",
        "Grande Muralha de Sloan.",
        "Cinturão de Gould.",
        "B",
        "O Grupo Local é o aglomerado de galáxias ao qual pertencemos, dominado pelas duas gigantes espirais (Via Láctea e Andrômeda) e circundado por mais de 50 galáxias anãs satélites."
    ),
    (
        "Para contornar a escrita incômoda de números formados por dezenas de casas decimais ao tratar de dimensões celulares, atômicas ou distâncias galácticas, a física adota o produto por potências de dez. Como se chama essa forma padronizada de representação matemática?",
        "Equação diferencial ordinária.",
        "Notação científica.",
        "Fração imprópria periódica.",
        "Algoritmo euclidiano de divisão.",
        "B",
        "A notação científica expressa valores na forma N x 10^n, onde 1 <= N < 10 e n é um expoente inteiro, permitindo comparar e manipular grandezas astronômicas com clareza."
    ),
    (
        "Na escala de telecomunicações do nosso sistema planetário imediato, a luz ou ondas de rádio viajam os aproximadamente 384.000 quilômetros que separam a Terra do seu único satélite natural. Qual é o tempo aproximado gasto nessa travessia espacial lunar?",
        "Cerca de 1,3 segundos.",
        "Mais de 60 minutos.",
        "Aproximadamente 24 horas consecutivas.",
        "Menos de um microssegundo imperceptível.",
        "A",
        "Dividindo a distância média Terra-Lua (~384.400 km) pela velocidade da luz (~300.000 km/s), obtém-se cerca de 1,28 a 1,3 segundos-luz de atraso."
    ),
    (
        "A expansão contínua do tecido do espaço-tempo ao longo de quase 14 bilhões de anos dilatou a fronteira observacional cósmica acessível a partir da Terra. Qual é o diâmetro aproximado estimado do Universo Observável acessível aos nossos instrumentos mais modernos?",
        "Cerca de 149 milhões de quilômetros.",
        "Aproximadamente 93 bilhões de anos-luz.",
        "Exatamente 100 mil unidades astronômicas.",
        "Cerca de 4,24 anos-luz.",
        "B",
        "Embora o Universo tenha cerca de 13,8 bilhões de anos, a expansão acelerada do tecido do espaço faz com que o horizonte do Universo Observável possua atualmente um diâmetro de cerca de 93 bilhões de anos-luz."
    ),
    (
        "Nas fronteiras periféricas dos planetas clássicos, o planeta mais externo leva quase 165 anos terrestres para dar uma volta ao redor do Sol a bilhões de quilômetros de distância. O planeta Netuno orbita o Sol a uma distância média de aproximadamente quantas Unidades Astronômicas (UA)?",
        "Cerca de 1,5 UA.",
        "Aproximadamente 30 UA.",
        "Mais de 10.000 UA.",
        "Apenas 0,39 UA.",
        "B",
        "Netuno orbita a aproximadamente 30 Unidades Astronômicas do Sol (cerca de 4,5 bilhões de quilômetros, ou seja, 30 vezes mais distante do Sol do que a Terra)."
    ),
    (
        "Desde os trabalhos pioneiros de Friedrich Bessel em 1838 medindo a estrela 61 Cygni, a astronomia utiliza a mudança angular aparente provocada pelo movimento da Terra para calcular distâncias estelares. Esse método trigonométrico clássico chama-se:",
        "Espectroscopia Doppler.",
        "Paralaxe trigonométrica.",
        "Fotometria estroboscópica.",
        "Radiometria de micro-ondas.",
        "B",
        "A paralaxe estelar anual mede a variação da posição aparente da estrela observada a partir de lados opostos da órbita terrestre, permitindo calcular sua distância por trigonometria."
    ),
    (
        "Mapeamentos tridimensionais das correntes de velocidade galácticas conduzidos por Tully e colaboradores identificaram a bacia hidrográfica gravitacional de galáxias à qual pertencemos. Qual é o nome havaiano atribuído a esse colossal Superaglomerado que engloba Virgem e o Grupo Local?",
        "Laniakea.",
        "Andrômeda Prime.",
        "Hércules-Corona Borealis.",
        "Virgo Major.",
        "A",
        "O Superaglomerado de Laniakea abrange cerca de 100.000 galáxias e se estende por mais de 500 milhões de anos-luz, contendo o Superaglomerado de Virgem e o Grupo Local."
    ),
    (
        "Ao expressar a distância entre galáxias vizinhas, como a separação entre a Via Láctea e a Galáxia do Escultor, os livros de astronomia evitam estritamente o emprego de metros ou quilômetros. Por que não é aconselhável utilizar o quilômetro para expressar distâncias intergalácticas?",
        "Porque o quilômetro sofre dilatação relativística que altera seu valor no vácuo.",
        "Porque os números resultantes seriam astronômica e impraticavelmente imensos, repletos de dezenas de dígitos zeros inúteis para a compreensão intuitiva e matemática.",
        "Porque o quilômetro é uma unidade que só pode ser aplicada a fluidos em movimento circular.",
        "Em razão de leis internacionais de pesos e medidas proibirem seu uso fora da atmosfera terrestre.",
        "B",
        "Distâncias intergalácticas em quilômetros exigiriam escrever dezenas de ordens de magnitude (ex: 2,5 milhões de anos-luz são 2,4 x 10^19 km), tornando o uso de anos-luz ou megaparsecs incomparavelmente mais funcional."
    ),
    (
        "Projetos conceituais de engenharia aeroespacial, como o Breakthrough Starshot, planejam lançar microvelas a laser aceleradas a frações significativas da velocidade da luz. Se uma sonda interestelar hipotética alcançasse 10% da velocidade da luz (0,1 c), quanto tempo ela levaria para chegar a Próxima Centauri (~4,2 anos-luz)?",
        "Aproximadamente 4,2 meses.",
        "Cerca de 42 anos.",
        "Exatamente 420 séculos.",
        "Menos de uma semana terrestre.",
        "B",
        "Viajando a 0,1 c, o tempo necessário para percorrer uma distância de 4,2 anos-luz é dado por t = d / v = 4,2 al / (0,1 al/ano) = 42 anos terrestres."
    ),
    (
        "Análises de fluxo das velocidades peculiares de dezenas de milhares de galáxias revelam que toda a nossa região cósmica está sendo atraída em direção a uma região obscura na Zona de Evitamento Galáctico. O que representa o chamado 'Grande Atrator' na cosmologia de grande escala?",
        "Um buraco negro hipermassivo no centro do Sistema Solar.",
        "Uma gigantesca anomalia gravitacional central para a qual confluem os movimentos de milhares de galáxias de Laniakea.",
        "Uma nuvem de poeira cósmica entre Mercúrio e o Sol que absorve radiação gama.",
        "O cometa mais veloz já catalogado nas proximidades da órbita de Júpiter.",
        "B",
        "O Grande Atrator é uma colossal concentração de massa localizada no centro do superaglomerado Laniakea, que atrai gravitacionalmente a Via Láctea e milhares de galáxias vizinhas."
    ),
    (
        "Ao organizar mentalmente as diferentes réguas cósmicas utilizadas para cartografar desde as órbitas dos planetas locais até as profundezas dos superaglomerados de galáxias, qual é a sequência correta e estritamente crescente de escalas de distância cósmica?",
        "Ano-luz < Unidade Astronômica < Parsec < Megaparsec.",
        "Unidade Astronômica < Ano-luz < Parsec < Megaparsec.",
        "Megaparsec < Parsec < Ano-luz < Unidade Astronômica.",
        "Parsec < Unidade Astronômica < Megaparsec < Ano-luz.",
        "B",
        "A ordem correta é: 1 UA (~1,5 x 10^8 km) < 1 ano-luz (~9,5 x 10^12 km) < 1 parsec (~3,26 al) < 1 megaparsec (1 milhão de parsecs)."
    )
]

intermediarios = [
    (
        "A geometria da paralaxe estelar relaciona o ângulo de paralaxe 'p' medido em segundos de arco com a distância 'd' em parsecs através da fórmula d = 1/p. Se uma estrela exibe uma paralaxe de 0,5 segundo de arco quando observada nos extremos da órbita terrestre, qual é a sua distância em parsecs e em anos-luz?",
        "d = 0,5 pc (~1,63 anos-luz).",
        "d = 2,0 pc (~6,52 anos-luz).",
        "d = 5,0 pc (~16,3 anos-luz).",
        "d = 10 pc (~32,6 anos-luz).",
        "B",
        "Aplicando a equação fundamental d = 1/p: d = 1 / 0,5 = 2,0 parsecs. Como 1 parsec equivale a cerca de 3,26 anos-luz, 2,0 pc equivalem a aproximadamente 6,52 anos-luz."
    ),
    (
        "Ao investigar a estrutura cosmológica profunda, os astrônomos deparam-se com o fato de que a radiação cósmica de fundo em micro-ondas (CMBR) data de 380.000 anos após o Big Bang. Qual princípio da propagação da luz fundamenta essa observação histórica?",
        "A luz sofre aceleração constante no vácuo acumulando informações holográficas.",
        "Por viajar a uma velocidade constante finita, quanto mais distante o emissor observado, mais antiga é a fase da história cósmica que enxergamos.",
        "A radiação de fundo é gerada diariamente pelo atrito gravitacional da Lua com os anéis de Júpiter.",
        "Os telescópios modernos emitem feixes de retorno que desaceleram os fótons em trânsito.",
        "B",
        "Devido à finitude da velocidade da luz no vácuo (c = 300.000 km/s), olhar para grandes distâncias no Universo equivale a contemplar épocas remotas do passado cósmico."
    ),
    (
        "Se um astrônomo emite um sinal de rádio codificado para uma sonda robótica explorando as proximidades do planeta Marte no momento em que a distância entre os mundos é de 1,0 UA (~150 milhões de km), quanto tempo transcorrerá entre o envio do sinal e a recepção da confirmação de volta na Terra?",
        "Exatamente 500 segundos (~8,3 minutos).",
        "Aproximadamente 1.000 segundos (~16,6 minutos) de atraso de ida e volta.",
        "Instantaneamente no mesmo segundo, pois ondas eletromagnéticas de rádio não possuem limite de velocidade.",
        "Cerca de 24 horas consecutivas.",
        "B",
        "O sinal de rádio propaga-se à velocidade da luz. A ida consome 150.000.000 km / 300.000 km/s = 500 s. A resposta da sonda necessita de mais 500 s para retornar à Terra, totalizando 1.000 segundos (~16,6 minutos)."
    ),
    (
        "Na modelagem das distâncias do Sistema Solar em escala reduzida, se representarmos a distância média Terra-Sol (1 UA) como sendo de 1 metro em uma maquete escolar, qual seria a distância aproximada correspondente até o planeta Júpiter (~5,2 UA) e Netuno (~30 UA)?",
        "Júpiter ficaria a 10 centímetros e Netuno a 50 centímetros da maquete.",
        "Júpiter ficaria a 5,2 metros e Netuno a 30 metros de distância do Sol central.",
        "Júpiter ficaria a 52 quilômetros e Netuno a 300 quilômetros do modelo.",
        "Ambos ficariam no mesmo ponto focal devido à gravidade do Sol.",
        "B",
        "Em escala proporcional linear direta de 1 UA = 1 metro, a distância de Júpiter (5,2 UA) corresponde fielmente a 5,2 metros e a de Netuno (30 UA) a 30 metros da estrela central."
    ),
    (
        "Por qual motivo os telescópios terrestres sofrem severas limitações ao medir paralaxes estelares de estrelas situadas a mais de 100 parsecs de distância, necessitando de observatórios espaciais como a missão Gaia da ESA?",
        "Porque o campo magnético do solo terrestre repele as ondas de rádio galácticas.",
        "Em virtude da turbulência atmosférica (seeing) que borra a imagem estelar e da pequenez infinitesimal do ângulo de paralaxe (< 0,01 segundo de arco).",
        "Porque as estrelas a mais de 100 parsecs não emitem luz visível em direção ao nosso quadrante.",
        "Porque a rotação terrestre reverte o sentido de propagação dos fótons a cada equinócio.",
        "B",
        "A atmosfera terrestre desvia continuamente os raios luminosos pela turbulência do ar ('cintilação'), limitando a resolução angular a cerca de 0,5-1 segundo de arco a partir do solo; além disso, a ângulos < 0,01\" a paralaxe é imperceptível sem instrumentos espaciais ultraestáveis."
    ),
    (
        "A Galáxia de Andrômeda e a Via Láctea estão se aproximando a uma velocidade de cerca de 110 km/s e devem colidir/fundir-se no futuro. Estando separadas por aproximadamente 2,5 milhões de anos-luz, em qual horizonte temporal estimado essa colisão galáctica ocorrerá?",
        "Daqui a cerca de 100 anos terrestres.",
        "Em aproximadamente 4 a 5 bilhões de anos.",
        "No próximo solstício de verão.",
        "Daqui a mais de 10 trilhões de anos após o fim de todas as estrelas.",
        "B",
        "Convertendo 2,5 milhões de anos-luz em quilômetros (~2,4 x 10^19 km) e dividindo pela velocidade de aproximação relativa (~110 km/s), obtém-se um intervalo de tempo da ordem de 4 a 5 bilhões de anos no futuro."
    ),
    (
        "Ao estudar a arquitetura em grande escala do cosmos, como os astrofísicos descrevem a disposição espacial da matéria entre filamentos de galáxias e superaglomerados?",
        "Uma distribuição perfeitamente homogênea e contínua de estrelas em forma de esfera sólida.",
        "Uma estrutura de 'teia cósmica' (cosmic web) composta por filamentos densos interconectados circundando gigantescos vazios cósmicos quase desprovidos de galáxias.",
        "Um cilindro reto e estático alinhado com o eixo magnético do Sol.",
        "Camadas concêntricas de gás opaco separadas por paredes de ferro condensado.",
        "B",
        "Em escalas de centenas de milhões de anos-luz, a gravidade e a matéria escura organizaram o cosmos em uma rede filamentar intricada (teia cósmica), onde nós densos abrigam superaglomerados e os espaços intermediários formam imensos vácuos."
    ),
    (
        "Qual é o endereço cósmico completo e hierarquizado do planeta Terra no Universo em ordem ascendente de abrangência espacial?",
        "Terra -> Via Láctea -> Sistema Solar -> Laniakea -> Grupo Local.",
        "Terra -> Sistema Solar -> Braço de Órion -> Via Láctea -> Grupo Local -> Superaglomerado de Virgem -> Laniakea -> Universo Observável.",
        "Terra -> Grupo Local -> Andrômeda -> Braço de Órion -> Universo Primordial.",
        "Terra -> Cinturão de Kuiper -> Nuvem de Oort -> Galáxia do Triângulo -> Vácuo Local.",
        "B",
        "Nosso endereço completo parte do planeta Terra, no Sistema Solar, situado no Braço de Órion da Via Láctea, pertencente ao Grupo Local, inserido no Superaglomerado de Virgem, integrante do Superaglomerado Laniakea, dentro do Universo Observável."
    ),
    (
        "O Sol demora cerca de 225 a 250 milhões de anos terrestres para completar uma única revolução orbital completa ao redor do centro da Via Láctea. Como os astrônomos denominam esse gigantesco período orbital cósmico?",
        "Ano bissexto galáctico.",
        "Ano Cósmico (ou Ano Galáctico).",
        "Ciclo de Milankovitch.",
        "Idade de Hubble.",
        "B",
        "O Ano Cósmico (ou Galáctico) é o período que o Sol (deslocando-se a ~220 km/s) gasta para realizar uma volta completa em torno do centro de massa da Via Láctea."
    ),
    (
        "Um radiotelescópio capta um sinal emitido por um quasar localizado a uma distância comóvel de 12 bilhões de anos-luz. O que podemos deduzir sobre o estado físico do objeto observado no momento da emissão dos fótons?",
        "Que o quasar já existia antes do próprio Big Bang.",
        "Que estamos contemplando as propriedades de um núcleo galáctico ativo vigoroso quando o Universo tinha menos de dois bilhões de anos de existência.",
        "Que o sinal foi gerado por astronautas da Estação Espacial Internacional que erraram a frequência.",
        "Que a velocidade da luz reduziu para 1 km/h durante a passagem pela atmosfera.",
        "B",
        "A luz desse quasar levou 12 bilhões de anos para cruzar o cosmos em expansão até nossos sensores; logo, o registramos em plena infância cósmica, revelando condições primitivas do Universo jovem."
    ),
    (
        "A missão espacial Hipparcos (lançada em 1989) e a sonda Gaia (lançada em 2013) revolucionaram a astrometria moderna por qual avanço metodológico fundamental?",
        "Pela captura de amostras físicas de regolito estelar por meio de sondas coletoras.",
        "Pela medição de paralaxes estelares e movimentos próprios com altíssima precisão geométrica acima da distorção atmosférica, catalogando mais de um bilhão de estrelas.",
        "Por terem pousado com sucesso na superfície sólida de Alpha Centauri A.",
        "Por comprovarem que todas as estrelas da galáxia possuem órbitas exatamente circulares.",
        "B",
        "Acima da atmosfera perturbadora, essas sondas espaciais mediram ângulos de paralaxe com precisão de microsegundos de arco, expandindo em milhares de vezes o volume tridimensional mapeado com rigor geométrico."
    ),
    (
        "A luz emitida pela estrela Betelgeuse (na constelação de Órion) gasta aproximadamente 640 anos para atingir a Terra. Se Betelgeuse tivesse explodido como supernova no ano terrestre de 1500 d.C., em qual ano aproximadamente os astrônomos terrestres observariam esse brilho no céu?",
        "No próprio ano de 1500 d.C. instantaneamente.",
        "Por volta do ano 2140 d.C.",
        "No ano 1800 a.C.",
        "Somente no ano 30.000 d.C.",
        "B",
        "Somando o ano do evento (1500) ao tempo que a luz leva para atravessar o espaço interestelar até nós (640 anos), obtemos 1500 + 640 = 2140 d.C."
    ),
    (
        "Ao expressar a massa da Terra (cerca de 5.970.000.000.000.000.000.000.000 kg) em notação científica padronizada, qual é a representação numérica correta?",
        "5,97 x 10^12 kg.",
        "5,97 x 10^24 kg.",
        "59,7 x 10^23 g.",
        "0,597 x 10^20 toneladas.",
        "B",
        "Deslocando a vírgula para a esquerda após o primeiro algarismo não nulo (5), contamos 24 casas decimais, resultando na notação científica padronizada 5,97 x 10^24 kg."
    ),
    (
        "Qual é a razão física fundamental pela qual o horizonte do Universo Observável possui raio atual de cerca de 46,5 bilhões de anos-luz (diâmetro de ~93 bilhões al), embora o Universo tenha apenas 13,8 bilhões de anos de idade?",
        "Porque a velocidade da luz era infinitamente maior no passado de acordo com a teoria quântica.",
        "Devido à expansão métrica contínua do próprio tecido do espaço-tempo ao longo de quase 14 bilhões de anos, que afastou os emissores primitivos enquanto seus fótons viajavam.",
        "Porque os telescópios ópticos sofrem aberração esférica que duplica as distâncias percebidas.",
        "Em virtude da rotação da Via Láctea que estica visualmente as galáxias distantes.",
        "B",
        "O espaço não é estático; ele vem se expandindo metricamente desde o Big Bang. Objetos que emitiram luz há 13 bilhões de anos continuaram se distanciando de nós enquanto os fótons viajavam, situando-se hoje a distâncias comóveis de até 46,5 bilhões de anos-luz."
    ),
    (
        "No Sistema Solar, a distância média entre o Sol e o planeta Marte é de cerca de 1,52 UA, enquanto entre o Sol e Saturno é de cerca de 9,54 UA. Quantas vezes Saturno está mais distante do Sol do que Marte?",
        "Aproximadamente 2 vezes mais distante.",
        "Aproximadamente 6,28 vezes mais distante.",
        "Cerca de 25 vezes mais distante.",
        "Mais de 100 vezes mais distante.",
        "B",
        "Dividindo a distância orbital de Saturno pela de Marte: 9,54 UA / 1,52 UA ≈ 6,276 vezes, revelando o imenso espaçamento entre as órbitas dos gigantes exteriores."
    ),
    (
        "O que representa a unidade cosmológica 'Megaparsec' (Mpc) e em quais estudos astronômicos ela é a ferramenta preferencial dos astrofísicos?",
        "Equivale a milímetros cúbicos em física de partículas subatômicas.",
        "Equivale a um milhão de parsecs (~3,26 milhões de anos-luz), utilizada para medir distâncias intergalácticas e calcular a taxa de expansão da Lei de Hubble-Lemaître.",
        "Representa o tempo de vida total de um cometa periódico no Cinturão de Asteroides.",
        "Mede a quantidade de fótons absorvidos pela fotosfera solar durante uma erupção coronal.",
        "B",
        "Um Megaparsec equivale a 10^6 parsecs (3,26 x 10^6 anos-luz); a constante de Hubble (H0) é expressa em km/s por Megaparsec, relacionando velocidade de recessão galáctica à distância em Mpc."
    ),
    (
        "Um estudante afirma que 'uma estrela distante que observamos hoje no céu pode ter deixado de existir há milhares de anos'. Sob a ótica da velocidade da luz, essa afirmativa é cientificamente:",
        "Incorreta, pois se uma estrela colapsasse, seu desaparecimento seria visualmente instantâneo na Terra.",
        "Correta, pois a informação luminosa do evento viaja a uma velocidade finita e pode ainda estar a caminho através do vácuo espacial.",
        "Incorreta, porque as estrelas duram para sempre sem sofrer transformações físicas.",
        "Correta apenas se a estrela estiver situada no interior do nosso próprio Sistema Solar.",
        "B",
        "Se uma estrela a 5.000 anos-luz de distância explodir hoje em supernova, o sinal luminoso levará 5.000 anos para atingir a Terra; durante todo esse tempo, os observadores na Terra continuarão vendo a estrela brilhando normalmente no céu."
    ),
    (
        "Ao comparar a ordem de grandeza do diâmetro de um átomo (~10^-10 m), de um ser humano (~10^0 m), do planeta Terra (~10^7 m) e da Via Láctea (~10^21 m), quantas ordens de magnitude separam a escala humana da escala galáctica?",
        "Cerca de 7 ordens de magnitude.",
        "Aproximadamente 21 ordens de magnitude (um fator de 10^21).",
        "Exatamente 3 ordens de magnitude.",
        "Nenhuma ordem de magnitude, pois são unidades incompatíveis.",
        "B",
        "A diferença de escala entre a estatura humana (~1 metro = 10^0 m) e o diâmetro da Via Láctea (~10^21 m) é de 21 ordens de magnitude em potência de dez (1 seguido de 21 zeros)."
    ),
    (
        "A nave espacial New Horizons viajou por mais de nove anos após ser lançada da Terra para cruzar o Sistema Solar e sobrevoar o planeta anão Plutão. Esse longo tempo de trânsito deve-se primordialmente:",
        "À reduzida potência de seus motores que funcionavam com pilhas alcalinas comuns.",
        "À colossal distância física do espaço interplanetário (~30 a 40 UA), que exige anos de travessia mesmo para sondas velozes viajando a mais de 50.000 km/h.",
        "À atração magnética de Marte que reteve a sonda em órbita estacionária por sete anos.",
        "Ao atrito mecânico constante da sonda com o vácuo quântico interestelar.",
        "B",
        "Mesmo deslocando-se a estonteantes 58.000 km/h (uma das maiores velocidades de escape já alcançadas por artefatos humanos), percorrer os quase 5 bilhões de quilômetros até Plutão requer quase uma década de navegação."
    ),
    (
        "O astrônomo Edwin Hubble, ao calibrar distâncias galácticas na década de 1920 utilizando estrelas variáveis Cefeidas, descobriu que galáxias mais distantes afastam-se de nós a velocidades progressivamente maiores. Qual conclusão revolucionária decorreu dessa observação?",
        "Que a Via Láctea está parada no centro estático de uma esfera de cristal cósmico.",
        "Que o Universo não é estático, mas encontra-se em expansão métrica global, onde o próprio espaço entre os aglomerados de galáxias se dilata continuamente.",
        "Que os telescópios terrestres estavam descalibrados pela presença de poeira lunar.",
        "Que todas as galáxias colidirão com o Sol em menos de um milhão de anos.",
        "B",
        "A Lei de Hubble-Lemaître demonstrou que a velocidade de recessão das galáxias é proporcional à sua distância (v = H0 . d), revelando que o próprio espaço cósmico está se expandindo em grande escala desde o Big Bang."
    )
]

dificeis = [
    (
        "A constante de Hubble é estimada atualmente em cerca de H0 ≈ 70 (km/s)/Mpc. Um astrônomo analisa o espectro de duas galáxias remotas, A e B: a galáxia A afasta-se com velocidade de recessão de 7.000 km/s e a galáxia B afasta-se a 14.000 km/s. Calcule as distâncias dessas galáxias em Megaparsecs e interprete o que esses dados revelam sobre a expansão cósmica.",
        "Distância de A = 10 Mpc e de B = 20 Mpc, indicando que a galáxia mais próxima se afasta mais depressa.",
        "Distância de A = 100 Mpc e de B = 200 Mpc, comprovando a linearidade da relação velocidade-distância prevista pela Lei de Hubble-Lemaître.",
        "Distância de A = 700 Mpc e de B = 1.400 Mpc, demonstrando desaceleração da matéria bariônica.",
        "Distância de A = 1 Mpc e de B = 2 Mpc, evidenciando que ambas pertencem ao Grupo Local de Galáxias.",
        "B",
        "Aplicar a Lei de Hubble v = H0 . d para determinar as distâncias: para a galáxia A, d_A = v_A / H0 = 7.000 / 70 = 100 Mpc; para a galáxia B, d_B = v_B / H0 = 14.000 / 70 = 200 Mpc.",
        "Interpretar fisicamente a proporcionalidade observada: ao dobrar a distância (de 100 Mpc para 200 Mpc), a velocidade de afastamento aparente dobra proporcionalmente (de 7.000 km/s para 14.000 km/s), atestando a expansão homogênea e isotrópica do espaço cósmico."
    ),
    (
        "Considere a definição trigonométrica de 1 parsec como a distância na qual o raio médio da órbita da Terra em torno do Sol (1 UA ≈ 1,496 x 10^8 km) subtende um ângulo de paralaxe estelar de 1 segundo de arco (1\" = 1/3600 de grau). Demonstre como deduzir o valor aproximado de 1 parsec em quilômetros e em anos-luz (sabendo que 1 al ≈ 9,46 x 10^12 km).",
        "1 pc ≈ 1,496 x 10^8 km, pois o ângulo de paralaxe cancela o raio orbital terrestre.",
        "1 pc = 1 UA / tan(1\") ≈ 3,086 x 10^13 km, o que dividido por 9,46 x 10^12 km/al resulta em aproximadamente 3,26 anos-luz.",
        "1 pc ≈ 9,46 x 10^15 km, correspondendo exatamente a 1.000 anos-luz de distância estelar.",
        "1 pc ≈ 3,00 x 10^8 km, equivalente ao tempo que a luz leva para cruzar a órbita de Marte.",
        "B",
        "Aplicar a aproximação de pequenos ângulos em radianos: tan(p) ≈ p (radianos). Sabendo que 1\" = (1/3600) * (pi/180) rad ≈ 4,848 x 10^-6 rad, a distância é dada por d = 1 UA / p = (1,496 x 10^8 km) / (4,848 x 10^-6) ≈ 3,086 x 10^13 km.",
        "Converter a distância resultante em anos-luz: dividindo 3,086 x 10^13 km pela extensão de 1 ano-luz (9,46 x 10^12 km), obtém-se d ≈ 3,262 anos-luz, validando geometricamente a equivalência fundamental da astrometria estelar."
    ),
    (
        "Um pulso de laser é disparado da Terra em direção a um retrorrefletor instalado no solo lunar pelos astronautas do programa Apollo. O feixe atinge a Lua e o sensor do observatório terrestre registra o retorno dos fótons refletidos após 2,56 segundos. Calcule a distância Terra-Lua nesse instante e compare com a ordem de grandeza interplanetária.",
        "Distância = 768.000 km, revelando que a Lua está além do Cinturão de Asteroides.",
        "Distância = 384.000 km, confirmando a escala de aproximadamente 1,28 segundo-luz e demonstrando que as distâncias lunares são ordens de grandeza menores que as escalas interplanetárias em UA.",
        "Distância = 150.000.000 km, evidenciando que a Lua orbita na mesma distância média que o Sol.",
        "Distância = 3.000 km, demonstrando que a órbita lunar toca a alta atmosfera terrestre.",
        "B",
        "Calcular a distância pelo método de eco laser (LIDAR cósmico): o tempo total registrado (t = 2,56 s) corresponde ao trajeto de ida e volta. Logo, o tempo de ida simples é t_ida = 2,56 / 2 = 1,28 s. A distância é d = c . t_ida = 300.000 km/s * 1,28 s = 384.000 km.",
        "Contextualizar a magnitude obtida: 384.000 km equivalem a apenas ~0,00257 UA, demonstrando que o sistema Terra-Lua reside em uma escala dimensional minúscula em comparação com a distância Terra-Sol (1 UA) ou distâncias interplanetárias de dezenas de UA."
    ),
    (
        "Analise a propagação de ondas eletromagnéticas no vácuo e o atraso de telecomunicação na exploração espacial de Marte. Durante a conjunção superior, quando a Terra e Marte estão em lados opostos do Sol, a distância mútua atinge cerca de 2,6 UA (~390 milhões de km). Qual é a latência unidirecional de transmissão e qual desafio isso impõe ao controle operacional de rovers como o Perseverance?",
        "A latência é de 5 segundos, permitindo controle em tempo real via joystick terrestre.",
        "A latência é de aproximadamente 1.300 segundos (~21,7 minutos), tornando impossível o teleoperamento manual em tempo real e exigindo algoritmos autônomos de navegação e inteligência artificial no veículo.",
        "A latência é nula devido à modulação de sinais de rádio via cabos de fibra óptica quântica.",
        "A latência é de 24 horas, exigindo que o robô seja desligado permanentemente até a oposição.",
        "B",
        "Calcular a latência temporal de sinal: tempo t = d / c = 390.000.000 km / 300.000 km/s = 1.300 segundos, correspondendo a aproximadamente 21 minutos e 40 segundos de atraso de ida.",
        "Avaliar as implicações robóticas e operacionais: se um obstáculo surgir à frente do rover, uma ordem de frenagem da Terra levaria mais de 43 minutos (ida e volta) para ser executada; por isso, rovers espaciais devem tomar decisões imediatas de rota autonomamente."
    ),
    (
        "A sonda Voyager 1 afasta-se do Sol a uma velocidade de aproximadamente 3,6 UA por ano (cerca de 17 km/s). Sabendo que 1 ano-luz equivale a cerca de 63.241 Unidades Astronômicas, em quantos anos terrestres a Voyager 1 percorreria a distância equivalente a 1 ano-luz se mantivesse essa velocidade inalterada?",
        "Em aproximadamente 170 anos terrestres.",
        "Em cerca de 17.567 anos terrestres, evidenciando o abismo intransponível das distâncias interestelares frente às tecnologias de propulsão química convencionais.",
        "Em exatamente 63 anos terrestres.",
        "Em mais de 5 bilhões de anos, ultrapassando o tempo de vida do próprio Universo.",
        "B",
        "Calcular o tempo de trânsito interestelar: dividindo a distância de 1 ano-luz (63.241 UA) pela taxa de avanço anual da sonda (3,6 UA/ano): t = 63.241 / 3,6 ≈ 17.567 anos terrestres.",
        "Refletir sobre a escala do cosmos e viagens espaciais: para atingir a estrela mais próxima (~4,24 al), uma sonda com propulsão química convencional necessitaria de mais de 74.000 anos de viagem contínua, ilustrando a colossal vastidão do espaço interestelar."
    ),
    (
        "Ao examinar galáxias distantes no campo profundo capturado pelo Telescópio Espacial James Webb (JWST), astrônomos detectaram a galáxia JADES-GS-z14-0 com desvio para o vermelho (redshift) z > 14. O que a observação dessa galáxia remota com altíssimo redshift revela sobre a história do Universo?",
        "Que a galáxia colidiu com a Terra no início da era dos dinossauros.",
        "Que estamos contemplando a luz emitida pela galáxia quando o cosmos tinha menos de 300 milhões de anos de idade após o Big Bang, desafiando modelos teóricos sobre a rapidez da formação das primeiras estruturas cósmicas.",
        "Que a galáxia é composta exclusivamente por matéria bariônica congelada sem emissão estelar.",
        "Que a velocidade da luz diminuiu devido ao efeito de refração em oceanos galácticos.",
        "B",
        "Compreender a correlação entre desvio para o vermelho cosmológico e idade cósmica: a expansão métrica estica o comprimento de onda dos fótons; valores extremos de redshift (z > 14) indicam que a luz viajou por mais de 13,5 bilhões de anos.",
        "Analisar o impacto científico contemporâneo: constatar a presença de galáxias luminosas, massivas e ricas em poeira em épocas tão precoces do Universo obriga os astrofísicos a revisar teorias sobre a taxa de colapso de gás e crescimento de buracos negros primordiais."
    ),
    (
        "A Via Láctea possui massa estimada em cerca de 1,5 x 10^12 massas solares, e a massa do Sol é de aproximadamente 2,0 x 10^30 kg. Utilizando notação científica e propriedades de potências, determine a ordem de grandeza da massa total da Via Láctea expressa em quilogramas.",
        "Aproximadamente 3,0 x 10^18 kg.",
        "Aproximadamente 3,0 x 10^42 kg, com ordem de grandeza correspondente a 10^42 kg.",
        "Cerca de 2,0 x 10^30 kg, idêntica à massa de uma estrela solitária.",
        "Aproximadamente 7,5 x 10^60 kg em escala supercondensada.",
        "B",
        "Multiplicar a massa do Sol pela quantidade equivalente de massas solares da galáxia: M_total = (1,5 x 10^12) * (2,0 x 10^30 kg) = (1,5 * 2,0) * 10^(12+30) = 3,0 x 10^42 kg.",
        "Determinar a ordem de grandeza: como o coeficiente 3,0 é menor que a raiz quadrada de 10 (~3,16), a ordem de grandeza da massa total da Via Láctea é de 10^42 kg."
    ),
    (
        "A estrela Polaris (Estrela Polar) situa-se a uma distância de aproximadamente 430 anos-luz da Terra. Suponha que astrônomos detectem hoje uma potente ejeção de massa coronal de Polaris. Essa tempestade ocorreu na estrela quando a civilização terrestre vivenciava qual período histórico?",
        "O período clássico da Grécia Antiga no século V a.C.",
        "A época dos Grandes Descobrimentos e da Renascença, por volta do final do século XVI (aproximadamente ano 1596 d.C.).",
        "A virada do século XXI durante o lançamento da internet moderna.",
        "A era pré-histórica durante o auge do Paleolítico Superior.",
        "B",
        "Efetuar a regressão temporal da informação luminosa: subtrair a distância em anos-luz do ano presente. Considerando o ano presente de 2026, calculamos 2026 - 430 = 1596 d.C.",
        "Associar o ano resultante à história humana: o final do século XVI coincide com o Renascimento europeu tardio, época em que Galileu Galilei e Johannes Kepler desenvolviam as bases da revolução científica astronômica moderna."
    ),
    (
        "Considere duas estrelas com a mesma luminosidade intrínseca absoluta L. A estrela X está situada a uma distância d_X = 10 parsecs e a estrela Y está a d_Y = 50 parsecs. De acordo com a Lei do Inverso do Quadrado da Distância para o fluxo luminoso (F = L / 4.pi.d²), quantas vezes a estrela X parecerá mais brilhante que a estrela Y para um observador na Terra?",
        "X parecerá 5 vezes mais brilhante.",
        "X parecerá 25 vezes mais brilhante que Y, pois o brilho aparente cai com o quadrado do aumento da distância.",
        "X parecerá 50 vezes mais brilhante em razão da absorção interestelar nula.",
        "Ambas parecerão ter o mesmo brilho, pois a luminosidade intrínseca L é idêntica.",
        "B",
        "Aplicar a lei do inverso do quadrado da distância: a razão entre os fluxos aparentes é F_X / F_Y = (d_Y / d_X)².",
        "Calcular numericamente: como d_Y / d_X = 50 / 10 = 5, a razão entre os brilhos percebidos é 5² = 25 vezes. Logo, a estrela mais próxima aparenta ser 25 vezes mais brilhante."
    ),
    (
        "A paralaxe estelar de uma estrela é medida por dois telescópios espaciais: um orbitando a Terra (linha de base de 1 UA) e outro hipotético orbitando Júpiter (linha de base de 5,2 UA). Qual seria o impacto na precisão e no valor do ângulo de paralaxe medido a partir da órbita jupiteriana?",
        "O ângulo seria 5,2 vezes menor, reduzindo a precisão da medição astronômica.",
        "O ângulo de paralaxe seria 5,2 vezes maior, facilitando imensamente a medição de estrelas muito mais distantes com altíssima resolução geométrica.",
        "O ângulo seria nulo devido ao campo gravitacional exercido pelas luas de Júpiter.",
        "Não haveria alteração angular, pois a paralaxe é invariante em relação à órbita do observador.",
        "B",
        "Compreender a trigonometria do método da paralaxe: o semi-ângulo de paralaxe p é diretamente proporcional à linha de base do observador (p ≈ B / d).",
        "Deduzir a vantagem astrométrica de bases orbitais ampliadas: utilizando a órbita de Júpiter (B = 5,2 UA) como base de triangulação, a abertura angular aumenta em 5,2 vezes, permitindo medir com segurança distâncias de estrelas cinco vezes mais distantes que o limite terrestre."
    ),
    (
        "A velocidade média com que o Sol orbita o centro da Via Láctea é de aproximadamente 220 km/s, e o raio dessa órbita é de cerca de 26.000 anos-luz (~2,46 x 10^17 km). Calcule o tempo necessário para o Sol completar uma órbita galáctica completa (Ano Galáctico) em anos terrestres.",
        "Aproximadamente 2,3 milhões de anos terrestres.",
        "Cerca de 222 a 230 milhões de anos terrestres, confirmando a escala de tempo dos ciclos orogênicos e paleontológicos terrestres.",
        "Exatamente 1 bilhão de anos ininterruptos.",
        "Cerca de 365.000 anos estelares.",
        "B",
        "Calcular o perímetro da órbita circular: C = 2 * pi * R = 2 * 3,1416 * (2,46 x 10^17 km) ≈ 1,546 x 10^18 km.",
        "Determinar o tempo de translação e converter para anos: tempo t = C / v = (1,546 x 10^18 km) / (220 km/s) ≈ 7,03 x 10^15 segundos. Dividindo por 3,156 x 10^7 segundos/ano, obtém-se cerca de 223 a 230 milhões de anos terrestres."
    ),
    (
        "Um feixe de ondas de rádio é emitido da Terra em direção a uma espaçonave situada no limite da heliopausa, a 120 UA do Sol (~1,8 x 10^10 km). Quanto tempo levará para os engenheiros da missão na Terra receberem a resposta de telemetria após a transmissão?",
        "Aproximadamente 1 hora de atraso total.",
        "Cerca de 33,3 horas (mais de um dia e meio de atraso de ida e volta).",
        "Menos de dez minutos terrestres.",
        "Exatamente 120 dias consecutivos.",
        "B",
        "Calcular o tempo de ida simples: t_ida = (1,8 x 10^10 km) / (300.000 km/s) = 60.000 segundos = 16,67 horas.",
        "Calcular o ciclo completo de ida e volta: tempo total = 2 * 16,67 h ≈ 33,33 horas. Assim, um comando enviado na segunda-feira pela manhã só terá confirmação de execução na noite de terça-feira."
    ),
    (
        "Estudando a densidade média de galáxias no Universo em larga escala, estima-se que existam cerca de 2 trilhões (2 x 10^12) de galáxias no Universo Observável, cada uma contendo em média 100 bilhões (1 x 10^11) de estrelas. Qual é a ordem de grandeza do número total estimado de estrelas no Universo Observável?",
        "10^12 estrelas.",
        "10^23 a 10^24 estrelas, superando em muito a quantidade total de grãos de areia de todas as praias do planeta Terra reunidas.",
        "10^100 estrelas em expansão holográfica infinita.",
        "10^15 estrelas concentradas nos braços espirais de Andrômeda.",
        "B",
        "Efetuar o produto do número de galáxias pelo número médio de estrelas por galáxia: N_estrelas = (2 x 10^12) * (1 x 10^11) = 2 x 10^23 estrelas.",
        "Interpretar a ordem de grandeza cosmológica: com 2 x 10^23 estrelas (ordem de grandeza de 10^23 a 10^24), esse número colossal ilustra a incomensurabilidade do cosmos observável, onde nosso Sol é apenas um grão estelar entre centenas de sextilhões."
    ),
    (
        "Qual é o impacto da 'aberração estelar da luz' (descoberta por James Bradley em 1728) na astrometria e como ela se relaciona com a velocidade finita da luz e o movimento orbital da Terra?",
        "Comprova que a Terra está estática no centro do Universo conforme o modelo ptolomaico.",
        "Demonstra que a luz possui velocidade finita combinada com a velocidade de translação orbital da Terra (~30 km/s), deslocando a posição aparente de todas as estrelas em pequenas elipses anuais de cerca de 20,5 segundos de arco.",
        "Evidencia que os fótons sofrem atrito magnético na ionosfera gerando refração estroboscópica.",
        "Mostra que as estrelas mudam de cor devido ao campo gravitacional da Lua durante os eclipses.",
        "B",
        "Compreender a analogia da chuva em movimento: ao caminhar sob uma chuva que cai verticalmente, inclinamos o guarda-chuva para a frente porque a velocidade das gotas combina-se com a do caminhante.",
        "Aplicar à astronomia estelar: a velocidade orbital da Terra (~30 km/s) combinada com a velocidade finita da luz (c ≈ 300.000 km/s) inclina o ângulo aparente de visão em tan(theta) ≈ v/c ≈ 10^-4 rad (~20,5\"), fornecendo a primeira prova direta e incontestável do movimento heliocêntrico da Terra."
    ),
    (
        "Em cosmologia observacional, por que o 'limite do Universo Observável' não coincide com o limite físico total do Universo, podendo este último ser espacialmente infinito?",
        "Porque os governos mundiais restringem a publicação de mapas além da órbita de Marte.",
        "Porque só podemos observar até o horizonte de partículas determinado pela distância que a luz teve tempo de percorrer desde o Big Bang (~13,8 bilhões de anos atrás) no espaço em expansão métrica.",
        "Porque fora do Universo Observável não existem átomos, existindo apenas vácuo de ouro puro.",
        "Em razão de o Universo Observável estar contido dentro do núcleo de um buraco negro supermassivo.",
        "B",
        "Diferenciar Universo Observável de Universo Global: o Universo Observável é uma esfera centrada no observador delimitada pelo horizonte cosmológico de partículas (a luz além desse horizonte ainda não teve tempo suficiente para nos alcançar desde o início dos tempos).",
        "Reconhecer a natureza do espaço global: além da nossa bolha observável, o Universo prossegue expandindo-se metricamente, podendo ser imensamente maior ou mesmo espacialmente plano e topologicamente infinito."
    ),
    (
        "Um astrônomo amador pretende construir uma maquete do Sistema Solar em um campo de futebol de 100 metros de comprimento, colocando o Sol em uma linha de fundo e Netuno (~30 UA) na outra linha de fundo. A quantos metros da linha de partida do Sol o estudante deverá posicionar o planeta Terra (~1,0 UA)?",
        "A exatamente 10 metros da linha do Sol.",
        "A aproximadamente 3,33 metros da linha do Sol.",
        "A 50 metros, exatamente no centro do gramado.",
        "A 0,33 metro, colado à trave do campo.",
        "B",
        "Estabelecer a razão de escala espacial: 30 UA equivalem a 100 metros de comprimento no campo. Logo, o fator de conversão é 100 m / 30 UA ≈ 3,333 metros por Unidade Astronômica.",
        "Calcular a posição da Terra: como a Terra orbita a 1,0 UA do Sol, sua marcação no gramado deve situar-se a exatamente 1,0 * 3,333 m = 3,33 metros da baliza solar, ilustrando a extrema concentração dos planetas rochosos perto da estrela central."
    ),
    (
        "A radiação cósmica de fundo em micro-ondas (CMBR) exibe uma temperatura média extremamente uniforme de cerca de 2,725 K em todas as direções do firmamento. Qual problema cosmológico clássico decorria do fato de regiões separadas por dezenas de bilhões de anos-luz possuírem exatamente a mesma temperatura sem terem tido tempo de trocar calor na velocidade da luz?",
        "O problema da singularidade de Schwarzschild dos buracos negros.",
        "O problema do horizonte cosmológico, solucionado satisfatoriamente pelo modelo da Inflação Cósmica primordial.",
        "O problema da perda de massa dos cometas durante a passagem pelo periélio.",
        "O paradoxo de Fermi sobre o silêncio de civilizações tecnológicas alienígenas.",
        "B",
        "Compreender o paradoxo do horizonte: regiões opostas do céu observável encontram-se separadas por distâncias superiores à distância percorrida pela luz desde o Big Bang, impossibilitando que entrassem em equilíbrio térmico no modelo cosmológico padrão.",
        "Identificar a solução inflacionária de Alan Guth: uma fase ultrarrápida de expansão exponencial ocorrida nos primeiros instantes cósmicos (10^-36 s) fez com que uma região minúscula que já estava em equilíbrio térmico causal fosse esticada para além do horizonte observável."
    ),
    (
        "Se a velocidade da luz fosse instantânea (infinita), qual seria a consequência direta e imediata para a observação astronômica através de telescópios espaciais?",
        "Não conseguiríamos enxergar nenhum objeto celeste além da atmosfera terrestre.",
        "Veríamos todos os corpos do Universo em seu estado físico rigorosamente simultâneo e atual, perdendo a capacidade de estudar a evolução histórica das galáxias e a infância do cosmos.",
        "Todas as estrelas da galáxia pareceriam ter a mesma cor azulada e idêntico brilho aparente.",
        "A gravidade deixaria de existir, fazendo com que os planetas se dispersassem no vácuo.",
        "B",
        "Analisar o papel da velocidade finita da luz na astrofísica: telescópios operam como máquinas do tempo porque capturam fótons que viajaram por milhões ou bilhões de anos, permitindo registrar a história evolutiva de estrelas e galáxias primitivas.",
        "Concluir sobre a simultaneidade hipotética: se c fosse infinita, qualquer telescópio só mostraria o presente em tempo real absoluto; não poderíamos testemunhar a formação do Universo primordial, a nucleossíntese estelar antiga ou galáxias no início de sua montagem."
    ),
    (
        "Ao calcular a densidade crítica do Universo (rho_c = 3H0² / 8.pi.G), os cosmólogos encontram um valor de aproximadamente 10^-26 kg/m³, equivalente a cerca de 5 ou 6 átomos de hidrogênio por metro cúbico de espaço. O que a comparação dessa densidade com a densidade da água (~1.000 kg/m³) demonstra sobre a matéria no cosmos?",
        "Demonstra que o cosmos é um sólido rígido e compacto em todas as escalas observadas.",
        "Demonstra que o Universo em grande escala é extraordinariamente rarefeito e vazio, onde a matéria luminosa e escura encontra-se dispersa em volumes espaciais monumentalmente colossais.",
        "Evidencia que os cálculos de relatividade geral estão matematicamente incorretos.",
        "Comprova que o cosmos é preenchido por oceanos de mercúrio líquido invisíveis.",
        "B",
        "Comparar grandezas de densidade volumétrica: a densidade da matéria cotidiana (água = 10^3 kg/m³) difere da densidade média do cosmos (10^-26 kg/m³) por incríveis 29 ordens de magnitude em potência de dez.",
        "Concluir sobre a vacuidade cósmica: embora estrelas e planetas sejam densos localmente, as distâncias monumentais que os separam tornam o Universo predominantemente um vácuo imenso, onde a densidade média global é quase indistinguível do vazio puro."
    ),
    (
        "A distância até o centro da Via Láctea, onde reside o buraco negro supermassivo Sagittarius A*, é de aproximadamente 8,0 quiloparsecs (kpc). Converta essa distância para anos-luz e calcule quantos séculos a luz emitida na borda desse buraco negro leva para chegar aos nossos detectores na Terra.",
        "Cerca de 800 anos-luz, levando 8 séculos para atingir a Terra.",
        "Aproximadamente 26.080 anos-luz, o que significa que os fótons viajam por aproximadamente 261 séculos antes de serem detectados na Terra.",
        "Cerca de 1.000.000 de anos-luz, demandando 10.000 séculos de travessia.",
        "Exatamente 8 minutos-luz, com tempo de viagem de menos de um século.",
        "B",
        "Efetuar a conversão de unidades: 1 quiloparsec (kpc) = 1.000 parsecs. Como 1 parsec equivale a cerca de 3,26 anos-luz, 8,0 kpc correspondem a 8.000 * 3,26 = 26.080 anos-luz.",
        "Calcular o tempo em séculos: como a luz leva 26.080 anos para atravessar o espaço interestelar até o nosso sistema, dividindo por 100 anos por século obtém-se cerca de 260,8 séculos (aproximadamente 261 séculos) de travessia luminosa através do disco galáctico."
    )
]

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(f"""---
série: "9º Ano"
disciplina: "Ciências"
unidade_temática: "Terra e Universo"
objeto_de_conhecimento: "{obj}"
habilidades:
  - "{hab}"
ebook_fonte: "{ebook_rel}"
total_exercicios: 60
distribuicao: "20 básicos, 20 intermediários, 20 difíceis"
nivel_dificuldade: "Gradual (Básico ao Difícil)"
tempo_estimado_resolucao: "120 minutos"
status_de_revisao: "Homologado"
palavras_chave:
  - "distâncias astronômicas"
  - "Unidade Astronômica (UA)"
  - "Ano-luz"
  - "Parsec"
  - "ordens de grandeza"
  - "Via Láctea"
  - "Grupo Local e Laniakea"
fonte_bibliografica:
  - "BOCZKO, Roberto. Conceitos de Astronomia. São Paulo: Edgard Blücher, 1984."
  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018."
  - "CANALLE, João Batista Garcia. Olimpíada Brasileira de Astronomia e Astronáutica (OBA): Manual do Professor. Rio de Janeiro: UERJ/OBA, 2021."
  - "CHAISSON, Eric; MCMILLAN, Steve. Astronomy Today. 9. ed. Boston: Pearson, 2018."
  - "OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 4. ed. São Paulo: Livraria da Física, 2017."
---

# Lista de Exercícios: {obj}

## Nível Básico (Questões 01 a 20)

""")

    for i, q in enumerate(basicas, 1):
        enunc, a, b, c, d, gab, exp = q
        f.write(f"""### Questão {i:02d}
<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {obj} -->
{enunc}

- (A) {a}
- (B) {b}
- (C) {c}
- (D) {d}

> **Gabarito:** Alternativa ({gab}).
> - **Justificativa:** {exp}

---

""")

    f.write("## Nível Intermediário (Questões 21 a 40)\n\n")

    for i, q in enumerate(intermediarios, 21):
        enunc, a, b, c, d, gab, exp = q
        f.write(f"""### Questão {i:02d}
<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {obj} -->
{enunc}

- (A) {a}
- (B) {b}
- (C) {c}
- (D) {d}

> **Gabarito:** Alternativa ({gab}).
> - **Justificativa:** {exp}

---

""")

    f.write("## Nível Difícil (Questões 41 a 60)\n\n")

    for i, q in enumerate(dificeis, 41):
        enunc, a, b, c, d, gab, et1, et2 = q
        f.write(f"""### Questão {i:02d}
<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {obj} -->
{enunc}

- (A) {a}
- (B) {b}
- (C) {c}
- (D) {d}

> **Gabarito:** Alternativa ({gab}).
> - **Etapa 1:** {et1}
> - **Etapa 2:** {et2}

---

""")

    f.write("""## Referências

- BOCZKO, Roberto. Conceitos de Astronomia. São Paulo: Edgard Blücher, 1984.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018.
- CANALLE, João Batista Garcia. Olimpíada Brasileira de Astronomia e Astronáutica (OBA): Manual do Professor. Rio de Janeiro: UERJ/OBA, 2021.
- CHAISSON, Eric; MCMILLAN, Steve. Astronomy Today. 9. ed. Boston: Pearson, 2018.
- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 4. ed. São Paulo: Livraria da Física, 2017.
""")

print("temp_draft.md gerado com sucesso para o Cap 15!")

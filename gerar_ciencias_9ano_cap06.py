# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios - 9º Ano - Ciências - Capítulo 06
Objeto de Conhecimento: Radiações e suas aplicações na saúde
Habilidade BNCC: EF09CI06
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import sys

def main():
    questoes_basicas = [
        # 1
        ("Na física clássica, como se define formalmente o conceito de onda?",
         ["Uma perturbação periódica oscilatória que se propaga transportando energia e quantidade de movimento sem transportar matéria.",
          "Um deslocamento contínuo de massa sólida de uma região para outra com velocidade constante.",
          "Um feixe de partículas atômicas pesadas que se acumulam progressivamente no ponto de impacto.",
          "Uma corrente elétrica permanente mantida por uma diferença de potencial estático entre dois polos.",
          "Uma deformação permanente e irreversível da estrutura atômica dos materiais condutores."],
         "A",
         "A onda é uma perturbação que se propaga pelo espaço ou meio material transportando energia sem arrastar matéria consigo."),

        # 2
        ("Qual é a diferença fundamental entre ondas mecânicas e ondas eletromagnéticas quanto à necessidade de meio para propagação?",
         ["Ondas mecânicas exigem obrigatoriamente um meio material elástico para se propagarem, enquanto ondas eletromagnéticas viajam no vácuo.",
          "Ondas eletromagnéticas necessitam sempre de gases nobres atmosféricos, ao passo que ondas mecânicas viajam apenas no vácuo absoluto.",
          "Ondas mecânicas transportam matéria em alta velocidade, enquanto ondas eletromagnéticas são sempre estacionárias.",
          "Ambas dependem estritamente da presença de líquidos viscosos para transmitirem suas oscilações.",
          "Ondas mecânicas propagam-se com velocidade infinitamente superior à da luz no vácuo interestelar."],
         "A",
         "Ondas mecânicas (som, água) demandam meio material para oscilar; ondas eletromagnéticas propagam-se livremente no vácuo cósmico."),

        # 3
        ("No vácuo espacial absoluto, com que velocidade aproximada se propagam todas as radiações do espectro eletromagnético?",
         ["Aproximadamente 300.000 km/s (3 x 10^8 m/s).",
          "Cerca de 340 m/s, igual à velocidade de propagação do som no ar seco.",
          "Aproximadamente 1.500 km/h, velocidade próxima à da rotação da Terra no Equador.",
          "Cerca de 10.000 m/s, variando bruscamente conforme a cor da luz observada.",
          "Com velocidade nula, pois a ausência de ar impede o deslocamento dos fótons."],
         "A",
         "No vácuo, todas as ondas eletromagnéticas viajam à velocidade da luz c = 3 x 10^8 m/s (cerca de 300.000 km/s)."),

        # 4
        ("Como se denomina o ponto geométrico de máxima elevação positiva de uma onda periódica acima da linha média de equilíbrio?",
         ["Crista.",
          "Vale.",
          "Nodo de repouso.",
          "Comprimento fundamental.",
          "Fase nula."],
         "A",
         "Crista é o ponto de maior altitude ou elevação máxima na oscilação de uma onda."),

        # 5
        ("Ao analisar o traçado de uma oscilação mecânica senoidal transversal em um osciloscópio, que termo técnico nomeia a fossa ou depressão correspondente à menor cota vertical da onda?",
         ["Vale (ou depressão).",
          "Crista superior.",
          "Ponto nodal de repouso.",
          "Frequência harmônica fundamental.",
          "Vetor de Poynting."],
         "A",
         "O vale ou depressão representa a concavidade voltada para baixo, assinalando a posição de rebaixamento extremo no ciclo ondulatório."),

        # 6
        ("A distância física linear medida entre duas cristas consecutivas (ou entre dois vales consecutivos) de uma onda periódica recebe o nome de:",
         ["Comprimento de onda (lambda).",
          "Período de oscilação.",
          "Frequência de ressonância.",
          "Potência luminosa.",
          "Velocidade angular média."],
         "A",
         "O comprimento de onda (lambda) é a distância entre dois pontos idênticos sucessivos na mesma fase de oscilação."),

        # 7
        ("Qual grandeza física corresponde ao intervalo de tempo necessário para que um ciclo completo (uma oscilação inteira) de uma onda seja executado?",
         ["Período (T).",
          "Frequência de pulso.",
          "Comprimento linear.",
          "Elongação máxima.",
          "Índice de refração."],
         "A",
         "Período (T) é a duração temporal de uma oscilação completa, medido em segundos no Sistema Internacional."),

        # 8
        ("Qual unidade do Sistema Internacional de Unidades (SI) expressa a frequência de uma onda em número de oscilações por segundo?",
         ["Hertz (Hz).",
          "Joule (J).",
          "Newton (N).",
          "Pascal (Pa).",
          "Watt (W)."],
         "A",
         "O Hertz (Hz) equivale a um ciclo (ou oscilação) por segundo (1 s^-1)."),

        # 9
        ("De acordo com a equação fundamental da ondulatória (v = lambda * f), qual é a relação física entre a frequência e o comprimento de onda em um meio homogêneo?",
         ["São grandezas rigorosamente inversamente proporcionais: quanto maior a frequência, menor o comprimento de onda.",
          "São grandezas diretamente proporcionais: ao dobrar a frequência, dobra-se o comprimento da onda.",
          "São grandezas totalmente independentes que nunca se influenciam mutuamente.",
          "A frequência independe do meio, mas o comprimento de onda cresce exponencialmente com o calor.",
          "Ambas decrescem para zero quando a onda atinge sua velocidade de pico."],
         "A",
         "Como a velocidade no meio é constante, comprimento de onda e frequência guardam proporção inversa (lambda = v / f)."),

        # 10
        ("Qual região do espectro eletromagnético apresenta os maiores comprimentos de onda e as menores frequências de oscilação?",
         ["Ondas de rádio.",
          "Raios gama.",
          "Raios X.",
          "Radiação ultravioleta.",
          "Luz visível."],
         "A",
         "As ondas de rádio ocupam a faixa de menor frequência e maior comprimento de onda do espectro eletromagnético."),

        # 11
        ("Qual faixa do espectro eletromagnético é utilizada em redes celulares 4G e 5G, bem como em roteadores Wi-Fi e fones Bluetooth?",
         ["Micro-ondas.",
          "Raios gama.",
          "Luz visível violeta.",
          "Raios X duros.",
          "Ondas sísmicas."],
         "A",
         "As comunicações celulares modernas, Wi-Fi e Bluetooth utilizam frequências situadas na faixa das micro-ondas (centimétricas e milimétricas)."),

        # 12
        ("Qual radiação do espectro eletromagnético é emitida espontaneamente por corpos aquecidos sob a forma de calor e é empregada em controles remotos de televisores?",
         ["Radiação infravermelha.",
          "Raios X moles.",
          "Radiação ultravioleta C.",
          "Ondas de rádio quilométricas.",
          "Raios cósmicos."],
         "A",
         "O infravermelho é associado à emissão térmica e usado em controles remotos devido à sua modulação em semicondutores."),

        # 13
        ("Qual é o intervalo aproximado de comprimentos de onda no ar que constitui a luz visível percebida pelos olhos humanos normais?",
         ["Aproximadamente de 400 nm (luz violeta) a 700 nm (luz vermelha).",
          "De 1 metro a 100 metros de extensão.",
          "Abaixo de 0,001 nm no espectro atômico.",
          "De 10 km a 50 km na ionosfera terrestre.",
          "Exatamente de 10 nm a 20 nm no extremo ultravioleta."],
         "A",
         "A retina humana capta a estreita janela da luz visível situada entre cerca de 400 nm (violeta) e 700 nm (vermelho)."),

        # 14
        ("Dentre as cores clássicas do espectro da luz visível, qual possui a menor frequência e, consequentemente, o maior comprimento de onda?",
         ["Vermelho.",
          "Violeta.",
          "Azul.",
          "Verde.",
          "Amarelo."],
         "A",
         "A cor vermelha localiza-se no extremo de menor frequência (maior lambda, ~700 nm) da faixa visível."),

        # 15
        ("Qual cor da luz visível possui a maior frequência e transporta a maior quantidade de energia por fóton?",
         ["Violeta.",
          "Vermelho.",
          "Laranja.",
          "Verde.",
          "Amarelo."],
         "A",
         "A luz violeta situa-se no extremo de maior frequência (menor lambda, ~400 nm) do espectro visível, com maior energia quântica."),

        # 16
        ("Qual fração da radiação ultravioleta emitida pelo Sol é essencial para estimular a síntese endógena de vitamina D na pele humana, mas requer exposição solar moderada e responsável?",
         ["Radiação UV-B.",
          "Radiação infravermelha distante.",
          "Micro-ondas térmicas.",
          "Raios gama solares.",
          "Ondas curtas de rádio AM."],
         "A",
         "A fração UV-B da luz solar estimula a síntese cutânea de vitamina D nos seres humanos quando absorvida com moderação."),

        # 17
        ("Qual tipo de radiação eletromagnética com alto poder de penetração em tecidos moles é amplamente utilizado em clínicas e hospitais para obtenção de radiografias de ossos fraturados?",
         ["Raios X.",
          "Ondas de rádio FM.",
          "Micro-ondas domésticas.",
          "Radiação infravermelha térmica.",
          "Luz verde monocromática."],
         "A",
         "Os raios X atravessam tecidos moles mas são atenuados por estruturas ósseas densas de cálcio, gerando imagens radiográficas."),

        # 18
        ("Qual é a radiação eletromagnética mais energética e de menor comprimento de onda de todo o espectro eletromagnético, emitida em reações nucleares e utilizada em tratamentos radioterápicos contra o câncer?",
         ["Raios gama.",
          "Ondas de rádio AM.",
          "Radiação infravermelha.",
          "Micro-ondas de radar.",
          "Luz amarela de sódio."],
         "A",
         "Os raios gama possuem frequências extraordinariamente elevadas e comprimentos atômicos, transportando altíssima energia penetrante."),

        # 19
        ("Por que uma pessoa dentro de uma nave espacial no vácuo cósmico não consegue ouvir o som de uma explosão astronômica externa?",
         ["Porque o som é uma onda mecânica e necessita imperativamente de matéria para se propagar, sendo incapaz de viajar no vácuo.",
          "Porque a luz da explosão destrói instantaneamente o tímpano de qualquer astronauta.",
          "Porque o campo gravitacional do espaço converte o som em feixes de radiação infravermelha.",
          "Porque a baixa temperatura do espaço congela as ondas sonoras transformando-as em cristais.",
          "Porque o som viaja no vácuo a velocidades infinitas que o cérebro humano não processa."],
         "A",
         "O som é onda mecânica longitudinal: sem partículas materiais para vibrarem e colidirem, nenhuma onda sonora pode propagar-se no vácuo."),

        # 20
        ("Qual componente eletrônico presente no interior dos fornos micro-ondas residenciais é responsável por gerar as ondas eletromagnéticas que aquecem os alimentos?",
         ["Magnetron.",
          "Termopar de mercúrio.",
          "Prisma dispersivo de quartzo.",
          "LED emissor de infravermelho.",
          "Tubo catódico fosforescente."],
         "A",
         "O magnetron é a válvula eletrônica que transforma eletricidade em micro-ondas na frequência padrão de 2,45 GHz.")
    ]

    questoes_intermediarias = [
        # 21
        ("Uma emissora comunitária transmite seu sinal de rádio FM na frequência de 100 MHz (100 x 10^6 Hz). Sabendo que a velocidade de propagação das ondas eletromagnéticas no ar é de 300.000 km/s (3 x 10^8 m/s), qual é o comprimento de onda desse sinal de rádio?",
         ["3,0 metros.",
          "0,3 metros.",
          "30 metros.",
          "300 metros.",
          "0,03 metros."],
         "A",
         "Aplicando lambda = c / f = (3 x 10^8 m/s) / (1 x 10^8 Hz) = 3,0 metros por oscilação completa."),

        # 22
        ("Como o forno micro-ondas residencial consegue aquecer um pedaço de alimento de maneira tão rápida e uniforme em comparação a um forno elétrico tradicional?",
         ["O campo elétrico oscilante das micro-ondas gira rapidamente os dipolos das moléculas de água dos alimentos, gerando calor por fricção molecular.",
          "As ondas aquecem o ar interno da câmara metálica até que ele atinja temperaturas de incandescência radiante.",
          "O magnetron dispara partículas alfa pesadas que colidem com os núcleos atômicos gerando reações de fusão.",
          "As micro-ondas reagem exclusivamente com os minerais de ferro gerando centelhas elétricas microscópicas.",
          "O aparelho emite chamas de radiação infravermelha concentrada que queimam a camada superficial da comida."],
         "A",
         "O campo elétrico da micro-onda (2,45 GHz) interage com o dipolo elétrico permanente da água, gerando atrito e calor intermolecular rápido."),

        # 23
        ("Ao comparar uma onda de rádio de frequência f1 = 1 MHz com um feixe de raios X de frequência f2 = 1 x 10^18 Hz no vácuo espacial, qual afirmação sobre suas velocidades de propagação e energias quânticas é fisicamente correta?",
         ["Ambas viajam rigorosamente com a mesma velocidade (c = 3 x 10^8 m/s), porém o feixe de raios X transporta uma energia por fóton enormemente superior.",
          "Os raios X viajam um bilhão de vezes mais rápido que a onda de rádio devido à sua alta frequência.",
          "A onda de rádio é muito mais veloz por possuir um comprimento de onda muito mais extenso no vácuo.",
          "A velocidade do raio X é nula no vácuo por se comportar exclusivamente como partícula de massa pesada.",
          "Ambas possuem exatamente a mesma energia por fóton, variando apenas a amplitude espacial."],
         "A",
         "No vácuo, todas as ondas eletromagnéticas possuem a mesma velocidade c; porém a energia do fóton é proporcional à frequência (E = h*f)."),

        # 24
        ("Por que ao apontar o controle remoto da televisão para a lente da câmera fotográfica de um celular e apertar um botão, a tela do celular exibe um ponto luminoso piscando que não é visível a olho nu?",
         ["O sensor digital de imagem de silício (CCD/CMOS) da câmera é sensível à faixa do infravermelho próximo emitida pelo LED do controle e a converte em luz visível na tela.",
          "A bateria do telefone móvel emite campos magnéticos que ionizam o plástico transparente do controle remoto.",
          "O aplicativo da câmera executa um algoritmo gráfico artificial que projeta uma animação computadorizada sobre o botão.",
          "A tela do celular reflete o calor das mãos do usuário como se fosse um espelho térmico de alta definição.",
          "O vidro do controle remoto filtra a luz branca ambiente concentrando fótons na lente de cristal do aparelho."],
         "A",
         "Sensores digitais de câmeras detectam comprimentos de onda de infravermelho próximo e os traduzem em píxeis iluminados na tela visível."),

        # 25
        ("Uma onda periódica senoidal propaga-se ao longo de uma corda tensa com frequência constante de 50 Hz. Se o comprimento de onda medido experimentalmente for de 0,4 metros, com qual velocidade linear essa perturbação mecânica viaja ao longo da corda?",
         ["20 m/s.",
          "125 m/s.",
          "2 m/s.",
          "200 m/s.",
          "8 m/s."],
         "A",
         "Pela equação fundamental: v = lambda * f = 0,4 m * 50 Hz = 20 m/s."),

        # 26
        ("A camada de ozônio (O3), situada na estratosfera terrestre a dezenas de quilômetros de altitude, desempenha uma função biológica vital para a vida no planeta ao:",
         ["Absorver a fração mais letal e energética da radiação ultravioleta emitida pelo Sol (UV-C e a maior parte do UV-B).",
          "Reter o calor térmico dos raios gama para impedir que a temperatura dos oceanos congele.",
          "Bloquear a passagem de todas as ondas de rádio cósmicas vindas de galáxias distantes.",
          "Refletir integralmente a luz visível do meio-dia para evitar a evaporação dos rios continentais.",
          "Converter micro-ondas solares em átomos de oxigênio molecular respirável na troposfera."],
         "A",
         "O ozônio estratosférico absorve intensamente radiações ultravioletas de alta energia (especialmente UV-C e fração do UV-B), protegendo o DNA biológico."),

        # 27
        ("Por que alimentos aquecidos no forno micro-ondas doméstico não se tornam 'radioativos' nem representam perigo de contaminação nuclear após o desligamento do aparelho?",
         ["Porque as micro-ondas são radiações não ionizantes que apenas transferem energia cinética térmica às moléculas de água e cessam imediatamente com o corte da corrente elétrica.",
          "Porque os recipientes de vidro blindam e aprisionam os núcleos de urânio enriquecido no fundo do prato giratório.",
          "Porque o prato giratório do eletrodoméstico desintegra os nêutrons através da força centrífuga motora.",
          "Porque a porta metálica do aparelho contém um escudo magnético que reabsorve todos os elétrons residuais.",
          "Porque as gorduras dos alimentos neutralizam a radioatividade emitindo fótons verdes de proteção celular."],
         "A",
         "Micro-ondas operam por aquecimento térmico não ionizante; não alteram núcleos atômicos e desaparecem instantaneamente ao desligar a válvula."),

        # 28
        ("Qual fenômeno ondulatório explica a capacidade notável de ondas de rádio de baixa frequência de contornarem montanhas, prédios e outros obstáculos físicos ao longo do relevo terrestre?",
         ["Difração.",
          "Polarização linear.",
          "Efeito fotoelétrico reversível.",
          "Ressonância molecular forçada.",
          "Interferência puramente destrutiva."],
         "A",
         "A difração é a propriedade física que permite a uma onda contornar obstáculos quando suas dimensões são da ordem do comprimento de onda."),

        # 29
        ("A tecnologia de telecomunicações móveis 5G utiliza frequências eletromagnéticas significativamente mais altas (na faixa de vários Gigahertz) que as redes 3G e 4G tradicionais. Qual consequência física direta decorre desse aumento na frequência de operação?",
         ["Menor comprimento de onda, o que reduz o alcance territorial de cada antena e exige maior densidade de estações transmissoras na cidade.",
          "Aumento exponencial na velocidade de propagação do sinal, que passa a superar a velocidade da luz.",
          "Impossibilidade absoluta de o sinal eletromagnético atravessar o ar atmosférico úmido em dias chuvosos.",
          "Transformação imediata das ondas de celular em radiação gama ionizante letal aos usuários.",
          "Eliminação de qualquer consumo de energia elétrica nas torres de transmissão celular."],
         "A",
         "Maior frequência implica menor comprimento de onda (lambda = c/f), diminuindo o poder de difração e penetração e exigindo antenas mais próximas."),

        # 30
        ("Em exames médicos de radiografia convencional, os ossos humanos aparecem em tons claros (esbranquiçados) na chapa fotográfica, enquanto os músculos e tecidos adiposos surgem em tons escuros. Essa diferenciação de imagem ocorre porque:",
         ["Os ossos são ricos em cálcio (elemento de maior número atômico), absorvendo e atenuando mais fortemente os raios X que os tecidos moles ricos em água e carbono.",
          "Os ossos emitem raios X espontâneos que clareiam diretamente o filme fotográfico por fosforescência.",
          "Os músculos refletem todos os raios X de volta para a fonte emissora como se fossem espelhos perfeitos.",
          "O cálcio dos ossos atrai elétrons estáticos que queimam o plástico da película radiográfica.",
          "O colágeno dos tendões acelera os raios X fazendo com que eles atravessem sem deixar vestígios visíveis."],
         "A",
         "Elementos de maior densidade e número atômico (como o cálcio dos ossos) absorvem mais raios X, projetando uma sombra clara no filme radiográfico."),

        # 31
        ("Uma boia de sinalização marítima oscila verticalmente na superfície do oceano com a passagem de ondas regulares. Ela sobe até o topo de uma crista e desce até o fundo do vale completando 12 ciclos inteiros a cada minuto. Qual é o período (T) e a frequência (f) dessas ondas oceânicas?",
         ["T = 5 segundos e f = 0,2 Hz.",
          "T = 12 segundos e f = 12 Hz.",
          "T = 0,2 segundos e f = 5 Hz.",
          "T = 60 segundos e f = 12 Hz.",
          "T = 1 segundo e f = 60 Hz."],
         "A",
         "Frequência f = 12 ciclos / 60 s = 0,2 Hz. Período T = 1 / f = 1 / 0,2 = 5 segundos por oscilação."),

        # 32
        ("Qual é o fundamento físico do funcionamento dos termômetros digitais de testa sem contato, amplamente empregados para triagem de febre em aeroportos e hospitais?",
         ["Eles detectam e quantificam a intensidade da radiação infravermelha emitida naturalmente pela pele em função da agitação térmica corporal.",
          "Eles disparam um feixe de micro-ondas de alta potência que aquece a pele até uma temperatura padronizada.",
          "Eles captam o som ultrassônico gerado pela pulsação das artérias da fronte do paciente.",
          "Eles medem o fluxo de elétrons estáticos que saltam da pele do indivíduo até a carcaça do aparelho.",
          "Eles contam o número de fótons de luz ultravioleta refletidos pela epiderme humana ao meio-dia."],
         "A",
         "Qualquer corpo a temperatura finita emite radiação térmica na faixa do infravermelho proporcional à quarta potência de sua temperatura (Lei de Stefan-Boltzmann)."),

        # 33
        ("Diferentes faixas de radiação eletromagnética possuem aplicações biológicas distintas. Qual radiação é intencionalmente utilizada em cabines de esterilização hospitalar e estações de tratamento de água potável por sua potente ação bactericida e germicida?",
         ["Radiação ultravioleta (especialmente UV-C).",
          "Ondas de rádio AM de baixa potência.",
          "Luz visível amarela monocromática.",
          "Radiação infravermelha de onda longa.",
          "Micro-ondas de baixa densidade energética."],
         "A",
         "A radiação UV-C possui energia suficiente para danificar o DNA e RNA de bactérias e vírus, inativando microrganismos patogênicos."),

        # 34
        ("O que distingue uma onda transversal de uma onda longitudinal na física ondulatória geral?",
         ["Na onda transversal a oscilação ocorre perpendicularmente à direção de propagação, enquanto na longitudinal a oscilação é paralela à direção de avanço.",
          "Na onda transversal não há cristas nem vales, apenas zonas circulares homogêneas e estáticas.",
          "Na onda longitudinal a velocidade de propagação é sempre igual à velocidade da luz no vácuo espacial.",
          "Na onda transversal as partículas materiais são empurradas continuamente até o destino final sem retornar.",
          "Ambas são idênticas geometricamente, diferenciando-se apenas pelo meio material onde se iniciam."],
         "A",
         "Ondas transversais oscilam a 90° da direção do movimento (ex: ondas eletromagnéticas); ondas longitudinais oscilam na mesma direção de avanço (ex: som)."),

        # 35
        ("Por que a luz branca proveniente do Sol ou de lâmpadas incandescentes se decompõe em um arco-íris de cores ao atravessar um prisma triangular de vidro transparente?",
         ["Porque o índice de refração do vidro depende do comprimento de onda da luz, fazendo com que cada cor sofra um desvio angular diferente (dispersão cromática).",
          "Porque os átomos do vidro absorvem os elétrons da luz vermelha e sintetizam novos fótons violetas na saída.",
          "Porque o calor interno do prisma funde a luz branca separando suas moléculas químicas originais.",
          "Porque a luz perde massa física ao entrar no vidro, reduzindo sua frequência a valores infinitesimais.",
          "Porque as arestas do prisma atuam como navalhas mecânicas que recortam os feixes de fótons."],
         "A",
         "A dispersão cromática no prisma ocorre porque a velocidade e o índice de refração no vidro variam com o comprimento de onda da luz."),

        # 36
        ("Ao realizar um exame de tomografia computadorizada (TC), o paciente é exposto a feixes giratórios de qual tipo de radiação ionizante para construir cortes anatômicos tridimensionais detalhados do corpo?",
         ["Raios X.",
          "Ondas sonoras ultrassônicas.",
          "Luz laser vermelha de hélio-neônio.",
          "Radiação infravermelha distante.",
          "Micro-ondas sintonizadas."],
         "A",
         "A tomografia computadorizada utiliza tubos emissores de raios X combinados a detectores computadorizados rotatórios em torno do paciente."),

        # 37
        ("Um sonar de navegação submarina emite pulsos mecânicos na água do mar (v = 1.500 m/s) com frequência de 30 kHz (30.000 Hz). Qual é o comprimento de onda dessas ondas sonoras marinhas?",
         ["0,05 metros (5 centímetros).",
          "5,0 metros.",
          "0,5 metros.",
          "20 metros.",
          "0,005 metros."],
         "A",
         "lambda = v / f = 1.500 m/s / 30.000 Hz = 0,05 m (5 cm)."),

        # 38
        ("Por que os médicos radiologistas e técnicos de radiologia utilizam aventais plumbíferos (revestidos de chumbo) e se posicionam atrás de biombos blindados durante os exames de raios X hospitalares?",
         ["Porque a exposição contínua e cumulativa aos raios X (radiação ionizante) danifica o material genético das células, elevando o risco de mutações e câncer.",
          "Porque o chumbo atrai os raios X transformando-os em calor confortável que aquece o operador.",
          "Porque os aparelhos de raios X emitem chamas de gases tóxicos que irritam o sistema respiratório.",
          "Porque o chumbo neutraliza os campos sonoros ensurdecedores gerados pelas válvulas de vácuo.",
          "Porque o avental serve exclusivamente para proteger o uniforme do operador contra manchas de revelador químico."],
         "A",
         "Raios X são radiações ionizantes que induzem quebras no DNA; a proteção radiológica com blindagem pesada atenua a dose cumulativa nos operadores."),

        # 39
        ("A radiação emitida por uma fonte de Cobalto-60 em uma unidade hospitalar de radioterapia consiste em raios gama. Essa radiação atua contra tumores malignos fundamentada em qual princípio biofísico?",
         ["A alta energia ionizante dos raios gama causa quebras irreversíveis nas fitas duplas do DNA das células tumorais, induzindo sua apoptose ou morte celular.",
          "Os raios gama congelam o citoplasma das células malignas transformando os ribossomos em gelo seco.",
          "Os fótons gama introduzem novos genes humanos saudáveis que restauram o funcionamento celular normal.",
          "A radiação eleva a temperatura de todo o corpo do paciente para destruir bactérias oportunistas.",
          "Os raios gama dissolvem os lipídios da membrana plasmática por saponificação alcalina imediata."],
         "A",
         "A radioterapia ionizante danifica o genoma de células em rápida proliferação, impedindo a divisão tumoral e induzindo morte por apoptose."),

        # 40
        ("Qual é o motivo físico pelo qual o céu terrestre se apresenta predominantemente azul durante um dia límpido de sol a pino?",
         ["Ocorre o Espalhamento de Rayleigh: as moléculas da atmosfera terrestre espalham muito mais eficientemente as ondas de menor comprimento de onda (como o azul e o violeta) do que as de maior comprimento.",
          "O oxigênio e o nitrogênio atmosférico são gases de coloração azulada natural quando expostos à luz branca.",
          "A água dos oceanos evapora e colore o ar atmosférico com pigmentos minerais de sais marinhos dissolvidos.",
          "A camada de ozônio atua como um vitral azul que filtra seletivamente todas as outras cores solares.",
          "A poeira cósmica interestelar deposita uma fina camada de cristais metálicos na alta estratosfera."],
         "A",
         "O espalhamento de Rayleigh é inversamente proporcional à quarta potência do comprimento de onda (1/lambda^4), dispersando muito mais a luz azul pelo céu.")
    ]

    questoes_dificeis = [
        # 41
        ("Um satélite meteorológico em órbita geoestacionária terrestre sintoniza sensores térmicos para monitorar queimadas e temperaturas continentais utilizando a faixa do infravermelho médio no comprimento de onda exato de lambda = 10 micrômetros (10 x 10^-6 metros). Considerando a velocidade da luz no vácuo como c = 3 x 10^8 m/s e a Constante de Planck como h = 6,63 x 10^-34 J.s, qual é a frequência dessa radiação e a energia individual transportada por cada um de seus fótons?",
         ["Frequência f = 3 x 10^13 Hz; Energia por fóton E = 1,989 x 10^-20 Joules.",
          "Frequência f = 3 x 10^10 Hz; Energia por fóton E = 6,63 x 10^-24 Joules.",
          "Frequência f = 3 x 10^15 Hz; Energia por fóton E = 1,989 x 10^-18 Joules.",
          "Frequência f = 3 x 10^8 Hz; Energia por fóton E = 4,5 x 10^-21 Joules.",
          "Frequência f = 1 x 10^12 Hz; Energia por fóton E = 3,3 x 10^-22 Joules."],
         "A",
         "Calcular a frequência da radiação aplicando a relação c = lambda * f: f = c / lambda = (3 x 10^8 m/s) / (10 x 10^-6 m) = 3 x 10^13 Hz.",
         "Determinar a energia quântica do fóton usando a equação de Planck-Einstein E = h * f: E = 6,63 x 10^-34 J.s * 3 x 10^13 s^-1 = 1,989 x 10^-20 J."),

        # 42
        ("Em um tubo emissor de raios X médico, elétrons são acelerados por uma diferença de potencial elétrico entre o cátodo e o ânodo metálico de tungstênio. Sabendo que os raios X mais penetrantes gerados possuem frequência de f = 6 x 10^18 Hz e considerando c = 3 x 10^8 m/s, qual é o comprimento de onda correspondente desses fótons e qual a espessura comparativa em relação ao raio atômico clássico típico (~0,1 nanômetros)?",
         ["Comprimento de onda lambda = 0,05 nanômetros (5 x 10^-11 m), que é menor que a ordem de grandeza do raio de um átomo médio (~0,1 nm).",
          "Comprimento de onda lambda = 50 nanômetros, correspondendo a quinhentas vezes o diâmetro atômico.",
          "Comprimento de onda lambda = 0,5 micrômetros, igual ao comprimento de onda da luz visível verde.",
          "Comprimento de onda lambda = 5 milímetros, comparável à espessura de uma moeda de metal.",
          "Comprimento de onda lambda = 2 metros, típico de transmissões de telecomunicações de rádio FM."],
         "A",
         "Calcular o comprimento de onda aplicando a equação fundamental da luz: lambda = c / f = (3 x 10^8 m/s) / (6 x 10^18 Hz) = 0,5 x 10^-10 m = 5 x 10^-11 m (0,05 nm).",
         "Comparar com a escala atômica de matéria: como o raio atômico clássico é de cerca de 0,1 nm (10^-10 m), o comprimento de onda do feixe de raios X (0,05 nm) é da mesma ordem e até menor que os próprios átomos, o que explica sua incrível capacidade de difração e penetração nos espaçamentos interatômicos da matéria biológica."),

        # 43
        ("Uma estação de comunicação no solo estabelece conexão com a sonda espacial Voyager 1 localizada no espaço interestelar a uma distância de aproximadamente 24 bilhões de quilômetros (24 x 10^9 km) da Terra. Utilizando sinais de rádio na velocidade de c = 300.000 km/s, quanto tempo um comando emitido pelos engenheiros terrestres levará para alcançar a antena receptora da espaçonave?",
         ["Exatamente 80.000 segundos, equivalendo a aproximadamente 22 horas e 13 minutos de viagem contínua do sinal no vácuo.",
          "Aproximadamente 8 minutos e 20 segundos, o mesmo tempo que a luz do Sol gasta para atingir a Terra.",
          "Cerca de 24 horas exatas por compensação orbital planetária.",
          "Apenas 80 segundos, em razão de os sinais eletromagnéticos operarem sob física de tunelamento quântico.",
          "Exatamente 12 dias contínuos de transmissão contínua sem interrupções."],
         "A",
         "Converter as grandezas e aplicar a cinemática da propagação eletromagnética: distância d = 24 x 10^9 km e velocidade c = 3 x 10^5 km/s. O intervalo de tempo é delta_t = d / c = (24 x 10^9 km) / (3 x 10^5 km/s) = 8 x 10^4 s = 80.000 segundos.",
         "Converter os segundos em horas e minutos para interpretação contextual: 80.000 s / 3.600 s/h = 22,22 horas. A fração 0,22 h * 60 min/h dá aproximadamente 13 minutos. Logo, o sinal viaja durante 22 horas e 13 minutos no vácuo interestelar."),

        # 44
        ("A Radiação Cósmica de Fundo em Micro-ondas (CMBR), descoberta por Arno Penzias e Robert Wilson em 1965, é o eco térmico fóssil remanescente do início do Universo. Ela apresenta um espectro de corpo negro quase perfeito com temperatura média de 2,7 Kelvin, tendo pico de emissão em uma frequência de aproximadamente 160 GHz (160 x 10^9 Hz). Qual é o comprimento de onda característico desse pico no vácuo (c = 3 x 10^8 m/s)?",
         ["Aproximadamente 1,875 milímetros (1,875 x 10^-3 m).",
          "Aproximadamente 1,875 metros.",
          "Aproximadamente 18,75 micrômetros.",
          "Aproximadamente 0,1875 nanômetros.",
          "Exatamente 187,5 centímetros."],
         "A",
         "Identificar os parâmetros físicos do sinal fóssil: velocidade c = 3 x 10^8 m/s e frequência de pico f = 160 x 10^9 Hz.",
         "Calcular o comprimento de onda: lambda = c / f = (3 x 10^8 m/s) / (160 x 10^9 Hz) = 3 / (160 x 10) = 3 / 1.600 = 0,001875 m = 1,875 mm. Trata-se de radiação na fronteira milimétrica entre micro-ondas e infravermelho longuíssimo."),

        # 45
        ("Um técnico em radioterapia opera um acelerador linear que emite feixes de raios gama para tratamento oncológico com dose absorvida controlada. A respeito das radiações ionizantes (raios X e raios gama) em comparação com as não ionizantes (rádio, micro-ondas e infravermelho), é biofisicamente correto asseverar:",
         ["Radiações ionizantes possuem fótons com energia superior ao potencial de ionização dos átomos celulares, arrancando elétrons e criando radicais livres que quebram o DNA, ao passo que radiações não ionizantes apenas induzem agitação térmica ou oscilações moleculares sem quebra química direta.",
          "Radiações não ionizantes são radioativas e contaminam os órgãos humanos por décadas, enquanto radiações ionizantes são puramente inofensivas à saúde biológica.",
          "Ambas geram exatamente a mesma quebra de cromossomos por possuírem frequências quânticas equivalentes.",
          "Radiações ionizantes não viajam no vácuo hospitalar porque são constituídas exclusivamente por feixes de nêutrons pesados.",
          "A energia de uma radiação independe de sua frequência, sendo determinada apenas pela área corporal iluminada."],
         "A",
         "Definir o limiar biofísico de ionização: fótons cuja energia E = hf excede a energia de ligação de elétrons orbitais atômicos (~10 a 12 eV, como no UV distante, raios X e raios gama) são capazes de ejetar elétrons dos átomos da matéria orgânica.",
         "Contrastar os efeitos celulares: a ejeção de elétrons causa quebra de ligações covalentes em moléculas de água e DNA (estresse oxidativo e mutações genéticas). Já radiações não ionizantes (rádio, micro-ondas, infravermelho) possuem energias de fótons muito pequenas para ionizar matéria, transferindo calor por rotação ou vibração molecular macroscópica."),

        # 46
        ("Uma estação de radar militar de vigilância aérea emite um pulso eletromagnético na frequência de 3 GHz (3 x 10^9 Hz) em direção a uma aeronave desconhecida. O sinal reflete na fuselagem do avião e o eco retorna à antena receptora do radar exatamente 100 microssegundos (100 x 10^-6 segundos) após a emissão. Sabendo que c = 300.000 km/s, qual é a distância exata em linha reta entre o radar e a aeronave?",
         ["15 quilômetros.",
          "30 quilômetros.",
          "3 quilômetros.",
          "150 quilômetros.",
          "7,5 quilômetros."],
         "A",
         "Analisar o trajeto de ida e volta do pulso de radar: o tempo total medido (100 microssegundos = 10^-4 s) corresponde à viagem do pulso da antena até o alvo e ao retorno do eco até a antena. O tempo de ida é t_ida = delta_t / 2 = 50 microssegundos = 50 x 10^-6 s.",
         "Calcular a distância escalar da aeronave: d = c * t_ida = 300.000 km/s * (50 x 10^-6 s) = 3 x 10^5 km/s * 5 x 10^-5 s = 15 km."),

        # 47
        ("A constante de Planck tem valor h = 6,63 x 10^-34 J.s e a velocidade da luz no vácuo é c = 3 x 10^8 m/s. Se uma lâmpada hospitalar de esterilização ultravioleta emite luz monocromática germicida de comprimento de onda lambda = 254 nanômetros (254 x 10^-9 m), qual é o valor aproximado da energia quântica transportada por um único fóton emitido por essa lâmpada?",
         ["Aproximadamente 7,83 x 10^-19 Joules.",
          "Aproximadamente 7,83 x 10^-16 Joules.",
          "Aproximadamente 1,68 x 10^-21 Joules.",
          "Aproximadamente 5,20 x 10^-18 Joules.",
          "Aproximadamente 9,45 x 10^-22 Joules."],
         "A",
         "Combinar a equação da onda com a equação de Planck-Einstein: E = h * f = h * (c / lambda).",
         "Substituir os valores no SI: E = (6,63 x 10^-34 J.s * 3 x 10^8 m/s) / (254 x 10^-9 m) = (1,989 x 10^-25) / (254 x 10^-9) = 0,0078307 x 10^-16 J = 7,83 x 10^-19 Joules por fóton."),

        # 48
        ("Considere um experimento clássico de interferência de ondas luminosas (Experiência da Dupla Fenda de Young). Ao incidir um feixe de luz monocromática sobre duas fendas microscópicas muito próximas, projeta-se em um anteparo distante um padrão característico de franjas claras e escuras alternadas. A formação dessas franjas comprova irrefutavelmente:",
         ["A natureza ondulatória da luz, onde franjas claras resultam de interferência construtiva (cristas coincidindo) e franjas escuras decorrem de interferência destrutiva (cristas encontrando vales).",
          "Que os fótons colidem mecanicamente e explodem ao passar pelas fendas estreitas.",
          "A polarização magnética estática permanente dos vidros do laboratório.",
          "Que a luz só viaja em linha reta quando o meio for perfeitamente opaco.",
          "A presença de cargas elétricas positivas dispersas na fenda que atraem a gravidade."],
         "A",
         "Identificar a causa física do experimento de Thomas Young (1801): a difração da onda em cada uma das duas fendas cria duas novas fontes pontuais coerentes que se propagam e se sobrepõem no espaço adiante.",
         "Explicar a origem dos padrões de luminosidade: nos pontos do anteparo em que a diferença de caminho óptico entre as ondas for múltiplo inteiro do comprimento de onda, as cristas se somam em fase (interferência construtiva, franjas claras); onde as ondas chegam em oposição de fase, cancelam-se mutuamente (interferência destrutiva, franjas escuras), provando o comportamento ondulatório da luz."),

        # 49
        ("Ao transitar do ar atmosférico para o interior de um bloco maciço de vidro óptico especial (cujo índice de refração absoluto é n = 1,5), um feixe de luz amarela monocromática de frequência f = 5 x 10^14 Hz sofre refração. Sabendo que c = 3 x 10^8 m/s, qual será a nova velocidade de propagação (v) da luz dentro do vidro e o que ocorre com sua frequência e seu comprimento de onda nesse novo meio?",
         ["A velocidade no vidro cai para v = 2 x 10^8 m/s; a frequência permanece constante em 5 x 10^14 Hz e o comprimento de onda é encurtado para 400 nm.",
          "A velocidade sobe para v = 4,5 x 10^8 m/s; a frequência dobra e o comprimento de onda quadruplica.",
          "A velocidade permanece c = 3 x 10^8 m/s; a frequência diminui pela metade e o comprimento de onda permanece fixo.",
          "A velocidade cai a zero absoluto; a luz transforma-se em calor estático dentro do vidro.",
          "A velocidade no vidro se torna indefinida porque a refração anula a propagação de ondas eletromagnéticas."],
         "A",
         "Calcular a velocidade refratada: pela lei da refração, v = c / n = (3 x 10^8 m/s) / 1,5 = 2 x 10^8 m/s.",
         "Analisar o comportamento das propriedades ondulatórias na fronteira: a frequência de uma onda é determinada exclusivamente pela fonte emissora e jamais se altera ao mudar de meio material (f = 5 x 10^14 Hz). Como v = lambda * f, o comprimento de onda no vidro deve diminuir: lambda_vidro = v / f = (2 x 10^8 m/s) / (5 x 10^14 s^-1) = 0,4 x 10^-6 m = 400 nm."),

        # 50
        ("Em um exame diagnóstico por Ressonância Magnética Nuclear (RMN), o corpo do paciente é submetido a um intenso campo magnético estático (de vários Teslas) e a pulsos de ondas eletromagnéticas sintonizadas. A radiação utilizada na RMN e a principal vantagem biofísica desse exame sobre a tomografia computadorizada e radiografias convencionais são:",
         ["Ondas de rádio, as quais são radiações não ionizantes que não oferecem risco de quebras cromossômicas no DNA biológico por absorção de fótons.",
          "Raios gama altamente focalizados, cuja dosagem esteriliza qualquer tecido necrosado sem toxicidade.",
          "Feixes intensos de micro-ondas térmicas, que evaporam tumores benignos sem incisão cirúrgica.",
          "Radiação ultravioleta dura, que permite contraste fluorescente natural dos ossos longos.",
          "Feixes de raios X colimados, cuja intensidade é triplicada por espelhos dielétricos."],
         "A",
         "Identificar a classe espectral da RMN: a Ressonância Magnética opera através da transição de spin dos núcleos de hidrogênio (prótons) de tecidos aquosos corporais sob excitação por pulsos de ondas de rádio (RF).",
         "Apontar a segurança biofísica: ao contrário da tomografia computadorizada e do raio X (que empregam radiação ionizante de alta frequência capaz de provocar mutações celulares cumulativas), a RMN emprega ondas de rádio não ionizantes, permitindo exames detalhados de tecidos moles sem toxicidade radiológica ionizante."),

        # 51
        ("O efeito Doppler é a aparente variação na frequência observada de uma onda devido ao movimento relativo entre a fonte emissora e o receptor. No caso da luz de galáxias distantes no Universo em expansão observada pelos astrônomos terrestres, verifica-se um sistemático desvio para frequências menores (maiores comprimentos de onda). Esse fenômeno cosmológico é denominado e implica que:",
         ["Redshift (Desvio para o Vermelho), comprovando que as galáxias distantes estão se afastando rapidamente da Via Láctea.",
          "Blueshift (Desvio para o Azul), comprovando que o Universo está em contração gravitacional violenta em direção a um colapso.",
          "Reflexão Cósmica Interna, demonstrando que as estrelas são feitas de gases transparentes estacionários.",
          "Dispersão de Huygens, revelando que a luz perde energia mecânica ao colidir com o vácuo quântico.",
          "Foco Aberrante, indicando que a velocidade da luz varia de acordo com a constelação astronômica observada."],
         "A",
         "Compreender a aplicação do Efeito Doppler às ondas luminosas: quando uma fonte luminosa se afasta do observador, as frentes de onda se distendem, fazendo com que o comprimento de onda aparente aumente e a frequência diminua.",
         "Correlacionar com a astronomia extragaláctica: como a cor vermelha localiza-se no extremo de menor frequência da luz visível, o estiramento das linhas de absorção espectrais é chamado de Desvio para o Vermelho (Redshift), fundamento da Lei de Hubble-Lemaître da expansão do espaço cósmico."),

        # 52
        ("A velocidade de uma onda em uma corda homogênea esticada depende da força de tração exercida (F) e da densidade linear de massa da corda (mu = m/L), segundo a Fórmula de Taylor: v = sqrt(F / mu). Se um músico aumentar a força de tração em uma corda de violão em quatro vezes (4F) mantendo inalterados a densidade da corda e o comprimento vibrante, o que acontecerá com a velocidade de propagação e com a frequência fundamental do som emitido?",
         ["A velocidade de propagação na corda dobrará (2v) e a frequência fundamental do som também dobrará (2f), tornando a nota musical mais aguda.",
          "A velocidade quadruplicará (4v) e a frequência diminuirá pela metade (f/2), tornando o som mais grave.",
          "A velocidade permanecerá idêntica, mas a amplitude da onda diminuirá em quatro vezes.",
          "A velocidade e a frequência permanecerão perfeitamente invariáveis por conservação de energia.",
          "A corda deixará de emitir som por passar a oscilar exclusivamente no vácuo de repouso."],
         "A",
         "Aplicar a fórmula de Taylor para o aumento de tensão: v' = sqrt(4F / mu) = 2 * sqrt(F / mu) = 2v. A velocidade da onda na corda duplica.",
         "Correlacionar com a frequência fundamental da corda presa nas extremidades: f = v / (2L). Com o comprimento L constante, a frequência do som produzido é diretamente proporcional à velocidade: f' = v' / (2L) = 2v / (2L) = 2f. O tom do som fica mais alto (mais agudo)."),

        # 53
        ("Fibras ópticas modernas empregadas na transmissão intercontinental de internet de altíssima velocidade transportam dados através de pulsos de luz laser guiados no interior de núcleos de vidro ultrapuro. O princípio físico primordial que aprisiona a onda luminosa no núcleo da fibra impedindo que ela escape para o revestimento externo é:",
         ["A Reflexão Total Interna da luz, que ocorre quando o raio se propaga do meio mais refringente (núcleo) para o meio menos refringente (casca) com ângulo de incidência superior ao ângulo limite.",
          "A dispersão térmica de fótons que transforma a casca externa em uma liga metálica espelhada condutora.",
          "A atração gravitacional gerada pela alta densidade dos cabos submarinos estendidos no leito do oceano.",
          "A polarização circular de elétrons livres que viajam em velocidade superluminal no interior do vidro.",
          "A absorção fotoelétrica contínua que recarrega a energia do laser em intervalos de nanômetros."],
         "A",
         "Identificar as condições necessárias para o fenômeno da reflexão total: a luz deve estar viajando no meio de maior índice de refração (núcleo de sílica) em direção à fronteira com o meio de menor índice (casca de revestimento).",
         "Explicar a dinâmica da retenção luminosa: quando o feixe atinge a interface interna com ângulo de incidência estritamente maior que o ângulo crítico (ou ângulo limite), nenhuma fração da luz sofre refração para fora, sendo 100% refletida de volta para o núcleo em sucessivas reflexões ao longo de milhares de quilômetros."),

        # 54
        ("Considere uma lâmpada comum incandescente que consome 100 Watts de potência elétrica. Sabendo que apenas cerca de 5% dessa energia é efetivamente convertida em luz visível útil e os 95% restantes são degradados e emitidos sob a forma de radiação térmica, qual é a principal faixa do espectro eletromagnético em que essa lâmpada dissipa a imensa maioria de sua potência?",
         ["Radiação infravermelha.",
          "Raios X médicos.",
          "Ondas de rádio AM de longo alcance.",
          "Radiação ultravioleta profunda.",
          "Raios gama cósmicos."],
         "A",
         "Analisar o balanço energético da lâmpada de filamento de tungstênio: ao ser percorrido por corrente elétrica, o filamento atinge temperaturas de aproximadamente 2.500 °C a 3.000 K.",
         "Identificar a distribuição espectral de corpo negro aquecido: de acordo com a Lei do Deslocamento de Wien, a maior parte do espectro de emissão para corpos a essa temperatura recai na região do infravermelho próximo e médio (95%), sendo percebida macroscopicamente como calor térmico irradiado."),

        # 55
        ("Um técnico ambiental mede a atenuação da intensidade de um feixe de micro-ondas ao atravessar uma parede de alvenaria. Ele constata que a intensidade original I0 cai para um quarto de seu valor (I = I0 / 4) após cruzar a barreira. Sabendo que a intensidade de uma onda é proporcional ao quadrado de sua amplitude de campo elétrico (I proporcional a A^2), qual fração da amplitude original (A0) resta na onda após a passagem pela parede?",
         ["A metade da amplitude original (A = A0 / 2).",
          "Um quarto da amplitude original (A = A0 / 4).",
          "Um décimo sexto da amplitude original (A = A0 / 16).",
          "O dobro da amplitude original (A = 2 A0).",
          "A mesma amplitude original (A = A0), pois a intensidade não se relaciona com a amplitude."],
         "A",
         "Estabelecer a relação física quadrática entre intensidade e amplitude de uma onda eletromagnética: I / I0 = (A / A0)^2.",
         "Calcular a amplitude residual: se I / I0 = 1/4, então (A / A0)^2 = 1/4. Extraindo a raiz quadrada em ambos os lados, obtemos A / A0 = sqrt(1/4) = 1/2. Portanto, a amplitude resultante é exatamente a metade da amplitude inicial."),

        # 56
        ("Por que os astronautas que realizam caminhadas espaciais na Estação Espacial Internacional (ISS) utilizam visores de capacete banhados com uma finíssima película microscópica de ouro puro?",
         ["O ouro metálico possui elevada capacidade de refletir a intensa radiação infravermelha térmica do Sol e absorver radiação prejudicial, protegendo a visão e mantendo a estabilidade térmica craniana do astronauta.",
          "A película de ouro serve exclusivamente como item estético para identificação visual nas fotografias espaciais.",
          "O ouro atrai os raios cósmicos de alta energia convertendo-os em corrente contínua para abastecer o traje espacial.",
          "O revestimento de ouro impede que a luz visível atravesse o vidro, garantindo escuridão absoluta ao operador.",
          "O metal dourado reage quimicamente com os gases solares gerando oxigênio para a respiração de emergência."],
         "A",
         "Compreender a ótica dos materiais metálicos frente ao espectro térmico: no espaço fora da atmosfera protetora da Terra, a radiação solar incide com enorme intensidade de radiação infravermelha e ultravioleta.",
         "Explicar a função do filme de ouro: camadas delgadas de ouro exibem refletância extraordinária no espectro infravermelho (acima de 98%), impedindo o superaquecimento do capacete pelo calor radiante solar, ao mesmo tempo em que filtram o excesso de luz sem bloquear a visão do astronauta."),

        # 57
        ("Durante uma demonstração de ótica ondulatória com ondas eletromagnéticas, um feixe de luz não polarizada natural atravessa sucessivamente dois filtros polarizadores ideais. O primeiro filtro tem seu eixo de transmissão na vertical. O segundo filtro (analisador) tem seu eixo orientado a 90° em relação ao primeiro (eixo horizontal cruzado). Qual será a intensidade da luz que emergirá do segundo filtro?",
         ["Zero (escuridão total), pois o primeiro filtro permite apenas a passagem de ondas com campo elétrico oscilando na vertical, as quais são completamente bloqueadas pelo segundo filtro orientado a 90° (Lei de Malus).",
          "Exatamente a metade da intensidade da luz solar inicial.",
          "A intensidade original completa sem qualquer perda luminosa.",
          "O dobro da intensidade original por amplificação ressonante cruzada.",
          "Um quarto da intensidade original com inversão cromática para o infravermelho."],
         "A",
         "Compreender a natureza transversal da luz e o conceito de polarização: a luz comum é constituída por ondas com campos elétricos oscilando em todas as direções perpendiculares à propagação. O primeiro polarizador linear alinha e transmite apenas o componente vetorial paralelo ao seu eixo vertical (reduzindo a intensidade pela metade).",
         "Aplicar a Lei de Malus ao segundo polarizador cruzado: I = I_incidente * cos^2(theta). Como o ângulo entre os dois eixos de transmissão é theta = 90°, cos(90°) = 0, e cos^2(90°) = 0. Assim, a intensidade transmitida é rigorosamente zero (bloqueio total)."),

        # 58
        ("Uma estação transmissora sintonizada emite ondas de rádio polarizadas linearmente com potência de 50 kW. Um receptor situado a certa distância capta o sinal através de uma antena de dipolo. Para obter a máxima recepção possível de sinal e evitar perdas por desacoplamento de polarização, a antena receptora deve ser montada fisicamente:",
         ["Alinhada paralelamente à direção de oscilação do vetor campo elétrico da onda incidente.",
          "Posicionada rigorosamente a 90° da direção do campo elétrico incidente.",
          "Enrolada em formato de caracol submerso em água salgada.",
          "Apontada para o centro do planeta Terra com inclinação inversa.",
          "Disposta paralelamente ao vetor de propagação da onda eletromagnética."],
         "A",
         "Analisar o princípio de indução eletromagnética em antenas receptoras: a onda eletromagnética transporta um campo elétrico oscilante E que induz força eletromotriz e corrente elétrica oscilante nos elétrons livres do condutor metálico da antena.",
         "Concluir o alinhamento geométrico ideal: para que o campo elétrico exerça força máxima ao longo da extensão física da haste da antena (F = q * E), a antena deve estar perfeitamente paralela ao vetor do campo elétrico oscilante, garantindo recepção e rendimento ideais de sinal."),

        # 59
        ("O índice de refração do vidro crown para a luz vermelha é n_verm = 1,514, enquanto para a luz violeta é n_viol = 1,528. Considerando que um raio de luz branca incide do ar (n_ar = 1,000) sobre uma lâmina de vidro com ângulo de incidência de 30°, qual das duas cores sofrerá o maior desvio angular (ficará mais próxima da linha normal à superfície)?",
         ["A luz violeta, porque o vidro apresenta maior índice de refração para comprimentos de onda menores, resultando em menor ângulo de refração pela Lei de Snell.",
          "A luz vermelha, pois viaja com velocidade infinitamente menor que o violeta dentro do vidro.",
          "Ambas sofrem rigorosamente o mesmo desvio angular, pois o vidro não altera a trajetória de cores visíveis.",
          "Nenhuma das duas sofre refração, refletindo-se integralmente de volta para o ar circundante.",
          "A luz vermelha sofre reflexão total e a violeta é absorvida sem refratar."],
         "A",
         "Aplicar a Lei de Snell-Descartes da refração: n1 * sen(theta1) = n2 * sen(theta2) => sen(theta2) = (n_ar * sen(theta_incidente)) / n_vidro.",
         "Avaliar a dependência do desvio angular com o índice de refração: como o índice de refração do vidro para o violeta é superior (1,528 > 1,514), o termo sen(theta2) para o violeta será menor, resultando em um menor ângulo de refração em relação à normal. Logo, o raio violeta sofre maior aproximação da normal e maior desvio angular."),

        # 60
        ("Uma das mais importantes teorias da física moderna estabelece que a emissão de ondas eletromagnéticas por elétrons excitados em átomos ocorre quando um elétron decai de um nível energético superior (E2) para um nível energético inferior (E1), emitindo um fóton de frequência f tal que Delta_E = E2 - E1 = h * f (Postulado de Bohr). Se a diferença de energia entre dois níveis atômicos for de Delta_E = 3,0 eV (sabendo que 1 eV = 1,6 x 10^-19 Joules e h = 6,63 x 10^-34 J.s), em qual faixa do espectro eletromagnético situa-se o fóton emitido?",
         ["Luz visível (faixa do azul/violeta, com frequência em torno de 7,24 x 10^14 Hz).",
          "Ondas de rádio AM de longo alcance kilométrico.",
          "Raios gama de origem subnuclear extrema.",
          "Micro-ondas centimétricas de telefonia móvel.",
          "Infravermelho térmico distante."],
         "A",
         "Converter a energia quântica do fóton de elétron-volts para Joules no SI: Delta_E = 3,0 eV * 1,6 x 10^-19 J/eV = 4,8 x 10^-19 Joules.",
         "Calcular a frequência e classificar no espectro: f = Delta_E / h = (4,8 x 10^-19 J) / (6,63 x 10^-34 J.s) = 7,24 x 10^14 Hz. Na tabela espectral, a faixa de frequência entre 4,3 x 10^14 Hz e 7,5 x 10^14 Hz corresponde rigorosamente à Luz Visível (especificamente ao tom azul-violeta, com comprimento de onda de aproximadamente lambda = c / f = 414 nm).")
    ]

    # Construção do documento
    linhas = []
    linhas.append("---")
    linhas.append('série: "9º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Radiações e suas aplicações na saúde"')
    linhas.append("habilidades:")
    linhas.append('  - "EF09CI06"')
    linhas.append('ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-06-ondas-espectro-eletromagnetico/ebooks/ef09ci06.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "ondas eletromagnéticas"')
    linhas.append('  - "espectro eletromagnético"')
    linhas.append('  - "comprimento de onda"')
    linhas.append('  - "frequência e velocidade da luz"')
    linhas.append('  - "micro-ondas e infravermelho"')
    linhas.append('  - "raios X e raios gama"')
    linhas.append("fonte_bibliografica:")
    linhas.append('  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018."')
    linhas.append('  - "HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 2: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016."')
    linhas.append('  - "HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 4: Óptica e Física Moderna. 10. ed. Rio de Janeiro: LTC, 2016."')
    linhas.append('  - "HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015."')
    linhas.append('  - "TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros, Volume 2: Eletricidade e Magnetismo, Luz. 6. ed. Rio de Janeiro: LTC, 2019."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Ondas e o Espectro Eletromagnético\n")

    # BÁSICAS 1 a 20
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    letras = ["A", "B", "C", "D", "E"]
    for i, (enun, alts, gab, exp) in enumerate(questoes_basicas, 1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI06 | dificuldade: basico | objeto: Radiações e suas aplicações na saúde -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # INTERMEDIÁRIAS 21 a 40
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enun, alts, gab, exp) in enumerate(questoes_intermediarias, 21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI06 | dificuldade: intermediario | objeto: Radiações e suas aplicações na saúde -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # DIFÍCEIS 41 a 60
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enun, alts, gab, et1, et2) in enumerate(questoes_dificeis, 41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI06 | dificuldade: dificil | objeto: Radiações e suas aplicações na saúde -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> - **Etapa 1:** {et1}")
        linhas.append(">")
        linhas.append(f"> - **Etapa 2:** {et2}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC): Educação é a Base**. Versão final. Brasília: MEC/SEB, 2018.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física, Volume 2: Gravitação, Ondas e Termodinâmica**. 10. ed. Rio de Janeiro: LTC, 2016.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física, Volume 4: Óptica e Física Moderna**. 10. ed. Rio de Janeiro: LTC, 2016.")
    linhas.append("- HEWITT, Paul G. **Física Conceitual**. 12. ed. Porto Alegre: Bookman, 2015.")
    linhas.append("- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros, Volume 2: Eletricidade e Magnetismo, Luz**. 6. ed. Rio de Janeiro: LTC, 2019.\n")

    conteudo = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 06!")

if __name__ == "__main__":
    main()

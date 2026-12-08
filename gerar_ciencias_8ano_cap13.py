# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 8º Ano
Capítulo 13: Movimentos da Terra e Estações do Ano
Código BNCC: EF08CI13
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import os
import random
import re
import subprocess

questoes_basicas = [
    (
        "Qual é a causa astronômica primária responsável pela ocorrência das quatro estações do ano na Terra?",
        [
            "A inclinação do eixo de rotação da Terra (cerca de 23,5 graus) em relação ao plano de sua órbita combinada com o movimento de translação ao redor do Sol.",
            "A variação da distância entre a Terra e o Sol ao longo do ano, sendo verão quando a Terra está mais perto do Sol.",
            "A quantidade variável de calor emitida pelas erupções vulcânicas terrestres ao longo dos meses.",
            "A velocidade com que a Lua gira ao redor da Terra, gerando ventos quentes e frios.",
            "O aumento da queima de combustíveis fósseis pelas cidades durante o período de férias escolares."
        ],
        "A",
        "Causa das estações do ano: O eixo de rotação inclinado em ~23,5° faz com que os hemisférios Norte e Sul recebam radiação solar em ângulos diferentes e com durações de dia distintas ao longo da translação anual."
    ),
    (
        "Qual movimento planetário é responsável pela alternância regular entre os dias claros e as noites na Terra?",
        [
            "O movimento de rotação da Terra em torno de seu próprio eixo imaginário.",
            "O movimento de translação da Terra ao redor do Sol.",
            "A rotação da Lua ao redor de seu próprio centro.",
            "A precessão dos polos magnéticos da Terra.",
            "A órbita dos satélites de telecomunicações no espaço."
        ],
        "A",
        "Movimento de rotação: A rotação terrestre (de oeste para leste) expõe ciclicamente diferentes regiões da superfície ao Sol a cada aproximadamente 24 horas, gerando a sucessão de dias e noites."
    ),
    (
        "Quanto tempo a Terra leva, aproximadamente, para completar uma volta completa ao redor do Sol (movimento de translação)?",
        [
            "Aproximadamente 365 dias e 6 horas (um ano).",
            "Exatamente 24 horas (um dia).",
            "Cerca de 28 dias (um mês).",
            "Exatamente 100 dias.",
            "Cerca de 10 anos."
        ],
        "A",
        "Translação terrestre: O ano trópico dura cerca de 365 dias, 5 horas e 48 minutos; o acúmulo de cerca de 6 horas extras anuais é compensado pela criação do ano bissexto (com 366 dias) a cada 4 anos."
    ),
    (
        "O que caracteriza o momento astronômico do 'Equinócio'?",
        [
            "O momento em que os raios solares incidem perpendicularmente sobre a linha do Equador, fazendo com que o dia claro e a noite tenham praticamente a mesma duração (12 horas cada) em todo o planeta.",
            "O dia mais longo do ano no hemisfério onde ocorre o verão.",
            "A noite mais longa e fria do ano em ambos os polos terrestres.",
            "O momento em que a Terra atinge sua distância máxima absoluta em relação ao Sol.",
            "O instante em que o Sol é completamente eclipsado pela Lua cheia."
        ],
        "A",
        "Conceito de equinócio: Do latim aequinoctium ('noites iguais'); ocorre em março (outono no Sul / primavera no Norte) e setembro (primavera no Sul / outono no Norte), quando a linha de iluminação solar corta perpendicularmente os polos."
    ),
    (
        "O que caracteriza o momento astronômico do 'Solstício de Verão' no hemisfério Sul (que ocorre por volta de 21 de dezembro)?",
        [
            "O dia em que o hemisfério Sul atinge sua inclinação máxima em direção ao Sol, ocorrendo o dia claro mais longo e a noite mais curta do ano nesse hemisfério.",
            "O momento em que o Sol se apaga durante dez horas seguidas no Brasil.",
            "O dia em que a temperatura em todos os países da Terra fica exatamente igual a zero grau.",
            "A noite mais longa do ano com vinte e quatro horas de escuridão no Rio de Janeiro.",
            "O dia em que a Terra para de girar por alguns minutos ao meio-dia."
        ],
        "A",
        "Solstício de verão no hemisfério Sul: Ocorre quando o Sol atinge o zênite sobre o Trópico de Capricórnio (latitude 23°27' S), maximizando o fotoperíodo diurno e o aquecimento radiativo no hemisfério Sul."
    ),
    (
        "Por que os raios solares que incidem de maneira inclinada (oblíqua) aquecem a superfície terrestre MENOS do que os raios que incidem perpendicularmente (a 90 graus)?",
        [
            "Porque os raios inclinados espalham a mesma quantidade de energia luminosa por uma área de solo muito maior e atravessam uma camada mais espessa da atmosfera, que absorve e dispersa calor.",
            "Porque os raios inclinados perdem sua luz ao colidirem com os satélites de televisão.",
            "Porque a gravidade da Terra puxa os raios oblíquos em direção ao centro do planeta.",
            "Porque o oxigênio do ar queima os raios solares inclinados antes que toquem o solo.",
            "Porque os raios solares são resfriados pelo vento quando viajam na diagonal."
        ],
        "A",
        "Física do ângulo de incidência solar: O fluxo energético por unidade de área (irradiância) é proporcional ao cosseno do ângulo zenital; feixes perpendiculares concentram calor em área mínima, enquanto raios rasantes diluem a energia e sofrem maior atenuação atmosférica."
    ),
    (
        "Por que a hipótese de que 'o verão ocorre porque a Terra está mais próxima do Sol' é CIENTIFICAMENTE FALSA?",
        [
            "Porque quando é verão no hemisfério Sul (janeiro), a Terra está no periélio (ponto mais próximo do Sol), mas quando é verão no hemisfério Norte (julho), a Terra está no afélio (ponto mais distante do Sol), além de as estações serem simultaneamente opostas nos dois hemisférios.",
            "Porque o Sol se afasta da Via Láctea durante os meses de inverno de todos os planetas.",
            "Porque a distância da Terra ao Sol nunca muda nem um centímetro ao longo do tempo.",
            "Porque o calor do Sol só atinge a Lua e a Terra recebe apenas o reflexo lunar.",
            "Porque as estações do ano acontecem no mesmo mês em todos os países do mundo."
        ],
        "A",
        "Refutação empírica do mito da distância: A variação de distância Terra-Sol é de apenas ~3% (elipse quase circular); se a distância fosse determinante, os dois hemisférios teriam verão e inverno ao mesmo tempo, o que não ocorre na realidade observada."
    ),
    (
        "O que é o 'Sol da meia-noite' que ocorre nas regiões polares (acima dos Círculos Polares Ártico e Antártico)?",
        [
            "O fenômeno no qual o Sol não se põe abaixo do horizonte durante 24 horas consecutivas no auge do verão polar devido à inclinação contínua do polo em direção ao Sol.",
            "A iluminação da neve produzida por lanternas elétricas gigantes instaladas por cientistas.",
            "O reflexo da luz da Lua cheia sobre as geleiras que ilumina o céu como se fosse meio-dia.",
            "A queima de gases de metano que escapam do fundo dos oceanos congelados.",
            "Uma miragem óptica provocada pelo cansaço dos navegadores polares."
        ],
        "A",
        "Sol da meia-noite: Durante o solstício de verão, a calota polar permanece voltada diretamente para o cone de iluminação solar; a rotação diária ocorre sem cruzar a linha do terminador de sombra, mantendo o Sol visível 24 horas."
    ),
    (
        "Como se comportam as estações do ano nas regiões brasileiras muito próximas da linha do Equador (como Macapá e grande parte da Região Norte)?",
        [
            "Apresentam temperaturas médias elevadas e praticamente constantes o ano inteiro, com fotoperíodo estável e estações caracterizadas principalmente pela alternância entre período seco e chuvoso.",
            "Apresentam neve intensa durante seis meses seguidos no meio do ano.",
            "Têm quatro estações com variações térmicas idênticas às do sul da Europa e Canadá.",
            "Ficam na escuridão total durante os meses de junho e julho.",
            "Apresentam temperaturas negativas no verão e calor extremo no inverno."
        ],
        "A",
        "Climatologia equatorial brasileira: Na faixa equatorial, o ângulo zenital do Sol varia pouco ao longo do ano; não há distinção marcante de temperaturas entre as quatro estações, sendo a dinâmica climática ditada pelas precipitações (regime de chuvas)."
    ),
    (
        "Em qual data aproximada tem início o inverno no Hemisfério Sul (e simultaneamente o verão no Hemisfério Norte)?",
        [
            "Por volta de 20 ou 21 de junho (Solstício de Inverno no hemisfério Sul).",
            "Por volta de 21 de dezembro (Solstício de Verão no hemisfério Sul).",
            "Por volta de 20 de março (Equinócio de Outono no hemisfério Sul).",
            "Por volta de 22 de setembro (Equinócio de Primavera no hemisfério Sul).",
            "Exatamente no primeiro dia do mês de agosto em todos os anos."
        ],
        "A",
        "Início do inverno austral: Ocorre no solstício de junho, quando o hemisfério Sul atinge seu afastamento angular máximo em relação ao Sol, resultando no dia mais curto e na noite mais longa do ano."
    ),
    (
        "O que representa a 'obliquidade da eclíptica' na astronomia do Sistema Solar?",
        [
            "O ângulo de inclinação de aproximadamente 23,5 graus entre o plano do equador da Terra e o plano de sua órbita ao redor do Sol (eclíptica).",
            "A velocidade em quilômetros por hora com que a Terra se desloca no espaço.",
            "A profundidade dos oceanos mais profundos da Terra em relação ao nível do mar.",
            "O diâmetro linear da Terra medido do polo norte ao polo sul.",
            "A distância média entre a Terra e a órbita do planeta Marte."
        ],
        "A",
        "Obliquidade da eclíptica: É a inclinação axial da Terra (~23°27'), que permanece orientada na mesma direção no espaço ao longo de revoluções anuais, sendo o fator geométrico central das estações."
    ),
    (
        "O que é o 'fotoperíodo' e como ele se comporta durante o verão de uma região de latitude média ou alta?",
        [
            "É o número de horas diárias em que uma determinada localidade recebe luz solar direta, sendo consideravelmente maior no verão (dias longos e noites curtas).",
            "É o tempo que uma fotografia leva para ser revelada em um laboratório óptico.",
            "É a quantidade de chuva que cai em um metro quadrado de solo durante uma tempestade.",
            "É o período de cinco minutos em que as pessoas devem utilizar protetor solar.",
            "É a velocidade com que a luz solar viaja do vácuo espacial até a superfície dos mares."
        ],
        "A",
        "Fotoperíodo no verão: A inclinação do hemisfério em direção ao Sol faz com que o arco aparente percorrido pelo Sol no céu seja mais alto e extenso, proporcionando mais horas de insolação diária (ex: 14 a 16 horas de sol em latitudes subtropicais)."
    ),
    (
        "Se o eixo de rotação da Terra fosse estritamente perpendicular (90 graus) ao plano de sua órbita (inclinação zero grau), o que aconteceria com as estações do ano?",
        [
            "Não existiriam estações do ano; todos os dias teriam rigorosamente 12 horas de luz e 12 horas de noite em todo o planeta, com clima constante ao longo do ano em cada latitude.",
            "A Terra se transformaria em uma bola de fogo e a vida seria extinta em vinte minutos.",
            "Os quatro polos da Terra congelariam os oceanos inteiros até o fundo.",
            "O Sol nasceria no oeste e se poria no leste a cada duas horas.",
            "A Terra pararia de girar em torno do Sol e cairia em direção ao centro da galáxia."
        ],
        "A",
        "Consequência de inclinação axial nula: Sem inclinação, o plano equatorial coincidiria perpetuamente com a eclíptica; não haveria variação angular da incidência solar nem mudança de fotoperíodo, mantendo condições térmicas monótonas invariáveis ao longo dos meses."
    ),
    (
        "Qual é o significado astronômico do 'Trópico de Câncer' e do 'Trópico de Capricórnio'?",
        [
            "São os paralelos terrestres (situados a 23°27' Norte e Sul) que marcam os limites máximos na superfície da Terra onde o Sol pode ser visto exatamente a pino (no zênite / 90 graus) ao meio-dia.",
            "São linhas de montanhas construídas artificialmente para dividir os continentes do mundo.",
            "São rios subterrâneos por onde a água do mar circula para resfriar os vulcões.",
            "São áreas militares onde é proibido o trânsito de navios e aviões comerciais.",
            "São as únicas regiões do planeta onde ocorrem chuvas de meteoros brilhantes."
        ],
        "A",
        "Definição física dos Trópicos: Delimitam a zona intertropical; fora dessa faixa (ao norte do Trópico de Câncer ou ao sul do Trópico de Capricórnio), o Sol nunca atinge o zênite em nenhum dia do ano."
    ),
    (
        "Como a inclinação do eixo terrestre afeta a trajetória aparente do Sol no céu ao longo do ano para um observador no Brasil?",
        [
            "No verão, o Sol atinge altitudes aparentes muito mais elevadas no céu ao meio-dia e seu trajeto diário é mais longo; no inverno, o Sol passa mais baixo no horizonte e seu trajeto diário é mais curto.",
            "O Sol faz um trajeto perfeitamente idêntico no céu em todos os 365 dias do ano.",
            "No inverno o Sol nasce no oeste e no verão nasce no sul.",
            "No verão o Sol se apaga ao meio-dia e reaparece à meia-noite.",
            "A trajetória do Sol depende exclusivamente da fase em que a Lua se encontra."
        ],
        "A",
        "Variação sazonal da altura do Sol: O ponto de nascimento e ocaso desloca-se sazonalmente no horizonte; no verão o Sol culmina próximo ao zênite com sombras curtas ao meio-dia, enquanto no inverno culmina mais baixo com sombras longas."
    ),
    (
        "O que é o 'Periélio' e o 'Afélio' na órbita terrestre?",
        [
            "Periélio é o ponto da órbita elíptica em que a Terra está mais próxima do Sol (janeiro); Afélio é o ponto em que a Terra está mais distante do Sol (julho).",
            "Periélio é o centro do planeta Terra e Afélio é o topo da atmosfera gasosa.",
            "Periélio é o início da primavera e Afélio é o final do inverno em Macapá.",
            "Periélio é o momento do eclipse lunar e Afélio é o eclipse solar total.",
            "Periélio é o polo sul geográfico e Afélio é a linha imaginária do Equador."
        ],
        "A",
        "Afélio e periélio: No periélio (início de janeiro), a Terra dista ~147,1 milhões de km do Sol; no afélio (início de julho), dista ~152,1 milhões de km; essa sutil diferença de distância não governa as estações climáticas terrestres."
    ),
    (
        "Por que as regiões temperadas e polares experimentam quatro estações do ano muito mais bem definidas e contrastantes do que as regiões equatoriais?",
        [
            "Porque em latitudes mais elevadas a variação anual do ângulo de incidência solar e a diferença na duração do dia claro entre o verão e o inverno são muito mais pronunciadas.",
            "Porque as regiões polares estão localizadas em outro planeta fora do Sistema Solar.",
            "Porque a gravidade nas regiões equatoriais é dez vezes mais forte e impede a mudança climática.",
            "Porque a linha do Equador é aquecida por usinas nucleares instaladas no fundo do mar.",
            "Porque as nuvens do polo norte são feitas de rochas sólidas que barram o vento."
        ],
        "A",
        "Gradiente latitudinal de sazonalidade: Em altas latitudes, o ângulo solar oscila em até 47° entre os solstícios e a duração do dia varia de zero a 24 horas; no Equador a variação angular máxima é de apenas 23,5° e o fotoperíodo varia menos de 10 minutos."
    ),
    (
        "Em um globo terrestre utilizado em sala de aula, como o professor deve posicionar o eixo do modelo para representar corretamente a orientação da Terra no espaço?",
        [
            "Inclinado em aproximadamente 23,5 graus em relação à vertical do suporte e mantendo essa inclinação sempre apontada para a mesma direção durante a translação.",
            "Completamente deitado na horizontal sobre a mesa da sala de aula.",
            "Perfeitamente reto na vertical formando um ângulo de noventa graus com o chão.",
            "Girando para frente e para trás como um pêndulo de relógio de parede.",
            "Amarrado com cordas elásticas para que o eixo mude de direção a cada minuto."
        ],
        "A",
        "Orientação do modelo didático da Terra: Para simular com precisão a translação, o eixo do globo deve manter inclinação fixa de ~23,5° com paralelismo espacial constante (apontando sempre na mesma direção cardinal) ao percorrer a órbita ao redor da lâmpada (Sol)."
    ),
    (
        "Qual é a relação temporal entre as estações do ano no Hemisfério Sul e no Hemisfério Norte?",
        [
            "São sempre exatamente opostas e complementares: quando é verão no Sul, é inverno no Norte; quando é outono no Sul, é primavera no Norte.",
            "São rigorosamente idênticas: quando neva no Brasil, neva também nos Estados Unidos no mesmo dia.",
            "O Hemisfério Norte possui estações do ano, mas o Hemisfério Sul possui apenas o outono.",
            "O Hemisfério Sul muda de estação a cada dois dias e o Norte a cada vinte anos.",
            "As estações só existem no Hemisfério Sul durante os anos que terminam em número par."
        ],
        "A",
        "Oposição hemisférica sazonal: Como o eixo da Terra é contínuo, quando o hemisfério Sul está inclinado 'em direção' ao Sol, o hemisfério Norte está necessariamente inclinado 'para longe' do Sol, gerando estações defasadas em 6 meses."
    ),
    (
        "O que é o 'ano bissexto' e qual é a sua função no calendário civil moderno?",
        [
            "Um ano com 366 dias (com a inclusão do dia 29 de fevereiro) a cada 4 anos, criado para compensar a fração de cerca de 6 horas extras que a Terra leva além de 365 dias para completar a translação.",
            "Um ano em que as quatro estações duram exatamente dez minutos cada uma.",
            "Um ano em que a Lua não realiza nenhuma de suas quatro fases no céu.",
            "Um ano reservado exclusivamente para o descanso dos astronautas no espaço.",
            "Um ano em que a Terra viaja duas vezes mais rápido ao redor do Sol."
        ],
        "A",
        "Ajuste do calendário gregoriano: O ano trópico dura ~365,2422 dias; sem a inserção periódica de anos bissextos (4 x 0,25 dia = 1 dia inteiro a cada 4 anos, com correções nos séculos), as datas civis se desfasariam das estações astronômicas em cerca de 25 dias a cada século."
    )
]

questoes_intermediarias = [
    (
        "A Lei do Cosseno de Lambert descreve formalmente a densidade de fluxo radiativo incidente sobre uma superfície plana em função do ângulo solar. Se a irradiância solar direta for E_0 e o ângulo zenital do Sol for θ_z (ângulo entre os raios solares e a normal à superfície), qual expressão matemática quantifica a irradiância efetiva (E) recebida pelo solo?",
        [
            "E = E_0 * cos(θ_z), mostrando que quanto maior o ângulo zenital (raios mais inclinados e rasantes), menor é o fluxo térmico por metro quadrado.",
            "E = E_0 * tan(θ_z), indicando que raios paralelos ao chão fornecem calor infinito.",
            "E = E_0 / sen(θ_z), demonstrando que o Sol a pino resfria o solo instantaneamente.",
            "E = E_0 * (θ_z)², indicando que a energia cresce com a distância zenital ao quadrado.",
            "E = zero absoluto em qualquer valor de ângulo solar maior que zero grau."
        ],
        "A",
        "Lei de Lambert e ângulo zenital: A densidade de fluxo de energia solar incidente por unidade de área de solo diminui proporcionalmente a cos(θ_z); ao meio-dia no zênite (θ_z = 0°), cos(0°) = 1 (máxima irradiância); quando o Sol está a 30° do horizonte (θ_z = 60°), cos(60°) = 0,5 (o solo recebe apenas metade da energia por m²)."
    ),
    (
        "O 'Analema' é a figura geométrica em formato aproximado de '8' assimétrico traçada no céu quando registramos a posição aparente do Sol no mesmo horário civil ao longo de todos os dias de um ano completo. Quais são os dois fatores astronômicos combinados que produzem o formato do analema?",
        [
            "A inclinação de 23,5 graus do eixo de rotação terrestre (que gera a oscilação vertical norte-sul na declinação solar) combinada com a excentricidade da órbita da Terra (que faz a Terra acelerar e desacelerar conforme a Segunda Lei de Kepler, gerando a oscilação leste-oeste da Equação do Tempo).",
            "A atração gravitacional dos oceanos e a velocidade dos ventos na estratosfera.",
            "O movimento dos astronautas na Estação Espacial Internacional que refletem luz solar.",
            "As fases da Lua que puxam o Sol para a esquerda e para a direita semanalmente.",
            "A dilatação do vidro das câmeras fotográficas provocada pelo calor do verão."
        ],
        "A",
        "Gênese do Analema Solar: O eixo vertical (latitude solar) reflete a obliquidade de 23,5° (-23,5° a +23,5°); o eixo horizontal (Equação do Tempo) expressa a diferença entre o tempo solar aparente e o tempo médio uniforme, decorrente da órbita elíptica e da projeção da eclíptica no equador."
    ),
    (
        "A determinação precisa do momento dos solstícios e equinócios pode ser realizada com um instrumento astronômico clássico e milenar denominado 'Gnomon' (haste vertical perpendicular ao solo). Como varia o comprimento da sombra meridiana (ao meio-dia solar) projetada pelo gnomon ao longo das estações do ano em uma localidade do hemisfério Sul como São Paulo ou Curitiba?",
        [
            "A sombra meridiana atinge seu MENOR comprimento anual no Solstício de Verão (quando o Sol atinge sua altitude máxima no céu) e atinge seu MAIOR comprimento anual no Solstício de Inverno (quando o Sol atinge sua altitude mínima).",
            "A sombra tem exatamente o mesmo comprimento em todos os dias do ano sem nenhuma variação.",
            "A sombra desaparece completamente durante todo o inverno e fica com dez metros no verão.",
            "A sombra aponta para o sul no verão e para o leste no inverno durante o meio-dia.",
            "O gnomon não projeta nenhuma sombra se estiver exposto diretamente à luz solar."
        ],
        "A",
        "Variação anual da sombra do gnomon: No solstício de verão, a elevação solar meridiana h_max atinge seu ápice (sombra mais curta: L = h / tan θ); no solstício de inverno, a elevação solar atinge seu nadir sazonal (sombra mais longa projetada para o sul)."
    ),
    (
        "Considerando as estações no território brasileiro, a cidade de Macapá (AP) é cortada exatamente pela linha imaginária do Equador (latitude 0°). Em quais momentos do ano os habitantes de Macapá observam o fenômeno do 'meio-dia sem sombra' (quando o Sol atinge exatamente o zênite a 90 graus)?",
        [
            "Nos dias dos Equinócios de março e de setembro.",
            "Exclusivamente no dia 25 de dezembro durante o Natal.",
            "Apenas no dia do Solstício de Inverno em junho.",
            "Todos os dias do ano rigorosamente ao meio-dia.",
            "Nunca, pois o Sol nunca atinge o zênite na linha do Equador."
        ],
        "A",
        "Passagem zenital no Equador: Na latitude 0°, a declinação solar cruza o zênite duas vezes ao ano, exatamente nos equinócios de outono e primavera (março e setembro), quando objetos verticais não projetam sombra lateral ao meio-dia solar."
    ),
    (
        "Por que as regiões localizadas no interior de grandes massas continentais (como o centro-oeste da Ásia ou o centro da América do Norte) exibem variações de temperatura entre o verão e o inverno muito mais extremas do que regiões litorâneas na mesma latitude?",
        [
            "Devido ao fenômeno da continentalidade versus maritimidade: a água possui alto calor específico, aquecendo e resfriando lentamente e atuando como moderador térmico no litoral, enquanto os solos rochosos e secos possuem baixo calor específico, aquecendo e resfriando rapidamente.",
            "Porque os continentes não recebem luz solar direta durante a maior parte do ano.",
            "Porque as praias possuem ar condicionado natural gerado pela evaporação do sal marinho.",
            "Porque o mar atrai os raios solares por magnetismo impedindo o calor de entrar na terra.",
            "Porque a rotação da Terra ocorre apenas sobre os continentes, deixando o mar imóvel."
        ],
        "A",
        "Efeito da maritimidade e calor específico: A água (c ≈ 1 cal/g°C) tem inércia térmica muito superior ao solo seco (c ≈ 0,2 cal/g°C); massas oceânicas atenuam a amplitude térmica sazonal, enquanto áreas continentais distantes sofrem amplitudes de mais de 40 °C a 60 °C entre inverno e verão."
    ),
    (
        "A duração do 'dia sideral' da Terra (tempo para uma rotação de 360 graus em relação às estrelas distantes) é de aproximadamente 23 horas, 56 minutos e 4 segundos. Por que o 'dia solar médio' civil utilizado em nossos relógios precisa ser de 24 horas exatas?",
        [
            "Porque, enquanto a Terra gira sobre si mesma, ela também avança cerca de 1 grau em sua órbita ao redor do Sol; para que o mesmo meridiano aponte novamente diretamente para o Sol, a Terra precisa girar cerca de 1 grau adicional (consumindo cerca de 3 minutos e 56 segundos extras).",
            "Porque os relógios mecânicos foram fabricados com engrenagens defeituosas no século XVIII.",
            "Porque a velocidade da luz diminui durante a noite devido à escuridão do espaço.",
            "Porque a Terra para de girar durante quatro minutos a cada mudança de turno de trabalho.",
            "Porque as estrelas giram ao redor da Terra em sentido oposto ao movimento dos planetas."
        ],
        "A",
        "Diferença entre dia sideral e dia solar: Como a translação anual perfaz 360° em ~365,25 dias, a Terra avança ~0,986° por dia em sua órbita; recuperar esse ângulo em relação ao Sol exige rotação adicional de ~4 minutos: 360° / 24h = 15°/h => 1° ≈ 4 minutos."
    ),
    (
        "Em relação aos paralelos que delimitam o fenômeno do 'Sol da Meia-Noite', qual é a latitude geográfica exata dos Círculos Polares Ártico e Antártico e como essa coordenada é calculada astronomicamente?",
        [
            "Estão localizados nas latitudes 66°33' Norte e 66°33' Sul, sendo calculados matematicamente pelo complemento da inclinação do eixo terrestre (90° - 23°27' = 66°33').",
            "Estão situados a 45° Norte e Sul, exatamente na metade do caminho entre o Equador e os polos.",
            "Estão situados a 90° Norte e Sul, coincidindo estritamente com os pontos dos polos geográficos.",
            "Estão localizados a 0° de latitude, coincidindo exatamente com a linha do Equador.",
            "São coordenadas variáveis que mudam de lugar a cada dez minutos de acordo com o vento."
        ],
        "A",
        "Cálculo dos Círculos Polares: A latitude do círculo polar corresponde ao ângulo em que o terminador solar tangencia o polo no solstício; como o eixo está inclinado a 23°27', o limite de ocorrência de 24h contínuas de sol ou escuridão é 90° - 23°27' = 66°33'."
    ),
    (
        "A Terra passa pelo periélio (ponto mais próximo do Sol) nos primeiros dias de janeiro e pelo afélio (ponto mais distante) no início de julho. Qual impacto sutil essa excentricidade orbital provoca na duração temporal das estações nos dois hemisférios de acordo com a Segunda Lei de Kepler?",
        [
            "Como a Terra se move mais rapidamente no periélio (janeiro), o verão astronômico do hemisfério Sul (e inverno do Norte) é ligeiramente mais curto (cerca de 89 dias), enquanto o verão do hemisfério Norte em julho é mais longo (cerca de 93,6 dias) devido ao movimento orbital mais lento no afélio.",
            "Faz com que o ano do hemisfério Sul tenha 500 dias e o do Norte tenha apenas cem dias.",
            "Impede que ocorram primaveras no hemisfério Sul em qualquer período geológico.",
            "Faz com que o inverno no hemisfério Sul dure dez anos consecutivos de frio extremo.",
            "Não produz nenhuma alteração na velocidade orbital porque a órbita da Terra é um círculo perfeito."
        ],
        "A",
        "Assimetria na duração das estações: Pela Segunda Lei de Kepler, a velocidade de translação varia de ~30,3 km/s no periélio a ~29,3 km/s no afélio; assim, o semestre do afélio (primavera/verão no hemisfério Norte) é ~7 a 8 dias mais longo que o semestre do periélio (primavera/verão no hemisfério Sul)."
    ),
    (
        "O mecanismo de compensação térmica global entre regiões equatoriais e polares decorre diretamente do desbalanço radiativo sazonal. Como o planeta Terra redistribui o calor em excesso recebido nas baixas latitudes em direção às altas latitudes deficitárias em radiação?",
        [
            "Por meio da circulação geral da atmosfera (células de Hadley, Ferrel e Polar, ventos alísios e correntes de jato) associada à circulação termoalina e correntes marítimas superficiais nos oceanos.",
            "Através da condução térmica direta pelas rochas da crosta terrestre que funcionam como fios elétricos.",
            "Pela queima controlada de florestas equatoriais que empurram cinzas aquecidas para os polos.",
            "Pelo envio de feixes de laser refletidos pelos satélites meteorológicos em órbita.",
            "O calor não é redistribuído, acumulando-se no Equador até transformar a água do mar em gás puro."
        ],
        "A",
        "Balanço radiativo planetário e circulação global: Entre 38°N e 38°S a Terra absorve mais radiação do que emite; acima dessa faixa há déficit térmico radiativo; a atmosfera (transportando calor sensível e latente) e os oceanos transportam esse excesso equatorial em direção aos polos, estabilizando o clima global."
    ),
    (
        "O 'Ciclo de Milankovitch' descreve variações orbitais astronômicas de longo prazo que alteram a distribuição sazonal da radiação solar e provocaram as grandes glaciações terrestres no Quaternário. Quais são os três parâmetros orbitais periódicos descritos por Milutin Milankovitch?",
        [
            "Excentricidade da órbita (ciclo de ~100.000 anos), Obliquidade ou inclinação do eixo (ciclo de ~41.000 anos, variando entre 22,1° e 24,5°) e Precessão dos equinócios/eixo (ciclo de ~21.000 a 26.000 anos).",
            "Velocidade do som no ar, densidade da água doce e evaporação do sal marinho.",
            "Massa dos cometas periódicos, temperatura das manchas solares e cor da Lua cheia.",
            "Pressão atmosférica nas cidades, número de vulcões ativos e rotação da Estação Espacial.",
            "Tamanho das ondas do mar, erosão dos rios da Amazônia e profundidade do solo arenoso."
        ],
        "A",
        "Parâmetros astronômicos dos ciclos de Milankovitch: A oscilação na inclinação axial (obliquidade) modula a intensidade do contraste sazonal; a precessão altera qual hemisfério aponta para o Sol no periélio; a excentricidade modula a amplitude da variação anual da irradiância solar total."
    ),
    (
        "No Hemisfério Sul, em uma cidade de latitude intermediária como Porto Alegre (30° S), como se comporta a direção onde o Sol nasce no horizonte durante o Solstício de Verão e durante o Solstício de Inverno?",
        [
            "No Solstício de Verão, o Sol nasce no sudeste (deslocado para o sul do ponto cardeal leste); no Solstício de Inverno, nasce no nordeste (deslocado para o norte do ponto cardeal leste).",
            "O Sol nasce sempre no ponto cardeal oeste em qualquer estação do ano.",
            "O Sol nasce exatamente no ponto cardeal leste em todos os dias do ano sem nenhuma alteração.",
            "No verão o Sol nasce no norte verdadeiro e no inverno nasce no sul verdadeiro.",
            "O ponto de nascimento do Sol depende exclusivamente da temperatura da água do mar."
        ],
        "A",
        "Amplitude ortiva do Sol: O Sol só nasce no ponto cardeal Leste exato nos equinócios; no solstício de dezembro a declinação solar é negativa (-23,5°), fazendo o Sol nascer deslocado para o Sudeste; no solstício de junho a declinação é positiva (+23,5°), nascendo a Nordeste."
    ),
    (
        "Por que as regiões montanhosas elevadas (como os Andes ou o Himalaia) mantêm temperaturas médias muito mais baixas do que planícies na mesma latitude, mesmo recebendo radiação solar intensa?",
        [
            "Porque a atmosfera rarefeita nas grandes altitudes possui menor pressão e menor concentração de gases de efeito estufa e vapor d'água, retendo menos radiação infravermelha emitida pelo solo e sofrendo resfriamento adiabático.",
            "Porque as montanhas estão dez vezes mais distantes do Sol do que as praias do litoral.",
            "Porque o gelo das montanhas é feito de substâncias químicas que repelem o calor solar.",
            "Porque o oxigênio desaparece completamente em qualquer lugar acima do nível do mar.",
            "Porque a gravidade nas montanhas puxa o ar frio para cima e empurra o calor para o centro da Terra."
        ],
        "A",
        "Gradiente térmico adiabático: O aquecimento da troposfera ocorre 'de baixo para cima' pela radiação infravermelha reemitida pela superfície; em altitudes elevadas, a densidade do ar e o efeito estufa são menores e a expansão adiabática resfria o ar a uma taxa média de ~6,5 °C por km de elevação."
    ),
    (
        "Em relação à vegetação e aos ecossistemas naturais das regiões temperadas, qual adaptação biológica sazonal é exibida pelas árvores de florestas decíduas (caducifólias) no outono para sobreviver ao inverno rigoroso?",
        [
            "Queda coordenada de suas folhas (abscisão foliar) após reabsorção de nutrientes e degradação de clorofila mediada pelo hormônio etileno e redução de auxinas, reduzindo a perda de água por transpiração quando o solo e a seiva congelam.",
            "Aumento da taxa de transpiração para dez mil litros de água por hora no inverno.",
            "Crescimento acelerado de novas flores e frutos suculentos no meio da neve.",
            "Deslocamento físico das raízes das árvores para o fundo de rios subterrâneos aquecidos.",
            "Transformação de suas cascas de madeira em blocos maciços de gelo protetor."
        ],
        "A",
        "Abscisão foliar e senescência nas florestas decíduas: A diminuição do fotoperíodo no final do verão e outono é detectada por fitocromos; a planta degrada a clorofila (revelando pigmentos carotenoides e antocianinas amarelos e vermelhos) e forma uma camada de suberina na base do pecíolo, desprendendo as folhas para entrar em dormência metabólica invernal."
    ),
    (
        "A 'Precessão dos Equinócios' é um movimento secular em que o eixo de rotação da Terra descreve uma trajetória cônica no espaço semelhante à de um pião que desacelera. Qual é a principal causa desse movimento e qual é a duração do ciclo completo de precessão?",
        [
            "O torque gravitacional exercido pela atração diferencial da Lua e do Sol sobre o bojo equatorial oblato da Terra; o ciclo completo dura aproximadamente 25.770 anos (Grande Ano Platônico).",
            "A força centrífuga dos furacões tropicais que dura exatamente cem anos.",
            "O peso dos arranha-céus construídos pelas grandes cidades ao longo dos séculos.",
            "A atração magnética das estrelas cadentes que dura exatamente trinta dias.",
            "O atrito da poeira espacial contra as asas dos satélites artificiais em órbita."
        ],
        "A",
        "Mecânica da precessão dos equinócios: A Terra é achatada nos polos (esferoide oblato com raio equatorial 21 km maior que o polar); o torque lunar e solar tentando alinhar esse bojo ao plano orbital força o eixo a precessar lentamente no sentido retrógrado (50,3 segundos de arco por ano), completando uma volta a cada ~26.000 anos."
    ),
    (
        "Como a dinâmica das quatro estações do ano se manifesta no continente Antártico (região polar sul)?",
        [
            "Apresenta um inverno polar com vários meses de noite contínua (escuridão polar) e temperaturas que chegam a -80 °C, e um verão polar com Sol contínuo 24 horas, mas com temperaturas que raramente superam 0 °C devido ao alto albedo do gelo e ao ângulo rasante dos raios solares.",
            "Apresenta clima tropical úmido com praias de areia quente e florestas tropicais exuberantes.",
            "Apresenta calor constante de quarenta graus no verão e congelamento instantâneo no outono.",
            "Possui exatamente as mesmas estações e temperaturas da floresta amazônica brasileira.",
            "Não possui estações porque a Antártica não pertence ao planeta Terra."
        ],
        "A",
        "Climatologia polar antártica: A alta altitude média (> 2.000 m), o isolamento pelo vórtice circumpolar antártico e o albedo do gelo (> 80%, refletindo a maior parte da radiação mesmo com 24h de insolação) mantêm a Antártica como o local mais frio, seco e ventoso do planeta."
    ),
    (
        "Qual é a diferença física entre o 'Zênite' e o 'Nadir' na esfera celeste de um observador?",
        [
            "Zênite é o ponto imaginário da esfera celeste situado exatamente na vertical acima da cabeça do observador (altitude de 90 graus); Nadir é o ponto imaginário oposto, situado exatamente abaixo dos pés do observador.",
            "Zênite é o ponto cardeal norte e Nadir é o ponto cardeal sul na bússola magnética.",
            "Zênite é o nascer do sol e Nadir é o pôr do sol no horizonte marítimo.",
            "Zênite é a temperatura mais quente do dia e Nadir é a temperatura mais fria da noite.",
            "Zênite é o formato da Lua cheia e Nadir é o formato da Lua nova no espaço."
        ],
        "A",
        "Coordenadas horizontais locais: O eixo Zênite-Nadir é a linha vertical ortogonal ao plano do horizonte topocêntrico local; astros em culminação no zênite incidem com ângulo zenital zero, maximizando o fluxo de radiação por unidade de área."
    ),
    (
        "Como a duração do dia claro varia no dia do Solstício de Verão para observadores em latitudes progressivamente mais elevadas (mais ao sul no hemisfério Sul)?",
        [
            "Quanto maior a latitude em direção ao polo sul, mais longo é o dia claro: no Equador (0°) o dia dura cerca de 12 horas; em Porto Alegre (30° S) dura cerca de 14 horas; no Círculo Polar Antártico (66°33' S) dura 24 horas ininterruptas.",
            "O dia claro diminui de duração até que no polo sul o dia dure apenas dez segundos.",
            "A duração do dia é exatamente de doze horas em todas as latitudes em qualquer solstício.",
            "O dia claro se transforma em noite escura em todas as cidades do hemisfério Sul.",
            "A duração do dia não depende da latitude, dependendo apenas do consumo de energia elétrica."
        ],
        "A",
        "Fotoperíodo e gradiente latitudinal no solstício: Quanto mais o observador avança em direção ao hemisfério inclinado para o Sol, maior é a porção do paralelo de latitude que permanece imersa na calota iluminada pela luz solar durante a rotação de 24 horas."
    ),
    (
        "O fenômeno da 'Nutação' terrestre foi descoberto pelo astrônomo James Bradley em 1748. Em que consiste a nutação e qual é o seu período cíclico fundamental?",
        [
            "Uma pequena oscilação ou 'balanço' periódico ondulatório superposto ao movimento cônico da precessão do eixo da Terra, com período de 18,6 anos, causado pela variação da atração gravitacional da Lua decorrente da precessão dos nós de sua órbita inclinada.",
            "Um tremor de terra diário que ocorre às doze horas em ponto em todos os continentes.",
            "A alteração da cor dos oceanos de azul para verde a cada cinquenta anos.",
            "A perda espontânea de dez por cento do ar atmosférico da Terra a cada século.",
            "O movimento de rotação do Sol que gira dez vezes mais rápido que o planeta Terra."
        ],
        "A",
        "Mecânica da nutação: O plano orbital da Lua precessa a cada 18,6 anos; como o plano lunar oscila em relação à eclíptica (entre 18,3° e 28,6° em relação ao equador terrestre), o torque diferencial sobre o bojo equatorial varia ciclicamente, adicionando pequenas ondulações nodais (nutação em longitude e obliquidade) à trajetória média da precessão."
    ),
    (
        "Por que as regiões de clima semiárido do Sertão Nordestino brasileiro apresentam elevadas temperaturas ao longo de quase todo o ano, mas sofrem com secas prolongadas?",
        [
            "Por estarem em baixa latitude intertropical (recebendo alta incidência de radiação solar o ano inteiro) e sob influência de sistemas de alta pressão atmosférica subsidente e bloqueios orográficos (como o Planalto da Borborema), que inibem a ascensão convectiva do ar e a formação regular de nuvens de chuva.",
            "Porque o solo do Sertão é formado exclusivamente por carvão mineral em combustão espontânea.",
            "Porque os morros do Nordeste bloqueiam a passagem da luz do Sol fazendo a região esfriar à noite.",
            "Porque o semiárido fica localizado em uma altitude de dez mil metros acima do nível do mar.",
            "Porque a rotação da Terra gira mais rápido sobre o estado do Ceará e da Paraíba."
        ],
        "A",
        "Geografia física e clima do semiárido brasileiro: A proximidade do equador garante balanço radiativo positivo contínuo; a escassez pluviométrica decorre da dinâmica atmosférica de grande escala (circulação de Walker e Hadley, subsidência de massas de ar seco) e de barreiras topográficas que retêm a umidade marítima na encosta oriental."
    ),
    (
        "Como a dispersão de sementes e a reprodução de animais em zonas de savana tropical (como o Cerrado brasileiro) estão adaptadas à dinâmica de duas estações bem demarcadas (uma estação chuvosa e uma estação seca)?",
        [
            "Muitas espécies vegetais sincronizam a floração e frutificação no final da estação seca para que as sementes germinem logo com as primeiras chuvas, enquanto animais sincronizam o acasalamento e nascimento dos filhotes com a estação chuvosa, período de máxima abundância de recursos alimentares.",
            "As plantas do Cerrado não produzem sementes, reproduzindo-se exclusivamente por clonagem celular.",
            "Os animais do Cerrado hibernam durante o verão chuvoso para fugir do calor das florestas.",
            "As árvores do Cerrado morrem completamente a cada estação seca e renascem do solo.",
            "As aves do Cerrado voam para o continente europeu durante os meses de chuva para botar ovos."
        ],
        "A",
        "Adaptações fenológicas e sazonais no Cerrado: A forte estacionalidade hídrica (inverno seco e verão chuvoso) atua como relógio biológico evolutivo; ritmos de brotamento, dispersão anemocórica (pelo vento na estiagem) e reprodução de mamíferos e aves correlacionam-se com a transição entre as estações hidrológicas."
    )
]

questoes_dificeis = [
    (
        "A equação da declinação solar (δ) permite calcular matematicamente o ângulo entre os raios solares e o plano do equador terrestre em qualquer dia do ano juliano (N, de 1 a 365). Utilizando a aproximação harmônica padrão de Cooper (1969): δ = 23,45° * sen[(360/365) * (284 + N)], qual é o valor exato da declinação solar no Equinócio de Outono austral (N ≈ 80, dia 21 de março) e no Solstício de Inverno austral (N ≈ 172, dia 21 de junho), e qual é a implicação física para a altura máxima do Sol ao meio-dia solar em uma localidade de latitude geográfica φ?",
        [
            "No equinócio, δ = 0° (raios no equador; altura meridiana h_max = 90° - |φ|); no solstício de inverno austral, δ = +23,45° (raios no Trópico de Câncer; para o hemisfério Sul, a altura meridiana mínima é h_min = 90° - |φ| - 23,45°).",
            "No equinócio, δ = +90° e no solstício δ = -90°, fazendo o Sol orbitar os polos em círculos verticais perfeitos.",
            "No equinócio, δ = 23,45° e no solstício δ = 0°, tornando os dias e noites iguais exclusivamente no mês de junho.",
            "A declinação solar permanece estritamente constante e igual a 45° em todos os dias do ano.",
            "A declinação solar é um número imaginário que não possui aplicação na navegação astronômica."
        ],
        "A",
        "Cálculo analítico da declinação e ângulo meridiano: No equinócio de março (N = 80), (360/365)*(284+80) = (360/365)*364 ≈ 359° => sen(359°) ≈ 0 => δ ≈ 0°; o Sol cruza o equador celeste e culmina a h = 90° - φ.",
        "Comportamento no solstício de inverno austral: Em N = 172 (21 de junho), 284+172 = 456; 456 mod 365 = 91 => (360/365)*91 ≈ 89,8° => sen(90°) = 1 => δ = +23,45° (máxima declinação positiva norte); em Porto Alegre (φ = 30° S), a altura do Sol ao meio-dia cai para h = 90° - 30° - 23,45° = 36,55°, justificando sombras longas e menor insolação diária."
    ),
    (
        "A duração analítica do fotoperíodo diário (H, em horas) para qualquer latitude geográfica (φ) e qualquer declinação solar (δ) é deduzida rigorosamente a partir da trigonometria esférica do triângulo de navegação celeste. Pela Lei dos Cossenos esféricos aplicada ao nascer/pôr do sol (altura h = 0°): cos(ω_s) = -tan(φ) * tan(δ), onde ω_s é o ângulo horário ao pôr do sol e o fotoperíodo é H = (2 * ω_s) / 15°. O que ocorre com a solução matemática dessa equação para latitudes acima do Círculo Polar (como φ = 70° N) durante o Solstício de Verão boreal (δ = +23,45°)?",
        [
            "O produto tan(φ) * tan(δ) resulta em um valor maior que 1, fazendo com que -tan(φ)*tan(δ) seja menor que -1; como não existe ângulo real cujo cosseno seja menor que -1, cos(ω_s) < -1 indica que o Sol nunca toca o horizonte (h > 0° contínuo), caracterizando o Sol da Meia-Noite (H = 24 horas de luz ininterruptas).",
            "A equação resulta em divisão por zero, explodindo as leis da física e paralisando a translação da Terra.",
            "O resultado indica que o dia passa a ter exatamente quarenta e oito horas de duração na Dinamarca.",
            "A equação prova que a latitude de 70 graus norte é transferida para o hemisfério sul pelo atrito do vento.",
            "O fotoperíodo cai para zero absoluto, provocando congelamento total da atmosfera em cinco minutos."
        ],
        "A",
        "Dedução matemática da condição de dia polar: tan(70°) ≈ 2,747; tan(23,45°) ≈ 0,4338 => tan(φ)*tan(δ) ≈ 2,747 * 0,4338 ≈ 1,1917 => cos(ω_s) = -1,1917; na geometria esférica, a ausência de raiz real na fronteira h = 0° expressa que a trajetória diurna do astro é circumpolar.",
        "Complementaridade na noite polar: No solstício de inverno boreal (δ = -23,45°), cos(ω_s) = -tan(70°)*tan(-23,45°) = +1,1917 > 1; novamente sem solução real, indicando que o Sol não ascende acima do horizonte (h < 0° permanente), configurando a Noite Polar contínua (H = 0 horas)."
    ),
    (
        "A constante solar (S_0) é a densidade de fluxo de energia radiante eletromagnética proveniente do Sol que incide perpendicularmente sobre o topo da atmosfera da Terra na distância média de 1 UA (149,6 milhões de km), com valor médio de aproximadamente 1.361 W/m². Considerando a área transversal de interceptação da Terra (disco de área π * R_terra²) e a área de superfície esférica total da Terra (4 * π * R_terra²), qual é o valor médio global e temporal da irradiância solar incidente no topo da atmosfera por metro quadrado de superfície terrestre?",
        [
            "Aproximadamente 340 W/m² (obtido dividindo a constante solar por 4: S_0 / 4 = 1.361 / 4 ≈ 340,25 W/m²).",
            "Exatamente 1.361 W/m² em todos os pontos do planeta Terra continuamente.",
            "Cerca de 10.000 W/m² devido à amplificação provocada pela refração do ar.",
            "Aproximadamente 5 W/m² porque o espaço sideral consome 99% da luz solar.",
            "Zero W/m² porque o topo da atmosfera é um espelho perfeito que reflete 100% da radiação."
        ],
        "A",
        "Geometria do balanço radiativo médio planetário: A Terra intercepta a radiação como um disco plano circular perpendicular ao feixe solar de área A_int = π R²; a potência solar total capturada é P = S₀ * π R².",
        "Distribuição sobre a esfera rotacional completa: Como a Terra gira e é esférica, essa energia total distribui-se continuamente sobre sua área de superfície esférica total A_esf = 4π R²; portanto, a irradiância solar média global incidente no topo da atmosfera é exatamente S₀ (π R² / 4π R²) = S₀ / 4 ≈ 1.361 / 4 ≈ 340 W/m², base fundacional dos modelos de balanço de energia climática."
    ),
    (
        "A 'Equação do Tempo' (EoT) quantifica a discrepância em minutos entre o tempo solar aparente (marcado por um relógio de sol gnomon) e o tempo solar médio uniforme (marcado pelos relógios civis mecânicos e atômicos). Quais são as duas componentes físicas e matemáticas que compõem a Equação do Tempo e quais são os dias aproximados do ano em que a EoT é nula (EoT = 0)?",
        [
            "Componente da excentricidade orbital (primeira harmônica decorrente da Segunda Lei de Kepler, período de 1 ano) e Componente da obliquidade da eclíptica (segunda harmônica decorrente da projeção angular do movimento do Sol no equador celeste, período de 6 meses); a EoT anula-se quatro vezes ao ano (em torno de 15 de abril, 13 de junho, 1 de setembro e 25 de dezembro).",
            "Componente da temperatura do magma e da evaporação dos rios; anula-se apenas no dia primeiro de janeiro.",
            "Componente do magnetismo polar e da rotação da Lua; anula-se a cada sexta-feira de lua cheia.",
            "Componente da gravidade de Júpiter e da massa dos asteroides; anula-se uma vez a cada dez mil anos.",
            "A Equação do Tempo é sempre estritamente igual a zero em todos os minutos de qualquer ano bissexto."
        ],
        "A",
        "Física da Equação do Tempo: EoT = Tempo Solar Aparente - Tempo Solar Médio; atinge máximos de até +14 minutos em fevereiro e -16 minutos em novembro.",
        "Interação das componentes harmônicas: A componente da obliquidade gera uma curva senoidal com dois ciclos anuais (nula nos equinócios e solstícios); a componente da excentricidade gera uma onda senoidal simples anual (nula no periélio e afélio); a soma superposta dessas duas funções periódicas cruza o zero exatamente em quatro datas anuais específicas."
    ),
    (
        "A massa de ar óptica relativa (AM - Air Mass) representa o comprimento do caminho óptico que os raios solares percorrem através da atmosfera terrestre em relação ao caminho perpendicular no zênite (onde AM = 1,0). Na aproximação plana simples sem refração, AM ≈ 1 / cos(θ_z) = sec(θ_z). Qual é o valor aproximado da massa de ar óptica (AM) quando o Sol está a apenas 10 graus acima do horizonte (ângulo zenital θ_z = 80°) e qual é a repercussão dessa massa de ar na extinção radiativa solar direta?",
        [
            "AM ≈ 5,76 (ou seja, a luz solar atravessa uma coluna atmosférica quase 6 vezes mais espessa do que ao meio-dia no zênite), provocando severa atenuação da radiação por espalhamento de Rayleigh e absorção por gases e aerossóis, reduzindo a irradiância solar direta e enriquecendo o feixe nos comprimentos de onda vermelhos.",
            "AM ≈ 0,01; a luz não encontra nenhuma molécula de ar e atinge o solo com força destrutiva máxima.",
            "AM ≈ 100.000; toda a luz solar é destruída e a temperatura cai instantaneamente para zero Kelvin.",
            "AM permanece estritamente igual a 1,0 em qualquer ângulo de elevação solar no céu.",
            "AM é um índice que mede a velocidade do vento polar e não possui relação com radiação solar."
        ],
        "A",
        "Cálculo da massa de ar óptica: sec(80°) = 1 / cos(80°) = 1 / 0,1736 ≈ 5,76; em modelos esféricos refinados (Kasten-Young), AM(80°) ≈ 5,6.",
        "Lei de Beer-Lambert-Bouguer e espectro crepuscular: A irradiância monocromática direta decresce exponencialmente com a massa de ar: I = I₀ * exp(-τ * AM), onde τ é a espessura óptica; a coluna de ar estendida dispersa os fótons azuis de alta energia e permite que apenas comprimentos de onda longos (laranja/vermelho) alcancem a superfície, explicando a tonalidade rubra do sol poente e o fraco poder de aquecimento dos raios rasantes de inverno."
    ),
    (
        "Na modelagem paleoclimática das eras glaciais do Pleistoceno, a forçante radiativa orbital descrita pela teoria de Milankovitch aponta que o gatilho principal para o início de uma glaciação no hemisfério Norte não é um inverno excessivamente frio, mas sim um verão excessivamente fresco. Qual justificativa termodinâmica e glaciológica fundamenta essa constatação paleoclimática?",
        [
            "Se os verões em altas latitudes boreais (65° N) forem frios e curtos, a neve precipitada durante o inverno precedente não atinge temperatura suficiente para derreter completamente durante a estação quente; a neve remanescente acumula-se ano após ano, aumentando o albedo da superfície (retroalimentação gelo-albedo positiva) e expandindo progressivamente as calotas glaciais sobre os continentes.",
            "Porque no inverno a água dos oceanos ferve e emite vapor que derrete as geleiras polares em segundos.",
            "Porque os verões frios impedem os mamíferos de respirar, gerando poeira que atrai cometas espaciais.",
            "Porque o gelo só se forma em temperaturas superiores a trinta graus Celsius nos polos terrestres.",
            "Porque no inverno os continentes afundam no manto da Terra e reaparecem aquecidos no verão."
        ],
        "A",
        "Mecanismo de insolação de verão a 65° N: Milankovitch postulou que a chave do crescimento das geleiras é a persistência da neve de um ano para o seguinte; o ar frio de inverno é muito seco para produzir precipitação nivosa maciça, mas o inverno sempre é frio o bastante para congelar.",
        "Feedback positivo do albedo: Verões frescos (baixa obliquidade + afélio coincidindo com o verão boreal) impedem a ablação térmica da neve acumulada; o manto nival perene reflete até 85% da radiação solar (albedo alto), resfriando ainda mais a atmosfera local e deflagrando o avanço das geleiras continentais (inlandsis)."
    ),
    (
        "A altura meridiana máxima do Sol (h_max) ao meio-dia solar verdadeiro varia sazonalmente conforme a fórmula: h_max = 90° - φ + δ (para observadores no hemisfério Sul, adotando-se convenção algébrica adequada). Considere a cidade de Curitiba, localizada na latitude geográfica φ = 25,4° S (ao sul do Trópico de Capricórnio). Qual é a altitude meridiana máxima do Sol no Solstício de Verão austral (quando a declinação solar é δ = -23,45°)?",
        [
            "h_max = 90° - 25,4° + 23,45° = 88,05° no quadrante norte do meridiano local (ou seja, o Sol culmina quase verticalmente a apenas 1,95 grau ao norte do zênite, nunca atingindo 90 graus exatos).",
            "h_max = 180° exatos, com o Sol passando por debaixo da terra no meio-dia.",
            "h_max = 0°, com o Sol colado no horizonte sul durante o dia inteiro de verão.",
            "h_max = 45° exatos em qualquer dia do ano em todas as cidades do estado do Paraná.",
            "h_max não pode ser calculada porque a latitude de Curitiba varia de acordo com a altitude do relevo."
        ],
        "A",
        "Geometria solar para latitudes extratropicais austrais: Em Curitiba (25,4° S), a latitude é maior que a inclinação do trópico (23,45° S); no solstício de verão austral (Sol a pino no Trópico de Capricórnio), o Sol culmina ao norte do zênite a uma distância zenital mínima de z = 25,4° - 23,45° = 1,95°.",
        "Consequência de estar fora da zona intertropical: A altura máxima meridiana é h = 90° - z = 88,05°; mesmo no ápice do verão, o Sol nunca atinge 90° de altitude (o zênite perfeito nunca é alcançado ao sul do Trópico de Capricórnio), projetando sempre uma minúscula sombra para o sul ao meio-dia solar."
    ),
    (
        "O 'Balanço Térmico Latitudinal' do sistema climático terrestre estabelece que existe uma latitude crítica onde a radiação solar absorvida pela Terra equilibra exatamente a radiação infravermelha de onda longa emitida pelo planeta para o espaço (balanço radiativo líquido nulo). Qual é a latitude geográfica aproximada onde ocorre essa transição entre superávit e déficit radiativo anual?",
        [
            "Aproximadamente nas latitudes de 37° a 38° em ambos os hemisférios (regiões equatoriais e tropicais abaixo de 38° apresentam superávit térmico anual líquido; regiões acima de 38° até os polos apresentam déficit radiativo anual líquido).",
            "Exatamente na latitude de zero grau (linha do Equador) em todos os meses do ano.",
            "Nas latitudes de 90° Norte e Sul, onde o gelo atua absorvendo toda a radiação cósmica.",
            "Apenas nas cidades que possuem usinas termelétricas a carvão mineral.",
            "Não existe latitude de transição porque a Terra perde mais calor do que recebe em todos os pontos."
        ],
        "A",
        "Distribuição latitudinal do balanço radiativo líquido (Rn): A radiação solar de onda curta absorvida decresce fortemente com a latitude (pela geometria esférica e albedo do gelo polar), enquanto a radiação infravermelha de onda longa de saída decresce de forma muito mais suave (proporcional a T⁴ de emissão).",
        "Crucialidade do transporte meridional de calor: As curvas de ganho solar e perda terrestre cruzam-se em ~38° de latitude; sem o transporte meridional de ~5 a 6 Petawatts de calor realizado pelas células atmosféricas e correntes oceânicas das regiões de superávit para as de déficit, os trópicos aqueceriam continuamente até a ebulição e as altas latitudes congelariam permanentemente."
    ),
    (
        "Considere a Terceira Lei de Kepler (Lei dos Períodos: T² = a³) aplicada à órbita da Terra e à dinâmica orbital de Marte. Marte possui um semieixo maior de a ≈ 1,524 UA e uma inclinação axial de obliquidade de cerca de 25,2 graus. Com base nesses parâmetros, como se comparam as estações do ano em Marte em relação às estações da Terra?",
        [
            "As estações em Marte apresentam variações angulares e climáticas semelhantes às da Terra devido à obliquidade quase idêntica (~25,2° vs ~23,5°), porém cada estação marciana dura quase o dobro do tempo terrestre (o ano marciano dura cerca de 687 dias terrestres) e exibe forte assimetria de temperatura devido à alta excentricidade de sua órbita (e ≈ 0,093).",
            "Marte não possui estações do ano porque o planeta vermelho não orbita ao redor do Sol.",
            "As estações em Marte duram exatamente dez minutos cada uma devido à sua rotação ultrarrápida.",
            "Em Marte existe apenas o verão porque a cor vermelha de suas rochas reflete calor puro.",
            "O ano marciano dura apenas vinte dias terrestres e as estações ocorrem simultaneamente em todo o planeta."
        ],
        "A",
        "Comparação astrofísica entre Terra e Marte: O período orbital de Marte é T = (1,524)³/² ≈ 1,88 anos terrestres (~687 dias); suas estações astronômicas duram entre 140 e 190 dias cada uma.",
        "Impacto da alta excentricidade orbital marciana: Diferente da Terra (e ≈ 0,017), a órbita de Marte tem excentricidade e ≈ 0,093; no periélio, Marte recebe ~45% mais radiação solar do que no afélio, fazendo com que o verão no hemisfério sul marciano seja muito mais curto, quente e tempestuoso (com grandes tempestades globais de poeira) do que o verão no hemisfério norte."
    ),
    (
        "A transferência radiativa na atmosfera da Terra envolve a absorção seletiva da radiação solar (onda curta) e da radiação terrestre (onda longa) pelos gases constituintes. Qual gás traço da estratosfera terrestre é responsável pela absorção maciça da radiação ultravioleta prejudicial (UVB e UVC) e como essa absorção altera o gradiente térmico vertical na estratosfera?",
        [
            "O ozônio (O₃), concentrado na camada de ozônio entre 20 e 35 km de altitude, que absorve fótons UV altamente energéticos e dissipa essa energia na forma de calor cinético, provocando uma inversão térmica onde a temperatura aumenta com a altitude até a estratopausa.",
            "O gás hélio comprimido, que resfria a estratosfera até o zero absoluto (-273 graus Celsius).",
            "O monóxido de carbono, que dissolve a radiação luminosa transformando-a em água mineral.",
            "O nitrogênio líquido, que condensa a luz solar transformando-a em nuvens de chuva ácida.",
            "O metano gasoso, que atua congelando os raios solares no topo da troposfera terrestre."
        ],
        "A",
        "Ciclo de Chapman e termodinâmica estratosférica: A fotodissociação contínua do oxigênio molecular (O₂) e do ozônio (O₃) por radiação UV (comprimentos de onda entre 200 e 310 nm) converte energia radiante em calor por colisões cinéticas moleculares.",
        "Inversão térmica e estratificação estática: Esse aquecimento autóctone faz a temperatura do ar subir de cerca de -56 °C na tropopausa até cerca de 0 °C na estratopausa (~50 km); essa estabilidade térmica impede a convecção vertical turbulenta típica da troposfera, justificando o comportamento estratificado e límpido da estratosfera."
    ),
    (
        "A velocidade angular de rotação da Terra (ω) é de aproximadamente 7,292 x 10⁻⁵ rad/s. A força inercial aparente de Coriolis, decorrente dessa rotação, desvia os ventos e correntes oceânicas para a direita no hemisfério Norte e para a esquerda no hemisfério Sul. Como a aceleração de Coriolis (a_c = 2 * ω * v * sen φ) varia em função da latitude geográfica (φ)?",
        [
            "A aceleração de Coriolis é máxima nos polos terrestres (sen 90° = 1) e é rigorosamente nula sobre a linha do Equador (sen 0° = 0), explicando por que furacões e ciclones tropicais não conseguem se formar na faixa equatorial entre 0° e 5° de latitude.",
            "A aceleração de Coriolis é máxima na linha do Equador e diminui para zero nos polos terrestres.",
            "A aceleração de Coriolis possui valor constante e idêntico em todas as coordenadas do globo.",
            "A força de Coriolis atua apenas em objetos que se deslocam na direção vertical subindo para o espaço.",
            "A força de Coriolis varia com a temperatura do solo multiplicada pelo número de habitantes de cada cidade."
        ],
        "A",
        "Dedução da Força de Coriolis e parâmetro de Coriolis (f = 2ω sen φ): A força aparente é proporcional ao produto vetorial entre a velocidade do fluido e o vetor rotação da Terra: F_c = -2m (ω x v).",
        "Gênese de ciclones e ausência no Equador: Na linha do Equador (φ = 0°), o componente vertical do vetor rotação é zero; sem o desvio de Coriolis para equilibrar o gradiente de pressão barométrica (vento geostrófico), o ar flui diretamente para o centro de baixa pressão sem adquirir rotação ciclônica sustentada, impedindo a gênese de furacões na faixa equatorial (0° a 5°)."
    ),
    (
        "O fenômeno do 'Vórtice Polar' (Polar Vortex) desempenha um papel crítico nos invernos rigorosos do hemisfério Norte. O que caracteriza a dinâmica da quebra (ou enfraquecimento) do vórtice polar estratosférico e como o evento de 'Aquecimento Estratosférico Súbito' (SSW) propicia ondas de frio polar extremo em latitudes médias como a América do Norte e Europa?",
        [
            "Ondas planetárias de Rossby de grande escala que sobem da troposfera perturbam e desaceleram os ventos zonais do vórtice polar na estratosfera, provocando colapso e aquecimento abrupto da estratosfera polar (SSW); isso fragmenta o vórtice em lobos que migram para o sul, empurrando massas de ar ártico gélido para latitudes temperadas povoadas.",
            "O derretimento total de todas as geleiras do polo norte que evapora a neve em dez minutos.",
            "A colisão do planeta Terra com um asteroide congelado de nitrogênio líquido no inverno.",
            "O desligamento da gravidade solar que faz a atmosfera polar flutuar em direção à Lua.",
            "O resfriamento do magma do manto terrestre que congela as raízes das árvores coníferas."
        ],
        "A",
        "Dinâmica do Aquecimento Estratosférico Súbito (SSW): No inverno, o vórtice polar é um ciclone estratosférico gélido contido por ventos zonais intensos de oeste (> 40 m/s); o influxo de momento das ondas de Rossby dissipa essa corrente de jato polar, revertendo os ventos para leste e elevando a temperatura estratosférica em até 50 °C em poucos dias.",
        "Impacto troposférico e invasão de ar ártico: O enfraquecimento estratosférico acopla-se para baixo na troposfera, enfraquecendo a Oscilação do Ártico (índice AO fortemente negativo); o jato polar troposférico torna-se ondulante e meandrante, permitindo que a bolha de ar polar ártico escape para sul, deflagrando tempestades de neve históricas (polar plunge) nos EUA e Europa."
    ),
    (
        "A radiação difusa da abóbada celeste e a radiação direta do disco solar compõem a radiação solar global incidente à superfície (G = I * cos θ_z + D). Em dias completamente encobertos por nuvens estratiformes densas (stratus / nimbostratus), qual fração da radiação predomina na superfície e qual é a repercussão térmica na amplitude diária de temperatura?",
        [
            "A radiação direta (I) é praticamente extinta por reflexão e espalhamento múltiplo nas gotículas de água das nuvens, restando apenas radiação difusa (D); as nuvens reduzem a entrada de radiação de onda curta diurna e bloqueiam a saída de radiação infravermelha noturna, comprimindo a amplitude térmica diária (dias menos quentes e noites menos frias).",
            "A radiação direta aumenta em dez vezes porque as nuvens funcionam como lentes de aumento gigantescas.",
            "A temperatura da superfície cai para zero absoluto porque nuvens impedem a passagem de qualquer radiação.",
            "A radiação difusa desaparece e a Terra passa a emitir luz laser visível a olho nu.",
            "A amplitude térmica diária aumenta para cem graus Celsius entre o dia e a noite."
        ],
        "A",
        "Efeito radiativo das nuvens baixas estratiformes: Gotículas de água na espessura óptica das nuvens aumentam o albedo planetário para até 60-80%, reduzindo drasticamente a radiação solar direta e convertendo o fluxo em radiação difusa atenuada.",
        "Isolamento térmico infravermelho noturno: Nuvens atuam quase como corpos negros para o infravermelho térmico terrestre (8-14 µm), reemitindo radiação de volta à superfície (efeito estufa de nuvem); isso impede a perda radiativa noturna livre para o espaço, resultando em curvas de temperatura com baixíssima variação entre a máxima e a mínima diária."
    ),
    (
        "O 'Tempo Universal Coordenado' (UTC) e os fusos horários da Terra foram estabelecidos no Congresso Internacional do Meridiano de 1884 em Washington. Considerando que a Terra completa 360 graus de rotação em 24 horas, qual é a largura angular teórica de cada fuso horário e por que o Brasil adota o fuso UTC-3 como horário oficial de Brasília?",
        [
            "Cada fuso horário teórico possui 15 graus de longitude (360° / 24h = 15°); o horário de Brasília adota o meridiano de 45° Oeste (UTC-3: 45° / 15° = 3 horas a menos em relação a Greenwich), cobrindo as regiões Sudeste, Sul, Nordeste e parte do Centro-Oeste e Norte.",
            "Cada fuso possui exatamente um grau de longitude e o Brasil possui trezentos fusos horários diferentes.",
            "Cada fuso possui 90 graus de longitude dividindo a Terra em quatro quadrantes iguais.",
            "O horário oficial de Brasília adota o horário de Londres sem nenhuma diferença de horas.",
            "Os fusos horários são calculados pelo peso dos trens que trafegam nas estradas de ferro federais."
        ],
        "A",
        "Geometria esferoidal dos fusos horários: 1 hora de tempo solar corresponde a 15° de arco de longitude; os limites teóricos de cada fuso estendem-se por 7,5° a leste e oeste de seu meridiano central.",
        "Fusos no território brasileiro: Devido à sua vasta extensão longitudinal (do Arroio Chuí à Ponta do Seixas e Serra do Divisor), o Brasil possui quatro fusos horários oficiais: UTC-2 (ilhas oceânicas como Fernando de Noronha), UTC-3 (horário oficial de Brasília, meridiano 45° O), UTC-4 (Amazonas, Rondônia, Roraima, Mato Grosso, Mato Grosso do Sul) e UTC-5 (Acre e extremo oeste do Amazonas, meridiano 75° O)."
    ),
    (
        "Em estudos agronômicos de fotobiologia e fisiologia vegetal, o conceito de 'Graus-Dia de Desenvolvimento' (GDD - Growing Degree-Days) é amplamente utilizado para correlacionar o ciclo de vida das culturas agrícolas com o acúmulo térmico sazonal. Qual é a fórmula padrão para o cálculo diário de GDD e qual é a utilidade desse índice para o manejo de lavouras ao longo das estações do ano?",
        [
            "GDD = [(T_max + T_min) / 2] - T_base (onde T_base é a temperatura mínima de desenvolvimento fisiológico da espécie); permite prever com precisão as datas de floração, maturação e colheita com base no calor real acumulado pela planta, superando a mera contagem de dias do calendário civil.",
            "GDD = T_max * T_min * 100; serve apenas para medir a quantidade de adubo químico no solo.",
            "GDD = T_base / 24 horas; calcula a velocidade com que a água evapora dos tratores agrícolas.",
            "GDD mede a quantidade de sementes que morrem congeladas durante o inverno nos polos.",
            "GDD é um índice meteorológico utilizado exclusivamente por companhias aéreas comerciais."
        ],
        "A",
        "Conceito e cálculo de Graus-Dia de Desenvolvimento: Se a média diária estiver abaixo de T_base, o valor do dia é computado como zero (não há desenvolvimento); para milho, por exemplo, T_base ≈ 10 °C.",
        "Integração térmica sazonal e previsibilidade agronômica: A velocidade dos processos bioquímicos e enzimáticos da planta responde à temperatura ambiente efetiva; ao monitorar a somatória térmica acumulada (Σ GDD) ao longo dos meses, agrônomos determinam a época ótima de semeadura para evitar geadas de inverno ou déficit hídrico no enchimento de grãos."
    ),
    (
        "No Hemisfério Sul, a corrente marítima fria das Malvinas (Falklands) e a corrente quente do Brasil encontram-se ao largo da costa do Atlântico Sudoeste, formando a chamada 'Confluência Brasil-Malvinas'. Qual é o impacto oceanográfico e atmosférico desse encontro de massas d'água com gradientes térmicos extremos na ciclogênese e no tempo meteorológico da Região Sul do Brasil?",
        [
            "Gera uma zona frontal oceânica com altíssimo gradiente de temperatura superficial do mar (TSM), intensificando os fluxos turbulentos de calor e umidade para a baixa atmosfera, atuando como um poderoso berço gerador de ciclogêneses extratropicais intensas e frentes frias ativas que avançam pelo território brasileiro.",
            "Anula completamente a ocorrência de qualquer vento ou chuva em todo o litoral da América do Sul.",
            "Congela a água do mar até uma profundidade de dez quilômetros transformando o oceano em pista de gelo.",
            "Faz com que os peixes do oceano Atlântico migrem para rios do deserto do Saara.",
            "Elimina a evaporação da água e transforma o ar litorâneo em vácuo espacial absoluto."
        ],
        "A",
        "Oceanografia e ciclogênese na Confluência Brasil-Malvinas (CBM): A corrente das Malvinas (subantártica fria e rica em nutrientes) colide entre 35° e 45° S com a corrente do Brasil (tropical quente e salina); a descontinuidade de TSM atinge mais de 10 °C em poucos quilômetros.",
        "Baroclinia atmosférica e frentes no Sul: O forte gradiente térmico de superfície transfere instabilidade para a camada limite planetária, mantendo uma zona baroclínica pronunciada que intensifica cavados em médios níveis e alimenta ciclones extratropicais sazonais que trazem frentes frias, ventania e ressacas marinhas para o Rio Grande do Sul e Santa Catarina."
    ),
    (
        "O albedo médio planetário da Terra é de aproximadamente 0,30 (30% da radiação solar incidente é refletida imediatamente para o espaço sem ser absorvida). Quais são os três principais componentes da superfície e atmosfera terrestres que mais contribuem para esse albedo de 30%?",
        [
            "Nuvens na troposfera (albedo de 40% a 80%), calotas polares de gelo e neve superficial (albedo de 60% a 90%) e aerossóis atmosféricos associados ao espalhamento de Rayleigh por moléculas de ar e reflexão por desertos de areia clara.",
            "Florestas tropicais densas e profundas (albedo de 99%).",
            "Oceanos abertos de águas profundas quando o Sol está a pino (albedo de 95%).",
            "Asfalto escuro das rodovias e telhados pretos das residências urbanas.",
            "Solos arados ricos em matéria orgânica úmida e carvão vegetal."
        ],
        "A",
        "Partição do albedo do sistema Terra-Atmosfera: Do albedo global de ~0,30, as nuvens são responsáveis por quase dois terços do total (~0,19); a reflexão da superfície (gelo, neve, areia) responde por ~0,05 a 0,08; a retrodispersão atmosférica molecular (Rayleigh) e aerossóis respondem pelo restante (~0,03 a 0,05).",
        "Contraste com superfícies de baixo albedo: O oceano aberto com Sol alto reflete apenas ~6% a 8% (albedo 0,06 - 0,08), sendo um grande absorvedor de radiação; florestas tropicais densas têm albedo baixo (~0,12 a 0,15); o derretimento do gelo marinho do Ártico expõe águas escuras, gerando a perigosa retroalimentação albedo-temperatura positiva."
    ),
    (
        "Durante os equinócios, o terminador solar (círculo de iluminação que divide o dia da noite na Terra) corta a superfície terrestre de uma maneira geométrica única. Qual é a configuração espacial do terminador solar em relação aos polos terrestres nos equinócios?",
        [
            "O terminador solar passa exatamente pelos Polos Norte e Sul geográficos, sendo rigorosamente perpendicular à linha do Equador e cortando todos os paralelos terrestres em duas metades perfeitamente iguais de 180 graus de arco.",
            "O terminador solar forma um anel horizontal paralelo à linha do Equador deixando um hemisfério no escuro.",
            "O terminador solar contorna a Terra em zigue-zague evitando os continentes habitados.",
            "O terminador solar gira em torno de si mesmo sem tocar nenhum ponto da superfície terrestre.",
            "O terminador solar desaparece e a Terra inteira fica iluminada e escura ao mesmo tempo."
        ],
        "A",
        "Geometria do terminador no equinócio: O terminador é o grande círculo ortogonal ao vetor Terra-Sol; como nos equinócios a declinação solar é zero (o Sol está no plano equatorial), o eixo de rotação da Terra fica contido exatamente no plano do terminador.",
        "Igualdade do fotoperíodo global: Ao coincidir com os meridianos nos polos, o terminador divide todos os paralelos (de 0° a 90° N e S) em semicírculos rigorosamente iguais de 180° iluminados e 180° na sombra; consequentemente, todos os pontos da Terra desfrutam de 12 horas de dia e 12 horas de noite."
    ),
    (
        "A Oscilação Decadal do Pacífico (PDO) e o fenômeno El Niño-Oscilação Sul (ENOS) modulam a variabilidade climática interanual das estações do ano no Brasil. Durante a fase quente de El Niño clássico (temperaturas da superfície do mar no Pacífico Equatorial central e leste significativamente acima da média), qual anomalia climática sazonal é tipicamente observada no inverno e primavera no Brasil?",
        [
            "Aumento substancial da frequência e intensidade das chuvas e tempestades na Região Sul do Brasil (com alto risco de inundações fluviais), acompanhado de estiagens severas e temperaturas elevadas no Norte e Nordeste (especialmente no semiárido e Amazônia oriental).",
            "Congelamento de todos os rios da bacia amazônica durante o verão chuvoso.",
            "Desaparecimento total das chuvas no Rio Grande do Sul e Santa Catarina por três anos.",
            "Queda de neve contínua nas praias do litoral da Bahia e de Pernambuco.",
            "Inversão do fluxo dos ventos alísios que passam a soprar de oeste para leste com velocidade da luz."
        ],
        "A",
        "Impacto teleconectivo do El Niño nas estações brasileiras: A anomalia de calor no Pacífico altera a circulação de Walker e intensifica a corrente de jato subtropical no hemisfério Sul; esse jato veloz atua como uma barreira que retém frentes frias e sistemas convectivos de mesoescala sobre o Sul do Brasil, provocando chuvas torrenciais persistentes.",
        "Seca e subsidência no Norte/Nordeste: Simultaneamente, a célula convectiva anômala do Pacífico induz ramo descendente (subsidência) de ar seco sobre o leste da Amazônia e semiárido nordestino, suprimindo nuvens de chuva e provocando estiagens críticas e ondas de calor fora de época."
    ),
    (
        "Na navegação astronômica histórica e no uso do sextante, a determinação da latitude do navio no mar ao meio-dia solar verdadeiro depende da medição da altura máxima meridiana do Sol (h_s) e do conhecimento da declinação solar (δ) tabelada nas tábuas náuticas (Almanaque Náutico). Em um navio no Atlântico Sul, o navegador mede ao meio-dia solar uma altura meridiana do Sol de h_s = 60° apontada para o quadrante NORTE, no dia 21 de dezembro (Solstício de Verão austral, δ = -23,45° S). Qual é a latitude geográfica calculada da embarcação?",
        [
            "Latitude = 53,45° Sul (obtida pela relação: distância zenital z = 90° - 60° = 30° ao norte; logo, latitude φ = z + |δ| = 30° + 23,45° = 53,45° S, correspondente às proximidades do Estreito de Magalhães).",
            "Latitude = 0° exatamente sobre a linha do Equador.",
            "Latitude = 90° Sul exatamente no Polo Sul geográfico sobre o manto de gelo.",
            "Latitude = 23,45° Norte exatamente sobre a cidade de Nova York nos Estados Unidos.",
            "A latitude não pode ser calculada porque sextantes só funcionam em terra firme."
        ],
        "A",
        "Cálculo clássico de latitude por passagem meridiana do Sol: A distância zenital é z = 90° - h_s = 90° - 60° = 30°; como o Sol culminou ao Norte do navio (zenital norte), o navio está ao Sul do ponto subsolar.",
        "Soma vetorial das coordenadas: O ponto subsolar está na latitude do Trópico de Capricórnio (23,45° S); como o navio está 30° mais ao sul do que o ponto subsolar, sua latitude geográfica real é φ = 23,45° + 30° = 53,45° S (águas austrais da Patagônia/Tierra del Fuego)."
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

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-13-movimentos-terra-estacoes-ano/ebooks/ef08ci13-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Terra e Universo"')
    linhas.append('objeto_de_conhecimento: "Movimentos da Terra e estações do ano"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI13"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-13-movimentos-terra-estacoes-ano/ebooks/ef08ci13.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "movimentos da Terra"')
    linhas.append('  - "rotação e translação"')
    linhas.append('  - "estações do ano"')
    linhas.append('  - "inclinação do eixo terrestre"')
    linhas.append('  - "solstícios e equinócios"')
    linhas.append('  - "ângulo de incidência solar"')
    linhas.append('  - "fotoperíodo"')
    linhas.append('  - "obliquidade da eclíptica"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), Kepler e Milankovitch"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Os Movimentos da Terra e as Estações do Ano: Translação, Rotação e Obliquidade\n")

    # Básicas (1 a 20)
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for idx, q in enumerate(q_basicas, start=1):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI13 | dificuldade: basico | objeto: Movimentos da Terra e estações do ano -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI13 | dificuldade: intermediario | objeto: Movimentos da Terra e estações do ano -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI13 | dificuldade: dificil | objeto: Movimentos da Terra e estações do ano -->")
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
    linhas.append("- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 4. ed. São Paulo: LF Editorial, 2017.")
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

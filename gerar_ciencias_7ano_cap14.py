# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 7º Ano - Capítulo 14
Habilidade: EF07CI15
Objeto: Tectônica de placas, vulcanismo, terremotos e sismos no Brasil
Destino: content/fundamental-2/7-ano/ciencias/cap-14-tectonica-placas-vulcanismo-sismos/ebooks/ef07ci15-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Qual teoria geológica moderna explica a dinâmica da superfície terrestre como um mosaico de blocos rígidos em movimento contínuo?",
        [
            "A Teoria da Tectônica de Placas.",
            "A Teoria Geocêntrica de Ptolomeu.",
            "A Teoria do Catastrofismo Diluviano Puro.",
            "A Teoria da Terra Oca Imutável.",
            "A Hipótese da Gravidade Eletrostática Cósmica."
        ],
        "A",
        "A Teoria da Tectônica de Placas unificou as geociências ao demonstrar que a litosfera terrestre é dividida em placas rígidas que flutuam e se movem sobre a astenosfera."
    ),
    (
        "Como se denomina a camada externa rochosa, sólida, fria e quebradiça do planeta Terra, fragmentada em placas tectônicas?",
        [
            "Litosfera.",
            "Astenosfera.",
            "Mesosfera interna.",
            "Núcleo externo líquido.",
            "Ionosfera gasosa."
        ],
        "A",
        "A litosfera é composta pela crosta continental, crosta oceânica e pela porção superior rígida do manto superior, comportando-se mecanicamente como um sólido frágil."
    ),
    (
        "Qual camada do manto superior situa-se imediatamente abaixo da litosfera e apresenta comportamento mecânico plástico e dúctil?",
        [
            "A astenosfera.",
            "A estratosfera.",
            "O núcleo de ferro maciço.",
            "A crosta granítica superficial.",
            "A hidrosfera oceânica abissal."
        ],
        "A",
        "A astenosfera situa-se entre aproximadamente 100 e 660 km de profundidade; sob alta temperatura e pressão confinante, suas rochas comportam-se de forma dúctil e plástica, permitindo o deslizamento das placas litosféricas."
    ),
    (
        "Qual é o principal motor físico responsável por impulsionar o deslocamento contínuo das placas tectônicas sobre o globo?",
        [
            "As gigantescas correntes de convecção térmica no interior do manto geradas pelo calor do núcleo terrestre.",
            "A atração gravitacional exercida exclusivamente pela passagem de cometas distantes.",
            "O atrito dos ventos furacões e tempestades na baixa troposfera equatorial.",
            "A pressão exercida pelas ondas do mar contra a base das praias costeiras.",
            "O magnetismo gerado pelos trilhos de ferro das ferrovias construídas pela humanidade."
        ],
        "A",
        "O calor interno extremo da Terra (decaimento radioativo e calor primordial) gera correntes de convecção no manto: o material aquecido ascende, resfria-se na base da litosfera e afunda novamente, arrastando as placas."
    ),
    (
        "O que caracteriza um limite de placas tectônicas do tipo divergente?",
        [
            "As placas afastam-se uma da outra, permitindo a ascensão de magma basáltico e a formação contínua de nova crosta oceânica.",
            "As placas colidem frontalmente provocando o enrugamento de cadeias montanhosas continentais gigantescas.",
            "As placas deslizam lateralmente em sentidos opostos sem criação ou destruição de massa rochosa.",
            "Uma placa é engolida instantaneamente pelo núcleo metálico da Terra desaparecendo em segundos.",
            "As placas congelam-se tornando a crosta totalmente imóvel e imune a tremores sísmicos."
        ],
        "A",
        "Nos limites divergentes (como na Dorsal Mesoatlântica), as placas se afastam, e o magma que sobe do manto solidifica-se em contato com a água gelada, gerando novo assoalho oceânico."
    ),
    (
        "Qual colossal estrutura geológica submarina estende-se por mais de 16 mil quilômetros no Oceano Atlântico, marcando o afastamento entre as placas Sul-Americana e Africana?",
        [
            "A Dorsal Mesoatlântica.",
            "A Fossa das Marianas.",
            "A Falha de San Andreas.",
            "A Trincheira de Java.",
            "O Círculo de Fogo do Ártico."
        ],
        "A",
        "A Dorsal Mesoatlântica é uma cadeia montanhosa submersa que rasga o Atlântico de norte a sul, onde nova crosta oceânica é continuamente criada à medida que o Brasil e a África se afastam."
    ),
    (
        "Como se classifica o limite de placas onde ocorre a colisão frontal e o mergulho de uma placa sob a outra em direção ao manto?",
        [
            "Limite convergente com zona de subducção.",
            "Limite divergente com rifteamento passivo.",
            "Limite transformante puramente conservativo.",
            "Limite eólico por desgaste de tempestades de areia.",
            "Limite estático sem atrito ou geração de energia."
        ],
        "A",
        "Nos limites convergentes entre placas oceânicas e continentais, a placa oceânica mais densa mergulha sob o continente em uma zona de subducção, gerando fossas oceânicas, vulcanismo e terremotos violentos."
    ),
    (
        "A majestosa Cordilheira dos Andes na América do Sul foi formada e continua se elevando devido a qual interação tectônica?",
        [
            "À convergência e subducção da Placa de Nazca sob a borda ocidental da Placa Sul-Americana.",
            "Ao afastamento gradual e passivo entre a Groenlândia e o continente europeu.",
            "Ao deslizamento lateral da Falha de San Andreas no litoral da América do Norte.",
            "À queda de um asteroide gigante que empurrou rochas para cima no período glacial.",
            "Ao peso do gelo acumulado nos polos que entortou a crosta equatorial para o alto."
        ],
        "A",
        "A Placa de Nazca (oceânica) colide frontalmente contra a Placa Sul-Americana (continental), mergulhando sob ela e soerguendo a colossal cadeia vulcânica e montanhosa dos Andes."
    ),
    (
        "Qual é o tipo de limite tectônico em que as placas deslizam horizontalmente uma ao lado da outra sem criar nem destruir litosfera?",
        [
            "Limite transformante ou conservativo.",
            "Limite convergente orogênico.",
            "Limite divergente de espalhamento.",
            "Limite magmático profundo de acreção.",
            "Limite hidrotermal abissal."
        ],
        "A",
        "Nos limites transformantes (como a famosa Falha de San Andreas), as placas deslizam lateralmente por atrito transcorrente, acumulando tensões elásticas que deflagram terremotos frequentes."
    ),
    (
        "Qual é a região do globo terrestre em formato de ferradura que concentra mais de 75% dos vulcões ativos e 90% dos terremotos do planeta?",
        [
            "O Círculo de Fogo do Pacífico.",
            "O Cinturão Equatorial do Atlântico.",
            "A Bacia Glacial Antártica.",
            "O Planalto Central Brasileiro.",
            "O Escudo Báltico Escandinavo."
        ],
        "A",
        "O Círculo de Fogo do Pacífico contorna as bordas do Oceano Pacífico e abriga as mais intensas zonas de subducção convergentes do planeta, gerando vulcanismo explosivo e megaterremotos frequentes."
    ),
    (
        "Como se denomina o ponto subterrâneo no interior da crosta terrestre onde tem início a fratura na rocha e a liberação de energia sísmica?",
        [
            "Hipocentro ou foco sísmico.",
            "Epicentro superficial.",
            "Cratera magmática vulcânica.",
            "Fossa abissal oceânica.",
            "Dorsal mesocinental."
        ],
        "A",
        "O hipocentro (ou foco) é a localização subterrânea exata onde a tensão mecânica acumulada na falha rompe a rocha, dando origem às ondas sísmicas."
    ),
    (
        "Como é chamado o ponto da superfície da Terra situado na vertical exata diretamente acima do hipocentro de um terremoto?",
        [
            "Epicentro.",
            "Bancada vulcânica.",
            "Fossa tectônica.",
            "Pluma mantélica.",
            "Geóide referencial."
        ],
        "A",
        "O epicentro é a projeção vertical do foco na superfície do terreno, sendo habitualmente o ponto onde a intensidade percebida do tremor e os estragos estruturais são máximos."
    ),
    (
        "Qual escala geofísica moderna, logarítmica e de base 10, é amplamente utilizada internacionalmente para mensurar a energia física liberada por um terremoto?",
        [
            "Escala de Magnitude de Momento (Mw).",
            "Escala de Mercalli Modificada (MM).",
            "Escala Celsius de Temperatura Absoluta.",
            "Escala Beaufort de Velocidade de Ventos.",
            "Escala Mohs de Dureza de Minerais."
        ],
        "A",
        "A Escala de Magnitude de Momento (Mw) mede quantitativamente a energia elástica descarregada pelo rompimento da falha sísmica com base em parâmetros físicos reais da deformação da rocha."
    ),
    (
        "O que difere fundamentalmente o conceito de magnitude sísmica do conceito de intensidade sísmica em um abalo?",
        [
            "A magnitude mede a energia física total liberada na fonte, enquanto a intensidade avalia os danos observados e os efeitos sentidos na superfície em cada localidade.",
            "A magnitude mede apenas a temperatura da lava e a intensidade calcula o número de mortos por inundação marinha.",
            "A magnitude varia de bairro para bairro em uma mesma cidade e a intensidade é idêntica em todo o planeta.",
            "A magnitude é medida por termômetros de mercúrio e a intensidade por relógios atômicos espaciais.",
            "Ambos os termos são sinônimos exatos que representam a profundidade da falha em metros quadrados."
        ],
        "A",
        "Um terremoto tem apenas um valor de magnitude (energia intrínseca liberada no foco), mas pode ter múltiplos valores de intensidade (medida pela escala Mercalli Modificada), que diminui à medida que nos afastamos do epicentro."
    ),
    (
        "Qual é a causa mais frequente e devastadora para o surgimento de um tsunami no oceano?",
        [
            "Um megaterremoto submarino raso em zona de subducção que desloca verticalmente uma colossal coluna de água do mar.",
            "O calor excessivo da luz solar em dias ensolarados que evapora a água das praias instantaneamente.",
            "A passagem veloz de baleias-azuis nadando em cardumes na direção contrária aos ventos alísios.",
            "O lançamento de âncoras de ferro pesadas por navios mercantes em portos de águas profundas.",
            "A rotação noturna da Terra que faz as correntes fluviais inverterem seu curso em direção às montanhas."
        ],
        "A",
        "O tsunami surge quando o leito marinho é empurrado abruptamente para cima ou para baixo por uma fratura tectônica compressiva (geralmente em zonas de subducção), deslocando verticalmente bilhões de toneladas de água do mar."
    ),
    (
        "Por que no território brasileiro não ocorrem terremotos catastróficos e nem existem vulcões ativos nos dias atuais?",
        [
            "Porque o Brasil está situado inteiramente no centro estável da Placa Tectônica Sul-Americana, a milhares de quilômetros de qualquer borda ativa.",
            "Porque a gravidade do hemisfério sul repele o magma subterrâneo para o Polo Norte magnético.",
            "Porque as florestas equatoriais brasileiras absorvem as ondas sísmicas através das raízes das seringueiras.",
            "Porque a crosta sob o Brasil é formada por borracha flexível e petróleo que impedem qualquer tipo de rachadura.",
            "Porque o governo brasileiro proibiu a movimentação de rochas subterrâneas no território nacional."
        ],
        "A",
        "O território brasileiro assenta-se sobre a porção intraplaca cratônica central da Placa Sul-Americana, distante das bordas ativas (Andes a oeste e Dorsal Mesoatlântica a leste), o que garante extraordinária estabilidade tectônica."
    ),
    (
        "Embora não possua vulcões ativos hoje, o Brasil viveu um dos maiores episódios de vulcanismo basáltico do planeta na Bacia do Paraná. Qual solo fértil originou-se do intemperismo dessas lavas?",
        [
            "A Terra Roxa.",
            "O Podzol arenoso ácido.",
            "O Massapê litorâneo puro.",
            "A Areia quartzosa estéril.",
            "O Salgadio cárstico calcário."
        ],
        "A",
        "O derrame basáltico da Serra Geral (Mesozoico) cobriu o Centro-Sul do Brasil. A alteração e intemperismo dessas rochas ígneas vulcânicas deram origem à chamada 'Terra Roxa', solo extremamente fértil e rico em ferro."
    ),
    (
        "Como se explicam os pequenos tremores de terra que ocorrem esporadicamente no Brasil (como em Minas Gerais, Ceará e Rio Grande do Norte)?",
        [
            "Pelo alívio de tensões compressivas intraplaca que reativam antigas falhas geológicas pré-cambrianas no interior da placa.",
            "Pela colisão diária da Placa Sul-Americana contra a Placa Australiana no meio do Pantanal mato-grossense.",
            "Pela explosão de poços de petróleo submarinos que provocam ondas de calor que racham o asfalto das cidades.",
            "Pela passagem de ventos fortes de tempestades de verão que empurram os morros de terra em direção aos rios.",
            "Pela atividade subterrânea de vulcões de lava ácida ativos sob as praias de Fortaleza e Natal."
        ],
        "A",
        "A Placa Sul-Americana sofre compressão leste-oeste contínua. Essa tensão interna acumula-se e é aliviada por pequenos movimentos em falhas geológicas antigas do embasamento cristalino brasileiro, gerando microssismos locais."
    ),
    (
        "Qual instrumento científico é utilizado por geofísicos para detectar, registrar e quantificar a passagem de ondas sísmicas através da crosta terrestre?",
        [
            "O sismógrafo.",
            "O barômetro de mercúrio.",
            "O anemômetro de conchas.",
            "O higrômetro de bulbo úmido.",
            "O galvanômetro térmico solar."
        ],
        "A",
        "O sismógrafo registra o movimento do solo provocado por ondas sísmicas através de um sistema de massa inercial suspensa acoplada a sensores eletromagnéticos de alta precisão."
    ),
    (
        "Qual é a primeira onda sísmica de corpo a atingir uma estação sismológica após o rompimento de uma falha tectônica?",
        [
            "A Onda P (Primária), que é longitudinal e viaja com maior velocidade nas rochas da Terra.",
            "A Onda S (Secundária), que é transversal e não se propaga em meio gasoso ou líquido.",
            "A Onda Rayleigh, que se move em elipses verticais apenas na grama dos pastos.",
            "A Onda de Love, que ondula lateralmente a superfície dos lagos e represas.",
            "A Onda acústica aérea, audível apenas por animais carnívoros selvagens."
        ],
        "A",
        "As ondas P (Primárias) são ondas longitudinais de compressão e descompressão que viajam mais rapidamente através de rochas sólidas (tipicamente 5 a 8 km/s), chegando sempre em primeiro lugar aos sismógrafos."
    )
]

questoes_intermediarias = [
    (
        "A velocidade média de deslocamento das placas tectônicas varia entre 2 e 10 centímetros por ano. Essa taxa geodinâmica é comparável, em escala cotidiana humana, à velocidade de:",
        [
            "Crescimento contínuo das unhas das mãos de um ser humano saudável.",
            "Deslocamento horizontal de aviões supersônicos comerciais em velocidade de cruzeiro.",
            "Voo migratório de andorinhas cruzando oceanos durante as estações do ano.",
            "Corrida rápida de um leopardo africano perseguindo sua presa na savana.",
            "Escoamento turbulento das águas nas Cataratas do Iguaçu durante cheias fluviais."
        ],
        "A",
        "As taxas de deriva das placas tectônicas (2 a 10 cm/ano) coincidem notavelmente com a velocidade média de crescimento das unhas humanas, demonstrando como processos geológicos monumentais operam em escalas temporais imperceptíveis no dia a dia."
    ),
    (
        "O Himalaia, onde se situa o Monte Everest, é a cadeia de montanhas mais alta do planeta. Qual processo tectônico originou essa monumental formação e mantém sua elevação contínua?",
        [
            "A colisão convergente entre duas placas continentais de baixa densidade (Placa Indiana e Placa Euroasiática), impedindo a subducção e gerando enrugamento orogênico.",
            "O afastamento divergente de placas que abriu um abismo preenchido por cinzas vulcânicas leves.",
            "O deslizamento transformante suave da Placa Africana sobre o leito arenoso do Golfo Pérsico.",
            "O derretimento do manto terrestre sob o Tibete que empurrou as rochas por pressão de vapor de água.",
            "A atração gravitacional da Lua que puxa as rochas graníticas para cima durante as luas cheias."
        ],
        "A",
        "Como a crosta continental da Índia e da Eurásia é leve e espessa, nenhuma das duas consegue mergulhar no manto. O resultado da colisão frontal contínua é o enrugamento e espessamento orogênico da crosta, erguendo o Himalaia."
    ),
    (
        "Considere as seguintes afirmativas sobre a física e a química do vulcanismo:\nI. Magmas ricos em sílica tendem a ser mais viscosos, aprisionando gases e favorecendo erupções violentas e explosivas.\nII. Magmas basálticos pobres em sílica são fluidos e geram erupções predominantemente efusivas com rios de lava incandescentes.\nIII. O Círculo de Fogo do Pacífico é dominado exclusivamente por vulcanismo efusivo suave e ausência de tremores.\nEstá correto o que se afirma em:",
        [
            "I e II, apenas.",
            "I, II e III.",
            "II e III, apenas.",
            "I e III, apenas.",
            "Nenhuma das afirmativas."
        ],
        "A",
        "A afirmativa III está incorreta porque o Círculo de Fogo é a região mais perigosa do planeta exatamente pela predominância de magmas andesíticos viscosos associados a zonas de subducção, gerando erupções altamente explosivas e violentos terremotos."
    ),
    (
        "A Teoria do Rebote Elástico, proposta pelo geofísico Harry Fielding Reid em 1910 após o grande terremoto de San Francisco, descreve a gênese mecânica dos abalos sísmicos como:",
        [
            "O acúmulo gradual de deformação elástica nas rochas ao longo de décadas até a ruptura abrupta da falha, liberando energia acumulada em frações de segundo.",
            "A explosão química de depósitos subterrâneos de carvão vegetal em contato com a água de lençóis freáticos.",
            "A queda livre de blocos de granito do teto de cavernas subterrâneas provocada pela erosão eólica interna.",
            "O colapso da crosta terrestre induzido pelo peso excessivo de grandes represas hidrelétricas nos polos.",
            "A expansão térmica dos oceanos que empurra os continentes para o centro da Terra como uma mola."
        ],
        "A",
        "O rebote elástico estabelece que o atrito impede o deslizamento contínuo das placas, fazendo a rocha se deformar elasticamente como uma mola até atingir o limite de ruptura; ao quebrar, ela salta de volta à posição de repouso, irradiando ondas sísmicas."
    ),
    (
        "Por que as Ondas S (Secundárias ou Transversais) são incapazes de se propagar através do núcleo externo da Terra, revelando sua natureza líquida aos geofísicos?",
        [
            "Porque os líquidos não oferecem resistência mecânica à deformação por cisalhamento (módulo de cisalhamento nulo), impedindo a sustentação de ondas mecânicas transversais.",
            "Porque a temperatura do núcleo externo converte todas as ondas de som em calor radiativo instantaneamente.",
            "Porque o ferro líquido reflete as ondas mecânicas transformando-as em feixes de luz visível fosforescente.",
            "Porque as ondas secundárias são absorvidas pela gravidade magnética da Lua antes de chegarem ao núcleo.",
            "Porque o núcleo externo é formado por vácuo absoluto desprovido de qualquer átomo ou matéria em vibração."
        ],
        "A",
        "As ondas S são puramente transversais e dependem da força de restituição por cisalhamento para se propagarem. Como os fluidos (líquidos e gases) têm módulo de rigidez ou cisalhamento igual a zero, as ondas S não conseguem atravessar o núcleo externo líquido da Terra, gerando a famosa 'zona de sombra das ondas S'."
    ),
    (
        "Na Escala de Magnitude de Momento (Mw), o aumento de 1 unidade inteira de magnitude (por exemplo, de magnitude 6,0 para 7,0) acarreta um aumento na energia mecânica liberada de aproximadamente:",
        [
            "32 vezes.",
            "2 vezes.",
            "10 vezes.",
            "100 vezes.",
            "1.000 vezes."
        ],
        "A",
        "Por ser uma escala logarítmica com base na energia dissipada (onde log E é proporcional a 1,5 M), a cada incremento de 1 unidade de magnitude, a energia física liberada pelo terremoto multiplica-se por 10^1,5 ≈ 31,6 (cerca de 32 vezes). Um aumento de 2 unidades representa cerca de 1.000 vezes mais energia."
    ),
    (
        "Ao navegar em mar aberto e profundo (a mais de 4.000 metros de profundidade), por que os tripulantes de uma embarcação raramente percebem a passagem de um tsunami devastador?",
        [
            "Porque em águas profundas a onda possui amplitude vertical muito pequena (menos de 1 metro) e um colossal comprimento de onda (dezenas a centenas de quilômetros).",
            "Porque o tsunami se move apenas no fundo do mar sem afetar a camada superficial da água dos oceanos.",
            "Porque os navios de ferro repelem as ondas marés por indução de campos eletromagnéticos nos motores.",
            "Porque a velocidade do tsunami em alto-mar cai para menos de 1 quilômetro por hora tornando a onda imperceptível.",
            "Porque em mar aberto o tsunami se converte em vapor de água quente que sobe para as nuvens estratosféricas."
        ],
        "A",
        "Em águas oceânicas profundas, o tsunami viaja a altíssima velocidade (700 a 800 km/h), mas sua colossal energia está distribuída em um comprimento de onda de centenas de quilômetros com amplitude vertical de apenas algumas dezenas de centímetros, sendo indetectável a olho nu em navios."
    ),
    (
        "O que ocorre fisicamente com a frente de onda de um tsunami quando ela transita de águas oceânicas profundas para a zona costeira rasa?",
        [
            "O atrito com o leito marinho desacelera a base da onda, o comprimento de onda encurta drasticamente e a altura empilha-se verticalmente para conservar o fluxo de energia.",
            "A velocidade da onda atinge a velocidade da luz evaporando as águas da praia por atrito térmico com as pedras.",
            "A onda divide-se em milhares de pequenos redemoinhos estáticos que afundam a areia da praia sem gerar elevação do mar.",
            "A energia mecânica do tsunami transforma-se em petróleo cru viscoso que flutua pacificamente sobre as rochas litorâneas.",
            "O mar congela instantaneamente formando uma muralha de gelo fixo que protege as casas contra inundações."
        ],
        "A",
        "Pela equação da velocidade de ondas em águas rasas (v = √(g·h)), à medida que a profundidade (h) diminui perto da costa, a velocidade cai; para manter o fluxo de energia mecânica constante, a onda sofre empilhamento ('shoaling'), reduzindo seu comprimento e erguendo paredes de água de dezenas de metros."
    ),
    (
        "Como a sismologia utiliza a diferença entre o tempo de chegada das ondas P (primárias) e das ondas S (secundárias) registradas em uma estação para localizar um terremoto?",
        [
            "A diferença temporal (ts - tp) é diretamente proporcional à distância entre a estação sismológica e o foco sísmico, pois as ondas P viajam com maior velocidade do que as ondas S.",
            "A subtração dos tempos indica a temperatura interna da lava na cratera do vulcão mais próximo.",
            "A divisão dos tempos permite calcular o número exato de habitantes que sentiram o tremor na superfície.",
            "A soma dos tempos de chegada revela se o terremoto ocorreu durante o dia ou durante a noite solar.",
            "A diferença de tempo mede a quantidade de gás carbônico dissolvido na água dos rios daquela região."
        ],
        "A",
        "Como as ondas P viajam significativamente mais rápido que as ondas S, quanto mais distante a estação estiver do epicentro, maior será o atraso com que as ondas S chegam após as ondas P (Δt = d/vs - d/vp). Com três estações sismológicas, triangula-se a posição exata do epicentro."
    ),
    (
        "O que são os chamados 'Pontos Quentes' (Hotspots) e como eles explicam o surgimento de cadeias lineares de ilhas vulcânicas no interior de placas oceânicas (como o Arquipélago do Havaí)?",
        [
            "São plumas térmicas estacionárias originadas no manto profundo; conforme a placa litosférica desliza sobre a pluma fixa, forma-se uma trilha de edifícios vulcânicos alinhados por idade.",
            "São fogueiras acesas por marinheiros em atóis desabitados que provocaram a fusão das rochas basálticas da ilha.",
            "São buracos abertos pelo impacto de cometas metálicos que giram no fundo do mar aquecendo a água costeira.",
            "São áreas onde a gravidade da Terra é nula, permitindo que a água do mar empurre o magma para fora da crosta.",
            "São regiões onde a espessura da crosta atinge mil quilômetros, impedindo qualquer erupção efusiva moderna."
        ],
        "A",
        "Um hotspot é uma anomalia térmica fixa no manto profundo. Conforme a placa tectônica se move continuamente sobre essa pluma mantélica estacionária, novos vulcões são gerados periodicamente em linha; os mais velhos afastam-se da pluma, tornam-se inativos e sofrem erosão, formando uma cadeia vulcânica linear sequencial."
    ),
    (
        "Qual é a característica distintiva dos derrames basálticos de fissura (como os derrames da Bacia do Paraná no Brasil e dos Trapps do Decã na Índia) em comparação com vulcões cônicos convencionais?",
        [
            "O magma altamente fluido extravasa por extensas e profundas fendas na crosta em escala continental, inundando milhares de quilômetros quadrados com sucessivas camadas horizontais de lava basáltica.",
            "O magma é tão viscoso que se acumula em uma única agulha rochosa de cem quilômetros de altitude.",
            "A lava é ejetada para fora da atmosfera em direção à órbita lunar sem entrar em contato com o solo.",
            "O vulcanismo de fissura ocorre exclusivamente sob o manto de gelo permanente do polo sul da Terra.",
            "A rocha fundida é constituída puramente por ouro e prata metálica sem presença de silício ou ferro."
        ],
        "A",
        "Nos grandes platôs basálticos (trapps), a crosta racha em fendas de dezenas de quilômetros de extensão, e lavas basálticas muito fluidas escorrem cobrindo bacias inteiras em camadas sobrepostas, sem a necessidade de um cone centralizado."
    ),
    (
        "Como o sistema de 'Isolamento de Base Sísmico' protege arranha-céus modernos em cidades sujeitas a terremotos violentos (como Tóquio e Santiago)?",
        [
            "Ele desacopla mecanicamente a fundação do edifício do solo em movimento por meio de blocos de borracha elastomérica e amortecedores, absorvendo grande parte da energia das ondas sísmicas.",
            "Ele conecta o prédio ao núcleo da Terra por meio de cabos de aço maciço impedindo qualquer vibração lateral.",
            "Ele utiliza hélices gigantes no telhado para erguer o prédio no ar enquanto a terra treme embaixo.",
            "Ele transforma as paredes do edifício em espelhos transparentes que refratam as ondas mecânicas do solo.",
            "Ele congela o subsolo do edifício com nitrogênio líquido transformando a terra em um bloco rochoso estático."
        ],
        "A",
        "O isolamento de base interpõe mancais deformáveis de borracha e amortecedores hidráulicos entre o solo e as fundações do edifício. Durante o tremor, o solo desloca-se bruscamente, mas os amortecedores absorvem a energia, de modo que a estrutura do edifício oscila suavemente com acelerações muito reduzidas."
    ),
    (
        "Por que as regiões montanhosas situadas sobre zonas de subducção (como os Andes) apresentam intensa atividade vulcânica com lavas andesíticas, ricas em gases dissolvidos?",
        [
            "Porque a placa oceânica subduzida carrega água marinha e sedimentos para as profundezas do manto; os voláteis reduzem o ponto de fusão das rochas e enriquecem o magma resultante com sílica e vapor de água sob extrema pressão.",
            "Porque as montanhas atraem o calor solar durante o verão provocando a fusão do granito superficial.",
            "Porque os animais que pastam nas montanhas aceleram a oxigenação do manto rochoso por respiração pulmonar.",
            "Porque o gelo dos cumes desce pelas cavernas subterrâneas e entra em combustão nuclear ao encontrar o manto de ferro.",
            "Porque a ausência de árvores nos Andes enfraquece a crosta permitindo que o núcleo líquido atinja a superfície."
        ],
        "A",
        "A água aprisionada nos minerais hidratados da crosta oceânica subduzida atua como fundente, baixando o ponto de fusão do manto peridotítico subjacente; o magma resultante sobe, assimila rochas continentais graníticas, tornando-se andesítico/riolítico rico em sílica e água sob alta pressão."
    ),
    (
        "No Nordeste brasileiro, a cidade de João Câmara (RN) registrou na década de 1980 uma das mais notórias sequências de sismos intraplaca do país, com magnitude de até 5,1 Mw. Qual fator geológico local explica a concentração de abalos nessa área?",
        [
            "A reativação tectônica da Falha de Samambaia, uma fratura geológica antiga na crosta submetida aos esforços de compressão intraplaca leste-oeste da Placa Sul-Americana.",
            "O nascimento de uma nova fossa oceânica de subducção que está engolindo o estado do Rio Grande do Norte.",
            "A erupção explosiva de uma câmara magmática de lava riolítica situada a cem metros da praça central.",
            "O atrito mecânico causado pela extração de sal marinho nas salinas costeiras que quebrou o relevo da região.",
            "A rotação inversa do eixo magnético da Terra que ocorreu exclusivamente no interior nordestino."
        ],
        "A",
        "A Falha de Samambaia é uma falha transcorrente antiga no embasamento cristalino potiguar. As tensões tectônicas que atuam na Placa Sul-Americana reativam essa descontinuidade mecânica, provocando pequenos escorregamentos e enxames sísmicos locais."
    ),
    (
        "Qual é a diferença fundamental entre uma 'Fossa Oceânica' e uma 'Dorsal Oceânica' no contexto da Tectônica de Placas?",
        [
            "A fossa é uma depressão abissal profunda formada em limites convergentes de destruição de crosta por subducção, enquanto a dorsal é uma cordilheira montanhosa submarina em limites divergentes de geração de nova crosta.",
            "A fossa é um vulcão de fogo na praia e a dorsal é uma planície de areia seca no topo dos continentes.",
            "A fossa é uma ilha arenosa formada por corais e a dorsal é uma caverna escura no interior do manto líquido.",
            "A fossa situa-se apenas na Antártida e a dorsal situa-se exclusivamente no meio do Mar Mediterrâneo.",
            "Ambas são depressões artificiais cavadas pela navegação mercante para passagem de navios cargueiros."
        ],
        "A",
        "As fossas oceânicas marcam os locais onde a litosfera oceânica flexiona e mergulha de volta ao manto em zonas de subducção convergentes (profundidades de até 11 km); as dorsais meso-oceânicas são cadeias de montanhas com fendas centrais onde novas rochas vulcânicas são expelidas em limites divergentes."
    ),
    (
        "Em sismologia, o que expressa o conceito de 'Período Fundamental de Vibração' de um edifício e por que a ressonância com as ondas sísmicas é tão perigosa para a integridade de uma construção civil?",
        [
            "Se o período de oscilação do edifício coincidir com a frequência dominante das ondas sísmicas do solo, ocorre ressonância mecânica, amplificando as oscilações e podendo levar ao colapso estrutural da edificação.",
            "O período de vibração mede o tempo que as lâmpadas do prédio levam para queimar após o tremor sísmico.",
            "A ressonância faz com que a gravidade dentro dos apartamentos caia a zero soltando os móveis no teto.",
            "O período fundamental calcula o tempo que os bombeiros levam para chegar ao epicentro de um sismo raso.",
            "A ressonância é benéfica pois transforma as vigas de concreto em borracha flexível imune a qualquer trinca."
        ],
        "A",
        "Cada estrutura possui uma frequência natural de oscilação que depende de sua rigidez, massa e altura. Se o solo vibrar na mesma frequência (efeito de ressonância), a amplitude das vibrações multiplica-se drasticamente, exercendo esforços cortantes que superam a resistência dos materiais e causam o desabamento."
    ),
    (
        "Por que as ilhas oceânicas brasileiras de Fernando de Noronha, Trindade e Martim Vaz não são formadas por recifes de corais puros sobre a areia, mas sim por rochas ígneas vulcânicas?",
        [
            "Porque são topos emersos de antigos e imponentes edifícios vulcânicos submarinos extintos há milhões de anos associados a antigas plumas térmicas e fraturas oceânicas.",
            "Porque foram construídas com blocos de basalto transportados em navios pelos navegadores portugueses no século XVI.",
            "Porque os corais do Atlântico produzem lava quente para se protegerem da água fria das profundezas marinhas.",
            "Porque resultaram da colisão entre a Placa Africana e o litoral da Bahia durante o ciclo do ouro colonial.",
            "Porque a crosta sob as ilhas é composta puramente por carvão mineral que entrou em combustão espontânea."
        ],
        "A",
        "As ilhas oceânicas do Brasil são o cume de montanhas vulcânicas oceânicas que se ergueram do fundo do Atlântico devido ao magmatismo associado a hotspots ou zonas de fratura da litosfera oceânica, hoje totalmente extintos."
    ),
    (
        "O que caracteriza a chamada 'Zona de Subducção' em termos de balanço global de massa e volume da litosfera do planeta Terra?",
        [
            "Ela equilibra a geração de nova crosta que ocorre nas dorsais oceânicas, reciclando a litosfera velha e fria de volta ao manto para manter a área superficial da Terra constante.",
            "Ela faz com que a Terra aumente de diâmetro a cada ano em centenas de quilômetros de novas rochas.",
            "Ela remove a água dos oceanos jogando-a no núcleo líquido para manter o planeta aquecido.",
            "Ela transforma a crosta continental em poeira gasosa que escapa para a órbita de Júpiter.",
            "Ela gera diamantes nas fossas abissais que diminuem o peso do planeta no Sistema Solar."
        ],
        "A",
        "Como a Terra não está inflando nem diminuindo de tamanho, a taxa global de geração de nova litosfera nas dorsais meso-oceânicas divergentes é rigorosamente compensada pela destruição e reciclagem da litosfera nas zonas de subducção convergentes."
    ),
    (
        "Por que a Falha de San Andreas, na Califórnia, é classificada como um limite transformante de alta periculosidade sísmica?",
        [
            "Porque a Placa do Pacífico desliza lateralmente em direção ao noroeste contra a Placa Norte-Americana, acumulando gigantescas tensões que geram terremotos rasos com epicentros em áreas metropolitanas densamente povoadas.",
            "Porque ela é um abismo com mais de cem quilômetros de largura por onde a lava escorre diariamente para as cidades.",
            "Porque a falha é dominada por erupções piroclásticas que lançam cinzas tóxicas sobre o estado de Nova York.",
            "Porque o mar da Califórnia afundou completamente no interior da falha deixando o solo totalmente seco e árido.",
            "Porque ela é uma cratera de meteorito recente que ainda se encontra incandescente e emanando radiação UV pura."
        ],
        "A",
        "A Falha de San Andreas é uma falha transcorrente continental ativa. Como os hipocentros dos terremotos transformantes são muito rasos (poucos quilômetros de profundidade), a energia das ondas sísmicas atinge a superfície com baixíssima atenuação, expondo cidades como Los Angeles e San Francisco a riscos gravíssimos."
    ),
    (
        "Qual é a importância do monitoramento geodésico de alta precisão por satélites (como o GPS diferencial) para a moderna ciência da tectônica de placas?",
        [
            "Ele permite medir diretamente, com precisão milimétrica em tempo real, a velocidade e o vetor de deslocamento relativo entre as placas tectônicas na superfície da Terra.",
            "Ele serve exclusivamente para ligar as lanternas dos sismógrafos quando a luz do Sol se põe nos desertos.",
            "Ele controla o aquecimento do núcleo da Terra emitindo ondas de rádio para diminuir a pressão da lava.",
            "Ele altera a rota dos terremotos desviando as ondas sísmicas para áreas desabitadas dos oceanos.",
            "Ele recalcula a massa do Sol para garantir que o planeta não escape de sua órbita gravitacional."
        ],
        "A",
        "Redes de receptores GPS geodésicos fixados em rochas matrizes ao redor do mundo medem o deslocamento milimétrico contínuo dos continentes ano após ano, confirmando empiricamente as velocidades e direções previstas pela teoria da tectônica de placas."
    )
]

questoes_dificeis = [
    (
        "Em uma zona de subducção onde a litosfera oceânica de Nazca mergulha sob a litosfera continental Sul-Americana, a ocorrência de sismos distribui-se espacialmente em um plano inclinado que desce desde a fossa oceânica até profundidades superiores a 600 km no manto. Com base na geofísica das zonas de subducção, qual modelo elucida a geometria e a mecânica dessa distribuição sísmica?",
        [
            "A Zona de Benioff-Wadati, que delineia com precisão a placa litosférica rígida e relativamente fria mergulhando no manto, onde as tensões de cisalhamento e as transformações polimórficas de fase mantêm o comportamento rúptil em profundidade.",
            "A Lei de Boyle-Mariotte, que prevê a explosão espontânea de bolsas de vapor de água marinha superaquecidas no interior de cavernas graníticas.",
            "O Ciclo de Carnot, que demonstra o congelamento termodinâmico do manto mantendo o assoalho marinho totalmente rígido e imóvel.",
            "A Teoria da Gravitação Universal de Newton, que exige que os sismos ocorram apenas quando a Lua estiver no perigeu de sua órbita.",
            "O Modelo de Dalton, que postula que as rochas profundas são esferas maciças indivisíveis que não sofrem qualquer tipo de deformação mecânica."
        ],
        "A",
        "Identificação da Zona de Benioff-Wadati como o plano sismicamente ativo inclinado que mapeia a trajetória tridimensional da placa oceânica em subducção.",
        "Compreensão dos mecanismos geofísicos: a placa fria preserva rigidez suficiente para deformação rúptil e liberação de ondas sísmicas mesmo a centenas de quilômetros de profundidade, associada a tensões internas de desidratação e transições mineralógicas metamórficas."
    ),
    (
        "O megaterremoto de Tohoku em 2011 no Japão atingiu magnitude 9,1 Mw e liberou energia suficiente para deslocar o eixo de rotação da Terra em cerca de 17 centímetros e encurtar a duração do dia em 1,8 microssegundo. Sob a ótica da física rotacional e da conservação do momento angular, qual mecanismo físico fundamenta essa alteração geodésica planetária?",
        [
            "A subducção da crosta empurrou massas rochosas de densidade elevada para o fundo e aproximou a distribuição de massa terrestre do eixo de rotação, diminuindo o Momento de Inércia (I) global e aumentando a velocidade angular da Terra (L = I·ω constante).",
            "A quebra da falha fez o mar evaporar completamente no hemisfério norte, diminuindo a atração gravitacional do Sol sobre os polos da Terra.",
            "A onda de choque mecânica colidiu contra a órbita da Lua, empurrando o satélite para mais longe e acelerando os relógios atômicos dos satélites GPS.",
            "O tremor reverteu instantaneamente os polos magnéticos do planeta, invertendo o sentido de rotação terrestre de oeste-leste para leste-oeste por alguns minutos.",
            "A energia sísmica foi absorvida pela estratosfera, gerando ventos iônicos que frearam as marés e aumentaram a duração das noites polares."
        ],
        "A",
        "Aplicação do princípio físico fundamental da Conservação do Momento Angular (L = I·ω) para um sistema termodinamicamente isolado no espaço como o planeta Terra.",
        "Demonstração mecânica: a redistribuição geométrica de massa induzida pela subsidência de blocos densos no manto diminuiu ligeiramente o momento de inércia da Terra (I), resultando em uma velocidade de rotação angular (ω) infinitesimalmente maior e um encurtamento microscópico do dia solar."
    ),
    (
        "Dois sismos com hipocentros rasos ocorrem em regiões distintas:\nSismo X: magnitude 6,0 Mw, ocorrido a 10 km de profundidade sob uma metrópole com construções sem projeto sismorresistente sobre solos sedimentares moles;\nSismo Y: magnitude 8,0 Mw, ocorrido a 10 km de profundidade sob um deserto rochoso desabitado formado por embasamento granítico maciço.\nAo avaliar os registros sismológicos e os impactos territoriais, qual análise técnica diferencia com precisão a magnitude da intensidade dos dois eventos?",
        [
            "O Sismo Y liberou aproximadamente 1.000 vezes mais energia mecânica na fonte do que o Sismo X (maior magnitude), porém o Sismo X registrou intensidade máxima muito superior na Escala Mercalli Modificada (MM X a XII) devido à densidade urbana e ao efeito de amplificação sísmica do solo sedimentar mole.",
            "O Sismo X liberou maior energia física total porque as construções de concreto amplificam as ondas sonoras no interior dos apartamentos residenciais.",
            "Ambos os sismos apresentaram exatamente a mesma intensidade na escala Mercalli porque a profundidade hipocentral é idêntica nos dois casos.",
            "O Sismo Y registrou intensidade zero na fonte porque a magnitude de um terremoto é calculada com base no valor financeiro dos imóveis atingidos.",
            "O solo granítico do deserto no Sismo Y liquefez-se transformando as rochas em areia movediça e elevando a escala Mercalli acima de XX."
        ],
        "A",
        "Distinção quantitativa da energia física na fonte: a cada 2 graus de magnitude Mw, a energia liberada multiplica-se por 10^(1,5 × 2) = 10^3 = 1.000 vezes, confirmando que Y foi energeticamente colossal em relação a X.",
        "Avaliação dos efeitos locais (Intensidade Mercalli): a intensidade avalia os danos na superfície, que dependem da proximidade populacional, vulnerabilidade construtiva e do tipo de substrato geológico (solos sedimentares sofrem ressonância e amplificação de ondas, multiplicando a destruição de X)."
    ),
    (
        "Durante grandes abalos sísmicos em regiões costeiras ou ribeirinhas, camadas de solos arenosos saturados em água podem sofrer o fenômeno catastrófico denominado 'Liquefação do Solo'. Qual mecanismo geotécnico e físico explica a perda instantânea de sustentação do terreno durante o tremor?",
        [
            "A passagem das ondas sísmicas de cisalhamento gera ciclos rápidos de compressão que aumentam a pressão da água nos poros do solo (poropressão neutra), anulando a tensão efetiva intergranular e fazendo o solo comportar-se subitamente como um líquido viscoso denso.",
            "O tremor sísmico atinge a temperatura de fusão da sílica, transformando os grãos de quartzo da areia em vidro derretido incandescente.",
            "A água subterrânea sofre eletrólise espontânea gerando bolhas de gás hidrogênio que suspendem as casas no ar como balões.",
            "A gravidade do solo é neutralizada pela passagem da onda P, fazendo com que a terra firme seja expulsa para o espaço atmosférico.",
            "As raízes das árvores soltam-se da terra firme e liberam óleos vegetais que lubrificam os edifícios fazendo-os tombar sem rachaduras."
        ],
        "A",
        "Caracterização mecânica dos solos granulares não coesos saturados (Lei de Terzaghi: σ' = σ - u).",
        "Demonstração do colapso de sustentação: sob deformações cíclicas dinâmicas induzidas pelas ondas sísmicas, a poropressão da água intersticial (u) iguala a tensão total (σ), reduzindo a tensão efetiva entre os grãos de areia a zero (σ' = 0) e eliminando completamente a resistência ao cisalhamento do maciço."
    ),
    (
        "A análise comparativa entre as curvas tempo-distância das ondas P e S revela a existência de uma 'Zona de Sombra das Ondas P' entre 104° e 140° de distância angular a partir do epicentro. Qual descontinuidade geofísica interna da Terra é responsável direta pela geração dessa zona de sombra?",
        [
            "A Descontinuidade de Gutenberg (fronteira entre o manto e o núcleo externo líquido), onde a drástica redução da velocidade das ondas P e a refração abrupta para dentro desviam os raios sísmicos para ângulos superiores a 140°.",
            "A Descontinuidade de Mohorovičić (Moho), que reflete 100% de todas as ondas sísmicas impedindo que penetrem abaixo de 30 km de profundidade.",
            "A Descontinuidade de Lehmann, que transforma ondas longitudinais em feixes de radiação infravermelha no centro do núcleo de ferro sólido.",
            "A camada de ozônio na estratosfera, que atua como um teto acústico espelhado repelindo as vibrações mecânicas da litosfera.",
            "A fronteira entre o Oceano Pacífico e o Oceano Atlântico, que bloqueia o movimento de partículas rochosas por pressão hidrostática."
        ],
        "A",
        "Identificação da Descontinuidade de Gutenberg a cerca de 2.890 km de profundidade, marcando a transição do manto silicatado para o núcleo externo fluido de ferro-níquel.",
        "Compreensão do mecanismo de refração sísmica (Lei de Snell): ao entrar no núcleo externo líquido com densidade mais alta e menor módulo de incompressibilidade, a velocidade da onda P sofre uma queda brutal (de ~13,7 km/s para ~8,1 km/s), refratando fortemente para o interior e deixando a faixa entre 104° e 140° sem recepção direta de ondas P."
    ),
    (
        "Em limites convergentes continente-continente, como no choque orogênico entre o Subcontinente Indiano e a Placa Euroasiática, geólogos constatam a quase total ausência de vulcanismo ativo associado às maiores elevações da Terra. Qual justificativa geodinâmica fundamenta a ausência de câmaras magmáticas e vulcões no Himalaia?",
        [
            "A crosta continental de ambos os blocos é espessa e de baixa densidade relativa, impedindo o mergulho contínuo de rochas para as profundezas quentes do manto com água (sem subducção ativa prolongada de placas oceânicas hidratadas).",
            "A altitude extrema do Himalaia congela o magma na câmara subterrânea impedindo que ele suba por pressão hidrostática fria.",
            "A Placa Indiana é formada por rochas de diamante maciço que absorvem todo o calor interno da Terra sem se fundirem.",
            "A atmosfera rarefeita do Tibete exerce uma sucção magnética que puxa o magma para a atmosfera da Sibéria.",
            "A colisão continental transforma as rochas magmáticas em gás hélio puro que se dispersa no espaço interplanetário."
        ],
        "A",
        "Diferenciação estrutural entre convergência oceânico-continental (com subducção de litosfera basáltica hidratada geradora de magma) e convergência continente-continente.",
        "Conclusão geodinâmica: no choque entre massas continentais espessas (crosta sialica de ~70 km), a ausência de subducção contínua de crosta oceânica rica em sedimentos aquosos impede a fusão parcial mantélica por influxo de fluidos (flux melting), inviabilizando o vulcanismo ativo contemporâneo no Himalaia."
    ),
    (
        "Um sismólogo analisa um sismograma trifásico (três componentes: Norte-Sul, Leste-Oeste e Vertical) registrado a 2.500 km de um epicentro. Observa-se que as Ondas P chegam com movimento inicial de compressão no componente vertical (movimento para cima). Qual interpretação do mecanismo focal (modelo de falhamento de 'bola de praia') é deduzida dessa primeira polaridade de movimento?",
        [
            "O sismo teve origem em uma falha tectônica com regime compressivo (falha inversa ou empurrão), em que o bloco do teto cavalgou sobre o bloco da lapa empurrando a rocha circundante para cima.",
            "O sismo ocorreu por gravidade estática pura provocada pela queda de um meteorito de ferro no leito oceânico profundo.",
            "A falha tectônica abriu-se como um poço vazio sem atrito puxando a estação sismológica para o interior do manto rochoso.",
            "A onda sísmica foi gerada pela atração eletrostática de nuvens de chuva ácida carregadas de íons de enxofre.",
            "O instrumento de registro estava quebrado, pois ondas P produzem exclusivamente movimentos horizontais laterais."
        ],
        "A",
        "Compreensão dos quadrantes de polaridade da primeira onda P nos mecanismos focais sismológicos (quadrantes compressivos versus dilatacionais).",
        "Inferência mecânica: o registro de primeiro movimento ascendente (compressão) no quadrante do sismograma indica alívio de esforço compressivo associado a falhas inversas de empurrão típicas de ambientes tectônicos colisionais."
    ),
    (
        "O arquipélago vulcânico do Havaí localiza-se a milhares de quilômetros de qualquer borda de placas tectônicas. Ao longo da cadeia submarina Havaí-Imperador, observa-se que as ilhas mais antigas (como Kauai e os atóis de Midway) situam-se a noroeste e estão inativas, enquanto os vulcões ativos (como Kilauea e Mauna Loa) localizam-se na porção sudeste. Adicionalmente, há uma inflexão de 60° na trajetória da cadeia datada em 47 milhões de anos. O que esse padrão geológico comprova?",
        [
            "O deslocamento contínuo da Placa do Pacífico para noroeste sobre uma pluma mantélica profunda fixa, com uma mudança histórica na direção de deriva da placa ocorrida no Eoceno.",
            "O movimento circular do centro magnético da Terra que gira em torno da linha do equador a cada cem anos solares.",
            "A ação de correntes marinhas superficiais que arrastam as ilhas montanhosas sobre o assoalho oceânico arenoso.",
            "A explosão sucessiva de poços de petróleo submarinos que criaram crateras artificiais em linha reta.",
            "O resfriamento gradual do manto terrestre a partir do polo norte em direção ao polo sul em escala milenar."
        ],
        "A",
        "Análise do traço geocronológico de um hotspot intraplaca: a idade das lavas basálticas aumenta monotonicamente de sudeste para noroeste, comprovando o deslocamento rígido da placa litosférica sobre a fonte magmática mantélica estacionária.",
        "Interpretação da curva Havaí-Imperador: a mudança angular abrupta no alinhamento da cadeia submersa constitui um dos registros mais elegantes da reorganização cinemática global das placas tectônicas no Terciário inicial."
    ),
    (
        "Considere as características petrológicas e reológicas do manto terrestre. Embora a astenosfera esteja em estado sólido (e não líquido, exceto por frações mínimas de fusão parcial de menos de 1% a 2%), ela é capaz de fluir plasticamente ao longo de milhões de anos. Qual fenômeno da física da matéria condensada governa esse comportamento dúctil em sólidos cristalinos em altas temperaturas?",
        [
            "A deformação por fluência (creep) em alta temperatura promovida pela difusão e migração de discordâncias e vacâncias na rede cristalina dos minerais silicáticos (como a olivina).",
            "A sublimação instantânea dos minerais em gases voláteis que condensam em seguida como pedras maciças.",
            "A fissão nuclear espontânea do silício e do magnésio que transforma as rochas em mercúrio metálico líquido condutor.",
            "A perda total de gravidade no manto que permite às moléculas orbitarem livremente como átomos de gás no vácuo.",
            "A quebra mecânica das ligações de hidrogênio gerando pontes de gelo molecular viscoso no interior do magma."
        ],
        "A",
        "Compreensão do estado reológico do manto: sob temperaturas homólogas elevadas (T/Tfusão > 0,5) e altíssimas pressões confinantes, rochas sólidas não quebram de forma frágil, mas deformam-se plasticamente por fluência no estado sólido.",
        "Identificação dos mecanismos microscópicos de deformação cristalina: a movimentação de defeitos lineares (discordâncias) e a difusão atômica em escala de rede cristalina na olivina viabilizam a convecção vigorosa do manto em escalas de tempo de milhões de anos sem fusão generalizada."
    ),
    (
        "O Brasil é reconhecido por sua estabilidade sísmica intraplaca, mas abriga o Cráton do São Francisco, o Cráton Amazônico e faixas móveis neoproterozoicas dobradas (como a Faixa Brasília e a Faixa Ribeira). Como a geologia histórica explica o fato de essas antigas faixas dobradas exibirem rochas intensamente deformadas e metamorfoseadas que hoje não geram mais grandes terremotos?",
        [
            "São antigas cadeias montanhosas orogênicas formadas há centenas de milhões ou bilhões de anos (ciclos orogenéticos antigos) que foram profundamente erodidas, resfriadas e soldadas, integrando a crosta continental estável contemporânea.",
            "São blocos de basalto oceânico recentes que foram ejetados de vulcões da Bacia do Paraná no século XIX.",
            "Trata-se de depósitos sedimentares fluviais jovens que sofreram aquecimento solar durante as secas do semiárido.",
            "São fragmentos de cometas extraterrestres que colidiram com o Brasil e se transformaram em rochas metamórficas maciças.",
            "São muralhas de concreto primitivo construídas por civilizações pré-históricas para conter o avanço do mar atlântico."
        ],
        "A",
        "Conexão com os Ciclos Supercontinentais de Wilson e orogêneses antigas (Brasiliano/Pan-Africano): durante a aglutinação do Gondwana, massas continentais colidiram erguendo cadeias similares aos Andes e ao Himalaia.",
        "Compreensão da evolução cratônica: com o passar de centenas de milhões de anos, o relevo foi erodido até as raízes metamórficas profundas (gnaisses, xistos e granulitos); a atividade tectônica ativa cessou com a consolidação cratônica, tornando a área tectonicamente estável e quiescente."
    ),
    (
        "Em estudos de paleomagnetismo do assoalho oceânico ao longo da Dorsal Mesoatlântica, cientistas identificaram faixas simétricas e paralelas de polaridade magnética 'normal' e 'invertida' gravadas no basalto em ambos os lados da crista da dorsal. Como essa evidência paleomagnética consolidou a hipótese da Expansão do Assoalho Oceânico formulada por Harry Hess?",
        [
            "O magma basáltico que extravasa na dorsal registra a orientação do campo magnético terrestre ao resfriar abaixo do Ponto de Curie (580°C da magnetita); conforme o leito marinho se expande lateralmente, sucessivas inversões do campo magnético geram um registro fóssil simétrico de código de barras em ambos os lados da crista.",
            "As rochas magnéticas do fundo do mar foram orientadas manualmente por mergulhadores para mapear a navegação de submarinos.",
            "O magnetismo do oceano é gerado pela atração gravitacional do ferro dos esqueletos de peixes e crustáceos fósseis.",
            "A água salgada do mar atua como uma bateria ácida que inverte a polaridade magnética das rochas a cada doze horas de maré.",
            "As faixas magnéticas resultam da queda alternada de meteoritos de ferro de polaridade positiva e negativa no fundo do mar."
        ],
        "A",
        "Aplicação da teoria do Ponto de Curie mineralógico: quando o basalto fundido resfria e atinge ~580°C, os cristais de magnetita alinham-se irreversivelmente com o campo magnético ambiente da época geológica.",
        "Demonstração da expansão simétrica: a confirmação de que as faixas de anomalias magnéticas têm idades idênticas e espelhamento geométrico perfeito a partir da crista da dorsal provou de forma irrefutável que nova litosfera oceânica é criada na dorsal e empurrada lateralmente de forma contínua."
    ),
    (
        "Um projeto de engenharia estrutural desenvolve um sistema de Amortecedor de Massa Sintonizada (Tuned Mass Damper - TMD) para um arranha-céu de 70 andares localizado em uma capital costeira da América do Sul sujeita a ventos fortes e sismos moderados. Como o pêndulo inercial maciço instalado no topo do edifício atua dinamicamente para atenuar as oscilações mecânicas da torre?",
        [
            "O pêndulo é calibrado na mesma frequência natural da estrutura do edifício; durante a oscilação induzida pelo sismo, ele move-se com uma defasagem de fase de 90° a 180°, dissipando a energia vibracional do sistema através de amortecedores hidráulicos e reduzindo a amplitude de oscilação do prédio.",
            "A massa de aço gira em círculos magnéticos contínuos transformando o tremor da terra em energia solar para o edifício.",
            "O pêndulo funciona como uma âncora pesada que perfura o teto e crava-se no chão para prender o prédio rigidamente na rocha.",
            "A esfera suspensa absorve o peso do ar da atmosfera impedindo que tempestades de vento empurrem a fachada envidraçada.",
            "O sistema dispara cargas elétricas que resfriam o aço estrutural da torre até torná-lo flexível como borracha pura."
        ],
        "A",
        "Análise da dinâmica de sistemas oscilatórios com múltiplos graus de liberdade acoplados: o TMD introduz uma força inercial reativa calculada no topo da estrutura oscilante.",
        "Compreensão do mecanismo de dissipação: ao oscilar fora de fase em relação ao modo de vibração dominante da torre, a inércia da massa suspensa absorve e transfere a energia mecânica aos amortecedores viscosos secundários, atenuando as acelerações laterais e protegendo os ocupantes e a integridade das vigas estruturais."
    ),
    (
        "Em zonas de colisão oceânica onde a Placa Pacífica sofre subducção sob a Placa Filipina, formou-se a Fossa das Marianas, atingindo cerca de 11.000 metros de profundidade (Depressão Challenger). Qual característica física da litosfera que mergulha nessa fossa explica sua extraordinária profundidade em comparação com outras zonas de subducção globais?",
        [
            "A litosfera oceânica subduzida é uma das mais antigas (cerca de 170 milhões de anos), frias, densas e espessas do planeta, mergulhando com ângulo quase vertical (subducção íngreme) por excesso de densidade gravitacional.",
            "A crosta submarina naquela região foi derretida pela atividade de mil vulcões de gelo ácido abrindo um buraco no manto.",
            "A água do mar na Fossa das Marianas não possui densidade suficiente para flutuar gerando um vácuo que puxa as pedras.",
            "A fossa é uma fratura artificial provocada pela perfuração de testes de petróleo submarino profundo no século XX.",
            "O magnetismo lunar naquela latitude é três vezes mais potente atraindo o fundo do mar para o centro da Terra."
        ],
        "A",
        "Correlação entre a idade da litosfera oceânica, sua temperatura e densidade: conforme a litosfera se afasta da dorsal, ela resfria condutivamente, engrossa e torna-se significativamente mais densa que a astenosfera subjacente.",
        "Explicação do ângulo de subducção ('roll-back' e tração da placa): a litosfera jurássica da Fossa das Marianas, sendo extremamente velha e pesada, afunda quase a 90° sob seu próprio peso gravitacional (força de slab pull), cavando a depressão topográfica mais profunda do relevo submarino terrestre."
    ),
    (
        "A chamada 'Força de Puxão da Placa' (Slab Pull) é atualmente considerada pelos geofísicos como a força motriz dominante no movimento da tectônica de placas, superando a força de empurrão da dorsal (Ridge Push). Qual mecanismo termodinâmico e gravitacional fundamenta a primazia do Slab Pull?",
        [
            "A litosfera oceânica fria e densa em subducção torna-se ainda mais pesada no manto superior devido à transição metamórfica do basalto/gabro em eclogito de altíssima densidade, exercendo uma colossal tração gravitacional negativa que puxa o restante da placa atrás de si.",
            "O vento no leito marinho sopra a placa oceânica em direção aos continentes por atrito superficial com a água abissal.",
            "A queima contínua de petróleo na astenosfera cria um vácuo pneumático que suga a crosta marinha em direção ao núcleo líquido.",
            "A gravidade da Lua atrai exclusivamente a crosta oceânica enquanto repele a crosta continental para fora da Terra.",
            "O calor das dorsais atua como um canhão de laser que empurra as placas com pressão de fótons solares refletidos."
        ],
        "A",
        "Análise das forças motrizes da dinâmica de placas: comparação entre Ridge Push (empurrão gravitacional devido à elevação térmica da dorsal) e Slab Pull (tração gravitacional negativa da placa mergulhante).",
        "Demonstração do papel do metamorfismo de alta pressão: quando a crosta oceânica desce no manto, os minerais plagioclásio e piroxênio transformam-se em granada e onfacita (fácies eclogito, com densidade de ~3,5 g/cm³, superior à do peridotito circundante de ~3,3 g/cm³), transformando a placa mergulhante em uma gigantesca 'âncora' gravitacional que arrasta a placa litosférica contígua."
    ),
    (
        "Por que as medições de fluxo térmico geotérmico (quantidade de calor que atravessa a crosta terrestre por unidade de área e tempo) registram valores máximos nas dorsais meso-oceânicas e valores mínimos nas bacias oceânicas antigas e no centro dos crátons continentais estáveis?",
        [
            "Nas dorsais, o magma basáltico quente ascende da astenosfera até poucos quilômetros abaixo do solo marinho gerando intenso gradiente geotérmico superficial, enquanto nos crátons a litosfera é espessa, fria e atua como uma barreira condutiva estável.",
            "Nas dorsais a luz solar atravessa o mar transparente aquecendo o assoalho marinho por absorção ultravioleta.",
            "Nos crátons a gravidade é invertida e dissipa todo o calor das rochas para a alta atmosfera polar.",
            "Nas bacias antigas não há minerais radioativos porque todos se transformaram em água potável subterrânea.",
            "O fluxo térmico nas dorsais decorre exclusivamente do atrito das hélices de submarinos nucleares militares."
        ],
        "A",
        "Aplicação das leis de condução e advecção de calor no interior da Terra (Lei de Fourier: q = -k·dT/dz).",
        "Demonstração espacial do gradiente geotérmico: o adelgaçamento litosférico e a intrusão contínua de magma na dorsal aproximam a isoterma de 1.300°C da superfície submarina (fluxo > 200 a 400 mW/m²); em contraste, as raízes cratônicas continentais ultrapassam 200 km de profundidade rochosa fria e consolidada, resultando em gradientes térmicos muito baixos e fluxos médios inferiores a 40-50 mW/m²."
    ),
    (
        "Considere duas erupções vulcânicas históricas de magnitude catastrófica:\nErupção A: Monte Santa Helena (EUA, 1980) – colapso de flanco, descompressão violenta e explosão lateral com fluxo piroclástico andesítico/dacítico e devastação de florestas a 25 km de distância;\nErupção B: Kilauea (Havaí, 2018) – abertura de fissuras com fontes de lava e derrames basálticos fluidos contínuos por meses, sem colunas plinianas ou explosões piroclásticas severas.\nQual fator físico-químico do magma explica a disparidade de explosividade entre as duas erupções?",
        [
            "O teor de sílica (SiO₂) e a concentração de voláteis (especialmente H₂O): o magma dacítico do Monte Santa Helena tinha alto teor de sílica (>65%) e alta viscosidade, impedindo a desgaseificação suave e gerando pressões catastróficas, enquanto o magma basáltico do Kilauea tinha baixo SiO₂ (~50%), baixa viscosidade e liberação contínua e suave de gases.",
            "O magma do Kilauea era formado por gelo seco de gás carbônico puro e o do Monte Santa Helena por petróleo combustível refinado.",
            "A gravidade no Havaí é três vezes maior que nos Estados Unidos impedindo a lava de saltar alto no ar.",
            "O Monte Santa Helena foi explodido pelo impacto direto de uma ogiva atômica militar que ativou a montanha.",
            "A lava do Havaí é salgada e absorve água do mar para resfriar a cratera em poucos minutos de atividade efusiva."
        ],
        "A",
        "Análise termodinâmica e reológica dos magmas: correlação entre o teor de sílica (polimerização dos tetraedros de [SiO₄]⁴⁻ na estrutura líquida) e a viscosidade do fundido.",
        "Elucidação da mecânica eruptiva: em magmas viscosos e ricos em água, a exsolução de bolhas de gás durante a ascensão encontra resistência reológica extrema; a sobrepressão interna cresce exponencialmente até a fragmentação explosiva violenta (erupções plinianas e piroclásticas). Em magmas basálticos pouco polimerizados e fluidos, as bolhas de gás coalescem e escapam facilmente, permitindo o fluxo efusivo de lavas pahoehoe e aa sem fragmentação catastrófica."
    ),
    (
        "Em sismologia de reflexão e refração, geofísicos utilizam caminhamentos de ondas sísmicas geradas por fontes controladas (como vibradores sísmicos ou detonações controladas) para mapear reservatórios de hidrocarbonetos e falhas geológicas na crosta terrestre. Como a Lei de Snell-Descartes é aplicada nesse processo de imageamento subterrâneo?",
        [
            "A variação de velocidade das ondas sísmicas ao cruzar estratos de rochas com diferentes densidades e propriedades elásticas provoca refração e reflexão das frentes de onda (sen θ₁ / v₁ = sen θ₂ / v₂), permitindo aos geofísicos reconstruir as geometrias dos estratos rochosos em profundidade a partir do tempo de retorno dos sinais.",
            "A lei de Snell é aplicada para calcular a temperatura da água mineral presente nos lençóis freáticos profundos.",
            "As ondas sísmicas mudam de cor ao cruzar o petróleo, sendo captadas por câmeras de vídeo fotográficas subterrâneas.",
            "A refração das ondas anula o magnetismo da Terra, abrindo fraturas para que o óleo suba por osmose gravitacional.",
            "A fórmula serve apenas para determinar o peso exato de caminhões sismográficos estacionados sobre as rodovias."
        ],
        "A",
        "Compreensão do comportamento de propagação de ondas mecânicas em meios heterogêneos estratificados (elastodinâmica linear).",
        "Aplicação direta da Lei de Snell na sismologia de exploração: as descontinuidades de impedância acústica (Z = ρ·v) entre camadas geológicas produzem reflexões parciais e refrações críticas; os tempos de trânsito dos raios refletidos (two-way travel time) captados por geofones na superfície são processados computacionalmente para gerar perfis sismográficos bidimensionais e tridimensionais de altíssima resolução estrutural da subsuperfície."
    ),
    (
        "A Bacia Sedimentar do Paraná no Brasil abriga a Formação Botucatu (arenitos eólicos de um antigo deserto jurássico) soterrada pelas gigantescas camadas de basalto vulcânico da Formação Serra Geral. Essa arquitetura geológica única deu origem a qual das mais importantes reservas estratégicas de água subterrânea do planeta?",
        [
            "O Aquífero Guarani, cujos arenitos porosos e permeáveis de origem desértica foram preservados sob o espesso manto impermeável de basalto vulcânico, funcionando como uma colossal caixa d'água subterrânea confinada.",
            "O Aquífero Alter do Chão na Amazônia, formado por cinzas vulcânicas recentes trazidas pelo Rio Negro.",
            "O Aquífero Cabeças no Piauí, composto inteiramente por calcários cársticos fraturados pelo choque de placas.",
            "A Bacia Hidrográfica do Rio São Francisco, cujas águas brotam diretamente do manto superior derretido da Terra.",
            "O Lençol Freático do Pantanal, cuja água doce é sintetizada por reações químicas entre o oxigênio e o petróleo profundo."
        ],
        "A",
        "Conexão interdisciplinar entre estratigrafia, sedimentologia e vulcanismo: identificação da sucessão deposicional da Bacia do Paraná, onde o grande campo de dunas do Deserto Botucatu (Mesozoico) foi selado e protegido pelos derrames basálticos continentais da Serra Geral durante a fragmentação do Gondwana.",
        "Reconhecimento hidrológico: os arenitos Botucatu e Pirambóia, dotados de alta porosidade intergranular, constituem o reservatório do megassistema Aquífero Guarani, enquanto os basaltos fraturados da Serra Geral funcionam como capa protetora e aquífero fissural superior com extraordinária relevância hídrica transfronteiriça para o Brasil, Argentina, Paraguai e Uruguai."
    ),
    (
        "Na análise de risco e perigo sísmico (Probabilistic Seismic Hazard Analysis - PSHA), sismólogos utilizam a Lei de Recorrência de Gutenberg-Richter expressa pela equação: log₁₀ N = a - b·M, onde N é o número de sismos com magnitude maior ou igual a M em determinado período, e 'a' e 'b' são parâmetros regionais. Em ambientes tectônicos típicos, o valor do parâmetro 'b' gira em torno de 1,0. O que significa, matematicamente e probabilisticamente, um valor de b ≈ 1,0 para uma dada região?",
        [
            "A cada aumento de 1 unidade na magnitude sísmica (M), o número de eventos esperados decresce por um fator de 10 (ou seja, para cada 1 terremoto de magnitude 6, ocorrem aproximadamente 10 eventos de magnitude 5 e 100 de magnitude 4).",
            "A Terra treme exatamente uma vez por ano com magnitude 10 em todas as cidades com mais de um milhão de habitantes.",
            "O valor de b indica que sismos de magnitude 7 ocorrem com a mesma frequência e probabilidade de microssismos de magnitude 2.",
            "A probabilidade de ocorrer um terremoto diminui para zero caso a região passe dez anos sem qualquer abalo sísmico registrado.",
            "A equação prevê que os terremotos ocorrem apenas em dias do mês que sejam múltiplos inteiros do número b."
        ],
        "A",
        "Compreensão analítica da relação de Gutenberg-Richter (distribuição de lei de potência da sismicidade planetária): a transformação logarítmica lineariza a distribuição exponencial do número de eventos por faixa de energia.",
        "Interpretação quantitativa: com b ≈ 1,0, temos N(M) / N(M+1) = 10^(b·1) = 10; isso formaliza matematicamente a raridade probabilística dos megaterremotos em contraste com a extrema abundância de microssismos e sismos moderados no sistema geodinâmico da crosta terrestre."
    ),
    (
        "Analise criticamente as duas asserções a seguir e a relação proposta entre elas:\nI. A constatação de que o Brasil registra anualmente centenas de abalos sísmicos não invalida a afirmação geológica de que o território brasileiro possui estabilidade tectônica e ausência de risco sísmico catastrófico.\nPORQUE\nII. Os sismos brasileiros são eventos intraplaca de baixa a moderada magnitude decorrentes da acomodação mecânica de tensões elásticas acumuladas ao longo de antigas falhas geológicas pré-cambrianas cratônicas, e não de rupturas em limites ativos colisionais de placas tectônicas.\nA respeito dessas asserções, assinale a alternativa correta:",
        [
            "As asserções I e II são proposições verdadeiras, e a II é uma justificativa correta da I.",
            "A asserção I é uma proposição verdadeira, e a II é uma proposição falsa.",
            "A asserção I é uma proposição falsa, e a II é uma proposição verdadeira.",
            "As asserções I e II são proposições falsas sem comprovação empírica em sismologia.",
            "As asserções I e II são proposições verdadeiras, mas a II não é uma justificativa correta da I."
        ],
        "A",
        "Avaliação do conceito de estabilidade geológica relativa: estabilidade tectônica cratônica não equivale à imobilidade absoluta da crosta (rigidez total não existe na física dos materiais), mas sim à inexistência de esforços convergentes ou transformantes diretos capazes de gerar sismos de magnitude Mw 8 ou 9.",
        "Validação da justificativa causal: a sismicidade intraplaca no Brasil é plenamente explicada pelo campo de tensões compressivas horizontais regionais (empurrão da Dorsal Mesoatlântica a leste e colisão andina a oeste) que reativam antigas zonas de fraqueza litosférica pré-cambrianas com eventos de magnitude usualmente inferior a 4,5 Mw, justificando perfeitamente a asserção I."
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
        
        if etapa2 is not None:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao, etapa2))
        else:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao))
            
    return questoes_embaralhadas

def gerar_lista():
    random.seed(42) # reprodutibilidade
    q_basicas = embaralhar_alternativas(questoes_basicas)
    q_intermediarias = embaralhar_alternativas(questoes_intermediarias)
    q_dificeis = embaralhar_alternativas(questoes_dificeis)

    caminho_final = "content/fundamental-2/7-ano/ciencias/cap-14-tectonica-placas-vulcanismo-sismos/ebooks/ef07ci15-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Terra e Universo"')
    linhas.append('objeto_de_conhecimento: "Tectônica de placas, vulcanismo, terremotos e sismos no Brasil"')
    linhas.append("habilidades:")
    linhas.append('  - "EF07CI15"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-14-tectonica-placas-vulcanismo-sismos/ebooks/ef07ci15.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "tectônica de placas"')
    linhas.append('  - "vulcanismo e terremotos"')
    linhas.append('  - "ondas sísmicas"')
    linhas.append('  - "tsunamis"')
    linhas.append('  - "estabilidade geológica do Brasil"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Para Entender a Terra (Press et al., 2014); Earth: An Introduction to Physical Geology (Tarbuck et al., 2017); Decifrando a Terra (Teixeira et al., 2009); Centro de Sismologia (USP, 2022)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Tectônica de Placas, Vulcanismo, Terremotos e Sismos no Brasil (EF07CI15)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI15 | dificuldade: basico | objeto: Tectônica de placas, vulcanismo, terremotos e sismos no Brasil -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI15 | dificuldade: intermediario | objeto: Tectônica de placas, vulcanismo, terremotos e sismos no Brasil -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI15 | dificuldade: dificil | objeto: Tectônica de placas, vulcanismo, terremotos e sismos no Brasil -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- PRESS, Frank; SIEVER, Raymond; GROTZINGER, John; JORDAN, Thomas H. Para Entender a Terra. 6. ed. Porto Alegre: Bookman, 2014.")
    linhas.append("- TARBUCK, Edward J.; LUTGENS, Frederick K.; TASA, Dennis. Earth: An Introduction to Physical Geology. 12. ed. Boston: Pearson, 2017.")
    linhas.append("- TEIXEIRA, Wilson; FAIRCHILD, Thomas Rich; TOLEDO, Maria Cristina Motta de; TAIOLI, Fabio. Decifrando a Terra. 2. ed. São Paulo: Companhia Editora Nacional, 2009.")
    linhas.append("- USP. Universidade de São Paulo. Centro de Sismologia: Sismicidade no Brasil. São Paulo: IAG-USP, 2022.\n")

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

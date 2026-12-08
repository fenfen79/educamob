# -*- coding: utf-8 -*-
"""
Script de automação para construção e validação da lista de exercícios de História - EM:
Capítulo 33: A Guerra Fria e a Ordem Bipolar: Cortina de Ferro, Corrida Armamentista e Guerras por Procuração
"""

import os
import re
import subprocess

questions = [
    # --- BLOCO 1: QUESTÕES BÁSICAS (Q01 a Q20) ---
    {
        "id": "em-his-c33-q01",
        "difficulty": "baixa",
        "enunciado": "A expressão 'Guerra Fria', popularizada no final da década de 1940 para designar a confrontação entre os Estados Unidos e a União Soviética, sintetiza uma dinâmica geopolítica singular caracterizada por:",
        "alternativas": {
            "A": "um conflito ideológico, político, econômico e militar global no qual as superpotências nunca se enfrentaram em uma guerra militar direta entre seus territórios metropolitanos devido ao risco de destruição nuclear mútua.",
            "B": "uma disputa comercial pacífica restrita à troca de mercadorias artesanais no Círculo Polar Ártico sob supervisão de tribunais escandinavos.",
            "C": "uma aliança militar perpétua e incondicional entre Washington e Moscou para governar conjuntamente todas as colônias africanas.",
            "D": "um combate travado exclusivamente por meio de batalhas de cavalaria e cerco de fortalezas medievais na Europa Central.",
            "E": "um pacto de desarmamento geral imediato que eliminou todos os arsenais de fuzis e tanques da Europa em 1945."
        },
        "gabarito": "A",
        "resolucao": "A Guerra Fria caracterizou-se pela bipolaridade e disputa global entre o bloco capitalista e o bloco socialista sem choque militar direto entre EUA e URSS, dado que a capacidade nuclear mútua tornava uma guerra total suicida."
    },
    {
        "id": "em-his-c33-q02",
        "difficulty": "baixa",
        "enunciado": "Em março de 1946, na cidade de Fulton (Estados Unidos), o ex-primeiro-ministro britânico Winston Churchill proferiu um famoso discurso no qual empregou uma metáfora marcante para descrever a divisão política da Europa pós-guerra. Churchill alertou que:",
        "alternativas": {
            "A": "uma muralha de gelo intransponível havia isolado as cidades portuárias do Mar Báltico da navegação comercial mundial.",
            "B": "uma 'Cortina de Ferro' havia descido sobre o continente europeu, separando as nações democráticas ocidentais da Europa Oriental submetida à influência e ao controle de Moscou.",
            "C": "uma barreira financeira alfandegária fora erguida pelos países ibéricos para bloquear as importações de tecidos ingleses.",
            "D": "uma frota de submarinos nucleares soviéticos havia estabelecido um cerco perpétuo ao redor do Canal da Mancha.",
            "E": "um tratado de livre circulação de pessoas fora assinado unindo a Grã-Bretanha, a Alemanha Oriental e a União Soviética."
        },
        "gabarito": "B",
        "resolucao": "A metáfora da 'Cortina de Ferro' consagrada por Winston Churchill simbolizou a divisão geopolítica e ideológica que cindiu o continente europeu entre a esfera ocidental capitalista e a esfera de dominação soviética no Leste."
    },
    {
        "id": "em-his-c33-q03",
        "difficulty": "baixa",
        "enunciado": "Em março de 1947, o presidente norte-americano Harry S. Truman discursou perante o Congresso dos Estados Unidos solicitando verbas para apoiar os governos da Grécia e da Turquia contra insurgências comunistas. Esse pronunciamento fundou a Doutrina Truman, cujo princípio basilar era:",
        "alternativas": {
            "A": "a anexação territorial das antigas colônias francesas no Sudeste Asiático à união federal norte-americana.",
            "B": "o retorno irrevogável dos Estados Unidos à política de isolacionismo diplomático absoluto em relação à Europa.",
            "C": "a política de contenção global ao comunismo, estabelecendo o compromisso dos EUA de intervir em qualquer parte do planeta para apoiar governos ameaçados pela expansão soviética.",
            "D": "o financiamento exclusivo de fazendas agrícolas estatais na Europa Central para eliminar a propriedade privada da terra.",
            "E": "a transferência do centro de decisões do governo de Washington para uma assembleia diplomática sediada em Paris."
        },
        "gabarito": "C",
        "resolucao": "A Doutrina Truman definiu as linhas da política externa dos EUA durante a Guerra Fria, articulando a estratégia de contenção (containment) para frear a expansão da influência comunista soviética pelo planeta."
    },
    {
        "id": "em-his-c33-q04",
        "difficulty": "baixa",
        "enunciado": "Anunciado em 1947 pelo Secretário de Estado George Marshall, o Plano Marshall constituiu o maior programa de auxílio econômico e reconstrução material do pós-guerra. Seu objetivo prioritário consistia em:",
        "alternativas": {
            "A": "financiar a criação de estaleiros navais para construir navios de guerra destinados à marinha soviética.",
            "B": "substituir todas as moedas dos países da América do Sul por certificados de crédito industrial emitidos por bancos alemães.",
            "C": "impor uma moratória total da produção fabril na Grã-Bretanha para desestimular a poluição gerada por usinas a carvão.",
            "D": "reconstruir a infraestrutura e a economia dos países da Europa Ocidental devastados pela guerra, afastando o risco de ascensão eleitoral de partidos comunistas locais e gerando mercados para as exportações dos EUA.",
            "E": "transferir empresas automotivas norte-americanas para as estepes russas sob gestão de cooperativas operárias socialistas."
        },
        "gabarito": "D",
        "resolucao": "O Plano Marshall injetou mais de 13 bilhões de dólares para recuperar as economias da Europa Ocidental, funcionando como barreira contra o avanço do comunismo e alavanca para os bens de capital exportados pelos EUA."
    },
    {
        "id": "em-his-c33-q05",
        "difficulty": "baixa",
        "enunciado": "Em 1949, em resposta direta ao Plano Marshall e à consolidação da esfera econômica ocidental, a União Soviética e seus Estados satélites do Leste Europeu criaram o Comecon (Conselho para Assistência Econômica Mútua). A função principal desse organismo era:",
        "alternativas": {
            "A": "adotar o padrão monetário baseado na libra esterlina e promover a privatização de minas de carvão no Leste.",
            "B": "financiar a imigração de colonos norte-americanos para trabalhar nas indústrias automotivas de Moscou.",
            "C": "estabelecer uma aliança comercial pacífica entre a Romênia e o governo militar de Taiwan.",
            "D": "proibir qualquer transação comercial entre repúblicas soviéticas e desmantelar a rede ferroviária da Polônia.",
            "E": "promover a integração das economias socialistas planificadas, organizando a divisão do trabalho e a assistência técnica e material entre os países do bloco soviético."
        },
        "gabarito": "E",
        "resolucao": "O Comecon foi o mecanismo econômico de articulação do bloco soviético, estruturando o comércio e a cooperação produtiva entre as economias planificadas do Leste Europeu sob a coordenação de Moscou."
    },
    {
        "id": "em-his-c33-q06",
        "difficulty": "baixa",
        "enunciado": "Fundada em 1949 por iniciativa dos Estados Unidos, do Canadá e de dez nações da Europa Ocidental, a Organização do Tratado do Atlântico Norte (OTAN) estruturou-se como uma aliança militar com base no princípio de que:",
        "alternativas": {
            "A": "um ataque armado contra qualquer um de seus países-membros na Europa ou na América do Norte é considerado uma agressão contra todos, exigindo resposta militar conjunta imediata.",
            "B": "nenhum país signatário tem permissão para manter forças armadas terrestres ou navios de patrulha costeira.",
            "C": "todas as decisões de defesa dependem de autorização prévia por escrito expedida pelo Conselho de Segurança da União Soviética.",
            "D": "as armas atômicas devem ser destruídas imediatamente em alto-mar sem possibilidade de substituição tecnológica.",
            "E": "as fronteiras nacionais de todos os Estados participantes devem ser dissolvidas para criar um governo parlamentar unificado."
        },
        "gabarito": "A",
        "resolucao": "O núcleo da OTAN reside no Artigo 5º de defesa mútua, estipulando que uma agressão militar contra qualquer integrante do tratado aciona a solidariedade bélica coletiva de todos os signatários da aliança."
    },
    {
        "id": "em-his-c33-q07",
        "difficulty": "baixa",
        "enunciado": "Em resposta à admissão e remilitarização da Alemanha Ocidental (RFA) nos quadros da OTAN em 1955, a União Soviética e seis nações do Leste Europeu assinaram uma aliança militar concorrente conhecida como:",
        "alternativas": {
            "A": "Tratado de Versalhes.",
            "B": "Pacto de Varsóvia.",
            "C": "Acordo de Munique.",
            "D": "Pacto do Rio de Janeiro.",
            "E": "Liga Balcânica."
        },
        "gabarito": "B",
        "resolucao": "O Pacto de Varsóvia (1955) representou o braço militar de defesa e coesão do bloco soviético, agrupando a URSS e seus Estados satélites (como Polônia, RDA, Hungria, Romênia, Bulgária e Tchecoslováquia)."
    },
    {
        "id": "em-his-c33-q08",
        "difficulty": "baixa",
        "enunciado": "Entre junho de 1948 e maio de 1949, a primeira grande crise territorial direta da Guerra Fria na Europa ocorreu quando Josef Stalin determinou o fechamento de todos os acessos terrestres e fluviais a Berlim Ocidental. A reação norte-americana e britânica a esse bloqueio consistiu em:",
        "alternativas": {
            "A": "entregar imediatamente a administração de toda a cidade de Berlim ao comando do Exército Vermelho soviético.",
            "B": "declarar guerra atômica e bombardear as cidades de Leningrado e Moscou em menos de 24 horas.",
            "C": "organizar a colossal Ponte Aérea de Berlim, transportando diariamente milhares de toneladas de alimentos, carvão e remédios por via aérea durante quase um ano ininterrupto.",
            "D": "construir um túnel ferroviário subaquático secreto ligando Londres diretamente aos subterrâneos do Reichstag.",
            "E": "renunciar a todas as posições militares na Europa e retirar as tropas aliadas para bases no Havaí."
        },
        "gabarito": "C",
        "resolucao": "A Ponte Aérea de Berlim (Luftbrücke) mobilizou centenas de aviões cargueiros que pousavam a cada poucos minutos em Tempelhof, alimentando a população civil berlinense e forçando Stalin a suspender o bloqueio terrestre."
    },
    {
        "id": "em-his-c33-q09",
        "difficulty": "baixa",
        "enunciado": "A crise do Bloqueio de Berlim acelerou a divisão formal do território alemão em dois Estados soberanos com regimes políticos opostos no ano de 1949. Esses dois Estados foram denominados:",
        "alternativas": {
            "A": "Império Austro-Húngaro e Confederação Germânica.",
            "B": "Reino da Prússia e República da Baviera.",
            "C": "Ducado de Vestfália e Província da Renânia.",
            "D": "República Federal da Alemanha (Alemanha Ocidental, capital em Bonn) e República Democrática Alemã (Alemanha Oriental, capital em Berlim Oriental).",
            "E": "Estado Livre de Danzig e Protetorado da Boêmia."
        },
        "gabarito": "D",
        "resolucao": "Em 1949 nasceram formalmente a RFA (Alemanha Ocidental capitalista, alinhada aos EUA) e a RDA (Alemanha Oriental socialista, alinhada à URSS), consagrando a cisão alemã no coração da Europa."
    },
    {
        "id": "em-his-c33-q10",
        "difficulty": "baixa",
        "enunciado": "Na madrugada de 13 de agosto de 1961, as autoridades do governo da República Democrática Alemã (RDA), apoiadas pela liderança soviética, iniciaram a construção do Muro de Berlim. A justificativa prática e imediata para essa obra residiu em:",
        "alternativas": {
            "A": "proteger as instalações industriais da cidade contra invasões de animais selvagens vindos das florestas da Polônia.",
            "B": "estabelecer um dique fluvial de contenção contra enchentes repentinas provocadas pelo derretimento de geleiras alpinas.",
            "C": "construir uma pista esportiva elevada para sediar disputas de maratona dos jogos atléticos locais.",
            "D": "impedir a entrada de tropas paraquedistas da marinha francesa em áreas de plantio de batatas da Saxônia.",
            "E": "estancar a fuga massiva de mão de obra qualificada e de jovens que deixavam o setor oriental comunista em direção a Berlim Ocidental capitalista."
        },
        "gabarito": "E",
        "resolucao": "Entre 1949 e 1961, mais de 2,5 milhões de alemães orientais fugiram para o Ocidente através de Berlim. O Muro foi erguido pela RDA para fechar essa rota de fuga e conter o colapso demográfico e econômico do Estado socialista."
    },
    {
        "id": "em-his-c33-q11",
        "difficulty": "baixa",
        "enunciado": "Em agosto de 1949, a geopolítica internacional sofreu uma profunda transformação estratégica quando a União Soviética realizou no polígono de Semipalatinsk:",
        "alternativas": {
            "A": "seu primeiro teste bem-sucedido com uma bomba atômica, quebrando o monopólio nuclear norte-americano e inaugurando a corrida armamentista atômica.",
            "B": "o lançamento em órbita do primeiro foguete tripulado com passageiros civis em direção a Marte.",
            "C": "a queima voluntária de todo o seu arsenal bélico diante de uma comissão de embaixadores da ONU.",
            "D": "a assinatura de um tratado militar que incorporava o Japão como membro da frota do Mar Negro.",
            "E": "a inauguração da primeira usina hidrelétrica subterrânea destinada a abastecer colônias no Alasca."
        },
        "gabarito": "A",
        "resolucao": "O teste atômico soviético em 1949 encerrou anos antes do esperado o monopólio dos EUA sobre a arma nuclear, dando início a uma vertiginosa corrida de armamentos entre as duas superpotências."
    },
    {
        "id": "em-his-c33-q12",
        "difficulty": "baixa",
        "enunciado": "Na teoria das relações internacionais da Guerra Fria, a doutrina militar conhecida pela sigla MAD (Mutual Assured Destruction ou Destruição Mútua Assegurada) sustentava que:",
        "alternativas": {
            "A": "as duas superpotências deveriam recorrer a navios de madeira para evitar a detecção por radares costeiros.",
            "B": "se uma superpotência lançasse um ataque nuclear em grande escala, a outra revidaria com força atômica devastadora equivalente, garantindo a aniquilação completa de ambas e servindo assim como fator de dissuasão.",
            "C": "o primeiro país a construir aviões cargueiros a hélice ganharia automaticamente o controle diplomático sobre a ONU.",
            "D": "o uso de armas nucleares deveria ser restrito exclusivamente a regiões oceânicas desprovidas de fauna marinha.",
            "E": "nenhum míssil com alcance superior a cem metros poderia ser fabricado por indústrias bélicas estatais."
        },
        "gabarito": "B",
        "resolucao": "A doutrina MAD baseava-se na certeza de que nenhum dos lados sobreviveria a uma guerra atômica iniciada por um primeiro ataque (first strike), transformando o terror da destruição mútua no maior mecanismo de contenção da guerra total."
    },
    {
        "id": "em-his-c33-q13",
        "difficulty": "baixa",
        "enunciado": "Em 4 de outubro de 1957, a União Soviética causou enorme surpresa científica e pânico militar na sociedade norte-americana ao protagonizar o primeiro grande feito da Corrida Espacial. Esse evento histórico foi:",
        "alternativas": {
            "A": "o pouso de uma sonda tripulada nas calotas de gelo do planeta Vênus.",
            "B": "a construção de um telescópio solar instalado no deserto do Saara.",
            "C": "o lançamento em órbita terrestre do Sputnik 1, o primeiro satélite artificial da história da humanidade.",
            "D": "o envio de uma expedição científica terrestre aos confins do Polo Sul marítimo.",
            "E": "a transmissão ao vivo de imagens em cores da superfície lunar via rádio manual."
        },
        "gabarito": "C",
        "resolucao": "O satélite Sputnik 1 abriu a Era Espacial e chocou a opinião pública norte-americana ('Choque do Sputnik'), ao demonstrar que os soviéticos dominavam a tecnologia de foguetes necessária para lançar mísseis nucleares intercontinentais."
    },
    {
        "id": "em-his-c33-q14",
        "difficulty": "baixa",
        "enunciado": "Em 12 de abril de 1961, a liderança soviética na exploração espacial alcançou seu ápice de propaganda global quando o cosmonauta Yuri Gagarin:",
        "alternativas": {
            "A": "pisou na superfície da Lua e cravou a foice e o martelo na areia lunar.",
            "B": "completou uma caminhada espacial de sete dias ao redor de uma estação orbital alemã.",
            "C": "desembarcou em um atol no Oceano Pacífico após voar em um balão de ar quente.",
            "D": "tornou-se o primeiro ser humano a viajar ao espaço sideral a bordo da nave Vostok 1, proferindo a histórica frase 'A Terra é azul!'.",
            "E": "estabeleceu uma base científica de pesquisa atômica permanente na órbita de Marte."
        },
        "gabarito": "D",
        "resolucao": "Yuri Gagarin realizou a primeira órbita tripulada ao redor da Terra em 1961 a bordo da Vostok 1, consolidando temporariamente a supremacia soviética nos primeiros estágios da Corrida Espacial."
    },
    {
        "id": "em-his-c33-q15",
        "difficulty": "baixa",
        "enunciado": "A reação dos Estados Unidos à dianteira soviética na conquista do espaço sideral culminou em 20 de julho de 1969, quando a missão Apolo 11 realizou um feito tecnológico que consagrou a liderança espacial norte-americana. Esse marco consistiu em:",
        "alternativas": {
            "A": "enviar a primeira tripulação de robôs automáticos para perfurar poços de petróleo na calota polar marciana.",
            "B": "construir uma barreira laser permanente em órbita para interceptar chuvas de meteoritos.",
            "C": "resgatar cosmonautas que se encontravam isolados no anel superior de Saturno.",
            "D": "estabelecer o primeiro cabo telegráfico submarino entre Miami e a cidade de Tóquio.",
            "E": "levar os primeiros seres humanos a pousar na Lua, com o astronauta Neil Armstrong descendo do módulo Eagle e pisando no solo lunar."
        },
        "gabarito": "E",
        "resolucao": "Com a missão Apolo 11 em 1969, Neil Armstrong e Buzz Aldrin tornaram-se os primeiros seres humanos a caminhar na Lua, cumprindo a meta lançada por Kennedy e consagrando a supremacia tecnológica dos EUA."
    },
    {
        "id": "em-his-c33-q16",
        "difficulty": "baixa",
        "enunciado": "A Guerra da Coreia (1950–1953) constituiu a primeira grande guerra por procuração da Guerra Fria na Ásia. O conflito deflagrou-se em junho de 1950 a partir de:",
        "alternativas": {
            "A": "uma invasão das forças armadas da Coreia do Norte comunista sobre o território da Coreia do Sul, cruzando a linha divisória do Paralelo 38º.",
            "B": "um ataque aeronaval lançado por navios mercantes australianos contra portos no Mar do Japão.",
            "C": "uma rebelião de monges budistas que exigiam a expulsão de plantadores de arroz de Taiwan.",
            "D": "um desembarque militar francês que buscava reconquistar a península coreana como colônia ultramarina.",
            "E": "uma declaração unilateral de independência dos camponeses da Manchúria em relação à China de Mao Tsé-Tung."
        },
        "gabarito": "A",
        "resolucao": "A Guerra da Coreia iniciou-se quando tropas norte-coreanas de Kim Il-sung cruzaram o Paralelo 38º para unificar a península sob o comunismo, desencadeando a intervenção militar dos EUA sob chancela da ONU."
    },
    {
        "id": "em-his-c33-q17",
        "difficulty": "baixa",
        "enunciado": "O término das hostilidades ativas na Guerra da Coreia deu-se em julho de 1953 com a assinatura do Armistício de Panmunjom. Esse acordo diplomático-militar determinou:",
        "alternativas": {
            "A": "a anexação definitiva de toda a península coreana ao território soberano do Japão.",
            "B": "o cessar-fogo e a criação de uma Zona Desmilitarizada (DMZ) próxima ao Paralelo 38º, mantendo a divisão territorial e política entre Coreia do Norte e Coreia do Sul até os dias de hoje.",
            "C": "a dissolução imediata de ambos os governos coreanos e a entrega do país à tutela administrativa da Espanha.",
            "D": "a desmilitarização completa de todos os portos fluviais da China e o pagamento de indenizações à França.",
            "E": "a fusão compulsória das duas Coreias em um único Estado parlamentarista sob supervisão direta do Vaticano."
        },
        "gabarito": "B",
        "resolucao": "O armistício de Panmunjom (1953) selou um cessar-fogo sem tratado definitivo de paz, instituindo a Zona Desmilitarizada (DMZ) no Paralelo 38º e perpetuando a divisão entre as duas Coreias antagônicas."
    },
    {
        "id": "em-his-c33-q18",
        "difficulty": "baixa",
        "enunciado": "Entre 14 e 28 de outubro de 1962, o planeta esteve à beira da guerra termonuclear durante a Crise dos Mísseis em Cuba. Essa crise aguda foi deflagrada quando aviões de espionagem U-2 dos Estados Unidos:",
        "alternativas": {
            "A": "fotografaram secretamente a construção de portos de submarinos britânicos na ilha de Trinidade.",
            "B": "interceptaram comunicações de guerrilheiros camponeses da Bolívia planejando a ocupação de fazendas de café.",
            "C": "descobriram a instalação secreta de rampas de lançamento de mísseis nucleares soviéticos de médio alcance em território cubano.",
            "D": "flagraram a frota mercante da marinha canadense transportando trigo para usinas térmicas da Espanha.",
            "E": "localizaram uma mina de extração de esmeraldas clandestina gerida por diplomatas da Suíça."
        },
        "gabarito": "C",
        "resolucao": "A descoberta de bases de mísseis atômicos soviéticos em Cuba (a 150 km da costa americana) gerou a mais perigosa crise da Guerra Fria, levando John F. Kennedy a decretar o bloqueio militar (quarentena naval) da ilha."
    },
    {
        "id": "em-his-c33-q19",
        "difficulty": "baixa",
        "enunciado": "O desfecho pacífico da Crise dos Mísseis em Cuba (outubro de 1962), que afastou a ameaça de guerra atômica entre as superpotências, resultou de um acordo diplomático no qual:",
        "alternativas": {
            "A": "o governo de Cuba aceitou reintegrar-se ao império colonial espanhol em troca de empréstimos em ouro.",
            "B": "a marinha dos Estados Unidos concordou em entregar todas as suas bases navais do Pacífico ao governo chinês.",
            "C": "a União Soviética retirou suas forças militares de todas as cidades da Europa Oriental de forma incondicional.",
            "D": "a União Soviética desmantelou e retirou os mísseis de Cuba mediante o compromisso público dos EUA de não invadir a ilha caribenha e a retirada sigilosa de mísseis norte-americanos posicionados na Turquia.",
            "E": "todas as ogivas atômicas do mundo foram transportadas para a Antártica sob vigilância de tropas da Cruz Vermelha."
        },
        "gabarito": "D",
        "resolucao": "Kruschev e Kennedy resolveram o impasse: a URSS retirou os mísseis de Cuba; em contrapartida, os EUA prometeram não invadir militarmente Cuba e concordaram secretamente em retirar seus mísseis Júpiter da Turquia."
    },
    {
        "id": "em-his-c33-q20",
        "difficulty": "baixa",
        "enunciado": "A Guerra do Vietnã (1959–1975) tornou-se um dos mais traumáticos e destrutivos conflitos da Guerra Fria. Entre suas características operacionais e materiais mais marcantes, figuram:",
        "alternativas": {
            "A": "o combate exclusivo em campos de gelo abertos com armas brancas e carruagens blindadas leves.",
            "B": "a cooperação pacífica entre guerrilheiros comunistas e generais da marinha francesa para explorar borracha.",
            "C": "o uso exclusivo de mísseis atômicos de grande porte contra portos comerciais da Austrália e Nova Zelândia.",
            "D": "a rendição voluntária de todas as forças do Vietnã do Norte logo nas primeiras semanas de combate em 1965.",
            "E": "a intensa guerra de guerrilha travada pela Frente Nacional de Libertação (Vietcongue) através de selvas e túneis, combatida pelos EUA com bombardeios aéreos em massa, Napalm e desfolhantes químicos (Agente Laranja)."
        },
        "gabarito": "E",
        "resolucao": "No Vietnã, os EUA enfrentaram a guerrilha invisível dos vietcongues recorrendo a táticas devastadoras (Napalm, Agente Laranja e milhões de toneladas de bombas), mas acabaram derrotados política e moralmente em 1975."
    },

    # --- BLOCO 2: QUESTÕES MÉDIAS (Q21 a Q40) ---
    {
        "id": "em-his-c33-q21",
        "difficulty": "media",
        "enunciado": "A formulação da teoria do 'Efeito Dominó' (Domino Theory) orientou a política externa e de segurança nacional dos Estados Unidos durante as décadas de 1950 e 1960. Segundo essa concepção geopolítica:",
        "alternativas": {
            "A": "a queda de um único país asiático sob o controle do comunismo provocaria o colapso sucessivo de todos os países vizinhos da região, exigindo contenção militar imediata por parte de Washington.",
            "B": "o comércio de minérios de ferro deveria ser gerido por monopólios privados instalados nas capitais da Escandinávia.",
            "C": "os jogos recreativos de mesa nas escolas secundárias deveriam ser proibidos para estimular a disciplina operária fabril.",
            "D": "a produção de trigo na Ucrânia soviética resultaria inevitavelmente na falência de todos os bancos cooperativos da Alemanha Ocidental.",
            "E": "o fortalecimento das marinhas coloniais europeias levaria à restauração das monarquias czaristas do Leste."
        },
        "gabarito": "A",
        "resolucao": "A teoria do Efeito Dominó sustentava que, se o Vietnã caísse para o comunismo, países como Laos, Camboja, Tailândia e Indonésia sucumbiriam em cadeia, o que justificou a crescente intervenção militar direta dos EUA no Sudeste Asiático."
    },
    {
        "id": "em-his-c33-q22",
        "difficulty": "media",
        "enunciado": "A vitória da Revolução Cubana em janeiro de 1959, liderada por Fidel Castro e Che Guevara, introduziu a Guerra Fria no coração das Américas. A tentativa frustrada da CIA norte-americana de derrubar o novo regime cubano em abril de 1961 ocorreu na célebre operação de desembarque em:",
        "alternativas": {
            "A": "Punta del Este.",
            "B": "Baía dos Porcos (Playa Girón).",
            "C": "Baía de Guantánamo.",
            "D": "Cabo Canaveral.",
            "E": "Porto Príncipe."
        },
        "gabarito": "B",
        "resolucao": "A invasão da Baía dos Porcos em 1961, realizada por exilados cubanos armados pela CIA, fracassou rapidamente perante as forças de Castro, acelerando o alinhamento definitivo de Cuba ao bloco socialista soviético."
    },
    {
        "id": "em-his-c33-q23",
        "difficulty": "media",
        "enunciado": "Durante a Guerra da Coreia, no final de 1950, as forças aliadas lideradas pelo general norte-americano Douglas MacArthur empurraram o exército norte-coreano até as margens do Rio Yalu. Essa aproximação da fronteira provocou uma virada drástica no conflito devido a:",
        "alternativas": {
            "A": "uma rendição voluntária de todo o alto comando militar dos Estados Unidos perante o governo de Tóquio.",
            "B": "um motim de marinheiros sul-coreanos que exigiam a entrega da capital Seul ao exército britânico.",
            "C": "uma intervenção militar maciça da República Popular da China de Mao Tsé-Tung, que enviou centenas de milhares de combatentes para repelir as tropas ocidentais de volta ao Paralelo 38º.",
            "D": "uma epidemia de gripe suína que paralisou simultaneamente todas as frotas de navios no Oceano Índico.",
            "E": "uma ordem direta do Conselho de Segurança da ONU suspendendo todas as operações de infantaria no globo."
        },
        "gabarito": "C",
        "resolucao": "A entrada direta de centenas de milhares de 'voluntários' chineses no final de 1950 equilibrou a balança de forças, empurrando as forças ocidentais para o sul e consolidando o impasse militar na linha do Paralelo 38º."
    },
    {
        "id": "em-his-c33-q24",
        "difficulty": "media",
        "enunciado": "A coesão interna do bloco soviético na Europa Oriental não ocorreu sem tensões e revoltas populares. Os levantes da Revolução Húngara em 1956 e da Primavera de Praga em 1968 na Tchecoslováquia compartilharam como desfecho comum:",
        "alternativas": {
            "A": "a assinatura de pactos de desmilitarização que transferiram o controle das capitais para a Liga das Nações.",
            "B": "a incorporação pacífica e voluntária de ambos os países ao território territorial e aduaneiro da Suíça.",
            "C": "a eleição de parlamentos monárquicos apoiados por verbas financeiras da marinha militar japonesa.",
            "D": "a invasão militar direta por tropas da União Soviética e do Pacto de Varsóvia, que esmagaram os movimentos reformistas e restabeleceram a ortodoxia comunista pró-Moscou.",
            "E": "a conversão imediata de ambas as sociedades ao modelo de livre mercado liberal com adoção do dólar americano."
        },
        "gabarito": "D",
        "resolucao": "Moscou utilizou a força militar do Pacto de Varsóvia para conter qualquer dissidência interna: tanques soviéticos sufocaram o levante de Budapeste em 1956 e a Primavera de Praga em 1968, mantendo a disciplina do bloco pela violência."
    },
    {
        "id": "em-his-c33-q25",
        "difficulty": "media",
        "enunciado": "Como consequência direta do quase apocalipse nuclear vivido durante a Crise dos Mísseis em Cuba em 1962, as lideranças de Washington e de Moscou concordaram em criar um canal direto e permanente de telecomunicação de emergência para prevenir desentendimentos acidentais. Esse mecanismo ficou conhecido popularmente como:",
        "alternativas": {
            "A": "o Cabo do Atlântico Norte.",
            "B": "a Linha Segura de Genebra.",
            "C": "o Satélite da Concórdia.",
            "D": "o Código Diplomático Universal.",
            "E": "o 'Telefone Vermelho'."
        },
        "gabarito": "E",
        "resolucao": "O 'Telefone Vermelho' (originalmente um sistema de teletipo e linha telegráfica direta entre a Casa Branca e o Kremlin) foi criado em 1963 para permitir comunicação instantânea entre líderes e evitar que equívocos deflagrassem um ataque nuclear."
    },
    {
        "id": "em-his-c33-q26",
        "difficulty": "media",
        "enunciado": "No plano cultural e das representações simbólicas, a Guerra Fria travou-se com grande intensidade no campo da mídia de massas, do cinema e das artes. A respeito da 'Guerra Cultural' bipolar, é correto afirmar que:",
        "alternativas": {
            "A": "os Estados Unidos utilizaram a indústria de Hollywood, o jazz, histórias em quadrinhos e símbolos de consumo (como a Coca-Cola) para propagar o 'American Way of Life', enquanto a URSS investia no balé Bolshoi, no xadrez de alta performance e no esporte olímpico para demonstrar a superioridade moral do homem socialista.",
            "B": "ambos os governos proibiram rigorosamente a difusão de romances de ficção científica e de filmes sonoros para preservar costumes camponeses arcaicos.",
            "C": "a União Soviética obrigava todos os seus cidadãos a assistirem diariamente a musicais produzidos pela Broadway norte-americana.",
            "D": "os estúdios de cinema dos EUA limitaram sua produção a documentários elogiosos sobre o sistema de planejamento das fazendas coletivas da Ucrânia.",
            "E": "a música popular e a literatura foram totalmente banidas de todas as emissoras de rádio do planeta entre 1950 e 1980."
        },
        "gabarito": "A",
        "resolucao": "A Guerra Fria envolveu uma ferrenha disputa ideológica: o soft power dos EUA difundiu o estilo de vida americano e o consumismo, ao passo que a URSS exibia seus sucessos esportivos, artísticos e de alta erudição para legitimar o sistema comunista."
    },
    {
        "id": "em-his-c33-q27",
        "difficulty": "media",
        "enunciado": "O confronto subterrâneo de espionagem, vigilância e ações encobertas na Guerra Fria foi conduzido primariamente por duas agências rivais de inteligência e segurança do Estado. Essas agências emblemáticas eram:",
        "alternativas": {
            "A": "a Interpol internacional e a Guarda Suíça do Vaticano.",
            "B": "a CIA (Central Intelligence Agency) norte-americana e a KGB (Comitê de Segurança do Estado) soviética.",
            "C": "a Scotland Yard britânica e a Guarda Civil espanhola.",
            "D": "o FBI policial e a Polícia Marítima norueguesa.",
            "E": "a Guarda Nacional francesa e o Departamento de Correios canadense."
        },
        "gabarito": "B",
        "resolucao": "A CIA e a KGB operaram nos bastidores globais da Guerra Fria coordenando redes de espiões, golpes de Estado, sabotagens e assassinatos políticos para defender as esferas de influência de suas respectivas superpotências."
    },
    {
        "id": "em-his-c33-q28",
        "difficulty": "media",
        "enunciado": "Em agosto de 1964, um suposto ataque de torpedeiros norte-vietnamitas contra o contratorpedeiro norte-americano USS Maddox forneceu ao presidente Lyndon B. Johnson a justificativa política e jurídica perante o Congresso para escalar militarmente a presença dos EUA no Vietnã. Esse episódio histórico ficou conhecido como:",
        "alternativas": {
            "A": "Incidente da Baía de Haiphong.",
            "B": "Ataque a Da Nang.",
            "C": "Incidente do Golfo de Tonquim.",
            "D": "Crise de Cam Ranh.",
            "E": "Confronto do Delta do Mekong."
        },
        "gabarito": "C",
        "resolucao": "A Resolução do Golfo de Tonquim (1964), motivada por incidentes navais manipulados, outorgou amplos poderes ao presidente Lyndon Johnson para lançar bombardeios e enviar tropas regulares ao Vietnã sem declaração formal de guerra."
    },
    {
        "id": "em-his-c33-q29",
        "difficulty": "media",
        "enunciado": "Durante as comemorações do Ano Novo Lunar de 1968 no Vietnã, forças combinadas do Vietcongue e do exército norte-vietnamita deflagraram uma gigantesca ofensiva surpresa e simultânea contra mais de cem cidades e bases no Vietnã do Sul, chegando a invadir a embaixada dos EUA em Saigon. Essa ofensiva denominou-se:",
        "alternativas": {
            "A": "Ofensiva da Primavera.",
            "B": "Operação Rolling Thunder.",
            "C": "Batalha de Khe Sanh.",
            "D": "Ofensiva do Tet.",
            "E": "Operação Linha de Retaguarda."
        },
        "gabarito": "D",
        "resolucao": "A Ofensiva do Tet (1968), embora militarmente contida pelos EUA, foi uma colossal vitória política e psicológica vietnamita: desmascarou o discurso oficial de que a guerra estava quase ganha e ampliou drasticamente a oposição popular ao conflito nos EUA."
    },
    {
        "id": "em-his-c33-q30",
        "difficulty": "media",
        "enunciado": "Ao longo do final da década de 1960 e início da de 1970, a sociedade civil dos Estados Unidos assistiu ao fortalecimento de um massivo movimento social contrário à continuação do esforço bélico no Sudeste Asiático. A oposição popular à Guerra do Vietnã caracterizou-se por:",
        "alternativas": {
            "A": "apoio incondicional das ligas sindicais e igrejas tradicionais ao emprego imediato de armamentos atômicos contra a capital Hanoi.",
            "B": "uma revolta armada de oficiais conservadores do Pentágono que tentaram instaurar uma junta militar monárquica em Washington.",
            "C": "um boicote da juventude às indústrias cinematográficas de Hollywood para defender a produção de tecidos de linho.",
            "D": "uma reivindicação pública para que o exército norte-americano invadisse toda a Austrália e o continente polar.",
            "E": "protestos estudantis massivos em universidades, queima de certificados de alistamento obrigatório, adesão da contracultura pacifista (Hippie) e cobertura televisiva crua das atrocidades do front nos lares americanos."
        },
        "gabarito": "E",
        "resolucao": "A Guerra do Vietnã foi a primeira guerra televisionada: as imagens diárias de jovens mortos e bombardeios sobre vilarejos civis alimentaram a contracultura e os protestos universitários, tornando a guerra politicamente insustentável para a Casa Branca."
    },
    {
        "id": "em-his-c33-q31",
        "difficulty": "media",
        "enunciado": "No segundo semestre de 1947, o líder soviético Andrei Jdanov formulou as diretrizes culturais e ideológicas oficiais do bloco socialista perante a fundação do Kominform (Escritório de Informação Comunista). A Doutrina Jdanov postulava categoricamente que:",
        "alternativas": {
            "A": "o mundo encontrava-se irremediavelmente dividido em dois campos antagônicos: o campo imperialista e antidemocrático liderado pelos EUA e o campo anti-imperialista e democrático liderado pela União Soviética, cabendo aos artistas e intelectuais colocar toda a sua produção a serviço do socialismo.",
            "B": "todas as vanguardas estéticas ocidentais abstratas deveriam ser adotadas compulsoriamente nas academias de arte de Moscou.",
            "C": "os romances da literatura clássica francesa deveriam ser distribuídos gratuitamente aos operários das siderúrgicas da Sibéria.",
            "D": "a arte não possuía qualquer relação com disputas políticas, devendo manter-se estritamente comercial e mercantilizada.",
            "E": "as universidades soviéticas deveriam contratar filósofos liberais de Londres para lecionar sobre a eficiência do livre mercado financeiro."
        },
        "gabarito": "A",
        "resolucao": "A Doutrina Jdanov fixou a polarização maniqueísta do mundo em dois campos ('dois mundos') e impôs o Realismo Socialista na arte e na ciência do bloco oriental, reprimindo manifestações consideradas 'decadentes e burguesas'."
    },
    {
        "id": "em-his-c33-q32",
        "difficulty": "media",
        "enunciado": "Durante os meses tensos da Ponte Aérea de Berlim em 1948, um piloto da Força Aérea dos EUA, Gail Halvorsen, iniciou um gesto espontâneo que mobilizou ampla empatia pública e tornou-se um símbolo de propaganda humanitária ocidental. Esse episódio ficou conhecido como:",
        "alternativas": {
            "A": "a Corrida dos Tanques de Tempelhof.",
            "B": "os 'Bombardeiros de Doces' (Candy Bombers), que lançavam pequenos paraquedas artesanais com chocolates e balas para crianças de Berlim Ocidental.",
            "C": "o Resgate das Ovelhas de Spandau.",
            "D": "a Patrulha das Bonecas de Pano no Rio Spree.",
            "E": "a Missão Secreta das Laranjas do Reno."
        },
        "gabarito": "B",
        "resolucao": "A iniciativa do piloto Gail Halvorsen (Operação Little Vittles) gerou a simpatia de milhões de pessoas: jogar doces e chocolates de paraquedas para crianças berlinenses transformou a imagem dos aviadores aliados em protetores humanitários da cidade sitiada."
    },
    {
        "id": "em-his-c33-q33",
        "difficulty": "media",
        "enunciado": "A corrida tecnológica de armamentos atingiu um novo e aterrorizante patamar destrutivo na primeira metade da década de 1950 com a criação de uma nova modalidade de armamento nuclear baseado na reação de fusão atômica. Trata-se de:",
        "alternativas": {
            "A": "a Mina Magnética Oceânica.",
            "B": "o Canhão Eletrostático de Defesa Costeira.",
            "C": "a Bomba Termonuclear de Hidrogênio (Bomba H), cujo poder de devastação supera em centenas a milhares de vezes as bombas detonadas em Hiroshima e Nagasaki.",
            "D": "o Projétil Químico de Fumaça Colorida.",
            "E": "o Torpedo de Ar Comprimido para Pequenas Fragatas."
        },
        "gabarito": "C",
        "resolucao": "Desenvolvida pelos EUA em 1952 e pela URSS em 1953, a Bomba H (fusão termonuclear) elevou o potencial destrutivo da escala de quilótons para a escala de megatons, tornando o conceito de aniquilação planetária uma realidade técnica tangível."
    },
    {
        "id": "em-his-c33-q34",
        "difficulty": "media",
        "enunciado": "Em abril de 1955, representantes de vinte e nove nações recém-independentes da Ásia e da África reuniram-se na histórica Conferência de Bandung (Indonésia). O principal objetivo político e diplomático dessa conferência foi:",
        "alternativas": {
            "A": "formalizar a adesão militar obrigatória de todos os povos africanos aos quadros defensivos da OTAN.",
            "B": "estabelecer um império militar unificado sob o comando supremo dos reis da Arábia Saudita.",
            "C": "declarar que a colonização europeia havia sido inteiramente benéfica para a industrialização do hemisfério sul.",
            "D": "reafirmar o direito à autodeterminação dos povos, condenar o colonialismo e o racismo e lançar as bases do Movimento dos Países Não Alinhados, rejeitando a submissão cega a qualquer um dos blocos da Guerra Fria.",
            "E": "assinar um tratado comercial estipulando que todas as decisões aduaneiras seriam tomadas pela embaixada soviética em Pequim."
        },
        "gabarito": "D",
        "resolucao": "A Conferência de Bandung (1955) representou o nascimento do 'Terceiro Mundo' como ator diplomático autônomo, recusando o alinhamento automático tanto com Washington quanto com Moscou e defendendo o anticolonialismo e a paz."
    },
    {
        "id": "em-his-c33-q35",
        "difficulty": "media",
        "enunciado": "Em abril de 1975, as imagens de helicópteros norte-americanos evacuando civis e diplomatas do telhado da embaixada dos EUA diante do avanço fulminante dos tanques da Frente Nacional de Libertação e do exército norte-vietnamita marcaram o desfecho histórico da Guerra do Vietnã. Esse evento histórico consistiu em:",
        "alternativas": {
            "A": "a assinatura do armistício perpétuo que dividiu o Vietnã em quatro Estados permanentes.",
            "B": "o retorno das forças coloniais francesas para reinstalar a monarquia do imperador Bao Dai.",
            "C": "a anexação territorial do Vietnã do Sul pelas províncias agrícolas das Filipinas.",
            "D": "a transferência de todo o efetivo guerrilheiro comunista para os desertos do Oriente Médio.",
            "E": "a Queda de Saigon, que encerrou a intervenção militar dos EUA, unificou o país sob regime socialista e rebatizou a antiga capital como Cidade de Ho Chi Minh."
        },
        "gabarito": "E",
        "resolucao": "A tomada de Saigon em 30 de abril de 1975 marcou a vitória definitiva dos comunistas vietnamitas, unificando o Vietnã sob o regime de Hanói e consagrando a mais humilhante derrota militar da história externa dos EUA."
    },
    {
        "id": "em-his-c33-q36",
        "difficulty": "media",
        "enunciado": "O impacto provocado pelo lançamento soviético do Sputnik em 1957 produziu uma onda de autorreflexão e reformas institucionais profundas nos Estados Unidos. Entre as medidas imediatas adotadas pela administração do presidente Dwight Eisenhower para recuperar a liderança tecnológica, destacou-se:",
        "alternativas": {
            "A": "a fundação da NASA (National Aeronautics and Space Administration) em 1958 e a aprovação de investimentos orçamentários maciços no ensino de ciências, matemática e engenharias nas escolas e universidades.",
            "B": "a renúncia imediata de todos os generais do exército e a substituição das frotas de aviação por trens elétricos.",
            "C": "a expulsão compulsória de todos os cientistas e professores estrangeiros residentes no país.",
            "D": "a proibição de pesquisas científicas sobre física quântica e astronomia em instituições públicas.",
            "E": "a compra em moeda corrente de satélites espiões fabricados por companhias mercantis da Turquia."
        },
        "gabarito": "A",
        "resolucao": "Em resposta ao 'Choque do Sputnik', os EUA estruturaram a NASA em 1958 e aprovaram o National Defense Education Act, injetando verbas federais para alavancar a formação científica e a engenharia aeroespacial do país."
    },
    {
        "id": "em-his-c33-q37",
        "difficulty": "media",
        "enunciado": "No contexto da Guerra Fria na América Latina, a política externa dos Estados Unidos interveio ativa e clandestinamente em países da região para neutralizar governos nacionalistas e reformistas classificados como simpatizantes do comunismo. Um exemplo notório dessa atuação ocorreu na Guatemala em 1954, quando uma operação da CIA (Operação PBSUCCESS):",
        "alternativas": {
            "A": "apoiou financeiramente a reforma agrária radical promovida pelos sindicatos camponeses maias.",
            "B": "derrubou o presidente democraticamente eleito Jacobo Árbenz após ele decretar a desapropriação de terras ociosas da transnacional norte-americana United Fruit Company.",
            "C": "estabeleceu uma aliança pacífica entre camponeses sem-terra e a marinha de guerra soviética.",
            "D": "construiu ferrovias públicas gratuitas para escoar a produção cooperativa de café para o México.",
            "E": "restituiu o poder político às cortes maias do período pré-colombiano sem conflitos militares."
        },
        "gabarito": "B",
        "resolucao": "A intervenção da CIA na Guatemala em 1954 derrubou o presidente Árbenz para resguardar interesses da United Fruit Company e conter a reforma agrária, inaugurando uma série de golpes patrocinados por Washington na América Latina."
    },
    {
        "id": "em-his-c33-q38",
        "difficulty": "media",
        "enunciado": "No Brasil, o golpe civil-militar de 1964 que depôs o presidente João Goulart esteve diretamente conectado à atmosfera geopolítica da Guerra Fria. O alinhamento dos conspiradores à doutrina externa norte-americana manifestou-se por meio de:",
        "alternativas": {
            "A": "um decreto que transformou o estado do Amazonas em distrito militar soviético.",
            "B": "uma ordem de rompimento imediato de laços diplomáticos com todos os países da Europa Ocidental.",
            "C": "a adoção da Doutrina de Segurança Nacional formulada na Escola Superior de Guerra (ESG), que enxergava as reformas de base e os movimentos sindicais como parte de uma guerra subversiva interna teleguiada por Moscou e Cuba, contando com o apoio diplomático e logístico dos EUA (Operação Brother Sam).",
            "D": "uma proposta de desarmamento geral das Forças Armadas brasileiras para priorizar gastos com saúde pública.",
            "E": "uma aliança comercial e militar incondicional celebrada com o governo popular de Ho Chi Minh no Vietnã."
        },
        "gabarito": "C",
        "resolucao": "O golpe de 1964 no Brasil foi justificado pela Doutrina de Segurança Nacional sob o prisma da Guerra Fria, enquadrando reivindicações sociais e reformas estruturais como 'subversão comunista' e contando com respaldo do governo dos EUA."
    },
    {
        "id": "em-his-c33-q39",
        "difficulty": "media",
        "enunciado": "Durante o 'Sábado Negro' (27 de outubro de 1962), no auge da Crise dos Mísseis em Cuba, um submarino soviético submerso no Mar do Caribe (*B-59*) foi fustigado por cargas de profundidade lançadas por navios da marinha dos EUA. Um dos três oficiais superiores a bordo recusou-se a autorizar o lançamento de um torpedo armado com ogiva nuclear tática, evitando o disparo atômico que deflagraria uma guerra nuclear global. Esse oficial soviético chamava-se:",
        "alternativas": {
            "A": "Gueórgui Jukov.",
            "B": "Leonid Brejnev.",
            "C": "Mikhail Gorbachev.",
            "D": "Vasily Arkhipov.",
            "E": "Nikita Kruschev."
        },
        "gabarito": "D",
        "resolucao": "O oficial naval soviético Vasily Arkhipov resistiu à pressão de seus superiores no submarino B-59 e negou o consentimento unânime obrigatório para o disparo do torpedo nuclear, evitando o início acidental de uma guerra atômica mundial."
    },
    {
        "id": "em-his-c33-q40",
        "difficulty": "media",
        "enunciado": "No início da década de 1970, as relações bilaterais entre os Estados Unidos e a União Soviética ingressaram em uma nova fase diplomática conhecida como Détente (Distensão), liderada pelo presidente norte-americano Richard Nixon e pelo dirigente soviético Leonid Brejnev. O marco central dessa política de contenção da corrida nuclear foi:",
        "alternativas": {
            "A": "a destruição voluntária de todas as indústrias químicas civis instaladas na Europa Central.",
            "B": "a incorporação compulsória do exército soviético às brigadas expedicionárias da OTAN.",
            "C": "a renúncia mútua ao uso do rádio e do telégrafo em comunicações militares no Atlântico Norte.",
            "D": "o fechamento de todas as embaixadas e consulados dos dois países no hemisfério sul.",
            "E": "a assinatura dos acordos SALT I (Tratado de Limitação de Armas Estratégicas) em 1972, fixando limites numéricos para a construção de mísseis balísticos intercontinentais e sistemas antimísseis."
        },
        "gabarito": "E",
        "resolucao": "A Détente materializou-se na assinatura dos acordos SALT I (1972), estabelecendo tetos para os arsenais nucleares de ambos os lados e demonstrando que o diálogo pragmático de coexistência pacífica era viável na ordem bipolar."
    },

    # --- BLOCO 3: QUESTÕES AVANÇADAS (Q41 a Q60) ---
    {
        "id": "em-his-c33-q41",
        "difficulty": "alta",
        "enunciado": "Analise a proposição historiográfica do historiador norte-americano John Lewis Gaddis em The Long Peace:\n\n'O sistema bipolar do pós-Segunda Guerra Mundial, apesar de suas tensões agudas, retóricas histéricas e crises recorrentes à beira do abismo, revelou-se assustadoramente estável. A existência de armas termonucleares operou uma revolução nas relações de poder interestatais: a perspectiva da Destruição Mútua Assegurada impôs uma sobriedade compulsória às lideranças de Washington e Moscou, transformando a Guerra Fria na mais longa era de ausência de guerra direta entre grandes potências na história da Europa moderna.'\n(GADDIS, John Lewis. The Long Peace, 1987. Adaptado).\n\nA partir da análise de Gaddis, é correto concluir que a estabilidade da chamada 'Longa Paz':",
        "alternativas": {
            "A": "decorreu paradoxalmente do equilíbrio do terror nuclear, no qual a capacidade mútua de segundo ataque aniquilou a utilidade prática da guerra total entre as superpotências, embora tenha transferido a violência para as periferias do sistema internacional.",
            "B": "expressou a conversão moral pacífica das lideranças capitalistas e comunistas aos mandamentos pacifistas das ordens religiosas mendicantes.",
            "C": "fundamentou-se na submissão unânime das forças armadas da União Soviética ao controle operacional da marinha militar dos Estados Unidos.",
            "D": "resultou de um pacto secreto de desarmamento geral imediato que destruiu todos os reatores atômicos em 1950.",
            "E": "eliminou em definitivo quaisquer disputas geopolíticas territoriais no continente asiático e na África Subsaariana."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão da tese historiográfica de John Lewis Gaddis sobre a 'Longa Paz' como fenômeno circunscrito às superpotências centrais.\n- **Etapa 2:** Análise da dinâmica da dissuasão nuclear (MAD): as armas termonucleares funcionaram como limitadores estruturais da guerra aberta entre potências, pois a vitória tornava-se tecnicamente impossível de distinguir da destruição suicida recíproca.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A traduz perfeitamente a leitura de Gaddis, pontuando que a paz central não aboliu a violência bélica no Sul Global."
    },
    {
        "id": "em-his-c33-q42",
        "difficulty": "alta",
        "enunciado": "Leia o fragmento analítico do historiador Odd Arne Westad em The Global Cold War:\n\n'A Guerra Fria não foi primariamente sobre Berlim ou a Europa Central, mas sobre o destino e o controle das sociedades recém-emancipadas da Ásia, da África e da América Latina. Enquanto o Norte industrializado vivia em estabilidade sob o guarda-chuva nuclear, o Sul Global transformou-se no laboratório sangrento da Guerra Fria, onde mais de vinte milhões de seres humanos foram sacrificados em intervenções bélicas imperiais, guerras civis alimentadas por Washington e Moscou e ditaduras de segurança militar que destruíram as aspirações democráticas de povos inteiros.'\n(WESTAD, Odd Arne. The Global Cold War, 2005. Adaptado).\n\nCom base na tese revisionista de Westad, assinale a interpretação historiográfica correta sobre a dimensão mundial da Guerra Fria:",
        "alternativas": {
            "A": "O conflito bipolar foi um embate exclusivamente europeu que não produziu quaisquer desdobramentos políticos ou vítimas humanas fora das capitais ocidentais.",
            "B": "A Guerra Fria transferiu seu verdadeiro custo humano e bélico para o Terceiro Mundo, onde as superpotências instrumentalizaram ou desencadearam conflitos locais violentos para impor seus próprios modelos autoritários de modernização desenvolvimentista.",
            "C": "Os povos asiáticos e africanos permaneceram em harmonia pacífica integral entre 1945 e 1991 graças à generosidade de subsídios do Plano Marshall.",
            "D": "As intervenções militares norte-americanas na América Latina tinham como propósito exclusivo a promoção de sindicatos operários de filiação comunista.",
            "E": "A União Soviética recusou sistematicamente fornecer armamentos ou suporte financeiro a qualquer movimento de libertação nacional fora de suas fronteiras metropolitanas."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do deslocamento historiográfico proposto por Odd Arne Westad, que retira o eurocentrismo do estudo da Guerra Fria e foca o Sul Global.\n- **Etapa 2:** Avaliação das consequências no Terceiro Mundo: as superpotências competiram violentamente pelo controle dos recursos e regimes dos países descolonizados, transformando guerras de libertação e conflitos regionais em carnificinas ideológicas prolongadas.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B resume com precisão a crítica histórica de Westad ao custo humano ocultado da Guerra Fria."
    },
    {
        "id": "em-his-c33-q43",
        "difficulty": "alta",
        "enunciado": "Ao examinar a natureza do sistema internacional no período bipolar em sua obra clássica Paz e Guerra entre as Nações, o sociólogo e filósofo francês Raymond Aron cunhou uma célebre fórmula conceitual: 'A paz é impossível; a guerra é improvável'. Essa formulação filosófica e estratégica significava que:",
        "alternativas": {
            "A": "a humanidade estava condenada a uma guerra atômica imediata que destruiria toda a fauna marítima em menos de um ano fiscal.",
            "B": "os dois blocos haviam unificado seus parlamentos nacionais e não possuíam mais divergências sobre normas aduaneiras.",
            "C": "a paz genuína e estável era inalcançável devido ao antagonismo ideológico existencial e inconciliável entre capitalismo e comunismo, mas a guerra militar total entre as superpotências tornava-se improvável em razão do risco de aniquilação nuclear mútua.",
            "D": "as guerras regionais haviam sido banidas do planeta graças a um decreto aprovado por unanimidade na corte de Haia.",
            "E": "a diplomacia de Washington e de Moscou baseava-se exclusivamente na crença de que as armas de fogo eram obsoletas perante a espada."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Contextualização da máxima de Raymond Aron sobre a ordem internacional da Guerra Fria ('paix impossible, guerre improbable').\n- **Etapa 2:** Análise dos dois termos da proposição: a paz era impossível porque a legitimação de um bloco implicava a negação existencial do outro; a guerra era improvável porque o limiar nuclear tornava a vitória indistinguível da autodestruição planetária.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C formula rigorosamente os componentes analíticos da célebre tese de Aron."
    },
    {
        "id": "em-his-c33-q44",
        "difficulty": "alta",
        "enunciado": "Em fevereiro de 1946, o diplomata norte-americano George F. Kennan, baseado na embaixada de Moscou, enviou a Washington uma comunicação analítica de oito mil palavras que ficou conhecida como o 'Telegrama Longo' (e posteriormente publicada como 'O Artigo X'). As ideias de Kennan fundamentaram diretamente:",
        "alternativas": {
            "A": "o encerramento imediato de todas as fábricas de aviões nos Estados Unidos para priorizar o cultivo de milho.",
            "B": "a proposta de aliança militar defensiva perpétua unindo o Exército Vermelho soviético à Guarda Costeira norte-americana.",
            "C": "o cancelamento de todas as dívidas financeiras dos países da Europa Oriental perante bancos britânicos.",
            "D": "a doutrina da 'Contenção' (containment), ao diagnosticar que o regime soviético movia-se por uma insegurança histórica combinada com fanatismo ideológico marxista, exigindo firmeza paciente e contenção constante da expansão comunista em pontos estratégicos do mundo.",
            "E": "a exigência de um ataque nuclear preventivo e fulminante contra a cidade de Moscou antes do ano de 1948."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação das origens conceituais da política externa dos EUA no entreguerras e no início da Guerra Fria através dos escritos de George Kennan.\n- **Etapa 2:** Identificação dos argumentos de Kennan: a liderança soviética necessitava de um inimigo externo para justificar a ditadura interna; em resposta, os EUA não precisavam de guerra aberta, mas de uma política firme de contenção contínua que levaria o regime soviético ao colapso por suas próprias contradições internas.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D sintetiza fielmente o teor e o impacto do 'Telegrama Longo'."
    },
    {
        "id": "em-his-c33-q45",
        "difficulty": "alta",
        "enunciado": "Em sua obra A Era dos Extremos, o historiador Eric Hobsbawm aborda o clima de paranoia política interna que se instalou nos Estados Unidos durante a primeira fase da Guerra Fria (o fenômeno do Macarthismo). Hobsbawm argumenta que:",
        "alternativas": {
            "A": "o medo da infiltração soviética resultou na imediata abolição do direito de voto para homens brancos nas capitais industriais do norte.",
            "B": "o partido comunista norte-americano detinha mais de setenta por cento das cadeiras no Congresso e preparava a tomada armada da Casa Branca em 1952.",
            "C": "as investigações parlamentares concentraram-se exclusivamente na defesa ecológica de florestas contra fazendeiros de gado do Texas.",
            "D": "o governo de Washington concedeu asilo diplomático e cargos executivos de liderança aos principais dirigentes sindicais do Leste Europeu.",
            "E": "a histeria anticomunista liderada pelo senador Joseph McCarthy e o Comitê de Atividades Antiamericanas não decorria de um perigo real de insurreição comunista nos EUA, mas funcionou como instrumento de controle ideológico conservador, expurgo de dissidentes em sindicatos, universidades e em Hollywood, fragilizando garantias civis democráticas fundamentais."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do fenômeno do Macarthismo (início dos anos 1950) na sociedade norte-americana e suas repercussões culturais e jurídicas.\n- **Etapa 2:** Exame da interpretação crítica de Eric Hobsbawm: a caça às bruxas anticomunista utilizou a atmosfera de ameaça externa para perseguir intelectuais progressistas, roteiristas de Hollywood e militantes sindicais, instaurando uma cultura de medo e censura prévia.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E capta a essência da crítica histórica à distorção autoritária promovida pelo Macarthismo."
    },
    {
        "id": "em-his-c33-q46",
        "difficulty": "alta",
        "enunciado": "A arquitetura econômica da bipolaridade concretizou-se na confrontação entre dois modelos de desenvolvimento e organização produtiva: o Plano Marshall capitalista e o Comecon socialista. Ao comparar os impactos estruturais desses dois blocos econômicos na reconstrução europeia, verifica-se que:",
        "alternativas": {
            "A": "o Plano Marshall integrou a Europa Ocidental ao dinamismo do mercado internacional livre e à produtividade industrial dos EUA, enquanto o Comecon impôs uma divisão internacional do trabalho socialista subordinada às metas burocráticas da Gosplan soviética, limitando a modernização tecnológica e de bens de consumo no Leste.",
            "B": "o Comecon superou com folga os índices de produtividade fabril do Ocidente e transformou a Polônia no maior exportador mundial de automóveis de luxo da década de 1960.",
            "C": "o Plano Marshall provocou a desindustrialização compulsória de todas as cidades da França e da Itália, transformando-as em economias puramente agrícolas.",
            "D": "as nações do Leste Europeu recusaram voluntariamente o Comecon e mantiveram comércio exclusivo com corporações privadas da Grã-Bretanha.",
            "E": "ambos os sistemas econômicos operavam sob o controle de uma mesma assembleia cooperativa de camponeses suíços."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Comparação estrutural entre a lógica produtiva capitalista ocidental (dinamizada por capitais e créditos norte-americanos) e a lógica de planificação centralizada soviética.\n- **Etapa 2:** Avaliação dos resultados: o Plano Marshall impulsionou os 'Trinta Anos Gloriosos' de crescimento e Estado de bem-estar social na Europa Ocidental, enquanto o Comecon amarrou o Leste a indústrias pesadas ineficientes e escassez crônica de bens de consumo cotidiano.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A explicita com clareza as assimetrias históricas entre os dois arranjos de reconstrução econômica."
    },
    {
        "id": "em-his-c33-q47",
        "difficulty": "alta",
        "enunciado": "Durante a Guerra do Vietnã, as forças armadas dos Estados Unidos despejaram cerca de oitenta milhões de litros de herbicidas e desfolhantes químicos sobre as florestas tropicais e lavouras vietnamitas, com destaque absoluto para o 'Agente Laranja' (contendo dioxina). A historiografia contemporânea e estudos médicos internacionais enfatizam que o emprego dessa arma química:",
        "alternativas": {
            "A": "acarretou a purificação imediata das águas dos rios e eliminou todas as doenças infecciosas dos animais silvestres da Indochina.",
            "B": "constituiu um crime ambiental e humano de proporções devastadoras, destruindo ecossistemas florestais e gerando efeitos mutagênicos duradouros que provocaram câncer, malformações congênitas e mortes em milhões de vietnamitas e em milhares de veteranos de combate por várias gerações.",
            "C": "teve como único efeito estimular o crescimento acelerado de árvores frutíferas comestíveis que alimentaram as brigadas guerrilheiras do Vietcongue.",
            "D": "foi financiado exclusivamente por companhias mercantis da marinha sueca sem conhecimento dos generais norte-americanos.",
            "E": "foi interrompido logo nas primeiras semanas de 1960 após protestos diplomáticos formais expedidos pelo governo imperial do Japão."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre o emprego da guerra química na modalidade de terra arrasada ecológica no Vietnã (Operação Ranch Hand).\n- **Etapa 2:** Análise dos efeitos ecotoxicológicos e sanitários: a dioxina residual no solo e nas cadeias tróficas segue causando deformidades fetais graves e doenças oncológicas na população vietnamita e nos próprios soldados expostos ao desfolhante.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B retrata com rigor documental a magnitude humana e ecológica do legado criminoso do Agente Laranja."
    },
    {
        "id": "em-his-c33-q48",
        "difficulty": "alta",
        "enunciado": "A historiografia revisionista contemporânea sobre a Crise dos Mísseis de Cuba (1962), amparada na abertura de arquivos confidenciais do Kremlin e da Casa Branca, reavaliou a narrativa heroica tradicional segundo a qual John F. Kennedy teria vencido o confronto puramente pela firmeza militar inabalável. Essa nova interpretação histórica demonstra que:",
        "alternativas": {
            "A": "a crise encerrou-se mediante uma invasão anfíbia das praias de Havana executada por marinheiros canadenses desarmados.",
            "B": "a marinha dos Estados Unidos aceitou transferir a gestão do Canal do Panamá para oficiais do Ministério da Defesa da Romênia.",
            "C": "a resolução pacífica do conflito exigiu pragmatismo, concessões mútuas e diplomacia secreta, incluindo o compromisso formal de não invasão de Cuba por Washington e a retirada secreta dos mísseis Júpiter norte-americanos da Turquia, desfazendo o mito da capitulação unilateral humilhante de Nikita Kruschev.",
            "D": "o primeiro-ministro soviético retirou os mísseis após receber uma quantia trilionária em notas de dólares em espécie enviada pela família Kennedy.",
            "E": "Fidel Castro governou conjuntamente os arsenais atômicos dos EUA e da URSS ao longo de todo o ano de 1963."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Exame crítico da historiografia da Crise dos Mísseis e da desconstrução do mito da postura intransigente exclusiva dos EUA.\n- **Etapa 2:** Análise documental dos acordos secretos: Kruschev conseguiu garantias para a sobrevivência do regime cubano e a remoção dos mísseis da Turquia, enquanto Kennedy pôde apresentar a retirada pública dos mísseis soviéticos como vitória pessoal diante do eleitorado norte-americano.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expressa as descobertas da historiografia moderna sobre as negociações bilaterais de 1962."
    },
    {
        "id": "em-his-c33-q49",
        "difficulty": "alta",
        "enunciado": "Ao longo da década de 1960, a aparente unidade monolítica do bloco comunista internacional esfacelou-se com a eclosão da Ruptura Sino-Soviética entre a China de Mao Tsé-Tung e a União Soviética de Nikita Kruschev. Essa fratura geopolítica no socialismo derivava de:",
        "alternativas": {
            "A": "uma determinação da corte de Haia que transferiu a soberania de Pequim para corporações mercantis da Inglaterra.",
            "B": "uma disputa sobre tarifas aduaneiras de importação de seda e porcelana entre alfândegas municipais de Xangai.",
            "C": "um projeto conjunto sino-soviético para transformar todos os templos budistas em quartéis de infantaria mecanizada.",
            "D": "divergências doutrinárias profundas sobre a coexistência pacífica com o Ocidente, disputas territoriais fronteiriças ao longo do Rio Ussuri e a rejeição chinesa à pretensão de Moscou de exercer tutela exclusiva sobre o comunismo planetário.",
            "E": "uma aliança militar formal assinada por Mao Tsé-Tung com a Espanha franquista para expulsar pescadores do Mar da China."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão das origens históricas da cisão sino-soviética que alterou o equilíbrio de forças da Guerra Fria.\n- **Etapa 2:** Avaliação dos fatores determinantes: a desestalinização de Kruschev foi vista por Mao como 'revisionismo traidor'; a política de coexistência pacífica com os EUA desagradava Pequim; e atritos de fronteira no Rio Ussuri chegaram a confrontos armados diretos em 1969.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D identifica com exatidão as causas ideológicas e territoriais da fratura no bloco socialista."
    },
    {
        "id": "em-his-c33-q50",
        "difficulty": "alta",
        "enunciado": "A atuação diplomática e militar dos Estados Unidos durante a Guerra Fria apresentou uma notável contradição entre seus postulados retóricos e sua prática de segurança hemisférica. Essa contradição expressou-se no fato de que:",
        "alternativas": {
            "A": "o governo de Washington financiou a reconstrução de castelos medievais feudais em territórios neutros da Europa Oriental.",
            "B": "os presidentes dos EUA exigiam o fechamento das bolsas de valores de Nova York para priorizar cooperativas rurais comunitárias.",
            "C": "as tropas norte-americanas combatiam sob o lema da defesa do comunismo agrário em todas as suas incursões no Sudeste Asiático.",
            "D": "os congressistas dos EUA aprovaram a cessão de suas frotas militares marítimas ao controle permanente do Vaticano.",
            "E": "embora proclamasse atuar em defesa global da democracia e das liberdades individuais, o governo norte-americano financiou golpes de Estado, apoiou ditaduras militares sangrentas e patrocinou a repressão a oposições civis no Sul Global (como na América Latina) sob a égide da Doutrina de Segurança Nacional."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise crítica da contradição ética e política da política externa norte-americana entre 1947 e 1989.\n- **Etapa 2:** Confrontação entre a retórica da 'liderança do mundo livre' e a realidade operacional: a contenção do comunismo sobrepôs-se à defesa das liberdades civis, resultando no apoio a regimes despóticos e autoritários em nome da estabilidade pró-capitalista.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E resume essa discrepância essencial evidenciada pela historiografia das relações internacionais."
    },
    {
        "id": "em-his-c33-q51",
        "difficulty": "alta",
        "enunciado": "A Corrida Espacial entre Estados Unidos e União Soviética constituiu mais do que uma disputa tecnológica; ela funcionou como uma transposição simbólica da rivalidade bélica bipolar. Essa dimensão simbólica fundamentava-se na premissa de que:",
        "alternativas": {
            "A": "o pioneirismo e a eficácia na conquista do cosmos serviam como prova indiscutível, perante os povos do mundo, da superioridade científica, técnica e moral do sistema socioeconômico que os patrocinava, além de validar a capacidade de fabricar mísseis balísticos de alcance intercontinental.",
            "B": "a exploração do espaço tinha como único objetivo capturar asteroides de platina para custear o pagamento de aposentadorias de marinheiros na Escandinávia.",
            "C": "a colocação de satélites em órbita visava exclusivamente monitorar o tráfego de carruagens nas estradas de terra da Europa Central.",
            "D": "os dois países haviam unificado seus programas de exploração espacial sob um tratado que proibia o lançamento de foguetes a combustível líquido.",
            "E": "a vitória na corrida lunar outorgava autoridade jurídica à nação pioneira para cobrar aluguéis de todas as companhias de aviação civil do planeta."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre o papel ideológico e estratégico da exploração espacial na Guerra Fria.\n- **Etapa 2:** Identificação dos dois níveis de impacto: no plano da propaganda, cada missão representava o triunfo do capitalismo ou do socialismo; no plano militar, o domínio da tecnologia de foguetes espaciais era o espelho exato do domínio dos foguetes balísticos nucleares (ICBM).\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A conecta com propriedade as facetas de propaganda simbólica e dissuasão bélica da Corrida Espacial."
    },
    {
        "id": "em-his-c33-q52",
        "difficulty": "alta",
        "enunciado": "A Batalha de Dien Bien Phu (1954), na qual o exército colonial francês foi derrotado de maneira humilhante pelas forças de libertação vietnamitas (Viet Minh) comandadas pelo general Vo Nguyen Giap, gerou consequências geopolíticas decisivas para a Guerra Fria porque:",
        "alternativas": {
            "A": "consolidou o controle perpétuo do império colonial francês sobre toda a península da Indochina até os dias atuais.",
            "B": "encerrou o domínio imperialista francês na região, levou aos Acordos de Genebra que dividiram temporariamente o país no Paralelo 17º e abriu caminho para a intervenção militar direta e progressiva dos Estados Unidos no Sudeste Asiático.",
            "C": "provocou a renúncia imediata de todos os governantes da marinha japonesa e a desmilitarização de Tóquio.",
            "D": "determinou a entrega de todas as cidades do Vietnã para companhias de navegação da Holanda.",
            "E": "extinguiu a atuação do movimento comunista na Ásia e transferiu a guerrilha para os portos da bacia do Mediterrâneo."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do desfecho da Primeira Guerra da Indochina e da Batalha de Dien Bien Phu em 1954.\n- **Etapa 2:** Exame das consequências históricas: a derrota francesa precipitou a assinatura dos Acordos de Genebra de 1954, dividindo o Vietnã em dois Estados no Paralelo 17º e criando o vácuo de poder que os Estados Unidos preencheram para conter o comunismo.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B sintetiza com precisão os desdobramentos geopolíticos do colapso colonial francês."
    },
    {
        "id": "em-his-c33-q53",
        "difficulty": "alta",
        "enunciado": "No início da década de 1960, a administração do presidente John F. Kennedy promoveu uma alteração doutrinária na postura militar dos Estados Unidos, substituindo a estratégia da 'Retaliação Massiva' (Massive Retaliation) da era Eisenhower pela doutrina da 'Resposta Flexível' (Flexible Response). O propósito dessa mudança doutrinária consistia em:",
        "alternativas": {
            "A": "renunciar a quaisquer forças armadas regulares para depender unicamente de comissões de arbitragem da Cruz Vermelha.",
            "B": "transferir o controle dos mísseis nucleares norte-americanos para almirantes da marinha portuguesa.",
            "C": "dotar os EUA de um espectro graduado de opções defensivas e ofensivas (incluindo forças de elite para contrainsurgência, forças convencionais e armas nucleares táticas), evitando o dilema entre a humilhação diplomática ou a hecatombe atômica total em conflitos regionais periféricos.",
            "D": "proibir a utilização de tropas de infantaria em florestas tropicais para priorizar a proteção de canais marítimos no Ártico.",
            "E": "entregar todas as bases militares dos EUA no exterior a governadores eleitos pelos partidos socialistas do Leste Europeu."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão das mutações doutrinárias no pensamento de defesa norte-americano na Guerra Fria.\n- **Etapa 2:** Identificação dos limites da 'retaliação massiva': ameaçar com armas nucleares globais diante de pequenas insurgências guerrilheiras carecia de credibilidade; a 'resposta flexível' permitiu calibrar a intervenção, fomentando tropas especiais (como os Boinas Verdes) e forças convencionais.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe com fidelidade técnica a transição para a estratégia da resposta flexível."
    },
    {
        "id": "em-his-c33-q54",
        "difficulty": "alta",
        "enunciado": "A eclosão e o desfecho da Guerra da Coreia (1950–1953) produziram transformações estruturais de longo prazo no aparelho estatal e na política externa dos Estados Unidos. Entre essas transformações estruturais sobressaiu:",
        "alternativas": {
            "A": "a dissolução definitiva do Pentágono e a redução compulsória do efetivo do exército nacional a menos de dez mil praças.",
            "B": "a assinatura de um pacto perpétuo de união alfandegária e cambial com as províncias agrícolas da China de Mao Tsé-Tung.",
            "C": "o abandono do modelo capitalista e a estatização compulsória de todas as fábricas automobilísticas de Detroit.",
            "D": "a implementação acelerada das diretrizes do documento NSC-68, triplicando os orçamentos militares norte-americanos, militarizando permanentemente a política externa de Washington e consolidando a expansão global de bases militares permanentes pelo planeta.",
            "E": "a renúncia expressa a qualquer aliança de defesa com os governos da Europa Ocidental e a extinção da OTAN."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise dos impactos da Guerra da Coreia sobre a estrutura de segurança nacional e fiscal dos EUA.\n- **Etapa 2:** Exame do relatório NSC-68 de 1950: o conflito na península coreana forneceu o pretexto político para colocar em prática uma monumental militarização orçamentária dos EUA, ampliando bases mundiais e firmando alianças com Japão, Coreia do Sul e Taiwan.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D capta a consequência estrutural permanente da Guerra da Coreia no complexo de poder americano."
    },
    {
        "id": "em-his-c33-q55",
        "difficulty": "alta",
        "enunciado": "A desintegração progressiva da ordem bipolar entre 1989 e 1991 culminou na queda do Muro de Berlim e na dissolução formal da União Soviética. A respeito das causas históricas e consequências imediatas desse desfecho, é correto assinalar que:",
        "alternativas": {
            "A": "a dissolução do bloco soviético foi determinada por uma invasão militar conjunta das marinhas da OTAN contra o porto de São Petersburgo em 1990.",
            "B": "a Alemanha Oriental anexou militarmente toda a República Federal da Alemanha e instituiu uma ditadura de partido comunista unificado.",
            "C": "o esgotamento econômico soviético decorreu exclusivamente de secas agrícolas prolongadas nas florestas de pinheiros do Polo Ártico.",
            "D": "a Guerra Fria encerrou-se com a recriação do Império Austro-Húngaro sob a autoridade da Igreja Ortodoxa russa.",
            "E": "a exaustão econômica do modelo centralizado soviético (agravada pela corrida armamentista), somada às reformas de abertura da Glasnost e da Perestroika de Mikhail Gorbachev e à emergência de movimentos democráticos populares, precipitou o colapso do império soviético, inaugurando uma nova ordem geopolítica unipolar liderada temporariamente pelos EUA."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Avaliação das variáveis explicativas do esgotamento da Guerra Fria e da queda do bloco soviético (1989–1991).\n- **Etapa 2:** Identificação dos fatores convergentes: a crise estrutural do modelo de planejamento central, a sobrecarga de gastos militares, o impasse no Afeganistão e as reformas de Gorbachev abriram comportas para o despertar cívico e nacional nas repúblicas e satélites soviéticos, levando ao colapso pacífico do bloco.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E resume com propriedade os vetores endógenos e exógenos que selaram o fim da ordem bipolar."
    },
    {
        "id": "em-his-c33-q56",
        "difficulty": "alta",
        "enunciado": "Em janeiro de 1961, ao pronunciar seu discurso de despedida da presidência dos Estados Unidos, o general e ex-comandante das forças aliadas Dwight D. Eisenhower emitiu uma célebre advertência à nação advertindo contra os perigos da formação de um 'complexo militar-industrial'. Eisenhower alertava para:",
        "alternativas": {
            "A": "a aliança simbiótica e o poder desmedido adquirido pela convergência entre a gigantesca máquina militar permanente do Estado e a poderosa indústria privada de armamentos, capaz de distorcer prioridades democráticas, capturar orçamentos públicos e incentivar a continuidade da Guerra Fria para justificar lucros corporativos contínuos.",
            "B": "a infiltração de sacerdotes pacifistas budistas nos comandos das fábricas de munição pesada do Vale do Tennessee.",
            "C": "a necessidade premente de privatizar os portos navais de guerra e entregá-los a comerciantes de algodão da Carolina do Sul.",
            "D": "o risco de que fazendeiros camponeses de milho tomassem o controle do Pentágono para fechar indústrias petroquímicas.",
            "E": "o dever cívico de fechar todas as escolas técnicas federais para evitar que operários aprendessem a desenhar mapas topográficos."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão histórica do discurso de despedida de Eisenhower em 1961 e de sua lucidez crítica vinda de um proeminente general republicano.\n- **Etapa 2:** Análise do conceito do complexo militar-industrial: a pressão de interesses combinados entre generais do Pentágono e grandes empresas bélicas (Lockheed, Boeing, etc.) alimentava a corrida armamentista permanente como motor lucrativo, ameaçando os freios republicanos da democracia americana.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A reflete com fidelidade o cerne da advertência de Eisenhower."
    },
    {
        "id": "em-his-c33-q57",
        "difficulty": "alta",
        "enunciado": "A Crise de Suez (1956), desencadeada pela nacionalização do Canal de Suez promovida pelo presidente egípcio Gamal Abdel Nasser, culminou em uma invasão militar conjunta deflagrada por Grã-Bretanha, França e Israel contra o Egito. A reação das superpotências (EUA e URSS), que exigiram a retirada imediata das forças invasoras, representou:",
        "alternativas": {
            "A": "o fortalecimento militar definitivo dos impérios coloniais europeus tradicionais como soberanos absolutos do Oriente Médio.",
            "B": "a consagração do declínio definitivo da Grã-Bretanha e da França como potências imperiais globais autônomas, demonstrando que nenhuma intervenção militar relevante no mundo pós-1945 poderia subsistir sem a concordância expressa das duas superpotências da Guerra Fria.",
            "C": "a unificação territorial compulsória de todo o norte da África sob a administração direta de diplomatas de Genebra.",
            "D": "a rendição do exército dos Estados Unidos perante a marinha real britânica em águas territoriais do Mar Vermelho.",
            "E": "a entrega de todos os poços de petróleo do Oriente Médio à supervisão exclusiva de monges católicos espanhóis."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do impacto geopolítico da Crise de Suez em 1956 para as velhas potências imperiais europeias.\n- **Etapa 2:** Identificação da dinâmica bipolar: quando Eisenhower ameaçou quebrar financeiramente a Grã-Bretanha e Kruschev ameaçou bombardear capitais europeias, Londres e Paris foram forçadas a um recuo humilhante, selando o fim de sua capacidade imperial autônoma.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B explicita com precisão o divisor de águas que consagrou a soberania exclusiva da ordem bipolar sobre os velhos impérios."
    },
    {
        "id": "em-his-c33-q58",
        "difficulty": "alta",
        "enunciado": "Após a invasão militar soviética que esmagou a Primavera de Praga na Tchecoslováquia em 1968, o líder soviético Leonid Brejnev formulou a chamada 'Doutrina Brejnev' (ou Doutrina da Soberania Limitada). Essa diretriz postulava que:",
        "alternativas": {
            "A": "qualquer república soviética possuía o direito soberano irrestrito de adotar o capitalismo e integrar a OTAN quando desejasse.",
            "B": "o território da Tchecoslováquia deveria ser desocupado imediatamente para permitir eleições livres supervisionadas pelos Estados Unidos.",
            "C": "quando forças hostis ao socialismo ameaçassem o regime comunista em qualquer país do bloco, isso deixava de ser um problema interno daquele país para tornar-se uma ameaça comum a todos os países socialistas, legitimando a intervenção armada de Moscou e do Pacto de Varsóvia para restaurar a ordem.",
            "D": "as fronteiras de todos os países do Leste Europeu deveriam ser dissolvidas para criar cooperativas agrícolas autônomas desprovidas de exércitos regulares.",
            "E": "as decisões sobre desarmamento atômico deveriam ser tomadas por votação secreta de operários industriais da Finlândia."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão das bases conceituais da Doutrina Brejnev formulada no contexto pós-repressão da Primavera de Praga (1968).\n- **Etapa 2:** Exame do princípio da soberania limitada: o destino de cada nação do bloco estava subordinado à preservação do socialismo internacional; nenhum governo satélite tinha a liberdade de se desviar da órbita política de Moscou sem enfrentar intervenção armada.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expressa com fidelidade a tese da soberania limitada da Doutrina Brejnev."
    },
    {
        "id": "em-his-c33-q59",
        "difficulty": "alta",
        "enunciado": "Durante a Guerra do Vietnã, o teatro de operações bélicas estendeu-se clandestinamente para além das fronteiras vietnamitas, atingindo profundamente os territórios vizinhos do Laos e do Camboja. A motivação e o impacto dessas operações secretas de bombardeio maciço executadas pelos EUA residiam em:",
        "alternativas": {
            "A": "resgatar monges budistas isolados em mosteiros de altitude para transportá-los a cidades costeiras da Suécia.",
            "B": "proteger as colheitas de arroz de famílias camponesas locais contra enchentes repentinas de rios tropicais.",
            "C": "instalar bases de lançamento de satélites científicos para cooperar com o programa espacial da União Soviética.",
            "D": "destruir a infraestrutura logística da 'Trilha Ho Chi Minh' — rede oculta de túneis e estradas de floresta pela qual o Vietnã do Norte abastecia guerrilheiros vietcongues no Sul —, cuja destruição maciça desestabilizou governos locais e abriu caminho para a ascensão de regimes sanguinários, como o Khmer Vermelho no Camboja.",
            "E": "estabelecer um mercado comum de livre comércio de manufaturas de borracha entre o Camboja e os estados do norte dos EUA."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da regionalização da guerra no Sudeste Asiático através do bombardeio encoberto das rotas de suprimento vietcongues.\n- **Etapa 2:** Avaliação das consequências no Camboja e Laos: as milhões de toneladas de bombas lançadas ilegalmente sobre vilas rurais desmantelaram as sociedades camponesas, gerando o colapso institucional que permitiu a tomada do poder pelo Khmer Vermelho de Pol Pot no Camboja.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D articula com exatidão a lógica militar da Trilha Ho Chi Minh e a catástrofe política resultante."
    },
    {
        "id": "em-his-c33-q50_alt",
        "difficulty": "alta",
        "enunciado": "Ao analisar o legado geopolítico e estrutural global deixado pela Guerra Fria após 1991, os historiadores destacam que a confrontação de quase meio século entre superpotências produziu impactos duradouros no sistema internacional. Assinale a proposição que sintetiza com precisão esse legado histórico:",
        "alternativas": {
            "A": "A restauração de monarquias absolutistas feudais em todas as capitais do Leste Europeu e a extinção de todas as instituições universitárias públicas no hemisfério norte.",
            "B": "O desarmamento geral imediato de todos os países do mundo e a criação de uma força policial global desarmada liderada por cooperativas rurais do Peru.",
            "C": "O isolamento completo da economia dos Estados Unidos e a conversão do comércio internacional ao escambo de trigo e sal.",
            "D": "A descentralização das decisões bélicas planetárias para pequenas cidades desarmadas localizadas nas margens do Rio Tâmisa.",
            "E": "A proliferação global de arsenais nucleares remanescentes, a proliferação de conflitos armados étnico-nacionalistas reprimidos durante a bipolaridade e a emergência de Estados fragilizados no Sul Global em decorrência de décadas de intervenções bélicas por procuração."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Balanço histórico do encerramento da Guerra Fria e das heranças estruturais legadas à ordem mundial contemporânea.\n- **Etapa 2:** Identificação dos nós críticos pós-1991: as dezenas de milhares de ogivas nucleares herdadas, o desmantelamento violento da Iugoslávia e guerras no Cáucaso (conflitos étnicos antes sufocados pela Guerra Fria) e a herança de regimes arruinados e guerrilhas armadas pelo Sul Global.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E resume com propriedade a complexidade e as sequelas globais do legado da Guerra Fria."
    }
]

def check_gab_distribution(qs):
    counts = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    prev = None
    streak = 1
    max_streak = 1
    for i, q in enumerate(qs):
        g = q["gabarito"]
        counts[g] += 1
        if g == prev:
            streak += 1
            if streak > max_streak:
                max_streak = streak
        else:
            streak = 1
        prev = g
    print(f"Gabarito distribution: {counts}, Max streak: {max_streak}")
    assert counts == {"A": 12, "B": 12, "C": 12, "D": 12, "E": 12}, f"Contagem incorreta: {counts}"
    assert max_streak == 1, f"Streak excedido: {max_streak}"

def generate_markdown(qs):
    lines = []
    lines.append("---")
    lines.append('série: "Ensino Médio"')
    lines.append('disciplina: "História"')
    lines.append('objeto_de_conhecimento: "A Divisão Geopolítica do Mundo Pós-1945: O Confronto Ideológico e Estratégico entre Estados Unidos (Bloco Capitalista) e União Soviética (Bloco Socialista); A Doutrina Truman, O Plano Marshall e a Resposta do Comecon; As Alianças Militares Antagônicas: OTAN e Pacto de Varsóvia; A Divisão da Alemanha e o Muro de Berlim; O Terror Nuclear da Destruição Mútua Assegurada (MAD); A Corrida Espacial; As Guerras Regionais por Procuração: A Guerra da Coreia (1950-1953), A Crise dos Mísseis em Cuba (1962) e a Guerra do Vietnã (1959-1975)."')
    lines.append('ebook_fonte: "em-his-c33-guerra-fria-ordem-bipolar-cortina-ferro-guerras-procuracao.md"')
    lines.append('habilidades: "EM13CHS102, EM13CHS201, EM13CHS202, EM13CHS204, EM13CHS603"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: A Guerra Fria e a Ordem Bipolar: Cortina de Ferro, Corrida Armamentista e Guerras por Procuração")
    lines.append("")
    
    letras = ["a", "b", "c", "d", "e"]
    habs = ["EM13CHS102", "EM13CHS201", "EM13CHS202", "EM13CHS204", "EM13CHS603"]
    slug_objeto = "guerra-fria-ordem-bipolar-cortina-ferro-guerras-procuracao"
    
    # Nível Básico
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")
    for i in range(20):
        q = qs[i]
        q_num = i + 1
        hab = habs[i % len(habs)]
        lines.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {q_num}")
        lines.append("")
        lines.append(q["enunciado"])
        lines.append("")
        for key in ["A", "B", "C", "D", "E"]:
            lines.append(f"{key.lower()}) {q['alternativas'][key]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito'].lower()}")
        lines.append("")
        lines.append(f"**Resolução:** {q['resolucao']}")
        lines.append("")
        
    # Nível Intermediário
    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    for i in range(20, 40):
        q = qs[i]
        q_num = i + 1
        hab = habs[i % len(habs)]
        lines.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {q_num}")
        lines.append("")
        lines.append(q["enunciado"])
        lines.append("")
        for key in ["A", "B", "C", "D", "E"]:
            lines.append(f"{key.lower()}) {q['alternativas'][key]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito'].lower()}")
        lines.append("")
        lines.append(f"**Resolução:** {q['resolucao']}")
        lines.append("")
        
    # Nível Difícil
    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    for i in range(40, 60):
        q = qs[i]
        q_num = i + 1
        hab = habs[i % len(habs)]
        lines.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {q_num}")
        lines.append("")
        lines.append(q["enunciado"])
        lines.append("")
        for key in ["A", "B", "C", "D", "E"]:
            lines.append(f"{key.lower()}) {q['alternativas'][key]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito'].lower()}")
        lines.append("")
        resol = q["resolucao"]
        if "##### Resolução Detalhada:" in resol:
            resol = resol.replace("##### Resolução Detalhada:", "**Resolução Detalhada:**")
        elif not resol.startswith("**Resolução Detalhada:**"):
            resol = "**Resolução Detalhada:**\n" + resol
        lines.append(resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- ARON, Raymond. *Paz e Guerra entre as Nações*. Brasília: Editora da UnB, 2002.")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- GADDIS, John Lewis. *História da Guerra Fria*. Rio de Janeiro: Nova Fronteira, 2006.")
    lines.append("- GADDIS, John Lewis. *The Long Peace: Inquiries into the History of the Cold War*. Oxford: Oxford University Press, 1987.")
    lines.append("- HOBSBAWM, Eric J. *A Era dos Extremos: O Breve Século XX (1914-1991)*. São Paulo: Companhia das Letras, 1995.")
    lines.append("- KENNAN, George F. *American Diplomacy (1900-1950)*. Chicago: University of Chicago Press, 1984.")
    lines.append("- KENNEDY, Robert F. *Treze Dias: A Crise dos Mísseis de Cuba*. Rio de Janeiro: Record, 2002.")
    lines.append("- WESTAD, Odd Arne. *The Global Cold War: Third World Interventions and the Making of Our Times*. Cambridge: Cambridge University Press, 2005.")

    return "\n".join(lines)

def main():
    check_gab_distribution(questions)
    md_content = generate_markdown(questions)
    
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c33.md"
    dest_path = r"content/medio/volume-unico/historia/eixo-3-territorio-fronteiras/cap-33-guerra-fria-ordem-bipolar-cortina-ferro-guerras-procuracao/ebooks/em-his-c33-guerra-fria-ordem-bipolar-cortina-ferro-guerras-procuracao-exercicios.md"

    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"Rascunho gravado em: {draft_path}")

    # Checagem de hífens com maiúsculas
    hyphen_upper = set(re.findall(r'\b([A-ZÁÉÍÓÚ][a-z]+-[A-ZÁÉÍÓÚ][a-z]+)\b', md_content))
    print(f"Atenção: Palavras com hífen e maiúsculas encontradas: {hyphen_upper}")

    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print("Executando validador oficial...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:\n" + res.stdout)
    if res.stderr:
        print("STDERR:\n" + res.stderr)
    
    if res.returncode == 0:
        print("Sucesso absoluto! Capítulo 33 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {res.returncode}). Verifique os erros acima.")

if __name__ == "__main__":
    main()

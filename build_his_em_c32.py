# -*- coding: utf-8 -*-
"""
Script de automação para construção e validação da lista de exercícios de História - EM:
Capítulo 32: A Segunda Guerra Mundial: Expansionismo Territorial do Eixo, Batalhas Globais e a Ordem Pós-Guerra
"""

import os
import re
import subprocess

questions = [
    # --- BLOCO 1: QUESTÕES BÁSICAS (Q01 a Q20) ---
    {
        "id": "em-his-c32-q01",
        "difficulty": "baixa",
        "enunciado": "Na formulação ideológica do nacional-socialismo alemão desenvolvida por Adolf Hitler na obra Mein Kampf (1925), o conceito de Lebensraum (Espaço Vital) orientava diretamente a política territorial externa do Terceiro Reich. Esse conceito estabelecia como objetivo prioritário:",
        "alternativas": {
            "A": "a expansão militar e territorial sobre o Leste Europeu para anexar terras férteis, subjugar populações eslavas e obter recursos energéticos e agrícolas essenciais à autossuficiência do Reich.",
            "B": "a recuperação exclusiva das antigas possessões coloniais alemãs na África Subsaariana perdidas ao término da Primeira Guerra Mundial com a assinatura do Tratado de Versalhes.",
            "C": "a celebração de uma aliança federativa perpétua entre potências democráticas e regimes autoritários para manter a paz permanente e desmilitarizar a Europa Central.",
            "D": "a transferência em massa de toda a produção fabril alemã para as cidades litorâneas do Mediterrâneo sob supervisão conjunta com o governo fascista da Itália.",
            "E": "o fechamento completo das fronteiras territoriais alemãs contra influências estrangeiras, sem ambições militares de anexação fora do território da Alemanha de 1919."
        },
        "gabarito": "A",
        "resolucao": "O conceito nazista de Lebensraum previa a conquista militar de territórios a leste da Alemanha (Polônia, Ucrânia, Rússia ocidental), visando escravizar povos eslavos e garantir fontes de matérias-primas e terras férteis para sustentar o Terceiro Reich."
    },
    {
        "id": "em-his-c32-q02",
        "difficulty": "baixa",
        "enunciado": "Durante as décadas de 1930 e 1940, o Império do Japão implementou uma agressiva política militar de expansão territorial na Ásia continental e no sudeste asiático sob o lema oficial da 'Esfera de Coprosperidade da Grande Ásia Oriental'. Na prática material e geopolítica, essa ofensiva japonesa visava:",
        "alternativas": {
            "A": "financiar movimentos camponeses de inspiração marxista para implantar repúblicas populares em territórios submetidos ao domínio das potências imperiais britânica e francesa.",
            "B": "assegurar o suprimento imediato de matérias-primas essenciais à sua indústria bélica, tais como o petróleo indonésio, a borracha da Malásia e o carvão e minério de ferro chineses.",
            "C": "promover a unificação pacífica de todos os reinos e impérios asiáticos sob a regência de um parlamento representativo sediado em Nanquim.",
            "D": "reforçar a soberania política da China e da Coreia contra interesses comerciais das grandes companhias de navegação dos Estados Unidos.",
            "E": "criar uma ampla zona de livre comércio sem barreiras alfandegárias governada harmonicamente pelas marinhas de guerra da China, da Índia e do Japão."
        },
        "gabarito": "B",
        "resolucao": "A expansão militar japonesa, marcada por invasões cruéis como o Massacre de Nanquim em 1937, derivava da necessidade premente de garantir fontes de matérias-primas (petróleo, borracha, ferro) indisponíveis no arquipélago japonês."
    },
    {
        "id": "em-his-c32-q03",
        "difficulty": "baixa",
        "enunciado": "Diante das sucessivas agressões militares e violações de tratados internacionais cometidas pela Alemanha de Hitler nos anos 1930 (como a remilitarização da Renânia e a anexação da Áustria), os governos da Grã-Bretanha e da França adotaram uma linha de ação diplomática conhecida historicamente como Política de Apaziguamento. Essa política atingiu seu momento máximo com:",
        "alternativas": {
            "A": "a assinatura do Tratado de Roma, que formalizou o envio imediato de corpos expedicionários franceses para proteger os povos balcânicos contra invasões do Eixo.",
            "B": "a imposição de um bloqueio naval severo no Mar do Norte que inviabilizou as importações marítimas da indústria alemã entre 1936 e 1938.",
            "C": "a celebração do Acordo de Munique em setembro de 1938, no qual as potências ocidentais consentiram na cessão da região dos Sudetos tchecoslovacos à Alemanha de Hitler.",
            "D": "a exclusão unilateral da Alemanha do Conselho de Segurança da Liga das Nações e o corte total de laços diplomáticos por parte de Paris e Londres.",
            "E": "a declaração imediata de guerra à Alemanha nazista em solidariedade à soberania territorial da Tchecoslováquia logo após a crise dos Sudetos."
        },
        "gabarito": "C",
        "resolucao": "A Política de Apaziguamento procurou satisfazer exigências parciais de Hitler para evitar um conflito geral, culminando no Acordo de Munique (1938), que entregou os Sudetos tchecos à Alemanha nazista sem a concordância do governo de Praga."
    },
    {
        "id": "em-his-c32-q04",
        "difficulty": "baixa",
        "enunciado": "Em agosto de 1939, a diplomacia internacional foi surpreendida pela formalização do Pacto Germano-Soviético de Não-Agressão (conhecido como Pacto Ribbentrop-Molotov). Além do compromisso público de abstenção de conflito direto entre os dois signatários, o acordo continha um protocolo secreto que previa:",
        "alternativas": {
            "A": "o financiamento conjunto para a modernização da marinha mercante dos Estados Unidos em caso de conflito no Oceano Pacífico.",
            "B": "o envio de divisões blindadas soviéticas para apoiar as forças militares italianas no norte da África contra a presença militar britânica.",
            "C": "a imediata renúncia alemã a quaisquer pretensões territoriais sobre as cidades portuárias do Mar Báltico e o fechamento do porto de Danzig.",
            "D": "a partilha territorial da Polônia entre a Alemanha nazista e a União Soviética e a delimitação de zonas de influência mútua no Leste Europeu.",
            "E": "a unificação das lideranças diplomáticas das duas nações em uma comissão permanente para mediar disputas fronteiriças na Ásia Central."
        },
        "gabarito": "D",
        "resolucao": "O Pacto Ribbentrop-Molotov assegurou a Hitler a neutralidade temporária soviética para iniciar a guerra sem enfrentar duas frentes, prevendo secretamente a partilha da Polônia e a influência soviética no Báltico e Finlândia."
    },
    {
        "id": "em-his-c32-q05",
        "difficulty": "baixa",
        "enunciado": "A eclosão formal da Segunda Guerra Mundial na Europa deu-se a partir de um evento militar fulminante ocorrido no início de setembro de 1939. Assinale a alternativa que identifica corretamente a ação bélica desencadeadora do conflito global:",
        "alternativas": {
            "A": "O ataque aéreo preventivo lançado pela marinha britânica contra as instalações portuárias alemãs no porto de Hamburgo.",
            "B": "A invasão da Dinamarca e da Noruega por tropas paraquedistas da Luftwaffe em busca de posições de mineração de ferro.",
            "C": "O bombardeio nuclear norte-americano contra as bases de lançamento de mísseis instaladas na Normandia francesa.",
            "D": "A ofensiva militar italiana contra a Grécia e a Albânia que desestabilizou o equilíbrio diplomático da bacia do Mediterrâneo.",
            "E": "A invasão das fronteiras territoriais da Polônia por divisões blindadas e ataques aéreos da Alemanha nazista em 1º de setembro de 1939."
        },
        "gabarito": "E",
        "resolucao": "A invasão da Polônia em 1º de setembro de 1939 violou as garantias de segurança europeias, levando Grã-Bretanha e França a declararem guerra formal à Alemanha nazista em 3 de setembro de 1939."
    },
    {
        "id": "em-his-c32-q06",
        "difficulty": "baixa",
        "enunciado": "Nas fases iniciais da Segunda Guerra Mundial, o exército alemão obteve vitórias fulminantes contra exércitos continentais graças à aplicação da inovadora doutrina militar da Blitzkrieg (Guerra-Relâmpago). Essa doutrina operacional caracterizava-se por:",
        "alternativas": {
            "A": "combinar ataques de bombardeio aéreo tático (Stukas), penetrações rápidas e profundas de divisões de tanques blindados (Panzer) e cerco veloz por infantaria motorizada coordenada por rádio.",
            "B": "estabelecer longas linhas estáticas de trincheiras fortificadas com campos minados para desgastar lentamente o efetivo inimigo por meio de fogo de artilharia pesada.",
            "C": "privilegiar o emprego exclusivo de submarinos oceânicos para estrangular a rota de abastecimento marítimo de combustíveis sem necessidade de forças terrestres.",
            "D": "promover negociações secretas de rendição antes de qualquer ofensiva de infantaria, descartando o uso de armamentos de aviação e veículos blindados.",
            "E": "mobilizar massas de soldados a pé em ondas humanas desprovidas de cobertura blindada para saturar as trincheiras defensivas adversárias."
        },
        "gabarito": "A",
        "resolucao": "A Blitzkrieg rompeu a lógica estática da Primeira Guerra ao articular no tempo e no espaço aviação tática de mergulho (Stukas), tanques Panzer concentrados e infantaria motorizada com forte apoio de comunicação por rádio."
    },
    {
        "id": "em-his-c32-q07",
        "difficulty": "baixa",
        "enunciado": "Durante a Batalha da França, em maio e junho de 1940, o rápido avanço dos blindados alemães que contornaram a Linha Maginot encurralou centenas de milhares de soldados aliados junto ao Canal da Mancha. A operação de evacuação marítima em massa que salvou o núcleo do exército britânico e tropas francesas ocorreu na praia de:",
        "alternativas": {
            "A": "Stalingrad.",
            "B": "Dunquerque.",
            "C": "Normandia.",
            "D": "Monte Castello.",
            "E": "Pearl Harbor."
        },
        "gabarito": "B",
        "resolucao": "A Batalha e Evacuação de Dunquerque (Operação Dínamo) mobilizou navios de guerra e centenas de embarcações civis para resgatar mais de 330 mil soldados aliados encurralados pela Wehrmacht."
    },
    {
        "id": "em-his-c32-q08",
        "difficulty": "baixa",
        "enunciado": "Após a capitulação da França em junho de 1940 perante a Alemanha nazista, o território francês foi administrativamente dividido. A porção centro-sul do país passou a ser administrada por um governo colaboracionista com sede em Vichy, liderado pelo marechal:",
        "alternativas": {
            "A": "Charles de Gaulle.",
            "B": "Georges Clemenceau.",
            "C": "Philippe Pétain.",
            "D": "François Mitterrand.",
            "E": "Jean Moulin."
        },
        "gabarito": "C",
        "resolucao": "O marechal Philippe Pétain chefiou o regime colaboracionista de Vichy, que se submeteu às diretrizes do Terceiro Reich, enquanto o general Charles de Gaulle organizava a França Livre a partir de Londres."
    },
    {
        "id": "em-his-c32-q09",
        "difficulty": "baixa",
        "enunciado": "Na segunda metade de 1940, a Grã-Bretanha sustentou isoladamente a resistência ao Terceiro Reich durante a célebre Batalha da Inglaterra. Um dos fatores tecnológicos decisivos que permitiu aos caças da Royal Air Force (RAF) derrotar os ataques aéreos da Luftwaffe alemã foi:",
        "alternativas": {
            "A": "o emprego pioneiro de bombas atômicas táticas instaladas em aeronaves bimotoras.",
            "B": "o uso de navios couraçados dotados de blindagem magnética para patrulhar o Rio Tâmisa.",
            "C": "a mobilização de tropas montadas a cavalo para interceptar paraquedistas nos litorais escoceses.",
            "D": "a utilização de um sistema integrado de detecção por Radar que alertava antecipadamente sobre o deslocamento de esquadrilhas inimigas.",
            "E": "a instalação de redes subterrâneas de cabos elétricos para eletrificar as praias do Canal da Mancha."
        },
        "gabarito": "D",
        "resolucao": "A rede de radares britânicos (Chain Home) fornecia informações em tempo real sobre a aproximação dos aviões alemães, permitindo à RAF orientar seus caças Spitfire e Hurricane com economia e eficácia."
    },
    {
        "id": "em-his-c32-q10",
        "difficulty": "baixa",
        "enunciado": "Em 22 de junho de 1941, Adolf Hitler ordenou o início da maior invasão militar terrestre da história humana, rasgando o pacto de não-agressão firmado com a União Soviética e lançando milhões de combatentes do Eixo contra o território soviético. Essa gigantesca ofensiva recebeu a designação militar de:",
        "alternativas": {
            "A": "Operação Overlord.",
            "B": "Operação Bagration.",
            "C": "Operação Market Garden.",
            "D": "Operação Dínamo.",
            "E": "Operação Barbarossa."
        },
        "gabarito": "E",
        "resolucao": "A Operação Barbarossa consistiu na invasão em grande escala da União Soviética pelas forças do Eixo em 1941, abrindo a frente oriental, o cenário mais sangrento do conflito global."
    },
    {
        "id": "em-his-c32-q11",
        "difficulty": "baixa",
        "enunciado": "No avanço das tropas do Terceiro Reich em direção ao território soviético a partir de 1941, as operações militares foram acompanhadas pela atuação dos Einsatzgruppen da SS. A função principal desses grupos paramilitares de extermínio consistia em:",
        "alternativas": {
            "A": "perseguir e executar sumariamente populações judaicas, comissários políticos comunistas e civis locais em valas comuns nas regiões recém-ocupadas.",
            "B": "construir hospitais de campanha destinados ao acolhimento humanitário de prisioneiros de guerra feridos no campo de batalha.",
            "C": "estabelecer missões diplomáticas para intermediar a entrega ordenada de armamentos soviéticos aos comandos de infantaria britânica.",
            "D": "reparar vias férreas e estações de trem para assegurar a distribuição regular de remédios e alimentos entre camponeses ucranianos.",
            "E": "treinar brigadas de guerrilha camponesa autônoma para defender a integridade de monumentos históricos e catedrais medievais."
        },
        "gabarito": "A",
        "resolucao": "Os Einsatzgruppen operavam como esquadrões da morte na retaguarda da Wehrmacht, praticando fuzilamentos em massa de judeus, ativistas soviéticos e minorias (como no massacre de Babi Yar)."
    },
    {
        "id": "em-his-c32-q12",
        "difficulty": "baixa",
        "enunciado": "Uma das maiores provações humanas sofridas por uma população urbana civil na Segunda Guerra Mundial ocorreu na cidade soviética de Leningrado (atual São Petersburgo), que foi submetida pelo exército alemão a:",
        "alternativas": {
            "A": "um processo de desmilitarização assistida conduzido por oficiais de paz da Cruz Vermelha Internacional.",
            "B": "um cerco militar implacável de quase 900 dias marcado pela fome extrema, bombardeios contínuos e centenas de milhares de mortes de civis.",
            "C": "uma rápida ocupação pacífica por tropas austríacas que respeitaram o patrimônio civil e artístico da cidade.",
            "D": "uma evacuação total de seus habitantes em navios de guerra canadenses através do Mar Báltico em menos de 48 horas.",
            "E": "um acordo de neutralidade que transformou o porto local em centro livre de abastecimento para navios de todas as nações."
        },
        "gabarito": "B",
        "resolucao": "O Cerco de Leningrado durou quase 900 dias (1941–1944). A Wehrmacht bloqueou todas as vias terrestres, provocando a morte por fome, frio e bombardeios de mais de um milhão de cidadãos soviéticos."
    },
    {
        "id": "em-his-c32-q13",
        "difficulty": "baixa",
        "enunciado": "Na manhã de 7 de dezembro de 1941, centenas de aeronaves da marinha imperial japonesa bombardearam a principal base naval norte-americana no Oceano Pacífico, provocando pesadas baixas humanas e a entrada oficial dos Estados Unidos na Segunda Guerra Mundial. Esse ataque ocorreu em:",
        "alternativas": {
            "A": "Guantánamo, em Cuba.",
            "B": "San Diego, na Califórnia.",
            "C": "Pearl Harbor, no arquipélago do Havaí.",
            "D": "Manila, nas Filipinas.",
            "E": "Midway, no Atol de Wake."
        },
        "gabarito": "C",
        "resolucao": "O ataque aéreo surpresa a Pearl Harbor destruiu couraçados e aeronaves norte-americanas, motivando a declaração de guerra dos EUA ao Japão e inserindo a potência industrial americana no conflito global."
    },
    {
        "id": "em-his-c32-q14",
        "difficulty": "baixa",
        "enunciado": "Após a entrada oficial no conflito em dezembro de 1941, os Estados Unidos redirecionaram integralmente seu enorme parque industrial para suprir as necessidades materiais dos Aliados em navios, aviões, munições e veículos militares. Esse papel logístico e produtivo consagrou o país como:",
        "alternativas": {
            "A": "o Baluarte do Isolacionismo Neutro.",
            "B": "o Eixo da Defesa Pacifista.",
            "C": "a Fronteira Financeira do Pacífico.",
            "D": "o 'Arsenal da Democracia'.",
            "E": "a Nova Linha de Proteção Continental."
        },
        "gabarito": "D",
        "resolucao": "A expressão 'Arsenal da Democracia', celebrizada por Roosevelt, refletia a colossal escala da manufatura bélica dos EUA, que abasteceu britânicos, soviéticos e demais aliados com insumos decisivos para a vitória."
    },
    {
        "id": "em-his-c32-q15",
        "difficulty": "baixa",
        "enunciado": "A Batalha de Stalingrado (travada entre agosto de 1942 e fevereiro de 1943 nas margens do Rio Volga) é amplamente considerada por historiadores como o ponto de virada definitivo da Segunda Guerra Mundial na Europa porque:",
        "alternativas": {
            "A": "marcou a rendição formal incondicional de todo o governo fascista italiano perante forças aliadas combinadas.",
            "B": "provocou o afundamento simultâneo de todos os porta-aviões da marinha imperial japonesa no Oceano Pacífico.",
            "C": "resultou na assinatura de um tratado de desarmamento nuclear definitivo entre as potências do Eixo e os Aliados.",
            "D": "viabilizou a abertura de uma nova frente de combate anfíbia dos exércitos britânicos no litoral norte da Noruega.",
            "E": "aniquilou o 6º Exército alemão e destruiu permanentemente a capacidade ofensiva do exército nazista no Leste Europeu."
        },
        "gabarito": "E",
        "resolucao": "Em Stalingrado, o Exército Vermelho cercou e destruiu o 6º Exército de Friedrich Paulus. A partir desse revés catastrófico, a Wehrmacht foi empurrada recuando defensivamente até a queda de Berlim."
    },
    {
        "id": "em-his-c32-q16",
        "difficulty": "baixa",
        "enunciado": "Em 6 de junho de 1944, conhecido mundialmente como o 'Dia D' (Operação Overlord), as forças armadas aliadas compostas predominantemente por tropas norte-americanas, britânicas e canadenses realizaram a maior operação anfíbia da história ao desembarcar nas praias de:",
        "alternativas": {
            "A": "Normandia, no noroeste da França.",
            "B": "Sicília, no sul da península italiana.",
            "C": "Crimeia, no litoral do Mar Negro.",
            "D": "Okinawa, no arquipélago japonês.",
            "E": "Anzio, nas proximidades de Roma."
        },
        "gabarito": "A",
        "resolucao": "O desembarque na Normandia em 6 de junho de 1944 abriu a esperada frente ocidental na Europa continental, libertando a França e precipitando a derrota militar da Alemanha nazista em duas frentes."
    },
    {
        "id": "em-his-c32-q17",
        "difficulty": "baixa",
        "enunciado": "O Brasil participou diretamente do esforço de guerra aliado na Europa continental enviando soldados do Exército e pilotos da Força Aérea Brasileira. A Força Expedicionária Brasileira (FEB), comandada pelo general Mascarenhas de Morais, destacou-se por sua atuação heroica na campanha da Itália, alcançando vitória expressiva em fevereiro de 1945 na batalha de:",
        "alternativas": {
            "A": "Stalingrado.",
            "B": "Monte Castello.",
            "C": "El Alamein.",
            "D": "Guadalcanal.",
            "E": "Iwo Jima."
        },
        "gabarito": "B",
        "resolucao": "A tomada de Monte Castello nos Apeninos italianos pela FEB em 21 de fevereiro de 1945 foi uma vitória memorável dos soldados brasileiros ('pracinhas') contra posições fortificadas alemãs da Linha Gótica."
    },
    {
        "id": "em-his-c32-q18",
        "difficulty": "baixa",
        "enunciado": "No Teatro de Operações do Oceano Pacífico, o confronto aeronaval ocorrido em junho de 1942 no qual a marinha dos Estados Unidos decifrou códigos secretos e afundou quatro porta-aviões japoneses, contendo a expansão imperial do Japão, denominou-se:",
        "alternativas": {
            "A": "Batalha de Tarawa.",
            "B": "Batalha do Golfo de Leyte.",
            "C": "Batalha de Midway.",
            "D": "Batalha de Okinawa.",
            "E": "Batalha de Saipan."
        },
        "gabarito": "C",
        "resolucao": "A Batalha de Midway em junho de 1942 representou o ponto de inflexão decisivo da Guerra do Pacífico, quebrando a supremacia de porta-aviões da frota japonesa e permitindo o avanço ofensivo aliado."
    },
    {
        "id": "em-his-c32-q19",
        "difficulty": "baixa",
        "enunciado": "O Projeto Manhattan constituiu um gigantesco programa de pesquisa científico-militar ultrassecreto liderado pelos Estados Unidos durante a Segunda Guerra Mundial. Esse projeto tinha como objetivo principal:",
        "alternativas": {
            "A": "projetar tanques anfíbios equipados com lança-chamas para operar nos pântanos da Birmânia.",
            "B": "estabelecer um sistema de satélites artificiais para coordenar missões navais no Atlântico Norte.",
            "C": "criar uma vacina biológica de aplicação rápida para imunizar tropas enviadas a ilhas tropicais.",
            "D": "desenvolver a primeira arma atômica operacional antes que a Alemanha nazista dominasse a fissão nuclear.",
            "E": "aperfeiçoar métodos químicos de extração de petróleo a partir de carvão vegetal refinado."
        },
        "gabarito": "D",
        "resolucao": "O Projeto Manhattan desenvolveu as primeiras bombas atômicas funcionais (de urânio e de plutônio), que foram subsequentemente detonadas sobre as cidades de Hiroshima e Nagasaki em agosto de 1945."
    },
    {
        "id": "em-his-c32-q20",
        "difficulty": "baixa",
        "enunciado": "Nas fases finais e imediatamente posteriores ao término da Segunda Guerra Mundial na Europa, os líderes das potências aliadas (Estados Unidos, Grã-Bretanha e União Soviética) reuniram-se nas Conferências de Yalta e Potsdam (1945). Nesses encontros diplomáticos, deliberou-se sobre:",
        "alternativas": {
            "A": "o fechamento das rotas comerciais marítimas do Atlântico e a restituição integral das monarquias czaristas do Leste.",
            "B": "a fundação de uma frota naval única e indivisível sob controle direto da Liga das Nações reestruturada.",
            "C": "a concessão de mandato perpétuo de tutela militar sobre a França e a Espanha a corporações bancárias privadas.",
            "D": "o imediato cancelamento de quaisquer indenizações materiais e a anistia universal a todos os líderes políticos e militares do Eixo.",
            "E": "a divisão territorial da Alemanha e de Berlim em quatro zonas de ocupação militar e o planejamento da nova ordem global (incluindo a fundação da ONU)."
        },
        "gabarito": "E",
        "resolucao": "Em Yalta e Potsdam, os 'Três Grandes' (Roosevelt/Truman, Churchill/Attlee e Stalin) estabeleceram a divisão da Alemanha e Berlim em zonas de ocupação aliadas e assentaram as bases geopolíticas da ordem pós-guerra e da ONU."
    },

    # --- BLOCO 2: QUESTÕES MÉDIAS (Q21 a Q40) ---
    {
        "id": "em-his-c32-q21",
        "difficulty": "media",
        "enunciado": "A ascensão do Partido Nazista na Alemanha e a radicalização do discurso militarista e expansionista nos anos 1930 exploraram intensamente ressentimentos coletivos decorrentes do desfecho da Primeira Guerra Mundial. Essa propaganda de revanche fundamentava-se na denúncia de que:",
        "alternativas": {
            "A": "o Tratado de Versalhes de 1919 havia imposto uma 'paz punitiva' desonrosa, amputando territórios alemães, limitando severamente suas forças armadas e atribuindo-lhe a culpa exclusiva pelo conflito.",
            "B": "as potências ocidentais haviam obrigado a Alemanha a integrar a União Soviética como república socialista subordinada aos interesses agrícolas de Moscou.",
            "C": "o império britânico havia confiscado os manuscritos da filosofia clássica germânica para privar o povo alemão de seu patrimônio de formação escolar.",
            "D": "o Vaticano impusera restrições alfandegárias severas à indústria siderúrgica do Vale do Ruhr para proteger manufaturas católicas do norte da Itália.",
            "E": "a Liga das Nações havia determinado a extinção formal da língua alemã nas repartições administrativas públicas da Europa Central."
        },
        "gabarito": "A",
        "resolucao": "A propaganda nazista instrumentalizou o revanchismo contra o Tratado de Versalhes (chamado de 'Diktat'), denunciando as perdas territoriais, o desarmamento forçado e as reparações econômicas para legitimar o expansionismo bélico."
    },
    {
        "id": "em-his-c32-q22",
        "difficulty": "media",
        "enunciado": "A política externa expansionista do Império do Japão na década de 1930 combinava ambições militares territoriais com a busca de autossuficiência econômica. A respeito da invasão da Manchúria em 1931 e do conflito sino-japonês deflagrado em 1937, assinale a proposição correta:",
        "alternativas": {
            "A": "Tratou-se de uma intervenção conjunta coordenada em parceria pacífica com a União Soviética para promover a partilha equitativa das minas de carvão da Mongólia.",
            "B": "O Japão buscava converter a China e regiões adjacentes em fornecedoras cativas de minérios e matérias-primas energéticas para sua indústria de guerra, praticando atos de extrema violência civil como o Massacre de Nanquim.",
            "C": "A liderança imperial japonesa limitou suas ações a incursões litorâneas temporárias para garantir a livre circulação de produtos manufaturados de algodão sem desrespeitar governos locais.",
            "D": "A ofensiva militar decorreu de um pedido formal de assistência armada expedido pelos sindicatos operários chineses com vistas a expulsar comerciantes norte-americanos de Xangai.",
            "E": "A intervenção na Manchúria encerrou-se imediatamente após a condenação proferida pela Liga das Nações, que restaurou as fronteiras pré-coloniais sob tutela internacional."
        },
        "gabarito": "B",
        "resolucao": "O imperialismo japonês no continente asiático objetivava a apropriação forçada de recursos estratégicos e gerou crimes de guerra notórios, como o Massacre de Nanquim em 1937, onde centenas de milhares de civis chineses foram mortos."
    },
    {
        "id": "em-his-c32-q23",
        "difficulty": "media",
        "enunciado": "Analise o fragmento documental a seguir referente ao Acordo de Munique (1938):\n\n'Tivemos que escolher entre a vergonha e a guerra. Escolhemos a vergonha e teremos a guerra.'\n(Winston Churchill, em discurso perante a Câmara dos Comuns, outubro de 1938).\n\nA declaração de Churchill expressava uma crítica contundente à conduta do primeiro-ministro britânico Neville Chamberlain porque:",
        "alternativas": {
            "A": "Chamberlain exigia o bombardeio imediato de cidades abertas na Europa Oriental sem dispor de esquadrilhas de aviação militar preparadas.",
            "B": "o governo de Londres pretendia transferir o controle administrativo da Índia colonial para a marinha militar alemã em troca de apoio marítimo no Mediterrâneo.",
            "C": "as concessões territoriais outorgadas a Hitler em Munique desarmavam a defesa tcheca e estimulavam novas agressões militares nazistas em vez de garantir a paz continental.",
            "D": "a diplomacia de Chamberlain desrespeitava as determinações da Internacional Comunista ao apoiar a expansão territorial de Stalin sobre os Bálcãs.",
            "E": "a Grã-Bretanha havia assinado uma cláusula de desarmamento naval que extinguia toda a sua esquadra de batalha em tempo de crise internacional."
        },
        "gabarito": "C",
        "resolucao": "Churchill diagnosticou com precisão que a capitulação diplomática diante de ditadores expunha fraqueza moral e estratégica: ceder os Sudetos desmantelou as defesas da Tchecoslováquia e incentivou Hitler a continuar expandindo o Reich."
    },
    {
        "id": "em-his-c32-q24",
        "difficulty": "media",
        "enunciado": "A celebração do Pacto Ribbentrop-Molotov em 1939 produziu perplexidade na opinião pública mundial em razão do antagonismo ideológico radical entre nazismo e comunismo. Do ponto de vista dos cálculos de curto prazo de Josef Stalin e Adolf Hitler, esse pacto possibilitou:",
        "alternativas": {
            "A": "à União Soviética a dissolução pacífica de seu exército regular e à Alemanha a concessão de empréstimos sem juros a cooperativas francesas.",
            "B": "à Alemanha a integração permanente das indústrias automobilísticas soviéticas e a Stalin o controle administrativo sobre o porto de Hamburgo.",
            "C": "ao governo de Berlim abrir mão de quaisquer planos bélicos sobre o continente europeu e transferir o esforço militar para o norte da África.",
            "D": "à Alemanha evitar uma guerra em duas frentes simultâneas ao atacar a Polônia, e à União Soviética ganhar tempo para reorganizar suas forças armadas e expandir fronteiras no Leste.",
            "E": "aos dois regimes a realização de manobras navais conjuntas com a marinha dos Estados Unidos para garantir a neutralidade dos mares oceânicos."
        },
        "gabarito": "D",
        "resolucao": "Para Hitler, o pacto de não-agressão garantiu que a invasão da Polônia e a campanha contra a França ocorressem sem intervenção militar soviética; para Stalin, comprou tempo para rearmamento e permitiu ganhos territoriais no Báltico e Polônia oriental."
    },
    {
        "id": "em-his-c32-q25",
        "difficulty": "media",
        "enunciado": "A rápida queda da França em maio e junho de 1940 expôs as falhas estratégicas do alto comando militar francês. A principal debilidade doutrinária francesa residiu em:",
        "alternativas": {
            "A": "depender exclusivamente de esquadrões de bombardeiros atômicos que ainda não estavam em condições de uso operacional.",
            "B": "deslocar todo o exército nacional para os portos do norte da África com a finalidade de resguardar colônias desérticas.",
            "C": "abrir mão voluntariamente do uso de comunicações telefônicas e radiotelegráficas entre seus postos de regimento.",
            "D": "apoiar-se no ataque frontal em ondas de infantaria sem proteção de fuzis ou artilharia de suporte.",
            "E": "confiar excessivamente na Linha Maginot, fortificação estática contornada velozmente pelos blindados alemães através das Ardenas."
        },
        "gabarito": "E",
        "resolucao": "O alto comando francês concebeu a guerra como uma repetição das batalhas de trincheiras de 1914, fixando-se na caríssima Linha Maginot. As divisões Panzer alemãs simplesmente contornaram essas fortificações através da floresta das Ardenas."
    },
    {
        "id": "em-his-c32-q26",
        "difficulty": "media",
        "enunciado": "Na Segunda Guerra Mundial, o desenvolvimento científico e as inovações em inteligência militar desempenharam papéis primordiais na definição dos rumos das batalhas. Um exemplo notável dessa dinâmica tecnológica foi:",
        "alternativas": {
            "A": "a quebra dos códigos secretos de comunicação criptografada (como a máquina alemã Enigma e o código naval japonês Purple), que forneceu aos Aliados vantagens operacionais decisivas.",
            "B": "a invenção do telégrafo de código Morse manual como única ferramenta de comunicação sigilosa utilizada por tanques de guerra.",
            "C": "a substituição integral da aviação de caça por pipas de observação de grande altitude impulsionadas por correntes marítimas.",
            "D": "o emprego generalizado de catapultas de longo alcance para o lançamento de foguetes incendiários em combates urbanos.",
            "E": "a proibição internacional do uso de aparelhos de rádio em navios de guerra para resguardar a privacidade das tripulações."
        },
        "gabarito": "A",
        "resolucao": "O trabalho de criptoanálise em Bletchley Park (liderado por matemáticos como Alan Turing para decifrar a Enigma) e a interceptação de sinais navais japoneses pelos EUA deram aos Aliados uma visão antecipada e preciosa das intenções do Eixo."
    },
    {
        "id": "em-his-c32-q27",
        "difficulty": "media",
        "enunciado": "A invasão da União Soviética em 1941 (Operação Barbarossa) assumiu feições radicalmente distintas dos combates travados na Europa Ocidental, configurando o que os historiadores contemporâneos definem como uma Vernichtungskrieg (Guerra de Extermínio). Essa natureza de violência extrema decorria de:",
        "alternativas": {
            "A": "uma determinação expressa da Liga das Nações que autorizava o uso irrestrito de armas químicas contra soldados desmobilizados.",
            "B": "uma matriz ideológica e racial nazista que enxergava o povo soviético como 'sub-humanos' e o regime bolchevique como um inimigo existencial e irreconciliável a ser fisicamente aniquilado.",
            "C": "uma recusa sistemática das lideranças camponesas russas em cultivar trigo em terras férteis durante as estações de plantio.",
            "D": "um conflito puramente diplomático motivado por divergências quanto a direitos autorais de obras literárias renascentistas.",
            "E": "uma tentativa desesperada da Alemanha de proteger as instalações de usinas elétricas da Finlândia contra tempestades solares."
        },
        "gabarito": "B",
        "resolucao": "A guerra no Leste não foi apenas territorial, mas racial e ideológica: as ordens de Hitler dispensavam normas de direito internacional, visando a destruição biológica do povo eslavo e das populações judaicas da região."
    },
    {
        "id": "em-his-c32-q28",
        "difficulty": "media",
        "enunciado": "O cerco e a capitulação do 6º Exército alemão na Batalha de Stalingrado (início de 1943) foram viabilizados por uma manobra estratégica concebida pelo comando militar do Exército Vermelho sob a liderança do general Gueórgui Jukov. Essa manobra denominou-se:",
        "alternativas": {
            "A": "Operação Cidadela.",
            "B": "Operação Leão Marinho.",
            "C": "Operação Urano.",
            "D": "Operação Tocha.",
            "E": "Operação Husky."
        },
        "gabarito": "C",
        "resolucao": "A Operação Urano foi a fulminante contraofensiva soviética que atacou os flancos mais frágeis das linhas do Eixo (defendidos por tropas romenas e húngaras), fechando um anel de cerco que aprisionou mais de 250 mil soldados alemães em Stalingrado."
    },
    {
        "id": "em-his-c32-q29",
        "difficulty": "media",
        "enunciado": "No contexto da Segunda Guerra Mundial, o governo brasileiro liderado por Getúlio Vargas manteve, entre 1939 e 1941, uma posição de neutralidade e 'equidistância pragmática' entre as grandes potências. A ruptura dessa neutralidade e a posterior entrada do Brasil no conflito ao lado dos Aliados foram precipitadas por:",
        "alternativas": {
            "A": "uma ordem direta do papa ordenando a todas as repúblicas católicas da América do Sul o envio de esquadras armadas ao Canal de Suez.",
            "B": "uma invasão territorial da Amazônia executada por tropas paraquedistas japonesas oriundas do sul da Ásia.",
            "C": "uma recusa dos Estados Unidos em continuar comprando a safra cafeeira paulista em virtude de pressões financeiras britânicas.",
            "D": "acordos econômicos bilaterais com os EUA (como o financiamento da siderúrgica de Volta Redonda) somados aos torpedeamentos de navios mercantes brasileiros por submarinos do Eixo em 1942.",
            "E": "uma revolta armada de oficiais integralistas que tomaram o Palácio do Catete e exigiram a declaração formal de guerra à Alemanha."
        },
        "gabarito": "D",
        "resolucao": "O alinhamento brasileiro aos Aliados derivou de ganhos materiais substanciais (empréstimos para a construção da Companhia Siderúrgica Nacional em Volta Redonda e reequipamento bélico) e do clamor popular após o afundamento de navios nacionais por submarinos alemães e italianos."
    },
    {
        "id": "em-his-c32-q30",
        "difficulty": "media",
        "enunciado": "A atuação da Força Expedicionária Brasileira (FEB) nos campos de batalha da Itália (1944–1945) culminou em uma série de operações militares vitoriosas. Entre esses feitos destacam-se a conquista do morro de Monte Castello e a notável operação de cerco em Fornovo di Taro, na qual os pracinhas brasileiros:",
        "alternativas": {
            "A": "recuaram estrategicamente para o sul da Sicília para aguardar a chegada de reforços navais da Argentina.",
            "B": "estabeleceram contato com comandos da SS nazista para assinar um pacto de trégua temporária durante os feriados de Páscoa.",
            "C": "destruíram a frota de submarinos alemães que operava clandestinamente no porto mediterrâneo de Nápoles.",
            "D": "desmontaram bases de lançamento de foguetes V-2 que ameaçavam cidades costeiras do norte da África.",
            "E": "cercaram e obtiveram a rendição incondicional de toda a 148ª Divisão de Infantaria alemã e de tropas fascistas italianas, capturando mais de 14 mil prisioneiros."
        },
        "gabarito": "E",
        "resolucao": "Em Fornovo di Taro (abril de 1945), a FEB encurralou a 148ª Divisão de Infantaria da Wehrmacht e remanescentes da Divisão Bersaglieri Itália, resultando na captura de mais de 14 mil combatentes inimigos."
    },
    {
        "id": "em-his-c32-q31",
        "difficulty": "media",
        "enunciado": "Durante a Segunda Guerra Mundial, o conceito de 'guerra total' foi levado às últimas consequências materiais e psicológicas pelo emprego em larga escala do bombardeio estratégico de áreas urbanas. A respeito do impacto dessas incursões aéreas sobre cidades como Londres, Dresden, Hamburgo e Tóquio, é correto afirmar que:",
        "alternativas": {
            "A": "tanto o Eixo quanto os Aliados recorreram a bombardeios maciços contra centros urbanos densamente povoados, visando paralisar a produção industrial e minar o moral e a vontade de resistência da população civil.",
            "B": "as convenções internacionais de Genebra foram rigorosamente obedecidas por todas as forças aéreas, impedindo qualquer morte de civis não combatentes ao longo de todo o conflito.",
            "C": "os ataques com bombas incendiárias atingiram exclusivamente quartéis militares isolados no interior de florestas virgens desabitadas.",
            "D": "a população civil britânica rebelou-se contra Winston Churchill e forçou a Grã-Bretanha a render-se logo após as primeiras semanas da Blitz sobre Londres.",
            "E": "a indústria de armamentos japonesa ampliou significativamente sua capacidade fabril em consequência dos incêndios provocados pelas esquadrilhas de B-29 americanas."
        },
        "gabarito": "A",
        "resolucao": "A guerra total pulverizou a distinção entre combatentes e civis: os bombardeios da Luftwaffe na Blitz sobre a Inglaterra e os bombardeios incendiários aliados sobre Dresden, Hamburgo e Tóquio causaram centenas de milhares de vítimas civis para quebrar o moral dos países beligerantes."
    },
    {
        "id": "em-his-c32-q32",
        "difficulty": "media",
        "enunciado": "A 'Solução Final da Questão Judaica' (Endlösung der Judenfrage), sistematizada pelo alto comando nazista na Conferência de Wannsee em janeiro de 1942, representou uma transição operacional no Holocausto caracterizada por:",
        "alternativas": {
            "A": "conceder vistos de emigração legalizada e passagens de trem para famílias judaicas que desejassem fixar residência em países neutros da América do Sul.",
            "B": "passar dos fuzilamentos em massa a céu aberto (realizados pelos Einsatzgruppen) para a aniquilação industrializada e sistemática em campos de extermínio equipados com câmaras de gás (como Auschwitz-Birkenau).",
            "C": "integrar prisioneiros judeus como comandantes de regimentos de infantaria blindada da Wehrmacht na campanha da Frente Oriental.",
            "D": "transferir o controle administrativo dos guetos urbanos para representantes eleitos da Cruz Vermelha suíça.",
            "E": "restringir as penalidades impostas a minorias étnicas ao pagamento de taxas alfandegárias simbólicas em transações comerciais."
        },
        "gabarito": "B",
        "resolucao": "Em Wannsee, a liderança nazista burocratizou e industrializou o assassinato em massa: câmaras de gás e fornos crematórios em campos dedicados ao extermínio substituíram a logística menos eficiente e psicologicamente custosa dos fuzilamentos dos Einsatzgruppen."
    },
    {
        "id": "em-his-c32-q33",
        "difficulty": "media",
        "enunciado": "Nas fases derradeiras da Guerra do Pacífico (1944–1945), as forças armadas do Império do Japão recorreram à tática desesperada dos ataques suicidas conhecidos como Kamikazes ('Vento Divino'). Esse fenômeno militar expressava:",
        "alternativas": {
            "A": "o excesso de suprimentos de aeronaves ultramodernas e de combustível refinado que sobrava nos arsenais da marinha imperial.",
            "B": "uma ordem expressa de rendição condicional redigida pelos embaixadores soviéticos credenciados em Tóquio.",
            "C": "o esgotamento material da aviação japonesa e a instrumentalização do código de honra guerreiro tradicional (Bushido) para lançar pilotos voluntários em missões deliberadas de colisão contra navios aliados.",
            "D": "uma rebelião operária de técnicos mecânicos contra a autoridade do imperador Hirohito que sabotava comandos de voo.",
            "E": "uma técnica de fuga anfíbia destinada a resgatar soldados encurralados em atóis desertos por meio de saltos sem paraquedas."
        },
        "gabarito": "C",
        "resolucao": "Os ataques Kamikazes surgiram quando a aviação japonesa perdeu a capacidade de combater em igualdade tecnológica contra a marinha norte-americana, mobilizando a ideologia militar imperial para transformar aviões em bombas guiadas por seres humanos."
    },
    {
        "id": "em-his-c32-q34",
        "difficulty": "media",
        "enunciado": "A decisão do presidente norte-americano Harry Truman de ordenar o lançamento de bombas atômicas sobre Hiroshima e Nagasaki em agosto de 1945 gerou intensos debates historiográficos. Enquanto a justificativa oficial norte-americana sustentava que o bombardeio era necessário para evitar uma sangrenta invasão anfíbia do Japão, análises críticas de historiadores destacam que a medida também visava:",
        "alternativas": {
            "A": "destruir instalações de pesquisa biológica secretas controladas pelo governo monárquico da Tailândia.",
            "B": "pressionar o parlamento britânico a renunciar imediatamente ao monopólio comercial do chá na Índia.",
            "C": "viabilizar o retorno imediato da dinastia Qing ao governo imperial da China continental.",
            "D": "intimidar geopoliticamente a União Soviética no início da Guerra Fria e acelerar o fim da guerra antes que Stalin ampliasse sua influência territorial na Ásia.",
            "E": "atender a um pleito formal de auxílio financeiro encaminhado pelos próprios almirantes da marinha japonesa derrotada."
        },
        "gabarito": "D",
        "resolucao": "Historiadores revisionistas (como Gar Alperovitz) demonstram que as bombas atômicas funcionaram também como demonstração de supremacia perante a URSS, evitando que Moscou participasse da ocupação e da partilha do território japonês."
    },
    {
        "id": "em-his-c32-q35",
        "difficulty": "media",
        "enunciado": "O retorno dos combatentes da Força Expedicionária Brasileira (FEB) ao país em 1945 expôs uma profunda contradição política estrutural para o governo de Getúlio Vargas. Essa contradição consistia no fato de que:",
        "alternativas": {
            "A": "o exército brasileiro havia lutado para implantar regimes absolutistas na Europa ocidental, contrariando o caráter socialista do Estado Novo.",
            "B": "as tropas brasileiras retornaram exigindo a anexação territorial de províncias italianas ao litoral do Rio de Janeiro.",
            "C": "os soldados brasileiros haviam combatido governos comunistas no front europeu para preservar alianças com a Alemanha nazista.",
            "D": "o comando da FEB recusava-se a aceitar pagamentos e pensões em moeda corrente nacional, exigindo pagamento em libras esterlinas.",
            "E": "o Brasil enviara seus soldados para combater o nazi-fascismo autoritário na Europa em nome da liberdade, enquanto mantinha em seu próprio território a ditadura do Estado Novo."
        },
        "gabarito": "E",
        "resolucao": "A contradição entre defender a democracia contra o totalitarismo no exterior e sustentar uma ditadura civil no interior (Estado Novo) acelerou a mobilização política de intelectuais, estudantes e militares, culminando na deposição de Vargas em outubro de 1945."
    },
    {
        "id": "em-his-c32-q36",
        "difficulty": "media",
        "enunciado": "Travada em julho de 1943 nas planícies da União Soviética, a Batalha de Kursk (Operação Cidadela) destacou-se na história das guerras contemporâneas por ter constituído:",
        "alternativas": {
            "A": "o maior confronto de blindados e tanques de guerra da história, no qual as forças soviéticas repeliram a última grande ofensiva estratégica da Wehrmacht alemã na Frente Oriental.",
            "B": "a primeira batalha aeronaval em que nenhum navio avistou diretamente as embarcações de guerra inimigas.",
            "C": "um desembarque anfíbio conjunto de tropas paraquedistas norte-americanas e soviéticas no litoral do Mar Cáspio.",
            "D": "uma negociação diplomática secreta de cessar-fogo intermediada pela diplomacia do Império Otomano.",
            "E": "um duelo exclusivo de artilharia montanhosa travado sob temperaturas de 40 graus negativos nos Alpes suíços."
        },
        "gabarito": "A",
        "resolucao": "A Batalha de Kursk envolveu milhares de tanques (como os T-34 soviéticos e os Tiger alemães). A vitória soviética encerrou definitivamente qualquer iniciativa ofensiva alemã no Leste Europeu."
    },
    {
        "id": "em-his-c32-q37",
        "difficulty": "media",
        "enunciado": "No outono de 1942, o Teatro de Operações do Norte da África assistiu a um confronto decisivo entre o 8º Exército britânico, comandado pelo general Bernard Montgomery, e as forças do Afrika Korps alemão lideradas pelo general Erwin Rommel. Essa batalha travou-se em:",
        "alternativas": {
            "A": "Trípoli.",
            "B": "El Alamein.",
            "C": "Casablanca.",
            "D": "Tobruk.",
            "E": "Túnis."
        },
        "gabarito": "B",
        "resolucao": "A Batalha de El Alamein (Egito, 1942) foi o marco da reviravolta aliada no Norte da África, impedindo que o Afrika Korps de Rommel alcançasse o estratégico Canal de Suez e as jazidas petrolíferas do Oriente Médio."
    },
    {
        "id": "em-his-c32-q38",
        "difficulty": "media",
        "enunciado": "Deflagrada pelo Exército Vermelho em 22 de junho de 1944 (exatamente três anos após o início da invasão nazista da URSS), a colossal ofensiva soviética que pulverizou o Grupo de Exércitos Centro alemão e abriu as portas da Polônia e da Alemanha Oriental denominou-se:",
        "alternativas": {
            "A": "Operação Overlord.",
            "B": "Operação Market Garden.",
            "C": "Operação Bagration.",
            "D": "Operação Barbarossa.",
            "E": "Operação Valquíria."
        },
        "gabarito": "C",
        "resolucao": "A Operação Bagration foi uma das maiores campanhas militares de aniquilação da história, destruindo 28 das 34 divisões do Grupo de Exércitos Centro alemão e empurrando o Exército Vermelho até as fronteiras do Reich."
    },
    {
        "id": "em-his-c32-q39",
        "difficulty": "media",
        "enunciado": "Ao término das hostilidades na Europa em 1945, os países aliados instituíram o Tribunal Militar Internacional de Nuremberg para julgar os principais dirigentes políticos, militares e econômicos do Terceiro Reich. O legado jurídico inovador desse tribunal internacional consistiu em:",
        "alternativas": {
            "A": "declarar que ordens superiores de chefes de Estado isentam completamente comandantes militares de qualquer responsabilidade moral e penal.",
            "B": "estabelecer a condenação coletiva de todos os cidadãos civis de nacionalidade alemã à perda perpétua de direitos políticos.",
            "C": "delegar à Liga das Nações a autoridade de executar sentenças de prisão perpétua em ilhas do Oceano Pacífico.",
            "D": "consagrar no direito internacional as tipificações penais de 'crimes contra a paz', 'crimes de guerra' e 'crimes contra a humanidade', estabelecendo que o cumprimento de ordens superiores ilegais não isenta a culpa individual.",
            "E": "restringir os julgamentos a infrações aduaneiras e disputas sobre patentes de marcas comerciais do setor automotivo."
        },
        "gabarito": "D",
        "resolucao": "Nuremberg estabeleceu precedentes jurídicos universais ao punir crimes contra a humanidade e o planejamento de guerras de agressão, rejeitando expressamente o argumento de 'obediência cega a ordens superiores'."
    },
    {
        "id": "em-his-c32-q40",
        "difficulty": "media",
        "enunciado": "A criação da Organização das Nações Unidas (ONU) na Conferência de São Francisco em 1945 procurou sanar os limites e a inoperância demonstrados pela extinta Liga das Nações diante das agressões militares da década de 1930. O arranjo institucional de segurança coletiva adotado pela Carta da ONU baseou-se em:",
        "alternativas": {
            "A": "extinguir totalmente os exércitos regulares de todas as nações soberanas e substituí-los por guardas florestais municipais.",
            "B": "atribuir a um único país (os Estados Unidos) o monopólio exclusivo de decidir sobre intervenções armadas no mundo.",
            "C": "estabelecer um sistema de voto censitário no qual apenas nações exportadoras de petróleo dispõem de voz nas assembleias gerais.",
            "D": "proibir a realização de conferências diplomáticas bilaterais fora da sede oficial da organização sediada em Genebra.",
            "E": "instituir o Conselho de Segurança dotado de cinco membros permanentes detentores de poder de veto (EUA, URSS, Grã-Bretanha, França e China) com competência executiva para autorizar sanções e missões militares de paz."
        },
        "gabarito": "E",
        "resolucao": "O Conselho de Segurança da ONU foi arquitetado com assentos permanentes e direito de veto para as potências vitoriosas de 1945, assegurando que intervenções internacionais coletivas dependam do consenso dessas lideranças mundiais."
    },

    # --- BLOCO 3: QUESTÕES AVANÇADAS (Q41 a Q60) ---
    {
        "id": "em-his-c32-q41",
        "difficulty": "alta",
        "enunciado": "Analise a reflexão historiográfica de Antony Beevor sobre a Batalha de Stalingrado:\n\n'A batalha urbana nas margens do Volga converteu-se em um conflito quase microscópico, travado de sala em sala, de porão em porão, onde metros de escombros de fábricas destruídas eram conquistados e perdidos dezenas de vezes ao dia. Mais do que uma disputa por nós de transporte e refinarias do Cáucaso, Stalingrado converteu-se em uma obsessão pessoal e simbólica entre Hitler e Stalin, na qual a Wehrmacht teve sua coluna vertebral fraturada pelo poder de absorção de perdas e pela férrea determinação da infantaria soviética.'\n(BEEVOR, Antony. Stalingrado: O Cerco Fatal, 2002. Adaptado).\n\nCom base no texto e nos conhecimentos historiográficos sobre a Frente Oriental, assinale a alternativa que interpreta corretamente o significado estratégico e simbólico de Stalingrado:",
        "alternativas": {
            "A": "A batalha representou a aniquilação do 6º Exército alemão e a transição irrevogável da iniciativa militar estratégica para o Exército Vermelho, demonstrando o colapso da Blitzkrieg em cenários de combate urbano e exaustão industrial prolongada.",
            "B": "O embate no Volga constituiu uma operação secundária desprovida de relevância material, cujo único efeito prático foi acelerar a transferência das tropas britânicas da Índia para as praias da Normandia.",
            "C": "A derrota soviética nas margens do Volga consolidou o controle definitivo dos campos de petróleo do Cáucaso pelo Terceiro Reich até o desfecho da guerra.",
            "D": "A batalha culminou na assinatura imediata de um armistício diplomático entre Berlim e Moscou que congelou as fronteiras europeias ao longo de todo o ano de 1944.",
            "E": "O confronto comprovou a total supremacia das divisões de cavalaria cossaca sobre as formações blindadas mecanizadas em campos de batalha pavimentados."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do contexto histórico de Stalingrado (1942-1943), identificando o fracasso da Blitzkrieg na guerra de atrito urbano ('Rattenkrieg') e as limitações logísticas do Eixo perante a capacidade de mobilização soviética.\n- **Etapa 2:** Avaliação das proposições e identificação do núcleo conceitual: Stalingrado não foi apenas simbólica, mas destruiu a capacidade de substituição de homens e materiais da Wehrmacht, selando a perda definitiva da iniciativa estratégica alemã.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A capta precisamente a virada operacional e estrutural provocada pela vitória soviética no Volga."
    },
    {
        "id": "em-his-c32-q42",
        "difficulty": "alta",
        "enunciado": "Leia atentamente a análise do historiador Eric Hobsbawm em A Era dos Extremos:\n\n'A vitória sobre a Alemanha de Hitler só foi alcançada e só pôde ser alcançada porque o capitalismo ocidental e o comunismo soviético forjaram uma aliança singular e sem precedentes, na qual ambas as partes adiaram deliberadamente seu antagonismo irreconciliável para derrotar um inimigo comum que ameaçava destruir as bases da civilização liberal e as possibilidades do socialismo moderno.'\n(HOBSBAWM, Eric. A Era dos Extremos: O Breve Século XX, 1995. Adaptado).\n\nA partir da análise de Hobsbawm, é correto inferir que a Grande Aliança (EUA, Grã-Bretanha e URSS):",
        "alternativas": {
            "A": "anulou em definitivo as disputas econômicas e ideológicas entre liberalismo e comunismo, dando origem a uma federação política unificada e harmoniosa no pós-guerra.",
            "B": "constituiu um casamento de conveniência geopolítica temporária, imposto pela ameaça existencial do fascismo internacional, cujas contradições estruturais fundamentais reemergiram imediatamente na bipolaridade da Guerra Fria.",
            "C": "fundamentou-se na adesão voluntária de Winston Churchill e Franklin Roosevelt aos princípios do materialismo histórico e da planificação soviética total.",
            "D": "teve vigência restrita às trocas de insumos agrícolas no hemisfério sul, sem qualquer coordenação militar conjunta nas campanhas da Europa.",
            "E": "foi rompida unilateralmente pela França Livre de De Gaulle logo após a realização da Conferência de Casablanca em 1943."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Exame do pensamento de Hobsbawm acerca da conjuntura de 1941–1945, na qual a aliança antifascista uniu sistemas com filosofias e ambições políticas diametralmente opostas.\n- **Etapa 2:** Avaliação das alternativas e exame da transitoriedade da aliança: assim que o perigo existencial comum (o nazi-fascismo) foi aniquilado em 1945, as desconfianças mútuas e as disputas por zonas de influência eclodiram na Guerra Fria.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B sintetiza com exatidão a natureza pragmática e conjuntural da aliança entre democracias liberais e o Estado stalinista."
    },
    {
        "id": "em-his-c32-q43",
        "difficulty": "alta",
        "enunciado": "Ao refletir sobre o julgamento do oficial nazista Adolf Eichmann em Jerusalém (1961), a filósofa Hannah Arendt formulou a influente tese da 'Banalidade do Mal'. Arendt observou que os agentes burocráticos do Holocausto frequentemente:",
        "alternativas": {
            "A": "agiam motivados por acessos incontroláveis de loucura clínica e delírios psiquiátricos congênitos atestados por tribunais médicos.",
            "B": "pertenciam exclusivamente a famílias nobres do antigo Império Austro-Húngaro que desconheciam leis modernas sobre direitos civis.",
            "C": "não eram necessariamente monstros demoníacos patológicos, mas burocratas cumpridores de regras, incapazes de reflexão moral crítica e perfeitamente integrados à engrenagem administrativa do Estado totalitário.",
            "D": "procuravam sabotar secretamente os sistemas de trens da Alemanha para facilitar a fuga de prisioneiros para países escandinavos neutros.",
            "E": "obedeciam a um mandato divino transmitido por autoridades eclesiásticas medievais para defender dogmas teológicos reformados."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Contextualização da obra 'Eichmann em Jerusalém' de Hannah Arendt e do exame da maquinaria burocrática da Solução Final no Holocausto.\n- **Etapa 2:** Avaliação das proposições: Arendt demonstra que o mal moderno assume feições assustadoramente ordinárias, perpetrado por funcionários eficientes e servis que abdicam da faculdade de pensar criticamente as consequências morais de seus atos funcionais.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expressa rigorosamente a formulação da banalidade do mal, distinguindo-a de teses puramente psicopatológicas."
    },
    {
        "id": "em-his-c32-q44",
        "difficulty": "alta",
        "enunciado": "Em suas reflexões sobre a Era Atômica após a destruição de Hiroshima e Nagasaki, o filósofo Günther Anders formulou o conceito de 'desnível prometeico' (ou obsolescência do homem). Anders argumentava que:",
        "alternativas": {
            "A": "a tecnologia industrial de fabricação de tecidos manuais recuperou seu prestígio sobre a automação fabril durante os combates urbanos do pós-guerra.",
            "B": "as bombas atômicas deixaram de representar ameaça real à vida no planeta em virtude da imediata proibição internacional do urânio enriquecido em 1946.",
            "C": "o homem moderno desenvolveu defesas biológicas naturais contra emissões de radiação atômica por meio de processos adaptativos de seleção celular.",
            "D": "a capacidade técnica do ser humano de produzir destruição em massa tornou-se infinitamente superior à sua capacidade psicológica e moral de conceber, sentir e dimensionar as consequências do que cria.",
            "E": "o progresso filosófico e a sensibilidade ética da civilização ocidental superaram com folga a velocidade de desenvolvimento dos aparatos militares industriais."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão do diagnóstico de Günther Anders no pós-guerra sobre as implicações éticas e existenciais da tecnologia nuclear militarizada.\n- **Etapa 2:** Avaliação do núcleo reflexivo: o desnível prometeico evidencia a assimetria trágica entre a capacidade técnico-destrutiva da humanidade e os limites da imaginação moral e empatia humana diante da aniquilação planetária.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D traduz com fidelidade o pensamento de Anders sobre a obsolescência moral e imaginativa do ser humano perante a bomba atômica."
    },
    {
        "id": "em-his-c32-q45",
        "difficulty": "alta",
        "enunciado": "Em sua obra Atomic Diplomacy: Hiroshima and Potsdam (1965), o historiador norte-americano Gar Alperovitz defende uma tese revisionista amplamente debatida sobre as motivações do governo de Harry Truman ao utilizar as armas nucleares em agosto de 1945. Segundo essa perspectiva:",
        "alternativas": {
            "A": "o emprego das armas nucleares visava proteger a soberania do imperador japonês contra invasões de colonos chineses e mongóis.",
            "B": "a marinha militar dos Estados Unidos pretendia extinguir totalmente o uso de porta-aviões oceânicos para priorizar tropas a pé na Ásia.",
            "C": "o ataque atômico resultou de um erro técnico de navegação aérea provocado por tempestades magnéticas inesperadas sobre o Mar do Japão.",
            "D": "o bombardeio decorreu de uma exigência formal de Josef Stalin para autorizar a divisão pacífica de Berlim nas conferências de paz.",
            "E": "as bombas atômicas não foram indispensáveis para a capitulação militar do Japão (já exaurido e isolado), mas serviram como demonstração de poder intimidador dirigida à União Soviética, inaugurando a diplomacia da Guerra Fria."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da controvérsia em torno do lançamento das bombas sobre Hiroshima e Nagasaki e das teses revisionistas da historiografia contemporânea.\n- **Etapa 2:** Identificação dos argumentos de Alperovitz: o Japão já procurava termos de rendição através da mediação de Moscou; a detonação atômica em agosto de 1945 serviu para forçar a rendição antes da expansão soviética na Manchúria e demonstrar o monopólio nuclear aos líderes do Kremlin.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E resume com propriedade a tese da diplomacia atômica apresentada por Alperovitz."
    },
    {
        "id": "em-his-c32-q46",
        "difficulty": "alta",
        "enunciado": "No livro Por que os Aliados Venceram (2000), o historiador britânico Richard Overy refuta explicações deterministas que atribuem o triunfo final na Segunda Guerra Mundial exclusivamente à superioridade bruta de recursos materiais e populacionais dos Aliados. Overy sustenta que a vitória dependeu fundamentalmente de:",
        "alternativas": {
            "A": "capacidade de mobilização produtiva flexível aliada a correções táticas e doutrinárias em combate, melhor coordenação entre ciência, indústria e forças armadas, e superioridade moral na causa antifascista.",
            "B": "confiança cega em profecias místicas astrológicas que desorientaram completamente os generais e oficiais de regimento do Terceiro Reich.",
            "C": "um boicote financeiro unânime e voluntário praticado por todas as corporações industriais da Alemanha contra a Wehrmacht desde o ano de 1940.",
            "D": "intervenções armadas massivas deflagradas pelos países da América Latina que desembarcaram milhões de soldados nos portos do Mar Báltico.",
            "E": "uma renúncia expressa do alto comando nazista ao uso de aviação e tanques em virtude de preocupações ecológicas com a poluição atmosférica."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Leitura da tese de Richard Overy sobre as causas da vitória dos Aliados: os recursos brutos não geram vitória automática se não forem transformados eficazmente em poder militar utilizável.\n- **Etapa 2:** Exame das proposições: os Aliados conseguiram inovar institucionalmente, aprender com seus graves erros iniciais (como na Batalha do Atlântico e na Frente Oriental) e superar o Eixo na integração entre esforço produtivo, logística e comando militar.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A retrata de modo completo os argumentos estruturais apresentados na obra de Richard Overy."
    },
    {
        "id": "em-his-c32-q47",
        "difficulty": "alta",
        "enunciado": "Analise a perspectiva historiográfica do historiador brasileiro Francisco César Alves Ferraz sobre a reintegração social dos veteranos da FEB ao retornarem ao Brasil em 1945:\n\n'A dissolução abrupta da FEB logo após o retorno de suas primeiras tropas e a desmobilização apressada dos soldados refletiam os temores do governo Vargas perante uma força armada prestigiada e politicamente autônoma. Longe de serem acolhidos com uma estrutura estatal estável de amparo médico, psicológico e previdenciário, muitos veteranos enfrentaram décadas de esquecimento oficial, silenciamento de seus traumas de combate e lutas judiciais por pensões dignas.'\n(FERRAZ, Francisco César Alves. A Guerra que não Acabou, 2012. Adaptado).\n\nA partir do excerto, percebe-se que a memória e o destino social dos 'pracinhas' no pós-guerra caracterizaram-se por:",
        "alternativas": {
            "A": "uma concessão imediata de postos vitalícios de comando político nos ministérios governamentais a todos os praças combatentes da campanha italiana.",
            "B": "uma experiência marcada pela contradição entre a glória militar das vitórias nos Apeninos e o desamparo institucional no retorno ao país, agravado pelo desmantelamento cauteloso da força pelo Estado Novo.",
            "C": "um acolhimento irrestrito e celebrações diárias patrocinadas pelos partidos de extrema-direita que apoiavam o Eixo derrotado na Europa.",
            "D": "uma rejeição unânime da população brasileira que acusava os soldados de terem lutado ao lado das potências fascistas na Batalha da Normandia.",
            "E": "uma integração automática de todos os veteranos aos quadros da Guarda Real britânica mediante compensação monetária em ouro."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do contexto do regresso da FEB ao Brasil em meados de 1945 e da desconfiança do regime de Getúlio Vargas frente aos combatentes veteranos vitoriosos.\n- **Etapa 2:** Avaliação das condições de desmobilização: temendo o impacto político de um exército experiente e vitorioso sob liderança militar democrática, o governo extinguiu rapidamente a divisão da FEB, deixando muitos pracinhas desassistidos perante traumas físicos e psicológicos.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B sintetiza as conclusões fundamentais da historiografia crítica sobre a reintegração dos veteranos brasileiros."
    },
    {
        "id": "em-his-c32-q48",
        "difficulty": "alta",
        "enunciado": "Em suas biografias e estudos sobre o regime nazista, o historiador britânico Ian Kershaw consagrou o conceito de 'trabalhar na direção do Führer' (working towards the Führer). Segundo Kershaw, essa dinâmica sociopolítica explicava como:",
        "alternativas": {
            "A": "as decisões burocráticas e legislativas do Terceiro Reich eram tomadas exclusivamente por meio de plebiscitos universais supervisionados pela Suprema Corte alemã.",
            "B": "a população civil alemã mantinha um controle estrito e republicano sobre os gastos militares e financeiros dos ministérios nazistas.",
            "C": "a radicalização contínua das políticas territoriais e de extermínio ocorria porque ministros, burocratas e comandos militares antecipavam e interpretavam a vontade ideológica de Hitler, competindo entre si para implementar medidas cada vez mais radicais sem necessidade de ordens escritas detalhadas.",
            "D": "as políticas antissemitas foram impostas ao partido nazista por pressões diplomáticas de governos estrangeiros neutros contra a vontade declarada do próprio Hitler.",
            "E": "o Estado nazista funcionava como uma estrutura perfeitamente harmoniosa, pacífica e imune a disputas burocráticas internas entre agências públicas."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão do conceito historiográfico de Ian Kershaw sobre a estrutura de poder do Terceiro Reich e o funcionamento polifacetado do Estado nazista.\n- **Etapa 2:** Identificação do mecanismo de radicalização cumulativa: em vez de um sistema monolítico burocrático tradicional, diferentes instâncias (SS, Wehrmacht, ministérios civis) tentavam agradar o líder antecipando seus objetivos fanáticos, escalando o radicalismo das medidas expansionistas e exterminadoras.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expressa com precisão conceitual a tese de Kershaw sobre o funcionamento da liderança de Adolf Hitler."
    },
    {
        "id": "em-his-c32-q49",
        "difficulty": "alta",
        "enunciado": "A memória cinematográfica ocidental frequentemente retrata o desembarque na Normandia (Dia D, 1944) como o ato isoladamente decisivo que derrotou a Alemanha nazista. Contudo, a historiografia comparada dos teatros de operações demonstra que:",
        "alternativas": {
            "A": "as tropas alemãs posicionadas na França concentravam mais de noventa por cento de toda a infantaria e tanques do Reich, tornando a Frente Oriental um teatro militar secundário.",
            "B": "o exército soviético foi inteiramente abastecido e financiado por tropas italianas que abandonaram Mussolini logo no primeiro ano da guerra.",
            "C": "o Dia D ocorreu sem qualquer articulação estratégica com outras frentes e levou mais de três anos para alcançar o território francês.",
            "D": "a Frente Oriental sustentada pela União Soviética absorveu e destruiu cerca de 75 a 80 por cento de todas as perdas de pessoal e equipamentos do exército terrestre alemão, sendo o cenário militar nuclear da derrota da Wehrmacht.",
            "E": "as batalhas travadas no Leste Europeu não causaram baixas materiais expressivas em virtude da cooperação contínua entre generais soviéticos e oficiais da SS."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Confrontação entre a narrativa da memória cultural ocidental (influenciada pelo cinema de Hollywood) e os dados quantitativos e estratégicos da Segunda Guerra Mundial.\n- **Etapa 2:** Análise da escala da Frente Oriental: das cerca de 5,3 milhões de mortes de soldados alemães, mais de 4 milhões ocorreram combatendo o Exército Vermelho. Batalhas como Moscou, Stalingrado, Kursk e a Operação Bagration destroçaram o poder da Wehrmacht.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D expressa os consensos estatísticos e historiográficos sobre a centralidade determinante da Frente Oriental na derrocada nazista."
    },
    {
        "id": "em-his-c32-q50",
        "difficulty": "alta",
        "enunciado": "A política externa brasileira sob a liderança de Getúlio Vargas entre 1939 e 1942 é analisada por diplomatas e historiadores sob a chave do 'pragmatismo da barganha'. Essa estratégia diplomática consistiu em:",
        "alternativas": {
            "A": "renunciar a quaisquer investimentos estrangeiros para adotar uma autarquia econômica comunista inspirada no modelo das fazendas coletivas da Ucrânia.",
            "B": "estabelecer uma aliança militar incondicional com a Alemanha nazista desde o primeiro dia da invasão da Polônia em troca de terras na Europa.",
            "C": "fechar os portos brasileiros para navios de todas as nações e suspender a cobrança de tributos sobre exportações de açúcar e borracha.",
            "D": "subordinar formalmente a chancelaria brasileira às decisões do governo militar de Tóquio para ampliar o comércio no Mar da China.",
            "E": "explorar habilmente a rivalidade geopolítica entre a Alemanha e os Estados Unidos para extrair financiamentos e concessões estratégicas (como o capital e a tecnologia para construir a Usina Siderúrgica de Volta Redonda) antes de firmar aliança com Washington."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da conjuntura da política externa brasileira do Estado Novo conduzida por Vargas e seu chanceler Oswaldo Aranha no pré-guerra.\n- **Etapa 2:** Exame da tese da barganha nacionalista: Vargas manteve relações comerciais com a Alemanha e com os EUA em aberto, usando o receio norte-americano de penetração fascista na América Latina para garantir o financiamento e a transferência tecnológica da siderurgia de base em Volta Redonda (CSN).\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E resume com exatidão a linha de conduta pragmática e calculada implementada pelo governo brasileiro."
    },
    {
        "id": "em-his-c32-q51",
        "difficulty": "alta",
        "enunciado": "Durante a Segunda Guerra Mundial, o território brasileiro assumiu um papel geopolítico de primeira grandeza para o esforço bélico das forças armadas dos Estados Unidos. Esse papel estratégico materializou-se concretamente por meio de:",
        "alternativas": {
            "A": "cessão de bases militares no litoral nordestino (especialmente em Natal, o 'Trampolim da Vitória') para apoiar as rotas aéreas e navais para o Norte da África, somada ao fornecimento de borracha da Amazônia e minerais estratégicos.",
            "B": "instalação de silos de lançamento de foguetes atômicos na serra da Mantiqueira voltados contra capitais da Europa Oriental.",
            "C": "transferência do comando supremo da marinha britânica para a baía de Todos-os-Santos na Bahia durante os três primeiros anos do conflito.",
            "D": "construção de ferrovias transcontinentais ligando o porto de Santos diretamente às ilhas do arquipélago japonês.",
            "E": "autorização para o estabelecimento de colônias penais da Luftwaffe alemã nos sertões do interior do Ceará."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre a dimensão espacial e logística do território brasileiro no teatro de operações do Atlântico Sul.\n- **Etapa 2:** Identificação dos elementos-chave: a Base Aérea de Parnamirim em Natal (RN) tornou-se a mais movimentada do mundo como ponte de reabastecimento de aviões para a África e Europa, associada à mobilização dos 'soldados da borracha' nos seringais amazônicos e exportação de quartzo e manganês para as fábricas bélicas dos EUA.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A capta a dupla importância do Brasil (geográfica e de insumos estratégicos) no arranjo militar aliado."
    },
    {
        "id": "em-his-c32-q52",
        "difficulty": "alta",
        "enunciado": "O colapso da ordem internacional de segurança coletiva estruturada na década de 1920 sob a égide da Liga das Nações foi acelerado pela incapacidade prática da instituição de responder eficazmente às agressões imperialistas ocorridas antes de 1939. Entre os eventos mais emblemáticos que demonstraram essa paralisia institucional figuram:",
        "alternativas": {
            "A": "a invasão da Mongólia pelas forças marítimas suecas e o bombardeio atômico de cidades no interior da Dinamarca.",
            "B": "a invasão japonesa da Manchúria (1931) e a agressão militar fascista italiana contra a Etiópia (1935), diante das quais a Liga limitou-se a protestos retóricos e sanções inócuas.",
            "C": "a dissolução compulsória da marinha norte-americana pelo comitê executivo da Cruz Vermelha Internacional em Genebra.",
            "D": "o corte unilateral de suprimentos de petróleo decretado pela Suíça contra a economia de todas as nações da América do Sul.",
            "E": "a invasão das praias da Normandia por tropas de infantaria motorizada do império colonial português."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do arranjo de relações internacionais do entreguerras e da fragilidade da Liga das Nações.\n- **Etapa 2:** Avaliação das crises dos anos 1930: quando o Japão invadiu a Manchúria em 1931 e a Itália de Mussolini invadiu a Etiópia em 1935 com uso de armas químicas, a Liga mostrou-se incapaz de aplicar sanções coercitivas eficazes, o que sinalizou a Hitler e outros ditadores a fragilidade da ordem internacional.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B elenca com exatidão os episódios históricos que sepultaram a autoridade da Liga das Nações."
    },
    {
        "id": "em-his-c32-q53",
        "difficulty": "alta",
        "enunciado": "No Teatro de Guerra do Oceano Pacífico, as forças armadas norte-americanas lideradas pelo almirante Chester Nimitz e pelo general Douglas MacArthur adotaram a estratégia operacional conhecida como 'salto de ilhas' (island hopping). O fundamento dessa estratégia residia em:",
        "alternativas": {
            "A": "conquistar sistematicamente cada um dos milhares de atóis do Pacífico, sem exceção, para construir cidades civis permanentes antes de avançar.",
            "B": "evitar a navegação em mar aberto, limitando os combates ao transporte terrestre de tropas montadas ao longo da costa da Austrália.",
            "C": "ignorar ou contornar ilhas e atóis fortemente fortificados pelos japoneses, isolando-os e cortando suas linhas de suprimento naval, enquanto se capturavam posições estratégicas para construir pistas de pouso e aproximar bombardeiros do arquipélago japonês.",
            "D": "estabelecer negociações de partilha comercial pacífica com governadores militares japoneses em troca de carregamentos de arroz.",
            "E": "transferir toda a frota de navios para o Oceano Índico com o propósito de apoiar a independência imediata das colônias portuguesas."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão das peculiaridades geográficas do Pacífico e das distâncias monumentais no combate contra posições fortificadas japonesas.\n- **Etapa 2:** Identificação da lógica do 'island hopping': atacar todas as ilhas custaria um tempo e um número proibitivo de vidas; ao contornar posições isoladas (deixando guarnições japonesas morrerem de inanição sem apoio naval) e tomar apenas pontos-chave para pistas de pouso, os EUA aceleraram o cerco a Tóquio.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C formula perfeitamente a lógica doutrinária e operacional do 'salto de ilhas'."
    },
    {
        "id": "em-his-c32-q54",
        "difficulty": "alta",
        "enunciado": "A luta contra as potências do Eixo na Europa ocupada não se restringiu aos exércitos regulares das grandes potências, envolvendo também amplos movimentos de resistência armada clandestina. A respeito da atuação dos movimentos de resistência (como a Resistência Francesa, os Partisans soviéticos e os guerrilheiros iugoslavos liderados por Josip Broz Tito), é correto assinalar que:",
        "alternativas": {
            "A": "essas organizações limitavam-se a atividades assistenciais religiosas, rejeitando expressamente qualquer ação militar de sabotagem contra ferrovias ou quartéis do Eixo.",
            "B": "a resistência civil atuava em estrita concordância burocrática com as autoridades de ocupação nazistas, submetendo planos de greve à aprovação prévia da Gestapo.",
            "C": "os guerrilheiros partisans foram desarmados pelos governos aliados ocidentais logo no início de 1941 para impedir insurreições sindicais no Leste.",
            "D": "desempenharam papel tático fundamental ao sabotar linhas férreas de suprimento, recolher dados de inteligência para os Aliados e amarrar dezenas de divisões alemãs na retaguarda, destacando-se o caso da Iugoslávia, onde os guerrilheiros libertaram a maior parte de seu território quase sem auxílio externo direto.",
            "E": "todos os membros dos grupos guerrilheiros foram condenados pelos tribunais militares aliados de Nuremberg por violação de regras de combate regular."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Avaliação histórica dos movimentos civis de guerrilha antifascista na Europa sob ocupação militar do Terceiro Reich.\n- **Etapa 2:** Identificação dos impactos operacionais: os partisans na URSS e os maquis na França desorganizaram redes logísticas e telecomunicações inimigas; na Iugoslávia, o exército de libertação de Tito expulsou as tropas alemãs e italianas com excepcional autonomia bélica e política.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D detalha com exatidão a envergadura militar e geopolítica dos movimentos de resistência armada clandestina."
    },
    {
        "id": "em-his-c32-q55",
        "difficulty": "alta",
        "enunciado": "Realizada entre julho e agosto de 1945 nos arredores de Berlim, a Conferência de Potsdam reuniu Harry Truman, Josef Stalin e Clement Attlee (que sucedeu Winston Churchill no decorrer das negociações). Entre as decisões e encaminhamentos geopolíticos estabelecidos nessa conferência, sobressaiu:",
        "alternativas": {
            "A": "a anexação imediata de todo o território da Alemanha pela União Soviética, transformando Berlim na capital de uma república soviética unificada.",
            "B": "a restauração integral do Império Austro-Húngaro sob tutela monárquica de príncipes franceses apoiados pelos EUA.",
            "C": "o banimento permanente da língua alemã e a transferência compulsória de toda a população da Alemanha para o norte da Sibéria.",
            "D": "a concessão de imunidade jurídica absoluta a todos os oficiais superiores da SS que cooperassem com empresas petrolíferas britânicas.",
            "E": "a implementação dos '4 Ds' para a Alemanha (desmilitarização, desnazificação, descentralização e desmantelamento dos cartéis industriais), a transferência de territórios orientais alemães para a Polônia e URSS (linha dos rios Oder e Neisse) e a regulação da ocupação por quatro zonas aliadas."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do contexto da Conferência de Potsdam (1945), momento de endurecimento diplomático entre Washington e Moscou e início da polarização bipolar.\n- **Etapa 2:** Exame das decisões deliberadas: os Quatro Ds (desmilitarização, desnazificação, descartelização e democratização/descentralização), o estabelecimento da fronteira polaco-alemã nos rios Oder e Neisse, as transferências forçadas de populações alemãs e a consolidação das quatro zonas de ocupação (americana, soviética, britânica e francesa).\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E resume com precisão cirúrgica o conjunto de deliberações firmadas em Potsdam."
    },
    {
        "id": "em-his-c32-q56",
        "difficulty": "alta",
        "enunciado": "Historiadores contemporâneos do século XX (como Ernst Nolte e Enzo Traverso) desenvolveram debates conceituais rigorosos sobre a hipótese de caracterizar o período entre 1914 e 1945 como uma 'Guerra Civil Europeia'. Essa chave de interpretação historiográfica sustenta que:",
        "alternativas": {
            "A": "os dois grandes conflitos mundiais constituíram etapas encadeadas de uma crise orgânica e continuada da civilização ocidental, marcada pela confrontação violenta e radicalizada entre ideologias antagônicas (liberalismo, fascismo e bolchevismo) em torno do destino do continente.",
            "B": "os conflitos das décadas de 1910 a 1940 foram motivados exclusivamente por disputas dinásticas e matrimoniais entre cortes reais de confissão religiosa luterana.",
            "C": "a Primeira e a Segunda Guerra Mundial resultaram de conspirações orquestradas por guildas de artesãos suíços para sabotar a introdução de motores elétricos na indústria têxtil.",
            "D": "as guerras do século XX não apresentaram qualquer elemento ideológico, limitando-se a duelos entre corporações mercantis privadas sem participação dos Estados nacionais.",
            "E": "a civilização europeia permaneceu em harmonia pacífica integral entre 1914 e 1945, sendo os combates restritos a episódios esportivos televisionados."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação teórica da categoria historiográfica da 'Guerra Civil Europeia' (1914–1945) e de sua utilidade analítica para compreender a brutalização da política e o choque ideológico do século XX.\n- **Etapa 2:** Avaliação conceitual: a tese articula as guerras não como acidentes isolados, mas como um longo e catastrófico ciclo de destruição desencadeado pelo colapso da ordem liberal em 1914, radicalizado pela Revolução Russa de 1917 e levado ao paroxismo pelo nazismo e pela violência totalitária.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A traduz perfeitamente a formulação da guerra civil ideológica e continental proposta pela historiografia."
    },
    {
        "id": "em-his-c32-q57",
        "difficulty": "alta",
        "enunciado": "Na campanha militar da Itália, a participação do 1º Grupo de Aviação de Caça da Força Aérea Brasileira (FAB), que adotou o lema de combate 'Senta a Púa!', constituiu um marco na modernização e no profissionalismo militar nacional. Equipados com caças norte-americanos P-47 Thunderbolt, os aviadores brasileiros destacaram-se por:",
        "alternativas": {
            "A": "abater esquadrilhas de bombardeiros soviéticos que realizavam incursões aéreas secretas sobre o porto de Gênova.",
            "B": "executar missões de apoio aéreo tático e interdição contra pontes, ferrovias, comboios blindados e depósitos de munição alemães no Vale do Pó, sofrendo perdas expressivas sob intenso fogo antiaéreo mas cumprindo com excelência todas as missões atribuídas.",
            "C": "escoltar aviões civis britânicos que transportavam turistas para as praias do sul da península italiana.",
            "D": "recusar qualquer ação contra alvos terrestres da Wehrmacht em função de proibições impostas pelo regulamento do Ministério da Guerra brasileiro.",
            "E": "desenvolver a tecnologia de lançamento do primeiro satélite artificial militar em pistas de pouso clandestinas na Sicília."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Exame do papel da aviação militar da FAB no teatro de guerra do Mediterrâneo (campanha da Itália, 1944–1945).\n- **Etapa 2:** Avaliação das missões do 1º Grupo de Aviação de Caça: operando em condições de altíssimo perigo (voos rasantes sob barragem antiaérea das armas Flak alemãs), o esquadrão 'Senta a Púa!' destruiu veículos motorizados, locomotivas e nós logísticos cruciais para paralisar o recuo da Wehrmacht no norte da Itália.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B resume com precisão documental a natureza operacional das missões dos caçadores da FAB."
    },
    {
        "id": "em-his-c32-q58",
        "difficulty": "alta",
        "enunciado": "A Segunda Guerra Mundial desencadeou colapsos socioeconômicos e crises humanitárias de proporções globais, extrapolando em larga medida os palcos de combate militar direto. Um dos exemplos mais trágicos e mortíferos dessa devastação sistêmica foi a Fome de Bengala de 1943 (na Índia colonial britânica), na qual morreram entre dois e três milhões de seres humanos. Essa catástrofe alimentar decorreu fundamentalmente de:",
        "alternativas": {
            "A": "uma recusa generalizada da população local em consumir arroz por razões místicas ligadas a eclipses lunares.",
            "B": "uma invasão territorial massiva de divisões blindadas japonesas que destruíram todas as lavouras agrícolas da província em menos de uma semana.",
            "C": "políticas coloniais de requisição de alimentos para o esforço bélico britânico, corte de importações da Birmânia ocupada pelo Japão e confisco de barcos civis locais associados à recusa de Londres (sob Winston Churchill) em desviar navios mercantes para socorrer a província faminta.",
            "D": "um terremoto de escala colossal que afundou todo o sistema de irrigação do vale do Rio Ganges sob águas oceânicas.",
            "E": "uma ordem direta expedida pelos líderes do partido do Congresso Nacional Indiano para queimar todas as reservas de grãos da província."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre o impacto da guerra total britânica nas colônias imperiais, focando a trágica crise alimentar de Bengala em 1943.\n- **Etapa 2:** Análise das causas apontadas pela historiografia econômica e social (como Amartya Sen e Madhusree Mukerjee): a perda do arroz da Birmânia, o pânico de inflação, o confisco de barcos e estoques pela administração colonial e a recusa do gabinete de guerra britânico em priorizar navios de socorro para a Índia provocaram uma fome com milhões de vítimas.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe as razões estruturais e as decisões de política colonial que deflagraram a tragédia de Bengala."
    },
    {
        "id": "em-his-c32-q59",
        "difficulty": "alta",
        "enunciado": "A transição do encerramento da Segunda Guerra Mundial para o tabuleiro geopolítico da Guerra Fria (1945–1947) reconfigurou rapidamente as alianças internacionais. Essa inflexão refletiu-se de modo contundente na formulação da Doutrina Truman e no lançamento do Plano Marshall em 1947, iniciativas dos Estados Unidos cujo objetivo primordial era:",
        "alternativas": {
            "A": "estimular revoluções camponesas comunistas na França e na Itália para enfraquecer o comércio das manufaturas inglesas.",
            "B": "financiar a reconstrução militar das indústrias bélicas japonesas para permitir uma nova invasão da China continental.",
            "C": "entregar o controle do comércio internacional de petróleo exclusivamente à supervisão do Banco Central da União Soviética.",
            "D": "conter a expansão geopolítica e ideológica do comunismo soviético na Europa por meio da assistência financeira à reconstrução das economias capitalistas devastadas e da concessão de apoio militar e político a governos alinhados a Washington.",
            "E": "estabelecer a extinção definitiva da Organização dos Estados Americanos e fechar bases militares no exterior."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da conjuntura do pós-guerra imediato na Europa ocidental, caracterizada por miséria, infraestrutura destruída e fortalecimento eleitoral de partidos comunistas locais.\n- **Etapa 2:** Identificação dos objetivos estratégicos da política norte-americana de contenção (containment): a Doutrina Truman oferecia apoio contra avanços revolucionários, enquanto o Plano Marshall injetava bilhões de dólares para recuperar mercados consumidores e blindar a Europa ocidental contra a atração pelo modelo socialista soviético.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D sintetiza os pilares de segurança e reconstrução econômica da estratégia de contenção americana."
    },
    {
        "id": "em-his-c32-q60",
        "difficulty": "alta",
        "enunciado": "O saldo geopolítico, territorial e demográfico do término da Segunda Guerra Mundial em 1945 transformou de maneira irreversível as relações de poder no sistema internacional. Assinale a alternativa que sintetiza com precisão historiográfica essas transformações estruturais:",
        "alternativas": {
            "A": "A restauração do padrão monetário baseado na prata colonial espanhola e o fortalecimento militar supremo das monarquias da França e da Grã-Bretanha como árbitras exclusivas da diplomacia mundial.",
            "B": "A extinção definitiva de quaisquer conflitos ideológicos no planeta e a unificação das economias mundiais sob uma assembleia de cooperativas agrárias sediada em Genebra.",
            "C": "O isolamento completo da economia dos Estados Unidos e o retorno da União Soviética às fronteiras territoriais czaristas anteriores a 1700.",
            "D": "A descentralização das decisões bélicas mundiais para cidades-Estado desarmadas localizadas no interior da bacia do Rio Reno.",
            "E": "O declínio definitivo dos impérios coloniais europeus tradicionais, a consolidação de uma ordem mundial bipolar dominante centrada na rivalidade entre Estados Unidos e União Soviética, e a aceleração irreversível dos processos de descolonização na Ásia e na África."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Balanço das consequências históricas globais de 1945 após a destruição provocada pela guerra total.\n- **Etapa 2:** Avaliação das mudanças estruturais: a Europa deixou de ser o centro de gravidade do poder mundial; potências tradicionais como França e Grã-Bretanha emergiram arruinadas economicamente, inviabilizando a manutenção de seus impérios coloniais e abrindo espaço para a bipolaridade EUA-URSS e as lutas de libertação nacional afro-asiáticas.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E contempla as transformações macro-históricas essenciais que moldaram a segunda metade do século XX."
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
    lines.append('objeto_de_conhecimento: "O Conflito Mais Destrutivo da História Humana: A Busca Nazista pelo Lebensraum e o Expansionismo Imperialista Japonês na Ásia; A Invasão da Polônia em 1939 e a Guerra-Relâmpago (Blitzkrieg); As Frentes de Combate: A Queda da França, A Batalha da Inglaterra, A Invasão da URSS (Operação Barbarossa) e a Batalha Decisiva de Stalingrado; O Ataque a Pearl Harbor e a Guerra do Pacífico; A Participação do Brasil com a Força Expedicionária Brasileira (FEB) na Itália; O Desfecho: A Queda de Berlim, As Bombas Atômicas sobre Hiroshima e Nagasaki e as Conferências de Yalta e Potsdam."')
    lines.append('ebook_fonte: "em-his-c32-segunda-guerra-mundial-expansionismo-eixo-ordem-pos-guerra.md"')
    lines.append('habilidades: "EM13CHS102, EM13CHS201, EM13CHS204, EM13CHS401, EM13CHS603"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: A Segunda Guerra Mundial: Expansionismo Territorial do Eixo, Batalhas Globais e a Ordem Pós-Guerra")
    lines.append("")
    
    letras = ["a", "b", "c", "d", "e"]
    habs = ["EM13CHS102", "EM13CHS201", "EM13CHS204", "EM13CHS401", "EM13CHS603"]
    slug_objeto = "segunda-guerra-mundial-expansionismo-eixo-ordem-pos-guerra"
    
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
    lines.append("- BEEVOR, Antony. *A Segunda Guerra Mundial*. Rio de Janeiro: Record, 2015.")
    lines.append("- BEEVOR, Antony. *Stalingrado: O Cerco Fatal (1942-1943)*. Rio de Janeiro: Record, 2002.")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- CHURCHILL, Winston S. *Memórias da Segunda Guerra Mundial*. 3 v. Rio de Janeiro: Nova Fronteira, 1995.")
    lines.append("- FERRAZ, Francisco César Alves. *A Guerra que não Acabou: A Reintegração Social dos Veteranos da FEB (1945-2000)*. Londrina: Eduel, 2012.")
    lines.append("- HOBSBAWM, Eric J. *A Era dos Extremos: O Breve Século XX (1914-1991)*. São Paulo: Companhia das Letras, 1995.")
    lines.append("- KERSHAW, Ian. *Hitler: Uma Biografia*. São Paulo: Companhia das Letras, 2010.")
    lines.append("- MORAES, João Batista Mascarenhas de. *A FEB pelo seu Comandante*. São Paulo: Instituto Progresso Editorial, 1947.")
    lines.append("- OVERY, Richard. *Por que os Aliados Venceram*. Rio de Janeiro: Record, 2000.")

    return "\n".join(lines)

def main():
    check_gab_distribution(questions)
    md_content = generate_markdown(questions)
    
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c32.md"
    dest_path = r"content/medio/volume-unico/historia/eixo-3-territorio-fronteiras/cap-32-segunda-guerra-mundial-expansionismo-eixo-ordem-pos-guerra/ebooks/em-his-c32-segunda-guerra-mundial-expansionismo-eixo-ordem-pos-guerra-exercicios.md"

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
        print("Sucesso absoluto! Capítulo 32 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {res.returncode}). Verifique os erros acima.")

if __name__ == "__main__":
    main()

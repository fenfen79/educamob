# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 60: Impactos Ambientais, Crise Climática e Conservação da Biodiversidade
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess
import difflib

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo direto
    # =========================================================================
    {
        "enunciado": "O termo 'Antropoceno' foi popularizado na comunidade científica internacional para designar a época geológica contemporânea em que:",
        "correta": "As atividades humanas tornaram-se a força biofísica e biogeoquímica dominante de alteração planetária.",
        "distratores": [
            "Os oceanos perderam completamente toda a sua água salgada por evaporação solar.",
            "As plantas terrestres deixaram de realizar fotossíntese tornando-se carnívoras.",
            "A crosta terrestre fundiu-se integralmente em magma incandescente contínuo.",
            "Todos os seres vivos passaram a se reproduzir exclusivamente por clonagem assexuada."
        ],
        "res": "O Antropoceno demarca o período em que a ação humana (desmatamento, queima de fósseis, urbanização) sobrepujou forças geológicas naturais."
    },
    {
        "enunciado": "O efeito estufa natural é um fenômeno físico-químico indispensável para a biosfera terrestre porque:",
        "correta": "Retém parte da radiação térmica infravermelha emitida pela Terra, mantendo a temperatura média global em cerca de 15 °C.",
        "distratores": [
            "Impede que a luz solar visível chegue à superfície dos oceanos e florestas.",
            "Bloqueia totalmente a respiração de animais carnívoros durante o inverno frio.",
            "Transforma as nuvens em ácido sulfúrico concentrado que corrói as rochas do solo.",
            "Garante a destruição contínua de todo o gás carbônico liberado pelos vulcões."
        ],
        "res": "Sem o efeito estufa natural, a temperatura da Terra seria de -18 °C; os gases de efeito estufa absorvem calor infravermelho e mantêm o clima ameno."
    },
    {
        "enunciado": "O principal gás de efeito estufa emitido em escala global pela queima de combustíveis fósseis e pelo desmatamento é o:",
        "correta": "Dióxido de carbono (CO2).",
        "distratores": [
            "Gás oxigênio (O2).",
            "Gás nitrogênio (N2).",
            "Gás hélio (He).",
            "Ozônio estratosférico puro (O3)."
        ],
        "res": "O CO2 responde pela maior parte da intensificação antrópica do efeito estufa em virtude do consumo maciço de carvão, derivados de petróleo e gás fóssil."
    },
    {
        "enunciado": "O gás metano (CH4), cujo potencial de aquecimento global é de 28 a 36 vezes superior ao do CO2, é gerado prioritariamente por:",
        "correta": "Fermentação entérica no rúmen de bovinos, aterros sanitários com decomposição anaeróbica e arrozais inundados.",
        "distratores": [
            "Fotólise da água na etapa fotoquímica da fotossíntese de plantas de deserto.",
            "Evaporação solar direta da água dos oceanos límpidos equatoriais abertos.",
            "Respiração aeróbica mitocondrial de pássaros insetívoros e morcegos frugívoros.",
            "Fixação biológica de nitrogênio por bactérias simbióticas em nódulos radiculares."
        ],
        "res": "Arqueias metanogênicas atuam sob estrita anoxia (rúmen de gado, lodo de arrozais e aterros), gerando grandes volumes de metano atmosférico."
    },
    {
        "enunciado": "A elevação do nível médio dos oceanos provocada pelo aquecimento global decorre de dois processos físicos centrais:",
        "correta": "O derretimento de calotas polares continentais e geleiras associado à expansão térmica da água do mar aquecida.",
        "distratores": [
            "A queda de meteoritos gigantescos de ferro e a respiração de baleias azuis.",
            "A diminuição da gravidade terrestre sobre a linha do Equador geográfico.",
            "A transformação espontânea de areia de praia em moléculas líquidas de água doce.",
            "A paralisação definitiva da evapotranspiração sobre todas as florestas tropicais."
        ],
        "res": "O degelo de geleiras terrestres (como na Groenlândia e Antártica) adiciona massa líquida, e o aquecimento da água provoca sua dilatação volumétrica (expansão térmica)."
    },
    {
        "enunciado": "O fenômeno do 'branqueamento de corais' em recifes marinhos tropicais é deflagrado principalmente por:",
        "correta": "Estresse térmico prolongado da água que leva à expulsão das algas fotossintetizantes mutualistas (zooxantelas).",
        "distratores": [
            "Deposição de poeira calcária de tempestades do deserto sobre os pólipos de coral.",
            "Ataques carnívoros diretos de tubarões que mastigam o esqueleto calcário das colônias.",
            "Congelamento imediato das águas rasas equatoriais durante as marés de sizígia.",
            "Falta total de sais de cálcio e fósforo dissolvidos na coluna d'água oceânica."
        ],
        "res": "O aquecimento anormal do mar rompe a simbiose: o coral expulsa as zooxantelas sob estresse oxidativo, revelando o esqueleto branco e levando o coral à inanição."
    },
    {
        "enunciado": "O fenômeno meteorológico urbano da 'inversão térmica', frequente em grandes cidades no inverno, agrava a poluição do ar porque:",
        "correta": "Uma camada de ar quente superior impede a ascensão do ar frio carregado de poluentes, retendo-os próximos à superfície.",
        "distratores": [
            "O vento sopra compulsoriamente a mais de quinhentos quilômetros por hora em todas as ruas.",
            "A luz solar converte o oxigênio atmosférico em fumaça cinzenta tóxica inorgânica.",
            "As chaminés das indústrias congelam paralisando a saída de gases residuais limpos.",
            "A pressão atmosférica cai a zero sufocando os animais domésticos e pedestres urbanos."
        ],
        "res": "Em noites frias de inverno, o solo esfria e resfria o ar rente à cidade; o ar frio e denso fica aprisionado sob ar quente, impedindo a dispersão da poluição."
    },
    {
        "enunciado": "A chuva ácida decorre fundamentalmente da emissão atmosférica industrial e veicular de gases como:",
        "correta": "Dióxido de enxofre (SO2) e óxidos de nitrogênio (NOx), que reagem com água formando ácidos sulfúrico e nítrico.",
        "distratores": [
            "Gás oxigênio (O2) e gás nitrogênio (N2) purificados por destilação criogênica.",
            "Gás hélio e vapor de água pura que tornam as gotas de chuva excessivamente doces.",
            "Metano e gás carbônico que transformam a água das nuvens em petróleo líquido.",
            "Monóxido de carbono e ozônio que geram cristais de sal de cozinha no ar."
        ],
        "res": "O SO2 (de combustíveis com enxofre) e o NOx (de motores a combustão) oxidam-se e reagem com a umidade, gerando H2SO4 e HNO3 que acidificam a precipitação."
    },
    {
        "enunciado": "O 'smog fotoquímico', caracterizado por uma névoa amarronzada e irritante aos olhos e vias aéreas em metrópoles ensolaradas, tem como poluente secundário central o:",
        "correta": "Ozônio troposférico (O3) gerado por reações entre óxidos de nitrogênio, compostos orgânicos voláteis e luz solar.",
        "distratores": [
            "Gás nitrogênio puro sintetizado por bactérias desnitrificantes da rede de esgoto.",
            "Gás oxigênio atômico que cura espontaneamente todas as doenças respiratórias humanas.",
            "Vapor de água potável que limpa os filtros de ar condicionado de automóveis.",
            "Cloreto de sódio em pó que se desprende do asfalto das avenidas pavimentadas."
        ],
        "res": "Na troposfera (ar que respiramos), o ozônio não é protetor, mas um poluente secundário altamente oxidante formado fotoquimicamente a partir de NOx e hidrocarbonetos."
    },
    {
        "enunciado": "O Protocolo de Montreal (1987) obteve sucesso internacional histórico ao banir e controlar progressivamente o uso de:",
        "correta": "Clorofluorcarbonetos (CFCs), que destruíam a camada de ozônio protetora na estratosfera.",
        "distratores": [
            "Fertilizantes de adubação verde orgânica utilizados na agricultura familiar.",
            "Motores elétricos alimentados por baterias recarregáveis de lítio e cobalto.",
            "Painéis solares fotovoltaicos e aerogeradores de energia eólica sustentável.",
            "Plásticos biodegradáveis compostáveis derivados de amido de milho natural."
        ],
        "res": "O Protocolo de Montreal eliminou os CFCs na refrigeração, estancando a degradação da camada de ozônio estratosférico e permitindo sua lenta recuperação."
    },
    {
        "enunciado": "Em corpos d'água que recebem esgotos domésticos ricos em matéria orgânica, a primeira consequência biológica imediata na coluna d'água é:",
        "correta": "Proliferação de bactérias decompositoras aeróbicas, elevando a Demanda Bioquímica de Oxigênio (DBO) e esgotando o O2 dissolvido.",
        "distratores": [
            "Aumento da transparência da água que passa a exibir o leito de areia no fundo.",
            "Multiplicação acelerada de peixes predadores carnívoros que devoram os resíduos.",
            "Congelamento da superfície da água em virtude da ausência de calor metabólico.",
            "Transformação espontânea do esgoto em glicose líquida para nutrir o zooplâncton."
        ],
        "res": "A matéria orgânica alimenta bactérias aeróbicas, cujo consumo acelerado de oxigênio eleva a DBO e zera o O2 dissolvido, provocando anoxia e mortandade de peixes."
    },
    {
        "enunciado": "O desastre ambiental da 'Baía de Minamata', no Japão (década de 1950), provocou graves deformidades congênitas e distúrbios neurológicos em humanos pelo consumo de peixes contaminados por:",
        "correta": "Metilmercúrio, que sofreu biomagnificação trófica na cadeia alimentar aquática marinha.",
        "distratores": [
            "Adubo de fósforo inorgânico de liberação lenta no solo de plantações costeiras.",
            "Sal de cozinha comum dissolvido em concentrações superiores a cinco por cento.",
            "Gás oxigênio gasoso comprimido sob alta pressão em tanques de oxigenação.",
            "Vitamina C sintética sintetizada por leveduras de cerveja em escala industrial."
        ],
        "res": "Minamata é o caso paradigmático de intoxicação por metilmercúrio bioacumulado e biomagnificado em frutos do mar e peixes de topo, causando lesões cerebrais severas."
    },
    {
        "enunciado": "Os microplásticos (partículas de plástico com dimensões inferiores a 5 mm) geram grande preocupação ecotoxicológica nos oceanos porque:",
        "correta": "São ingeridos por animais filtradores e peixes, adsorvem poluentes orgânicos persistentes tóxicos e entram na teia trófica até humanos.",
        "distratores": [
            "Dissolvem-se em água em menos de dez segundos gerando oxigênio líquido puro.",
            "Atuam como fertilizantes orgânicos que aceleram a fotossíntese de recifes de corais.",
            "Destroem o campo gravitacional marinho impedindo a formação das correntes oceânicas.",
            "Transformam-se espontaneamente em larvas de peixes nativos da costa brasileira."
        ],
        "res": "Microplásticos persistem séculos no mar, acumulam poluentes químicos hidrofóbicos e são ingeridos por animais de todos os níveis tróficos, causando danos celulares e inflamação."
    },
    {
        "enunciado": "Em um vazamento de petróleo no mar (maré negra), as aves marinhas sofrem mortalidade rápida principalmente porque o óleo:",
        "correta": "Adere às penas impermeabilizantes, destruindo o isolamento térmico (causando hipotermia) e impedindo o voo e a flutuação.",
        "distratores": [
            "Alimenta as aves com excesso de lipídios provocando obesidade e infarto fulminante.",
            "Estimula a postura de ovos com cascas de ferro impenetráveis aos filhotes no ninho.",
            "Transforma as asas das aves em nadadeiras de golfinho por indução mutagênica.",
            "Aquece o corpo da ave até a ebulição do sangue em virtude do calor do petróleo."
        ],
        "res": "O petróleo quebra a estrutura hidrofóbica da plumagem; sem isolamento térmico, as aves morrem de hipotermia na água fria e perdem a flutuabilidade, afundando."
    },
    {
        "enunciado": "O 'efeito de borda' em fragmentos florestais isolados provoca no ecossistema florestal remanescente:",
        "correta": "Maior incidência de vento, radiação solar e ressecamento nas margens, favorecendo espécies invasoras e elevando a mortalidade de árvores nativas.",
        "distratores": [
            "Aumento compulsório da umidade e resfriamento permanente de todo o interior da mata.",
            "Eliminação de todos os animais carnívoros que passam a viver apenas no solo do centro.",
            "Imunidade absoluta do fragmento contra qualquer tipo de incêndio florestal externo.",
            "Fusão dos troncos das árvores de borda em uma muralha contínua de madeira impenetrável."
        ],
        "res": "A borda expõe a mata ao microclima seco do descampado ao redor, aumentando a queda de árvores por ventos, a dessecação e a penetração de pragas e capins invasores."
    },
    {
        "enunciado": "A implantação de 'corredores ecológicos' conectando fragmentos florestais isolados visa essencialmente a:",
        "correta": "Restabelecer o fluxo gênico e o trânsito seguro de animais silvestres entre populações isoladas, reduzindo a consanguinidade e o risco de extinção.",
        "distratores": [
            "Permitir a entrada de caminhões pesados de transporte de madeira no interior de parques.",
            "Eliminar completamente as árvores nativas para facilitar o plantio de monoculturas de soja.",
            "Canalizar as águas de rios florestais para abastecer indústrias químicas litorâneas.",
            "Isolar geneticamente cada grupo animal para acelerar a especiação alopátrica instantânea."
        ],
        "res": "Corredores de vegetação conectam manchas de hábitat fragmentadas, permitindo a dispersão de sementes, movimentação de fauna e troca gênica entre subpopulações."
    },
    {
        "enunciado": "Espécies exóticas invasoras (como o mexilhão-dourado, o javali e o coral-sol no Brasil) representam a segunda maior causa de perda de biodiversidade global porque:",
        "correta": "Proliferam descontroladamente pela ausência de predadores e patógenos coevolutivos, competindo e excluindo espécies nativas de seus nichos.",
        "distratores": [
            "Possuem genomas compostos exclusivamente de RNA viral que infecta rochas minerais.",
            "Recusam-se a realizar respiração celular aeróbica para economizar o oxigênio local.",
            "Alimentam-se unicamente de poluentes plásticos industriais purificando as lagoas.",
            "Aumentam a estabilidade das teias tróficas nativas ao alimentarem todas as presas."
        ],
        "res": "Sem competidores e predadores adaptados na nova área, espécies invasoras superpastoreiam, transmitem patógenos e excluem agressivamente a fauna e flora nativas."
    },
    {
        "enunciado": "De acordo com o Sistema Nacional de Unidades de Conservação (SNUC - Lei Federal 9.985/2000), as Unidades de Proteção Integral têm como objetivo primordial:",
        "correta": "Preservar a natureza, sendo admitido apenas o uso indireto dos seus recursos naturais (pesquisa científica, educação ambiental e turismo ecológico regulado).",
        "distratores": [
            "Permitir o desmatamento total para implantação de projetos de mineração e pecuária intensiva.",
            "Explorar a caça comercial de animais silvestres e a retirada contínua de madeira nobre.",
            "Instalar usinas termelétricas movidas a carvão mineral mineral no interior das reservas.",
            "Privatizar as áreas para construção de loteamentos urbanos fechados de alta densidade."
        ],
        "res": "Unidades de Proteção Integral (ex: Parques Nacionais, Estações Ecológicas, Reservas Biológicas) proíbem qualquer consumo, coleta ou dano direto a recursos naturais."
    },
    {
        "enunciado": "Qual das seguintes categorias de Unidades de Conservação do SNUC pertence ao grupo de Proteção Integral?",
        "correta": "Parque Nacional (PARNA).",
        "distratores": [
            "Área de Proteção Ambiental (APA).",
            "Floresta Nacional (FLONA).",
            "Reserva Extrativista (RESEX).",
            "Reserva de Desenvolvimento Sustentável (RDS)."
        ],
        "res": "Parques Nacionais integram a Proteção Integral; APAs, FLONAs, RESEX e RDS pertencem ao grupo de Unidades de Uso Sustentável, onde o uso direto é permitido sob plano de manejo."
    },
    {
        "enunciado": "O Acordo de Paris sobre o Clima (2015) estabeleceu como meta global vinculante para a comunidade internacional:",
        "correta": "Limitar o aumento da temperatura média global a bem abaixo de 2 °C acima dos níveis pré-industriais, buscando esforços para limitar a 1,5 °C.",
        "distratores": [
            "Estimular a queima irrestrita de carvão mineral em todos os países em desenvolvimento.",
            "Aumentar a temperatura do planeta em cinco graus para erradicar o inverno nos polos.",
            "Proibir o uso de energia solar fotovoltaica e turbinas eólicas em todo o hemisfério sul.",
            "Substituir todos os oceanos da Terra por canais artificiais de concreto armado selado."
        ],
        "res": "O Acordo de Paris comprometeu as nações a reduzir emissões de GEEs para conter o aquecimento global abaixo de 2 °C (preferencialmente a 1,5 °C) neste século."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos e dinâmicas
    # =========================================================================
    {
        "enunciado": "Em uma bacia hidrográfica que sofreu desmatamento de sua mata ciliar para cultivo agrícola, as chuvas torrenciais arrastam sedimentos do solo exposto para o leito do rio. O processo físico de deposição contínua desses sedimentos no fundo da calha fluvial denomina-se:",
        "correta": "Assoreamento, que reduz a profundidade do rio e agrava enchentes ribeirinhas nas cheias.",
        "distratores": [
            "Arenização profunda de dunas costeiras estéreis.",
            "Acidificação estratosférica das águas correntes.",
            "Eutrofização anaeróbica profunda por fosfatos gasosos.",
            "Biomagnificação de argila mineral em peixes carnívoros."
        ],
        "res": "Sem a barreira física das raízes da mata ciliar, a erosão hídrica carreia terra para o rio, assoreando o leito, diminuindo a vazão e multiplicando inundações."
    },
    {
        "enunciado": "A substituição de ecossistemas florestais nativos de dossel denso por áreas urbanizadas cobertas de asfalto e concreto gera nos centros metropolitanos o fenômeno das 'ilhas de calor', caracterizado por:",
        "correta": "Temperaturas médias significativamente mais elevadas no centro urbano do que nas áreas rurais vizinhas, devido à alta absorção térmica de materiais urbanos e baixa evapotranspiração.",
        "distratores": [
            "Formação de geleiras permanentes de gelo seco sobre os edifícios durante o verão.",
            "Diminuição da pressão atmosférica para níveis inferiores aos do vácuo interplanetário.",
            "Ausência completa de luz solar diurna decorrente do reflexo metálico das janelas de vidro.",
            "Queda da temperatura média urbana para valores trinta graus abaixo da zona rural vizinha."
        ],
        "res": "O asfalto e o concreto absorvem e reirradiam calor, e a ausência de árvores reduz o resfriamento evaporativo, gerando ilhas de calor com até 6 a 10 °C acima do entorno rural."
    },
    {
        "enunciado": "Em uma lagoa costeira receptora de efluentes sanitários, o gráfico de monitoramento indicou aumento brusco da DBO (Demanda Bioquímica de Oxigênio) e queda concomitante do oxigênio dissolvido. Quando o oxigênio dissolvido atinge valor zero (anoxia), os decompositores passam a operar por:",
        "correta": "Respiração anaeróbica e fermentação, liberando gases de odor fétido como gás sulfídrico (H2S) e metano (CH4).",
        "distratores": [
            "Fotólise da água fotoquímica gerando oxigênio líquido puro no sedimento da lagoa.",
            "Quimiossíntese aeróbica com consumo de gás hélio mineral do fundo de pedra.",
            "Síntese de clorofila pura em todas as bactérias saprófitas de água doce.",
            "Paralisação definitiva da decomposição sem qualquer transformação de matéria."
        ],
        "res": "Sob anoxia, bactérias anaeróbicas facultativas e estritas realizam fermentação e respiração anaeróbica redutora de sulfato, liberando H2S (cheiro de ovo podre) e CH4."
    },
    {
        "enunciado": "O conceito de 'espécie bioindicadora' de qualidade ambiental aplica-se a organismos cuja presença, abundância ou ausência reflete de maneira sensível o estado ecológico do hábitat. Os líquens são amplamente utilizados em biomonitoramento urbano como bioindicadores de:",
        "correta": "Poluição atmosférica por dióxido de enxofre (SO2) e metais pesados, sendo extremamente sensíveis e morrendo em áreas poluídas.",
        "distratores": [
            "Contaminação do lençol freático fóssil profundo por óleo diesel combustível.",
            "Excesso de oxigênio molecular livre presente nas florestas intocadas equatoriais.",
            "Incidência de terremotos e tsunamis no assoalho submarino oceânico aberto.",
            "Radioatividade residual emanada unicamente de aparelhos de micro-ondas domésticos."
        ],
        "res": "Líquens absorvem água e nutrientes diretamente do ar sem cutícula protetora; o SO2 atmosférico degrada suas clorofilas, tornando-os excelentes bioindicadores de ar limpo."
    },
    {
        "enunciado": "Em um solo agrícola intensivo, a aplicação continuada de doses maciças de pesticidas organofosforados e carbamatos pode levar à perda de fertilidade do terreno porque:",
        "correta": "Elimina indiscriminadamente a microbiota benéfica do solo (bactérias fixadoras, nitrificantes e fungos micorrízicos) essencial à ciclagem de nutrientes.",
        "distratores": [
            "Transforma as rochas de quartzo do solo em depósitos metálicos de chumbo radioativo.",
            "Aquece o interior da Terra provocando erupções de lavas basálticas superficiais.",
            "Estimula a multiplicação de minhocas gigantes que devoram todas as sementes da lavoura.",
            "Bloqueia a passagem da luz solar através do ar ambiente sobre as áreas agrícolas."
        ],
        "res": "Agroquímicos não afetam apenas pragas-alvo: reduzem a biomassa microbiana edáfica benéfica (Rhizobium, Nitrosomonas, micorrizas), quebrando a fertilidade biológica natural do solo."
    },
    {
        "enunciado": "O coral-sol (gênero Tubastraea), originário do Oceano Indo-Pacífico, invadiu o litoral brasileiro incrustando-se em plataformas de petróleo e costões rochosos na Bahia e Rio de Janeiro. A invasão do coral-sol ameaça os recifes nativos porque:",
        "correta": "Exibe alta taxa de reprodução, agressividade mecânica e química contra corais nativos e ausência de predadores locais, monopolizando o substrato rochoso.",
        "distratores": [
            "É um peixe predador carnívoro de topo que devora baleias e golfinhos costeiros.",
            "Consome todo o sal do oceano tornando as águas praianas perfeitamente doces.",
            "Secretar ácido sulfúrico que dissolve as areias de todas as praias brasileiras.",
            "Não consegue se fixar em pedras, sobrevivendo apenas voando sobre as ondas marinhas."
        ],
        "res": "Tubastraea é competidor agressivo: cresce rápido, libera larvas com alta dispersão, secreta substâncias alelopáticas que matam corais nativos (Mussismilia) e não tem predadores nativos."
    },
    {
        "enunciado": "A 'pegada ecológica' (ecological footprint) é uma métrica contábil ambiental desenvolvida por Mathis Wackernagel que quantifica:",
        "correta": "A área de terra e água ecologicamente produtiva necessária para fornecer os recursos consumidos e absorver os resíduos gerados por uma população humana.",
        "distratores": [
            "O número exato de passos que uma pessoa caminha diariamente em centros urbanos.",
            "A profundidade das pegadas fósseis deixadas por dinossauros terópodes no Cretáceo.",
            "A quantidade máxima de oxigênio que um indivíduo adulto inala durante a corrida.",
            "O volume de água doce consumido unicamente na irrigação de gramados de futebol."
        ],
        "res": "A pegada ecológica mede a pressão humana sobre a biosfera em hectares globais (gha), comparando a demanda de consumo com a biocapacidade regenerativa da Terra."
    },
    {
        "enunciado": "As Reservas Extrativistas (RESEX), como a Reserva Chico Mendes no Acre, representam uma categoria inovadora de Unidade de Conservação no SNUC porque:",
        "correta": "Conciliam a conservação da biodiversidade com o uso sustentável tradicional dos recursos por populações extrativistas locais (seringueiros, castanheiros e ribeirinhos).",
        "distratores": [
            "Proíbem terminantemente a presença e a permanência de qualquer ser humano em seu interior.",
            "Permitem a venda de terras públicas para a instalação de indústrias químicas pesadas.",
            "Autorizam o garimpo mecanizado com uso irrestrito de mercúrio nos leitos fluviais.",
            "Destinam toda a sua área para o cultivo exclusivo de monoculturas de eucalipto clonal."
        ],
        "res": "Criadas pela luta dos seringueiros liderados por Chico Mendes, as RESEX protegem a floresta viva assegurando os direitos territoriais e o modo de vida sustentável de comunidades tradicionais."
    },
    {
        "enunciado": "A contaminação de águas estuarinas por efluentes industriais ricos em bifenilos policlorados (PCBs) provoca em mamíferos marinhos (como golfinhos e focas):",
        "correta": "Bioacumulação no tecido adiposo espesso (blubber), causando imunossupressão severa, disfunção hormonal tireoidiana e falhas reprodutivas.",
        "distratores": [
            "Aceleração benéfica da taxa de natação em virtude da lubrificação das nadadeiras.",
            "Transformação das células pulmonares em brânquias cartilaginosas funcionais.",
            "Diminuição da temperatura corporal com congelamento espontâneo do sangue marinho.",
            "Desenvolvimento de visão microscópica capaz de enxergar vírus dissolvidos no mar."
        ],
        "res": "PCBs são compostos orgânicos persistentes (POPs) altamente lipofílicos; concentram-se na gordura dos cetáceos no topo trófico, deprimindo o sistema imune e provocando infertilidade."
    },
    {
        "enunciado": "O manejo sustentável da pesca por meio da instituição de períodos de 'defeso' consiste em:",
        "correta": "Proibir temporariamente a pesca de determinadas espécies durante sua época reprodutiva (piracema ou desova) para garantir a renovação dos estoques pesqueiros.",
        "distratores": [
            "Pescar cem por cento de todos os peixes de um rio em um único dia com redes de arrasto.",
            "Introduzir peixes carnívoros exóticos famintos para devorarem os ovos de espécies nativas.",
            "Esvaziar completamente os canais fluviais para limpar o lodo do fundo com pás de ferro.",
            "Alimentar os peixes selvagens com rações sintéticas enriquecidas com antibióticos puros."
        ],
        "res": "O defeso protege as fêmeas reprodutoras e alevinos durante a piracema, permitindo a desova e fecundação dos peixes para que as populações não colapsem por sobrepesca."
    },
    {
        "enunciado": "A 'pegada hídrica' (water footprint) de um produto agroindustrial, como a carne bovina ou o café, mensura:",
        "correta": "O volume total de água doce direta e indiretamente consumido e poluído ao longo de toda a cadeia de produção do bem (água azul, verde e cinza).",
        "distratores": [
            "A umidade superficial que se evapora da embalagem plástica do produto no supermercado.",
            "A quantidade de água que os operários da fábrica bebem durante a jornada de trabalho.",
            "O peso das gotas de chuva que caem sobre o caminhão de transporte nas estradas.",
            "A concentração de água pura congelada no interior do núcleo de células vegetais."
        ],
        "res": "A pegada hídrica contabiliza a água da chuva usada na pastagem/lavoura (verde), a água de irrigação retirada de rios/aquíferos (azul) e a água requerida para diluir efluentes (cinza)."
    },
    {
        "enunciado": "Em uma usina termelétrica que utiliza água de um rio para resfriamento de turbinas de vapor e a devolve aquecida ao leito fluvial (poluição térmica), o impacto ecológico direto sobre os peixes locais é:",
        "correta": "Queda na solubilidade do oxigênio dissolvido na água quente e aceleração do metabolismo basal dos peixes, provocando asfixia e estresse térmico.",
        "distratores": [
            "Aumento da taxa de fixação de nitrogênio pelas brânquias dos animais nadadores.",
            "Congelamento imediato das escamas dos peixes decorrente da perda súbita de calor.",
            "Transformação das espécies carnívoras em animais herbívoros de pequeno porte.",
            "Crescimento de penas sobre a epiderme dos peixes para isolar o corpo aquecido."
        ],
        "res": "A solubilidade de gases diminui com a elevação da temperatura da água; concomitantemente, peixes ectotérmicos aceleram sua respiração no calor, gerando colapso por falta de O2."
    },
    {
        "enunciado": "A técnica de 'fitorremediação' utilizada na recuperação ambiental de solos e águas contaminados consiste em:",
        "correta": "Empregar espécies vegetais capazes de absorver, acumular, degradar ou estabilizar poluentes orgânicos ou metais pesados do substrato.",
        "distratores": [
            "Queimar o solo com lança-chamas industriais para vaporizar todos os minerais existentes.",
            "Cobrir todo o terreno com mantas de chumbo impenetráveis à passagem de luz e água.",
            "Adicionar milhões de litros de ácido nítrico concentrado para dissolver as rochas do solo.",
            "Eliminar compulsoriamente todas as bactérias e fungos do solo por irradiação nuclear."
        ],
        "res": "A fitorremediação usa plantas hiperacumuladoras (como girassol, aguapé e vetiver) que extraem metais pesados e degradam toxinas orgânicas do solo e água de forma sustentável."
    },
    {
        "enunciado": "O conceito de 'Serviços Ecossistêmicos' (ou Serviços Ambientais) classifica os benefícios que os seres humanos obtêm gratuitamente do funcionamento dos ecossistemas em quatro categorias:",
        "correta": "Serviços de Provisão (alimentos, água, madeira), de Regulação (clima, enchentes, purificação), de Suporte (ciclagem de nutrientes, solo) e Culturais (recreação, espiritual).",
        "distratores": [
            "Serviços de Mineração, de Extração de Petróleo, de Asfaltamento e de Urbanização intensiva.",
            "Serviços Nucleares, de Combustão a Diesel, de Queimadas Florestais e de Pavimentação.",
            "Serviços de Monocultura, de Eutrofização, de Biomagnificação e de Poluição Térmica.",
            "Serviços Químicos puros sem qualquer relação com organismos vivos ou ecossistemas."
        ],
        "res": "A Avaliação Ecossistêmica do Milênio categorizou os serviços em provisão, regulação, suporte e culturais, demonstrando que a economia humana depende da integridade ecológica da biosfera."
    },
    {
        "enunciado": "A eutrofização cultural de mananciais de abastecimento público de água para cidades pode resultar no surgimento de florações de cianobactérias produtoras de:",
        "correta": "Cianotoxinas (como microcistinas e saxitoxinas), substâncias hepatotóxicas e neurotóxicas perigosas para a saúde humana mesmo após fervura da água.",
        "distratores": [
            "Moléculas puras de penicilina antibiótica que curam todas as infecções da população.",
            "Vitaminas hidrossolúveis do complexo B que aumentam a expectativa de vida urbana.",
            "Compostos alcalinos de carbonato de sódio que limpam os encanamentos da cidade.",
            "Hormônios de crescimento vegetal que aumentam a massa óssea de bebês lactentes."
        ],
        "res": "Cianotoxinas são resistentes à fervura e ao tratamento convencional; a ingestão de água com microcistinas provoca lesão hepática aguda e tumores, exigindo carvão ativado na ETE."
    },
    {
        "enunciado": "Em uma lavoura convencional, a aplicação repetida de um mesmo herbicida sintético ao longo de dez anos resultou no surgimento de populações de plantas daninhas resistentes ao produto. Sob os fundamentos da biologia evolutiva, a resistência surgiu porque:",
        "correta": "O herbicida atuou como agente seletivo, selecionando indivíduos mutantes preexistentes que já possuíam genes de tolerância, os quais sobreviveram e se multiplicaram.",
        "distratores": [
            "O herbicida ensinou as plantas a realizarem fotossíntese profunda sem usar água.",
            "As plantas daninhas transformaram voluntariamente seu DNA para resistirem ao veneno.",
            "O produto químico induziu a perda irreversível de todos os ribossomos das células.",
            "As ervas daninhas fundiram seus caules com raízes de eucalipto imunes a agrotóxicos."
        ],
        "res": "O defensivo não cria a mutação: a variabilidade genética pré-existe na população; o produto elimina os sensíveis e seleciona os portadores de alelos resistentes (seleção direcional)."
    },
    {
        "enunciado": "O conceito de 'Economia Circular' contrapõe-se ao modelo econômico linear tradicional ('extrair, produzir, descartar') ao defender que:",
        "correta": "Os resíduos de um processo produtivo devem servir como matéria-prima regenerativa para novos ciclos, minimizando a extração de recursos e a geração de lixo.",
        "distratores": [
            "Todos os resíduos industriais devem ser compulsoriamente despejados em fossas abissais marinhas.",
            "A produção deve dobrar a cada ano aumentando o descarte descartável em aterros urbanos.",
            "As matérias-primas devem ser queimadas a céu aberto para aquecer a atmosfera no inverno.",
            "A economia deve abolir o uso de energia renovável priorizando unicamente o carvão mineral."
        ],
        "res": "Inspirada no funcionamento cíclico da matéria na biosfera, a economia circular redesenha produtos e fluxos para reúso, reciclagem, remanufatura e regeneração biológica."
    },
    {
        "enunciado": "A perda acelerada de polinizadores naturais (como abelhas silvestres e mamangavas) decorrente do uso de pesticidas neonicotinoides e do desmatamento ameaça diretamente:",
        "correta": "A segurança alimentar global e a produtividade agrícola de culturas dependentes de polinização biótica (como maçã, café, soja, maracujá e melão).",
        "distratores": [
            "A rotação da Terra em torno do próprio eixo no movimento astronômico diário.",
            "A concentração de gás nitrogênio inerte na atmosfera das grandes cidades industriais.",
            "A formação de tsunamis no fundo do Oceano Atlântico equatorial e polar.",
            "A capacidade dos peixes marinhos de realizarem trocas gasosas nas brânquias."
        ],
        "res": "Cerca de 75% das culturas alimentares globais dependem direta ou indiretamente de polinizadores animais; o declínio das abelhas quebra safras agrícolas e gera desequilíbrios ecológicos severos."
    },
    {
        "enunciado": "O 'Princípio da Precaução', consagrado na Declaração do Rio sobre Meio Ambiente e Desenvolvimento (Rio-92), preconiza que:",
        "correta": "A ausência de certeza científica absoluta não deve ser utilizada como pretexto para postergar medidas eficazes para impedir a degradação ambiental quando houver ameaça de danos graves ou irreversíveis.",
        "distratores": [
            "Qualquer projeto industrial poluidor deve ser autorizado imediatamente se gerar lucros financeiros rápidos.",
            "Os governos só devem agir para conter catástrofes climáticas após a extinção de cem por cento das espécies.",
            "A preservação ambiental só é obrigatória em países que possuem usinas nucleares ativas.",
            "A exploração de recursos florestais deve ser permitida sem qualquer avaliação de impacto prévio."
        ],
        "res": "O Princípio da Precaução inverte o ônus da prova: havendo risco de dano ecológico irreversível, medidas preventivas devem ser adotadas de imediato, mesmo sob incerteza científica."
    },
    {
        "enunciado": "A transição energética global em direção à descarbonização da economia prioriza a substituição de combustíveis fósseis por matrizes de fontes renováveis de baixa emissão, tais como:",
        "correta": "Energia solar fotovoltaica, eólica, biomassa sustentável e hidrogênio verde gerado por eletrólise com energia limpa.",
        "distratores": [
            "Carvão mineral betuminoso, óleo diesel pesado e gás de xisto fraturado.",
            "Queima de pneus velhos a céu aberto e combustão de plástico hospitalar.",
            "Termelétricas movidas a turfa seca importada de pântanos boreais.",
            "Combustíveis nucleares não refrigerados despejados no leito de rios."
        ],
        "res": "A descarbonização exige substituir fontes fósseis intensivas em GEEs por fontes renováveis limpas (sol, vento, biomassa rastreada) para atingir a neutralidade de carbono (net-zero)."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3+ passos, resolução em Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "Em um grande reservatório de abastecimento metropolitano (volume de 50.000.000 m³), a concentração de oxigênio dissolvido encontra-se em 6,0 mg/L. Uma indústria despejou acidentalmente 40 toneladas (40.000 kg) de resíduo orgânico concentrado com DBO média de 5,0 kg de O2 consumido por kg de efluente. Sabendo que toda a decomposição ocorre em 5 dias e desconsiderando a aeração superficial imediata, qual será a concentração final de oxigênio dissolvido?",
        "correta": "2,0 mg/L (decréscimo de 4,0 mg/L, atingindo patamar crítico de asfixia para peixes nativos).",
        "distratores": [
            "5,0 mg/L.",
            "0,0 mg/L (anoxia total imediata).",
            "3,5 mg/L.",
            "1,0 mg/L."
        ],
        "res": "- **Etapa 1:** Calcular o oxigênio total dissolvido inicial e a demanda total consumida: Oxigênio disponível = 50.000.000 m³ * 1.000 L/m³ * 6 mg/L = 300.000.000.000 mg = 300.000 kg de O2. Demanda consumida pelas bactérias = 40.000 kg de resíduo * 5,0 kg O2/kg = 200.000 kg de O2 consumidos.\n- **Etapa 2:** Calcular o oxigênio restante e a concentração residual: Oxigênio restante = 300.000 - 200.000 = 100.000 kg de O2 = 100.000.000.000 mg. Concentração final = 100.000.000.000 mg / 50.000.000.000 L = 2,0 mg/L."
    },
    {
        "enunciado": "Uma termoelétrica movida a carvão mineral emite anualmente 10.000 toneladas de dióxido de enxofre (SO2). Na atmosfera úmida, 80% desse SO2 é oxidado e convertido em ácido sulfúrico (H2SO4) segundo a estequiometria: SO2 + 1/2 O2 + H2O -> H2SO4 (massas molares: SO2 = 64 g/mol; H2SO4 = 98 g/mol). Qual é a massa anual aproximada de ácido sulfúrico precipitado como chuva ácida na bacia hidrográfica adjacente?",
        "correta": "12.250 toneladas de H2SO4/ano.",
        "distratores": [
            "8.000 toneladas de H2SO4/ano.",
            "10.000 toneladas de H2SO4/ano.",
            "15.300 toneladas de H2SO4/ano.",
            "6.400 toneladas de H2SO4/ano."
        ],
        "res": "- **Etapa 1:** Determinar a massa de SO2 convertida em ácido: 80% de 10.000 toneladas = 8.000 toneladas de SO2 oxidado.\n- **Etapa 2:** Aplicar as relações estequiométricas molares: 64 toneladas de SO2 geram 98 toneladas de H2SO4. Massa de H2SO4 = 8.000 * (98 / 64) = 8.000 * 1,53125 = 12.250 toneladas de ácido sulfúrico precipitadas anualmente na bacia."
    },
    {
        "enunciado": "Em uma fazenda de gado de corte com 10.000 cabeças de bovinos adultos, cada animal emite em média 70 kg de gás metano (CH4) por ano através da fermentação entérica ruminal. Sabendo que o Potencial de Aquecimento Global do metano em horizonte de 100 anos é 28 vezes superior ao do CO2 (GWP = 28), a pegada de emissão desse rebanho em toneladas equivalentes de dióxido de carbono (t CO2-eq) por ano é de:",
        "correta": "19.600 t CO2-eq/ano.",
        "distratores": [
            "700 t CO2-eq/ano.",
            "28.000 t CO2-eq/ano.",
            "7.000 t CO2-eq/ano.",
            "1.960 t CO2-eq/ano."
        ],
        "res": "- **Etapa 1:** Calcular a massa total de metano emitida: 10.000 bovinos * 70 kg/ano = 700.000 kg de CH4 = 700 toneladas de metano por ano.\n- **Etapa 2:** Converter em dióxido de carbono equivalente: Emissão = 700 t CH4 * 28 = 19.600 toneladas de CO2-eq/ano."
    },
    {
        "enunciado": "A introdução do javali europeu (Sus scrofa) no Brasil causou desequilíbrios múltiplos. O javali chafurda o solo em busca de raízes, destrói plantações e depreda ninhos de aves e quelônios nativos. Além disso, atua como reservatório de patógenos (como a peste suína e a febre aftosa). Sob as diretrizes do IBAMA e da biologia da conservação, o manejo populacional do javali é autorizado mediante abate e controle rigoroso porque:",
        "correta": "Sendo uma espécie exótica invasora de alta fecundidade e sem predadores naturais locais, causa impactos econômicos, sanitários e predação predatória de fauna nativa.",
        "distratores": [
            "Os javalis realizam fotossíntese subterrânea que consome toda a água do lençol freático.",
            "A espécie é portadora exclusiva de vírus que congelam o solo das lavouras agrícolas.",
            "O javali compete diretamente com peixes carnívoros nos rios oceânicos costeiros.",
            "Todos os javalis possuem mutações genéticas que impedem a respiração celular em mamíferos."
        ],
        "res": "- **Etapa 1:** Reconhecer o status ecológico do invasor: o javali é espécie exótica invasora de grande porte, hábito onívoro generalista e alta taxa de multiplicação (r-K intermediário) sem predadores de ápice no Brasil.\n- **Etapa 2:** Justificar o controle letal regulado: sua atividade de fossar destrói sub-bosques, assoreia nascentes, expulsa a fauna nativa (caititus e queixadas) e dissemina zoonoses graves, tornando o controle populacional legalmente chancelado pelo IBAMA imperativo de biossegurança."
    },
    {
        "enunciado": "A queima de combustíveis fósseis e o desmatamento já elevaram a concentração de CO2 atmosférico de 280 ppm para cerca de 420 ppm. Medições de pH marinho demonstram que o pH médio das águas superficiais oceânicas caiu de 8,25 para 8,14 (uma queda de 0,11 unidade na escala logarítmica de pH). Como a escala de pH é logarítmica [pH = -log(H+)], qual foi o aumento percentual aproximado na concentração de íons de hidrogênio livres [H+] nos oceanos?",
        "correta": "Aumento de aproximadamente 30% na concentração de íons H+ livres nas águas superficiais.",
        "distratores": [
            "Aumento de exatamente 0,11% na acidez marinha global.",
            "Queda de 50% na concentração de hidrogênio iônico livre.",
            "Aumento astronômico de mais de dez milhões de vezes na acidez.",
            "A acidez oceânica permaneceu perfeitamente inalterada em todas as latitudes."
        ],
        "res": "- **Etapa 1:** Aplicar a definição logarítmica: Razão de [H+] = 10^(-8,14) / 10^(-8,25) = 10^(8,25 - 8,14) = 10^(0,11).\n- **Etapa 2:** Calcular a potência: 10^(0,11) ≈ 1,288 (aproximadamente 1,29 ou 129% do valor pré-industrial). Isso corresponde a um aumento relativo real de cerca de +30% na concentração de prótons [H+] livres dissolvidos, com severo impacto sobre a calcificação marinha."
    },
    {
        "enunciado": "Em uma reserva ecológica fragmentada de 400 hectares com formato quadrado perfeito (2.000 m x 2.000 m), estudos de ecologia de paisagem demonstraram que o 'efeito de borda' penetra com intensidade destrutiva até 100 metros para o interior da floresta a partir da margem. Qual é a área em hectares da 'área nuclear' (core area) estritamente protegida no centro da reserva que permanece imune ao efeito de borda?",
        "correta": "324 hectares (ou 81% da área total da reserva).",
        "distratores": [
            "300 hectares.",
            "200 hectares.",
            "360 hectares.",
            "100 hectares."
        ],
        "res": "- **Etapa 1:** Calcular as dimensões da área nuclear central: cada lado da reserva mede 2.000 metros; descontando 100 metros de borda em cada extremidade (200 metros por eixo), o quadrado central imune mede: Lado_core = 2.000 - 200 = 1.800 metros.\n- **Etapa 2:** Calcular a área nuclear: Área_core = 1.800 m * 1.800 m = 3.240.000 m². Convertendo para hectares (1 ha = 10.000 m²): Área_core = 324 hectares. A borda degradada ocupa 76 hectares (19% da reserva)."
    },
    {
        "enunciado": "Um lago fechado com volume de 10.000.000 m³ recebe efluentes com fósforo solúvel. Sabe-se que teores de fósforo total acima de 0,03 mg/L deflagram a eutrofização com florescimento de cianobactérias. Qual a massa total de fósforo adicional necessária para que essa represa atinja o limiar crítico de eutrofização a partir de um estado oligotrófico nulo?",
        "correta": "300 kg de fósforo puro (0,3 tonelada).",
        "distratores": [
            "3.000 kg de fósforo.",
            "30 kg de fósforo.",
            "30.000 kg de fósforo.",
            "10.000 kg de fósforo."
        ],
        "res": "- **Etapa 1:** Converter o volume de água do lago para litros: Volume = 10.000.000 m³ * 1.000 L/m³ = 10.000.000.000 Litros (10^10 L).\n- **Etapa 2:** Calcular a massa para o limiar de 0,03 mg/L: Massa crítica = 0,03 mg/L * 10^10 L = 300.000.000 mg = 300.000 g = 300 kg de fósforo. Apenas 300 kg de fósforo bastam para eutrofizar 10 milhões de metros cúbicos de água."
    },
    {
        "enunciado": "A presença do 'caramujo-gigante-africano' (Achatina fulica), introduzido ilegalmente no Brasil na década de 1980 como alternativa ao escargot francês, provocou problemas ecológicos e de saúde pública porque, além de devorar vegetação e desequilibrar ecossistemas nativos, o molusco atua como hospedeiro intermediário do nematódeo patogênico:",
        "correta": "Angiostrongylus cantonensis, agente etiológico da meningite eosinofílica humana (angiostrongilíase cerebral).",
        "distratores": [
            "Schistosoma mansoni, causador da esquistossomose mansônica endêmica de lagoas.",
            "Trypanosoma cruzi, protozoário flagelado causador da doença de Chagas em casas de pau-a-pique.",
            "Taenia saginata, verme platelminto contraído pela ingestão de carne bovina crua.",
            "Plasmodium falciparum, protozoário esporozoário causador da malária grave na Amazônia."
        ],
        "res": "- **Etapa 1:** Analisar a rota de introdução da espécie exótica invasora: o caramujo foi importado para fins gastronômicos comerciais; ao falhar o mercado, criadores soltaram espécimes na natureza, colonizando quase todos os estados brasileiros pela sua alta prolificidade e ausência de predadores naturais.\n- **Etapa 2:** Identificar a zoonose associada: o molusco hospeda larvas de *Angiostrongylus cantonensis*; o muco contaminado deixado em hortaliças consumidas cruas transmite o parasita ao homem, causando migração de vermes para as meninges cerebrais (meningite eosinofílica)."
    },
    {
        "enunciado": "Em uma análise de ciclo de vida comparativa entre a produção de energia por usinas solares fotovoltaicas e por usinas termelétricas a carvão mineral, a métrica de 'Retorno de Energia sobre o Investimento' (EROI - Energy Return on Investment) e a pegada de carbono por kWh gerado revelam que:",
        "correta": "A energia solar possui pegada de carbono até vinte vezes menor e EROI favorável que se amortiza energeticamente nos primeiros anos de operação da placa.",
        "distratores": [
            "O carvão mineral emite menos gases de efeito estufa do que painéis solares em toda a sua vida útil.",
            "A energia solar exige queima contínua de óleo diesel durante as noites para produzir eletricidade limpa.",
            "Painéis solares produzem radiação nuclear tóxica que impede o crescimento de plantas agrícolas vizinhas.",
            "A produção de carvão mineral é uma atividade que absorve dióxido de carbono da atmosfera terrestre."
        ],
        "res": "- **Etapa 1:** Avaliar as emissões de ciclo de vida: embora a fabricação de painéis solares consuma energia inicial, sua pegada de carbono média é de 20 a 40 g CO2-eq/kWh, contra 800 a 1.000 g CO2-eq/kWh das termelétricas a carvão.\n- **Etapa 2:** Analisar o EROI: placas fotovoltaicas geram de 10 a 20 vezes mais energia ao longo de seus 30 anos de vida útil do que a energia investida na sua mineração e fabricação, confirmando sua sustentabilidade sistêmica."
    },
    {
        "enunciado": "A restauração ecológica de uma bacia hidrográfica degradada por pastagens compactadas adota o plantio em mosaico de 'espécies de recobrimento' (pioneiras de crescimento rápido) consorciadas com 'espécies de diversidade' (secundárias e clímax de dossel perene). O papel funcional ecológico das pioneiras de recobrimento nesse projeto consiste em:",
        "correta": "Fechar rapidamente o dossel foliar, sombreando o solo para eliminar o capim invasor competidor, conter a erosão e criar microclima para as espécies de diversidade.",
        "distratores": [
            "Consumir todo o oxigênio atmosférico impedindo a germinação de ervas nativas da mata.",
            "Secretar substâncias que transformam o solo em rochas basálticas de alta dureza mecânica.",
            "Atrair aves marinhas predadoras para construírem ninhos de gravetos secos sobre o capim.",
            "Eliminar a necessidade de chuva permitindo que a floresta cresça sem água por cem anos."
        ],
        "res": "- **Etapa 1:** Compreender o bloqueio sucessional: capins exóticos (como braquiária) formam colchões densos que impedem a luz e a germinação de sementes florestais nativas.\n- **Etapa 2:** Analisar a função das pioneiras de recobrimento: espécies pioneiras heliófitas crescem rápido e projetam copas largas que sombreiam a braquiária (uma planta C4 exigente de sol), matando-a por sombreamento e criando o ambiente úmido necessário para o crescimento das espécies clímax de diversidade."
    },
    {
        "enunciado": "O conceito de 'Justiça Climática' e 'Racismo Ambiental' em ecologia política e sustentabilidade fundamenta-se na evidência empírica de que:",
        "correta": "Os impactos mais severos da degradação ambiental e da crise climática recaem desproporcionalmente sobre populações vulnerabilizadas e periféricas que menos contribuíram para as emissões históricas de poluentes.",
        "distratores": [
            "As mudanças climáticas afetam unicamente países desenvolvidos ricos que possuem usinas nucleares ativas.",
            "Todas as classes sociais sofrem rigorosamente os mesmos danos materiais e humanos durante enchentes.",
            "A poluição atmosférica é direcionada exclusivamente para florestas desabitadas por decreto governamental.",
            "Os desastres ecológicos são distribuídos matematicamente de forma idêntica em todos os bairros das cidades."
        ],
        "res": "- **Etapa 1:** Analisar a assimetria de causas e consequências: países do Norte Global e elites econômicas respondem pela maior fatia das emissões acumuladas de gases de efeito estufa.\n- **Etapa 2:** Analisar a vulnerabilidade socioambiental: comunidades pobres, periféricas, indígenas e ribeirinhas habitam encostas de risco e áreas alagáveis, com menor infraestrutura de resposta, sofrendo as perdas mais drásticas de enchentes, secas e ondas de calor (Justiça Climática)."
    },
    {
        "enunciado": "A aplicação do conceito de 'Bioeconomia Circular de Base Florestal' na Amazônia propõe substituir o modelo econômico predatório de conversão de floresta em pastagem e madeira por:",
        "correta": "Cadeias produtivas sustentáveis baseadas na sociobiodiversidade e produtos da floresta em pé (açaí, cacau nativo, castanha, borracha e biofármacos) com agregação de valor local.",
        "distratores": [
            "Drenagem de todos os rios amazônicos para facilitar o trânsito de trens de alta velocidade.",
            "Transformação compulsória da floresta em plantações agrícolas de trigo do Hemisfério Norte.",
            "Pavimentação de toda a bacia hidrográfica com asfalto impermeável para evitar enchentes sazonais.",
            "Exportação de todas as espécies de aves e primatas para zoológicos comerciais estrangeiros."
        ],
        "res": "- **Etapa 1:** Desconstruir a economia predatória: a pecuária extensiva gera baixíssima renda por hectare e destrói o patrimônio de serviços ecossistêmicos (chuvas, carbono).\n- **Etapa 2:** Estruturar a bioeconomia da floresta viva: o extrativismo de açaí, castanha, óleos essenciais e biotecnologia rende mais riqueza e emprego distribuído por hectare, mantendo a integridade da floresta e respeitando os povos tradicionais."
    },
    {
        "enunciado": "O derretimento do permafrost nas altas latitudes polares gera um mecanismo de 'retroalimentação positiva' (feedback positivo) com a crise climática global porque:",
        "correta": "O descongelamento expõe matéria orgânica milenar que é decomposta anaerobicamente liberando metano e CO2, os quais aquecem mais a atmosfera, acelerando ainda mais o derretimento.",
        "distratores": [
            "A água fria do degelo congela os oceanos tropicais revertendo o aquecimento global em poucas semanas.",
            "A liberação de gelo destrói todos os gases de efeito estufa da troposfera por sublimação direta.",
            "O solo polar passa a realizar fotossíntese subterrânea retirando todo o carbono do ar do mundo.",
            "As bactérias do permafrost consomem toda a luz solar resfriando permanentemente a Terra."
        ],
        "res": "- **Etapa 1:** Identificar o estoque congelado: o permafrost abriga cerca de 1.500 gigatoneladas de carbono antigo inerte aprisionado pelo frio.\n- **Etapa 2:** Analisar o circuito retroalimentador: com o aquecimento, o solo amolece e alaga; a decomposição microbiana libera CH4 e CO2 para o ar; esses gases ampliam o efeito estufa, elevando as temperaturas e descongelando parcelas ainda mais profundas de permafrost em um ciclo desestabilizador contínuo."
    },
    {
        "enunciado": "A crise hídrica vivenciada na Região Metropolitana de São Paulo (2014-2015 e 2021) e no Centro-Oeste brasileiro foi correlacionada por climatologistas e ecólogos à dinâmica combinada de:",
        "correta": "Desmatamento e queimadas na Amazônia que comprometeram o fluxo de rios voadores associados a bloqueios atmosféricos com ondas de calor no Sudeste.",
        "distratores": [
            "Erupções vulcânicas subaquáticas no Rio Tietê que evaporaram toda a água das represas.",
            "Consumo compulsório de água por peixes marinhos carnívoros que subiram a Serra do Mar.",
            "Perda total da gravidade nas cabeceiras dos rios impedindo a água de descer os vales.",
            "Aumento da taxa de fotossíntese nos oceanos que consumiu todas as gotas de chuva do continente."
        ],
        "res": "- **Etapa 1:** Analisar a dependência hídrica do Sudeste: a bacia do Cantareira depende do vapor transportado pelos rios voadores defletidos pelos Andes em direção ao Centro-Sul do país.\n- **Etapa 2:** Conectar ao desmatamento: a perda de cobertura vegetal na Amazônia diminui a evapotranspiração da bomba biótica; combinada a anomalias de alta pressão, o corredor de umidade foi interrompido, resultando em estiagens severas históricas nos reservatórios de abastecimento humano e usinas hidrelétricas."
    },
    {
        "enunciado": "Em um ecossistema estuarino costeiro, avaliou-se o fenômeno da 'Eutrofização Cultural' versus o ciclo natural de nutrientes. A introdução de efluentes ricos em fósforo e nitrogênio desencadeia uma cascata biológica cuja etapa mais letal para a biodiversidade aquática é caracterizada por:",
        "correta": "O colapso da penetração luminosa pelo bloom algal seguido pela oxidação aeróbica de toneladas de algas mortas, que consome o oxigênio dissolvido até a anoxia completa.",
        "distratores": [
            "A rápida proliferação de plantas carnívoras gigantes que devoram os peixes carnívoros no fundo.",
            "A conversão do nitrogênio em ácido clorídrico concentrado que corrói os cascos dos barcos.",
            "O congelamento imediato da água salgada estuarina em virtude do excesso de íons fosfato.",
            "A paralisação da respiração celular mitocondrial de bactérias por excesso de radiação solar."
        ],
        "res": "- **Etapa 1:** Analisar a fase de proliferação primária: o aporte de N e P deflagra multiplicação explosiva de microalgas na superfície, bloqueando a luz solar para os estratos profundos.\n- **Etapa 2:** Analisar a fase de colapso aeróbico: as algas de vida curta morrem e afundam; bactérias decompositoras aeróbicas proliferam vorazmente sobre os cadáveres e esgotam todo o oxigênio dissolvido na água (anoxia), asfixiando peixes e invertebrados em massa."
    },
    {
        "enunciado": "O conceito de 'Crédito de Carbono' e mercados de carbono regulados (Mecanismo de Desenvolvimento Limpo e Artigo 6 do Acordo de Paris) baseia-se na quantificação de:",
        "correta": "Cada crédito correspondendo a uma tonelada de dióxido de carbono equivalente (1 t CO2-eq) que deixou de ser emitida para a atmosfera ou que foi capturada e estocada em sumidouros.",
        "distratores": [
            "Cada crédito equivalente a um milhão de litros de petróleo bruto extraídos de bacias profundas.",
            "Uma moeda financeira sintética emitida por bancos para autorizar a destruição de nascentes.",
            "A quantidade de carbono que uma árvore precisa emitir diariamente para manter a fotossíntese.",
            "Um certificado que proíbe qualquer tipo de reflorestamento em áreas agrícolas degradadas."
        ],
        "res": "- **Etapa 1:** Definir a unidade de medida padrão: 1 Crédito de Carbono equivale estritamente a 1 tonelada métrica de CO2-eq evitada ou sequestrada da atmosfera.\n- **Etapa 2:** Compreender a dinâmica de mercado: empresas que não atingem metas de corte de emissões compram créditos de projetos de reflorestamento, conservação florestal (REDD+) ou energia limpa, canalizando investimentos para a descarbonização global."
    },
    {
        "enunciado": "A 'biomagnificação trófica' de pesticidas organoclorados persistentes (como o DDT) representa uma séria ameaça à conservação da fauna porque, ao contrário de nutrientes orgânicos convencionais:",
        "correta": "O composto é lipossolúvel e resistente à degradação enzimática metabólica, acumulando-se cumulativamente nos tecidos adiposos e aumentando sua concentração a cada nível trófico da cadeia alimentar.",
        "distratores": [
            "O poluente é biodegradado instantaneamente por bactérias do solo transformando-se em glicose pura.",
            "O pesticida é eliminado compulsoriamente na urina dos animais herbívoros em menos de uma hora.",
            "A substância atua como fertilizante que multiplica o número de filhotes de carnívoros de topo.",
            "O composto realiza fotossíntese profunda dentro do estômago de mamíferos marinhos carnívoros."
        ],
        "res": "- **Etapa 1:** Analisar a estabilidade química e lipofilicidade do DDT: os compostos organoclorados não são solúveis em água (não são excretados na urina) e resistem ao metabolismo hepático celular.\n- **Etapa 2:** Integrar o fluxo trófico ascendente: cada consumidor ingere milhares de presas já contaminadas e retém a toxina em sua gordura corporal; com isso, a concentração de poluente por grama de tecido multiplica-se a cada nível, atingindo teores tóxicos letais nos predadores de ápice da cadeia."
    },
    {
        "enunciado": "Ao analisar os marcos da governança ambiental internacional, verifica-se que o Protocolo de Montreal (1987) obteve notável eficácia ao banir globalmente os clorofluorcarbonetos (CFCs) para salvar a camada de ozônio. Em contrapartida, os tratados do clima (como o Protocolo de Quioto e o Acordo de Paris) enfrentam maior complexidade geopolítica e econômica porque:",
        "correta": "A queima de combustíveis fósseis está na base de toda a matriz energética, industrial e de transportes mundial, exigindo uma reestruturação profunda da infraestrutura socioeconômica global.",
        "distratores": [
            "Os gases de efeito estufa são moléculas artificiais sintetizadas apenas em cinco indústrias químicas no planeta.",
            "A camada de ozônio localiza-se na troposfera e regenera-se espontaneamente a cada ciclo de marés oceânicas.",
            "O Acordo de Paris proibiu compulsoriamente a realização de fotossíntese por vegetais nas lavouras agrícolas.",
            "O Protocolo de Quioto obrigou exclusivamente os países mais pobres a pagarem indenizações aos países ricos."
        ],
        "res": "- **Etapa 1:** Diferenciar as bases materiais dos tratados: os CFCs eram produzidos por poucas indústrias químicas que rapidamente desenvolveram substitutos (HFCs); o Protocolo de Montreal teve meta de substituição industrial focada.\n- **Etapa 2:** Analisar a matriz dos combustíveis fósseis: carvão, petróleo e gás sustentam mais de 80% da energia e transportes do mundo; conter as emissões de CO2 exige substituir a infraestrutura energética global, gerando disputas geopolíticas e resistência de setores fósseis."
    },
    {
        "enunciado": "A acidificação dos oceanos decorrente da dissolução antropogênica de CO2 atmosférico compromete a base das cadeias alimentares pelágicas marinhas ao afetar organismos zooplanctônicos como os pterópodes (pequenos moluscos gastrópodes pelágicos conhecidos como 'borboletas-do-mar'). Esse impacto deve-se a:",
        "correta": "A dissolução química e o enfraquecimento de suas conchas transparentes delicadas de aragonita (CaCO3) provocados pela redução na disponibilidade de íons carbonato (CO3²⁻).",
        "distratores": [
            "A transformação compulsória de seus tentáculos em dentes carnívoros pontiagudos de tubarão.",
            "O congelamento imediato de sua massa celular em virtudede perda de calor para o ar ambiente.",
            "A incapacidade de realizar respiração celular aeróbica em virtude de excesso de sal marinho.",
            "A conversão de sua concha de calcário em placas grossas de chumbo que os fazem afundar."
        ],
        "res": "- **Etapa 1:** Analisar a vulnerabilidade da aragonita: os pterópodes utilizam aragonita, uma forma cristalina de CaCO3 altamente solúvel e suscetível à acidez aquática.\n- **Etapa 2:** Analisar a cadeia trófica pelágica: com o declínio de íons CO3²⁻ livres pela acidificação, as conchas dos pterópodes afinam, quebram ou dissolvem-se; como esses minúsculos moluscos constituem a base dietética de peixes como o salmão, bacalhau e de baleias de barbatana, o colapso do zooplâncton ameaça toda a pesca marinha mundial."
    },
    {
        "enunciado": "Um relatório consolidado do IPCC (Painel Intergovernamental sobre Mudanças Climáticas) conclui: 'O futuro da biosfera e das sociedades humanas não é um destino pré-determinado, mas uma escolha civilizatória imediata que exige descarbonização profunda, conservação integral de biomas e restauração de ecossistemas com justiça social antes do fechamento irreversível da janela climática de 1,5 °C'. Sob a ecologia e biologia da conservação modernas, essa diretriz é mandatória porque:",
        "correta": "O sistema Terra opera sob limites planetários interconectados, e ultrapassar os pontos de não retorno (tipping points) desencadeará colapsos ecossistêmicos em cascata que comprometerão as bases biológicas e climáticas da vida na Terra.",
        "distratores": [
            "A biosfera é um sistema termodinamicamente isolado que cria novos átomos de carbono a cada estação do ano.",
            "As mudanças climáticas atuais são fenômenos causados exclusivamente por erupções vulcânicas de basalto no fundo do mar.",
            "A tecnologia moderna de clonagem celular permite reconstruir todos os ecossistemas extintos sem necessidade de florestas vivas.",
            "As leis da termodinâmica deixam de atuar sobre as cadeias alimentares quando a temperatura global sobe três graus Celsius."
        ],
        "res": "- **Etapa 1:** Compreender os *tipping points* sistêmicos da Terra: o derretimento do manto de gelo da Groenlândia, a quebra da circulação termohalina do Atlântico e a savanização da Amazônia são pontos de virada interligados que, se cruzados, aceleram o aquecimento de forma autônoma e incontrolável.\n- **Etapa 2:** Fundamentar a sustentabilidade integrada: a conservação da biodiversidade, a transição para energias renováveis limpas e a restauração de ecossistemas com equidade socioeconômica são as únicas salvaguardas reais para preservar a integridade da biosfera e garantir a viabilidade das futuras gerações."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Impactos Ambientais Antropogênicos, Crise Climática Global e Conservação da Biodiversidade"')
    linhas.append('ebook_fonte: "em-bio-c60-obj1-impactos-ambientais-crise-climatica-sustentabilidade.md"')
    linhas.append('habilidades: "EM13CNT101, EM13CNT203, EM13CNT206, EM13CNT301, EM13CNT302, EM13CNT303"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Banco de Exercícios — Impactos Ambientais, Crise Climática e Conservação da Biodiversidade")
    linhas.append("")

    for idx, q in enumerate(raw_questoes, 1):
        if idx == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif idx == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif idx == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        if idx <= 20:
            dif = "basico"
        elif idx <= 40:
            dif = "intermediario"
        else:
            dif = "dificil"

        objeto = "Impactos Ambientais: Poluição, Crise Climática, Acidificação, Biomonitoramento e SNUC"
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: {dif} | objeto: {objeto} -->"
        linhas.append(tag)
        linhas.append(f"### Questão {idx:02d}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")

        target_letra = letras[(idx - 1) % 5]
        target_idx = letras.index(target_letra)

        opts = [None] * 5
        opts[target_idx] = q["correta"]

        d_idx = 0
        for i in range(5):
            if i != target_idx:
                opts[i] = q["distratores"][d_idx]
                d_idx += 1

        for i, opt in enumerate(opts):
            l = letras[i].lower()
            linhas.append(f"{l}) {opt}")

        linhas.append("")
        linhas.append(f"**Gabarito:** {target_letra}")
        if idx <= 40:
            linhas.append(f"**Resolução:** {q['res']}")
        else:
            linhas.append("**Resolução Detalhada:**")
            linhas.append(q["res"])
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("1. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("2. BEGON, Michael; TOWNSEND, Colin R.; HARPER, John L. *Ecologia: De Indivíduos a Ecossistemas*. 4. ed. Porto Alegre: Artmed, 2007.")
    linhas.append("3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("4. IPCC. *Climate Change 2023: Synthesis Report*. Genebra: IPCC, 2023.")
    linhas.append("5. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("6. ODUM, Eugene P.; BARRETT, Gary W. *Fundamentos de Ecologia*. 5. ed. São Paulo: Cengage Learning, 2011.")
    linhas.append("7. RICKLEFS, Robert E. *A Economia da Natureza*. 6. ed. Rio de Janeiro: Guanabara Koogan, 2010.")

    return "\n".join(linhas)

def auditar_qualidade():
    print("[INFO] Executando auditoria prévia de qualidade...")
    assert len(raw_questoes) == 60, f"Total de questões deve ser 60, mas obteve {len(raw_questoes)}"

    # Verificar comprimentos
    for i, q in enumerate(raw_questoes):
        num = i + 1
        if len(q["enunciado"]) > 500:
            print(f"[ALERTA] Enunciado Q{num} tem {len(q['enunciado'])} caracteres (> 500)!")
        if len(q["correta"]) > 250:
            print(f"[ALERTA] Correta Q{num} tem {len(q['correta'])} caracteres (> 250)!")
        for d in q["distratores"]:
            if len(d) > 250:
                print(f"[ALERTA] Distrator Q{num} tem {len(d)} caracteres (> 250)!")

        # Scaffolding em difíceis
        if num >= 41:
            if "- **Etapa 1:**" not in q["res"] or "- **Etapa 2:**" not in q["res"]:
                print(f"[FALHA] Q{num} difícil sem scaffolding de duas etapas!")

    # Verificar similaridade pairwise
    enunciados = [q["enunciado"] for q in raw_questoes]
    max_sim = 0
    par_max = ()
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            sim = difflib.SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (i + 1, j + 1)
    print(f"[INFO] Maior similaridade entre enunciados: {max_sim*100:.1f}% (Par Q{par_max[0]} vs Q{par_max[1]})")
    if max_sim > 0.60:
        print(f"[ALERTA] Similaridade pairwise de {max_sim*100:.1f}% excede 60%!")

def main():
    auditar_qualidade()

    conteudo_md = gerar_markdown()
    caminho_draft = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c60.md"
    caminho_final = r"content/medio/volume-unico/biologia/cap-60-impactos-ambientais-crise-climatica-sustentabilidade/ebooks/em-bio-c60-obj1-impactos-ambientais-crise-climatica-sustentabilidade-exercicios.md"

    with open(caminho_draft, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho temporário gerado em: {caminho_draft}")

    cmd = [
        sys.executable,
        r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py",
        caminho_draft,
        caminho_final
    ]

    print("[INFO] Executando validador_educamob.py...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("[ERRO STDERR]", res.stderr)

    if res.returncode == 0:
        print("[SUCESSO] Capítulo 60 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    main()

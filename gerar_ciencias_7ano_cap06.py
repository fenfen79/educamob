import os
import subprocess
import json
import re

def gerar_exercicios_cap06():
    basicas = [
        (
            "Em Ecologia, qual é a definição científica precisa para o termo 'bioma'?",
            [
                "Uma grande unidade biológica e geográfica em escala regional caracterizada por um tipo fisionômico homogêneo de vegetação clímax, moldado por um macroclima específico e abrigando fauna adaptada.",
                "O conjunto de animais carnívoros que habitam exclusivamente as ilhas oceânicas tropicais.",
                "Qualquer aquário artificial construído para a criação de peixes exóticos ornamentais.",
                "A área urbana pavimentada com asfalto onde operam indústrias pesadas de metalurgia.",
                "O estrato geológico subterrâneo formado exclusivamente por rochas ígneas e magma."
            ],
            "A",
            "Um bioma é um macroecossistema regional com tipo de vegetação e comunidades animais característicos, condicionados fundamentalmente pelo macroclima regional (temperatura, umidade e pluviosidade)."
        ),
        (
            "Quais são os seis grandes biomas continentais oficiais que compõem o território brasileiro de acordo com o IBGE e o Ministério do Meio Ambiente?",
            [
                "Amazônia, Cerrado, Mata Atlântica, Caatinga, Pampa e Pantanal.",
                "Tundra, Taiga, Deserto do Saara, Savana Africana, Estepes e Bosques.",
                "Mata de Cocais, Pradarias, Chapada Diamantina, Polo Sul, Manguezal e restinga.",
                "Floresta Boreal, Chaparral, Selva Negra, Estepe Russa, Selva e Bosque.",
                "Bioma Glacial, Bioma Vulcânico, Bioma Lacustre, Bioma Fluvial, Bioma Abissal e Bioma Costeiro."
            ],
            "A",
            "A classificação oficial do IBGE estabelece seis biomas continentais: Amazônia, Cerrado, Mata Atlântica, Caatinga, Pampa (Campos Sulinos) e Pantanal."
        ),
        (
            "Qual é o maior bioma brasileiro em extensão territorial, ocupando quase metade (cerca de 49%) de todo o território continental do país?",
            [
                "Amazônia.",
                "Cerrado.",
                "Caatinga.",
                "Mata Atlântica.",
                "Pantanal."
            ],
            "A",
            "A Amazônia é o maior bioma do Brasil, abrangendo cerca de 4,2 milhões de km² no país (49% do território nacional), além de estender-se por outros oito países sul-americanos."
        ),
        (
            "Qual é o segundo maior bioma da América do Sul e do Brasil, conhecido como a 'savana brasileira' e famoso por suas árvores de casca grossa e troncos retorcidos?",
            [
                "Cerrado.",
                "Pampa.",
                "Caatinga.",
                "Mata Atlântica.",
                "Pantanal."
            ],
            "A",
            "O Cerrado ocupa mais de 2 milhões de km² (cerca de 24% do Brasil), constituindo a savana de maior biodiversidade do planeta Terra."
        ),
        (
            "Qual bioma brasileiro é considerado o único exclusivamente nacional, isto é, cujo patrimônio genético e geográfico não se estende para nenhum outro país vizinho?",
            [
                "Caatinga.",
                "Amazônia.",
                "Pantanal.",
                "Pampa.",
                "Mata Atlântica."
            ],
            "A",
            "A Caatinga é um bioma 100% brasileiro, localizado predominantemente no semiárido da Região Nordeste e no norte de Minas Gerais."
        ),
        (
            "O que caracteriza fundamentalmente o regime de cheias e a dinâmica ecológica do bioma Pantanal?",
            [
                "O pulso sazonal de inundação que alaga periodicamente imensas planícies contínuas de água doce na bacia do rio Paraguai.",
                "A presença perene de geleiras de alta montanha que derretem no verão.",
                "A ausência total de rios de água doce em toda a sua área de extensão.",
                "A ocorrência de furacões oceânicos de categoria 5 durante todo o ano.",
                "O clima desértico hiperárido com precipitação pluviométrica menor que 50 mm por ano."
            ],
            "A",
            "O Pantanal é a maior planície inundável contínua do mundo; seu ciclo biológico é regido pelo pulso hidrológico anual de cheias e vazantes dos tributários do rio Paraguai."
        ),
        (
            "Qual bioma brasileiro situa-se no extremo Sul do país (no estado do Rio Grande do Sul), apresentando vegetação campestre de gramíneas contínuas e relevo suave de coxilhas?",
            [
                "Pampa (Campos Sulinos).",
                "Caatinga.",
                "Cerrado.",
                "Amazônia.",
                "Pantanal."
            ],
            "A",
            "O Pampa, exclusivo do Rio Grande do Sul no território brasileiro, caracteriza-se por extensas formações herbáceas e gramíneas campestres sobre colinas suaves (coxilhas)."
        ),
        (
            "Qual bioma pluvial costeiro cobria originalmente grande parte do litoral brasileiro de norte a sul e abriga hoje mais de 70% da população urbana do país, restando menos de 12% de sua cobertura florestal primitiva?",
            [
                "Mata Atlântica.",
                "Caatinga.",
                "Cerrado.",
                "Pampa.",
                "Pantanal."
            ],
            "A",
            "A Mata Atlântica é um dos biomas mais devastados e um dos hotspots globais mais urgentes de conservação, abrigando a maior parte das metrópoles brasileiras em seu domínio original."
        ),
        (
            "Em relação aos fatores abióticos, quais são os componentes físico-químicos fundamentais que condicionam a sobrevivência das comunidades em um ecossistema?",
            [
                "Luz solar, temperatura, água (umidade e chuvas), características do solo e composição dos gases atmosféricos.",
                "Bactérias, fungos, protozoários, helmintos e vírus.",
                "Mamíferos, aves, répteis, anfíbios e peixes teleósteos.",
                "Cadeias alimentares, teias tróficas e pirâmides ecológicas de biomassa.",
                "Espécies pioneiras, comunidades serais e espécies clímax."
            ],
            "A",
            "Fatores abióticos são os elementos não vivos do ambiente físico e químico (radiação solar, temperatura, precipitação hídrica, nutrientes do solo, pH e gases)."
        ),
        (
            "Na floresta amazônica de terra firme, a maior parte dos nutrientes minerais que sustentam a exuberância das árvores não provém de um solo naturalmente rico, mas sim de qual processo biológico?",
            [
                "Da rápida reciclagem da serapilheira (camada de folhas, frutos e galhos mortos decomposta velozmente por fungos e bactérias no solo quente e úmido).",
                "Da absorção contínua de água subterrânea salgada proveniente do mar.",
                "Da queima espontânea de turfa fóssil que aquece as raízes das plantas.",
                "Da fertilização artificial realizada por agricultores em toda a bacia hidrográfica.",
                "Da desintegração de rochas basálticas vulcânicas recém-expelidas."
            ],
            "A",
            "Os solos amazônicos de terra firme são em geral lixiviados, ácidos e pobres em nutrientes; a exuberância da floresta baseia-se na ciclagem fechada e rápida de nutrientes da serapilheira mediada por micorrizas."
        ),
        (
            "Qual adaptação morfológica típica permite às plantas da Caatinga (como os cactos mandacaru e xiquexique) sobreviverem a longos períodos de seca severa no semiárido?",
            [
                "Folhas modificadas em espinhos (reduzindo a transpiração) e caules suculentos capazes de armazenar grandes volumes de água.",
                "Folhas gigantescas com centenas de estômatos permanentemente abertos de dia.",
                "Ausência total de raízes ou vasos condutores de seiva xilemática.",
                "Produção contínua de flores aquáticas flutuantes sobre a areia pedregosa.",
                "Cascas finíssimas e transparentes que evaporam a seiva bruta ao meio-dia."
            ],
            "A",
            "As xerófitas da Caatinga possuem folhas reduzidas a espinhos (para minimizar a perda de água por transpiração), fotossíntese caulinar, cutícula cerosa espessa e tecidos parenquimáticos aquíferos de reserva."
        ),
        (
            "Por qual razão ecológica o Cerrado brasileiro é frequentemente qualificado por cientistas como 'a floresta de cabeça para baixo' ou 'floresta invertida'?",
            [
                "Porque a maioria de suas árvores e arbustos possui um sistema radicular subterrâneo gigantesco e profundo, que acumula muito mais biomassa no subsolo do que nas copas aparentes.",
                "Porque as plantas do Cerrado crescem com as folhas enterradas e as raízes expostas ao ar.",
                "Porque as árvores do Cerrado crescem penduradas no teto de cavernas de calcário.",
                "Porque o Cerrado foi plantado de ponta-cabeça durante obras de reflorestamento militar.",
                "Porque o fogo natural faz as sementes germinarem em direção à estratosfera."
            ],
            "A",
            "As árvores do Cerrado desenvolveram raízes axiais profundas (que chegam a 15 a 20 metros para alcançar o lençol freático na estiagem) e xilopódios subterrâneos de reserva de água e nutrientes."
        ),
        (
            "Qual o papel ecológico do fogo periódico natural (produzido por descargas elétricas de raios no início das chuvas) na manutenção da estrutura da vegetação do Cerrado?",
            [
                "Atua como fator de seleção evolutiva que quebra a dormência de sementes, estimula a floração de gramíneas e recicla minerais retidos na palha seca.",
                "Destrói 100% da biodiversidade do bioma transformando o solo em lava basáltica.",
                "Impede o nascimento de qualquer espécie vegetal nativa por mais de 50 anos.",
                "Resfria o subsolo até o ponto de congelamento da água subterrânea.",
                "Provoca mutações genéticas artificiais que tornam as árvores carnívoras."
            ],
            "A",
            "O fogo natural de baixa intensidade no Cerrado é um fator abiótico evolutivo: plantas têm casca corticosa isolante, gemas protegidas e sementes que quebram a dormência com o calor."
        ),
        (
            "O que são os ecossistemas associados de 'manguezais' presentes ao longo da costa da Mata Atlântica e qual a sua importância biológica?",
            [
                "Zonas úmidas de transição entre o rio e o mar com solo lodoso salobro e vegetação halófita especializada, atuando como berçários naturais vitais para peixes, crustáceos e aves costeiras.",
                "Grandes plantações de soja transgênica cultivadas sobre a areia das praias oceânicas.",
                "Florestas secas de cactos gigantescas formadas no alto de serras de granito.",
                "Canais de drenagem artificial de esgoto doméstico sem nenhuma forma de vida nativa.",
                "Campos de dunas estéreis onde a água do mar ferve com o calor das marés."
            ],
            "A",
            "Os manguezais são ecótonos costeiros de riquíssima produtividade biológica; raízes-escoras e pneumatóforos fixam os sedimentos e fornecem abrigo e alimento para a reprodução de inúmeras espécies marinhas."
        ),
        (
            "Qual árvore símbolo da Mata Atlântica de regiões serranas de clima subtropical frio (especialmente na Região Sul do Brasil) caracteriza a chamada Floresta de Araucárias?",
            [
                "O pinheiro-do-paraná (Araucaria angustifolia).",
                "A seringueira amazônica (Hevea brasiliensis).",
                "O pau-brasil de folhas finas (Paubrasilia echinata).",
                "O mandacaru gigante do semiárido (Cereus jamacaru).",
                "O juazeiro sempre-verde (Sarcomphalus joazeiro)."
            ],
            "A",
            "A *Araucaria angustifolia* é a conífera nativa que domina a Floresta Ombrófila Mista (Mata de Araucárias), produzindo o pinhão, alimento crucial para gralhas-azuis, roedores e populações humanas."
        ),
        (
            "O que significa dizer que uma espécie biológica é 'endêmica' de determinado bioma?",
            [
                "Significa que ela ocorre naturalmente de forma exclusiva naquela região geográfica específica, não existindo espontaneamente em nenhum outro lugar do planeta.",
                "Significa que a espécie é uma praga invasora introduzida recentemente de outro continente.",
                "Significa que a espécie só sobrevive se for alimentada diariamente em zoológicos urbanos.",
                "Significa que a espécie perdeu a capacidade reprodutiva e está extinta na natureza.",
                "Significa que o animal é domesticado exclusivamente para consumo pecuário de corte."
            ],
            "A",
            "Endemismo é a condição biológica de distribuição geográfica restrita: uma espécie endêmica da Mata Atlântica só existe naquele bioma, tornando sua conservação insubstituível mundialmente."
        ),
        (
            "Qual é o animal felino topo de cadeia, considerado o maior carnívoro terrestre das Américas e espécie guarda-chuva presente na Amazônia e no Pantanal?",
            [
                "A onça-pintada (Panthera onca).",
                "O leão-africano (Panthera leo).",
                "O tigre-de-bengala (Panthera tigris).",
                "O leopardo-das-neves (Panthera uncia).",
                "A chita ou guepardo veloz (Acinonyx jubatus)."
            ],
            "A",
            "A onça-pintada (*Panthera onca*) é o maior felino do continente americano, desempenhando papel crucial de predador de topo no controle de herbívoros e mesopredadores na Amazônia e no Pantanal."
        ),
        (
            "Como se denomina o fenômeno hidrológico no qual a imensa massa de vapor d'água transpirada pelas árvores da Floresta Amazônica é transportada pelos ventos para as regiões Centro-Oeste, Sudeste e Sul do Brasil?",
            [
                "Rios voadores (ou correntes aéreas de umidade atmosférica).",
                "Frentes frias antárticas polares marítimas.",
                "Ciclones extratropicais de baixa pressão oceânica.",
                "Trombas d'água fluviais de alta velocidade.",
                "Monções desérticas de ventos secos do Saara."
            ],
            "A",
            "Os 'rios voadores' são gigantescos fluxos aéreos de vapor alimentados pela evapotranspiração da floresta equatorial, canalizados pela Cordilheira dos Andes para irrigar as lavouras do Centro-Sul do Brasil."
        ),
        (
            "No bioma Pampa, qual atividade econômica tradicional desenvolvida desde o período colonial convive historicamente com a conservação dos campos nativos, desde que praticada com carga animal adequada?",
            [
                "A pecuária extensiva de corte e o pastoreio tradicional em campos naturais.",
                "O cultivo intensivo de cana-de-açúcar para produção de melaço pesado.",
                "A mineração de urânio enriquecido por lixiviação ácida a céu aberto.",
                "O desmatamento total de florestas de mogno para fabricação de móveis.",
                "A construção de represas hidrelétricas a cada dez metros de rio."
            ],
            "A",
            "A pecuária pastoril sobre campos nativos bem manejados integra a cultura gaúcha e pode conservar a fisionomia do Pampa, desde que evite o sobrepastoreio e a invasão por monoculturas de soja."
        ),
        (
            "Qual o principal fator de ameaça à biodiversidade do bioma Cerrado decorrente da rápida expansão da fronteira agrícola moderna nas últimas décadas?",
            [
                "A conversão maciça de vegetação nativa em monoculturas de grãos (soja e milho) e pastagens plantadas com capim africano, fragmentando habitats e rebaixando o lençol freático.",
                "O congelamento perene das nascentes dos rios por invernos polares árticos.",
                "A invasão de florestas de coníferas densas que cobrem toda a savana com neve.",
                "O aumento excessivo da população de onças-pintadas que consomem as lavouras.",
                "A submersão de 100% do planalto central pelas águas do oceano Atlântico."
            ],
            "A",
            "O desmatamento acelerado no Cerrado (especialmente na região do Matopiba) destrói habitats nativos, ameaça a recarga de bacias hidrográficas vitais e expõe solos suscetíveis à erosão hídrica."
        )
    ]

    intermediarias = [
        (
            "Em relação à estratificação vertical da vegetação na Floresta Amazônica, como se diferenciam as três matas florestais clássicas: mata de terra firme, mata de várzea e mata de igapó?",
            [
                "A terra firme nunca inunda e tem as árvores mais altas; a várzea sofre inundações periódicas nas cheias dos rios de água branca; o igapó permanece permanentemente inundado por águas escuras ou claras.",
                "A terra firme fica submersa o ano todo; a várzea fica no alto de montanhas rochosas; o igapó é composto exclusivamente por cactos espinhosos.",
                "A mata de igapó não possui água nem árvores; a várzea é formada por dunas de areia; a terra firme só contém musgos e líquens.",
                "Todas as três matas sofrem secas absolutas de mais de dez anos sem nenhuma gota de chuva.",
                "A várzea congela no inverno formando pistas de gelo natural na bacia amazônica."
            ],
            "A",
            "Terra firme ocupa platôs elevados livres de cheias; várzea inunda sazonalmente recebendo sedimentos férteis; igapó ocupa margens de rios de águas ácidas (como o rio Negro), ficando permanentemente alagado."
        ),
        (
            "O Cerrado abriga as nascentes das três maiores bacias hidrográficas da América do Sul (Amazônica/Tocantins-Araguaia, São Francisco e Platina/Paraná). Por qual característica hidrogeológica o bioma é denominado cientificamente a 'caixa-d'água do Brasil'?",
            [
                "Seus solos profundos e porosos (latossolos) associados às raízes profundas da vegetação nativa atuam como uma gigantesca esponja que absorve as chuvas de verão e recarrega aquíferos (como Guarani e Urucuia).",
                "O Cerrado armazena água exclusivamente em caixas-d'água de concreto construídas nas cidades.",
                "As árvores do Cerrado retêm toda a água em seus troncos sem liberar nenhuma gota para as nascentes.",
                "O solo do Cerrado é impermeável como rocha maciça forçando as chuvas a escorrerem para o mar.",
                "O bioma recebe chuva contínua 365 dias por ano sem nenhum período de estiagem sazonal."
            ],
            "A",
            "A vegetação do Cerrado funciona como coletor hídrico: solos arenosos/argilosos profundos filtram a água das chuvas, alimentando lençóis freáticos que mantêm o fluxo perene de rios cruciais mesmo durante os meses de seca."
        ),
        (
            "Na Caatinga, a maioria das espécies vegetais arbóreas e arbustivas é classificada ecologicamente como 'caducifólia' (ou decídua). Qual é a vantagem adaptativa dessa perda em massa das folhas no início da estação seca?",
            [
                "Reduz drasticamente a área superficial de evapotranspiração, diminuindo a perda de água estomática para o ar quente e seco e evitando a desidratação letal dos tecidos durante a estiagem prolongada.",
                "Permite que o tronco das árvores absorva oxigênio por osmose inversa do solo seco.",
                "Atrai insetos polinizadores que se alimentam exclusivamente de galhos cinzentos nus.",
                "Aquece o interior do caule a temperaturas superiores a 80°C para matar bactérias.",
                "Transforma a seiva elaborada em seiva bruta sem consumo de energia química."
            ],
            "A",
            "A caducifólia é uma resposta adaptativa xerofítica: ao perder as folhas no início da seca, a planta cessa a transpiração foliar e entra em dormência fisiológica, rebrotando vigorosa após as primeiras chuvas."
        ),
        (
            "Em relação à Mata Atlântica e ao Cerrado, ambos são classificados internacionalmente pela organização Conservation International como 'Hotspots Globais de Biodiversidade'. Quais são os dois critérios científicos obrigatórios para essa designação?",
            [
                "Abrigarem no mínimo 1.500 espécies de plantas vasculares endêmicas e terem perdido mais de 70% de sua cobertura vegetal nativa original.",
                "Possuírem temperaturas médias superiores a 40°C durante todo o ano e ausência de animais mamíferos.",
                "Serem compostos exclusivamente por desertos de dunas ativas de quartzo puro sem água.",
                "Não possuírem nenhuma espécie animal ameaçada de extinção em listas internacionais.",
                "Apresentarem menos de 10 espécies de árvores por quilômetro quadrado de floresta nativa."
            ],
            "A",
            "Para ser um Hotspot global de conservação, o bioma precisa satisfazer dois critérios rigorosos: alta riqueza biológica e endemismo extraordinário (> 1.500 espécies endêmicas) e ameaça extrema (> 70% de degradação)."
        ),
        (
            "Em um estudo de ciclagem de nutrientes em uma floresta tropical primária na Amazônia, como se explica o fato de que a remoção total da vegetação nativa por queimadas ou corte raso para pastagem transforma o solo fértil em poucos anos em um terreno compactado e infértil?",
            [
                "Com a supressão da floresta, cessa o aporte contínuo de matéria orgânica da serapilheira e as chuvas torrenciais lavam os nutrientes solúveis por lixiviação profunda e erosão superficial.",
                "As cinzas das queimadas esterilizam os átomos de silício transformando a areia em chumbo.",
                "O sol equatorial queima as rochas subterrâneas liberando ácido clorídrico no subsolo.",
                "Os cupins comem todos os minerais de ferro do solo tornando-o quebradiço e oco.",
                "A água da chuva amazônica é naturalmente ácida como vinagre e dissolve as raízes do capim."
            ],
            "A",
            "Na Amazônia, os nutrientes estão na biomassa viva e na serapilheira, e não no solo mineral profundo. O desmatamento rompe a ciclagem fechada: as chuvas lixiviam os cátions e o sol tropical calcina a matéria orgânica residual."
        ),
        (
            "No bioma Pantanal, qual a consequência ecológica das grandes estiagens agravadas pelas mudanças climáticas e incêndios de turfa subterrânea que atingiram o bioma em anos recentes?",
            [
                "A destruição de refúgios úmidos isolados ('cordilheiras' e 'capões'), carbonização de répteis, anfíbios e pequenos mamíferos incapazes de fugir do fogo rasteiro e perda de solo turfoso.",
                "A transformação permanente do Pantanal em uma calota de gelo subpolar inabitável.",
                "A extinção definitiva de todos os mosquitos e vetores de doenças tropicais no bioma.",
                "O aumento da profundidade média das lagoas para mais de 500 metros de profundidade.",
                "A multiplicação espontânea de florestas de coníferas em toda a bacia pantaneira."
            ],
            "A",
            "Incêndios catastróficos em solo ressecado queimam a matéria orgânica de turfa no subsolo por semanas; a destruição de capões e cordilheiras elimina os poucos refúgios de terra seca de fauna durante os pulsos."
        ),
        (
            "Qual o papel ecológico das árvores conhecidas como 'halófitas' nos ecossistemas de manguezal (como o mangue-vermelho, Rhizophora mangle)?",
            [
                "Possuem glândulas de excreção de sal nas folhas e raízes respiratórias (pneumatóforos ou raízes-escoras) adaptadas para fixar o vegetal no lodo instável e capturar oxigênio em solo anóxico saturado de água salobra.",
                "Absorvem sal da água para produzir cristais de cloreto de sódio que vendem aos pescadores.",
                "Transformam água salgada em petróleo refinado que escapa pelas nervuras das folhas.",
                "Bloqueiam a entrada de luz solar no mar para impedir a fotossíntese do fitoplâncton costeiro.",
                "Produzem toxinas venenosas para impedir a aproximação de caranguejos e peixes juvenis."
            ],
            "A",
            "Plantas halófitas de mangue toleram alta salinidade (ultrafiltração ou excreção foliar de $NaCl$) e solo anóxico (raízes aéreas com lenticelas respiratórias que transportam oxigênio para os tecidos submersos)."
        ),
        (
            "Em relação ao bioma Pampa, a introdução descontrolada de gramíneas exóticas invasoras africanas (como o capim-annoni, Eragrostis plana) tem provocado qual desequilíbrio florístico e pecuário?",
            [
                "A gramínea invasora forma touceiras duras de baixíssimo teor nutritivo que o gado rejeita, eliminando por competição as espécies nativas forrageiras e degradando as pastagens campestres naturais.",
                "O capim exótico atrai ursos polares que atacam os rebanhos de ovelhas gaúchas.",
                "A planta exótica congela o solo durante a primavera impedindo o nascimento de trigo.",
                "O capim-annoni transforma todo o solo do Pampa em areia movediça de alta profundidade.",
                "A espécie invasora multiplica a produção de carne e leite sem nenhuma desvantagem ecológica."
            ],
            "A",
            "O capim-annoni é uma espécie invasora agressiva: possui folhas duras ricas em sílica que desgastam a dentição bovina, não tem predadores nativos e forma monoculturas que suprimem a flora nativa do Pampa."
        ),
        (
            "Qual é o impacto ecológico do fenômeno climático global El Niño sobre o regime de chuvas e o risco de incêndios florestais na Amazônia e no semiárido da Caatinga?",
            [
                "Provoca redução acentuada da precipitação pluviométrica (secas severas) no norte da Amazônia e no Nordeste brasileiro, aumentando dramaticamente a inflamabilidade da vegetação e o risco de incêndios.",
                "Causa nevascas históricas com congelamento de todos os rios amazônicos e nordestinos.",
                "Aumenta as chuvas torrenciais na Caatinga transformando o sertão em floresta equatorial perene.",
                "Paralisa a fotossíntese de todas as árvores por reflexão da radiação infravermelha.",
                "Não provoca nenhuma alteração no clima ou na pluviosidade de nenhum estado do Brasil."
            ],
            "A",
            "O El Niño altera a circulação atmosférica de Walker, gerando anomalias de subsidência de ar seco sobre o Norte e Nordeste do Brasil, deflagrando estiagens prolongadas e vulnerabilidade ao fogo florestal."
        ),
        (
            "Em ecossistemas aquáticos fluviais da Bacia Amazônica, por que os chamados 'rios de água preta' (como o rio Negro) apresentam água escura com tonalidade de chá e baixíssima biomassa de mosquitos e macrófitas aquáticas?",
            [
                "Suas águas drenam solos arenosos (espodossolos) e carregam imensas concentrações de compostos orgânicos dissolvidos (ácidos húmicos e fúlvicos) da decomposição incompleta de folhas, tornando o pH ácido (< 4,5).",
                "Suas águas são contaminadas por derramamentos contínuos de óleo diesel de plataformas marinhas.",
                "As águas são tingidas com corantes químicos sintéticos despejados por indústrias farmacêuticas.",
                "O rio corre sobre minas subterrâneas de carvão mineral puro que tingem a água de preto.",
                "A água preta é provocada pela ausência total de luz solar em toda a bacia do rio Negro."
            ],
            "A",
            "Rios de águas pretas drenam florestas de campinarana sobre areias brancas; os compostos fenólicos e ácidos húmicos liberados pela serapilheira acidificam a água ($pH \\sim 4$), inibindo larvas e peixes herbívoros."
        ),
        (
            "O que caracteriza a interação ecológica mutualística entre as micorrizas (fungos do solo) e as raízes das árvores nativas em florestas tropicais e no Cerrado?",
            [
                "As hifas fúngicas expandem em centenas de vezes a área de absorção de água e fósforo das raízes da planta, recebendo em troca compostos carboidratos energéticos produzidos na fotossíntese foliar.",
                "Os fungos alimentam-se das células da planta até provocar a necrose letal do vegetal.",
                "As árvores absorvem o fungo para produzir sementes carnívoras de alta dispersão.",
                "A interação não traz benefício nem prejuízo para nenhum dos dois organismos participantes.",
                "Os fungos utilizam a seiva das árvores exclusivamente para produzir luz bioluminescente na floresta."
            ],
            "A",
            "A associação micorrízica é um mutualismo vital: as hifas aumentam a absorção de nutrientes de baixa mobilidade no solo (como fósforo solúvel) e a planta fornece fotoassimilados para a biomassa fúngica."
        ),
        (
            "No Cerrado, como a morfologia retorcida dos troncos e galhos e a presença de súber espesso (cortiça) nas árvores se relacionam com os fatores edáficos e o fogo periódico?",
            [
                "A casca suberosa grossa atua como isolante térmico que protege os tecidos vasculares vivos do fogo rápido, e as formas retorcidas decorrem da queima periódica de gemas apicais e da toxicidade de alumínio no solo.",
                "Os troncos retorcidos são moldados manualmente por povos indígenas durante as cheias.",
                "A casca grossa serve exclusivamente para acumular gelo durante o inverno subpolar.",
                "A cortiça impede que o tronco absorva oxigênio para evitar a respiração vegetal.",
                "O retorcimento das árvores é provocado por tempestades diárias de tornados de poeira."
            ],
            "A",
            "A casca corticosa é um isolante térmico eficiente contra o calor das queimadas rápidas de capim; o hábito tortuoso resulta da necrose de gemas apicais por fogo e do nanismo induzido por solos ácidos e alumínicos."
        ),
        (
            "Qual a função ecológica primordial das chamadas 'espécies pioneiras' na sucessão ecológica primária ou secundária em clareiras degradadas da Mata Atlântica?",
            [
                "São espécies de crescimento rápido e tolerantes ao sol direto (como embaúbas e gramíneas) que cobrem o solo exposto, retêm a umidade e criam sombreamento favorável para o estabelecimento de espécies tardias.",
                "São predadores carnívoros que caçam todos os animais herbívoros da clareira.",
                "São árvores de madeira dura de crescimento ultralento que vivem mais de mil anos sem produzir sementes.",
                "São fungos parasitas que esterilizam o solo impedindo o crescimento de qualquer planta.",
                "São plantas que congelam a clareira para evitar que sementes invasoras germinem no calor."
            ],
            "A",
            "Pioneiras (como *Cecropia*, embaúbas) colonizam áreas abertas, crescem rapidamente sob sol pleno, produzem sementes consumidas por morcegos e aves e melhoram o microclima do solo para espécies secundárias e clímax."
        ),
        (
            "Em relação ao bioma Caatinga, qual é a importância ecológica das matas ciliares e dos rios intermitentes (ou sazonais) que secam completamente durante a maior parte do ano?",
            [
                "As matas ciliares retêm umidade nas margens de aluvião permitindo que sementes e animais sobrevivam à estiagem, e o leito seco dos rios funciona como corredores ecológicos de deslocamento de fauna terrestre.",
                "Rios que secam não possuem nenhuma importância ecológica e devem ser cimentados para virar pistas.",
                "Os rios secos provocam a esterilização definitiva de todos os solos agrícolas nordestinos.",
                "A água dos rios intermitentes é evaporada por calor vulcânico das placas tectônicas.",
                "As matas ciliares da Caatinga impedem que a chuva volte a cair durante os ciclos de primavera."
            ],
            "A",
            "Mesmo secos na superfície, rios intermitentes mantêm lençol freático subsuperficial acessível por raízes de juazeiros e poços aluviais, funcionando como oásis de sobrevivência e dispersão no semiárido."
        ),
        (
            "Qual o papel ecológico da dispersão zoocórica de sementes por aves (como tucanos e jacutingas) e primatas na regeneração contínua da diversidade de árvores na Mata Atlântica?",
            [
                "Consomem frutos carnosos e defecam as sementes intactas a centenas de metros da planta-mãe, quebrando a dormência mecânica/química e colonizando novas áreas longe da competição direta e patógenos.",
                "Destroem as sementes na digestão estomacal impedindo a germinação de novas plantas.",
                "Armazenam as sementes em cavernas escuras onde nenhuma árvore consegue germinar.",
                "Polinizam as raízes das árvores através da escavação de túneis subterrâneos.",
                "Transformam sementes vegetais em ovos de pássaros por recombinação genética."
            ],
            "A",
            "A zoocoria responde por mais de 80% da dispersão de árvores na Mata Atlântica; frugívoros transportam propágulos com alta taxa de germinação para clareiras distantes, garantindo fluxo gênico e sucessão vegetal."
        ),
        (
            "Em uma análise biogeográfica do Pantanal, por que esse bioma é considerado um extraordinário 'mosaico ecológico' ou ecótono de grande escala na América do Sul?",
            [
                "Porque recebe influências florísticas e faunísticas diretas dos três grandes biomas vizinhos (Amazônia ao norte, Cerrado a leste e Chaco boliviano/paraguaio a oeste), combinando elementos de todos eles.",
                "Porque o Pantanal é formado exclusivamente por fragmentos de desertos da Austrália e da África.",
                "Porque sua vegetação foi clonada em laboratório e plantada por satélites espaciais.",
                "Porque o bioma é cercado por montanhas de neve perpétua que impedem a entrada de animais tropicais.",
                "Porque a água das lagoas é salgada e possui corais marinhos calcários fósseis vivos."
            ],
            "A",
            "O Pantanal é um complexo biogeográfico de confluência: não possui muitas espécies vegetais estritamente endêmicas, mas reúne uma rica mescla de espécies do Cerrado, Amazônia e Chaco adaptadas ao pulso d'água."
        ),
        (
            "Como a prática agrícola da queima intencional de pastagens e florestas no período de seca afeta as propriedades físicas, biológicas e químicas dos solos dos biomas brasileiros?",
            [
                "Extermina a microfauna e fungos decompositores da camada fértil superficial, consome a matéria orgânica e expõe o solo à compactação e erosão laminar severa pelas primeiras chuvas torrenciais.",
                "Aumenta a umidade do solo em dez vezes transformando areia seca em barro fértil permanente.",
                "Elimina para sempre a necessidade de adubação química em lavouras de arroz e feijão.",
                "Multiplica as minhocas e bactérias fixadoras de nitrogênio através da incineração direta.",
                "Torna o solo imune à erosão hídrica e ao escorrimento superficial de enxurradas."
            ],
            "A",
            "O fogo artificial destrói o banco de sementes, mineraliza a matéria orgânica que seria incorporada lentamente, calcina coloides do solo e expõe a superfície à erosão hídrica e eólica intensa."
        ),
        (
            "Qual é o impacto ecológico da construção de grandes barragens hidrelétricas nos rios da Bacia Amazônica sobre as espécies de peixes migradores de piracema (como o dourado, o jaú e o tambaqui)?",
            [
                "Interrompe a conectividade longitudinal do rio, bloqueando as rotas de migração reprodutiva rio acima e transformando trechos lóticos (águas correntes ricas em oxigênio) em reservatórios lênticos estagnados.",
                "Facilita a subida dos peixes permitindo que voem por cima dos vertedouros de concreto.",
                "Aumenta a velocidade da correnteza favorecendo a reprodução de peixes de corredeira.",
                "Transforma os peixes de água doce em peixes marinhos capazes de viver em oceanos salgados.",
                "Não gera nenhum impacto, pois peixes migradores desovam exclusivamente em lagoas secas."
            ],
            "A",
            "Barragens fragmentam a bacia: peixes reofílicos de piracema não conseguem subir as corredeiras para desovar nas cabeceiras e os alevinos e ovos não sobrevivem no ambiente lêntico e estratificado do lago."
        ),
        (
            "O que caracteriza o processo ecológico e geomorfológico denominado 'arenização' que ameaça parcelas do bioma Pampa no sudoeste do Rio Grande do Sul?",
            [
                "O retrabalhamento eólico e hídrico de solos arenosos frágeis e pouco consolidados (formação Botucatu/Guará), onde a perda da cobertura vegetal nativa por sobrepastoreio expõe extensos bancos de areia móvel.",
                "A transformação do solo fértil em montanhas rochosas de mármore e granito puro.",
                "O alagamento permanente de campos por água do mar oceânico com salinidade de 35 g/L.",
                "A invasão de florestas equatoriais superúmidas com mais de 3.000 mm de chuva anual.",
                "A queima de areia por erupções vulcânicas recentes nas serras de Porto Alegre."
            ],
            "A",
            "Arenização é um processo natural sobre solos areníticos frágeis acelerado pela ação antrópica (sobrepastoreio e monoculturas): sem raízes de gramíneas para segurar o solo, o vento e as chuvas criam areais estéreis."
        ),
        (
            "Por qual razão ecológica a criação de Unidades de Conservação de Proteção Integral (como Parques Nacionais e Reservas Biológicas) articuladas por meio de 'corredores ecológicos' é a estratégia mais eficaz para preservar grandes carnívoros?",
            [
                "Permite o fluxo gênico e o trânsito seguro de indivíduos entre manchas florestais fragmentadas, evitando a endogamia genética e garantindo território suficiente para populações viáveis de predadores de topo.",
                "Obriga os animais silvestres a viverem em jaulas de metal dentro dos limites de uma única cidade.",
                "Elimina a necessidade de florestas nativas, pois os animais passam a habitar pastagens de soja.",
                "Impede que qualquer espécie de ave migratória cruze as fronteiras entre os estados do Brasil.",
                "Garante que os animais silvestres dependam exclusivamente de ração industrial fornecida pelo governo."
            ],
            "A",
            "Populações isoladas em ilhas florestais sofrem com perda de variabilidade genética por cruzamento consanguíneo e caça; corredores conectam fragmentos, viabilizando territórios amplos e dispersão reprodutiva."
        )
    ]

    dificeis = [
        (
            "Em uma parcela florestal de terra firme de $1{,}0 \\text{ hectare}$ ($10.000 \\text{ m}^2$) na Amazônia Central, a produção anual contínua de serapilheira (folhas, frutos e galhos mortos caídos) é de $M_{\\text{ser}} = 10{,}0 \\text{ toneladas de biomassa seca por ano}$. A biomassa de serapilheira acumula uma concentração de fósforo de $0{,}050\\%$ ($0{,}50 \\text{ g de fósforo por kg de matéria seca}$). Graças à simbiose das raízes com fungos micorrízicos arbusculares, a floresta retém e recicla $92\\%$ desse fósforo mineral liberado pela decomposição rápida, evitando perdas por lixiviação profunda para o lençol freático. Calcule a massa total de fósforo mineral contida na serapilheira anual desse hectare e a quantidade efetivamente reabsorvida e reincorporada pelas raízes da vegetação nativa em quilogramas de fósforo por ano:",
            [
                "Massa total de 5,0 kg de fósforo por hectare/ano e Reabsorção eficiente de 4,60 kg de fósforo por ano pelas micorrizas.",
                "Massa total de 50,0 kg e Reabsorção de 10,0 kg por ano.",
                "Massa total de 1,0 kg e Reabsorção de 0,50 kg por ano.",
                "Massa total de 100,0 kg e Reabsorção de 92,0 kg por ano.",
                "Massa total de 0,50 kg e Reabsorção de 0,05 kg por ano."
            ],
            "A",
            r"**Etapa 1: Cálculo da massa total de fósforo depositada na serapilheira anual.**" + "\n" + r"Massa de serapilheira seca anual por hectare: $M = 10{,}0 \text{ toneladas} = 10.000 \text{ kg/ha/ano}$." + "\n" + r"Concentração mássica de fósforo: $0{,}050\% = 0{,}00050 \text{ kg P/kg serapilheira}$ (ou $0{,}50 \text{ g/kg}$)." + "\n" + r"Massa total de fósforo que retorna ao solo da floresta a cada ano:" + "\n" + r"$$M_{\text{fósforo}} = 10.000 \text{ kg} \times 0{,}00050 = 5{,}0 \text{ kg de fósforo por hectare/ano}$$",
            r"**Etapa 2: Determinação da taxa de reciclagem e retenção biológica pelas micorrizas.**" + "\n" + r"Com eficiência de captura e absorção radicular/micorrízica de $92\%$ ($0{,}92$):" + "\n" + r"$$M_{\text{reabsorvida}} = 5{,}0 \text{ kg} \times 0{,}92 = 4{,}60 \text{ kg de fósforo reincorporados à biomassa viva por ano}$$" + "\n" + r"Apenas $0{,}40 \text{ kg P/ha}$ ($8\%$) é perdido por lixiviação para os igarapés, evidenciando como a teia biológica de micorrizas atua como um filtro biológico de altíssima fidelidade que impede o empobrecimento químico da floresta em solos naturalmente intemperizados e pobres."
        ),
        (
            "Em um estudo de hidrologia ecossistêmica sobre a bomba biótica dos 'rios voadores' na bacia amazônica, estima-se que uma grande árvore emergente de dossel florestal com copa de $20 \\text{ metros}$ de diâmetro transpire em média $V_{\\text{árvore}} = 1.000 \\text{ litros de água por dia}$ ($1{,}0 \\text{ m}^3\\text{/dia}$) para a atmosfera tropical. Em uma bacia preservada com densidade média de $300 \\text{ árvores de grande porte por hectare}$ em uma área contínua de $10.000 \\text{ hectares}$ ($100 \\text{ km}^2$), calcule o volume total de vapor d'água bombeado diariamente para as correntes aéreas de umidade em metros cúbicos por dia (m³/dia) e em milhões de litros de água por dia:",
            [
                "Volume de 3.000.000 metros cúbicos por dia (equivalente a 3 bilhões de litros de água transpirados diariamente pela floresta).",
                "Volume de 300.000 metros cúbicos por dia (300 milhões de litros).",
                "Volume de 30.000 metros cúbicos por dia (30 milhões de litros).",
                "Volume de 10.000 metros cúbicos por dia (10 milhões de litros).",
                "Volume de 1.000 metros cúbicos por dia (1 milhão de litros)."
            ],
            "A",
            r"**Etapa 1: Determinação do número total de árvores e da vazão por hectare.**" + "\n" + r"Área preservada: $10.000 \text{ hectares}$." + "\n" + r"Número total de grandes árvores de copa transpirante:" + "\n" + r"$$N_{\text{árvores}} = 10.000 \text{ ha} \times 300 \text{ árvores/ha} = 3.000.000 \text{ árvores (três milhões de árvores)}$$",
            r"**Etapa 2: Cálculo do volume total diário de vapor de água ejetado na atmosfera.**" + "\n" + r"Como cada árvore bombeia $1.000 \text{ litros d'água por dia}$ ($1{,}0 \text{ m}^3\text{/dia}$):" + "\n" + r"$$V_{\text{diário}} = 3.000.000 \text{ árvores} \times 1{,}0 \text{ m}^3\text{/dia} = 3.000.000 \text{ m}^3 \text{ de vapor d'água por dia}$$" + "\n" + r"Em litros de água:" + "\n" + r"$$V_{\text{litros}} = 3.000.000 \times 1.000 = 3.000.000.000 \text{ litros de água por dia (3 bilhões de litros/dia)}$$" + "\n" + r"Uma área de apenas $100 \text{ km}^2$ de floresta densa bombeia $3$ milhões de metros cúbicos de água diariamente para o ar, alimentando o regime de chuvas que irriga o agronegócio e enche reservatórios de usinas hidrelétricas no Centro-Sul brasileiro."
        ),
        (
            "Em uma bacia hidrográfica do Cerrado preservado com área de recarga de $500 \\text{ km}^2$ ($5{,}0 \\times 10^8 \\text{ m}^2$), o índice pluviométrico médio anual é de $P = 1.500 \\text{ mm por ano}$ ($1{,}50 \\text{ m/ano}$), totalizando um aporte hídrico bruto de $7{,}5 \\times 10^8 \\text{ m}^3 \\text{ de chuva por ano}$. Sob vegetação nativa com sistema radicular profundo e solos latossólicos porosos, $30\\%$ desse volume pluviométrico infiltra profundamente alimentando o Aquífero Urucuia, sustentando uma vazão perene de base para o rio São Francisco ao longo dos 5 meses de estiagem severa. Se a área for completamente desmatada e convertida em pastagem degradada, a taxa de infiltração profunda despenca para apenas $8\\%$. Calcule a perda líquida anual de recarga subterrânea do aquífero em milhões de metros cúbicos d'água provocada pelo desmatamento:",
            [
                "Perda líquida anual de 165 milhões de metros cúbicos de água recarregada no aquífero subterrâneo.",
                "Perda de 50 milhões de metros cúbicos de água por ano.",
                "Perda de 300 milhões de metros cúbicos de água por ano.",
                "Perda de 10 milhões de metros cúbicos de água por ano.",
                "Perda nula, pois a água da chuva infiltra independentemente da cobertura vegetal."
            ],
            "A",
            r"**Etapa 1: Cálculo da recarga profunda sob vegetação nativa de Cerrado.**" + "\n" + r"Aporte total de precipitação na bacia: $V_{\text{chuva}} = 5{,}0 \times 10^8 \text{ m}^2 \times 1{,}50 \text{ m} = 7{,}5 \times 10^8 \text{ m}^3\text{/ano} = 750 \text{ milhões de m}^3\text{/ano}$." + "\n" + r"Com infiltração de $30\%$ ($0{,}30$) sob cobertura nativa preservada:" + "\n" + r"$$V_{\text{nativo}} = 750 \times 0{,}30 = 225 \text{ milhões de m}^3\text{ de água recarregados por ano}$$",
            r"**Etapa 2: Cálculo da recarga sob pastagem degradada e determinação da perda líquida.**" + "\n" + r"Com infiltração reduzida a $8\%$ ($0{,}08$) devido à compactação superficial do solo:" + "\n" + r"$$V_{\text{degradado}} = 750 \times 0{,}08 = 60 \text{ milhões de m}^3\text{ de água recarregados por ano}$$" + "\n" + r"Perda líquida anual no reabastecimento do aquífero:" + "\n" + r"$$\Delta V = 225 - 60 = 165 \text{ milhões de m}^3\text{ de água por ano}$$" + "\n" + r"O desmatamento impede a infiltração de $165$ milhões de metros cúbicos de água, gerando enxurradas erosivas no verão e secando nascentes de cabeceira durante o inverno seco."
        ),
        (
            "Em um fragmento remanescente de Mata Atlântica de altitude (Mata de Neblina) de $200 \\text{ hectares}$, a precipitação pluviométrica vertical direta registrada em pluviômetros abertos é de $P = 1.400 \\text{ mm por ano}$. No entanto, as copas densas das árvores cobertas de epífitas (bromélias, orquídeas e musgos) interceptam gotículas microscópicas de neblina e nevoeiro trazidas pelos ventos oceânicos úmidos (precipitação oculta ou horizontal), adicionando um incremento hídrico de $25\\%$ sobre a precipitação vertical direta. Calcule o volume total adicional de água doce capturado exclusivamente pelas copas da floresta de neblina a cada ano em metros cúbicos (m³) e em litros:",
            [
                "Volume adicional de 700.000 metros cúbicos de água por ano (equivalente a 700 milhões de litros de água doce).",
                "Volume adicional de 70.000 metros cúbicos de água por ano.",
                "Volume adicional de 7.000.000 metros cúbicos de água por ano.",
                "Volume adicional de 140.000 metros cúbicos de água por ano.",
                "Volume adicional de 25.000 metros cúbicos de água por ano."
            ],
            "A",
            r"**Etapa 1: Determinação da lâmina d'água adicional capturada por interceptação de neblina.**" + "\n" + r"Precipitação vertical direta: $1.400 \text{ mm/ano} = 1{,}40 \text{ m/ano}$." + "\n" + r"Incremento de interceptação horizontal de neblina ($25\%$ de $1.400 \text{ mm}$):" + "\n" + r"$$\Delta h = 1.400 \times 0{,}25 = 350 \text{ mm/ano} = 0{,}35 \text{ m de água por ano}$$",
            r"**Etapa 2: Cálculo do volume hídrico total acumulado nos 200 hectares.**" + "\n" + r"Área do fragmento florestal: $A = 200 \text{ ha} = 200 \times 10.000 \text{ m}^2 = 2.000.000 \text{ m}^2$." + "\n" + r"Volume adicional líquido gerado pela 'captura de nuvens':" + "\n" + r"$$V_{\text{neblina}} = A \cdot \Delta h = 2.000.000 \text{ m}^2 \times 0{,}35 \text{ m} = 700.000 \text{ m}^3\text{ de água por ano}$$" + "\n" + r"Em litros de água potável:" + "\n" + r"$$V_{\text{litros}} = 700.000 \text{ m}^3 \times 1.000 \text{ L/m}^3 = 700.000.000 \text{ litros por ano (700 milhões de litros)}$$" + "\n" + r"As florestas de serra atuam como 'condensadores naturais de nevoeiro', alimentando córregos de cabeceira que abastecem reservatórios de abastecimento metropolitano mesmo em períodos sem chuva vertical."
        ),
        (
            "Em um açude raso no semiárido da Caatinga com espelho d'água de $500.000 \\text{ m}^2$ ($50 \\text{ hectares}$) e profundidade média de $3{,}0 \\text{ metros}$ (volume total de $1.500.000 \\text{ m}^3$ de água doce armazenada), a taxa de evaporação potencial média devido ao sol intenso, ar seco e ventos constantes atinge $E = 2.400 \\text{ mm por ano}$ ($2{,}40 \\text{ m/ano}$), superando em muito a precipitação anual média de apenas $P = 600 \\text{ mm por ano}$ ($0{,}60 \\text{ m/ano}$). Desconsiderando infiltrações e retiradas humanas, determine o déficit hídrico líquido anual em metros cúbicos de água evaporada e calcule o tempo que o açude levaria para secar completamente sob estiagem contínua sem recarga:",
            [
                "Déficit evaporativo líquido anual de 900.000 m³ de água e o açude secaria completamente em aproximadamente 1,67 ano (cerca de 20 meses).",
                "Déficit de 100.000 m³ e o açude secaria em 15 anos.",
                "Déficit de 1.500.000 m³ e o açude secaria em 3 meses.",
                "Déficit de 500.000 m³ e o açude secaria em 5 anos.",
                "Déficit de 50.000 m³ e o açude secaria em 30 anos."
            ],
            "A",
            r"**Etapa 1: Determinação da taxa de perda líquida anual de lâmina de água.**" + "\n" + r"Evaporação da lâmina: $2{,}40 \text{ m/ano}$." + "\n" + r"Entrada por chuva direta: $0{,}60 \text{ m/ano}$." + "\n" + r"Perda líquida anual de profundidade:" + "\n" + r"$$\Delta h_{\text{perda}} = 2{,}40 - 0{,}60 = 1{,}80 \text{ m de água perdidos por ano}$$" + "\n" + r"Volume anual líquido evaporado sobre o espelho de $500.000 \text{ m}^2$:" + "\n" + r"$$V_{\text{perdido}} = 500.000 \text{ m}^2 \times 1{,}80 \text{ m} = 900.000 \text{ m}^3\text{ de água doce evaporada por ano}$$",
            r"**Etapa 2: Determinação do tempo total de dessecação do reservatório sem recarga.**" + "\n" + r"Com volume inicial de $V_0 = 1.500.000 \text{ m}^3$ e profundidade de $3{,}0 \text{ m}$:" + "\n" + r"$$t_{\text{seca}} = \frac{V_0}{V_{\text{perdido}}} = \frac{1.500.000 \text{ m}^3}{900.000 \text{ m}^3\text{/ano}} = \frac{5}{3} \approx 1{,}667 \text{ ano} \approx 1 \text{ ano e } 8 \text{ meses (20 meses)}$$" + "\n" + r"Sob clima semiárido, o balanço evaporativo negativo dessecada açudes rasos em menos de dois anos de seca, justificando o uso de cisternas de placas cobertas e barragens subterrâneas para preservação hídrica."
        ),
        (
            "Em uma análise demográfica e genética de conservação da onça-pintada (*Panthera onca*) no Pantanal, estima-se que a área média de vida (home range) de um macho adulto seja de $A_m = 120 \\text{ km}^2$ e de uma fêmea adulta seja de $A_f = 60 \\text{ km}^2$, com sobreposição territorial média que resulta em uma densidade populacional média de $2{,}5 \\text{ onças por } 100 \\text{ km}^2$ de planície preservada. Para garantir a viabilidade genética de longo prazo contra a depressão endogâmica, a genética de populações estabelece uma População Efetiva Mínima de $N_e = 500 \\text{ indivíduos reprodutores}$. Calcule a área contínua mínima de bioma preservado necessária para abrigar essa população viável de 500 onças-pintadas em quilômetros quadrados (km²) e em hectares:",
            [
                "Área contínua mínima de 20.000 km² (equivalente a 2.000.000 de hectares de Pantanal preservado).",
                "Área contínua mínima de 2.000 km² (200.000 hectares).",
                "Área contínua mínima de 500 km² (50.000 hectares).",
                "Área contínua mínima de 100.000 km² (10.000.000 de hectares).",
                "Área contínua mínima de 5.000 km² (500.000 hectares)."
            ],
            "A",
            r"**Etapa 1: Aplicação da densidade populacional da espécie topo de cadeia.**" + "\n" + r"Densidade no Pantanal: $d = 2{,}5 \text{ indivíduos a cada } 100 \text{ km}^2 = 0{,}025 \text{ onça por km}^2$." + "\n" + r"Isso significa que cada onça-pintada requer em média uma área ecológica de suporte de:" + "\n" + r"$$A_{\text{onça}} = \frac{100 \text{ km}^2}{2{,}5} = 40 \text{ km}^2 \text{ por indivíduo}$$",
            r"**Etapa 2: Determinação da extensão territorial para a população mínima viável.**" + "\n" + r"Para sustentar $N = 500 \text{ indivíduos}$ reprodutores sem risco de colapso genético por consanguinidade:" + "\n" + r"$$A_{\text{total}} = 500 \text{ indivíduos} \times 40 \text{ km}^2\text{/indivíduo} = 20.000 \text{ km}^2$$" + "\n" + r"Convertendo para hectares ($1 \text{ km}^2 = 100 \text{ hectares}$):" + "\n" + r"$$A_{\text{ha}} = 20.000 \times 100 = 2.000.000 \text{ de hectares}$$" + "\n" + r"O cálculo demonstra por que unidades de conservação isoladas e pequenas são incapazes de proteger grandes predadores carnívoros, exigindo mosaicos de áreas protegidas e corredores ecológicos contínuos de escala regional."
        ),
        (
            "Em uma área de pastagem degradada de $50 \\text{ hectares}$ no bioma Pampa, a infestação pelo capim-annoni exótico atinge $70\\%$ da cobertura vegetal da forragem, reduzindo o ganho médio diário de peso do gado de corte de $0{,}70 \\text{ kg/dia}$ (em campo nativo de gramíneas diversas) para apenas $0{,}20 \\text{ kg/dia}$ por animal. Sabendo que a propriedade mantém uma taxa de lotação de $1{,}0 \\text{ animal por hectare}$ (50 novilhos) durante os 180 dias da estação de crescimento, calcule a perda total de ganho de peso vivo do rebanho no período em quilogramas e o prejuízo econômico correspondente sabendo que o quilo do boi em pé é comercializado a 10,00 reais:",
            [
                "Perda de 4.500 kg de ganho de peso vivo do rebanho no período, representando um prejuízo econômico de 45.000 reais.",
                "Perda de 1.000 kg e prejuízo de 10.000 reais.",
                "Perda de 10.000 kg e prejuízo de 100.000 reais.",
                "Perda de 500 kg e prejuízo de 5.000 reais.",
                "Perda nula, pois o capim exótico possui o mesmo valor nutricional das gramíneas nativas."
            ],
            "A",
            r"**Etapa 1: Cálculo da redução no ganho de peso diário por animal e no lote total.**" + "\n" + r"Déficit diário de ganho de peso por animal: $\Delta g = 0{,}70 - 0{,}20 = 0{,}50 \text{ kg por novilho por dia}$." + "\n" + r"Para o rebanho de 50 animais ao longo de 180 dias de pastejo:" + "\n" + r"$$\text{Perda de peso total} = 50 \text{ animais} \times 0{,}50 \text{ kg/animal/dia} \times 180 \text{ dias} = 4.500 \text{ kg de peso vivo}$$",
            r"**Etapa 2: Determinação do impacto econômico direto ao produtor.**" + "\n" + r"Com o valor da arroba/quilo comercializado a $10{,}00 \text{ reais por kg}$:" + "\n" + r"$$\text{Prejuízo} = 4.500 \text{ kg} \times 10{,}00 \text{ reais/kg} = 45.000 \text{ reais}$$" + "\n" + r"A invasão biológica por espécies exóticas no Pampa degrada a biodiversidade de gramíneas nativas e gera prejuízos de dezenas de milhares de reais por propriedade pecuária familiar."
        ),
        (
            "Em um estudo fitossociológico comparativo entre uma floresta de restinga litorânea e uma floresta ombrófila densa na Mata Atlântica, a biomassa vegetal acima do solo (AGB) na restinga sobre cordão arenoso atinge $120 \\text{ toneladas de biomassa seca por hectare}$ ($M_{\\text{rest}} = 120 \\text{ t/ha}$), enquanto a floresta ombrófila de encosta acumula $320 \\text{ toneladas por hectare}$ ($M_{\\text{omb}} = 320 \\text{ t/ha}$). Sabendo que o teor médio de carbono orgânico na biomassa vegetal seca é de $47\\%$ ($C = 0{,}47$) e que cada tonelada de carbono estocado equivale a $3{,}67 \\text{ toneladas de dióxido de carbono sequestrado}$ ($CO_2$, pela razão molar $44/12$), calcule o estoque total de $CO_2$ equivalente retido por hectare em cada um dos ecossistemas e a diferença líquida de sequestro de carbono entre eles em t/ha:",
            [
                "Restinga estoca cerca de 207,0 t CO2 eq/ha, Floresta ombrófila estoca cerca de 552,0 t CO2 eq/ha, e a floresta de encosta retém 345,0 t CO2 eq/ha a mais de carbono.",
                "Restinga estoca 50,0 t e Floresta ombrófila estoca 100,0 t.",
                "Ambos os ecossistemas estocam exatamente 300,0 t CO2 eq/ha.",
                "Restinga estoca 500,0 t e Floresta ombrófila estoca 200,0 t.",
                "Restinga estoca zero carbono porque a areia marinha não retém matéria orgânica."
            ],
            "A",
            r"**Etapa 1: Cálculo do estoque de carbono e CO2 equivalente na restinga costeira.**" + "\n" + r"Carbono na restinga: $C_{\text{rest}} = 120 \text{ t/ha} \times 0{,}47 = 56{,}4 \text{ t C/ha}$." + "\n" + r"Dióxido de carbono equivalente sequestrado:" + "\n" + r"$$E_{\text{rest}} = 56{,}4 \text{ t C/ha} \times 3{,}67 \text{ t } CO_2\text{/t C} \approx 206{,}99 \text{ t } CO_2\text{ eq/ha} \approx 207{,}0 \text{ t } CO_2\text{ eq/ha}$$",
            r"**Etapa 2: Cálculo na floresta ombrófila densa e determinação da diferença líquida.**" + "\n" + r"Carbono na floresta ombrófila: $C_{\text{omb}} = 320 \text{ t/ha} \times 0{,}47 = 150{,}4 \text{ t C/ha}$." + "\n" + r"Dióxido de carbono equivalente estocado:" + "\n" + r"$$E_{\text{omb}} = 150{,}4 \text{ t C/ha} \times 3{,}67 \approx 551{,}97 \text{ t } CO_2\text{ eq/ha} \approx 552{,}0 \text{ t } CO_2\text{ eq/ha}$$" + "\n" + r"Diferença no estoque florestal de carbono:" + "\n" + r"$$\Delta E = 552{,}0 - 207{,}0 = 345{,}0 \text{ t } CO_2\text{ eq por hectare}$$" + "\n" + r"As árvores de grande porte e dossel fechado da floresta ombrófila armazenam quase três vezes mais carbono que a vegetação de restinga, confirmando a urgência de evitar o desmatamento de remanescentes maduros da Mata Atlântica."
        ),
        (
            "Em um manguezal estuarino preservado de $100 \\text{ hectares}$ no litoral da Bahia, a serapilheira e o carbono alóctone retidos no sedimento lodoso anóxico sofrem decomposição extremamente lenta, permitindo o acúmulo e soterramento de carbono orgânico no solo (carbono azul costeiro) à taxa de $2{,}0 \\text{ toneladas de carbono orgânico puro por hectare por ano}$. Calcule a quantidade total de $CO_2$ atmosférico fixado e enterrado permanentemente no lodo desse manguezal em 10 anos (em toneladas de $CO_2$ equivalente, com fator de conversão $3{,}67$) e compare com a taxa de uma floresta terrestre equivalente que estoca apenas $0{,}40 \\text{ t C/ha/ano}$ no solo mineral:",
            [
                "O manguezal fixa 7.340 toneladas de CO2 equivalente no solo em 10 anos, soterrando carbono a uma taxa 5 vezes superior à do solo da floresta terrestre.",
                "O manguezal fixa 1.000 toneladas de CO2 em 10 anos.",
                "O manguezal fixa 100 toneladas de CO2 em 10 anos.",
                "O manguezal fixa 50.000 toneladas de CO2 em 10 anos.",
                "O manguezal não estoca carbono no solo devido ao fluxo das marés salobras."
            ],
            "A",
            r"**Etapa 1: Cálculo do carbono total acumulado no solo lodoso do manguezal.**" + "\n" + r"Área de manguezal: $100 \text{ hectares}$." + "\n" + r"Taxa anual de soterramento de carbono: $2{,}0 \text{ t C/ha/ano}$." + "\n" + r"Massa de carbono soterrado em 10 anos:" + "\n" + r"$$M_{\text{carbono}} = 100 \text{ ha} \times 2{,}0 \text{ t C/ha/ano} \times 10 \text{ anos} = 2.000 \text{ toneladas de carbono}$$",
            r"**Etapa 2: Conversão em CO2 equivalente e comparação com solo florestal terrestre.**" + "\n" + r"Emissões de $CO_2$ equivalente sequestradas no sedimento anóxico:" + "\n" + r"$$E_{CO_2} = 2.000 \text{ t C} \times 3{,}67 \text{ t } CO_2\text{/t C} = 7.340 \text{ toneladas de } CO_2\text{ eq}$$" + "\n" + r"A floresta terrestre estoca no solo mineral apenas $0{,}40 \text{ t C/ha/ano}$." + "\n" + r"Razão de retenção de carbono azul no solo:" + "\n" + r"$$\text{Razão} = \frac{2{,}0 \text{ t C}}{0{,}40 \text{ t C}} = 5{,}0$$" + "\n" + r"Os ecossistemas de manguezal são verdadeiros gigantes do 'carbono azul', soterrando carbono no lodo anóxico cinco vezes mais rápido que florestas terrestres e evitando que retorne à atmosfera por séculos."
        ),
        (
            "Em uma avaliação de risco de desertificação na Caatinga no Polo de Petrolina/Juazeiro, uma área de $1.000 \\text{ hectares}$ de vegetação arbustiva hiperxerófila nativa apresenta taxa de perda de solo por erosão laminar de apenas $T_{\\text{nat}} = 0{,}50 \\text{ tonelada de solo por hectare por ano}$. Se a vegetação for totalmente removida para implantação de caprinocultura intensiva com sobrepastoreio, a perda de solo por enxurradas e ventos salta para $T_{\\text{deg}} = 45{,}0 \\text{ toneladas de solo por hectare por ano}$. Calcule a massa total de solo fértil perdida na área desmatada em um período de 10 anos em toneladas e a razão de aceleração erosiva provocada pelo desmatamento:",
            [
                "Perda total de 450.000 toneladas de solo fértil em 10 anos, com a erosão sendo acelerada em 90 vezes em relação ao ecossistema natural.",
                "Perda total de 45.000 toneladas de solo e aceleração de 10 vezes.",
                "Perda total de 1.000 toneladas de solo e aceleração de 2 vezes.",
                "Perda total de 100.000 toneladas de solo e aceleração de 50 vezes.",
                "Perda total nula, pois os ventos do semiárido repõem o solo erodido."
            ],
            "A",
            r"**Etapa 1: Cálculo da perda de solo acumulada na área desmatada em 10 anos.**" + "\n" + r"Área total degradada: $1.000 \text{ hectares}$." + "\n" + r"Taxa anual de erosão: $45{,}0 \text{ toneladas por hectare por ano}$." + "\n" + r"Massa de solo perdida em 10 anos:" + "\n" + r"$$M_{\text{solo}} = 1.000 \text{ ha} \times 45{,}0 \text{ t/ha/ano} \times 10 \text{ anos} = 450.000 \text{ toneladas de solo}$$",
            r"**Etapa 2: Determinação da razão de aceleração erosiva.**" + "\n" + r"Taxa sob vegetação nativa com caatinga preservada: $0{,}50 \text{ t/ha/ano}$." + "\n" + r"Razão de aumento do processo erosivo:" + "\n" + r"$$\text{Aceleração} = \frac{45{,}0 \text{ t/ha/ano}}{0{,}50 \text{ t/ha/ano}} = 90{,}0$$" + "\n" + r"A perda de cobertura vegetal multiplica a taxa de erosão por $90$ vezes, decapitando horizontes superficiais ricos em nutrientes e deflagrando o processo irreversível de desertificação no sertão nordestino."
        ),
        (
            "Em um levantamento de diversidade alfa e abundância de aves frugívoras em um mosaico de floresta estacional semidecidual da Mata Atlântica no interior de São Paulo, os pesquisadores comparam duas áreas de amostragem de 100 hectares cada: Área A (fragmento contínuo maduro de mata primária) com 40 espécies registradas; Área B (fragmento isolado e perturbado cercado por monocultura de cana) com apenas 10 espécies registradas. Analise a Teoria da Biogeografia de Ilhas de MacArthur & Wilson e explique por que a redução de área e o aumento da distância entre fragmentos provocam extinção local de espécies de interior:",
            [
                "Áreas reduzidas sustentam populações menores mais vulneráveis à deriva genética e estocasticidade demográfica, enquanto o efeito de borda e o isolamento barram a imigração de resgate, desbalanceando as taxas de colonização e extinção.",
                "Fragmentos menores atraem luz estelar que aquece o dossel impedindo o voo das aves.",
                "As aves frugívoras da Mata Atlântica preferem migrar para os oceanos salgados.",
                "A cana-de-açúcar atua como predador ativo caçando aves silvestres adultas à noite.",
                "A Teoria de MacArthur e Wilson estabelece que fragmentos menores sempre possuem maior número de espécies."
            ],
            "A",
            r"**Etapa 1: Fundamentos da Biogeografia de Ilhas e dinâmica de equilíbrio.**" + "\n" + r"O número de espécies em um fragmento representa o equilíbrio dinâmico entre a taxa de imigração/colonização e a taxa de extinção local." + "\n" + r"Fragmentos menores possuem menor heterogeneidade ambiental e comportam populações efetivas pequenas, elevando bruscamente a probabilidade de extinção por flutuações demográficas ou reprodutivas aleatórias.",
            r"**Etapa 2: Isolamento da matriz agrícola e efeito de borda deletério.**" + "\n" + r"O isolamento geográfico por matriz hostil (monocultura de cana) bloqueia o fluxo de imigrantes (efeito resgate), impedindo a recolonização de fragmentos esvaziados." + "\n" + r"Simultaneamente, o efeito de borda altera microclima (maior vento, menor umidade e maior incidência de parasitas), eliminando espécies especialistas de sub-bosque e empobrecendo a riqueza faunística em até $75\%$."
        ),
        (
            "No bioma Pantanal, durante o pico da cheia anual, o rio Cuiabá inunda uma planície marginal de $200 \\text{ km}^2$ ($20.000 \\text{ hectares}$) depositando uma camada aluvial de sedimentos ricos em matéria orgânica com taxa média de $M = 15{,}0 \\text{ toneladas de sedimento por hectare}$. Essa adubação mineral e orgânica natural nutre o desenvolvimento explosivo de macrófitas aquáticas (como o aguapé, *Eichhornia crassipes*), que acumulam uma produtividade primária líquida de $PPL = 20{,}0 \\text{ toneladas de biomassa seca por hectare}$ durante os meses de cheia. Calcule a massa total de sedimentos carreados e depositados na planície inundada e a biomassa vegetal total produzida nas águas da cheia em toneladas:",
            [
                "Deposição total de 300.000 toneladas de sedimentos férteis e Produção de 400.000 toneladas de biomassa de macrófitas aquáticas durante a cheia.",
                "Deposição de 30.000 toneladas de sedimentos e Produção de 40.000 toneladas de biomassa.",
                "Deposição de 3.000.000 toneladas de sedimentos e Produção de 4.000.000 toneladas de biomassa.",
                "Deposição de 15.000 toneladas de sedimentos e Produção de 20.000 toneladas de biomassa.",
                "Deposição nula de sedimentos porque a água da cheia não transporta partículas minerais."
            ],
            "A",
            r"**Etapa 1: Cálculo da massa total de sedimentos aluviais depositados na planície.**" + "\n" + r"Área inundada: $20.000 \text{ hectares}$." + "\n" + r"Taxa de deposição aluvial: $15{,}0 \text{ t/ha}$." + "\n" + r"Massa total de fertilizante mineral depositado pela cheia:" + "\n" + r"$$M_{\text{sedimentos}} = 20.000 \text{ ha} \times 15{,}0 \text{ t/ha} = 300.000 \text{ toneladas de sedimentos}$$",
            r"**Etapa 2: Determinação da biomassa vegetal líquida gerada nas lagoas do Pantanal.**" + "\n" + r"Com produtividade primária líquida de macrófitas de $20{,}0 \text{ t/ha}$ de matéria seca:" + "\n" + r"$$M_{\text{biomassa}} = 20.000 \text{ ha} \times 20{,}0 \text{ t/ha} = 400.000 \text{ toneladas de biomassa vegetal seca}$$" + "\n" + r"O pulso de inundação atua como o grande motor fertilizador do Pantanal: as centenas de milhares de toneladas de macrófitas sustentam invertebrados aquáticos, que alimentam cardumes de peixes e aves piscívoras em uma das maiores concentrações de biomassa animal do planeta."
        ),
        (
            "Em uma análise ecofisiológica comparativa da tolerância ao estresse hídrico entre duas espécies lenhosas do semiárido brasileiro (Caatinga), a espécie A (*Cnidoscolus quercifolius*, faveleira) possui potencial hídrico foliar mínimo na seca de $\Psi_f = -4{,}5 \\text{ MPa}$, mantendo estômatos abertos e realizando fotossíntese mesmo sob forte dessecação do solo. A espécie B (*Amburana cearensis*, cumaru) fecha seus estômatos e perde 100% de suas folhas assim que o potencial do solo cai abaixo de $\Psi_s = -1{,}5 \\text{ MPa}$. Como a ecologia vegetal classifica essas duas estratégias distintas de enfrentamento da seca e quais as implicações adaptativas de cada uma?",
            [
                "A espécie A é tolerante à dessecação (isohidráulica/anisohidráulica) mantendo atividade sob tensão severa; a espécie B adota a estratégia de evasão ou fuga da seca (decídua caducifólia estrita), evitando perdas hídricas pela dormência foliar.",
                "A espécie A é uma planta parasita carnívora e a espécie B é uma planta aquática de pântano.",
                "Ambas as espécies morrem após 24 horas de estiagem sem nenhuma adaptação fisiológica.",
                "A espécie A realiza fotossíntese à base de enxofre e a espécie B absorve nitrogênio molecular da areia.",
                "A classificação decorre unicamente da cor das pétalas das flores na primavera."
            ],
            "A",
            r"**Etapa 1: Caracterização da estratégia anisohidráulica de tolerância ao déficit.**" + "\n" + r"A faveleira opera sob regime anisohidráulico: suas células acumulam solutos osmoticamente ativos (prolina e carboidratos solúveis), promovendo ajuste osmótico que mantém o turgor celular mesmo a potenciais extremamente negativos ($\Psi_f = -4{,}5\text{ MPa}$)." + "\n" + r"Isso permite à planta continuar assimilando carbono durante períodos secos, arriscando cavitação e embolia nos vasos xilemáticos.",
            r"**Etapa 2: Caracterização da estratégia de fuga ou evitação da desidratação.**" + "\n" + r"O cumaru adota a estratégia isohidráulica de evasão da seca: com controle estomático ultrassensível e abscisão foliar precoce, a planta isola seus tecidos do ar ressecado." + "\n" + r"Ao evitar a perda hídrica e a embolia por cavitação, a planta sobrevive sem danos vasculares, retomando o crescimento pleno assim que o solo é reidratado pelas chuvas."
        ),
        (
            "Em um projeto de restauração ecológica da Mata Atlântica pelo método de plantio de mudas em área degradada de $10 \\text{ hectares}$ em Linhares (ES), os engenheiros florestais utilizam um espaçamento de $3{,}0 \\text{ m} \\times 2{,}0 \\text{ m}$ ($6{,}0 \\text{ m}^2$ por muda, totalizando $1.667 \\text{ mudas por hectare}$). Para garantir a heterogeneidade e a sucessão ecológica, a composição segue a proporção técnica de $50\\%$ de espécies pioneiras de rápido crescimento e $50\\%$ de espécies não pioneiras (secundárias e clímax). Sabendo que as mudas são adquiridas em viveiro florestal certificado ao custo unitário de 4,00 reais por muda, calcule a quantidade total de mudas necessárias para os 10 hectares, a divisão de mudas por grupo sucessional e o custo total de aquisição de mudas em reais:",
            [
                "Total de 16.670 mudas (8.335 pioneiras e 8.335 não pioneiras), com custo total de aquisição de 66.680 reais.",
                "Total de 1.667 mudas e custo de 6.668 reais.",
                "Total de 50.000 mudas e custo de 200.000 reais.",
                "Total de 10.000 mudas e custo de 40.000 reais.",
                "Total de 5.000 mudas e custo de 20.000 reais."
            ],
            "A",
            r"**Etapa 1: Determinação da densidade e quantidade total de mudas para a área.**" + "\n" + r"Espaçamento de $3{,}0 \times 2{,}0 = 6{,}0 \text{ m}^2\text{/muda}$." + "\n" + r"Mudas por hectare: $10.000 \text{ m}^2 / 6{,}0 \text{ m}^2 \approx 1.666{,}67 \approx 1.667 \text{ mudas/ha}$." + "\n" + r"Para os 10 hectares de restauração:" + "\n" + r"$$N_{\text{total}} = 1.667 \text{ mudas/ha} \times 10 \text{ ha} = 16.670 \text{ mudas florestais}$$" + "\n" + r"Com divisão paritária de $50\%$:" + "\n" + r"$$N_{\text{pioneiras}} = 8.335 \text{ mudas}; \quad N_{\text{não pioneiras}} = 8.335 \text{ mudas}$$",
            r"**Etapa 2: Cálculo financeiro do custo total de aquisição.**" + "\n" + r"Com custo de $4{,}00 \text{ reais por muda}$:" + "\n" + r"$$\text{Custo total} = 16.670 \text{ mudas} \times 4{,}00 \text{ reais/muda} = 66.680 \text{ reais}$$" + "\n" + r"O consórcio sucessional equilibra o rápido sombreamento do terreno pelas pioneiras com o estabelecimento a longo prazo de árvores nobres clímax da Mata Atlântica."
        ),
        (
            "Em uma análise dos efeitos do fogo sobre a ciclagem de nitrogênio no Cerrado, as queimadas frequentes volatilizam grande parte do nitrogênio orgânico da biomassa na forma de óxidos de nitrogênio ($NO_x$) e $N_2$, estimando-se uma perda média de $25{,}0 \\text{ kg de nitrogênio por hectare por queimada}$. Em contrapartida, bactérias diazotróficas de vida livre e associadas a raízes de leguminosas nativas da família Fabaceae fixam biologicamente cerca de $12{,}5 \\text{ kg de nitrogênio por hectare a cada ano}$. Se uma área de savana for queimada a cada 2 anos pela ação humana não controlada, qual será o balanço líquido de nitrogênio do ecossistema ao final de uma década (10 anos)?",
            [
                "Déficit líquido severo de zero kg de ganho e perda contínua que exaure os solos, pois a perda de 125 kg N nas 5 queimadas empata com a fixação de 125 kg N, impedindo o acúmulo de fertilidade e gerando empobrecimento químico.",
                "Ganho líquido abundante de mais de 500 kg de nitrogênio por hectare.",
                "Perda líquida de 1.000 kg de nitrogênio por hectare em 10 anos.",
                "O fogo aumenta a quantidade de nitrogênio no solo em dez vezes.",
                "A fixação biológica de nitrogênio cessa definitivamente após a primeira queimada."
            ],
            "A",
            r"**Etapa 1: Cálculo da perda acumulada de nitrogênio pelas queimadas bienais.**" + "\n" + r"Em 10 anos com queimadas a cada 2 anos, ocorrem $10 / 2 = 5 \text{ eventos de fogo}$." + "\n" + r"Perda total volatilizada:" + "\n" + r"$$N_{\text{perdido}} = 5 \text{ queimadas} \times 25{,}0 \text{ kg N/ha} = 125{,}0 \text{ kg de N por hectare}$$",
            r"**Etapa 2: Cálculo da fixação biológica anual acumulada e balanço líquido.**" + "\n" + r"Fixação biológica de nitrogênio em 10 anos contínuos:" + "\n" + r"$$N_{\text{fixado}} = 10 \text{ anos} \times 12{,}5 \text{ kg N/ha/ano} = 125{,}0 \text{ kg de N por hectare}$$" + "\n" + r"Balanço líquido de nitrogênio no período:" + "\n" + r"$$\Delta N = N_{\text{fixado}} - N_{\text{perdido}} = 125{,}0 - 125{,}0 = 0{,}0 \text{ kg/ha}$$" + "\n" + r"Queimadas em frequência superior à taxa de regeneração biológica mantêm o ecossistema estagnado em equilíbrio precário de baixa fertilidade, impedindo o acúmulo de matéria orgânica no solo e degradando a vegetação do Cerrado."
        ),
        (
            "Em um estudo de limnologia aplicada aos pulsos de inundação da Bacia Amazônica, lagos de várzea associados ao rio Solimões recebem águas brancas carregadas de sedimentos andinos em suspensão ($300 \\text{ mg de sólidos suspensos por litro}$). Ao entrarem nas águas calmas do lago, a velocidade da correnteza cai a quase zero e os sedimentos decantam, reduzindo a turbidez e permitindo que a zona eufótica (onde a luz solar penetra para a fotossíntese) passe de $0{,}30 \\text{ metro}$ no canal principal do rio para $2{,}50 \\text{ metros}$ no lago. Analise a dinâmica trófica e explique por que os lagos de várzea amazônicos sustentam produtividade primária de fitoplâncton e peixes herbívoros dezenas de vezes superior ao canal principal dos rios barrentos:",
            [
                "A decantação de sedimentos clareia a coluna d'água aumentando a penetração de radiação fotossinteticamente ativa em meio à abundância de nutrientes minerais dissolvidos, deflagrando blooms de fitoplâncton que sustentam imensas cadeias tróficas de peixes.",
                "Os sedimentos andinos contêm bactérias que congelam as águas dos lagos de várzea.",
                "O fitoplâncton amazônico realiza fotossíntese exclusivamente na escuridão total do lodo profundo.",
                "A luz solar direta mata todos os peixes do canal do rio forçando-os a viver na lama seca.",
                "Os lagos de várzea não realizam fotossíntese porque são ecossistemas sem oxigênio dissolvido."
            ],
            "A",
            r"**Etapa 1: Mecanismo de decantação sedimentar e ampliação da zona eufótica.**" + "\n" + r"Nos rios de água branca barrenta (Solimões, Madeira), a altíssima turbidez por argilas e siltes em suspensão bloqueia a luz solar logo abaixo da superfície ($Z_{\text{eu}} \approx 30\text{ cm}$), impedindo a proliferação do fitoplâncton por limitação luminosa aguda.",
            r"**Etapa 2: Efeito estufa aquático e suporte à teia trófica de peixes.**" + "\n" + r"Ao extravasar para os lagos de várzea rasos e calmos, a decantação física sedimenta as partículas: a transparência multiplica a zona fótica em quase dez vezes ($2{,}5\text{ m}$)." + "\n" + r"Como a água continua fertilizada por fósforo e nitrogênio solúveis dos Andes, ocorre uma explosão de algas microscópicas (fitoplâncton) e macrófitas, que alimentam zooplâncton e cardumes monumentais de jaraquis, curimbatás e tambaquis."
        ),
        (
            "Em uma expedição biológica no Parque Nacional da Chapada Diamantina (BA), ecólogos identificam uma zona de transição ecotonal entre o Cerrado de altitude (Campos Rupestres a 1.200 m) e a Caatinga sertaneja (a 400 m de altitude). Em um transecto de $10 \\text{ km}$ que desce a serra, a temperatura média anual sobe de $20^\\circ\\text{C}$ para $26^\\circ\\text{C}$ ($\Delta T = +6{,}0\\text{ K}$) e a pluviosidade anual cai de $1.200 \\text{ mm}$ para $550 \\text{ mm}$ ($\Delta P = -650\\text{ mm}$). Analise o gradiente fitofisionômico observado e explique por que ecótonos montanhosos apresentam riqueza biológica e taxas de especiação alopátrica e parapátrica elevadas:",
            [
                "O forte gradiente térmico e pluviométrico em curta distância geográfica cria múltiplos microhabitats justapostos onde espécies de ambos os biomas se encontram e sofrem pressões seletivas divergentes, favorecendo o isolamento ecológico e o endemismo microendêmico.",
                "As montanhas da Chapada Diamantina possuem solo vulcânico incandescente que queima as plantas.",
                "Ecótonos montanhosos são completamente estéreis e desprovidos de vegetação nativa.",
                "A temperatura na serra é mais quente que no sertão devido à proximidade com o Sol.",
                "O vento da serra transforma todas as espécies animais em anfíbios aquáticos de caverna."
            ],
            "A",
            r"**Etapa 1: Caracterização dos gradientes climáticos altitudinais de microclima.**" + "\n" + r"A variação orográfica de $800 \text{ metros}$ de altitude altera dramaticamente a temperatura (gradiente adiabático) e a disponibilidade de chuvas orográficas e neblina." + "\n" + r"Em menos de $10 \text{ km}$, o ambiente transita de campos rupestres sobre quartzito com alta umidade e temperaturas amenas para a caatinga hiperxerófila seca e quente.",
            r"**Etapa 2: Dinâmica de especiação e endemismo em ecótonos rupestres.**" + "\n" + r"A compressão de zonas bioclimáticas cria nichos ecológicos fragmentados (ilhas de altitude)." + "\n" + r"Populações vegetais (como orquídeas, canelas-de-ema e cactos) ficam isoladas nos topos das serras, sofrendo diferenciação genética adaptativa sem fluxo gênico com a planície, gerando um dos maiores centros de microendemismo botânico do continente."
        ),
        (
            "Em uma lagoa salobra costeira no bioma Mata Atlântica conectada temporariamente ao mar por uma barra arenosa, o fechamento natural da barra pela dinâmica das ondas do oceano durante o verão aprisiona um volume de $1.000.000 \\text{ m}^3$ de água com salinidade média de $25 \\text{ g/L}$ ($25 \\text{ partes por mil}$). Se as chuvas do verão descarregam uma vazão de água doce fluvial de $500.000 \\text{ m}^3$ na lagoa fechada sem que haja saída de água para o mar, qual será a nova salinidade média da lagoa salobra após a homogeneização e quais as consequências osmóticas imediatas para os organismos estenohalinos marinhos aprisionados?",
            [
                "A salinidade cai para aproximadamente 16,7 g/L, provocando choque osmótico e estresse hiperosmótico com influxo maciço de água por osmose nas células dos peixes estenohalinos, podendo causar edema e morte celular.",
                "A salinidade sobe para 50,0 g/L provocando a desidratação imediata por evaporação salina.",
                "A salinidade permanece em 25 g/L porque a água doce não se mistura com a salobra.",
                "A salinidade cai para zero g/L transformando a lagoa em água mineral pura instantaneamente.",
                "Todos os organismos marinhos transformam-se em peixes de água doce sem alteração osmótica."
            ],
            "A",
            r"**Etapa 1: Determinação da massa total de sais dissolvidos e da nova concentração.**" + "\n" + r"Volume inicial: $V_1 = 1.000.000 \text{ m}^3$ com salinidade de $25 \text{ kg de sal/m}^3$ ($25 \text{ g/L}$)." + "\n" + r"Massa total de sais: $M_{\text{sal}} = 1.000.000 \times 25 = 25.000.000 \text{ kg de sal}$." + "\n" + r"Novo volume total após o aporte de $500.000 \text{ m}^3$ de água doce:" + "\n" + r"$$V_{\text{final}} = 1.000.000 + 500.000 = 1.500.000 \text{ m}^3$$" + "\n" + r"Nova salinidade homogênea da lagoa:" + "\n" + r"$$S_{\text{final}} = \frac{25.000.000 \text{ kg}}{1.500.000 \text{ m}^3} = \frac{50}{3} \approx 16{,}67 \text{ g/L} \approx 16{,}7 \text{ partes por mil}$$",
            r"**Etapa 2: Análise ecofisiológica e osmótica sobre a fauna aquática.**" + "\n" + r"A rápida diluição salina de $25$ para $16{,}7\text{ g/L}$ torna a água externa hipoosmótica em relação aos fluidos internos dos peixes marinhos estenohalinos (incapazes de tolerar amplas variações de salinidade)." + "\n" + r"A água penetra por osmose através das brânquias e pele, sobrecarregando os rins; incapazes de bombear o excesso de água para fora, os animais sofrem lise osmótica, hiponatremia e colapso circulatório, sobrevivendo apenas espécies eurialinas adaptadas (como robalos e tainhas)."
        ),
        (
            "Em uma análise biogeográfica evolutiva, compare as estratégias de sobrevivência e morfologia adaptativa de duas aves símbolo de biomas abertos brasileiros: a ema (*Rhea americana*), que habita o Cerrado e o Pampa, e a seriema (*Cariama cristata*), habitante do Cerrado e da Caatinga. Analise por que essas aves desenvolveram pernas longas e musculosas adaptadas à locomoção corredora terrestre (cursorial) e asas reduzidas em relação ao voo batido:",
            [
                "Em paisagens abertas de vegetação campestre e savânica com visibilidade ampla e árvores esparsas, a corrida veloz é energeticamente mais eficiente para forrageamento e fuga de predadores cursoriais do que o voo batido constante de alta demanda metabólica.",
                "Ambas as aves perderam as asas por congelamento durante as glaciações do Pampa.",
                "A ema e a seriema são peixes pulmonados que aprenderam a andar na terra.",
                "O solo do Cerrado e do Pampa contém ímãs magnéticos que impedem as aves de voar alto.",
                "As aves cursoriais não possuem penas nem ossos pneumáticos em seu esqueleto."
            ],
            "A",
            r"**Etapa 1: Pressões seletivas em biomas abertos (savanas e campos).**" + "\n" + r"Diferentemente de florestas densas onde a locomoção exige voo manobrável entre árvores e dossel, savanas e campos oferecem amplas planícies contínuas com horizonte desobstruído." + "\n" + r"Nesse ambiente, a locomoção cursorial bípede permite patrulhar dezenas de quilômetros por dia à procura de sementes, frutos e pequenos vertebrados com baixo consumo energético por quilômetro.",
            r"**Etapa 2: Anatomia funcional e convergência evolutiva.**" + "\n" + r"A ema e a seriema desenvolveram ossos longos dos membros posteriores (tarsometatarsos e tíbias alongadas) associados a potentes massas musculares femorais e redução do número de dedos para diminuir o atrito com o solo." + "\n" + r"Essa convergência adaptativa confere velocidades de corrida superiores a $50\text{ km/h}$, permitindo escapar de predadores ágeis (como onças e lobos-guarás) com extrema eficiência biológica."
        ),
        (
            "Em um experimento de restauração florestal em área de clareira degradada na Amazônia, sementes de uma árvore clímax de madeira nobre (*Bertholletia excelsa*, castanheira-do-brasil) são plantadas sob duas condições: 1) sob sol pleno direto em solo totalmente desprovido de vegetação; 2) sob o sub-bosque sombreado de um bosque pioneiro de embaúbas (*Cecropia palmata*). No sol direto, 95% das plântulas de castanheira morrem de dessecação e fotoinibição nos primeiros 3 meses; sob as embaúbas, 88% sobrevivem e crescem com vigor. Explique a dinâmica sucessional e o papel ecológico das árvores pioneiras como 'espécies facilitadoras' do microclima:",
            [
                "As pioneiras atenuam a radiação solar excessiva, reduzem a temperatura do solo, aumentam a umidade relativa do ar sob a copa e fornecem serapilheira contínua, criando o microclima úmido e protegido indispensável para o estabelecimento inicial de plântulas clímax umbrófilas.",
                "As embaúbas fornecem oxigênio líquido diretamente para as sementes de castanheira.",
                "O sol pleno transforma as sementes de castanheira em carvão mineral sólido no solo.",
                "As pioneiras absorvem todo o fósforo do solo para que a castanheira não sofra intoxicação.",
                "A castanheira só germina se for fertilizada por cinzas de vulcões equatoriais."
            ],
            "A",
            r"**Etapa 1: Estresse fotoinibitório e hídrico de plântulas clímax sob sol pleno.**" + "\n" + r"Plântulas de espécies clímax tropicais evoluíram para germinar no sub-bosque sombreado da floresta primária." + "\n" + r"Expostas ao sol equatorial direto em solo descoberto, o aparato fotossintético sofre fotoinibição severa por excesso de radiação UV e calor ($T_{\text{solo}} > 50^\circ\text{C}$), dessecando rapidamente os tecidos meristemáticos frágeis.",
            r"**Etapa 2: O mecanismo de facilitação ecológica na sucessão secundária.**" + "\n" + r"As árvores pioneiras atuam como pioneiras facilitadoras: com crescimento ultrarrápido (até $3\text{ a } 4\text{ metros}$ no primeiro ano), formam um dossel protetor que intercepta a radiação estressante, amortece a amplitude térmica do solo e eleva a umidade do ar." + "\n" + r"Sob esse microclima favorável, a castanheira desenvolve seu sistema radicular profundo e folhas adaptadas, crescendo até ultrapassar o dossel pioneiro e alcançar a fase adulta emergente."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")
    assert len(basicas) == 20
    assert len(intermediarias) == 20
    assert len(dificeis) == 20

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Diversidade de ecossistemas e biomas brasileiros"')
    linhas.append('habilidades: "EF07CI07"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-06-biomas-ecossistemas-brasileiros/ebooks/ef07ci07.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["biomas brasileiros", "ecossistemas", "fatores abióticos e bióticos", "Amazônia", "Cerrado", "Mata Atlântica", "Caatinga", "Pantanal", "Pampa"]')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); IBGE, Biomas e Vegetação do Brasil (2019); Odum, Fundamentos de Ecologia (Cengage, 2011); Ricklefs, A Economia da Natureza (Guanabara Koogan, 2016); Townsend et al., Fundamentos em Ecologia (Artmed, 2010)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Diversidade de Ecossistemas e Biomas Brasileiros\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI07 | dificuldade: basico | objeto: Diversidade de ecossistemas e biomas brasileiros -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI07 | dificuldade: intermediario | objeto: Diversidade de ecossistemas e biomas brasileiros -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI07 | dificuldade: dificil | objeto: Diversidade de ecossistemas e biomas brasileiros -->")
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
    linhas.append("- IBGE. Instituto Brasileiro de Geografia e Estatística. Biomas e Vegetação do Brasil. Rio de Janeiro: IBGE, 2019.")
    linhas.append("- ODUM, Eugene P.; BARRETT, Gary W. Fundamentos de Ecologia. 5. ed. São Paulo: Cengage Learning, 2011.")
    linhas.append("- RICKLEFS, Robert E. A Economia da Natureza. 7. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("- TOWNSEND, Colin R.; BEGON, Michael; HARPER, John L. Fundamentos em Ecologia. 3. ed. Porto Alegre: Artmed, 2010.\n")

    conteudo_final = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em temp_draft.md. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

    destino = "content/fundamental-2/7-ano/ciencias/cap-06-biomas-ecossistemas-brasileiros/ebooks/ef07ci07-exercicios.md"
    cmd = ["python", "validador_educamob.py", "temp_draft.md", destino]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("ERRO:")
        print(res.stderr)
    print("Exit code:", res.returncode)

if __name__ == "__main__":
    gerar_exercicios_cap06()

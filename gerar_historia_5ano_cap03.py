# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de História - 5º Ano - Capítulo 03
Habilidade: EF05HI03
Objeto: O papel das religiões e da cultura para a formação dos povos antigos
Destino: content/fundamental-1/5-ano/historia/cap-03-papel-religioes-cultura-povos-antigos/ebooks/ef05hi03-exercicios.md
"""

import os
import sys
import subprocess
import re
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"content/fundamental-1/5-ano/historia/cap-03-papel-religioes-cultura-povos-antigos/ebooks/ef05hi03-exercicios.md"
arquivo_temporario = r"temp_draft_ef05hi03.md"
habilidade = "EF05HI03"
slug_objeto = "o-papel-das-religioes-e-da-cultura-para-a-formacao-dos-povos-antigos"

# 20 Questões Básicas (q01-q20) - 1 passo cognitivo direto
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - Gab A
    (
        "Como os povos da Antiguidade explicavam fenômenos naturais como chuvas e secas?",
        [
            "Atribuíam os fenômenos à vontade e às ações diretas de deuses e forças sagradas.",
            "Usavam computadores eletrônicos e satélites meteorológicos para prever o clima.",
            "Acreditavam que a natureza era controlada por cientistas que viviam no deserto.",
            "Diziam que as chuvas eram provocadas por máquinas industriais de vapor.",
            "Afirmavam que o clima não tinha nenhuma importância para a vida na aldeia."
        ],
        "A",
        "Na Antiguidade, as forças da natureza eram compreendidas como manifestações de divindades e poderes sagrados que regiam o mundo."
    ),
    # q02 - Gab B
    (
        "O que significa dizer que uma sociedade antiga era politeísta?",
        [
            "Que a sociedade acreditava na existência de um único Deus criador do cosmos.",
            "Que a sociedade acreditava e cultuava múltiplas divindades simultâneas.",
            "Que as pessoas não acreditavam em nenhum tipo de deus ou força espiritual.",
            "Que todos os templos religiosos eram construídos debaixo da água dos rios.",
            "Que apenas os soldados armados podiam participar de festivais e orações."
        ],
        "B",
        "Politeísmo é o sistema religioso caracterizado pela crença e culto a muitos deuses (do grego poly = muitos, e theos = deus)."
    ),
    # q03 - Gab C
    (
        "Qual é a característica marcante dos deuses com representação antropomórfica?",
        [
            "Possuem exclusivamente o formato físico de animais aquáticos ou terrestres.",
            "São invisíveis e não possuem nenhuma representação em estátuas ou desenhos.",
            "Apresentam forma física, traços e sentimentos semelhantes aos dos seres humanos.",
            "São feitos inteiramente de fumaça preta que sai das forjas dos artesãos.",
            "Possuem o corpo de árvores gigantescas com raízes cravadas nas montanhas."
        ],
        "C",
        "O antropomorfismo é a atribuição de forma humana e características psicológicas (ciúmes, alegria, raiva) aos deuses, como na Grécia Antiga."
    ),
    # q04 - Gab D
    (
        "No Egito Antigo, deuses como Anúbis e Hórus tinham corpos humanos e cabeças de animais. Como se chama essa forma?",
        [
            "Representação estritamente mecânica.",
            "Representação totalmente vegetal.",
            "Monoteísmo abstrato sem imagens.",
            "Representação antropozoomórfica.",
            "Pintura geométrica sem figuras."
        ],
        "D",
        "O antropozoomorfismo combina características humanas (antropo) e animais (zoo) em uma única representação divina, típica da religião egípcia."
    ),
    # q05 - Gab E
    (
        "Qual povo da Antiguidade destacou-se por consolidar a crença no monoteísmo ético?",
        [
            "Os soldados espartanos da Grécia Clássica.",
            "Os sacerdotes construtores de pirâmides do Egito.",
            "Os navegadores fenícios das costas do Mediterrâneo.",
            "Os artesãos sumérios das cidades da Mesopotâmia.",
            "O povo hebreu, que habitava a região de Canaã."
        ],
        "E",
        "Os hebreus introduziram o monoteísmo ético, afirmando a existência de um único Deus universal que exigia conduta moral e justiça social."
    ),
    # q06 - Gab B
    (
        "Como a religião hebraica se posicionava em relação à fabricação de estátuas de Deus?",
        [
            "Exigia que cada família tivesse dez estátuas de ouro puro na sala de casa.",
            "Proibia rigorosamente a criação de imagens esculpidas ou ídolos de Deus.",
            "Permitia estátuas apenas se fossem esculpidas em madeira de oliveira doce.",
            "Obrigava os sacerdotes a pintar o rosto de Deus nas muralhas das cidades.",
            "Incentivava o culto a estátuas de deuses com cabeças de animais silvestres."
        ],
        "B",
        "O monoteísmo hebraico proibia a idolatria e a confecção de imagens esculpidas, concebendo Deus como transcendente e espiritual."
    ),
    # q07 - Gab C
    (
        "O que eram os mitos para as sociedades da Antiguidade?",
        [
            "Mentiras inventadas para enganar os viajantes que chegavam às feiras.",
            "Notícias falsas criadas por inimigos para assustar as crianças nas aldeias.",
            "Narrativas sagradas e simbólicas que explicavam a criação e a vida humana.",
            "Contratos comerciais de compra e venda de gado registrados em argila.",
            "Mapas militares secretos usados exclusivamente pelos generais nas guerras."
        ],
        "C",
        "O mito antigo não era uma mentira, mas uma narrativa sagrada que respondia a questões existenciais sobre a origem do mundo, dos homens e da morte."
    ),
    # q08 - Gab D
    (
        "Qual é o tema central da famosa Epopeia de Gilgamesh da Mesopotâmia Antiga?",
        [
            "A construção de um navio voador para viajar até a Lua no inverno.",
            "Uma disputa de receitas de pão entre padeiros de aldeias vizinhas.",
            "A descoberta de minas de carvão mineral nas margens do Rio Nilo.",
            "A jornada do rei de Uruk em busca da imortalidade após perder o amigo.",
            "A proibição do uso de ferramentas de bronze em todas as cidades."
        ],
        "D",
        "A Epopeia de Gilgamesh relata a busca do herói pela imortalidade e o aprendizado sobre a aceitação dos limites e da finitude da vida humana."
    ),
    # q09 - Gab E
    (
        "No Egito Antigo, por que os corpos eram mumificados com tanto cuidado e rituais?",
        [
            "Para que os corpos servissem de adubo nas plantações de cevada e trigo.",
            "Para fazer com que os soldados assustassem os povos nômades das montanhas.",
            "Porque os egípcios acreditavam que a morte era apenas um sonho de uma noite.",
            "Para vender os sarcófagos para colecionadores de países distantes no verão.",
            "Para preservar o corpo físico para que a alma pudesse viver na eternidade."
        ],
        "E",
        "Os egípcios acreditavam que a alma espiritual dependia da conservação intacta do corpo físico para desfrutar da vida eterna no além."
    ),
    # q10 - Gab A
    (
        "No Tribunal de Osíris, o que era pesado na balança sagrada contra a pena de Maat?",
        [
            "O coração do falecido, revelando se ele teve uma conduta ética em vida.",
            "A quantidade de sacas de trigo que a família colheu durante a safra.",
            "O peso de todas as armas de bronze que o guerreiro usou nas batalhas.",
            "As roupas de linho que o indivíduo vestiu no dia de seu casamento.",
            "As pedras preciosas que o governante guardou no cofre do palácio real."
        ],
        "A",
        "O coração do indivíduo era pesado na balança sagrada contra a pena da verdade (Maat); um coração leve de crimes garantia o paraíso."
    ),
    # q11 - Gab C
    (
        "O que era o Partenon, erguido no alto da Acrópole de Atenas na Grécia Antiga?",
        [
            "Um estádio esportivo moderno onde se disputavam partidas de futebol.",
            "Um celeiro público onde se guardava toda a colheita de uvas da cidade.",
            "Um templo sagrado de mármore dedicado à deusa patrona Palas Atena.",
            "Uma prisão subterrânea onde ficavam trancados os guerreiros vencidos.",
            "Um porto marítimo para atracar barcos pesados que vinham da Ásia."
        ],
        "C",
        "O Partenon era o monumental templo ateniense erguido na Acrópole em honra à deusa Palas Atena, protetora da cidade."
    ),
    # q12 - Gab D
    (
        "Qual era a principal função religiosa dos Zigurates para os povos da Mesopotâmia?",
        [
            "Servir como praias artificiais para banhos públicos durante as secas.",
            "Ser pistas de patinação de gelo para os sacerdotes e escribas reais.",
            "Funcionar como escolas onde se ensinava apenas a caçar leões ferozes.",
            "Atuar como montanhas sagradas artificiais ligando a terra aos céus.",
            "Ser fábricas onde se produziam armas de ferro para os reis vizinhos."
        ],
        "D",
        "O Zigurate mesopotâmico era concebido como uma montanha sagrada que conectava os seres humanos às divindades celestes."
    ),
    # q13 - Gab E
    (
        "Qual livro sagrado reúne os cinco primeiros livros da tradição religiosa do povo judeu?",
        [
            "A Ilíada, que narra os combates dos guerreiros na Guerra de Troia.",
            "O Livro dos Mortos, com feitiços pintados em papiros funerários.",
            "O Código de leis civis escrito em tabuletas de argila cozida.",
            "A Odisseia, poema que conta a viagem de volta para a ilha natal.",
            "A Torá, que preserva as leis, memórias e mandamentos de Deus."
        ],
        "E",
        "A Torá é o texto fundamental do Judaísmo, contendo as narrativas de fundação, a aliança sagrada e os mandamentos morais dos hebreus."
    ),
    # q14 - Gab A
    (
        "O que os antigos gregos realizavam nas Grandes Panateneias na cidade de Atenas?",
        [
            "Um festival cívico-religioso com procissão, jogos e entrega de um manto sagrado.",
            "Uma corrida onde todas as pessoas deviam usar máscaras de animais da floresta.",
            "Uma expedição para destruir todos os templos das cidades vizinhas da Grécia.",
            "Uma reunião fechada onde apenas os generais podiam falar sobre armas novas.",
            "Um campeonato de pesca em alto-mar onde era proibido comer peixe fresco."
        ],
        "A",
        "As Panateneias eram celebrações que reuniam a comunidade em torno da deusa Atena com procissão, competições e a entrega do peplos bordado."
    ),
    # q15 - Gab B
    (
        "Por que o descanso do sábado (Shabat) foi vital para os judeus durante o cativeiro da Babilônia?",
        [
            "Porque os governantes da Babilônia obrigavam os cativos a dormir o dia todo.",
            "Porque manteve a identidade cultural e a união do povo longe de sua terra natal.",
            "Porque os judeus usavam o dia para planejar ataques militares com cavalos velozes.",
            "Porque as leis babilônicas proibiam as pessoas de acender fogueiras no inverno.",
            "Porque todos os templos de pedra da cidade de Ur foram destruídos por terremotos."
        ],
        "B",
        "A prática do Shabat e os encontros comunitários permitiram aos judeus preservar sua fé e coesão identitária durante o exílio na Mesopotâmia."
    ),
    # q16 - Gab D
    (
        "Como os deuses gregos eram descritos na mitologia em relação aos seus sentimentos?",
        [
            "Eram máquinas de metal que não tinham nenhum tipo de sentimento ou emoção.",
            "Eram perfeitos e nunca erravam em nenhuma de suas decisões no Monte Olimpo.",
            "Passavam todos os séculos dormindo e nunca interferiam na vida dos homens.",
            "Sentiam paixões, ciúmes, raiva e orgulho, agindo muitas vezes com falhas humanas.",
            "Eram animais selvagens que não sabiam falar e viviam fugindo dos caçadores."
        ],
        "D",
        "Os deuses gregos eram antropomórficos não apenas na forma física, mas no comportamento: expressavam virtudes e paixões intensamente humanas."
    ),
    # q17 - Gab E
    (
        "Qual substância mineral natural os egípcios usavam para desidratar o corpo durante a mumificação?",
        [
            "O açúcar refinado das plantações de cana.",
            "A farinha de trigo fina das bacias fluviais.",
            "O carvão mineral queimado em altas forjas.",
            "A pólvora preta importada de países da Ásia.",
            "O sal natrão, que absorvia toda a umidade corporal."
        ],
        "E",
        "O natrão (composto de sais de sódio) era o mineral desidratante essencial utilizado pelos embalsamadores egípcios para conservar os corpos."
    ),
    # q18 - Gab A
    (
        "O que o mito de Osíris e Ísis representava para os agricultores do Antigo Egito?",
        [
            "O ciclo de renovação da agricultura e a esperança de renascimento após a morte.",
            "A ordem de parar de cultivar cevada e passar a comer apenas carne crua.",
            "A proibição de pescar nas margens férteis do Rio Nilo durante todo o ano.",
            "A necessidade de construir muros de pedra para separar o rio das plantações.",
            "A prova de que os animais selvagens eram mais importantes que os camponeses."
        ],
        "A",
        "A morte e ressurreição de Osíris simbolizavam o ciclo das cheias do Nilo, a germinação das sementes na terra e a promessa da vida eterna."
    ),
    # q19 - Gab B
    (
        "Qual era a principal diferença entre os templos da Grécia Antiga e as igrejas modernas?",
        [
            "Os templos gregos eram feitos de papelão e as igrejas são feitas de madeira.",
            "O templo grego era a morada da estátua do deus, e os rituais ocorriam no exterior.",
            "Os templos gregos abrigavam milhares de fiéis sentados em bancos dentro do prédio.",
            "Nenhum sacerdote podia entrar no templo grego porque o teto sempre caía.",
            "Os templos gregos não tinham colunas nem estátuas dedicadas aos deuses olímpicos."
        ],
        "B",
        "O templo grego era considerado a casa privativa da estátua da divindade; os altares e rituais públicos realizavam-se ao ar livre, diante do templo."
    ),
    # q20 - Gab C
    (
        "Como a religião fortalecia os laços de união entre os membros de um povo antigo?",
        [
            "Obrigando todas as pessoas a esquecerem as tradições e costumes de seus avós.",
            "Fazendo com que cada família criasse seus próprios deuses sem falar com os vizinhos.",
            "Criando festivais, orações e memórias compartilhadas que uniam a comunidade.",
            "Proibindo os moradores da cidade de cantarem ou contarem histórias infantis.",
            "Exigindo que todos os habitantes viajassem sozinhos para lugares distantes."
        ],
        "C",
        "Os ritos coletivos, as festas sagradas e a crença compartilhada nas mesmas divindades formavam a identidade comum e a coesão social do povo."
    ),
]

# 20 Questões Intermediárias (q21-q40) - 2 passos cognitivos (comparação, causa e efeito, cenários)
# Seq: A, C, B, E, D, B, D, A, C, E, C, A, E, B, D, D, B, E, C, A
q_intermediarias = [
    # q21 - Gab A
    (
        "Compare o politeísmo mesopotâmico com o monoteísmo hebraico em relação à natureza. Qual foi a inovação dos hebreus?",
        [
            "Os hebreus viam a natureza como obra criada por Deus, e não como deuses a serem adorados.",
            "Os hebreus adoravam os rios e o Sol com estátuas muito maiores do que os mesopotâmicos.",
            "Os mesopotâmicos não acreditavam que o Sol e as tempestades tivessem forças sagradas.",
            "Tanto hebreus quanto mesopotâmicos consideravam que cada árvore da floresta era um deus vivo.",
            "Os hebreus proibiram a agricultura porque achavam que a terra era um animal selvagem."
        ],
        "A",
        "O monoteísmo hebraico dessacralizou a natureza: o Sol, a Lua e as águas deixaram de ser deuses e passaram a ser vistos como criaturas do Criador."
    ),
    # q22 - Gab C
    (
        "Por que as cheias imprevisíveis dos rios Tigre e Eufrates faziam os mesopotâmicos verem seus deuses como rigorosos e temíveis?",
        [
            "Porque os rios nunca transbordavam e as pessoas passavam frio nas noites de verão.",
            "Porque os deuses desciam das nuvens e construíam barcos de pedra para os governantes.",
            "Porque as inundações violentas destruíam aldeias, gerando a sensação de ira divina.",
            "Porque as cheias dos rios faziam com que os soldados perdessem todas as suas espadas.",
            "Porque os reis proibiam os sacerdotes de realizarem orações e sacrifícios nos templos."
        ],
        "C",
        "A violência e a irregularidade das enchentes na Mesopotâmia moldaram uma visão religiosa de divindades poderosas, instáveis e temíveis."
    ),
    # q23 - Gab B
    (
        "Em contrapartida, as cheias regulares do Rio Nilo no Egito estimularam uma visão de deuses benfazejos. O que explica essa relação?",
        [
            "Os egípcios sabiam que as águas do Nilo vinham de torneiras subterrâneas gigantes.",
            "A previsibilidade da inundação fertilizava a terra e assegurava colheitas fartas e estáveis.",
            "Os deuses egípcios proibiam qualquer pessoa de plantar sementes de trigo nas margens fluviais.",
            "As enchentes do Nilo duravam apenas dez minutos por ano e não molhavam o solo das lavouras.",
            "Os camponeses egípcios preferiam o deserto seco e abandonavam o rio durante a primavera."
        ],
        "B",
        "A regularidade anual do Nilo garantia estabilidade agrícola e alimento, gerando uma espiritualidade de gratidão e confiança nas forças cósmicas."
    ),
    # q24 - Gab E
    (
        "Um estudante afirmou que 'os egípcios eram obcecados pela morte porque eram um povo triste'. Por que essa afirmação está historicamente errada?",
        [
            "Porque os egípcios não acreditavam em nenhuma vida após a morte corporal no além.",
            "Porque os túmulos e sarcófagos eram construídos apenas para os inimigos estrangeiros.",
            "Porque as pirâmides eram usadas como escolas de circo para divertir as crianças nas aldeias.",
            "Porque os egípcios nunca praticaram a mumificação nem pintaram cenas nos papiros.",
            "Porque eles amavam tanto a vida terrena que queriam perpetuar sua alegria na eternidade."
        ],
        "E",
        "O monumental esforço funerário egípcio expressava o profundo apego à existência: o objetivo era vencer a morte e continuar vivendo plenamente no além."
    ),
    # q25 - Gab D
    (
        "Ao contrário das oferendas de animais exigidas por deuses politeístas, o que o Deus dos hebreus exigia com prioridade de seus fiéis?",
        [
            "Grandes banquetes com peixes exóticos capturados no Oceano Atlântico.",
            "Estátuas gigantes esculpidas em mármore colocadas nas entradas das cidades.",
            "Corridas de cavalo ao redor das montanhas para comemorar os dias de solstício.",
            "Conduta moral justa, proteção aos vulneráveis e obediência aos mandamentos éticos.",
            "O abandono total de qualquer trabalho agrícola nas terras férteis de Canaã."
        ],
        "D",
        "O monoteísmo hebraico fundou-se na ética: a fé genuína media-se pela retidão, justiça com os necessitados e integridade social, e não por sacrifícios mágicos."
    ),
    # q26 - Gab B
    (
        "Na Grécia Antiga, não existia um livro sagrado único com dogmas obrigatórios. Como os mitos sobre os deuses eram transmitidos?",
        [
            "Por policiais que vigiavam as conversas das pessoas dentro das casas de família.",
            "Pela poesia épica de autores como Homero, peças de teatro e tradição oral livre.",
            "Exclusivamente por cartas diplomáticas enviadas pelos reis da Pérsia no inverno.",
            "Por máquinas de som que tocavam discursos nas praças públicas de Atenas.",
            "Através de exames escolares obrigatórios realizados uma vez por semana pelos juízes."
        ],
        "B",
        "A religiosidade grega era aberta e plural; poetas como Homero e Hesíodo, juntamente com o teatro cívico, recriavam livremente as histórias míticas."
    ),
    # q27 - Gab D
    (
        "Por que o mito de Gilgamesh, ao narrar a busca frustrada pela imortalidade, tinha um profundo valor educativo para os mesopotâmicos?",
        [
            "Porque ensinava os soldados a fugirem de todas as batalhas para não se machucarem.",
            "Porque convencia as pessoas a abandonarem as cidades e viverem isoladas nas florestas.",
            "Porque prometia que qualquer cidadão podia virar um deus se bebesse água dos canais.",
            "Porque ensinava a aceitar a condição mortal e a buscar a dignidade nas obras e na memória.",
            "Porque provava que os heróis antigos eram imortais e nunca envelheciam na história."
        ],
        "D",
        "A epopeia ensinava que a imortalidade física é inalcançável para os seres humanos, cabendo ao indivíduo construir um legado de honra, sabedoria e boas ações."
    ),
    # q28 - Gab A
    (
        "Se um homem egípcio tivesse sido desonesto no comércio e violado a Maat, o que ele temia que acontecesse no Tribunal de Osíris?",
        [
            "Que seu coração ficasse mais pesado que a pena e fosse devorado pelo monstro Ammit.",
            "Que o Faraó o obrigasse a governar o Egito por mais cinquenta anos seguidos no palácio.",
            "Que os juízes celestes o transformassem em uma estátua de ouro maciço na praça.",
            "Que as águas do Rio Nilo secassem imediatamente debaixo de seus pés no tribunal.",
            "Que ele ganhasse de presente uma fazenda fértil nos campos verdejantes do além."
        ],
        "A",
        "O julgamento moral egípcio previa a aniquilação definitiva da alma cujo coração fosse reprovado na pesagem ética contra a pena da verdade."
    ),
    # q29 - Gab C
    (
        "Como a grande procissão das Panateneias reforçava a identidade cívica dos moradores da cidade de Atenas?",
        [
            "Ao separar os ricos dos pobres para que ninguém conversasse durante o festival sagrado.",
            "Ao proibir a participação de mulheres e jovens nas homenagens à padroeira da cidade.",
            "Ao reunir todos os setores sociais em torno da deusa patrona e celebrar a glória da cidade.",
            "Ao obrigar todos os cidadãos a se mudarem para a cidade de Esparta após os banquetes.",
            "Ao exigir que todos os moradores queimassem suas casas de madeira no final da festa."
        ],
        "C",
        "As festividades cívico-religiosas funcionavam como momento de coesão comunitária, onde toda a pólis reafirmava seu orgulho de pertencimento e união cívica."
    ),
    # q30 - Gab E
    (
        "Por que as sinagogas surgiram como novos centros de culto e encontro para o povo judeu durante o Exílio na Babilônia?",
        [
            "Porque os governantes da Mesopotâmia doaram palácios de mármore para os cativos hebreus.",
            "Porque os judeus decidiram que não queriam mais ler a Torá nem guardar os mandamentos.",
            "Porque os templos de pedra de Jerusalém foram reconstruídos pelos próprios babilônios.",
            "Porque os sacerdotes queriam criar locais para vender animais silvestres nas feiras.",
            "Porque o Templo de Jerusalém fora destruído, exigindo locais para oração e estudo comunitário."
        ],
        "E",
        "A destruição do templo físico impulsionou a criação de espaços locais de estudo das escrituras e oração comunitária (as sinagogas), preservando a fé na diáspora."
    ),
    # q31 - Gab C
    (
        "Analise a seguinte afirmação: 'A religião na Antiguidade era inseparável da política'. Qual fato histórico confirma essa afirmação?",
        [
            "Os generais antigos proibiam qualquer menção a deuses antes de entrarem nas batalhas.",
            "Os camponeses não pagavam tributos e governavam as cidades sem nenhuma lei sagrada.",
            "Os governantes afirmavam governar em nome dos deuses ou eram vistos como divindades vivas.",
            "Todas as leis antigas eram aprovadas por votação secreta em assembleias sem templos.",
            "Os reis eram obrigados a viver disfarçados de camponeses para não ofender as pessoas."
        ],
        "C",
        "A teocracia e a legitimação sacra do poder demonstram que governantes antigos fundamentavam sua autoridade na vontade e no favor das divindades."
    ),
    # q32 - Gab A
    (
        "Qual era o papel desempenhado pelos festivais e sacrifícios nos pátios externos dos templos gregos?",
        [
            "Promover a integração da comunidade por meio da partilha de carne assada e orações cívicas.",
            "Esconder as estátuas dos deuses para que ninguém soubesse quem era o protetor da pólis.",
            "Impedir que os camponeses e artesãos participassem da vida cultural da cidade-estado.",
            "Fazer com que as pessoas sentissem medo dos deuses e não saíssem de suas casas à noite.",
            "Destruir os alimentos colhidos para evitar que a população fizesse feiras no mercado."
        ],
        "A",
        "Os banquetes públicos que se seguiam aos sacrifícios distribuíam carne à população e reforçavam a solidariedade e a pertença à comunidade cívica."
    ),
    # q33 - Gab E
    (
        "Por que os sacerdotes ocupavam posições de imenso prestígio nas sociedades da Mesopotâmia e do Egito?",
        [
            "Porque eles eram os únicos homens fortes capazes de remar barcos contra a correnteza.",
            "Porque eles viajavam para terras congeladas procurando mamutes gigantes no inverno.",
            "Porque eles não pagavam impostos e viviam isolados sem falar com os governantes reais.",
            "Porque eles fabricavam armas de plástico usadas pelos soldados nas muralhas urbanas.",
            "Porque dominavam a escrita, interpretavam a vontade dos deuses e administravam os templos."
        ],
        "E",
        "O domínio do saber sagrado, da escrita, da astronomia e da gestão dos celeiros dos templos colocava a casta sacerdotal no topo da hierarquia social antiga."
    ),
    # q34 - Gab B
    (
        "Como a ideia de julgamento moral no pós-morte (como no Egito) influenciava o comportamento das pessoas na sociedade dos vivos?",
        [
            "Fazendo com que as pessoas cometessem mais roubos, pois sabiam que seriam perdoadas.",
            "Incentivando a prática da justiça, respeito aos vizinhos e honestidade para salvar a alma.",
            "Obrigando todos os moradores a pararem de trabalhar nas plantações de linho e cevada.",
            "Fazendo com que os camponeses quebrassem todos os canais de irrigação nas enchentes.",
            "Eliminando completamente a necessidade de ter juízes e leis civis nas cidades do reino."
        ],
        "B",
        "A perspectiva de uma prestação de contas moral perante os deuses funcionava como um poderoso freio ético, valorizando a retidão e a justiça no cotidiano."
    ),
    # q35 - Gab D
    (
        "O que o panteão politeísta revelava sobre a forma como os povos antigos organizavam a sociedade?",
        [
            "Que todas as pessoas realizavam exatamente o mesmo trabalho e ganhavam a mesma coisa.",
            "Que a sociedade antiga era formada apenas por guerreiros que não sabiam plantar grãos.",
            "Que ninguém na cidade respeitava as autoridades civis nem cumpria os contratos comerciais.",
            "Que a divisão das funções dos deuses espelhava a especialização e hierarquia da própria cidade.",
            "Que os povos antigos preferiam viver como caçadores nômades sem habitação permanente."
        ],
        "D",
        "A especialização funcional dos deuses (agricultura, guerra, artes, justiça) refletia e legitimava a própria divisão social e profissional do mundo urbano."
    ),
    # q36 - Gab D
    (
        "Se um povo antigo perdesse uma guerra contra uma cidade vizinha, o que costumava acontecer com suas crenças religiosas no politeísmo?",
        [
            "O povo derrotado esquecia imediatamente a fala humana e parava de se comunicar.",
            "Todas as estátuas da cidade vencedora eram destruídas pelos próprios generais vencedores.",
            "O povo vencedor abandonava seus deuses e passava a adorar apenas os deuses dos vencidos.",
            "Muitas vezes os deuses da cidade vencedora eram somados ou respeitados ao lado dos locais.",
            "Todas as religiões do mundo eram extintas e ninguém mais podia construir templos."
        ],
        "D",
        "O politeísmo antigo era flexível e assimilador: deuses de cidades conquistadas podiam ser incorporados ao panteão imperial ou integrados a rituais comuns."
    ),
    # q37 - Gab B
    (
        "Por que o relato do Dilúvio presente na Epopeia de Gilgamesh e em outras tradições antigas era tão significativo para os povos do Oriente Médio?",
        [
            "Porque os povos antigos queriam navegar em pranchas sobre ondas gigantes do mar aberto.",
            "Porque refletia a memória traumática de enchentes devastadoras que assolavam os vales dos rios.",
            "Porque os reis queriam convencer a população a não beber água doce das fontes naturais.",
            "Porque provava que nunca chovia na região do Crescente Fértil durante o ano inteiro.",
            "Porque era uma história contada apenas para fazer as crianças dormirem nos acampamentos."
        ],
        "B",
        "O arquétipo do dilúvio condensava as memórias coletivas reais de inundações catastróficas dos rios Tigre e Eufrates, integradas à pedagogia mítica."
    ),
    # q38 - Gab E
    (
        "Em que sentido a preservação da Torá e das memórias orais serviu como instrumento de sobrevivência para o povo hebreu?",
        [
            "Permitiu aos hebreus construir navios de guerra para conquistar todos os países vizinhos.",
            "Fez com que os hebreus esquecessem sua história e adotassem os deuses da Mesopotâmia.",
            "Garantiu que todas as famílias recebessem sacas de ouro doadas pelo rei babilônico.",
            "Substituiu a necessidade de ter leis escritas e permitiu que cada um fizesse o que quisesse.",
            "Manteve a identidade e o sentimento de comunidade mesmo quando perderam seu território físico."
        ],
        "E",
        "O texto sagrado e as memórias partilhadas funcionaram como uma 'pátria portátil', assegurando a continuidade cultural dos judeus sem território soberano."
    ),
    # q39 - Gab C
    (
        "Como a arquitetura monumental dos templos antigos (como o Partenon ou Zigurates) utilizava a geometria e a estética?",
        [
            "Construindo prédios tortos de propósito para que parecessem abrigos de caçadores nômades.",
            "Usando materiais frágeis que quebravam no primeiro dia de chuva para não acumular bens.",
            "Aplicando proporções simétricas e grandiosas para materializar o sagrado e a harmonia cósmica.",
            "Evitando qualquer tipo de coluna ou escultura para que os templos ficassem invisíveis.",
            "Pintando os templos inteiramente de preto para que ninguém pudesse encontrá-los na cidade."
        ],
        "C",
        "A arquitetura sagrada mobilizava técnicas avançadas de cantaria, simetria e proporção estética para expressar a ordem divina e o prestígio da comunidade."
    ),
    # q40 - Gab A
    (
        "Qual é a importância pedagógica de compreender a diversidade de crenças na Antiguidade nos dias de hoje?",
        [
            "Promover o respeito à pluralidade cultural e combater a intolerância religiosa contemporânea.",
            "Ensinar que apenas uma cultura antiga possuía sabedoria e todas as outras eram atrasadas.",
            "Obrigar todas as escolas a construírem templos de mármore dedicados aos deuses gregos.",
            "Provar que os seres humanos modernos não precisam estudar história nem ler livros antigos.",
            "Demonstrar que a religião sempre foi um motivo exclusivo de violência e destruição de povos."
        ],
        "A",
        "O estudo histórico das religiões antigas desenvolve a empatia histórica, valoriza a diversidade do patrimônio imaterial da humanidade e combate o preconceito."
    ),
]

# 20 Questões Difíceis (q41-q60) - Situações-problema investigativas em 2 etapas lógicas
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, D, C, E, B, C, E, D, A, C, D, A, E, B, D, A, E, B, C
q_dificeis = [
    # q41 - Gab A
    (
        "Arqueólogos encontraram em um túmulo egípcio de 3.500 anos um corpo com bandagens de linho, potes com natrão, amuletos de escaravelho e um papiro com o Livro dos Mortos. Que crença fundamental esses achados comprovam?",
        [
            "A crença de que a alma continuava viva no além e dependia do corpo preservado.",
            "A certeza de que a vida acabava para sempre no momento da morte do corpo físico.",
            "O costume de doar todos os bens para mercadores estrangeiros que viajavam pelo rio.",
            "A recusa dos egípcios em acreditar em deuses protetores ou tribunais sagrados.",
            "A intenção de assustar agricultores que trabalhassem na colheita da cevada vizinha."
        ],
        "A",
        "**Etapa 1:** A desidratação com natrão e as bandagens de linho comprovam a prática metódica da mumificação funerária.\n- **Etapa 2:** O papiro do Livro dos Mortos e os amuletos destinavam-se a guiar a alma até o Tribunal de Osíris, atestando a fé firme na vida eterna."
    ),
    # q42 - Gab B
    (
        "Um viajante grego visitou o Egito e ficou impressionado ao ver uma estátua de Anúbis com cabeça de chacal e corpo humano. Como um sacerdote egípcio explicaria esse formato ao estrangeiro?",
        [
            "Dizendo que os egípcios não sabiam desenhar seres humanos e erravam nas estátuas.",
            "Explicando que a forma combina a inteligência humana com as virtudes e instintos do animal.",
            "Afirmando que todos os deuses eram monstros perigosos que atacavam as aldeias no escuro.",
            "Dizendo que o chacal era um animal que construía pirâmides de pedra no deserto seco.",
            "Explicando que a estátua foi deixada por engano no templo por pescadores do Nilo."
        ],
        "B",
        "**Etapa 1:** O antropozoomorfismo egípcio não resultava de inabilidade artística, mas de uma profunda linguagem simbólica e teológica.\n- **Etapa 2:** A cabeça de chacal remetia ao animal que rondava necrópoles no deserto, conferindo ao deus Anúbis o poder de proteger e guiar os mortos com sagacidade."
    ),
    # q43 - Gab D
    (
        "Durante o cativeiro na Babilônia, cercados por majestosos zigurates do deus Marduk, os líderes judeus proibiram seus jovens de participarem dos festivais babilônicos. Qual era o objetivo estratégico dessa proibição?",
        [
            "Permitir que os jovens dormissem mais horas para trabalharem nas obras dos diques.",
            "Fazer com que os governantes babilônicos se sentissem ofendidos e entrassem em guerra.",
            "Obrigar as famílias a comprarem roupas de luxo feitas com fios de seda importados.",
            "Preservar o monoteísmo e a identidade étnico-cultural, evitando a assimilação pelo império.",
            "Garantir que os judeus esquecessem a língua hebraica e adotassem costumes estrangeiros."
        ],
        "D",
        "**Etapa 1:** A integração nos cultos politeístas imperiais implicava a dissolução dos vínculos comunitários e a perda da fé ancestral hebraica.\n- **Etapa 2:** A recusa da idolatria e o isolamento cerimonial garantiram a coesão do grupo, assegurando a sobrevivência cultural do Judaísmo na diáspora."
    ),
    # q44 - Gab C
    (
        "Dois amigos debatiam sobre a Grécia Antiga: um dizia que os deuses eram perfeitos e o outro dizia que erravam como os homens. Quem estava correto de acordo com a mitologia grega?",
        [
            "O primeiro, pois os deuses olímpicos nunca sentiram raiva, inveja ou paixões mundanas.",
            "Nenhum dos dois, pois os gregos não tinham deuses e acreditavam apenas em máquinas a vapor.",
            "O segundo, pois o antropomorfismo grego atribuía aos deuses defeitos e virtudes humanas.",
            "O primeiro, pois a religião grega tinha mandamentos rígidos que proibiam os deuses de errar.",
            "Nenhum dos dois, pois os deuses gregos eram apenas animais mudos que viviam no mar profundo."
        ],
        "C",
        "**Etapa 1:** As narrativas de Homero e Hesíodo apresentam divindades com características físicas e comportamentais intensamente humanizadas.\n- **Etapa 2:** Os deuses do Monte Olimpo disputavam poder, apaixonavam-se, vingavam-se e erravam, confirmando a perspectiva do segundo debatedor."
    ),
    # q45 - Gab E
    (
        "Em um papiro egípcio, um camponês declarou diante dos juízes divinos: 'Nunca desviei a água do canal do meu vizinho nem usei medidas falsas de cevada'. O que essa declaração revela sobre a religião da época?",
        [
            "Que a religião egípcia não tinha nenhuma ligação com o comportamento das pessoas na terra.",
            "Que os camponeses eram proibidos de usar água para irrigar suas lavouras de cereais.",
            "Que os juízes divinos aceitavam subornos em prata para perdoar qualquer tipo de crime.",
            "Que no Antigo Egito as medidas comerciais eram inventadas todos os dias no mercado.",
            "Que a salvação espiritual dependia diretamente do cumprimento de deveres morais e sociais."
        ],
        "E",
        "**Etapa 1:** A confissão negativa no Tribunal de Osíris versava sobre condutas éticas cotidianas (solidariedade hídrica, honestidade nas trocas, respeito à vida).\n- **Etapa 2:** Isso evidencia que a religiosidade egípcia operava como fundamento de ordem moral, vinculando a felicidade no além à retidão cívica terrena."
    ),
    # q46 - Gab B
    (
        "Ao escavar as ruínas de uma cidade-estado suméria, arqueólogos encontraram um grande Zigurate no centro da vila e pequenas casas simples ao redor. O que essa disposição espacial comprova?",
        [
            "Que a cidade foi construída sem nenhum plano e as pessoas moravam onde queriam.",
            "A centralidade da religião e do poder sacerdotal na organização social e urbana.",
            "Que o Zigurate era uma montanha natural de pedra que já existia antes das pessoas.",
            "Que os sacerdotes sumérios eram escravizados que não tinham autoridade política.",
            "Que os moradores da cidade não praticavam a agricultura e compravam comida fora."
        ],
        "B",
        "**Etapa 1:** A imponência física e a posição central do Zigurate dominando o tecido urbano revelam seu papel como polo orientador da comunidade.\n- **Etapa 2:** O templo articulava a vida religiosa, econômica e administrativa da cidade-estado, materializando a hierarquia teocrática suméria."
    ),
    # q47 - Gab C
    (
        "Por que o festival das Panateneias exigia que as jovens tecelãs bordassem um novo manto (peplos) para a deusa Atena a cada quatro anos?",
        [
            "Porque a estátua de madeira da deusa sentia frio durante o inverno rigoroso da Grécia.",
            "Porque os atenienses tinham excesso de lã e precisavam queimar tecidos nos altares do templo.",
            "Porque o ato de tecer e presentear a deusa renovava simbolicamente a aliança de proteção cívica.",
            "Porque a cidade de Atenas era governada por tecelãs que proibiam outros trabalhos na pólis.",
            "Porque as leis gregas mandavam que todas as estátuas fossem escondidas debaixo de panos."
        ],
        "C",
        "**Etapa 1:** O trabalho coletivo de tecelagem pelas ergastinas mobilizava famílias e destacava a excelência da produção artesanal feminina ateniense.\n- **Etapa 2:** A entrega ritual do peplos consagrado renovava os laços de gratidão e fidelidade entre a pólis e sua padroeira sagrada, reforçando a identidade coletiva."
    ),
    # q48 - Gab E
    (
        "Um pesquisador comparou a Epopeia de Gilgamesh com narrativas de outros povos e notou que várias culturas antigas possuíam relatos de grandes inundações. O que explica essa semelhança?",
        [
            "Todas as histórias foram escritas pela mesma pessoa em um computador antigo de madeira.",
            "Os povos antigos copiavam uns dos outros porque não sabiam inventar histórias novas.",
            "A Terra era uma única ilha de pedra onde chovia apenas dez minutos uma vez por ano.",
            "Nenhum povo antigo conhecia rios ou mares e inventava histórias sobre água por medo.",
            "As civilizações ribeirinhas vivenciaram cheias traumáticas reais que marcaram a memória coletiva."
        ],
        "E",
        "**Etapa 1:** Os primeiros grandes núcleos civilizatórios assentaram-se em planícies aluviais periodicamente sujeitas a enchentes violentas e repentinas.\n- **Etapa 2:** Essa experiência geográfica comum gerou memórias de desastres que foram mitologicamente elaboradas no arquétipo narrativo do grande dilúvio."
    ),
    # q49 - Gab D
    (
        "Por que o monoteísmo dos hebreus pode ser considerado uma ruptura profunda com o modo de pensar de outras sociedades do Oriente Médio?",
        [
            "Porque os hebreus defendiam que cada cidade devia ter seu próprio deus particular.",
            "Porque os hebreus aceitavam todos os ídolos e estátuas de ouro dos deuses babilônicos.",
            "Porque os hebreus não tinham leis morais e permitiam qualquer tipo de vingança privada.",
            "Porque propôs um Deus único, transcendente e universal, rompendo com o culto a múltiplos deuses.",
            "Porque os hebreus diziam que os reis podiam ser adorados como deuses vivos na Terra."
        ],
        "D",
        "**Etapa 1:** As civilizações vizinhas do Crescente Fértil estruturavam-se em panteões politeístas locais, ídolos visíveis e sacralização dos governantes.\n- **Etapa 2:** Ao afirmar um Deus único, invisível, soberano sobre todo o cosmos e exigente de justiça moral, os hebreus inauguraram uma matriz teológica inédita."
    ),
    # q50 - Gab A
    (
        "Em Atenas, o Partenon foi erguido na Acrópole com mármore branco e colunas perfeitamente simétricas. Que valores da cultura grega clássica essa obra reflete?",
        [
            "A busca pela harmonia racional, beleza geométrica e exaltação cívica da pólis.",
            "O medo obsessivo de monstros marítimos que podiam atacar as montanhas da cidade.",
            "A obrigação de construir templos escuros e sem janelas para que ninguém entrasse.",
            "A falta de pedras duras na região, exigindo o uso de blocos de barro cozido ao sol.",
            "A intenção de copiar exatamente as pirâmides egípcias construídas no deserto arenoso."
        ],
        "A",
        "**Etapa 1:** A arquitetura do Partenon aplicou cálculos matemáticos refinados (proporções ópticas, simetria das colunas) para alcançar equilíbrio visual.\n- **Etapa 2:** O monumento sintetizava os ideais gregos clássicos de racionalidade estética, devoção religiosa e orgulho da democracia ateniense."
    ),
    # q51 - Gab C
    (
        "Se um faraó egípcio sofresse derrotas militares e o Nilo enfrentasse secas consecutivas, como o povo interpretava essa crise teocrática?",
        [
            "Como prova de que os egípcios deviam parar de cultivar cereais e comer areia seca.",
            "Como certeza de que o Faraó era um rei moderno que não precisava dos deuses protetores.",
            "Como sinal de perda da harmonia cósmica (Maat) e enfraquecimento do favor dos deuses.",
            "Como um aviso para derrubar todas as pirâmides e templos construídos no império.",
            "Como um motivo de grande alegria e comemoração em todas as províncias ribeirinhas."
        ],
        "C",
        "**Etapa 1:** A autoridade do Faraó apoiava-se na sua função de elo sagrado que mantinha o equilíbrio da ordem natural e social (Maat).\n- **Etapa 2:** Desastres ecológicos ou derrotas bélicas eram interpretados como ruptura cósmica, abalando a legitimidade espiritual e política do soberano."
    ),
    # q52 - Gab D
    (
        "Por que os templos antigos acumulavam tantas riquezas, terras agricultáveis e rebanhos sob sua administração?",
        [
            "Porque os sacerdotes compravam mercadorias de luxo para viajar pelo mundo todo ano.",
            "Porque as estátuas dos deuses precisavam comer alimentos sólidos todos os dias à noite.",
            "Porque os templos eram bancos privados que pertenciam a mercadores estrangeiros livres.",
            "Porque recebiam doações e tributos para custear festivais, alimentar necessitados e manter obras.",
            "Porque os governantes proibiam os camponeses de guardarem sementes em suas próprias casas."
        ],
        "D",
        "**Etapa 1:** Na economia antiga, o templo funcionava como instituição de redistribuição de excedentes e polo de seguridade social.\n- **Etapa 2:** O patrimônio acumulado sustentava o funcionalismo sacro, financiava oficinas artesanais e supria rações à população em momentos de calamidade."
    ),
    # q53 - Gab A
    (
        "Ao comparar o mito de Osíris no Egito com a agricultura local, que analogia pode ser estabelecida pelo historiador?",
        [
            "A morte e o renascimento do deus refletem a semente enterrada que germina na colheita.",
            "O deus Osíris ensinou os animais selvagens a não beberem água do Rio Nilo no verão.",
            "A deusa Ísis usou máquinas de metal para colher todo o trigo em menos de cinco minutos.",
            "O mito foi criado para convencer os agricultores a queimarem suas ferramentas de pedra.",
            "A história de Osíris não tinha nenhuma relação com o plantio nem com as cheias fluviais."
        ],
        "A",
        "**Etapa 1:** O mito relata a morte corporal de Osíris, seu enterro e posterior ressurgimento glorioso no reino espiritual do além.\n- **Etapa 2:** Essa narrativa funciona como espelho poético do ciclo do trigo: a semente sepultada na lama fértil ressurge como alimento vital para a sociedade."
    ),
    # q54 - Gab E
    (
        "Um texto escolar afirma: 'Os povos politeístas eram ingênuos por acreditarem em muitos deuses'. Por que esse julgamento comete anacronismo e etnocentrismo?",
        [
            "Porque todos os povos da Antiguidade eram na verdade cientistas que usavam microscópios.",
            "Porque o politeísmo foi inventado no século XX por historiadores que visitavam museus.",
            "Porque os povos antigos não acreditavam em nada e construíam templos apenas por esporte.",
            "Porque os deuses politeístas eram pessoas reais de carne e osso que andavam pelas cidades.",
            "Porque julga culturas passadas com critérios de hoje, ignorando a riqueza de suas cosmologias."
        ],
        "E",
        "**Etapa 1:** O anacronismo e o etnocentrismo projetam valores de uma época ou cultura sobre povos de outros contextos históricos.\n- **Etapa 2:** O politeísmo antigo constituiu um complexo e sofisticado sistema de explicação do mundo natural e ordenação moral de grandes civilizações."
    ),
    # q55 - Gab B
    (
        "Em um festival mesopotâmico, o rei entrava no santuário do Zigurate e tinha suas insígnias temporariamente retiradas pelo sumo sacerdote. O que esse ritual ensinava?",
        [
            "Que o rei devia abandonar o trono e viver como mendigo nas ruas pelo resto da vida.",
            "Que mesmo o soberano mais poderoso era servo dos deuses e devia governar com justiça.",
            "Que os sacerdotes queriam roubar as joias reais para fugir para a costa do Mediterrâneo.",
            "Que os soldados do exército podiam saquear o palácio durante os dias da celebração.",
            "Que a cidade deixava de ter leis e qualquer crime deixava de ser punido pelos tribunais."
        ],
        "B",
        "**Etapa 1:** O ritual de humilhação temporária do monarca na festa do Akitu na Babilônia reafirmava a supremacia absoluta dos deuses sobre os homens.\n- **Etapa 2:** Ao recuperar a coroa após jurar fidelidade à justiça divina, o rei renovava seu mandato sob a obrigação moral de proteger os fracos."
    ),
    # q56 - Gab D
    (
        "Por que as festividades religiosas da Grécia Antiga incluíam competições poéticas e peças teatrais no mesmo evento dos sacrifícios?",
        [
            "Porque os gregos não sabiam a diferença entre um templo sagrado e um mercado livre de peixes.",
            "Porque os governantes queriam cobrar ingressos caros para enriquecer o tesouro real da pólis.",
            "Porque os atores de teatro eram soldados armados que vigiavam os moradores durante a festa.",
            "Porque a arte, o teatro e a literatura eram compreendidos como formas sagradas de honrar os deuses.",
            "Porque os poetas eram proibidos de escrever livros e só podiam declamar poesias aos gritos."
        ],
        "D",
        "**Etapa 1:** Para a cultura helênica, as artes (teatro trágico e cômico, recital homérico, música) nasceram diretamente vinculadas ao culto dionisíaco e aos deuses.\n- **Etapa 2:** A celebração artística integrava a homenagem sagrada, educava civicamente os cidadãos e engrandecia a memória cultural da pólis."
    ),
    # q57 - Gab A
    (
        "Se um arqueólogo encontrar em uma tumba antiga centenas de estatuetas funerárias chamadas 'ushebtis' no Egito, qual era a finalidade desses objetos?",
        [
            "Trabalhar simbolicamente no lugar do falecido nos campos agrícolas do paraíso de Osíris.",
            "Servir como brinquedos de cerâmica para as crianças que visitassem as pirâmides no verão.",
            "Assustar os ladrões de túmulos fazendo barulhos mágicos durante as noites escuras.",
            "Guardar moedas de prata e ouro que seriam usadas para pagar os barqueiros do Rio Nilo.",
            "Substituir os médicos do palácio real em caso de epidemias de febre na cidade de Mênfis."
        ],
        "A",
        "**Etapa 1:** Os ushebtis ('aqueles que respondem') eram pequenas figuras depositadas nas tumbas acompanhadas de fórmulas mágicas do Livro dos Mortos.\n- **Etapa 2:** Acreditava-se que eles ganhariam vida no além para executar as tarefas agrícolas compulsórias convocadas por Osíris, poupando a alma do indivíduo."
    ),
    # q58 - Gab E
    (
        "Como a proibição hebraica de representar Deus por imagens moldou a estética e a arte do povo judeu?",
        [
            "Fez com que os judeus abandonassem a língua escrita e não produzissem nenhuma arte.",
            "Obrigou os artistas judeus a esculpirem apenas animais selvagens de pedra dura.",
            "Levou os judeus a destruírem todos os livros de história e rolos de pergaminho sagrado.",
            "Fez com que as sinagogas fossem decoradas exclusivamente com estátuas de faraós egípcios.",
            "Direcionou a criatividade para a caligrafia sagrada, estudo textual, música e poesia."
        ],
        "E",
        "**Etapa 1:** A interdição da escultura antropomórfica divina (aniconismo) inibiu o florescimento da estatuária e pintura figurativa de culto.\n- **Etapa 2:** Em contrapartida, estimulou intensamente o cultivo da palavra escrita, a arte da cópia caligráfica da Torá, a hinologia e a reflexão moral."
    ),
    # q59 - Gab B
    (
        "Dois historiadores analisam monumentos antigos: um estuda pirâmides egípcias e o outro estuda templos da Acrópole grega. Qual é a principal semelhança entre eles?",
        [
            "Ambos foram construídos de madeira leve para serem desmontados e transportados todos os meses.",
            "Ambos materializam na paisagem as crenças, valores e identidades coletivas de suas civilizações.",
            "Ambos eram utilizados exclusivamente como prisões para trancar camponeses que deviam impostos.",
            "Ambos foram desenhados pelos mesmos arquitetos que viajavam em carros velozes no mar.",
            "Nenhum dos dois tinha ligação com a religião nem com o poder político de seus governantes."
        ],
        "B",
        "**Etapa 1:** Tanto as pirâmides do planalto de Gizé quanto os templos de mármore de Atenas consumiram recursos materiais e talentos de ponta de suas épocas.\n- **Etapa 2:** Essas edificações monumentais funcionavam como monumentos identitários que expressavam a cosmologia, o poder cívico e a fé de suas sociedades."
    ),
    # q60 - Gab C
    (
        "Considere a seguinte reflexão: 'A cultura de um povo antigo sobrevive através dos vestígios materiais e imateriais que ele deixou'. Qual exemplo comprova essa reflexão?",
        [
            "A extinção completa de todas as línguas e memórias dos povos da Antiguidade Oriental.",
            "A proibição contemporânea de ler livros como a Bíblia, a Odisseia ou a Epopeia de Gilgamesh.",
            "A preservação de mitos, filosofias, leis escritas e monumentos que continuam nos inspirando hoje.",
            "A destruição total de todas as cidades antigas sem que nenhum vaso de cerâmica fosse salvo.",
            "A certeza de que as culturas antigas não tinham nenhuma sabedoria útil para o ser humano moderno."
        ],
        "C",
        "**Etapa 1:** A cultura humana não desaparece com o fim físico de seus criadores; ela se perpetua por monumentos, tradições orais, mitos e textos preservados.\n- **Etapa 2:** O estudo contemporâneo dessas matrizes históricas mantém viva a memória coletiva e enriquece o patrimônio cultural de toda a humanidade."
    ),
]

def formatar_questao(num, enunciado, alts, gab, resolucao, nivel):
    tag = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: {nivel} | objeto: {slug_objeto} -->"
    linhas = [tag, f"### Questão {num}", enunciado, ""]
    letras = ["A", "B", "C", "D", "E"]
    for l, texto in zip(letras, alts):
        linhas.append(f"- ({l}) {texto}")
    linhas.append("")
    if nivel == "dificil":
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        for line in resolucao.split("\n"):
            linhas.append(f"> {line}" if line else ">")
    else:
        linhas.append(f"> **Gabarito:** Alternativa ({gab}). {resolucao}")
    linhas.append("")
    return "\n".join(linhas)

def gerar_conteudo():
    linhas = []
    # Frontmatter
    linhas.append("---")
    linhas.append('série: "5º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "História"')
    linhas.append('unidade_temática: "Povos e culturas: meu lugar no mundo e meu grupo social"')
    linhas.append('objeto_de_conhecimento: "O papel das religiões e da cultura para a formação dos povos antigos"')
    linhas.append('habilidades: "EF05HI03"')
    linhas.append('ebook_fonte: "content/fundamental-1/5-ano/historia/cap-03-papel-religioes-cultura-povos-antigos/ebooks/ef05hi03.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["Religião Antiga", "Politeísmo", "Monoteísmo", "Mitologia", "Cultura e Identidade", "Vida após a Morte", "Zigurates e Templos"]')
    linhas.append('fonte_bibliografica: "Eliade (1992), Vernant (2006), Armstrong (2008), Funari (2001), Brasil/MEC - BNCC (2018)"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios Homologada: O Papel das Religiões e da Cultura para a Formação dos Povos Antigos\n")

    linhas.append("## Nível Básico (Questões 01-20)\n")
    for idx, (enun, alts, gab, res) in enumerate(q_basicas, 1):
        linhas.append(formatar_questao(idx, enun, alts, gab, res, "basico"))

    linhas.append("## Nível Intermediário (Questões 21-40)\n")
    for idx, (enun, alts, gab, res) in enumerate(q_intermediarias, 21):
        linhas.append(formatar_questao(idx, enun, alts, gab, res, "intermediario"))

    linhas.append("## Nível Difícil (Questões 41-60)\n")
    for idx, (enun, alts, gab, res) in enumerate(q_dificeis, 41):
        linhas.append(formatar_questao(idx, enun, alts, gab, res, "dificil"))

    linhas.append("## Referências Bibliográficas\n")
    linhas.append("- ARMSTRONG, Karen. Uma História de Deus: Quatro mil anos de busca do Judaísmo, Cristianismo e Islamismo. 3. ed. Rio de Janeiro: Companhia das Letras, 2008.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018.")
    linhas.append("- ELIADE, Mircea. O Sagrado e o Profano: A essência das religiões. 2. ed. São Paulo: Martins Fontes, 1992.")
    linhas.append("- FUNARI, Pedro Paulo Abreu. Grécia e Roma: Vida pública e vida privada. 2. ed. São Paulo: Contexto, 2001.")
    linhas.append("- VERNANT, Jean-Pierre. Mito e Sociedade na Grécia Antiga. 4. ed. Rio de Janeiro: José Olympio, 2006.\n")

    return "\n".join(linhas)

def testar_e_validar():
    conteudo = gerar_conteudo()
    
    # Validação prévia de guardrails
    gabs = [g.upper() for g in re.findall(r'\*\*Gabarito:\*\*\s*(?:Alternativa\s*)?\(?([A-Ea-e])\)?', conteudo)]
    print(f"Total de gabaritos encontrados: {len(gabs)}")
    contagem = Counter(gabs)
    print(f"Distribuição de gabaritos: {contagem}")
    assert len(gabs) == 60, f"Erro: esperava 60 gabaritos, encontrou {len(gabs)}"
    for letra in ['A', 'B', 'C', 'D', 'E']:
        assert 8 <= contagem[letra] <= 16, f"Desbalanceamento na letra {letra}: {contagem[letra]}"
    
    # Streak check
    streak = 1
    max_streak = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 1
    print(f"Maior repetição consecutiva de gabarito: {max_streak}")
    assert max_streak <= 3, f"Erro: streak maior que 3 ({max_streak})"

    # Caracteres
    blocos = re.split(r'### Questão \d+', conteudo)[1:]
    for i, bloco in enumerate(blocos, 1):
        bloco_sem_tag = re.sub(r'<!--.*?-->', '', bloco, flags=re.DOTALL).strip()
        match_enun = re.search(r'^(.*?)(?=\n\s*(?:\*\*|-)?\s*\(?[aA][\)\.])', bloco_sem_tag, re.DOTALL)
        enun = match_enun.group(1).strip() if match_enun else bloco_sem_tag.split('\n\n')[0].strip()
        if len(enun) > 340:
            print(f"[ALERTA] Enunciado q{i:02d} longo: {len(enun)} chars: {enun}")
            assert len(enun) <= 340
        alts = re.findall(r'^\s*(?:\*\*|-)?\s*\(?[a-eA-E][\)\.]\)?\*?\*?\s*(.+)$', bloco_sem_tag, re.MULTILINE)
        for idx_alt, alt in enumerate(alts[:5]):
            if len(alt.strip()) > 150:
                print(f"[ALERTA] Alt q{i:02d} ({idx_alt}) longa: {len(alt.strip())} chars: {alt}")
                assert len(alt.strip()) <= 150

    dir_base = os.path.dirname(os.path.abspath(__file__))
    caminho_validador = os.path.join(dir_base, "validador_educamob.py")
    caminho_temp_abs = os.path.join(dir_base, arquivo_temporario)
    caminho_dest_abs = os.path.join(dir_base, caminho_final)

    with open(caminho_temp_abs, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho temporário gravado.")

    cmd = ["python", caminho_validador, caminho_temp_abs, caminho_dest_abs]
    print(f"Executando validador oficial...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=dir_base)
    print("SAÍDA DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"FALHA NO VALIDADOR: exit code {res.returncode}")
    print("Sucesso absoluto na validação e homologação do Capítulo 03!")

if __name__ == "__main__":
    testar_e_validar()

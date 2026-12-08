# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 7º Ano - Capítulo 15
Habilidade: EF07CI16
Objeto: Teoria da deriva continental e a complementaridade das costas atlânticas
Destino: content/fundamental-2/7-ano/ciencias/cap-15-deriva-continental/ebooks/ef07ci16-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Quem foi o cientista e meteorologista alemão que propôs formalmente em 1912 e publicou em 1915 a Teoria da Deriva Continental?",
        [
            "Alfred Lothar Wegener.",
            "Charles Darwin.",
            "Isaac Newton.",
            "Galileu Galilei.",
            "Albert Einstein."
        ],
        "A",
        "Alfred Wegener publicou em 1915 a obra revolucionária 'A Origem dos Continentes e Oceanos', na qual reuniu evidências multidisciplinares para propor a Teoria da Deriva Continental."
    ),
    (
        "Como se denominava o supercontinente primordial que reunia todas as massas de terra emersas do planeta há cerca de 250 a 300 milhões de anos?",
        [
            "Pangeia.",
            "Atlântida.",
            "Laurásia.",
            "Gondwana.",
            "Pantalassa."
        ],
        "A",
        "Wegener utilizou o termo grego 'Pangeia' (que significa 'Toda a Terra') para designar o colossal bloco continental único que existiu no final do Paleozoico e início do Mesozoico."
    ),
    (
        "Qual era o nome do único e imenso oceano global que circundava o supercontinente Pangeia?",
        [
            "Pantalassa.",
            "Oceano Glacial Ártico.",
            "Mar Mediterrâneo.",
            "Oceano Índico.",
            "Mar Vermelho."
        ],
        "A",
        "Pantalassa (do grego, 'Todos os Mares') era o gigantesco oceano planetário universal que banhava as costas do supercontinente Pangeia."
    ),
    (
        "Quando o supercontinente Pangeia iniciou seu processo de fragmentação, em quais dois grandes continentes setentrional e meridional ele se dividiu inicialmente?",
        [
            "Laurásia ao norte e Gondwana ao sul.",
            "Eurásia a leste e América a oeste.",
            "Groenlândia ao norte e Austrália ao sul.",
            "Ártico ao norte e Antártida ao sul.",
            "Escudo Báltico ao norte e Patagônia ao sul."
        ],
        "A",
        "A Pangeia fraturou-se inicialmente em duas massas continentais gigantescas: Laurásia (América do Norte e Eurásia) no hemisfério norte e Gondwana (América do Sul, África, Índia, Austrália e Antártica) no hemisfério sul."
    ),
    (
        "Qual é a constatação geométrica e cartográfica visual mais imediata que serviu como ponto de partida intuitivo para a hipótese da deriva dos continentes?",
        [
            "O notável encaixe complementar entre o litoral oriental da América do Sul e o litoral ocidental da África.",
            "A forma triangular idêntica entre a península da Flórida e a ilha de Madagascar.",
            "O paralelismo perfeito entre as praias do Japão e as costas rochosas da Noruega.",
            "A semelhança entre o contorno da Austrália e as montanhas geladas do Polo Norte.",
            "O alinhamento retilíneo entre o Rio Amazonas e o Rio Nilo no continente africano."
        ],
        "A",
        "O contorno do leste da América do Sul (com o 'nariz' do Nordeste brasileiro) encaixa-se quase perfeitamente na concavidade do Golfo da Guiné na África Ocidental, como peças de um quebra-cabeça."
    ),
    (
        "Qual fóssil de pequeno réptil carnívoro de água doce do período Permiano foi uma das principais evidências paleontológicas de Wegener para provar a união entre o Brasil e a África?",
        [
            "O Mesosaurus brasiliensis.",
            "O Tyrannosaurus rex.",
            "O Pterodáctilo voador.",
            "O Megalodonte marinho.",
            "O Trilobita cambriano."
        ],
        "A",
        "O Mesosaurus habitou águas doces e calmas no Permiano; seus fósseis ocorrem exclusivamente na Bacia do Paraná (Brasil) e na Bacia de Karoo (sul da África), provando que essas bacias eram contíguas, pois o animal não podia cruzar oceanos salgados a nado."
    ),
    (
        "Qual fóssil de samambaia com grandes sementes pesadas e folhas em forma de língua é encontrado em rochas da mesma idade na América do Sul, África, Índia, Austrália e Antártica?",
        [
            "A Glossopteris.",
            "A Sequóia gigante.",
            "O Pinheiro-do-paraná.",
            "O Eucalipto austral.",
            "A Vitória-régia aquática."
        ],
        "A",
        "A flora fóssil de Glossopteris cobria todo o antigo supercontinente de Gondwana no Paleozoico; suas sementes pesadas não podiam se dispersar pelos ventos através de oceanos abertos."
    ),
    (
        "Como se denominam as rochas sedimentares formadas pela compactação de cascalho e detritos arrastados por antigas geleiras continentais, encontradas por Wegener no Brasil e na África?",
        [
            "Tilitos glaciais.",
            "Basaltos vulcânicos.",
            "Arenitos eólicos secos.",
            "Mármores metamórficos.",
            "Carvões minerais antracitos."
        ],
        "A",
        "Os tilitos e as estrias glaciais em rochas de embasamento comprovam a passagem de geleiras continentais no passado geológico em regiões que hoje se encontram em zonas tropicais quentes."
    ),
    (
        "Por que as marcas de estrias glaciais do final do Paleozoico encontradas no Brasil e na África constituíam um enigma insolúvel para a teoria fixista dos continentes estáticos?",
        [
            "Porque era climaticamente impossível a existência de geleiras continentais nos trópicos quentes enquanto as regiões polares do norte não apresentavam gelo.",
            "Porque as geleiras se moviam em direção ao topo das árvores e não em direção aos vales.",
            "Porque o gelo paleozoico era composto por lava vulcânica incandescente e não por água congelada.",
            "Porque as marcas foram esculpidas com pás de ferro por humanos primitivos há bilhões de anos.",
            "Porque as geleiras causavam a evaporação de todo o oxigênio atmosférico da Terra."
        ],
        "A",
        "A presença de gelo no Brasil, África e Índia tropical há 300 milhões de anos só faz sentido físico se todas essas massas estivessem unidas em torno do Polo Sul geográfico de então, compondo a calota polar de Gondwana."
    ),
    (
        "O que eram as hipotéticas 'pontes terrestres' propostas pelos geólogos tradicionais do início do século XX para tentar justificar a existência de fósseis idênticos em continentes separados?",
        [
            "Faixas estreitas de terra continental que supostamente conectavam os continentes através dos oceanos e que teriam afundado no mar misteriosamente.",
            "Pontes de madeira construídas por dinossauros para migração sazonal entre as praias.",
            "Cabos de aço naturais tecidos por aranhas primitivas que permitiam a travessia de mamíferos.",
            "Formações de nuvens sólidas por onde os animais caminhavam durante os equinócios solares.",
            "Canais submarinos de vidro transparente que protegiam os répteis contra a pressão da água salgada."
        ],
        "A",
        "A geologia do século XIX postulava pontes continentais interoceânicas temporárias; Wegener refutou essa ideia demonstrando que a crosta continental leve (isostasia) não pode simplesmente afundar no manto denso."
    ),
    (
        "Por qual motivo fundamental a comunidade de geólogos e geofísicos da época rejeitou com veemência a teoria de Alfred Wegener nas décadas de 1920 e 1930?",
        [
            "Wegener não conseguiu apresentar uma explicação física e mecânica convincente sobre qual força motriz era capaz de mover os continentes sólidos.",
            "Wegener recusou-se a publicar seus trabalhos em revistas científicas, mantendo segredo sobre seus mapas.",
            "Os fósseis de Mesosaurus foram destruídos por um incêndio antes que outros pesquisadores pudessem examiná-los.",
            "Wegener afirmava que os continentes eram puxados por seres mágicos que habitavam o centro do planeta.",
            "A teoria foi aceita imediatamente e de forma unânime em todos os congressos mundiais de geologia."
        ],
        "A",
        "O calcanhar de Aquiles de Wegener foi o mecanismo motriz: ele sugeriu forças de maré e de fuga dos polos, que cálculos matemáticos da época provaram ser infinitamente fracas para empurrar continentes graníticos através do assoalho rochoso marinho."
    ),
    (
        "Em 1965, o geofísico britânico Sir Edward Bullard comprovou que o encaixe entre a América do Sul e a África é quase 100% perfeito ao utilizar qual contorno cartográfico submarino nos primeiros computadores?",
        [
            "A borda da plataforma continental na profundidade de 1.000 metros de lâmina de água.",
            "A linha da praia na maré baixa em dias de lua nova equatorial.",
            "O limite superior das florestas de manguezais costeiros tropicais.",
            "A profundidade abissal máxima da Fossa das Marianas a 11 km de profundidade.",
            "O topo das dunas de areia litorâneas moldadas pelas tempestades marinhas."
        ],
        "A",
        "Bullard utilizou a cota batimétrica de 1.000 metros (isóbata de 500 braças), que representa a verdadeira borda estrutural da litosfera continental antes do declive para a bacia oceânica profunda, obtendo um acoplamento quase perfeito."
    ),
    (
        "Qual tecnologia desenvolvida durante as guerras mundiais permitiu aos cientistas mapear o relevo submarino detalhado, descobrindo a Dorsal Mesoatlântica?",
        [
            "O sonar (ecobatímetro).",
            "O telescópio espacial de raios gama.",
            "O microscópio eletrônico de varredura.",
            "O sismógrafo de mercúrio líquido.",
            "A máquina de raios X odontológica."
        ],
        "A",
        "O sonar náutico, emitindo ondas sonoras e medindo o tempo de retorno do eco a partir do leito oceânico, permitiu cartografar com precisão o relevo das profundezas oceânicas, revelando a imensa Dorsal Mesoatlântica."
    ),
    (
        "Quem formulou na década de 1960 a Teoria da Expansão do Assoalho Oceânico, demonstrando que o fundo do mar funciona como uma esteira transportadora que carrega os continentes?",
        [
            "Harry Hess.",
            "Alfred Wegener.",
            "Charles Lyell.",
            "James Hutton.",
            "Georges Cuvier."
        ],
        "A",
        "Harry Hess propôs que o magma que sobe nas dorsais cria continuamente novo fundo marinho, expandindo o assoalho oceânico e transportando passivamente os continentes adjacentes."
    ),
    (
        "Como se denomina o estudo das propriedades magnéticas gravadas em minerais de rochas ígneas durante seu resfriamento ao longo das eras geológicas?",
        [
            "Paleomagnetismo.",
            "Termodinâmica quântica.",
            "Estratigrafia radiológica.",
            "Petrologia de raios cósmicos.",
            "Geodésia eletrostática."
        ],
        "A",
        "O paleomagnetismo investiga a orientação e intensidade do campo magnético pretérito da Terra preservado em minerais magnéticos (como a magnetita) em rochas vulcânicas e sedimentares."
    ),
    (
        "O que representam as faixas magnéticas simétricas de polaridade normal e invertida registradas no assoalho oceânico ao longo da Dorsal Mesoatlântica?",
        [
            "O registro fóssil das inversões periódicas do campo magnético da Terra gravado no basalto que se solidificou e expandiu a partir da crista.",
            "Trilhas de ferro derramado por cargueiros que naufragaram durante a Primeira Guerra Mundial.",
            "Pinturas submarinas feitas por civilizações extintas para sinalizar a rota de navegação.",
            "Fendas abertas por terremotos que foram preenchidas por água mineral potável desprovida de ferro.",
            "Marcas deixadas pelas correntes marinhas profundas que desgastaram a areia em faixas paralelas."
        ],
        "A",
        "As anomalias magnéticas em 'código de barras' comprovam a expansão do fundo oceânico: o magma basáltico registra a polaridade magnética do momento em que esfria; conforme se afasta da dorsal simetricamente, novas inversões do campo geram bandas espelhadas."
    ),
    (
        "Qual é a idade aproximada do assoalho oceânico mais antigo encontrado no fundo do Oceano Atlântico em comparação com as rochas continentais mais antigas?",
        [
            "O assoalho oceânico tem menos de 200 milhões de anos, enquanto as rochas continentais ultrapassam 3,8 bilhões de anos.",
            "O assoalho oceânico tem 10 bilhões de anos e as rochas continentais têm apenas cem anos.",
            "Ambas as rochas têm exatamente a mesma idade de 4,5 bilhões de anos em todo o globo.",
            "O assoalho oceânico é mais antigo e formou-se antes do próprio Sistema Solar.",
            "A crosta oceânica não pode ser datada por métodos radiométricos por estar debaixo d'água."
        ],
        "A",
        "O assoalho marinho é geologicamente jovem (máximo de ~180-200 milhões de anos) porque é continuamente reciclado nas zonas de subducção, ao passo que os crátons continentais preservam rochas pré-cambrianas de quase 4 bilhões de anos."
    ),
    (
        "Como a Teoria da Tectônica de Placas finalmente completou e consagrou a hipótese pioneira da Deriva Continental de Wegener?",
        [
            "Demonstrou que os continentes não 'aram' o fundo do mar sozinhos, mas estão integrados em placas litosféricas rígidas movidas por convecção do manto.",
            "Provou que os continentes são massas flutuantes de madeira fóssil que deslizam pelas marés oceânicas.",
            "Confirmou que as pontes terrestres intercontinentais afundaram devido à explosão de vulcões submarinos.",
            "Mostrou que a Terra é totalmente sólida e estática, sem qualquer movimento de massas rochosas.",
            "Provou que o Sol puxa os continentes com forças magnéticas durante as manchas solares."
        ],
        "A",
        "A tectônica de placas solucionou o mecanismo motriz: a litosfera (crosta + manto rígido) é fragmentada em placas que se movem conjuntamente sobre a astenosfera plástica impulsionadas pela convecção mantélica e pela gravidade."
    ),
    (
        "Em qual época do ano e em que local trágico Alfred Wegener faleceu sem ver sua teoria amplamente reconhecida pela ciência?",
        [
            "Em novembro de 1930, durante uma nevasca em uma expedição científica nas geleiras da Groenlândia.",
            "Em 1969, a bordo da espaçonave Apollo 11 ao pousar na superfície da Lua.",
            "Em 1914, em uma trincheira de batalha na França durante a Primeira Guerra Mundial.",
            "Em 1950, em um laboratório universitário em Berlim após receber o Prêmio Nobel.",
            "Em 1880, ao nascer prematuramente em uma cabana de pescadores na costa da África."
        ],
        "A",
        "Wegener morreu aos 50 anos em 1930 nas geleiras congeladas da Groenlândia, durante uma heroica expedição de suprimento a uma estação meteorológica isolada, décadas antes de suas ideias serem consagradas."
    ),
    (
        "Qual fóssil de réptil predador terrestre quadrúpede pesado do período Triássico foi encontrado tanto na América do Sul quanto no sul da África, reforçando a conexão de Gondwana?",
        [
            "O Cynognathus.",
            "O Tubarão-branco.",
            "O Golfinho-rotador.",
            "O Pato selvagem.",
            "O Camelo asiático."
        ],
        "A",
        "O Cynognathus era um réptil sinapsídeo terrestre pesado com cerca de 1,5 metro de comprimento, estritamente adaptado à terra firme, cujos fósseis ocorrem exclusivamente na América do Sul e na África."
    )
]

questoes_intermediarias = [
    (
        "Ao examinar a geologia estrutural das serras costeiras da América do Sul e da África, qual evidência estratigráfica confirmou a metáfora de Wegener das 'páginas rasgadas de um jornal impresso'?",
        [
            "A continuação direta da cadeia montanhosa de dobramentos da Serra de la Ventana (Argentina) na cadeia montanhosa do Cabo (África do Sul), com a mesma idade, tipos de rochas e estilo de deformação tectônica.",
            "O alinhamento perfeito de pirâmides de pedra construídas por civilizações antigas dos dois lados do oceano.",
            "A existência de praias com areia puramente dourada em Salvador e praias de areia verde esmeralda em Luanda.",
            "A ausência de rochas de granito em toda a América do Sul e sua abundância em toda a África Ocidental.",
            "A descoberta de fósseis de baleias modernas enterrados no topo do Pico da Neblina no Amazonas."
        ],
        "A",
        "As estruturas orogênicas paleozoicas da Serra de la Ventana na Argentina interrompem-se no litoral atlântico e continuam com perfeita identidade petrológica e cronológica nas montanhas do Cabo na África do Sul, provando a continuidade orogênica antes do rifteamento."
    ),
    (
        "Por que o princípio físico da Isostasia (equilíbrio de flutuação de blocos crustais de acordo com o Princípio de Arquimedes) inviabilizava a clássica teoria das 'pontes de terra continentais afundadas'?",
        [
            "Porque a crosta continental é constituída predominantemente por rochas graníticas leves (densidade ~2,7 g/cm³), incapazes de afundar espontaneamente no manto silicatado mais denso (~3,3 g/cm³).",
            "Porque os continentes são mais pesados que o núcleo da Terra e afundariam instantaneamente até o centro do globo.",
            "Porque a água do mar empurra qualquer rocha para o alto com força antigravitacional contínua.",
            "Porque as pontes de terra eram formadas por gelo seco que sublimaria antes de atingir o leito marinho.",
            "Porque a gravidade não atua sobre rochas que contenham fósseis de répteis de água doce."
        ],
        "A",
        "Pela isostasia, a crosta continental menos densa 'flutua' sobre o manto de modo similar a um bloco de madeira na água. Um istmo continental de baixa densidade não poderia submergir milhares de metros no manto denso sem a atuação de forças colossais inexistentes no modelo estático."
    ),
    (
        "Considere as seguintes afirmativas sobre a reconstituição do supercontinente Gondwana:\nI. A flora de Glossopteris cobriu vastas extensões da América do Sul, África, Índia, Austrália e Antártica no final do Paleozoico.\nII. A distribuição dos tilitos e estrias glaciais converge radialmente para um centro glacial comum sobre o sul de Gondwana.\nIII. O Oceano Atlântico Sul já existia com sua largura atual há 300 milhões de anos durante o período Permiano.\nEstá correto o que se afirma em:",
        [
            "I e II, apenas.",
            "I, II e III.",
            "II e III, apenas.",
            "I e III, apenas.",
            "Nenhuma das afirmativas."
        ],
        "A",
        "A afirmativa III está incorreta porque há 300 milhões de anos a América do Sul e a África estavam unidas no Gondwana; o Atlântico Sul só começou a se abrir no período Cretáceo (há cerca de 130-140 milhões de anos)."
    ),
    (
        "Na análise paleoclimática realizada por Wegener e Wladimir Köppen, constatou-se que jazidas de carvão mineral de grande espessura formadas no período Carbonífero situam-se hoje em áreas frias da América do Norte, Europa e Sibéria. O que isso comprova sobre o passado dessas massas terrestres?",
        [
            "Essas massas continentais setentrionais estiveram localizadas na faixa equatorial tropical úmida durante o Carbonífero, propiciando densas florestas pantanosas que geraram o carvão fóssil.",
            "O carvão mineral foi gerado pelo congelamento de icebergs polares que absorveram fuligem de cometas.",
            "A Terra primitiva era uma bola de fogo sem florestas e o carvão caiu do espaço sideral durante chuvas de meteoros.",
            "As plantas do período Carbonífero eram resistentes ao gelo polar e não realizavam fotossíntese com luz solar.",
            "O clima da Terra nunca mudou e a Sibéria sempre foi uma floresta tropical de mangues até o século XX."
        ],
        "A",
        "Grandes depósitos de carvão derivam do acúmulo de biomassa vegetal em pântanos tropicais de clima quente e úmido. A presença de extensas jazidas carboníferas na América do Norte e Europa atesta que a Laurásia esteve na linha do equador há 300 milhões de anos."
    ),
    (
        "Qual é o papel das rochas sedimentares do Grupo Passa Dois (especialmente os folhelhos negros da Formação Irati) na Bacia do Paraná no Brasil para os estudos paleontológicos da deriva continental?",
        [
            "Elas preservam esqueletos articulados excepcionais de Mesosaurus idênticos aos encontrados na Formação Whitehill da Bacia de Karoo na África do Sul.",
            "Elas contêm as primeiras pegadas de hominídeos modernos das Américas datadas em três bilhões de anos.",
            "Elas são formadas exclusivamente por poeira cósmica lunar desprovida de qualquer resto orgânico fóssil.",
            "Elas registram fósseis de tubarões marinhos gigantes que cruzavam o Oceano Pacífico no período Jurássico.",
            "Elas abrigam recifes de corais fósseis idênticos aos das praias caribenhas contemporâneas."
        ],
        "A",
        "Os folhelhos da Formação Irati (Brasil) e da Formação Whitehill (África) exibem a mesmíssima sucessão sedimentar e a fauna exclusiva de Mesosaurus, demonstrando que pertenciam a um mesmo megálago salobro interior antes da separação transatlântica."
    ),
    (
        "Em relação à idade das rochas do assoalho oceânico do Oceano Atlântico, o que se observa ao realizar perfurações geológicas a partir da crista da Dorsal Mesoatlântica em direção às costas do Brasil e da África?",
        [
            "A idade do basalto marinho aumenta progressiva e simetricamente para ambos os lados à medida que nos afastamos da crista da dorsal em direção aos continentes.",
            "A idade das rochas é mais jovem nas proximidades das praias do Brasil e mais velha no centro do oceano.",
            "Todas as rochas do leito marinho possuem rigorosamente a mesma idade geológica de dez mil anos.",
            "As rochas tornam-se infinitamente mais jovens quanto mais nos aproximamos das profundezas do manto.",
            "A idade varia de forma caótica e aleatória sem qualquer correlação espacial com a dorsal submarina."
        ],
        "A",
        "As rochas basálticas na crista da dorsal são recém-formadas (idade zero); à medida que nos deslocamos para oeste (Brasil) ou leste (África), a idade do basalto aumenta monotonicamente até atingir cerca de 130-140 milhões de anos perto das margens continentais, confirmando a expansão a partir do centro."
    ),
    (
        "Qual foi a contribuição fundamental da geóloga e cartógrafa oceânica Marie Tharp na década de 1950 para a comprovação da tectônica de placas e da expansão do fundo do mar?",
        [
            "Ela identificou e mapeou o profundo vale de fratura (vale de rifte) ao longo de todo o eixo central da Dorsal Mesoatlântica, evidenciando que a crosta estava se abrindo por divergência.",
            "Ela provou que os continentes eram puxados por correntes marinhas provocadas pela migração de peixes.",
            "Ela construiu o primeiro sismógrafo digital de bolso utilizado para detectar terremotos na praia.",
            "Ela descobriu que o petróleo se formava a partir da queima de meteoros na atmosfera polar.",
            "Ela demonstrou que a profundidade do oceano é uniforme em todo o globo sem montanhas submersas."
        ],
        "A",
        "Marie Tharp, analisando perfis sonográficos batimétricos com Bruce Heezen, identificou a fenda de rifte contínua no centro da cordilheira submarina do Atlântico e correlacionou esse vale com os epicentros de terremotos, fornecendo a base física da expansão do assoalho oceânico."
    ),
    (
        "O réptil fóssil Lystrosaurus, do período Triássico inicial, apresenta corpo atarracado, membros curtos, focinho em forma de bico e ausência total de adaptações natatórias. A presença de seus fósseis na África, Índia e Antártica comprova que:",
        [
            "Essas massas continentais formavam um único bloco territorial terrestre contínuo que permitia a livre dispersão e migração de fauna terrestre pesada.",
            "O Lystrosaurus possuía asas membranosas de couro e voava milhares de quilômetros sobre oceanos abertos.",
            "Os continentes estavam separados por oceanos rasos que congelavam completamente no verão equatorial.",
            "Os animais foram transportados em navios por povos navegadores pré-históricos desconhecidos.",
            "A evolução convergente gerou esqueletos idênticos de forma puramente independente em ilhas oceânicas."
        ],
        "A",
        "O Lystrosaurus era um herbívoro terrestre atarracado incapaz de nadar em mar aberto. Sua presença contígua na África, Índia e Antártica é um testemunho irrefutável da conexão física terrestre entre esses blocos no supercontinente Gondwana."
    ),
    (
        "Por que as chamadas 'anomalias magnéticas' do fundo do mar são perfeitamente simétricas em relação ao eixo da Dorsal Mesoatlântica?",
        [
            "Porque nova crosta oceânica é gerada continuamente no centro e empurrada para ambos os lados com taxas de velocidade equivalentes, congelando a assinatura do campo magnético terrestre contemporâneo.",
            "Porque os peixes magnéticos nadam metade para o Brasil e metade para a África a cada troca de maré.",
            "Porque a gravidade do polo sul empurra o ferro apenas em direção aos polos norte e sul simultaneamente.",
            "Porque a água salgada do Atlântico Norte é mais ácida do que a do Atlântico Sul, invertendo o ferro.",
            "Porque as placas continentais giram como hélices de ventilador gerando atrito eletrostático simétrico."
        ],
        "A",
        "O magma ascende na fissura central e se resfria, dividindo-se em duas metades que se afastam em direções opostas. Como o campo magnético global reverte sua polaridade periodicamente, as bandas de magnetização normal e invertida adquirem um padrão em espelho perfeitamente simétrico em relação ao eixo da dorsal."
    ),
    (
        "Como a hipótese de Vine-Matthews-Morley (1963) integrou a teoria da expansão do assoalho oceânico de Hess ao paleomagnetismo para criar o teste definitivo da mobilidade crustal?",
        [
            "Eles previram que as reversões geomagnéticas ficariam registradas como faixas paralelas de magnetismo remanescente normal e reverso espelhadas na dorsal, o que foi confirmado com precisão por magnetômetros marinhos.",
            "Eles afirmaram que os polos magnéticos da Terra nunca mudaram de posição desde a formação do universo.",
            "Eles demonstraram que o magnetismo das rochas marinhas era uma ilusão provocada pela temperatura da água.",
            "Eles provaram que as bússolas apontavam para o centro da Dorsal Mesoatlântica em vez de apontar para o norte.",
            "Eles calcularam que os continentes afundariam no manto caso as anomalias magnéticas fossem destruídas."
        ],
        "A",
        "A hipótese Vine-Matthews-Morley correlacionou as inversões magnéticas terrestres conhecidas na cronologia geológica com as anomalias medidas por magnetômetros em navios sobre as dorsais, transformando a esteira basáltica em uma fita gravadora contínua da expansão oceânica."
    ),
    (
        "O que representa o rifteamento continental no ciclo de fragmentação supercontinental (Ciclo de Wilson)?",
        [
            "O processo pelo qual o calor acumulado sob uma massa continental espessa afina, estira e fratura a crosta, abrindo vales tectônicos que evoluem para a formação de um novo oceano.",
            "O enrugamento de cadeias montanhosas continentais provocado pelo impacto frontal de placas tectônicas.",
            "O congelamento das águas fluviais que interrompe o ciclo hidrológico nas bacias sedimentares.",
            "A sedimentação de poeiras desérticas que sela as crateras vulcânicas impedindo novas erupções.",
            "O deslizamento suave de geleiras que desgasta o topo dos planaltos cratônicos antigos."
        ],
        "A",
        "O rifteamento continental inicia-se com o aquecimento mantélico sob a placa continental, causando abaulamento térmico, estiramento e fraturamento da litosfera (vales de rifte com vulcanismo basáltico, como no leste africano), evoluindo para a invasão marinha e nascimento de um oceano jovem."
    ),
    (
        "Qual é o principal exemplo contemporâneo no planeta Terra de um estágio inicial de rifteamento continental que futuramente se abrirá em um novo oceano?",
        [
            "O Grande Vale do Rifte (East African Rift) na África Oriental.",
            "A Cordilheira do Himalaia no norte da Índia.",
            "A Planície do Pantanal no Centro-Oeste do Brasil.",
            "O Planalto do Tibete na Ásia Central.",
            "A Fossa das Marianas no Oceano Pacífico Ocidental."
        ],
        "A",
        "O East African Rift System é um exemplo ativo de fragmentação continental: a litosfera africana está se dividindo entre a placa da Núbia e a placa da Somália, com vulcões ativos e lagos profundos em falhas tectônicas que darão origem a um novo braço de mar."
    ),
    (
        "Ao correlacionar as zonas metalogenéticas do leste da América do Sul e do oeste da África, geólogos identificaram que depósitos de minerais de alto valor econômico truncam-se no litoral e continuam do outro lado do oceano. Qual par de províncias geológicas exemplifica essa identidade mineral?",
        [
            "Os cinturões de rochas verdes (greenstone belts) e crátons com ouro, diamantes e minério de ferro em Minas Gerais e Bahia no Brasil que se correlacionam com as províncias do Congo e do Oeste Africano.",
            "As jazidas de carvão mineral de Santa Catarina que continuam nas areias costeiras do deserto do Saara.",
            "Os depósitos de salitre do Chile que se conectam com as geleiras montanhosas da África do Sul.",
            "As bacias de gás natural do Ceará que se originaram das cinzas dos vulcões da cordilheira dos Andes.",
            "Os recifes de calcário da Amazônia que foram trazidos intactos do arquipélago das Filipinas."
        ],
        "A",
        "As províncias minerais pré-cambrianas da Bahia e de Minas Gerais (Cráton do São Francisco) exibem exata correspondência estratigráfica, geocronológica e petrológica com o Cráton do Congo e as províncias do Gabão e Angola na África, reforçando a contiguidade crustal pretérita."
    ),
    (
        "Como a espessura da camada de sedimentos marinhos sobre o assoalho basáltico varia à medida que se viaja da crista da Dorsal Mesoatlântica em direção às margens continentais?",
        [
            "A camada de sedimentos é quase nula na crista da dorsal e torna-se progressivamente mais espessa à medida que se aproxima das margens continentais antigas.",
            "A espessura de sedimentos atinge dezenas de quilômetros na dorsal e diminui até zero perto das praias.",
            "Os sedimentos marinhos estão ausentes em todo o leito oceânico, existindo apenas rocha basáltica nua e polida.",
            "A camada de sedimentos é homogênea e uniforme em exatamente cem metros em todas as coordenadas do mar.",
            "Os sedimentos acumulam-se exclusivamente nos topos dos vulcões submarinos ativos por gravidade centrífuga."
        ],
        "A",
        "Como a crosta na crista da dorsal é recém-formada, quase não houve tempo geológico para deposição de sedimentos pelágicos. Conforme a crosta viaja para as bordas ao longo de milhões de anos, ela acumula sucessivas camadas de sedimentos, tornando-se mais espessa próximo aos continentes."
    ),
    (
        "Qual é o papel do projeto internacional de perfuração oceânica profunda (Deep Sea Drilling Project - DSDP) com o navio Glomar Challenger na confirmação empírica da deriva continental e expansão do fundo do mar na década de 1960?",
        [
            "Ele coletou testemunhos de sondagem do fundo marinho que comprovaram por datação radiométrica que a idade do basalto e dos fósseis sedimentares aumenta sistematicamente com a distância da dorsal oceânica.",
            "Ele descobriu os restos de pontes de madeira continental submersas a quatro mil metros de profundidade no Atlântico.",
            "Ele provou que o fundo dos oceanos era formado por rochas graníticas antigas de mais de quatro bilhões de anos.",
            "Ele transportou répteis Mesosaurus vivos capturados em cavernas submarinas profundas entre o Brasil e a África.",
            "Ele demonstrou que a água do mar não possui salinidade em profundidades superiores a dois mil metros."
        ],
        "A",
        "As campanhas de perfuração do navio Glomar Challenger (DSDP, iniciado em 1968) perfuraram o assoalho oceânico em dezenas de locais ao longo do Atlântico, comprovando empiricamente que a idade radiométrica do basalto e os microfósseis sedimentares obedeciam com exatidão matemática às taxas previstas de expansão oceânica."
    ),
    (
        "Em relação à direção das estrias glaciais paleozoicas preservadas em afloramentos rochosos no Sul do Brasil (como no Parque do Varvito em Itu/SP e em Santa Catarina), qual observação geométrica intrigou os primeiros geólogos antes da aceitação da teoria de Wegener?",
        [
            "As marcas de arrasto indicavam que as massas de gelo avançavam do atual Oceano Atlântico em direção ao interior do continente, o que seria impossível com o mar aberto existente hoje.",
            "As estrias foram gravadas em espirais circulares no teto de cavernas graníticas subterrâneas secas.",
            "O sentido do movimento do gelo apontava diretamente para a linha do equador em velocidade supersônica.",
            "As estrias mostravam que as rochas flutuavam sobre o gelo e não o gelo sobre as rochas.",
            "As marcas foram apagadas completamente pela erosão marinha no século XVIII sem deixar vestígios."
        ],
        "A",
        "Os sulcos glaciais no Sudeste e Sul do Brasil mostravam geleiras se deslocando de sudeste para noroeste — ou seja, vindo de onde hoje fica o Oceano Atlântico! Esse paradoxo só foi resolvido com Gondwana unido: o centro glacial ficava na África meridional e no Polo Sul de então, e o gelo fluía da África para o Brasil."
    ),
    (
        "O que estabelece o conceito de 'Cráton' na geologia continental e qual é sua relevância para a reconstrução de supercontinentes passados?",
        [
            "São porções antigas, espessas e rígidas da litosfera continental que permaneceram tectonicamente estáveis por centenas de milhões ou bilhões de anos, preservando as marcas geológicas originais de antigas colisões e separações.",
            "São crateras formadas exclusivamente pelo impacto de cometas no período Cenozóico recente.",
            "São bacias sedimentares marinhas ativas onde se formam novas ilhas vulcânicas a cada década.",
            "São falhas transformantes profundas que dividem as cidades em dois blocos rochosos em movimento diário.",
            "São camadas de solo arenoso fértil utilizadas para o cultivo de arroz irrigado em áreas costeiras."
        ],
        "A",
        "Os crátons são os núcleos tectônicos arcaicos e proterozoicos dos continentes. Como não sofrem dobramentos modernos, funcionam como blocos de referência confiáveis cujas idades isotópicas e assinaturas magnéticas permitem aos geólogos remontar com precisão a anatomia dos supercontinentes pretéritos."
    ),
    (
        "Por que as medições de declinação e inclinação magnética fóssil em rochas continentais de diferentes idades revelaram curvas de 'Deriva Aparente do Polo' distintas para a América do Sul e para a Europa/África?",
        [
            "Porque os polos magnéticos da Terra sempre permaneceram relativamente próximos aos polos de rotação, sendo os próprios continentes que se moveram uns em relação aos outros, fazendo o polo parecer desviar-se em trajetórias divergentes.",
            "Porque a Terra possuía dez polos norte magnéticos diferentes que vagavam pelos oceanos de forma independente.",
            "Porque os minerais de ferro mudam de polo magnético toda vez que uma tempestade com raios atinge a rocha.",
            "Porque a gravidade dos continentes entortava a atmosfera da Terra mudando o eixo de inclinação lunar.",
            "Porque os dados foram falsificados por astrônomos do século XIX que utilizavam bússolas descalibradas."
        ],
        "A",
        "Se os continentes fossem fixos e o polo vagasse, todos os continentes deveriam registrar a mesma trajetória de curva de deriva polar. O fato de cada continente apresentar sua própria curva de deriva polar provou que eram as massas terrestres que estavam se deslocando de forma independente na superfície."
    ),
    (
        "Em qual bacia hidrográfica e estado brasileiro localiza-se o famoso sítio paleontológico onde foram descritos os espécimes fósseis de Mesosaurus brasiliensis no início do século XX?",
        [
            "Na Bacia do Paraná, no estado de São Paulo e estados da Região Sul.",
            "Na Bacia Amazônica, no estado do Acre próximo à fronteira com o Peru.",
            "Na Bacia do Rio São Francisco, no sertão do estado de Sergipe.",
            "Na Bacia do Rio Parnaíba, no litoral norte do Maranhão.",
            "Na Bacia do Pantanal, nas margens do Rio Paraguai no Mato Grosso do Sul."
        ],
        "A",
        "Os fósseis de Mesosaurus foram identificados no Brasil nos folhelhos da Formação Irati da Bacia do Paraná (com afloramentos célebres em Rio Claro/SP, São Mateus do Sul/PR, Santa Catarina e Rio Grande do Sul), correlacionando-se perfeitamente com os estratos africanos."
    ),
    (
        "Como a moderna técnica de geodésia espacial por interferometria de longa linha de base (VLBI) e sistemas de navegação global por satélite (GNSS/GPS) confirma diretamente a deriva continental hoje?",
        [
            "Medindo ano a ano com precisão milimétrica que as estações de monitoramento na costa do Brasil e na costa da África estão se afastando à taxa média de aproximadamente 2 a 3 centímetros por ano.",
            "Fotografando os cabos submarinos de fibra óptica que se esticam até arrebentar a cada três meses de maré.",
            "Detectando a rotação de gigantescas engrenagens de ferro natural que giram no fundo do mar atlântico.",
            "Comprovando que o Oceano Atlântico encolhe de tamanho a cada década enquanto o Pacífico dobra de volume.",
            "Gravando sons de explosões atômicas espontâneas no centro da Dorsal Mesoatlântica todos os dias."
        ],
        "A",
        "Redes globais de antenas GNSS instaladas em rocha sã na América do Sul e na África registram vetores de velocidade que atestam empiricamente que a distância entre os continentes aumenta de 2 a 3 cm/ano, transformando a deriva continental em um fato físico diretamente mensurável em tempo real."
    )
]

questoes_dificeis = [
    (
        "Ao investigar a abertura do Oceano Atlântico Sul durante o Cretáceo inferior (há cerca de 130 a 140 milhões de anos), geólogos estruturais analisam o rifteamento da margem leste brasileira e oeste africana. O processo envolveu afinamento litosférico, subsidência mecânica inicial por falhas normais e subsequente subsidência térmica. Com base na geodinâmica de bacias sedimentares de margem passiva, qual sequência causal descreve a evolução tectono-estratigráfica desse rifteamento?",
        [
            "A ascensão de uma pluma mantélica gerou estiramento crustal com vulcanismo basáltico da Serra Geral, seguido pela formação de vales de rifte continentais com lagos orgânicos (fase rifte), ingressão marinha rasa com deposição de espessos evaporitos (fase proto-oceânica/sag) e estabelecimento da margem passiva aberta com sedimentação marinha carbonática e siliciclástica (fase drifte).",
            "A crosta brasileira foi puxada pelo campo magnético da Antártida, quebrando os continentes sem a atuação de qualquer calor mantélico ou vulcanismo.",
            "O oceano abriu-se de forma instantânea em poucas horas após o impacto de um cometa de gelo na linha do equador.",
            "As placas continentais colidiram frontalmente erguendo uma cordilheira montanhosa no meio do oceano que depois afundou por erosão eólica.",
            "O rifteamento ocorreu exclusivamente por compressão orogênica sem extensão crustal ou subsidência térmica associada."
        ],
        "A",
        "Caracterização das etapas cronológicas do rompimento continental de acordo com o modelo de rifteamento extensional (fases pré-rifte, rifte, sag/pós-rifte e drifte).",
        "Conexão com a formação das grandes reservas petrolíferas do pré-sal brasileiro e africano: a fase rifte lacustre gerou os folhelhos geradores ricos em matéria orgânica, a fase sag evaporítica depositou a colossal camada selante de sal e a fase drifte oceânica consolidou a separação definitiva dos continentes."
    ),
    (
        "A reconstituição paleomagnética de bacias sedimentares do Gondwana utiliza a relação entre a inclinação magnética fóssil (I) gravada na rocha e a paleolatitude geográfica (λ), expressa pela fórmula do dipolo magnético geocêntrico axial: tan I = 2 · tan λ. Em uma amostra de rocha ígnea permiana da Bacia do Paraná, mede-se uma inclinação magnética de I ≈ -67°. Qual paleolatitude aproximada e dedução paleoclimática essa medição confirma?",
        [
            "Paleolatitude de aproximadamente 50° a 55° Sul (tan λ = (tan -67°)/2 ≈ -1,18), comprovando que o Sul do Brasil esteve localizado em latitudes subpolares frias a temperadas durante o Paleozoico superior, em consonância com as evidências de glaciação gondwânica.",
            "Paleolatitude de 0° (linha do equador), demonstrando que o Brasil sempre esteve sob clima tropical árido e seco desprovido de qualquer marca de gelo.",
            "Paleolatitude de 90° Norte, indicando que a América do Sul esteve situada exatamente sobre o Polo Norte geográfico durante o Permiano.",
            "A fórmula indica que a rocha foi magnetizada por raios solares ultravioleta no vácuo estratosférico.",
            "A inclinação negativa comprova que a Terra girava no sentido retrógrado durante a era Paleozoica."
        ],
        "A",
        "Aplicação quantitativa da Equação Fundamental do Paleomagnetismo (tan I = 2·tan λ): cálculo de tan λ = tan(-67°)/2 ≈ -2,356/2 ≈ -1,178, resultando em λ ≈ arctan(-1,178) ≈ -49,7° (cerca de 50°S).",
        "Validação paleogeográfica: a confirmação quantitativa de que as rochas do Sul do Brasil foram formadas em altas latitudes meridionais fornece respaldo físico irrefutável aos registros de tilitos e estrias glaciais reunidos originalmente por Wegener."
    ),
    (
        "O Teorema da Cinemática Esférica de Euler para corpos rígidos postula que o movimento relativo entre duas placas tectônicas na superfície esférica da Terra pode ser descrito como uma rotação em torno de um eixo fixo imaginário que intercepta a superfície em dois pontos diametralmente opostos denominados 'Polos de Euler'. Como esse teorema matemático se manifesta na geometria das falhas transformantes e na variação da velocidade de expansão ao longo do Oceano Atlântico?",
        [
            "As falhas transformantes oceânicas orientam-se paralelamente a pequenos círculos concêntricos em torno do Polo de Euler, e a taxa de afastamento entre a América do Sul e a África varia linearmente com o seno da distância angular até o polo, sendo menor no Atlântico Norte e maior no Atlântico Sul.",
            "As falhas transformantes cortam o planeta em linhas retas no plano euclidiano sem qualquer relação com a curvatura esférica da Terra.",
            "A velocidade de separação é rigorosamente idêntica em todos os pontos do planeta, independentemente da latitude ou do polo de rotação.",
            "O teorema de Euler prevê que a rotação das placas ocorre em torno do centro da Lua gerando oscilações de maré nas praias.",
            "As placas tectônicas não giram, deslocando-se exclusivamente por translação plana em linha reta para fora do globo terrestre."
        ],
        "A",
        "Aplicação do Teorema de Euler à tectônica de placas: o vetor velocidade linear v = ω × r depende da distância angular (colatitude angular θ) em relação ao polo de rotação instantâneo (v = ω·R·sen θ).",
        "Demonstração geométrica e cinemática: as cristas das dorsais orientam-se ao longo de meridianos de rotação, enquanto as falhas transformantes mapeiam com precisão as trajetórias dos paralelos de rotação de Euler, comprovando a rigidez das placas litosféricas em movimento relativo na esfera."
    ),
    (
        "Considere a anatomia tectônica comparada das margens continentais atlântica (costa leste do Brasil) e pacífica (costa oeste do Chile). A margem brasileira é classificada como 'Margem Continental Passiva' e a margem chilena como 'Margem Continental Ativa'. Qual fundamentação estrutural e sismológica distingue essas duas províncias geotectônicas?",
        [
            "A margem brasileira situa-se no interior da Placa Sul-Americana, com transição contínua entre crosta continental e crosta oceânica sem limite de placas ativo, apresentando baixíssima sismicidade e ausência de vulcanismo; a margem chilena coincide com um limite convergente ativo com zona de subducção, intensa atividade vulcânica e megaterremotos frequentes.",
            "A margem brasileira é ativa porque possui marés oceânicas diárias e a chilena é passiva porque o Oceano Pacífico não apresenta ondas.",
            "Ambas as margens são ativas porque foram formadas pelo mesmo terremoto no início da era Paleozoica.",
            "A margem chilena é passiva porque os Andes protegem a costa contra a movimentação das placas do assoalho marinho.",
            "A margem brasileira possui vulcões ativos em erupção diária no litoral do Rio de Janeiro e de São Paulo."
        ],
        "A",
        "Definição geotectônica de margem passiva (do tipo Atlântico): a borda do continente está tectonicamente soldada à litosfera oceânica contígua dentro da mesma placa, acumulando espessos prismas sedimentares sem esforços orogênicos contemporâneos.",
        "Contraste com a margem ativa (do tipo Pacífico): existência de interface mecânica direta entre placas distintas (subducção da Placa de Nazca sob a Placa Sul-Americana), gerando orogênese contínua, sismos de magnitude extrema e vulcanismo calcoalcalino."
    ),
    (
        "Durante o período Permiano, o réptil aquático Mesosaurus habitava um extenso corpo aquático interior conhecido como o 'Mar de Irati-Whitehill'. A análise geoquímica de isótopos de oxigênio (δ¹⁸O) e de estrôncio (⁸⁷Sr/⁸⁶Sr) nos carbonatos e folhelhos betuminosos dessas formações no Brasil e na Namíbia/África do Sul indica salinidade variável de doce a salobra com forte restrição circulatória. Por que esse dado paleoambiental e geoquímico é decisivo para refutar a hipótese de travessia oceânica ativa?",
        [
            "Ele comprova que o Mesosaurus era um organismo estenohalino adaptado estritamente a corpos de água interiores calmos e salobros, sendo fisiologicamente incapaz de tolerar o estresse osmótico e as correntes marinhas de um oceano aberto salgado profundo.",
            "Ele demonstra que o animal respirava nitrogênio puro através de brânquias marinhas e não oxigênio por pulmões.",
            "Ele indica que a água da Bacia do Paraná era formada por ácido sulfúrico concentrado efervescente.",
            "Ele prova que o Mesosaurus era uma planta marinha multicelular desprovida de músculos ou locomoção.",
            "Os isótopos comprovam que as rochas do Brasil vieram da atmosfera do planeta Marte."
        ],
        "A",
        "Análise ecofisiológica e geoquímica: a assinatura isotópica de águas salobras e restritas corrobora a anatomia delicada e pulmões simples do Mesosaurus, incapaz de termorregulação e osmorregulação em águas oceânicas abertas e turbulentas.",
        "Refutação científica rigorosa: a sobrevivência do réptil dependia da continuidade espacial da bacia lacustre/estuarina confinada no interior de Gondwana, inviabilizando qualquer cenário biológico de migração transatlântica ativa através de um oceano primitivo."
    ),
    (
        "A Teoria dos Ciclos Supercontinentais (Ciclo de Wilson), proposta pelo geofísico canadense J. Tuzo Wilson em 1966, descreve a evolução rítmica periódica da litosfera terrestre em ciclos de aproximadamente 400 a 600 milhões de anos. Qual é a sucessão completa dos estágios geodinâmicos previstos pelo Ciclo de Wilson?",
        [
            "Abaulamento e rifteamento continental (ex: Leste Africano) → Estágio juvenil oceânico (ex: Mar Vermelho) → Estágio maduro de margem passiva (ex: Oceano Atlântico) → Início de subducção oceânica (ex: Oceano Pacífico) → Estágio de fechamento e colisão terminal (ex: Mar Mediterrâneo) → Orogênese colisional com novo supercontinente (ex: Himalaia).",
            "Fusão do núcleo metálico da Terra → Evaporação dos oceanos → Formação de gelo polar → Retorno dos mares.",
            "Movimento circular de translação do eixo de rotação da Terra em torno da linha do equador a cada cem mil anos.",
            "Explosão dos vulcões do manto → Formação de crateras de meteoros → Reabertura de florestas equatoriais.",
            "Os continentes movem-se apenas para o norte até se acumularem todos sobre a calota de gelo do Polo Norte."
        ],
        "A",
        "Compreensão holística do Ciclo de Wilson: a Pangeia foi apenas o supercontinente mais recente de uma longa sucessão histórica de aglutinações e fragmentações supercontinentais (Rodínia, Colúmbia/Nuna, Kenorland).",
        "Identificação analítica dos estágios do ciclo: o Oceano Atlântico encontra-se atualmente em seu estágio maduro de expansão passiva; no futuro geológico remoto (daqui a dezenas de milhões de anos), o desenvolvimento de zonas de subducção em suas margens iniciará o processo de fechamento oceânico até a aglutinação do próximo supercontinente ('Pangeia Última' ou 'Amasia')."
    ),
    (
        "Um geólogo analisa testemunhos sedimentares de fundo marinho coletados em três estações ao longo de uma linha perpendicular à Dorsal Mesoatlântica:\nEstação 1: a 100 km da crista da dorsal;\nEstação 2: a 800 km da crista da dorsal;\nEstação 3: a 2.000 km da crista da dorsal.\nAo avaliar a espessura da coluna sedimentar pelágica e a idade dos microfósseis basais de foraminíferos em contato direto com o substrato basáltico, qual padrão sistemático quantitativo deve ser verificado?",
        [
            "A Estação 1 apresentará espessura sedimentar mínima e microfósseis mais jovens; a Estação 2 apresentará espessura intermediária; e a Estação 3 apresentará a coluna sedimentar mais espessa com os microfósseis basais mais antigos.",
            "Todas as três estações apresentarão a mesma espessura e microfósseis da mesma idade porque a sedimentação oceânica ocorre de forma instantânea.",
            "A Estação 1 apresentará sedimentos mais velhos e espessos porque a dorsal é a estrutura mais antiga da Terra.",
            "A Estação 3 não apresentará nenhum sedimento porque a água do mar dissolve todas as conchas de calcário na costa.",
            "A idade dos fósseis diminuirá em direção aos continentes devido à ação de correntes submarinas quentes."
        ],
        "A",
        "Aplicação das leis fundamentais da sedimentação marinha e da expansão do fundo oceânico: a taxa de sedimentação pelágica contínua (milímetros por milênio) acumula-se sobre a crosta em proporção direta à sua idade de exposição.",
        "Demonstração bioestratigráfica: a idade do primeiro estrato sedimentar assentado sobre o basalto vulcânico data o momento exato em que aquela fração de crosta oceânica foi gerada na dorsal e iniciou seu resfriamento e deriva lateral, validando os dados clássicos do projeto DSDP/ODP."
    ),
    (
        "O estudo de 'Terrenos Tectônicos Alóctones' (ou terrenos colados) na borda de placas colisionais revela que fragmentos crustais como arcos de ilhas vulcânicas, platôs oceânicos e microcontinentes são incorporados às bordas dos continentes durante o fechamento de oceanos. Como o reconhecimento de terrenos tectônicos alóctones refinou o modelo simplificado de encaixe costeiro proposto originalmente por Wegener?",
        [
            "Demonstrou que as bordas dos continentes sofrem deformações, acréscimos e retrabalhamentos tectônicos complexos ao longo de orogêneses sucessivas, explicando por que pequenas discrepâncias e sobras geométricas locais ocorrem na reconstituição dos quebra-cabeças pré-cambrianos e paleozoicos.",
            "Provou que os continentes eram formados por pedaços de ferro fundido que se desintegravam após cada erupção vulcânica.",
            "Confirmou que a América do Sul foi colada manualmente na África por processos de sedimentação artificial.",
            "Mostrou que nenhum continente jamais esteve unido a outro e que os fósseis foram transportados por meteoros.",
            "Explicou que a gravidade terrestre repelia os arcos vulcânicos em direção à estratosfera lunar."
        ],
        "A",
        "Superação do modelo de corpos perfeitamente rígidos e estáticos: o conceito de acreção de terrenos alóctones na geologia moderna explica a deformação plástica e o espessamento das margens ativas.",
        "Interpretação da complexidade geológica: a orogênese e o cisalhamento transcorrente pretérito agregam ou removem blocos rochosos das bordas continentais, justificando a necessidade de análises paleomagnéticas e petrológicas aprofundadas para além do mero ajuste visual das costas."
    ),
    (
        "A Dorsal Mesoatlântica é segmentada transversalmente por dezenas de 'Falhas Transformantes Oceânicas' (como a Falha de Romanche e a Falha de São Paulo no Atlântico equatorial). J. Tuzo Wilson demonstrou em 1965 que o sentido do movimento relativo de cisalhamento entre os blocos ao longo de uma falha transformante entre dois eixos de crista deslocados é oposto ao que a intuição mecânica clássica previa para falhas transcorrentes simples. Qual observação geométrica e sismológica confirma a mecânica de uma falha transformante?",
        [
            "A atividade sísmica e o atrito transcorrente ativo ocorrem exclusivamente no segmento de falha situado entre os dois eixos de crista adjacentes, onde as placas se movem em sentidos opostos; além das cristas (zonas de fratura assísmicas), ambos os blocos movem-se no mesmo sentido com velocidades iguais.",
            "Os terremotos ocorrem ao longo de toda a falha com a mesma intensidade violenta em direção às praias da África.",
            "As rochas no meio da falha transformante fundem-se transformando-se em gás carbônico líquido inflamável.",
            "O movimento relativo inverte-se a cada doze horas devido à atração gravitacional do Sol e da Lua.",
            "As falhas transformantes empurram os continentes para o centro do planeta eliminando o assoalho marinho."
        ],
        "A",
        "Identificação da geometria da falha transformante de Wilson: o deslocamento aparente das cristas não decorre do deslizamento contínuo pós-formação, mas sim da geometria original do rifteamento segmentado.",
        "Comprovação sismológica: mecanismos focais sismológicos confirmam que os sismos de deslizamento lateral restringem-se ao trecho intracrista onde as frentes de expansão geram vetores de velocidade opostos (← [Placa 1] | [Placa 2] →), ao passo que além da crista a falha converte-se em zona de fratura inativa (assísmica) com placas viajando no mesmo sentido."
    ),
    (
        "Em estudos de sismologia de ondas superficiais e tomografia sísmica mantélica de alta resolução tridimensional, geofísicos detectaram sob os antigos crátons da América do Sul e da África as chamadas 'Quilhas Tectônicas Continentais' (ou raízes cratônicas), que se estendem a profundidades de 200 a 300 km no manto. Qual é a importância dessas raízes mantélicas empobrecidas para a preservação e integridade dos continentes durante a deriva?",
        [
            "Elas são formadas por peridotitos altamente refratários e empobrecidos em ferro e voláteis (harzburgitos), que possuem densidade intrínseca menor e altíssima viscosidade mecânica, atuando como escudos protetores térmicos e mecânicos que impedem a delaminação ou destruição dos continentes pelas correntes de convecção.",
            "Elas funcionam como motores a jato subterrâneos que aceleram a velocidade dos continentes até cem quilômetros por hora.",
            "Elas são compostas por diamantes maciços que atraem a gravidade da Lua para manter o relevo equilibrado.",
            "Elas dissolvem as rochas do manto transformando-as em água doce que abastece os rios da Floresta Amazônica.",
            "Elas provocam a rotação da Terra no sentido anti-horário resfriando a atmosfera equatorial."
        ],
        "A",
        "Compreensão do 'paradoxo da quilha cratônica' (hipótese de Jordan sobre o tectosfera): embora as raízes cratônicas sejam termicamente mais frias que a astenosfera circunvizinha, elas não afundam no manto porque a extração prévia de fundidos basálticos no Arqueano empobreceu o manto residual em ferro e granada, tornando-o composicionalmente mais leve (flutuabilidade química compensando a contração térmica).",
        "Papel na preservação crustal: essa alta viscosidade reológica e neutralidade de empuxo permite que os continentes resistam por bilhões de anos a sucessivas fases de dispersão e aglutinação supercontinental sem serem subduzidos ou cisalhados."
    ),
    (
        "Ao investigar o alinhamento de depósitos evaporíticos marinhos (halita e anidrita) na Bacia de Santos e na Bacia de Campos no Brasil em comparação com a Bacia do Kwanza em Angola, geólogos constatam que esses depósitos atingem espessuras superiores a 2.000 metros e formaram-se no intervalo Aptiano do Cretáceo (há cerca de 113 milhões de anos). Qual condição paleogeográfica e geomorfológica específica propiciou a acumulação dessa colossal camada de sal no nascimento do Atlântico Sul?",
        [
            "O Atlântico Sul embrionário formava um golfo estreito e alongado, bloqueado ao sul pela barreira vulcânica do Alto do Rio Grande e Dorsal de Walvis; a bacia encontrava-se abaixo do nível do mar sob clima árido e sofria episódios periódicos de transbordamento marinho seguidos de intensa evaporação confinada.",
            "O sal formou-se pela precipitação de meteoros de cloreto de sódio puro caídos de cometas interplanetários.",
            "A água da chuva do período Cretáceo era supersaturada em sal devido à fumaça de incêndios florestais globais.",
            "As baleias pré-históricas sintetizavam sal marinho em seus estômagos e o secretavam sobre as rochas arenosas.",
            "O calor do núcleo terrestre evaporou todas as águas do planeta transformando o globo em um deserto de sal sólido."
        ],
        "A",
        "Caracterização do estágio de 'proto-oceano restrito' (modelo de bacia evaporítica salina profunda / bacia confinada dissecada): a geometria estreita e a presença de barreiras estruturais basálticas transversais limitavam a circulação com o oceano global.",
        "Nexo paleoclimático e deposicional: a alta taxa de evaporação em latitude subtropical árida aliada ao influxo intermitente de água do mar através de canais estreitos provocou ciclos sucessivos de supersaturação salina, depositando as monumentais camadas de sal do Pré-Sal hoje espelhadas na costa brasileira e angolana."
    ),
    (
        "Na formulação da hipótese da expansão do fundo oceânico, Harry Hess fundamentou seu modelo termodinâmico na existência de 'Plumas Mantélicas' e 'Correntes de Convecção Térmica' no manto postuladas originalmente por qual notável geólogo britânico no final da década de 1920?",
        [
            "Arthur Holmes.",
            "Charles Lyell.",
            "William Smith.",
            "James Hutton.",
            "Roderick Murchison."
        ],
        "A",
        "Identificação do papel pioneiro de Arthur Holmes ao postular células de convecção térmica no manto impulsionadas por calor radiogênico.",
        "Compreensão do resgate histórico: a intuição termodinâmica de Holmes na virada da década de 1930 forneceu o mecanismo físico fundamental que permitiu a Harry Hess formular a moderna teoria da expansão do assoalho oceânico em 1960."
    ),
    (
        "A análise estrutural de diques máficos (enxames de diques basálticos) ao longo do litoral leste do Brasil (como o Enxame de Diques da Serra do Mar e de Ponta Grossa) revela idades em torno de 130 a 134 milhões de anos orientados preferencialmente na direção paralela à linha de costa. Como a mecânica dos enxames de diques comprova a direção dos esforços tectônicos extensionais da fragmentação de Gondwana?",
        [
            "A injeção de magma sob altíssima pressão hidráulica ocorre perpendicularmente à direção da menor tensão principal (tensão mínima σ₃ de tração horizontal), comprovando que a crosta continental estava sendo estirada no sentido Leste-Oeste durante a abertura do Oceano Atlântico.",
            "Os diques formaram-se pelo impacto de terremotos compressivos que amassaram as rochas graníticas na direção vertical.",
            "O magma foi puxado pelos ventos alísios tropicais em direção ao centro do continente brasileiro.",
            "Os diques representam canais cavados pela passagem de animais pré-históricos gigantescos em busca de alimento.",
            "A orientação dos diques decorre da gravidade do Polo Norte magnético que puxava as rochas de ferro para o topo do globo."
        ],
        "A",
        "Aplicação dos princípios de mecânica da fratura e intrusão magmática (critério de Griffith-Coulomb): o magma intrude em planos paralelos às tensões compressivas principais máxima (σ₁) e intermediária (σ₂), abrindo espaço na direção da tensão de tração mínima (σ₃).",
        "Conexão geodinâmica: a orientação dos enxames de diques costeiros mapeia com rigor físico os eixos de estiramento litosférico extensional que culminaram na ruptura da crosta e no nascimento do Atlântico Sul."
    ),
    (
        "Em seu livro clássico de 1915, Alfred Wegener utilizou dados de medições geodésicas astronômicas realizadas na Groenlândia entre 1823 e 1907 para argumentar que a Groenlândia estava derivando para oeste a uma velocidade de dezenas de metros por ano. Por que essas medições astronômicas pioneiras foram posteriormente invalidadas por geofísicos da época, embora a conclusão qualitativa geral da deriva estivesse correta?",
        [
            "Porque os métodos astronômicos por telégrafo e teodolito da época possuíam margens de erro instrumental e de refração atmosférica de centenas de metros, excedendo em ordens de grandeza a velocidade real da deriva (que é de apenas poucos centímetros por ano).",
            "Porque a Groenlândia move-se na realidade para o sul e não para o oeste em velocidade ultrassônica.",
            "Porque os dados foram medidos sobre geleiras flutuantes e não sobre rochas de embasamento cristalino sã.",
            "Porque os cientistas da época confundiram a Lua com uma estrela fixa nos cálculos de longitude solar.",
            "Porque o governo dinamarquês proibiu o uso de relógios de precisão na ilha durante o inverno polar."
        ],
        "A",
        "Avaliação metodológica e metrológica histórica: a velocidade real de deriva da América do Norte e Groenlândia gira em torno de 1 a 2 cm/ano; para detectar essa taxa ao longo de poucas décadas, eram necessários instrumentos com precisão milimétrica que só surgiram com a geodésia por satélite (GPS) no final do século XX.",
        "Análise crítica epistemológica: os críticos de Wegener na época (como Jeffreys) estavam tecnicamente corretos ao apontar que os dados de longitude astronômica sofriam de incertezas estatísticas maiores do que o sinal que se pretendia medir, constituindo um dos pontos de vulnerabilidade explorados para desacreditar sua teoria."
    ),
    (
        "A flora fóssil de Glossopteris inclui registros de anéis de crescimento bem demarcados em troncos petrificados e órgãos reprodutivos complexos. Como esses caracteres anatômicos vegetais confirmam as condições paleoclimáticas sazonais de altas latitudes em Gondwana durante o Permiano inferior?",
        [
            "Os anéis de crescimento nítidos evidenciam estações do ano fortemente contrastadas (verões amenos com luz contínua e invernos longos, rigorosos e escuros), típicas de zonas temperadas a polares com alta variação de fotoperíodo.",
            "Os anéis comprovam que as árvores viviam submersas no fundo do mar a mais de três mil metros de profundidade.",
            "A ausência de clorofila nas folhas demonstra que as plantas realizavam quimiossíntese utilizando calor vulcânico.",
            "As árvores cresciam exclusivamente durante a noite solar e paralisavam seu crescimento sob o calor do dia.",
            "Os anéis de crescimento indicam que o clima da Terra era uniforme e idêntico em todas as regiões do planeta."
        ],
        "A",
        "Integração entre paleobotânica, anatomia vegetal e paleoclimatologia: o lenho fóssil do tipo Araucarioxylon/Agathoxylon associado à Glossopteris exibe lenho inicial largo (crescimento rápido na primavera/verão) e lenho tardio estreito abruptamente interrompido.",
        "Demonstração paleogeográfica: esse padrão anatômico é diagnóstico de florestas caducifólias de altas latitudes boreais/austrais com forte sazonalidade solar e térmica, refutando a possibilidade de que o Gondwana ocupasse uma faixa tropical equatorial estática."
    ),
    (
        "A formação de grandes bacias sedimentares de margem passiva é governada termodinamicamente pelo modelo de estiramento de McKenzie (1978). De acordo com esse modelo, o que governa a subsidência da bacia na fase de deriva (fase drifte) após o rompimento continental?",
        [
            "O resfriamento térmico e a contração da litosfera adelgaçada, que se torna progressivamente mais densa à medida que se afasta da anomalia de calor mantélica, provocando subsidência contínua proporcional à raiz quadrada do tempo geológico.",
            "O peso das carcaças de dinossauros acumuladas nas praias que empurrou as rochas para baixo por gravidade mecânica.",
            "A quebra mecânica das ligações de hidrogênio da água do mar que aumentou a pressão atmosférica sobre a costa.",
            "A atração eletrostática de nuvens de tempestade equatorial que puxam as pedras da praia para o leito marinho.",
            "A subsidência cessa imediatamente assim que o oceano se abre, mantendo a profundidade do relevo inalterada para sempre."
        ],
        "A",
        "Aplicação do modelo analítico de subsidência termomecânica de Dan McKenzie (1978): a fase de subsidência inicial (sin-rifte) é controlada por falhamento mecânico em blocos de dominó, enquanto a subsidência pós-rifte (térmica) segue a equação de condução de calor transiente (S(t) ∝ √t).",
        "Interpretação petrolífera e oceanográfica: à medida que a litosfera da margem brasileira e africana envelheceu e resfriou, o fundo do mar aprofundou-se gradualmente, permitindo a acumulação de espessos prismas de sedimentos turbidíticos que abrigam os reservatórios pós-sal de petróleo da costa atlântica."
    ),
    (
        "No Nordeste brasileiro, a Província Borborema apresenta zonas de cisalhamento transcorrentes continentais monumentais (como a Zona de Cisalhamento de Patos e de Pernambuco) de idade neoproterozoica (Brasiliano). Como a continuidade dessas zonas na África Ocidental e Central (no Cinturão de Camarões e Falha de Sanaga) fundamentou as reconstruções tectônicas de Gondwana?",
        [
            "Essas megazonas de cisalhamento de centenas de quilômetros de extensão e dezenas de quilômetros de largura alinham-se com idêntica cinemática, petrologia e idade isotópica com as fraturas do continente africano quando as costas são justapostas.",
            "Elas comprovam que os rios do Brasil corriam para a Europa no período Jurássico antes da queda de meteoritos.",
            "Elas representam marcas de rodas de veículos pré-históricos de civilizações com milhões de anos de tecnologia.",
            "Elas comprovam que a Amazônia estava localizada no Polo Norte e o Nordeste no Polo Sul simultaneamente.",
            "As zonas de cisalhamento são formações recentes cavadas pela erosão eólica das secas nordestinas no século XIX."
        ],
        "A",
        "Mapeamento de descontinuidades tectônicas transcontinentais no orógeno Brasiliano/Pan-Africano: a correspondência geométrica e cinemática (dextral/sinistral) das grandes zonas de cisalhamento brasilianas e seus correlatos em Camarões e Nigéria constitui um dos vínculos estruturais mais robustos da geologia global.",
        "Validação da reconstituição pré-deriva: ao fechar o Oceano Atlântico no computador, as zonas de cisalhamento formam um sistema integrado e contínuo de escape tectônico orogênico intracontinental consolidado há cerca de 550 a 600 milhões de anos."
    ),
    (
        "Considere duas hipóteses geológicas formuladas no século XIX para explicar o relevo e a evolução do planeta:\nHipótese 1: A Teoria da Contração Térmica Global (a Terra resfria e encolhe como uma maçã seca, enrugando a crosta em montanhas);\nHipótese 2: A Hipótese dos Geossinclinais (bacias continentais afundam sob o peso de sedimentos e dobram-se em serras estáticas).\nPor que ambas as hipóteses foram superadas e substituídas definitivamente pelo paradigma da Tectônica de Placas e Deriva Continental?",
        [
            "Porque ambas partiam da premissa errônea do fixismo estático dos continentes, sendo incapazes de explicar a juventude do assoalho oceânico, a distribuição de anomalias magnéticas simétricas, o encaixe complementar transatlântico e as evidências biogeográficas de fósseis idênticos em continentes dispersos.",
            "Porque os geólogos do século XIX descobriram que a Terra não possuía rochas sólidas, sendo formada por plasma gasoso.",
            "Porque a teoria da maçã seca foi proibida por leis internacionais após a Primeira Guerra Mundial por motivos políticos.",
            "Porque os geossinclinais foram destruídos pela queda da Lua na superfície do Oceano Índico há cem anos.",
            "Porque ambas as teorias conseguiram explicar todos os dados empíricos modernos com precisão superior à tectônica de placas."
        ],
        "A",
        "Análise epistemológica da mudança de paradigma na história da ciência (revolução kuhniana nas geociências): o fixismo (contração térmica e geossinclinais de Hall e Dana) acumulou anomalias empíricas insolúveis com a descoberta do paleomagnetismo e da topografia submarina das dorsais.",
        "Consagração do mobilismo: a tectônica de placas unificou com elegância a dinâmica superficial e interna, demonstrando que os continentes e oceanos são dinâmicos, móveis e continuamente reciclados por convecção mantélica e gravidade."
    ),
    (
        "A datação radiométrica por isótopos de Urânio-Chumbo (U-Pb) em cristais de zircão de rochas graníticas e vulcânicas permite determinar a idade de cristalização com incertezas inferiores a 0,1%. Como a geocronologia U-Pb de alta precisão foi decisiva para fechar definitivamente o debate científico sobre a contemporaneidade dos episódios de rifteamento nas margens da América do Sul e da África?",
        [
            "Ao demonstrar que as rochas ígneas vulcânicas do início do rifteamento no Brasil (Bacia de Pelotas, Santos, Campos) e na África (Bacia do Kwanza, Namíbia) cristalizaram com idades isotópicas perfeitamente sincrônicas (em torno de 132 a 134 milhões de anos), eliminando qualquer hipótese de casualidade cronológica.",
            "Ao provar que todos os granitos da Terra foram criados no mesmo dia há exatamente dez mil anos atrás.",
            "Ao revelar que os zircões contêm oxigênio radioativo que aquece a água dos oceanos impedindo a formação de gelo.",
            "Ao demonstrar que a América do Sul é três bilhões de anos mais jovem do que o continente africano vizinho.",
            "Ao comprovar que o urânio foi trazido para o planeta por poeiras cósmicas que caíram exclusivamente no deserto do Saara."
        ],
        "A",
        "Aplicação da geocronologia de alta resolução (espectrometria de massa por ionização térmica - TIMS e laser ablation ICP-MS em zircões): o mineral zircão (ZrSiO₄) preserva com fidelidade extrema a assinatura isotópica de decaimento ²³⁸U → ²⁰⁶Pb e ²³⁵U → ²⁰⁷Pb sem contaminação posterior.",
        "Demonstração do sincronismo temporal: a identidade estrita das idades de intrusão e extravasamento dos derrames Serra Geral e Etendeka (na Namíbia) forneceu a prova cronológica cabal de que ambas as províncias magmáticas gigantes resultaram do mesmíssimo pulso térmico que desmembrou o Gondwana meridional."
    ),
    (
        "Analise criticamente as duas asserções a seguir e a relação proposta entre elas:\nI. A constatação de que Alfred Wegener utilizou dados empíricos rigorosos e verídicos de paleontologia, geologia estrutural e paleoclimatologia não garantiu a aceitação imediata de sua teoria pela comunidade científica de sua época.\nPORQUE\nII. No método científico, a apresentação de correlações empíricas observacionais, por mais robustas que sejam, é frequentemente considerada insuficiente para a validação de um novo paradigma se ela não vier acompanhada de um mecanismo causal físico teoricamente consistente e passível de demonstração experimental ou quantitativa.\nA respeito dessas asserções, assinale a alternativa correta:",
        [
            "As asserções I e II são proposições verdadeiras, e a II é uma justificativa correta da I.",
            "A asserção I é uma proposição verdadeira, e a II é uma proposição falsa.",
            "A asserção I é uma proposição falsa, e a II é uma proposição verdadeira.",
            "As asserções I e II são proposições falsas sem comprovação na história da ciência.",
            "As asserções I e II são proposições verdadeiras, mas a II não é uma justificativa correta da I."
        ],
        "A",
        "Compreensão epistemológica da história e filosofia da ciência: o caso de Alfred Wegener é um dos exemplos mais clássicos de resistência paradigmática na ciência moderna.",
        "Validação da relação causal: a ausência de um mecanismo plausível de propulsão (força motriz) permitiu que físicos e matemáticos renomados rejeitassem a teoria como 'especulação poética', até que o mecanismo da expansão oceânica movido pela convecção mantélica e pela tectônica de placas forneceu a explicação causal necessária 50 anos depois, confirmando integralmente a asserção II como justificativa da asserção I."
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

    caminho_final = "content/fundamental-2/7-ano/ciencias/cap-15-deriva-continental/ebooks/ef07ci16-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Terra e Universo"')
    linhas.append('objeto_de_conhecimento: "Teoria da deriva continental e a complementaridade das costas atlânticas"')
    linhas.append("habilidades:")
    linhas.append('  - "EF07CI16"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-15-deriva-continental/ebooks/ef07ci16.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "deriva continental"')
    linhas.append('  - "Alfred Wegener"')
    linhas.append('  - "Pangeia e Gondwana"')
    linhas.append('  - "evidências fósseis e morfológicas"')
    linhas.append('  - "expansão do fundo oceânico"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Para Entender a Terra (Press et al., 2014); Earth: An Introduction to Physical Geology (Tarbuck et al., 2017); Decifrando a Terra (Teixeira et al., 2009); A Origem dos Continentes e Oceanos (Wegener, 1999)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Teoria da Deriva Continental e Complementaridade das Costas Atlânticas (EF07CI16)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI16 | dificuldade: basico | objeto: Teoria da deriva continental e a complementaridade das costas atlânticas -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI16 | dificuldade: intermediario | objeto: Teoria da deriva continental e a complementaridade das costas atlânticas -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI16 | dificuldade: dificil | objeto: Teoria da deriva continental e a complementaridade das costas atlânticas -->")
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
    linhas.append("- WEGENER, Alfred. A Origem dos Continentes e Oceanos. Tradução de Geraldo Serra. Lisboa: Editora Vega, 1999.\n")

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

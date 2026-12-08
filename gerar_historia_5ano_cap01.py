# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de História - 5º Ano - Capítulo 01
Habilidade: EF05HI01
Objeto: O que forma um povo: do nomadismo aos primeiros povos sedentarizados
Destino: content/fundamental-1/5-ano/historia/cap-01-nomadismo-sedentarizacao-primeiros-povos/ebooks/ef05hi01-exercicios.md
"""

import os
import sys
import subprocess
import re

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"content/fundamental-1/5-ano/historia/cap-01-nomadismo-sedentarizacao-primeiros-povos/ebooks/ef05hi01-exercicios.md"
arquivo_temporario = r"temp_draft_ef05hi01.md"
habilidade = "EF05HI01"
slug_objeto = "o-que-forma-um-povo-do-nomadismo-aos-primeiros-povos-sedentarizados"

# 20 Questões Básicas (q01-q20) - 1 passo cognitivo direto
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - Gab A
    (
        "Como a História e a Antropologia definem o conceito de povo?",
        [
            "Um grupo humano unido por cultura, língua, tradições e memórias partilhadas.",
            "Um conjunto de pessoas que apenas possuem a mesma quantia de dinheiro.",
            "Apenas os moradores de uma grande cidade com prédios modernos de pedra.",
            "Um grupo de viajantes que nunca constrói laços de convivência ou trabalho.",
            "Somente os soldados encarregados de proteger as fronteiras de um país."
        ],
        "A",
        "O conceito histórico de povo refere-se ao agrupamento humano articulado por laços culturais, língua, memória coletiva e modos de convivência."
    ),
    # q02 - Gab B
    (
        "Qual era a principal forma de obter alimentos dos grupos humanos no período Paleolítico?",
        [
            "A compra de mercadorias agrícolas em feiras comerciais permanentes.",
            "A caça de animais silvestres, a pesca e a coleta de frutos e raízes da natureza.",
            "O plantio intensivo de trigo e cevada em grandes fazendas com diques.",
            "A criação de milhares de animais confinados em estábulos de madeira.",
            "A troca regular de moedas de metal por sacas de grãos estocadas em silos."
        ],
        "B",
        "No Paleolítico, os seres humanos eram caçadores e coletores, dependendo diretamente dos recursos espontâneos da natureza."
    ),
    # q03 - Gab C
    (
        "Por que as comunidades do período Paleolítico precisavam mudar de acampamento com frequência?",
        [
            "Porque os chefes proibiam as pessoas de dormirem na mesma caverna duas vezes.",
            "Porque queriam apenas fazer passeios turísticos por regiões desconhecidas.",
            "Porque os recursos naturais se esgotavam e as manadas de animais migravam.",
            "Porque as habitações de tijolos de barro precisavam ser reformadas todos os meses.",
            "Porque existiam leis escritas que obrigavam todos a viajar a cada semana."
        ],
        "C",
        "O nomadismo ocorria porque os recursos do ambiente se esgotavam com o tempo e os animais seguiam seus próprios ciclos de migração."
    ),
    # q04 - Gab D
    (
        "Qual material era mais utilizado para fabricar ferramentas cortantes no Paleolítico?",
        [
            "O plástico moldado em altas temperaturas.",
            "O ferro fundido em grandes fornos industriais.",
            "O bronze polido com técnicas metalúrgicas avançadas.",
            "A pedra lascada por percussão, como o sílex e o quartzo.",
            "O vidro transparente obtido na areia das praias."
        ],
        "D",
        "No Paleolítico, também chamado de Idade da Pedra Lascada, as ferramentas eram feitas lascando rochas duras como sílex e quartzo."
    ),
    # q05 - Gab E
    (
        "O que caracterizava a habitação dos grupos nômades caçadores-coletores?",
        [
            "Palácios monumentais de mármore com colunas trabalhadas.",
            "Prédios de vários andares feitos de cimento e vigas de ferro.",
            "Casas fixas feitas de tijolos de barro cozido ao sol.",
            "Fortalezas de pedra cercadas por grandes muralhas de proteção.",
            "Tendas leves de couro e galhos ou abrigos temporários em cavernas."
        ],
        "E",
        "Os nômades utilizavam abrigos fáceis de montar e desmontar (tendas de peles e ossos) ou aproveitavam cavernas naturais."
    ),
    # q06 - Gab B
    (
        "Como era a divisão das tarefas cotidianas entre os membros de um bando paleolítico?",
        [
            "Uma única pessoa realizava todas as tarefas enquanto os outros descansavam.",
            "Havia divisão por gênero e idade, compartilhando a caça e a coleta de plantas.",
            "Apenas as crianças trabalhavam fabricando armas de guerra pesadas.",
            "As pessoas pagavam salários em dinheiro para quem fosse caçar no bosque.",
            "Todos trabalhavam apenas na limpeza de canais fluviais e plantio de trigo."
        ],
        "B",
        "O trabalho era dividido de forma comunitária: em geral, homens caçavam e mulheres e crianças coletavam vegetais e cuidavam do grupo."
    ),
    # q07 - Gab C
    (
        "O que foi a chamada Revolução Neolítica identificada pelo arqueólogo Gordon Childe?",
        [
            "A invenção dos navios a vapor para atravessar os oceanos.",
            "A criação das primeiras ferrovias para transportar passageiros e cargas.",
            "O desenvolvimento pioneiro da agricultura e da domesticação de animais.",
            "A descoberta da eletricidade para iluminar as cavernas durante a noite.",
            "A proibição do uso de ferramentas de pedra em todo o planeta Terra."
        ],
        "C",
        "A Revolução Neolítica (ou Agrícola) foi a transição histórica marcada pelo cultivo deliberado de plantas e pela domesticação de animais."
    ),
    # q08 - Gab D
    (
        "O que significa dizer que um grupo humano passou pelo processo de sedentarização?",
        [
            "Que o grupo viajava distâncias cada vez maiores todos os dias da semana.",
            "Que o grupo parou de comer vegetais e passou a consumir somente peixes do mar.",
            "Que todas as pessoas do grupo deixaram de falar a mesma língua nativa.",
            "Que o grupo fixou moradia permanente em um território e construiu aldeias.",
            "Que os caçadores abandonaram suas famílias para viver sozinhos nas matas."
        ],
        "D",
        "Sedentarização é o processo em que a comunidade fixa residência em um local específico, deixando o modo de vida nômade."
    ),
    # q09 - Gab E
    (
        "Qual foi um dos primeiros animais domesticados pelas comunidades do período Neolítico?",
        [
            "A baleia-azul nos oceanos polares.",
            "O leão feroz nas savanas africanas.",
            "O urso-polar nas regiões de geleiras.",
            "O jacaré nos pântanos tropicais.",
            "A ovelha, que fornecia lã e leite fresco."
        ],
        "E",
        "Animais como ovelhas, cabras, porcos e cães foram os primeiros a serem domesticados pelas comunidades agrícolas neolíticas."
    ),
    # q10 - Gab A
    (
        "Por que a invenção da cerâmica foi fundamental para os primeiros povos agricultores?",
        [
            "Para fabricar potes e jarros resistentes capazes de guardar água e grãos secos.",
            "Para construir pontes sobre os oceanos e ligar continentes distantes.",
            "Para fazer roupas leves adequadas para corridas velozes nas savanas.",
            "Para substituir completamente o uso da madeira na construção de barcos.",
            "Para produzir moedas brilhantes usadas na compra de cavalos selvagens."
        ],
        "A",
        "A cerâmica (argila cozida) permitiu criar recipientes impermeáveis para cozinhar e armazenar o excedente agrícola e a água."
    ),
    # q11 - Gab C
    (
        "O que é o Crescente Fértil, importante região estudada na história antiga?",
        [
            "Uma ilha isolada no Oceano Pacífico onde nunca chovia durante o ano.",
            "Uma floresta congelada no norte da Europa onde viviam renas selvagens.",
            "Uma área em arco no Oriente Médio com terras irrigadas por grandes rios.",
            "Um deserto de areia onde não existia nenhuma fonte de água potável.",
            "Uma cordilheira de montanhas cobertas de gelo no continente americano."
        ],
        "C",
        "O Crescente Fértil é uma região curva do Oriente Médio banhada por rios como o Nilo, o Tigre e o Eufrates, pioneira na agricultura."
    ),
    # q12 - Gab D
    (
        "Quais rios banhavam a região da Mesopotâmia no Crescente Fértil?",
        [
            "Os rios Amazonas e São Francisco na América do Sul.",
            "Os rios Sena e Tâmisa na Europa Ocidental.",
            "Os rios Colorado e Mississipi na América do Norte.",
            "Os rios Tigre e Eufrates no Oriente Médio.",
            "Os rios Danúbio e Volga nas planícies do leste europeu."
        ],
        "D",
        "A Mesopotâmia ('terra entre rios') situa-se nas planícies férteis formadas pelos rios Tigre e Eufrates."
    ),
    # q13 - Gab E
    (
        "Como as cheias periódicas dos rios ajudavam a agricultura dos povos antigos?",
        [
            "As enchentes secavam completamente os canais e impediam o crescimento de ervas.",
            "As águas levavam peixes gigantes que comiam as plantações de cevada e trigo.",
            "As inundações congelavam a terra e criavam pistas de gelo para os animais.",
            "As cheias impediam os camponeses de plantar sementes durante vários anos seguidos.",
            "As águas depositavam uma camada de limo fértil que nutria o solo para o plantio."
        ],
        "E",
        "Ao transbordarem, as cheias depositavam o limo ou húmus, camada rica em nutrientes que deixava as margens extremamente férteis."
    ),
    # q14 - Gab A
    (
        "Qual o nome de uma das primeiras aldeias sedentárias conhecidas pela arqueologia no Oriente Médio?",
        [
            "Jericó, situada na região do Vale do Jordão.",
            "Brasília, planejada no planalto central brasileiro.",
            "Tóquio, localizada em uma ilha do leste da Ásia.",
            "Londres, erguida nas margens do Rio Tâmisa.",
            "Nova York, construída junto à foz do Rio Hudson."
        ],
        "A",
        "Aldeias como Jericó e Çatalhüyük estão entre os assentamentos agrícolas sedentários mais antigos já escavados por arqueólogos."
    ),
    # q15 - Gab B
    (
        "O que aconteceu com a quantidade da população humana após a adoção da agricultura?",
        [
            "A população diminuiu muito porque ninguém mais sabia obter alimentos.",
            "A população cresceu com a oferta regular de grãos e a segurança alimentar.",
            "O número de pessoas permaneceu rigorosamente idêntico por dez mil anos.",
            "Todos os seres humanos abandonaram as aldeias e voltaram a viver sozinhos.",
            "As crianças pararam de nascer devido à falta de animais domésticos nas vilas."
        ],
        "B",
        "O excedente de alimentos e a vida em locais fixos reduziram a mortalidade e proporcionaram um expressivo crescimento demográfico."
    ),
    # q16 - Gab D
    (
        "Por que a sedentarização permitiu o surgimento de novas profissões como artesãos e sacerdotes?",
        [
            "Porque os governantes proibiram qualquer pessoa de trabalhar na lavoura.",
            "Porque as ferramentas de pedra lascada foram banidas de todas as aldeias.",
            "Porque os rios pararam de transbordar e não havia mais necessidade de semear.",
            "Porque o excedente de alimentos permitiu que parte do grupo fizesse outras tarefas.",
            "Porque os nômades invadiram as cidades e obrigaram todos a se tornarem músicos."
        ],
        "D",
        "Com mais comida colhida do que o necessário para o dia a dia, nem todos precisavam cultivar a terra, permitindo a especialização do trabalho."
    ),
    # q17 - Gab E
    (
        "Qual metal passou a ser fundido e moldado pelos seres humanos no final do Neolítico?",
        [
            "O alumínio refinado por eletricidade.",
            "O titânio extraído em grandes usinas espaciais.",
            "O plástico sintético flexível.",
            "A borracha vulcanizada em indústrias.",
            "O cobre, inaugurando a Idade dos Metais."
        ],
        "E",
        "O cobre foi um dos primeiros metais a ser fundido e martelado, dando início à Idade dos Metais no fim do período Neolítico."
    ),
    # q18 - Gab A
    (
        "Qual vegetal foi domesticado pioneiramente pelos povos indígenas na América Antiga?",
        [
            "O milho, cultivado com grande sucesso na Mesoamérica.",
            "O trigo selvagem das margens do Rio Nilo no Egito.",
            "A cevada cultivada nas planícies da Mesopotâmia.",
            "A maçã silvestre das montanhas da Ásia Central.",
            "O arroz irrigado nos vales dos rios da China."
        ],
        "A",
        "O milho foi a principal cultura agrícola domesticada na América pré-colombiana, servindo de base para civilizações como os maias."
    ),
    # q19 - Gab B
    (
        "O que são fontes históricas materiais deixadas pelas primeiras aldeias sedentárias?",
        [
            "Gravações de áudio e fotografias coloridas tiradas pelos chefes antigos.",
            "Restos de cerâmica, ferramentas de pedra polida, sementes e ruínas de casas.",
            "Páginas impressas de jornais diários que circulavam entre os agricultores.",
            "Livros digitais armazenados em memórias eletrônicas de computadores.",
            "Mensagens enviadas por aparelhos de telefone durante a colheita do trigo."
        ],
        "B",
        "A cultura material dos povos antigos é composta por artefatos físicos como vasos de argila, instrumentos de pedra e restos de moradias."
    ),
    # q20 - Gab C
    (
        "Qual a principal diferença entre os instrumentos do Paleolítico e do Neolítico?",
        [
            "No Paleolítico usavam aço e no Neolítico usavam apenas ossos moles de aves.",
            "No Paleolítico todas as ferramentas eram de plástico e no Neolítico de vidro.",
            "No Paleolítico a pedra era lascada e no Neolítico a pedra passou a ser polida.",
            "No Paleolítico não existiam facas e no Neolítico inventaram as espadas a laser.",
            "No Paleolítico usavam apenas cerâmica e no Neolítico esqueceram a argila."
        ],
        "C",
        "O Paleolítico é a Idade da Pedra Lascada (instrumentos por percussão) e o Neolítico é a Idade da Pedra Polida (instrumentos lixados e afiados)."
    ),
]

# 20 Questões Intermediárias (q21-q40) - 2 passos cognitivos (comparação, causa e efeito, cenários)
# Seq: A, C, B, E, D, B, D, A, C, E, C, A, E, B, D, D, B, E, C, A
q_intermediarias = [
    # q21 - Gab A
    (
        "Um estudante afirmou que os povos nômades viviam perdidos e sem rumo pelo mundo. Por que essa ideia é incorreta?",
        [
            "Porque os nômades tinham rotas planejadas baseadas no clima e nos ciclos de alimentos.",
            "Porque os nômades possuíam bússolas modernas e mapas desenhados por satélites.",
            "Porque os nômades nunca saíam da mesma caverna durante toda a sua existência.",
            "Porque os nômades já construíam estradas asfaltadas que ligavam seus acampamentos.",
            "Porque os chefes dos bandos consultavam relógios mecânicos para marcar as viagens."
        ],
        "A",
        "O deslocamento dos nômades era um sistema planejado e sazonal, fundamentado no profundo conhecimento ecológico do território."
    ),
    # q22 - Gab C
    (
        "Compare o modo de vida nômade com o sedentário em relação à posse de objetos materiais. O que explica essa diferença?",
        [
            "Os nômades acumulavam muitos móveis pesados porque tinham carros com tração elétrica.",
            "Os sedentários não tinham nenhum objeto porque os celeiros eram proibidos nas aldeias.",
            "Os nômades carregavam poucas coisas para viajar com facilidade, enquanto os sedentários acumulavam mais bens.",
            "Tanto nômades quanto sedentários possuíam exatamente a mesma quantidade de ferramentas.",
            "Os nômades queimavam todas as suas roupas todo mês para não carregar bagagem."
        ],
        "C",
        "A mobilidade contínua exigia que os nômades tivessem apenas itens leves e necessários, enquanto a vida fixa permitiu acumular ferramentas e cerâmicas."
    ),
    # q23 - Gab B
    (
        "Ao término da última glaciação, grandes animais como o mamute foram extintos. Qual foi a resposta adaptativa dos grupos humanos?",
        [
            "Desistiram de procurar comida e esperaram o retorno do gelo em cavernas fechadas.",
            "Desenvolveram a observação das plantas silvestres e a criação de animais, gerando a agricultura.",
            "Passaram a importar alimentos enlatados vindos de outros planetas pelo mar.",
            "Construíram grandes fábricas para produzir carnes artificiais a partir de pedras.",
            "Abandonaram o uso do fogo e passaram a comer folhas secas caídas no chão."
        ],
        "B",
        "A mudança climática e a escassez da megafauna estimularam os seres humanos a domesticar vegetais e pequenos animais, nascendo a agricultura."
    ),
    # q24 - Gab E
    (
        "Nas aldeias sedentárias, por que a construção de celeiros comunitários foi um marco de segurança para as famílias?",
        [
            "Porque serviam como prisões para trancar os animais ferozes que fugiam das matas.",
            "Porque impediam as crianças de brincarem perto dos rios nos dias de chuva forte.",
            "Porque funcionavam como moradias luxuosas destinadas apenas aos guerreiros do bando.",
            "Porque eram locais onde se fabricavam exclusivamente armas pesadas de pedra lascada.",
            "Porque estocavam grãos colhidos para alimentar a população em períodos de seca ou frio."
        ],
        "E",
        "Os celeiros guardavam o excedente alimentar, assegurando a subsistência do grupo durante estiagens ou invernos rigorosos."
    ),
    # q25 - Gab D
    (
        "A necessidade de irrigar terras secas no Crescente Fértil exigiu a abertura de canais fluviais. Que efeito social isso provocou?",
        [
            "Cada agricultor passou a morar isolado sem nunca falar com seus vizinhos de campo.",
            "Os grupos abandonaram o plantio e voltaram imediatamente a viver como caçadores.",
            "As pessoas pararam de usar a água dos rios e passaram a beber apenas orvalho da manhã.",
            "Exigiu trabalho coordenado de muitas pessoas, fortalecendo a liderança e a organização política.",
            "Provocou a destruição de todas as aldeias porque ninguém queria pegar na enxada."
        ],
        "D",
        "As grandes obras de irrigação exigiam planejamento e cooperação de milhares de trabalhadores, estimulando a centralização do poder político."
    ),
    # q26 - Gab B
    (
        "Em Çatalhüyük, na atual Turquia, as casas eram coladas umas às outras e não tinham portas nas ruas. Qual era a função disso?",
        [
            "Impedir a entrada da luz solar para que as pessoas dormissem durante todo o dia.",
            "Oferecer defesa coletiva contra animais e invasores, usando os telhados para circulação.",
            "Evitar que as pessoas vissem o cultivo de trigo que ficava escondido no subsolo.",
            "Garantir que as fogueiras nunca fossem acesas dentro das salas de barro.",
            "Permitir que a água das enchentes entrasse livremente para lavar o piso das casas."
        ],
        "B",
        "As casas geminadas com entrada pelo teto funcionavam como uma fortaleza defensiva contínua, protegendo a aldeia contra ataques externos."
    ),
    # q27 - Gab D
    (
        "Como a domesticação de animais como o boi e o cavalo transformou o trabalho agrícola no período Neolítico?",
        [
            "Os animais comiam todas as sementes e impediam as famílias de fazer a colheita anual.",
            "Os animais eram usados apenas para fazer barulho e espantar as chuvas de granizo.",
            "Os camponeses passaram a trabalhar o dobro de horas porque tinham que carregar os bois nas costas.",
            "A força animal passou a puxar arados e transportar cargas pesadas, aumentando a produção.",
            "Os animais foram trancados em cavernas escuras e nunca pisaram nos campos agrícolas."
        ],
        "D",
        "A tração animal multiplicou a força de trabalho humano, permitindo arar áreas maiores de terra e transportar o excedente agrícola com facilidade."
    ),
    # q28 - Gab A
    (
        "Qual é a relação entre o surgimento do excedente agrícola e o aparecimento de artesãos nas vilas neolíticas?",
        [
            "Como havia comida de sobra, alguns membros puderam se dedicar à cerâmica e à tecelagem.",
            "Como faltava comida para todos, os artesãos foram obrigados a comer barro cozido.",
            "Os governantes expulsaram os agricultores e deixaram apenas os tecelões nas cidades.",
            "Os artesãos eram os únicos que sabiam plantar e colher trigo nas margens dos rios.",
            "A cerâmica era usada apenas para substituir as sementes estragadas nos campos de cultivo."
        ],
        "A",
        "O excedente agrícola liberou parte da comunidade do trabalho da terra, possibilitando a dedicação integral ao artesanato e à metalurgia."
    ),
    # q29 - Gab C
    (
        "Por que o tempo passou a ser medido de forma diferente após a fixação do ser humano na agricultura?",
        [
            "Porque os nômades usavam cronômetros digitais que pararam de funcionar na aldeia.",
            "Porque os agricultores dormiam durante o dia e só trabalhavam durante as noites escuras.",
            "Porque o plantio exigia acompanhar os ciclos da natureza, as estações e a posição dos astros.",
            "Porque as leis escritas proibiram as pessoas de olharem para a Lua e para as estrelas.",
            "Porque a colheita do trigo acontecia todos os dias pela manhã sem nenhuma pausa."
        ],
        "C",
        "A agricultura exigia prever com precisão as épocas de semear, irrigar e colher, estimulando a criação dos primeiros calendários solares e lunares."
    ),
    # q30 - Gab E
    (
        "Como os cultos religiosos mudaram na passagem do modo de vida nômade para o modo de vida agrícola sedentário?",
        [
            "As pessoas pararam de acreditar em qualquer força da natureza e abandonaram os rituais.",
            "Os rituais passaram a homenagear apenas os grandes animais carnívoros das montanhas.",
            "Os templos foram construídos para celebrar as tempestades de areia que secavam as plantações.",
            "Todos os rituais foram proibidos pelos chefes para evitar gastos de lenha nas fogueiras.",
            "Surgiram homenagens à fertilidade da terra, às chuvas, ao Sol e aos ciclos de renovação da vida."
        ],
        "E",
        "A espiritualidade neolítica passou a ter como centro as forças que influenciavam as colheitas, como a fertilidade do solo, o Sol e a água."
    ),
    # q31 - Gab C
    (
        "Um livro escolar afirma que 'a agricultura tornou a vida humana fácil e sem nenhum esforço físico'. Essa frase está correta?",
        [
            "Sim, pois os robôs mecânicos faziam todo o trabalho duro nas plantações neolíticas.",
            "Sim, pois bastava jogar as sementes na pedra e colher os frutos algumas horas depois.",
            "Não, pois a agricultura exigia trabalho braçal pesado, controle de pragas e cuidado diário.",
            "Sim, pois os camponeses trabalhavam apenas dez minutos por mês durante o ano todo.",
            "Sim, pois as cheias dos rios colhiam e embalavam os grãos de forma totalmente automática."
        ],
        "C",
        "A lida agrícola exigia esforço físico contínuo: capinar, irrigar, colher, moer grãos e defender as lavouras contra animais e secas."
    ),
    # q32 - Gab A
    (
        "A escrita surgiu inicialmente na Mesopotâmia por volta de 3.500 a.C. Qual foi o principal motivo prático para essa invenção?",
        [
            "Registrar a quantidade de grãos, rebanhos e impostos guardados nos templos e depósitos.",
            "Criar romances de ficção científica para divertir os caçadores nos dias de chuva.",
            "Permitir que os pássaros lessem mensagens escritas em pequenas placas de madeira.",
            "Substituir totalmente a fala humana nas conversas entre pais e filhos dentro de casa.",
            "Desenhar mapas das estrelas para viajar de foguete para a Lua no inverno."
        ],
        "A",
        "A escrita cuneiforme suméria nasceu da necessidade prática de controlar os estoques de grãos, rebanhos e tributos arrecadados nas cidades."
    ),
    # q33 - Gab E
    (
        "Por que a convivência de muitas pessoas e animais juntos nas primeiras cidades favoreceu o aparecimento de doenças infecciosas?",
        [
            "Porque os animais eram venenosos e mordiam todos os moradores das aldeias.",
            "Porque os rios deixaram de correr água doce e ficaram cheios de óleo queimado.",
            "Porque o frio congelava o sangue de quem colhesse trigo com as próprias mãos.",
            "Porque ninguém mais tomava banho de sol nem bebia água durante o verão inteiro.",
            "Pela proximidade com fezes de animais, acúmulo de lixo e falta de saneamento básico."
        ],
        "E",
        "A aglomeração populacional associada ao confinamento de animais e à ausência de saneamento gerou o ambiente propício para as primeiras epidemias."
    ),
    # q34 - Gab B
    (
        "Qual o papel desempenhado pela tradição oral na transmissão da cultura entre os povos antigos?",
        [
            "Nenhum papel, pois sem livros impressos nenhuma história conseguia ser lembrada.",
            "Garantir a passagem de mitos, técnicas de trabalho e memórias dos mais velhos aos jovens.",
            "Servir apenas para ensinar cantigas infantis que não tinham ligação com a vida real.",
            "Obrigar todos os moradores a esquecerem o que seus antepassados tinham realizado.",
            "Impedir que as pessoas se comunicassem usando palavras faladas no cotidiano."
        ],
        "B",
        "A tradição oral era o veículo fundamental de educação, preservação da memória e identidade coletiva nas comunidades antigas."
    ),
    # q35 - Gab D
    (
        "Observe a frase: 'O território ocupado por um povo ajuda a moldar seus hábitos'. Qual fato histórico comprova essa afirmação?",
        [
            "Povos dos desertos navegavam todos os dias em canoas sobre grandes ondas marinhas.",
            "Povos das montanhas geladas cultivavam abacaxis tropicais no alto das geleiras.",
            "Comunidades da floresta usavam tijolos de gelo para construir suas aldeias de caça.",
            "Povos das margens de rios usavam o barro para erguer casas e a água para irrigação.",
            "Agricultores do Crescente Fértil faziam roupas de pele de foca para resistir ao calor."
        ],
        "D",
        "A cultura material reflete as oportunidades e desafios do meio geográfico: ribeirinhos usavam barro e água para moldar sua civilização."
    ),
    # q36 - Gab D
    (
        "Com a sedentarização e a acumulação de terras e grãos, o que aconteceu com a igualdade social dos antigos bandos nômades?",
        [
            "Todos continuaram tendo rigorosamente as mesmas riquezas e tarefas diárias.",
            "A igualdade aumentou e ninguém mais exercia liderança sobre os outros membros.",
            "A terra foi dividida em partes milimetricamente iguais para cada bebê que nascia.",
            "Surgiram desigualdades sociais, com chefes e sacerdotes no topo e camponeses na base.",
            "Todas as famílias pobres receberam palácios de ouro dados pelos conselhos de anciãos."
        ],
        "D",
        "A apropriação privada do excedente e dos melhores lotes agrícolas gerou estratificação social e concentração de poder e riquezas."
    ),
    # q37 - Gab B
    (
        "Por que as primeiras ferramentas de bronze representaram um avanço em relação às ferramentas de pedra polida?",
        [
            "Porque o bronze era um material muito leve que flutuava no ar com facilidade.",
            "Porque o metal podia ser derretido e moldado em formatos precisos e era mais duradouro.",
            "Porque o bronze não precisava de calor para ser fundido nas forjas dos artesãos.",
            "Porque as espadas de bronze quebravam no primeiro golpe contra galhos de árvores.",
            "Porque o bronze era transparente como água e permitia ver através das lâminas."
        ],
        "B",
        "O bronze (liga de cobre e estanho) permitia fabricar lâminas mais afiadas, resistentes e moldáveis do que qualquer instrumento de pedra."
    ),
    # q38 - Gab E
    (
        "Nas aldeias antigas do vale do Rio Indo, foram encontradas ruas organizadas e poços de água. O que isso demonstra sobre esse povo?",
        [
            "Que viviam como nômades sem nenhum abrigo fixo durante os meses de colheita.",
            "Que não sabiam como armazenar água e dependiam exclusivamente das chuvas.",
            "Que usavam as ruas apenas para corridas de cavalos selvagens durante a noite.",
            "Que não tinham ferramentas nem sabiam moldar tijolos de barro nos fornos.",
            "Que desenvolveram avançada engenharia urbana e planejamento coletivo de sua cidade."
        ],
        "E",
        "As cidades antigas do Vale do Rio Indo demonstram alto grau de planejamento urbano, saneamento e organização social."
    ),
    # q39 - Gab C
    (
        "Como a tecelagem com fios de algodão e lã modificou as vestimentas das populações neolíticas?",
        [
            "Obrigou todos a usarem armaduras pesadas de pedra mesmo em dias de muito calor.",
            "Fez com que as roupas fossem substituídas por folhas de árvores coladas com resina.",
            "Permitiu confeccionar tecidos mais confortáveis, flexíveis e higiênicos do que peles de animais.",
            "Impediu as pessoas de lavarem seus agasalhos durante os períodos de trabalho no campo.",
            "Tornou as roupas tão pesadas que ninguém mais conseguia caminhar pelas aldeias."
        ],
        "C",
        "A tecelagem proporcionou tecidos maleáveis, adaptados às estações do ano e muito mais higiênicos do que as peles brutas de animais."
    ),
    # q40 - Gab A
    (
        "Se um grupo sedentário enfrentasse uma enchente que destruísse seus diques, qual seria o impacto imediato na sua sobrevivência?",
        [
            "Risco de perda da colheita e escassez de alimentos, exigindo reconstrução coletiva.",
            "Felicidade geral porque a água acabaria com todo o trabalho de colher os grãos.",
            "Nenhum problema, pois o grupo podia comprar comida pronta em supermercados vizinhos.",
            "O grupo imediatamente construiria aviões para fugir para outro continente seguro.",
            "A enchente aumentaria a quantidade de ouro enterrado nas salas de suas habitações."
        ],
        "A",
        "A destruição dos diques ameaçava a colheita e a segurança da aldeia, demandando trabalho conjunto imediato para restaurar os canais."
    ),
]

# 20 Questões Difíceis (q41-q60) - Situações-problema investigativas em 2 etapas lógicas
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, D, C, E, B, C, E, D, A, C, D, A, E, B, D, A, E, B, C
q_dificeis = [
    # q41 - Gab A
    (
        "Arqueólogos encontraram em um sítio antigo pontas de sílex lascado e ossos de animais selvagens, mas nenhuma semente cultivada. Qual era o modo de vida desse grupo?",
        [
            "Eram caçadores-coletores nômades do período Paleolítico.",
            "Eram comerciantes de tecidos finos de uma cidade moderna.",
            "Eram fazendeiros que cultivavam milho em grandes estufas.",
            "Eram marinheiros que viajavam apenas em barcos a vapor.",
            "Eram metalúrgicos que trabalhavam com fornos de ferro."
        ],
        "A",
        "**Etapa 1:** A presença de ferramentas de pedra lascada e ossos de animais selvagens indica dependência exclusiva da caça e ausência de agricultura.\n- **Etapa 2:** Sem sementes domesticadas nem moradias fixas, conclui-se que o grupo vivia como caçador-coletor nômade no período Paleolítico."
    ),
    # q42 - Gab B
    (
        "Uma escavação revelou restos de casas de adobe, foices de pedra polida, sementes de cevada carbonizadas e ossos de cabras com marcas de corte. O que esses vestígios provam?",
        [
            "Que o grupo vivia viajando todos os dias sem fixar moradia.",
            "Que a comunidade era sedentária e dominava a agricultura e a domesticação.",
            "Que as pessoas se alimentavam exclusivamente da pesca em alto-mar.",
            "Que a aldeia foi destruída por máquinas de guerra feitas de alumínio.",
            "Que o local era apenas um abrigo temporário de caça usado por uma noite."
        ],
        "B",
        "**Etapa 1:** As casas de tijolo de barro (adobe) atestam habitação permanente, e as foices de pedra polida serviam para ceifar lavouras.\n- **Etapa 2:** As sementes de cevada e os ossos de animais de curral comprovam a prática consolidada da agricultura e da pecuária neolítica."
    ),
    # q43 - Gab D
    (
        "Durante uma seca severa no vale do Rio Nilo, uma aldeia que possuía canais de irrigação e celeiros cheios conseguiu sobreviver, enquanto grupos vizinhos sem essas estruturas passaram fome. O que explica essa vantagem?",
        [
            "A aldeia vencedora comprou água mineral engarrafada em outros países.",
            "Os agricultores locais conseguiram fazer chover dançando em volta do fogo.",
            "Os vizinhos tinham ouro, mas não sabiam como transformá-lo em pães frescos.",
            "A engenharia hidráulica e o armazenamento de excedentes garantiram segurança alimentar.",
            "A seca atingiu apenas os campos que não tinham árvores frutíferas plantadas."
        ],
        "D",
        "**Etapa 1:** Os canais de irrigação permitiam conduzir água do rio até as plantações mesmo com a redução do volume hídrico.\n- **Etapa 2:** Os grãos estocados nos celeiros durante as boas colheitas supriram a alimentação da população durante os meses de escassez."
    ),
    # q44 - Gab C
    (
        "Em um sítio do Neolítico, túmulos de chefes continham colares de pedras raras e armas de cobre, enquanto a maioria dos túmulos continha apenas tigelas simples de barro. O que essa diferença funerária revela?",
        [
            "Que todas as pessoas da aldeia possuíam rigorosamente os mesmos direitos.",
            "Que os chefes eram enterrados com pedras porque não gostavam de cerâmica.",
            "O surgimento de hierarquias e desigualdades sociais na comunidade.",
            "Que as crianças recebiam mais armas do que os guerreiros adultos.",
            "Que os potes de barro valiam mais do que todas as joias de cobre."
        ],
        "C",
        "**Etapa 1:** O tratamento funerário diferenciado reflete a posição e o prestígio ocupados pelos indivíduos durante a vida social.\n- **Etapa 2:** A presença de bens de luxo nos túmulos de chefes evidencia a consolidação da estratificação e da desigualdade social na aldeia."
    ),
    # q45 - Gab E
    (
        "Uma aldeia com 200 habitantes colheu grãos suficientes para alimentar 300 pessoas durante um ano. Que decisão os líderes puderam tomar com essa sobra de comida?",
        [
            "Obrigar todos os moradores a jogarem a comida excedente nas águas do rio.",
            "Mandar todas as famílias embora para que a aldeia ficasse deserta no inverno.",
            "Destruir as plantações para que ninguém mais precisasse colher trigo no ano seguinte.",
            "Parar de produzir cerâmica para não ter onde guardar a colheita realizada.",
            "Liberar alguns jovens para trabalharem em tempo integral na cerâmica e na segurança."
        ],
        "E",
        "**Etapa 1:** A produção além das necessidades de consumo imediato constitui o excedente alimentar econômico.\n- **Etapa 2:** Essa sobra calórica garantiu o sustento de especialistas (artesãos, soldados, sacerdotes), impulsionando a divisão social do trabalho."
    ),
    # q46 - Gab B
    (
        "Ao comparar duas ferramentas de corte antigas, um pesquisador notou que uma foi feita por lascamento direto e a outra por polimento em areia úmida. Qual delas exigiu mais etapas de trabalho?",
        [
            "A ferramenta lascada, pois quebrava com facilidade nas mãos do caçador.",
            "A ferramenta polida, pois exigia selecionar a rocha, desgastar a lâmina e afiar a borda.",
            "Ambas exigiam exatamente o mesmo tempo de dez segundos de trabalho.",
            "Nenhuma das duas, pois os povos antigos encontravam as facas prontas na terra.",
            "A pedra lascada, pois era preciso derreter o sílex em fornos de alta temperatura."
        ],
        "B",
        "**Etapa 1:** O lascamento consiste em desferir golpes diretos de percussão para destacar lâminas afiadas de maneira rápida.\n- **Etapa 2:** O polimento neolítico requeria atrito contínuo com abrasivos (areia e água), demandando planejamento e múltiplas etapas de acabamento."
    ),
    # q47 - Gab C
    (
        "Uma comunidade nômade percebeu que uma manada de renas mudou seu caminho anual por causa do congelamento de um vale. Qual foi a atitude necessária para a sobrevivência do bando?",
        [
            "Permanecer esperando no mesmo local até que todas as renas decidissem voltar.",
            "Acender grandes fogueiras para tentar descongelar a montanha inteira em um dia.",
            "Alterar sua rota migratória e seguir os rastros dos animais para novas pastagens.",
            "Construir uma represa de terra para impedir que o vento frio entrasse no vale.",
            "Iniciar imediatamente o cultivo de café e cana-de-açúcar sobre o solo de gelo."
        ],
        "C",
        "**Etapa 1:** Comunidades nômades dependiam do movimento da fauna para obter carne, peles e ossos para vestimentas e armas.\n- **Etapa 2:** A alteração na rota da manada forçava o bando a adaptar seu itinerário migratório, demonstrando flexibilidade ecológica."
    ),
    # q48 - Gab E
    (
        "Por que as aldeias agrícolas que se instalaram perto de grandes rios como o Eufrates cresceram mais rápido do que aquelas instaladas em desertos secos?",
        [
            "Porque os desertos não tinham pedras para fazer fogueiras nas noites frias.",
            "Porque os rios tinham peixes dourados que ensinavam as pessoas a falar.",
            "Porque nos desertos as pessoas eram proibidas de ter animais de estimação.",
            "Porque nas margens dos rios os animais selvagens nunca atacavam as habitações.",
            "Porque as margens fluviais ofereciam solo fértil, água contínua e transporte fácil."
        ],
        "E",
        "**Etapa 1:** A proximidade da água doce garantia irrigação regular e solo adubado periodicamente pelo limo das enchentes.\n- **Etapa 2:** A abundância de recursos e a facilidade de transporte fluvial sustentaram colheitas recordes e acelerado crescimento demográfico."
    ),
    # q49 - Gab D
    (
        "Em um vaso de cerâmica de 6.000 anos, químicos detectaram resíduos de gordura de leite de cabra e azeite vegetal. O que esses dados científicos confirmam?",
        [
            "Que a cerâmica era usada exclusivamente para queimar lixo fora das aldeias.",
            "Que os povos antigos compravam produtos importados em latas de metal lacradas.",
            "Que as pessoas daquela época não sabiam como domesticar oliveiras nem cabras.",
            "Que o grupo praticava a pecuária leiteira e o cultivo de oliveiras, usando cerâmica para estocar.",
            "Que o vaso foi fabricado por caçadores do Paleolítico que não conheciam animais."
        ],
        "D",
        "**Etapa 1:** Os resíduos orgânicos identificados por análises laboratoriais comprovam o consumo de laticínios e óleos vegetais processados.\n- **Etapa 2:** Isso atesta a existência de cabras domesticadas e cultivo agrícola associados à tecnologia cerâmica de vedação e armazenamento."
    ),
    # q50 - Gab A
    (
        "Um grupo sedentário resolveu construir um dique de 500 metros de comprimento para proteger suas lavouras de trigo. Por que essa tarefa não podia ser feita por apenas uma família?",
        [
            "Porque exigia escavação de toneladas de terra, coordenação de tarefas e muitas semanas de esforço.",
            "Porque as leis religiosas mandavam que apenas os sacerdotes tocassem na terra dos rios.",
            "Porque uma família sozinha era proibida de beber a água que corria nas margens fluviais.",
            "Porque os diques tinham que ser erguidos em menos de cinco minutos antes do meio-dia.",
            "Porque o barro dos rios só endurecia se mil pessoas pisassem nele ao mesmo tempo."
        ],
        "A",
        "**Etapa 1:** Obras de engenharia hidráulica de grande escala envolviam a movimentação de imensas cargas de materiais e terraplenagem contínua.\n- **Etapa 2:** A complexidade e magnitude do projeto demandavam o trabalho cooperativo e disciplinado de toda a comunidade da aldeia."
    ),
    # q51 - Gab C
    (
        "Por que o tear neolítico pode ser considerado uma tecnologia revolucionária para a qualidade de vida das primeiras vilas?",
        [
            "Porque produzia tecidos de aço que protegiam as casas contra terremotos e chuvas.",
            "Porque funcionava com motores a vapor que trabalhavam sem nenhuma ajuda de operários.",
            "Porque permitiu cruzar fios vegetais e animais, criando roupas higiênicas e ajustadas ao corpo.",
            "Porque eliminou a necessidade de lavar as roupas feitas de pele crua de mamute.",
            "Porque transformava terra seca em pedaços de couro macio prontos para o uso diário."
        ],
        "C",
        "**Etapa 1:** O tear possibilitou entrelaçar fibras vegetais (linho, algodão) e animais (lã de ovelha) com padronização e rapidez.\n- **Etapa 2:** As vestimentas tecidas superaram as peles cruas em termos de conforto térmico, maleabilidade e higiene pessoal dos aldeões."
    ),
    # q52 - Gab D
    (
        "Analise a seguinte situação: Uma comunidade de 50 pessoas caçadoras coletava sementes em uma campina. Se colhessem todas as sementes sem deixar nada no solo, o que aconteceria no ano seguinte?",
        [
            "As sementes nasceriam o dobro mais rápido porque a terra gostava de ficar limpa.",
            "Outros tipos de árvores gigantes brotariam da noite para o dia no mesmo local.",
            "O solo se transformaria em rocha de ferro e nenhum animal voltaria a pastar na área.",
            "Não haveria germinação de novas plantas daquela espécie, forçando o bando a migrar.",
            "Os caçadores inventariam máquinas agrícolas para repor as plantas em poucos segundos."
        ],
        "D",
        "**Etapa 1:** Sem sementes deixadas no solo ou dispersas naturalmente pela fauna, o ciclo biológico de reprodução da planta é interrompido.\n- **Etapa 2:** Diante da escassez do alimento vegetal na estação seguinte, o grupo nômade enfrentaria fome e seria forçado a mudar de rota."
    ),
    # q53 - Gab A
    (
        "Como a domesticação de sementes alterou a própria biologia das plantas cultivadas ao longo dos séculos?",
        [
            "Os agricultores selecionavam grãos maiores e mais fáceis de colher, gerando espigas mais produtivas.",
            "As sementes aprenderam a andar sozinhas até os sulcos abertos na terra úmida.",
            "As plantas pararam de precisar de água e passaram a crescer apenas no escuro das salas.",
            "Os grãos tornaram-se venenosos para evitar que os pássaros da floresta os comessem.",
            "Todas as plantas cultivadas passaram a produzir frutos feitos inteiramente de cobre maciço."
        ],
        "A",
        "**Etapa 1:** A seleção artificial consiste em escolher intencionalmente as sementes dos melhores espécimes para o plantio da safra seguinte.\n- **Etapa 2:** Esse processo milenar modificou a morfologia das plantas silvestres, resultando em espigas de grãos mais fartas e nutritivas."
    ),
    # q54 - Gab E
    (
        "Um historiador afirmou que 'a sedentarização não ocorreu no mesmo ano em todas as partes do planeta'. O que comprova essa afirmação?",
        [
            "Porque em alguns continentes as pessoas decidiram nunca mais se alimentar de plantas.",
            "Porque a Terra tinha luas diferentes que iluminavam apenas os países da América do Sul.",
            "Porque todas as florestas do planeta foram queimadas por cometas no início do Neolítico.",
            "Porque os governantes modernos proibiram os povos de plantarem trigo ao mesmo tempo.",
            "Porque cada povo enfrentava condições de clima e vegetação distintas, desenvolvendo técnicas em ritmos próprios."
        ],
        "E",
        "**Etapa 1:** O desenvolvimento histórico não é linear nem uniforme; as condições biogeográficas variam intensamente entre as regiões da Terra.\n- **Etapa 2:** O Crescente Fértil, a China, a Mesoamérica e os Andes iniciaram a agricultura em períodos históricos distintos e de forma autônoma."
    ),
    # q55 - Gab B
    (
        "Em Jericó, arqueólogos encontraram uma grande torre de pedra de oito metros de altura construída no Neolítico. O que essa construção revela sobre a comunidade da época?",
        [
            "Que a aldeia não tinha nenhum habitante e a torre foi deixada por viajantes do espaço.",
            "Que possuíam avançada capacidade de engenharia e organização militar para vigiar o território.",
            "Que a torre era usada apenas para estocar brinquedos eletrônicos das crianças da vila.",
            "Que os moradores não sabiam como usar o barro e usavam apenas pedras soltas do chão.",
            "Que a estrutura servia como farol para orientar aviões que pousavam no vale do rio."
        ],
        "B",
        "**Etapa 1:** A edificação de uma torre de pedra de oito metros exigiu cálculo de peso, corte de blocos e centenas de trabalhadores mobilizados.\n- **Etapa 2:** Sua função primordial de vigia e defesa atesta o planejamento estratégico da aldeia para proteger seus bens e excedentes agrícolas."
    ),
    # q56 - Gab D
    (
        "Por que a invenção da roda, ocorrida nas sociedades sedentárias do final do Neolítico, revolucionou a economia antiga?",
        [
            "Porque substituiu os barcos e fez com que os rios fossem completamente abandonados.",
            "Porque as rodas eram feitas de ouro e serviam como moedas de troca em feiras livres.",
            "Porque as crianças usavam as rodas para brincar enquanto os pais descansavam nas vilas.",
            "Porque facilitou o transporte de pesadas cargas de grãos e impulsionou o comércio entre vilas.",
            "Porque as rodas impediam os animais de fugirem dos currais durante as noites escuras."
        ],
        "D",
        "**Etapa 1:** Antes da roda, o transporte terrestre dependia da força física humana ou de esteiras arrastadas sobre o solo irregular.\n- **Etapa 2:** A aplicação da roda em carroças tracionadas por animais multiplicou a velocidade e a capacidade de transporte de excedentes comerciais."
    ),
    # q57 - Gab A
    (
        "Um agricultor do Neolítico guardou 40 cestos de trigo em potes de cerâmica vedados com betume e deixou outros 40 cestos em sacos de palha aberta. O que ele observou três meses depois?",
        [
            "Os grãos nos potes vedados estavam conservados, enquanto os nos sacos de palha foram atacados por umidade e insetos.",
            "Os dois lotes de grãos desapareceram porque se transformaram em água potável.",
            "O trigo nos sacos de palha virou ouro e os dos potes de barro viraram pedras duras.",
            "Nenhuma diferença ocorreu porque a cerâmica apodrecia mais rápido do que a palha úmida.",
            "Os grãos dos potes vedados cresceram sozinhos e formaram uma floresta dentro de casa."
        ],
        "A",
        "**Etapa 1:** A cerâmica cozida e vedada com substâncias impermeabilizantes impede a entrada de umidade, fungos e roedores.\n- **Etapa 2:** Já recipientes permeáveis de palha expõem os grãos à decomposição biológica e ao ataque de pragas, confirmando o valor da cerâmica."
    ),
    # q58 - Gab E
    (
        "Como a contabilidade rudimentar feita com pequenas fichas de argila (tokens) na Mesopotâmia preparou o caminho para a escrita?",
        [
            "As pessoas jogavam as fichas no rio para fazer barulho e assustar peixes perigosos.",
            "As fichas derretiam no fogo e formavam imagens mágicas dos chefes da cidade.",
            "Os soldados usavam as peças de argila para atirar com fundas nos animais predadores.",
            "As crianças desenhavam animais nas peças para fazer colares e pulseiras decorativas.",
            "Cada ficha representava uma quantidade de bois ou grãos; mais tarde, gravaram esses símbolos em placas."
        ],
        "E",
        "**Etapa 1:** Inicialmente, pequenas fichas geométricas de argila representavam fisicamente cabeças de gado, medidas de grãos e jarras de óleo.\n- **Etapa 2:** Para simplificar, os escribas passaram a imprimir os contornos dessas peças em tabletes úmidos de argila, dando origem aos pictogramas e à escrita."
    ),
    # q59 - Gab B
    (
        "Em um vale montanhoso, dois povos vizinhos conviviam: um deles ainda praticava o nomadismo de caça e o outro era sedentário e cultivava hortas. Como esses grupos costumavam interagir?",
        [
            "Eles nunca se viram porque os nômades andavam apenas vendados pelos caminhos.",
            "Praticavam o escambo, trocando peles e carnes de caça por grãos cultivados e potes de cerâmica.",
            "Os sedentários destruíam todas as suas hortas para não conversar com os caçadores.",
            "Os dois grupos viviam em guerra contínua até que todos os moradores fossem extintos.",
            "Eles trocavam carros motorizados e moedas de papel cunhadas pelo governo central."
        ],
        "B",
        "**Etapa 1:** Sociedades com economias distintas e complementares encontravam vantagens mútuas na cooperação econômica não violenta.\n- **Etapa 2:** O escambo (troca direta de mercadorias sem moeda) permitia aos caçadores obter grãos e cerâmica e aos agricultores adquirir peles e carnes silvestres."
    ),
    # q60 - Gab C
    (
        "Considere a seguinte tese: 'A sedentarização e a agricultura alteraram para sempre a relação do ser humano com a natureza'. Qual argumento comprova essa tese?",
        [
            "O ser humano parou de usar os recursos naturais e passou a viver sem água e sem comida.",
            "A natureza deixou de existir e todo o planeta Terra transformou-se em uma única caverna fria.",
            "A humanidade deixou de apenas recolher o que a terra dava e passou a transformar ativamente o meio ambiente.",
            "Os animais selvagens tomaram conta de todas as cidades e expulsaram os agricultores dos vales fluviais.",
            "O clima global congelou completamente e os rios nunca mais voltaram a correr até os oceanos."
        ],
        "C",
        "**Etapa 1:** No Paleolítico, os seres humanos adaptavam sua sobrevivência às ofertas espontâneas dos ecossistemas naturais.\n- **Etapa 2:** Com a Revolução Neolítica, a ação humana passou a remodelar ativamente o relevo, a hidrografia e a biologia de plantas e animais para produzir sua subsistência."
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
    linhas.append('objeto_de_conhecimento: "O que forma um povo: do nomadismo aos primeiros povos sedentarizados"')
    linhas.append('habilidades: "EF05HI01"')
    linhas.append('ebook_fonte: "content/fundamental-1/5-ano/historia/cap-01-nomadismo-sedentarizacao-primeiros-povos/ebooks/ef05hi01.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["Nomadismo", "Sedentarização", "Revolução Neolítica", "Agricultura", "Domesticação", "Crescente Fértil", "Cultura Material"]')
    linhas.append('fonte_bibliografica: "Childe (1981), Diamond (2017), Pinsky (2011), Funari (2006), Brasil/MEC - BNCC (2018)"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios Homologada: O que Forma um Povo — Do Nomadismo aos Primeiros Povos Sedentarizados\n")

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
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018.")
    linhas.append("- CHILDE, Vere Gordon. A Evolução Cultural do Homem. 5. ed. Rio de Janeiro: Zahar Editores, 1981.")
    linhas.append("- DIAMOND, Jared. Armas, Germes e Aço: Os destinos das sociedades humanas. 21. ed. Rio de Janeiro: Record, 2017.")
    linhas.append("- FUNARI, Pedro Paulo Abreu. Arqueologia. 2. ed. São Paulo: Contexto, 2006.")
    linhas.append("- PINSKY, Jaime. As Primeiras Civilizações. 25. ed. São Paulo: Contexto, 2011.\n")

    return "\n".join(linhas)

def testar_e_validar():
    conteudo = gerar_conteudo()
    
    # Validação prévia de guardrails
    gabs = [g.upper() for g in re.findall(r'\*\*Gabarito:\*\*\s*(?:Alternativa\s*)?\(?([A-Ea-e])\)?', conteudo)]
    print(f"Total de gabaritos encontrados: {len(gabs)}")
    from collections import Counter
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

    # Gravar arquivo temporário
    with open(caminho_temp_abs, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho temporário gravado em: {caminho_temp_abs}")

    # Chamar validador oficial
    cmd = ["python", caminho_validador, caminho_temp_abs, caminho_dest_abs]
    print(f"Executando: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=dir_base)
    print("SAÍDA DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"FALHA NO VALIDADOR: exit code {res.returncode}")
    print("Sucesso absoluto na validação e homologação do Capítulo 01!")

if __name__ == "__main__":
    testar_e_validar()

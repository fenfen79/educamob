# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de História - 5º Ano - Capítulo 05
Habilidades: EF05HI06, EF05HI07, EF05HI08, EF05HI09
Objeto: As tradições orais e a valorização da memória / O surgimento da escrita e a noção de fonte para a transmissão de saberes, culturas e histórias
Destino: content/fundamental-1/5-ano/historia/cap-05-tradicoes-orais-escrita-marcos-memoria/ebooks/ef05hi06-ef05hi09-exercicios.md
"""

import os
import sys
import subprocess
import re
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"content/fundamental-1/5-ano/historia/cap-05-tradicoes-orais-escrita-marcos-memoria/ebooks/ef05hi06-ef05hi09-exercicios.md"
arquivo_temporario = r"temp_draft_ef05hi06_ef05hi09.md"
habilidade = "EF05HI06"
slug_objeto = "as-tradicoes-orais-e-a-valorizacao-da-memoria-o-surgimento-da-escrita-e-a-nocao-de-fonte"

# 20 Questões Básicas (q01-q20) - 1 passo cognitivo direto
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - Gab A
    (
        "Em História, o que é uma fonte histórica?",
        [
            "Todo vestígio material, escrito, visual ou oral produzido pelos seres humanos no passado.",
            "Apenas os livros impressos de histórias de ficção infantil vendidos nas livrarias.",
            "Somente os documentos oficiais assinados por presidentes e reis em papel dourado.",
            "Uma nascente de água doce que abastece os canais de irrigação nas plantações.",
            "Um aparelho eletrônico de telefone usado para gravar conversas entre os alunos."
        ],
        "A",
        "Fonte histórica é qualquer vestígio (material, textual, imagético ou oral) deixado pela ação humana que permite investigar o passado."
    ),
    # q02 - Gab B
    (
        "Qual é um exemplo de fonte histórica material deixada por povos antigos?",
        [
            "Uma mensagem de voz gravada em um aplicativo de celular moderno.",
            "Um vaso de cerâmica cozida e uma ferramenta de pedra lascada.",
            "Um programa de televisão que entrevista atletas famosos de futebol.",
            "Um livro digital armazenado na memória de um computador de escola.",
            "Uma canção cantada pelos pássaros no alto das árvores do bosque."
        ],
        "B",
        "Fontes materiais são vestígios físicos e artefatos concretos, como utensílios de cerâmica, ferramentas líticas e ruínas de habitações."
    ),
    # q03 - Gab C
    (
        "Quem são os griôs nas sociedades tradicionais da África ocidental?",
        [
            "Soldados armados encarregados de vigiar as muralhas das cidades no inverno.",
            "Comerciantes estrangeiros que compravam seda e pedras preciosas no litoral.",
            "Mestres da palavra, poetas e guardiões da memória oral e da história comunitária.",
            "Médicos modernos que trabalhavam em hospitais públicos nas capitais.",
            "Crianças escolhidas para cuidar dos animais de curral nas aldeias da savana."
        ],
        "C",
        "Os griôs (ou djélis) são os tradicionais sábios africanos responsáveis pela preservação e transmissão oral da genealogia, história e códigos morais."
    ),
    # q04 - Gab D
    (
        "Qual instrumento tradicional de cordas os griôs costumam tocar ao narrar histórias?",
        [
            "O piano elétrico moderno com teclas brancas e pretas.",
            "A bateria com pratos de metal usada em shows musicais.",
            "O violão eletrônico conectado a amplificadores de som.",
            "A kora, instrumento feito de cabaça oca e cordas de tripa animal.",
            "A flauta de plástico colorida usada em aulas de música."
        ],
        "D",
        "A kora é o instrumento de cordas sagrado que acompanha as narrativas poéticas e históricas dos mestres griôs na África Ocidental."
    ),
    # q05 - Gab E
    (
        "Como os povos indígenas originários do Brasil transmitem seus saberes ancestrais às crianças?",
        [
            "Por meio de exames escritos aplicados por computadores nas florestas.",
            "Exclusivamente por cartas diplomáticas enviadas a cada semana pelos correios.",
            "Obrigando as crianças a lerem livros impressos em outros continentes.",
            "Através de mensagens de texto transmitidas por aparelhos de televisão.",
            "Pela tradição oral, reunidos ao redor da fogueira noturna ouvindo os anciãos."
        ],
        "E",
        "A oralidade viva é a principal via de educação comunitária indígena: anciãos e pajés contam mitos, técnicas e tradições aos mais jovens."
    ),
    # q06 - Gab B
    (
        "Onde e como era registrada a escrita cuneiforme na Mesopotâmia Antiga?",
        [
            "Em folhas de papel fino usando canetas de tinta azul nos mercados livres.",
            "Em tabuletas de argila úmida gravadas com estiletes de junco e secas ao sol.",
            "Em placas de plástico flexível pintadas com tintas industriais à prova de água.",
            "Em telas de vidro iluminadas por lâmpadas elétricas dentro dos templos.",
            "Em pedaços de couro animal costurados em formato de cadernos de escola."
        ],
        "B",
        "A escrita cuneiforme era gravada com estiletes que deixavam marcas triangulares em forma de cunha em tabletes úmidos de argila."
    ),
    # q07 - Gab C
    (
        "Qual foi a inovação fundamental do alfabeto fonético criado pelos fenícios?",
        [
            "Criar mais de cinco mil desenhos diferentes para cada tipo de árvore do mundo.",
            "Proibir qualquer pessoa de usar a escrita para registrar produtos comerciais.",
            "Usar apenas 22 letras em que cada símbolo representa um som da voz humana.",
            "Inventar a prensa mecânica de madeira para imprimir livros em poucas horas.",
            "Substituir todas as letras por números matemáticos que ninguém sabia ler."
        ],
        "C",
        "O alfabeto fenício revolucionou a escrita ao associar cada signo gráfico a um fonema (som elementar da voz), tornando a escrita rápida e acessível."
    ),
    # q08 - Gab D
    (
        "O que Johannes Gutenberg inventou por volta de 1450 na Europa?",
        [
            "A caneta esferográfica de plástico que não precisava de tinta de carvão.",
            "A máquina fotográfica digital capaz de tirar fotos coloridas instantâneas.",
            "O telefone celular para conversar com pessoas que moravam em outros países.",
            "A prensa de tipos metálicos móveis, que permitiu imprimir livros em série.",
            "O microscópio eletrônico usado pelos cientistas para estudar bactérias."
        ],
        "D",
        "Gutenberg desenvolveu a prensa de tipos móveis metálicos reutilizáveis, permitindo a produção rápida e em larga escala de livros impressos."
    ),
    # q09 - Gab E
    (
        "O que são marcos de memória presentes nas cidades brasileiras?",
        [
            "Lojas que vendem alimentos frescos e roupas aos moradores do bairro.",
            "Postos de combustível instalados nas esquinas das avenidas movimentadas.",
            "Árvores silvestres que nasceram sozinhas nas margens dos rios urbanos.",
            "Fábricas de cimento que produzem vigas para erguer pontes e viadutos.",
            "Monumentos, estátuas, placas e nomes de ruas que homenageiam o passado."
        ],
        "E",
        "Marcos de memória são intervenções no espaço público (bustos, praças, nomes de logradouros) que elegem e celebram acontecimentos ou personagens."
    ),
    # q10 - Gab A
    (
        "Por que os nomes de ruas e monumentos públicos representam escolhas políticas?",
        [
            "Porque foram decididos por autoridades para celebrar quem eles julgavam importante.",
            "Porque as estátuas caem do céu naturalmente e ficam onde tocam o solo da cidade.",
            "Porque os nomes das ruas são sorteados em jogos de dados pelas crianças do bairro.",
            "Porque todas as pessoas da cidade votam para escolher cada estátua que é erguida.",
            "Porque as praças são nomeadas apenas por animais selvagens que visitam as vilas."
        ],
        "A",
        "Os marcos de memória materializam escolhas de governantes e elites de determinada época, promovendo certas figuras históricas e silenciando outras."
    ),
    # q11 - Gab C
    (
        "Quais grupos sociais foram historicamente menos homenageados em monumentos no Brasil?",
        [
            "Os generais do exército e os presidentes da República no século vinte.",
            "Os grandes fazendeiros de café e os nobres da corte do imperador.",
            "Mulheres, povos indígenas originários, pessoas negras e trabalhadores pobres.",
            "Os reis de Portugal que governaram as terras coloniais no período do império.",
            "Os donos de bancos e os grandes proprietários de terras do interior paulista."
        ],
        "C",
        "A memória pública oficial tradicionalmente privilegiou elites masculinas, silenciando o protagonismo de mulheres, negros, indígenas e trabalhadores."
    ),
    # q12 - Gab D
    (
        "Como as comunidades indígenas e rurais tradicionais costumam medir a passagem do tempo?",
        [
            "Pelo tique-taque exato de relógios de pulso que apitam a cada dez minutos.",
            "Pelos cronômetros dos telefones celulares que marcam segundos na tela.",
            "Pelo barulho dos motores das fábricas instaladas perto das grandes florestas.",
            "Pelos ciclos da natureza, como a posição do Sol, fases da Lua e épocas de chuva.",
            "Por calendários eletrônicos que mudam de cor a cada dia da semana no inverno."
        ],
        "D",
        "A temporalidade das comunidades tradicionais rege-se pelos ritmos ecológicos: estações de cheia e vazante, astros e épocas de plantio e colheita."
    ),
    # q13 - Gab E
    (
        "No Cerrado e na Amazônia, em quais dois grandes ciclos os povos indígenas costumam dividir o ano?",
        [
            "Em época de neve congelada e época de tempestades de gelo nas montanhas.",
            "Em dias de trabalho com computadores e dias de descanso em praias quentes.",
            "Em semanas de caça com leões ferozes e semanas de natação em piscinas.",
            "Em meses de colheita de maçãs doces e meses de queima de folhas secas.",
            "Na estação das chuvas (rio cheio) e na estação da seca (vazante do rio)."
        ],
        "E",
        "Na Amazônia e no Cerrado, a temporalidade não segue as quatro estações europeias, mas a alternância ecológica entre o período chuvoso e o período seco."
    ),
    # q14 - Gab A
    (
        "O que caracteriza a percepção do tempo linear e mecânico nas cidades industriais?",
        [
            "O tempo dividido rigidamente em horas, minutos e segundos medidos pelo relógio.",
            "A marcação dos dias baseada apenas no canto dos pássaros que vivem nas árvores.",
            "A liberdade de cada pessoa trabalhar apenas no horário em que desejar no dia.",
            "A contagem do tempo pelo florescimento de plantas medicinais nas florestas.",
            "O descanso obrigatório de todas as fábricas durante os períodos de maré cheia."
        ],
        "A",
        "A temporalidade industrial ocidental é linear e mecânica, disciplinada pelo relógio pontual e voltada para a produtividade econômica contínua."
    ),
    # q15 - Gab B
    (
        "Ao examinar pinturas em cavernas ou fotografias de época, que categoria de registro o pesquisador está analisando?",
        [
            "Fontes orais transmitidas por cantadores em feiras de artesanato.",
            "Fontes visuais ou iconográficas que registram aspectos do passado.",
            "Fontes escritas em leis oficiais aprovadas por conselhos de ministros.",
            "Vestígios fósseis que não tiveram nenhuma participação de seres humanos.",
            "Documentos eletrônicos armazenados em memórias digitais modernas."
        ],
        "B",
        "Pinturas murais, fotografias, gravuras e mapas históricos são classificados como fontes visuais ou iconográficas."
    ),
    # q16 - Gab D
    (
        "Por que o historiador Amadou Hampâté Bâ comparou a morte de um ancião africano a uma biblioteca queimada?",
        [
            "Porque os anciãos guardavam milhares de livros de papel dentro de suas casas.",
            "Porque na África antiga todas as bibliotecas eram feitas de palha seca inflamável.",
            "Porque os anciãos eram os únicos que sabiam consertar estantes de madeira quebradas.",
            "Porque os mais velhos guardavam na memória viva saberes e histórias inestimáveis.",
            "Porque as bibliotecas públicas foram destruídas por tempestades de areia no verão."
        ],
        "D",
        "A metáfora exalta o valor imensurável da memória oral dos mais velhos, que funcionam como verdadeiros guardiões e repositórios vivos da história ancestral."
    ),
    # q17 - Gab E
    (
        "Qual era o trabalho dos monges copistas nos mosteiros medievais antes da invenção da imprensa?",
        [
            "Eles viajavam de barco pelo mundo vendendo jornais impressos aos camponeses.",
            "Eles consertavam máquinas a vapor nas primeiras oficinas industriais da Europa.",
            "Eles pintavam murais nas ruas da cidade usando tintas de carvão vegetal moído.",
            "Eles fabricavam papel de plástico para que os alunos pudessem escrever poesias.",
            "Eles copiavam livros inteiros pacientemente à mão em folhas de pergaminho."
        ],
        "E",
        "Antes da prensa de tipos móveis, cada livro era copiado manualmente palavra por palavra por monges copistas, tornando as obras raras e caríssimas."
    ),
    # q18 - Gab A
    (
        "O que significa dizer que uma fonte histórica não fala por si mesma?",
        [
            "Que o historiador precisa analisá-la com espírito crítico e fazer perguntas ao documento.",
            "Que os documentos do passado foram todos escritos em línguas que ninguém compreende.",
            "Que as cartas antigas não emitem sons musicais quando são abertas na biblioteca.",
            "Que o historiador deve aceitar tudo o que está escrito na fonte como verdade absoluta.",
            "Que as fotografias antigas perdem a cor quando são guardadas em gavetas de madeira."
        ],
        "A",
        "O documento histórico não traz a verdade pronta: ele exige contextualização, interpretação crítica e confronto com outros vestígios pelo historiador."
    ),
    # q19 - Gab B
    (
        "Qual é o marco inicial de contagem de anos utilizado pelo calendário oficial brasileiro?",
        [
            "O ano da chegada dos colonizadores portugueses à costa do Brasil em 1500.",
            "O nascimento de Jesus Cristo, dividindo a história em antes e depois de Cristo.",
            "O início da construção da cidade de Brasília no planalto central do país.",
            "A proclamação da independência do Brasil nas margens do Rio Ipiranga em 1822.",
            "A invenção da escrita cuneiforme pelos sacerdotes das cidades da Mesopotâmia."
        ],
        "B",
        "O calendário oficial adotado no Brasil é o gregoriano cristão, que adota convencionalmente o nascimento de Cristo como marco inicial da era comum."
    ),
    # q20 - Gab C
    (
        "Como a internet e as mídias digitais alteraram a circulação de informações no mundo de hoje?",
        [
            "Fizeram com que as cartas de papel demorassem muito mais tempo para chegar pelo correio.",
            "Proibiram as pessoas de lerem livros e jornais em qualquer cidade do planeta Terra.",
            "Permitiram a transmissão instantânea de notícias, mas trouxeram o desafio das notícias falsas.",
            "Eliminaram todas as diferenças culturais entre os povos que vivem em continentes distantes.",
            "Fizeram com que todas as escolas fechassem porque ninguém mais precisa de professores."
        ],
        "C",
        "A era digital proporcionou velocidade e democratização da informação em tempo real, exigindo ao mesmo tempo rigor contra a desinformação (fake news)."
    ),
]

# 20 Questões Intermediárias (q21-q40) - 2 passos cognitivos (comparação, causa e efeito, cenários)
# Seq: A, C, B, E, D, B, D, A, C, E, C, A, E, B, D, D, B, E, C, A
q_intermediarias = [
    # q21 - Gab A
    (
        "Compare a importância da escrita no Egito Antigo com o uso da escrita após a imprensa de Gutenberg. O que mudou?",
        [
            "No Egito era restrita a escribas do palácio, enquanto a prensa popularizou o livro para mais pessoas.",
            "No Egito todos os camponeses escreviam livros e com a imprensa ninguém mais podia ler.",
            "No Egito a escrita era feita com tipos de metal móvel e Gutenberg inventou o papiro de argila.",
            "Tanto no Egito quanto na Europa renascentista os livros tinham exatamente o mesmo custo barato.",
            "Gutenberg proibiu a impressão da Bíblia e mandou que as pessoas queimassem todos os jornais."
        ],
        "A",
        "A escrita hieroglífica e cuneiforme antiga era monopólio de uma elite letrada; a imprensa de Gutenberg barateou e democratizou o acesso à palavra impressa."
    ),
    # q22 - Gab C
    (
        "Dois historiadores leram relatos sobre uma mesma batalha: o relatório do general vencedor e o diário de um soldado raso ferido. Por que os relatos são tão diferentes?",
        [
            "Porque os dois documentos foram escritos por crianças que inventaram histórias de mentira.",
            "Porque na época da batalha ninguém sabia o que estava acontecendo nas trincheiras.",
            "Porque cada relato expressa o ponto de vista e a posição social de quem o produziu.",
            "Porque o soldado raso escreveu a carta para divertir seus amigos com piadas de guerra.",
            "Porque os dois documentos foram traduzidos por computadores que erraram as palavras."
        ],
        "C",
        "Fontes históricas não são neutras: cada autor registra o evento a partir de seu lugar social, seus interesses, suas dores e suas intenções ideológicas."
    ),
    # q23 - Gab B
    (
        "Por que afirmar que 'povos indígenas não tinham história antes da chegada dos portugueses' é um preconceito eurocêntrico?",
        [
            "Porque os indígenas já usavam papel impresso para registrar todos os seus tratados de paz.",
            "Porque a história é feita por todas as ações humanas, preservadas ricamente pela tradição oral.",
            "Porque os povos originários tinham universidades que ensinavam a língua latina e grega.",
            "Porque os colonizadores europeus foram os que aprenderam a língua tupi nas escolas de Portugal.",
            "Porque as florestas brasileiras foram plantadas por reis europeus que visitaram o país antes."
        ],
        "B",
        "O eurocentrismo vincula história exclusivamente a registros escritos alfabéticos, ignorando a profundidade das tradições orais e da memória indígena."
    ),
    # q24 - Gab E
    (
        "Em muitas cidades brasileiras, há estátuas de bandeirantes do século dezessete, mas poucas homenagens a líderes indígenas como Tibiriçá. O que essa paisagem urbana revela?",
        [
            "Que os bandeirantes eram pessoas amadas por todos os povos indígenas sem exceção.",
            "Que as estátuas indígenas foram derretidas pelo calor do sol nas praças públicas.",
            "Que os povos indígenas pediram para não serem homenageados em nenhuma avenida.",
            "Que a cidade foi construída apenas por pessoas que vieram da Europa no século passado.",
            "A hierarquização da memória que celebrou os colonizadores e silenciou os povos originários."
        ],
        "E",
        "A toponímia e a estatuária urbana espelham as escolhas políticas das elites dominantes, que historicamente exaltaram os colonizadores e apagaram as vítimas."
    ),
    # q25 - Gab D
    (
        "Como a observação dos ciclos da natureza ajuda os povos do Parque Indígena do Xingu a organizar o plantio da mandioca?",
        [
            "Eles consultam relógios de pulso que indicam o segundo exato em que a chuva vai começar.",
            "Eles usam termômetros de vidro para medir a temperatura da água dos rios todas as noites.",
            "Eles esperam que o governo federal envie cartas dizendo qual é o dia correto de semear.",
            "Eles observam a mudança dos ventos e o comportamento de formigas que sinalizam as chuvas.",
            "Eles contratam empresas internacionais que enviam satélites meteorológicos para a aldeia."
        ],
        "D",
        "A temporalidade tradicional apoia-se em bioindicadores ecológicos refinados (vento, insetos, constelações) para harmonizar o plantio com o clima."
    ),
    # q26 - Gab B
    (
        "Qual é a diferença entre a contagem do tempo no calendário islâmico e no calendário gregoriano?",
        [
            "O calendário islâmico é medido por computadores e o gregoriano é medido por velas acesas.",
            "O calendário islâmico é lunar e começa na Hégira (622 d.C.); o gregoriano é solar e cristão.",
            "O calendário islâmico tem apenas cem dias por ano e o gregoriano tem mil dias completos.",
            "Tanto o islâmico quanto o gregoriano começam exatamente no mesmo ano e no mesmo mês.",
            "O calendário gregoriano é usado apenas por povos nômades que vivem no norte da Europa."
        ],
        "B",
        "Diferentes culturas possuem marcos temporais próprios: o islâmico é lunar e tem início na migração do profeta Maomé (Hégira, 622 d.C.); o gregoriano é solar e cristão."
    ),
    # q27 - Gab D
    (
        "Por que as cantigas de trabalho cantadas por pessoas escravizadas no Brasil colonial são fontes históricas preciosas?",
        [
            "Porque foram gravadas em fitas cassete de alta fidelidade pelos próprios capatazes.",
            "Porque ensinavam aos fazendeiros como plantar café e cana-de-açúcar sem usar enxadas.",
            "Porque os escravizados eram proibidos de cantar e usavam as músicas para fazer compras.",
            "Porque revelam sentimentos, estratégias de resistência, dores e saudades dos trabalhadores.",
            "Porque todas as cantigas foram escritas em latim por monges copistas nos mosteiros."
        ],
        "D",
        "As canções e tradições orais dos escravizados expressam sua humanidade, religiosidade, críticas à opressão e formas de resistência cotidiana ao cativeiro."
    ),
    # q28 - Gab A
    (
        "Se um historiador quiser pesquisar como as crianças brincavam há cem anos em sua cidade, qual conjunto de fontes ele deve consultar?",
        [
            "Fotografias de época, brinquedos antigos preservados em museus e relatos orais de idosos.",
            "Apenas notícias publicadas ontem na internet sobre campeonatos de jogos eletrônicos.",
            "Relatórios de compras de petróleo feitas pelo governo federal em portos marítimos.",
            "Tratados diplomáticos de paz assinados por generais após guerras em outros continentes.",
            "Mapas das estrelas do universo desenhados por astronautas em naves espaciais modernas."
        ],
        "A",
        "A história da infância e do cotidiano investiga-se pelo cruzamento de fontes materiais (brinquedos), visuais (fotos antigas) e orais (memórias de anciãos)."
    ),
    # q29 - Gab C
    (
        "Por que a invenção da imprensa de tipos móveis no século quinze ajudou a espalhar as ideias científicas do Renascimento?",
        [
            "Porque os livros impressos eram tão pesados que ninguém conseguia carregá-los para fora.",
            "Porque as autoridades proibiram as pessoas de lerem livros antigos sobre a Antiguidade.",
            "Porque a impressão em série barateou as obras e permitiu que o conhecimento circulasse rápido.",
            "Porque os cientistas pararam de fazer experimentos e passaram a trabalhar apenas como impressores.",
            "Porque a imprensa permitia que os pássaros lessem mensagens escritas em folhas de papel."
        ],
        "C",
        "Ao substituir a lenta cópia manual pela reprodução em série, a imprensa multiplicou o número de livros e ampliou a circulação de teses científicas e filosóficas."
    ),
    # q30 - Gab E
    (
        "Quando um grupo de moradores pede para mudar o nome de uma rua que homenageia um escravocrata, o que eles estão propondo?",
        [
            "Eles estão tentando apagar todos os livros de história das bibliotecas da cidade.",
            "Eles querem proibir que as pessoas andem por aquela avenida durante o dia inteiro.",
            "Eles pretendem que todas as casas da rua sejam demolidas para construir uma floresta.",
            "Eles querem obrigar as crianças a esquecerem o que aconteceu no período colonial.",
            "Eles estão debatendo a memória pública e escolhendo não mais glorificar tiranos do passado."
        ],
        "E",
        "O debate sobre marcos toponímicos não apaga o passado; ele discute eticamente quem a sociedade democrática contemporânea escolhe celebrar em seus espaços públicos."
    ),
    # q31 - Gab C
    (
        "Um operário do início da Revolução Industrial teve seu relógio de bolso quebrado e chegou dez minutos atrasado na fábrica. Que punição ele recebia?",
        [
            "Recebia parabéns do chefe por ter descansado dez minutos a mais naquela manhã.",
            "Ganhava um aumento de salário pago em moedas de ouro maciço pelo dono da fábrica.",
            "Sofria descontos pesados em seu salário diário ou era demitido por desrespeitar a pontualidade.",
            "Era convidado para tomar café com os diretores na sala nobre da empresa.",
            "Nenhuma punição, pois as fábricas do século dezenove não se preocupavam com horários."
        ],
        "C",
        "O capitalismo fabril impôs uma rígida disciplina cronométrica ('tempo é dinheiro'); atrasos eram punidos com multas salariais severas ou demissão sumária."
    ),
    # q32 - Gab A
    (
        "Por que a oralidade não pode ser considerada inferior à escrita como meio de comunicação cultural?",
        [
            "Porque a fala humana transmite emoções, entonações e mantém viva a sabedoria das gerações.",
            "Porque as pessoas que falam nunca esquecem nenhuma palavra dita ao longo de cem anos.",
            "Porque os livros escritos estragam no primeiro dia de chuva e as palavras faladas não.",
            "Porque a tradição oral é usada apenas por sociedades modernas com tecnologia digital.",
            "Porque os computadores eletrônicos foram inventados para proibir a leitura de textos."
        ],
        "A",
        "A oralidade é uma forma de comunicação humana plena e complexa, dotada de expressividade, flexibilidade e capacidade de transmitir memórias vivas profundas."
    ),
    # q33 - Gab E
    (
        "Em um museu histórico, foram expostas moedas antigas de prata e ferramentas de ferreiro do século dezoito. Que aspectos do passado essas fontes materiais revelam?",
        [
            "Apenas as histórias de amor e poemas que as pessoas recitavam nos teatros da cidade.",
            "As músicas e melodias que os marinheiros cantavam quando viajavam em alto-mar.",
            "O tipo de alimentos que os pássaros comiam nas árvores durante os invernos rigorosos.",
            "A quantidade de água que os rios tinham antes do surgimento das primeiras civilizações.",
            "A economia, o comércio, a circulação de valores e as técnicas de trabalho metalúrgico da época."
        ],
        "E",
        "Moedas e ferramentas atestam a cultura material produtiva de uma sociedade: padrões monetários, relações comerciais, técnicas artesanais e tecnologia metalúrgica."
    ),
    # q34 - Gab B
    (
        "Ao analisar uma fotografia antiga tirada em 1900 de uma família rica com seus empregados domésticos, o que o historiador deve observar?",
        [
            "Apenas a cor da moldura de madeira do quadro onde a fotografia foi pendurada.",
            "A posição das pessoas na cena, as roupas que vestiam e a hierarquia social representada.",
            "Se a câmera fotográfica usada na época era movida a energia solar ou a bateria moderna.",
            "A quantidade de poeira acumulada sobre o vidro da imagem nos arquivos da prefeitura.",
            "Se as pessoas fotografadas conheciam computadores eletrônicos e telefones celulares."
        ],
        "B",
        "A análise iconográfica investiga a composição visual: a postura corporal, as vestimentas e a disposição das figuras no espaço revelam relações de classe e poder."
    ),
    # q35 - Gab D
    (
        "Por que o surgimento da imprensa de Gutenberg acelerou os debates religiosos da Reforma Protestante?",
        [
            "Porque os monges copistas pararam de orar nos mosteiros e foram viver como nômades.",
            "Porque a Igreja proibiu qualquer pessoa de comprar papel feito com panos velhos.",
            "Porque a imprensa permitiu que as pessoas conversassem por telefone através das fronteiras.",
            "Porque as teses e a Bíblia traduzida para línguas locais puderam ser impressas e lidas por milhares.",
            "Porque os tipos móveis de metal foram derretidos para fabricar canhões e espadas de guerra."
        ],
        "D",
        "A rápida difusão de panfletos, teses críticas e edições vernáculas da Bíblia impressas pela técnica de Gutenberg permitiu a circulação massiva das ideias protestantes."
    ),
    # q36 - Gab D
    (
        "Como a queima de arquivos públicos efetuada por alguns governantes autoritários do passado ameaçou o conhecimento histórico?",
        [
            "Fez com que a temperatura do planeta Terra aumentasse de forma drástica em todo o mundo.",
            "Permitiu que os cidadãos descobrissem todos os segredos que estavam guardados nos cofres.",
            "Obrigou os historiadores a inventarem histórias de mentira para colocar nos livros escolares.",
            "Destruiu vestígios documentais insubstituíveis, dificultando a comprovação de crimes de Estado.",
            "Fez com que as crianças aprendessem a falar novas línguas sem precisar ir para a escola."
        ],
        "D",
        "A destruição intencional de acervos documentais busca apagar evidências de abusos estatais e silenciar a memória das vítimas, mutilando a pesquisa histórica."
    ),
    # q37 - Gab B
    (
        "Se um sítio arqueológico contiver apenas ossadas de animais com marcas de cozimento e lascas de quartzo, mas nenhum texto escrito, o local tem valor histórico?",
        [
            "Não, pois sem palavras escritas nenhum arqueólogo consegue saber o que aconteceu ali.",
            "Sim, pois os vestígios materiais e alimentares permitem reconstituir a dieta e as técnicas do grupo.",
            "Não, pois apenas documentos em papel possuem valor científico para a ciência moderna.",
            "Sim, mas apenas se os ossos forem pintados com tinta dourada pelos pesquisadores no museu.",
            "Não, pois sítios sem monumentos de mármore devem ser destruídos para construir garagens."
        ],
        "B",
        "A arqueologia e a pré-história baseiam-se na cultura material: ossos e instrumentos líticos revelam hábitos alimentares, tecnologias e organização espacial do grupo."
    ),
    # q38 - Gab E
    (
        "Por que as mídias sociais digitais exigem hoje uma postura crítica redobrada por parte dos estudantes?",
        [
            "Porque a internet foi criada exclusivamente para transmitir notícias falsas para a população.",
            "Porque os aparelhos de telefone celular quebram sempre que alguém lê uma mensagem na tela.",
            "Porque as imagens publicadas nas redes sociais são sempre pinturas em preto e branco antigas.",
            "Porque os computadores eletrônicos não conseguem se conectar com cabos submarinos modernos.",
            "Pela facilidade de manipulação e difusão de desinformação (fake news) sem autoria checada."
        ],
        "E",
        "A velocidade e o algoritmo das redes digitais potencializam a propagação de boatos e distorções, exigindo checagem de fontes, autoria e dados científicos."
    ),
    # q39 - Gab C
    (
        "Como a valorização da memória dos povos quilombolas contribui para a identidade nacional brasileira?",
        [
            "Fazendo com que as pessoas parem de usar o calendário gregoriano cristão nas cidades.",
            "Obrigando todas as escolas a ensinarem apenas técnicas antigas de cultivo de mandioca.",
            "Reconhecendo a história de resistência, territorialidade e sabedoria tradicional afro-brasileira.",
            "Impedindo que os estudantes de colégios públicos utilizem livros digitais e internet.",
            "Transformando todas as praças das capitais em réplicas de aldeias de caça do passado."
        ],
        "C",
        "A salvaguarda da memória quilombola repara séculos de invisibilidade, valoriza as matrizes culturais negras e fortalece a pluralidade democrática do país."
    ),
    # q40 - Gab A
    (
        "Qual é a atitude do historiador contemporâneo diante de uma lenda popular contada pelos moradores antigos de uma vila?",
        [
            "Escuta a lenda com respeito para entender como aquela comunidade percebe sua história e seus medos.",
            "Zomba dos moradores dizendo que lendas são mentiras que não servem para a ciência histórica.",
            "Manda a polícia prender os moradores mais velhos por contarem histórias que não estão em livros.",
            "Obriga todas as famílias da vila a quebrarem suas esteiras de palha e instrumentos musicais.",
            "Afirma que apenas quem tiver diplomas de faculdade tem permissão para narrar memórias locais."
        ],
        "A",
        "O historiador acolhe a narrativa oral e o folclore como expressão simbólica da memória coletiva, investigando seus sentidos existenciais e comunitários."
    ),
]

# 20 Questões Difíceis (q41-q60) - Situações-problema investigativas em 2 etapas lógicas
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, D, C, E, B, C, E, D, A, C, D, A, E, B, D, A, E, B, C
q_dificeis = [
    # q41 - Gab A
    (
        "Um pesquisador encontrou uma certidão de casamento de 1870 que classificava a noiva como 'forra' (liberta) e o noivo como 'ingênuo' (filho livre de mãe escravizada). Que tipo de fonte histórica é essa e o que ela comprova?",
        [
            "Fonte escrita oficial; comprova a complexidade jurídica e social da escravidão no Brasil.",
            "Fonte oral moderna; comprova que todas as pessoas eram tratadas de forma idêntica no império.",
            "Fonte visual artística; comprova que a fotografia colorida já existia no século dezenove.",
            "Fonte fictícia sem valor; comprova que os cartórios não registravam casamentos de pessoas livres.",
            "Fonte de pedra lascada; comprova que o casal vivia como caçadores nômades nas florestas."
        ],
        "A",
        "**Etapa 1:** O documento paroquial/cartorário emitido por uma instituição oficial com registro gráfico manuscrito constitui uma fonte histórica escrita primária.\n- **Etapa 2:** Os termos 'forra' e 'ingênuo' revelam as categorias jurídicas que demarcavam a condição social e as marcas da escravidão na sociedade imperial brasileira."
    ),
    # q42 - Gab B
    (
        "Na costa da África ocidental, um griô entoou uma genealogia de dez gerações de governantes, enquanto um viajante europeu anotou apenas o nome do rei atual. Qual dos dois registros tem mais profundidade histórica sobre aquele povo?",
        [
            "O do viajante europeu, pois apenas documentos escritos em papel contam a verdade dos fatos.",
            "O do griô, pois preservava séculos de linhagens, memórias e alianças orais transmitidas com rigor.",
            "Nenhum dos dois, pois nem os africanos nem os europeus possuíam memória no século dezesseis.",
            "O do viajante europeu, pois os griôs inventavam todos os nomes de governantes na hora de cantar.",
            "Ambos têm rigorosamente o mesmo conteúdo de apenas três palavras repetidas várias vezes."
        ],
        "B",
        "**Etapa 1:** A tradição oral dos griôs apoia-se em metodologias mnemônicas rigorosas de transmissão geracional de códigos de linhagem e eventos históricos.\n- **Etapa 2:** O viajante forasteiro registrou apenas um corte episódico superficial, enquanto a narrativa do griô resguardava séculos de história estrutural daquele povo."
    ),
    # q43 - Gab D
    (
        "Arqueólogos encontraram uma inscrição cuneiforme que contabilizava 2.000 sacas de cevada recolhidas pelo templo e outra carta de um comerciante reclamando de cobre de má qualidade. O que essas duas fontes escritas revelam juntas?",
        [
            "Que a escrita era usada apenas para escrever piadas infantis nas ruas das cidades antigas.",
            "Que na Mesopotâmia não existia comércio e todas as pessoas moravam em abrigos de caça.",
            "Que as pessoas não sabiam como pesar grãos nem como moldar ferramentas de metal nas forjas.",
            "A sofisticação da burocracia tributária estatal e a existência de comércio privado ativo.",
            "Que os governantes sumérios proibiam o uso de cobre e obrigavam todos a usar pedra polida."
        ],
        "D",
        "**Etapa 1:** A inscrição de celeiro comprova o papel arrecadador, burocrático e redistributivo do templo estatal na Mesopotâmia.\n- **Etapa 2:** A reclamação mercantil atesta relações de compra e venda privadas e controle de qualidade de ligas metálicas, demonstrando a complexidade econômica urbana."
    ),
    # q44 - Gab C
    (
        "Em uma cidade histórica brasileira, o monumento de um bandeirante foi pichado com as palavras 'assassino de indígenas'. O conselho municipal abriu um debate público. Qual é a melhor solução democrática para o caso?",
        [
            "Prender todos os jovens da cidade que visitarem praças públicas durante os fins de semana.",
            "Derrubar a estátua no meio da noite sem avisar a população e fingir que ela nunca existiu.",
            "Contextualizar o monumento com placas explicativas ou transferi-lo para museu, debatendo o passado.",
            "Proibir as escolas de ensinarem história indígena e manter a estátua como herói perfeito.",
            "Pintar a estátua inteira de dourado e proibir qualquer pessoa de discordar dos bandeirantes."
        ],
        "C",
        "**Etapa 1:** O monumento histórico não deve ser tratado como fetiche inquestionável de adoração cívica nem apagado simplistamente sem reflexão social.\n- **Etapa 2:** A intervenção museológica crítica (placas de contextualização ou transferência para acervo de estudo) educa a sociedade civil e desconstrói mitos coloniais."
    ),
    # q45 - Gab E
    (
        "Povos indígenas do Xingu observam que certa espécie de cigarra começa a cantar nas árvores logo após os primeiros trovões de outubro. Que função prática esse sinal ecológico desempenha na aldeia?",
        [
            "Indica que as pessoas devem parar de falar e passar três meses em silêncio absoluto.",
            "Sinaliza que as crianças devem colher todas as folhas verdes das árvores para comer.",
            "Avisa que a aldeia deve ser desmontada para que todos fujam para as montanhas geladas.",
            "Mostra que os animais selvagens vão atacar as plantações de mandioca durante a noite.",
            "Funciona como um marcador temporal da natureza anunciando a hora exata de preparar a terra."
        ],
        "E",
        "**Etapa 1:** As culturas tradicionais desenvolveram um apurado sistema de observação fenológica dos ciclos reprodutivos e sonoros da fauna regional.\n- **Etapa 2:** O canto da cigarra opera como um confiável relógio ecológico natural, alertando a comunidade para iniciar a limpeza e o preparo do solo antes das chuvas torrenciais."
    ),
    # q46 - Gab B
    (
        "Um museu recebeu uma doação contendo: um machado de ferro colonial, cartas de alforria de 1860, fotografias de trabalhadores de 1920 e entrevistas gravadas em áudio em 1980. Como o historiador deve classificar esse acervo?",
        [
            "Tudo deve ser classificado como fonte digital porque todas as peças podem ser vistas na tela.",
            "Como fontes materiais, escritas, visuais e orais, cada qual exigindo métodos próprios de análise.",
            "Todas as peças devem ser tratadas como lixo comum sem nenhuma importância para a pesquisa.",
            "Como fontes pré-históricas exclusivas de comunidades nômades que viviam no Paleolítico.",
            "Como documentos fictícios inventados por escritores de teatro no início do século vinte."
        ],
        "B",
        "**Etapa 1:** O acervo reúne suportes heterogêneos de memória: artefato tridimensional (machado), manuscritos (cartas), iconografia (fotos) e registros orais (áudio).\n- **Etapa 2:** O ofício do historiador exige abordagens metodológicas específicas para cada tipologia documental, articulando-as para reconstituir o passado."
    ),
    # q47 - Gab C
    (
        "Ao analisar um jornal de 1887 favorável à escravidão e outro jornal abolicionista do mesmo mês, o estudante notou visões opostas sobre o 13 de maio. Qual conclusão metodológica é correta?",
        [
            "O jornal que tinha mais páginas impressas era o único que falava a verdade científica.",
            "Os dois jornais foram escritos por governantes estrangeiros que não conheciam o Brasil.",
            "A imprensa é uma arena de disputas políticas onde diferentes grupos defendem seus interesses.",
            "O jornal abolicionista era falso porque os escravizados não queriam a liberdade na época.",
            "Nenhum jornal do século dezenove tem valor para o historiador porque são muito antigos."
        ],
        "C",
        "**Etapa 1:** Os periódicos da imprensa oitocentista funcionavam como veículos declarados de combate ideológico e defesa de projetos sociais divergentes.\n- **Etapa 2:** O confronto entre a imprensa escravocrata e a imprensa abolicionista revela a intensidade do debate público que precedeu a abolição da escravidão."
    ),
    # q48 - Gab E
    (
        "Por que o surgimento do alfabeto fenício de 22 letras foi mais democrático do que os sistemas de hieróglifos egípcios com centenas de símbolos?",
        [
            "Porque os hieróglifos egípcios eram desenhados apenas por crianças pequenas nas praias.",
            "Porque os fenícios proibiram que os governantes reais e sacerdotes aprendessem a escrever.",
            "Porque as letras fenícias eram feitas de ouro maciço e distribuídas de graça nas ruas.",
            "Porque o alfabeto fenício foi inventado por monges copistas em mosteiros da Idade Média.",
            "Porque a facilidade de memorizar 22 sons permitiu que mercadores e pessoas comuns escrevessem."
        ],
        "E",
        "**Etapa 1:** O sistema hieroglífico e cuneiforme pictográfico exigia anos de estudo árduo, restringindo a escrita à elite de escribas palacianos e sacerdotes.\n- **Etapa 2:** A associação fonética simples de apenas 22 signos consonantais barateou a aprendizagem, difundindo o letramento no comércio e na vida cotidiana do Mediterrâneo."
    ),
    # q49 - Gab D
    (
        "Em uma pesquisa no bairro da escola, os alunos descobriram que 85% das ruas homenageavam homens e apenas 5% homenageavam mulheres. Que reflexão cidadã esses dados provocam?",
        [
            "Provam que as mulheres nunca moraram naquele bairro nem participaram de sua história.",
            "Mostram que as leis municipais proíbem homenagens a professoras e médicas da cidade.",
            "Demonstram que os moradores daquele bairro preferem nomes de pássaros e árvores nativas.",
            "Evidenciam a desigualdade de gênero na memória pública, sugerindo valorizar lideranças femininas.",
            "Comprovam que os homens são os únicos seres humanos que devem ser celebrados nas praças."
        ],
        "D",
        "**Etapa 1:** A disparidade toponímica identificada reflete a histórica invisibilização das trajetórias femininas na memória espacial urbana.\n- **Etapa 2:** O diagnóstico crítico estimula a mobilização cívica para reequilibrar o espaço público, propondo que praças e ruas acolham nomes de mulheres pioneiras."
    ),
    # q50 - Gab A
    (
        "Um pajé indígena ensinou a um jovem da aldeia que certa árvore só deve ser cortada na fase de lua minguante. Como a sabedoria tradicional e a ciência moderna explicam essa regra?",
        [
            "A tradição observou que a madeira tem menos seiva na minguante, durando mais contra insetos e brocas.",
            "A lua minguante tem raios mágicos que transformam o tronco da árvore em ferro fundido duro.",
            "Os espíritos da floresta descem na lua minguante para afiar os machados de bronze dos jovens.",
            "A regra foi inventada para proibir que qualquer pessoa construa casas na beira dos rios.",
            "A ciência moderna provou que a lua não tem nenhuma influência sobre a água ou a seiva das plantas."
        ],
        "A",
        "**Etapa 1:** A sabedoria empírica milenar dos povos tradicionais acumula observações sobre a dinâmica dos fluidos vegetais associada aos ciclos gravitacionais lunares.\n- **Etapa 2:** Estudos agronômicos contemporâneos confirmam que o fluxo reduzido de seiva na fase minguante confere maior durabilidade à madeira contra brocas e pragas."
    ),
    # q51 - Gab C
    (
        "Por que as entrevistas gravadas em áudio ou vídeo com operários de fábricas desativadas são fundamentais para a História Oral?",
        [
            "Porque os operários são atores profissionais que decoravam discursos escritos por generais.",
            "Porque as gravações de som substituem a necessidade de ter museus e arquivos na cidade.",
            "Porque resgatam memórias de trabalho, rotinas diárias e lutas que não constam nos documentos das empresas.",
            "Porque os donos das fábricas pagavam salários em dobro para quem cantasse nas gravações.",
            "Porque as leis trabalhistas mandam que todas as fábricas gravem filmes de suas máquinas."
        ],
        "C",
        "**Etapa 1:** A documentação empresarial oficial costuma registrar apenas dados contábeis, lucros e relatórios de produção sob a ótica patronal.\n- **Etapa 2:** A metodologia da História Oral recupera a voz e a subjetividade dos trabalhadores da base, documentando suas experiências, solidariedades e lutas."
    ),
    # q52 - Gab D
    (
        "Dois viajantes debatiam sobre o tempo: um vivia em uma metrópole com cronômetro na mão e o outro vivia em uma comunidade ribeirinha acompanhando as marés. Como a História avalia esses dois ritmos?",
        [
            "O morador da metrópole é superior e civilizado, enquanto o ribeirinho é atrasado e ignorante.",
            "O ribeirinho é o único ser humano inteligente da Terra e as metrópoles devem ser demolidas.",
            "Os dois ritmos são idênticos e todas as pessoas do mundo usam relógios de ouro no pulso.",
            "São temporalidades culturais distintas, adaptadas aos modos de vida e subsistência de cada sociedade.",
            "A contagem do tempo pelos rios foi proibida pelas leis internacionais da Organização das Nações Unidas."
        ],
        "D",
        "**Etapa 1:** O tempo mecânico linear atende aos imperativos da produção e circulação industrial e de serviços nos centros urbanos modernos.\n- **Etapa 2:** O tempo cíclico da natureza responde às condições hidrológicas e biológicas da pesca e agricultura, revelando que a temporalidade é uma construção cultural plural."
    ),
    # q53 - Gab A
    (
        "Por que a imprensa de tipos móveis de Gutenberg foi considerada uma das invenções mais revolucionárias da história da humanidade?",
        [
            "Porque quebrou o monopólio da cópia manual de manuscritos e acelerou a difusão do saber.",
            "Porque fez com que as árvores parassem de ser cortadas para a produção de madeira nobre.",
            "Porque permitiu que as pessoas assistissem a transmissões de televisão ao vivo nas praças.",
            "Porque substituiu o uso da roda e fez com que os barcos fossem abandonados nos portos.",
            "Porque os livros impressos curavam doenças infecciosas apenas pelo contato com a capa."
        ],
        "A",
        "**Etapa 1:** Até meados do século XV, a circulação do livro dependia do penoso trabalho de monges copistas, mantendo as obras restritas a príncipes e abadias.\n- **Etapa 2:** A mecanização da tipografia multiplicou o acesso a textos científicos, filosóficos e religiosos, sendo vetor indispensável da modernidade ocidental."
    ),
    # q54 - Gab E
    (
        "Em um site de notícias, um texto afirmava que 'arqueólogos acharam uma pirâmide construída por seres espaciais no interior do Brasil'. Como o estudante deve agir criticamente?",
        [
            "Compartilhar a notícia imediatamente com todos os amigos da escola sem fazer perguntas.",
            "Acreditar que tudo o que está publicado na internet é uma verdade científica inquestionável.",
            "Abandonar a escola para esperar a chegada dos seres espaciais na praça do município.",
            "Dizer aos professores que os livros de história devem ser queimados porque estavam errados.",
            "Checar a autoria, verificar se cientistas e universidades confirmam a notícia e desconfiar de sensacionalismo."
        ],
        "E",
        "**Etapa 1:** A facilidade de publicação e monetização em meios digitais estimula a criação de conteúdos ficcionais enganosos (fake news arqueológicas e pseudociência).\n- **Etapa 2:** O letramento midiático cidadão exige a consulta a fontes acadêmicas fidedignas (artigos científicos, instituições públicas) antes de validar ou repassar informações."
    ),
    # q55 - Gab B
    (
        "Se um historiador investigar as lendas sobre o 'Saci-Pererê' e a 'Caipora' no folclore brasileiro, o que essas narrativas revelam sobre o passado?",
        [
            "Que as pessoas do interior do país usavam aparelhos de rádio para conversar com seres mágicos.",
            "O encontro cultural entre tradições indígenas, africanas e europeias e o respeito à floresta.",
            "Que os povos antigos do Brasil tinham medo das árvores e destruíam todas as matas com fogo.",
            "Que as lendas foram criadas por generais do exército para vigiar as fronteiras do país.",
            "Que no Brasil colonial não existiam crianças e os adultos brincavam apenas com espadas."
        ],
        "B",
        "**Etapa 1:** As narrativas folclóricas condensam trocas interculturais seculares ocorridas entre mitologias nativas (tupis e guaranis), cosmologias bantas e contos ibéricos.\n- **Etapa 2:** Personagens míticos protetores da fauna e flora expressam a relação de respeito e reciprocidade com a natureza, compondo o patrimônio imaterial nacional."
    ),
    # q56 - Gab D
    (
        "Por que o documento escrito não pode ser considerado a única fonte histórica verdadeira para o pesquisador?",
        [
            "Porque os seres humanos pararam de usar a escrita há mais de quinhentos anos na história.",
            "Porque todas as pessoas que sabiam escrever no passado mentiam em todos os seus registros.",
            "Porque as máquinas de escrever foram destruídas e os historiadores usam apenas pedras polidas.",
            "Porque a escrita era restrita a minorias letradas; artefatos e relatos orais resgatam outras vozes.",
            "Porque os documentos escritos se transformam em pó assim que saem dos arquivos do governo."
        ],
        "D",
        "**Etapa 1:** Historicamente, o acesso ao letramento alfabético esteve reservado às camadas dirigentes e proprietárias de homens livres.\n- **Etapa 2:** Limitar a pesquisa a manuscritos apagaria a trajetória de camponeses, escravizados, mulheres e povos originários, cuja história requer fontes materiais e orais."
    ),
    # q57 - Gab A
    (
        "Um cartório do século dezenove registrou a compra de uma 'casa térrea com telhas de barro e quintal com laranjeiras'. Como o historiador utiliza esse documento?",
        [
            "Para estudar a arquitetura residencial, o modo de vida urbano e os hábitos alimentares da época.",
            "Para provar que os habitantes da cidade não comiam frutas e compravam alimentos congelados.",
            "Para demonstrar que no século dezenove todas as pessoas moravam em tendas de couro leves.",
            "Para exigir que os atuais moradores da casa entreguem o imóvel para o governo federal.",
            "Para afirmar que as laranjeiras eram árvores venenosas que destruíam os muros das cidades."
        ],
        "A",
        "**Etapa 1:** A descrição física de imóveis em escrituras públicas e inventários testamentários detalha as técnicas construtivas e a espacialidade doméstica do passado.\n- **Etapa 2:** A presença de quintais produtivos com frutíferas revela práticas de agricultura urbana e autossuficiência alimentar que caracterizavam a vida das cidades coloniais."
    ),
    # q58 - Gab E
    (
        "Como a digitalização de documentos antigos em arquivos públicos pela internet contribui para a democratização da memória histórica?",
        [
            "Obrigando todas as pessoas a comprarem computadores caros para poderem conversar com juízes.",
            "Fazendo com que os papéis originais sejam queimados porque não precisam mais ser guardados.",
            "Impedindo que os estudantes pobres visitem bibliotecas e museus físicos em suas cidades.",
            "Garantindo que apenas cientistas de outros países tenham autorização para ler as cartas antigas.",
            "Permitindo que qualquer cidadão, professor ou estudante acerte e pesquise fontes históricas gratuitamente."
        ],
        "E",
        "**Etapa 1:** Acervos físicos tradicionais concentram-se geograficamente em grandes centros urbanos e capitais, exigindo deslocamentos caros para consulta presencial.\n- **Etapa 2:** O acesso digital aberto (open access) rompe barreiras geográficas e socioeconômicas, democratizando a produção e a difusão da pesquisa histórica."
    ),
    # q59 - Gab B
    (
        "Ao comparar o relógio de sol da Antiguidade com o relógio atômico contemporâneo, que transformação na relação humana com o tempo fica evidente?",
        [
            "Que os povos antigos tinham relógios mais pontuais do que os computadores eletrônicos de hoje.",
            "A passagem de uma dependência direta dos astros da natureza para a precisão tecnológica matemática.",
            "Que os seres humanos modernos abandonaram a contagem de minutos e vivem apenas da luz solar.",
            "Que o tempo deixou de passar e os dias têm agora quarenta e oito horas em todo o planeta Terra.",
            "Que o relógio de sol foi inventado no século vinte para substituir as baterias eletrônicas."
        ],
        "B",
        "**Etapa 1:** O gnômon e o relógio de sol mediam as frações diurnas subordinados à trajetória aparente do Sol e às variações meteorológicas das estações.\n- **Etapa 2:** O relógio atômico desvincula a medida temporal de qualquer ciclo visível, estabelecendo uma sincronia tecnológica abstrata de nanosegundos para a rede global."
    ),
    # q60 - Gab C
    (
        "Considere a conclusão de um projeto de História na escola: 'Todo ser humano é produtor de história e de memórias'. O que essa conclusão ensina a cada estudante?",
        [
            "Que apenas quem for eleito presidente da República terá suas ações lembradas pela sociedade.",
            "Que os livros escolares devem falar apenas de reis que viveram em castelos de mármore na Europa.",
            "Que nossas ações cotidianas, vivências familiares e lutas comunitárias constroem o tecido histórico.",
            "Que os documentos do passado devem ser destruídos para que cada geração invente tudo de novo.",
            "Que as pessoas que não têm dinheiro em contas bancárias não deixam nenhum vestígio na terra."
        ],
        "C",
        "**Etapa 1:** A renovação historiográfica contemporânea superou a visão elitista do 'grande homem' ou herói isolado como único motor do processo histórico.\n- **Etapa 2:** Cada sujeito social — com seu trabalho, suas relações comunitárias, sua oralidade e suas manifestações culturais — atua como artífice real da história coletiva."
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
    linhas.append('unidade_temática: "Registros da história: linguagens e culturas"')
    linhas.append('objeto_de_conhecimento: "As tradições orais e a valorização da memória / O surgimento da escrita e a noção de fonte para a transmissão de saberes, culturas e histórias"')
    linhas.append('habilidades: "EF05HI06, EF05HI07, EF05HI08, EF05HI09"')
    linhas.append('ebook_fonte: "content/fundamental-1/5-ano/historia/cap-05-tradicoes-orais-escrita-marcos-memoria/ebooks/ef05hi06-ef05hi09.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["Fontes Históricas", "Tradição Oral", "Griôs", "Surgimento da Escrita", "Marcos de Memória", "Contagem do Tempo", "Ponto de Vista"]')
    linhas.append('fonte_bibliografica: "Bâ (2010), Burke (2016), Le Goff (2013), Nora (1993), Brasil/MEC - BNCC (2018)"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios Homologada: As Tradições Orais, a Escrita e os Marcos de Memória\n")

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
    linhas.append("- BÂ, Amadou Hampâté. A Tradição Viva. In: KI-ZERBO, Joseph (Coord.). História Geral da África: Volume 1 - Metodologia e Pré-História da África. 2. ed. Brasília: UNESCO/MEC, 2010.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018.")
    linhas.append("- BURKE, Peter. O que é História Cultural? 3. ed. Rio de Janeiro: Jorge Zahar Editor, 2016.")
    linhas.append("- LE GOFF, Jacques. História e Memória. 7. ed. Campinas: Editora da Unicamp, 2013.")
    linhas.append("- NORA, Pierre. Entre Memória e História: A problemática dos lugares. Revista Projeto História, São Paulo: PUC-SP, v. 10, p. 7-28, 1993.\n")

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
    print("Sucesso absoluto na validação e homologação do Capítulo 05!")

if __name__ == "__main__":
    testar_e_validar()

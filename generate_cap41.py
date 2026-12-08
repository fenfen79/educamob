# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de História EM - Capítulo 41
Objeto de Conhecimento: As Ideologias de Branqueamento e o Mito da Democracia Racial no Brasil
Total de questões: 60 (20 básicas, 20 intermediárias, 20 difíceis com 3 etapas)
Gabaritos balanceados: 12 A, 12 B, 12 C, 12 D, 12 E (ciclo A->B->C->D->E)
Zero cifrão, zero jargão pedante, conformidade estrita de mundo fechado.
"""

import sys
import re

def create_c41_script():
    output_path = "build_his_em_c41.py"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write('''# -*- coding: utf-8 -*-
"""
Script de geração dos 60 exercícios do Capítulo 41 de História EM.
"""

def generate_exercises():
    questions = []

    # ==========================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Ciclo: A, B, C, D, E
    # ==========================================

    # Q1 -> A
    questions.append({
        "num": 1,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "racismo-pseudocientifico-darwinismo-social",
        "enunciado": "No final do século XIX, teorias raciais pseudocientíficas como o Darwinismo Social de Herbert Spencer ganharam força no Brasil. Essa corrente de pensamento caracterizava-se por:",
        "opts": {
            "a": "Transpor de modo indevido o princípio da seleção natural para as sociedades humanas, afirmando uma suposta hierarquia biológica de raças dominada por povos brancos europeus.",
            "b": "Defender a igualdade universal de direitos políticos e civis para todas as populações do planeta sem distinção étnica.",
            "c": "Propor que a cultura dos povos indígenas amazônicos deveria ser o padrão universal de organização comunitária mundial.",
            "d": "Comprovar geneticamente que a mestiçagem populacional fortalecia a imunidade contra epidemias tropicais.",
            "e": "Exigir a repartição equitativa de terras agrícolas entre camponeses libertos e fazendeiros monarquistas."
        },
        "gabarito": "a",
        "resolucao": "O Darwinismo Social formulado por Spencer aplicava falsamente as leis biológicas da evolução de Darwin às sociedades, legitimando a dominação colonial e a supremacia branca como se fossem imperativos da natureza."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "poligenismo-teoria-da-degeneracao-gobineau",
        "enunciado": "O diplomata francês Arthur de Gobineau formulou no século XIX a chamada Teoria da Degeneração Racial. Em relação ao futuro do Brasil, Gobineau sustentava a tese pessimista de que:",
        "opts": {
            "a": "O país alcançaria a liderança científica global graças à variedade climática e à riqueza florestal.",
            "b": "A intensa miscigenação entre brancos, indígenas e negros levaria à inevitável decadência moral, física e intelectual da nação em poucas gerações.",
            "c": "A República brasileira seria o exemplo perfeito de fraternidade democrática para as cortes europeias.",
            "d": "Os povos originários das Américas fundariam um império industrial auto-suficiente no vale amazônico.",
            "e": "A escravidão representava um entrave exclusivamente econômico que seria resolvido pela introdução de máquinas a vapor."
        },
        "gabarito": "b",
        "resolucao": "Gobineau postulava que a mistura de raças gerava a degeneração de povos superiores; visitando o Brasil em missão diplomática, profetizou que o país se extinguiria moral e biologicamente em virtude da mestiçagem generalizada."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "criminologia-positivista-cesare-lombroso",
        "enunciado": "A Criminologia Positivista desenvolvida pelo médico italiano Cesare Lombroso no século XIX defendia a controversa teoria do 'criminoso nato', que afirmava:",
        "opts": {
            "a": "A criminalidade resulta de fatores exclusivamente socioeconômicos, como a falta de moradia e de escolas públicas.",
            "b": "O crime é uma invenção legislativa criada por parlamentos aristocráticos para punir dissidentes religiosos.",
            "c": "A propensão para a prática de delitos pode ser identificada biologicamente por traços anatômicos e cranianos específicos associados ao atavismo primitivo.",
            "d": "Todos os indivíduos nascem com idêntica inclinação moral, cabendo à família determinar sua vocação jurídica.",
            "e": "Os crimes de colarinho branco cometidos por banqueiros representam a única ameaça à segurança pública."
        },
        "gabarito": "c",
        "resolucao": "Lombroso defendia que o criminoso nascia com estigmas corporais e traços cranianos atávicos, associando características físicas de populações não brancas a comportamentos delituosos inatos."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "nina-rodrigues-escola-medicina-bahia",
        "enunciado": "No Brasil da Primeira República, o médico Raimundo Nina Rodrigues, atuando na Faculdade de Medicina da Bahia, notabilizou-se por:",
        "opts": {
            "a": "Criar a primeira associação médica de apoio aos povos indígenas do Recôncavo.",
            "b": "Reivindicar a anistia e a reparação financeira para famílias de ex-escravizados urbanos.",
            "c": "Comprovar que a medicina popular africana apresentava eficácia farmacológica superior à medicina de laboratório.",
            "d": "Aplicar a frenologia e a criminologia positivista para criminalizar práticas religiosas afro-brasileiras e propor códigos penais diferenciados conforme a cor da pele.",
            "e": "Liderar a greve operária de 1917 contra as jornadas extenuantes nas fábricas têxteis."
        },
        "gabarito": "d",
        "resolucao": "Nina Rodrigues utilizou a frenologia e a antropologia física para classificar os negros como intelectualmente inferiores e semi-imputáveis, defendendo a repressão policial ao candomblé e punições diferenciadas por critérios raciais."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS503",
        "dificuldade": "basico",
        "objeto": "ideologia-do-branqueamento-projeto-elites",
        "enunciado": "Diante das previsões europeias de decadência biológica pela mestiçagem, a elite dirigente da Primeira República brasileira formulou a chamada 'Ideologia do Branqueamento', sustentando que:",
        "opts": {
            "a": "O Brasil deveria impedir categoricamente a entrada de quaisquer imigrantes estrangeiros no território nacional.",
            "b": "A cultura tradicional indígena deveria substituir todos os costumes herdados da colonização ibérica.",
            "c": "A escravidão africana precisava ser restabelecida nos seringais e cafezais do interior.",
            "d": "As comunidades quilombolas seriam reconhecidas formalmente como proprietárias das terras ocupadas.",
            "e": "A raça branca europeia prevaleceria geneticamente por meio de cruzamentos populacionais sucessivos, embranquecendo o povo brasileiro ao longo de gerações."
        },
        "gabarito": "e",
        "resolucao": "A ideologia do branqueamento adaptou o racismo científico: em vez de condenar a mestiçagem, viu nela o veículo para absorver o sangue negro e indígena pelo sangue branco, tido como geneticamente dominante."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS503",
        "dificuldade": "basico",
        "objeto": "imigracao-subvencionada-decreto-528-1890",
        "enunciado": "A política de imigração subvencionada promovida pelo Estado republicano brasileiro no final do século XIX e início do século XX teve como um de seus principais objetivos:",
        "opts": {
            "a": "Financiar a passagem e instalação de trabalhadores europeus para substituir a mão de obra negra libertada e acelerar o branqueamento populacional da nação.",
            "b": "Estimular o retorno voluntário de descendentes de escravizados aos seus países de origem no continente africano com bolsas de estudo.",
            "c": "Distribuir fazendas de café abandonadas a famílias de ex-escravizados que não encontravam emprego nos centros urbanos.",
            "d": "Atrair operários da Ásia Oriental para implantar indústrias automobilísticas na Baixada Santista.",
            "e": "Construir escolas bilíngues de idiomas indígenas nas principais capitais litorâneas do país."
        },
        "gabarito": "a",
        "resolucao": "O Estado custeava passagens e hospedagem para colonos brancos (italianos, portugueses, alemães), aliando o suprimento de braços para a lavoura ao projeto demográfico racista de clareamento da população, enquanto marginalizava os libertos."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS503",
        "dificuldade": "basico",
        "objeto": "joao-batista-lacerda-congresso-londres-1911",
        "enunciado": "No Primeiro Congresso Universal de Raças, realizado em Londres em 1911, o médico brasileiro João Batista de Lacerda apresentou uma tese que chamou a atenção internacional ao projetar que:",
        "opts": {
            "a": "O Brasil se tornaria uma potência industrial com base na exportação de borracha natural da Amazônia.",
            "b": "A população negra brasileira estaria completamente extinta e o país seria majoritariamente branco em um prazo de aproximadamente cem anos graças à miscigenação.",
            "c": "A monarquia constitucional seria restaurada no Rio de Janeiro com apoio de potências navais europeias.",
            "d": "A capital do país deveria ser transferida para o interior do Planalto Central para evitar epidemias costeiras.",
            "e": "Todas as fronteiras territoriais com os vizinhos sul-americanos seriam abertas para livre circulação sem controle."
        },
        "gabarito": "b",
        "resolucao": "Lacerda apresentou cálculos pseudocientíficos prevendo que, em três gerações (até 2012), o influxo de europeus e a seleção natural fariam com que 80% da população brasileira fosse branca e os traços negros desaparecessem por completo."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "iconografia-redencao-de-cam-modesto-brocos",
        "enunciado": "A pintura 'A Redenção de Cam' (1895), do artista espanhol Modesto Brocos, tornou-se o mais célebre manifesto visual da ideologia do branqueamento ao retratar:",
        "opts": {
            "a": "Batalhões do Exército brasileiro marchando vitoriosos pelas ruas de Montevidéu.",
            "b": "Crianças indígenas aprendendo a ler a Bíblia sob a supervisão de missionários beneditinos.",
            "c": "Três gerações de uma família, mostrando a avó negra com as mãos erguidas aos céus em gratidão pelo nascimento de um neto de pele branca, filho de mãe mestiça e pai imigrante europeu.",
            "d": "Trabalhadores operários grevistas exigindo a jornada de oito horas diárias em frente à fábrica.",
            "e": "Rebeldes quilombolas resistindo a um cerco militar nas matas da Capitania de Pernambuco."
        },
        "gabarito": "c",
        "resolucao": "A tela ilustra a profecia do branqueamento: a avó negra agradece aos céus pelo 'milagre' do embranquecimento de sua descendência, corporificado no neto branco nos braços da mãe mulata ao lado do pai branco."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS503",
        "dificuldade": "basico",
        "objeto": "casa-grande-senzala-gilberto-freyre",
        "enunciado": "Publicado em 1933 por Gilberto Freyre, o livro 'Casa-Grande & Senzala' provocou uma mudança profunda na interpretação da sociedade brasileira ao:",
        "opts": {
            "a": "Propor a imediata expropriação de todas as propriedades rurais latifundiárias do Nordeste brasileiro.",
            "b": "Denunciar o modelo econômico agroexportador como responsável pela fome endêmica no sertão semiárido.",
            "c": "Prever que a revolução comunista triunfaria a partir de levantes armados de cortiços cariocas.",
            "d": "Romper com o determinismo biológico anterior, valorizando a cultura e retratando a colonização portuguesa como um processo marcado pela convivência plástica e pela miscigenação harmoniosa.",
            "e": "Exigir a proibição definitiva de qualquer manifestação carnavalesca nas ruas das principais cidades."
        },
        "gabarito": "d",
        "resolucao": "Freyre substituiu a biologia pela cultura e celebrou a mestiçagem, antes vista como fraqueza, como elemento fundador e positivo da civilização nos trópicos, inaugurando a visão conciliatória das relações raciais."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS503",
        "dificuldade": "basico",
        "objeto": "conceito-mito-democracia-racial",
        "enunciado": "A formulação conceitual do 'Mito da Democracia Racial', consolidada a partir do pensamento freyriano e amplamente utilizada pelo Estado brasileiro, fundamenta-se na premissa de que:",
        "opts": {
            "a": "Apenas cidadãos alfabetizados e proprietários de imóveis possuem o direito de voto nas eleições nacionais.",
            "b": "O Brasil adotou leis segregacionistas estritas semelhantes às leis do sul dos Estados Unidos.",
            "c": "A população negra brasileira sempre teve representação política majoritária no Senado Federal.",
            "d": "A industrialização pesada do pós-guerra eliminou qualquer distinção salarial entre operários.",
            "e": "No Brasil não existiria racismo nem preconceito de cor estruturado, existindo uma convivência harmoniosa e igualdade de oportunidades entre diferentes grupos étnicos."
        },
        "gabarito": "e",
        "resolucao": "O mito da democracia racial construiu a crença de que a cordialidade e a miscigenação garantiam uma sociedade fraterna e sem tensões raciais, ocultando a exclusão material e social da população negra sob o manto da harmonia."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "projeto-unesco-decada-1950",
        "enunciado": "Na década de 1950, a UNESCO patrocinou uma série de investigações científicas no Brasil com o intuito de examinar as relações raciais. A motivação inicial desse organismo internacional apoiava-se na:",
        "opts": {
            "a": "Expectativa de encontrar no Brasil um exemplo de harmonia racial e convivência pacífica que pudesse servir de modelo global após os horrores da Segunda Guerra Mundial.",
            "b": "Vontade de construir usinas hidrelétricas para eletrificar as pequenas comunidades quilombolas do litoral.",
            "c": "Necessidade de recrutar soldados brasileiros para atuar em missões de paz no continente asiático.",
            "d": "Busca por jazidas de petróleo e urânio em reservas ambientais demarcadas no interior do país.",
            "e": "Exigência de estabelecer colônias agrícolas exclusivas para refugiados europeus na Amazônia ocidental."
        },
        "gabarito": "a",
        "resolucao": "Após a barbárie do racismo nazista, a UNESCO buscou no Brasil o 'laboratório de harmonia racial' propalado internacionalmente, para demonstrar ao mundo que povos de diferentes origens podiam conviver em paz."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "escola-paulista-florestan-fernandes",
        "enunciado": "Os resultados empíricos das pesquisas sociológicas conduzidas pela chamada Escola Paulista, liderada pelo sociólogo Florestan Fernandes, provocaram um abalo teórico ao demonstrarem que:",
        "opts": {
            "a": "A população negra dominava os cargos executivos nas indústrias paulistanas de automóveis.",
            "b": "O mito da democracia racial era falso, pois a abolição da escravidão manteve a população negra marginalizada e destituída de meios reais de integração competitiva na ordem de classes.",
            "c": "A mestiçagem havia extinguido qualquer resquício de preconceito nas grandes capitais do centro-sul.",
            "d": "A criminalidade urbana atingia unicamente os descendentes de famílias de industriais cafeeiros.",
            "e": "Os trabalhadores rurais do Nordeste desfrutavam de remuneração superior à dos bancários cariocas."
        },
        "gabarito": "b",
        "resolucao": "Florestan Fernandes e sua equipe desmontaram o mito freyriano ao demonstrar que a abolição sem reformas manteve o negro à margem do mercado formal de trabalho, relegado à pobreza e ao preconceito persistente."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "oracy-nogueira-preconceito-marca-vs-origem",
        "enunciado": "Ao comparar o modelo de discriminação do Brasil com o dos Estados Unidos, o sociólogo brasileiro Oracy Nogueira formulou a importante distinção entre:",
        "opts": {
            "a": "Preconceito religioso e preconceito linguístico.",
            "b": "Preconceito salarial e preconceito habitacional.",
            "c": "Preconceito de marca (baseado na aparência física, traços fenotípicos e cor da pele) e preconceito de origem (baseado na ascendência genealógica).",
            "d": "Preconceito diplomático e preconceito militar de fronteira.",
            "e": "Preconceito geracional e preconceito esportivo."
        },
        "gabarito": "c",
        "resolucao": "Oracy Nogueira explicou que nos EUA a regra da gota de sangue configurava o preconceito de origem (bastava ter ascendência negra), enquanto no Brasil impera o preconceito de marca (quanto mais escuro o fenótipo, maior a discriminação)."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "abdias-nascimento-teatro-experimental-negro",
        "enunciado": "Fundado em 1944 no Rio de Janeiro pelo intelectual e dramaturgo Abdias do Nascimento, o Teatro Experimental do Negro (TEN) teve como principal objetivo combater:",
        "opts": {
            "a": "A exibição de filmes de cinema mudo importados da França e da Itália.",
            "b": "A inclusão de instrumentos de sopro e de cordas nas orquestras sinfônicas estaduais.",
            "c": "A realização de espetáculos teatrais ao ar livre durante o período das chuvas de verão.",
            "d": "A marginalização do ator negro na dramaturgia nacional e a prática degradante do *blackface*, valorizando a autoestima e a consciência política da comunidade negra.",
            "e": "O ensino de técnicas de pintura barroca nas academias federais de belas artes."
        },
        "gabarito": "d",
        "resolucao": "O TEN abriu espaço para protagonistas negros na cena teatral brasileira, alfabetizou operários e empregadas domésticas participantes das peças e combateu vigorosamente o uso do *blackface* nos palcos nacionais."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "lelia-gonzalez-amefricanidade-neurose",
        "enunciado": "A intelectual e ativista Lélia Gonzalez destacou-se no debate sociológico e feminista brasileiro ao cunhar o conceito de 'Améfrica Ladina' e ao qualificar o mito da democracia racial como:",
        "opts": {
            "a": "Uma verdade incontestável comprovada pelos dados do recenseamento demográfico de 1970.",
            "b": "Uma teoria econômica de distribuição de renda formulada durante a industrialização de Vargas.",
            "c": "Uma tática pedagógica de incentivo aos jogos de futebol em bairros periféricos de grandes cidades.",
            "d": "Um projeto urbanístico de habitação popular elaborado pelo Ministério da Educação e Saúde.",
            "e": "Uma verdadeira neurose cultural brasileira que nega sistematicamente a existência do racismo ao mesmo tempo em que o pratica cotidianamente."
        },
        "gabarito": "e",
        "resolucao": "Lélia Gonzalez articulou psicanálise e teoria social para denunciar que a democracia racial é a neurose do povo brasileiro: um sintoma de recalcamento que nega o racismo no discurso enquanto o perpetua violentamente na prática."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "racismo-individual-vs-institucional-vs-estrutural",
        "enunciado": "De acordo com os estudos contemporâneos sobre teoria racial (como os do jurista Silvio Almeida), o racismo não é apenas um desvio de conduta de indivíduos isolados, mas também uma realidade estrutural porque:",
        "opts": {
            "a": "Está presente de forma orgânica nas instituições, leis, práticas econômicas e estruturas de poder da sociedade, perpetuando vantagens históricas para o grupo racial branco.",
            "b": "Manifesta-se unicamente quando um cidadão comete injúria verbal explícita contra outra pessoa na rua.",
            "c": "Depende exclusivamente da vontade pessoal de juízes de direito e delegados civis de plantão.",
            "d": "Foi criado por leis aprovadas no parlamento republicano após a promulgação da Constituição de 1988.",
            "e": "Deixou de existir nos centros urbanos a partir da expansão do acesso à internet nas periferias."
        },
        "gabarito": "a",
        "resolucao": "O racismo estrutural decorre do funcionamento normal das instituições políticas, jurídicas e econômicas, que reproduzem a desigualdade racial independentemente da intenção individual de cada agente."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "lei-afonso-arinos-1951",
        "enunciado": "Aprovada pelo Congresso Nacional em 1951, a Lei Afonso Arinos (Lei nº 1.390/1951) constituiu um marco na legislação brasileira sobre relações raciais ao:",
        "opts": {
            "a": "Determinar a distribuição compulsória de lotes urbanos a famílias de trabalhadores portuários.",
            "b": "Classificar pela primeira vez a recusa de atendimento por preconceito de raça ou cor em estabelecimentos comerciais e hotéis como contravenção penal.",
            "c": "Instituir cotas raciais obrigatórias nos concursos públicos federais da diplomacia brasileira.",
            "d": "Proibir o desembarque de navios cargueiros estrangeiros nos portos da Baía de Todos os Santos.",
            "e": "Autorizar o fechamento imediato de emissoras de rádio que tocassem ritmos folclóricos do interior."
        },
        "gabarito": "b",
        "resolucao": "A Lei Afonso Arinos tipificou atos de discriminação racial em locais públicos como contravenção penal, impulsionada pela repercussão internacional da recusa de hospedagem à dançarina negra Katherine Dunham num hotel de São Paulo."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS503",
        "dificuldade": "basico",
        "objeto": "lusotropicalismo-gilberto-freyre",
        "enunciado": "O conceito de 'Luso-tropicalismo', desenvolvido por Gilberto Freyre e posteriormente apropriado pela ditadura colonial portuguesa de Salazar, afirmava que:",
        "opts": {
            "a": "Os povos tropicais possuíam maior aptidão para a navegação militar do que os navegadores nórdicos.",
            "b": "A colonização espanhola na América do Sul destacou-se pela proteção irrestrita das terras nativas.",
            "c": "Os portugueses possuíam uma aptidão natural e fraterna para se aclimatar aos trópicos e se miscigenar pacificamente com povos nativos e africanos, criando impérios multi-raciais sem preconceito.",
            "d": "A culinária africana deveria ser ensinada obrigatoriamente nas universidades da metrópole europeia.",
            "e": "A escravidão nas lavouras de cana representava o modelo econômico mais lucrativo do capitalismo moderno."
        },
        "gabarito": "c",
        "resolucao": "O luso-tropicalismo idealizava o colonizador português como tolerante e afeito à mestiçagem fraterna nos trópicos, teoria que serviu de justificativa ideológica para Lisboa manter suas guerras coloniais na África."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "racismo-institucional-carmichael-hamilton",
        "enunciado": "O conceito de 'Racismo Institucional', formulado originalmente pelos ativistas Stokely Carmichael e Charles Hamilton nos Estados Unidos e incorporado às ciências sociais brasileiras, refere-se:",
        "opts": {
            "a": "À decisão individual de um motorista de transporte público que se recusa a aceitar passageiros idosos.",
            "b": "Aos confrontos físicos esporádicos ocorridos entre torcidas organizadas de futebol nos estádios.",
            "c": "Ao processo de privatização de empresas públicas de energia elétrica ocorrido na década de 1990.",
            "d": "Ao funcionamento rotineiro de organizações estatais e corporativas que impõem tratamento desfavorável a grupos raciais minoritários na distribuição de cargos, serviços e recursos.",
            "e": "À redução orçamentária no custeio de viagens de intercâmbio científico para estudantes de pós-graduação."
        },
        "gabarito": "d",
        "resolucao": "O racismo institucional manifesta-se nos padrões de funcionamento das instituições públicas e privadas que resultam em barreiras invisíveis, exclusão e piores serviços oferecidos sistematicamente à população não branca."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "estatisticas-desigualdade-racial-brasil",
        "enunciado": "Indicadores sociais levantados pelo Instituto Brasileiro de Geografia e Estatística (IBGE) nas últimas décadas comprovam que a população preta e parda no Brasil:",
        "opts": {
            "a": "Detém o controle acionário da maior parte das empresas do setor financeiro nacional.",
            "b": "Possui rendimento médio mensal muito superior ao rendimento recebido por trabalhadores brancos.",
            "c": "Representa a esmagadora maioria dos ministros de tribunais superiores do Poder Judiciário federal.",
            "d": "Apresenta índices de mortalidade infantil e violência policial significativamente inferiores aos da população branca.",
            "e": "Concentra os menores níveis de renda média, menor taxa de conclusão universitária e maior vulnerabilidade habitacional e letalidade em intervenções policiais."
        },
        "gabarito": "e",
        "resolucao": "As estatísticas oficiais evidenciam a fratura socioeconômica decorrente do racismo estrutural: pretos e pardos ganham sistematicamente menos, sofrem maior violência letal e têm menor presença em postos de liderança."
    })

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Ciclo: A, B, C, D, E
    # ==========================================

    # Q21 -> A
    questions.append({
        "num": 21,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "transicao-trabalho-escravo-livre-imigrante",
        "enunciado": "A transição do trabalho escravizado para o trabalho livre no Brasil cafeeiro do final do século XIX caracterizou-se pela deliberada marginalização do trabalhador nacional negro em benefício do colono europeu. Essa preferência fundamentava-se:",
        "opts": {
            "a": "Em diretrizes estatais e de associações de cafeicultores que combinavam a busca por mão de obra dócil a um projeto explícito de engenharia demográfica voltado ao branqueamento da sociedade brasileira.",
            "b": "Na absoluta ausência de homens e mulheres negros nas fazendas do oeste paulista após o ano de 1870.",
            "c": "Em determinações do governo britânico que impunham a contratação obrigatória de operários nascidos na Europa central.",
            "d": "No alto custo financeiro cobrado pelos libertos, cujos salários pretendidos superavam o lucro das exportações de café.",
            "e": "Na assinatura de um tratado comercial internacional que proibia o trabalho agrícola de populações locais."
        },
        "gabarito": "a",
        "resolucao": "A política cafeeira articulou interesses econômicos da oligarquia a preconceitos raciais pseudocientíficos, subsidiando a vinda de europeus enquanto abandonava os libertos sem terra, educação ou compensação indenizatória."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "escola-medicina-bahia-frenologia-direito-penal",
        "enunciado": "Ao examinar as manifestações culturais e a conduta jurídica dos negros no pós-abolição, Nina Rodrigues postulava na Escola de Medicina da Bahia que o Código Penal Republicano de 1890 cometia um erro grave ao:",
        "opts": {
            "a": "Punir com reclusão severa fazendeiros que mantivessem camponeses sob servidão por dívidas.",
            "b": "Aplicar a mesma régua de responsabilidade penal a todas as raças, desconsiderando a suposta inferioridade biológica e psíquica inata atribuída a indivíduos negros e mestiços.",
            "c": "Proteger de forma excessiva os cultos e rituais sagrados de terreiros tradicionais de matriz africana.",
            "d": "Conceder remuneração integral e seguro-desemprego a todos os marinheiros do litoral baiano.",
            "e": "Revogar a pena de açoites corporais aplicada nas prisões e estabelecimentos de internação juvenil."
        },
        "gabarito": "b",
        "resolucao": "Inspirado em Lombroso, Nina Rodrigues sustentava que o princípio da igualdade perante a lei era uma ilusão perigosa, argumentando que negros deveriam ter capacidade penal atenuada em virtude de seu suposto atraso evolutivo."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS503",
        "dificuldade": "intermediario",
        "objeto": "redencao-de-cam-eugenismo-simbolico",
        "enunciado": "Na análise iconográfica da obra 'A Redenção de Cam' (1895), a alusão bíblica a Cam — o filho de Noé cujos descendentes teriam sido amaldiçoados com a escravidão — carrega um significado simbólico no contexto eugenista da época porque:",
        "opts": {
            "a": "Celebra a conversão de populações urbanas aos preceitos da Igreja Ortodoxa bizantina.",
            "b": "Defende a expulsão compulsória de todas as ordens religiosas católicas estabelecidas no Brasil colonial.",
            "c": "Representa a 'redenção' da maldição bíblica e da negritude por meio da diluição gradual do sangue negro no sangue branco, transformando a pele escura em pele clara.",
            "d": "Exige o pagamento de tributos à Coroa espanhola em agradecimento pela concessão de passaportes de imigrantes.",
            "e": "Retrata o sacrifício de bens materiais para financiar as tropas estaduais na Guerra de Canudos."
        },
        "gabarito": "c",
        "resolucao": "O título é carregado de ideologia: a suposta mancha da maldição de Cam (a cor negra) é finalmente 'redimida' pela miscigenação progressiva, revelando a aspiração racista do desaparecimento da população afro-brasileira."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS503",
        "dificuldade": "intermediario",
        "objeto": "gilberto-freyre-virada-culturalista",
        "enunciado": "A originalidade sociológica da obra 'Casa-Grande & Senzala' (1933) de Gilberto Freyre residiu no fato de que o autor:",
        "opts": {
            "a": "Utilizou métodos estatísticos informatizados para calcular a produtividade dos engenhos coloniais de cana.",
            "b": "Rejeitou integralmente as fontes documentais escritas para fundamentar sua análise somente em depoimentos orais.",
            "c": "Afirmou que o colonialismo português foi um modelo de tirania impiedosa sem qualquer traço de conciliação comunitária.",
            "d": "Separou analiticamente o conceito de 'raça' do conceito de 'cultura', demonstrando que as características da sociedade brasileira derivavam de práticas sociais e históricas e não de inferioridade biológica.",
            "e": "Defendeu a adoção imediata da língua tupi-guarani como idioma oficial único em repartições públicas."
        },
        "gabarito": "d",
        "resolucao": "Influenciado pela antropologia cultural de Franz Boas, Freyre deslocou o debate da biologia determinista para a cultura, demonstrando que costumes e hábitos antes atribuídos à inferioridade racial eram produtos históricos da escravidão."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "projeto-unesco-resultados-contrastantes",
        "enunciado": "Os estudos empíricos desenvolvidos no âmbito do Projeto UNESCO na década de 1950 (envolvendo cientistas sociais como Thales de Azevedo na Bahia e Florestan Fernandes em São Paulo) revelaram que:",
        "opts": {
            "a": "Não havia nenhuma diferença nas relações raciais entre o Nordeste agrário e o Sudeste industrializado.",
            "b": "As oportunidades educacionais e salariais eram rigorosamente idênticas entre brancos e negros em todas as capitais pesquisadas.",
            "c": "A discriminação racial era um fenômeno inventado por jornais estrangeiros sem base na vida social real.",
            "d": "A industrialização acelerada paulista havia absorvido de imediato a população negra nos cargos de chefia técnica.",
            "e": "Embora a ideologia cordial mascarasse as tensões cotidianas, persistia uma estratificação profunda que mantinha os negros submetidos às piores posições socioeconômicas em todo o território nacional."
        },
        "gabarito": "e",
        "resolucao": "O Projeto UNESCO revelou que, longe de constituir um paraíso de igualdade, o Brasil mantinha uma rígida pirâmide de privilégios raciais, seja sob a cordialidade paternalista na Bahia ou sob a exclusão competitiva em São Paulo."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "integracao-do-negro-sociedade-de-classes",
        "enunciado": "Em 'A Integração do Negro na Sociedade de Classes' (1964), Florestan Fernandes sustentou a tese de que a abolição da escravidão no Brasil em 1888 foi um processo 'inconcluso' porque:",
        "opts": {
            "a": "Libertou os escravizados sem lhes prover patrimônio, moradia, instrução ou garantias de emprego, deixando-os à margem do novo regime do trabalho assalariado.",
            "b": "Determinou o confisco imediato de todas as terras dos fazendeiros monarquistas pelo governo provisório da República.",
            "c": "Obrigou todos os libertos a ingressarem compulsòriamente nas fileiras do Exército e da Armada.",
            "d": "Estabeleceu um prazo de cem anos para o pagamento de indenizações aos proprietários de escravizados.",
            "e": "Proibiu categoricamente a entrada de trabalhadores imigrantes europeus nos estados do Sul e Sudeste."
        },
        "gabarito": "a",
        "resolucao": "Florestan demonstrou que a abolição foi feita para e pelos senhores de terras, largando a população negra sem qualquer base material de subsistência, o que converteu a marginalização social em traço estruturante da ordem burguesa."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "preconceito-de-marca-oracy-nogueira-efeitos",
        "enunciado": "De acordo com a tipologia formulada por Oracy Nogueira, uma das consequências sociais mais marcantes do 'preconceito de marca' existente na sociedade brasileira é:",
        "opts": {
            "a": "A imposição de casamentos obrigatórios entre indivíduos de classes sociais distintas para anular conflitos de terra.",
            "b": "A intensidade variável da discriminação de acordo com os traços físicos do indivíduo (como tonalidade da pele, tipo de cabelo e formato do nariz), estimulando estratégias de clareamento estético.",
            "c": "A existência de bairros e escolas públicas formalmente cercados por muros com postos de controle policial.",
            "d": "A concessão automática de títulos acadêmicos a cidadãos que possuam certificados genealógicos europeus.",
            "e": "A total indiferença da população em relação à cor da pele em entrevistas de contratação profissional."
        },
        "gabarito": "b",
        "resolucao": "No preconceito de marca, a rejeição é graduada pela aparência física exterior: indivíduos negros de pele mais clara sofrem menos constrangimentos que pessoas retintas, o que incentiva o embranquecimento individual e familiar."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "quilombismo-abdias-nascimento",
        "enunciado": "Ao conceber a proposta do 'Quilombismo', Abdias do Nascimento propôs um projeto de reconstrução política, social e econômica para a sociedade brasileira alicerçado na:",
        "opts": {
            "a": "Restauração da coroa imperial sob a regência de príncipes africanos exilados na Europa.",
            "b": "Industrialização acelerada financiada pela emissão incontrolada de títulos da dívida pública externa.",
            "c": "Tradição histórica e comunitária dos quilombos, valorizando a propriedade coletiva da terra, a solidariedade, o respeito à natureza e a democracia participativa pluricultural.",
            "d": "Substituição completa do sistema jurídico de direito civil pelo código consuetudinário da marinha mercante.",
            "e": "Criação de reservas militares fechadas e isoladas no interior das grandes metrópoles do país."
        },
        "gabarito": "c",
        "resolucao": "O Quilombismo formulado por Abdias do Nascimento articula a experiência ancestral de Palmares e dos quilombos como alternativa civilizatória humanista, comunitária, democrática e antirracista para a nação brasileira."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "pretugues-lelia-gonzalez-linguagem",
        "enunciado": "A pesquisadora Lélia Gonzalez introduziu na sociolinguística e nos estudos culturais o termo 'pretuguês' para evidenciar:",
        "opts": {
            "a": "A adoção formal de dialetos franceses pela nobreza do Império na cidade de Petrópolis.",
            "b": "O vocabulário técnico utilizado exclusivamente por médicos nos leprosários da virada do século XIX.",
            "c": "A linguagem cifrada escrita empregada por generais do Exército na Guerra da Tríplice Aliança.",
            "d": "A profunda marca estrutural que as línguas africanas (especialmente do tronco banto e iorubá) imprimiram na fonética, na sintaxe e no vocabulário do português falado cotidianamente no Brasil.",
            "e": "Os métodos de taquigrafia rápida aplicados pelos redatores dos diários oficiais dos ministérios."
        },
        "gabarito": "d",
        "resolucao": "Lélia demonstrou que a língua portuguesa falada no Brasil é profundamente marcada pela influência africana (supressão do 'r' final, entonação, vocabulário), cunhando 'pretuguês' para desafiar a norma culta eurocêntrica e elitista."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "silvio-almeida-racismo-estrutural-direito",
        "enunciado": "Ao analisar a relação entre o Direito e o Racismo Estrutural, o jurista e filósofo Silvio Almeida argumenta que a ordem jurídica estatal:",
        "opts": {
            "a": "Conseguiu erradicar todas as desigualdades econômicas a partir da criação dos juizados especiais civis.",
            "b": "É completamente neutra e imune a quaisquer influências históricas, sociais ou ideológicas.",
            "c": "Foi estruturada unicamente para punir crimes patrimoniais cometidos por grandes corporações multinacionais.",
            "d": "Opera sob o princípio da caridade cristã, impedindo a atuação punitiva das forças de segurança nas favelas.",
            "e": "Frequentemente reproduz a desigualdade racial ao apresentar uma aparência de universalidade e neutralidade que oculta o tratamento desproporcionalmente punitivo sobre populações negras e periféricas."
        },
        "gabarito": "e",
        "resolucao": "Silvio Almeida demonstra que o Direito reflete a estrutura da sociedade: leis abstratamente neutras mantêm a seletividade penal e protegem privilégios materiais, funcionando como esteio da hierarquia racial vigente."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS503",
        "dificuldade": "intermediario",
        "objeto": "apropriação-varguista-cordialidade-freyriana",
        "enunciado": "Durante a era de Getúlio Vargas (1930–1945), o Estado brasileiro apropriou-se da celebração da mestiçagem freyriana transformando elementos culturais de origem negra em símbolos da identidade nacional, tais como:",
        "opts": {
            "a": "O samba, a capoeira e a feijoada, que deixaram de ser criminalizados e passaram a ser promovidos como patrimônios autênticos da alma e da harmonia nacional.",
            "b": "O balé clássico russo e a dança flamenca espanhola nas academias militares.",
            "c": "O críquete e o polo aquático nos clubes esportivos de trabalhadores fabris.",
            "d": "A poesia épica em latim arcaico nos concursos literários escolares do Ministério da Educação.",
            "e": "As touradas ibéricas nas festividades cívicas do Dia da Independência."
        },
        "gabarito": "a",
        "resolucao": "O governo Vargas cooptou expressões populares antes marginalizadas (a capoeira era crime no Código Penal de 1890) e as elevou a emblemas da brasilidade sincrética, reforçando a narrativa oficial de uma nação unida e sem cisões raciais."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "determinismo-geografico-e-racial-aglutinacao",
        "enunciado": "Na transição monarquia-república, autores deterministas mesclavam o racismo pseudocientífico ao determinismo geográfico. Acreditavam que o clima tropical brasileiro gerava nos indivíduos:",
        "opts": {
            "a": "Uma capacidade pulmonar superior e vocação para a exploração mineral subterrânea.",
            "b": "Preguiça crônica, apatia moral e sensualidade desmedida, características que supostamente seriam corrigidas somente com o influxo laborioso e disciplinado de imigrantes do norte da Europa.",
            "c": "Talento inato para a pintura a óleo e para o desenho de fortificações navais.",
            "d": "Imunidade natural contra a febre amarela e a peste bubônica nos portos litorâneos.",
            "e": "Aversão voluntária a quaisquer conflitos políticos de ordem partidária ou eleitoral."
        },
        "gabarito": "b",
        "resolucao": "O determinismo climatológico-racial associava o calor dos trópicos e a mistura com negros e indígenas ao relaxamento moral e à indolência, usando essa pseudociência para justificar a substituição de trabalhadores nacionais por europeus."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS503",
        "dificuldade": "intermediario",
        "objeto": "branqueamento-de-machado-de-assis",
        "enunciado": "Um exemplo histórico notório da força da ideologia do branqueamento nas instituições do início do século XX manifestou-se no tratamento póstumo dispensado à memória e imagem do escritor Machado de Assis:",
        "opts": {
            "a": "Cujos romances foram proibidos de circular nas bibliotecas públicas por usarem gírias do interior.",
            "b": "Que teve sua cidadania cassada por ter nascido em uma colônia portuguesa na África.",
            "c": "Que foi repetidamente embranquecido em retratos oficiais, biografias e fotografias retocadas para apagar sua condição de homem negro e fundador da Academia Brasileira de Letras.",
            "d": "Cujo corpo foi sepultado com honras imperiais na Basílica de São Pedro em Roma.",
            "e": "Que foi obrigado a escrever seus textos sob pseudônimos em língua alemã para ser lido no exterior."
        },
        "gabarito": "c",
        "resolucao": "Para a elite letrada da Primeira República, era inconcebível que o maior escritor do país fosse negro; por isso, Machado de Assis foi embranquecido em pinturas, fotos clareadas e discursos, apagando sua ascendência afrodescendente."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "frente-negra-brasileira-1930",
        "enunciado": "Fundada em 1931 na cidade de São Paulo, a Frente Negra Brasileira (FNB) representou uma das primeiras entidades de massa do movimento negro republicano, distinguindo-se por:",
        "opts": {
            "a": "Exigir a imediata separação dos estados do Sul do restante do território brasileiro.",
            "b": "Lutar pela restauração de ordens monásticas contemplativas no Vale do Paraíba.",
            "c": "Defender o fechamento de todas as escolas públicas primárias em prol de escolas privadas.",
            "d": "Articular milhares de associados em ações de alfabetização, assistência social, combate à discriminação em estabelecimentos públicos e registro oficial como partido político perante a Justiça Eleitoral.",
            "e": "Financiar a construção de ferrovias exclusivas para o transporte de cargas de algodão."
        },
        "gabarito": "d",
        "resolucao": "A FNB congregou dezenas de milhares de associados, publicou o jornal 'A Voz da Raça', alfabetizou centenas de negros e obteve registro como partido político em 1936, sendo fechada pelo Estado Novo de Vargas em 1937."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "roger-bastide-candomble-resistencia",
        "enunciado": "O sociólogo francês Roger Bastide, que integrou as pesquisas sociológicas da Universidade de São Paulo e o Projeto UNESCO, analisou as religiões de matriz africana no Brasil demonstrando que o candomblé:",
        "opts": {
            "a": "Consistia em uma cópia ingênua das festas religiosas medievais celebradas no interior da França.",
            "b": "Havia perdido todos os seus significados espirituais originais ao se adaptar ao ambiente dos portos.",
            "c": "Deveria ser proibido pelos poderes públicos por dificultar o avanço de fábricas metalúrgicas.",
            "d": "Não exercia qualquer atração estética ou afetiva sobre a população das periferias de Salvador.",
            "e": "Funcionava como uma cidadela de resistência cultural, reconstrução de laços de solidariedade comunitária e preservação da dignidade humana de populações submetidas à opressão."
        },
        "gabarito": "e",
        "resolucao": "Bastide superou as teses de Nina Rodrigues sobre 'delírio religioso', compreendendo os terreiros como espaços organizados de reconstrução da identidade africana, recriação da dignidade e resistência ativa à assimilação forçada."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "interseccionalidade-raca-genero-classe",
        "enunciado": "A abordagem teórica da 'interseccionalidade', adotada por pioneiras como Lélia Gonzalez e Beatriz Nascimento, analisa as desigualdades na sociedade brasileira evidenciando que:",
        "opts": {
            "a": "Mulheres negras vivenciam um acúmulo simultâneo de opressões de gênero, raça e classe, resultando nas piores condições de remuneração, saúde e violência na pirâmide social.",
            "b": "As diferenças de gênero deixaram de existir a partir da conquista do sufrágio feminino em 1932.",
            "c": "A desigualdade econômica é o único fator determinante da vida social, tornando irrelevantes os debates sobre raça e gênero.",
            "d": "As mulheres brancas da classe dominante sofrem mais restrições profissionais do que qualquer outro segmento da sociedade.",
            "e": "O pertencimento racial protege automaticamente os indivíduos de quaisquer perdas salariais na indústria."
        },
        "gabarito": "a",
        "resolucao": "Lélia Gonzalez foi pioneira ao articular raça, gênero e classe, demonstrando que a mulher negra no Brasil ocupa o degrau mais vulnerável da sociedade, enfrentando preconceito racial e sexista concomitantemente à precarização laboral."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "octavio-ianni-metamorfoses-escravo",
        "enunciado": "Em seus estudos sociológicos sobre a sociedade escravista e suas transformações no pós-abolição, Octavio Ianni demonstrou que a transição para a modernidade republicana brasileira operou:",
        "opts": {
            "a": "A dissolução completa de quaisquer hierarquias de cor por meio da implantação de uma república socialista camponesa.",
            "b": "A metamorfose do escravizado não em cidadão pleno com direitos garantidos, mas em trabalhador marginalizado, precarizado e submetido a novas formas de tutela e vigilância policial.",
            "c": "A entrega gratuita das fazendas cafeeiras falidas a cooperativas geridas por ex-cativos.",
            "d": "O confisco de bens das corporações industriais paulistas para criar fundos de previdência para escravizados idosos.",
            "e": "A nomeação em massa de lideranças quilombolas para governar as províncias do interior do país."
        },
        "gabarito": "b",
        "resolucao": "Octavio Ianni evidenciou que a modernização burguesa brasileira manteve o racismo como engrenagem de controle social: o ex-escravizado não se tornou cidadão, mas sim o 'subproletário' excluído dos benefícios do progresso."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS503",
        "dificuldade": "intermediario",
        "objeto": "decreto-528-politica-restritiva-asiaticos-africanos",
        "enunciado": "Promulgado pelo governo do marechal Deodoro da Fonseca, o Decreto nº 528, de 28 de junho de 1890, revelou a face explícita da política eugenista de imigração republicana ao determinar expressamente:",
        "opts": {
            "a": "A proibição de entrada de padres e religiosos pertencentes a congregações jesuíticas no país.",
            "b": "O pagamento de passagens aéreas e marítimas para estudantes secundaristas do interior.",
            "c": "A entrada livre de imigrantes válidos para o trabalho agrícola, excetuando-se expressamente os indígenas da Ásia e os africanos, cuja entrada ficava condicionada a autorização do Congresso.",
            "d": "A obrigatoriedade de todo estrangeiro falar português fluente no momento do desembarque portuário.",
            "e": "O confisco de mercadorias transportadas por navios a vapor pertencentes a armadores holandeses."
        },
        "gabarito": "c",
        "resolucao": "O Decreto nº 528/1890 escancarou o racismo da elite republicana: abriu as portas com subsídios para europeus e vetou expressamente a imigração de africanos e asiáticos para impedir o aumento de populações consideradas 'não brancas'."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "instituto-pesquisas-estudos-afro-brasileiros-ipeafro",
        "enunciado": "Criado por Abdias do Nascimento em 1981 após o seu retorno do exílio nos Estados Unidos e na Nigéria, o Instituto de Pesquisas e Estudos afro-brasileiros (IPEAFRO) teve como meta central:",
        "opts": {
            "a": "Construir fábricas de tecidos de algodão no interior do estado do Paraná.",
            "b": "Fiscalizar o comércio internacional de carvão mineral nas bacias carboníferas de Santa Catarina.",
            "c": "Treinar equipes esportivas para representar o Brasil em provas de natação e hipismo.",
            "d": "Desenvolver produção acadêmica, acervo documental e extensão universitária focados na valorização da história e cultura africana e afro-brasileira e na luta contra o racismo acadêmico.",
            "e": "Monopolizar a publicação de apostilas didáticas preparatórias para exames de acesso à marinha de guerra."
        },
        "gabarito": "d",
        "resolucao": "O IPEAFRO congregou acervo documental de vanguarda, incentivou pesquisas multidisciplinares sobre o legado afrodescendente e formulou propostas curriculares pioneiras que mais tarde inspiraram a Lei 10.639/2003."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "mito-democracia-racial-impacto-psicossocial",
        "enunciado": "O impacto psicossocial e ideológico do mito da democracia racial sobre a população brasileira ao longo do século XX manifestou-se principalmente na:",
        "opts": {
            "a": "Criação de um sistema eleitoral que reservava metade das cadeiras dos parlamentos estaduais para lideranças indígenas.",
            "b": "Extinção imediata de piadas depreciativas e insultos racistas no ambiente corporativo e escolar.",
            "c": "Proibição da publicação de revistas de moda que não apresentassem exclusivamente modelos negras na capa.",
            "d": "Eliminação do fosso educacional e salarial entre bairros nobres e periferias metropolitanas.",
            "e": "Dificuldade de consolidação de uma consciência racial coletiva combativa, gerando sentimento de culpa individual em pessoas negras e naturalizando a ausência de pessoas negras em postos de prestígio."
        },
        "gabarito": "e",
        "resolucao": "Ao difundir a fábula de que no Brasil todos têm chances iguais e que o racismo inexiste, o mito paralisou a mobilização política, transformou a exclusão coletiva em fracasso pessoal percebido e blindou a hierarquia branca de contestações."
    })

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Ciclo: A, B, C, D, E
    # Com 3 Etapas (- **Etapa 1:**, - **Etapa 2:**, - **Etapa 3:**)
    # ==========================================

    # Q41 -> A
    questions.append({
        "num": 41,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "analise-comparativa-darwinismo-social-eugenia",
        "enunciado": "Considere o texto a seguir:\\n\\n'No Brasil, a recepção do pensamento evolucionista spenceriano e das teses de Cesare Lombroso e Arthur de Gobineau não se deu como mera transposição passiva, mas como uma elaborada bricolagem intelectual. As elites brasileiras enfrentavam o dilema de construir uma nação moderna com um povo majoritariamente negro e mestiço.'\\n\\nA partir da leitura do excerto e da historiografia sobre a transição Monarquia-República, a solução teórica encontrada pelas elites dirigentes traduziu-se na:",
        "opts": {
            "a": "Elaboração da ideologia do branqueamento, que ressignificou a miscigenação de 'fator de degeneração' para 'motor de purificação', apostando na prevalência genética e cultural europeia acelerada pela imigração subvencionada.",
            "b": "Rejeição imediata de todas as teorias biológicas europeias em nome de um nacionalismo caboclo baseado nas tradições orais dos povos tupis do litoral.",
            "c": "Adoção compulsória de leis de segregação espacial estrita nos bairros residenciais, reproduzindo com exatidão o modelo sul-africano do Apartheid.",
            "d": "Destruição voluntária dos cafezais do oeste paulista para converter o país em uma confederação de pequenas comunidades agroflorestais coletivas.",
            "e": "Assinatura de tratados de cooperação internacional que previam a repatriação em massa da população negra para o continente africano."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Identificar o dilema central das elites brasileiras do final do século XIX: como conciliar as teorias raciais europeias (que consideravam a miscigenação sinônimo de degeneração irreversível) com uma sociedade demograficamente negra e mestiça.",
            "Analisar a saída teórica autóctone formulada por pensadores como Silvio Romero e João Batista de Lacerda: a aposta de que o sangue branco europeu, considerado 'superior', absorveria e extinguiria o sangue negro ao longo das gerações por meio da imigração massiva e dos cruzamentos.",
            "Concluir que essa operação ideológica converteu a miscigenação de perigo biológico em remédio eugênico para o branqueamento da nação, validando com precisão a alternativa A."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "antropologia-criminal-nina-rodrigues-medicina-legal",
        "enunciado": "Analise as seguintes proposições sobre a produção científica e médica de Raimundo Nina Rodrigues na virada do século XIX para o XX:\\n\\nI. Defendeu que a civilização ariana e as civilizações africanas pertenciam a estágios evolutivos desiguais, sustentando que negros apresentavam desenvolvimento mental atrofiado em relação a povos brancos.\\nII. Propôs a reforma da legislação penal brasileira para que a imputabilidade penal fosse fracionada e modulada de acordo com o grupo racial e o formato craniano dos acusados.\\nIII. Notabilizou-se como um defensor pioneiro da liberdade religiosa irrestrita, protegendo os terreiros de candomblé da violência e das apreensões de objetos sagrados pela polícia baiana.\\nIV. Catalogou com rigor etnográfico línguas, mitos e rituais dos africanos na Bahia, mas interpretava essas manifestações como formas patológicas de fetichismo e histeria coletiva.\\n\\nEstão corretas apenas as proposições:",
        "opts": {
            "a": "I e III.",
            "b": "I, II e IV.",
            "c": "II e III.",
            "d": "I, III e IV.",
            "e": "II, III e IV."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Examinar a proposição I: verdadeira, pois Nina Rodrigues adotava o poligenismo e o determinismo biológico, pregando a desigualdade congênita entre as raças humanas.",
            "Examinar as proposições II e IV: a II é verdadeira, pois ele propôs dois códigos penais (um para civilizados e outro atenuado para raças tidas como inferiores); a IV é verdadeira, pois seus estudos pioneiros sobre o negro na Bahia serviram para patologizar as práticas religiosas como histeria e fetichismo.",
            "Examinar a proposição III: falsa, pois Nina Rodrigues legitimou a intervenção e a perseguição policial aos terreiros de candomblé em Salvador. Assim, as proposições I, II e IV são as únicas corretas, confirmando a alternativa B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS503",
        "dificuldade": "dificil",
        "objeto": "redencao-de-cam-semioetica-visual-lacerda",
        "enunciado": "Considere o contexto em que a tela 'A Redenção de Cam' (1895), de Modesto Brocos, foi projetada por João Batista de Lacerda no Congresso Universal de Raças em Londres (1911). A articulação entre a composição espacial do quadro e o discurso de Lacerda expressava:",
        "opts": {
            "a": "Uma defesa do retorno imediato de famílias camponesas italianas para o norte da Europa em virtude da baixa produtividade dos cafezais paulistas.",
            "b": "Uma denúncia contundente contra o latifúndio monocultor, exigindo a demarcação das terras ancestrais dos povos indígenas tupinambás.",
            "c": "Uma representação visual e temporal da teoria do branqueamento: a avó negra no chão batido (passado escravista), a filha mulata ao centro e o marido imigrante europeu calçado (presente assalariado), e o bebê totalmente branco no colo (futuro civilizado da nação).",
            "d": "Uma convocação militar para que as populações mestiças do sertão pegassem em armas para defender as fronteiras territoriais com o Uruguai.",
            "e": "Um protesto operário anarquista contra a repressão policial sofrida pelos tipógrafos da imprensa alternativa carioca."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar os elementos iconográficos da tela de Modesto Brocos: a avó negra no canto esquerdo com pés descalços sobre o chão rústico representa o passado da escravidão; o pai branco europeu, sentado e calçado, simboliza a modernidade do trabalho livre.",
            "Compreender a narrativa temporal sintetizada no quadro: a mãe mestiça amamenta o filho totalmente embranquecido, com feições europeias, materializando a tese de Lacerda de que em três gerações a população negra seria depurada e absorvida pelo contingente branco.",
            "Constatar que a utilização dessa imagem em um congresso científico internacional serviu como propaganda oficial do projeto eugenista do Estado brasileiro, atestando a exatidão da alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS503",
        "dificuldade": "dificil",
        "objeto": "desconstrucao-freyre-critica-sociologica",
        "enunciado": "Embora a obra 'Casa-Grande & Senzala' (1933) tenha superado o determinismo biológico anterior ao adotar uma perspectiva culturalista, a crítica sociológica contemporânea aponta que a análise de Gilberto Freyre gerou um efeito ideológico conservador ao:",
        "opts": {
            "a": "Defender a coletivização forçada de todas as fábricas têxteis da cidade do Recife por comitês de operários negros.",
            "b": "Reclamar a volta da monarquia dos Bragança como único regime capaz de assegurar o progresso do interior nordestino.",
            "c": "Demonstrar que o Brasil nunca produziu literatura relevante nos períodos colonial e imperial.",
            "d": "Romantizar o sistema escravista colonial por meio da ideia de intimidade patriarcal e dores atenuadas, ocultando a violência do estupro das mulheres escravizadas e despolitizando o conflito de classes e raças.",
            "e": "Preconizar a separação territorial do Nordeste açucareiro para a formação de uma república calvinista independente."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Reconhecer a contribuição de Freyre: ele valorizou o papel do negro e do indígena na culinária, na linguagem e nos costumes, rebatendo o pessimismo racista dos deterministas do século XIX.",
            "Identificar o viés ideológico conservador de sua tese: Freyre pintou a escravidão brasileira como adocicada e paternalista ('menos dura' que a anglo-saxã), transformando a violência sexual senhorial em 'plasticidade erótica' e cordialidade.",
            "Concluir que essa narrativa fundou as bases do mito da democracia racial, mascarando as contradições brutais da sociedade escravista e suas heranças de marginalização, confirmando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "oracy-nogueira-preconceito-marca-origem-comparado",
        "enunciado": "Considere o fragmento da análise de Oracy Nogueira em 'Preconceito de Marca e Preconceito de Origem' (1955):\\n\\n'No preconceito de origem, a discriminação atinge qualquer indivíduo que apresente qualquer ascendência de determinado grupo minoritário, pouco importando sua fisionomia. No preconceito de marca, a rejeição é orientada pela presença dos traços característicos do grupo.'\\n\\nCom base na comparação entre os modelos norte-americano e brasileiro, é correto afirmar que:",
        "opts": {
            "a": "O preconceito de origem incentiva o embranquecimento estético e a busca pela diluição familiar de traços fenotípicos no Brasil.",
            "b": "O modelo norte-americano impediu que pessoas negras organizassem manifestações pelos direitos civis no século XX.",
            "c": "No preconceito de marca, a segregação foi inscrita na legislação constitucional brasileira em moldes idênticos às leis Jim Crow.",
            "d": "O modelo norte-americano de preconceito de origem tornava a discriminação invisível no espaço público das grandes cidades.",
            "e": "No preconceito de origem (EUA), a barreira racial é binária e rígida (regra da gota de sangue), favorecendo a formação de uma identidade negra coesa; no preconceito de marca (Brasil), a gradação fenotípica dispersa o grupo racial e estimula estratégias individuais de ascensão e clareamento."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Compreender a dinâmica do preconceito de origem (sistema norte-americano): por ser baseado na ascendência genealógica, estabeleceu uma linha divisória rígida (branco vs negro), que embora cruel e segregacionista, gerou solidariedade comunitária e coesão organizativa na luta por direitos civis.",
            "Compreender a dinâmica do preconceito de marca (sistema brasileiro): a discriminação varia conforme a tonalidade da pele, traços labiais e capilares, criando dezenas de categorias intermediárias (moreno, mulato claro, pardo), o que fragmentou a identidade coletiva e favoreceu saídas individualistas de fuga do preconceito.",
            "Deduzir que essa fragmentação fenotípica sustentou a ilusão de ausência de barreiras raciais no Brasil, atestando a exatidão da alternativa E."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "florestan-fernandes-dialetica-ordem-social-competitiva",
        "enunciado": "Em 'A Integração do Negro na Sociedade de Classes' (1964), Florestan Fernandes desenvolve uma análise rigorosa do desenvolvimento do capitalismo no Brasil. Segundo o autor, o preconceito de cor na modernidade paulista operava como:",
        "opts": {
            "a": "Um elemento arcaico do escravismo mantido funcionalmente dentro da ordem competitiva emergente, servindo para legitimar a exclusão do liberto e resguardar privilégios socioeconômicos para o imigrante branco e as elites tradicionais.",
            "b": "Uma evidência concreta de que as leis do mercado consumidor eliminam de forma automática quaisquer disparidades históricas sem necessidade de políticas públicas.",
            "c": "Um reflexo da legislação federal que proibia terminantemente a matrícula de cidadãos pardos nas escolas profissionais do Estado de São Paulo.",
            "d": "Um fator irrelevante para a acumulação cafeeira, que dependia unicamente das flutuações das taxas de juros bancárias de Londres.",
            "e": "Uma conspiração política urdida por partidos operários para impedir a formação de sindicatos livres no interior paulista."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a tese central de Florestan Fernandes: ele rejeitou a ideia de que o racismo desapareceria naturalmente com o advento da ordem burguesa e do mercado competitivo moderno.",
            "Analisar como os arcaísmos do passado colonial-escravista foram funcionalizados pela ordem capitalista nascente: o preconceito de cor justificou a subutilização e a marginalização dos trabalhadores negros, enquanto reservava os melhores postos do mercado assalariado para colonos brancos.",
            "Concluir que o preconceito operou como amortecedor de privilégios de classe e raça na modernização conservadora brasileira, validando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "abdias-nascimento-genocidio-do-negro-brasileiro",
        "enunciado": "Em sua obra seminal 'O Genocídio do Negro Brasileiro: Processo de um Racismo Mascarado' (1978), Abdias do Nascimento articula o conceito de 'genocídio' não apenas como aniquilação física de vidas negras, mas também como:",
        "opts": {
            "a": "Um conflito militar aberto entre estados do Nordeste e do Sudeste pela posse de jazidas de minério de ferro.",
            "b": "Um processo sistemático de extermínio cultural, embranquecimento demográfico compulsório, apagamento da memória e assimilação forçada aos padrões civilizatórios eurocêntricos.",
            "c": "A redução das quotas de importação de livros de literatura grega pelo Ministério das Relações Exteriores.",
            "d": "A imposição do modelo agrário cooperativo de subsistência nas grandes capitais do litoral.",
            "e": "A obrigatoriedade de adesão a cultos religiosos monoteístas para o exercício de cargos na magistratura civil."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Compreender a ampliação do conceito de genocídio realizada por Abdias do Nascimento: ele demonstrou que o racismo brasileiro opera em múltiplos níveis simultâneos.",
            "Identificar as dimensões do genocídio na tese de Abdias: física (violência policial, mortes prematuras, mortalidade materna e infantil), demográfica (políticas de branqueamento e controle reprodutivo) e simbólico-cultural (desvalorização de línguas, estéticas e religiões africanas e imposição do ideal branco de beleza e saber).",
            "Concluir que o termo designa o projeto integral de apagamento da identidade negra na formação da nacionalidade brasileira, atestando a alternativa B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "lelia-gonzalez-amefricanidade-descolonizacao",
        "enunciado": "Analise as ideias de Lélia Gonzalez no fragmento abaixo:\\n\\n'Améfrica Ladina não é apenas uma categoria geográfica, mas uma categoria político-cultural. Resgata a presença e a contribuição civilizatória de negros e indígenas que, apesar de violentados pela colonização eurocêntrica, recriaram linguagens, religiosidades e formas alternativas de sociabilidade nas Américas.'\\n\\nA partir desse conceito, a autora propunha:\\n\\nI. Descolonizar o pensamento latino-americano, rompendo com a matriz que privilegia a herança ibérica em detrimento dos saberes ancestrais africanos e ameríndios.\\nII. Reconhecer que o português falado no Brasil foi transformado na sua musicalidade, ritmo e gramática popular pela matriz linguística africana (o 'pretuguês').\\nIII. Aceitar que a miscigenação no Brasil alcançou a verdadeira harmonia social, dispensando a adoção de medidas afirmativas de combate ao racismo.\\n\\nEstá correto o que se afirma em:",
        "opts": {
            "a": "III, apenas.",
            "b": "I, apenas.",
            "c": "I e II, apenas.",
            "d": "II e III, apenas.",
            "e": "I, II e III."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Examinar os itens I e II: o item I está plenamente alinhado à Améfrica Ladina, que visa superar a ilusão eurocêntrica da América Latina; o item II traduz exatamente o conceito de pretuguês desenvolvido por Lélia Gonzalez.",
            "Examinar o item III: o item III é incorreto, pois Lélia foi uma das mais severas críticas do mito da harmonia racial, definindo a democracia racial como uma neurose que exige enfrentamento político e desconstrução militante.",
            "Concluir que apenas os itens I e II são verdadeiros, confirmando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "silvio-almeida-tipologia-tripartite-racismo",
        "enunciado": "Considere o quadro conceitual proposto pelo jurista Silvio Almeida sobre as três concepções fundamentais do racismo:\\n\\n- Concepção 1: O racismo é concebido como uma anormalidade patológica individual, um erro moral ou desvio de conduta de indivíduos preconceituosos.\\n- Concepção 2: O racismo é compreendido como resultado do funcionamento rotineiro de organizações e instituições públicas e privadas que concedem privilégios a determinados grupos e desvantagens sistemáticas a outros.\\n- Concepção 3: O racismo é compreendido como elemento constitutivo e estruturante das relações econômicas, políticas e jurídicas de uma dada sociedade histórica.\\n\\nEssas três concepções correspondem, respectivamente, ao:",
        "opts": {
            "a": "Racismo Estrutural, Racismo Institucional e Racismo Individualista.",
            "b": "Racismo Biológico, Racismo Geográfico e Racismo Financeiro.",
            "c": "Racismo Institucional, Racismo Individualista e Racismo Estrutural.",
            "d": "Racismo Individualista, Racismo Institucional e Racismo Estrutural.",
            "e": "Racismo Institucional, Racismo Estrutural e Racismo Individualista."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar a Concepção 1: trata o racismo como desvio individual de conduta, punível no plano moral ou criminal isolado — define o Racismo Individualista.",
            "Analisar a Concepção 2: aborda como corporações e órgãos de Estado reproduzem disparidades na admissão e promoção interna — define o Racismo Institucional.",
            "Analisar a Concepção 3: demonstra que o racismo é o fundamento das relações normais de produção e poder da sociedade — define o Racismo Estrutural, confirmando a sequência D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "comparacao-eugenia-positivismo-republica-velha",
        "enunciado": "Durante os primeiros decênios da República brasileira, a elite intelectual e política vinculada ao positivismo e ao sanitarismo enfrentou o desafio de reformar as cidades. Essa política urbana (cujo ápice foi a reforma Pereira Passos no Rio de Janeiro de 1902–1906) articulava-se às ideologias raciais dominantes porque:",
        "opts": {
            "a": "Pretendia construir moradias gratuitas para libertos nas avenidas principais do centro financeiro.",
            "b": "Proibia o comércio varejista exercido por imigrantes italianos e espanhóis nos bairros litorâneos.",
            "c": "Tinha como plano fundamental a criação de reservas territoriais para povos indígenas na Baía de Guanabara.",
            "d": "Negava a existência de micróbios e atribuía as epidemias exclusivamente à má qualidade dos alimentos industrializados.",
            "e": "Associou o discurso higienista à segregação eugênica: a demolição de cortiços e o 'bota-abaixo' expulsaram as populações negras e pobres do centro para os morros e periferias, 'limpando' o espaço urbano para criar uma paisagem espelhada em Paris e habitada por cidadãos brancos."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Compreender a conexão entre urbanismo higienista e ideologia racial no início do século XX: a elite letrada via o centro colonial e seus cortiços como focos de infecção epidêmica e 'degeneração moral e racial'.",
            "Analisar as consequências da reforma de Pereira Passos: sob o lema de modernização e afrancesamento da capital, cortiços e habitações populares foram sumariamente demolidos sem plano habitacional alternativo.",
            "Constatar que essa política forçou o deslocamento em massa da população negra e pobre para as encostas dos morros (iniciando o processo acelerado de favelização) e para o subúrbio, consolidando a segregação sociorracial no espaço urbano, atestando a alternativa E."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS503",
        "dificuldade": "dificil",
        "objeto": "congresso-universal-de-racas-londres-1911-repercussao",
        "enunciado": "Considere o relatório apresentado por João Batista de Lacerda em 1911:\\n\\n'Em virtude da contínua entrada de imigrantes europeus, da inferioridade do coeficiente de reprodução do negro e do desaparecimento gradual da mestiçagem, a população brasileira será, dentro de cem anos, de 80% de brancos, 3% de mestiços e zero negros.'\\n\\nA leitura desse documento oficial comprova que a ideologia do branqueamento na Primeira República:",
        "opts": {
            "a": "Enxergava a extinção demográfica e cultural da população negra como uma meta de planejamento estatal positiva e indispensável para a viabilidade do Brasil como nação civilizada.",
            "b": "Propugnava a preservação da diversidade biológica como uma vantagem econômica comparativa no comércio de café com a Inglaterra.",
            "c": "Defendia a criação de um Estado binacional em que línguas africanas fossem reconhecidas formalmente ao lado do português.",
            "d": "Acreditava que a população negra possuía taxas de fecundidade tão elevadas que superaria demograficamente o contingente branco em curto prazo.",
            "e": "Buscava angariar financiamento externo para criar escolas de formação técnica exclusivas para operários libertos."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar a declaração de Lacerda: ele comemorava publicamente a projeção de desaparecimento absoluto da população negra no Brasil até 2012.",
            "Relacionar o texto à postura do Estado brasileiro na época: longe de ser um acidente demográfico, o desaparecimento do negro era considerado um triunfo eugênico e a única via para que o país ingressasse no rol das nações 'civilizadas'.",
            "Concluir que o relatório comprova o caráter deliberadamente racista e eugênico da ideologia do branqueamento encampada pelas autoridades republicanas, validando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "constituicao-1988-artigo-5-crime-racismo-imprescritivel",
        "enunciado": "A Constituição Federal de 1988 representou uma inflexão jurídica decisiva na história do combate ao racismo no Brasil. Ao tratar dessa matéria em seu Artigo 5º, inciso XLII, a Carta Cidadã determinou que:",
        "opts": {
            "a": "A discriminação racial constitui uma simples infração administrativa passível de multa pecuniária parcelada.",
            "b": "A prática do racismo constitui crime inafiançável e imprescritível, sujeito à pena de reclusão, nos termos da lei.",
            "c": "Os casos de injúria racial prescrevem no prazo improrrogável de trinta dias após a ocorrência do fato.",
            "d": "Compete aos tribunais militares do Ministério da Defesa o julgamento exclusivo de ofensas motivadas por preconceito de cor.",
            "e": "O combate ao racismo deve restringir-se a campanhas de esclarecimento ético nas emissoras públicas de televisão."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Recuperar o tratamento legal anterior: a Lei Afonso Arinos de 1951 tratava a discriminação racial apenas como contravenção penal de menor potencial ofensivo, quase nunca punida.",
            "Examinar a inovação da Carta Magna de 1988: fruto da intensa mobilização do Movimento Negro Unificado (MNU) na Assembleia Nacional Constituinte, o texto constitucional alçou o racismo ao status mais severo do direito penal brasileiro: crime inafiançável e imprescritível.",
            "Constatar que essa classificação jurídica impede que o agressor pague fiança para responder em liberdade ou se beneficie do decurso do tempo para anular a punição, confirmando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "politicas-de-acao-afirmativa-stf-adpf-186",
        "enunciado": "Em 2012, no julgamento histórico da Arguição de Descumprimento de Preceito Fundamental (ADPF) 186, o Supremo Tribunal Federal (STF) declarou por unanimidade a constitucionalidade das cotas étnico-raciais para ingresso no ensino superior público. O fundamento jurídico e sociológico dessa decisão consistiu em reconhecer que:",
        "opts": {
            "a": "A igualdade puramente formal perante a lei é suficiente para anular o legado histórico da escravidão sem necessidade de intervenção do poder público.",
            "b": "As vagas em universidades públicas deveriam ser destinadas preferencialmente a estudantes matriculados em colégios particulares de excelência.",
            "c": "A superação da desigualdade histórica impõe a aplicação da igualdade material (tratar desigualmente os desiguais na medida de suas desigualdades), legitimando ações afirmativas reparatórias e compensatórias.",
            "d": "O critério racial de admissão deveria substituir completamente o mérito acadêmico em quaisquer tipos de concurso profissional.",
            "e": "O Estado brasileiro nunca foi responsável pela marginalização socioeconômica da população negra nos séculos XIX e XX."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar o cerne da controvérsia jurídica na ADPF 186: partidos e entidades questionavam as cotas raciais alegando violação ao princípio da igualdade formal (Art. 5º da CF/88).",
            "Compreender a resposta do plenário do STF: a Corte distinguiu igualdade formal (tratar a todos com a mesma regra abstrata, ignorando o ponto de partida) de igualdade material (ações corretivas para nivelar oportunidades entre grupos historicamente desfavorecidos).",
            "Concluir que as cotas raciais foram validadas como instrumentos legítimos de justiça distributiva e reparação social pelo racismo estrutural acumulado, atestando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "necropolitica-aquille-mbembe-brasil",
        "enunciado": "O conceito de 'Necropolítica', formulado pelo filósofo camaronês Achille Mbembe e amplamente aplicado por sociólogos brasileiros contemporâneos para analisar a letalidade nas periferias urbanas, define-se como:",
        "opts": {
            "a": "O plano do Ministério da Saúde voltado para o controle de vetores transmissores de febre maculosa em áreas rurais.",
            "b": "A recusa de prefeituras metropolitanas em conceder alvarás de funcionamento para cemitérios comunitários.",
            "c": "O conjunto de regras sanitárias expedidas para orientar funerais durante períodos de calamidade pública.",
            "d": "O poder soberano do Estado de ditar quem pode viver e quem deve morrer, manifestado na violência seletiva e na produção sistemática da morte de determinados corpos e grupos populacionais racializados.",
            "e": "A distribuição equitativa de vacinas contra a gripe entre idosos de diferentes classes sociais."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender a formulação de Mbembe: dialogando com o conceito de biopolítica de Michel Foucault, ele demonstra que a soberania moderna não se limita a 'fazer viver', mas baseia-se na decisão soberana sobre quem é descartável.",
            "Aplicar o conceito à realidade das favelas e periferias brasileiras: os dados de segurança pública evidenciam que jovens negros compõem mais de 75% dos mortos em intervenções armadas policiais.",
            "Concluir que o Estado opera uma necropolítica seletiva, na qual vidas negras periféricas são desumanizadas e convertidas em alvos aceitáveis da violência armada, validando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "antonio-candido-dialetica-da-malandragem-critica",
        "enunciado": "No célebre ensaio 'Dialética da Malandragem' (1970), Antonio Candido analisa o romance 'Memórias de um Sargento de Milícias' de Manuel Antônio de Almeida. Ao discutir o espaço social do 'malandro' e do homem livre pobre na sociedade escravocrata do Rio de Janeiro joanino, a teoria sociológica evidencia que:",
        "opts": {
            "a": "Todos os homens pobres do período colonial pertenciam à aristocracia de funcionários públicos togados.",
            "b": "A ordem jurídica monárquica proibia a circulação de pedestres que não portassem espadas de gala na cintura.",
            "c": "O comércio ambulante do século XIX foi planejado por engenheiros navais enviados pela rainha da Inglaterra.",
            "d": "A ausência de indústrias modernas transformava todos os camponeses em proprietários de engenho açucareiro.",
            "e": "Entre o polo do senhor proprietário e o polo do escravizado despossuído existia uma ampla faixa de homens livres e dependentes que precisavam transitar entre a ordem oficial e a desordem malandra para sobreviver à exclusão."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Analisar a estrutura social da sociedade escravocrata brasileira: uma sociedade bipolar dividida entre proprietários brancos de terras e pessoas escravizadas.",
            "Compreender o papel do homem livre e pobre (geralmente mestiço ou liberto): ele não era escravo, mas não tinha terra, emprego fabril ou garantias jurídicas na sociedade agroexportadora.",
            "Concluir que Antonio Candido revela a malandragem como tática de sobrevivência nessa zona cinzenta, na qual a dependência do favor pessoal e o trânsito entre a norma e a informalidade eram indispensáveis à existência, confirmando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS503",
        "dificuldade": "dificil",
        "objeto": "comparacao-teorias-raciais-spencer-lombroso-gobineau",
        "enunciado": "Considere o quadro sinóptico abaixo sobre o pensamento racial do século XIX e início do século XX:\\n\\n- Autor 1: Defendia que a humanidade possuía origens distintas (poligenismo) e que a miscigenação destruía a vitalidade civilizatória das raças criadoras.\\n- Autor 2: Aplicava o conceito de atavismo e estigmas corporais para identificar biologistas delinquentes e a propensão nata ao crime.\\n- Autor 3: Extrapolou a sobrevivência do mais apto biológico para a evolução das sociedades humanas, justificando a dominação colonial.\\n\\nOs autores 1, 2 e 3 correspondem, respectivamente, a:",
        "opts": {
            "a": "Arthur de Gobineau, Cesare Lombroso e Herbert Spencer.",
            "b": "Cesare Lombroso, Arthur de Gobineau e Herbert Spencer.",
            "c": "Herbert Spencer, Cesare Lombroso e Arthur de Gobineau.",
            "d": "Arthur de Gobineau, Herbert Spencer e Cesare Lombroso.",
            "e": "Cesare Lombroso, Herbert Spencer e Arthur de Gobineau."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Identificar o Autor 1: a tese poligenista pessimista e a aversão à miscigenação como fonte de degeneração de raças são a marca do diplomata Arthur de Gobineau em seu 'Ensaio sobre a Desigualdade das Raças Humanas' (1853-1855).",
            "Identificar o Autor 2: o conceito de 'criminoso nato' e a identificação de traços atávicos e cranianos é a essência da criminologia positivista de Cesare Lombroso em 'O Homem Delinquente' (1876).",
            "Identificar o Autor 3: a transposição da seleção biológica para a sociologia é o 'Darwinismo Social' formulado pelo filósofo britânico Herbert Spencer. A ordem correta é Gobineau, Lombroso e Spencer, atestando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "teatro-experimental-negro-dramaturgia-politica",
        "enunciado": "Avalie a importância histórica e cultural do Teatro Experimental do Negro (TEN), criado por Abdias do Nascimento em 1944. É correto afirmar que o TEN operou como:",
        "opts": {
            "a": "Uma escola de formação circense destinada unicamente a entreter diplomatas estrangeiros em reuniões ministeriais.",
            "b": "Um polo de formação artística, política e educacional que alfabetizou trabalhadores negros, formou atores e atrizes de prestígio nacional, encenou peças clássicas com protagonistas negros e promoveu congressos em defesa dos direitos civis.",
            "c": "Uma associação de proprietários rurais voltada para a comercialização direta de café sem intermediários portuários.",
            "d": "Um departamento clandestino de espionagem subordinado diretamente ao Estado Maior das Forças Armadas.",
            "e": "Uma agência de turismo focada na importação de cenários operísticos da Alemanha e da Áustria."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar as múltiplas dimensões do TEN: muito mais do que um grupo cênico, o TEN atuou como movimento social, pedagógico e político.",
            "Verificar as ações práticas desenvolvidas: ofereceu cursos noturnos de alfabetização para empregadas domésticas e operários no Rio de Janeiro, encenou 'O Imperador Jones' com Aguinaldo Camargo, revelou atrizes do porte de Ruth de Souza e organizou o 1º Congresso do Negro Brasileiro em 1950.",
            "Concluir que o TEN contestou o predomínio branco nos palcos e refundou a representação cênica e cidadã do negro no Brasil, confirmando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "colorismo-fenotipo-brasil-contemporaneo",
        "enunciado": "No debate sociológico contemporâneo sobre relações raciais no Brasil, o conceito de 'colorismo' (ou tonalismo) é utilizado para explicar:",
        "opts": {
            "a": "A preferência dos museus de arte moderna por pinturas expressionistas ricas em cores primárias.",
            "b": "A padronização das bandeiras dos estados da federação para fins de exibição em conferências climáticas.",
            "c": "A escala gradativa de privilégios e discriminações segundo a qual, dentro de um mesmo grupo racial negro, pessoas de pele mais clara desfrutam de maior aceitação social e acesso a espaços de poder em comparação com pessoas de pele retinta.",
            "d": "O uso de uniformes escolares de tonalidades distintas para separar alunos por faixa etária.",
            "e": "A obrigatoriedade de coloração artificial em alimentos industrializados destinados à exportação."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender a gênese e o significado do conceito de colorismo: cunhado inicialmente por autoras afro-americanas como Alice Walker e amplamente aprofundado na sociologia brasileira.",
            "Articular o colorismo com o preconceito de marca de Oracy Nogueira: no Brasil, a discriminação não é binária, mas opera numa régua fenotípica; pessoas negras de pele mais escura (retintas) são alvo mais frequente de violência policial, humilhação e barreiras no mercado de trabalho.",
            "Constatar que o colorismo denuncia as nuances da discriminação racial e evidencia a sobrevivência dos ideais de branqueamento na vida cotidiana, atestando a alternativa C."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "lei-10639-2003-diretrizes-curriculares",
        "enunciado": "A promulgação da Lei Federal nº 10.639, em 9 de janeiro de 2003, que alterou a Lei de Diretrizes e Bases da Educação Nacional (LDB), estabeleceu a obrigatoriedade do ensino de história e cultura afro-brasileira nas escolas públicas e particulares. Do ponto de vista historiográfico e pedagógico, essa determinação legal tem como objetivo primordial:",
        "opts": {
            "a": "Substituir todas as disciplinas científicas de física e química por aulas de dança folclórica regional.",
            "b": "Impedir que as escolas abordem quaisquer eventos da história da Europa ocidental e da Grécia clássica.",
            "c": "Exigir a conversão obrigatória de todos os professores da rede pública a religiões afro-brasileiras tradicionais.",
            "d": "Desconstruir a narrativa eurocêntrica dominante nos livros didáticos, reconhecendo os africanos e seus descendentes como sujeitos históricos ativos, produtores de conhecimento, filosofia, tecnologia e cultura.",
            "e": "Reduzir o tempo de permanência diária dos alunos em sala de aula nas escolas de tempo integral."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar o diagnóstico educacional antes da Lei 10.639/2003: os livros escolares costumavam retratar os povos africanos exclusivamente sob o prisma da submissão passiva e da escravidão, apagando suas civilizações, impérios e contribuições científicas.",
            "Compreender a virada curricular exigida pela lei: introduzir a história pré-colonial da África, a resistência quilombola, a luta pelos direitos civis e a riqueza cultural afro-brasileira como conteúdos transversais e formativos da identidade nacional.",
            "Concluir que a lei atua como ferramenta fundamental de reparação epistêmica e descolonização dos currículos escolares, validando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "sintese-analitica-eixo-memoria-identidade",
        "enunciado": "Considere o conjunto das transformações ocorridas na reflexão sobre as relações raciais no Brasil ao longo dos séculos XIX, XX e XXI:\\n\\nI. No século XIX, teorias pseudocientíficas (Spencer, Gobineau, Lombroso) justificavam o colonialismo e inspiravam a política de branqueamento e imigração subvencionada no Brasil.\\nII. Na década de 1930, a virada culturalista freyriana superou o determinismo biológico, mas a celebração da mestiçagem acabou alicerçando o mito da democracia racial e mascarando as desigualdades socioeconômicas estruturais.\\nIII. A partir da década de 1950, o Projeto UNESCO e a Escola Paulista (Florestan Fernandes, Oracy Nogueira) desmistificaram a harmonia racial, comprovando que a abolição foi inconclusa e manteve a população negra marginalizada.\\nIV. Intelectuais negros contemporâneos (Abdias do Nascimento, Lélia Gonzalez, Silvio Almeida) aprofundaram a denúncia do racismo institucional e estrutural, fundamentando a necessidade imperativa de ações afirmativas de reparação histórica.\\n\\nEstão corretas as afirmativas:",
        "opts": {
            "a": "I e III, apenas.",
            "b": "II e IV, apenas.",
            "c": "I, II e III, apenas.",
            "d": "II, III e IV, apenas.",
            "e": "I, II, III e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar os itens I e II: o item I descreve com rigor a influência do racismo científico na transição monarquia-república e a busca pelo clareamento demográfico; o item II traduz perfeitamente a contribuição e as contradições do pensamento freyriano e a emergência do mito.",
            "Avaliar os itens III e IV: o item III sintetiza a virada sociológica crítica desencadeada pelo Projeto UNESCO e pelas análises de Florestan Fernandes e Oracy Nogueira; o item IV resume o legado do pensamento negro crítico ao desvendar as estruturas institucionais do racismo e justificar políticas de cotas e equidade.",
            "Constatar que todas as afirmativas são historicamente exatas, conceituais e articuladas, confirmando a alternativa E como gabarito correto."
        ]
    })

    # ==========================================
    # VALIDAÇÃO DOS GABARITOS
    # ==========================================
    gab_counts = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0}
    for q in questions:
        gab_counts[q["gabarito"]] += 1
    
    print("Contagem de gabaritos:", gab_counts)
    assert len(questions) == 60, f"Esperado 60 questoes, obtido {len(questions)}"
    for k, v in gab_counts.items():
        assert v == 12, f"Gabarito {k} tem {v} ocorrencias, esperado 12"

    # ==========================================
    # MONTAGEM DO ARQUIVO MARKDOWN
    # ==========================================
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "As Doutrinas Raciais Pseudocientíficas no Brasil da Transição Monarquia-República: As Teses de Cesare Lombroso, Nina Rodrigues e a Escola de Medicina da Bahia; O Projeto Oficial de Branqueamento da População através do Incentivo à Imigração Europeia Subvencionada; A Elaboração e Disseminação do 'Mito da Democracia Racial': A Obra Casa-Grande & Senzala de Gilberto Freyre e a Ideia Harmônica e Conciliatória da Mestiçagem; A Desconstrução Sociológica do Mito: Os Estudos Críticos de Florestan Fernandes, Lélia Gonzalez e Abdias do Nascimento; A Consciência do Racismo Estrutural e Institucional no Brasil."
ebook_fonte: "em-his-c41-ideologias-branqueamento-mito-democracia-racial-brasil.md"
habilidades: "EM13CHS102, EM13CHS502, EM13CHS503, EM13CHS601"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Lista de Exercícios: As Ideologias de Branqueamento e o Mito da Democracia Racial no Brasil

## Nível Básico (Questões 1-20)
"""

    md_lines = [header]

    for q in questions:
        num = q["num"]
        hab = q["habilidade"]
        dif = q["dificuldade"]
        obj = q["objeto"]
        enun = q["enunciado"]
        opts = q["opts"]
        gab = q["gabarito"].upper()

        if num == 21:
            md_lines.append("\\n## Nível Intermediário (Questões 21-40)\\n")
        elif num == 41:
            md_lines.append("\\n## Nível Difícil (Questões 41-60)\\n")

        tag = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: {obj} -->"
        md_lines.append(tag)
        md_lines.append(f"**Questão {num}**\\n{enun}\\n")
        md_lines.append(f"a) {opts['a']}")
        md_lines.append(f"b) {opts['b']}")
        md_lines.append(f"c) {opts['c']}")
        md_lines.append(f"d) {opts['d']}")
        md_lines.append(f"e) {opts['e']}\\n")
        md_lines.append(f"**Gabarito:** {gab}\\n")

        if dif in ["basico", "intermediario"]:
            res = q["resolucao"]
            md_lines.append(f"**Resolução:**\\n{res}\\n")
        else:
            etapas = q["resolucao_etapas"]
            md_lines.append("**Resolução Detalhada:**")
            for idx, etapa in enumerate(etapas, start=1):
                md_lines.append(f"- **Etapa {idx}:** {etapa}")
            md_lines.append("")

    references = """## Referências

- ALMEIDA, Silvio. *Racismo Estrutural*. São Paulo: Pólen Livros, 2019.
- BROCOS, Modesto. *A Redenção de Cam*. 1895. Óleo sobre tela, 199 x 166 cm. Museu Nacional de Belas Artes, Rio de Janeiro.
- FERNANDES, Florestan. *A Integração do Negro na Sociedade de Classes*. São Paulo: Dominus Editora / Edusp, 1965.
- FREYRE, Gilberto. *Casa-Grande & Senzala: Formação da família brasileira sob o regime da economia patriarcal*. Rio de Janeiro: Maia & Schmidt, 1933.
- GONZALEZ, Lélia. *Por um Feminismo Afro-Latino-Americano*. Rio de Janeiro: Zahar, 2020.
- LACERDA, João Batista de. *Sur les métis au Brésil*. In: Premier Congrès Universel des Races. Londres: Imprimerie Devouge, 1911.
- NASCIMENTO, Abdias do. *O Genocídio do Negro Brasileiro: Processo de um Racismo Mascarado*. Rio de Janeiro: Paz e Terra, 1978.
- NOGUEIRA, Oracy. *Preconceito Racial de Marca e Preconceito Racial de Origem: Sugestão de um quadro de referência para a interpretação do material sobre relações raciais no Brasil*. Anais do XXXI Congresso Internacional de Americanistas. São Paulo: Editora Anhembi, 1955.
- RODRIGUES, Raimundo Nina. *Os Africanos no Brasil*. São Paulo: Companhia Editora Nacional, 1932.
- SCHWARCZ, Lilia Moritz. *O Espetáculo das Raças: Cientistas, instituições e questão racial no Brasil (1870-1930)*. São Paulo: Companhia das Letras, 1993.
- SKIDMORE, Thomas E. *Preto no Branco: Raça e nacionalidade no pensamento brasileiro (1870-1930)*. Rio de Janeiro: Paz e Terra, 1976.
"""
    md_lines.append(references)

    content = "\\n".join(md_lines)

    draft_path = "temp_draft_c41.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Rascunho {draft_path} gerado com sucesso!")

if __name__ == "__main__":
    generate_exercises()
''')

if __name__ == "__main__":
    create_c41_script()
    print("Script build_his_em_c41.py criado com sucesso!")

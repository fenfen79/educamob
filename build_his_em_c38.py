# -*- coding: utf-8 -*-
"""
Gerador de 60 Exercícios - História EM - Capítulo 38
Objeto de Conhecimento: As Áfricas Pré-Coloniais: Kush, Axum, Mali, Songai, Congo e as Cidades Iorubás
"""

def build_content():
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "Desconstrução dos Estereótipos Coloniais sobre o Continente Africano: O Berço da Humanidade e sua Riqueza Civilizatória; O Reino de Kush (Méroe e a Tradição dos Faraós Negros); O Reino Cristão de Axum na Etiópia e suas Conexões no Mar Vermelho; As Grandes Civilizações do Sahel: O Império de Gana e as Rotas Transaarianas do Ouro e Sal; O Império do Mali: A Liderança de Mansa Musa e o Reconhecimento Mundial de Tombuctu como Polo Universitário e Intelectual; O Império Songai; As Tradições Urbanas das Cidades-Estados Iorubás (Ife e Benim) e a Excelência da Arte da Fundição em Bronze; O Reino do Congo e sua Organização Política e Familiar Pré-Conquista (Lei 10.639/03)."
ebook_fonte: "em-his-c38-africas-pre-coloniais-reinos-imperios-ancestrais.md"
habilidades: "EM13CHS101, EM13CHS102, EM13CHS201, EM13CHS601"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios: As Áfricas Pré-Coloniais (Kush, Axum, Mali, Songai, Congo e Cidades Iorubás)

## Nível Básico (Questões 1-20)
"""

    questions = []

    # -------------------------------------------------------------
    # BÁSICO (1 a 20) - gabaritos ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q1 -> A
    questions.append({
        "num": 1,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "desconstrucao-estereotipos-coloniais-africa",
        "enunciado": "A Lei Federal nº 10.639/2003 e as diretrizes curriculares nacionais tornaram obrigatório o estudo da História da África com o objetivo fundamental de:",
        "opts": {
            "a": "Desconstruir a visão colonialista e eurocêntrica que retratava o continente africano como homogêneo e sem história, reconhecendo sua rica pluralidade civilizatória e intelectual.",
            "b": "Comprovar que as sociedades africanas foram criadas exclusivamente após a chegada de marinheiros portugueses no século XV.",
            "c": "Restringir o estudo da África à descrição dos navios negreiros sem analisar os reinos anteriores à invasão colonial.",
            "d": "Excluir o estudo dos impérios asiáticos e europeus dos livros didáticos do Ensino Médio.",
            "e": "Afirmar que a África permaneceu desabitada até as migrações de povos semitas vindos da Mesopotâmia."
        },
        "gabarito": "a",
        "resolucao": "A Lei 10.639/2003 busca romper com séculos de preconceito eurocêntrico que ignoravam a densidade histórica e a diversidade das civilizações africanas antes do tráfico atlântico e da colonização europeia."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "reino-de-kush-faraos-negros",
        "enunciado": "O Reino de Kush, florescente na região da Núbia (atual Sudão), destacou-se na história da Antiguidade por:",
        "opts": {
            "a": "Ser um grupo nômade de pastores que desconhecia construções em pedra e ritos funerários.",
            "b": "Conquistar e governar o Egito unificado durante a 25ª dinastia, conhecida historicamente como a dinastia dos faraós negros.",
            "c": "Construir fortalezas de madeira na foz do rio Danúbio para conter invasões germânicas.",
            "d": "Depender exclusivamente de importações de farinha de trigo de cidades gregas do mar Egeu.",
            "e": "Recusar a edificação de pirâmides em suas necrópoles reais em El-Kurru e Nuri."
        },
        "gabarito": "b",
        "resolucao": "No século VIII a.C., soberanos kushitas (como Piye, Shabaka e Taharqa) governaram o Egito como a 25ª dinastia, revitalizando a cultura tebana e erguendo mais de duas centenas de pirâmides na Núbia."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS201",
        "dificuldade": "basico",
        "objeto": "meroe-capital-siderurgica-ferro",
        "enunciado": "A transferência da capital kushita para a cidade de Méroe, por volta do século VI a.C., consagrou a Núbia como um dos principais centros do mundo antigo na:",
        "opts": {
            "a": "Fabricação artesanal de seda e porcelana exportadas para a corte imperial chinesa.",
            "b": "Construção de aquedutos de chumbo semelhantes aos modelos das províncias itálicas romanas.",
            "c": "Metalurgia e fundição em larga escala de ferro, produzindo armas e ferramentas que abasteciam rotas africanas.",
            "d": "Impressão de livros didáticos em prensas mecânicas com tipos móveis de bronze fundido.",
            "e": "Extração intensiva de petróleo refinado em poços artesianos no deserto da Líbia."
        },
        "gabarito": "c",
        "resolucao": "Méroe tornou-se uma metrópole siderúrgica pioneira na fundição do ferro, com dezenas de fornos de alta temperatura cujos resíduos de escória atestam intensa produção industrial de metal."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "kandakes-candaces-reino-kush",
        "enunciado": "No Reino de Kush, a liderança política e militar feminina destacou-se através das *candaces* (*kandakes*), que eram:",
        "opts": {
            "a": "Escravas estrangeiras proibidas de falar em público durante assembleias da corte real.",
            "b": "Sacerdotisas dedicadas exclusivamente à preservação de múmias em pirâmides do deserto.",
            "c": "Comerciantes ambulantes encarregadas de comprar especiarias nos portos do mar Báltico.",
            "d": "Rainhas-mães e soberanas coroadas que exerciam poder efetivo, comandavam exércitos e governavam o Estado kushita.",
            "e": "Soldados mercenárias contratadas pelas legiões de Júlio César para lutar na Gália."
        },
        "gabarito": "d",
        "resolucao": "As candaces eram soberanas coroadas e rainhas-mães que exerciam autoridade política, religiosa e militar, como a célebre rainha Amanirenas, que comandou exércitos e conteve investidas do Império Romano."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "reino-de-axum-etiopia-comercio",
        "enunciado": "O Reino de Axum, situado no planalto da atual Etiópia e conectado ao Mar Vermelho, caracterizou-se na Antiguidade Tardia como:",
        "opts": {
            "a": "Um território isolado e sem qualquer contato comercial com outros povos do planeta.",
            "b": "Uma província tributária submetida militarmente aos imperadores da dinastia Han na China.",
            "c": "Uma confederação pirata dedicada a pilhar caravelas portuguesas no oceano Atlântico.",
            "d": "Uma comunidade de caçadores nômades que desconhecia o uso de moeda e da escrita.",
            "e": "Um próspero empório mercantil internacional que cunhava moedas próprias de ouro e conectava o Mediterrâneo, a Arábia e a Índia."
        },
        "gabarito": "e",
        "resolucao": "Axum foi uma das grandes potências mercantis do mundo antigo, controlando o comércio no Mar Vermelho pelo porto de Adúlis, cunhando moedas próprias em ouro e prata e dialogando com Roma, Arábia e Índia."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "axum-cristianismo-precoce",
        "enunciado": "A adoção oficial do Cristianismo pelo rei Ezana de Axum, por volta de 330 d.C., evidencia que:",
        "opts": {
            "a": "O Cristianismo estabeleceu raízes profundas e autônomas no continente africano séculos antes de ser adotado na maior parte da Europa Ocidental e do Norte.",
            "b": "A religião cristã foi imposta na Etiópia unicamente pelas expedições coloniais britânicas no século XIX.",
            "c": "Os reis axumitas foram forçados a abandonar sua escrita tradicional e adotar o idioma castelhano.",
            "d": "A Igreja de Axum subordinou-se imediatamente às determinações doutrinárias do rei Henrique VIII da Inglaterra.",
            "e": "As populações etíopes foram obrigadas a destruir todos os seus monumentos de granito e palácios de pedra."
        },
        "gabarito": "a",
        "resolucao": "A conversão do Reino de Axum no século IV d.C. consolidou a Igreja Ortodoxa Etíope muito antes de diversos reinos europeus se tornarem cristãos, preservando ritos e escrituras próprias em língua ge'ez."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS201",
        "dificuldade": "basico",
        "objeto": "imperio-de-gana-ouro-sal",
        "enunciado": "O Império de Gana, conhecido pelos cronistas árabes medievais como a 'Terra do Ouro', construiu seu poder econômico a partir do:",
        "opts": {
            "a": "Monopólio absoluto do comércio marítimo de bacalhau e azeite no litoral do oceano Pacífico.",
            "b": "Controle estratégico das rotas comerciais transaarianas, cobrando tributos sobre o intercâmbio de ouro e sal-gema.",
            "c": "Cultivo de café arábica e cana-de-açúcar em grandes fazendas de monocultura escravista moderna.",
            "d": "Empréstimo de barras de cobre a juros concedido a imperadores do Sacro Império Romano Germânico.",
            "e": "Controle das frotas de submarinos mercantis que cruzavam o mar Vermelho em direção a Bizâncio."
        },
        "gabarito": "b",
        "resolucao": "Gana controlava as passagens obrigatórias do Saara: taxava as caravanas que trocavam o sal do norte pelas ricas jazidas de ouro do sul (Bambuk), acumulando fabuloso tesouro que impressionou cronistas árabes."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "imperio-do-mali-sundiata-keita",
        "enunciado": "A fundação do Império do Mali no século XIII esteve associada à liderança de Sundiata Keita, que unificou os povos mandingas e consagrou a Carta de Kurukan Fuga, considerada por historiadores como:",
        "opts": {
            "a": "Um tratado diplomático de rendição incondicional perante tropas de cavalaria espanhola.",
            "b": "Uma ordem de expulsão de todos os estudantes e bibliotecas da cidade sagrada de Djenné.",
            "c": "Uma das mais antigas declarações orais de direitos humanos, organização comunitária e regras de convivência social e jurídica.",
            "d": "Um manual mercantilista sobre cobrança de juros bancários na bacia do rio Danúbio.",
            "e": "Um decreto religioso que proibia o cultivo agrícola e a fiação de algodão nas savanas do Sahel."
        },
        "gabarito": "c",
        "resolucao": "A Carta de Kurukan Fuga (c. 1236), proclamada na fundação do Império do Mali por Sundiata Keita, estabelecia normas de paz, direitos de clãs, respeito a mulheres e proteção mútua, sendo um marco ético africano."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS201",
        "dificuldade": "basico",
        "objeto": "peregrinacao-mansa-musa-1324",
        "enunciado": "A célebre peregrinação do imperador Mansa Musa, do Império do Mali, à cidade sagrada de Meca em 1324, provocou forte impacto internacional porque:",
        "opts": {
            "a": "Provocou a falência de todas as feiras comerciais italianas que se recusaram a receber camelos.",
            "b": "Resultou na assinatura de um tratado militar que incorporou o território do Egito ao Império do Mali.",
            "c": "Ocorreu em total sigilo, sem que nenhum cronista contemporâneo tomasse conhecimento de sua passagem.",
            "d": "Sua comitiva distribuiu e gastou tanto ouro puro no Cairo que provocou inflação e desvalorizou o preço do metal por mais de uma década.",
            "e": "Mansa Musa decidiu doar todo o território do Mali a mercadores genoveses e venezianos."
        },
        "gabarito": "d",
        "resolucao": "A comitiva de Mansa Musa atravessou o Saara carregando toneladas de ouro maciço; os gastos e doações suntuosas no Cairo foram tão grandiosos que desvalorizaram o ouro em relação à prata por mais de dez anos."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "tombuctu-universidade-sankore-mali",
        "enunciado": "A cidade de Tombuctu, integrada ao Império do Mali e posteriormente ao Império Songai, notabilizou-se no mundo islâmico e internacional como:",
        "opts": {
            "a": "Um porto marítimo de pesca baleeira situado nas encostas rochosas do cabo da Boa Esperança.",
            "b": "Uma base militar fortificada de arqueiros normandos contratados por reis africanos.",
            "c": "O único local da África onde era expressamente proibido o uso de qualquer suporte de escrita.",
            "d": "Um centro industrial siderúrgico voltado unicamente para a montagem de motores a vapor.",
            "e": "Um eminente polo universitário e editorial com a Universidade de Sankoré, reunindo milhares de manuscritos sobre teologia, astronomia, medicina e matemática."
        },
        "gabarito": "e",
        "resolucao": "Tombuctu tornou-se um brilhante centro acadêmico e intelectual do mundo islâmico; a Universidade de Sankoré e suas mesquitas abrigavam dezenas de milhares de estudantes e centenas de milhares de manuscritos científicos."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "imperio-songai-administracao-gao",
        "enunciado": "O Império Songai, que sucedeu o Mali na liderança política do Sahel sob governantes como Sonni Ali e Ásquia Muhammad, destacou-se pela:",
        "opts": {
            "a": "Administração centralizada com ministérios especializados, juízes togados (*cades*) e um exército permanente profissional.",
            "b": "Fragmentação completa em tribos nômades que desconheciam qualquer autoridade central e recusavam o uso de cidades.",
            "c": "Adoção imediata da língua portuguesa como idioma oficial em todos os documentos cartoriais de Gao.",
            "d": "Proibição da navegação fluvial no rio Níger para evitar a chegada de comerciantes vizinhos.",
            "e": "Destruição voluntária de todas as bibliotecas e mesquitas de Tombuctu para evitar o avanço da escrita."
        },
        "gabarito": "a",
        "resolucao": "Songai desenvolveu uma sólida burocracia estatal com sede em Gao: ministérios especializados (Finanças, Exército, Navegação Fluvial no Níger), sistema judiciário com cades e exército profissional regular."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "cidades-estados-iorubas-ile-ife",
        "enunciado": "Na cosmologia das cidades-estados iorubás (no Golfo da Guiné), a cidade sagrada de Ilê-Ifé ocupava um lugar de primazia espiritual por ser considerada:",
        "opts": {
            "a": "Um forte militar construído por generais romanos durante expedições no deserto do Saara.",
            "b": "O berço sagrado de toda a humanidade, local onde os orixás desceram à Terra e sede do soberano Oni.",
            "c": "O principal centro produtor de farinha de trigo e uvas para a fabricação de vinhos europeus.",
            "d": "A capital administrativa de uma república parlamentar governada por senadores leigos.",
            "e": "Um presídio de segurança máxima onde prisioneiros de guerra eram forçados a remar galés."
        },
        "gabarito": "b",
        "resolucao": "Para a tradição iorubá, Ilê-Ifé é o centro espiritual de criação do mundo e da humanidade, conferindo ao seu soberano religioso (o Oni de Ifé) imenso prestígio moral entre todas as cidades-estados irmãs."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "bronzes-de-benim-cera-perdida",
        "enunciado": "As esculturas em bronze e latão produzidas pelos artistas do Reino de Benim entre os séculos XIII e XVI impressionaram o mundo pela sua maestria técnica alcançada através:",
        "opts": {
            "a": "Do entalhe superficial de blocos maciços de granito com martelos de borracha flexível.",
            "b": "Da modelagem de pó de gesso umedecido seco ao sol sem aplicação de calor.",
            "c": "Do sofisticado método de fundição em cera perdida, permitindo esculturas ocas de extraordinário realismo anatômico e expressividade.",
            "d": "Do corte de placas finas de estanho com tesouras industriais elétricas importadas da Alemanha.",
            "e": "Da pintura em aquarela aplicada sobre tecidos de linho estendidos em molduras de madeira."
        },
        "gabarito": "c",
        "resolucao": "Os mestres fundidores de Benim e Ifé dominavam com perfeição a fundição em cera perdida, criando cabeças reais e relevos parietais em bronze e latão cujo realismo rivalizava com a escultura do Renascimento europeu."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "muralhas-da-cidade-de-benim",
        "enunciado": "As muralhas e fossos defensivos que circundavam a cidade de Benim na época pré-colonial constituíam:",
        "opts": {
            "a": "Fortificações provisórias feitas com galhos secos de arbustos que duravam poucos meses.",
            "b": "Muros de concreto armado levantados sob supervisão de engenheiros militares norte-americanos.",
            "c": "Cercas de ferro fundido encomendadas em fundições siderúrgicas de Londres.",
            "d": "Uma colossal obra de engenharia de terraplenagem com milhares de quilômetros de diques e fossos para proteção urbana.",
            "e": "Canaletas de irrigação destinadas unicamente ao cultivo de arroz em terraços andinos."
        },
        "gabarito": "d",
        "resolucao": "As muralhas de terra batida e fossos da cidade de Benim somavam mais de dezesseis mil quilômetros lineares de defesas combinadas, constituindo uma das maiores obras de movimentação de terra do planeta pré-industrial."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "reino-do-congo-capital-mbanza-kongo",
        "enunciado": "O Reino do Congo, articulado ao longo da bacia do rio Zaire/Congo a partir do século XIV, possuía sua capital administrativa na cidade de:",
        "opts": {
            "a": "Tombuctu, célebre pela universidade de Sankoré e pela mesquita de adobe.",
            "b": "Gao, situada às margens do rio Níger no deserto ocidental.",
            "c": "Koumbi Saleh, famosa pela divisão entre bairro muçulmano e palácio animista.",
            "d": "Adúlis, porto marítimo do mar Vermelho voltado para o comércio com a Índia.",
            "e": "Mbanza Kongo, centro político onde residia o imperador coroado Manikongo."
        },
        "gabarito": "e",
        "resolucao": "Mbanza Kongo era a capital metropolitana do Reino do Congo, sede do Manikongo e centro de uma monarquia eletiva articulada a províncias administradas por governadores provinciais."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS201",
        "dificuldade": "basico",
        "objeto": "moeda-nzimbu-reino-congo",
        "enunciado": "No Reino do Congo pré-colonial, as transações econômicas utilizavam como moeda oficial o *nzimbu*, que consistia em:",
        "opts": {
            "a": "Pequenas conchas marinhas raras colhidas sob rigoroso monopólio real nas praias da Ilha de Luanda.",
            "b": "Notas promissórias de papel assinadas por corretores de câmbio holandeses.",
            "c": "Pepitas de ouro nativo carimbadas com o selo do Banco Central da Inglaterra.",
            "d": "Lingotes de ferro maciço pesando dez quilos cada um para compra de alimentos leves.",
            "e": "Moedas de prata cunhadas com os rostos de imperadores romanos da dinastia júlio-claudiana."
        },
        "gabarito": "a",
        "resolucao": "O nzimbu era a moeda fiduciária oficial do Congo: conchas marinhas colhidas na Ilha de Luanda com controle estatal de estoque, garantindo padrão de valor e estabilidade de compra no comércio interno."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "contato-congo-portugueses-1482",
        "enunciado": "Quando o navegador português Diogo Cão chegou à foz do rio Congo em 1482, o contato inicial entre Portugal e o Reino do Congo caracterizou-se por:",
        "opts": {
            "a": "Uma guerra imediata de extermínio mútuo que dizimou a totalidade dos marinheiros europeus.",
            "b": "Relações diplomáticas formais de igual para igual, que incluíram a conversão voluntária de reis congoleses ao Catolicismo e envio de embaixadores a Roma e Lisboa.",
            "c": "A anexação militar imediata do Congo como capitania hereditária subordinada ao governador de Salvador.",
            "d": "A fuga em massa de toda a população congolesa para as savanas da África do Sul.",
            "e": "A recusa absoluta dos portugueses em negociar mercadorias com povos de pele escura."
        },
        "gabarito": "b",
        "resolucao": "Inicialmente, as relações foram diplomáticas e de respeito formal: governantes congoleses como Nzinga a Nkuwu e Mvemba a Nzinga (D. Afonso I) adotaram a fé católica, enviaram nobres para estudar em Portugal e mantiveram embaixadas em Lisboa e no Vaticano."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS201",
        "dificuldade": "basico",
        "objeto": "trafico-escravizados-destabilizacao-congo",
        "enunciado": "A estabilidade e a integridade política do Reino do Congo foram irremediavelmente desestruturadas ao longo do século XVI devido:",
        "opts": {
            "a": "À concorrência desleal provocada pelo contrabando de tecidos de lã produzidos na Escócia.",
            "b": "À recusa de camponeses congoleses em consumir produtos cultivados nas margens do rio Níger.",
            "c": "À demanda insaciável de traficantes portugueses pelo fornecimento massivo de cativos escravizados para São Tomé e o Brasil, provocando guerras civis e desagregação social.",
            "d": "A um colapso financeiro mundial originado na bolsa de valores de Wall Street em Nova York.",
            "e": "À proibição do tráfico de escravizados decretada pelo governo imperial português em 1500."
        },
        "gabarito": "c",
        "resolucao": "A ganância dos traficantes portugueses por mão de obra escravizada para as plantações de açúcar de São Tomé e do Brasil alimentou conflitos entre facções nobiliárquicas congolesas, desestruturando clãs familiares e conduzindo o reino a guerras civis destrutivas."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "atlas-catalao-1375-mansa-musa",
        "enunciado": "O famoso mapa medieval conhecido como Atlas Catalão de 1375 retratou o continente africano destacando uma imponente figura negra entronizada, usando coroa dourada e segurando um globo de ouro maciço. Essa figura correspondia a:",
        "opts": {
            "a": "Um faraó mítico da 4ª dinastia egípcia criador das pirâmides de Gizé.",
            "b": "Um chefe tribal imaginário criado pela literatura de cavalaria espanhola.",
            "c": "Um mercador genovês que naufragou na costa ocidental da Namíbia.",
            "d": "Mansa Musa, imperador do Mali, cuja imensa riqueza em ouro havia impressionado o mundo europeu e mediterrâneo.",
            "e": "Um guerreiro zulu que liderou exércitos contra tropas coloniais inglesas na África do Sul."
        },
        "gabarito": "d",
        "resolucao": "O Atlas Catalão desenhado por Abraão Cresques retratou Mansa Musa com coroa real e globo de ouro, reconhecendo publicamente o governante do Mali como um dos soberanos mais ricos e poderosos do planeta."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "superacao-tese-hegel-africa",
        "enunciado": "A afirmação do filósofo alemão G. W. F. Hegel no século XIX de que a África 'não é uma parte do mundo histórico' revela:",
        "opts": {
            "a": "Um diagnóstico neutro e irrefutável confirmado por modernas pesquisas arqueológicas.",
            "b": "O compromisso da filosofia idealista alemã com a valorização de todas as línguas africanas.",
            "c": "A prova definitiva de que a escrita alfabética nunca foi utilizada em nenhuma região africana.",
            "d": "A opinião pessoal de povos originários que recusavam o contato com estudiosos europeus.",
            "e": "O preconceito eurocêntrico que justificou ideologicamente o colonialismo moderno ao apagar intencionalmente as grandiosas civilizações e tradições históricas africanas."
        },
        "gabarito": "e",
        "resolucao": "A tese hegeliana expressa o racismo científico e a ideologia colonialista europeia do século XIX, que negava historicidade e racionalidade aos povos negros para justificar a dominação, a espoliação e a partilha colonial da África."
    })

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (21 a 40) - gabaritos ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q21 -> A
    questions.append({
        "num": 21,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "25-dinastia-kush-egito-restauracao",
        "enunciado": "Ao conquistarem o Egito no século VIII a.C. e inaugurarem a 25ª dinastia, os governantes do Reino de Kush (como Piye e Taharqa) adotaram uma política cultural caracterizada por:",
        "opts": {
            "a": "Apresentar-se como legítimos restauradores das tradições religiosas e faraônicas clássicas, reformando templos em Tebas e unindo a iconografia kushita e egípcia.",
            "b": "Destruir sistematicamente todas as pirâmides e estátuas de deuses egípcios para impor o culto monoteísta do ferro.",
            "c": "Proibir o uso da língua falada na Núbia e adotar o idioma aramaico em todas as transações da corte.",
            "d": "Submeter a corte egípcia às ordens militares diretas do Senado da República Romana em Roma.",
            "e": "Desviar o curso do rio Nilo para transformar a região do delta em um deserto inabitável."
        },
        "gabarito": "a",
        "resolucao": "Longe de atuarem como bárbaros invasores, os faraós negros de Kush viam-se como zeladores da tradição de Amon e dos costumes faraônicos ancestrais, restaurando monumentos e governando como legítimos reis do Alto e Baixo Egito."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "amanirenas-resistencia-kush-roma",
        "enunciado": "O confronto militar entre o Reino de Kush e o Império Romano no século I a.C. notabilizou-se pela atuação da candace Amanirenas, cujo desfecho resultou:",
        "opts": {
            "a": "Na anexação definitiva de Méroe como província senatorial submetida a tributos em ouro para Augusto.",
            "b": "Em uma feroz resistência núbia que forçou Roma a assinar um tratado de paz isentando Kush de tributos e fixando fronteiras seguras.",
            "c": "Na conversão imediata de todas as tropas romanas à religião tradicional da deusa leão Apedemak.",
            "d": "Na destruição total das pirâmides de Méroe e fuga da corte núbia para o planalto da Etiópia.",
            "e": "Na assinatura de um pacto secreto de ataque conjunto contra frotas de caravelas no Atlântico Sul."
        },
        "gabarito": "b",
        "resolucao": "Sob o comando da rainha Amanirenas, os kushitas atacaram guarnições romanas no sul do Egito. O conflito terminou em um tratado de paz vantajoso com o imperador Augusto (em Samos, 21 a.C.), isentando Méroe de tributos e assegurando sua independência."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "escrita-meroítica-autonomia-cultural",
        "enunciado": "A criação da escrita meroítica pelo Reino de Kush a partir do século III a.C. possui grande relevância historiográfica porque:",
        "opts": {
            "a": "Provou que os povos núbios dependiam da assistência de escribas gregos para redigir suas leis.",
            "b": "Era composta exclusivamente por ideogramas chineses importados através de rotas do deserto.",
            "c": "Demonstrou a emancipação e autonomia cultural de Méroe em relação à escrita hieroglífica tradicional do Egito.",
            "d": "Inviabilizou o comércio de ferro ao substituir registros orais por um código secreto indecifrável.",
            "e": "Foi desenhada unicamente em folhas de papel celulósico industrializado importadas de Alexandria."
        },
        "gabarito": "c",
        "resolucao": "Ao abandonar o sistema hieroglífico egípcio e estruturar um alfabeto próprio de 23 sinais (com versões hieroglífica e cursiva), Kush consolidou sua independência intelectual e linguística em relação ao vizinho do norte."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS201",
        "dificuldade": "intermediario",
        "objeto": "axum-obeliscos-arquitetura-monolitica",
        "enunciado": "As estelas e obeliscos monolíticos erguidos pelos governantes de Axum na Etiópia pré-colonial destacam-se na história da arquitetura mundial por:",
        "opts": {
            "a": "Serem montados com pequenos tijolos de barro cozido amarrados com cordas de palha de bananeira.",
            "b": "Representarem deuses zoomórficos esculpidos em madeira oca de reflorestamento rápido.",
            "c": "Terem sido encomendados e esculpidos por arquitetos de catedrais góticas da França medieval.",
            "d": "Constituírem gigantescos blocos únicos de granito cinzelados de até trinta e três metros de altura para marcar túmulos e vitórias geopolíticas.",
            "e": "Serem instalados no fundo de lagoas para servirem de âncora a navios de guerra de madeira."
        },
        "gabarito": "d",
        "resolucao": "Os obeliscos de Axum foram esculpidos em blocos monolíticos de granito (como a grande estela de mais de 500 toneladas e 33 metros), com entalhes simulando edifícios de múltiplos andares, representando espantosa perícia de cantaria e engenharia."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS201",
        "dificuldade": "intermediario",
        "objeto": "sahel-economia-simbiotica-ouro-sal",
        "enunciado": "O comércio transaariano que sustentou impérios como Gana e Mali apoiava-se em uma interdependência ecológica entre o norte desértico e as savanas do sul. Nessa rota, o sal era uma mercadoria estratégica porque:",
        "opts": {
            "a": "Era utilizado exclusivamente para decoração de templos budistas nas cidades do vale do Nilo.",
            "b": "Substituía a farinha de trigo na produção de massas alimentícias consumidas pela corte imperial.",
            "c": "Servia como veneno para repelir manadas de leões e elefantes das lavouras de mandioca.",
            "d": "Possuía valor insignificante e era doado gratuitamente a mercadores que comprassem cavalos de raça.",
            "e": "Era indispensável para a conservação biológica de carnes e peixes e para a reposição de sódio no organismo humano em climas tropicais áridos."
        },
        "gabarito": "e",
        "resolucao": "O sal das minas do Saara (Taghaza) era tão precioso quanto o ouro: em zonas quentes e tropicais sem refrigeração, o sal é vital para preservar alimentos e manter o equilíbrio hidroeletrolítico dos seres humanos e rebanhos."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "koumbi-saleh-cidade-dual-gana",
        "enunciado": "A capital do Império de Gana, Koumbi Saleh, possuía uma organização urbana singular composta por duas cidades gêmeas separadas por cerca de dez quilômetros. Essa estrutura espacial refletia:",
        "opts": {
            "a": "A coexistência pacífica entre um setor muçulmano cosmopolita ocupado por mercadores e juristas e um setor real animista onde residia o rei e sua corte tradicional soninquê.",
            "b": "A segregação racial imposta por conquistadores vikings contra camponeses negros locais.",
            "c": "A separação compulsória entre cidadãos nobres que falavam latim e escravos que falavam espanhol.",
            "d": "Uma divisão médica temporária provocada por uma quarentena de febre amarela trazida por camelos.",
            "e": "A exigência de que todas as mulheres vivessem em uma cidade fortificada e os homens em outra desprotegida."
        },
        "gabarito": "a",
        "resolucao": "Koumbi Saleh era uma cidade dual: uma ala abrigava comerciantes árabes e muçulmanos com suas mesquitas e mercados; a outra ala era a cidade real protegida por muralhas e bosques sagrados onde o monarca mantinha suas tradições religiosas animistas."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "grios-tradicao-oral-sahel",
        "enunciado": "No Império do Mali e em outras sociedades da África Ocidental, a preservação da história, dos feitos guerreiros e das leis fundamentava-se na figura dos *griôs* (*djélis*), que desempenhavam a função de:",
        "opts": {
            "a": "Coletores de impostos alfandegários encarregados de queimar qualquer livro ou manuscrito em língua árabe.",
            "b": "Mestres da palavra e guardiões da memória oral, conselheiros de reis e cantores responsáveis por transmitir genealogias e tradições de geração em geração.",
            "c": "Soldados de infantaria leve que combatiam sem escudo para garantir a mobilidade nas dunas.",
            "d": "Espiões estrangeiros contratados por monarquias católicas para desestabilizar o comércio do ouro.",
            "e": "Artesãos especializados exclusivamente na pintura a óleo de retratos de príncipes imperiais."
        },
        "gabarito": "b",
        "resolucao": "Os griôs (ou jalis) eram bibliotecas vivas: detentores de apurado rigor oratório, conheciam a história de dinastias, leis e batalhas, educando governantes e garantindo a continuidade da memória e da identidade coletiva."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS201",
        "dificuldade": "intermediario",
        "objeto": "arquitetura-adobe-djingareyber-tombuctu",
        "enunciado": "A Grande Mesquita de Djingareyber, erguida em Tombuctu durante o reinado de Mansa Musa pelo arquiteto Abu Ishaq al-Sahili, é um dos mais notáveis exemplares da arquitetura sudano-saheliana, destacando-se pelo uso de:",
        "opts": {
            "a": "Grandes lajes de concreto protendido e vidraças espelhadas com isolamento termoacústico.",
            "b": "Colunas de mármore de Carrara importadas de navios que atracavam no porto de Gao.",
            "c": "Tijolos de terra crua (adobe), argamassa de barro orgânico e vigas salientes de madeira de palmeira (*toron*), perfeitamente adaptados ao clima árido.",
            "d": "Arcos góticos de pedra calcária branca com vitrais coloridos reproduzindo cenas bíblicas.",
            "e": "Estruturas desmontáveis de ferro fundido montadas por companhias ferroviárias inglesas."
        },
        "gabarito": "c",
        "resolucao": "A arquitetura monumental de Tombuctu e Djenné baseia-se na maestria da terra crua (adobe) e vigas de madeira (toron), que equilibram a temperatura interna contra o calor escaldante do Saara e facilitam a restauração anual coletiva com reboco fresco."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "asquia-muhammad-reformas-songai",
        "enunciado": "Sob o governo de Ásquia Muhammad (1493–1528), o Império Songai consolidou uma reforma administrativa de grande envergadura no Sahel, caracterizada por:",
        "opts": {
            "a": "Abolição de qualquer tribunal de justiça e substituição de leis por duelos de espada entre mercadores.",
            "b": "Entrega de todo o comércio transaariano a mercadores espanhóis em troca de frotas de caravelas.",
            "c": "Proibição da presença de sábios e teólogos muçulmanos nas cidades de Tombuctu e Djenné.",
            "d": "Padronização de pesos e medidas no comércio, ampliação dos incentivos às escolas corânicas e criação de um corpo burocrático e militar profissional.",
            "e": "Fechamento de todos os poços artesianos do deserto para impedir a chegada de caravanas nômades."
        },
        "gabarito": "d",
        "resolucao": "Ásquia Muhammad impulsionou o auge de Songai: padronizou balanças e medidas nas rotas mercantis, financiou a Universidade de Sankoré, fortaleceu os juízes (cades) e estabeleceu ministérios imperiais centralizados."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "queda-do-imperio-songai-1591",
        "enunciado": "A queda do Império Songai no final do século XVI (Batalha de Tondibi em 1591) foi precipitada principalmente pela:",
        "opts": {
            "a": "Erupção de vulcões submarinos que inundaram as cidades do Sahel com águas do oceano Índico.",
            "b": "Invasão de esquadras navais britânicas que navegaram pelo leito seco do deserto do Saara.",
            "c": "Epidemia de cólera que matou todos os camelos e cavalos da África Ocidental em um único mês.",
            "d": "Decisão espontânea da nobreza imperial de emigrar para as colônias portuguesas do Brasil.",
            "e": "Invasão militar de forças do Sultanato de Marrocos munidas de armas de fogo (arcabuzes e canhões), contra as quais os guerreiros de Songai não puderam resistir com lanças e arcos."
        },
        "gabarito": "e",
        "resolucao": "Em 1591, tropas mercenárias e marroquinas cruzaram o Saara portando armas de fogo portáteis (arcabuzes). Na batalha de Tondibi, o poder de fogo marroquino derrotou a cavalaria de Songai, encerrando o último dos grandes impérios do Sahel."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "cosmologia-ioruba-orixas-ife",
        "enunciado": "Na cosmovisão iorubá, o panteão de divindades (*orixás*) está profundamente associado às forças da natureza, aos elementos cósmicos e a ancestrais divinizados. O culto aos orixás fundamentava a vida social através de:",
        "opts": {
            "a": "Rituais de equilíbrio ecológico, celebrações de linhagens familiares e festivais cívico-religiosos que reforçavam os laços de solidariedade comunitária nas cidades-estados.",
            "b": "Imposição de dogmas escritos que proibiam qualquer manifestação musical ou toque de tambores nas praças.",
            "c": "Condenação perpétua da metalurgia e da agricultura, consideradas práticas pecaminosas pelo orixá Ogum.",
            "d": "Execução compulsória de artesãos que tentassem esculpir imagens divinas em bronze ou madeira.",
            "e": "Exigência de que todas as colheitas de inhame fossem queimadas em oferenda a divindades marinhas."
        },
        "gabarito": "a",
        "resolucao": "A religiosidade iorubá integrava o sagrado e o cotidiano: orixás como Ogum (ferro e tecnologia), Oxóssi (caça e matas) e Iemanjá (águas) articulavam saberes ecológicos, éticos e familiares essenciais à coesão das cidades-estados."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "saque-de-benim-1897-colonialismo",
        "enunciado": "A expedição punitiva britânica de 1897, que culminou no massacre da capital do Reino de Benim e no saque de milhares de placas e esculturas de bronze do palácio real do Oba, ilustra:",
        "opts": {
            "a": "Uma missão científica desinteressada que tinha como único propósito salvar obras de arte de incêndios florestais.",
            "b": "A violência espoliadora do imperialismo europeu, que pilhou tesouros culturais africanos para enriquecer coleções particulares e museus metropolitanos como o Museu Britânico.",
            "c": "O acolhimento fraterno e pacífico das tropas coloniais pela população local de Benim.",
            "d": "A compra legítima e documentada de todas as peças de bronze por preços justos pagos aos artesãos locais.",
            "e": "A devolução imediata e integral de todas as estátuas ao povo edo logo após o encerramento do conflito."
        },
        "gabarito": "b",
        "resolucao": "O saque de Benim em 1897 é um dos maiores episódios de pilhagem colonial: as tropas imperiais britânicas incendiaram a cidade, exilaram o Oba e roubaram milhares de bronzes que ainda hoje são objeto de disputas internacionais para repatriação à Nigéria."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "eleicao-manikongo-aristocracia-clans",
        "enunciado": "A sucessão do trono no Reino do Congo não ocorria por primogenitura automática simples, mas por meio de um sistema político em que:",
        "opts": {
            "a": "O rei era sorteado anualmente entre crianças recém-nascidas da província de Soyo.",
            "b": "O trono era leiloado publicamente e entregue ao comerciante que oferecesse mais conchas *nzimbu*.",
            "c": "Um conselho de notáveis e autoridades provinciais escolhia o Manikongo entre membros qualificados das linhagens nobres ancestrais.",
            "d": "A sucessão dependia de ordens escritas emitidas pelo pontífice da Igreja Católica de Roma.",
            "e": "O cargo de imperador era ocupado simultaneamente por três monarcas rivais sem poderes executivos."
        },
        "gabarito": "c",
        "resolucao": "O Manikongo era eleito por um conselho restrito de nobres e chefes clânicos a partir de candidatos aptos das linhagens dinásticas, combinando critérios de legitimidade de parentesco com habilidade política e oratória."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS201",
        "dificuldade": "intermediario",
        "objeto": "nzimbu-moeda-fiduciaria-controle-estatal",
        "enunciado": "A historiografia econômica classifica a concha *nzimbu*, utilizada no Reino do Congo, como uma moeda fiduciária pré-colonial porque:",
        "opts": {
            "a": "Seu valor de troca derivava do ouro maciço que era derretido no interior de cada concha marinha.",
            "b": "Podia ser colhida livremente por qualquer pessoa em qualquer praia do oceano Atlântico sem limites.",
            "c": "Servia unicamente para rituais funerários e era expressamente proibida na compra de mantimentos comuns.",
            "d": "Seu poder de compra apoiava-se na convenção social e na escassez garantida pelo estrito controle estatal da monarquia sobre os bancos de coleta da Ilha de Luanda.",
            "e": "Era fabricada em prensas de porcelana importadas da Índia por mercadores venezianos."
        },
        "gabarito": "d",
        "resolucao": "O nzimbu funcionava como moeda fiduciária porque o Estado congolês controlava rigorosamente o acesso à sua fonte exclusiva (as praias de Luanda), regulando a emissão para preservar o valor de compra sem gerar desvalorização."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "cartas-dom-afonso-mvemba-nzinga-denuncia",
        "enunciado": "Nas primeiras décadas do século XVI, o rei do Congo, D. Afonso I (Mvemba a Nzinga), enviou uma célebre série de cartas ao rei D. Manuel I e a D. João III de Portugal. Nessas correspondências diplomáticas, o monarca africano:",
        "opts": {
            "a": "Pedia desculpas por ter destruído todas as igrejas católicas e banido o idioma português de Mbanza Kongo.",
            "b": "Exigia que a Coroa portuguesa lhe enviasse escravizados indígenas capturados nas matas do litoral paulista.",
            "c": "Solicitava a concessão de terras na ilha da Madeira para plantar cana-de-açúcar com trabalhadores assalariados.",
            "d": "Declarava guerra aberta contra a corte espanhola em solidariedade aos monarcas astecas de Tenochtitlán.",
            "e": "Denunciava veementemente a voracidade corrupta dos traficantes portugueses, que sequestravam homens livres, nobres e membros da família real congolesa para o comércio de escravizados, destruindo a paz social de seu reino."
        },
        "gabarito": "e",
        "resolucao": "As cartas de D. Afonso I (1526) constituem documentos dramáticos de denúncia: o rei alertava os monarcas portugueses de que os mercadores lusitanos agiam como bandidos gananciosos, sequestrando inclusive nobres congoleses e despovoando o reino."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "ciencias-medicina-astronomia-tombuctu",
        "enunciado": "Os manuscritos históricos preservados até hoje nas bibliotecas familiares e acadêmicas de Tombuctu (Mali) refutam a visão reducionista colonial porque comprovam que:",
        "opts": {
            "a": "A intelectualidade africana medieval produziu tratados originais sobre óptica, astronomia, botânica farmacológica, matemática, direito e filosofia em árabe e línguas locais.",
            "b": "Toda a produção intelectual do Sahel resumia-se a listas de compras de especiarias sem rigor científico.",
            "c": "Os africanos do século XIV copiavam exclusivamente orações budistas sem compreender o significado dos textos.",
            "d": "Os manuscritos foram escritos por navegadores holandeses que ocuparam a cidade de Gao no século XVII.",
            "e": "A leitura e a escrita eram proibidas para homens negros e permitidas apenas a diplomatas romanos."
        },
        "gabarito": "a",
        "resolucao": "Os milhares de manuscritos de Tombuctu revelam sofisticada atividade científica e filosófica: estudos astronômicos de cálculo de eclipses, tratados farmacológicos de plantas do Sahel e teses de jurisprudência comercial e ética."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "igrejas-monoliticas-lalibela-etiopia",
        "enunciado": "As célebres igrejas de Lalibela, erguidas na Etiópia no século XII, constituem uma realização arquitetônica ímpar porque foram:",
        "opts": {
            "a": "Montadas com madeira de carvalho importada de florestas escandinavas por meio do rio Nilo.",
            "b": "Escavadas e talhadas diretamente na rocha vulcânica de cima para baixo, formando monólitos arquitetônicos sem uso de argamassa.",
            "c": "Construídas por escravizados astecas transportados em galeões pelo oceano Pacífico.",
            "d": "Projetadas pelo arquiteto italiano Brunelleschi para servir de modelo à catedral de Florença.",
            "e": "Erguidas sobre palafitas de ferro galvanizado no centro do lago Titicaca."
        },
        "gabarito": "b",
        "resolucao": "As onze igrejas de Lalibela (como Bet Giyorgis) foram esculpidas diretamente no bloco de rocha vulcânica pura, de cima para baixo, com portas, janelas, colunas e cúpulas cinzeladas na própria montanha, mantendo-se ativas até hoje."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "batalha-de-ambuila-1665-congo",
        "enunciado": "A Batalha de Ambuíla (1665), travada entre as tropas do Reino do Congo lideradas pelo Manikongo António I e as forças militares luso-angolanas, representou:",
        "opts": {
            "a": "A expulsão definitiva de todos os comerciantes europeus de todo o litoral da África Central.",
            "b": "O início de um período de cooperação pacífica e partilha igualitária de lucros da cana-de-açúcar.",
            "c": "A derrota decisiva das forças congolesas, a decapitação do rei António I e a fragmentação do reino em violentas guerras civis fracionárias que alimentaram o tráfico negreiro.",
            "d": "A unificação territorial do Congo com a monarquia espanhola sob a autoridade da dinastia de Habsburgo.",
            "e": "A abolição total da escravidão em todas as possessões atlânticas de Portugal."
        },
        "gabarito": "c",
        "resolucao": "Em Ambuíla, as forças portuguesas derrotaram o exército do Congo e decapitaram o rei António I. A derrota desintegrou a autoridade central em Mbanza Kongo, inaugurando um longo ciclo de guerras civis que abasteceu o tráfico atlântico com milhões de cativos."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS201",
        "dificuldade": "intermediario",
        "objeto": "inflacao-cairo-mansa-musa-economia",
        "enunciado": "O historiador árabe al-Umari registrou que, anos após a passagem de Mansa Musa pelo Cairo em 1324, o valor do ouro ainda permanecia em baixa e os preços das mercadorias continuavam inflacionados. Do ponto de vista da teoria monetária moderna, esse fenômeno é explicado:",
        "opts": {
            "a": "Pela fuga repentina de todos os comerciantes de ouro do Cairo para o continente americano.",
            "b": "Pelo embargo comercial decretado pela corte imperial chinesa contra o sultanato mameluco.",
            "c": "Pela destruição de todas as moedas de prata em fornos de fundição clandestinos.",
            "d": "Pela expansão abrupta e maciça da oferta monetária de ouro sem correspondente aumento na quantidade de bens e serviços disponíveis no mercado local.",
            "e": "Pela cobrança de impostos alfandegários abusivos aplicados exclusivamente a compradores de sal."
        },
        "gabarito": "d",
        "resolucao": "A injeção massiva de ouro puro na praça do Cairo ampliou repentinamente a base monetária sem aumento equivalente na produção de mercadorias, resultando em perda de poder de compra do metal precioso e alta inflacionária de preços."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "patrimonio-memoria-cultura-afro-brasileira",
        "enunciado": "A compreensão das civilizações africanas pré-coloniais (como os reinos iorubás, o Congo e os impérios do Sahel) é essencial para a história brasileira contemporânea porque:",
        "opts": {
            "a": "Comprova que o Brasil foi colonizado por imperadores mandingas antes da expedição de Pedro Álvares Cabral.",
            "b": "O idioma iorubá é a única língua falada e permitida em tribunais e repartições públicas federais.",
            "c": "O comércio de conchas *nzimbu* permaneceu como a moeda nacional oficial brasileira até a criação do Plano Real.",
            "d": "As monarquias do Sahel financiaram a construção de todas as estradas de ferro no interior do Nordeste brasileiro.",
            "e": "A esmagadora maioria dos africanos escravizados trazidos ao Brasil pertencia a essas matrizes culturais e tecnológicas ricas, cujos saberes, línguas, técnicas e cosmovisões moldaram a sociedade e a identidade brasileiras."
        },
        "gabarito": "e",
        "resolucao": "Milhões de homens e mulheres escravizados trazidos para o Brasil eram oriundos do Congo, de Angola e do Golfo da Guiné (iorubás, ewes, fons), trazendo conhecimentos de metalurgia, agronomia, ritos e estruturas linguísticas que formaram as bases da cultura brasileira."
    })

    # -------------------------------------------------------------
    # DIFÍCIL (41 a 60) - gabaritos ciclo A, B, C, D, E
    # Formato de Resolução Detalhada com Etapa 1, Etapa 2, Etapa 3
    # -------------------------------------------------------------
    # Q41 -> A
    questions.append({
        "num": 41,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "hegel-vs-historiografia-africana-ki-zerbo",
        "enunciado": "O historiador burquinense Joseph Ki-Zerbo, na introdução da *História Geral da África* (UNESCO), contestou a tese hegeliana de que o continente negro seria 'uma terra infante, envolta nos mantos escuros da noite'. Analisando a desconstrução crítica dessa visão filosófica oitocentista, assinale a alternativa que expressa corretamente os fundamentos da historiografia africana contemporânea:",
        "opts": {
            "a": "A historiografia científica contemporânea demonstra que a África foi palco de inovações tecnológicas pioneiras, sistemas estatais complexos e dinâmicas redes mercantis, superando o viés etnocêntrico que media a historicidade alheia exclusivamente pelos cânones da Europa ocidental.",
            "b": "A recusa da filosofia alemã do século XIX fundamenta-se na prova documental de que todos os reinos africanos adotaram a fé católica logo após o Concílio de Niceia em 325.",
            "c": "As pesquisas da UNESCO concluíram que a África não possuiu cidades ou escrita, devendo sua história ser estudada exclusivamente como ramo auxiliar da biologia molecular.",
            "d": "A superação do racismo epistêmico ocorreu graças à constatação de que Hegel jamais publicou livros sobre filosofia do direito ou história universal.",
            "e": "A história da África só passou a ter rigor probatório a partir da assinatura de acordos comerciais com o Império Britânico durante a Conferência de Berlim."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Identificar o viés etnocêntrico e racista da filosofia hegeliana, que definia a historicidade humana a partir de critérios do Estado racional ocidental e da escrita alfabética europeia.",
            "Examinar a virada teórica e metodológica da História Geral da África da UNESCO (liderada por Joseph Ki-Zerbo, Cheikh Anta Diop e Amadou Hampâté Bâ), que mobilizou arqueologia, linguística comparada e tradição oral metódica.",
            "Confirmar que essa virada atesta a África como centro autônomo de civilizações, forjas metalúrgicas, sistemas estatais e redes acadêmicas milenares, validando a alternativa A."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "kush-meroe-tecnologia-ferro-ecologia",
        "enunciado": "As escavações arqueológicas em Méroe (Reino de Kush) comprovaram que a produção em larga escala de ferro demandava a queima contínua de madeira de acácia para abastecer os fornos de alta temperatura. No plano da história ambiental e tecnológica da Núbia, a intensa atividade siderúrgica meroítica acarretou:",
        "opts": {
            "a": "O congelamento das margens do rio Nilo provocado pela emissão maciça de cinzas vulcânicas artificiais.",
            "b": "Um vigoroso dinamismo militar e agrícola baseado em ferramentas metálicas duradouras, acompanhado a longo prazo pelo desmatamento progressivo e pressões ecológicas sobre as matas de acácia do entorno.",
            "c": "A substituição total do uso de ferramentas de ferro por machados de pedra polida importados da Escandinávia.",
            "d": "A transferência obrigatória de todos os fornos siderúrgicos para embarcações a vela no mar Vermelho.",
            "e": "O enriquecimento imediato de todos os camponeses que passaram a comprar trigo exclusivamente em Roma."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Compreender a escala da siderurgia meroítica: Méroe era a 'Birmingham da África Antiga', com colinas de escória de ferro produzidas por fornos de redução direta.",
            "Analisar o impacto socioambiental dessa tecnologia: se por um lado o ferro garantia arados agrícolas eficientes e armamento superior, por outro exigia toneladas de carvão vegetal de acácias, provocando degradação florestal e avanço das areias do deserto.",
            "Concluir que o caso de Méroe expressa a relação dialética entre revolução tecnológica e sustentabilidade ecológica milenar, confirmando a alternativa B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS201",
        "dificuldade": "dificil",
        "objeto": "axum-geopolitica-mar-vermelho-geez",
        "enunciado": "O geógrafo e historiador grego do século I d.C., autor do *Périplo do Mar Eritreu*, descreveu o porto axumita de Adúlis como um dos maiores entrepostos mercantis da terra. A importância estratégica e a longevidade do Reino de Axum no comércio mundial apoiavam-se na:",
        "opts": {
            "a": "Dependência militar total das frotas de guerra atenienses enviadas pelo mar Negro.",
            "b": "Proibição da entrada de mercadores de origem árabe ou judaica em todos os entrepostos do planalto.",
            "c": "Articulação privilegiada entre as rotas marítimas do oceano Índico e as rotas terrestres do Nilo, respaldada por uma moeda de prestígio e por um sistema de escrita e administração próprio em língua *ge'ez*.",
            "d": "Construção de um canal navegável que ligava diretamente o mar Vermelho ao oceano Atlântico pela bacia do rio Congo.",
            "e": "Exportação exclusiva de escravizados romanos para abastecer minas de ouro na cordilheira dos Andes."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar a posição geopolítica de Axum: situado no Corno de África, controlava a foz meridional do Mar Vermelho (estreito de Bab-el-Mandeb) e as rotas de caravanas para o interior africano.",
            "Identificar os instrumentos estatais de poder axumita: moeda internacionalmente respeitada em ouro/prata com inscrições reais, escrita ge'ez própria e domínio de Adúlis como porto conector da rota marítima das especiarias com Roma e Índia.",
            "Confirmar que essa convergência logística e institucional sustentou séculos de prosperidade autônoma de Axum, validando a alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "kurukan-fuga-sundiata-direitos-humanos",
        "enunciado": "A Carta de Kurukan Fuga, proclamada oralmente em 1236 por ocasião da coroação de Sundiata Keita como imperador do Mali, continha quarenta e quatro artigos que regulamentavam a vida civil. Entre os princípios centrais dessa constituição medieval africana, destacavam-se:",
        "opts": {
            "a": "O confisco compulsório de todas as propriedades privadas para formação de fazendas coletivas estatais em Gao.",
            "b": "A imposição da fé islâmica ortodoxa pela força das armas com pena de morte a praticantes de cultos ancestrais.",
            "c": "A submissão perpétua de todas as mulheres à condição de servas sem direito a opinião em disputas familiares.",
            "d": "A inviolabilidade da pessoa humana, regras de convivência pacífica entre clãs, preservação ambiental de recursos hídricos e a afirmação explícita de respeito e proteção às mulheres.",
            "e": "A legalização da pirataria fluvial no rio Níger e o fim dos tribunais de mediação dos anciãos."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Contextualizar a fundação do Império do Mali em 1236 após a vitória de Sundiata Keita na Batalha de Kirina contra Soumaoro Kanté.",
            "Examinar o teor da Carta de Kurukan Fuga: divisão social das corporações profissionais (guerreiros, ferreiros, griôs), proibição de insultar ou maltratar mulheres, proteção a árvores e florestas e primazia da mediação pacífica de conflitos.",
            "Reconhecer que juristas internacionais apontam a Carta de Kurukan Fuga como precursora dos direitos fundamentais e do pacto federativo, validando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS201",
        "dificuldade": "dificil",
        "objeto": "teoria-quantitativa-moeda-mansa-musa-cairo",
        "enunciado": "O economista e historiador Basil Davidson assinala que a passagem de Mansa Musa pelo Cairo em 1324 oferece uma evidência empírica incontestável para a teoria monetária da inflação. Ao injetar dezenas de toneladas de ouro em barras na praça mercantil do Cairo em poucas semanas, a comitiva malinesa produziu:",
        "opts": {
            "a": "A valorização imediata do ouro em 500% em relação à moeda de prata e a deflação dos preços de tecidos.",
            "b": "O enriquecimento duradouro de todos os camponeses do delta do Nilo, que puderam comprar caravelas portuguesas.",
            "c": "A proibição do uso de moedas no comércio e o retorno ao escambo puro em todo o Mediterrâneo.",
            "d": "Uma onda de protestos de mercadores venezianos que fecharam seus bancos na bacia do Danúbio.",
            "e": "Uma abundância sem precedentes de metal precioso circulante que corroeu o poder de compra do ouro, desvalorizou o câmbio local e provocou alta generalizada e duradoura no custo de vida."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Compreender a dinâmica da oferta e procura monetária: o ouro funcionava como base de liquidez das moedas mamelucas no Egito.",
            "Examinar a consequência da entrada colossal de ouro distribuído e gasto por Mansa Musa: a oferta de metal superou amplamente a capacidade produtiva imediata do mercado, gerando o colapso do preço do dinar de ouro frente ao dirham de prata.",
            "Confirmar que o registro histórico de al-Umari confirma com precisão os efeitos da inflação por excesso de liquidez metálica, confirmando a alternativa E."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "universidade-sankore-tombuctu-erudicao-negra",
        "enunciado": "A Universidade de Sankoré, em Tombuctu, contava no século XVI com mais de vinte e cinco mil estudantes provenientes de diversas regiões da África e do mundo islâmico. A dinâmica pedagógica e editorial dessa instituição caracterizava-se por:",
        "opts": {
            "a": "Um rigoroso sistema de cátedras magistrais em torno de mesquitas, onde mestres e doutores (*ulemás*) licenciavam alunos após a produção e cópia crítica de manuscritos sobre jurisprudência, astronomia, matemática e teologia.",
            "b": "O isolamento estrito em monastérios fechados onde os estudantes eram proibidos de dialogar com mercadores da cidade.",
            "c": "A exigência de que todos os alunos decorassem manuais de direito civil redigidos em latim na Universidade de Bolonha.",
            "d": "A proibição de quaisquer investigações sobre medicina ou botânica por considerá-las atos contrários à moralidade pública.",
            "e": "A queima periódica de livros científicos para evitar o surgimento de pensadores críticos à dinastia reinante."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar o funcionamento acadêmico da Universidade de Sankoré e das mesquitas de Tombuctu: formação de alto nível conduzida por sábios reconhecidos (como Ahmad Baba).",
            "Examinar a cadeia produtiva intelectual: escribas, calígrafos, copistas e encadernadores sustentavam um próspero comércio livreiro, onde manuscritos importados e locais eram disputados com avidez.",
            "Concluir que Sankoré simbolizou o ápice da erudição universitária e da autonomia acadêmica na África Ocidental, validando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "songai-burocracia-vs-mali-confederacao",
        "enunciado": "Ao comparar o modelo de gestão imperial do Mali com o do Império Songai que o sucedeu, observa-se uma importante transformação institucional caracterizada pelo fato de que:",
        "opts": {
            "a": "O Mali era uma tirania militar centralizada que aboliu clãs, enquanto o Songai funcionava como anarquia sem tribunais.",
            "b": "O Império do Mali articulava-se em uma confederação descentralizada de províncias tributárias e pactos entre clãs de linhagem, enquanto o Songai edificou um aparelho burocrático centralizado com ministérios profissionais e forças armadas permanentes subordinadas a Gao.",
            "c": "O Império Songai rejeitou o comércio de sal e ouro, optando pela exportação exclusiva de carvão mineral para a França.",
            "d": "Ambos os impérios rejeitaram a religião islâmica e impuseram o culto aos obeliscos monolíticos da Etiópia.",
            "e": "O Mali dependia de armas de fogo importadas de Portugal, enquanto o Songai combateu unicamente com cavalaria desprovida de lanças."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Distinguir as duas formações políticas: o Mali de Sundiata Keita manteve a autonomia de chefias locais aliadas sob o juramento da Carta de Kurukan Fuga e a lealdade ao Mansa.",
            "Analisar a centralização burocrática de Songai com Ásquia Muhammad: criação de ministérios estruturados, governadores nomeados diretamente pela coroa e exército profissional desvinculado de lealdades tribais.",
            "Confirmar que Songai representou a transição da hegemonia federativa para o Estado burocrático moderno no Sahel, validando a alternativa B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "tecnica-cera-perdida-benim-realismo",
        "enunciado": "Quando os bronzes e latões de Benim chegaram a Londres após o saque militar de 1897, teóricos racistas europeus afirmaram inicialmente que as peças só poderiam ter sido esculpidas por artistas portugueses renascentistas foragidos na África. A pesquisa arqueológica e metalúrgica demoliu essa falácia colonial ao comprovar que:",
        "opts": {
            "a": "As peças foram fundidas na Alemanha no século XVIII e vendidas aos reis de Benim por preços módicos.",
            "b": "Os escultores de Benim aprenderam a técnica da cera perdida através de manuais impressos em língua espanhola.",
            "c": "A tradição de fundição em cera perdida desenvolveu-se de forma autóctone no Golfo da Guiné séculos antes da chegada de qualquer europeu, com raízes técnicas profundas na cidade sagrada de Ilê-Ifé.",
            "d": "O latão utilizado era composto exclusivamente por minérios extraídos nas colinas de Roma e transportados por via aérea.",
            "e": "As esculturas representavam santos católicos e cenas de coroação de imperadores do Sacro Império Germânico."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Identificar a reação racista europeia em 1897: chocados com o realismo anatômico e a perfeição técnica dos bronzes de Benim, curadores europeus recusaram-se a aceitar que negros africanos pudessem ser os autores de tais obras de arte.",
            "Demonstrar as evidências científicas e históricas: os artesãos edo de Benim haviam aprendido a técnica da cera perdida com os mestres iorubás de Ifé ainda no século XIII, séculos antes de qualquer contato luso-europeu.",
            "Confirmar a autonomia e genialidade estética autóctone das corporações de fundidores africanos do Golfo da Guiné, validando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS201",
        "dificuldade": "dificil",
        "objeto": "nzimbu-vs-padrao-ouro-comparacao-economica",
        "enunciado": "A coexistência de diferentes sistemas monetários na África pré-colonial — como o padrão-ouro e sal nas rotas transaarianas e a moeda de conchas (*nzimbu*) no Reino do Congo — demonstra a sofisticação das economias continentais. Sobre o funcionamento do *nzimbu* no Congo, assinale a inferência correta:",
        "opts": {
            "a": "O nzimbu provocava crises contínuas de hiperinflação porque as conchas podiam ser falsificadas em qualquer oficina de carpinteiro.",
            "b": "O valor do nzimbu dependia exclusivamente do valor de face fixado pelo Banco da Inglaterra em moedas de cobre.",
            "c": "As conchas não tinham aceitação social e serviam apenas para pagamento de dízimos à Igreja Católica.",
            "d": "Tratava-se de um sistema monetário fiduciário sofisticado, cuja estabilidade dependia da escassez regulada por funcionários reais na Ilha de Luanda, operando como unidade de conta e reserva de valor nas seis províncias imperiais.",
            "e": "O Manikongo proibiu o uso de conchas logo após o desembarque de Diogo Cão para adotar o real português de prata."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender a natureza econômica da moeda fiduciária: uma mercadoria ou símbolo que circula não pelo seu peso material de ouro, mas pela confiança e controle da oferta garantida pela autoridade política.",
            "Examinar a administração do nzimbu pelo Manikongo: funcionários fiscais controlavam a pesagem em cestos padronizados e a coleta em Luanda, assegurando que a moeda cumprisse todas as funções econômicas modernas.",
            "Confirmar a complexidade do sistema monetário congolês anterior à distorção pelo tráfico atlântico de escravizados, validando a alternativa D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "conflito-congo-portugal-soberania-trafico",
        "enunciado": "A evolução das relações diplomáticas entre o Reino do Congo e a Coroa de Portugal entre 1482 e 1665 exemplifica o choque entre a preservação da soberania africana e as exigências da economia mercantilista escravista colonial. Esse processo culminou:",
        "opts": {
            "a": "Na anexação voluntária de Lisboa pelo exército do Manikongo na primeira década do século XVII.",
            "b": "Na imediata expulsão dos missionários jesuítas e na proibição total de qualquer comércio atlântico na África Central.",
            "c": "Na extinção pacífica de todas as províncias congolesas e conversão da população em colonos assalariados na ilha de São Tomé.",
            "d": "Na eleição de governadores de origem congolesa para administrar as feitorias de Macau e Goa na Ásia.",
            "e": "Na gradual subversão da autoridade real pelas redes ilegais de apresamento de escravizados, desembocando em confrontos armados diretos pela posse de minas e territórios (como na Batalha de Ambuíla), com a trágica fragmentação do Estado congolês."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Analisar a contradição estrutural: o Congo buscou aliança técnica e religiosa com Portugal preservando sua soberania dinástica.",
            "Examinar a pressão mercantilista: a fome de mão de obra escravizada para as lavouras açucareiras do Atlântico superou qualquer pacto de cavalaria cristã, levando traficantes a armar rebeldes locais contra o rei legítimo.",
            "Concluir que a guerra de Ambuíla (1665) e a morte do Manikongo selaram a fragmentação do mais antigo Estado aliado de Portugal em benefício da reprodução do tráfico negreiro, confirmando a alternativa E."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "fontes-historicas-africa-triangulacao-ki-zerbo",
        "enunciado": "O método de reconstrução histórica da África pré-colonial formulado por historiadores como Amadou Hampâté Bâ e Joseph Ki-Zerbo exige a triangulação metódica de fontes. Esse procedimento metodológico consiste em:",
        "opts": {
            "a": "Cruzar criticamente os testemunhos orais dos griôs com evidências arqueológicas materiais, dados da linguística histórica comparada e crônicas escritas em árabe ou línguas autóctones.",
            "b": "Descartar completamente qualquer fonte escrita em pergaminho para priorizar a pura imaginação mitológica moderna.",
            "c": "Aceitar de forma cega e literal os relatórios de viajantes colonialistas britânicos do século XIX.",
            "d": "Exigir que todas as informações sobre impérios medievais sejam validadas exclusivamente por peritos judiciais franceses.",
            "e": "Subordinar a pesquisa histórica africana à cronologia bíblica tradicional sem diálogo com outras ciências humanas."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a renovação metodológica da historiografia africana: como muitas sociedades mantinham arquivos orais ou fontes em grafias não latinas, o método tradicional positivista ocidental mostrava-se insuficiente.",
            "Examinar a interdisciplinaridade: a história oral metódica (crítica das linhagens de griôs) deve ser confrontada com escavações arqueológicas, datações por carbono-14, rotas linguísticas e textos de cronistas árabes contemporâneos (como Ibn Battuta).",
            "Confirmar que a triangulação de fontes confere rigor científico indiscutível à historiografia do continente africano, validando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "matriarcado-kush-candaces-comparacao-roma",
        "enunciado": "Ao comparar o papel social e político das mulheres no Reino de Kush (as *candaces*) com as estruturas de gênero do Império Romano contemporâneo, historiadores identificam um notável contraste institucional: enquanto em Roma as mulheres eram destituídas de direitos políticos formais e submetidas à tutela do *pater familias*, em Kush as candaces:",
        "opts": {
            "a": "Eram proibidas de participar de rituais religiosos e viviam isoladas em haréns subterrâneos sem poder de decisão.",
            "b": "Exerciam formalmente a chefia de Estado, comandavam tropas em campos de batalha, negociavam tratados internacionais e eram celebradas em templos como figuras centrais de legitimação política.",
            "c": "Subordinavam todas as suas medidas administrativas às ordens expedidas por generais romanos que visitavam Méroe.",
            "d": "Renunciavam ao trono logo após o casamento para dedicar-se unicamente ao trabalho agrícola de subsistência.",
            "e": "Atuavam apenas como tradutoras de latim sem direito a voto nas assembleias de notáveis da corte."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Examinar a condição feminina em Roma clássica: exclusão do Senado, impossibilidade de votar ou comandar legiões e submissão jurídica à autoridade patriarcal.",
            "Analisar o estatuto das candaces núbias: governantes de pleno direito e rainhas-mães cujas imagens em relevos de templos as mostram empunhando armas e esmagando inimigos com autoridade régia plena.",
            "Confirmar que o matriarcado e a liderança política feminina em Kush desconstroem estereótipos sobre a inferioridade política das mulheres africanas no mundo antigo, validando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS201",
        "dificuldade": "dificil",
        "objeto": "redes-transaarianas-difusao-islamismo",
        "enunciado": "A expansão do Islã na África Ocidental e no Sahel a partir do século VIII d.C. ocorreu por caminhos substancialmente distintos da conquista militar observada no Oriente Médio e na Península Ibérica. No Sahel africano, a difusão da fé islâmica consolidou-se fundamentalmente através:",
        "opts": {
            "a": "De guerras de extermínio generalizadas conduzidas por esquadras navais turcas na bacia do rio Níger.",
            "b": "Da imposição armada forçada de imperadores chineses que ocuparam militarmente as capitais de Gana e Mali.",
            "c": "Das redes mercantis transaarianas pacíficas, onde a conversão gradual das elites e monarcas facilitava o crédito comercial, a escrita jurídica em língua árabe e o acesso a circuitos cosmopolitas.",
            "d": "De decretos assinados por papas católicos que autorizavam o comércio de cavalos no deserto.",
            "e": "Da destruição de todos os mercados e feiras para obrigar a população a converter-se sob ameaça de inanição."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender a rota de islamização subsaariana: caravanas de mercadores berberes e árabes cruzavam o deserto trazendo sal, tecidos e a religião islâmica.",
            "Analisar o interesse das elites locais: a escrita árabe oferecia ferramentas burocráticas e fiscais avançadas, além de códigos jurídicos comuns que geravam confiança e crédito entre mercadores distantes.",
            "Confirmar que a difusão foi em grande parte endógena, pacífica e simbiótica com as religiões tradicionais locais, validando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "comparacao-muralhas-benim-vs-muralha-china",
        "enunciado": "O arqueólogo Graham Connah, ao analisar as muralhas e fossos da cidade de Benim, classificou-as como a maior rede de movimentação de terra do planeta antes da era das máquinas. Do ponto de vista da sociologia urbana e da engenharia política pré-colonial, essa gigantesca obra atesta:",
        "opts": {
            "a": "A escravização em massa de toda a população de Benim por engenheiros trazidos de castelos da Alemanha medieval.",
            "b": "A incapacidade de defesa militar dos governantes de Benim, que construíram valas sem qualquer planejamento técnico.",
            "c": "A existência de tratores industriais a vapor operados por operários ingleses no século XIV.",
            "d": "Uma extraordinária capacidade de coordenação logística, coesão comunitária e mobilização pacífica de mão de obra civil e militar sob a liderança legítima do Oba de Benim.",
            "e": "Uma obra erguida exclusivamente por prisioneiros de guerra romanos que naufragaram no delta do Níger."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender a escala monumental das muralhas de Benim: cerca de 16.000 km de diques e fossos defensivos circundando mais de 500 assentamentos interconectados.",
            "Analisar as condições de produção: uma obra dessa magnitude exigiu planejamento geométrico, logística de suprimentos de víveres e legitimidade política incontestada do Oba e de suas corporações comunitárias.",
            "Confirmar que a arquitetura defensiva de Benim expressa alto desenvolvimento institucional e urbanístico africano autóctone, validando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "repatriacao-bronzes-benim-debate-etico-museus",
        "enunciado": "No debate ético e jurídico contemporâneo entre museus europeus e os povos originários da África, a disputa pela repatriação dos Bronzes de Benim (saqueados em 1897) tornou-se paradigmática. O principal argumento formulado pelo governo e comunidade nigeriana para exigir o retorno dessas obras repousa na constatação de que:",
        "opts": {
            "a": "As peças de bronze contêm compostos químicos radioativos que contaminam os visitantes de museus em Londres e Berlim.",
            "b": "O governo britânico pagou um valor financeiro simbólico que hoje precisa ser reajustado pela inflação do euro.",
            "c": "Os museus da Europa não possuem aparelhos de ar-condicionado adequados para a guarda de estátuas de metal.",
            "d": "As esculturas representam imagens de santos católicos que devem ser devolvidas com urgência à basílica de São Pedro em Roma.",
            "e": "Essas obras foram pilhadas ilegalmente por meio de um massacre de guerra colonial e constituem símbolos sagrados da ancestralidade, história e identidade viva do povo edo, cuja permanência em museus estrangeiros perpetua a violência imperialista."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Contextualizar o saque de 1897: as peças eram patrimônio sacro e histórico do reino de Benim, usadas em altares ancestrais para legitimar dinastias reais e ritos funerários.",
            "Examinar a reivindicação decolonial contemporânea: a retenção em museus ocidentais fundamentada no argumento colonialista de 'patrimônio universal' é ilegítima perante o crime de guerra da pilhagem.",
            "Confirmar que a restituição aos descendentes legítimos na Nigéria é um imperativo ético de justiça histórica e reparação cultural, confirmando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "fontes-geez-etiopia-literatura-crista",
        "enunciado": "A língua e escrita *ge'ez*, preservada durante séculos pela Igreja Ortodoxa da Etiópia a partir do Reino de Axum, permitiu a salvaguarda de textos religiosos e filosóficos fundamentais (como o *Livro de Enoque* e a epopeia dinástica *Kebra Nagast*). No âmbito dos estudos literários e da historiografia africana, a tradição em ge'ez comprova que:",
        "opts": {
            "a": "A África Oriental desenvolveu uma vigorosa e contínua tradição escrita própria, capaz de produzir e conservar obras literárias, teológicas e jurídicas complexas durante milênios.",
            "b": "Os povos africanos não possuíam interesse pela preservação de genealogias e descartavam documentos antigos a cada geração.",
            "c": "A Igreja Etíope era totalmente dependente de monges franceses que viajavam a cada ano para traduzir bíblias latinas.",
            "d": "A escrita alfabética só passou a ser conhecida no planalto etíope após a invasão italiana liderada por Mussolini em 1935.",
            "e": "Os textos religiosos em ge'ez foram escritos em folhas de papiro grego trazidas por soldados de Alexandre Magno."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Identificar a língua ge'ez como idioma semítico clássico da Etiópia e sua escrita fono-silábica própria (*fidäl*).",
            "Examinar a produção textual: obras canônicas como o *Kebra Nagast* ('A Glória dos Reis') e tratados teológicos preservados por séculos em mosteiros nas montanhas andinas etíopes.",
            "Concluir que essa rica tradição literária desmonta definitivamente a falácia de que as sociedades africanas desconheciam a escrita e a preservação bibliográfica, validando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS201",
        "dificuldade": "dificil",
        "objeto": "comparacao-congo-mali-tributacao-comercio",
        "enunciado": "Ao comparar a base de sustentação econômica do Império do Mali (século XIV) com a do Reino do Congo (século XV), observa-se que, enquanto a riqueza de Mali assentava-se primordialmente no controle tributário das caravanas transaarianas de ouro e sal, o poder material do Reino do Congo derivava:",
        "opts": {
            "a": "Do cultivo exclusivo de café e cana-de-açúcar exportados para cidades feudais da península Itálica.",
            "b": "Da articulação entre uma densa agricultura de subsistência, tributos em tecidos de ráfia e sal, redes de comércio fluvial na bacia do Zaire e o monopólio real sobre a moeda de conchas *nzimbu*.",
            "c": "Da pirataria de caravelas inglesas na costa da Namíbia e do confisco de moedas de prata alemãs.",
            "d": "Da venda maciça de manuscritos gregos antigos traduzidos por monges copistas em Mbanza Kongo.",
            "e": "Da exploração em larga escala de carvão mineral queimado em usinas termoelétricas na foz do rio Congo."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar o modelo econômico malinês: polo mercantil de intermediação saariana conectando minas de ouro do sul e minas de sal do norte.",
            "Analisar a base produtiva congolesa: império florestal e de savana articulado a redes fluviais, tributação provincial em produtos agrários, tecidos de palma e circulação monetária de conchas nzimbu controladas pelo Manikongo.",
            "Confirmar que ambas as sociedades possuíam lógicas econômicas autônomas e perfeitamente adequadas às suas realidades geográficas, validando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "perspectivas-decoloniais-ensino-historia-africa",
        "enunciado": "A abordagem decolonial do ensino de História da África preconizada pela Lei 10.639/2003 exige que os currículos escolares superem a perspectiva que apresenta os africanos exclusivamente a partir da condição de escravizados no continente americano. Essa exigência pedagógica e ética justifica-se porque:",
        "opts": {
            "a": "O tráfico atlântico de escravizados nunca existiu e representou uma invenção literária de romancistas ingleses.",
            "b": "Os impérios africanos pré-coloniais eram idênticos às monarquias absolutistas da Europa e devem ser estudados com a mesma veneração cega.",
            "c": "Reduzir a história africana à escravidão desumaniza os povos originários da África, apagando milênios de realizações culturais, artísticas, científicas e políticas autônomas que constituem patrimônio comum da humanidade.",
            "d": "A legislação visa proibir o estudo do período colonial brasileiro em todas as escolas públicas do país.",
            "e": "Os descendentes de africanos no Brasil não possuem vínculos de ancestralidade com o continente de origem."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Criticar a visão tradicional escolar: ensinar a história dos negros apenas a partir do pelourinho e das correntes da escravidão no Brasil reforça a ideia de inferioridade e passividade.",
            "Valorizar a agência histórica africana: conhecer Kush, Axum, Mali, Songai, Congo e as cidades iorubás restitui a dignidade e a grandeza intelectual, arquitetônica e política dos ancestrais dos afro-brasileiros.",
            "Confirmar que a Lei 10.639/2003 opera como instrumento de justiça curricular, identidade positiva e cidadania antirracista, validando a alternativa C."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "aliancas-diplomaticas-mvemba-nzinga-congo",
        "enunciado": "A trajetória política e religiosa de Mvemba a Nzinga (D. Afonso I do Congo) no início do século XVI tem sido reavaliada pela historiografia contemporânea (John Thornton, Marina de Mello e Souza). Longe de representar uma subordinação cega aos interesses europeus, a conversão ao Catolicismo e a adoção de títulos nobiliárquicos lusitanos constituíram:",
        "opts": {
            "a": "Uma farsa montada por marinheiros de Diogo Cão sem o consentimento da corte congolesa.",
            "b": "Uma tentativa ingênua de transferir a capital do Congo para a cidade do Porto em Portugal.",
            "c": "Uma medida desesperada para evitar a invasão de exércitos astecas vindos da América Central.",
            "d": "Uma estratégia diplomática ativa de apropriação e negociação política, voltada a legitimar o poder real no interior do Congo, obter armas e tecnologias modernas e estabelecer alianças de soberania em pé de igualdade com as potências cristãs.",
            "e": "Um plano secreto elaborado por generais marroquinos para expulsar todos os missionários do rio Zaire."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Superar a tese simplista de 'aculturação passiva': D. Afonso I não foi um mero fantoche manipulado pelos colonizadores europeus.",
            "Analisar o cálculo político do Manikongo: usar a aliança católica para fortalecer a centralização monárquica contra nobres provinciais rivais e obter técnicos, professores e diplomatas para consolidar o reino.",
            "Confirmar que a ação de D. Afonso I expressa o protagonismo e a agência política e diplomática africana em face da expansão mercantil europeia, validando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "sintese-africas-pre-coloniais-pluralidade",
        "enunciado": "O estudo integrado das Áfricas pré-coloniais (Núbia, Etiópia, Sahel, Golfo da Guiné e bacia do Congo) evidencia a falsidade dos discursos coloniais que retratavam o continente africano como um bloco inerte e atrasado. Avalie as seguintes afirmações sobre a pluralidade civilizatória africana antes da invasão moderna:\n\nI. Civilizações como Kush e Axum dominaram a metalurgia avançada, a cunhagem monetária e a arquitetura monumental de granito séculos antes de muitas regiões europeias.\nII. Cidades mercantis do Sahel, como Tombuctu, foram centros universitários mundiais que guardavam centenas de milhares de manuscritos sobre matemática, teologia e ciências da natureza.\nIII. O continente africano caracterizava-se pela ausência de moedas, desconhecendo qualquer padrão fiduciário ou transações comerciais regulares antes do século XIX.\nIV. As cidades-estados iorubás e o Reino de Benim alcançaram a excelência na metalurgia artística por cera perdida e na construção de complexos sistemas de terraplenagem defensiva.\n\nEstão corretas apenas as afirmações:",
        "opts": {
            "a": "I e III.",
            "b": "II e III.",
            "c": "III e IV.",
            "d": "I, II e III.",
            "e": "I, II e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar o item I: verdadeiro, haja vista a produção siderúrgica de Méroe (Kush) e a cunhagem de moedas e obeliscos de Axum.",
            "Avaliar o item II: verdadeiro, com a notoriedade da Universidade de Sankoré e suas bibliotecas de manuscritos em Tombuctu.",
            "Avaliar o item III: falso, pois havia padrões monetários consolidados (padrão-ouro em Gana e Mali, moeda fiduciária nzimbu no Congo, barras de sal-gema e moedas metálicas em Axum).",
            "Avaliar o item IV: verdadeiro, evidenciado pelas esculturas em cera perdida de Ifé/Benim e pelas muralhas de 16.000 km de terra batida. Logo, I, II e IV estão corretas, confirmando a alternativa E."
        ]
    })

    # Montar arquivo markdown
    md = [header]

    for q in questions:
        num = q["num"]
        hab = q["habilidade"]
        dif = q["dificuldade"]
        obj = q["objeto"]
        
        if num == 21:
            md.append("\n## Nível Intermediário (Questões 21-40)\n")
        elif num == 41:
            md.append("\n## Nível Difícil (Questões 41-60)\n")
            
        md.append(f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: {obj} -->")
        md.append(f"### Questão {num}\n")
        md.append(f"{q['enunciado']}\n")
        
        opts = q["opts"]
        for opt_letter in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt_letter}) {opts[opt_letter]}")
        md.append("")
        
        gab = q["gabarito"].lower()
        md.append(f"**Gabarito:** {gab}\n")
        
        if dif in ["basico", "intermediario"]:
            md.append(f"**Resolução:** {q['resolucao']}\n")
        else:
            md.append("**Resolução Detalhada:**")
            for idx, etapa in enumerate(q["resolucao_etapas"], 1):
                md.append(f"- **Etapa {idx}:** {etapa}")
            md.append("")

    # Referências
    md.append("""## Referências

- BÂ, Amadou Hampâté. A tradição viva. In: KI-ZERBO, Joseph (Coord.). *História Geral da África, I: Metodologia e pré-história da África*. Brasília: UNESCO, 2010.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- BRASIL. *Lei nº 10.639, de 9 de janeiro de 2003*. Altera a Lei nº 9.394/1996, estabelecendo a obrigatoriedade do ensino de História e Cultura Afro-Brasileira. Brasília: Presidência da República, 2003.
- CONNAH, Graham. *African Civilizations: An Archaeological Perspective*. 3. ed. Cambridge: Cambridge University Press, 2016.
- DAVIDSON, Basil. *Mãe Negra: O Tráfico de Escravos na África*. Lisboa: Sá da Costa, 1978.
- KI-ZERBO, Joseph. *História da África Negra*. Lisboa: Publicações Europa-América, 2002.
- NIANE, Djibril Tamsir (Coord.). *História Geral da África, IV: África do século XII ao XVI*. Brasília: UNESCO, 2010.
- THORNTON, John K. *A África e os Africanos na Formação do Mundo Atlântico (1400-1800)*. Rio de Janeiro: Elsevier, 2004.
""")

    return "\n".join(md)

if __name__ == "__main__":
    content = build_content()
    with open("temp_draft_c38.md", "w", encoding="utf-8") as f:
        f.write(content)
    print("Rascunho temp_draft_c38.md gerado com sucesso!")

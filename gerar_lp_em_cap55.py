# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Língua Portuguesa - Ensino Médio - Capítulo 55
Objeto: A Poesia da Geração de 45 (João Cabral de Melo Neto, Ledo Ivo e o Debate Estético do Pós-Guerra)
Arquivo: em-lp-c55-obj1-geracao-de-45-poesia-joao-cabral-ledotivo-exercicios.md
"""

import subprocess
import os

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def gerar_exercicios():
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for g in GABARITO_ALVO:
        contagem[g] += 1
    print(f"Distribuição de Gabarito Cap 55: {contagem}")

    # Lista completa de questões
    questoes = []

    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================

    questoes.append({
        'id': 'q01',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Identifique o contexto histórico e político fundamental que assinalou o surgimento da Geração de 45 no Brasil e no cenário internacional:',
        'opcoes': {
            'a': 'O término da Segunda Guerra Mundial com a derrocada dos regimes totalitários do Eixo e a queda da ditadura do Estado Novo getulista no plano nacional.',
            'b': 'A deflagração da Primeira Guerra Mundial aliada ao apogeu da política republicana do café com leite e do coronelismo paulista.',
            'c': 'A Revolução Constitucionalista de 1932 associada à consolidação definitiva das capitanias hereditárias no litoral nordestino.',
            'd': 'A promulgação do Ato Institucional Número Cinco durante o auge do regime militar instalado na década de sessenta.',
            'e': 'A eclosão da Guerra de Canudos no sertão baiano combinada com o declínio econômico dos barões da borracha na Amazônia.'
        },
        'resposta': 'a',
        'explicacao': 'O ano de 1945 demarca uma virada histórica decisiva: no plano mundial, o fim da Segunda Guerra Mundial com a queda do nazi-fascismo; no plano nacional, o encerramento do Estado Novo getulista e o início do processo de redemocratização.'
    })

    questoes.append({
        'id': 'q02',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Aponte a principal censura direcionada pelos poetas e críticos da Geração de 45 à produção literária dos primeiros modernistas de 1922:',
        'opcoes': {
            'a': 'A submissão exagerada às regras estritas do soneto parnasiano e o uso exclusivo de rimas ricas e raras.',
            'b': 'A proliferação de frouxidão métrica, piadas anedóticas sem substância lírica e certo facilitismo no emprego do verso livre.',
            'c': 'A adoção obrigatória do latim arcaico nas composições e a recusa completa a qualquer temática cotidiana brasileira.',
            'd': 'A defesa radical da monarquia imperial e o banimento dos autores nacionais nas editoras paulistas.',
            'e': 'O desinteresse pelas transformações sociais contemporâneas e a adesão incondicional à poesia mística barroca.'
        },
        'resposta': 'b',
        'explicacao': 'Os poetas de 45 argumentavam que a liberdade de 1922 havia se degradado em facilitismo, desleixo técnico, anedotismo ligeiro e frouxidão composicional, necessitando de uma reorganização estética.'
    })

    questoes.append({
        'id': 'q03',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Assinale a alternativa que define com exatidão as duas correntes principais que marcaram o debate poético na Geração de 45:',
        'opcoes': {
            'a': 'O ultra-romantismo byroniano de um lado e o indianismo ufanista do Primeiro Reinado de outro lado.',
            'b': 'O simbolismo hermético de temática religiosa e o naturalismo científico de observação patológica urbana.',
            'c': 'A vertente restauradora de disciplina clássica (neoparnasianismo) e a vertente construtivista racional de João Cabral de Melo Neto.',
            'd': 'O teatro de revista popular e as cantigas medievais de escárnio e maldizer do trovadorismo galaico.',
            'e': 'O romance regionalista da cana-de-açúcar e os manifestos expressionistas da Semana de Arte Moderna.'
        },
        'resposta': 'c',
        'explicacao': 'O debate poético de 45 dividiu-se entre a corrente restauradora (defensora do soneto, métrica e ordem formal clássica) e a lírica construtivista e substantiva de João Cabral de Melo Neto.'
    })

    questoes.append({
        'id': 'q04',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Selecione o consagrado epíteto pelo qual o poeta pernambucano João Cabral de Melo Neto ficou conhecido na história literária brasileira:',
        'opcoes': {
            'a': 'O Poeta dos Escravos.',
            'b': 'O Cisne de Arroios.',
            'c': 'O Boca do Inferno.',
            'd': 'O Engenheiro da Palavra.',
            'e': 'O Príncipe dos Poetas Parnasianos.'
        },
        'resposta': 'd',
        'explicacao': 'João Cabral de Melo Neto recebeu o epíteto de "O Engenheiro da Palavra" em razão de sua concepção do poema como uma estrutura calculada, erguida com o rigor técnico de uma construção civil.'
    })

    questoes.append({
        'id': 'q05',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Indique o autor alagoano que se destacou na Geração de 45 unindo o rigor clássico das formas à exuberância lírica neobarroca:',
        'opcoes': {
            'a': 'Graciliano Ramos.',
            'b': 'Jorge de Lima.',
            'c': 'Manuel Bandeira.',
            'd': 'Augusto dos Anjos.',
            'e': 'Ledo Ivo.'
        },
        'resposta': 'e',
        'explicacao': 'Ledo Ivo (1924–2012), autor de obras como As Imaginações e O Cordeiro e a Serpente, foi uma das vozes mais representativas da vertente formal e imagética da Geração de 45.'
    })

    questoes.append({
        'id': 'q06',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Examine o posicionamento de João Cabral de Melo Neto a respeito da inspiração mística e do lirismo confessional na criação poética:',
        'opcoes': {
            'a': 'O autor defendia que o poema deve nascer do transe mediúnico e do extravasamento incontrolável das dores passionais.',
            'b': 'O poeta recusava a inspiração mística e o desabafo sentimental, concebendo a escrita como trabalho de vigília, cálculo e artesanato lúcido.',
            'c': 'O autor postulava que a escrita automática surrealista era o único método legítimo de composição artística.',
            'd': 'O poeta considerava as emoções românticas superiores a qualquer consideração técnica de vocabulário e métrica.',
            'e': 'O autor afirmava que a literatura devia subordinar-se aos ensinamentos teológicos e às revelações dos sonhos noturnos.'
        },
        'resposta': 'b',
        'explicacao': 'Para João Cabral, escrever poesia é um esforço de lucidez e vigília racional. Ele rejeitava a ideia romântica de inspiração divina ou desabafo melancólico pessoal.'
    })

    questoes.append({
        'id': 'q07',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Determine a atividade profissional e prática que serviu de metáfora geradora para a teoria da composição poética de João Cabral:',
        'opcoes': {
            'a': 'A navegação marítima transatlântica e a pesca artesanal.',
            'b': 'A oratória jurídica parlamentar e a advocacia criminal.',
            'c': 'A engenharia civil, a arquitetura e a atividade do pedreiro e agrimensor.',
            'd': 'A escultura renascentista em mármore e a pintura em afresco.',
            'e': 'A composição sinfônica operística e o canto coral clássico.'
        },
        'resposta': 'c',
        'explicacao': 'Cabral equiparava a feitura do poema ao trabalho do engenheiro e do operário da construção civil: assentar palavras com prumo, nível e esquadro, eliminando adornos inúteis.'
    })

    questoes.append({
        'id': 'q08',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Reconheça a classe gramatical amplamente privilegiada por João Cabral de Melo Neto na construção de sua linguagem mineral e precisa:',
        'opcoes': {
            'a': 'Os advérbios de modo terminados no sufixo mente.',
            'b': 'As interjeições de espanto e exclamações sentimentais.',
            'c': 'Os pronomes oblíquos reflexivos e de tratamento cerimonioso.',
            'd': 'Os substantivos concretos que remetem a matérias palpáveis e objetos materiais.',
            'e': 'Os adjetivos floridos que expressam sentimentos vagos e melancolia.'
        },
        'resposta': 'd',
        'explicacao': 'A poética cabralina baseia-se na primazia do substantivo concreto (pedra, faca, cal, osso, ferro, sol, muro), que traduz densidade tátil e materialidade ao texto.'
    })

    questoes.append({
        'id': 'q09',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Observe a razão pela qual João Cabral evitava o emprego sistemático de adjetivos decorativos em seus textos poéticos:',
        'opcoes': {
            'a': 'Porque a legislação diplomática proibia o uso de adjetivos em documentos oficiais da chancelaria.',
            'b': 'Porque os adjetivos encareciam a impressão gráfica das primeiras tiragens de seus livros independentes.',
            'c': 'Porque os poetas da Semana de 1922 haviam exigido o uso exclusivo de verbos no infinitivo impessoal.',
            'd': 'Porque os poetas simbolistas usavam apenas substantivos em seus sonetos decassílabos regulares.',
            'e': 'Porque considerava o adjetivo um ornamento parasita que enfraquece a força própria e substantiva da coisa descrita.'
        },
        'resposta': 'e',
        'explicacao': 'Cabral julgava que o adjetivo frouxo atenua o vigor do substantivo, roubando a clareza e a contundência da realidade que o poema pretende erguer.'
    })

    questoes.append({
        'id': 'q10',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Assinale o recurso fônico deliberadamente adotado por João Cabral de Melo Neto para evitar a musicalidade melódica convencional:',
        'opcoes': {
            'a': 'O uso prioritário de rimas toantes ou imperfeitas que produzem atrito sonoro em vez de melodias adocicadas.',
            'b': 'O emprego contínuo de rimas ricas e raras no final de todos os versos hendecassílabos.',
            'c': 'A total ausência de qualquer repetição de sons vocálicos ou consonantais em seus textos.',
            'd': 'A incorporação de refrões cantados idênticos às marchinhas carnavalescas de salão.',
            'e': 'A exclusão sistemática de encontros consonantais nas palavras centrais das estrofes.'
        },
        'resposta': 'a',
        'explicacao': 'Cabral utilizava rimas toantes (consonância apenas nas vogais tônicas) para romper com a cadência melodiosa e açucarada da poesia tradicional, gerando um efeito acústico seco.'
    })

    questoes.append({
        'id': 'q11',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Identifique a região europeia cuja paisagem calcária e cultura austera mantiveram profunda analogia com a poética cabralina:',
        'opcoes': {
            'a': 'A Riviera Francesa com suas praias badaladas e festividades cosmopolitas.',
            'b': 'A Baviera alpina com seus vales verdejantes e florestas úmidas de pinheiros.',
            'c': 'A Andaluzia espanhola, destacando cidades como Sevilha e Barcelona com seu sol e aridez.',
            'd': 'A Escócia setentrional com suas colinas enevoadas e lagos gelados de água doce.',
            'e': 'O arquipélago das ilhas gregas com seu mármore clássico e mar azul-turquesa.'
        },
        'resposta': 'c',
        'explicacao': 'A vivência diplomática na Espanha, em especial na Andaluzia (Sevilha), revelou a João Cabral afinidades diretas com o sertão pernambucano: secura do solo, sol áspero e sobriedade popular.'
    })

    questoes.append({
        'id': 'q12',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Aponte o valor simbólico assumido pelo elemento mineral da pedra no universo temático e formal de João Cabral:',
        'opcoes': {
            'a': 'A fragilidade do destino humano e a instabilidade passageira de todos os governos terrenos.',
            'b': 'A riqueza material dos antigos senhores do café acumulada nos cofres paulistas.',
            'c': 'A pureza mística dos altares barrocos decorados com ouro das minas gerais.',
            'd': 'A dureza impenetrável, o rigor construtivo e o emblema maior da recusa ao sentimentalismo.',
            'e': 'A fantasia infantil inspirada nos contos populares de fadas e lendas folclóricas.'
        },
        'resposta': 'd',
        'explicacao': 'A pedra é o símbolo cabralino por excelência: representa a solidez, a resistência, a ausência de floreios sentimentais e a densidade mineral da linguagem.'
    })

    questoes.append({
        'id': 'q13',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Indique a função metafórica exercida pelo símbolo da faca ou da lâmina na teoria literária cabralina:',
        'opcoes': {
            'a': 'O estímulo à vingança armada entre clãs agrários rivais no sertão nordestino.',
            'b': 'A lembrança saudosista dos antigos duelos medievais de cavalaria europeia.',
            'c': 'O registro das disputas territoriais travadas durante a invasão holandesa no Recife.',
            'd': 'A celebração dos banquetes aristocráticos servidos nas casas-grandes açucareiras.',
            'e': 'A inteligência crítica e cirúrgica que extirpa ilusões e corta na carne da frase para expor o real.'
        },
        'resposta': 'e',
        'explicacao': 'A lâmina ou faca em Cabral simboliza a precisão da lucidez crítica, que opera com exatidão cortante, separando a verdade material das ilusões líricas fáceis.'
    })

    questoes.append({
        'id': 'q14',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Assinale a obra poética publicada por João Cabral em 1950 na qual o Rio Capibaribe é comparado a um animal escorraçado e doente:',
        'opcoes': {
            'a': 'O Cão sem Plumas.',
            'b': 'Claro Enigma.',
            'c': 'A Rosa do Povo.',
            'd': 'O Guardador de Rebanhos.',
            'e': 'Vou-me Embora pra Pasárgada.'
        },
        'resposta': 'a',
        'explicacao': 'Em O Cão sem Plumas (1950), o Capibaribe é apresentado com a crueza de um animal sem pelos, coberto de lama e parasitas, refletindo a miséria dos mocambos do Recife.'
    })

    questoes.append({
        'id': 'q15',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Reconheça a matriz teatral histórica que inspirou a estrutura formal e dramática de Morte e Vida Severina (1955):',
        'opcoes': {
            'a': 'A tragédia clássica grega com prólogo, coro e desfecho de catarse heroica.',
            'b': 'O auto medieval vicentino de fundo religioso combinado com a tradição dos cantadores populares nordestinos.',
            'c': 'O melodrama burguês oitocentista centrado em intrigas de herança de família.',
            'd': 'O teatro do absurdo europeu caracterizado pelo ilogismo e pela ausência de enredo.',
            'e': 'A farsa cômica renascentista italiana baseada em improvisos de máscaras fixas.'
        },
        'resposta': 'b',
        'explicacao': 'Morte e Vida Severina intitula-se expressamente "Auto de Natal Pernambucano", resgatando a tradição dos autos ibéricos de Gil Vicente adaptada à métrica dos cantadores do sertão.'
    })

    questoes.append({
        'id': 'q16',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Determine o metro poético tradicional adotado por João Cabral ao longo de todo o texto dramático de Morte e Vida Severina:',
        'opcoes': {
            'a': 'O decassílabo heroico com tônicas nas posições sexta e décima.',
            'b': 'O verso livre e polimétrico sem contagem regular de sílabas métricas.',
            'c': 'O alexandrino de doze sílabas poéticas com cesura medial estrita.',
            'd': 'A redondilha maior de sete sílabas métricas própria dos folhetos de cordel.',
            'e': 'O pentâmetro iâmbico utilizado no teatro dramático da época elisabetana.'
        },
        'resposta': 'd',
        'explicacao': 'O auto foi estruturado em redondilhas maiores (versos heptassílabos), metro consagrado pela poesia popular nordestina e pelos romances medievais.'
    })

    questoes.append({
        'id': 'q17',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Identifique o trajeto geográfico percorrido pela personagem Severino na narrativa do auto de João Cabral:',
        'opcoes': {
            'a': 'Do litoral urbano de Salvador em direção às minas auríferas do interior goiano.',
            'b': 'Dos cafezais do Vale do Paraíba até os portos marítimos de exportação de Santos.',
            'c': 'Das missões jesuíticas do sul até as pastagens pampeanas da fronteira platina.',
            'd': 'Dos seringais acreanos em direção às capitais industriais do Sudeste brasileiro.',
            'e': 'Da Serra da Costela, nos limites com a Paraíba, descendo o vale do Capibaribe até o Recife.'
        },
        'resposta': 'e',
        'explicacao': 'Severino foge da seca partindo da Serra da Costela (limite entre Paraíba e Pernambuco) e segue o curso do Rio Capibaribe em direção ao litoral do Recife.'
    })

    questoes.append({
        'id': 'q18',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Mencione com quem Severino trava diálogo decisivo no Recife quando cogita saltar da ponte para tirar a própria vida:',
        'opcoes': {
            'a': 'Seu José, mestre carpina de mocambo morador da palafita.',
            'b': 'Um coronel proprietário de engenho de açúcar que lhe oferece terras férteis.',
            'c': 'O padre da paróquia que o convence a ingressar na ordem religiosa franciscana.',
            'd': 'O médico sanitarista que pesquisa a cura para a febre amarela nas várzeas.',
            'e': 'O oficial de justiça encarregado de executar a partilha de uma grande fazenda.'
        },
        'resposta': 'a',
        'explicacao': 'À beira da ponte sobre o Capibaribe, Severino conversa com Seu José, mestre carpinteiro morador de um mocambo no Recife, momento em que o suicídio é cogitado.'
    })

    questoes.append({
        'id': 'q19',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Aponte o acontecimento inesperado que interrompe a reflexão suicida de Severino e transforma a atmosfera no final do auto:',
        'opcoes': {
            'a': 'A notícia do início de uma chuva torrencial que põe fim à seca no semiárido.',
            'b': 'O anúncio trazido pelas vizinhas sobre o nascimento do filho do carpinteiro José.',
            'c': 'A chegada de uma frota de navios a vapor com alimentos importados da capital.',
            'd': 'A intervenção da polícia militar dispersando os trabalhadores reunidos no cais.',
            'e': 'A premiação do mestre carpina na loteria federal organizada pelo governo local.'
        },
        'resposta': 'b',
        'explicacao': 'A chegada das vizinhas comemorando o nascimento do filho de mestre José rompe a desesperança e instaura a vitória obstinada da vida sobre a morte.'
    })

    questoes.append({
        'id': 'q20',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Assinale a obra de João Cabral lançada em 1966 considerada o ápice de sua poética substantiva e da disciplina de contenção:',
        'opcoes': {
            'a': 'Primeiros Cantos.',
            'b': 'O Engenheiro.',
            'c': 'A Educação pela Pedra.',
            'd': 'Os Sertões.',
            'e': 'Cântico dos Cânticos.'
        },
        'resposta': 'c',
        'explicacao': 'A Educação pela Pedra (1966) representa a culminância do rigor construtivista cabralino, com poemas geométricos que propõem a matéria mineral como modelo ético e estético.'
    })

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================

    questoes.append({
        'id': 'q21',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Explique por que o desfecho da Segunda Guerra Mundial e a revelação do Holocausto impulsionaram o desejo de contenção estética em 1945:',
        'opcoes': {
            'a': 'A sensação de ruína civilizatória fez com que os novos autores buscassem o rigor formal e a sobriedade crítica como freio ao desvario e à superficialidade.',
            'b': 'O otimismo decorrente da vitória militar estimulou os escritores a adotar sátiras farsescas e comédias de costumes carnavalescas.',
            'c': 'A censura internacional decretou o fechamento de todas as editoras independentes que publicassem versos livres na América Latina.',
            'd': 'A proliferação de armas atômicas conduziu os artistas a defenderem o retorno compulsório aos manuais pedagógicos da escolástica medieval.',
            'e': 'O declínio econômico europeu fez com que o mercado literário nacional passasse a comercializar exclusivamente romances policiais traduzidos.'
        },
        'resposta': 'a',
        'explicacao': 'Diante do horror da guerra e da devastação atômica, a arte de 1945 sentiu a necessidade de romper com anedotismos fáceis, buscando um artesanato rigoroso e comprometido com a gravidade do tempo presente.'
    })

    questoes.append({
        'id': 'q22',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Diferencie a postura dos poetas da Revista Brasileira de Poesia da postura inovadora assumida por João Cabral de Melo Neto:',
        'opcoes': {
            'a': 'A revista postulava o fim de qualquer forma escrita, enquanto Cabral pregava a volta irrestrita aos tratados da métrica latina clássica.',
            'b': 'A revista inclinava-se para a restauração formal neoclássica e sonetista, enquanto Cabral forjou um construtivismo racionalista e substantivo.',
            'c': 'A revista pretendia fundir a poesia com a música popular de seresta, ao passo que Cabral escrevia letras líricas para o rádio carioca.',
            'd': 'A revista rejeitava a política internacional, enquanto Cabral abandonou a literatura para dedicar-se unicamente ao ativismo partidário armado.',
            'e': 'A revista cultivava temas folclóricos amazônicos, enquanto Cabral concentrou seus livros nas lendas mitológicas do panteão grego.'
        },
        'resposta': 'b',
        'explicacao': 'Enquanto nomes da revista resgatavam sonetos e moldes camonianos (vertente restauradora), Cabral inventava um caminho autônomo, unindo racionalismo de engenheiro, despojamento e denúncia social.'
    })

    questoes.append({
        'id': 'q23',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Analise a expressão cabralina "falar com a faca na carne da frase", determinando sua implicação prática na construção do texto:',
        'opcoes': {
            'a': 'Indica que o autor apoiava o uso de vocábulos ofensivos e o ataque individual contra os críticos da imprensa diária.',
            'b': 'Sugere que a poesia deve relatar assassinatos cometidos com armas brancas nas disputas de terras do interior.',
            'c': 'Sintetiza o ideal de uma escrita despojada de gorduras verbais, que amputa redundâncias para alcançar o osso do pensamento.',
            'd': 'Representa a transição do autor para o gênero do romance naturalista de dissecação biológica em laboratório.',
            'e': 'Evidencia a dependência de sua lírica em relação aos compêndios médicos de anatomia cirúrgica da época.'
        },
        'resposta': 'c',
        'explicacao': 'A metáfora da faca expressa o corte deliberado de enfeites e divagações adjetivas. O texto deve reter somente o essencial, com lâmina afiada e economia de meios.'
    })

    questoes.append({
        'id': 'q24',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Considere a função das rimas toantes na poética de João Cabral e indique o efeito que produzem na recepção crítica do leitor:',
        'opcoes': {
            'a': 'Facilitam a memorização cantada dos poemas pelos estudantes dos anos iniciais da educação básica.',
            'b': 'Garantem que os versos se adaptem perfeitamente aos compassos da valsa e das canções de ninar do Nordeste.',
            'c': 'Permitem que os versos rimem sempre com termos eruditos de origem grega para agradar às bancas acadêmicas.',
            'd': 'Evitam a sensação de embalo melódico fácil, exigindo que o leitor atente para a aspereza e o peso dos termos empregados.',
            'e': 'Reproduzem com exatidão a harmonia suave e agradável dos sonetos românticos de amor idealizado.'
        },
        'resposta': 'd',
        'explicacao': 'A rima toante quebra o efeito de canção ou cantilena harmoniosa, impondo um atrito sonoro que obriga o receptor a ponderar sobre o significado concreto das palavras.'
    })

    questoes.append({
        'id': 'q25',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Examine como a experiência diplomática na Espanha alimentou o projeto literário e estético desenvolvido por João Cabral:',
        'opcoes': {
            'a': 'Fez o autor abandonar os temas brasileiros para cantar exclusivamente as vitórias navais da armada espanhola contra os turcos.',
            'b': 'Provocou a adesão do poeta ao misticismo barroco de Santa Teresa de Jesus, levando-o a escrever sonetos sacros.',
            'c': 'Ensinou ao poeta o gosto pela culinária mediterrânea, tema que ocupou a maioria de suas composições tardias.',
            'd': 'Permitiu ao autor fundar academias de verso livre em Sevilha para traduzir autores da Semana de Arte Moderna de São Paulo.',
            'e': 'Proporcionou a percepção de afinidades entre o sol severo e a aridez da Andaluzia com o relevo e a vida dura do sertão de Pernambuco.'
        },
        'resposta': 'e',
        'explicacao': 'A permanência na Espanha descortinou a Cabral a semelhança entre a paisagem calcinada da Andaluzia e a caatinga nordestina, influenciando sua poética de sol, pedra e sobriedade.'
    })

    questoes.append({
        'id': 'q26',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Na abertura de Morte e Vida Severina, o protagonista se apresenta como "Severino de Maria / do finado Zacarias". Esse recurso expressa:',
        'opcoes': {
            'a': 'O orgulho genealógico de pertencer a uma nobre linhagem aristocrática de proprietários rurais do semiárido.',
            'b': 'A despersonalização do retirante cuja identidade se dissolve na multidão de indivíduos oprimidos pela mesma precariedade.',
            'c': 'O segredo criminoso do personagem que foge da justiça mudando constantemente de certidão de nascimento.',
            'd': 'A intenção do autor de compor uma paródia engraçada sobre a burocracia dos cartórios e registros paroquiais.',
            'e': 'A adesão de Severino a um movimento messiânico que exigia a renúncia formal a todos os laços de parentesco.'
        },
        'resposta': 'b',
        'explicacao': 'Severino não consegue individualizar-se porque seu nome e sua filiação são comuns a milhares de trabalhadores sertanejos que compartilham as mesmas privações biológicas e sociais.'
    })

    questoes.append({
        'id': 'q27',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Avalie a descrição física dos Severinos feita no auto ("cabeça grande", "ventre crescido", "sangue com pouca tinta"):',
        'opcoes': {
            'a': 'Trata-se de uma fantasia mitológica com seres lendários retirados das fábulas indígenas pré-colombianas.',
            'b': 'Reflete traços caricaturais criados para ridicularizar os hábitos de higiene dos retirantes nos centros urbanos.',
            'c': 'Constitui o registro objetivo e corpóreo das sequelas biológicas da fome crônica, raquitismo e verminose no semiárido.',
            'd': 'Demonstra que as personagens descendiam de uma raça imaginária de gigantes descrita em epopeias clássicas.',
            'e': 'Evidencia o elogio cabralino à compleição atlética dos lavradores sob o calor revigorante do meio-dia.'
        },
        'resposta': 'c',
        'explicacao': 'Cabral traduz a miséria em anatomia factual: a cabeça grande sobre pernas finas denuncia o raquitismo infantil; a barriga dilatada acusa a verminose/esquistossomose; e o sangue fraco marca a anemia endêmica.'
    })

    questoes.append({
        'id': 'q28',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Identifique a desilusão central enfrentada por Severino ao concluir sua caminhada e ingressar na cidade do Recife:',
        'opcoes': {
            'a': 'Constatar que a capital havia sido evacuada devido a uma epidemia repentina de febre tifoide.',
            'b': 'Descobrir que todas as indústrias modernas haviam falido com a quebra da bolsa de valores internacional.',
            'c': 'Perceber que a morte e a indignidade nos mocambos e mangues da cidade repetem a mesma lógica opressora da caatinga.',
            'd': 'Aprender que o porto de embarque marítimo não aceitava passageiros provenientes do interior do Estado.',
            'e': 'Encontrar a cidade condecorando os coronéis do sertão com monumentos públicos na praça matriz.'
        },
        'resposta': 'c',
        'explicacao': 'Severino supunha que o litoral lhes traria redenção e trabalho, mas depara-se no Recife com os mocambos fétidos, a lama das marés e a mesma morte burocrática dos pobres.'
    })

    questoes.append({
        'id': 'q29',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Analise a cena do cemitério de Santo Amaro em Morte e Vida Severina, na qual dois coveiros conversam reservadamente:',
        'opcoes': {
            'a': 'Os coveiros recitam cânticos gregorianos rogando pela salvação imediata das almas no purgatório cristão.',
            'b': 'Eles planejam um levante armado dos operários funerários contra o prefeito da cidade metropolitana.',
            'c': 'Eles lamentam o declínio da mortalidade infantil, que reduziu o número de túmulos encomendados pelas paróquias.',
            'd': 'Os trabalhadores revelam com naturalidade cínica a contabilidade da morte de crianças pobres que alimenta seu ofício.',
            'e': 'Os funcionários descobrem uma mina subterrânea de pedras preciosas enquanto cavam as covas rasas.'
        },
        'resposta': 'd',
        'explicacao': 'O diálogo dos coveiros expõe a crueza social: eles contabilizam friamente os enterros diários de crianças desnutridas dos mocambos, revelando que a morte infantil virou rotina comercial.'
    })

    questoes.append({
        'id': 'q30',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Compreenda a natureza do desfecho ético proposto pelo carpinteiro José ao dialogar com o retirante à beira da ponte:',
        'opcoes': {
            'a': 'Mestre José defende que o espetáculo da própria vida, com sua obstinação teimosa em renovar-se, é a resposta concreta ao sofrimento.',
            'b': 'O artesão assegura que o governo federal assinou um decreto indenizando integralmente os posseiros expulsos.',
            'c': 'O carpinteiro promete que após a morte todos os pobres serão recompensados com riquezas eternas no paraíso.',
            'd': 'O personagem convoca Severino a abandonar o litoral e retornar a pé para a mesma seca da Serra da Costela.',
            'e': 'O trabalhador aconselha o viajante a buscar refúgio em um mosteiro isolado para esquecer as agruras do mundo terreno.'
        },
        'resposta': 'a',
        'explicacao': 'A resposta de mestre José é materialista e vivencial: diante do enigma da dor, não há dogma abstrato, mas o fato bruto de que a vida teima em se fabricar e continuar, mesmo em condições adversas.'
    })

    questoes.append({
        'id': 'q31',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Assinale a alternativa que correlaciona a metáfora da vida como "fábrica que a si mesma se fabrica" com a visão de mundo cabralina:',
        'opcoes': {
            'a': 'O autor desvaloriza o trabalho mecânico moderno e propõe a volta irrestrita ao pastoreio arcaico.',
            'b': 'O escritor adota a concepção platônica de que os homens são marionetes manipuladas pelos deuses celestes.',
            'c': 'A poesia reconhece a dimensão operária, tenaz e autoprodutora da existência material contra o silêncio da aniquilação.',
            'd': 'A obra estabelece que a tecnologia industrial é o único mal responsável pela seca periódica do semiárido.',
            'e': 'O texto afirma que a salvação social depende exclusivamente da mecanização rápida das lavouras de algodão.'
        },
        'resposta': 'c',
        'explicacao': 'Ao usar o termo fabril ("fábrica"), Cabral concebe a existência viva como uma força produtiva operária, uma autoconstrução incessante que triunfa pelo esforço de persistir.'
    })

    questoes.append({
        'id': 'q32',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Observe a evolução do vocábulo "severina" ao longo do auto e indique o sentido novo que ele assume no encerramento da obra:',
        'opcoes': {
            'a': 'Passa de designação de riqueza cafeeira para símbolo de submissão militar na fronteira gaúcha.',
            'b': 'Evolui de um insulto criminal para um título honorífico concedido pelo parlamento imperial brasileiro.',
            'c': 'Permanece exatamente com a mesma conotação negativa de morte inevitável e condenação biológica sem alívio.',
            'd': 'Transmuta-se de sinônimo de escassez e sofrimento em marca da teimosia heroica e indestrutível da vida humana.',
            'e': 'Converte-se em nome de uma nova santa católica aclamada em procissões organizadas pelo clero local.'
        },
        'resposta': 'd',
        'explicacao': 'Se ao longo do auto o adjetivo "severina" qualifica a precariedade, a míngua e a morte antes da hora, no último verso ("mesmo quando é uma vida / severina") eleva-se à dignidade da resistência viva.'
    })

    questoes.append({
        'id': 'q33',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Aponte o contraste estilístico verificável entre a poesia de Ledo Ivo e a poesia construída por João Cabral de Melo Neto:',
        'opcoes': {
            'a': 'Ledo Ivo combina o rigor formal à imaginação transbordante e melancólica, enquanto Cabral pratica uma depuração seca e antilírica.',
            'b': 'Ledo Ivo cultivou exclusivamente o teatro cômico de arena, ao passo que Cabral produziu apenas crônicas de costumes em jornais.',
            'c': 'Ledo Ivo utilizava somente versos livres sem pontuação, enquanto Cabral adotou apenas o soneto clássico alexandrino.',
            'd': 'Ledo Ivo centrou sua produção na temática automobilística moderna, ao passo que Cabral dedicou-se à sátira anticlerical.',
            'e': 'Ledo Ivo recusava qualquer contato com a tradição ibérica, enquanto Cabral traduziu todos os romances de cavalaria espanhóis.'
        },
        'resposta': 'a',
        'explicacao': 'Enquanto Ledo Ivo abria espaço para metáforas neobarrocas, lirismo telúrico alagoano e melancolia, Cabral despojou sua linguagem de efusões emotivas, adotando uma dicção mineral e analítica.'
    })

    questoes.append({
        'id': 'q34',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Determine o preceito ético-estético cabralino que justifica o distanciamento da voz do poeta em relação às suas emoções particulares:',
        'opcoes': {
            'a': 'O poema não deve servir de espelho para as lamúrias do autor, mas expressar com clareza objetiva as coisas do mundo e a dor alheia.',
            'b': 'A carreira de diplomata exigia a assinatura de um termo de sigilo emocional sob pena de exoneração do serviço público exterior.',
            'c': 'A crença de que as emoções individuais enfraquecem a capacidade militar do país durante conflitos geopolíticos internacionais.',
            'd': 'A influência dos romances de ficção científica da época que pregavam a total robotização do cérebro dos escritores.',
            'e': 'A adesão aos manuais acadêmicos parnasianos franceses que proibiam a representação do sofrimento dos trabalhadores da terra.'
        },
        'resposta': 'a',
        'explicacao': 'Cabral formulou o princípio de que o poeta deve calar suas queixas confessionais a fim de focalizar o objeto exterior: não se trata de falar de si, mas de dar voz às coisas e às fraturas do mundo.'
    })

    questoes.append({
        'id': 'q35',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Examine o episódio do velório e enterro do lavrador em Morte e Vida Severina, identificando a crítica sociopolítica ali contida:',
        'opcoes': {
            'a': 'O autor censura os familiares por realizarem despesas excessivas com cortejos fúnebres de luxo nas capitais.',
            'b': 'O texto desmascara a estrutura do latifúndio que nega ao camponês o acesso à terra em vida, concedendo-lhe terra apenas na cova do cemitério.',
            'c': 'O poema elogia a generosidade dos grandes fazendeiros que custeavam os estudos dos filhos dos posseiros assentados.',
            'd': 'O relato acusa os sindicatos urbanos de conspirarem contra o desenvolvimento técnico das ferrovias no Nordeste.',
            'e': 'A peça teatral demonstra que a morte dos trabalhadores agrários decorria unicamente da recusa em consumir remédios alopáticos.'
        },
        'resposta': 'b',
        'explicacao': 'A célebre cena do lavrador ("esta cova em que estás, / com palmos medida, / é a cota menor / que tiraste em vida") denuncia a crueldade do latifúndio, onde a única posse real do camponês é seu túmulo.'
    })

    questoes.append({
        'id': 'q36',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Assinale a repercussão gerada pela encenação de Morte e Vida Severina pelo TUCA em 1965 com músicas de Chico Buarque:',
        'opcoes': {
            'a': 'A peça foi ignorada pelo público e causou o cancelamento temporário dos festivais de teatro universitário do país.',
            'b': 'O espetáculo foi censurado por defender publicamente o retorno da monarquia parlamentarista no Brasil.',
            'c': 'A montagem transformou-se em estrondoso manifesto de arte engajada, vencendo premiações no exterior e inspirando a oposição ao regime militar.',
            'd': 'O espetáculo gerou críticas negativas universais devido à recusa dos atores em utilizar os figurinos tradicionais sertanejos.',
            'e': 'A obra provocou a imediata dissolução da companhia teatral e o banimento das músicas de cantoria nordestina no rádio.'
        },
        'resposta': 'c',
        'explicacao': 'A histórica montagem do TUCA (1965), musicada por Chico Buarque (com canções memoráveis como Funeral de um Lavrador), consagrou a obra no Festival de Nancy e tornou-a símbolo de resistência cultural.'
    })

    questoes.append({
        'id': 'q37',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Indique de que forma o rigor verbal e estrutural de João Cabral serviu de ponte decisiva para a Poesia Concreta de 1956:',
        'opcoes': {
            'a': 'Cabral financiou a compra das máquinas tipográficas alemãs empregadas na publicação dos manifestos concretistas no Rio de Janeiro.',
            'b': 'O tratamento do poema como objeto construído e espacial, livre do discursivismo sentimental, abriu caminho para a vanguarda concreta.',
            'c': 'O poeta pernambucano abandonou as palavras e passou a desenhar histórias em quadrinhos sem texto em revistas populares paulistas.',
            'd': 'Os concretistas adotaram integralmente as regras do soneto camoniano decassílabo defendidas nas conferências de Cabral.',
            'e': 'Cabral convenceu os jovens autores a abandonar o Brasil e fixar residência definitiva nos ateliês de pintura em Paris.'
        },
        'resposta': 'b',
        'explicacao': 'Ao conceber o poema como máquina linguística de palavras e recusa do lirismo efusivo, Cabral antecipou o tratamento do texto como objeto visual e espacial explorado pelos poetas concretos.'
    })

    questoes.append({
        'id': 'q38',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Estabeleça a relação interdisciplinar entre a poética do Engenheiro da Palavra e a arquitetura modernista que culminou em Brasília:',
        'opcoes': {
            'a': 'Ambas as manifestações compartilhavam o ideal do racionalismo construtivo, das linhas limpas, da rejeição ao adorno e do despojamento funcional.',
            'b': 'A arquitetura de Brasília retomou as colunas douradas do estilo rococó, enquanto a poesia de Cabral imitava os sermões jesuíticos.',
            'c': 'Tanto os arquitetos quanto o poeta rejeitavam o uso do concreto e defendiam a construção de edifícios exclusivamente em taipa de pilão.',
            'd': 'A construção da nova capital inspirou Cabral a redigir hinos encomiásticos oficiais para as solenidades do Palácio do Planalto.',
            'e': 'Niemeyer utilizou os poemas de Cabral como manuais de cálculo estrutural para medir a resistência sísmica das fundações urbanas.'
        },
        'resposta': 'a',
        'explicacao': 'O mesmo espírito moderno de economia de meios, racionalidade estrutural e depuração ornamental que orientou os traços de Niemeyer e Costa em Brasília definia o trabalho artesanal de João Cabral.'
    })

    questoes.append({
        'id': 'q39',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Por que Morte e Vida Severina não pode ser caracterizada como uma peça religiosa conservadora de conformismo beato?',
        'opcoes': {
            'a': 'Porque todos os personagens que mencionam santos católicos são mortos pela seca antes da chegada das primeiras chuvas.',
            'b': 'Porque a salvação operada no final não deriva de milagre sobrenatural, mas da solidariedade concreta dos pobres que acolhem a nova vida.',
            'c': 'Porque a peça foi proibida pelo Vaticano e teve seus manuscritos queimados em praça pública pela Inquisição no Recife.',
            'd': 'Porque os retirantes renunciam à fé cristã e convertem-se ao culto dos deuses do panteão nórdico e germânico.',
            'e': 'Porque o autor retirou o subtítulo de auto de Natal após sofrer pressões sindicais de operários grevistas de São Paulo.'
        },
        'resposta': 'b',
        'explicacao': 'Embora use o formato do auto natalino, a salvação da vida se dá na imanência do chão do mocambo: é a chegada das lavadeiras e vizinhos com dádivas simples e a persistência humana que afirmam a vida.'
    })

    questoes.append({
        'id': 'q40',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Identifique a temática nuclear cultivada pelo poeta Mauro Mota dentro do quadro de autores representativos da Geração de 45:',
        'opcoes': {
            'a': 'O louvor futurista da velocidade dos motores de automóveis e a glorificação das metrópoles industriais estrangeiras.',
            'b': 'A denúncia das revoluções socialistas na Europa Oriental por meio de panfletos satíricos rimados.',
            'c': 'A lírica memorialista e elegíaca dedicada à evocação das velhas cidades e casarios coloniais do Nordeste e seus mortos esquecidos.',
            'd': 'A redação de canções medievais de gesta retratando as cruzadas guerreiras travadas na Terra Santa.',
            'e': 'A transcrição de cantos xamânicos gravados durante expedições científicas à bacia do Rio Xingu.'
        },
        'resposta': 'c',
        'explicacao': 'Mauro Mota (1911–1984), autor de Elegias, cultivou uma poesia melancólica, memorialista e sóbria voltada para as paisagens do passado e a decadência dos velhos solares nordestinos.'
    })

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em Etapa 1 e Etapa 2
    # =========================================================================

    questoes.append({
        'id': 'q41',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'No poema "Uma Educação pela Pedra", João Cabral afirma que a pedra educa "de fora para fora" e ensina a "não se gastar, a ser mineral". Analise a dimensão dessa lição estética e ética:',
        'opcoes': {
            'a': 'A pedra personifica o modelo de contenção expressiva e de resistência moral contra o desperdício retórico e a autofagia emocional.',
            'b': 'O poema conclama a sociedade urbana a abandonar a agricultura mecanizada para extrair calhaus nas encostas das montanhas.',
            'c': 'O texto sustenta que os indivíduos devem perder a sensibilidade empática para aceitar passivamente o avanço da miséria agrária.',
            'd': 'A lição da pedra prescreve que a literatura deve imitar os fósseis geológicos por meio do retorno à caligrafia cuneiforme.',
            'e': 'A pedra funciona como metáfora da crueldade divina que condena o ser humano ao silêncio perante os enigmas do cosmos.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Compreender a pedagogia mineral em João Cabral. A pedra não possui sentimento íntimo para projetar no mundo ("não ensina a ninguém a ser pedra"); ela simplesmente existe em sua densidade compacta. O aprendizado "de fora para fora" consiste em assimilar a capacidade de resistir ao atrito sem se desgastar em efusões inúteis.
- **Etapa 2:** Vincular essa pedagogia à linguagem poética. O escritor deve escrever como quem assenta pedras: eliminando adornos fáceis, resistindo ao tempo e mantendo a firmeza ética de não se corromper pela facilidade retórica. A alternativa correta é a letra A.''',
        'etapa1': 'Compreender a pedagogia mineral em João Cabral. A pedra não possui sentimento íntimo para projetar no mundo ("não ensina a ninguém a ser pedra"); ela simplesmente existe em sua densidade compacta. O aprendizado "de fora para fora" consiste em assimilar a capacidade de resistir ao atrito sem se desgastar em efusões inúteis.',
        'etapa2': 'Vincular essa pedagogia à linguagem poética. O escritor deve escrever como quem assenta pedras: eliminando adornos fáceis, resistindo ao tempo e mantendo a firmeza ética de não se corromper pela facilidade retórica. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q42',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Avalie a passagem em que a vida é definida como "fábrica que ela mesma, / teimosamente, se fabrica" em Morte e Vida Severina, confrontando-a com o pensamento materialista do autor:',
        'opcoes': {
            'a': 'Revela que o autor considerava as máquinas a vapor britânicas como entidades espirituais sagradas.',
            'b': 'Articula uma concepção biológica e operária da existência, na qual a vida se autossustenta pela práxis material e pela tenacidade da reprodução.',
            'c': 'Evidencia a intenção do autor de propor a robotização completa dos trabalhadores para anular suas reivindicações trabalhistas.',
            'd': 'Demostra que o desfecho do auto foi adulterado pela censura do governo militar para exaltar o parque industrial nacional.',
            'e': 'Indica que o personagem Severino aceita o suicídio como única solução racional diante da falta de empregos assalariados.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Analisar a construção metafórica cabralina. Cabral afasta qualquer interferência mágica ou consolo metafísico do além. A vida é concebida como processo dinâmico de produção ("fábrica") operado pela própria matéria viva em seu movimento contínuo.
- **Etapa 2:** Relacionar o conceito de autopoiese operária à resolução dramática do poema. A resposta que o carpinteiro oferece a Severino não é uma promessa mística de paraíso, mas a evidência palpável do filho que acabou de nascer no mocambo, confirmando que a vida teima em germinar e resistir. A alternativa correta é a letra B.''',
        'etapa1': 'Analisar a construção metafórica cabralina. Cabral afasta qualquer interferência mágica ou consolo metafísico do além. A vida é concebida como processo dinâmico de produção ("fábrica") operado pela própria matéria viva em seu movimento contínuo.',
        'etapa2': 'Relacionar o conceito de autopoiese operária à resolução dramática do poema. A resposta que o carpinteiro oferece a Severino não é uma promessa mística de paraíso, mas a evidência palpável do filho que acabou de nascer no mocambo, confirmando que a vida teima em germinar e resistir. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q43',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Em O Cão sem Plumas (1950), João Cabral constrói o Rio Capibaribe como elemento central. Analise como o rio atua nessa obra:',
        'opcoes': {
            'a': 'Como cenário paradisíaco de águas límpidas que atrai investidores imobiliários internacionais para a orla marítima.',
            'b': 'Como símbolo mitológico do inferno dantesco habitado por monstros lendários que punem os políticos desonestos.',
            'c': 'Como artéria viva e degradada que encarna a espinha dorsal da espoliação e da sobrevivência dos operários dos mocambos.',
            'd': 'Como barreira intransponível que isolou o Nordeste das trocas comerciais com os demais estados brasileiros.',
            'e': 'Como metáfora dos ideais monárquicos imperiais sepultados sob os manguezais da praia de Boa Viagem.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Examinar a imagem do rio na trilogia fluvial de Cabral. O Capibaribe não é o rio idílico dos poetas árcades; é uma artéria lamacenta que corta a cidade, arrastando detritos urbanos e dejetos da pobreza.
- **Etapa 2:** Identificar a equivalência entre o rio e os homens. O rio e as famílias dos mocambos compartilham a mesma condição de "cão sem plumas": esfolados, invisibilizados e contaminados pela lama do mangue, porém obstinados em sua correnteza rumo ao mar. A alternativa correta é a letra C.''',
        'etapa1': 'Examinar a imagem do rio na trilogia fluvial de Cabral. O Capibaribe não é o rio idílico dos poetas árcades; é uma artéria lamacenta que corta a cidade, arrastando detritos urbanos e dejetos da pobreza.',
        'etapa2': 'Identificar a equivalência entre o rio e os homens. O rio e as famílias dos mocambos compartilham a mesma condição de "cão sem plumas": esfolados, invisibilizados e contaminados pela lama do mangue, porém obstinados em sua correnteza rumo ao mar. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q44',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Em Psicologia da Composição (1947), Cabral postula a rejeição de "tudo o que seja vegetal, frouxo e emotivo". Identifique o projeto poético formulado nesse tratado:',
        'opcoes': {
            'a': 'A prescrição da queima dos livros de botânica nas escolas primárias de Pernambuco.',
            'b': 'A adoção do impressionismo melancólico focado na brevidade passageira do instante lírico.',
            'c': 'A proibição do uso de metáforas em qualquer tipo de texto teatral ou dramatúrgico.',
            'd': 'A afirmação da poesia como construção antinaturalista, fundada no cálculo consciente e na geometria mineral das palavras.',
            'e': 'O retorno aos sonetos quinhentistas baseados na harmonia das esferas celestes de Camões.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Interpretar o conceito do "antivegetal" cabralino. O vegetal cresce de forma desordenada e espontânea; já o mineral e o objeto manufaturado exigem esquadro, corte, argamassa e planejamento consciente.
- **Etapa 2:** Reconhecer a proposta teórica de Cabral. Psicologia da Composição formaliza a passagem definitiva da poesia intuitiva/romântica para a lírica da lucidez: o poema deve ser erguido como uma máquina autônoma pelo cálculo racional do artista. A alternativa correta é a letra D.''',
        'etapa1': 'Interpretar o conceito do "antivegetal" cabralino. O vegetal cresce de forma desordenada e espontânea; já o mineral e o objeto manufaturado exigem esquadro, corte, argamassa e planejamento consciente.',
        'etapa2': 'Reconhecer a proposta teórica de Cabral. Psicologia da Composição formaliza a passagem definitiva da poesia intuitiva/romântica para a lírica da lucidez: o poema deve ser erguido como uma máquina autônoma pelo cálculo racional do artista. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q45',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Analise a desconstrução da identidade individual operada em Morte e Vida Severina, quando o narrador explica a presença de inúmeros "Severinos":',
        'opcoes': {
            'a': 'Serve para demonstrar que todos os habitantes da capitania eram descendentes biológicos diretos de um mesmo fidalgo lusitano.',
            'b': 'Evidencia o desconhecimento dos cartorários coloniais na atribuição de sobrenomes às populações do litoral.',
            'c': 'Ilustra a existência de uma seita secreta de penitentes que abdicavam dos nomes de família para evitar o pagamento de tributos.',
            'd': 'Comprova que a obra constitui uma ficção científica sobre clonagem humana desenvolvida em laboratórios do semiárido.',
            'e': 'Transforma o nome individual em arquétipo coletivo de uma classe social marcada pela espoliação e pela morte uniforme imposta pela seca e pelo latifúndio.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Investigar a passagem da individualidade para a coletividade no texto. Severino busca fixar quem fala, mas esbarra no fato de que dezenas de outros homens partilham o mesmo nome, as mesmas mães Marias e a mesma ascendência de posseiros sob a sesmaria do coronel.
- **Etapa 2:** Compreender a operação sociopoética cabralina. Ao demonstrar que todos possuem a mesma "cabeça grande" e o "mesmo ventre crescido", Cabral converte o retirante específico em porta-voz de toda a classe camponesa deserdada. A alternativa correta é a letra E.''',
        'etapa1': 'Investigar a passagem da individualidade para a coletividade no texto. Severino busca fixar quem fala, mas esbarra no fato de que dezenas de outros homens partilham o mesmo nome, as mesmas mães Marias e a mesma ascendência de posseiros sob a sesmaria do coronel.',
        'etapa2': 'Compreender a operação sociopoética cabralina. Ao demonstrar que todos possuem a mesma "cabeça grande" e o "mesmo ventre crescido", Cabral converte o retirante específico em porta-voz de toda a classe camponesa deserdada. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q46',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Examine o diálogo métrico e rítmico estabelecido entre a redondilha maior de Morte e Vida Severina e a tradição dos cantadores nordestinos:',
        'opcoes': {
            'a': 'Cabral utilizou a redondilha apenas nas estrofes em prosa, abandonando o metro nos diálogos principais.',
            'b': 'O emprego dos heptassílabos resgata a cadência do repente sertanejo e do cordel, conferindo organicidade popular ao auto.',
            'c': 'O ritmo heptassilábico foi imposto pela direção de teatro de São Paulo para baratear os ingressos do espetáculo.',
            'd': 'A redondilha maior era a métrica oficial exigida pelos censores do Ministério da Educação do Estado Novo.',
            'e': 'O autor adotou a redondilha para provar que a literatura erudita não possui nenhuma relação com a cultura oral do povo.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Analisar a escolha do heptassílabo (redondilha maior). O verso de sete sílabas poéticas é a matriz tradicional da cantoria de viola, dos folhetos populares de cordel e dos desafios nordestinos.
- **Etapa 2:** Avaliar a função dessa opção estilística. Ao combinar o rigor formal culto com a métrica da cantoria, Cabral alcançou uma dicção que dialoga diretamente com as raízes culturais da matéria narrada, sem cair no anedotismo caricatural. A alternativa correta é a letra B.''',
        'etapa1': 'Analisar a escolha do heptassílabo (redondilha maior). O verso de sete sílabas poéticas é a matriz tradicional da cantoria de viola, dos folhetos populares de cordel e dos desafios nordestinos.',
        'etapa2': 'Avaliar a função dessa opção estilística. Ao combinar o rigor formal culto com a métrica da cantoria, Cabral alcançou uma dicção que dialoga diretamente com as raízes culturais da matéria narrada, sem cair no anedotismo caricatural. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q47',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'No diálogo dos coveiros do cemitério de Santo Amaro, um deles afirma que a cova para os que vêm da várzea rende bom faturamento. Analise essa mercantilização:',
        'opcoes': {
            'a': 'Expressa uma celebração poética do crescimento dos planos de previdência privada nas cidades nordestinas.',
            'b': 'Indica que a prefeitura do Recife cobrava impostos abusivos sobre as pedras de mármore importadas.',
            'c': 'Expõe como a morte cotidiana dos despossuídos se torna rotina contábil e engrenagem de sobrevivência dentro da burocracia urbana.',
            'd': 'Mostra que os coveiros pertenciam a uma associação filantrópica que doava caixões artesanais às famílias rurais.',
            'e': 'Comprova a superioridade higiênica dos cemitérios da capital em comparação com as covas das cidades sertanejas.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Ler o diálogo dos coveiros com atenção crítica. Os dois coveiros falam do sepultamento dos mortos da beira do rio com a mesma naturalidade com que operários fabris comentam a produção de peças em série.
- **Etapa 2:** Extrair a denúncia sociológica. A cena desnuda a normalização da tragédia social: quando a morte por desnutrição se repete diariamente em escala massiva, ela é despida de comoção e absorvida pela burocracia mercantil da cidade. A alternativa correta é a letra C.''',
        'etapa1': 'Ler o diálogo dos coveiros com atenção crítica. Os dois coveiros falam do sepultamento dos mortos da beira do rio com a mesma naturalidade com que operários fabris comentam a produção de peças em série.',
        'etapa2': 'Extrair a denúncia sociológica. A cena desnuda a normalização da tragédia social: quando a morte por desnutrição se repete diariamente em escala massiva, ela é despida de comoção e absorvida pela burocracia mercantil da cidade. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q48',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Confronte o sonetismo restaurador de nomes como Péricles Eugênio com o antilirismo desmistificador de João Cabral de Melo Neto na Geração de 45:',
        'opcoes': {
            'a': 'Os sonetistas queriam o retorno do verso livre caótico, enquanto Cabral defendia o uso obrigatório das rimas ricas em quartetos e tercetos.',
            'b': 'Ambos os grupos pregavam a fusão imediata da poesia modernista com a música das serestas cariocas do início do século.',
            'c': 'Os sonetistas buscavam a beleza acadêmica pura em moldes clássicos herdados, enquanto Cabral usava o artesanato para construir uma lírica substantiva e cortante.',
            'd': 'Os sonetistas recusavam a gramática normativa da língua, ao passo que Cabral escrevia sonetos no dialeto regional do sertão.',
            'e': 'Ambos os lados defendiam a substituição da literatura impressa pela transmissão oral exclusiva em praças públicas.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Analisar o programa dos restauradores da Revista Brasileira de Poesia. Poetas como Péricles Eugênio viam no retorno às formas fixas (soneto) e à métrica regular um antídoto ao facilitismo de 1922, buscando a harmonia melódica da tradição.
- **Etapa 2:** Confrontar com o projeto cabralino. Cabral também exigia rigor técnico, mas recusava a melodia e o culto parnasiano à beleza estéril; para ele, a forma devia ser uma máquina lúcida capaz de dissecar a matéria áspera do mundo real. A alternativa correta é a letra C.''',
        'etapa1': 'Analisar o programa dos restauradores da Revista Brasileira de Poesia. Poetas como Péricles Eugênio viam no retorno às formas fixas (soneto) e à métrica regular um antídoto ao facilitismo de 1922, buscando a harmonia melódica da tradição.',
        'etapa2': 'Confrontar com o projeto cabralino. Cabral também exigia rigor técnico, mas recusava a melodia e o culto parnasiano à beleza estéril; para ele, a forma devia ser uma máquina lúcida capaz de dissecar a matéria áspera do mundo real. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q49',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Analise a presença de elementos hispânicos como a tourada e o canto flamenco na formação do estilo seco e contido de João Cabral:',
        'opcoes': {
            'a': 'Manifestam o desejo do autor de introduzir touradas na cidade do Recife para aumentar as receitas do turismo municipal.',
            'b': 'Representam um passatempo pitoresco sem relação funcional com a linguagem de seus livros de poesia.',
            'c': 'Evidenciam a preferência do poeta pela literatura cavalheiresca medieval francesa do ciclo arturiano.',
            'd': 'Revelam o arrependimento do diplomata em servir em postos consulares no continente sul-americano.',
            'e': 'Funcionam como emblemas de uma arte baseada no cálculo geométrico, na contenção de gestos perante o perigo e na aspereza vocal sem concessões lacrimosas.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Compreender o significado da tauromaquia e do flamenco em Cabral. O toureiro executa passes com sobriedade estrita, sem gestos desnecessários, em confronto direto com a morte; o cante jondo é uma emissão gutural áspera, sem adocicamentos melódicos.
- **Etapa 2:** Relacionar essa estética à poética do autor. Tanto a arena quanto a garganta flamenca oferecem modelos de rigor, tensão calculada e recusa ao sentimentalismo fácil, confirmando a ética cabralina da contenção. A alternativa correta é a letra E.''',
        'etapa1': 'Compreender o significado da tauromaquia e do flamenco em Cabral. O toureiro executa passes com sobriedade estrita, sem gestos desnecessários, em confronto direto com a morte; o cante jondo é uma emissão gutural áspera, sem adocicamentos melódicos.',
        'etapa2': 'Relacionar essa estética à poética do autor. Tanto a arena quanto a garganta flamenca oferecem modelos de rigor, tensão calculada e recusa ao sentimentalismo fácil, confirmando a ética cabralina da contenção. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q50',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'No desfecho de Morte e Vida Severina, vizinhas e lavadeiras visitam o recém-nascido trazendo presentes materiais rudes (água, jornais, caranguejos). Analise essa cena:',
        'opcoes': {
            'a': 'Mimetiza a adoração dos Reis Magos do presépio tradicional, reelaborando-a a partir da solidariedade concreta da precariedade do mangue.',
            'b': 'Mostra que as moradoras do mocambo pretendiam vender produtos alimentícios estragados aos parentes do carpinteiro.',
            'c': 'Constitui uma sátira aos programas de assistência social criados pelo governo federal no período do pós-guerra.',
            'd': 'Indica que o recém-nascido fora escolhido para liderar uma revolta de pescadores contra o sindicato da cana.',
            'e': 'Denuncia a ausência de médicos obstetras diplomados nos hospitais públicos conveniados de Pernambuco.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Analisar a intertextualidade bíblica da cena. A visitação ao recém-nascido segue a estrutura cenográfica da adoração no presépio de Belém presente nos autos católicos tradicionais.
- **Etapa 2:** Identificar a ressignificação social cabralina. Os presentes trazidos não são ouro, incenso e mirra, mas os elementos materiais da sobrevivência nas palafitas: água limpa, caranguejos pescados e jornais velhos para forrar o berço. A graça do milagre é redefinida como fraternidade dos expropriados. A alternativa correta é a letra A.''',
        'etapa1': 'Analisar a intertextualidade bíblica da cena. A visitação ao recém-nascido segue a estrutura cenográfica da adoração no presépio de Belém presente nos autos católicos tradicionais.',
        'etapa2': 'Identificar a ressignificação social cabralina. Os presentes trazidos não são ouro, incenso e mirra, mas os elementos materiais da sobrevivência nas palafitas: água limpa, caranguejos pescados e jornais velhos para forrar o berço. A graça do milagre é redefinida como fraternidade dos expropriados. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q51',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Examine o emprego de termos minerais e ásperos por João Cabral em contraposição ao vocabulário precioso do parnasianismo decadente:',
        'opcoes': {
            'a': 'Cabral usava termos minerais para demonstrar sua aptidão profissional como geólogo no departamento de minas.',
            'b': 'O vocabulário mineral buscava satisfazer o gosto da elite cafeeira interessada na compra de pedras preciosas lapidadas.',
            'c': 'A escolha de termos como pedra, cal, lâmina e osso ancorava a poesia na resistência material e na denúncia da crueza do real.',
            'd': 'O vocabulário áspero era fruto da incapacidade do autor de memorizar os sonetos dos poetas românticos franceses.',
            'e': 'A poesia de Cabral imitava as bulas de remédios e relatórios estatísticos para evitar o debate literário com seus contemporâneos.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Contrastar os léxicos poéticos. O parnasianismo decorativo privilegiava vasos de porcelana, mármores gregos e joias raras, distanciando a literatura dos conflitos do país.
- **Etapa 2:** Compreender a intenção estética de Cabral. Ao mobilizar substantivos rudes e tácteis (pedra, osso, ferro, lâmina, poeira), Cabral institui uma dicção austera que resiste à evasão e coloca o leitor em contato com a verdade áspera do semiárido. A alternativa correta é a letra C.''',
        'etapa1': 'Contrastar os léxicos poéticos. O parnasianismo decorativo privilegiava vasos de porcelana, mármores gregos e joias raras, distanciando a literatura dos conflitos do país.',
        'etapa2': 'Compreender a intenção estética de Cabral. Ao mobilizar substantivos rudes e tácteis (pedra, osso, ferro, lâmina, poeira), Cabral institui uma dicção austera que resiste à evasão e coloca o leitor em contato com a verdade áspera do semiárido. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q52',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Avalie a passagem do auto em que o lavrador assassinado é velado e se afirma que a morte "de velhice antes dos trinta" era o destino comum na região:',
        'opcoes': {
            'a': 'Reflete uma incorreção censitária dos cartórios que não registravam a certidão de óbito dos maiores de sessenta anos.',
            'b': 'Constitui um elogio lírico à juventude dos camponeses que descansavam cedo dos afazeres agrícolas.',
            'c': 'Trata-se de uma paráfrase satírica das fábulas medievais sobre o sono eterno dos cavaleiros andantes.',
            'd': 'Traduz com lucidez cortante a violência do trabalho extenuante na lavoura que desgastava precocemente a compleição biológica do camponês.',
            'e': 'Comprova que a população do campo se recusava a adotar as normas modernas de segurança no manejo do maquinário agrário.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Analisar o paradoxo verbal "morrer de velhice antes dos trinta anos". Biologicamente, trinta anos é juventude; socialmente, sob o fardo do trabalho no semiárido e da carência alimentar, o corpo do trabalhador envelhecia precocemente.
- **Etapa 2:** Extrair a contundência da crítica. O oxímoro denuncia as condições desumanas impostas pelo sistema fundiário, no qual o organismo do trabalhador rural era esgotado até a ruína antes de atingir a maturidade cronológica. A alternativa correta é a letra D.''',
        'etapa1': 'Analisar o paradoxo verbal "morrer de velhice antes dos trinta anos". Biologicamente, trinta anos é juventude; socialmente, sob o fardo do trabalho no semiárido e da carência alimentar, o corpo do trabalhador envelhecia precocemente.',
        'etapa2': 'Extrair a contundência da crítica. O oxímoro denuncia as condições desumanas impostas pelo sistema fundiário, no qual o organismo do trabalhador rural era esgotado até a ruína antes de atingir a maturidade cronológica. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q53',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Analise a recusa do tom confessional e do derramamento lacrimoso na obra de João Cabral como um imperativo ético diante da tragédia nordestina:',
        'opcoes': {
            'a': 'Cabral acreditava que chorar em público gerava problemas de imagem diplomática perante as embaixadas estrangeiras.',
            'b': 'O autor considerava que as tragédias sociais deviam ser relatadas apenas em tabelas de cálculo atuarial do Ministério da Fazenda.',
            'c': 'O escritor julgava que o melodrama piegas era a única via capaz de despertar a caridade dos latifundiários católicos.',
            'd': 'O poeta defendia que a arte moderna precisava renunciar a qualquer compromisso com a vida dos trabalhadores do campo.',
            'e': 'O autor entendia que lágrimas fáceis anestesiam a consciência, enquanto a linguagem límpida e analítica obriga o leitor a encarar a estrutura injusta do mundo.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Compreender a postura ética cabralina. O sentimentalismo melodramático frequentemente transforma o sofrimento do outro em espetáculo consolador, permitindo que a plateia se alivie com o choro sem se engajar na transformação da realidade.
- **Etapa 2:** Relacionar a lucidez à transformação social. Ao adotar a contenção geométrica e a descrição fática das carências, Cabral recusa o choro frouxo para instaurar a indignação crítica lúcida perante a injustiça estrutural. A alternativa correta é a letra E.''',
        'etapa1': 'Compreender a postura ética cabralina. O sentimentalismo melodramático frequentemente transforma o sofrimento do outro em espetáculo consolador, permitindo que a plateia se alivie com o choro sem se engajar na transformação da realidade.',
        'etapa2': 'Relacionar a lucidez à transformação social. Ao adotar a contenção geométrica e a descrição fática das carências, Cabral recusa o choro frouxo para instaurar a indignação crítica lúcida perante a injustiça estrutural. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q54',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Confronte o soneto clássico metrificado cultivado pelos poetas restauradores de 45 com a estrofe simétrica e espelhada de A Educação pela Pedra:',
        'opcoes': {
            'a': 'Enquanto o soneto restaurador apoia-se em esquemas fixos de rimas sonoras herdadas, o poema cabralino estrutura-se como um bloco geométrico de correspondências conceituais e atrito verbal.',
            'b': 'O soneto de 45 bania o uso de decassílabos, ao passo que Cabral utilizava sonetos alexandrinos rimados em todas as suas publicações.',
            'c': 'O grupo da revista paulista defendia a abolição da métrica clássica, enquanto Cabral restabeleceu os manuais de retórica trovadoresca.',
            'd': 'Ambas as formas ignoravam a estrutura visual do texto, priorizando gravações fonográficas em fitas magnéticas.',
            'e': 'O soneto foi adotado para homenagear os operários fabris, enquanto os poemas minerais de Cabral destinavam-se às festas aristocráticas.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Examinar a forma do soneto praticado na vertente neoclássica de 45. O soneto baseava-se em versos decassílabos, rimas ricas e divisão em dois quartetos e dois tercetos, reverenciando a tradição camoniana e parnasiana.
- **Etapa 2:** Analisar a arquitetura estrófica de A Educação pela Pedra. Cabral monta poemas em estrofes espelhadas (frequentemente dois blocos de tamanho idêntico), onde ideias e substantivos se contrapõem como duas faces de um mesmo bloco de pedra, sem recorrer ao formalismo herdado do passado. A alternativa correta é a letra A.''',
        'etapa1': 'Examinar a forma do soneto praticado na vertente neoclássica de 45. O soneto baseava-se em versos decassílabos, rimas ricas e divisão em dois quartetos e dois tercetos, reverenciando a tradição camoniana e parnasiana.',
        'etapa2': 'Analisar a arquitetura estrófica de A Educação pela Pedra. Cabral monta poemas em estrofes espelhadas (frequentemente dois blocos de tamanho idêntico), onde ideias e substantivos se contrapõem como duas faces de um mesmo bloco de pedra, sem recorrer ao formalismo herdado do passado. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q55',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Examine a interface entre a literatura de João Cabral e a epidemiologia social ao analisar os sintomas físicos descritos na caracterização dos retirantes:',
        'opcoes': {
            'a': 'Cabral reproduziu lendas fantásticas sem qualquer correspondência com o quadro sanitário real do semiárido brasileiro.',
            'b': 'A poesia incorpora elementos clínicos da desnutrição, do raquitismo e da anemia endêmica, convertendo dados biológicos em matéria lírica de denúncia social.',
            'c': 'O texto afirma que a precariedade dos retirantes decorria de mutações genéticas espontâneas provocadas pela radiação solar.',
            'd': 'O autor pretendia aconselhar os sertanejos a recorrerem a simpatias mágicas e orações para curar enfermidades infecciosas graves.',
            'e': 'A peça de teatro foi escrita sob encomenda do departamento de turismo para atrair imigrantes europeus para as lavouras açucareiras.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Reler a caracterização física das personagens em Morte e Vida Severina. A macrocefalia, a magreza das pernas e o ventre distendido traduzem o diagnóstico da desnutrição infantil e da parasitose endêmica no semiárido dos anos 1950.
- **Etapa 2:** Compreender a transmutação poética cabralina. Cabral não recorre a jargões médicos inexpressivos nem a devaneios; ele utiliza a própria anatomia deformada pela carência para construir uma linguagem crua e inquestionável em sua força acusatória. A alternativa correta é a letra B.''',
        'etapa1': 'Reler a caracterização física das personagens em Morte e Vida Severina. A macrocefalia, a magreza das pernas e o ventre distendido traduzem o diagnóstico da desnutrição infantil e da parasitose endêmica no semiárido dos anos 1950.',
        'etapa2': 'Compreender a transmutação poética cabralina. Cabral não recorre a jargões médicos inexpressivos nem a devaneios; ele utiliza a própria anatomia deformada pela carência para construir uma linguagem crua e inquestionável em sua força acusatória. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q56',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Avalie a relevância política e histórica da apresentação de Morte e Vida Severina pelo grupo do TUCA em 1965, durante os primeiros anos da ditadura civil-militar:',
        'opcoes': {
            'a': 'O evento foi patrocinado pelos generais do exército para demonstrar a harmonia entre o teatro católico e a censura institucional.',
            'b': 'A peça teatral foi encenada em latim arcaico para evitar qualquer compreensão por parte dos estudantes universitários.',
            'c': 'A apresentação foi cancelada no ensaio geral porque os atores se recusaram a memorizar os heptassílabos do texto dramático.',
            'd': 'O espetáculo constituiu um fórum de aglutinação e resistência cultural, projetando a voz dos trabalhadores agrários e a denúncia da desigualdade em plena vigência do regime autoritário.',
            'e': 'A produção resultou na imediata condenação do dramaturgo João Cabral pelo Tribunal de Haia por infração aos direitos de autor.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Situar o ano de 1965 no contexto brasileiro. O país vivia sob os desdobramentos do golpe de 1964, com o fechamento do espaço democrático e a perseguição a líderes camponeses (como as Ligas Camponesas no Nordeste).
- **Etapa 2:** Compreender o impacto da montagem do TUCA. Ao levar ao palco a via-crúcis do camponês e o assassinato do posseiro a mando de latifundiários, com melodias cortantes de Chico Buarque, o espetáculo transformou-se em manifesto coletivo de resistência cívica contra a repressão. A alternativa correta é a letra D.''',
        'etapa1': 'Situar o ano de 1965 no contexto brasileiro. O país vivia sob os desdobramentos do golpe de 1964, com o fechamento do espaço democrático e a perseguição a líderes camponeses (como as Ligas Camponesas no Nordeste).',
        'etapa2': 'Compreender o impacto da montagem do TUCA. Ao levar ao palco a via-crúcis do camponês e o assassinato do posseiro a mando de latifundiários, com melodias cortantes de Chico Buarque, o espetáculo transformou-se em manifesto coletivo de resistência cívica contra a repressão. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q57',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Analise a transição conceitual operada por João Cabral que abriu as portas para o Concretismo dos irmãos Campos e Décio Pignatari:',
        'opcoes': {
            'a': 'A defesa irrestrita do soneto alexandrino parnasiano como a forma definitiva da literatura ocidental.',
            'b': 'O abandono da poesia de versos para fundar uma emissora de televisão com transmissões esportivas diárias.',
            'c': 'A promoção de romances de folhetim sentimentais publicados em fascículos colecionáveis no Rio de Janeiro.',
            'd': 'A renúncia expressa a qualquer rigor gramatical em favor de piadas chistosas sem significado textual.',
            'e': 'O deslocamento da poesia entendida como efusão oratória interior para o poema compreendido como estrutura material construída no espaço gráfico.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Investigar a herança cabralina reivindicada pelos poetas concretistas. Augusto de Campos, Haroldo de Campos e Décio Pignatari colocaram João Cabral na linha de evolução da poesia moderna brasileira.
- **Etapa 2:** Identificar a virada estética. Ao despir a poesia do discurso efusivo, linear e melancólico, tratando o poema como engenharia verbal autônoma e arquitetura visual, Cabral estabeleceu a matriz sobre a qual o concretismo levou a forma poética ao limite espacial e tipográfico. A alternativa correta é a letra E.''',
        'etapa1': 'Investigar a herança cabralina reivindicada pelos poetas concretistas. Augusto de Campos, Haroldo de Campos e Décio Pignatari colocaram João Cabral na linha de evolução da poesia moderna brasileira.',
        'etapa2': 'Identificar a virada estética. Ao despir a poesia do discurso efusivo, linear e melancólico, tratando o poema como engenharia verbal autônoma e arquitetura visual, Cabral estabeleceu a matriz sobre a qual o concretismo levou a forma poética ao limite espacial e tipográfico. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q58',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'No último verso de Morte e Vida Severina ("mesmo quando é uma vida / severina"), examine o valor semântico e filosófico da conclusão do auto:',
        'opcoes': {
            'a': 'Afirma a supremacia incontestável da existência viva, cuja tenacidade biológica e capacidade de persistência triunfam sobre o nada e sobre a miséria imposta.',
            'b': 'Representa a resignação fatalista do retirante que desiste de lutar e aceita a opressão social como castigo sagrado dos céus.',
            'c': 'Indica que todos os filhos de carpinteiros deveriam ser batizados compulsoriamente com o nome dos donos dos engenhos de açúcar.',
            'd': 'Comprova o desdém do carpinteiro perante a angústia de Severino, encerrando o diálogo com desprezo irônico.',
            'e': 'Sinaliza a desistência do autor de concluir a peça teatral, delegando ao público o julgamento dos crimes agrários.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Analisar o sentido acumulado da palavra "severina". Ao longo de toda a caminhada, ser severino significou ter pouca terra, pouco sangue, vida miúda e morte rápida.
- **Etapa 2:** Captar a reviravolta filosófica no verso final. Mestre José não oculta a precariedade da criança recém-nascida na palafita ("mesmo quando é uma vida severina"), mas proclama que a própria existência viva, teimosa em sua obstinação de nascer, é a melhor resposta contra o nada. A alternativa correta é a letra A.''',
        'etapa1': 'Analisar o sentido acumulado da palavra "severina". Ao longo de toda a caminhada, ser severino significou ter pouca terra, pouco sangue, vida miúda e morte rápida.',
        'etapa2': 'Captar a reviravolta filosófica no verso final. Mestre José não oculta a precariedade da criança recém-nascida na palafita ("mesmo quando é uma vida severina"), mas proclama que a própria existência viva, teimosa em sua obstinação de nascer, é a melhor resposta contra o nada. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q59',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Considere a célebre aversão de João Cabral de Melo Neto à música tradicional melódica e analise como essa atitude se traduziu na textura acústica de seus poemas:',
        'opcoes': {
            'a': 'Resultou na exclusão total de qualquer ritmo poético, tornando seus textos composições em prosa burocrática comum.',
            'b': 'Conduziu à busca deliberada da dissonância acústica, da rima toante e da sonoridade áspera, recusando o encantamento fácil do canto lírico.',
            'c': 'Obrigou o poeta a musicar todos os seus livros em parceria com instrumentistas clássicos da corte austríaca.',
            'd': 'Provocou o abandono da escrita em língua portuguesa e a redação de tratados em dialetos germânicos da Renânia.',
            'e': 'Impediu que suas obras dramáticas fossem apresentadas em teatros públicos dotados de equipamentos sonoros modernos.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Investigar a relação de Cabral com o som e a música. O autor declarava abertamente sua aversão à melodia açucarada e à canção de embalo romântico, sentindo desconforto físico com a harmonia convencional fácil.
- **Etapa 2:** Analisar as consequências para a escrita. Em sua poesia, o ritmo existe, mas é seco, percussivo, calcado em dissonâncias e rimas toantes imperfeitas. A textura verbal rejeita a melodia que adormece para cultivar o timbre que desperta a atenção mental. A alternativa correta é a letra B.''',
        'etapa1': 'Investigar a relação de Cabral com o som e a música. O autor declarava abertamente sua aversão à melodia açucarada e à canção de embalo romântico, sentindo desconforto físico com a harmonia convencional fácil.',
        'etapa2': 'Analisar as consequências para a escrita. Em sua poesia, o ritmo existe, mas é seco, percussivo, calcado em dissonâncias e rimas toantes imperfeitas. A textura verbal rejeita a melodia que adormece para cultivar o timbre que desperta a atenção mental. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q60',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'geracao-de-45-poesia-joao-cabral-ledotivo',
        'enunciado': 'Sintetize a importância histórica da Geração de 45 para a modernidade literária brasileira, confrontando suas diferentes manifestações estéticas:',
        'opcoes': {
            'a': 'Representou uma regressão sem originalidade que apenas copiou os tratados escolares portugueses do século dezoito.',
            'b': 'Provocou o fim definitivo de qualquer forma de poesia no Brasil devido à preferência unânime pelo romance urbano.',
            'c': 'Consolidou uma maturidade técnica reflexiva que se desdobrou tanto no resgate formal neoclássico quanto na revolução construtivista cabralina que preparou as vanguardas posteriores.',
            'd': 'Restringiu-se à publicação de poemas anedóticos e piadas rápidas em jornais de humor da capital paulista.',
            'e': 'Limitou-se a celebrar as conquistas da expansão cafeeira no Vale do Paraíba por meio de epopeias mitológicas gregas.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Avaliar o panorama geral da Geração de 45. A geração surgiu respondendo à frouxidão que se seguiu ao modernismo heroico, reintroduzindo a consciência crítica sobre o trabalho técnico e artesanal da linguagem.
- **Etapa 2:** Integrar as duas vertentes. Enquanto a vertente restauradora (Ledo Ivo, Mauro Mota) recuperou o domínio formal e métrico das tradições herdadas, a singularidade construtivista de João Cabral inventou uma poética mineral, substantiva e socialmente afiada que abriu novos horizontes para a poesia visual e concreta. A alternativa correta é a letra C.''',
        'etapa1': 'Avaliar o panorama geral da Geração de 45. A geração surgiu respondendo à frouxidão que se seguiu ao modernismo heroico, reintroduzindo a consciência crítica sobre o trabalho técnico e artesanal da linguagem.',
        'etapa2': 'Integrar as duas vertentes. Enquanto a vertente restauradora (Ledo Ivo, Mauro Mota) recuperou o domínio formal e métrico das tradições herdadas, a singularidade construtivista de João Cabral inventou uma poética mineral, substantiva e socialmente afiada que abriu novos horizontes para a poesia visual e concreta. A alternativa correta é a letra C.'
    })

    # =========================================================================
    # FORMATAÇÃO DO DOCUMENTO MARKDOWN
    # =========================================================================

    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "A Poesia da Geração de 45 (João Cabral de Melo Neto, Ledo Ivo e o Debate Estético do Pós-Guerra)"')
    linhas.append('ebook_fonte: "em-lp-c55-obj1-geracao-de-45-poesia-joao-cabral-ledotivo.md"')
    linhas.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Exercícios: A Poesia da Geração de 45, Rigor Construtivo e João Cabral de Melo Neto")
    linhas.append("")

    for i, q in enumerate(questoes, 1):
        if i == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif i == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif i == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        num = f"q{i:02d}"
        linhas.append(f"<!-- id: {num} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append("")
        linhas.append(q['enunciado'])
        linhas.append("")
        for alt in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"- ({alt}) {q['opcoes'][alt]}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {q['resposta']}")
        linhas.append("")
        linhas.append(f"**Explicação:** {q['explicacao']}")
        linhas.append("")
        linhas.append("---")
        linhas.append("")

    linhas.append("## Referências Bibliográficas")
    linhas.append("")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    linhas.append("- CANDIDO, Antonio. *A educação pela noite e outros ensaios*. São Paulo: Ática, 1987. Edição comemorativa: Rio de Janeiro: Ouro sobre Azul, 2011.")
    linhas.append("- IVO, Ledo. *Poesia completa: 1940-2004*. Rio de Janeiro: Topbooks, 2004.")
    linhas.append("- MELO NETO, João Cabral de. *Morte e vida severina e outros poemas em voz alta*. Rio de Janeiro: Autores Reunidos, 1955. Edição comemorativa: Rio de Janeiro: Alfaguara, 2016.")
    linhas.append("- MELO NETO, João Cabral de. *A educação pela pedra*. Rio de Janeiro: Editora do Autor, 1966. Edição comentada: Rio de Janeiro: Alfaguara, 2016.")
    linhas.append("- MELO NETO, João Cabral de. *O cão sem plumas*. Barcelona: Edição do Autor, 1950.")
    linhas.append("- SECCHIN, Antonio Carlos. *João Cabral: a poesia do menos*. 2. ed. São Paulo: Topbooks, 1999.")
    linhas.append("")

    conteudo = "\n".join(linhas)

    draft_path = "temp_draft_lp_em_c55.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho temporário gerado em {draft_path}")

    destino = "content/medio/volume-unico/lingua-portuguesa/cap-55-modernismo-3-fase-poesia-geracao-45/ebooks/em-lp-c55-obj1-geracao-de-45-poesia-joao-cabral-ledotivo-exercicios.md"
    cmd = f"python validador_educamob.py {draft_path} {destino}"
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout)
    if res.returncode != 0:
        print("[ERRO NO VALIDADOR]")
        print(res.stderr)
        raise RuntimeError("Falha na validação do Capítulo 55.")
    else:
        print(f"[SUCESSO] Capítulo 55 validado e homologado em {destino}!")

if __name__ == "__main__":
    gerar_exercicios()

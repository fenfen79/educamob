# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Língua Portuguesa - Ensino Médio - Capítulo 57
Objeto: A Ficção de Clarice Lispector (A Hora da Estrela, A Paixão Segundo G.H., Laços de Família e a Epifania Existencial)
Arquivo: em-lp-c57-obj1-clarice-lispector-hora-da-estrela-paixao-gh-epifania-exercicios.md
"""

import subprocess
import os

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def gerar_exercicios():
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for g in GABARITO_ALVO:
        contagem[g] += 1
    print(f"Distribuição de Gabarito Cap 57: {contagem}")

    questoes = []

    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================

    questoes.append({
        'id': 'q01',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Assinale qual romance de estreia de Clarice Lispector causou forte impacto nas letras nacionais em 1943:',
        'opcoes': {
            'a': 'Perto do Coração Selvagem.',
            'b': 'O Quinze.',
            'c': 'Menino de Engenho.',
            'd': 'Memórias do Cárcere.',
            'e': 'Sagarana.'
        },
        'resposta': 'a',
        'explicacao': 'Publicado em dezembro de 1943, Perto do Coração Selvagem marcou a surpreendente estreia de Clarice Lispector aos dezenove anos, rompendo com o regionalismo documental de sua época.'
    })

    questoes.append({
        'id': 'q02',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Identifique a principal mudança de perspectiva promovida por Clarice Lispector em relação ao Romance de 30:',
        'opcoes': {
            'a': 'A defesa da métrica parnasiana e o elogio das batalhas imperiais na América do Sul.',
            'b': 'O deslocamento da denúncia agrária exterior para a sondagem profunda da subjetividade humana e do fluxo da consciência.',
            'c': 'A substituição da prosa por peças teatrais em versos rimados destinadas a salões aristocráticos.',
            'd': 'O abandono da língua portuguesa para produzir romances exclusivamente no idioma francês.',
            'e': 'A adesão irrestrita aos manifestos futuristas que exaltavam a velocidade dos automóveis esportivos.'
        },
        'resposta': 'b',
        'explicacao': 'Enquanto a Geração de 30 focava no espaço exterior (seca, latifúndio, miséria dos retirantes), Clarice realiza uma descida vertiginosa ao interior da mente, perscrutando as fissuras da consciência.'
    })

    questoes.append({
        'id': 'q03',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Defina o conceito de Epifania na arquitetura narrativa e filosófica de Clarice Lispector:',
        'opcoes': {
            'a': 'Um discurso político oficial proferido por ministros para acalmar populações durante crises econômicas.',
            'b': 'Um plano militar detalhado para a captura de foragidos da justiça nos bairros periféricos.',
            'c': 'Uma revelação súbita e perturbadora do mistério do mundo e do próprio eu, deflagrada por um fato banal do cotidiano.',
            'd': 'Uma fórmula matemática aplicada para calcular a velocidade de escoamento de rios em períodos de chuva.',
            'e': 'Um sonho alegre com entidades celestes que promete riquezas imediatas a pessoas endividadas.'
        },
        'resposta': 'c',
        'explicacao': 'A epifania clariceana é uma iluminação repentina e involuntária: diante de um detalhe corriqueiro, a máscara social da personagem se quebra e a nudez do existir é revelada.'
    })

    questoes.append({
        'id': 'q04',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Indique qual elemento corriqueiro deflagra o choque psicológico da protagonista Ana no conto "Amor":',
        'opcoes': {
            'a': 'O anúncio de um concurso público de datilografia nas páginas dos classificados do jornal.',
            'b': 'A leitura de um livro de poesias românticas esquecido no assento de veludo do vagão de trem.',
            'c': 'A descoberta de uma carta de cobrança esquecida na caixa de correspondência de seu edifício.',
            'd': 'A visão de um homem cego mascando chiclete calmamente na calçada enquanto o bonde transitava.',
            'e': 'O desabamento de uma ponte de madeira durante uma tempestade de verão no centro histórico.'
        },
        'resposta': 'd',
        'explicacao': 'Em "Amor", de Laços de Família, a visão enigmática e sem propósito de um cego mascando chiclete rompe o equilíbrio doméstico pacífico da dona de casa Ana.'
    })

    questoes.append({
        'id': 'q05',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Reconheça o espaço público carioca onde Ana experimenta a visão assustadora da natureza viva e selvagem:',
        'opcoes': {
            'a': 'O cais do porto do Rio de Janeiro entre os guindastes de ferro.',
            'b': 'A praia de Copacabana durante a queima de fogos da passagem de ano.',
            'c': 'O palácio imperial da Quinta da Boa Vista durante um baile oficial.',
            'd': 'A feira de animais domésticos do bairro de São Cristóvão.',
            'e': 'O Jardim Botânico com sua vegetação exuberante, luxuriante e misteriosa.'
        },
        'resposta': 'e',
        'explicacao': 'Após descer desnorteada do bonde, Ana refugia-se no Jardim Botânico, onde o vigor cru e predatório da vida vegetal a coloca em confronto direto com a vastidão do mundo fora de casa.'
    })

    questoes.append({
        'id': 'q06',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Aponte o gesto cortante com que a matriarca Dona Anita reage à sua festa em "Feliz Aniversário":',
        'opcoes': {
            'a': 'Ela distribui os presentes aos netos com um sorriso afetuoso de gratidão.',
            'b': 'Ela cospe secamente no chão, bate o punho na mesa e expressa desprezo pela falsidade dos parentes.',
            'c': 'Ela agradece aos filhos com um poema comovente sobre as alegrias da velhice.',
            'd': 'Ela sopra todas as velas do bolo com alegria e pede uma valsa com o filho primogênito.',
            'e': 'Ela retira-se discretamente para o quarto para rezar uma novena em benefício da família.'
        },
        'resposta': 'b',
        'explicacao': 'Dona Anita cospe no chão e soca a mesa, exteriorizando sua revolta silenciosa contra a hipocrisia e a mediocridade da descendência reunida ao redor de seu aniversário de oitenta e nove anos.'
    })

    questoes.append({
        'id': 'q07',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Mencione a personagem central do romance existencial A Paixão Segundo G.H. (1964):',
        'opcoes': {
            'a': 'Macabéa, jovem datilógrafa alagoana que migrou para o Rio de Janeiro.',
            'b': 'Dona Anita, matriarca enérgica cercada por parentes interesseiros.',
            'c': 'G.H., uma escultora amadora e mulher abastada que reside em uma cobertura em Copacabana.',
            'd': 'Janair, a antiga cozinheira que herda uma casa de campo no interior de São Paulo.',
            'e': 'Laura, jovem dona de casa obcecada em imitar a beleza de rosas vermelhas.'
        },
        'resposta': 'c',
        'explicacao': 'G.H. é a narradora e protagonista da narrativa, uma mulher culta e elegante que vive em um apartamento confortável e passa por um radical processo de despersonalização.'
    })

    questoes.append({
        'id': 'q08',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Descreva o ambiente do apartamento onde se desenrola a quase totalidade de A Paixão Segundo G.H.:',
        'opcoes': {
            'a': 'O salão de festas decorado com móveis coloniais e tapeçarias francesas importadas.',
            'b': 'A biblioteca envidraçada onde a protagonista catalogava enciclopédias de arte moderna.',
            'c': 'A varanda florida de frente para o mar de onde a escultora observava os banhistas.',
            'd': 'O quarto de serviço caiado de branco, despojado e ensolarado da empregada Janair.',
            'e': 'A cozinha industrial equipada com fornos elétricos recém-adquiridos da Europa.'
        },
        'resposta': 'd',
        'explicacao': 'A ação concentra-se no quarto de serviço deixado pela empregada Janair: um quarto inesperadamente limpo, caiado de branco e iluminado pelo sol, onde um guarda-roupa escuro guarda o inseto.'
    })

    questoes.append({
        'id': 'q09',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Assinale o ato culminante e transgressor praticado por G.H. perante a barata partida no armário:',
        'opcoes': {
            'a': 'Ela atira o inseto pela janela do prédio para ser levado pelas ondas da praia.',
            'b': 'Ela queima o armário com álcool para exterminar qualquer vestígio de sujeira no quarto.',
            'c': 'Ela fotografa o inseto para transformá-lo na imagem de capa de seu próximo catálogo de arte.',
            'd': 'Ela chama os porteiros do edifício para realizar a dedetização química imediata do imóvel.',
            'e': 'Ela aproxima a boca do corpo do inseto e ingere um fragmento de sua matéria branca e viscosa.'
        },
        'resposta': 'e',
        'explicacao': 'Em um ritual de despojamento ético e destruição do próprio narcisismo civilizado, G.H. come da polpa branca da barata, realizando uma comunhão com a matéria pura da vida.'
    })

    questoes.append({
        'id': 'q10',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Apresente o narrador fictício masculino construído por Clarice para relatar os fatos de A Hora da Estrela (1977):',
        'opcoes': {
            'a': 'Rodrigo S.M., um escritor burguês em crise reflexiva sobre seu papel ético perante os excluídos.',
            'b': 'Olímpico de Jesus, o operário que narra com orgulho suas conquistas amorosas e profissionais.',
            'c': 'Seu Raimundo, o dono do escritório comercial que lamenta a demissão de sua auxiliar.',
            'd': 'Hans, o estrangeiro rico que conduz um automóvel importado pelas avenidas da capital.',
            'e': 'Mestre José, um carpinteiro da construção civil que assiste ao desenrolar dos fatos na rua.'
        },
        'resposta': 'a',
        'explicacao': 'Clarice criou o narrador fictício Rodrigo S.M., intelectual que expõe sua hesitação, culpa de classe e conflitos éticos ao tentar narrar a existência miserável de Macabéa.'
    })

    questoes.append({
        'id': 'q11',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Identifique a personagem principal da narrativa trágica de A Hora da Estrela:',
        'opcoes': {
            'a': 'Janair, a empregada que desenha a carvão na parede do quarto.',
            'b': 'Madame Carlota, a cartomante de Madureira que lê o futuro no baralho.',
            'c': 'Macabéa, jovem retirante alagoana, órfã, anêmica e datilógrafa no Rio de Janeiro.',
            'd': 'Glória, a jovem carioca que come carne todos os dias e conquista os rapazes.',
            'e': 'Quitéria, a senhora humilde que abriga retirantes feridos na beira da estrada.'
        },
        'resposta': 'c',
        'explicacao': 'Macabéa é a retirante alagoana de dezenove anos, franzina, anêmica e semialfabetizada, cuja trajetória de invisibilidade é o cerne comovente de A Hora da Estrela.'
    })

    questoes.append({
        'id': 'q12',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Mencione os costumes e hábitos singelos que compunham a rotina de Macabéa na cidade do Rio de Janeiro:',
        'opcoes': {
            'a': 'Frequentava bailes em clubes caros e comprava vestidos de festa nas lojas de departamento.',
            'b': 'Passava os fins de semana velejando na baía de Guanabara com amigos do escritório.',
            'c': 'Estudava línguas estrangeiras na biblioteca municipal para prestar concursos públicos federais.',
            'd': 'Comia cachorro-quente barato, tomava café frio adoçado e escutava de noite a Rádio Relógio.',
            'e': 'Almoçava em restaurantes nobres e praticava equitação nas pistas do jóquei clube.'
        },
        'resposta': 'd',
        'explicacao': 'Macabéa vivia de pequenos prazeres compatíveis com sua carência: adorava comer cachorro-quente, tomar café frio com açúcar e ouvir os anúncios e curiosidades da Rádio Relógio.'
    })

    questoes.append({
        'id': 'q13',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Observe a personalidade de Olímpico de Jesus, o namorado de Macabéa:',
        'opcoes': {
            'a': 'Um poeta dedicado e carinhoso que escrevia sonetos líricos para a amada sob a chuva.',
            'b': 'Um médico generoso que cuidava gratuitamente dos doentes da pensão da Rua do Acre.',
            'c': 'Um professor primário que ensinava a jovem alagoana a redigir sem cometer deslizes ortográficos.',
            'd': 'Um diplomata experiente que viajava pelo mundo representando o governo republicano.',
            'e': 'Um operário machista, cruel e arrogante que sonhava em ser deputado e cometeu um assassinato no passado.'
        },
        'resposta': 'e',
        'explicacao': 'Olímpico é um migrante paraibano metalúrgico, agressivo e autoritário; humilha constantemente Macabéa e alimenta pretensões políticas megalomaníacas de tornar-se deputado.'
    })

    questoes.append({
        'id': 'q14',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Aponte a colega de escritório que seduz Olímpico e o afasta definitivamente de Macabéa:',
        'opcoes': {
            'a': 'Glória, jovem carioca encorpada e de pele alva cujo pai trabalha como açougueiro.',
            'b': 'Janair, a antiga trabalhadora que desenhava silhuetas nas paredes caiadas.',
            'c': 'Laura, a dona de casa que recebia tratamentos de repouso em casas de saúde.',
            'd': 'Ana, a mãe de família que fazia compras cotidianas nos mercados do centro.',
            'e': 'Dona Anita, a velha senhora que comemorava seu aniversário cercada por netos.'
        },
        'resposta': 'a',
        'explicacao': 'Glória, carioca esperta, cheia de curvas e alimentada com a carne que o pai açougueiro trazia para casa, atrai Olímpico e passa a namorá-lo, abandonando Macabéa à solidão.'
    })

    questoes.append({
        'id': 'q15',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Determine quem é a cartomante de Madureira que atende Macabéa a conselho da colega de trabalho:',
        'opcoes': {
            'a': 'Quitéria do Morro Azul.',
            'b': 'Madame Carlota, uma ex-prostituta e cafetina que vive de prever o futuro em cartas de tarô.',
            'c': 'Dona Anita da fazenda paulista.',
            'd': 'Maria Deodorina das Veredas.',
            'e': 'Tia Maria da cidade de Maceió.'
        },
        'resposta': 'b',
        'explicacao': 'Madame Carlota é a cartomante procurada por Macabéa; mulher extravagante com passado de meretriz, ela profetiza um futuro glorioso com um pretendente estrangeiro milionário.'
    })

    questoes.append({
        'id': 'q16',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Indique qual veículo atinge Macabéa logo após ela sair esperançosa da residência da cartomante:',
        'opcoes': {
            'a': 'Um caminhão carregado de materiais de construção da prefeitura.',
            'b': 'Uma bicicleta de entregas rápidas de uma padaria do subúrbio.',
            'c': 'Uma carroça de tração animal puxada por cavalos de carga.',
            'd': 'Um reluzente Mercedes-Benz amarelo que foge sem prestar socorro.',
            'e': 'Um bonde elétrico urbano que descarrilou na curva da avenida.'
        },
        'resposta': 'd',
        'explicacao': 'Ao atravessar a rua com o coração transbordando de sonhos, Macabéa é colhida com violência por um enorme Mercedes amarelo, cujo condutor acelera e desaparece na esquina.'
    })

    questoes.append({
        'id': 'q17',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Assinale o pensamento de vaidade ingênua experimentado por Macabéa enquanto sangra na calçada:',
        'opcoes': {
            'a': 'Lamenta ter gasto o dinheiro do almoço na consulta com as cartas de tarô.',
            'b': 'Sente ódio de Olímpico e de Glória por terem roubado suas economias de datilógrafa.',
            'c': 'Teme que o patrão desconte de seu salário os dias de ausência no escritório.',
            'd': 'Pede para ser levada com urgência para a casa de sua tia no interior de Alagoas.',
            'e': 'Sente-se finalmente o centro das atenções de todos, imaginando-se como uma estrela de cinema.'
        },
        'resposta': 'e',
        'explicacao': 'Ao ver as pessoas rodeando seu corpo ensanguentado, Macabéa sente uma vaidade inédita: pela primeira vez na vida ela é olhada, tornando-se, na morte, uma estrela iluminada pelos olhares.'
    })

    questoes.append({
        'id': 'q18',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Examine o tratamento conferido ao tempo nas obras de ficção de Clarice Lispector:',
        'opcoes': {
            'a': 'Privilegia o tempo psicológico e a duração interior em detrimento da ordem cronológica linear do relógio.',
            'b': 'Segue rigorosamente os calendários agrícolas medievais para orientar a colheita dos cereais.',
            'c': 'Estrutura-se com base nos registros do diário oficial do império brasileiro do século dezenove.',
            'd': 'Conta apenas as horas noturnas durante as fases de lua cheia para fins de astrologia.',
            'e': 'Adota uma métrica estritamente linear em que cada capítulo equivale a um ano civil de calendário.'
        },
        'resposta': 'a',
        'explicacao': 'A narrativa clariceana subverte o relógio convencional: o tempo é psicológico, dilatando-se em reflexões interiores ou condensando anos em um único relance epifânico.'
    })

    questoes.append({
        'id': 'q19',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Reconheça o recurso técnico utilizado pela escritora para expor o curso espontâneo dos pensamentos:',
        'opcoes': {
            'a': 'O uso de tabelas com dados estatísticos e percentuais sobre os hábitos dos operários fabris.',
            'b': 'O fluxo de consciência, registrando associações livres, sensações e descontinuidades da mente.',
            'c': 'A redação em estilo telegráfico com códigos numéricos para despachos de alfândega.',
            'd': 'A publicação de cartas anônimas recolhidas das caixas de correio dos consulados europeus.',
            'e': 'A transcrição de depoimentos juramentados tomados perante juízes de direito em audiências criminais.'
        },
        'resposta': 'b',
        'explicacao': 'Clarice emprega o fluxo de consciência (stream of consciousness), captando os saltos e sobressaltos da mente humana antes que a razão os organize em frases gramaticais convencionais.'
    })

    questoes.append({
        'id': 'q20',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Assinale a atitude permanente de Clarice Lispector perante a capacidade comunicativa das palavras:',
        'opcoes': {
            'a': 'Certeza cega de que a gramática normativa tradicional é suficiente para esgotar todos os segredos do cosmos.',
            'b': 'Defesa de que os autores devem utilizar apenas vocabulário técnico retirado de manuais de aviação militar.',
            'c': 'Desconfiança constante sobre a insuficiência da palavra utilitária e busca do silêncio e do instante-já.',
            'd': 'Recomendação de que a poesia moderna seja redigida apenas com termos derivados de línguas orientais.',
            'e': 'Exigência de que todas as frases literárias possuam exatamente dez sílabas poéticas decassílabas.'
        },
        'resposta': 'c',
        'explicacao': 'Clarice viveu o drama da insuficiência da linguagem: as palavras parecem gastas ou limitadas para traduzir a nudez do ser, fazendo com que sua escrita busque o não-dito e o silêncio de trás das frases.'
    })

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================

    questoes.append({
        'id': 'q21',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Estabeleça a diferença de foco entre a prosa regionalista de 1930 e a investigação íntima desenvolvida por Clarice:',
        'opcoes': {
            'a': 'Enquanto 1930 retratava a tragédia social e a terra rústica, Clarice explorou as fraturas da consciência e a vertigem do existir.',
            'b': 'A prosa de 1930 cantava a nobreza dos cavaleiros medievais, enquanto Clarice restringiu-se à crônica de partidas de futebol.',
            'c': 'A literatura de 30 proibia o uso de diálogos falados, ao passo que Clarice compôs roteiros exclusivos para programas de rádio.',
            'd': 'Os autores de 30 negavam a miséria agrária, enquanto Clarice dedicou-se à redação de compêndios de economia bancária.',
            'e': 'Ambas as correntes abandonaram a prosa literária para militar em partidos conservadores monarquistas no Rio de Janeiro.'
        },
        'resposta': 'a',
        'explicacao': 'A Geração de 30 teve vocação sociológica e descritiva voltada para o espaço exterior e a seca; Clarice realizou a virada introspectiva, elegendo a subjetividade como campo supremo de indagação.'
    })

    questoes.append({
        'id': 'q22',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Explique de que forma o termo religioso Epifania foi ressignificado na ficção moderna clariceana:',
        'opcoes': {
            'a': 'Manteve-se idêntico ao milagre eclesiástico cristão no qual santos descem à terra para realizar curas físicas em praça pública.',
            'b': 'Converteu-se em uma revelação existencial laica na qual um objeto comezinho do cotidiano rasga a ilusão da rotina e expõe a crueza do ser.',
            'c': 'Passou a designar um procedimento cirúrgico experimental empregado para tratar distúrbios da memória em idosos.',
            'd': 'Transformou-se em uma saudação militar obrigatória executada por soldados durante os desfiles cívicos da independência.',
            'e': 'Virou sinônimo de uma estratégia mercantil para liquidar estoques encalhados em armazéns de secos e molhados.'
        },
        'resposta': 'b',
        'explicacao': 'Originalmente a manifestação da divindade, a epifania na prosa moderna e laica de Clarice é a manifestação da própria essência da vida em um instante de iluminação provocado por algo ordinário.'
    })

    questoes.append({
        'id': 'q23',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'No livro Laços de Família, determine a crítica subterrânea que Clarice articula sobre a estrutura do lar burguês:',
        'opcoes': {
            'a': 'Elogia a disciplina rígida dos pais que exigem que os filhos trabalhem nas lavouras de fumo desde a infância.',
            'b': 'Recomenda que os governos ampliem os subsídios fiscais para a compra de aparelhos eletrodomésticos importados.',
            'c': 'Desmascara a convivência doméstica como uma gaiola de papéis automáticos e hipócritas que sufoca a liberdade do indivíduo.',
            'd': 'Condena o hábito de celebrar aniversários sob a alegação de que bolos e doces causam prejuízos à saúde da população.',
            'e': 'Afirma que as famílias da classe trabalhadora são moralmente inferiores às famílias abastadas das capitais litorâneas.'
        },
        'resposta': 'c',
        'explicacao': 'Os contos de Laços de Família revelam a fragilidade dos laços afetivos burgueses, onde deveres de boa esposa, mãe perfeita ou parente zeloso funcionam como gaiolas que amortecem a vitalidade autêntica.'
    })

    questoes.append({
        'id': 'q24',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Avalie a perturbação vivenciada por Ana no conto "Amor" ao contemplar a mastigação impassível do cego na calçada:',
        'opcoes': {
            'a': 'Ana sentiu nojo porque o homem sujava a calçada com restos de comida estragada jogada das feiras livres.',
            'b': 'Ela percebeu que o cego era um antigo cobrador de aluguel que viera exigir o pagamento de dívidas do casal.',
            'c': 'A protagonista temeu que o desconhecido roubasse as sacolas de compras que repousavam no assoalho do veículo.',
            'd': 'A mastigação cega expôs o absurdo de um mundo desprovido de sentido aparente, quebrando a harmonia protetora de sua rotina de esposa.',
            'e': 'Ela ficou alegre ao descobrir que o cego realizava truques de mágica para arrecadar moedas dos pedestres.'
        },
        'resposta': 'd',
        'explicacao': 'O cego mastigando o nada sem saber de nada coloca Ana diante do ilogismo da existência. Sua vida organizada e protegida por horários e panelas limpas surge subitamente como uma débil defesa contra o abismo do real.'
    })

    questoes.append({
        'id': 'q25',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Examine o choque de gerações encenado no conto "Feliz Aniversário", considerando a reação da matriarca Dona Anita:',
        'opcoes': {
            'a': 'Os filhos disputam quem cuidará da mãe com mais carinho em suas residências de praia durante os meses de verão.',
            'b': 'A velha senhora chora comovida ao receber uma coroa de flores de tecido bordada por suas noras e bisnetas.',
            'c': 'Os netos renunciam à herança em favor de instituições que cuidam de crianças desamparadas nas favelas cariocas.',
            'd': 'A família festeja com entusiasmo sincero a longevidade da aniversariante, ignorando qualquer questão material ou financeira.',
            'e': 'A mãe fita sua descendência com cólera lúcida, enxergando neles seres acomodados, interesseiros e sem grandeza de espírito.'
        },
        'resposta': 'e',
        'explicacao': 'Dona Anita não se deixa enganar pelos sorrisos e pelas velas do bolo. Com a crueza de quem está perto da morte, ela enxerga a falsidade interesseira dos parentes que apenas aguardam sua partida.'
    })

    questoes.append({
        'id': 'q26',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'No conto "A Imitação da Rosa", analise o dilema da personagem Laura perante a perfeição das rosas que comprou no mercado:',
        'opcoes': {
            'a': 'Laura descobre que as flores continham espinhos venenosos capazes de causar paralisia muscular respiratória imediata.',
            'b': 'A beleza pura e desinteressada das flores seduz sua sensibilidade poética, ameaçando a disciplina obsessiva que mantinha para fingir-se sã.',
            'c': 'A protagonista planejava vender as flores para pagar as consultas com seu médico psiquiatra no centro do Rio.',
            'd': 'O marido a proíbe de cultivar plantas no apartamento para evitar umidade excessiva nas paredes da sala de jantar.',
            'e': 'As flores murcham imediatamente e Laura conclui que foi enganada pelo feirante da praça matriz.'
        },
        'resposta': 'b',
        'explicacao': 'Laura tenta manter-se "curada" sendo a dona de casa metódica exigida pelo marido. Porém, a beleza excessiva das rosas a arrebata, desarmando o autocontrole mecânico e devolvendo-a à vertigem da liberdade lúcida.'
    })

    questoes.append({
        'id': 'q27',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Avalie a surpresa de G.H. ao entrar no quarto da empregada Janair e o que essa reação expõe sobre seu olhar de classe:',
        'opcoes': {
            'a': 'A patroa esperava encontrar o quarto transformado em um depósito clandestino de armas de fogo contrabandeadas.',
            'b': 'A moradora ficou chocada ao constatar que a empregada havia quebrado os azulejos do banheiro privativo.',
            'c': 'Esperando um cômodo caótico e subalterno, depara-se com um espaço branco, limpo e soberano com um desenho que a encara.',
            'd': 'A escultora descobriu que a criada havia deixado cartas de agradecimento pelo aumento salarial concedido no Natal.',
            'e': 'A mulher abastada encontrou o quarto ocupado por novos inquilinos indicados pela imobiliária do edifício.'
        },
        'resposta': 'c',
        'explicacao': 'O preconceito de classe de G.H. é desestabilizado de imediato: o quarto de Janair é solar, branco e austero, e o desenho a carvão na parede sinaliza uma autonomia humana que G.H. não imaginava na serviçal.'
    })

    questoes.append({
        'id': 'q28',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Compreenda a função filosófica do ato de comer a pasta da barata em A Paixão Segundo G.H.:',
        'opcoes': {
            'a': 'Constitui uma terapia biológica nutricional receitada por médicos naturalistas para combater alergias de pele.',
            'b': 'Representa um desafio infantil praticado entre amigos de infância para testar a coragem física nas férias escolares.',
            'c': 'Expressa uma alucinação passageira decorrente da inalação acidental de inseticidas químicos no armário fechado.',
            'd': 'Funciona como um rito sagrado de crucificação do ego burguês e aceitação da matéria viva indiferente do cosmos.',
            'e': 'Simboliza a vitória da civilização tecnológica sobre as pragas rastejantes que infestam as residências litorâneas.'
        },
        'resposta': 'd',
        'explicacao': 'Provar da pasta viva da barata é o gesto extremo de dessacralização do eu civilizado: G.H. abdica da pretensão de superioridade humana e se une à substância impessoal de tudo o que vive no universo.'
    })

    questoes.append({
        'id': 'q29',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Analise a declaração de G.H. ao atingir o zênite de sua travessia mística: "O mundo independe de mim":',
        'opcoes': {
            'a': 'Significa que ela desistiu de administrar suas contas bancárias e transferiu seus bens a parentes distantes.',
            'b': 'Indica que a sociedade moderna deve abolir as leis trabalhistas para promover o enriquecimento dos proprietários de imóveis.',
            'c': 'Evidencia a crença de que as máquinas industriais substituirão integralmente o trabalho intelectual dos artistas plásticos.',
            'd': 'Expressa o arrependimento por não ter participado das eleições municipais para escolher os vereadores da capital.',
            'e': 'Traduz a libertação do antropocentrismo burguês, reconhecendo com serenidade que a existência existe por si mesma.'
        },
        'resposta': 'e',
        'explicacao': 'G.H. supera a ilusão infantil de que o mundo gira ao redor dos desejos ou aflições humanas. O mundo é maior do que nós e independe de nossa compreensão: essa é a paz conquistada pelo despojamento.'
    })

    questoes.append({
        'id': 'q30',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Por que Clarice Lispector recorre à máscara metanarrativa do escritor Rodrigo S.M. em A Hora da Estrela?',
        'opcoes': {
            'a': 'Para problematizar o próprio ato de narrar a miséria alheia a partir do lugar de privilégio do intelectual de classe média alta.',
            'b': 'Porque a legislação de censura do regime militar impunha o uso de pseudônimos masculinos em todos os romances de ficção.',
            'c': 'Para esconder sua identidade feminina e conseguir assinar contratos editoriais mais lucrativos no mercado estrangeiro.',
            'd': 'Porque o autor original havia falecido antes do término dos originais e Clarice foi contratada como copista revisora.',
            'e': 'Para demonstrar que os homens possuem mais talento descritivo do que as mulheres na redação de tragédias sociais.'
        },
        'resposta': 'a',
        'explicacao': 'Rodrigo S.M. permite a Clarice expor as contradições éticas da literatura engajada: o burguês culto que sente culpa por seu conforto e que se debate perante a máquina de escrever ao narrar quem não tem voz.'
    })

    questoes.append({
        'id': 'q31',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Examine o sentimento de culpa de classe manifestado pelo narrador Rodrigo S.M. durante o relato da saga de Macabéa:',
        'opcoes': {
            'a': 'Ele lamenta não ter aprendido a tocar violão clássico para compor marchas carnavalescas de sucesso popular.',
            'b': 'Ele sente remorso por ter adquirido um automóvel importado enquanto os moradores de rua dormiam sob viadutos da cidade.',
            'c': 'Ele confessa sua vergonha por desfrutar de conforto intelectual enquanto uma criatura de seu próprio país vegeta na indigência nua.',
            'd': 'Ele pede perdão por ter reprovado estudantes de literatura em exames finais da universidade metropolitana.',
            'e': 'Ele reconhece que suas críticas em jornais prejudicaram o faturamento de companhias de teatro experimental no Rio.'
        },
        'resposta': 'c',
        'explicacao': 'Rodrigo debate-se o tempo todo com sua condição privilegiada: ele escreve com palavras ricas e toma uísque, enquanto a moça que tenta retratar tem dentes estragados e vive de restos.'
    })

    questoes.append({
        'id': 'q32',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Na caracterização de Macabéa, o narrador afirma: "Ela tinha o que se chama de graça de viver. Não sabia que era desgraçada":',
        'opcoes': {
            'a': 'Mostra que a moça possuía uma herança secreta depositada em contas no exterior e fingia modéstia para não atrair assaltantes.',
            'b': 'Comprova que a retirante sofria de surdez congênita que a impedia de escutar as queixas dos patrões do escritório.',
            'c': 'Indica que a jovem alagoana participava de concursos de beleza nas associações de moradores das zonas periféricas.',
            'd': 'Evidencia a tragédia da alienação radical: a carência é tão profunda que a personagem é privada até da consciência de seu infortúnio.',
            'e': 'Demonstra que a jovem pretendia fundar um movimento humorístico para animar os trabalhadores do porto carioca.'
        },
        'resposta': 'd',
        'explicacao': 'O ponto mais doloroso da denúncia clariceana é que Macabéa não tem sequer a consciência de sua miséria. Ela é tão expropriada de dignidade e educação que supõe que sua vida cinzenta é a única forma possível de ser.'
    })

    questoes.append({
        'id': 'q33',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Analise a relação que Macabéa mantinha com as transmissões sonoras noturnas da Rádio Relógio:',
        'opcoes': {
            'a': 'Ela decorava cotações financeiras da bolsa de valores para aconselhar os investimentos de seu chefe de serviço.',
            'b': 'Ela utilizava as melodias de ópera para adormecer profundamente e evitar pesadelos durante a noite.',
            'c': 'Ela aprendia receitas de alta culinária francesa para cozinhar para os hóspedes da pensão onde morava.',
            'd': 'Ela enviava cartas com sugestões musicais esperando ser sorteada com prêmios em dinheiro nas sextas-feiras.',
            'e': 'Ela consumia anúncios desconexos e fragmentos de curiosidades inúteis, confundindo dados soltos com sabedoria do mundo.'
        },
        'resposta': 'e',
        'explicacao': 'A Rádio Relógio fornece gotas desordenadas de "cultura geral" (curiosidades sobre o imperador Carlos Magno, minutos certos, anúncios comerciais), que Macabéa memoriza deslumbrada como se fossem a chave dos mistérios universais.'
    })

    questoes.append({
        'id': 'q34',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Aponte o contraste revelado nos diálogos de passeio sob a chuva entre Macabéa e Olímpico de Jesus:',
        'opcoes': {
            'a': 'A pureza poética e o espanto ingênuo da moça perante as coisas colidem com o rancor machista e a soberba agressiva do rapaz.',
            'b': 'Ambos conversavam com fluência acadêmica sobre os últimos lançamentos do cinema neorrealista italiano.',
            'c': 'O casal planejava comprar uma fazenda de gado leiteiro nas planícies do vale do Rio Paraíba do Sul.',
            'd': 'O rapaz demonstrava carinho paciente enquanto Macabéa o humilhava exigindo presentes de ouro e brilhantes.',
            'e': 'Ambos mantinham silêncio absoluto para ouvir as recomendações meteorológicas emitidas pelos alto-falantes da praça.'
        },
        'resposta': 'a',
        'explicacao': 'Os encontros do casal são dolorosos: Macabéa faz perguntas inocentes e belas ("você sabe o que é álgebra?"), enquanto Olímpico reage com brutalidade, chamando-a de burra e tentando afirmar uma superioridade vazia.'
    })

    questoes.append({
        'id': 'q35',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Examine o desfecho irônico produzido pelas previsões da cartomante Madame Carlota a respeito do futuro de Macabéa:',
        'opcoes': {
            'a': 'As cartas avisaram que ela seria presa pela polícia na manhã seguinte por falsificação de documentos do escritório.',
            'b': 'A cartomante prometeu riqueza e casamento com um pretendente loiro e rico, mas a realidade entregou o atropelamento fatal na calçada.',
            'c': 'O tarô profetizou que ela se tornaria a herdeira universal de um coronel do sertão de Alagoas.',
            'd': 'As previsões falharam porque Macabéa perdeu o comprovante da consulta durante o trajeto de volta no ônibus.',
            'e': 'A cartomante recusou-se a atender a jovem por perceber nas cartas que a cliente não possuía destino algum a cumprir.'
        },
        'resposta': 'b',
        'explicacao': 'A consulta à cartomante é uma paródia atroz do conto de fadas: Madame Carlota jura que a vida de Macabéa vai virar um conto de príncipes e ouro (Hans, Mercedes, seda); ao sair na rua, o "príncipe" é o Mercedes amarelo que a trucida.'
    })

    questoes.append({
        'id': 'q36',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Determine o sentido da expressão "hora da estrela" atribuída à agonia de Macabéa na sarjeta da avenida:',
        'opcoes': {
            'a': 'Refere-se ao horário de início da sessão noturna dos cinemas de luxo do centro metropolitano.',
            'b': 'Alude à constelação astronômica que guiava os marinheiros na travessia marítima para os portos europeus.',
            'c': 'Indica o momento em que a polícia militar condecora os soldados que se destacaram no policiamento urbano.',
            'd': 'Expressa a terrível ironia social de que somente no instante da morte pública a desvalida invisível atrai os olhares do mundo.',
            'e': 'Representa o horário de pico em que as indústrias desligavam seus motores elétricos para economizar combustível.'
        },
        'resposta': 'd',
        'explicacao': 'O título fecha-se em sarcasmo pungente: a sociedade desumanizada só enxerga a retirante miserável quando seu corpo está arrebentado no chão atraindo curiosos mórbidos. Essa é sua rápida e trágica "hora de estrela".'
    })

    questoes.append({
        'id': 'q37',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Por que A Hora da Estrela refuta a acusação de que a literatura de Clarice seria alienada das urgências políticas brasileiras?',
        'opcoes': {
            'a': 'Porque todos os personagens filiam-se a grêmios estudantis para organizar greves operárias nas linhas férreas.',
            'b': 'Porque o texto reproduz integralmente os estatutos de criação das cooperativas de leite no interior fluminense.',
            'c': 'Porque a narrativa exige a extinção imediata de todos os cargos diplomáticos na administração federal.',
            'd': 'Porque o romance comprova que o analfabetismo funcional é um fenômeno benéfico para a tranquilidade dos trabalhadores rurais.',
            'e': 'Porque expõe com crueza dilacerante a exploração de classe, o preconceito contra os nordestinos e o genocídio social da periferia urbana.'
        },
        'resposta': 'e',
        'explicacao': 'Longe do mero psicologismo descolado do real, A Hora da Estrela é um ataque frontal à indiferença do Brasil urbano contra a fome, a subalternidade e o descarte de milhões de migrantes nordestinos.'
    })

    questoes.append({
        'id': 'q38',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Assinale a convergência temática entre o existencialismo moderno de Jean-Paul Sartre e a prosa de Clarice Lispector:',
        'opcoes': {
            'a': 'O sentimento de vertigem, a náusea perante a contingência da matéria pura e a experiência desestabilizadora da liberdade.',
            'b': 'A exaltação do patriotismo militar imperial e o elogio das cruzadas religiosas europeias medievais.',
            'c': 'A crença cega de que os astros celestes ditam com rigor matemático as escolhas amorosas de todos os cidadãos.',
            'd': 'A proposta de que os homens devem abdicar do pensamento reflexivo para viver como autômatos mecânicos sem emoção.',
            'e': 'A afirmação de que a arte deve limitar-se a ilustrar livros didáticos de gramática normativa para escolas primárias.'
        },
        'resposta': 'a',
        'explicacao': 'Tanto em Sartre quanto em Clarice (em contos de Laços de Família e em A Paixão Segundo G.H.), o sujeito é sacudido pela "náusea": a constatação de que as coisas existem de forma bruta e que as máscaras sociais são frágeis convenções.'
    })

    questoes.append({
        'id': 'q39',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Como a crítica contemporânea (como a filósofa Hélène Cixous) analisa o pioneirismo de Clarice na escrita feminina (*écriture féminine*)?',
        'opcoes': {
            'a': 'Como uma escritora que defendia a obediência cega aos manuais domésticos de conduta de noivas do século dezenove.',
            'b': 'Como uma voz transgressora que libertou a escrita do olhar patriarcal, articulando o corpo, o desejo e a vertigem do sujeito feminino.',
            'c': 'Como uma autora que proibia personagens femininas de expressarem qualquer tipo de emoção ou dúvida íntima.',
            'd': 'Como uma romancista que imitava servilmente os romances açucarados de folhetim publicados nos jornais franceses.',
            'e': 'Como uma ensaísta que negava a existência de diferenças sociais entre os papéis de homens e mulheres nas famílias.'
        },
        'resposta': 'b',
        'explicacao': 'Hélène Cixous consagrou Clarice como modelo supremo de écriture féminine: uma literatura que nasce do corpo, que rasga o discurso masculino racionalista e acolhe o silêncio, a pulsação viva e a alteridade radical.'
    })

    questoes.append({
        'id': 'q40',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Aponte a consagração obtida pela adaptação cinematográfica de A Hora da Estrela dirigida por Suzana Amaral em 1985:',
        'opcoes': {
            'a': 'O filme foi censurado em todos os festivais de cinema da América Latina devido ao uso de canções populares nordestinas.',
            'b': 'A produção teve suas fitas queimadas em praça pública por decisão dos sindicatos de metalúrgicos do ABC paulista.',
            'c': 'A obra conquistou premiações internacionais consagradas, incluindo o Urso de Prata de Melhor Atriz para Marcélia Cartaxo no Festival de Berlim.',
            'd': 'O longa-metragem foi ignorado pelos críticos por trocar o enredo dramático por um musical cômico de teatro de revista.',
            'e': 'O filme faliu a produtora cinematográfica nacional devido à proibição judicial de exibir cenas gravadas na cidade do Rio.'
        },
        'resposta': 'c',
        'explicacao': 'O filme de Suzana Amaral (1985) atingiu enorme consagração mundial, garantindo à atriz paraibana Marcélia Cartaxo o Urso de Prata de Melhor Atriz no Festival Internacional de Cinema de Berlim em 1986.'
    })

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em Etapa 1 e Etapa 2
    # =========================================================================

    questoes.append({
        'id': 'q41',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'No conto "Amor", examine o confronto entre a ordem doméstica de Ana e a visão da natureza no Jardim Botânico:',
        'opcoes': {
            'a': 'A natureza luxuriante e crua do Jardim Botânico desvela uma força viva indiferente aos deveres morais da família, quebrando a ilusão de estabilidade de Ana.',
            'b': 'O passeio no parque comprova que a protagonista sofria de intoxicação química por pesticidas aplicados nas estufas de plantas exóticas.',
            'c': 'A visita ao parque resultou de um plano elaborado com o marido para adquirir mudas ornamentais para o jardim do condomínio.',
            'd': 'A visão das árvores levou a personagem a abandonar os filhos e a ingressar em uma ordem religiosa missionária no exterior.',
            'e': 'A natureza foi descrita como um jardim bucólico inofensivo idêntico aos cenários idílicos dos poetas árcades do século dezoito.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Analisar o simbolismo dos espaços no conto "Amor". O apartamento representa o universo burguês da contenção, dos horários das refeições e da domesticidade regrada; o Jardim Botânico personifica a vida cósmica viva, selvagem, viscosa e pulsante.
- **Etapa 2:** Interpretar a ruptura existencial. Ao penetrar no parque após o susto do cego, Ana percebe que a vida real é violenta, fértil e sem garantias morais prévias. Essa revelação despedaça para sempre a tranquilidade ingênua de sua rotina doméstica. A alternativa correta é a letra A.''',
        'etapa1': 'Analisar o simbolismo dos espaços no conto "Amor". O apartamento representa o universo burguês da contenção, dos horários das refeições e da domesticidade regrada; o Jardim Botânico personifica a vida cósmica viva, selvagem, viscosa e pulsante.',
        'etapa2': 'Interpretar a ruptura existencial. Ao penetrar no parque após o susto do cego, Ana percebe que a vida real é violenta, fértil e sem garantias morais prévias. Essa revelação despedaça para sempre a tranquilidade ingênua de sua rotina doméstica. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q42',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Analise a subversão da eucaristia cristã na cena em que G.H. ingere a matéria branca da barata no armário escuro:',
        'opcoes': {
            'a': 'Trata-se de uma recomendação dos manuais culinários da época para economizar ingredientes na preparação de sobremesas.',
            'b': 'A cena reelabora a comunhão sagrada ao substituir a hóstia pura pelo corpo abjeto do inseto, realizando a reconciliação com a vida primordial e desprovida de atributos humanos.',
            'c': 'O ato constitui um crime de profanação previsto no código canônico e punido com excomunhão solene pela cúria metropolitana.',
            'd': 'A ingestão foi imposta pela empregada Janair como condição para não denunciar os desvios financeiros cometidos pela patroa.',
            'e': 'A personagem ingere a barata por confundi-la com um doce de coco deixado pelos antigos proprietários do apartamento.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Compreender a analogia com o sacramento da comunhão eucarística. Na tradição católica, o fiel ingere o corpo imaculado de Cristo para alcançar a salvação espiritual e a comunhão divina.
- **Etapa 2:** Analisar a subversão operada por Clarice. Em A Paixão Segundo G.H., a comunhão não se dá com o divino etéreo, mas com o que é mais rastejante, desprezado e biológico na criação. Provar da barata é acolher a vida nua sem o filtro do nojo e do preconceito civilizatório. A alternativa correta é a letra B.''',
        'etapa1': 'Compreender a analogia com o sacramento da comunhão eucarística. Na tradição católica, o fiel ingere o corpo imaculado de Cristo para alcançar a salvação espiritual e a comunhão divina.',
        'etapa2': 'Analisar a subversão operada por Clarice. Em A Paixão Segundo G.H., a comunhão não se dá com o divino etéreo, mas com o que é mais rastejante, desprezado e biológico na criação. Provar da barata é acolher a vida nua sem o filtro do nojo e do preconceito civilizatório. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q43',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Examine o paradoxo da linguagem clariceana: como a autora utiliza palavras para capturar aquilo que não pode ser dito?',
        'opcoes': {
            'a': 'Ela empregava dicionários bilíngues de latim e grego clássico para evitar que as frases fizessem sentido para os leitores leigos.',
            'b': 'Ela utilizava fórmulas químicas e equações da termodinâmica para descrever o metabolismo celular dos insetos domésticos.',
            'c': 'A escrita tensiona a própria gramática por meio de elipses, oxímoros e silêncios, usando a palavra para sinalizar o mistério inominável que jaz além do texto.',
            'd': 'A narrativa abandona as letras do alfabeto e passa a imprimir apenas manchas de tinta tipográfica nas páginas dos livros.',
            'e': 'O autor renunciava a qualquer revisão ortográfica sob a alegação de que a mente humana não deve ser controlada pela pontuação.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Investigar o drama linguístico em Clarice Lispector. A palavra foi inventada para o trânsito prático social; por isso, ao tentar nomear o mistério do Ser, a linguagem esbarra em seu limite próprio.
- **Etapa 2:** Compreender a estratégia estilística. Clarice escreve nas frestas da linguagem: suas frases circulam ao redor do indizível, acumulam contradições aparentes e utilizam o ritmo sincopado para que o leitor sinta a vibração do silêncio que as palavras comuns não alcançam. A alternativa correta é a letra C.''',
        'etapa1': 'Investigar o drama linguístico em Clarice Lispector. A palavra foi inventada para o trânsito prático social; por isso, ao tentar nomear o mistério do Ser, a linguagem esbarra em seu limite próprio.',
        'etapa2': 'Compreender a estratégia estilística. Clarice escreve nas frestas da linguagem: suas frases circulam ao redor do indizível, acumulam contradições aparentes e utilizam o ritmo sincopado para que o leitor sinta a vibração do silêncio que as palavras comuns não alcançam. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q44',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Avalie a representação da invisibilidade social de Macabéa na metrópole carioca em A Hora da Estrela:',
        'opcoes': {
            'a': 'Macabéa usava disfarces teatrais para circular anonimamente pelos bairros ricos sem ser abordada pela polícia de vigilância.',
            'b': 'A invisibilidade era fruto de uma doença contagiosa que impedia a jovem de sair de seu quarto na Rua do Acre durante o dia.',
            'c': 'A personagem trabalhava como agente secreta encarregada de espionar as atividades dos escritórios de contabilidade do centro.',
            'd': 'A invisibilidade decorre de uma estrutura urbana e econômica que trata a migrante nordestina pobre como peça descartável e sem humanidade reconhecida.',
            'e': 'A condição invisível de Macabéa foi uma lenda folclórica criada pelas quatro colegas de quarto da pensão para assustar o patrão.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Ler criticamente a inserção de Macabéa na cidade. Ela habita os fundos, o quarto compartilhado com outras quatro mulheres idênticas em carência, ganha menos do que o salário mínimo e digita papéis que nem sempre compreende.
- **Etapa 2:** Analisar a denúncia sociopolítica. A metrópole moderna engole e apaga a subjetividade da trabalhadora pobre; ela não existe para as pessoas que passam correndo na rua, sendo tratada pela máquina urbana como sombra invisível e insignificante. A alternativa correta é a letra D.''',
        'etapa1': 'Ler criticamente a inserção de Macabéa na cidade. Ela habita os fundos, o quarto compartilhado com outras quatro mulheres idênticas em carência, ganha menos do que o salário mínimo e digita papéis que nem sempre compreende.',
        'etapa2': 'Analisar a denúncia sociopolítica. A metrópole moderna engole e apaga a subjetividade da trabalhadora pobre; ela não existe para as pessoas que passam correndo na rua, sendo tratada pela máquina urbana como sombra invisível e insignificante. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q45',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Analise a simbologia do Mercedes-Benz amarelo que atropela Macabéa no desfecho de A Hora da Estrela:',
        'opcoes': {
            'a': 'Representa a velocidade dos transportes coletivos urbanos que beneficiava os trabalhadores das zonas periféricas da cidade.',
            'b': 'Simboliza uma homenagem cívica prestada pelas embaixadas estrangeiras aos migrantes nordestinos que construíram as avenidas.',
            'c': 'Constitui um veículo histórico do museu do automóvel que participava de um desfile de colecionadores em Madureira.',
            'd': 'Indica que o motorista fora contratado pelo patrão Raimundo para se vingar dos constantes erros de datilografia da jovem.',
            'e': 'Encarna a máquina do luxo, da riqueza capitalista e da indiferença da elite que atropela e descarta sem remorso a carne dos despossuídos.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Examinar a caracterização do veículo. Um Mercedes-Benz amarelo cintilante, novo, potente e suntuoso, pertencente à elite econômica que circula em velocidade alheia às calçadas.
- **Etapa 2:** Relacionar o veículo ao destino de Macabéa. O contraste entre a fragilidade desnutrida de Macabéa e o peso mecânico do carro importado resume a crueldade da desigualdade social: a riqueza triunfante esmaga a pobre nordestina e segue acelerando sem prestar socorro. A alternativa correta é a letra E.''',
        'etapa1': 'Examinar a caracterização do veículo. Um Mercedes-Benz amarelo cintilante, novo, potente e suntuoso, pertencente à elite econômica que circula em velocidade alheia às calçadas.',
        'etapa2': 'Relacionar o veículo ao destino de Macabéa. O contraste entre a fragilidade desnutrida de Macabéa e o peso mecânico do carro importado resume a crueldade da desigualdade social: a riqueza triunfante esmaga a pobre nordestina e segue acelerando sem prestar socorro. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q46',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Examine o colapso metanarrativo de Rodrigo S.M. no instante da morte física de Macabéa:',
        'opcoes': {
            'a': 'O narrador comemora o desfecho trágico porque conseguiu vender os direitos da narrativa para estúdios de cinema de Hollywood.',
            'b': 'O narrador bate as mãos no peito, confessa seu desamparo perante a morte real e se cala perante a indiferença do capim crescendo.',
            'c': 'O escritor decide reescrever o final do romance transformando Macabéa na proprietária de uma cadeia de restaurantes no Rio.',
            'd': 'A voz de Rodrigo desaparece para dar lugar ao depoimento gravado dos policiais que atenderam a ocorrência de trânsito.',
            'e': 'O narrador conclui que a morte de Macabéa foi uma punição divina merecida por sua recusa em frequentar cultos religiosos.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Analisar o comportamento do narrador no encerramento da obra. Durante todo o livro, Rodrigo filosofou, exibiu erudição e comentou suas técnicas literárias com certa vaidade amarga.
- **Etapa 2:** Observar o impacto da morte da personagem. Quando Macabéa morre, o artifício literário se desmorona; não há metáfora elegante que repare a destruição de uma vida humana. Restam apenas o silêncio, a culpa do escritor e o capim indiferente da terra. A alternativa correta é a letra B.''',
        'etapa1': 'Analisar o comportamento do narrador no encerramento da obra. Durante todo o livro, Rodrigo filosofou, exibiu erudição e comentou suas técnicas literárias com certa vaidade amarga.',
        'etapa2': 'Observar o impacto da morte da personagem. Quando Macabéa morre, o artifício literário se desmorona; não há metáfora elegante que repare a destruição de uma vida humana. Restam apenas o silêncio, a culpa do escritor e o capim indiferente da terra. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q47',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Analise a dilatação do tempo nos contos de Laços de Família, na qual poucos minutos abrigam uma transformação interior permanente:',
        'opcoes': {
            'a': 'A dilatação decorre do fato de que os personagens sofriam de insônia crônica provocada por problemas de hipertensão arterial.',
            'b': 'O autor acelera os acontecimentos para narrar a história de várias gerações em um único parágrafo sem pontuação regular.',
            'c': 'A narrativa subordina o tempo físico do relógio à intensidade da experiência afetiva e da consciência reflexiva das personagens.',
            'd': 'O recurso visa demonstrar que os relógios mecânicos da década de sessenta atrasavam devido à umidade das capitais litorâneas.',
            'e': 'A dilatação temporal foi imposta pelas editoras para aumentar o número de páginas impressas dos livros de bolso.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Compreender a teoria bergsoniana da duração adotada na prosa modernista. O tempo exterior dos relógios é uniforme e quantitativo; o tempo da mente é qualitativo e fluido.
- **Etapa 2:** Relacionar ao estilo clariceano. Em contos como "Amor" e "A Imitação da Rosa", os acontecimentos físicos externos duram poucos instantes, mas o mergulho na consciência abre abismos temporais nos quais toda a visão de mundo da personagem se reorganiza para sempre. A alternativa correta é a letra C.''',
        'etapa1': 'Compreender a teoria bergsoniana da duração adotada na prosa modernista. O tempo exterior dos relógios é uniforme e quantitativo; o tempo da mente é qualitativo e fluido.',
        'etapa2': 'Relacionar ao estilo clariceano. Em contos como "Amor" e "A Imitação da Rosa", os acontecimentos físicos externos duram poucos instantes, mas o mergulho na consciência abre abismos temporais nos quais toda a visão de mundo da personagem se reorganiza para sempre. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q48',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Examine o papel do desenho a carvão deixado pela empregada Janair na parede do quarto em A Paixão Segundo G.H.:',
        'opcoes': {
            'a': 'Era um projeto arquitetônico para a reforma da cobertura encomendado por um escritório de engenharia civil.',
            'b': 'Tratava-se de um mapa indicando o esconderijo de joias furtadas do quarto da patroa durante as viagens ao exterior.',
            'c': 'Constituía uma assinatura comercial de uma empresa de pintura predial que realizou serviços no condomínio residencial.',
            'd': 'Representa a presença afirmativa da mulher negra e subalterna cuja silhueta altiva desestabiliza a soberba e o narcisismo de G.H.',
            'e': 'Era um desenho infantil deixado por crianças que visitavam o prédio durante as férias de verão.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Analisar a surpresa de G.H. perante o desenho. Janair traçou na parede caiada o contorno em tamanho natural de um homem, de uma mulher e de um cão.
- **Etapa 2:** Interpretar a força do gesto. O desenho a carvão é a afirmação soberana da identidade da empregada, que se recusa a ser uma serva invisível; aquela marca na parede funciona como o primeiro golpe contra a segurança e a superioridade de classe de G.H. A alternativa correta é a letra D.''',
        'etapa1': 'Analisar a surpresa de G.H. perante o desenho. Janair traçou na parede caiada o contorno em tamanho natural de um homem, de uma mulher e de um cão.',
        'etapa2': 'Interpretar a força do gesto. O desenho a carvão é a afirmação soberana da identidade da empregada, que se recusa a ser uma serva invisível; aquela marca na parede funciona como o primeiro golpe contra a segurança e a superioridade de classe de G.H. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q49',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Confronte a pureza ingênua de Macabéa com a degeneração cínica das personagens que a cercam no Rio de Janeiro:',
        'opcoes': {
            'a': 'Macabéa é descrita como uma golpista disfarçada que engana os colegas de trabalho fingindo fragilidade física.',
            'b': 'As personagens da cidade são benfeitores caridosos que abrem mão de seus salários para custear os estudos da alagoana.',
            'c': 'O patrão, o namorado e a amiga são pessoas honestas que se sacrificam para que a jovem retirante tenha sucesso na carreira.',
            'd': 'Macabéa finge ingenuidade apenas para atrair pretendentes ricos nas imediações dos teatros municipais.',
            'e': 'Enquanto os citadinos (Olímpico, Glória, patrão) são oportunistas e cruéis, Macabéa guarda um espanto sagrado e lírico diante da vida.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Examinar os tipos sociais ao redor de Macabéa. Olímpico quer o poder a qualquer custo e não hesita em trair; Glória rouba o namorado da amiga e se alivia com conselhos hipócritas; o patrão quer demiti-la sem indenização.
- **Etapa 2:** Contrastar com a condição de Macabéa. Apesar da fome, da anemia e da ignorância, Macabéa não odeia, não tem inveja e admira as nuvens e as moscas com uma pureza desarmada que acusa a baixeza moral do mundo burguês. A alternativa correta é a letra E.''',
        'etapa1': 'Examinar os tipos sociais ao redor de Macabéa. Olímpico quer o poder a qualquer custo e não hesita em trair; Glória rouba o namorado da amiga e se alivia com conselhos hipócritas; o patrão quer demiti-la sem indenização.',
        'etapa2': 'Contrastar com a condição de Macabéa. Apesar da fome, da anemia e da ignorância, Macabéa não odeia, não tem inveja e admira as nuvens e as moscas com uma pureza desarmada que acusa a baixeza moral do mundo burguês. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q50',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'No clímax de A Hora da Estrela, a golfada de sangue expelida por Macabéa é descrita como "cor de amor perfeito". Analise essa transmutação lírica:',
        'opcoes': {
            'a': 'A autora opera uma sacralização poética do corpo moribundo, transformando a agonia da carne desvalida em triunfo estético de dignidade e amor cósmico.',
            'b': 'Trata-se de uma incorreção hematológica decorrente do desconhecimento da escritora sobre as características do sangue humano.',
            'c': 'A cor das flores decorreu de tintas químicas industriais derramadas pela carga do caminhão momentos antes do atropelamento.',
            'd': 'O narrador zomba cruelmente do sofrimento da personagem, comparando sua agonia física a piadas de circos mambembes.',
            'e': 'A descrição visava satisfazer exigências da censura federal que proibia a representação de acidentes de trânsito em livros de ficção.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Observar o contraste entre a violência do atropelamento e a descrição do sangue. O sangue não é apresentado com nojo ou horror clínico; é adjetivado como "vermelho, muito vermelho, cor de amor perfeito".
- **Etapa 2:** Interpretar a elevação poética do sacrifício. Clarice devolve àquela mulher que nunca foi amada por ninguém a coroa da própria nobreza do existir: em sua hora extrema, o corpo ferido de Macabéa transborda a flor do amor que o mundo lhe recusou. A alternativa correta é a letra A.''',
        'etapa1': 'Observar o contraste entre a violência do atropelamento e a descrição do sangue. O sangue não é apresentado com nojo ou horror clínico; é adjetivado como "vermelho, muito vermelho, cor de amor perfeito".',
        'etapa2': 'Interpretar a elevação poética do sacrifício. Clarice devolve àquela mulher que nunca foi amada por ninguém a coroa da própria nobreza do existir: em sua hora extrema, o corpo ferido de Macabéa transborda a flor do amor que o mundo lhe recusou. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q51',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Estabeleça o diálogo entre a fenomenologia de Edmund Husserl (a *epoché* ou suspensão dos juízos prévios) e a experiência da epifania clariceana:',
        'opcoes': {
            'a': 'Husserl exigia o abandono da filosofia acadêmica para que os estudantes se dedicassem exclusivamente à pintura em aquarela.',
            'b': 'A fenomenologia nega a existência da consciência humana, reduzindo todos os pensamentos a reflexos musculares mecânicos.',
            'c': 'A epifania atua exatamente como a suspensão fenomenológica, paralisando os automatismos cotidianos para que a coisa se revele em seu ser puro.',
            'd': 'Clarice rejeitou a fenomenologia sob a alegação de que a filosofia europeia não possui validade nas regiões tropicais da América.',
            'e': 'O método fenomenológico serviu apenas para calcular a dosagem exata de anestésicos utilizados em hospitais psiquiátricos.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Compreender a epoché husserliana. A redução fenomenológica consiste em colocar as certezas cotidianas e os preconceitos "entre parênteses" para observar o fenômeno exatamente como ele aparece na consciência.
- **Etapa 2:** Correlacionar com a epifania de Clarice. Nas epifanias (o cego, a barata, o ovo), a personagem tem sua visão habitual suspensa de golpe; cessam os julgamentos morais comuns e o mundo surge em sua presença pura, assombrosa e despojada de utilidade prática. A alternativa correta é a letra C.''',
        'etapa1': 'Compreender a epoché husserliana. A redução fenomenológica consiste em colocar as certezas cotidianas e os preconceitos "entre parênteses" para observar o fenômeno exatamente como ele aparece na consciência.',
        'etapa2': 'Correlacionar com a epifania de Clarice. Nas epifanias (o cego, a barata, o ovo), a personagem tem sua visão habitual suspensa de golpe; cessam os julgamentos morais comuns e o mundo surge em sua presença pura, assombrosa e despojada de utilidade prática. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q52',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'No conto "A Imitação da Rosa", analise como a chamada "loucura" de Laura questiona os padrões de sanidade impostos pelo casamento burguês:',
        'opcoes': {
            'a': 'A loucura de Laura era fruto de uma simulação intencional para forçar a partilha dos bens patrimoniais do casal.',
            'b': 'A protagonista sofria de alucinações provocadas pelo consumo excessivo de café nos jantares de recepção social.',
            'c': 'O marido de Laura era um médico alienista que realizava testes experimentais de hipnose clínica em sua esposa.',
            'd': 'A "sanidade" exigida pela sociedade reduzia a mulher à condição de autômato doméstico submisso; a recaída na contemplação das rosas é a revolta poética contra o aprisionamento.',
            'e': 'O desfecho do conto comprova que as doenças mentais das mulheres eram causadas exclusivamente pela falta de exercícios físicos ao ar livre.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Analisar o conceito de "cura" no conto. Para o marido Armando e para a sociedade, estar curada significava arrumar a casa com perfeição, não incomodar ninguém e obedecer sem questionar.
- **Etapa 2:** Interpretar a recaída final. Ao fascinar-se pela beleza inútil e luminosa da rosa, Laura recusa a mediocridade servil do lar; o que os médicos chamam de loucura é, no plano existencial clariceano, a recusa lúcida em aceitar a morte espiritual da servidão burguesa. A alternativa correta é a letra D.''',
        'etapa1': 'Analisar o conceito de "cura" no conto. Para o marido Armando e para a sociedade, estar curada significava arrumar a casa com perfeição, não incomodar ninguém e obedecer sem questionar.',
        'etapa2': 'Interpretar a recaída final. Ao fascinar-se pela beleza inútil e luminosa da rosa, Laura recusa a mediocridade servil do lar; o que os médicos chamam de loucura é, no plano existencial clariceano, a recusa lúcida em aceitar a morte espiritual da servidão burguesa. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q53',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Examine o juízo crítico de Antonio Candido no ensaio "No raiar de Clarice Lispector" ao saudar a estreia da escritora com Perto do Coração Selvagem:',
        'opcoes': {
            'a': 'Candido condenou o romance por não apresentar capítulos em versos decassílabos regulares rimados.',
            'b': 'O crítico aconselhou a autora a abandonar a ficção para dedicar-se à redação de notas sociais em revistas de moda.',
            'c': 'O ensaísta lamentou a ausência de descrições detalhadas da flora amazônica e dos conflitos de fronteira no sul.',
            'd': 'Candido afirmou que a obra era uma cópia inferior dos romances naturalistas de Aluísio Azevedo do século dezenove.',
            'e': 'O crítico reconheceu na jovem autora uma revolução decisiva que elevou a prosa de ficção brasileira à mais alta maturidade psicológica e estilística da literatura ocidental.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Situar o ensaio histórico de Antonio Candido (1944). O crítico consagrado percebeu de imediato que aquele livro de uma jovem estreante não se parecia com nada que se produzia no Brasil.
- **Etapa 2:** Compreender a novidade estética saudada por Candido. Candido destacou que Clarice rompia com o regionalismo pitoresco e com o romance de costume superficial, instaurando uma prosa densa, poética e introspectiva de calibre universal. A alternativa correta é a letra E.''',
        'etapa1': 'Situar o ensaio histórico de Antonio Candido (1944). O crítico consagrado percebeu de imediato que aquele livro de uma jovem estreante não se parecia com nada que se produzia no Brasil.',
        'etapa2': 'Compreender a novidade estética saudada por Candido. Candido destacou que Clarice rompia com o regionalismo pitoresco e com o romance de costume superficial, instaurando uma prosa densa, poética e introspectiva de calibre universal. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q54',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Analise a crítica implícita ao voyeurismo social na cena final em que a multidão cerca o corpo de Macabéa na sarjeta:',
        'opcoes': {
            'a': 'O olhar dos curiosos na rua mimetiza a postura do leitor burguês que contempla o espetáculo da desgraça alheia sem qualquer engajamento moral ou solidariedade real.',
            'b': 'A presença dos populares decorreu da tentativa coletiva de aplicar manobras médicas de ressuscitação cardiorrespiratória na vítima.',
            'c': 'A multidão pretendia proteger a bolsa de mão de Macabéa para devolvê-la aos parentes sobreviventes em Alagoas.',
            'd': 'Os pedestres cantavam hinos religiosos para conduzir a alma da jovem diretamente aos círculos celestes do paraíso.',
            'e': 'O aglomerado de pessoas visava bloquear o tráfego de automóveis para organizar um protesto político contra o preço das passagens de ônibus.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Observar a conduta da roda de curiosos. Ninguém toca em Macabéa; ninguém segura sua mão ou tenta estancar o sangue. As pessoas apenas olham em silêncio, perguntando com mórbida curiosidade se ela morreu ou se ainda respira.
- **Etapa 2:** Extrair a crítica metalinguística de Clarice. O círculo de mirones na calçada é o espelho do próprio leitor da classe média: nós que lemos a história com comoção estética, mas mantemos distância segura da carne sofrida dos miseráveis que cruzam nossas esquinas. A alternativa correta é a letra A.''',
        'etapa1': 'Observar a conduta da roda de curiosos. Ninguém toca em Macabéa; ninguém segura sua mão ou tenta estancar o sangue. As pessoas apenas olham em silêncio, perguntando com mórbida curiosidade se ela morreu ou se ainda respira.',
        'etapa2': 'Extrair a crítica metalinguística de Clarice. O círculo de mirones na calçada é o espelho do próprio leitor da classe média: nós que lemos a história com comoção estética, mas mantemos distância segura da carne sofrida dos miseráveis que cruzam nossas esquinas. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q55',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Avalie a importância da corporeidade e das sensações somáticas (náusea, vômito, tato, gosto) na epistemologia ficcional de Clarice:',
        'opcoes': {
            'a': 'As sensações físicas eram incluídas apenas para chocar os leitores conservadores e provocar escândalos nos jornais da capital.',
            'b': 'O conhecimento do mundo em Clarice não se dá pela via puramente intelectual ou lógica abstrata, mas pela experiência carnal e somática do choque com a matéria.',
            'c': 'O corpo das personagens é retratado de forma estritamente mecânica conforme os modelos biológicos da frenologia do século dezenove.',
            'd': 'As descrições corporais visavam ilustrar tratados médicos sobre os sintomas da desnutrição alimentar nos asilos públicos.',
            'e': 'A escritora negava o valor da mente e afirmava que a literatura devia restringir-se a guias de higiene pessoal e educação sanitária.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Investigar a presença do corpo na prosa clariceana. Não são raciocínios silogísticos que abrem os olhos de Ana, de Laura ou de G.H.; são o coração que dispara, a sacola que arrebenta, a náusea do vômito e o gosto viscoso da matéria.
- **Etapa 2:** Compreender a teoria do conhecimento em Clarice. Para a autora, a verdade mais profunda não cabe nos esquemas conceituais da razão abstrata; a iluminação existencial é encarnada, passando obrigatoriamente pelos arrepios e espasmos da carne viva. A alternativa correta é a letra B.''',
        'etapa1': 'Investigar a presença do corpo na prosa clariceana. Não são raciocínios silogísticos que abrem os olhos de Ana, de Laura ou de G.H.; são o coração que dispara, a sacola que arrebenta, a náusea do vômito e o gosto viscoso da matéria.',
        'etapa2': 'Compreender a teoria do conhecimento em Clarice. Para a autora, a verdade mais profunda não cabe nos esquemas conceituais da razão abstrata; a iluminação existencial é encarnada, passando obrigatoriamente pelos arrepios e espasmos da carne viva. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q56',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Analise a desmistificação do destino operada em A Hora da Estrela pelo contraste entre o discurso de Madame Carlota e o tráfego urbano:',
        'opcoes': {
            'a': 'As previsões do tarô falharam porque a cartomante utilizava um baralho com cartas marcadas por jogadores profissionais.',
            'b': 'A personagem foi atingida pelo veículo porque desobedeceu às recomendações da polícia rodoviária sobre a travessia na faixa de pedestres.',
            'c': 'O atropelamento foi planejado com antecedência por uma associação de moradores para chamar a atenção da imprensa sobre o trânsito.',
            'd': 'O destino radiante prometido pela superstição mercantil é sumariamente aniquilado pela brutalidade cega e factual das engrenagens da cidade capitalista.',
            'e': 'A cartomante previu corretamente que a jovem se tornaria famosa, confirmando a eficácia mágica dos oráculos do subúrbio.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Observar a função da cena de Madureira. Madame Carlota vende ilusão açucarada a quem não tem nada; suas previsões de príncipes e anéis de brilhante alimentam o devaneio de ascensão social.
- **Etapa 2:** Analisar a resposta da realidade. O mundo factual não é regido por cartas mágicas caridosas; as avenidas de asfalto pertencem aos carros velozes e ao capital impiedoso. A promessa mística dissolve-se em segundos sob os pneus do Mercedes-Benz. A alternativa correta é a letra D.''',
        'etapa1': 'Observar a função da cena de Madureira. Madame Carlota vende ilusão açucarada a quem não tem nada; suas previsões de príncipes e anéis de brilhante alimentam o devaneio de ascensão social.',
        'etapa2': 'Analisar a resposta da realidade. O mundo factual não é regido por cartas mágicas caridosas; as avenidas de asfalto pertencem aos carros velozes e ao capital impiedoso. A promessa mística dissolve-se em segundos sob os pneus do Mercedes-Benz. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q57',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Examine a interface biográfica e existencial entre a condição de migrante de Clarice Lispector e o desamparo de suas personagens:',
        'opcoes': {
            'a': 'A autora exigia que todos os seus personagens fossem diplomatas de carreira que viajassem com passaportes da liga das nações.',
            'b': 'A condição de imigrante fez com que a escritora proibisse a circulação de suas obras em cidades fora do estado de Pernambuco.',
            'c': 'A escritora utilizou seus romances para defender a restauração do império dos czares na Europa Oriental após a Segunda Guerra.',
            'd': 'A infância no Nordeste e a perda precoce dos pais fizeram da autora uma defensora do isolamento dos escritores em relação ao público.',
            'e': 'A vivência do exílio infantil, da perda materna e da reconstrução no Brasil forjaram uma aguçada sensibilidade perante o desamparo e a busca de pertencimento.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Recordar a biografia clariceana. Nascida em fuga durante perseguições na Ucrânia, acolhida pelo Nordeste em extrema pobreza e marcada pela morte precoce da mãe, Clarice cresceu conhecendo a fragilidade do acolhimento humano.
- **Etapa 2:** Identificar a ressonância literária. Essa condição de desterro primordial manifesta-se em figuras como Macabéa (estrangeira em sua própria pátria) e G.H. (estrangeira em sua própria identidade), conferindo à sua prosa uma autenticidade comovente no trato da solidão e do desamparo. A alternativa correta é a letra E.''',
        'etapa1': 'Recordar a biografia clariceana. Nascida em fuga durante perseguições na Ucrânia, acolhida pelo Nordeste em extrema pobreza e marcada pela morte precoce da mãe, Clarice cresceu conhecendo a fragilidade do acolhimento humano.',
        'etapa2': 'Identificar a ressonância literária. Essa condição de desterro primordial manifesta-se em figuras como Macabéa (estrangeira em sua própria pátria) e G.H. (estrangeira em sua própria identidade), conferindo à sua prosa uma autenticidade comovente no trato da solidão e do desamparo. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q58',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'No desfecho de A Hora da Estrela, analise as palavras finais de Rodrigo S.M.: "a morte é um instante. E agora... agora resta apenas o silêncio. E o capim crescendo":',
        'opcoes': {
            'a': 'Conclamam a uma reflexão estoica sobre a impessoalidade da natureza que continua a germinar, indiferente à dor e ao extermínio dos indivíduos na engrenagem social.',
            'b': 'Prometem a ressurreição física imediata de Macabéa no final da história como prova de milagres sobrenaturais na cidade do Rio.',
            'c': 'Expressam o arrependimento do narrador por não ter plantado hortas comunitárias nos canteiros centrais da avenida asfaltada.',
            'd': 'Indicam que o escritor abandonou a carreira literária para trabalhar como jardineiro nos cemitérios públicos municipais.',
            'e': 'Constituem uma advertência aos motoristas de automóveis sobre o risco de incêndios na vegetação rasteira durante a seca.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Interpretar os elementos do fechamento da obra. A morte de Macabéa é um fato consumado; as palavras cessam, as teorias calam-se e a imagem que encerra o livro é a do "capim crescendo".
- **Etapa 2:** Extrair o alcance cósmico da conclusão. O capim crescendo sintetiza a marcha inescapável e impessoal da matéria viva. O mundo prossegue em sua rota muda e vegetal, cabendo apenas aos seres humanos a responsabilidade ética de transformar a história antes que a morte silencie todas as vozes. A alternativa correta é a letra A.''',
        'etapa1': 'Interpretar os elementos do fechamento da obra. A morte de Macabéa é um fato consumado; as palavras cessam, as teorias calam-se e a imagem que encerra o livro é a do "capim crescendo".',
        'etapa2': 'Extrair o alcance cósmico da conclusão. O capim crescendo sintetiza a marcha inescapável e impessoal da matéria viva. O mundo prossegue em sua rota muda e vegetal, cabendo apenas aos seres humanos a responsabilidade ética de transformar a história antes que a morte silencie todas as vozes. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q59',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Analise a despersonalização sofrida por G.H. como uma etapa necessária para a dissolução do ego narcísico burguês:',
        'opcoes': {
            'a': 'A despersonalização é uma penalidade jurídica aplicada pelos tribunais civis em processos de falência de empresas comerciais.',
            'b': 'A perda da identidade civilizada anterior desfaz as amarras do orgulho egoísta, permitindo à protagonista aceder à comunhão nua e impessoal com a totalidade viva.',
            'c': 'O processo decorre da amnésia provocada por uma pancada acidental na testa desferida pelo cabo de uma vassoura.',
            'd': 'A protagonista renuncia ao próprio nome para adotar um codinome militar durante treinamentos de tiro na praia.',
            'e': 'A perda de memória da personagem serviu para justificar a anulação de seu testamento em favor de obras filantrópicas.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Compreender o conceito de despersonalização em A Paixão Segundo G.H. G.H. perde o apego ao seu nome, à sua classe, aos seus trajes elegantes e aos julgamentos com que se definia como "pessoa de bem".
- **Etapa 2:** Reconhecer a dimensão ética e espiritual. Essa destruição dolorosa da máscara identitária é o preço a pagar para alcançar o estado de pureza: perder a pose burguesa para redescobrir o vínculo primordial com a vida viva e sagrada que anima toda a matéria. A alternativa correta é a letra B.''',
        'etapa1': 'Compreender o conceito de despersonalização em A Paixão Segundo G.H. G.H. perde o apego ao seu nome, à sua classe, aos seus trajes elegantes e aos julgamentos com que se definia como "pessoa de bem".',
        'etapa2': 'Reconhecer a dimensão ética e espiritual. Essa destruição dolorosa da máscara identitária é o preço a pagar para alcançar o estado de pureza: perder a pose burguesa para redescobrir o vínculo primordial com a vida viva e sagrada que anima toda a matéria. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q60',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'clarice-lispector-hora-da-estrela-paixao-gh-epifania',
        'enunciado': 'Sintetize a revolução operada por Clarice Lispector na ficção brasileira do século vinte, articulando forma e ética:',
        'opcoes': {
            'a': 'Consistiu na reintrodução dos romances pastoris greco-romanos com foco exclusivo nos amores campestres de pastores mitológicos.',
            'b': 'Limitou-se a copiar os esquemas policiais de assassinatos em quartos fechados característicos das novelas de detetive britânicas.',
            'c': 'Revolucionou a literatura ao fundir o experimentalismo sintático mais audaz e a introspecção psicológica radical à denúncia ética da invisibilidade e do desamparo humano.',
            'd': 'Provocou o declínio das vendas de livros no Brasil em virtude da ausência de enredos lineares e de finais felizes convencionais.',
            'e': 'Restringiu-se a manuais de autoajuda sentimental voltados para o aconselhamento de donas de casa das zonas urbanas.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Integrar as inovações formais clariceanas. Clarice quebrou o enredo tradicional, subverteu a cronologia mecânica, instaurou o fluxo de consciência e fez da epifania o motor da narrativa.
- **Etapa 2:** Avaliar o alcance humanista e ético. Longe do mero formalismo decorativo, essa pesquisa estética extrema esteve sempre a serviço de uma compaixão cósmica pelos vulneráveis, expondo a dor de Macabéa, o silêncio de Ana e a busca mística de G.H. como patrimônios imperecíveis da condição humana. A alternativa correta é a letra C.''',
        'etapa1': 'Integrar as inovações formais clariceanas. Clarice quebrou o enredo tradicional, subverteu a cronologia mecânica, instaurou o fluxo de consciência e fez da epifania o motor da narrativa.',
        'etapa2': 'Avaliar o alcance humanista e ético. Longe do mero formalismo decorativo, essa pesquisa estética extrema esteve sempre a serviço de uma compaixão cósmica pelos vulneráveis, expondo a dor de Macabéa, o silêncio de Ana e a busca mística de G.H. como patrimônios imperecíveis da condição humana. A alternativa correta é a letra C.'
    })

    # =========================================================================
    # FORMATAÇÃO DO DOCUMENTO MARKDOWN
    # =========================================================================

    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "A Ficção de Clarice Lispector (A Hora da Estrela, A Paixão Segundo G.H., Laços de Família e a Epifania Existencial)"')
    linhas.append('ebook_fonte: "em-lp-c57-obj1-clarice-lispector-hora-da-estrela-paixao-gh-epifania.md"')
    linhas.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Exercícios: A Prosa Introspectiva e Epifânica de Clarice Lispector")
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
    linhas.append("- CANDIDO, Antonio. *No raiar de Clarice Lispector*. In: *Vários escritos*. 4. ed. São Paulo: Duas Cidades, 2004.")
    linhas.append("- CIXOUS, Hélène. *A hora de Clarice Lispector*. Tradução de Fátima Quintas. Rio de Janeiro: Nova Fronteira, 1999.")
    linhas.append("- LISPECTOR, Clarice. *Laços de família*. Rio de Janeiro: Francisco Alves, 1960. Edição comemorativa: Rio de Janeiro: Rocco, 2020.")
    linhas.append("- LISPECTOR, Clarice. *A paixão segundo G.H.*. Rio de Janeiro: Editora do Autor, 1964. Edição crítica com ensaios: Rio de Janeiro: Rocco, 2020.")
    linhas.append("- LISPECTOR, Clarice. *A hora da estrela*. Rio de Janeiro: José Olympio, 1977. Edição comemorativa comentada: Rio de Janeiro: Rocco, 2020.")
    linhas.append("- NUNES, Benedito. *O drama da linguagem: uma leitura de Clarice Lispector*. São Paulo: Ática, 1989.")
    linhas.append("")

    conteudo = "\n".join(linhas)

    draft_path = "temp_draft_lp_em_c57.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho temporário gerado em {draft_path}")

    destino = "content/medio/volume-unico/lingua-portuguesa/cap-57-modernismo-3-fase-prosa-clarice-lispector/ebooks/em-lp-c57-obj1-clarice-lispector-hora-da-estrela-paixao-gh-epifania-exercicios.md"
    cmd = f"python validador_educamob.py {draft_path} {destino}"
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout)
    if res.returncode != 0:
        print("[ERRO NO VALIDADOR]")
        print(res.stderr)
        raise RuntimeError("Falha na validação do Capítulo 57.")
    else:
        print(f"[SUCESSO] Capítulo 57 validado e homologado em {destino}!")

if __name__ == "__main__":
    gerar_exercicios()

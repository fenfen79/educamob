# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Língua Portuguesa - Ensino Médio - Capítulo 61
Objeto: A Literatura Periférica e Afro-Brasileira Contemporânea (Conceição Evaristo, Carolina Maria de Jesus, Itamar Vieira Junior, Ferréz e Saraus da Periferia)
Arquivo: em-lp-c61-obj1-literatura-marginal-periferica-conceicao-evaristo-geovani-exercicios.md
"""

import subprocess
import os

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def gerar_exercicios():
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for g in GABARITO_ALVO:
        contagem[g] += 1
    print(f"Distribuição de Gabarito Cap 61: {contagem}")

    questoes = []

    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================

    questoes.append({
        'id': 'q01',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Assinale o título do clássico diário de Carolina Maria de Jesus, publicado em 1960, que retratou o cotidiano de fome e sobrevivência na favela do Canindé:',
        'opcoes': {
            'a': 'Quarto de Despejo: Diário de uma Favelada.',
            'b': 'Becos da Memória.',
            'c': 'Capão Pecado.',
            'd': 'Torto Arado.',
            'e': 'O Sol na Cabeça.'
        },
        'resposta': 'a',
        'explicacao': 'Quarto de Despejo (1960), descoberto pelo jornalista Audálio Dantas, reuniu os diários que Carolina escrevia em cadernos recolhidos do lixo, tornando-se sucesso editorial mundial.'
    })

    questoes.append({
        'id': 'q02',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Indique a escritora e professora brasileira que criou o conceito de "Escrevivência" e publicou livros aclamados como "Ponciá Vicêncio" e "Olhos D\'Água":',
        'opcoes': {
            'a': 'Clarice Lispector.',
            'b': 'Conceição Evaristo.',
            'c': 'Lygia Fagundes Telles.',
            'd': 'Rachel de Queiroz.',
            'e': 'Cecília Meireles.'
        },
        'resposta': 'b',
        'explicacao': 'Conceição Evaristo é a criadora do conceito de Escrevivência, fundindo escrita, vivência e sobrevivência da mulher negra em obras fundamentais de nossa literatura.'
    })

    questoes.append({
        'id': 'q03',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Aponte o romance de Itamar Vieira Junior ambientado na fazenda Água Negra, na Chapada Diamantina, que narra a saga das irmãs Bibiana e Belonísia:',
        'opcoes': {
            'a': 'Vidas Secas.',
            'b': 'Grande Sertão: Veredas.',
            'c': 'Torto Arado.',
            'd': 'O Cortiço.',
            'e': 'Menino de Engenho.'
        },
        'resposta': 'c',
        'explicacao': 'Torto Arado (2019), romance laureado com os Prêmios LeYa, Jabuti e Oceanos, acompanha a trajetória das irmãs Bibiana e Belonísia em uma comunidade quilombola baiana.'
    })

    questoes.append({
        'id': 'q04',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Identifique o escritor paulista associado ao Capão Redondo que liderou o movimento da Literatura Marginal no início dos anos 2000, autor de "Capão Pecado":',
        'opcoes': {
            'a': 'Machado de Assis.',
            'b': 'Monteiro Lobato.',
            'c': 'Oswald de Andrade.',
            'd': 'Ferréz.',
            'e': 'Guimarães Rosa.'
        },
        'resposta': 'd',
        'explicacao': 'Ferréz (pseudônimo de Reginaldo Ferreira da Silva) é um dos fundadores do movimento da Literatura Marginal e autor dos romances Capão Pecado e Manual Prático do Ódio.'
    })

    questoes.append({
        'id': 'q05',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual sarau pioneiro foi criado em 2001 pelo poeta Sérgio Vaz no bar do Zé Batidão, na zona sul de São Paulo, tornando-se referência cultural das periferias?',
        'opcoes': {
            'a': 'Semana de Arte Moderna.',
            'b': 'Academia Brasileira de Letras.',
            'c': 'Sociedade dos Homens de Letras.',
            'd': 'Clube dos Poetas Românticos.',
            'e': 'Sarau da Cooperifa.'
        },
        'resposta': 'e',
        'explicacao': 'O Sarau da Cooperifa (Cooperativa Cultural da Periferia), fundado por Sérgio Vaz no bar do Zé Batidão, revolucionou a cena literária ao levar a poesia para a comunidade periférica.'
    })

    questoes.append({
        'id': 'q06',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No livro "Quarto de Despejo", como Carolina Maria de Jesus desenvolve a metáfora entre os cômodos de uma casa e a divisão da cidade de São Paulo?',
        'opcoes': {
            'a': 'Considera a favela o jardim florido onde as famílias nobres descansam nos finais de semana.',
            'b': 'Compara o centro rico à sala de visitas e a favela ao quarto de despejo, onde a cidade esconde os pobres e o lixo.',
            'c': 'Afirma que todas as ruas e bairros formam um salão de baile harmonioso e sem preconceito social.',
            'd': 'Descreve as avenidas comerciais como cozinhas industriais destinadas a alimentar toda a população de graça.',
            'e': 'Define os casarões aristocráticos como depósitos vazios desprovidos de móveis ou pessoas abastadas.'
        },
        'resposta': 'b',
        'explicacao': 'Carolina compara a cidade rica à "sala de visitas" enfeitada da burguesia e a favela do Canindé ao "quarto de despejo", o cômodo dos fundos onde se jogam as sobras e o sofrimento.'
    })

    questoes.append({
        'id': 'q07',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual sensação sinestésica e visual marcante Carolina Maria de Jesus utilizava para descrever a intensidade da fome em seus diários?',
        'opcoes': {
            'a': 'Uma sensação azul e serena como a brisa fresca da madrugada.',
            'b': 'Uma claridade verde como as folhas das matas preservadas.',
            'c': 'A cor amarela do mundo, que faz a vista escurecer e perder a luz.',
            'd': 'Um tom prateado reluzente como o brilho das moedas de metal.',
            'e': 'Uma sombra branca e calma que acalma os pensamentos aflitos.'
        },
        'resposta': 'c',
        'explicacao': 'Carolina escreveu: "A fome é a coisa mais amarela do mundo... Quando eu estou com fome, tudo diante dos meus olhos fica amarelo e perde a luz", traduzindo a fraqueza física em cor.'
    })

    questoes.append({
        'id': 'q08',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Como se define teoricamente o conceito de "Escrevivência" formulado por Conceição Evaristo?',
        'opcoes': {
            'a': 'A redação mecânica de manuais de informática destinados a indústrias automobilísticas.',
            'b': 'A cópia de sonetos barrocos portugueses sem alteração vocabular ou crítica social.',
            'c': 'A transcrição burocrática de atas de audiências de cartórios judiciais civis.',
            'd': 'A escrita que nasce do corpo, da vivência e da sobrevivência da mulher negra na sociedade.',
            'e': 'A produção de contos policiais cômicos ambientados nas cortes aristocráticas europeias.'
        },
        'resposta': 'd',
        'explicacao': 'Escrevivência é a junção entre escrita, vivência e sobrevivência, expressando a voz, as memórias e a ancestralidade de mulheres negras que enfrentaram a opressão e recriam o mundo pela arte.'
    })

    questoes.append({
        'id': 'q09',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'De acordo com a declaração célebre de Conceição Evaristo, qual é a principal finalidade da escrevivência perante as estruturas opressoras da sociedade?',
        'opcoes': {
            'a': 'Oferecer diversão leve para que os latifundiários relaxem após os leilões de gado.',
            'b': 'Ensinar regras gramaticais clássicas aos diplomatas das capitais do litoral.',
            'c': 'Compor cantigas de ninar para acalmar o sono dos proprietários de imóveis de luxo.',
            'd': 'Incentivar o esquecimento das injustiças cometidas durante o período da escravidão.',
            'e': 'Não adormecer os da casa-grande, mas sim acordá-los de seus sonos injustos.'
        },
        'resposta': 'e',
        'explicacao': 'Conceição afirma: "A nossa escrevivência não é para adormecer os da casa-grande, e sim para acordá-los de seus sonos injustos", destacando a função política e descolonizadora de sua escrita.'
    })

    questoes.append({
        'id': 'q10',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Assinale o título do livro de contos de Conceição Evaristo em que uma filha tenta resgatar a lembrança da cor dos olhos de sua mãe idosa:',
        'opcoes': {
            'a': 'Olhos D\'Água.',
            'b': 'Pedaços da Fome.',
            'c': 'Casa de Alvenaria.',
            'd': 'Diário de Bitita.',
            'e': 'Manual Prático do Ódio.'
        },
        'resposta': 'a',
        'explicacao': 'Olhos D\'Água (2014) reúne contos marcantes sobre a vida das populações negras e periféricas, incluindo o conto homônimo sobre a busca afetiva pela cor dos olhos maternos.'
    })

    questoes.append({
        'id': 'q11',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual é o culto religioso sincrético praticado na fazenda Água Negra em "Torto Arado", conduzido pelo curador Zeca Chapéu Grande?',
        'opcoes': {
            'a': 'Santo Daime.',
            'b': 'Xamanismo ártico.',
            'c': 'Jarê.',
            'd': 'Budismo tibetano.',
            'e': 'Ortodoxia grega.'
        },
        'resposta': 'c',
        'explicacao': 'O Jarê é uma manifestação religiosa sincrética exclusiva da Chapada Diamantina (Bahia), que une tradições iorubás, bantas, xamanismo caboclo e catolicismo popular.'
    })

    questoes.append({
        'id': 'q12',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No romance "Torto Arado", que acontecimento trágico na infância com a faca da avó Donana sela o destino das irmãs Bibiana e Belonísia?',
        'opcoes': {
            'a': 'Uma das meninas fere gravemente a visão e passa a depender de bengala.',
            'b': 'A mala de couro da avó é extraviada no fundo de um poço artesiano abandonado.',
            'c': 'A faca é roubada por garimpeiros forasteiros que chegam em comitivas armadas.',
            'd': 'Uma das meninas decepa a própria língua com a lâmina afiada e perde a capacidade de falar.',
            'e': 'As irmãs decidem fugir juntas para o litoral da Bahia na mesma noite do acidente.'
        },
        'resposta': 'd',
        'explicacao': 'Ao provarem a lâmina prateada guardada na mala de Donana, uma das irmãs decepa a língua; a partir daí, uma torna-se a voz da outra em um pacto de cumplicidade indissolúvel.'
    })

    questoes.append({
        'id': 'q13',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Por que os donos da fazenda Água Negra proibiam os trabalhadores de construir casas de alvenaria e tijolos, permitindo apenas barro e palha?',
        'opcoes': {
            'a': 'Porque a argila de alvenaria provocava reações alérgicas nas crianças da comunidade.',
            'b': 'Porque os proprietários desejavam doar mansões de mármore construídas na sede da fazenda.',
            'c': 'Porque não havia fábricas de tijolos na região nordestina durante o século vinte.',
            'd': 'Porque as casas de barro eram consideradas patrimônio artístico protegido por tombamento federal.',
            'e': 'Para impedir que a construção definitiva gerasse direito de posse ou usucapião sobre o solo.'
        },
        'resposta': 'e',
        'explicacao': 'A proibição de erguer casas de alvenaria era um instrumento deliberado de opressão senhorial: a habitação precária de taipa reforçava a condição de "moradores de favor" descartáveis.'
    })

    questoes.append({
        'id': 'q14',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual escritor carioca contemporâneo nascido na favela da Rocinha despontou com a aclamada coletânea de contos "O Sol na Cabeça" (2018)?',
        'opcoes': {
            'a': 'Geovani Martins.',
            'b': 'Lima Barreto.',
            'c': 'Monteiro Lobato.',
            'd': 'Graciliano Ramos.',
            'e': 'Rubem Fonseca.'
        },
        'resposta': 'a',
        'explicacao': 'Geovani Martins (1991–) estreou com enorme sucesso com O Sol na Cabeça, retratando com verve e ritmo a vivência, a linguagem e as dores da juventude dos morros cariocas.'
    })

    questoes.append({
        'id': 'q15',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No romance "Ponciá Vicêncio", de Conceição Evaristo, qual elemento ancestral liga a protagonista às tradições de sua família de artesãos?',
        'opcoes': {
            'a': 'A coleção de tecidos de seda importados de navios ingleses.',
            'b': 'A modelagem do barro com o qual seus antepassados criavam louças e figuras expressivas.',
            'c': 'O relógio de ouro com correntes herdado de negociantes das minas.',
            'd': 'A escritura cartorial de terras férteis localizada na orla marítima.',
            'e': 'Os instrumentos musicais de orquestra barroca utilizados em catedrais.'
        },
        'resposta': 'b',
        'explicacao': 'O barro é o elo material e espiritual da linhagem de Ponciá: sua família modelava o barro no campo, e é a reconexão com essa matéria que restaura sua memória e dignidade.'
    })

    questoes.append({
        'id': 'q16',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual professora e pesquisadora da UnB demonstrou em pesquisas estatísticas que mais de 90% dos autores publicados no Brasil no século XX eram homens brancos?',
        'opcoes': {
            'a': 'Marilena Chaui.',
            'b': 'Lélia Gonzalez.',
            'c': 'Sueli Carneiro.',
            'd': 'Regina Dalcastagnè.',
            'e': 'Djamila Ribeiro.'
        },
        'resposta': 'd',
        'explicacao': 'Regina Dalcastagnè coordenou pesquisas fundamentais na UnB sobre a homogeneidade do perfil dos autores e personagens no cânone editorial brasileiro do século XX.'
    })

    questoes.append({
        'id': 'q17',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual entidade espiritual do Jarê assume a voz narrativa na terceira parte de "Torto Arado", intitulada "Rio de Sangue"?',
        'opcoes': {
            'a': 'Iansã guerreira dos trovões.',
            'b': 'Oxóssi caçador das matas.',
            'c': 'Xangô rei da justiça.',
            'd': 'Iemanjá mãe das águas salgadas.',
            'e': 'Santa Rita Pescadeira.'
        },
        'resposta': 'e',
        'explicacao': 'Na terceira parte do romance, a entidade encantada Santa Rita Pescadeira toma a voz da narrativa, selando a vingança ancestral e a justiça coletiva em Água Negra.'
    })

    questoes.append({
        'id': 'q18',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual era o ofício manual diário desempenhado por Carolina Maria de Jesus nas ruas de São Paulo para sustentar a si e a seus filhos?',
        'opcoes': {
            'a': 'Catadora de papel, papelão e sucata de ferro-velho.',
            'b': 'Operária de tecelagem industrial têxtil mecanizada.',
            'c': 'Caixa de banco em agências do centro financeiro.',
            'd': 'Datilógrafa em escritórios de advocacia criminal.',
            'e': 'Costureira em ateliês de alta costura da alta sociedade.'
        },
        'resposta': 'a',
        'explicacao': 'Carolina sobreviveu anos recolhendo papel e ferro-velho nas ruas de São Paulo, encontrando nos sacos de lixo os cadernos velhos onde registrou seus diários imortais.'
    })

    questoes.append({
        'id': 'q19',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Como se denomina o formato de batalha de poesia falada e autoral, avaliada por júri popular sem adereços cênicos, que se multiplicou pelas periferias do país?',
        'opcoes': {
            'a': 'Roda de choro instrumental.',
            'b': 'Poetry Slam.',
            'c': 'Gala de balé neoclássico.',
            'd': 'Concerto de cordas de câmara.',
            'e': 'Festival de ópera de salão.'
        },
        'resposta': 'b',
        'explicacao': 'O Poetry Slam (ou slam poetry) é uma batalha de poesia autoral falada, na qual poetas têm até três minutos para declamar textos próprios avaliados por um júri da plateia.'
    })

    questoes.append({
        'id': 'q20',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Assinale a obra de Conceição Evaristo que narra de forma coral o drama coletivo da remoção forçada de uma favela condenada à demolição:',
        'opcoes': {
            'a': 'A Hora da Estrela.',
            'b': 'Clara dos Anjos.',
            'c': 'Becos da Memória.',
            'd': 'O Cortiço.',
            'e': 'Insubmissas Lágrimas de Mulheres.'
        },
        'resposta': 'c',
        'explicacao': 'Becos da Memória (2006) retrata a vida, as memórias e a dor da remoção de uma favela em Belo Horizonte através de personagens inesquecíveis como Maria-Nova e Tio Seferino.'
    })

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================

    questoes.append({
        'id': 'q21',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Em contraste com a literatura tradicional que retratava os pobres e negros como personagens secundários ou caricatos, o que caracteriza a Literatura Periférica contemporânea?',
        'opcoes': {
            'a': 'Os próprios sujeitos marginalizados assumem a autoria e o protagonismo, narrando suas realidades a partir de suas vivências e visões de mundo.',
            'b': 'A exigência de que todas as narrativas sejam revisadas por comitês aristocráticos de academias de letras metropolitanas.',
            'c': 'A proibição do uso de qualquer vocabulário coloquial ou referência aos problemas sociais dos bairros populares.',
            'd': 'A decisão de situar os enredos exclusivamente em cidades medievais do norte europeu sem ligação com o Brasil.',
            'e': 'A exclusão de temas relacionados ao preconceito racial, desigualdade econômica e lutas por moradia digna.'
        },
        'resposta': 'a',
        'explicacao': 'A literatura periférica desconstrói a tutela discursiva: negros, mulheres e moradores das quebradas passam de objetos narrados a sujeitos plenos da escrita.'
    })

    questoes.append({
        'id': 'q22',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Na linguagem poética de Carolina Maria de Jesus em "Quarto de Despejo", por que a associação da fome com a "cor amarela" alcança grande impacto expressivo?',
        'opcoes': {
            'a': 'Porque homenageia as bandeiras douradas dos impérios absolutistas da história mundial.',
            'b': 'Porque traduz a debilidade fisiológica extrema da inanição em experiência visual perturbadora que altera o mundo ao redor.',
            'c': 'Porque celebra a prosperidade dos comerciantes que acumulavam alimentos em feiras livres.',
            'd': 'Porque reproduz uma expressão de tratados de física óptica utilizados em universidades do exterior.',
            'e': 'Porque buscava suavizar a gravidade da miséria urbana com termos decorativos inofensivos.'
        },
        'resposta': 'b',
        'explicacao': 'A cor amarela da fome é uma imagem sinestésica que materializa o desfalecimento real provocado pela falta crônica de alimentos, fazendo com que o mundo perca o brilho e a vida.'
    })

    questoes.append({
        'id': 'q23',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual distinção fundamental separa a "Escrevivência" de Conceição Evaristo da autobiografia individualista burguesa tradicional?',
        'opcoes': {
            'a': 'A escrevivência busca exaltar trajetórias de enriquecimento financeiro em bancos e empresas de comércio.',
            'b': 'A autobiografia tradicional é coletiva, enquanto a escrevivência trata unicamente de ambições vaidosas de uma pessoa isolada.',
            'c': 'A escrevivência é uma escrita coletiva e ancestral na qual a experiência pessoal se torna canal da memória e da luta de todo um povo.',
            'd': 'A escrevivência exige que o escritor assine documentos em cartórios renunciando a qualquer reflexão política.',
            'e': 'A autobiografia tradicional recusa a gramática normativa para imitar exclusivamente os ritmos de danças populares.'
        },
        'resposta': 'c',
        'explicacao': 'A escrevivência não é solilóquio do ego burguês: a trajetória pessoal da autora acolhe e reverbera o destino coletivo, a sabedoria ancestral e a resistência das mulheres negras.'
    })

    questoes.append({
        'id': 'q24',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Como o romance "Torto Arado" problematiza a situação dos trabalhadores rurais negros no Brasil após a assinatura da Lei Áurea de 1888?',
        'opcoes': {
            'a': 'Afirma que a abolição garantiu distribuição imediata de terras e moradias de alvenaria a todas as famílias negras do campo.',
            'b': 'Mostra que os coronéis cederam suas fazendas para a criação de cooperativas agrícolas autônomas sem cobrança de juros.',
            'c': 'Demonstra que os camponeses preferiram abandonar as lavouras para residir como funcionários concursados em Brasília.',
            'd': 'Revela que a abolição formal manteve a servidão no campo, onde trabalhadores trabalhavam de graça em troca de plantar roças de subsistência.',
            'e': 'Sustenta que as famílias de Água Negra viviam em harmonia salarial plena com os administradores da fazenda.'
        },
        'resposta': 'd',
        'explicacao': 'Torto Arado escancara a farsa da abolição: no século XX, os trabalhadores de Água Negra continuavam submetidos a trabalho não remunerado para o coronel em troca da permissão de erguer barracos de taipa.'
    })

    questoes.append({
        'id': 'q25',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual é o impacto transformador promovido pelos Saraus da Periferia, como a Cooperifa, na vida comunitária das quebradas urbanas?',
        'opcoes': {
            'a': 'Promovem a segregação dos jovens e impedem o acesso a qualquer livro impresso no território nacional.',
            'b': 'Incentivam a substituição da biblioteca escolar por máquinas caça-níqueis em bares e armazéns.',
            'c': 'Obrigam os frequentadores a pagar ingressos caros em moeda estrangeira para ouvir conferências em inglês.',
            'd': 'Proíbem a declamação de poesias que tratem das dores e aspirações reais dos trabalhadores da região.',
            'e': 'Democratizam o acesso à leitura e à escrita, transformando bares em polos de formação cidadã, autoestima e cidadania.'
        },
        'resposta': 'e',
        'explicacao': 'Os saraus de periferia subverteram o espaço de lazer popular: levaram livros e declamações para onde o povo está, gerando poetas locais e resgatando a autoestima das comunidades.'
    })

    questoes.append({
        'id': 'q26',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No romance "Ponciá Vicêncio", de que maneira o trabalho com o barro ancestral atua na trajetória psicológica da protagonista?',
        'opcoes': {
            'a': 'Serve apenas como atividade comercial lucrativa para exportar louças decorativas para feiras de arte contemporânea.',
            'b': 'Funciona como âncora de cura e reconexão com suas raízes familiares, resgatando a protagonista do vazio identitário e da mudez na cidade.',
            'c': 'Provoca o afastamento definitivo de Ponciá em relação à mãe e ao irmão, que continuam no campo.',
            'd': 'Obriga a jovem a trabalhar como operária em fábricas de cerâmica industrial na zona portuária.',
            'e': 'Leva a personagem a renegar sua herança afro-brasileira para buscar a aceitação da classe dominante urbana.'
        },
        'resposta': 'b',
        'explicacao': 'Na cidade hostil, Ponciá entra em choque e perde sua vitalidade; a reconexão com o barro artesanal herdado de seus antepassados opera a cura psíquica e restaura sua dignidade ancestral.'
    })

    questoes.append({
        'id': 'q27',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No conto "Olhos D\'Água", de Conceição Evaristo, como a imagem dos olhos aquosos da mãe idosa articula a história da diáspora africana?',
        'opcoes': {
            'a': 'Reflete apenas a fumaça de queimadas florestais que atingiram os campos do interior de Minas Gerais.',
            'b': 'Simboliza uma patologia oftalmológica comum que a protagonista planeja curar com remédios importados.',
            'c': 'Sintetiza as lágrimas do trauma histórico da escravidão e a água pura de nascente que nutriu a sobrevivência das gerações familiares.',
            'd': 'Indica que a mãe nunca sentiu afeto ou preocupação pelo destino de seus descendentes no ambiente urbano.',
            'e': 'Representa a chuva passageira que inundou o barraco da família durante uma tempestade de verão.'
        },
        'resposta': 'c',
        'explicacao': 'Os "olhos d\'água" unem o choro secular das avós nos navios negreiros à água vivificante da resistência e do amor materno, permitindo que a filha sobreviva e floresça.'
    })

    questoes.append({
        'id': 'q28',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'De que maneira o estilo do romance "Capão Pecado", de Ferréz, dialoga com a poética do Rap nacional, especialmente dos Racionais MC\'s?',
        'opcoes': {
            'a': 'Pela inclusão de partituras de música clássica europeia para serem executadas ao piano ao longo dos capítulos.',
            'b': 'Pela recusa em tratar de amizades de rua, lealdade entre vizinhos e tensões com a segurança pública.',
            'c': 'Pelo uso de versos decassílabos rimados com vocabulário típico da corte monárquica do século dezenove.',
            'd': 'Pela dicção urbana contundente, uso autêntico da gíria das quebradas e denúncia direta do abandono social e da violência.',
            'e': 'Pela estrutura burocrática calcada em relatórios judiciais sobre a criminalidade juvenil.'
        },
        'resposta': 'd',
        'explicacao': 'Ferréz transporta para a literatura a mesma força e urgência do Rap dos Racionais MC\'s: narrativa crua, linguagem da periferia, batida rítmica cortante e denúncia sem concessões.'
    })

    questoes.append({
        'id': 'q29',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Ao longo da narrativa de "Torto Arado", como a personagem Belonísia vivencia sua relação com a terra e com a mudez após a partida da irmã Bibiana?',
        'opcoes': {
            'a': 'Cai em desespero definitivo e passa a residir nos fundos da casa grande do fazendeiro como criada silenciosa.',
            'b': 'Decide abandonar a lavoura para se matricular em um colégio militar na capital do estado.',
            'c': 'Exige que os vizinhos aprendam a linguagem de sinais para que ela possa comandar reuniões políticas na praça.',
            'd': 'Vende suas ferramentas de plantio para comprar passagens em caminhões de retirantes para o sul do país.',
            'e': 'Supera o silêncio através do trabalho íntimo com a enxada, fundindo seu corpo e sua força à terra viva que a sustenta.'
        },
        'resposta': 'e',
        'explicacao': 'A terra cura a mudez de Belonísia: no cultivo da roça, seu suor e seus passos firmes estabelecem uma comunicação viva com a natureza, forjando uma coragem indomável perante os opressores.'
    })

    questoes.append({
        'id': 'q30',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual crítica mordaz Carolina Maria de Jesus formula em seu diário contra a conduta dos políticos tradicionais durante os períodos eleitorais?',
        'opcoes': {
            'a': 'Denuncia que eles só aparecem na favela para pedir votos e distribuir promessas vazias, desaparecendo logo após a contagem das urnas.',
            'b': 'Elogia os parlamentares por doarem residências com saneamento básico e escolas técnicas para todos os moradores do Canindé.',
            'c': 'Afirma que os governantes dedicavam metade de seus salários para adquirir alimentos saudáveis para os filhos dos catadores.',
            'd': 'Propõe que a população da favela vote em candidatos de outros estados para evitar despesas com eleições municipais.',
            'e': 'Defende que os políticos deveriam fechar as fábricas de papelão para obrigar os catadores a plantarem hortaliças.'
        },
        'resposta': 'a',
        'explicacao': 'Carolina tinha consciência política aguçada: ironizava os políticos que visitavam a lama da favela com sorrisos falsos para conseguir votos e depois esqueciam totalmente o povo.'
    })

    questoes.append({
        'id': 'q31',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual é o papel exercido pelo terreiro de Jarê comandado por Zeca Chapéu Grande na vida da comunidade quilombola de Água Negra?',
        'opcoes': {
            'a': 'Atua como banco comercial de empréstimos com cobrança de juros mensais sobre as colheitas dos camponeses.',
            'b': 'Serve exclusivamente para organizar festas carnavalescas com cobrança de ingressos para visitantes da cidade.',
            'c': 'É o centro sagrado de cura do corpo e da alma, de preservação dos laços comunitários e de contato com os Encantados protetores.',
            'd': 'Funciona como tribunal policial encarregado de prender os trabalhadores que se recusam a obedecer ao coronel.',
            'e': 'Tem o propósito único de comercializar artigos manufaturados produzidos em usinas da capital.'
        },
        'resposta': 'c',
        'explicacao': 'O Jarê é o pulmão espiritual da comunidade: nele, Zeca acolhe os doentes, cuida das feridas físicas e psíquicas causadas pelo trabalho extenuante e mantém vivo o vínculo com os ancestrais e a terra sagrada.'
    })

    questoes.append({
        'id': 'q32',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Em "Torto Arado", como a trajetória de Bibiana difere da de Belonísia e contribui para a emancipação coletiva de Água Negra?',
        'opcoes': {
            'a': 'Bibiana enriquece no comércio de ouro e decide comprar a fazenda inteira para expulsar todos os seus antigos parentes.',
            'b': 'Bibiana casa-se com um coronel da região e passa a defender a cobrança de aluguéis mais caros aos camponeses.',
            'c': 'Bibiana recusa a liderança comunitária e passa a viver isolada em um monastério distante sem contato com os irmãos.',
            'd': 'Bibiana estuda na cidade, torna-se professora e retorna à fazenda para politizar a comunidade e liderar a luta quilombola.',
            'e': 'Bibiana abandona o ativismo político e dedica-se exclusivamente a escrever novelas radiofônicas românticas.'
        },
        'resposta': 'd',
        'explicacao': 'Bibiana busca a escolarização, ganha consciência de classe e raça e volta à fazenda ao lado de Severo, transformando a educação em instrumento de luta pela titulação das terras quilombolas.'
    })

    questoes.append({
        'id': 'q33',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Na coletânea "O Sol na Cabeça", de Geovani Martins, qual é o traço distintivo na abordagem da juventude periférica carioca?',
        'opcoes': {
            'a': 'A visão triunfalista de heróis perfeitos que nunca enfrentam preconceito em suas idas às praias da zona sul.',
            'b': 'A representação caricata e distante que ridiculariza os hábitos e o linguajar dos jovens dos morros.',
            'c': 'O silenciamento das operações de segurança pública e das violências policiais sofridas cotidianamente.',
            'd': 'A opção por cenários luxuosos de mansões com diálogos em língua estrangeira.',
            'e': 'A captura autêntica do ritmo da fala, do humor, das amizades de rua e da tensão constante sob a vigilância repressiva do Estado.'
        },
        'resposta': 'e',
        'explicacao': 'Geovani Martins retrata o cotidiano dos jovens da favela com olhar interno, revelando a pulsação de seus afetos e a angústia diante das abordagens policiais violentas nas praias e vielas.'
    })

    questoes.append({
        'id': 'q34',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Por que a crítica literária contemporânea superou a visão preconceituosa que reduzia "Quarto de Despejo" a mero "documento folclórico"?',
        'opcoes': {
            'a': 'Porque reconheceu a força estética inovadora de Carolina, que forjou uma poética crua, metáforas originais e autoconsciência de artista.',
            'b': 'Porque os cadernos de Carolina foram redigidos integralmente em francês clássico por diplomatas estrangeiros.',
            'c': 'Porque a autora declarou que todos os relatos de seu diário eram histórias fictícias inventadas para divertir leitores ricos.',
            'd': 'Porque a obra foi transformada em cartilha oficial de contabilidade para auditorias fiscais de empresas.',
            'e': 'Porque os originais foram corrigidos por professores de Lisboa para eliminar todas as marcas de oralidade da favela.'
        },
        'resposta': 'a',
        'explicacao': 'Carolina não era apenas uma testemunha passiva da miséria: era uma escritora de talento refinado, senhora de metáforas cortantes e dona de uma dicção poética altiva e autônoma.'
    })

    questoes.append({
        'id': 'q35',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Qual é o sentido simbólico da exigência de silêncio absoluto no bar do Zé Batidão durante os encontros do Sarau da Cooperifa?',
        'opcoes': {
            'a': 'Impedir que as pessoas conversem sobre futebol para priorizar exclusivamente apostas em corridas de cavalos.',
            'b': 'Impor o respeito sagrado à voz do poeta popular, afirmando que a palavra da periferia merece ser escutada com solenidade e reverência.',
            'c': 'Cumprir ordens policiais rígidas que proibiam qualquer manifestação sonora após as vinte horas no bairro.',
            'd': 'Evitar que os vizinhos do estabelecimento comercial ouçam as denúncias de descaso público feitas nos poemas.',
            'e': 'Garantir que os clientes consumam bebidas em silêncio sem interromper a transmissão de jogos na televisão.'
        },
        'resposta': 'b',
        'explicacao': 'Exigir silêncio em um bar de periferia é um gesto revolucionário: transforma o balcão em palco sagrado e proclama que o poeta favelado tem o direito de ser ouvido com atenção e dignidade.'
    })

    questoes.append({
        'id': 'q36',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Na trama da fazenda Água Negra em "Torto Arado", como se constrói o contraste entre a legitimidade dos trabalhadores e os títulos de propriedade dos fazendeiros Peixoto?',
        'opcoes': {
            'a': 'Os fazendeiros trabalhavam pessoalmente com a enxada abrindo as matas, enquanto os trabalhadores viviam descansando.',
            'b': 'Os trabalhadores possuíam documentos carimbados por reis europeus, enquanto os fazendeiros eram posseiros analfabetos.',
            'c': 'Ambos concordavam que o solo deveria ser vendido para corporações mineradoras internacionais sem indenizações.',
            'd': 'Os fazendeiros possuíam papéis de cartório frágeis e coniventes, mas a verdadeira legitimidade pertencia àqueles que adubavam a terra com sangue e suor há gerações.',
            'e': 'Os trabalhadores reconheciam a benevolência dos coronéis e recusavam qualquer discussão sobre usucapião ou direitos quilombolas.'
        },
        'resposta': 'd',
        'explicacao': 'Itamar contrapõe a frieza dos papéis cartoriais (muitas vezes fraudulentos da grilagem) à legitimidade moral e ancestral dos negros que abriram a mata e nela enterraram seus mortos.'
    })

    questoes.append({
        'id': 'q37',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Como a estrutura narrativa coral e polifônica do romance "Becos da Memória", de Conceição Evaristo, enriquece a representação da favela?',
        'opcoes': {
            'a': 'Elimina todos os personagens humanos para focar unicamente nas descrições geológicas do solo de concreto.',
            'b': 'Limita a narrativa a um único narrador onisciente e frio que desaprova as condutas dos moradores humildes.',
            'c': 'Apresenta a comunidade como um bando desorganizado e violento que não possui vínculos familiares ou sentimentos.',
            'd': 'Obriga todos os moradores a expressarem exatamente as mesmas ideias políticas sem qualquer divergência interna.',
            'e': 'Entrelaça múltiplas vozes, trajetórias e lembranças de moradores, demonstrando a riqueza humana e os laços de solidariedade sob a pobreza dos barracos.'
        },
        'resposta': 'e',
        'explicacao': 'Becos da Memória não reduz a favela a um esteriótipo único: tece um painel coletivo vibrante, no qual homens, mulheres, crianças e velhos mostram a densidade de suas vidas diante da ameaça de remoção.'
    })

    questoes.append({
        'id': 'q38',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Em contos de "Olhos D\'Água" como "Zaíta Esqueceu de Guardar os Brinquedos" e "Ana Davenga", qual denúncia urgente Conceição Evaristo formula?',
        'opcoes': {
            'a': 'O extermínio e a perda trágica de vidas de crianças e jovens negros inocentes vitimados pela violência e por balas perdidas nas periferias.',
            'b': 'A proliferação de doenças contagiosas provocadas pela ingestão de alimentos importados por via marítima.',
            'c': 'O desinteresse dos estudantes de comunidades periféricas pelas aulas de matemática aplicada e estatística.',
            'd': 'A insatisfação dos moradores de bairros nobres com o trânsito provocado por obras de viadutos nas capitais.',
            'e': 'A recusa dos jovens das periferias em aprender canções tradicionais entoadas pelos avós.'
        },
        'resposta': 'a',
        'explicacao': 'Com lirismo comovente e doloroso, os contos denunciam a brutalidade dos tiroteios nas comunidades, onde a infância e os projetos de futuro de jovens negros são ceifados pela violência armada.'
    })

    questoes.append({
        'id': 'q39',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No cotidiano de extrema privação no Canindé, qual era o significado existencial dos cadernos recolhidos no lixo para Carolina Maria de Jesus?',
        'opcoes': {
            'a': 'Eram mercadorias vendidas a fábricas de celulose para comprar títulos imobiliários de luxo.',
            'b': 'Eram seu refúgio sagrado de liberdade, dignidade e criação poética, onde ela afirmava sua identidade soberana de escritora perante a dor.',
            'c': 'Serviam apenas para acender as fogueiras que cozinhavam os alimentos das famílias vizinhas do bairro.',
            'd': 'Eram utilizados como isolamento térmico para tapar as frestas dos barracos durante tempestades de granizo.',
            'e': 'Tinham a única função de rascunhar cálculos contábeis de tributos aduaneiros cobrados pela prefeitura.'
        },
        'resposta': 'b',
        'explicacao': 'Escrever era a salvação de Carolina: nas páginas desgastadas recolhidas das ruas, ela se afirmava como poeta, pensadora e mulher livre, imune à degradação que a cercava.'
    })

    questoes.append({
        'id': 'q40',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Como o conceito sociológico de "Interseccionalidade" (associado a pensadoras como Kimberlé Crenshaw e Lélia Gonzalez) se aplica às personagens de Conceição Evaristo e Carolina Maria de Jesus?',
        'opcoes': {
            'a': 'Indica que as personagens enfrentam unicamente problemas decorrentes da idade avançada sem relação com fatores sociais.',
            'b': 'Comprova que a opressão vivida por homens ricos é idêntica à violência enfrentada por mulheres desempregadas.',
            'c': 'Evidencia como as opressões de raça, classe e gênero se cruzam simultaneamente, intensificando a vulnerabilidade mas também forjando a resistência feminina.',
            'd': 'Demonstra que a desigualdade no Brasil decorre exclusivamente de acidentes geográficos em regiões montanhosas.',
            'e': 'Sustenta que as mulheres negras gozam de privilégios institucionais automáticos no mercado de trabalho e nas universidades.'
        },
        'resposta': 'c',
        'explicacao': 'Mulheres como Carolina, Ponciá e as mães de Olhos D\'Água enfrentam o peso cumulativo de serem mulheres, negras e pobres em uma sociedade racista e patriarcal, revelando a força da interseccionalidade.'
    })

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução com Etapa 1 e Etapa 2
    # =========================================================================

    questoes.append({
        'id': 'q41',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Analise a passagem de "Quarto de Despejo" em que Carolina relata o insulto de um padeiro que atirava pães aos cães e a chamou de "preta vagabunda": "Olhei para ele com ódio no coração e pensei: o senhor pode ter o pão hoje, mas a sua alma é mais podre do que o lixo do Canindé. Eu sou preta, sou favelada, mas sou poeta. E as minhas palavras vão viver muito tempo depois que o seu pão tiver virado cinza". Avalie a consciência autoral e ética de Carolina no fragmento:',
        'opcoes': {
            'a': 'A autora recusa a submissão moral perante a violência racista e opõe à condição passageira do pão material a imortalidade de sua arte como poeta e testemunha da história.',
            'b': 'O excerto demonstra que a narradora aceitou passivamente a ofensa por reconhecer que os cães tinham prioridade na alimentação da padaria.',
            'c': 'A passagem comprova que Carolina Maria de Jesus não atribuía valor à literatura e desejava abandonar a escrita para trabalhar na padaria.',
            'd': 'O trecho reflete a tentativa da autora de obter lucros financeiros com a venda clandestina de farinha estragada.',
            'e': 'A autora concorda com o comerciante e admite que os moradores de favela não deveriam ter acesso a alimentos básicos.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: Compreender o confronto ético e simbólico da cena: o homem branco e proprietário humilha a mulher negra faminta, tratando-a como inferior aos cães.\nEtapa 2: A altivez de Carolina desmantela essa superioridade econômica: ela afirma seu estatuto soberano ("sou poeta") e profetiza a permanência de sua palavra sobre a finitude do pão do opressor (alternativa "a").',
        'etapa1': 'Compreender o confronto ético e simbólico da cena: o homem branco e proprietário humilha a mulher negra faminta, tratando-a como inferior aos cães.',
        'etapa2': 'A altivez de Carolina desmantela essa superioridade econômica: ela afirma seu estatuto soberano ("sou poeta") e profetiza a permanência de sua palavra sobre a finitude do pão do opressor (alternativa "a").'
    })

    questoes.append({
        'id': 'q42',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Ao afirmar que a escrevivência "não é para adormecer os da casa-grande, e sim para acordá-los de seus sonos injustos", Conceição Evaristo reposiciona o papel político da literatura afro-brasileira. Qual é o fundamento crítico dessa declaração?',
        'opcoes': {
            'a': 'A literatura deve atuar como sonífero recreativo para tranquilizar as consciências das classes dominantes diante da miséria alheia.',
            'b': 'A escrita das mulheres negras rompe o pacto de silêncio e conforto da elite branca, desnudando as feridas históricas do racismo e exigindo reparação ética e social.',
            'c': 'A autora propõe que os romances contemporâneos sejam adotados em cultos religiosos exclusivos para grandes proprietários rurais.',
            'd': 'A escrevivência defende a supressão de bibliotecas públicas para transferir todos os livros impressos para coleções particulares fechadas.',
            'e': 'O texto busca convencer os leitores de que a escravidão foi um período de paz e harmonia entre senhores e trabalhadores escravizados.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: A metáfora da "casa-grande" remete à herança colonial escravocrata do Brasil e ao conforto entorpecido com que as elites convivem com a desigualdade brutal.\nEtapa 2: A literatura insurgente de Conceição recusa a amenidade decorativa: ela atua como choque de realidade que desassossega as elites e exige a justiça histórica inadiável (alternativa "b").',
        'etapa1': 'A metáfora da "casa-grande" remete à herança colonial escravocrata do Brasil e ao conforto entorpecido com que as elites convivem com a desigualdade brutal.',
        'etapa2': 'A literatura insurgente de Conceição recusa a amenidade decorativa: ela atua como choque de realidade que desassossega as elites e exige a justiça histórica inadiável (alternativa "b").'
    })

    questoes.append({
        'id': 'q43',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No romance "Torto Arado", qual é a função simbólica da mudez imposta a Belonísia pela faca da avó Donana e como essa condição é ressignificada na obra?',
        'opcoes': {
            'a': 'A mudez simboliza a submissão voluntária e sem queixas da personagem às vontades do marido agressor e do fazendeiro Peixoto.',
            'b': 'A perda da língua é um castigo divino por desobediência a mandamentos religiosos de uma congregação estrangeira.',
            'c': 'A mudez corporifica o silenciamento histórico imposto ao povo negro e camponês, mas é superada pela força do trabalho na terra e pela cumplicidade com Bibiana.',
            'd': 'A condição física impede a personagem de se defender e faz com que ela abandone a luta pela demarcação das terras quilombolas.',
            'e': 'A ausência de fala condena Belonísia ao isolamento absoluto e ao desinteresse total pelo destino de sua família em Água Negra.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: A mutilação da língua de Belonísia é uma alegoria magistral do silenciamento secular que a estrutura racista e latifundiária impôs às populações negras e periféricas no Brasil.\nEtapa 2: Longe de se conformar à passividade, Belonísia transforma o silêncio em escuta atenta da terra e ação corajosa: sua enxada e sua união com a irmã tornam-se a mais potente forma de fala e resistência (alternativa "c").',
        'etapa1': 'A mutilação da língua de Belonísia é uma alegoria magistral do silenciamento secular que a estrutura racista e latifundiária impôs às populações negras e periféricas no Brasil.',
        'etapa2': 'Longe de se conformar à passividade, Belonísia transforma o silêncio em escuta atenta da terra e ação corajosa: sua enxada e sua união com a irmã tornam-se a mais potente forma de fala e resistência (alternativa "c").'
    })

    questoes.append({
        'id': 'q44',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Na terceira parte de "Torto Arado", a narração é assumida pela entidade encantada Santa Rita Pescadeira. Qual é o efeito estético e político dessa transição de foco narrativo no desfecho da trama?',
        'opcoes': {
            'a': 'Reduz a narrativa a uma comédia de costumes desvinculada dos conflitos fundiários e da violência do latifúndio.',
            'b': 'Demonstra que as leis estatais de proteção ambiental foram suficientes para punir os mandantes dos assassinatos políticos.',
            'c': 'Comprova que os trabalhadores quilombolas foram derrotados e expulsos definitivamente de suas moradias ancestrais.',
            'd': 'Eleva a luta concreta pela terra à dimensão mítica e ancestral da justiça dos Encantados, consagrando a vitória da comunidade sobre o arbítrio dos coronéis.',
            'e': 'Desautoriza as trajetórias anteriores de Bibiana e Belonísia em benefício de dogmas religiosos importados da Europa.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: Até a segunda parte, o romance apoiava-se nas vozes humanas de Bibiana e Belonísia, ancoradas na realidade imediata do trabalho e do letramento.\nEtapa 2: A entrada da voz de Santa Rita Pescadeira opera a catarse descolonial: a justiça não virá dos cartórios corruptos dos opressores, mas da força cósmica e ancestral do Jarê, que pune os assassinos e devolve a terra sagrada aos seus verdadeiros guardiões (alternativa "d").',
        'etapa1': 'Até a segunda parte, o romance apoiava-se nas vozes humanas de Bibiana e Belonísia, ancoradas na realidade imediata do trabalho e do letramento.',
        'etapa2': 'A entrada da voz de Santa Rita Pescadeira opera a catarse descolonial: a justiça não virá dos cartórios corruptos dos opressores, mas da força cósmica e ancestral do Jarê, que pune os assassinos e devolve a terra sagrada aos seus verdadeiros guardiões (alternativa "d").'
    })

    questoes.append({
        'id': 'q45',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'As pesquisas sociológicas de Regina Dalcastagnè sobre o perfil do cânone editorial brasileiro no século XX revelaram o apagamento sistemático de autoras e temas negros. Como o sucesso estrondoso de "Torto Arado" e a consagração de Conceição Evaristo no século XXI impactam esse cenário?',
        'opcoes': {
            'a': 'Comprovam que o cânone permaneceu imutável e que autores negros continuam sem acesso ao mercado leitor e às premiações de prestígio.',
            'b': 'Provocam o encerramento das atividades de editoras comerciais que publicavam autores brasileiros contemporâneos.',
            'c': 'Demonstram que as pesquisas estatísticas estavam erradas e que mulheres negras sempre foram maioria absoluta nas academias literárias.',
            'd': 'Obrigam as universidades públicas a cancelarem os cursos de letras dedicados ao estudo da literatura brasileira.',
            'e': 'Atestam a ruptura histórica do monopólio elitista, provando que a literatura de matriz afro-brasileira e periférica possui imensa força estética e apelo popular massivo.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: Dalcastagnè demonstrou com rigor empírico que o sistema literário brasileiro era uma fortaleza fechada dominada por homens brancos de classe média alta.\nEtapa 2: O fenômeno de Torto Arado (best-seller premiado em dezenas de países) e a consagração de Conceição Evaristo (lotando feiras e sendo eleita para academias) quebram essa barreira histórica, refundando o mercado e o cânone com a potência das vozes originárias e periféricas (alternativa "e").',
        'etapa1': 'Dalcastagnè demonstrou com rigor empírico que o sistema literário brasileiro era uma fortaleza fechada dominada por homens brancos de classe média alta.',
        'etapa2': 'O fenômeno de Torto Arado (best-seller premiado em dezenas de países) e a consagração de Conceição Evaristo (lotando feiras e sendo eleita para academias) quebram essa barreira histórica, refundando o mercado e o cânone com a potência das vozes originárias e periféricas (alternativa "e").'
    })

    questoes.append({
        'id': 'q46',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Ao comparar o estilo de Carolina Maria de Jesus em "Quarto de Despejo" com o romance naturalista e social brasileiro, que originalidade formal se destaca na autora do Canindé?',
        'opcoes': {
            'a': 'O uso exclusivo de uma linguagem acadêmica artificial que se recusava a registrar os diálogos reais dos moradores da favela.',
            'b': 'A recusa do olhar externo distanciado e burguês sobre a pobreza: Carolina escreve de dentro da lama da favela com altivez poética, lirismo cru e verdade incontestável.',
            'c': 'A cópia passiva das descrições sociológicas produzidas por viajantes estrangeiros que visitaram o Rio de Janeiro no século dezenove.',
            'd': 'A decisão de mascarar a crueza da fome com cenas cômicas e ingênuas destinadas a divertir crianças em colégios particulares.',
            'e': 'A adesão irrestrita ao Parnasianismo com versos de métrica alexandrina perfeita dedicados a vasos gregos.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: No romance naturalista do século XIX (como O Cortiço), os pobres eram observados de fora por um narrador burguês que os julgava como animais ou doentes patológicos.\nEtapa 2: Carolina inverte radicalmente esse vetor: é a própria mulher negra favelada quem empunha a caneta, narrando o cotidiano da exclusão de dentro, com altivez estética e cortante dignidade poética (alternativa "b").',
        'etapa1': 'No romance naturalista do século XIX (como O Cortiço), os pobres eram observados de fora por um narrador burguês que os julgava como animais ou doentes patológicos.',
        'etapa2': 'Carolina inverte radicalmente esse vetor: é a própria mulher negra favelada quem empunha a caneta, narrando o cotidiano da exclusão de dentro, com altivez estética e cortante dignidade poética (alternativa "b").'
    })

    questoes.append({
        'id': 'q47',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Ao retratar a comunidade de Água Negra em "Torto Arado", Itamar Vieira Junior constrói um painel documental da servidão rural no Brasil contemporâneo. De que forma o romance desconstrói a ideia de que a escravidão foi superada com a Lei Áurea de 1888?',
        'opcoes': {
            'a': 'Ao afirmar que todos os trabalhadores rurais do sertão recebiam salários em dia e desfrutavam de férias remuneradas com a família.',
            'b': 'Ao defender que o sistema de coronelismo foi uma bênção econômica que modernizou as relações de trabalho no campo.',
            'c': 'Ao evidenciar que as relações servis de trabalho não remunerado, a proibição de habitações definitivas e a violência dos capangas mantiveram os camponeses negros subjugados sob nova roupagem jurídica.',
            'd': 'Ao argumentar que os quilombolas de Água Negra preferiam a tutela dos proprietários brancos a ter terras próprias demarcadas.',
            'e': 'Ao demonstrar que o Estado brasileiro distribuiu títulos de usucapião a todas as famílias negras no dia seguinte à abolição.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: A Lei Áurea foi uma medida formal de abandono do povo negro, que saiu das senzalas sem um palmo de terra, sem reparação e sem direitos de cidadania.\nEtapa 2: Em Torto Arado, essa realidade é escancarada em pleno século XX: os moradores trabalham de sol a sol para o senhor de terras, não recebem pagamento monetário, são proibidos de plantar café para si e podem ser expulsos ao bel-prazer dos herdeiros (alternativa "c").',
        'etapa1': 'A Lei Áurea foi uma medida formal de abandono do povo negro, que saiu das senzalas sem um palmo de terra, sem reparação e sem direitos de cidadania.',
        'etapa2': 'Em Torto Arado, essa realidade é escancarada em pleno século XX: os moradores trabalham de sol a sol para o senhor de terras, não recebem pagamento monetário, são proibidos de plantar café para si e podem ser expulsos ao bel-prazer dos herdeiros (alternativa "c").'
    })

    questoes.append({
        'id': 'q48',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No conto "Olhos D\'Água", de Conceição Evaristo, como a memória das lágrimas ancestrais dialoga com a preservação da esperança e da vida na comunidade negra?',
        'opcoes': {
            'a': 'As lágrimas maternas comprovam a fragilidade irreparável das mulheres negras, que devem aceitar a submissão aos poderes dominantes.',
            'b': 'O choro da mãe idosa decorre exclusivamente de frustrações com o preço de alimentos nos supermercados municipais.',
            'c': 'A narrativa prega o rompimento definitivo dos laços entre mães e filhas como condição necessária para o progresso individual nas capitais.',
            'd': 'As águas dos olhos contêm a dor das violências seculares da diáspora, mas funcionam simultaneamente como nascente nutridora que alimenta o afeto e a coragem de continuar existindo.',
            'e': 'O texto afirma que as lembranças do passado escravocrata devem ser banidas da mente para permitir o enriquecimento rápido no mercado de capitais.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: No conto, a água não é apenas símbolo de sofrimento ou passividade: ela é rio caudaloso que atravessa séculos de travessia dolorosa no Atlântico.\nEtapa 2: Ao mesmo tempo em que guarda o pranto das avós arrancadas de seus lares e dos pelourinhos, a água é a fonte primordial da vida que lava o desespero e assegura a fecundidade e a continuidade da família negra (alternativa "d").',
        'etapa1': 'No conto, a água não é apenas símbolo de sofrimento ou passividade: ela é rio caudaloso que atravessa séculos de travessia dolorosa no Atlântico.',
        'etapa2': 'Ao mesmo tempo em que guarda o pranto das avós arrancadas de seus lares e dos pelourinhos, a água é a fonte primordial da vida que lava o desespero e assegura a fecundidade e a continuidade da família negra (alternativa "d").'
    })

    questoes.append({
        'id': 'q49',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Examine o manifesto de Ferréz sobre a Literatura Marginal: "A literatura marginal é feita por nós, sobre nós e para nós". Sob o ponto de vista da sociologia da cultura, qual ruptura radical essa formulação estabelece?',
        'opcoes': {
            'a': 'Propõe que as pessoas das periferias abandonem a leitura de romances e passem a consumir unicamente programas de entretenimento televiso.',
            'b': 'Defende a subordinação de todos os autores de favela a professores de universidades privadas do centro de São Paulo.',
            'c': 'Incentiva a cópia servil dos temas e técnicas poéticas da corte imperial de dom Pedro Segundo.',
            'd': 'Exige que os livros marginais sejam distribuídos exclusivamente em embaixadas de nações do hemisfério norte.',
            'e': 'Rompe com a tutela estética de intermediários da classe média, afirmando a soberania da própria comunidade como produtora, tema e público-alvo de sua arte.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: Historicamente, a periferia era tratada pela cultura dominante como objeto exótico de estudo ou de piedade condescendente por escritores do centro.\nEtapa 2: A tríade de Ferréz ("por nós, sobre nós, para nós") inverte totalmente essa relação de dependência: a quebrada assume o controle dos três polos do circuito literário — a criação, o conteúdo e a recepção leitora —, conquistando autonomia cultural plena (alternativa "e").',
        'etapa1': 'Historicamente, a periferia era tratada pela cultura dominante como objeto exótico de estudo ou de piedade condescendente por escritores do centro.',
        'etapa2': 'A tríade de Ferréz ("por nós, sobre nós, para nós") inverte totalmente essa relação de dependência: a quebrada assume o controle dos três polos do circuito literário — a criação, o conteúdo e a recepção leitora —, conquistando autonomia cultural plena (alternativa "e").'
    })

    questoes.append({
        'id': 'q50',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No romance "Becos da Memória", de Conceição Evaristo, como a personagem Maria-Nova antecipa a própria vocação da escritora contemporânea?',
        'opcoes': {
            'a': 'Ao assumir o papel de testemunha atenta que recolhe as dores, os causos e a memória de sua comunidade para impedir que sejam apagados pelas demolições.',
            'b': 'Ao abandonar a favela em segredo para comprar propriedades rurais na divisa do estado de Minas Gerais.',
            'c': 'Ao defender a demolição imediata de todos os barracos para que o terreno seja utilizado como estacionamento de caminhões.',
            'd': 'Ao propor que os idosos da comunidade sejam isolados em asilos distantes para não atrapalharem as mudanças de endereço.',
            'e': 'Ao recusar qualquer contato com Tio Seferino e Vó Rita por considerá-los apegados demais ao passado.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: A jovem Maria-Nova funciona no romance como o alter ego e a semente da futura escritora Conceição Evaristo.\nEtapa 2: Enquanto as retroescavadeiras ameaçam destruir fisicamente os barracos da favela, Maria-Nova escuta os velhos, guarda os silêncios e as lágrimas no peito, assumindo a missão ética de transformar a vida do beco em monumento eterno da palavra escrita (alternativa "a").',
        'etapa1': 'A jovem Maria-Nova funciona no romance como o alter ego e a semente da futura escritora Conceição Evaristo.',
        'etapa2': 'Enquanto as retroescavadeiras ameaçam destruir fisicamente os barracos da favela, Maria-Nova escuta os velhos, guarda os silêncios e as lágrimas no peito, assumindo a missão ética de transformar a vida do beco em monumento eterno da palavra escrita (alternativa "a").'
    })

    questoes.append({
        'id': 'q51',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Com o retorno de Bibiana e Severo à comunidade de Água Negra em "Torto Arado", após ingressarem na militância sindical e educacional, como se harmonizam os saberes dos livros e os saberes tradicionais do Jarê?',
        'opcoes': {
            'a': 'Bibiana exige a queima dos atabaques e a proibição imediata de qualquer cerimônia espiritual conduzida por seu pai.',
            'b': 'Os saberes acadêmicos comprovam que os rituais com ervas de cura eram ineficazes e deveriam ser substituídos por drogas sintéticas.',
            'c': 'Os dois saberes não se anulam, mas se complementam: a consciência política e jurídica dos direitos quilombolas alia-se à sabedoria ancestral da terra para organizar a resistência comunitária.',
            'd': 'Zeca Chapéu Grande expulsa a filha e o sobrinho da fazenda por considerar a alfabetização uma ameaça aos ensinamentos dos antepassados.',
            'e': 'A militância sindical convence os trabalhadores a renunciarem à posse da terra em favor de empregos fabris nas metrópoles do sul.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: Em muitos contextos, a educação formal ocidental opera como instrumento de desagregação que afasta o sujeito de suas origens populares.\nEtapa 2: Em Torto Arado ocorre o inverso descolonial: a formação escolar de Bibiana e a militância de Severo somam-se à sacralidade do Jarê de Zeca Chapéu Grande, forjando uma comunidade consciente de seus direitos constitucionais e firme em sua raiz espiritual (alternativa "c").',
        'etapa1': 'Em muitos contextos, a educação formal ocidental opera como instrumento de desagregação que afasta o sujeito de suas origens populares.',
        'etapa2': 'Em Torto Arado ocorre o inverso descolonial: a formação escolar de Bibiana e a militância de Severo somam-se à sacralidade do Jarê de Zeca Chapéu Grande, forjando uma comunidade consciente de seus direitos constitucionais e firme em sua raiz espiritual (alternativa "c").'
    })

    questoes.append({
        'id': 'q52',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Avalie a passagem de "Torto Arado" em que Belonísia enfrenta e expulsa o marido violento Tobias de sua casa em Água Negra:',
        'opcoes': {
            'a': 'Belonísia aceita continuar sofrendo agressões físicas para não contrariar as convenções morais machistas da comunidade sertaneja.',
            'b': 'A protagonista pede que o coronel Peixoto intervenha para prender Tobias em troca de horas extras de trabalho não remunerado na fazenda.',
            'c': 'A personagem decide abandonar a roça e viver na mendicância na capital para não precisar encarar o agressor.',
            'd': 'Belonísia rompe o ciclo da violência doméstica com coragem inabalável, afirmando sua soberania sobre o próprio corpo, sua casa e seu destino.',
            'e': 'A narrativa demonstra que as mulheres do campo não possuíam recursos psicológicos para resistir à tirania conjugal.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: O casamento com Tobias reproduzia no lar a violência opressiva que a sociedade senhorial impunha aos corpos negros.\nEtapa 2: Ao erguer-se e expulsar o marido agressor sem titubear, Belonísia protagoniza uma das mais poderosas cenas de emancipação da mulher negra na literatura brasileira, afirmando seu direito inviolável à integridade e à liberdade (alternativa "d").',
        'etapa1': 'O casamento com Tobias reproduzia no lar a violência opressiva que a sociedade senhorial impunha aos corpos negros.',
        'etapa2': 'Ao erguer-se e expulsar o marido agressor sem titubear, Belonísia protagoniza uma das mais poderosas cenas de emancipação da mulher negra na literatura brasileira, afirmando seu direito inviolável à integridade e à liberdade (alternativa "d").'
    })

    questoes.append({
        'id': 'q53',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Nos contos de Geovani Martins em "O Sol na Cabeça", como a cidade do Rio de Janeiro é retratada sob a ótica da segregação socioespacial?',
        'opcoes': {
            'a': 'Como uma metrópole perfeitamente integrada onde cidadãos de todas as classes compartilham as mesmas oportunidades de transporte e lazer.',
            'b': 'Como um paraíso de operetas litorâneas onde a polícia atua exclusivamente para oferecer informações turísticas aos banhistas.',
            'c': 'Como um vilarejo pacato do século dezenove onde as famílias passam as tardes conversando em janelas floridas sem conflitos.',
            'd': 'Como uma cidade abandonada onde as construções foram tomadas por florestas virgens e animais pré-históricos.',
            'e': 'Como um território fraturado por fronteiras invisíveis e violentas, onde os jovens das favelas são vistos com constante suspeita e abordagens humilhantes ao descerem para a orla.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: A cidade maravilhosa dos cartões-postais elitizados é confrontada pela vivência real dos jovens moradores dos morros.\nEtapa 2: A ficção de Geovani Martins desnuda a divisão territorial: cruzar a fronteira entre a favela e o asfalto significa enfrentar o olhar acusador da sociedade e a truculência do aparelho de segurança, revelando o abismo da segregação urbana carioca (alternativa "e").',
        'etapa1': 'A cidade maravilhosa dos cartões-postais elitizados é confrontada pela vivência real dos jovens moradores dos morros.',
        'etapa2': 'A ficção de Geovani Martins desnuda a divisão territorial: cruzar a fronteira entre a favela e o asfalto significa enfrentar o olhar acusador da sociedade e a truculência do aparelho de segurança, revelando o abismo da segregação urbana carioca (alternativa "e").'
    })

    questoes.append({
        'id': 'q54',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No romance "Ponciá Vicêncio", qual é a função das lembranças do avô Vicêncio (que enlouqueceu de dor na época da escravidão) na construção da identidade da protagonista?',
        'opcoes': {
            'a': 'Alertam Ponciá sobre os perigos da perda de si mesma e mostram que a dor histórica dos antepassados precisa ser resgatada e curada para que as novas gerações sobrevivam.',
            'b': 'Provam que a loucura familiar foi transmitida por herança biológica sem relação com as violências do cativeiro.',
            'c': 'Incentivam a jovem a queimar todas as peças de cerâmica de barro produzidas por seus parentes no interior.',
            'd': 'Demonstram que a protagonista deveria ter aceitado os conselhos de seus patrões urbanos para esquecer suas origens campesinas.',
            'e': 'Comprovam que o cativeiro foi benéfico para a preservação das habilidades manuais dos negros escravizados.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: O avô Vicêncio cortou o próprio pulso para não aceitar a infâmia da escravidão, deixando uma ferida psíquica aberta na linhagem familiar.\nEtapa 2: Ponciá vivencia na cidade grande o mesmo risco de esvaziamento e loucura; ao revisitar a memória do avô e o trabalho ancestral com o barro, ela compreende a gravidade do trauma colonial e encontra caminhos para superá-lo com dignidade (alternativa "a").',
        'etapa1': 'O avô Vicêncio cortou o próprio pulso para não aceitar a infâmia da escravidão, deixando uma ferida psíquica aberta na linhagem familiar.',
        'etapa2': 'Ponciá vivencia na cidade grande o mesmo risco de esvaziamento e loucura; ao revisitar a memória do avô e o trabalho ancestral com o barro, ela compreende a gravidade do trauma colonial e encontra caminhos para superá-lo com dignidade (alternativa "a").'
    })

    questoes.append({
        'id': 'q55',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Como a expansão do Poetry Slam nas capitais e periferias brasileiras reconfigura as relações tradicionais entre autoria, oralidade e público leitor no século XXI?',
        'opcoes': {
            'a': 'Exige que os poemas sejam submetidos à censura prévia de academias de letras antes de serem apresentados ao público.',
            'b': 'Restaura a força do corpo, da voz e da presença física no espaço público, democratizando o julgamento da arte e aproximando a literatura das urgências sociais da juventude.',
            'c': 'Obriga os poetas a utilizarem exclusivamente roupas formais e a declamarem sonetos em línguas mortas.',
            'd': 'Determina que somente textos impressos em papel de alta gramatura possuem legitimidade poética nos palcos da periferia.',
            'e': 'Proíbe a declamação de versos que abordem problemas cotidianos como machismo, racismo e desigualdade econômica.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: Durante séculos, o cânone literário confinou a poesia ao livro impresso e à contemplação silenciosa de leitores eruditos isolados.\nEtapa 2: O Slam explode essas fronteiras: ao trazer o corpo, a voz viva e o ritmo para as praças e estações de trem com júri popular, a poesia volta a ser experiência comunitária visceral e ferramenta de formação política das novas gerações (alternativa "b").',
        'etapa1': 'Durante séculos, o cânone literário confinou a poesia ao livro impresso e à contemplação silenciosa de leitores eruditos isolados.',
        'etapa2': 'O Slam explode essas fronteiras: ao trazer o corpo, a voz viva e o ritmo para as praças e estações de trem com júri popular, a poesia volta a ser experiência comunitária visceral e ferramenta de formação política das novas gerações (alternativa "b").'
    })

    questoes.append({
        'id': 'q56',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'No romance "Torto Arado", qual é o significado arquetípico da faca guardada na mala de couro da avó Donana ao longo de toda a narrativa?',
        'opcoes': {
            'a': 'Trata-se de uma relíquia religiosa católica de família destinada a ser doada à matriz de Salvador durante romarias.',
            'b': 'É um artefato cerimonial utilizado apenas para cortar bolos de aniversário dos moradores da fazenda Peixoto.',
            'c': 'É um instrumento cirúrgico trazido por médicos estrangeiros para realizar vacinações infantis no sertão.',
            'd': 'É um símbolo ambivalente que condensa a dor da violência inicial, o pacto de sangue entre as irmãs e a arma ancestral de redenção e vingança comunitária.',
            'e': 'Representa o contrato de venda das terras assinado pelos primeiros colonizadores no século dezessete.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: A faca de Donana inicia o romance com uma tragédia física (a mutilação da língua de uma das meninas), selando o silenciamento e o destino comum de Bibiana e Belonísia.\nEtapa 2: Contudo, essa mesma lâmina antiga — guardada pela matriarca que conheceu os horrores da escravidão — reaparece no final como instrumento de libertação e justiça nas mãos da entidade espiritual, fechando o ciclo épico da vingança quilombola (alternativa "d").',
        'etapa1': 'A faca de Donana inicia o romance com uma tragédia física (a mutilação da língua de uma das meninas), selando o silenciamento e o destino comum de Bibiana e Belonísia.',
        'etapa2': 'Contudo, essa mesma lâmina antiga — guardada pela matriarca que conheceu os horrores da escravidão — reaparece no final como instrumento de libertação e justiça nas mãos da entidade espiritual, fechando o ciclo épico da vingança quilombola (alternativa "d").'
    })

    questoes.append({
        'id': 'q57',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Como a concessão póstuma do título de Doutora Honoris Causa pela UFRJ a Carolina Maria de Jesus em 2021 expressa uma revisão histórica profunda na academia brasileira?',
        'opcoes': {
            'a': 'Comprova que a universidade sempre reconheceu e premiou em vida todos os catadores de papel do país.',
            'b': 'Demonstra que a autora cursou pós-doutorado em instituições de ensino da Europa antes de publicar seus livros.',
            'c': 'Evidencia que os títulos honoríficos acadêmicos devem ser distribuídos aleatoriamente por sorteios de loteria federal.',
            'd': 'Trata-se de um ato burocrático insignificante que não possui nenhuma conexão com debates sobre racismo estrutural.',
            'e': 'Representa um ato solene de reparação institucional perante uma autora genial que foi silenciada e menosprezada pelas elites em razão de sua classe, raça e gênero.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: Quando viva, Carolina foi tratada com arrogância pelo establishment intelectual, que a rotulava como anomalia passageira e recusava reconhecer sua altíssima estatura estética.\nEtapa 2: A concessão do Honoris Causa pela maior universidade federal do país em 2021 consagra a vitória tardia de Carolina sobre o preconceito: a catadora de papel que aprendeu a ler sozinha é coroada como uma das maiores mestras de pensamento e literatura da história do Brasil (alternativa "e").',
        'etapa1': 'Quando viva, Carolina foi tratada com arrogância pelo establishment intelectual, que a rotulava como anomalia passageira e recusava reconhecer sua altíssima estatura estética.',
        'etapa2': 'A concessão do Honoris Causa pela maior universidade federal do país em 2021 consagra a vitória tardia de Carolina sobre o preconceito: a catadora de papel que aprendeu a ler sozinha é coroada como uma das maiores mestras de pensamento e literatura da história do Brasil (alternativa "e").'
    })

    questoes.append({
        'id': 'q58',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Em diálogo com os romances de Conceição Evaristo e Carolina Maria de Jesus, como as autoras desconstroem o estereótipo racista da "mulher negra resignada e submissa"?',
        'opcoes': {
            'a': 'Ao retratarem mulheres que enfrentam a dor com lucidez crítica, altivez poética e liderança comunitária, afirmando sua soberania como pensadoras e agentes de transformação.',
            'b': 'Ao apresentarem personagens femininas que aceitam passivamente todos os castigos corporais sem manifestar revolta moral.',
            'c': 'Ao defenderem que as mulheres negras devem se afastar da vida profissional para viverem sob a tutela irrestrita de proprietários industriais.',
            'd': 'Ao mostrarem que a solução para a discriminação racial reside no silenciamento voluntário e na queima dos livros de poemas.',
            'e': 'Ao sugerirem que o sofrimento das trabalhadoras decorre unicamente de má sorte em apostas de jogos de cartas.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: O imaginário colonial e romântico aprisionava a mulher negra no papel dócil da "mãe preta" passiva ou no objeto de exploração sexual e física desprovido de vontade própria.\nEtapa 2: Carolina, Conceição e suas personagens (Ponciá, Maria-Nova, as mães de Olhos D\'Água) pulverizam essa caricatura: revelam mulheres indomáveis, intelectuais altivas, guardiãs de memórias e tecedoras de comunidades que recusam curvar-se ao arbítrio senhorial (alternativa "a").',
        'etapa1': 'O imaginário colonial e romântico aprisionava a mulher negra no papel dócil da "mãe preta" passiva ou no objeto de exploração sexual e física desprovido de vontade própria.',
        'etapa2': 'Carolina, Conceição e suas personagens (Ponciá, Maria-Nova, as mães de Olhos D\'Água) pulverizam essa caricatura: revelam mulheres indomáveis, intelectuais altivas, guardiãs de memórias e tecedoras de comunidades que recusam curvar-se ao arbítrio senhorial (alternativa "a").'
    })

    questoes.append({
        'id': 'q59',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Em "Torto Arado", qual é a dimensão ética e ecológica da liderança do curador Zeca Chapéu Grande perante as agressões praticadas contra a natureza e os trabalhadores?',
        'opcoes': {
            'a': 'Zeca aconselha os camponeses a venderem as nascentes de água da fazenda para empresas de mineração estrangeiras.',
            'b': 'O líder xamânico ensina que a humanidade pertence à terra e que a cura comunitária exige o respeito sagrado aos Encantados, às águas e às matas contra a sanha predatória do latifúndio.',
            'c': 'O curador proíbe a realização de partos tradicionais para forçar as famílias a buscarem hospitais na capital do estado.',
            'd': 'Zeca defende o desmatamento com tratores para que toda a vegetação da Chapada Diamantina seja substituída por pastagens de gado de corte.',
            'e': 'O personagem prega que a doença física dos trabalhadores é uma punição legítima enviada pelos fazendeiros para aumentar a produtividade.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: Zeca Chapéu Grande não é apenas um curador medicinal de ervas; é o pilar ético e espiritual da fazenda Água Negra.\nEtapa 2: Sua filosofia fincada no Jarê ensina a dignidade ecológica: nós não somos donos da terra; a terra é que é nossa mãe sagrada. Essa sabedoria funciona como barreira moral contra a ganância dos coronéis e sustenta a honra do povo até a libertação final (alternativa "b").',
        'etapa1': 'Zeca Chapéu Grande não é apenas um curador medicinal de ervas; é o pilar ético e espiritual da fazenda Água Negra.',
        'etapa2': 'Sua filosofia fincada no Jarê ensina a dignidade ecológica: nós não somos donos da terra; a terra é que é nossa mãe sagrada. Essa sabedoria funciona como barreira moral contra a ganância dos coronéis e sustenta a honra do povo até a libertação final (alternativa "b").'
    })

    questoes.append({
        'id': 'q60',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-marginal-periferica-conceicao-evaristo-geovani',
        'enunciado': 'Sintetize a importância da ascensão da literatura periférica e afro-brasileira para a consolidação democrática da cultura nacional brasileira no século XXI:',
        'opcoes': {
            'a': 'Provoca o empobrecimento dos temas literários ao banir qualquer diálogo com as obras consagradas do passado colonial e moderno.',
            'b': 'Limita a leitura de romances aos moradores de áreas periféricas, afastando os estudantes de escolas públicas das capitais.',
            'c': 'Refunda a ficção e a poesia ao democratizar o direito à voz, ampliando a representatividade estética e restituindo a dignidade histórica aos povos que construíram a nação.',
            'd': 'Incentiva a censura estatal sobre todas as manifestações artísticas que utilizem a linguagem coloquial das cidades.',
            'e': 'Obriga as editoras a publicarem exclusivamente obras traduzidas de dialetos arcaicos sem circulação contemporânea.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: A verdadeira democracia cultural só existe quando todas as vozes de um país têm garantido o direito soberano de narrar suas vivências, memórias e sonhos.\nEtapa 2: A literatura de Carolina, Conceição, Itamar, Ferréz e dos Saraus refundou o Brasil simbólico: ao dar passagem à voz dos deserdados com imensa maestria técnica e lirismo, coroou a diversidade como a maior riqueza de nossa identidade e cumpriu o papel mais elevado das letras (alternativa "c").',
        'etapa1': 'A verdadeira democracia cultural só existe quando todas as vozes de um país têm garantido o direito soberano de narrar suas vivências, memórias e sonhos.',
        'etapa2': 'A literatura de Carolina, Conceição, Itamar, Ferréz e dos Saraus refundou o Brasil simbólico: ao dar passagem à voz dos deserdados com imensa maestria técnica e lirismo, coroou a diversidade como a maior riqueza de nossa identidade e cumpriu o papel mais elevado das letras (alternativa "c").'
    })

    # =========================================================================
    # MONTAGEM DO ARQUIVO MARKDOWN
    # =========================================================================

    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "A Literatura Periférica e Afro-Brasileira Contemporânea (Conceição Evaristo, Carolina Maria de Jesus, Itamar Vieira Junior, Ferréz e Saraus da Periferia)"')
    linhas.append('ebook_fonte: "em-lp-c61-obj1-literatura-marginal-periferica-conceicao-evaristo-geovani.md"')
    linhas.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Exercícios: Literatura Brasileira Contemporânea: A Voz Periférica e a Escrevivência")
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
        if q['dificuldade'] == 'dificil':
            linhas.append(f"**Explicação:** - **Etapa 1:** {q['etapa1']}\n- **Etapa 2:** {q['etapa2']} A alternativa correta é a letra {q['resposta'].upper()}.")
        else:
            linhas.append(f"**Explicação:** {q['explicacao']}")
        linhas.append("")
        linhas.append("---")
        linhas.append("")

    linhas.append("## Referências Bibliográficas")
    linhas.append("")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    linhas.append("- DALCASTAGNÈ, Regina. *Literatura brasileira contemporânea: um território contestado*. Vinhedo: Horizonte, 2012.")
    linhas.append("- EVARISTO, Conceição. *Ponciá Vicêncio*. Belo Horizonte: Mazza Edições, 2003. Edição comemorativa: Rio de Janeiro: Pallas, 2017.")
    linhas.append("- EVARISTO, Conceição. *Becos da memória*. Belo Horizonte: Mazza Edições, 2006. Edição definitiva: Rio de Janeiro: Pallas, 2017.")
    linhas.append("- EVARISTO, Conceição. *Olhos d'água*. Rio de Janeiro: Pallas / Fundação Biblioteca Nacional, 2014.")
    linhas.append("- FERRÉZ. *Capão Pecado*. São Paulo: Labortexto, 2000. Edição comemorativa: São Paulo: Companhia das Letras, 2020.")
    linhas.append("- JESUS, Carolina Maria de. *Quarto de despejo: diário de uma favelada*. São Paulo: Francisco Alves, 1960. Edição comemorativa comentada: São Paulo: Ática, 2014.")
    linhas.append("- MARTINS, Geovani. *O sol na cabeça*. São Paulo: Companhia das Letras, 2018.")
    linhas.append("- VIEIRA JUNIOR, Itamar. *Torto arado*. São Paulo: Todavia, 2019.")
    linhas.append("")

    conteudo = "\n".join(linhas)

    draft_path = "temp_draft_lp_em_c61.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho temporário salvo em: {draft_path} ({len(conteudo)} caracteres)")

    destino = "content/medio/volume-unico/lingua-portuguesa/cap-61-literatura-contemporanea-marginal-periferica/ebooks/em-lp-c61-obj1-literatura-marginal-periferica-conceicao-evaristo-geovani-exercicios.md"

    cmd = f"python validador_educamob.py {draft_path} {destino}"
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout)
    if res.returncode != 0:
        print("[ERRO NO VALIDADOR]")
        print(res.stderr)
        raise RuntimeError("Falha na validação do Capítulo 61.")
    else:
        print(f"[SUCESSO] Capítulo 61 validado e homologado em {destino}!")
        if os.path.exists(draft_path):
            os.remove(draft_path)
            print("Rascunho temporário removido com sucesso!")

if __name__ == "__main__":
    gerar_exercicios()

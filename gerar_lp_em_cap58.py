# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Língua Portuguesa - Ensino Médio - Capítulo 58
Objeto: As Vanguardas Poéticas Brasileiras dos Anos 1950 e 1960 (Concretismo, Neoconcretismo de Ferreira Gullar, Poesia-Práxis e Tropicália)
Arquivo: em-lp-c58-obj1-poesia-concreta-haroldo-augusto-campos-tropicalia-exercicios.md
"""

import subprocess
import os

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def gerar_exercicios():
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for g in GABARITO_ALVO:
        contagem[g] += 1
    print(f"Distribuição de Gabarito Cap 58: {contagem}")

    questoes = []

    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================

    questoes.append({
        'id': 'q01',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Identifique o evento cultural e artístico que marcou o lançamento oficial da Poesia Concreta no Brasil em 1956:',
        'opcoes': {
            'a': 'A I Exposição Nacional de Arte Concreta sediada no Museu de Arte Moderna de São Paulo.',
            'b': 'A Semana de Arte Moderna realizada no Teatro Municipal de São Paulo em fevereiro.',
            'c': 'O I Congresso de Escritores Baianos promovido na cidade de Salvador.',
            'd': 'O Festival de Cinema de Santos com exibições de filmes mudos documentais.',
            'e': 'A Feira Internacional do Livro de Porto Alegre organizada no centro histórico.'
        },
        'resposta': 'a',
        'explicacao': 'Em dezembro de 1956, a I Exposição Nacional de Arte Concreta no MAM-SP oficializou o movimento da Poesia Concreta, reunindo poetas e artistas plásticos com propostas visuais revolucionárias.'
    })

    questoes.append({
        'id': 'q02',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Aponte os três poetas teóricos paulistas fundadores do grupo Noigandres na vanguarda concreta:',
        'opcoes': {
            'a': 'Mário de Andrade, Oswald de Andrade e Menotti del Picchia.',
            'b': 'Augusto de Campos, Haroldo de Campos e Décio Pignatari.',
            'c': 'Carlos Drummond de Andrade, Manuel Bandeira e Vinicius de Moraes.',
            'd': 'Ferreira Gullar, Mário Chamie e Wlademir Dias-Pino.',
            'e': 'Caetano Veloso, Gilberto Gil e Torquato Neto.'
        },
        'resposta': 'b',
        'explicacao': 'O grupo Noigandres foi formado pelos irmãos Augusto e Haroldo de Campos ao lado de Décio Pignatari, que formularam os manifestos e poemas fundamentais do Concretismo.'
    })

    questoes.append({
        'id': 'q03',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Assinale o título do manifesto programático publicado pelo grupo Noigandres em 1958 na revista Noigandres 4:',
        'opcoes': {
            'a': 'Manifesto Pau-Brasil.',
            'b': 'Manifesto Antropófago.',
            'c': 'Plano-Piloto para a Poesia Concreta.',
            'd': 'Manifesto Regionalista de 1926.',
            'e': 'Declaração dos Direitos da Palavra Poética.'
        },
        'resposta': 'c',
        'explicacao': 'Em 1958, o "Plano-Piloto para a Poesia Concreta" sintetizou os princípios teóricos do movimento, decretando o fim do verso tradicional e a adoção da estrutura verbivocovisual.'
    })

    questoes.append({
        'id': 'q04',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Reconheça a ruptura formal proclamada pelos poetas concretos em relação à tradição literária herdada:',
        'opcoes': {
            'a': 'A obrigatoriedade de compor sonetos alexandrinos de temática religiosa barroca.',
            'b': 'A proibição do uso de ilustrações gráficas e cartazes em publicações impressas.',
            'c': 'A exigência de que todos os poemas fossem declamados acompanhados por flautas clássicas.',
            'd': 'A proclamação do fim do verso linear discursivo em favor da organização espacial das palavras.',
            'e': 'A recusa ao uso de tipografias modernas em benefício da caligrafia gótica medieval.'
        },
        'resposta': 'd',
        'explicacao': 'Os concretistas decretaram a falência do verso linear silábico tradicional, propondo que a palavra fosse organizada no espaço da página de forma espacial, sintética e simultânea.'
    })

    questoes.append({
        'id': 'q05',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Indique os três níveis indissociáveis que formam a estrutura do poema concreto:',
        'opcoes': {
            'a': 'Introdução, desenvolvimento e conclusão argumentativa.',
            'b': 'Tese, antítese e síntese dialética formal.',
            'c': 'Metro decassílabo, rima rica e cesura medial.',
            'd': 'Prólogo, coro lírico e epílogo dramático.',
            'e': 'Verbal (sentido), vocal (som) e visual (disposição gráfica e cor).'
        },
        'resposta': 'e',
        'explicacao': 'A tríade verbivocovisual reúne a dimensão verbal (semântica), vocal (timbres, sonoridades) e visual (tipografia, topografia da página) como um corpo poético uno e integrado.'
    })

    questoes.append({
        'id': 'q06',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Observe a função do espaço em branco da página na poética da vanguarda concreta:',
        'opcoes': {
            'a': 'É um desperdício involuntário de papel provocado por erros de diagramação nas oficinas.',
            'b': 'Atua como elemento estrutural ativo de tensão, silêncio e significado para orientar o olhar.',
            'c': 'Serve exclusivamente para permitir anotações a lápis feitas por alunos durante as aulas.',
            'd': 'Indica que o autor não teve tempo hábil para concluir a redação das estrofes finais.',
            'e': 'Funciona como margem de segurança contra traças e umidade nos arquivos de bibliotecas.'
        },
        'resposta': 'b',
        'explicacao': 'Na poesia concreta, o branco do papel não é neutro nem vazio; ele funciona como elemento espacial de significação, comparável às pausas de silêncio na música moderna.'
    })

    questoes.append({
        'id': 'q07',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Assinale quem redigiu o célebre Manifesto Neoconcreto publicado nas páginas do Jornal do Brasil em 1959:',
        'opcoes': {
            'a': 'Augusto de Campos.',
            'b': 'Mário Chamie.',
            'c': 'Ferreira Gullar.',
            'd': 'Torquato Neto.',
            'e': 'Décio Pignatari.'
        },
        'resposta': 'c',
        'explicacao': 'O poeta maranhense Ferreira Gullar redigiu o "Manifesto Neoconcreto" em 1959, liderando a dissidência carioca ao lado de artistas plásticas como Lygia Clark e Lygia Pape.'
    })

    questoes.append({
        'id': 'q08',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Mencione a censura central feita pelos artistas neoconcretos à ortodoxia do Concretismo paulista:',
        'opcoes': {
            'a': 'A defesa exagerada de temas religiosos católicos medievais nas composições.',
            'b': 'O uso obrigatório de instrumentos musicais eletrônicos nas reuniões de saraus.',
            'c': 'A recusa em aceitar a literatura escrita por autores oriundos da região Nordeste.',
            'd': 'A frieza mecânica e o cientificismo matemático que transformavam o poema em mero objeto industrial.',
            'e': 'A proibição de circular livros em formato de bolso nas capitais do país.'
        },
        'resposta': 'd',
        'explicacao': 'O Neoconcretismo acusava a vanguarda paulista de cair em um mecanicismo cibernético frio, defendendo o resgate da subjetividade, da emoção e da sensibilidade viva da arte.'
    })

    questoes.append({
        'id': 'q09',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Determine a concepção inovadora de obra de arte postulada pelo Neoconcretismo:',
        'opcoes': {
            'a': 'A obra deve ser uma estátua de mármore isolada em redomas de vidro fechadas.',
            'b': 'A obra deve limitar-se a ilustrar livros escolares de gramática e história pátria.',
            'c': 'A obra é um cartaz de propaganda governamental para incentivar obras rodoviárias.',
            'd': 'A obra deve imitar os quadros renascentistas italianos pintados com tintas a óleo.',
            'e': 'A obra de arte é compreendida como um quase-corpo vivo que solicita a participação do espectador.'
        },
        'resposta': 'e',
        'explicacao': 'Para os neoconcretistas, a obra de arte não é uma máquina geométrica asséptica, mas um "quase-corpo" orgânico que convida o público à manipulação sensorial e ao afeto.'
    })

    questoes.append({
        'id': 'q10',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Identifique a obra-prima poética de Ferreira Gullar escrita durante o exílio em Buenos Aires e lançada em 1976:',
        'opcoes': {
            'a': 'Poema Sujo.',
            'b': 'A Rosa do Povo.',
            'c': 'Claro Enigma.',
            'd': 'Primeiros Cantos.',
            'e': 'Lavra Lavra.'
        },
        'resposta': 'a',
        'explicacao': 'Escrito na clandestinidade em Buenos Aires em 1975 e publicado no Brasil em 1976, o monumental Poema Sujo consolidou-se como o maior épico de resistência lírica de Ferreira Gullar.'
    })

    questoes.append({
        'id': 'q11',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Aponte a cidade de infância cuja memória física e afetiva é recuperada nos versos de Poema Sujo:',
        'opcoes': {
            'a': 'Recife em Pernambuco.',
            'b': 'Belo Horizonte em Minas Gerais.',
            'c': 'São Luís do Maranhão.',
            'd': 'Porto Alegre no Rio Grande do Sul.',
            'e': 'Curitiba no Paraná.'
        },
        'resposta': 'c',
        'explicacao': 'No Poema Sujo, Ferreira Gullar rememora com minúcia sensorial a sua infância em São Luís do Maranhão (os bondes, o Pelourinho, o cheiro das marés e a venda do pai).'
    })

    questoes.append({
        'id': 'q12',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Indique qual movimento poético foi fundado em 1962 por Mário Chamie com a publicação do livro Lavra Lavra:',
        'opcoes': {
            'a': 'O Concretismo paulista.',
            'b': 'O Neoconcretismo carioca.',
            'c': 'O Tropicalismo musical.',
            'd': 'A Poesia-Práxis.',
            'e': 'O Poema-Processo.'
        },
        'resposta': 'd',
        'explicacao': 'Mário Chamie lançou a Poesia-Práxis em 1962 com o livro Lavra Lavra, propondo a "palavra-germe" e o poema como ato produtivo e transformador.'
    })

    questoes.append({
        'id': 'q13',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Reconheça a proposta radical do movimento Poema-Processo articulado por Wlademir Dias-Pino em 1967:',
        'opcoes': {
            'a': 'O retorno obrigatório ao soneto clássico rimado com temática sacra.',
            'b': 'A proibição do uso de cores em capas de livros publicados no país.',
            'c': 'A obrigação de traduzir cantigas medievais provençais para o dialeto caipira.',
            'd': 'A substituição dos livros impressos por transmissões de radionovelas diárias.',
            'e': 'A abolição da palavra alfabética em favor de diagramas visuais e matrizes semióticas puras.'
        },
        'resposta': 'e',
        'explicacao': 'O Poema-Processo radicalizou a visualidade ao ponto de dispensar a própria palavra escrita, compondo obras apoiadas em gráficos, recortes e signos puramente visuais.'
    })

    questoes.append({
        'id': 'q14',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Assinale qual festival televisivo de música popular deflagrou publicamente o Movimento Tropicalista em outubro de 1967:',
        'opcoes': {
            'a': 'O III Festival de Música Popular Brasileira da TV Record.',
            'b': 'O Festival da Canção da TV Tupi de São Paulo.',
            'c': 'O Festival de Inverno da Universidade de Ouro Preto.',
            'd': 'O Festival Internacional da Canção do Teatro Municipal do Rio.',
            'e': 'O Encontro Nacional de Forró e Repente de Caruaru.'
        },
        'resposta': 'a',
        'explicacao': 'O III Festival da TV Record em outubro de 1967 consagrou a Tropicália quando Caetano cantou "Alegria, Alegria" e Gilberto Gil apresentou "Domingo no Parque".'
    })

    questoes.append({
        'id': 'q15',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Mencione a canção de Caetano Veloso acompanhada pelas guitarras elétricas dos Beat Boys que chocou a plateia em 1967:',
        'opcoes': {
            'a': 'Cálice.',
            'b': 'Alegria, Alegria.',
            'c': 'Águas de Março.',
            'd': 'Construção.',
            'e': 'Pra não Dizer que não Falei das Flores.'
        },
        'resposta': 'b',
        'explicacao': '"Alegria, Alegria", defendida com acompanhamento de guitarras elétricas de uma banda de rock argentina, rompeu com o purismo acústico da MPB da época.'
    })

    questoes.append({
        'id': 'q16',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Identifique a composição de Gilberto Gil defendida com Os Mutantes e arranjos sinfônicos do maestro Rogério Duprat:',
        'opcoes': {
            'a': 'Roda Viva.',
            'b': 'Ponteio.',
            'c': 'A Banda.',
            'd': 'Domingo no Parque.',
            'e': 'Disparada.'
        },
        'resposta': 'd',
        'explicacao': '"Domingo no Parque", com arranjo de Rogério Duprat e acompanhamento d\'Os Mutantes, narra uma tragédia na roda-gigante fundindo berimbau, rock e orquestra de vanguarda.'
    })

    questoes.append({
        'id': 'q17',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Aponte o artista plástico brasileiro criador da instalação ambiental Tropicália que inspirou o nome do movimento em 1967:',
        'opcoes': {
            'a': 'Candido Portinari.',
            'b': 'Emiliano Di Cavalcanti.',
            'c': 'Tarsila do Amaral.',
            'd': 'Victor Brecheret.',
            'e': 'Hélio Oiticica.'
        },
        'resposta': 'e',
        'explicacao': 'Hélio Oiticica criou no MAM-RJ a célebre instalação Tropicália (com areia, araras vivas e tecidos), que serviu de matriz estética e batizou o movimento da vanguarda musical.'
    })

    questoes.append({
        'id': 'q18',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Assinale qual poeta e letrista piauiense integrou o núcleo fundador e conceitual do Movimento Tropicalista:',
        'opcoes': {
            'a': 'Torquato Neto.',
            'b': 'Sousândrade.',
            'c': 'Castro Alves.',
            'd': 'Gonçalves Dias.',
            'e': 'Ledo Ivo.'
        },
        'resposta': 'a',
        'explicacao': 'Torquato Neto (1944–1972) foi o poeta seminal da Tropicália, autor de letras antológicas como "Geléia Geral" e responsável pela ponte entre o jornalismo cultural e a vanguarda.'
    })

    questoes.append({
        'id': 'q19',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Examine o princípio modernista de 1928 que foi resgatado e atualizado pelo Movimento Tropicalista:',
        'opcoes': {
            'a': 'O indianismo romântico e a exaltação da monarquia parlamentar lusitana.',
            'b': 'A Antropofagia oswaldiana, defendendo a deglutição crítica da cultura estrangeira.',
            'c': 'O culto parnasiano à forma métrica perfeita e às rimas ricas e raras.',
            'd': 'A imitação exclusiva dos poemas clássicos de Luís de Camões sobre navegações.',
            'e': 'A recusa ao uso de instrumentos musicais modernos em apresentações públicas.'
        },
        'resposta': 'b',
        'explicacao': 'A Tropicália retomou a Antropofagia de Oswald de Andrade: absorver a cultura pop internacional (rock, guitarras, cinema) e fundi-la com os ritmos populares brasileiros.'
    })

    questoes.append({
        'id': 'q20',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Indique qual ato repressivo do regime militar de 1968 interrompeu violentamente o movimento tropicalista com prisões e exílio:',
        'opcoes': {
            'a': 'A Lei Áurea.',
            'b': 'O Manifesto Republicano.',
            'c': 'O Ato Institucional Número Cinco (AI-5).',
            'd': 'A Constituição Cidadã de 1988.',
            'e': 'O Tratado de Tordesilhas.'
        },
        'resposta': 'c',
        'explicacao': 'Em dezembro de 1968, a edição do AI-5 radicalizou a censura e a repressão política. Poucos dias depois, Caetano Veloso e Gilberto Gil foram presos e, posteriormente, exilados em Londres.'
    })

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================

    questoes.append({
        'id': 'q21',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Relacione o surgimento da Poesia Concreta ao momento de otimismo e modernização vivido pelo Brasil na década de 1950:',
        'opcoes': {
            'a': 'O movimento dialogava com o desenvolvimentismo da era JK, com a fundação de Brasília e com a Bossa Nova, buscando uma sintaxe moderna e racional.',
            'b': 'A poesia concreta refletia a crise econômica provocada pela queda das exportações de café durante a Primeira Guerra Mundial.',
            'c': 'O grupo Noigandres foi criado por decreto oficial do governo para ensinar operários rurais a redigirem telegramas diplomáticos.',
            'd': 'A vanguarda visual apoiava o retorno da corte imperial ao Rio de Janeiro como forma de atrair capitais europeus.',
            'e': 'A poesia de 1956 pretendia substituir as ferrovias por transportes fluviais movidos a tração animal nas várzeas paulistas.'
        },
        'resposta': 'a',
        'explicacao': 'A década de 1950 no Brasil foi marcada pela fé no progresso industrial, no design moderno e na construção geométrica de Brasília. O Concretismo foi a expressão literária máxima dessa euforia racionalista.'
    })

    questoes.append({
        'id': 'q22',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Observe a sequência de transformações morfológicas operada no cartaz poético que desfigura o slogan do refrigerante norte-americano mais famoso do mundo:',
        'opcoes': {
            'a': 'O poema elogia a qualidade dos refrigerantes industriais e estimula o consumo infantil nas escolas públicas.',
            'b': 'A desconstrução fonética transforma o comando de consumo em baba, caco e culmina no canal de esgoto, criticando o imperialismo mercantil.',
            'c': 'O texto foi encomendado pela diretoria da fábrica de bebidas para celebrar o aumento dos lucros na capital paulista.',
            'd': 'As palavras foram dispostas em ordem alfabética para facilitar a memorização pelos funcionários de marketing das agências.',
            'e': 'O autor propunha a troca de refrigerantes por vinhos clássicos importados de vinícolas da Europa Ocidental.'
        },
        'resposta': 'b',
        'explicacao': 'Por meio de permutações sonoras e visuais, Pignatari desmonta o slogan publicitário: o comando "beba" degrada-se em "babe", o produto quebra-se em "caco" e o resultado do consumo acrítico deságua na "cloaca".'
    })

    questoes.append({
        'id': 'q23',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Analise a importância do recurso da paronomásia na construção dos poemas da vanguarda concreta:',
        'opcoes': {
            'a': 'Consiste no uso exclusivo de palavras proparoxítonas de origem grega para compor cantos heroicos medievais.',
            'b': 'Trata-se de uma técnica de impressão em relevo que permite a leitura de textos por pessoas com deficiência visual.',
            'c': 'Explora a semelhança sonora e gráfica entre palavras para gerar trocadilhos, espelhamentos e novos significados conceituais.',
            'd': 'Refere-se à proibição de utilizar verbos conjugados no passado em poemas dedicados à vida moderna.',
            'e': 'Constitui um método matemático para calcular a quantidade exata de tinta necessária para imprimir um folheto.'
        },
        'resposta': 'c',
        'explicacao': 'A paronomásia (associação por semelhança fonética e morfológica) é a engrenagem central da poesia concreta: permite que palavras vizinhas se fecundem mutuamente sem a mediação de conectivos sintáticos frouxos.'
    })

    questoes.append({
        'id': 'q24',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Diferencie a postura dos poetas concretistas paulistas da postura adotada pelo grupo neoconcreto carioca:',
        'opcoes': {
            'a': 'Os concretistas defendiam o verso livre romântico, enquanto os neoconcretistas exigiam o retorno do soneto decassílabo camoniano.',
            'b': 'Ambos os grupos pregavam a eliminação completa das artes plásticas e a substituição das telas por concertos corais operísticos.',
            'c': 'Os concretistas apoiavam a ditadura militar, ao passo que os neoconcretistas defendiam a monarquia parlamentarista no país.',
            'd': 'Os concretistas enfatizavam o rigor matemático e a cibernética, enquanto os neoconcretistas resgatavam a sensibilidade orgânica e o corpo vivo.',
            'e': 'Os concretistas recusavam a língua portuguesa, enquanto os neoconcretistas traduziam manifestos de marinheiros da Rússia czarista.'
        },
        'resposta': 'd',
        'explicacao': 'A dissidência neoconcreta rebelou-se contra a frieza analítica de São Paulo: enquanto o grupo Noigandres calculava o poema com precisão industrial, Gullar e Clark exigiam que a arte respirasse calor humano e participação corporal.'
    })

    questoes.append({
        'id': 'q25',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Aponte o objetivo político e pedagógico de Ferreira Gullar durante a sua liderança no CPC da UNE nos anos 1960:',
        'opcoes': {
            'a': 'Promover a exportação de romances clássicos brasileiros para bibliotecas e universidades dos Estados Unidos.',
            'b': 'Restringir o acesso aos teatros e museus apenas aos estudantes de pós-graduação das capitais do Sudeste.',
            'c': 'Colocar a arte a serviço da conscientização social dos trabalhadores e camponeses por meio de uma linguagem acessível e engajada.',
            'd': 'Traduzir tratados de astronomia clássica para serem distribuídos gratuitamente aos operários das fábricas têxteis.',
            'e': 'Financiar a compra de instrumentos orquestrais para apresentações de óperas italianas nas praças públicas.'
        },
        'resposta': 'c',
        'explicacao': 'No Centro Popular de Cultura (CPC) da UNE, Ferreira Gullar defendeu uma arte transformadora: o artista deveria abandonar a torre de marfim e comunicar-se com o povo para despertar a consciência crítica sobre as injustiças sociais.'
    })

    questoes.append({
        'id': 'q26',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Examine por que o Poema Sujo de Ferreira Gullar recebeu essa denominação por parte de seu criador:',
        'opcoes': {
            'a': 'Porque foi manuscrito com carvão em pedaços de papelão recolhidos das lixeiras das fábricas portenhas.',
            'b': 'Porque rompe com a limpeza geométrica das vanguardas para resgatar a matéria impura da vida: fome, medo, sujeira e sexo.',
            'c': 'Porque continha termos censurados pelo código postal argentino que proibiam remessas de correspondências para o Brasil.',
            'd': 'Porque o autor desejava provocar escândalo no meio eclesiástico para obter espaço em colunas de fofocas de jornais.',
            'e': 'Porque os versos foram compostos em um galpão abandonado que não possuía iluminação elétrica nem água potável.'
        },
        'resposta': 'b',
        'explicacao': 'Gullar chamou o poema de "sujo" porque nele não há assepsia: o poema acolhe a poeira das ruas, a indigência dos casebres, o cuspe, o sexo sem culpa e as dores da infância, afirmando a vida material contra a morte do exílio.'
    })

    questoes.append({
        'id': 'q27',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Explique o conceito de "palavra-germe" formulado por Mário Chamie na Poesia-Práxis em 1962:',
        'opcoes': {
            'a': 'A palavra poética deve ser plantada em vasos de cerâmica nas salas de aula para ensinar botânica aos estudantes.',
            'b': 'A palavra atua como núcleo gerador de ação e trabalho, irradiando novos sentidos contextuais a partir de suas raízes lexicais.',
            'c': 'O vocábulo deve ser submetido a tratamentos bacteriológicos em laboratório para evitar a propagação de micoses.',
            'd': 'A linguagem precisa imitar os cânticos de pastoreio tradicionais dos vaqueiros das estâncias do Rio Grande do Sul.',
            'e': 'A palavra poética é compreendida como um enfeite tipográfico destinado exclusivamente ao adorno de cartões de Natal.'
        },
        'resposta': 'b',
        'explicacao': 'Na Poesia-Práxis, a palavra-germe é a matriz viva: não é um objeto estático para ser contemplado na parede, mas um núcleo dinâmico que deflagra sentidos e reflete o ato de transformação humana da realidade pelo trabalho.'
    })

    questoes.append({
        'id': 'q28',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Avalie a celeuma provocada pelo emprego da guitarra elétrica por Caetano Veloso e Gilberto Gil em 1967:',
        'opcoes': {
            'a': 'O instrumento foi proibido pela alfândega brasileira por não possuir certificado de segurança elétrica de engenharia.',
            'b': 'Os organizadores do festival cancelaram o evento por considerarem que o som da guitarra perturbava o repouso dos vizinhos.',
            'c': 'A plateia exigiu que as guitarras fossem substituídas imediatamente por gaitas de fole tradicionais escocesas.',
            'd': 'Setores nacionalistas atacaram o instrumento como invasão imperialista americana, enquanto os tropicalistas o deglutiam antropofagicamente.',
            'e': 'Os maestros clássicos aplaudiram o instrumento por considerá-lo perfeito para interpretar concertos barrocos de Vivaldi.'
        },
        'resposta': 'd',
        'explicacao': 'Houve até passeata contra a guitarra elétrica liderada por setores de esquerda que viam o instrumento como símbolo da invasão cultural dos EUA; Caetano e Gil responderam com a deglutição antropofágica do rock para renovar a MPB.'
    })

    questoes.append({
        'id': 'q29',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Assinale como a Tropicália articulava no mesmo verso contradições históricas fundamentais da realidade brasileira:',
        'opcoes': {
            'a': 'Negava a existência da pobreza no país, retratando o Brasil como um paraíso industrial sem conflitos sindicais.',
            'b': 'Imitava servilmente a canção francesa romântica do século dezenove, excluindo qualquer referência ao cotidiano das ruas.',
            'c': 'Defendia o fechamento das estações de televisão para incentivar os jovens a frequentarem exclusivamente espetáculos de ópera.',
            'd': 'Propôs a eliminação de todos os ritmos nordestinos em favor do jazz instrumental executado em salas fechadas.',
            'e': 'Justapunha no mesmo mosaico o arcaico e o moderno: palafitas e Brasília, Bossa Nova e o brega kitsch, o satélite e a procissão.'
        },
        'resposta': 'e',
        'explicacao': 'A marca estética da Tropicália foi expor as fraturas do Brasil: somos simultaneamente o país da arquitetura modernista de Niemeyer e das palafitas de mocambos, do satélite espacial e do coronelismo arcaico.'
    })

    questoes.append({
        'id': 'q30',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Interprete a imagem repetida das "pessoas na sala de jantar" na célebre canção "Panis et Circensis":',
        'opcoes': {
            'a': 'Representa a alienação da família burguesa tradicional, confinada em rituais mesquinhos e indiferente às lutas de sua época.',
            'b': 'Elogia os bons costumes e a etiqueta das elites que realizavam jantares beneficentes em apoio a hospitais paroquiais.',
            'c': 'Constitui uma advertência aos garçons sobre a necessidade de manter a toalha de mesa sempre limpa durante os banquetes.',
            'd': 'Refere-se a um grupo de operários grevistas que ocupou o refeitório da montadora de automóveis durante as negociações salariais.',
            'e': 'Homenageia os construtores de móveis de jacarandá que decoravam os palacetes coloniais da cidade de Salvador.'
        },
        'resposta': 'a',
        'explicacao': 'As "pessoas na sala de jantar ocupadas em nascer e morrer" simbolizam a classe média alienada que fecha as cortinas para os crimes da ditadura e para as misérias do país, preocupada apenas com suas rotinas egoístas.'
    })

    questoes.append({
        'id': 'q31',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Examine o significado iconográfico da capa do disco manifesto Tropicália ou Panis et Circensis lançado em 1968:',
        'opcoes': {
            'a': 'Exibe os cantores fardados com uniformes militares para prestar homenagem às forças armadas do governo republicano.',
            'b': 'Apresenta os artistas em trajes esportivos competindo em uma partida de futebol nos gramados do estádio do Maracanã.',
            'c': 'Parodia a tradicional foto de família burguesa com deboche e ironia, destacando o maestro Duprat empunhando um penico.',
            'd': 'Mostra os poetas concretistas reunidos em uma assembleia sindical exigindo aumento salarial para os tipógrafos paulistas.',
            'e': 'Reproduz fielmente uma tela sacra renascentista encomendada pelo Vaticano para ilustrar o altar da basílica nacional.'
        },
        'resposta': 'c',
        'explicacao': 'A capa do disco de 1968 é um monumento ao deboche: simula um retrato de família tradicional, mas traz Caetano com quadro de Nara Leão, Gil sentado no chão e Duprat segurando um penico como xícara, desestabilizando o decoro burguês.'
    })

    questoes.append({
        'id': 'q32',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Compreenda a crítica política e histórica embutida no título latino Panis et Circensis (Pão e Circo):',
        'opcoes': {
            'a': 'Constitui uma campanha governamental para baratear a farinha de trigo e incentivar a abertura de circos itinerantes nas vilas.',
            'b': 'Expressa uma celebração poética das antigas festividades gladiatórias realizadas no coliseu romano durante o império.',
            'c': 'Indica que todos os compositores da vanguarda eram devotos dos cultos pagãos da Roma antiga de Júlio César.',
            'd': 'Denuncia a manipulação ideológica da ditadura e da mídia, que anestesiam a população com migalhas e entretenimento vazio.',
            'e': 'Representa um método pedagógico criado para ensinar latim e história antiga aos filhos de operários das periferias.'
        },
        'resposta': 'd',
        'explicacao': 'A expressão clássica "Pão e Circo" é mobilizada para denunciar o conluio entre o autoritarismo militar e a televisão de massa: distrair a população com entretenimento superficial enquanto o povo é despojado de seus direitos.'
    })

    questoes.append({
        'id': 'q33',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Aponte como os poetas da vanguarda concreta paulista relacionavam-se com a tradição literária do passado brasileiro:',
        'opcoes': {
            'a': 'Eles defendiam a queima de todos os livros publicados no Brasil antes da fundação da revista Noigandres.',
            'b': 'Eles resgataram e revalorizaram autores experimentais marginalizados pela crítica tradicional, como Sousândrade e Gregório de Matos.',
            'c': 'Eles imitavam exclusivamente as rimas dos sonetos parnasianos de Olavo Bilac sobre estrelas celestes.',
            'd': 'Eles proibiram a leitura dos romancistas românticos sob a acusação de que a prosa adormece a mente dos operários.',
            'e': 'Eles rejeitavam qualquer estudo histórico, sustentando que a poesia mundial havia começado em 1956 na cidade de São Paulo.'
        },
        'resposta': 'b',
        'explicacao': 'Haroldo e Augusto de Campos criaram a teoria do "paverer" e recuperaram mestres negligenciados, redescobrindo o gênio inventivo do barroco Gregório de Matos e a prodigiosa vanguarda de Sousândrade em O Guesa.'
    })

    questoes.append({
        'id': 'q34',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Identifique o desfecho político sofrido pelos líderes da Tropicália com a promulgação do AI-5 no final de 1968:',
        'opcoes': {
            'a': 'Caetano Veloso e Gilberto Gil foram presos pela polícia da ditadura militar e forçados a um doloroso exílio em Londres.',
            'b': 'Os cantores foram condecorados pelo presidente da república com medalhas de honra ao mérito em solenidade no Planalto.',
            'c': 'O movimento encerrou-se espontaneamente devido ao desinteresse dos jovens que preferiram frequentar concertos de valsa.',
            'd': 'Os compositores foram nomeados diretores da orquestra sinfônica nacional para conduzir marchas patrióticas de desfile.',
            'e': 'Os artistas abandonaram a música e foram contratados como executivos de empresas multinacionais de automobilismo.'
        },
        'resposta': 'a',
        'explicacao': 'Após a decretação do AI-5 em dezembro de 1968, a tolerância com a iconoclastia acabou: Caetano e Gil foram detidos, encarcerados e empurrados para o exílio em Londres em 1969.'
    })

    questoes.append({
        'id': 'q35',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Assinale a intersecção entre as artes visuais e a vanguarda poética nas criações de Lygia Clark (Bichos) e Hélio Oiticica (Parangolés):',
        'opcoes': {
            'a': 'Ambos defendiam o retorno da pintura em molduras de madeira dourada fixadas nas paredes dos museus de arte antiga.',
            'b': 'Ambos criaram obras que abandonavam a passividade da contemplação estética para exigir a manipulação física e corporal pelo espectador.',
            'c': 'Ambos pintavam retratos oficiais de ministros de estado e desembargadores de tribunais de justiça.',
            'd': 'Ambos proibiam que o público tocasse em suas obras sob pena de detenção por vandalismo patrimonial.',
            'e': 'Ambos utilizavam exclusivamente tintas aquosas feitas com flores silvestres colhidas nos vales do Rio de Janeiro.'
        },
        'resposta': 'b',
        'explicacao': 'Tanto os Bichos articuláveis de Lygia Clark quanto as capas e estandartes dos Parangolés de Oiticica rompem a distância passiva: a arte só existe quando o corpo do espectador a toca, veste e movimenta.'
    })

    questoes.append({
        'id': 'q36',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Analise a relevância dos Festivais de Música da TV Record na formação da consciência cultural brasileira nos anos 1960:',
        'opcoes': {
            'a': 'Eles eram assistidos apenas por diplomatas estrangeiros e não possuíam repercussão entre as famílias das periferias urbanas.',
            'b': 'Eles exibiam apenas cantores líricos europeus que interpretavam partituras clássicas em língua alemã.',
            'c': 'Eles foram boicotados pelos estudantes universitários por proibirem debates sobre política e sociedade nos palcos.',
            'd': 'Eles transformaram a televisão em arena viva de debates políticos, estéticos e geracionais que mobilizavam toda a opinião pública nacional.',
            'e': 'Eles limitavam-se a sortear automóveis e prêmios em barras de ouro para atrair anunciantes de cosméticos femininos.'
        },
        'resposta': 'd',
        'explicacao': 'Os Festivais da Record eram verdadeiras praças públicas eletrônicas: neles o país parava para vaiar ou aplaudir, projetando os grandes dilemas entre tradição e vanguarda, ditadura e liberdade.'
    })

    questoes.append({
        'id': 'q37',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Como a teoria da informação e a semiótica foram incorporadas pelos poetas concretistas na concepção do poema?',
        'opcoes': {
            'a': 'Os autores utilizavam conceitos de ruído, redundância e código visual para otimizar o fluxo de informação poética no espaço da página.',
            'b': 'Os poetas abandonaram as letras e passaram a publicar apenas listas de números binários decodificados por computadores antigos.',
            'c': 'A semiótica serviu para justificar a reprodução servil dos manuais de redação comercial das ferrovias inglesas.',
            'd': 'A teoria da informação proibiu o uso de qualquer palavra que contivesse mais de três letras consoantes em suas sílabas.',
            'e': 'Os autores usavam a semiótica apenas para calcular os lucros gerados pela venda de ingressos na exposição do MAM.'
        },
        'resposta': 'a',
        'explicacao': 'Inspirados em Max Bense e Norbert Wiener, os concretistas trataram o poema como um circuito semiótico de alta densidade informativa: reduzir a redundância, combater o ruído discursivo e explorar a eficácia óptica do signo.'
    })

    questoes.append({
        'id': 'q38',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Identifique o papel desempenhado pelo maestro Rogério Duprat na sonoridade revolucionária do Movimento Tropicalista:',
        'opcoes': {
            'a': 'Ele atuava como censor oficial do governo encarregado de cortar trechos subversivos das letras musicais.',
            'b': 'Ele criou arranjos orquestrais de vanguarda que fundiam técnicas sinfônicas contemporâneas ao som de guitarras elétricas e ritmos populares.',
            'c': 'Ele impôs o uso obrigatório de sanfonas de fole em todas as faixas do álbum manifesto de 1968.',
            'd': 'Ele financiou a construção de fábricas de discos para substituir as gravadoras estrangeiras que atuavam no Rio.',
            'e': 'Ele ensinava técnicas vocais clássicas para que os cantores eliminassem qualquer sotaque baiano de suas interpretações.'
        },
        'resposta': 'b',
        'explicacao': 'Rogério Duprat foi o arquiteto sonoro da Tropicália: trazendo a bagagem da música erudita atonal e concreta, ele desenhou arranjos vertiginosos que uniram violoncelos sinfônicos e distorção de guitarras pop.'
    })

    questoes.append({
        'id': 'q39',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Explique por que a crítica à publicidade comercial no Concretismo era operada a partir da própria linguagem da propaganda:',
        'opcoes': {
            'a': 'Porque os poetas não conheciam nenhuma outra forma literária e foram obrigados a copiar anúncios de jornais de bairro.',
            'b': 'Porque os autores acreditavam que os slogans comerciais eram mais belos do que as obras de Camões e Shakespeare.',
            'c': 'Porque eles eram donos de agências de publicidade multinacionais e usavam a poesia para vender produtos encalhados.',
            'd': 'Porque a desconstrução interna do cartaz e do jingle expunha a artificialidade e a manipulação do consumo sem recorrer ao moralismo fácil.',
            'e': 'Porque a legislação do Estado Novo exigia que toda produção artística contivesse mensagens de apoio às marcas estatais.'
        },
        'resposta': 'd',
        'explicacao': 'Em vez de fazer discursos morais externos contra o capitalismo, o poema concreto apropria-se do jingle, da fonte tipográfica e do layout publicitário para implodi-los por dentro (como em "Beba Coca-Cola").'
    })

    questoes.append({
        'id': 'q40',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Assinale como a Poesia Concreta antecipou a comunicação visual e digital das redes contemporâneas:',
        'opcoes': {
            'a': 'Criou as primeiras placas de circuitos integrados de silício utilizadas nos servidores de internet da década de sessenta.',
            'b': 'Exigiu que todos os cidadãos brasileiros comprassem aparelhos de telex para receber poemas diários em casa.',
            'c': 'Antecipou a velocidade da leitura não linear, a fragmentação semiótica, o hipertexto e a fusão de palavra, imagem e design das telas digitais.',
            'd': 'Proibiu a impressão de livros em papel, decretando que a poesia só poderia circular por ondas de rádio amador.',
            'e': 'Previu a invenção da televisão em cores e desenhou os primeiros aparelhos de tubo comercializados no Sudeste.'
        },
        'resposta': 'c',
        'explicacao': 'Muito antes da internet e dos smartphones, os concretistas perceberam que a leitura do futuro seria visual, sintética, fragmentária e espacial, concebendo o poema como verdadeira matriz hipertextual.'
    })

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em Etapa 1 e Etapa 2
    # =========================================================================

    questoes.append({
        'id': 'q41',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'No poema "Beba Coca-Cola" (1957) de Décio Pignatari, analise o alcance político e estético do recuo espacial da palavra "cloaca":',
        'opcoes': {
            'a': 'O recuo visual e a localização da palavra no canto inferior direito funcionam como o escoadouro dos dejetos da sociedade de consumo mercantil.',
            'b': 'Trata-se de um erro tipográfico involuntário gerado pelo deslocamento da régua de tipos durante a prensagem na oficina gráfica.',
            'c': 'A palavra foi posicionada na margem para atender a determinações sanitárias que exigiam a identificação de fossas sépticas nos edifícios.',
            'd': 'O termo foi afastado do bloco principal para que os leitores pudessem recortar a página e utilizá-la como rótulo de garrafas.',
            'e': 'O recuo simula a subida triunfal das bolhas de gás carbônico na taça de cristal dos banquetes aristocráticos.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Compreender a topografia do poema concreto. Cada milímetro da página carrega peso de significado; a disposição das letras no espaço substitui a subordinação gramatical discursiva tradicional.
- **Etapa 2:** Analisar a conclusão semiótica. Ao empurrar o termo "cloaca" para a extremidade inferior direita, isolado do bloco inicial ("beba coca cola / babe cola / caco"), Pignatari constrói visualmente o ralo ou esgoto por onde a euforia do consumo capitalista descarrega seus dejetos na vida urbana. A alternativa correta é a letra A.''',
        'etapa1': 'Compreender a topografia do poema concreto. Cada milímetro da página carrega peso de significado; a disposição das letras no espaço substitui a subordinação gramatical discursiva tradicional.',
        'etapa2': 'Analisar a conclusão semiótica. Ao empurrar o termo "cloaca" para a extremidade inferior direita, isolado do bloco inicial ("beba coca cola / babe cola / caco"), Pignatari constrói visualmente o ralo ou esgoto por onde a euforia do consumo capitalista descarrega seus dejetos na vida urbana. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q42',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Examine como a polifonia e o ritmo da respiração humana estruturam o longo épico Poema Sujo de Ferreira Gullar:',
        'opcoes': {
            'a': 'Gullar utilizou compassos binários mecânicos inspirados no tic-tac de relógios para cronometrar a leitura do poema.',
            'b': 'A musicalidade liberta-se da métrica fixa para seguir a respiração ofegante do corpo acuado pelo terror do exílio e a pulsação viva da memória de São Luís.',
            'c': 'O texto foi composto em estrofes camonianas regulares de dez sílabas poéticas para demonstrar fidelidade às regras clássicas.',
            'd': 'O autor registrou apenas os gritos dos guardas da fronteira argentina para compor uma peça teatral sem versos escritos.',
            'e': 'O ritmo foi adaptado às regras de oratória forense utilizadas pelos advogados que defendiam presos políticos nos tribunais militares.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Situar as condições de feitura do Poema Sujo. Escrito em Buenos Aires em 1975 sob cerco da Operação Condor, Gullar acreditava que seria morto e escreveu seu testamento poético antes do fim.
- **Etapa 2:** Interpretar a forma resultante. O poema não tolera o formalismo frio; seu verso é livre, musical, sincopado e respira com a ansiedade, o medo e a urgência biológica de quem vomita a totalidade de suas lembranças para não ser apagado pela ditadura. A alternativa correta é a letra B.''',
        'etapa1': 'Situar as condições de feitura do Poema Sujo. Escrito em Buenos Aires em 1975 sob cerco da Operação Condor, Gullar acreditava que seria morto e escreveu seu testamento poético antes do fim.',
        'etapa2': 'Interpretar a forma resultante. O poema não tolera o formalismo frio; seu verso é livre, musical, sincopado e respira com a ansiedade, o medo e a urgência biológica de quem vomita a totalidade de suas lembranças para não ser apagado pela ditadura. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q43',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Confronte a concepção de poema como "objeto" (Concretismo) com a concepção de poema como "ato" (Poesia-Práxis de Mário Chamie):',
        'opcoes': {
            'a': 'O Concretismo defendia a declamação em praça pública, enquanto a Práxis exigia que os poemas fossem arquivados em cofres bancários.',
            'b': 'Ambas as vanguardas rejeitavam qualquer experimentação linguística, recomendando o retorno aos manuais parnasianos do século dezenove.',
            'c': 'Enquanto o Concretismo enfatizava a montagem geométrica visual da palavra na página, a Práxis propunha a palavra como matriz dinâmica de trabalho social e transformação semântica.',
            'd': 'O Concretismo apoiava o teatro lírico italiano, ao passo que a Práxis compunha marchinhas de carnaval para o rádio paulista.',
            'e': 'Ambos os movimentos foram fundados por decretos governamentais que obrigavam as indústrias a publicar versos em suas embalagens.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Analisar o poema-objeto concreto. O concretismo trata a palavra como signo material óptico e sonoro estruturado no espaço da página com cálculo geométrico.
- **Etapa 2:** Confrontar com a Poesia-Práxis. Chamie considerava o poema-objeto excessivamente estático e contemplativo; para ele, o poema deve ser um "ato" de trabalho e produção (práxis), em que a "palavra-germe" desencadeia desdobramentos críticos sobre as relações reais de poder e produção. A alternativa correta é a letra C.''',
        'etapa1': 'Analisar o poema-objeto concreto. O concretismo trata a palavra como signo material óptico e sonoro estruturado no espaço da página com cálculo geométrico.',
        'etapa2': 'Confrontar com a Poesia-Práxis. Chamie considerava o poema-objeto excessivamente estático e contemplativo; para ele, o poema deve ser um "ato" de trabalho e produção (práxis), em que a "palavra-germe" desencadeia desdobramentos críticos sobre as relações reais de poder e produção. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q44',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Analise a crítica ao comodismo burguês nos versos de "Panis et Circensis": "Mas as pessoas na sala de jantar / São ocupadas em nascer e morrer":',
        'opcoes': {
            'a': 'Elogia a dedicação das famílias aristocráticas que investiam suas rendas em melhorias urbanísticas na capital paulista.',
            'b': 'Critica os agricultores rurais que deixavam de colher os cereais para participar de festas de casamento nos arraiais.',
            'c': 'Lamenta a falta de restaurantes populares capazes de servir refeições nutritivas aos operários das montadoras de veículos.',
            'd': 'Desnuda a mediocridade vegetativa da classe média que, enclausurada em seus hábitos domésticos, ignora a violência política e a vertigem transformadora da arte.',
            'e': 'Comprova que os autores pretendiam incentivar a abertura de salas de jantar em todas as escolas públicas do país.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Examinar a metáfora da "sala de jantar". A sala de jantar é o espaço fechado da domesticidade burguesa, das refeições seguras e das conversas fúteis entre parentes abastados.
- **Etapa 2:** Interpretar a contundência da crítica. Estar "ocupadas em nascer e morrer" reduz a existência ao ciclo biológico animal; os tropicalistas denunciam a renúncia da burguesia à vida cívica, poética e histórica diante da ditadura e da miséria que rondam a porta de suas casas. A alternativa correta é a letra D.''',
        'etapa1': 'Examinar a metáfora da "sala de jantar". A sala de jantar é o espaço fechado da domesticidade burguesa, das refeições seguras e das conversas fúteis entre parentes abastados.',
        'etapa2': 'Interpretar a contundência da crítica. Estar "ocupadas em nascer e morrer" reduz a existência ao ciclo biológico animal; os tropicalistas denunciam a renúncia da burguesia à vida cívica, poética e histórica diante da ditadura e da miséria que rondam a porta de suas casas. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q45',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Examine o significado da abolição da palavra alfabética no movimento do Poema-Processo (1967):',
        'opcoes': {
            'a': 'Buscava censurar as produções literárias para que os operários analfabetos não aprendessem a votar nas eleições municipais.',
            'b': 'Demonstrava a impossibilidade de imprimir livros no país devido à falta crônica de papel celulose no mercado nacional.',
            'c': 'Tratava-se de um jogo lúdico infantil destinado exclusivamente a entreter crianças em colônias de férias de verão.',
            'd': 'Decorria de uma imposição da polícia política que proibia o uso do alfabeto latino em manifestos de estudantes universitários.',
            'e': 'Consistia na pesquisa do limite semiótico da arte visual, postulando que a comunicação estética pode operar plenamente através de signos gráficos e diagramas puros.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Investigar a proposta de Wlademir Dias-Pino no Poema-Processo. O movimento sustentava o lema "processo: comunicação visual", levando ao extremo a desintegração do poema tradicional.
- **Etapa 2:** Analisar a tese teórica. Ao eliminar a palavra verbal e utilizar matrizes, perfurações e diagramas manipuláveis, o Poema-Processo defendeu que o ato poético reside na estrutura do signo visual e na decodificação do receptor, independentemente da língua falada. A alternativa correta é a letra E.''',
        'etapa1': 'Investigar a proposta de Wlademir Dias-Pino no Poema-Processo. O movimento sustentava o lema "processo: comunicação visual", levando ao extremo a desintegração do poema tradicional.',
        'etapa2': 'Analisar a tese teórica. Ao eliminar a palavra verbal e utilizar matrizes, perfurações e diagramas manipuláveis, o Poema-Processo defendeu que o ato poético reside na estrutura do signo visual e na decodificação do receptor, independentemente da língua falada. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q46',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Avalie como a Tropicália atualizou o conceito de Antropofagia contra o purismo nacionalista xenófobo da década de 1960:',
        'opcoes': {
            'a': 'Os tropicalistas defendiam o banimento total de ritmos brasileiros em benefício exclusivo das canções do rock britânico.',
            'b': 'Ao deglutir a tecnologia da guitarra elétrica e a cultura pop internacional, o movimento afirmou uma identidade brasileira aberta, híbrida e sem complexo de inferioridade.',
            'c': 'O grupo propunha a expulsão de músicos estrangeiros que se apresentassem em festivais de música popular nas capitais.',
            'd': 'A Tropicália adotou as normas estritas dos corais jesuíticos quinhentistas para moralizar os hábitos da juventude urbana.',
            'e': 'Os artistas sustentavam que a música popular brasileira devia ser executada apenas em aldeias indígenas do interior do país.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Recuperar o conceito de Antropofagia formulado por Oswald de Andrade em 1928: não se fechar ao mundo por xenofobia nem imitar servilmente a metrópole, mas devorar o elemento externo para enriquecer a identidade local.
- **Etapa 2:** Analisar a prática tropicalista. Enquanto a esquerda purista condenava a guitarra elétrica como "invasão yankee", Caetano e Gil devoravam o rock, o psicodelismo e a cultura pop, misturando-os ao berimbau e ao baião, gerando uma síntese de vanguarda que internacionalizou a música brasileira. A alternativa correta é a letra B.''',
        'etapa1': 'Recuperar o conceito de Antropofagia formulado por Oswald de Andrade em 1928: não se fechar ao mundo por xenofobia nem imitar servilmente a metrópole, mas devorar o elemento externo para enriquecer a identidade local.',
        'etapa2': 'Analisar a prática tropicalista. Enquanto a esquerda purista condenava a guitarra elétrica como "invasão yankee", Caetano e Gil devoravam o rock, o psicodelismo e a cultura pop, misturando-os ao berimbau e ao baião, gerando uma síntese de vanguarda que internacionalizou a música brasileira. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q47',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Analise a analogia formulada pelos poetas concretos entre o espaço em branco da página e os silêncios na música serial de Anton Webern:',
        'opcoes': {
            'a': 'O branco servia para indicar aos leitores os momentos em que deveriam tossir durante as sessões de declamação pública.',
            'b': 'A analogia decorreu da obrigação judicial de incluir partituras orquestrais em todas as edições de poesia contemporânea.',
            'c': 'O espaço em branco funciona como elemento construtivo e relacional que modula a percepção temporal e visual dos signos poéticos.',
            'd': 'O silêncio musical foi citado para justificar a recusa dos concretistas em participar de programas de auditório na televisão.',
            'e': 'A comparação visava provar que a música moderna não possui valor estético e deve ser substituída por transmissões de rádio amador.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Investigar a referência de Webern para o grupo Noigandres. Na música serial de Webern, o intervalo de silêncio possui o mesmo peso sonoro e estrutural que a nota emitida.
- **Etapa 2:** Transpor para a topografia da página. Na poesia concreta, o papel em branco não é ausência de escrita; é espaço ativo que separa, aproxima e tensiona as palavras, funcionando como matriz de pausas e ressonâncias visuais. A alternativa correta é a letra C.''',
        'etapa1': 'Investigar a referência de Webern para o grupo Noigandres. Na música serial de Webern, o intervalo de silêncio possui o mesmo peso sonoro e estrutural que a nota emitida.',
        'etapa2': 'Transpor para a topografia da página. Na poesia concreta, o papel em branco não é ausência de escrita; é espaço ativo que separa, aproxima e tensiona as palavras, funcionando como matriz de pausas e ressonâncias visuais. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q48',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Examine o conceito de "quase-corpo" defendido por Ferreira Gullar no Manifesto Neoconcreto de 1959:',
        'opcoes': {
            'a': 'A obra artística deve ser manuseada exclusivamente por médicos patologistas em autópsias judiciais.',
            'b': 'O conceito exigia que os poemas fossem impressos sobre peles de animais silvestres abatidos na caatinga.',
            'c': 'A arte deve imitar com perfeição fotográfica os músculos e esqueletos humanos desenhados nos compêndios de anatomia.',
            'd': 'A obra de arte recusa a condição de objeto mecânico para afirmar-se como organismo sensível cuja plenitude depende do contato vivo com o participante.',
            'e': 'Trata-se de uma tese médica sobre os efeitos da fadiga muscular em operários das linhas de montagem metalúrgicas.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Compreender a crítica à geometria estéril no Manifesto Neoconcreto. Gullar afirma que a forma geométrica pura corre o risco de virar mero desenho técnico se desprovida de pulsação sensível.
- **Etapa 2:** Analisar a definição do "quase-corpo". A obra de arte neoconcreta transcende a matéria inanimada para comportar-se como uma quase-presença viva: ela possui calor, exige a manipulação tátil e se realiza na troca afetiva com quem a experiencia. A alternativa correta é a letra D.''',
        'etapa1': 'Compreender a crítica à geometria estéril no Manifesto Neoconcreto. Gullar afirma que a forma geométrica pura corre o risco de virar mero desenho técnico se desprovida de pulsação sensível.',
        'etapa2': 'Analisar a definição do "quase-corpo". A obra de arte neoconcreta transcende a matéria inanimada para comportar-se como uma quase-presença viva: ela possui calor, exige a manipulação tátil e se realiza na troca afetiva com quem a experiencia. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q49',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Analise a tensão política e cultural vivida no emblemático ano de 1968 no Brasil:',
        'opcoes': {
            'a': 'O ano foi marcado pela estabilidade institucional pacífica e pela ausência de qualquer manifestação de protesto nas universidades.',
            'b': 'O país vivenciou a transição tranquila para um regime parlamentarista sob aclamação unânime dos sindicatos de trabalhadores rurais.',
            'c': 'O governo federal extinguiu a censura prévia e financiou viagens de artistas populares para promover o folclore nacional no exterior.',
            'd': 'As manifestações artísticas foram proibidas em virtude de uma epidemia de febre amarela que isolou as capitais litorâneas.',
            'e': 'Houve a confluência de intensa efervescência de vanguarda e resistência cívica (Passeata dos 100 Mil, Tropicália) brutalmente sufocada pelo endurecimento do AI-5.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Reconstituir a cronologia de 1968. O ano começou com efervescência cultural extraordinária (festivais de TV, disco Tropicália, grandes manifestações estudantis como a Passeata dos Cem Mil no Rio).
- **Etapa 2:** Analisar o fechamento repressivo. A resposta do regime militar veio em 13 de dezembro com o AI-5: suspensão de direitos constitucionais, fechamento do parlamento, censura oficial irrestrita e início dos "anos de chumbo", desmantelando os movimentos de vanguarda aberta. A alternativa correta é a letra E.''',
        'etapa1': 'Reconstituir a cronologia de 1968. O ano começou com efervescência cultural extraordinária (festivais de TV, disco Tropicália, grandes manifestações estudantis como a Passeata dos Cem Mil no Rio).',
        'etapa2': 'Analisar o fechamento repressivo. A resposta do regime militar veio em 13 de dezembro com o AI-5: suspensão de direitos constitucionais, fechamento do parlamento, censura oficial irrestrita e início dos "anos de chumbo", desmantelando os movimentos de vanguarda aberta. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q50',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Examine o diálogo estético entre a Poesia Concreta e a chamada "Bossa Nova Gráfica" no design editorial brasileiro dos anos 1950:',
        'opcoes': {
            'a': 'Ambas compartilhavam a valorização das fontes limpas e sem serifa, o despojamento ornamental, a geometrização funcional e o dinamismo visual.',
            'b': 'O design editorial recusava a poesia concreta sob a alegação de que textos sem versos tradicionais encareciam a composição em linotipo.',
            'c': 'Ambas defendiam o retorno às capas rococós decoradas com molduras douradas e ilustrações religiosas medievais.',
            'd': 'A Bossa Nova Gráfica restringiu-se à confecção de cartazes de propaganda militar para o Ministério da Marinha.',
            'e': 'A poesia concreta rejeitava o trabalho dos diagramadores profissionais, exigindo que os poetas operassem as máquinas de impressão manual.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Investigar o contexto do design moderno nos anos 50 no Brasil (artistas como Aloísio Magalhães e Alexandre Wollner).
- **Etapa 2:** Correlacionar com o Concretismo. O poema concreto é fruto do mesmo espírito que reformou os jornais (reforma gráfica do Jornal do Brasil em 1959) e os livros da época: rejeição do enfeite inútil, uso de tipografias sóbrias (tipo Futura ou Helvetica) e montagem espacial arquitetada. A alternativa correta é a letra A.''',
        'etapa1': 'Investigar o contexto do design moderno nos anos 50 no Brasil (artistas como Aloísio Magalhães e Alexandre Wollner).',
        'etapa2': 'Correlacionar com o Concretismo. O poema concreto é fruto do mesmo espírito que reformou os jornais (reforma gráfica do Jornal do Brasil em 1959) e os livros da época: rejeição do enfeite inútil, uso de tipografias sóbrias (tipo Futura ou Helvetica) e montagem espacial arquitetada. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q51',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'No Poema Sujo, avalie como a evocação da infância periférica opera como arma de resistência política contra a opressão da ditadura:',
        'opcoes': {
            'a': 'A infância é descrita de forma bucólica e aristocrática para comprovar a descendência fidalga da família do autor.',
            'b': 'A lembrança dos primeiros anos de vida comprova que a desnutrição crônica foi erradicada no interior maranhense.',
            'c': 'O resgate visceral da vida pobre e concreta contrapõe a verdade da carne e dos afetos reais ao discurso autoritário e impessoal da tirania.',
            'd': 'O poeta pretendia processar judicialmente os antigos comerciantes da cidade por cobranças indevidas de mercadorias.',
            'e': 'A narrativa de infância visava justificar a recusa do escritor em retornar ao Brasil após a concessão da anistia política.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Analisar a estratégia de resistência em Gullar. Quando um regime autoritário silencia e apaga o cidadão, o refúgio da subjetividade e da memória pessoal torna-se trincheira de luta política.
- **Etapa 2:** Interpretar a evocação de São Luís. Ao trazer à tona o cheiro de sabão da venda do pai, a água das marés e a vida dura dos trabalhadores pobres, Gullar reafirma a existência factual do Brasil popular contra a mentira asséptica dos relatórios oficiais dos generais. A alternativa correta é a letra C.''',
        'etapa1': 'Analisar a estratégia de resistência em Gullar. Quando um regime autoritário silencia e apaga o cidadão, o refúgio da subjetividade e da memória pessoal torna-se trincheira de luta política.',
        'etapa2': 'Interpretar a evocação de São Luís. Ao trazer à tona o cheiro de sabão da venda do pai, a água das marés e a vida dura dos trabalhadores pobres, Gullar reafirma a existência factual do Brasil popular contra a mentira asséptica dos relatórios oficiais dos generais. A alternativa correta é a letra C.'
    })

    questoes.append({
        'id': 'q52',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Examine o papel desempenhado pelo grupo de rock Os Mutantes (Rita Lee, Arnaldo Baptista e Sérgio Dias) na estética tropicalista:',
        'opcoes': {
            'a': 'O grupo atuava apenas nos bastidores compondo jingles para comerciais de automóveis franceses.',
            'b': 'Eles eram músicos clássicos que se recusavam a utilizar pedais de distorção ou efeitos eletrônicos em estúdio.',
            'c': 'O trio defendia que a música brasileira devia restringir-se à execução de peças sacras para órgão de tubos.',
            'd': 'Eles introduziram o deboche psicodélico, a distorção eletrônica e a atitude pop iconoclasta que dinamitaram o bom-mocismo da MPB tradicional.',
            'e': 'O conjunto limitava-se a acompanhar corais de crianças em programas dominicais da emissora de televisão estatal.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Observar a contribuição d\'Os Mutantes. O trio trouxe a energia irreverente do rock psicodélico internacional, inventando pedais de distorção caseiros e mesclando humor, surrealismo e virtuosismo instrumental.
- **Etapa 2:** Analisar o impacto na Tropicália. Os Mutantes libertaram a MPB da solenidade austera e moralista, trazendo a eletricidade, o figurino extravagante e a iconoclastia pop para o centro da cultura brasileira. A alternativa correta é a letra D.''',
        'etapa1': 'Observar a contribuição d\'Os Mutantes. O trio trouxe a energia irreverente do rock psicodélico internacional, inventando pedais de distorção caseiros e mesclando humor, surrealismo e virtuosismo instrumental.',
        'etapa2': 'Analisar o impacto na Tropicália. Os Mutantes libertaram a MPB da solenidade austera e moralista, trazendo a eletricidade, o figurino extravagante e a iconoclastia pop para o centro da cultura brasileira. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q53',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Analise a concepção de "transcriação" desenvolvida pelo poeta e teórico Haroldo de Campos no âmbito da tradução literária:',
        'opcoes': {
            'a': 'Traduzir poesia consiste em copiar mecanicamente os termos com o auxílio de dicionários sem alterar a ordem das palavras.',
            'b': 'A tradução de obras poéticas deve ser proibida por violar os direitos soberanos da língua de partida dos autores clássicos.',
            'c': 'O processo de tradução limita-se a resumir o enredo dos romances em tópicos curtos para vestibulares.',
            'd': 'Traduzir versos exige que o texto seja adaptado aos costumes religiosos das comunidades rurais do interior.',
            'e': 'A tradução de poesia é recriação estética autônoma: não se traduz o significado literal isolado, mas a própria operação formal e inventiva do original.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Investigar a teoria da tradução de Haroldo de Campos. Para o poeta de Noigandres, a poesia é indissociável de sua forma física e de sua sonoridade específica.
- **Etapa 2:** Compreender a transcriação. Traduzir Homero, Dante, Goethe ou Joyce não é verter palavras palavra por palavra; é reinventar em português uma máquina verbal análoga à do original, recriando a ousadia formal e a energia inventiva da obra de partida. A alternativa correta é a letra E.''',
        'etapa1': 'Investigar a teoria da tradução de Haroldo de Campos. Para o poeta de Noigandres, a poesia é indissociável de sua forma física e de sua sonoridade específica.',
        'etapa2': 'Compreender a transcriação. Traduzir Homero, Dante, Goethe ou Joyce não é verter palavras palavra por palavra; é reinventar em português uma máquina verbal análoga à do original, recriando a ousadia formal e a energia inventiva da obra de partida. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q54',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Examine o valor desestabilizador da paródia e do riso carnavalesco nas canções tropicalistas perante a moral oficial da ditadura:',
        'opcoes': {
            'a': 'O riso anárquico e a zombaria estética desnudavam o ridículo do autoritarismo cívico e da hipocrisia moralista muito mais do que discursos solenes.',
            'b': 'A paródia visava celebrar a disciplina cívica dos desfiles da juventude patriótica organizada pelo governo federal.',
            'c': 'O deboche foi criado por agências publicitárias para desviar a atenção do público das partidas do campeonato mundial de futebol.',
            'd': 'O riso nas canções decorria do uso obrigatório de piadas de teatro de marionetes infantis nas transmissões de rádio.',
            'e': 'Os tropicalistas utilizavam a paródia para demonstrar seu apoio irrestrito às normas de censura da polícia política.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Compreender a força política do deboche em Caetano, Gil e Mutantes. Regimes autoritários sobrevivem de solenidade pomposa, medalhas, patriotismo de fachada e moralismo rígido.
- **Etapa 2:** Analisar a eficácia da paródia. Ao introduzir o deboche, o kitsch, o penico na foto e o riso carnavalesco, a Tropicália desarmava a pose austera dos censores, expondo a mesquinhez e o ridículo da moral autoritária. A alternativa correta é a letra A.''',
        'etapa1': 'Compreender a força política do deboche em Caetano, Gil e Mutantes. Regimes autoritários sobrevivem de solenidade pomposa, medalhas, patriotismo de fachada e moralismo rígido.',
        'etapa2': 'Analisar a eficácia da paródia. Ao introduzir o deboche, o kitsch, o penico na foto e o riso carnavalesco, a Tropicália desarmava a pose austera dos censores, expondo a mesquinhez e o ridículo da moral autoritária. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q55',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'No Manifesto Neoconcreto, como Ferreira Gullar argumenta contra a redução da arte a mero instrumento técnico ou cibernético?',
        'opcoes': {
            'a': 'Ele afirma que as máquinas de calcular devem ser destruídas para proteger o ofício tradicional dos contadores de fazenda.',
            'b': 'Ele sustenta que a arte possui uma dimensão fenomênica irredutível à mecânica matemática, exigindo a intuição criadora e a experiência do sujeito.',
            'c': 'Ele exige a proibição da impressão tipográfica moderna para retornar aos livros manuscritos em pergaminho.',
            'd': 'Ele afirma que somente os engenheiros civis possuem autoridade científica para julgar o valor estético de um poema.',
            'e': 'Ele defende que a cibernética é a única ciência capaz de resolver todas as angústias morais dos cidadãos.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Ler o núcleo filosófico do Manifesto Neoconcreto. Gullar afirma que o perigo do Concretismo foi tratar o poema como um problema de engenharia ou cibernética aplicada.
- **Etapa 2:** Compreender a defesa da arte como fenômeno existencial. A arte não é uma máquina previsível; ela nasce do imponderável da consciência e da sensibilidade do homem, não podendo ser aprisionada em leis estritamente racionais e mecânicas. A alternativa correta é a letra B.''',
        'etapa1': 'Ler o núcleo filosófico do Manifesto Neoconcreto. Gullar afirma que o perigo do Concretismo foi tratar o poema como um problema de engenharia ou cibernética aplicada.',
        'etapa2': 'Compreender a defesa da arte como fenômeno existencial. A arte não é uma máquina previsível; ela nasce do imponderável da consciência e da sensibilidade do homem, não podendo ser aprisionada em leis estritamente racionais e mecânicas. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q56',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Avalie a representação da cidade de São Luís do Maranhão no Poema Sujo como organismo vivo feito de carne e contradições:',
        'opcoes': {
            'a': 'A cidade é descrita como uma maquete de concreto asséptica e sem defeitos idêntica às plantas dos edifícios de Brasília.',
            'b': 'O autor relata que a cidade fora fundada por exploradores polares que construíram iglus nas margens dos manguezais.',
            'c': 'O texto afirma que São Luís era uma cidade desprovida de habitantes humanos habitada apenas por aves marinhas migratórias.',
            'd': 'A capital maranhense é cantada em sua pulsação real: as ruas de pedra, a venda de secos e molhados, a tuberculose dos pobres e o sol causticante.',
            'e': 'O relato limita-se a transcrever tabelas de arrecadação de tributos alfandegários do porto de Itaqui no século dezenove.'
        },
        'resposta': 'd',
        'explicacao': '''- **Etapa 1:** Analisar a visão urbana em Gullar. Ele declara: "a cidade não é apenas os edifícios, as ruas de pedra, os postes de ferro: a cidade são as pessoas".
- **Etapa 2:** Extrair a densidade da representação. São Luís não é um cartão postal bucólico; é a cidade viva com seu bacalhau salgado, sua miséria operária, seu pus nos pulmões e sua gente que sonha com um prato de comida quente sob a luz do sol equatorial. A alternativa correta é a letra D.''',
        'etapa1': 'Analisar a visão urbana em Gullar. Ele declara: "a cidade não é apenas os edifícios, as ruas de pedra, os postes de ferro: a cidade são as pessoas".',
        'etapa2': 'Extrair a densidade da representação. São Luís não é um cartão postal bucólico; é a cidade viva com seu bacalhau salgado, sua miséria operária, seu pus nos pulmões e sua gente que sonha com um prato de comida quente sob a luz do sol equatorial. A alternativa correta é a letra D.'
    })

    questoes.append({
        'id': 'q57',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Analise a interdisciplinaridade entre a música popular, o design gráfico e as artes visuais no Movimento Tropicalista:',
        'opcoes': {
            'a': 'A Tropicália isolou os compositores de qualquer contato com os pintores e diagramadores das capitais litorâneas.',
            'b': 'O movimento rejeitou o cinema e as artes plásticas por considerá-los concorrentes desleais das gravadoras musicais de vinil.',
            'c': 'Os artistas tropicalistas foram proibidos de participar de exposições em museus e galerias de arte contemporânea.',
            'd': 'A Tropicália restringiu suas composições a peças de teatro infantil apresentadas em escolas paroquiais do interior da Bahia.',
            'e': 'O movimento operou como uma frente cultural multimídia integrada, dialogando organicamente com o cinema novo, as artes plásticas e a poesia concreta.'
        },
        'resposta': 'e',
        'explicacao': '''- **Etapa 1:** Reconhecer o caráter multimodal da Tropicália. Não foi apenas um estilo de canção para rádio; foi uma atitude estética que mobilizou roupas, cinema (Glauber Rocha), artes visuais (Oiticica) e poesia (Augusto de Campos).
- **Etapa 2:** Interpretar a sinergia vanguardista. As canções absorveram a fragmentação visual do concretismo e a experiência tátil dos Parangolés, transformando o disco e o palco televisivo em plataformas multimídia totais de intervenção cultural. A alternativa correta é a letra E.''',
        'etapa1': 'Reconhecer o caráter multimodal da Tropicália. Não foi apenas um estilo de canção para rádio; foi uma atitude estética que mobilizou roupas, cinema (Glauber Rocha), artes visuais (Oiticica) e poesia (Augusto de Campos).',
        'etapa2': 'Interpretar a sinergia vanguardista. As canções absorveram a fragmentação visual do concretismo e a experiência tátil dos Parangolés, transformando o disco e o palco televisivo em plataformas multimídia totais de intervenção cultural. A alternativa correta é a letra E.'
    })

    questoes.append({
        'id': 'q58',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Como a instalação ambiental Tropicália de Hélio Oiticica dialoga com a canção homônima de Caetano Veloso lançada em 1968?',
        'opcoes': {
            'a': 'Ambas desmistificam o clichê do Brasil tropical idílico ao confrontar a imagem da palmeira e do paraíso com a lama, a violência e o subdesenvolvimento real.',
            'b': 'A instalação era um projeto imobiliário para a construção de hotéis de luxo na orla marítima de Copacabana.',
            'c': 'A canção defendia a destruição de todas as palmeiras imperiais plantadas na cidade do Rio de Janeiro.',
            'd': 'A obra plástica foi encomendada pelo Ministério da Agricultura para divulgar as qualidades nutritivas da banana nanica.',
            'e': 'Tanto o artista plástico quanto o músico defendiam o retorno dos índios ao isolamento absoluto das matas virgens.'
        },
        'resposta': 'a',
        'explicacao': '''- **Etapa 1:** Analisar a proposta da instalação de Oiticica. Em meio à areia, plantas tropicais e araras, o espectador entrava em um labirinto escuro onde brilhava um aparelho de televisão ligado, expondo a indigência e a violência ocultas sob o cartão-postal.
- **Etapa 2:** Comparar com a canção de Caetano ("Sobre a cabeça os aviões / sob os meus pés os caminhões / aponta contra os chapadões meu nariz"). Ambas as obras mostram que o paraíso tropical é uma construção ideológica que oculta um país fraturado entre o atraso e a modernização excludente. A alternativa correta é a letra A.''',
        'etapa1': 'Analisar a proposta da instalação de Oiticica. Em meio à areia, plantas tropicais e araras, o espectador entrava em um labirinto escuro onde brilhava um aparelho de televisão ligado, expondo a indigência e a violência ocultas sob o cartão-postal.',
        'etapa2': 'Comparar com a canção de Caetano ("Sobre a cabeça os aviões / sob os meus pés os caminhões / aponta contra os chapadões meu nariz"). Ambas as obras mostram que o paraíso tropical é uma construção ideológica que oculta um país fraturado entre o atraso e a modernização excludente. A alternativa correta é a letra A.'
    })

    questoes.append({
        'id': 'q59',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Por que os tropicalistas recusaram o formato tradicional da "canção de protesto" engajada (no estilo violão e voz panfletário)?',
        'opcoes': {
            'a': 'Porque os cantores não sabiam tocar violão e necessitavam de baterias eletrônicas para manter o compasso rítmico.',
            'b': 'Porque julgavam que o panfletarismo ufanista era esteticamente ingênuo e ineficaz, preferindo a alegoria crítica, a ironia e a colagem pop de alta voltagem reflexiva.',
            'c': 'Porque os autores temiam que os protestos reduzissem as vendas de seus compactos simples nas lojas de departamentos.',
            'd': 'Porque o formato violão e voz havia sido banido por lei federal sancionada pelo Congresso Nacional em 1965.',
            'e': 'Porque os músicos acreditavam que a população brasileira apoiava unanimemente todos os decretos da ditadura militar.'
        },
        'resposta': 'b',
        'explicacao': '''- **Etapa 1:** Analisar as limitações da canção de protesto tradicional. Músicas de protesto ingênuas funcionavam frequentemente como catarse fácil para a classe média, afirmando certezas confortáveis sem questionar as raízes profundas da alienação.
- **Etapa 2:** Compreender a tática tropicalista. Ao invés de slogans prontos, Caetano e Gil criaram canções labirínticas repletas de ironia, signos da TV, colagens e dissonâncias que desconcertavam tanto os censores do regime quanto a própria esquerda moralista. A alternativa correta é a letra B.''',
        'etapa1': 'Analisar as limitações da canção de protesto tradicional. Músicas de protesto ingênuas funcionavam frequentemente como catarse fácil para a classe média, afirmando certezas confortáveis sem questionar as raízes profundas da alienação.',
        'etapa2': 'Compreender a tática tropicalista. Ao invés de slogans prontos, Caetano e Gil criaram canções labirínticas repletas de ironia, signos da TV, colagens e dissonâncias que desconcertavam tanto os censores do regime quanto a própria esquerda moralista. A alternativa correta é a letra B.'
    })

    questoes.append({
        'id': 'q60',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'poesia-concreta-haroldo-augusto-campos-tropicalia',
        'enunciado': 'Sintetize a magnitude das vanguardas dos anos 1950 e 1960 para a consolidação da modernidade cultural brasileira:',
        'opcoes': {
            'a': 'Representaram um episódio passageiro e irrelevante que não deixou nenhum legado técnico para as gerações posteriores.',
            'b': 'Provocaram o isolamento da cultura brasileira em relação às transformações estéticas vividas nos centros internacionais.',
            'c': 'Consolidaram a capacidade da arte brasileira de dialogar de igual para igual com as vanguardas mundiais, inventando formas originais e reflexivas que redefiniram o estatuto da palavra e da canção.',
            'd': 'Restringiram-se a disputas acadêmicas entre professores de universidades paulistas sem repercussão nas ruas e nas artes populares.',
            'e': 'Limitaram-se a reproduzir sem originalidade os manifestos futuristas italianos do início do século vinte.'
        },
        'resposta': 'c',
        'explicacao': '''- **Etapa 1:** Avaliar o alcance das vanguardas do pós-guerra no Brasil. O Concretismo paulista, o Neoconcretismo carioca, a Poesia-Práxis e a Tropicália projetaram a inteligência poética e musical brasileira no cenário mundial.
- **Etapa 2:** Medir a herança estética contemporânea. Esses movimentos provaram que o Brasil não é mero importador de teorias estrangeiras; do rigor visual de Noigandres à fúria existencial de Gullar e à explosão antropofágica da Tropicália, o país produziu uma das mais audaciosas e influentes revoluções da linguagem artística do século vinte. A alternativa correta é a letra C.''',
        'etapa1': 'Avaliar o alcance das vanguardas do pós-guerra no Brasil. O Concretismo paulista, o Neoconcretismo carioca, a Poesia-Práxis e a Tropicália projetaram a inteligência poética e musical brasileira no cenário mundial.',
        'etapa2': 'Medir a herança estética contemporânea. Esses movimentos provaram que o Brasil não é mero importador de teorias estrangeiras; do rigor visual de Noigandres à fúria existencial de Gullar e à explosão antropofágica da Tropicália, o país produziu uma das mais audaciosas e influentes revoluções da linguagem artística do século vinte. A alternativa correta é a letra C.'
    })

    # =========================================================================
    # FORMATAÇÃO DO DOCUMENTO MARKDOWN
    # =========================================================================

    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "As Vanguardas Poéticas Brasileiras dos Anos 1950 e 1960 (Concretismo, Neoconcretismo de Ferreira Gullar, Poesia-Práxis e Tropicália)"')
    linhas.append('ebook_fonte: "em-lp-c58-obj1-poesia-concreta-haroldo-augusto-campos-tropicalia.md"')
    linhas.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Exercícios: Vanguardas do Pós-Guerra no Brasil: Concretismo, Neoconcretismo e Tropicália")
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
    linhas.append("- AGUILAR, Gonzalo. *Poesia concreta brasileira: as vanguardas na encruzilhada modernista*. Tradução de Regina Aída Crespo. São Paulo: Edusp, 2005.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    linhas.append("- CAMPOS, Augusto de; PIGNATARI, Décio; CAMPOS, Haroldo de. *Teoria da poesia concreta: textos críticos e manifestos 1950-1960*. São Paulo: Ateliê Editorial, 2006.")
    linhas.append("- CANDIDO, Antonio. *A literatura durante o regime autoritário*. In: *A educação pela noite e outros ensaios*. 4. ed. Rio de Janeiro: Ouro sobre Azul, 2011.")
    linhas.append("- FAVARETTO, Celso. *Tropicália: alegoria, alegria*. 3. ed. São Paulo: Ateliê Editorial, 2000.")
    linhas.append("- GULLAR, Ferreira. *Poema sujo*. Rio de Janeiro: Civilização Brasileira, 1976. Edição crítica comemorativa: São Paulo: Companhia das Letras, 2016.")
    linhas.append("- VELOSO, Caetano. *Verdade tropical*. São Paulo: Companhia das Letras, 1997.")
    linhas.append("")

    conteudo = "\n".join(linhas)

    draft_path = "temp_draft_lp_em_c58.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho temporário gerado em {draft_path}")

    destino = "content/medio/volume-unico/lingua-portuguesa/cap-58-concretismo-neoconcretismo-tropicalia/ebooks/em-lp-c58-obj1-poesia-concreta-haroldo-augusto-campos-tropicalia-exercicios.md"
    cmd = f"python validador_educamob.py {draft_path} {destino}"
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout)
    if res.returncode != 0:
        print("[ERRO NO VALIDADOR]")
        print(res.stderr)
        raise RuntimeError("Falha na validação do Capítulo 58.")
    else:
        print(f"[SUCESSO] Capítulo 58 validado e homologado em {destino}!")

if __name__ == "__main__":
    gerar_exercicios()

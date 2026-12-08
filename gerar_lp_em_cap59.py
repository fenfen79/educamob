# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Língua Portuguesa - Ensino Médio - Capítulo 59
Objeto: A Literatura Indígena Contemporânea (Ailton Krenak, Davi Kopenawa, Daniel Munduruku, Eliane Potiguara e a Descolonização das Letras)
Arquivo: em-lp-c59-obj1-literatura-indigena-krenak-kopenawa-munduruku-exercicios.md
"""

import subprocess
import os

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def gerar_exercicios():
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for g in GABARITO_ALVO:
        contagem[g] += 1
    print(f"Distribuição de Gabarito Cap 59: {contagem}")

    questoes = []

    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================

    questoes.append({
        'id': 'q01',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Assinale a alternativa que define corretamente a principal transformação operada pela Literatura Indígena Contemporânea em relação ao Indianismo Romântico do século XIX:',
        'opcoes': {
            'a': 'Os povos originários assumem a condição de sujeitos plenos de sua própria voz e pensamento, rompendo com a condição de meros objetos idealizados por escritores brancos.',
            'b': 'A representação poética passa a retratar guerreiros medievais cristianizados que aceitam pacificamente o domínio territorial da coroa portuguesa.',
            'c': 'A temática nativa passa a ser restrita a lendas infantis folclóricas desprovidas de reflexão crítica ou compromisso com a realidade.',
            'd': 'Os autores originários decidem abandonar por completo a defesa dos territórios para se dedicar exclusivamente à métrica clássica europeia.',
            'e': 'A literatura originária passa a defender a assimilação compulsória dos povos da floresta pela sociedade urbana industrial.'
        },
        'resposta': 'a',
        'explicacao': 'A literatura indígena contemporânea promove um giro descolonizador: os indígenas deixam de ser personagens idealizados e passivos criados por terceiros e tornam-se autores soberanos de suas narrativas e reflexões filosóficas.'
    })

    questoes.append({
        'id': 'q02',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Identifique o gesto marcante protagonizado por Ailton Krenak durante a Assembleia Nacional Constituinte de 1987 em defesa dos povos originários:',
        'opcoes': {
            'a': 'A recusa solene em utilizar a língua portuguesa na tribuna do Congresso Nacional.',
            'b': 'A pintura do próprio rosto com a tinta preta do jenipapo enquanto discursava de terno branco na tribuna.',
            'c': 'A queima de exemplares de romances indianistas diante dos parlamentares reunidos em plenário.',
            'd': 'A entrega de um documento escrito exclusivamente em dialeto latino aos relatores da Carta Magna.',
            'e': 'O anúncio de sua posse como primeiro ocupante indígena de uma cadeira na Academia de Letras.'
        },
        'resposta': 'b',
        'explicacao': 'Em 1987, Krenak pintou o rosto de preto com jenipapo em sinal de luto e protesto contra o genocídio indígena enquanto discursava em Brasília, marcando a conquista dos artigos 231 e 232 da Constituição.'
    })

    questoes.append({
        'id': 'q03',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Aponte o título da grandiosa obra xamânica de Davi Kopenawa, elaborada em colaboração com o antropólogo Bruce Albert e aclamada mundialmente:',
        'opcoes': {
            'a': 'Ideias para adiar o fim do mundo.',
            'b': 'Meu avô Apolinário: um mergulho no rio da minha memória.',
            'c': 'A queda do céu: palavras de um xamã yanomami.',
            'd': 'Metade cara, metade máscara.',
            'e': 'A vida não é útil.'
        },
        'resposta': 'c',
        'explicacao': 'A queda do céu (publicado no Brasil em 2015) reúne as narrativas autobiográficas, cosmológicas e políticas do xamã Davi Kopenawa transcritas e organizadas por Bruce Albert.'
    })

    questoes.append({
        'id': 'q04',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Mencione o livro de Daniel Munduruku em que o autor relata como os ensinamentos de seu avô o ajudaram a superar o preconceito sofrido na infância:',
        'opcoes': {
            'a': 'Futuro ancestral.',
            'b': 'Macunaíma: o herói sem nenhum caráter.',
            'c': 'O guarani.',
            'd': 'Meu avô Apolinário: um mergulho no rio da minha memória.',
            'e': 'Iracema: a virgem dos lábios de mel.'
        },
        'resposta': 'd',
        'explicacao': 'Em Meu avô Apolinário, Daniel Munduruku narra como seu avô o levou à beira do rio para ensinar-lhe a ter orgulho de sua identidade e de pertencer ao povo Munduruku.'
    })

    questoes.append({
        'id': 'q05',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Indique a autora da obra de poesia e memória "Metade cara, metade máscara", pioneira na luta e na expressão literária das mulheres originárias no Brasil:',
        'opcoes': {
            'a': 'Rachel de Queiroz.',
            'b': 'Clarice Lispector.',
            'c': 'Cecília Meireles.',
            'd': 'Carolina Maria de Jesus.',
            'e': 'Eliane Potiguara.'
        },
        'resposta': 'e',
        'explicacao': 'Eliane Potiguara, fundadora do GRUMIN, é autora de Metade cara, metade máscara (2004), obra matricial da poesia e da denúncia política das mulheres originárias.'
    })

    questoes.append({
        'id': 'q06',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'No pensamento de Ailton Krenak, como o povo Krenak se relaciona com o Rio Doce, tradicionalmente nomeado por eles como "Watu"?',
        'opcoes': {
            'a': 'Como um reservatório hídrico puramente comercial destinado ao faturamento energético de barragens.',
            'b': 'Como um ente vivo sagrado, um parente e um avô com o qual a comunidade partilha vínculos afetivos.',
            'c': 'Como uma fronteira geográfica abstrata que separa tribos rivais em disputas armadas.',
            'd': 'Como um canal inerte de escoamento para minérios descartados pelas cidades vizinhas.',
            'e': 'Como um obstáculo natural que deve ser drenado para viabilizar estradas pavimentadas.'
        },
        'resposta': 'b',
        'explicacao': 'Para os Krenak, o rio Watu é um ancestral vivo, um avô com personalidade e sentimentos, e não um mero recurso material a ser explorado.'
    })

    questoes.append({
        'id': 'q07',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Na cosmologia yanomami expressa por Davi Kopenawa, o que representa a força destruidora denominada "xawara"?',
        'opcoes': {
            'a': 'A dança celebrativa realizada pelos pajés ao redor das fogueiras comunitárias.',
            'b': 'A água cristalina das nascentes preservadas nas montanhas do norte amazônico.',
            'c': 'A fumaça mortífera das epidemias e da poluição química liberada pela mineração e queima de combustíveis.',
            'd': 'Os espelhos mágicos utilizados pelos espíritos guardiões para observar as aldeias.',
            'e': 'As flechas de madeira utilizadas pelos guerreiros para caçar animais nas matas.'
        },
        'resposta': 'c',
        'explicacao': 'Xawara é a fumaça de epidemia, as toxinas do mercúrio e as doenças trazidas pelo homem branco ao queimar ouro e combustíveis, contaminando a floresta e o ar.'
    })

    questoes.append({
        'id': 'q08',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Qual é a função primordial desempenhada pelos espíritos da floresta, os "xapiri", no xamanismo narrado por Davi Kopenawa?',
        'opcoes': {
            'a': 'Auxiliar os garimpeiros ilegais a localizar veios de ouro nas profundezas do solo.',
            'b': 'Comercializar remédios manufaturados nos centros urbanos em troca de ferramentas industriais.',
            'c': 'Destruir as plantações tradicionais de mandioca para castigar os membros das aldeias.',
            'd': 'Atuar como espíritos auxiliares luminosos que dançam com os xamãs para sustentar o céu e equilibrar o mundo.',
            'e': 'Impedir que as crianças originárias aprendam as histórias orais contadas pelos mais velhos.'
        },
        'resposta': 'd',
        'explicacao': 'Os xapiri são espíritos primordiais belos e luminosos que descem para dançar com os pajés yanomami, trabalhando continuamente para manter a sustentação da abóbada celeste.'
    })

    questoes.append({
        'id': 'q09',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Assinale a conquista histórica alcançada por Ailton Krenak no ano de 2023 no cenário institucional das letras no Brasil:',
        'opcoes': {
            'a': 'A fundação da primeira gráfica privada instalada em solo amazônico.',
            'b': 'A indicação para a direção executiva de uma multinacional mineradora do sudeste.',
            'c': 'A nomeação como ministro plenipotenciário nas assembleias financeiras internacionais.',
            'd': 'A publicação do primeiro manifesto modernista redigido em versos decassílabos rimados.',
            'e': 'A eleição como o primeiro escritor originário a ocupar uma cadeira na Academia Brasileira de Letras.'
        },
        'resposta': 'e',
        'explicacao': 'Em 2023, Ailton Krenak foi eleito para a ABL, ocupando a Cadeira de número 5, um marco histórico de consagração e visibilidade do pensamento originário.'
    })

    questoes.append({
        'id': 'q10',
        'habilidade': 'EM13LP52',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Por qual razão o escritor e educador Daniel Munduruku propõe a superação do termo genérico "índio"?',
        'opcoes': {
            'a': 'Porque o vocábulo decorre de um equívoco geográfico do século XVI e anula a enorme diversidade de centenas de etnias e línguas.',
            'b': 'Porque essa palavra se referia apenas a diplomatas portugueses que desembarcaram nas costas baianas em 1500.',
            'c': 'Porque os povos originários exigem ser chamados exclusivamente pelos nomes de cidades europeias modernas.',
            'd': 'Porque o termo define unicamente indivíduos que habitam residências de alvenaria em capitais litorâneas.',
            'e': 'Porque o conceito designa de modo científico somente comunidades que abandonaram as florestas tropicais.'
        },
        'resposta': 'a',
        'explicacao': 'A palavra "índio" nasceu do erro de Cristóvão Colombo ao julgar ter chegado às Índias e reduz mais de 300 povos distintos a um estereótipo simplificador e preconceituoso.'
    })

    questoes.append({
        'id': 'q11',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Que termo conceitual costuma ser empregado para caracterizar a literatura indígena que transcreve o ritmo, os silêncios e a sabedoria da fala ancestral na folha de papel?',
        'opcoes': {
            'a': 'Romance naturalista determinista.',
            'b': 'Poesia épica parnasiana.',
            'c': 'Oralitura.',
            'd': 'Crônica palaciana árcade.',
            'e': 'Teatro de marionetes greco-romano.'
        },
        'resposta': 'c',
        'explicacao': 'Oralitura é o termo que sintetiza a fecundação da escrita alfabética pela tradição oral dos povos originários e afro-brasileiros, mantendo a pulsação da memória cantada.'
    })

    questoes.append({
        'id': 'q12',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'De acordo com os escritores e ativistas originários, a utilização da língua portuguesa escrita representa:',
        'opcoes': {
            'a': 'O abandono compulsório dos valores culturais próprios em favor do modo de vida urbano de consumo.',
            'b': 'A comprovação de que as línguas maternas nativas foram completamente extintas no território.',
            'c': 'Uma submissão total às normas gramaticais formuladas pelas academias de letras do além-mar.',
            'd': 'Uma apropriação consciente e estratégica de uma ferramenta do colonizador para defender territórios e comunicar ideias.',
            'e': 'Um protocolo comercial exigido para comercializar matérias-primas nos portos internacionais.'
        },
        'resposta': 'd',
        'explicacao': 'A escrita na língua do colonizador funciona como flecha moderna e instrumento de luta política, permitindo que a mensagem originária circule e reivindique direitos no espaço público.'
    })

    questoes.append({
        'id': 'q13',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Na poesia combativa de Eliane Potiguara, que expressão metafórica define o verso poético como instrumento de luta e resgate de direitos?',
        'opcoes': {
            'a': 'Mercadoria lucrativa.',
            'b': 'Moeda de troca.',
            'c': 'Adorno de salão.',
            'd': 'Espelho de cristal.',
            'e': 'Palavra-lança.'
        },
        'resposta': 'e',
        'explicacao': 'Em Metade cara, metade máscara, a autora forja a "palavra-lança" das cinzas da fogueira colonial, transformando a poesia em arma de combate contra a opressão histórica.'
    })

    questoes.append({
        'id': 'q14',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Qual dispositivo legal da Constituição Federal de 1988 consagrou expressamente o direito originário dos povos sobre suas terras e a preservação de seus costumes?',
        'opcoes': {
            'a': 'O Artigo 231.',
            'b': 'O Tratado de Tordesilhas.',
            'c': 'A Carta de Pero Vaz de Caminha.',
            'd': 'A Lei Áurea de 1888.',
            'e': 'O Código Penal Republicano de 1890.'
        },
        'resposta': 'a',
        'explicacao': 'O Artigo 231 da CF/88 reconheceu aos indígenas sua organização social, costumes, línguas e crenças, e os direitos originários sobre as terras tradicionalmente ocupadas.'
    })

    questoes.append({
        'id': 'q15',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Como Ailton Krenak concebe o ato de sonhar em suas reflexões filosóficas em "Ideias para adiar o fim do mundo"?',
        'opcoes': {
            'a': 'Como uma fantasia inútil e sem valor prático que deve ser eliminada da rotina de trabalho produtivo.',
            'b': 'Como uma instituição coletiva de conhecimento e aprendizagem que conecta as pessoas à sabedoria do cosmos.',
            'c': 'Como um distúrbio psicológico individual provocado pela convivência prolongada com a floresta.',
            'd': 'Como uma ilusão infantil que impede os jovens de ingressarem nas carreiras financeiras modernas.',
            'e': 'Como um sintoma de fraqueza física causado pela falta de ferramentas tecnológicas industriais.'
        },
        'resposta': 'b',
        'explicacao': 'Para Krenak, o sonho não é delírio ou devaneio ocioso, mas um espaço de transmissão de conhecimento, diálogo ancestral e orientação coletiva para adiar o colapso do mundo.'
    })

    questoes.append({
        'id': 'q16',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Indique a etnia e povo originário ao qual pertence o xamã e escritor Davi Kopenawa:',
        'opcoes': {
            'a': 'Povo Tupiniquim.',
            'b': 'Povo Pataxó.',
            'c': 'Povo Xavante.',
            'd': 'Povo Yanomami.',
            'e': 'Povo Bororo.'
        },
        'resposta': 'd',
        'explicacao': 'Davi Kopenawa é xamã e líder do povo Yanomami, localizado na região de floresta tropical entre os estados de Roraima, Amazonas e o sul da Venezuela.'
    })

    questoes.append({
        'id': 'q17',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Sobre a circulação de obras originárias redigidas em língua portuguesa, assinale a constatação correta:',
        'opcoes': {
            'a': 'Invalida a condição de autor indígena caso o escritor não tenha nascido na Europa.',
            'b': 'Comprova que o autor renegou todos os mitos e saberes compartilhados em sua aldeia natal.',
            'c': 'Demonstra que as obras não possuem qualquer vínculo com debates ecológicos ou sociais contemporâneos.',
            'd': 'Garante que os textos tratem apenas de regras burocráticas e leis fiscais de tributação mercantil.',
            'e': 'Trata-se de uma via de comunicação válida e potente que amplia a ressonância das denúncias e valores dos povos originários.'
        },
        'resposta': 'e',
        'explicacao': 'O uso do português permite que a mensagem dos povos originários chegue a um público amplo em âmbito nacional e global, fortalecendo sua luta e enriquecendo a literatura em língua portuguesa.'
    })

    questoes.append({
        'id': 'q18',
        'habilidade': 'EM13LP46',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Qual organização não governamental voltada à defesa e formação de mulheres indígenas foi criada pioneiramente por Eliane Potiguara?',
        'opcoes': {
            'a': 'GRUMIN (Grupo Mulher-Educação Indígena).',
            'b': 'IBAMA (Instituto Brasileiro do Meio Ambiente).',
            'c': 'FUNAI (Fundação Nacional dos Povos Indígenas).',
            'd': 'ABL (Academia Brasileira de Letras).',
            'e': 'SBPC (Sociedade Brasileira para o Progresso da Ciência).'
        },
        'resposta': 'a',
        'explicacao': 'Eliane Potiguara fundou o GRUMIN (Grupo Mulher-Educação Indígena) no final dos anos 1980, destacando a liderança, a educação e os direitos específicos das mulheres originárias.'
    })

    questoes.append({
        'id': 'q19',
        'habilidade': 'EM13LP48',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Identifique o panorama etnolinguístico real dos povos indígenas existentes no Brasil no século XXI:',
        'opcoes': {
            'a': 'Existe apenas um povo homogêneo que compartilha um único dialeto derivado do espanhol antigo.',
            'b': 'Existem mais de 300 povos originários que se comunicam em cerca de 270 línguas distintas.',
            'c': 'Todos os povos indígenas foram convertidos em falantes exclusivos do latim eclesiástico.',
            'd': 'Restam somente duas comunidades familiares localizadas em áreas insulares do litoral sul.',
            'e': 'Não subsistem línguas nativas vivas faladas cotidianamente em nenhuma região do país.'
        },
        'resposta': 'b',
        'explicacao': 'O Brasil possui mais de 300 povos indígenas distintos e cerca de 270 línguas ativas, agrupadas em grandes famílias (como Tupi e Macro-Jê) e várias línguas isoladas.'
    })

    questoes.append({
        'id': 'q20',
        'habilidade': 'EM13LP49',
        'dificuldade': 'basico',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Em "A queda do céu", o que acontecerá segundo a advertência profética de Davi Kopenawa se todos os xamãs forem dizimados pela ganância dos invasores?',
        'opcoes': {
            'a': 'Os povos das cidades ganharão prosperidade eterna e colheitas agrícolas inesgotáveis.',
            'b': 'As máquinas das fábricas se transformarão instantaneamente em montanhas de ouro maciço.',
            'c': 'O céu perderá a sua sustentação cósmica e desabará sobre brancos e indígenas indistintamente.',
            'd': 'Os rios poluídos se limparão automaticamente por intervenção dos burocratas governamentais.',
            'e': 'Os garimpeiros ilegais se tornarão os novos guardiões pacíficos da fauna e da flora da floresta.'
        },
        'resposta': 'c',
        'explicacao': 'A profecia de Davi Kopenawa alerta que o trabalho dos xamãs e dos xapiri sustenta a abóbada celeste; sem eles, o céu cairá sobre a cabeça de todos, extinguindo a humanidade.'
    })

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================

    questoes.append({
        'id': 'q21',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Examine o tratamento conferido ao indígena no romance romântico "O Guarani" (1857), de José de Alencar, em contraste com a produção de escritores originários de hoje:',
        'opcoes': {
            'a': 'Alencar criou um herói obediente e cristianizado que se curva à autoridade branca, enquanto os autores de hoje denunciam o massacre colonial e reivindicam autonomia.',
            'b': 'O Romantismo do século XIX retratou o genocídio com fidelidade documental e Krenak defende que o homem branco deve administrar as florestas nativas.',
            'c': 'Peri foi concebido como um xamã revolucionário que expulsou os colonos europeus, ao passo que a literatura de hoje prega a submissão aos grandes proprietários.',
            'd': 'Alencar escreveu seu romance na língua guarani tradicional, enquanto os poetas contemporâneos recusam publicar seus textos em alfabeto latino.',
            'e': 'Tanto o Romantismo de Alencar quanto os ensaios contemporâneos defendem a exploração mineral desenfreada dos mananciais hídricos.'
        },
        'resposta': 'a',
        'explicacao': 'Peri é o típico "bom selvagem" romântico, submisso e cristianizado, que serve à família fidalga portuguesa; já a literatura originária moderna coloca o indígena como agente político autônomo e crítico do colonialismo.'
    })

    questoes.append({
        'id': 'q22',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Ao debater a crise ecológica global associada ao conceito de "Antropoceno", qual crítica central Ailton Krenak formula contra o modelo de civilização ocidental?',
        'opcoes': {
            'a': 'Critica os povos tradicionais por manterem hábitos alimentares baseados na coleta de frutos e no cultivo de subsistência.',
            'b': 'Critica a falsa crença de que a humanidade é superior ao restante dos seres vivos e pode transformar rios e florestas em mercadorias descartáveis.',
            'c': 'Elogia as corporações de mineração que vendem água em garrafas plásticas para substituir mananciais destruídos por desastres químicos.',
            'd': 'Defende que a solução para a crise ambiental reside em acelerar a pavimentação de reservas florestais protegidas por lei.',
            'e': 'Argumenta que os sonhos não possuem utilidade social e devem ser substituídos por planilhas contábeis de faturamento financeiro.'
        },
        'resposta': 'b',
        'explicacao': 'Krenak desconstrói a ideia da humanidade como uma elite separada do planeta, denunciando o antropocentrismo que coisifica a natureza e trata a Terra como estoque infinito de recursos.'
    })

    questoes.append({
        'id': 'q23',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Na narrativa de Davi Kopenawa em "A queda do céu", como o termo "napë" é mobilizado pelo autor para caracterizar a conduta dos brancos forasteiros?',
        'opcoes': {
            'a': 'Como reverência solene a sábios curadores que trouxeram a harmonia e o respeito às águas da bacia do rio Amazonas.',
            'b': 'Como designação técnica para estudiosos botânicos que aprenderam a se comunicar silenciosamente com os pássaros.',
            'c': 'Como caracterização crítica de homens dominados pela obsessão desmedida por mercadorias, ouro e maquinários destruidores.',
            'd': 'Como denominação carinhosa conferida aos garimpeiros que distribuíram remédios e sementes nas aldeias do norte.',
            'e': 'Como título cerimonial entregue a navegadores que preservaram intocados os sítios sagrados dos espíritos xapiri.'
        },
        'resposta': 'c',
        'explicacao': 'Para Kopenawa, os Napë (brancos) sofrem do esquecimento de que são parte da terra, movidos por uma ânsia febril e insaciável de possuir mercadorias e arrancar minérios do solo.'
    })

    questoes.append({
        'id': 'q24',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'No relato de "Meu avô Apolinário", qual gesto do avô ensina o menino Daniel a resgatar a sua autoafirmação perante os apelidos depreciativos da escola?',
        'opcoes': {
            'a': 'O avô encomenda uniformes escolares caros para mascarar a ascendência indígena do neto diante dos colegas de classe.',
            'b': 'O ancião ensina o menino a brigar fisicamente e destruir os materiais escolares dos estudantes agressivos.',
            'c': 'O avô recomenda que o neto mude seu nome de nascimento e minta sobre a localidade de origem de sua família.',
            'd': 'O avô o conduz à margem do rio, convida-o a olhar seu reflexo nas águas e revela a dignidade e a beleza de ser quem ele é.',
            'e': 'O ancião proíbe o neto de retornar à aldeia para que ele passe a residir de modo permanente no centro da metrópole.'
        },
        'resposta': 'd',
        'explicacao': 'O avô Apolinário leva Daniel à beira do rio, mostrando que seu reflexo na água expressa a dignidade de pertencer ao povo Munduruku, transformando a vergonha inculcada pelo racismo em orgulho ancestral.'
    })

    questoes.append({
        'id': 'q25',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'De que maneira o poema de Eliane Potiguara em "Metade cara, metade máscara" retrata a trajetória da mulher indígena ("cunhã") no processo de invasão colonial?',
        'opcoes': {
            'a': 'Como uma nobre fidalga cortejada com respeito mútuo pelos capitães das frotas transatlânticas.',
            'b': 'Como uma figura ausente dos conflitos territoriais que preferiu dedicar-se à administração colonial de fortes.',
            'c': 'Como uma guerreira que vendeu terras coletivas para enriquecer com o comércio de pau-brasil e especiarias.',
            'd': 'Como uma espectadora desinteressada que assistiu sem dor às transformações ecológicas da costa brasileira.',
            'e': 'Como um corpo violado e silenciado pela violência colonial, mas cuja memória ancestral renasce combativa na palavra poética.'
        },
        'resposta': 'e',
        'explicacao': 'Potiguara denuncia a violência sexual, a opressão e o silenciamento impostos à cunhã pelo colonialismo, mas afirma que seu sofrimento se transmuta em semente de luta e poesia combativa.'
    })

    questoes.append({
        'id': 'q26',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Diante do desastre da barragem de Fundão (Mariana, 2015), que atingiu a bacia do Rio Doce, qual confronto de perspectivas Ailton Krenak evidencia?',
        'opcoes': {
            'a': 'A concordância do povo Krenak com as compensações financeiras propostas pelos diretores da empresa mineradora.',
            'b': 'O contraste entre a visão burocrática que julga indenizar a tragédia com água engarrafada e a vivência de ter perdido um ente familiar sagrado.',
            'c': 'A celebração dos moradores ribeirinhos pelo recebimento de suprimentos plásticos enviados por carretas estaduais.',
            'd': 'A decisão judicial de proibir a realização de cantos tradicionais em áreas que receberam depósitos de argila e lama.',
            'e': 'A recusa dos povos originários em reconhecer que as águas do manancial possuíam utilidade para a sua sobrevivência diária.'
        },
        'resposta': 'b',
        'explicacao': 'Krenak expõe a distância intransponível entre a lógica corporativa (que reduz o rio à mercadoria e tenta compensá-lo com caminhões-pipa) e o afeto de seu povo, para quem o rio Watu era um avô vivo assassinado.'
    })

    questoes.append({
        'id': 'q27',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Em relação ao ritual dos espíritos xapiri narrado em "A queda do céu", assinale a opção que explica adequadamente sua importância para o equilíbrio da Terra:',
        'opcoes': {
            'a': 'Os espíritos trabalham exclusivamente para fornecer minérios de alto valor no mercado aos xamãs iniciantes.',
            'b': 'A dança xamânica visa espantar tempestades benéficas para impedir que a agricultura familiar produza frutos no cerrado.',
            'c': 'Os cantos e danças dos xapiri sustentam os esteios do firmamento e impedem o alastramento planetário das fumaças venenosas da xawara.',
            'd': 'O xamanismo tem como meta atrair empresas estrangeiras para mecanizar integralmente as reservas indígenas isoladas.',
            'e': 'As entidades mágicas exigem a renúncia à língua materna para conceder poderes de adivinhação financeira aos anciãos.'
        },
        'resposta': 'c',
        'explicacao': 'A ação ritual dos xapiri ao lado dos xamãs tem dimensão cósmica e ecológica: impede que o céu desmorone sobre a Terra e protege a humanidade contra o veneno mortífero da xawara.'
    })

    questoes.append({
        'id': 'q28',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'No livro "A vida não é útil" (2020), que tese central Ailton Krenak desenvolve ao questionar os valores da civilização moderna produtivista?',
        'opcoes': {
            'a': 'Afirma que todas as pessoas deveriam se dedicar unicamente ao trabalho industrial ininterrupto de doze horas diárias.',
            'b': 'Propõe que as florestas sejam desmatadas de imediato para suprir as demandas imediatas das bolsas de mercadorias.',
            'c': 'Defende que a arte e a poesia devem ser submetidas às exigências do lucro comercial de bancos transnacionais.',
            'd': 'Questiona a fixação utilitária que subordina a existência humana ao consumo e à produção, defendendo a fruição da vida como dom livre.',
            'e': 'Argumenta que a utilidade mercantil é o único critério legítimo para determinar a sobrevivência de rios e montanhas.'
        },
        'resposta': 'd',
        'explicacao': 'Krenak recusa a lógica utilitária que transforma o ser humano em operário-consumidor e a natureza em matéria-prima, lembrando que a vida não foi feita para ser "útil" ao mercado, mas para ser vivida em plenitude.'
    })

    questoes.append({
        'id': 'q29',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Ao escrever suas narrativas literárias destinadas a jovens e adultos, qual finalidade formativa primordial Daniel Munduruku persegue?',
        'opcoes': {
            'a': 'Comprovar a superioridade tecnológica das metrópoles sobre qualquer modo de vida comunitário rural.',
            'b': 'Promover a assimilação forçada das crianças de aldeias aos padrões comportamentais do mercado de capitais.',
            'c': 'Defender a eliminação dos ensinamentos dos avós em favor de manuais de treinamento corporativo.',
            'd': 'Incentivar o isolamento total dos estudantes para que não tomem conhecimento das leis e da história do país.',
            'e': 'Desconstruir preconceitos e aproximar a sociedade da riqueza das sabedorias originárias através da pedagogia do afeto.'
        },
        'resposta': 'e',
        'explicacao': 'Munduruku usa a literatura como ponte de diálogo intercultural, superando estigmas pejorativos e oferecendo uma pedagogia ancorada na memória, na circularidade e no respeito aos povos tradicionais.'
    })

    questoes.append({
        'id': 'q30',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Qual mito da historiografia tradicional brasileira é frontalmente desconstruído pelos escritores originários contemporâneos?',
        'opcoes': {
            'a': 'O mito da cordialidade e da suposta fundação pacífica da nação em 1500, desmascarando a invasão violenta e o genocídio contínuo.',
            'b': 'A tese de que a floresta amazônica abriga grande diversidade de espécies vegetais e animais.',
            'c': 'A constatação de que a Assembleia Constituinte de 1987 aprovou garantias para os direitos dos povos originários.',
            'd': 'O fato histórico de que o território brasileiro era povoado por milhões de habitantes antes da chegada dos colonizadores.',
            'e': 'A demonstração científica de que as águas dos rios são essenciais para a manutenção da vida de todos os ecossistemas.'
        },
        'resposta': 'a',
        'explicacao': 'A literatura originária rompe com a fábula da "descoberta amigável" e da convivência harmoniosa, escancarando a invasão territorial, o etnocídio e as violências ininterruptas sofridas pelos povos originários.'
    })

    questoes.append({
        'id': 'q31',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'As narrativas de Kopenawa e Krenak dialogam com a teoria antropológica do "Perspectivismo Ameríndio" formulada por Eduardo Viveiros de Castro porque:',
        'opcoes': {
            'a': 'Afirmam que a fauna silvestre não possui alma nem sensibilidade diante das intervenções causadas por máquinas.',
            'b': 'Sustentam que as montanhas e florestas foram criadas exclusivamente para servir aos propósitos financeiros da economia europeia.',
            'c': 'Reconhecem que animais, rios e plantas são sujeitos dotados de ponto de vista, afetos e sociabilidade próprios na teia cósmica.',
            'd': 'Defendem que somente os homens letrados das academias oficiais possuem o direito de interpretar a realidade circundante.',
            'e': 'Argumentam que a tecnologia digital é a única mediadora capaz de conectar os indivíduos com o mundo natural.'
        },
        'resposta': 'c',
        'explicacao': 'No perspectivismo ameríndio, a condição original comum a todos os seres é a humanidade: animais e entes da natureza (como rios e serras) são pessoas com visão própria de mundo e partilham relações éticas com os humanos.'
    })

    questoes.append({
        'id': 'q32',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Como a presença da tradição oral se manifesta estilisticamente na prosa dos ensaios e conferências de Ailton Krenak?',
        'opcoes': {
            'a': 'Pela estruturação em versos alexandrinos rimados e no vocabulário arcaico característico dos séculos medievais.',
            'b': 'Pela supressão total da pontuação e pela recusa em empregar substantivos nas orações declarativas.',
            'c': 'Pelo emprego de equações estatísticas complexas sem nenhum recurso a imagens poéticas ou metáforas do cotidiano.',
            'd': 'Pelo ritmo sereno da contação de histórias, pelas perguntas retóricas que provocam o ouvinte e pelo uso de parábolas.',
            'e': 'Pela linguagem de relatório contábil com terminologias financeiras importadas da bolsa de valores internacional.'
        },
        'resposta': 'd',
        'explicacao': 'A prosa ensaística de Krenak brota da oratória, mantendo a cadência da roda de conversa, o silêncio reflexivo, as perguntas ao interlocutor e a vivacidade das histórias contadas ao redor do fogo.'
    })

    questoes.append({
        'id': 'q33',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Em relação ao contexto social retratado por Eliane Potiguara, qual drama histórico vivido pelas famílias indígenas é denunciado em suas obras?',
        'opcoes': {
            'a': 'A insatisfação com a qualidade dos camarotes durante espetáculos líricos nas óperas imperiais.',
            'b': 'A dificuldade técnica de pilotar aeronaves comerciais transatlânticas em rotas turísticas.',
            'c': 'A disputa interna entre colecionadores de manuscritos raros para adquirir edições encadernadas em couro.',
            'd': 'A concorrência com indústrias automotivas na venda de motores de combustão interna.',
            'e': 'A expulsão violenta de seus territórios de origem e a consequente sobrevivência em condições precárias nas favelas urbanas.'
        },
        'resposta': 'e',
        'explicacao': 'Potiguara retrata a dor dos povos desterrados pelas invasões latifundiárias, forçados a migrar e enfrentar o racismo, a miséria e a invisibilidade nas periferias das metrópoles brasileiras.'
    })

    questoes.append({
        'id': 'q34',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Ao analisar a ideia de "fim do mundo", Ailton Krenak desconstrói a ansiedade apocalíptica ocidental ao advertir que:',
        'opcoes': {
            'a': 'Os povos originários já enfrentaram o colapso e o fim de seu mundo concreto repetidas vezes desde a invasão em 1500 e seguem resistindo.',
            'b': 'O planeta Terra explodirá fisicamente no próximo ano por falta de investimentos nas indústrias aeroespaciais.',
            'c': 'A única forma de adiar o colapso é transformar todos os recursos minerais remanescentes em títulos financeiros digitais.',
            'd': 'Os povos tradicionais nunca sofreram agressões territoriais ou epidêmicas ao longo dos últimos quinhentos anos.',
            'e': 'A humanidade inteira deve se transferir urgentemente para colônias artificiais na órbita da Lua.'
        },
        'resposta': 'a',
        'explicacao': 'Krenak lembra que para os povos indígenas o "fim do mundo" não é uma abstração futura: aconteceu quando os colonizadores desembarcaram, dizimando populações inteiras, e mesmo assim os povos originários souberam reinventar a vida.'
    })

    questoes.append({
        'id': 'q35',
        'habilidade': 'EM13LP49',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Por que na cosmovisão xamânica de Davi Kopenawa os minérios como o ouro e o petróleo são definidos como "a gordura doente da terra"?',
        'opcoes': {
            'a': 'Porque são matérias inertes que não geram nenhum tipo de poluição ou alteração na atmosfera quando aquecidas.',
            'b': 'Porque deveriam permanecer guardados e selados no fundo do solo pelo demiurgo Omama, pois quando extraídos geram envenenamento e morte.',
            'c': 'Porque os líderes xamãs planejam exportar esses elementos para comprar navios de guerra de outros continentes.',
            'd': 'Porque são remédios naturais indicados para curar viroses respiratórias infantis nas aldeias da floresta.',
            'e': 'Porque servem unicamente para tingir as vestimentas rituais durante as festividades das estações de chuva.'
        },
        'resposta': 'b',
        'explicacao': 'Omama escondeu o ouro e o petróleo nas profundezas para manter a terra firme e fria; retirá-los e queimá-los libera a xawara tóxica, provocando epidemias e desregulando a temperatura do planeta.'
    })

    questoes.append({
        'id': 'q36',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Assinale a alternativa que contrasta a concepção de território para os povos originários e para o modelo econômico capitalista:',
        'opcoes': {
            'a': 'Para o capitalismo, o solo é sagrado e invendável; para os indígenas, é uma moeda líquida para transações bancárias.',
            'b': 'Ambos consideram o solo uma propriedade individual privada cercada por alambrados com fins de valorização financeira.',
            'c': 'Tanto as corporações quanto as etnias defendem o desmatamento massivo de nascentes para ampliar os estacionamentos de caminhões.',
            'd': 'Para os povos originários, o território é a mãe viva comunitária e ancestral; para o modelo econômico, é recurso inerte para extração de lucros.',
            'e': 'Para os povos originários, o território se limita a prédios administrativos construídos em concreto armado nos centros urbanos.'
        },
        'resposta': 'd',
        'explicacao': 'O território tradicional é indissociável da vida, da memória e da espiritualidade coletiva, opondo-se à lógica mercantil capitalista que reduz a terra a lote comercial, commodity e fonte de exploração predatória.'
    })

    questoes.append({
        'id': 'q37',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Diante do preconceito que afirma que o indígena que utiliza telefone celular ou cursa faculdade "perdeu sua identidade", que resposta a literatura originária apresenta?',
        'opcoes': {
            'a': 'Concorda com o argumento preconceituoso e recomenda o confinamento em áreas sem contato com o restante do país.',
            'b': 'Afirma que apenas quem nunca teve contato com a escrita alfabética pode ser considerado membro legítimo de um povo nativo.',
            'c': 'Propõe que as novas gerações renunciem aos costumes de seus antepassados para adotar nomes ingleses na certidão de nascimento.',
            'd': 'Defende a destruição física de todos os aparelhos eletrônicos introduzidos nas comunidades nos últimos cinquenta anos.',
            'e': 'Sustenta que as identidades culturais são vivas e dinâmicas, e o uso de instrumentos tecnológicos modernos não anula o pertencimento nem as raízes.'
        },
        'resposta': 'e',
        'explicacao': 'A identidade não está aprisionada a um passado congelado no tempo colonial. O indígena contemporâneo pode usar celulares, estudar em universidades e dirigir veículos sem deixar de ser pleno em sua identidade originária.'
    })

    questoes.append({
        'id': 'q38',
        'habilidade': 'EM13LP48',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Em relação à percepção do tempo, que distinção relevante se estabelece entre o pensamento originário e a sociedade moderna ocidental?',
        'opcoes': {
            'a': 'O pensamento indígena vivencia o tempo de forma circular e ancestral em que o passado ilumina o presente, enquanto a modernidade vive o tempo linear e utilitário.',
            'b': 'A modernidade ocidental recusa relógios mecânicos e pauta suas indústrias pelo movimento espontâneo das marés e das luas.',
            'c': 'As comunidades originárias consideram o tempo uma mercadoria financeira que deve render juros bancários a cada semestre corrido.',
            'd': 'Os povos tradicionais consideram que a história humana começou apenas com a inauguração da eletricidade nas capitais do país.',
            'e': 'A sociedade ocidental baseia sua economia na celebração circular dos ciclos de sementes sem se preocupar com metas de produtividade.'
        },
        'resposta': 'a',
        'explicacao': 'Na cosmologia indígena, o tempo é circular, tecido pela memória dos ancestrais e pelo ritmo da Terra, opondo-se à linha reta, utilitária e acelerada do capitalismo moderno, em que "tempo é dinheiro".'
    })

    questoes.append({
        'id': 'q39',
        'habilidade': 'EM13LP52',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Qual é o papel atribuído aos anciãos e aos contadores de histórias nas comunidades retratadas por Daniel Munduruku?',
        'opcoes': {
            'a': 'São afastados do convívio comunitário por não produzirem bens materiais que possam ser negociados nos portos fluviais.',
            'b': 'São os guardiões e as bibliotecas vivas da memória coletiva, responsáveis por educar os jovens pelo afeto e pela palavra ouvida.',
            'c': 'Têm como única função aplicar castigos corporais nos estudantes que não dominam as regras gramaticais estrangeiras.',
            'd': 'São encarregados de redigir contratos comerciais para a instalação de empresas madeireiras dentro das aldeias.',
            'e': 'Devem viver em silêncio absoluto para que as novas gerações inventem mitos sem ligação com a ancestralidade.'
        },
        'resposta': 'b',
        'explicacao': 'Os mais velhos são mestres de sabedoria e pilares da comunidade; neles reside a biblioteca viva das memórias, transmitida com ternura e paciência às novas gerações.'
    })

    questoes.append({
        'id': 'q40',
        'habilidade': 'EM13LP46',
        'dificuldade': 'intermediario',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Qual é a relevância da Lei 11.645/2008 para o ensino da Língua Portuguesa e da Literatura nas escolas brasileiras?',
        'opcoes': {
            'a': 'Tornou compulsória a exclusão de autores brasileiros de origem indígena do acervo de bibliotecas públicas e privadas.',
            'b': 'Determinou que somente autores de ascendência europeia pudessem ser lidos e analisados nas salas de aula de ensino médio.',
            'c': 'Tornou obrigatório o ensino da história e da cultura afro-brasileira e indígena, abrindo espaço para a literatura de vozes originárias no currículo.',
            'd': 'Proibiu a circulação de romances que critiquem o modelo produtivo e econômico do agronegócio e da mineração.',
            'e': 'Obrigou todas as escolas de educação básica a substituir os livros didáticos por apostilas militares de catequese jesuítica.'
        },
        'resposta': 'c',
        'explicacao': 'A Lei 11.645/2008 alterou a LDB para tornar obrigatório o estudo da história e das culturas indígenas e afro-brasileiras, impulsionando a leitura de autores como Krenak, Munduruku, Potiguara e Kopenawa.'
    })

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução com Etapa 1 e Etapa 2
    # =========================================================================

    questoes.append({
        'id': 'q41',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Analise a seguinte passagem de Ailton Krenak em "Ideias para adiar o fim do mundo": "Quando despersonalizamos o rio, a montanha, quando tiramos deles os seus sentidos, considerando que isso é uma coisa da ecologia humana, nós estamos nos autorizando a esfolá-los, a arrancar as tripas das montanhas e exportá-las para os países ricos". Avalie a estratégia argumentativa do autor ao vincular a linguagem mercantil à destruição da natureza:',
        'opcoes': {
            'a': 'Ao evidenciar que despojar a natureza de sua dignidade viva é o artifício retórico que legitima a sua pilhagem e devastação ecológica predatória.',
            'b': 'Ao demonstrar que as mineradoras realizam um serviço humanitário exemplar ao transformar montanhas em poeira para enriquecer os cofres públicos.',
            'c': 'Ao provar que os rios e serras precisam ser despersonalizados para que os órgãos governamentais possam construir diques de contenção de rejeitos.',
            'd': 'Ao incentivar que todas as montanhas do território nacional sejam leiloadas a corporações internacionais antes do próximo decênio.',
            'e': 'Ao propor que a ecologia humana substitua as cosmologias ancestrais para acelerar o processo de exportação de minério bruto.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: Compreender que Krenak denuncia a despersonalização da natureza — retirar dos rios e montanhas o estatuto de seres vivos é o passo prévio necessário para transformá-los em recursos materiais e justificar sua destruição predatória.\nEtapa 2: A alternativa "a" sintetiza com rigor o argumento: o empobrecimento simbólico da natureza pelo olhar utilitário autoriza moralmente o extrativismo devastador.',
        'etapa1': 'Compreender que Krenak denuncia a despersonalização da natureza — retirar dos rios e montanhas o estatuto de seres vivos é o passo prévio necessário para transformá-los em recursos materiais e justificar sua destruição predatória.',
        'etapa2': 'A alternativa "a" sintetiza com rigor o argumento: o empobrecimento simbólico da natureza pelo olhar utilitário autoriza moralmente o extrativismo devastador.'
    })

    questoes.append({
        'id': 'q42',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Considere a fala xamânica de Davi Kopenawa em "A queda do céu": "Os brancos não temem a morte da terra porque seus olhos estão fechados pela fumaça do ouro e das máquinas. Eles cavam o chão sem descanso, como tatus enfurecidos". Aponte a interpretação que analisa adequadamente a força dessa metáfora zoológica e cosmológica:',
        'opcoes': {
            'a': 'O autor elogia a agilidade técnica das escavadeiras mecânicas, afirmando que elas imitam com perfeição a delicadeza dos animais da floresta.',
            'b': 'O texto desmascara a compulsão autodestrutiva e cega do garimpo, reduzindo a suposta inteligência do invasor a um furor desprovido de sabedoria.',
            'c': 'O líder xamã adverte que os tatus da Amazônia se uniram às empresas de dragagem para drenar os mananciais límpidos do norte do país.',
            'd': 'O narrador expressa sua admiração pelas ligas metálicas produzidas nas usinas, julgando-as mais luminosas que os espíritos xapiri.',
            'e': 'O fragmento defende a conversão imediata de todos os operários do garimpo em instrutores oficiais de botânica aplicada nas universidades.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: A metáfora dos "tatus enfurecidos" despoja o colonizador de sua pretensa superioridade civilizatória, mostrando que sua ânsia por ouro é um comportamento frenético e irracional que cava a própria sepultura ecológica.\nEtapa 2: A alternativa "b" capta perfeitamente essa desconstrução ética e crítica da ilusão de progresso dos Napë.',
        'etapa1': 'A metáfora dos "tatus enfurecidos" despoja o colonizador de sua pretensa superioridade civilizatória, mostrando que sua ânsia por ouro é um comportamento frenético e irracional que cava a própria sepultura ecológica.',
        'etapa2': 'A alternativa "b" capta perfeitamente essa desconstrução ética e crítica da ilusão de progresso dos Napë.'
    })

    questoes.append({
        'id': 'q43',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Em "Meu avô Apolinário", Daniel Munduruku constrói uma narrativa autobiográfica singular. Em que essa autobiografia se distingue fundamentalmente dos modelos confessionais individualistas da tradição literária ocidental?',
        'opcoes': {
            'a': 'O autor utiliza um tom pomposo de triunfalismo pessoal e narra como acumulou patrimônio financeiro ao derrotar seus opositores de classe.',
            'b': 'O livro não apresenta personagens e consiste em um catálogo técnico de nomenclaturas botânicas formuladas pelo sistema de Lineu.',
            'c': 'A identidade do narrador não se constitui no ego isolado, mas na comunhão com o saber ancestral de seu povo e na continuidade da memória coletiva.',
            'd': 'A narrativa se estrutura como uma sátira cômica que ridiculariza os ritos e as crenças tradicionais praticadas por seus antepassados ribeirinhos.',
            'e': 'O autor rejeita qualquer contato com o passado e defende que o presente deve anular as referências culturais dos povos da floresta.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: Identificar a especificidade da autobiografia originária — ao narrar sua vida, o sujeito não exalta uma trajetória de êxito individualista, mas tece sua autoimagem a partir da ancestralidade, do afeto comunitário e do legado de seus antepassados.\nEtapa 2: A alternativa "c" traduz precisamente esse fundamento, em que o narrador só se descobre pleno ao reconhecer a força de seu povo em si mesmo.',
        'etapa1': 'Identificar a especificidade da autobiografia originária — ao narrar sua vida, o sujeito não exalta uma trajetória de êxito individualista, mas tece sua autoimagem a partir da ancestralidade, do afeto comunitário e do legado de seus antepassados.',
        'etapa2': 'A alternativa "c" traduz precisamente esse fundamento, em que o narrador só se descobre pleno ao reconhecer a força de seu povo em si mesmo.'
    })

    questoes.append({
        'id': 'q44',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Examine os versos de Eliane Potiguara: "Das cinzas da fogueira colonial / eu recolho os ossos de minhas avós / e forjo a palavra-lança". Sob o aspecto da crítica descolonizadora, qual significado a autora atribui ao resgate dos ossos ancestrais na produção poética?',
        'opcoes': {
            'a': 'A defesa de que o sofrimento das populações originárias deve ser esquecido definitivamente para que a modernidade prossiga sem questionamentos.',
            'b': 'Uma apologia à estética decadentista europeia de adoração da morte desprovida de qualquer finalidade política ou social emancipatória.',
            'c': 'O interesse puramente arqueológico em catalogar fósseis para a formação de coleções privadas pertencentes a museus estrangeiros.',
            'd': 'A transformação da memória dos traumas do passado colonial em força poética e política renovada para enfrentar a opressão contemporânea.',
            'e': 'O reconhecimento de que a fogueira colonial triunfou plenamente sobre todas as manifestações espirituais e corporais dos povos da costa.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: Analisar a metáfora de recolher os ossos das antepassadas nas cinzas da colonização para forjar a "palavra-lança". Esse ato é de justiça histórica, luto transformador e cura social.\nEtapa 2: A alternativa "d" expressa com precisão o sentido da poética de Potiguara: a memória do genocídio não paralisa em desespero, mas municia a luta atual por soberania e dignidade.',
        'etapa1': 'Analisar a metáfora de recolher os ossos das antepassadas nas cinzas da colonização para forjar a "palavra-lança". Esse ato é de justiça histórica, luto transformador e cura social.',
        'etapa2': 'A alternativa "d" expressa com precisão o sentido da poética de Potiguara: a memória do genocídio não paralisa em desespero, mas municia a luta atual por soberania e dignidade.'
    })

    questoes.append({
        'id': 'q45',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Ao declarar que "O nosso avô Watu está em coma na UTI", Ailton Krenak estabelece uma ruptura de paradigmas no campo do debate ambiental. Como essa declaração desestabiliza a visão ecológica tecnocrática tradicional?',
        'opcoes': {
            'a': 'Ao comprovar que hospitais urbanos modernos devem ser erguidos sobre o leito dos rios para tratar da fauna aquática com remédios de farmácia.',
            'b': 'Ao defender que o desastre químico foi benéfico, pois forçou o Estado a fornecer cisternas plásticas novas a todas as famílias rurais atingidas.',
            'c': 'Ao concordar que o sofrimento do povo Krenak pode ser integralmente reparado pela quitação de apólices financeiras de companhias de seguro.',
            'd': 'Ao propor que o termo "avô" seja adotado em processos contábeis para aumentar os índices de amortização de impostos aduaneiros.',
            'e': 'Ao recusar o reducionismo que vê o rio como mero recurso físico a ser gerenciado e proclamar a dor ética da perda de um membro vivo da família cósmica.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: A ecologia tecnocrática trata a bacia hidrográfica como objeto passivo de manejo de recursos e cálculo de danos materiais indenizáveis.\nEtapa 2: Ao humanizar o rio como "avô Watu em coma na UTI", Krenak subverte essa lógica fria, exigindo um estatuto moral e afetivo de parentesco que nenhuma indenização financeira é capaz de substituir (alternativa "e").',
        'etapa1': 'A ecologia tecnocrática trata a bacia hidrográfica como objeto passivo de manejo de recursos e cálculo de danos materiais indenizáveis.',
        'etapa2': 'Ao humanizar o rio como "avô Watu em coma na UTI", Krenak subverte essa lógica fria, exigindo um estatuto moral e afetivo de parentesco que nenhuma indenização financeira é capaz de substituir (alternativa "e").'
    })

    questoes.append({
        'id': 'q46',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Avalie a convergência entre a narrativa profética de Davi Kopenawa sobre a "queda do céu" e as advertências contemporâneas da ciência climatológica global:',
        'opcoes': {
            'a': 'A profecia xamânica afirma que as mudanças climáticas são benéficas para acelerar a evaporação dos oceanos em todo o planeta.',
            'b': 'Ambas as linguagens convergem no diagnóstico urgente de que a superexploração predatória da Terra rompe limites ecológicos e ameaça a vida humana.',
            'c': 'Os relatórios científicos provam que o garimpo de mercúrio é um mecanismo eficaz para filtrar impurezas atmosféricas e conter tempestades.',
            'd': 'Kopenawa argumenta que apenas as populações urbanas serão atingidas pelo colapso ecológico, poupando completamente a bacia amazônica.',
            'e': 'A climatologia internacional descarta a relevância da conservação da floresta tropical amazônica para o equilíbrio hídrico da América do Sul.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: Embora usem vocabulários distintos (o xamã fala em queda do céu e xawara, a ciência fala em aquecimento global, ponto de não retorno e gases de efeito estufa), ambos alertam para a ruptura iminente do equilíbrio da biosfera.\nEtapa 2: A alternativa "b" expressa essa convergência estrutural: a ganância cega do extrativismo desenfreado conduz à destruição das bases que mantêm a vida humana na Terra.',
        'etapa1': 'Embora usem vocabulários distintos (o xamã fala em queda do céu e xawara, a ciência fala em aquecimento global, ponto de não retorno e gases de efeito estufa), ambos alertam para a ruptura iminente do equilíbrio da biosfera.',
        'etapa2': 'A alternativa "b" expressa essa convergência estrutural: a ganância cega do extrativismo desenfreado conduz à destruição das bases que mantêm a vida humana na Terra.'
    })

    questoes.append({
        'id': 'q47',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'No debate sobre cosmologias em Ailton Krenak, como se expressa a diferença entre "natureza como recurso externo" e "natureza como teia de parentesco"?',
        'opcoes': {
            'a': 'A primeira considera a Terra um ente inteligente e afetuoso, ao passo que a segunda trata a biosfera como uma mina inesgotável para exportação.',
            'b': 'Ambas concebem rios e montanhas como estoques de matéria-prima cuja função exclusiva é alimentar usinas siderúrgicas de exportação.',
            'c': 'A primeira separa o homem da criação para transformá-la em mercadoria, enquanto a segunda compreende a humanidade como parte indivisível do cosmos vivo.',
            'd': 'A primeira defende a posse coletiva e sagrada do solo pelas aldeias, enquanto a segunda exige a privatização de todas as nascentes de água.',
            'e': 'A primeira foi elaborada pelas comunidades xamânicas da Amazônia, ao passo que a segunda nasceu das assembleias industriais do século XIX.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: Confrontar as duas cosmovisões: o pensamento mercantil ocidental estabelece uma barreira entre o ser humano e a natureza, reduzindo-a a recurso passivo a ser explorado.\nEtapa 2: Por sua vez, a cosmovisão indígena integra o ser humano ao tecido vivo do cosmos, no qual montanhas, animais e rios são parentes e parceiros vitais de convivência (alternativa "c").',
        'etapa1': 'Confrontar as duas cosmovisões: o pensamento mercantil ocidental estabelece uma barreira entre o ser humano e a natureza, reduzindo-a a recurso passivo a ser explorado.',
        'etapa2': 'Por sua vez, a cosmovisão indígena integra o ser humano ao tecido vivo do cosmos, no qual montanhas, animais e rios são parentes e parceiros vitais de convivência (alternativa "c").'
    })

    questoes.append({
        'id': 'q48',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Em "A vida não é útil", Ailton Krenak reflete sobre o confinamento planetário provocado pela pandemia e o culto ao rendimento profissional. Qual é a crítica estrutural formulada pelo pensador ao longo do texto?',
        'opcoes': {
            'a': 'Defende que a humanidade deveria ter aumentado a carga horária das indústrias durante os momentos mais críticos da crise sanitária.',
            'b': 'Afirma que as populações mais vulneráveis são as únicas culpadas pelo colapso das cadeias de suprimento e transporte mundial.',
            'c': 'Propõe que as artes poéticas e os saberes ancestrais sejam extintos para priorizar exclusivamente cursos de gestão contábil aplicada.',
            'd': 'Desmascara a loucura civilizatória que prefere sacrificar vidas humanas e ecossistemas inteiros para manter as engrenagens do mercado funcionando.',
            'e': 'Sustenta que as montanhas e os cursos d’água são corporações imobiliárias que disputam clientes nos centros urbanos litorâneos.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: Compreender o núcleo de "A vida não é útil": Krenak questiona a urgência obsessiva da sociedade capitalista em retomar a produção econômica mesmo sob o preço da morte em massa e da devastação.\nEtapa 2: A alternativa "d" expõe esse diagnóstico radical: o modelo econômico ocidental subordinou a própria sacralidade da vida ao funcionamento ininterrupto do mercado e do consumo.',
        'etapa1': 'Compreender o núcleo de "A vida não é útil": Krenak questiona a urgência obsessiva da sociedade capitalista em retomar a produção econômica mesmo sob o preço da morte em massa e da devastação.',
        'etapa2': 'A alternativa "d" expõe esse diagnóstico radical: o modelo econômico ocidental subordinou a própria sacralidade da vida ao funcionamento ininterrupto do mercado e do consumo.'
    })

    questoes.append({
        'id': 'q49',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Sob o prisma da justiça histórica e dos direitos humanos, examine a relevância da expressão literária de mulheres indígenas como Eliane Potiguara:',
        'opcoes': {
            'a': 'Consiste em uma mera transcrição burocrática de resoluções de órgãos de comércio exterior sem impacto em causas sociais.',
            'b': 'Restringe-se a homenagear os fidalgos e militares europeus responsáveis pelas primeiras expedições exploratórias no litoral.',
            'c': 'Evita tratar de temas polêmicos como violência sexual, discriminação de raça e demarcação territorial em suas composições poéticas.',
            'd': 'Visa convencer as mulheres das aldeias a abandonarem seus direitos constitucionais sobre os territórios tradicionalmente ocupados.',
            'e': 'Dá visibilidade à dupla opressão histórica de gênero e etnia, transformando o testemunho poético em instrumento de reparação e autonomia política.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: A mulher originária enfrentou historicamente a violência colonial sobre o seu corpo e o apagamento social imposto pelo patriarcado e pelo racismo de Estado.\nEtapa 2: Ao assumir a autoria literária, Eliane Potiguara confere voz a essa dor secular e transforma sua poesia em denúncia política vigorosa e ferramenta de empoderamento coletivo (alternativa "e").',
        'etapa1': 'A mulher originária enfrentou historicamente a violência colonial sobre o seu corpo e o apagamento social imposto pelo patriarcado e pelo racismo de Estado.',
        'etapa2': 'Ao assumir a autoria literária, Eliane Potiguara confere voz a essa dor secular e transforma sua poesia em denúncia política vigorosa e ferramenta de empoderamento coletivo (alternativa "e").'
    })

    questoes.append({
        'id': 'q50',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Em "A queda do céu", como Davi Kopenawa descreve a relação indissolúvel entre os cantos rituais dos xapiri e a sanidade biofísica da comunidade da floresta?',
        'opcoes': {
            'a': 'Os cantos dos xapiri protegem o corpo dos vivos ao neutralizar as emanações pestilentas da xawara e restaurar a vitalidade comunitária.',
            'b': 'As cerimônias cantadas servem exclusivamente para divertir os operários do garimpo durante as noites de folga na beira dos rios.',
            'c': 'Os cantos xamânicos provocam o adoecimento das crianças da aldeia para incentivar a compra de medicamentos sintéticos nas drogarias.',
            'd': 'A prática ritual exige o corte de árvores centenárias para a confecção de tambores de percussão importados da África colonial.',
            'e': 'A música tradicional yanomami tem o propósito exclusivo de agradar aos burocratas estrangeiros que inspecionam as fronteiras do país.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: No xamanismo yanomami, a doença física não é um evento isolado puramente biológico; resulta frequentemente da contaminação do ambiente pela xawara e da invasão de espíritos maléficos.\nEtapa 2: Os cantos e danças dos xapiri operam uma limpeza terapêutica cósmica, repelindo a fumaça de epidemia e curando o corpo coletivo e o território (alternativa "a").',
        'etapa1': 'No xamanismo yanomami, a doença física não é um evento isolado puramente biológico; resulta frequentemente da contaminação do ambiente pela xawara e da invasão de espíritos maléficos.',
        'etapa2': 'Os cantos e danças dos xapiri operam uma limpeza terapêutica cósmica, repelindo a fumaça de epidemia e curando o corpo coletivo e o território (alternativa "a").'
    })

    questoes.append({
        'id': 'q51',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Historicamente, as políticas indigenistas estatais no Brasil (como o SPI e decretos anteriores a 1988) visavam à "integração" compulsória dos povos originários à comunhão nacional. Em que medida a literatura contemporânea desmascara essa política integracionista?',
        'opcoes': {
            'a': 'Demonstrando que a assimilação forçada era uma política amorosa que visava doar propriedades financeiras lucrativas aos chefes de família.',
            'b': 'Provando que os povos indígenas sonhavam em abandonar suas línguas e cerimônias para ingressar no exército colonial luso-brasileiro.',
            'c': 'Denunciando que a integração pretendia apagar a diferença cultural e liberar os territórios ancestrais para a exploração econômica de terceiros.',
            'd': 'Afirmando que a Constituição de 1988 manteve intacta a tutela jurídica e a obrigação de converter os povos originários ao cristianismo.',
            'e': 'Argumentando que a perda das línguas maternas e costumes é o requisito indispensável para a cidadania plena nas metrópoles.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: Compreender o objetivo histórico do integracionismo tutelar: fazer o indígena "deixar de ser indígena" para desocupar terras protegidas e inseri-lo como mão de obra barata na sociedade de classes.\nEtapa 2: A literatura indígena contemporânea desmascara esse etnocídio disfarçado de generosidade, demonstrando que a verdadeira cidadania reside no direito de permanecer indígena em suas terras demarcadas (alternativa "c").',
        'etapa1': 'Compreender o objetivo histórico do integracionismo tutelar: fazer o indígena "deixar de ser indígena" para desocupar terras protegidas e inseri-lo como mão de obra barata na sociedade de classes.',
        'etapa2': 'A literatura indígena contemporânea desmascara esse etnocídio disfarçado de generosidade, demonstrando que a verdadeira cidadania reside no direito de permanecer indígena em suas terras demarcadas (alternativa "c").'
    })

    questoes.append({
        'id': 'q52',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Na primeira parte de "A queda do céu", intitulada "Devir outro", Bruce Albert documenta a iniciação xamânica de Davi Kopenawa. Que transformação fundamental ocorre na percepção do iniciado ao longo dessa travessia espiritual?',
        'opcoes': {
            'a': 'O aprendiz passa a enxergar a floresta como um depósito de madeiras nobres prontas para serem serradas e exportadas para o litoral.',
            'b': 'O jovem abandona os costumes de sua gente para se matricular em uma academia militar especializada em engenharia balística.',
            'c': 'O noviço perde a capacidade de comunicação verbal e passa a se expressar apenas por sinais numéricos abstratos.',
            'd': 'O xamã é iniciado na visão dos espelhos reluzentes onde os xapiri dançam, aprendendo a enxergar a alma oculta de todos os seres da floresta.',
            'e': 'O autor decide que a medicina dos hospitais urbanos deve substituir integralmente os conhecimentos botânicos tradicionais de sua aldeia.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: Em "Devir outro", Kopenawa relata seu ritual iniciático com a inalação do pó sagrado da yãkoana sob a orientação de mestres xamãs mais velhos.\nEtapa 2: Essa travessia permite que seus olhos mortais se abram para a visão transcendental dos xapiri e dos espelhos do mundo invisível, capacitando-o como guardião da floresta e da abóbada celeste (alternativa "d").',
        'etapa1': 'Em "Devir outro", Kopenawa relata seu ritual iniciático com a inalação do pó sagrado da yãkoana sob a orientação de mestres xamãs mais velhos.',
        'etapa2': 'Essa travessia permite que seus olhos mortais se abram para a visão transcendental dos xapiri e dos espelhos do mundo invisível, capacitando-o como guardião da floresta e da abóbada celeste (alternativa "d").'
    })

    questoes.append({
        'id': 'q53',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Em "Ideias para adiar o fim do mundo", Ailton Krenak aborda o conceito de sonhar como resistência à uniformização da vida contemporânea. Qual é a potência descolonizadora do ato de sonhar segundo a perspectiva do autor?',
        'opcoes': {
            'a': 'O sonho é um meio eficiente para calcular investimentos de renda fixa e obter rendimentos nas instituições bancárias.',
            'b': 'O sonhar é uma distração recomendada para impedir que as populações tradicionais reivindiquem a demarcação de suas terras.',
            'c': 'O sonho serve unicamente para prever números de loterias esportivas e favorecer o consumo individual de eletrodomésticos.',
            'd': 'O ato de sonhar deve ser controlado por leis municipais rígidas para assegurar a pontualidade dos turnos industriais nas fábricas.',
            'e': 'O sonho é uma prática emancipatória de partilha comunitária que rompe o desencantamento do mundo e revela horizontes de coexistência.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: No pensamento de Krenak, o sonho não é um delírio individualista ou passatempo ocioso, mas uma instituição coletiva sagrada que desafia o confinamento da vida pelo produtivismo capitalista.\nEtapa 2: A alternativa "e" sintetiza sua função emancipatória: sonhar conecta o ser humano à memória profunda da Terra, revitalizando a sensibilidade e apontando saídas éticas para resistir à barbárie.',
        'etapa1': 'No pensamento de Krenak, o sonho não é um delírio individualista ou passatempo ocioso, mas uma instituição coletiva sagrada que desafia o confinamento da vida pelo produtivismo capitalista.',
        'etapa2': 'A alternativa "e" sintetiza sua função emancipatória: sonhar conecta o ser humano à memória profunda da Terra, revitalizando a sensibilidade e apontando saídas éticas para resistir à barbárie.'
    })

    questoes.append({
        'id': 'q54',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Como a afirmação da literatura de autoria indígena no século XXI impacta e ressignifica a própria história da literatura brasileira?',
        'opcoes': {
            'a': 'Ressignifica o cânone ao desafiar o monopólio discursivo eurocêntrico e introduzir cosmologias que questionam o projeto de civilização ocidental.',
            'b': 'Provoca o cancelamento definitivo de todas as obras modernistas e parnasianas que abordaram a paisagem brasileira no passado.',
            'c': 'Limita os temas literários a descrições botânicas de espécies florestais sem qualquer diálogo com a prosa ensaística ou a lírica poética.',
            'd': 'Obriga as editoras a publicarem exclusivamente obras traduzidas de dialetos arcaicos falados na Península Ibérica durante a Idade Média.',
            'e': 'Impede que escritores de outras ascendências culturais abordem temas ecológicos ou sociais em seus livros de poemas e contos.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: Compreender o papel da literatura indígena na teoria literária brasileira — durante séculos, o cânone foi construído por elites brancas de formação europeia que definiam o que era ou não digno de valor estético.\nEtapa 2: Ao entrar no cenário editorial e na academia, as vozes originárias rompem essa hegemonia discursiva (sem necessidade de cancelar o passado, mas contextualizando-o criticamente) e refundam os conceitos de estética, território e humanidade (alternativa "a").',
        'etapa1': 'Compreender o papel da literatura indígena na teoria literária brasileira — durante séculos, o cânone foi construído por elites brancas de formação europeia que definiam o que era ou não digno de valor estético.',
        'etapa2': 'Ao entrar no cenário editorial e na academia, as vozes originárias rompem essa hegemonia discursiva (sem necessidade de cancelar o passado, mas contextualizando-o criticamente) e refundam os conceitos de estética, território e humanidade (alternativa "a").'
    })

    questoes.append({
        'id': 'q55',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Analise a confrontação filosófica entre a cosmovisão mecanicista cartesiana (que concebe os animais e a natureza como engrenagens desprovidas de alma) e a cosmologia originária expressa por Davi Kopenawa e Ailton Krenak:',
        'opcoes': {
            'a': 'Krenak e Kopenawa concordam com a visão mecanicista, afirmando que animais e plantas são máquinas biológicas programadas para servir ao lucro.',
            'b': 'A cosmologia originária desconstrói a mecânica cartesiana ao atribuir agência, consciência, linguagem e parentesco a todos os seres vivos da teia planetária.',
            'c': 'Os pensadores originários sustentam que a filosofia cartesiana foi formulada originalmente por xamãs da foz do rio Amazonas no século XVII.',
            'd': 'Os xamãs da Amazônia afirmam que apenas os objetos industriais manufaturados possuem espírito guardião e merecem respeito religioso.',
            'e': 'A crítica de Krenak apoia a tese de que a Terra é uma rocha morta e estéril que só adquire beleza ao ser escavada por dragas mecânicas.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: O modelo cartesiano-mecanicista do Ocidente reduziu o mundo natural a res extensa (matéria inerte e mensurável), separando a razão humana (res cogitans) de um cosmos coisificado.\nEtapa 2: A literatura indígena propõe uma ética simétrica revolucionária: não existe matéria inerte; animais, árvores, rios e pedras são sujeitos comunicantes com agência e direitos vitais próprios (alternativa "b").',
        'etapa1': 'O modelo cartesiano-mecanicista do Ocidente reduziu o mundo natural a res extensa (matéria inerte e mensurável), separando a razão humana (res cogitans) de um cosmos coisificado.',
        'etapa2': 'A literatura indígena propõe uma ética simétrica revolucionária: não existe matéria inerte; animais, árvores, rios e pedras são sujeitos comunicantes com agência e direitos vitais próprios (alternativa "b").'
    })

    questoes.append({
        'id': 'q56',
        'habilidade': 'EM13LP46',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Na poética de Eliane Potiguara, como o tema da diáspora e do desenraizamento dos indígenas que migram para as capitais é entrelaçado à recuperação da memória ancestral?',
        'opcoes': {
            'a': 'Pela constatação de que a saída da aldeia apaga automaticamente todos os laços afetivos e espirituais com a história do povo Potiguara.',
            'b': 'Pela afirmação de que os indígenas deslocados para os centros urbanos devem esquecer suas tradições para evitar o preconceito social.',
            'c': 'Pelo elogio acrítico à vida nas periferias como um ambiente de progresso pacífico e harmonia plena com os poderes públicos.',
            'd': 'Pela demonstração de que o asfalto metropolitano não consegue apagar a raiz originária, que floresce no poema como resistência e autoafirmação.',
            'e': 'Pela renúncia à identidade feminina em favor de uma militância exclusivamente voltada para causas burocráticas de exportação.'
        },
        'resposta': 'd',
        'explicacao': 'Etapa 1: Compreender o conflito do desenraizamento forçado: expulsos de suas terras ancestrais por conflitos fundiários, muitos indígenas são jogados no asfalto e nas favelas urbanas, enfrentando o preconceito e a pobreza extrema.\nEtapa 2: A poesia de Potiguara mostra que a raiz não morre: ela pisa descalça no asfalto ("minha poesia não pede licença") e afirma a continuidade invicta da identidade no coração das metrópoles (alternativa "d").',
        'etapa1': 'Compreender o conflito do desenraizamento forçado: expulsos de suas terras ancestrais por conflitos fundiários, muitos indígenas são jogados no asfalto e nas favelas urbanas, enfrentando o preconceito e a pobreza extrema.',
        'etapa2': 'A poesia de Potiguara mostra que a raiz não morre: ela pisa descalça no asfalto ("minha poesia não pede licença") e afirma a continuidade invicta da identidade no coração das metrópoles (alternativa "d").'
    })

    questoes.append({
        'id': 'q57',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Quais fatores históricos e institucionais foram decisivos para impulsionar a visibilidade e o acolhimento editorial da literatura de autoria indígena no Brasil a partir dos anos 1990 e 2000?',
        'opcoes': {
            'a': 'A reintrodução de leis coloniais de censura e o confisco governamental de livros estrangeiros nas fronteiras litorâneas.',
            'b': 'A proibição do ensino de história da arte nas escolas e o fechamento das editoras comerciais dedicadas à não ficção.',
            'c': 'O desinteresse completo das universidades pelos estudos pós-coloniais e a ausência de lideranças indígenas no debate público.',
            'd': 'A obrigatoriedade de que todos os autores assinassem pseudônimos europeus para ter seus manuscritos avaliados por editoras de grande porte.',
            'e': 'A promulgação da Constituição de 1988, a aprovação da Lei 11.645/2008 e o protagonismo autônomo de escritores e ativistas em feiras e premiações.'
        },
        'resposta': 'e',
        'explicacao': 'Etapa 1: Analisar os pilares do avanço institucional e social dos povos indígenas nas últimas décadas: a garantia constitucional dos direitos originários (CF/88), as lutas dos movimentos organizados e a obrigatoriedade curricular trazida pela Lei 11.645/2008.\nEtapa 2: Esses fatores criaram um mercado leitor e abriram espaços no circuito editorial e acadêmico para autores premiados como Munduruku, Krenak e Potiguara (alternativa "e").',
        'etapa1': 'Analisar os pilares do avanço institucional e social dos povos indígenas nas últimas décadas: a garantia constitucional dos direitos originários (CF/88), as lutas dos movimentos organizados e a obrigatoriedade curricular trazida pela Lei 11.645/2008.',
        'etapa2': 'Esses fatores criaram um mercado leitor e abriram espaços no circuito editorial e acadêmico para autores premiados como Munduruku, Krenak e Potiguara (alternativa "e").'
    })

    questoes.append({
        'id': 'q58',
        'habilidade': 'EM13LP52',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Como Daniel Munduruku articula a memória familiar, a literatura infantil e a crítica ao racismo estrutural em seu projeto intelectual e literário?',
        'opcoes': {
            'a': 'Ao utilizar narrativas de afeto e memória para educar crianças e jovens na alteridade, desfazendo estigmas e mostrando a riqueza viva dos povos originários.',
            'b': 'Ao defender que as crianças de etnias indígenas sejam afastadas de suas famílias biológicas para receber educação exclusivamente em quartéis.',
            'c': 'Ao escrever ensaios técnicos de econometria destinados a substituir os momentos de lazer infantil por cálculos contábeis mercantis.',
            'd': 'Ao proclamar que a literatura infantojuvenil não possui relevância política ou pedagógica na transformação das relações humanas na escola.',
            'e': 'Ao propor que as lendas ancestrais sejam apagadas para evitar conflitos de interpretação com teorias mecanicistas do século XIX.'
        },
        'resposta': 'a',
        'explicacao': 'Etapa 1: A obra de Munduruku articula sua sólida formação acadêmica (doutor em Educação pela USP) à sabedoria ancestral de seu povo, elegendo o público infantojuvenil como território de transformação cultural.\nEtapa 2: A literatura afetuosa atua na base formativa da sociedade, desconstruindo o racismo no ambiente escolar e ensinando o respeito à pluralidade dos modos originários de existência (alternativa "a").',
        'etapa1': 'A obra de Munduruku articula sua sólida formação acadêmica (doutor em Educação pela USP) à sabedoria ancestral de seu povo, elegendo o público infantojuvenil como território de transformação cultural.',
        'etapa2': 'A literatura afetuosa atua na base formativa da sociedade, desconstruindo o racismo no ambiente escolar e ensinando o respeito à pluralidade dos modos originários de existência (alternativa "a").'
    })

    questoes.append({
        'id': 'q59',
        'habilidade': 'EM13LP49',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Em relação ao destino ético da humanidade, qual é o núcleo da advertência formulada por Davi Kopenawa na conclusão de "A queda do céu"?',
        'opcoes': {
            'a': 'Afirma que as populações indígenas devem colonizar os continentes vizinhos para impor sua organização social por meio da força das armas.',
            'b': 'Alerta que o destino ecológico da Terra é indivisível: a aniquilação dos povos e da floresta amazônica deflagrará o colapso irreversível para todos.',
            'c': 'Sustenta que as cidades litorâneas são autossuficientes e não dependem do regime de chuvas gerado pela transpiração das árvores da Amazônia.',
            'd': 'Propõe que as comunidades tradicionais vendam o ouro de suas terras para construir abrigos subterrâneos blindados contra meteoros.',
            'e': 'Garante que os espíritos xapiri descerão dos céus para pilotar escavadeiras de garimpo caso os rios sejam completamente poluídos por mercúrio.'
        },
        'resposta': 'b',
        'explicacao': 'Etapa 1: A cosmovisão de Kopenawa não é sectária: os xamãs dançam e sustentam o céu para proteger seus próprios filhos e também os filhos dos homens brancos.\nEtapa 2: Sua advertência é ecologicamente planetária e solidária: a destruição da floresta não atinge apenas os indígenas, mas arrasta toda a humanidade para a extinção comum sob a queda da abóbada celeste (alternativa "b").',
        'etapa1': 'A cosmovisão de Kopenawa não é sectária: os xamãs dançam e sustentam o céu para proteger seus próprios filhos e também os filhos dos brancos.',
        'etapa2': 'Sua advertência é ecologicamente planetária e solidária: a destruição da floresta não atinge apenas os indígenas, mas arrasta toda a humanidade para a extinção comum sob a queda da abóbada celeste (alternativa "b").'
    })

    questoes.append({
        'id': 'q60',
        'habilidade': 'EM13LP48',
        'dificuldade': 'dificil',
        'objeto': 'literatura-indigena-krenak-kopenawa-munduruku',
        'enunciado': 'Considere a obra e o papel público de Ailton Krenak no pensamento internacional contemporâneo. Como seu pensamento reconfigura a ideia de "humanidade" diante dos desafios do século XXI?',
        'opcoes': {
            'a': 'Propõe que a humanidade seja restrita a uma elite de cientistas industriais capazes de projetar naves para abandonar a biosfera terrestre.',
            'b': 'Defende a supressão de todas as manifestações artísticas populares para instituir um governo planetário fundamentado em planilhas fiscais.',
            'c': 'Expande o conceito de comunidade ética para além dos humanos, convidando a sociedade a coexistir com montanhas, rios e florestas como parceiros vivos.',
            'd': 'Recomenda que os povos de diferentes etnias entrem em conflito contínuo para definir qual cosmovisão deve se impor militarmente sobre as outras.',
            'e': 'Sustenta que o progresso técnico deve acelerar a drenagem de todos os rios para que a superfície do planeta seja inteiramente pavimentada.'
        },
        'resposta': 'c',
        'explicacao': 'Etapa 1: A grande contribuição do pensamento de Krenak para a filosofia contemporânea é a dissolução das fronteiras antropocêntricas que separaram a espécie humana do restante da comunidade biótica.\nEtapa 2: A humanidade não está isolada nem no topo; ela partilha o mundo com rios (como o avô Watu), montanhas e florestas dotados de vida e memória, fundando uma ética de convivência harmoniosa indispensável para adiar o fim do mundo (alternativa "c").',
        'etapa1': 'A grande contribuição do pensamento de Krenak para a filosofia contemporânea é a dissolução das fronteiras antropocêntricas que separaram a espécie humana do restante da comunidade biótica.',
        'etapa2': 'A humanidade não está isolada nem no topo; ela partilha o mundo com rios (como o avô Watu), montanhas e florestas dotados de vida e memória, fundando uma ética de convivência harmoniosa indispensável para adiar o fim do mundo (alternativa "c").'
    })

    # =========================================================================
    # MONTAGEM DO ARQUIVO MARKDOWN
    # =========================================================================

    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "A Literatura Indígena Contemporânea (Ailton Krenak, Davi Kopenawa, Daniel Munduruku, Eliane Potiguara e a Descolonização das Letras)"')
    linhas.append('ebook_fonte: "em-lp-c59-obj1-literatura-indigena-krenak-kopenawa-munduruku.md"')
    linhas.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Exercícios: A Literatura Indígena Brasileira Contemporânea")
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
    linhas.append("- ALBERT, Bruce; KOPENAWA, Davi. *A queda do céu: palavras de um xamã yanomami*. Tradução de Beatriz Perrone-Moisés. São Paulo: Companhia das Letras, 2015.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    linhas.append("- KRENAK, Ailton. *Ideias para adiar o fim do mundo*. São Paulo: Companhia das Letras, 2019.")
    linhas.append("- KRENAK, Ailton. *A vida não é útil*. São Paulo: Companhia das Letras, 2020.")
    linhas.append("- KRENAK, Ailton. *Futuro ancestral*. São Paulo: Companhia das Letras, 2022.")
    linhas.append("- MUNDURUKU, Daniel. *Meu avô Apolinário: um mergulho no rio da minha memória*. São Paulo: Studio Nobel, 2001. Edição comemorativa: São Paulo: Global, 2014.")
    linhas.append("- POTIGUARA, Eliane. *Metade cara, metade máscara*. São Paulo: Global, 2004. Edição crítica: Rio de Janeiro: Grumin Edições, 2018.")
    linhas.append("")

    conteudo = "\n".join(linhas)

    # Salva rascunho temporário
    draft_path = "temp_draft_lp_em_c59.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho temporário salvo em: {draft_path} ({len(conteudo)} caracteres)")

    # Destino final
    destino = "content/medio/volume-unico/lingua-portuguesa/cap-59-literatura-indigena-brasileira-contemporanea/ebooks/em-lp-c59-obj1-literatura-indigena-krenak-kopenawa-munduruku-exercicios.md"

    # Executar validador oficial
    cmd = f"python validador_educamob.py {draft_path} {destino}"
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout)
    if res.returncode != 0:
        print("[ERRO NO VALIDADOR]")
        print(res.stderr)
        raise RuntimeError("Falha na validação do Capítulo 59.")
    else:
        print(f"[SUCESSO] Capítulo 59 validado e homologado em {destino}!")
        if os.path.exists(draft_path):
            os.remove(draft_path)
            print("Rascunho temporário removido com sucesso!")

if __name__ == "__main__":
    gerar_exercicios()

# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 30: Gêneros Argumentativos Acadêmicos e Cidadãos: Ensaio Crítico, Resenha Acadêmica e Carta Aberta
"""

import os
import sys
import re
import subprocess

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20) - Reconhecimento e Identificação Direta
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "O gênero ensaio crítico caracteriza-se fundamentalmente por transitar na fronteira entre:",
        "alternativas": {
            "a": "O rigor reflexivo e a liberdade estilística, recusando o formalismo rígido dos tratados acadêmicos tradicionais.",
            "b": "O relato policial investigativo e a poesia romântica rimada em redondilha menor.",
            "c": "A propaganda comercial de produtos de consumo e o manual técnico de informática.",
            "d": "A bula médica de medicamentos controlados e a transcrição taquigráfica de assembleias.",
            "e": "O regulamento interno de trânsito urbano e a crónica de humor carnavalesco."
        },
        "gabarito": "a",
        "resolucao": "O ensaio alia densidade teórica à liberdade criativa, valorizando o pensamento tateante, a originalidade reflexiva e a prosa ensaística sem amarras mecanicistas."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A diferença essencial entre um 'resumo' e uma 'resenha crítica' reside no fato de que:",
        "alternativas": {
            "a": "O resumo apenas sintetiza o conteúdo da obra original de forma neutra, enquanto a resenha emite juízo de valor fundamentado sobre a qualidade do texto.",
            "b": "O resumo é escrito em língua estrangeira arcaica, enquanto a resenha é publicada apenas em redes sociais.",
            "c": "O resumo deve ter no máximo três linhas, ao passo que a resenha crítica tem sempre duzentas páginas.",
            "d": "O resumo exige a presença de ilustrações coloridas, enquanto a resenha proíbe o uso de palavras adjetivas.",
            "e": "O resumo é assinado pelo próprio autor do livro original, enquanto a resenha é apócrifa."
        },
        "gabarito": "a",
        "resolucao": "Enquanto o resumo é puramente descritivo e fiel ao original (sem opiniões pessoais), a resenha crítica analisa criticamente a obra e expressa um julgamento de valor abalizado."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A 'Carta Aberta' é um gênero argumentativo da esfera pública que se distingue de uma carta pessoal pelo fato de possuir:",
        "alternativas": {
            "a": "Um duplo destinatário: a autoridade ou entidade a quem é endereçada e a sociedade civil que testemunha a reivindicação pública.",
            "b": "Um destinatário secreto cujo nome não pode ser revelado sob pena de multa judicial.",
            "c": "A proibição expressa de circular em meios de comunicação de massa ou na internet.",
            "d": "A exigência de ser escrita com tinta invisível para evitar leitura por pessoas estranhas.",
            "e": "O objetivo de narrar histórias de romance íntimo vividas pelos remetentes no passado."
        },
        "gabarito": "a",
        "resolucao": "A carta aberta é pública por definição: ao mesmo tempo em que se dirige nominalmente a um destinatário direto (ex.: Ministro da Educação), convoca a opinião pública como testemunha moral e árbitro da demanda."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Na teoria do ensaio formulada por Theodor W. Adorno no célebre texto 'O ensaio como forma', o ensaio é celebrado porque:",
        "alternativas": {
            "a": "Recusa o pensamento fechado e dogmático, assumindo uma postura aberta, fragmentária e não sistemática perante o conhecimento.",
            "b": "Exige que todas as teorias científicas sejam comprovadas por meio de cálculos aritméticos elementares.",
            "c": "Obriga o autor a citar exatamente trinta obras de autores da Idade Média ocidental.",
            "d": "Defende que a poesia deve substituir todas as formas de pesquisa nas universidades públicas.",
            "e": "Preconiza que o leitor deve concordar cegamente com todas as palavras escritas pelo ensaísta."
        },
        "gabarito": "a",
        "resolucao": "Para Adorno, o ensaio é herético em relação à ortodoxia: ele pensa em liberdade, experimenta hipóteses, rejeita sistemas fechados e busca o atrito vivo com o objeto cultural."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP14",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A estrutura canônica de uma resenha acadêmica publicada em periódicos especializados costuma incluir:",
        "alternativas": {
            "a": "Cabeçalho com referência ABNT da obra, contextualização do autor, síntese crítica das teses centrais e recomendação fundamentada de público.",
            "b": "Uma entrevista exclusiva com o livreiro que vendeu a obra e o comprovante fiscal da compra.",
            "c": "Um poema épico de abertura e um convite para o lançamento de gala do livro impresso.",
            "d": "A lista com o endereço residencial de todos os revisores que trabalharam na editora.",
            "e": "A transcrição da biografia completa de todos os familiares do autor resenhado."
        },
        "gabarito": "a",
        "resolucao": "A resenha acadêmica organiza-se com rigor: referência da obra analisada, introdução/contexto do autor, síntese analítica dos capítulos e parecer crítico com público-alvo recomendado."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "O elemento estrutural que tradicionalmente abre uma Carta Aberta estabelecendo o contato formal com o interlocutor é:",
        "alternativas": {
            "a": "O vocativo formal que nomeia o destinatário principal da manifestação.",
            "b": "A cópia da carteira de trabalho dos signatários da correspondência.",
            "c": "O sumário executivo com indicação de páginas e capítulos do texto.",
            "d": "A lista de preços dos jornais que concordaram em publicar a carta.",
            "e": "O pedido de silêncio para que a leitura oral seja iniciada no plenário."
        },
        "gabarito": "a",
        "resolucao": "A carta aberta inicia-se pelo cabeçalho/local/data e pelo vocativo que interpela o destinatário (ex.: 'Aos Excelentíssimos Membros do Congresso Nacional', 'À Sociedade Brasileira')."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Historicamente, a criação do gênero 'ensaio' no Renascimento moderno europeu é atribuída ao filósofo e escritor:",
        "alternativas": {
            "a": "Michel de Montaigne, com a publicação de seus Ensaios (Essais) no século XVI.",
            "b": "René Descartes, com a divulgação do Discurso do Método no século XVII.",
            "c": "Jean-Jacques Rousseau, com a redação de Do Contrato Social no século XVIII.",
            "d": "Karl Marx, com a escrita do primeiro volume de O Capital no século XIX.",
            "e": "Aristóteles, com a composição de sua Retórica na Grécia clássica antiga."
        },
        "gabarito": "a",
        "resolucao": "Michel de Montaigne é o pai do ensaio moderno: em 1580 publicou os *Essais* ('tentativas', 'experiências'), inaugurando a prosa reflexiva íntima e erudita que perscruta o ser humano."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Ao produzir uma resenha crítica sobre um romance literário contemporâneo, o resenhista deve ter o cuidado de NÃO:",
        "alternativas": {
            "a": "Revelar desfechos cruciais ou surpresas do enredo ('spoilers') que arruínem a experiência estética de futuros leitores.",
            "b": "Comentar sobre o estilo da prosa ou a construção psicológica dos personagens principais.",
            "c": "Mencionar o nome da editora que financiou a publicação e o número total de páginas do livro.",
            "d": "Emitir qualquer comentário sobre o contexto histórico ou social retratado na narrativa.",
            "e": "Usar termos da língua portuguesa para classificar a obra resenhada."
        },
        "gabarito": "a",
        "resolucao": "A boa resenha crítica apresenta a trama até o ponto de envolver o leitor, mas preserva os desfechos para não sabotar o prazer da leitura autônoma."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A 'Carta de Reclamação', variante do gênero epistolar argumentativo, caracteriza-se prioritariamente por:",
        "alternativas": {
            "a": "Denunciar um descumprimento de obrigação, defeito em produto ou falha em serviço perante empresas ou órgãos públicos.",
            "b": "Fazer elogios entusiásticos e declarar votos de felicitações pelo aniversário de uma autoridade.",
            "c": "Apresentar propostas de noivado ou matrimônio formal entre famílias tradicionais da comunidade.",
            "d": "Contar anedotas jocosas vivenciadas pelo remetente durante suas férias no exterior.",
            "e": "Anunciar a venda de produtos artesanais com preços promocionais para vizinhos."
        },
        "gabarito": "a",
        "resolucao": "A carta de reclamação apoia-se em direitos consagrados (como o Código de Defesa do Consumidor), visando à reparação material, troca ou solução de um dano efetivo."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Em relação à voz enunciativa, o ensaio crítico admite o emprego da:",
        "alternativas": {
            "a": "Primeira pessoa do singular ou do plural, expressando o engajamento intelectual e subjetivo do autor na reflexão.",
            "b": "Apenas da terceira pessoa passiva, sendo proibida qualquer manifestação de autoria pessoal.",
            "c": "Segunda pessoa do imperativo com ordens ameaçadoras contra os leitores indecisos.",
            "d": "Voz maquínica de sistemas automatizados sem nenhuma interferência de linguagem humana.",
            "e": "Transposição musical cantada com acompanhamento de instrumentos de percussão."
        },
        "gabarito": "a",
        "resolucao": "O ensaio celebra o ponto de vista do autor: a 1ª pessoa ('observo', 'pensamos') é marca clássica da honestidade de quem experimenta hipóteses sem fingir neutralidade asséptica."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP14",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "O público-alvo preferencial de uma resenha acadêmica publicada em revista científica especializada é composto por:",
        "alternativas": {
            "a": "Estudantes universitários, pesquisadores, professores e profissionais da área temática correlata.",
            "b": "Crianças em fase de alfabetização escolar que buscam historietas ilustradas com animais.",
            "c": "Consumidores que procuram ofertas de supermercado em encartes promocionais de fim de semana.",
            "d": "Turistas estrangeiros que precisam de mapas de linhas de metrô urbano para passeio.",
            "e": "Torcedores fanáticos de clubes esportivos à procura de notícias de transferências de atletas."
        },
        "gabarito": "a",
        "resolucao": "A resenha acadêmica serve à comunidade científica e universitária: guia a leitura de pares, atualiza pesquisadores sobre novas obras e debate a fronteira do conhecimento."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Uma Carta Aberta costuma ser assinada por:",
        "alternativas": {
            "a": "Uma coletividade, associação de classe, movimento social ou grupo representativo de cidadãos.",
            "b": "Apenas um indivíduo anônimo que se recusa a assumir a autoria do documento por medo de represálias.",
            "c": "Personagens de contos de fadas para conferir tom lúdico e poético ao texto da carta.",
            "d": "Empresas multinacionais que desejam vender ações na bolsa de valores da cidade.",
            "e": "Um algoritmo de computador programado para redigir textos em línguas mortas."
        },
        "gabarito": "a",
        "resolucao": "A carta aberta ganha força moral na assinatura coletiva (ex.: 'Professores da Rede Estadual', 'Associação de Moradores', 'Estudantes da Universidade')."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "No pensamento social brasileiro, grandes obras fundadoras da reflexão nacional foram compostas no gênero ensaio. Um exemplo clássico desse ensaísmo histórico é:",
        "alternativas": {
            "a": "Raízes do Brasil, de Sérgio Buarque de Holanda, publicado em 1936.",
            "b": "O Código de Trânsito Brasileiro, aprovado pelo Congresso em 1997.",
            "c": "A tabela periódica dos elementos químicos traduzida pela Academia de Ciências.",
            "d": "O manual de instalação de antenas parabólicas nas áreas rurais do país.",
            "e": "A lista telefônica dos assinantes da cidade de Salvador do ano de 1950."
        },
        "gabarito": "a",
        "resolucao": "*Raízes do Brasil* (1936) é um dos maiores ensaios formadores da identidade brasileira, cunhando conceitos seminais como o do 'homem cordial' em prosa densa e elegante."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A 'resenha temática' (ou estado da arte) diferencia-se da resenha de obra única por:",
        "alternativas": {
            "a": "Comparar e confrontar duas ou mais obras que debatem o mesmo objeto de estudo ou problema teórico.",
            "b": "Discutir receitas culinárias tradicionais preparadas por chefes de cozinha renomados.",
            "c": "Ser escrita inteiramente em forma de soneto com versos decassílabos emparelhados.",
            "d": "Recusar o uso de bibliografia ou citações de outros pesquisadores da área acadêmica.",
            "e": "Ser publicada exclusivamente em emissoras de rádio de alcance municipal."
        },
        "gabarito": "a",
        "resolucao": "A resenha temática faz um balanço comparativo: examina múltiplos livros ou artigos sobre um tema (ex.: três obras sobre IA na educação), confrontando suas abordagens."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Na Carta Aberta, a despedida (ou fecho cortês) deve guardar coerência com o registro formal. Um exemplo adequado de fecho é:",
        "alternativas": {
            "a": "'Respeitosamente,' ou 'Atenciosamente, aguardando providências céleres,'.",
            "b": "'Valeu, mano, até a próxima oportunidade de conversa informal,'.",
            "c": "'Beijos carinhosos de quem te ama do fundo do coração,'.",
            "d": "'Com profundo desgosto e desprezo por todas as vossas atitudes,'.",
            "e": "'Fui, nos vemos semana que vem se o tempo permitir o passeio,'."
        },
        "gabarito": "a",
        "resolucao": "Como documento público de reivindicação cívica, o fecho da carta aberta deve manter a dignidade institucional e o respeito formal ('Respeitosamente', 'Atenciosamente')."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Um erro grave na redação de uma resenha crítica em exames vestibulares é:",
        "alternativas": {
            "a": "Limitar-se a copiar trechos do texto sem apresentar nenhuma análise ou comentário valorativo próprio.",
            "b": "Indicar com exatidão o título da obra e o nome do autor que a publicou.",
            "c": "Apontar pontos fortes e fragilidades da argumentação da obra analisada.",
            "d": "Relacionar a obra a outros debates culturais contemporâneos da sociedade.",
            "e": "Utilizar a norma-padrão da Língua Portuguesa em todos os parágrafos do texto."
        },
        "gabarito": "a",
        "resolucao": "A cópia passiva ou o resumo sem julgamento descaracteriza a resenha crítica, reduzindo a nota do candidato por não cumprir a função opinativa do gênero."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Em relação à presença de 'conclusões definitivas e irrefutáveis', o gênero ensaio crítico caracteriza-se por:",
        "alternativas": {
            "a": "Evitar o dogmatismo de verdades fechadas, preferindo deixar reflexões e problemas em aberto para continuidade do debate.",
            "b": "Exigir que todas as afirmações sejam acompanhadas de juramento em cartório civil.",
            "c": "Obrigar o autor a encontrar uma solução matemática simples para o sofrimento humano.",
            "d": "Terminar sempre com a ordem imperativa de destruição de todas as bibliotecas do mundo.",
            "e": "Proibir que outros pesquisadores possam discordar de qualquer frase escrita no ensaio."
        },
        "gabarito": "a",
        "resolucao": "A natureza do ensaio é anti-dogmática: o ensaísta não busca 'fechar a questão' para sempre, mas desvelar ângulos inexplorados e propor hipóteses férteis para a reflexão."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Em uma Carta Aberta assinada por médicos contra o corte de verbas na saúde, a argumentação atinge máxima credibilidade quando:",
        "alternativas": {
            "a": "Apoia-se em dados empíricos de atendimentos, índices de morbidade e preceitos constitucionais do direito à vida.",
            "b": "Ameaça os parlamentares com agressões físicas caso as verbas não sejam imediatamente liberadas.",
            "c": "Utiliza termos de gíria médica incompreensíveis para demonstrar erudição inacessível.",
            "d": "Ignora o sofrimento dos pacientes para focar unicamente nos salários particulares dos profissionais.",
            "e": "Exige que o Ministério da Saúde seja transferido para outro continente."
        },
        "gabarito": "a",
        "resolucao": "A força da carta aberta reside na solidez das evidências factuais (dados de atendimento, mortalidade) aliadas ao respaldo legal e ético (CF/88, art. 196: saúde como direito de todos)."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A 'isenção crítica' exigida do resenhista acadêmico significa que ele deve:",
        "alternativas": {
            "a": "Avaliar a obra com equilíbrio e justiça analítica, fundamentando tanto elogios quanto reparos em evidências do texto.",
            "b": "Odiar categoricamente todos os livros lançados por editoras comerciais privadas.",
            "c": "Elogiar entusiasticamente todas as obras escritas por amigos pessoais ou orientadores.",
            "d": "Recusar-se a ler o livro antes de escrever os comentários no periódico.",
            "e": "Cobrar quantias em dinheiro dos autores para emitir pareceres inteiramente favoráveis."
        },
        "gabarito": "a",
        "resolucao": "Isenção crítica é honestidade intelectual: reconhecer méritos sem bajulação e apontar lacunas sem perseguição pessoal, sempre demonstrando com passagens da obra."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Qual dos seguintes gêneros textuais NÃO pertence prioritariamente à esfera da argumentação cívica ou acadêmica?",
        "alternativas": {
            "a": "Receita de sobremesa de confeitaria com instruções passo a passo de preparo.",
            "b": "Ensaio crítico sobre os dilemas da ética na inteligência artificial moderna.",
            "c": "Resenha acadêmica analisando um tratado contemporâneo de sociologia política.",
            "d": "Carta aberta de povos indígenas em defesa da demarcação de suas terras.",
            "e": "Carta de reclamação contra cobrança indevida de faturas de telefonia celular."
        },
        "gabarito": "a",
        "resolucao": "A receita de sobremesa pertence à tipologia injuntiva/instrucional na esfera doméstica/culinária, enquanto todos os demais pertencem à tipologia argumentativa acadêmica ou cidadã."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Análise de Aplicação e Mecanismos
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Considere o seguinte fragmento de texto:\n'Refletir sobre a melancolia brasileira exige desconfiar dos clichés que pintam este país como o eterno paraíso do carnaval e da leveza despretensiosa. Sob a superfície radiante das praias e do samba, corre um rio subterrâneo de desencanto e violência que as nossas melhores páginas literárias jamais hesitaram em registrar. Montaigne dizia que cada homem traz em si a forma inteira da condição humana; no Brasil, essa condição assume as cores trágicas de promessas civilizatórias repetidamente adiadas.'\nEm relação aos gêneros discursivos, esse trecho é exemplar do:",
        "alternativas": {
            "a": "Ensaio crítico, marcado pela reflexão cultural densa, liberdade estilística, diálogo com a filosofia (Montaigne) e tom especulativo profundo.",
            "b": "Edital público de concurso para preenchimento de vagas de servidores municipais.",
            "c": "Resumo descritivo neutro de um livro didático de história do ensino fundamental.",
            "d": "Manual de instruções para instalação de sistemas de ar condicionado residencial.",
            "e": "Relatório contábil anual de fechamento de balanço financeiro de uma instituição bancária."
        },
        "gabarito": "a",
        "resolucao": "O trecho exibe o DNA clássico do ensaio: prosa elegante, metáforas profundas ('rio subterrâneo de desencanto'), diálogo erudito com Montaigne e reflexão sobre a alma coletiva."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Leia o parágrafo extraído de uma resenha de um livro acadêmico de economia:\n'Se a obra de Ferreira brilha pela clareza didática na reconstrução dos ciclos do café no Brasil Império, perde fôlego ao tratar da transição para a indústria moderna. Ao apoiar-se em dados tributários defasados da década de 1970 e negligenciar pesquisas historiográficas recentes sobre o trabalho livre nas ferrovias, o autor chega a conclusões simplificadas que fragilizam o terceiro capítulo. Não obstante esse deslize analítico, o livro mantém-se como leitura obrigatória para iniciantes em história econômica.'\nA estrutura desse fragmento comprova a presença de:",
        "alternativas": {
            "a": "Juízo de valor qualificado e dialético, apontando mérito (clareza didática), fragilidade teórica (dados defasados) e recomendação justificada.",
            "b": "Elogio acrítico e bajulador que busca apenas agradar ao autor homenageado pelo resenhista.",
            "c": "Ataque difamatório e desonesto que viola o código de conduta dos periódicos acadêmicos.",
            "d": "Resumo passivo de capítulos sem qualquer manifestação de pensamento crítico do avaliador.",
            "e": "Desvio gramatical insanável por emprego indevido de orações subordinadas concessivas."
        },
        "gabarito": "a",
        "resolucao": "Esse é o coração da resenha acadêmica de excelência: balanço dialético equilibrado entre forças e fraquezas com fundamentação metodológica precisa."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Analise o fragmento de uma Carta Aberta:\n'São Paulo, 15 de maio de 2026.\nÀ Secretaria Estadual de Educação e à Sociedade Paulista,\nNós, professores da rede pública estadual, reunidos em assembleia extraordinária, vimos por meio deste documento manifestar profunda indignação e extrema preocupação com a decisão unilateral de fechar turmas de ensino noturno em mais de duzentas escolas da periferia. Essa medida alija milhares de jovens trabalhadores do direito sagrado ao estudo e viola frontalmente o Artigo 205 da Constituição Federal.'\nA funcionalidade do segundo período da carta reside em:",
        "alternativas": {
            "a": "Identificar a coletividade enunciadora, declarar o objeto central do protesto e fundamentar a reivindicação no texto da Constituição.",
            "b": "Anunciar a realização de uma festa de confraternização entre professores e alunos no final do ano letivo.",
            "c": "Pedir desculpas à Secretaria pelas más condições de limpeza dos prédios escolares estaduais.",
            "d": "Propor o cancelamento de todas as aulas de ciências humanas para substituição por aulas de educação física.",
            "e": "Exigir que todos os estudantes sejam aprovados sem necessidade de realização de provas bimestrais."
        },
        "gabarito": "a",
        "resolucao": "O parágrafo cumpre as funções nucleares da Carta Aberta: delimita os signatários legítimos ('Nós, professores...'), denuncia a agressão institucional (fechamento de turmas) e ancora a luta na Constituição."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Em uma resenha de um livro de sociologia, o resenhista afirma:\n'O conceito de precariado mobilizado pelo autor é trabalhado com extrema acuidade conceitual; contudo, a ausência de estudos empíricos sobre a realidade latino-americana deixa em aberto se a tese se sustenta para além do capitalismo europeu.'\nO operador argumentativo 'contudo' introduz na resenha:",
        "alternativas": {
            "a": "A delimitação crítica de uma lacuna metodológica da obra analisada, matizando o elogio inicial.",
            "b": "Uma concordância absoluta e cega com todos os postulados sociológicos do pensador citado.",
            "c": "A anulação de todas as referências bibliográficas registradas no rodapé da página acadêmica.",
            "d": "A acusação de plágio intelectual contra os pesquisadores da Universidade de Oxford.",
            "e": "A recomendação de que o livro seja imediatamente recolhido e destruído pelas autoridades."
        },
        "gabarito": "a",
        "resolucao": "A adversativa 'contudo' introduz a reserva crítica necessária: o autor da resenha reconhece a virtude do conceito, mas aponta com sobriedade a lacuna geográfica e empírica da pesquisa."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A respeito da diferença entre 'Ensaio Crítico' e 'Artigo Científico Experimental', assinale a opção correta:",
        "alternativas": {
            "a": "O artigo experimental adota metodologia rígida com descrição de experimentos laboratoriais e dados empíricos estritos, enquanto o ensaio privilegia a especulação teórica, a interpretação qualitativa e a fluidez autoral.",
            "b": "O ensaio crítico é sempre inventado sem nenhuma ligação com a realidade, ao passo que o artigo é um poema épico.",
            "c": "O artigo científico não pode conter palavras com mais de três sílabas segundo as convenções internacionais.",
            "d": "O ensaio é lido apenas por crianças em escolas primárias, enquanto o artigo é material de leitura exclusiva de idosos.",
            "e": "Ambos os gêneros são exatamente iguais em estrutura, extensão, normas de citação e objetivos comunicativos."
        },
        "gabarito": "a",
        "resolucao": "O artigo experimental segue a estrutura IMRAD (Introdução, Métodos, Resultados e Discussão) com base em testes laboratoriais; o ensaio é reflexivo, teórico, dissertativo e estilisticamente livre."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Considere a situação em que um candidato precisa escrever uma CARTA DE RECLAMAÇÃO para uma empresa de fornecimento de energia elétrica após dias sucessivos de apagão em seu bairro. Qual estratégia discursiva atende com maior eficácia ao gênero?",
        "alternativas": {
            "a": "Relatar com precisão as datas e horários da interrupção, comprovar os prejuízos materiais sofridos, citar os protocolos de atendimento sem resposta e fundamentar o pedido de ressarcimento no Código de Defesa do Consumidor.",
            "b": "Enviar uma mensagem em verso com xingamentos e palavras chulas aos funcionários da central de atendimento telefônico.",
            "c": "Escrever um ensaio lírico sobre a beleza da escuridão e das velas aromáticas durante as noites de tempestade.",
            "d": "Pedir desculpas aos diretores da concessionária por ter utilizado aparelhos eletrodomésticos em horário de pico.",
            "e": "Exigir a doação gratuita de geradores a diesel para todos os moradores do estado federativo."
        },
        "gabarito": "a",
        "resolucao": "A eficácia da carta de reclamação apoia-se no rigor probatório: datas, protocolos, prejuízos materiais documentados e respaldo no CDC (Lei 8.078/90) garantem consistência jurídica e argumentativa."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Na redação de uma resenha acadêmica, a expressão 'A autora constrói seu argumento a partir da premissa de que...' desempenha no texto a função de:",
        "alternativas": {
            "a": "Operador metadiscursivo de apresentação e reconstrução lógica da tese da obra resenhada.",
            "b": "Crítica ferrenha que desqualifica a integridade intelectual da pesquisadora citada.",
            "c": "Citação literal com obrigação de indicação do número da página em algarismos romanos.",
            "d": "Confissão de dúvida do resenhista por não ter compreendido o vocabulário da obra.",
            "e": "Desvio de sintaxe decorrente do uso inadequado de preposição regida pelo verbo construir."
        },
        "gabarito": "a",
        "resolucao": "Expressões metadiscursivas ('O autor sustenta que...', 'A obra parte da premissa de que...') são ferramentas fundamentais do resenhista para reconstruir com clareza a arquitetura lógica do livro."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A obra Os Sertões (1902), de Euclides da Cunha, é frequentemente estudada como o ápice do ensaísmo científico-literário brasileiro porque:",
        "alternativas": {
            "a": "Cruza a investigação determinista e geográfica da época com a narrativa trágica e indignada da destruição do arraial de Canudos.",
            "b": "Constitui um romance de ficção policial ambientado nas ruas calçadas do centro do Rio de Janeiro.",
            "c": "Apresenta apenas tabelas de coordenadas astronômicas sem nenhum texto em prosa dissertativa.",
            "d": "Foi redigida inteiramente em verso por um poeta parnasiano que nunca esteve no sertão baiano.",
            "e": "Trata-se de uma carta pessoal enviada por Euclides da Cunha aos seus familiares durante as férias."
        },
        "gabarito": "a",
        "resolucao": "*Os Sertões* divide-se em 'A Terra', 'O Homem' e 'A Luta': ensaio monumental que funde ciência, sociologia, denúncia política contra a barbárie estatal e alta voltagem literária."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Considere o seguinte trecho de encerramento de uma Carta Aberta de comunidades ribeirinhas:\n'Diante do exposto, exigimos a suspensão imediata das licenças ambientais da mineradora até que sejam realizadas consultas prévias, livres e informadas, conforme determina a Convenção 169 da Organização Internacional do Trabalho. A floresta não se calará, e nossa voz ecoará enquanto houver rio correndo.'\nA força persuasiva desse encerramento resulta de:",
        "alternativas": {
            "a": "Articular a exigência concreta lastreada em tratado internacional de direitos originários com uma afirmação poética e identitária de resistência coletiva.",
            "b": "Oferecer quantias monetárias aos juízes para acelerar a emissão de liminares possessórias.",
            "c": "Renunciar publicamente à cidadania brasileira e solicitar refúgio em embaixadas estrangeiras.",
            "d": "Fazer ameaças de incêndio aos prédios públicos da capital do estado federativo.",
            "e": "Despedir-se em tom conformista aceitando a destruição total dos ecossistemas ribeirinhos."
        },
        "gabarito": "a",
        "resolucao": "O fecho alia a firmeza jurídica (Convenção 169 da OIT) à dignidade existencial e política da comunidade ('A floresta não se calará...'), conferindo densidade ética à reivindicação."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A respeito do público recomendado ao final de uma resenha acadêmica, a expressão: 'A leitura é indispensável não apenas para pós-graduandos em sociologia, mas para qualquer leitor interessado nas transformações do mundo do trabalho contemporâneo' cumpre o papel de:",
        "alternativas": {
            "a": "Delimitar o público-alvo e atestar a relevância formativa e social da obra para a comunidade acadêmica e para a cidadania informada.",
            "b": "Obrigar todos os cidadãos brasileiros a adquirir um exemplar sob pena de processo judicial.",
            "c": "Proibir que alunos de graduação comprem a obra antes de concluírem seus cursos superiores.",
            "d": "Fazer propaganda comercial patrocinada pela editora com indicação de cupom promocional.",
            "e": "Declarar que o livro deve ser adotado como leitura obrigatória nas creches municipais."
        },
        "gabarito": "a",
        "resolucao": "Indicar o alcance da obra e sugerir públicos (especialistas ou público leigo qualificado) é uma das marcas registradas da seção final da resenha acadêmica."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "O sociólogo brasileiro Gilberto Freyre, ao publicar Casa-Grande & Senzala em 1933, provocou uma revolução no ensaísmo nacional porque:",
        "alternativas": {
            "a": "Rompeu com o racismo científico do século XIX e valorizou a mestiçagem e a contribuição cultural dos africanos e indígenas na formação do Brasil.",
            "b": "Defendeu a adoção imediata da língua francesa como idioma oficial de todas as repartições do país.",
            "c": "Escreveu um tratado militar sobre a defesa da costa atlântica contra ataques de piratas ingleses.",
            "d": "Propôs a extinção de todas as manifestações musicais e folclóricas populares da região nordeste.",
            "e": "Recusou o formato de livro e publicou suas ideias unicamente em panfletos distribuídos em feiras."
        },
        "gabarito": "a",
        "resolucao": "*Casa-Grande & Senzala* demoliu a tese determinista de que a miscigenação condenava o Brasil ao atraso, reabilitando a cultura africana e indígena como matrizes vitais da identidade nacional."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Em vestibulares que cobram a redação de uma CARTA ABERTA, qual é a penalidade atribuída caso o participante esqueça de incluir o destinatário ou o vocativo inicial?",
        "alternativas": {
            "a": "Perda severa de pontos na competência de adequação ao gênero textual, pois a interpelação explícita ao destinatário é elemento constitutivo da forma epistolar.",
            "b": "Atribuição de nota máxima por inovação na composição de cartas contemporâneas desconstruídas.",
            "c": "Nenhuma penalidade, visto que o vocativo é elemento puramente facultativo na gramática normativa.",
            "d": "Bonificação compensatória na nota de ortografia pela economia de palavras conseguida no início.",
            "e": "Encaminhamento automático do texto para publicação em periódicos de linguística aplicada."
        },
        "gabarito": "a",
        "resolucao": "Em qualquer gênero epistolar (carta pessoal, aberta ou de leitor), a marcação do destinatário via vocativo é elemento composicional obrigatório; sua omissão acarreta penalidade grave no critério de gênero."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Leia a afirmação: 'O ensaio é o gênero da desconfiança criativa: desconfia tanto do senso comum quanto da arrogância dogmática das ciências exatas.' Essa asserção traduz a atitude do ensaísta como:",
        "alternativas": {
            "a": "Um pensador crítico e independente que problematiza certezas cômodas sem se render a fórmulas pré-fabricadas de explicação do mundo.",
            "b": "Um inimigo público de todos os cientistas e professores de biologia do planeta Terra.",
            "c": "Um indivíduo desequilibrado que recusa qualquer diálogo pacífico com outros seres humanos.",
            "d": "Um escritor de fábulas infantis que utiliza animais falantes para divertir crianças em creches.",
            "e": "Um funcionário burocrático que apenas carimba certidões e formulários em repartições fiscais."
        },
        "gabarito": "a",
        "resolucao": "O ensaio desafia o dogmatismo: ele investiga as contradições, recusa respostas fáceis e estimula a dúvida metodológica como motor da inteligência crítica."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A respeito do uso de citações diretas no corpo de uma resenha crítica acadêmica, a melhor prática metodológica recomenda:",
        "alternativas": {
            "a": "Usar citações breves e precisas de passagens capitais do livro resenhado para ilustrar e justificar os elogios ou as restrições apontadas pelo resenhista.",
            "b": "Copiar páginas inteiras do livro resenhado para poupar o esforço de ter que redigir comentários autorais.",
            "c": "Proibir expressamente qualquer citação literal sob pena de processo de plágio pelo autor do livro.",
            "d": "Inventar trechos ficcionais e colocá-los entre aspas atribuindo falsamente ao autor resenhado.",
            "e": "Traduzir todas as citações em língua portuguesa para a língua russa clássica sem notas explicativas."
        },
        "gabarito": "a",
        "resolucao": "Citações literais curtas servem como evidência empírica: provam ao leitor da resenha que o elogio ou a crítica do resenhista está apoiada nas próprias palavras do autor analisado."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Em uma Carta de Reclamação, a inclusão do histórico cronológico de tentativas anteriores de solução pacífica (números de protocolos, datas de chamados e nomes de atendentes) serve para:",
        "alternativas": {
            "a": "Comprovar a boa-fé do reclamante e evidenciar a inércia, descaso ou falha reiterada da empresa na prestação do serviço.",
            "b": "Humilhar publicamente os funcionários de nível operacional da empresa prestadora de serviços.",
            "c": "Aumentar o valor em reais das indenizações por danos morais sem necessidade de perícia judicial.",
            "d": "Transformar a carta em uma narrativa ficcional de mistério e suspense psicológico policial.",
            "e": "Substituir a necessidade de apresentar os documentos pessoais do consumidor lesado."
        },
        "gabarito": "a",
        "resolucao": "O histórico de protocolos prova a paciência e a boa-fé do consumidor (que buscou as vias amigáveis), desnudando a omissão da fornecedora e servindo como prova documental incontestável."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A obra 'O Labirinto da Solidão' (1950), do poeta e ensaísta mexicano Octavio Paz, é um marco do ensaísmo latino-americano por perscrutar a identidade de seu povo através:",
        "alternativas": {
            "a": "Da análise poética e psicanalítica de mitos, festas religiosas, máscaras sociais e feridas históricas da colonização.",
            "b": "De um manual instrucional sobre técnicas agrícolas de cultivo de milho e feijão na Mesoamérica.",
            "c": "De uma lista exaustiva de todas as leis tributárias vigentes no México durante o século XIX.",
            "d": "De transcrições de boletins meteorológicos sobre a formação de furacões no Golfo do México.",
            "e": "De um relatório financeiro de exportações de minério de prata para a coroa espanhola imperial."
        },
        "gabarito": "a",
        "resolucao": "Octavio Paz investiga a alma mexicana: máscaras, mitos de submissão e festa da morte, demonstrando como o ensaio é o veículo por excelência da autocompreensão cultural de um povo."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Considere o seguinte título de resenha: 'Luzes e Sombras na Nova História do Brasil Império'. Esse título é eficaz porque:",
        "alternativas": {
            "a": "Sintetiza poeticamente o caráter dialético da resenha, anunciando ao leitor que a análise contemplará tanto acertos ('luzes') quanto insuficiências ('sombras') da obra.",
            "b": "Informa a quantidade de lâmpadas elétricas instaladas nos palácios da família imperial brasileira.",
            "c": "Comprova que o autor do livro resenhado possui problemas de visão em ambientes ensolarados.",
            "d": "Faz propaganda comercial de serviços de iluminação cênica para peças de teatro histórico.",
            "e": "Transgride as regras do padrão culto por utilizar metáforas de claridade e escuridão."
        },
        "gabarito": "a",
        "resolucao": "O título metafórico 'Luzes e Sombras' é clássico do jornalismo cultural: antecipa com elegância o equilíbrio do parecer, prometendo celebrar méritos e apontar limites com justiça analítica."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A respeito do tom emocional em uma CARTA ABERTA, a diretriz de maior eficácia persuasiva recomenda:",
        "alternativas": {
            "a": "Manter a firmeza indignada e a contundência cívica sem descambar para a ofensa pessoal vulgar ou o descontrole desrespeitoso.",
            "b": "Escrever com total frieza matemática como se o problema debatido não tivesse qualquer importância humana.",
            "c": "Usar ameaças violentas para intimidar os governantes e forçar a assinatura de decretos públicos.",
            "d": "Pedir desculpas reiteradas por estar incomodando as autoridades com assuntos de interesse comunitário.",
            "e": "Substituir os argumentos por desenhos infantis e versos jocosos rimados de deboche."
        },
        "gabarito": "a",
        "resolucao": "A indignação cívica na carta aberta deve ser firme, enérgica e fundamentada. A violência verbal degrada o ethos do coletivo signatário e aliena a opinião pública."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Na sociologia da ciência (conceito estudado por Robert K. Merton e Pierre Bourdieu), a publicação de resenhas críticas em revistas acadêmicas funciona como:",
        "alternativas": {
            "a": "Mecanismo fundamental de regulação, avaliação por pares (peer review) e consagração intelectual no campo científico.",
            "b": "Atividade meramente comercial voltada ao aumento dos lucros dos livreiros de grandes capitais.",
            "c": "Passatempo lúdico para professores aposentados que não têm mais pesquisas ativas para conduzir.",
            "d": "Instrumento governamental de censura prévia destinado a prender pensadores divergentes.",
            "e": "Procedimento contábil obrigatório para prestação de contas de verbas de alimentação escolar."
        },
        "gabarito": "a",
        "resolucao": "No campo acadêmico (Bourdieu), a resenha consagra ou critica: ela valida descobertas, filtra o rigor dos métodos e estabelece quais obras tornam-se cânone ou referência na disciplina."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Ao comparar o Ensaio Crítico, a Resenha Acadêmica e a Carta Aberta, constata-se que o traço unificador que os congrega como gêneros da esfera argumentativa é:",
        "alternativas": {
            "a": "O compromisso com a defesa fundamentada de um ponto de vista com vistas à persuasão e à intervenção na esfera pública ou cultural.",
            "b": "A obrigatoriedade de apresentarem versos rimados de dez sílabas métricas em todos os parágrafos.",
            "c": "A exigência legal de aprovação prévia por um tabelião de notas antes de qualquer circulação.",
            "d": "A proibição expressa de utilização de substantivos abstratos e de pronomes pessoais do caso reto.",
            "e": "A necessidade de serem impressos exclusivamente em folhas de papel celofane colorido."
        },
        "gabarito": "a",
        "resolucao": "Todos são gêneros argumentativos por excelência: cada um com sua esfera e público, todos mobilizam razões, evidências e retórica para transformar o pensamento ou a realidade da sociedade."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em 2 Etapas Obrigatórias
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Analise com atenção este parágrafo de ensaio sobre a cultura do consumo contemporânea:\n'Na sociedade do hiperconsumo, a mercadoria não é apenas comprada: ela é idolatrada como promessa de salvação biográfica. O indivíduo compra para preencher o vazio deixado pela desagregação dos vínculos comunitários, transformando o ato de consumo em uma liturgia secular de reafirmação de si. Contudo, essa saciedade é estruturalmente passageira: como água vertida em cesto de vime, a euforia da posse esvai-se no instante exato da aquisição, exigindo novos ciclos de compulsão que sustentam a engrenagem econômica à custa do esgotamento planetário e da solidão psíquica.'\nAvalie a densidade reflexiva e os recursos de estilo que caracterizam esse trecho como ensaístico.",
        "alternativas": {
            "a": "O texto alia interpretação sociológica profunda a recursos literários expressivos (metáforas do 'vazio biográfico' e da 'água em cesto de vime'), problematizando a dimensão existencial do consumo sem cair na rigidez de fórmulas acadêmicas burocráticas.",
            "b": "O fragmento é uma notícia factual neutra sobre a abertura de novos centros comerciais em cidades do interior do país.",
            "c": "O trecho configura relatório contábil de fechamento fiscal com auditoria externa de notas fiscais de venda.",
            "d": "O parágrafo apresenta falha estrutural gravíssima por não apresentar proposta de intervenção social com cinco elementos detalhados segundo a grade do ENEM.",
            "e": "Houve plágio evidente do manual do consumidor do Procon sem autorização da diretoria executiva."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a composição estilística do ensaio: o autor utiliza linguagem analítica rica com metáforas filosóficas poderosas ('liturgia secular', 'água em cesto de vime'), fundindo a crítica econômica à angústia existencial.\n- **Etapa 2:** Confirmar a filiação ao gênero: essa liberdade metafórica com densidade conceitual é a marca da prosa ensaística de Adorno e Montaigne, que recusa a aridez dos relatórios e toca o nervo sensível da condição humana."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Em uma resenha crítica sobre uma coletânea de contos de uma jovem escritora, o resenhista publica:\n'Embora a autora demonstre talento invulgar na criação de diálogos ágeis e verossímeis que capturam a fala urbana com frescor, a compilação ressente-se de uma monotonia temática evidente: quase todos os contos orbitam as mesmíssimas crises afetivas de jovens de classe média em apartamentos da zona sul, ignorando as fraturas sociais mais amplas da metrópole. Se a forma seduz, a estreiteza do horizonte sociológico cobra seu preço.'\nQual a função pedagógica e estética dessa avaliação na formação de leitores e da própria autora?",
        "alternativas": {
            "a": "Exercer a crítica literária responsável, reconhecendo o virtuosismo técnico da autora na linguagem oralizada, ao mesmo tempo em que aponta com rigor os limites do alcance sociológico e da diversidade temática da obra.",
            "b": "Destruir a carreira da jovem escritora por motivos de inveja pessoal e preconceito de gênero no meio editorial.",
            "c": "Comprovar que o resenhista desconhece as normas gramaticais de regência dos verbos transitivos indiretos.",
            "d": "Exigir que a autora seja multada pela associação de escritores por retratar moradores da zona sul da capital.",
            "e": "Impedir que qualquer exemplar do livro possa ser emprestado em bibliotecas públicas municipais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o papel da crítica literária culta: ela não existe para bajular nem para destruir, mas para discernir ('krinein', julgar com discernimento) as camadas estéticas da obra.\n- **Etapa 2:** Analisar a dialética da crítica: o resenhista elogia o domínio do diálogo (mérito formal inconteste), mas adverte para a bolha social claustrofóbica dos personagens (limite temático), estimulando a maturidade futura da escritora."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Considere o seguinte trecho de uma Carta Aberta assinada por uma associação de moradores contra a instalação de um aterro sanitário em manancial:\n'Excelentíssimo Senhor Governador,\nNão se trata aqui de uma birra provinciana ou de recusa egoísta em colaborar com a gestão de resíduos da região metropolitana. Trata-se, isto sim, de preservar o lençol freático que abastece três hospitais públicos e mais de cinquenta mil residências de trabalhadores humildes. Sacrificar a água limpa de nossos filhos em nome do lucro imediato de empreiteiras consorciadas é um crime contra o futuro que esta comunidade não aceitará passivamente.'\nA eficácia retórica da argumentação apoia-se em:",
        "alternativas": {
            "a": "Desconstruir previamente a acusação de egoísmo local ('Não se trata de birra provinciana...') para assentar a causa na defesa de bens coletivos sagrados (saúde pública e água potável), confrontando o interesse público com o lucro privado predatório.",
            "b": "Fazer chantagem eleitoral explícita exigindo a nomeação dos líderes comunitários para cargos de confiança no palácio do governo.",
            "c": "Utilizar vocabulário chulo e grosseiro para demonstrar a valentia física dos membros da associação de moradores.",
            "d": "Confundir deliberadamente os conceitos de lençol freático e de reservatório de águas pluviais subterrâneas.",
            "e": "Despedir-se em tom amistoso convidando o governador para um churrasco de comemoração da obra do aterro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o movimento de antecipação e refutação: os moradores desarmam a crítica de serem 'nimby' ('not in my backyard', egoístas locais) logo na primeira frase.\n- **Etapa 2:** Avaliar a polarização ética: o texto reposiciona a disputa nos termos do bem comum mais elementar (água para hospitais e famílias vs lucro privado de consórcio), conferindo legitimidade moral esmagadora à reivindicação."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Theodor W. Adorno, ao criticar o método cartesiano no ensaio, afirma que 'o ensaio não obedece às regras do jogo da ciência organizada'. No contexto do debate acadêmico contemporâneo, essa postura significa que o ensaísta:",
        "alternativas": {
            "a": "Privilegia a imanência da reflexão, a interpretação crítica e a liberdade de conexões multidisciplinares sobre a obsessão mecânica por métodos formais e quantitativos.",
            "b": "Defende que a ciência moderna deve ser extinta e substituída por adivinhações astrológicas e leitura de cartas.",
            "c": "Proíbe que pesquisadores façam leituras de obras escritas por filósofos da tradição europeia ocidental.",
            "d": "Afirma que o ensaio só pode ser redigido por pessoas que não tenham concluído a educação básica formal.",
            "e": "Exige que todos os ensaios contenham obrigatoriamente dez erros gramaticais deliberados para demonstrar rebeldia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Resgatar a crítica adorniana ao positivismo: Adorno critica a ilusão de que só a quantificação estatística e as deduções lineares produzem verdade.\n- **Etapa 2:** Definir a dignidade do ensaio: o ensaio pensa 'como quem tateia no escuro da experiência', unindo arte, filosofia e história para capturar a verdade viva do objeto cultural que os métodos rígidos deixam escapar."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP14",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Leia o excerto de uma resenha sobre uma obra clássica de história social:\n'A tese de Thompson em A Formação da Classe Operária Inglesa opera uma verdadeira revolução historiográfica ao retirar os trabalhadores do papel passivo de meras vítimas das engrenagens fabris e apresentá-los como sujeitos ativos de sua própria história cultural e política. Thompson resgata a agência dos artesãos, tecelões e operários, mostrando que a consciência de classe não caiu pronta do céu econômico, mas foi forjada no calor das lutas comunitárias, dos panfletos clandestinos e das canções populares.'\nSob o ponto de vista da reconstrução teórica na resenha, o trecho destaca-se por:",
        "alternativas": {
            "a": "Sintetizar com precisão magistral o conceito de 'agência histórica' e a ruptura teórica e metodológica operada pelo autor em relação ao determinismo econômico vulgar.",
            "b": "Copiar integralmente parágrafos de um livro de receitas de operários têxteis da cidade de Manchester.",
            "c": "Cometer crime de calúnia contra os empresários industriais britânicos do final do século XVIII.",
            "d": "Demonstrar incapacidade de análise conceitual ao recorrer a metáforas sobre panfletos e canções populares.",
            "e": "Recomendar que a obra seja banida de todas as faculdades de história e economia do país."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a precisão da síntese conceitual: o resenhista capta a essência da virada historiográfica thompsoniana — a classe como processo e relação social, e não como coisa ou dado estatístico abstrato.\n- **Etapa 2:** Confirmar a qualidade da resenha: traduzir a tese central com vocabulário exato ('agência histórica', 'forjada no calor das lutas') cumpre o papel nobre de iluminar o coração da obra para os pares acadêmicos."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Considere o seguinte dilema na redação de uma CARTA ABERTA para vestibular:\nO comando da prova pede: 'Escreva uma Carta Aberta assinada por uma associação de ciclistas urbanos endereçada ao Prefeito Municipal, reivindicando a ampliação de ciclovias e a redução de velocidades nas vias arteriais.'\nQual dos seguintes procedimentos causará a maior perda de pontos na avaliação do gênero?",
        "alternativas": {
            "a": "Redigir o texto em formato de bilhete pessoal informal endereçado a um amigo de escola chamado Pedro, combinando um passeio de bicicleta no parque no domingo.",
            "b": "Utilizar vocativo respeitoso formal endereçado ao Senhor Prefeito Municipal e à coletividade dos munícipes.",
            "c": "Apresentar estatísticas de acidentes de trânsito envolvendo ciclistas para fundamentar a urgência da medida.",
            "d": "Assinar coletivamente como Associação de Ciclistas Urbanos conforme expressamente determinado no comando.",
            "e": "Indicar local e data no início da página respeitando as normas canônicas da correspondência formal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o desvio tipológico e de gênero mais grave: escrever um bilhete íntimo para um amigo combinando passeio infantil desrespeita 100% da situação comunicativa solicitada (situação de interlocução pública, gênero carta aberta, voz coletiva, temática e público).\n- **Etapa 2:** Reconhecer o efeito na grade: fuga completa ao gênero e à máscara discursiva acarreta nota zero sumária ou penalidade destrutiva nos vestibulares que utilizam propostas situadas (Unicamp/Fuvest)."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "No clássico ensaio 'O Homem Cordial', capítulo de Raízes do Brasil, Sérgio Buarque de Holanda emprega o termo 'cordial' (do latim cor, cordis, coração) para demonstrar que o brasileiro:",
        "alternativas": {
            "a": "Age guiado prioritariamente pelas emoções, laços de afetividade e pessoalismo familiar, tendo dificuldade histórica em internalizar a impessoalidade fria da lei republicana.",
            "b": "É um ser humano naturalmente bondoso, incapaz de cometer qualquer ato de violência ou preconceito social.",
            "c": "Apresenta excelente saúde cardiovascular comprovada por pesquisas médicas de cardiologistas renomados.",
            "d": "Tem o dever cívico de cumprir com pontualidade britânica todos os seus compromissos burocráticos fiscais.",
            "e": "Deve ser considerado um modelo de disciplina germânica no cumprimento de contratos comerciais estritos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desfazer o equívoco comum do senso comum: cordialidade em Sérgio Buarque não é 'gentileza educada'; é a primazia do 'coração' (afeto, ódio, intimidade) sobre a ordem legal abstrata.\n- **Etapa 2:** Confirmar a genialidade do ensaio: essa matriz afetivo-pessoal explica o clientelismo, o nepotismo e a confusão crônica entre o patrimônio público e o interesse privado que marca a formação estatal brasileira."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Em uma resenha crítica sobre uma biografia histórica recém-lançada, o resenhista aponta:\n'O biógrafo cai na armadilha da hagiografia laudatória: ao retratar o estadista como um herói desprovido de contradições, apaga as manobras autoritárias e os acordos escusos que viabilizaram sua ascensão ao poder, transformando história viva em catequese cívica.'\nO termo 'hagiografia' foi empregado com qual valor crítico?",
        "alternativas": {
            "a": "Metáfora crítica para denunciar a transformação indevida de uma biografia histórica em um relato mitificante de exaltação cega e santificação do biografado.",
            "b": "Elogio sincero à espiritualidade católica fervorosa manifestada pelo estadista biografado em suas cartas íntimas.",
            "c": "Termo técnico da geografia urbana que designa o traçado das ruas das cidades históricas coloniais.",
            "d": "Acusação de heresia religiosa encaminhada ao tribunal do Santo Ofício da cúria metropolitana.",
            "e": "Erro ortográfico resultante da substituição indevida da palavra autobiografia no texto do resenhista."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Resgatar a acepção original de 'hagiografia': biografia de santos, cujo objetivo é celebrar milagres e virtudes sem defeitos.\n- **Etapa 2:** Analisar a transposição crítica na resenha: na crítica historiográfica moderna, chamar uma biografia de 'hagiografia' é uma das críticas mais severas — indica que o biógrafo abandonou o rigor investigativo para fazer louvação bajuladora e acrítica."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Considere o fechamento de uma CARTA DE RECLAMAÇÃO formulada por um cidadão contra uma empresa de comércio eletrônico:\n'Diante da ausência de entrega do produto adquirido há mais de sessenta dias e das sucessivas tentativas infrutíferas de contato pelos canais de atendimento, solicito a imediata rescisão contratual com a restituição integral da quantia paga, monetariamente atualizada, no prazo improrrogável de cinco dias úteis, sem prejuízo da cobrança de perdas e danos perante o Juizado Especial Cível competente, nos termos do Artigo 35, inciso III, do Código de Defesa do Consumidor.'\nQuanto à técnica jurídica e discursiva, esse fecho destaca-se por:",
        "alternativas": {
            "a": "Apresentar fundamentação legal precisa (CDC, art. 35, III), pedidos claros de rescisão com devolução atualizada, prazo fixado e notificação formal de judicialização em caso de recalcitrância.",
            "b": "Fazer apelos emocionais chorosos à solidariedade pessoal dos acionistas majoritários da corporação digital.",
            "c": "Cometer agressão criminosa inafiançável ao estipular prazos para uma empresa privada legalmente constituída.",
            "d": "Substituir indevidamente a figura do advogado por declarações de cunho puramente religioso e moralista.",
            "e": "Concluir o texto em formato de poema barroco com quebra de versos e jogos de palavras conceptistas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o amparo na Lei 8.078/90 (CDC): o art. 35 faculta ao consumidor rescindir o contrato com restituição total e perdas e danos se o fornecedor recusar cumprimento à oferta.\n- **Etapa 2:** Confirmar a eficácia textual: a comunicação é cirúrgica, firme, urbana e formal, deixando a empresa sem brechas evasivas perante eventual ação judicial."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A ensaísta e filósofa Hannah Arendt, em seu livro 'Eichmann em Jerusalém: um relato sobre a banalidade do mal', provocou polêmica mundial ao demonstrar que os piores crimes contra a humanidade sob o regime nazista foram cometidos não por monstros sádicos de romances góticos, mas por:",
        "alternativas": {
            "a": "Burocratas medíocres e servis que abdicaram da capacidade de pensar por si mesmos e cumpriram ordens de massacre com a frieza de quem preenche formulários fiscais.",
            "b": "Seres alienígenas que invadiram o continente europeu durante os anos da Segunda Guerra Mundial.",
            "c": "Pessoas portadoras de doenças genéticas raras que alteravam o funcionamento dos neurônios cerebrais.",
            "d": "Líderes religiosos que acreditavam que o mundo estava prestes a sofrer um apocalipse cósmico.",
            "e": "Soldados hipnotizados por aparelhos eletrônicos secretos desenvolvidos pela marinha imperial japonesa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Relembrar o conceito seminal da 'Banalidade do Mal' formulado no ensaio de Arendt: o mal não precisa ser demoníaco ou genial; ele floresce na ausência de pensamento, na submissão cega ao sistema burocrático.\n- **Etapa 2:** Valorizar a força do ensaio filosófico: Arendt desconstrói a imagem do monstro de cinema, alertando a humanidade de que o maior perigo reside nos burocratas eficientes que não pensam nas consequências humanas de seus atos funcionais."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Leia a resenha a seguir sobre um ensaio sociológico sobre juventude e periferias:\n'O mérito inestimável do livro de Souza reside em recusar o olhar condescendente que vitimiza os jovens periféricos ou a demonização criminalizante da grande mídia. Ao dar voz direta aos coletivos culturais de saraus, batalhas de rima e audiovisual comunitário, a autora revela uma potência criadora que desafia a escassez material com sofisticação estética e solidariedade política.'\nDo ponto de vista da avaliação crítica, o resenhista elogia na obra:",
        "alternativas": {
            "a": "A superação de polarizações simplistas (vitimização vs criminalização) e a valorização da agência cultural e política autônoma dos sujeitos periféricos.",
            "b": "O fato de a autora ter distribuído livros impressos de forma gratuita em todas as estações de trem da cidade.",
            "c": "A escolha de não entrevistar nenhum morador da periferia para manter a neutralidade científica dos dados.",
            "d": "A linguagem arcaica utilizada no texto que se assemelha à literatura clássica do período quinhentista português.",
            "e": "A recomendação de que as batalhas de rima sejam substituídas por apresentações de corais sacros barrocos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar os polos conceituais superados pela obra resenhada: a autora rompe com a polarização rasteira da 'vítima indefesa' ou do 'criminoso violento'.\n- **Etapa 2:** Sublinhar o valor ético do elogio: reconhecer os jovens como produtores culturais autônomos e protagonistas estéticos é apontado pelo resenhista como a grande força emancipatória do livro."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Considere o duplo destinatário na seguinte Carta Aberta veiculada em jornais por uma federação de cientistas:\n'Ao Excelentíssimo Senhor Presidente da República e ao Povo Brasileiro,\nCortar recursos orçamentários dos centros de pesquisa em um momento de proliferação de novas epidemias e eventos climáticos extremos é condenar o país ao obscurantismo e à dependência tecnológica perpétua. Fazemos este apelo não em defesa de privilégios corporativos de pesquisadores, mas para que a sociedade brasileira saiba que sem ciência soberana não há soberania nacional nem saúde pública digna.'\nA estratégia de citar o 'Povo Brasileiro' no vocativo e na argumentação tem como propósito retórico:",
        "alternativas": {
            "a": "Ampliar o auditório para além do governante imediato, mobilizando a opinião pública como aliada política e fiscalizadora da decisão governamental sobre a ciência.",
            "b": "Pedir dinheiro por transferência eletrônica bancária diretamente aos cidadãos que leem o jornal.",
            "c": "Confundir o protocolo administrativo de correspondências oficiais para impedir a entrega da carta no palácio.",
            "d": "Exigir que todos os eleitores compareçam aos laboratórios científicos para realizar experimentos químicos.",
            "e": "Desobrigar o Presidente da República de ter que ler ou responder aos pedidos formulados pelos cientistas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a mecânica do duplo destinatário na Carta Aberta: se a intenção fosse apenas falar com o Presidente, os cientistas enviariam um ofício reservado protocolado em Brasília.\n- **Etapa 2:** Analisar a publicização da causa: ao endereçar publicamente 'ao Povo Brasileiro', a carta retira o debate dos gabinetes fechados e cria pressão cívica na esfera pública em defesa da ciência nacional."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "O escritor francês Roland Barthes afirmava que 'o ensaio é o romance das ideias'. Essa definição poética expressa que no ensaio:",
        "alternativas": {
            "a": "As ideias, conceitos e hipóteses comportam-se como personagens vivos que se encontram, entram em conflito, dialogam e se transformam ao longo do texto.",
            "b": "O autor deve inventar personagens de ficção com nomes e sobrenomes para narrar uma história de amor platônico.",
            "c": "O texto deve ter exatamente quinhentas páginas divididas em trinta e dois capítulos cronológicos.",
            "d": "Não pode haver nenhuma preocupação com o rigor filosófico ou a consistência da argumentação lógica.",
            "e": "O ensaísta deve escrever versos rimados que rimem com o título da obra clássica que inspirou o livro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Decifrar a metáfora de Roland Barthes: no romance, personagens humanos vivem dramas; no ensaio, as próprias ideias ganham vida, atrito, paixão e aventura intelectual.\n- **Etapa 2:** Validar a natureza do ensaio: essa visão celebra o ensaio como dramaturgia do pensamento, em que a busca pela verdade é uma jornada viva e não um relatório mecânico de laboratório."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Ao produzir uma resenha sobre uma coletânea de ensaios interdisciplinares, o resenhista nota que os diferentes capítulos foram escritos por autores de linhas teóricas conflitantes sem uma introdução que os harmonize. Na resenha crítica, o modo mais rigoroso de apontar essa questão é:",
        "alternativas": {
            "a": "Destacar o valor polifônico das contribuições individuais, mas registrar que a ausência de um ensaio introdutório ou fecho integrador compromete a unidade orgânica da coletânea, deixando o leitor sem uma chave interpretativa comum.",
            "b": "Xingar todos os autores do livro chamando-os de incompetentes por pensarem de maneiras diferentes.",
            "c": "Omitir completamente esse detalhe da resenha para não constranger a editora que enviou o exemplar gratuito.",
            "d": "Exigir que todos os autores do livro assinem um documento concordando com a mesma teoria filosófica.",
            "e": "Afirmar que a obra deve ser jogada no lixo por infringir o princípio da singularidade literária."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o dever do resenhista de coletâneas: livros com múltiplos autores exigem do resenhista olhar atento para a coerência e a articulação entre as partes.\n- **Etapa 2:** Expressar a crítica com elegância e técnica: reconhecer a riqueza dos textos individuais sem deixar de cobrar a costura editorial que dá sentido ao livro como um todo é o padrão-ouro da crítica acadêmica."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Em um vestibular cuja proposta de redação consistia em uma CARTA ABERTA de estudantes do ensino médio ao Ministro da Educação reivindicando inclusão digital real nas escolas públicas, qual dos seguintes argumentos demonstra maior maturidade sociológica e argumentativa?",
        "alternativas": {
            "a": "'A inclusão digital não se resume à entrega festiva de computadores que enferrujam em depósitos escolares trancados; ela exige infraestrutura contínua de internet banda larga, formação crítica de professores e letramento midiático para que os estudantes passem de consumidores passivos a produtores soberanos de conhecimento.'",
            "b": "'Nós queremos que o governo nos dê computadores novos de última geração para que possamos jogar jogos eletrônicos durante os intervalos das aulas.'",
            "c": "'Se o senhor ministro não mandar internet para a nossa escola em vinte e quatro horas, nós iremos invadir o prédio do ministério em Brasília.'",
            "d": "'A internet é uma invenção diabólica que destrói a mente dos jovens e deve ser banida de todas as escolas do território nacional.'",
            "e": "'Pedimos com humildade que o senhor tenha piedade de nós pobres alunos que não sabemos mexer em computadores modernos.'"
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Distinguir a visão instrumental ingênua da visão sociológica estrutural: entregar máquinas sem conexão ou capacitação pedagógica é mero populismo eleitoral que não gera letramento real.\n- **Etapa 2:** Confirmar a maturidade da opção A: o argumento denuncia a falácia do 'computador no depósito' e propõe a verdadeira inclusão cidadã — internet de qualidade, capacitação docente e emancipação crítica dos alunos."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "No campo da teoria da literatura comparada, Walter Benjamin em seus ensaios (como 'A Obra de Arte na Era de sua Reprodutibilidade Técnica' e 'O Narrador') inovou a prosa ensaística ao:",
        "alternativas": {
            "a": "Articular a crítica filosófica materialista à sensibilidade mística e à análise de detalhes minúsculos da cultura cotidiana (fotografia, cinema, provérbios orais), transformando o detalhe em portal de interpretação da história.",
            "b": "Escrever manuais de instruções técnicas para conserto de câmeras fotográficas e projetores cinematográficos.",
            "c": "Proibir que a filosofia mantivesse qualquer tipo de contato com as manifestações artísticas populares de seu tempo.",
            "d": "Compor apenas poemas rimados em língua hebraica antiga sem tradução para os leitores europeus modernos.",
            "e": "Exigir a destruição de todas as cópias de filmes cinematográficos gravados em película inflamável."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a metodologia de Walter Benjamin: Benjamin trabalha com a 'iluminação profana', resgatando objetos descartados e detalhes marginais para desvendar as contradições da modernidade capitalista.\n- **Etapa 2:** Reconhecer o triunfo ensaístico: seus textos não são manuais secos; são obras-primas onde o fragmento ilumina a totalidade histórica com originalidade fulgurante."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "Considere o fechamento de uma resenha sobre um livro de introdução à filosofia do direito:\n'Em síntese, o manual de Silva preenche uma lacuna vergonhosa em nossas faculdades ao traduzir os debates contemporâneos de bioética e direitos humanos sem recorrer ao jargão pedante que afasta os neófitos. Sua leitura é remédio indispensável contra o formalismo dogmático que insiste em tratar a lei como dogma sagrado e a justiça como detalhe dispensável.'\nO fechamento do resenhista expressa:",
        "alternativas": {
            "a": "Uma recomendação de valor categórica, elogiando a acessibilidade didática da obra e sua postura desmistificadora perante o juridicismo dogmático.",
            "b": "Uma advertência contra a compra da obra em virtude de suposta violação de patentes acadêmicas de universidades estrangeiras.",
            "c": "Um desvio de conduta por sugerir que o direito possui relação com conceitos de justiça e cidadania democrática.",
            "d": "A acusação de plágio contra o autor do livro por não ter transcrito todos os artigos do código civil na íntegra.",
            "e": "Um erro de concordância nominal obrigatória entre o substantivo remédio e o adjetivo indispensável."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a linguagem avaliativa final: 'preenche uma lacuna', 'remédio indispensável', 'recusa o jargão pedante'.\n- **Etapa 2:** Compreender a função da resenha: além de analisar o livro, o resenhista atua como curador e mediador cultural, apontando à comunidade jurídica que a clareza e a conexão com a justiça real tornam a obra altamente recomendável."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A respeito do gênero 'Carta Aberta', qual é a diferença fundamental entre uma Carta Aberta e um Manifesto Político?",
        "alternativas": {
            "a": "A Carta Aberta preserva a estrutura dialógica da carta (com vocativo nominal, interpelação a um destinatário público específico e despedida), enquanto o Manifesto faz uma declaração pública unilateral e programática dirigida à humanidade ou a uma classe inteira sem fórmula epistolar.",
            "b": "A Carta Aberta deve ser escrita em versos poéticos e o Manifesto em linguagem computacional binária.",
            "c": "A Carta Aberta não pode conter reivindicações políticas, ao passo que o Manifesto trata unicamente de receitas culinárias.",
            "d": "O Manifesto é assinado por apenas uma pessoa física e a Carta Aberta é sempre anônima e apócrifa.",
            "e": "Não existe nenhuma diferença entre os dois gêneros, sendo sinônimos perfeitos em todos os contextos discursivos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Comparar as formas composicionais: a Carta Aberta guarda as marcas epistolares (A Quem se escreve, De Quem escreve, O que se reivindica pontualmente, Despedida formal).\n- **Etapa 2:** Comparar com o Manifesto: o manifesto (ex.: *Manifesto Comunista*, *Manifesto Antropófago*) proclama princípios, conclama rupturas de forma programática ampla, sem a moldura epistolar de um destinatário delimitado."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "No ensaio 'A Descoberta do Outro', Tzvetan Todorov investiga a conquista da América por Cristóvão Colombo e Hernán Cortés, demonstrando que a tragédia da colonização residiu:",
        "alternativas": {
            "a": "Na incapacidade dos europeus em reconhecer a alteridade e a humanidade plena das populações nativas, reduzindo o indígena a objeto de espoliação ou a tábula rasa para catequese forçada.",
            "b": "No desinteresse total dos conquistadores espanhóis pelas riquezas minerais e pelo ouro das civilizações pré-colombianas.",
            "c": "Na vitória militar dos povos maias e astecas que expulsaram todos os navios europeus no século XVI.",
            "d": "Na assinatura de um tratado de paz e cooperação científica mútua entre o rei da Espanha e o imperador asteca Montezuma.",
            "e": "Na recusa das populações indígenas em aprender técnicas de navegação marítima por bússola magnética."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a tese central do ensaio de Todorov: o problema central da conquista da América é o drama da alteridade (a relação com o 'Outro').\n- **Etapa 2:** Confirmar a lição ensaística: Colombo vê a natureza e ignora a cultura do indígena; Cortés decifra os ritos nativos apenas para melhor destruí-los militarmente, erigindo um modelo de dominação fundado na negação do Outro."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "ensaio-critico-resenha-academica-carta-aberta",
        "enunciado": "A escrita madura de gêneros argumentativos acadêmicos e cidadãos (seja o ensaio, a resenha ou a carta aberta) exige do estudante do Ensino Médio a superação de qual vício discursivo contemporâneo?",
        "alternativas": {
            "a": "O maniqueísmo simplório e a adesão cega a frases de efeito prontas de redes sociais, substituindo slogans superficiais por reflexão crítica matizada, fundamentação sólida e coragem cívica.",
            "b": "O uso de regras formais de concordância verbal e nominal prescritas pela gramática da língua portuguesa.",
            "c": "A consulta a livros didáticos e periódicos científicos reconhecidos pela comunidade de pesquisadores.",
            "d": "A preocupação com a clareza da caligrafia e a ordenação lógica dos períodos em parágrafos coesos.",
            "e": "O respeito aos direitos humanos fundamentais consagrados pela Constituição Federal de 1988."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o horizonte formativo da BNCC e da cidadania crítica: o estudante do Ensino Médio deve estar preparado para o debate público qualificado, na universidade e na vida cívica.\n- **Etapa 2:** Condenar o vício da polarização rasa: textos nota máxima recusam o copia-e-cola de memes e frases feitas de cursinho, demonstrando autonomia de pensamento, densidade de fundamentação e respeito ao diálogo racional."
    }
]

# Matriz determinística para gabarito balanceado em exatamente 12 A, 12 B, 12 C, 12 D, 12 E
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3  # 60 questões: 12 de cada letra

def rebalancear_gabarito(questoes):
    questoes_rebalanceadas = []
    for i, q in enumerate(questoes):
        letra_desejada = GABARITO_ALVO[i]
        alt_atual = q["alternativas"]
        gab_atual = q["gabarito"]
        
        texto_correto = alt_atual[gab_atual]
        outras_letras = [l for l in ['a', 'b', 'c', 'd', 'e'] if l != letra_desejada]
        outros_textos = [alt_atual[l] for l in ['a', 'b', 'c', 'd', 'e'] if l != gab_atual]
        
        novas_alternativas = {}
        novas_alternativas[letra_desejada] = texto_correto
        for letra, texto in zip(outras_letras, outros_textos):
            novas_alternativas[letra] = texto
            
        novas_alternativas = {l: novas_alternativas[l] for l in ['a', 'b', 'c', 'd', 'e']}
        
        nova_q = dict(q)
        nova_q["alternativas"] = novas_alternativas
        nova_q["gabarito"] = letra_desejada
        questoes_rebalanceadas.append(nova_q)
        
    return questoes_rebalanceadas

def gerar_markdown(questoes):
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for q in questoes:
        contagem[q["gabarito"]] += 1
    print(f"Distribuição de Gabarito Cap 30: {contagem}")
    
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "Gêneros Argumentativos Acadêmicos e Cidadãos: Ensaio Crítico, Resenha Acadêmica e Carta Aberta"')
    md.append('ebook_fonte: "em-lp-c30-obj1-ensaio-critico-resenha-academica-carta-aberta.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP03, EM13LP05, EM13LP14, EM13LP16"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---\n")
    
    # Nível Básico
    md.append("## Nível Básico (Questões 1-20)\n")
    for i in range(20):
        q = questoes[i]
        num = i + 1
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**Questão {num:02d}** - {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Nível Intermediário
    md.append("## Nível Intermediário (Questões 21-40)\n")
    for i in range(20, 40):
        q = questoes[i]
        num = i + 1
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**Questão {num:02d}** - {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Nível Difícil
    md.append("## Nível Difícil (Questões 41-60)\n")
    for i in range(40, 60):
        q = questoes[i]
        num = i + 1
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**Questão {num:02d}** - {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        md.append(f"**Resolução Detalhada:**")
        md.append(f"{q['resolucao']}\n")
        
    # Referências
    md.append("## Referências\n")
    md.append("- ADORNO, Theodor W. O ensaio como forma. In: Notas de literatura I. Tradução de Jorge M. B. de Almeida. São Paulo: Duas Cidades; Ed. 34, 2003.")
    md.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Ensino Médio. Brasília: MEC, 2018.")
    md.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e compreender: os sentidos do texto. 3. ed. São Paulo: Contexto, 2008.")
    md.append("- MACHADO, Anna Rachel; LOUSADA, Eliane; TARIFA, Lélia Santos. Resenha. São Paulo: Parábola Editorial, 2004.")
    md.append("- MOTTA-ROTH, Désirée; HENDGES, Graciela Rabuske. Produção textual na universidade. São Paulo: Parábola Editorial, 2010.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = rebalancear_gabarito(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # Validação rigorosa de Blacklist e termos proibidos antes de salvar
    blacklist = [
        r'\bdicotomi\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bhegem[oô]nic\w*\b',
        r'\bprerrogativ\w*\b', r'\bsupracitad\w*\b', r'\boutrossim\b',
        r'\bdestarte\b', r'\bmormente\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bontol[oó]gic\w*\b',
        r'\baxiol[oó]gic\w*\b', r'\bvern[aá]cul\w*\b', r'\bintr[ií]nsec\w*\b',
        r'\bprescind\w*\b', r'\binexor[aá]vel\w*\b', r'\bsubjacente\w*\b',
        r'\bef[eê]mer\w*\b', r'\benseja\w*\b', r'\bcorrobor\w*\b',
        r'\bhermen[eê]utic\w*\b', r'\bperpass\w*\b', r'\bfulcral\b',
        r'\bestribad\w*\b', r'\bami[uú]de\b', r'\bcond[aã]o\b',
        r'\bexordial\b', r'\bcedi[cç]o\b', r'\bademais\b',
        r'\bidiossincrasi\w*\b', r'\bauferir\b', r'\bassertiva\b',
        r'\bmitig\w*\b', r'\bteleol[oó]gic\w*\b'
    ]
    
    for padrao in blacklist:
        ocorrencias = re.findall(padrao, conteudo_md, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{padrao}', ocorrências: {ocorrencias}")
            
    # Proibição de R$
    if "R$" in conteudo_md:
        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")
        
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c30.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-30-ensaio-resenha-carta-aberta/ebooks/em-lp-c30-obj1-ensaio-critico-resenha-academica-carta-aberta-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador oficial falhou com exit code {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 30 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()

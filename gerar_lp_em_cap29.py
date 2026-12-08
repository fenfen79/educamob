# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 29: Artigo de Opinião e Editorial Jornalístico: Autoria Pessoal, Voz Institucional e Retórica da Imprensa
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
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "O artigo de opinião e o editorial são gêneros discursivos pertencentes à esfera jornalística e à tipologia argumentativa. A principal diferença estrutural entre eles reside:",
        "alternativas": {
            "a": "Na autoria: o artigo de opinião é assinado por um autor individual, enquanto o editorial expressa a posição institucional do veículo de imprensa.",
            "b": "Na extensão: o artigo de opinião é publicado em formato de livro, enquanto o editorial possui no máximo duas frases.",
            "c": "Na temática: o artigo debate apenas esportes, enquanto o editorial trata exclusivamente de previsão do tempo.",
            "d": "Na linguagem: o artigo de opinião usa versos rimados, enquanto o editorial é escrito em latim eclesiástico.",
            "e": "No objetivo: o artigo busca narrar anedotas e o editorial visa vender produtos comerciais."
        },
        "gabarito": "a",
        "resolucao": "O artigo de opinião tem autoria individual explicitada (o articulista assina e assume seu ponto de vista), ao passo que o editorial é a voz coletiva da empresa de comunicação (apócrifo, sem assinatura individual)."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "O termo 'apócrifo', frequentemente utilizado para caracterizar a autoria do editorial jornalístico, significa no contexto da imprensa que o texto:",
        "alternativas": {
            "a": "Não é assinado pelo jornalista redator, pois reflete o posicionamento corporativo oficial do jornal ou revista.",
            "b": "Foi falsificado por criminosos cibernéticos e publicado sem o consentimento do editor-chefe.",
            "c": "Possui autoria anônima porque o autor teve receio de sofrer processos judiciais civis.",
            "d": "Foi redigido por inteligência artificial autônoma sem supervisão de nenhum ser humano.",
            "e": "Pertence ao cânone bíblico histórico descartado nos concílios teológicos medievais."
        },
        "gabarito": "a",
        "resolucao": "No editorial, o texto não leva assinatura pessoal porque quem fala é a instituição jornalística (o jornal/revista), que assume institucional e juridicamente a responsabilidade pelas opiniões expressas."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "No artigo de opinião, o emprego da primeira pessoa (do singular ou do plural) é:",
        "alternativas": {
            "a": "Permitido e plenamente aceito, funcionando como marca de autoria, subjetividade e engajamento discursivo do articulista.",
            "b": "Expressamente proibido pela Associação Brasileira de Normas Técnicas sob pena de anulação.",
            "c": "Tolerado apenas se o autor comprovar formação acadêmica em jornalismo investigativo.",
            "d": "Obrigatório em todas as frases, sendo vedado o uso da terceira pessoa do singular.",
            "e": "Classificado como desvio gramatical primário em qualquer gênero textual da língua portuguesa."
        },
        "gabarito": "a",
        "resolucao": "Ao contrário da redação do ENEM (que privilegia a impessoalidade em 3ª pessoa), o artigo de opinião acolhe com naturalidade a 1ª pessoa ('penso que', 'acreditamos que'), evidenciando a tomada de posição pessoal."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A função social primordial de um editorial em um jornal de circulação diária é:",
        "alternativas": {
            "a": "Emitir o juízo de valor e a diretriz política do jornal sobre os acontecimentos de maior relevância pública do momento.",
            "b": "Anunciar classificados de imóveis e veículos com números de contato e preços de venda.",
            "c": "Transcrever fielmente os discursos de todos os candidatos em época de campanha eleitoral.",
            "d": "Publicar histórias de quadrinhos e passatempos lúdicos para entretenimento infantil.",
            "e": "Divulgar a lista diária de falecimentos e homenagens póstumas da comunidade."
        },
        "gabarito": "a",
        "resolucao": "O editorial é a coluna vertebral ética da publicação: sintetiza o posicionamento do veículo sobre crises, decisões governamentais e acontecimentos cruciais da atualidade."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Um artigo de opinião diferencia-se de uma notícia essencialmente porque:",
        "alternativas": {
            "a": "A notícia tem foco informativo e relata fatos com pretensa neutralidade, enquanto o artigo interpreta e julga esses fatos.",
            "b": "A notícia é sempre inventada para divertir o leitor, enquanto o artigo baseia-se em documentos científicos.",
            "c": "A notícia não pode ser lida por menores de idade, ao passo que o artigo é material de leitura escolar.",
            "d": "A notícia é divulgada apenas por ondas de rádio, enquanto o artigo de opinião é impresso em papel jornal.",
            "e": "A notícia não possui título, enquanto o artigo de opinião apresenta obrigatoriamente três subtítulos."
        },
        "gabarito": "a",
        "resolucao": "A notícia pertence à tipologia informativa/relato (o que aconteceu, quem, onde, quando), ao passo que o artigo de opinião pertence à tipologia argumentativa (qual o significado crítico e o valor do fato)."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "O conceito retórico clássico de 'ethos' (imagem de si projetada pelo orador no discurso) manifesta-se no artigo de opinião quando o articulista:",
        "alternativas": {
            "a": "Constrói uma imagem de credibilidade, competência e autoridade moral perante os leitores.",
            "b": "Publica fotografias em redes sociais ostentando bens materiais de alto luxo comercial.",
            "c": "Exibe carteira de identidade oficial no início de cada parágrafo do texto jornalístico.",
            "d": "Declara fidelidade incondicional a marcas multinacionais de aparelhos eletrônicos.",
            "e": "Faz uso de ofensas corporais contra os indivíduos que possuem pensamentos divergentes."
        },
        "gabarito": "a",
        "resolucao": "O ethos é a imagem discursiva do enunciador: seu tom equilibrado, sua erudição sóbria e sua postura ética inspiram confiança e persuadem o leitor."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A Teoria do Agendamento (Agenda-Setting), formulada por Maxwell McCombs e Donald Shaw, afirma que os meios de comunicação:",
        "alternativas": {
            "a": "Não determinam exatamente o que o público deve pensar, mas pautam com sucesso sobre o que o público deve debater.",
            "b": "Controlam as mentes de todos os cidadãos por meio de mensagens subliminares imperceptíveis.",
            "c": "Têm a obrigação jurídica de publicar apenas notícias boas para manter o otimismo da população.",
            "d": "Perderam totalmente a relevância na sociedade contemporânea em decorrência da invenção do rádio.",
            "e": "Substituem as universidades públicas na formação de médicos, engenheiros e advogados."
        },
        "gabarito": "a",
        "resolucao": "A teoria da Agenda-Setting ensina que a imprensa filtra e hierarquiza as pautas públicas: aquilo que ganha destaque na capa e nos editoriais torna-se o assunto prioritário das conversas da sociedade."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Em exames vestibulares que solicitam a redação de um editorial (como Unicamp ou Fuvest), assinar o próprio nome no final da folha acarreta:",
        "alternativas": {
            "a": "Identificação indevida da prova e quebra do pacto de gênero apócrifo, podendo levar à anulação da redação.",
            "b": "Nota máxima imediata por demonstrar coragem cívica em assumir as opiniões registradas.",
            "c": "Bonificação compensatória de 50 pontos por valorização da transparência informativa.",
            "d": "Conversão automática do gênero textual para poema autobiográfico contemporâneo.",
            "e": "Isenção total da taxa de matrícula no curso universitário escolhido pelo participante."
        },
        "gabarito": "a",
        "resolucao": "O editorial é apócrifo (voz do jornal, não do indivíduo). Além de quebrar a tipologia do gênero, assinar o nome real em provas vestibulares quebra o sigilo da correção, gerando nota zero por identificação."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "O conceito de 'polifonia' na análise do discurso (desenvolvido por Mikhail Bakhtin) refere-se:",
        "alternativas": {
            "a": "À presença de múltiplas vozes, discursos e perspectivas sociais que dialogam ou confrontam-se em um mesmo texto.",
            "b": "Ao uso exclusivo de instrumentos musicais acústicos durante a leitura em voz alta do texto.",
            "c": "À capacidade de um único jornalista falar cinco línguas estrangeiras fluentemente sem sotaque.",
            "d": "Ao volume sonoro excessivo emitido pelos autofalantes das emissoras comunitárias de rádio.",
            "e": "À gravação de podcasts em estúdios profissionais com isolamento acústico emborrachado."
        },
        "gabarito": "a",
        "resolucao": "Polifonia é o entrecruzamento de vozes: no artigo ou editorial, o autor traz vozes contrárias (opositores, especialistas, sociedade) para dialogar, conceder ou refutar."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A estratégia argumentativa da 'concessão' consiste essencialmente em:",
        "alternativas": {
            "a": "Admitir temporariamente a validade parcial de um ponto do interlocutor para, logo em seguida, refutá-lo com força maior.",
            "b": "Concordar inteiramente com o adversário e abandonar o ponto de vista previamente defendido.",
            "c": "Pedir desculpas ao leitor pelo tom enfático e encerrar o texto sem concluir o raciocínio.",
            "d": "Ceder espaço físico na página do jornal para que o leitor desenhe uma charge ilustrada.",
            "e": "Vender os direitos de publicação do artigo para uma emissora internacional de televisão."
        },
        "gabarito": "a",
        "resolucao": "A concessão retórica ('É compreensível que... contudo...') desarma a oposição, demonstra maturidade analítica e prepara o terreno para a refutação contundente."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "O título em um artigo de opinião cumpre a função de:",
        "alternativas": {
            "a": "Atrair a atenção do leitor, provocar reflexão e sintetizar criativamente a tese central defendida.",
            "b": "Informar obrigatoriamente a data de nascimento e o número de filhos do articulista.",
            "c": "Repetir ipsis litteris as primeiras trinta palavras do parágrafo de introdução.",
            "d": "Ocupar metade da página para diminuir a quantidade de linhas que o autor precisa escrever.",
            "e": "Conter termos em código Morse para garantir o sigilo das fontes de informação."
        },
        "gabarito": "a",
        "resolucao": "O título no artigo de opinião é estratégico: deve ser instigante, condensar a postura do autor e convidar o público à leitura crítica do debate."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A 'esfera pública burguesa', conceito sociológico formulado por Jürgen Habermas, tem como um de seus espaços históricos fundadores:",
        "alternativas": {
            "a": "A imprensa periódica, os jornais de debate político e os cafés literários dos séculos XVII e XVIII.",
            "b": "Os quartéis militares da antiguidade oriental destinados à formação de soldados imperiais.",
            "c": "Os torneios medievais de justa a cavalo organizados pela nobreza feudal absolutista.",
            "d": "As salas secretas dos palácios reais onde os monarcas decidiam leis sem consulta pública.",
            "e": "As arquibancadas dos estádios de futebol durante os jogos de campeonatos internacionais."
        },
        "gabarito": "a",
        "resolucao": "Habermas demonstra que a imprensa periódica e as casas de café criaram a 'esfera pública': espaço em que indivíduos privados se reuniam para debater racionalmente as decisões do Estado."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Em relação à exigência de 'proposta de intervenção social com cinco elementos obrigatórios', característica exclusiva do ENEM, no Artigo de Opinião ela é:",
        "alternativas": {
            "a": "Dispensável; o fechamento do artigo pode focar em reflexão crítica, advertência, desfecho irônico ou chamamento cívico.",
            "b": "Obrigatória em todos os parágrafos, sob pena de perda total de pontos de coesão textual.",
            "c": "Exigida apenas se o tema envolver direitos humanos de povos tradicionais brasileiros.",
            "d": "Substituída compulsoriamente pela inclusão de um número de WhatsApp para doações.",
            "e": "Proibida por lei federal em qualquer texto de natureza jornalística de opinião."
        },
        "gabarito": "a",
        "resolucao": "O modelo rígido de intervenção detalhada (agente, ação, meio, efeito, detalhamento) é exclusivo da Competência 5 do ENEM. No artigo de opinião e no editorial, o fechamento retórico é livre e diversificado."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A utilização de ironia em um artigo de opinião é um recurso estilístico que serve para:",
        "alternativas": {
            "a": "Evidenciar o absurdo de uma situação ou crítica a um comportamento pelo contraste entre o dito e o pretendido.",
            "b": "Cometer crime de calúnia e difamação sem que o autor possa ser identificado pela justiça.",
            "c": "Demonstrar incapacidade de raciocínio lógico por parte do jornalista que assina o texto.",
            "d": "Confundir propositalmente os corretores para fazê-los perder tempo na leitura da prova.",
            "e": "Substituir o emprego de pontuação formal em períodos compostos por subordinação."
        },
        "gabarito": "a",
        "resolucao": "A ironia fina é ferramenta retórica consagrada no artigo de opinião: cria cumplicidade com o leitor e desmascara incoerências sociais pelo distanciamento crítico."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Em um jornal de grande circulação, a página onde são publicados os editoriais costuma abrigar também:",
        "alternativas": {
            "a": "Artigos de opinião de articulistas convidados e cartas dos leitores com elogios ou contestações.",
            "b": "Tabelas completas de resultados de loterias e horóscopo com previsões astrológicas diárias.",
            "c": "Anúncios publicitários gigantescos de redes de supermercados locais em promoção.",
            "d": "Relatórios contábeis de bancos internacionais sem nenhum texto explicativo em português.",
            "e": "Capítulos inéditos de romances policiais traduzidos da literatura escandinava moderna."
        },
        "gabarito": "a",
        "resolucao": "A página de opinião (Op-Ed) é o fórum democrático do jornal: reúne o editorial da casa, artigos de colunistas com visões plurais e cartas/comentários dos leitores."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "O tom discursivo adotado em um EDITORIAL tradicional caracteriza-se pela:",
        "alternativas": {
            "a": "Sobriedade, formalidade, peso institucional e ausência de confidências ou gírias íntimas do redator.",
            "b": "Linguagem vulgar e apelativa com uso ostensivo de palavrões e expressões ofensivas de rua.",
            "c": "Declaração de amor apaixonada aos governantes de plantão para obtenção de favores fiscais.",
            "d": "Total indiferença em relação ao destino da sociedade e dos direitos dos cidadãos comuns.",
            "e": "Estruturação em forma de conversa de bate-papo virtual com abreviações da internet."
        },
        "gabarito": "a",
        "resolucao": "O editorial fala pela empresa de comunicação: seu tom deve ser sóbrio, austero, institucional e equilibrado, conferindo gravidade e autoridade ao posicionamento."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A 'interlocução direta com o leitor' (ex.: 'Caro leitor, você já se perguntou...?') é recurso comum no:",
        "alternativas": {
            "a": "Artigo de opinião, visando aproximar o leitor da reflexão e envolvê-lo no debate proposto.",
            "b": "Edital de concurso público que estabelece as regras de inscrição em cargos federais.",
            "c": "Código Penal em seus artigos que definem crimes contra a administração pública.",
            "d": "Dicionário etimológico em suas definições de verbetes de origem latina medieval.",
            "e": "Laudo pericial de engenharia sobre a estabilidade de barragens hidrelétricas."
        },
        "gabarito": "a",
        "resolucao": "Chamar o leitor pelo vocativo ('amigo leitor', 'pense bem') é técnica de persuasão típica do artigo de opinião, criando intimidade dialógica e mobilizando o auditório."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A chamada 'linha editorial' de um veículo de imprensa representa:",
        "alternativas": {
            "a": "O conjunto de princípios filosóficos, éticos e políticos que norteiam as escolhas de cobertura e opinião do jornal.",
            "b": "O traço divisório preto desenhado na página impressa para separar duas colunas de texto.",
            "c": "A fila de pessoas esperando para comprar ingressos na porta de um teatro de ópera.",
            "d": "A série de telefones fixos instalados nas mesas dos repórteres da redação de notícias.",
            "e": "A lista de marcas de tinta gráfica utilizadas na impressão rotativa do papel."
        },
        "gabarito": "a",
        "resolucao": "A linha editorial é a bússola valorativa da empresa jornalística: define sua visão sobre livre mercado, direitos humanos, papel do Estado e valores democráticos."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "O uso de argumentos de autoridade (citação de especialistas, juristas, cientistas) no editorial serve para:",
        "alternativas": {
            "a": "Conferir respaldo técnico e solidez probatória à postura institucional assumida pela empresa.",
            "b": "Aumentar a contagem de palavras para cumprir obrigações comerciais publicitárias.",
            "c": "Substituir a necessidade de apurar a veracidade dos fatos noticiados nas páginas internas.",
            "d": "Comprovar que o redator do texto realizou estudos de pós-graduação em universidades estrangeiras.",
            "e": "Isentar o jornal de qualquer responsabilidade perante a legislação civil e eleitoral."
        },
        "gabarito": "a",
        "resolucao": "Citar vozes consagradas fortalece o argumento editorial: mostra que a posição defendida não é capricho do proprietário, mas tem sustentação técnica e científica."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A refutação de um contra-argumento no corpo de um texto de opinião tem como objetivo imediato:",
        "alternativas": {
            "a": "Desconstruir as premissas da tese adversária, evidenciando suas fraquezas lógicas ou empíricas perante o leitor.",
            "b": "Elogiar publicamente a inteligência dos críticos e concordar que a tese inicial era frágil.",
            "c": "Incentivar brigas e discussões verbais agressivas entre torcidas organizadas de futebol.",
            "d": "Mudar de assunto de forma repentina para distrair o leitor e fugir da polêmica central.",
            "e": "Garantir que nenhum cidadão da cidade possa expressar opiniões discordantes no futuro."
        },
        "gabarito": "a",
        "resolucao": "Refutar é desmontar a tese contrária: o autor mostra onde o adversário errou (dados falhos, premissa equivocada ou generalização apressada), consolidando seu próprio ponto de vista."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Análise de Aplicação e Mecanismos
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere o seguinte trecho:\n'Não nos enganemos: a proposta de anistia aos golpistas não busca a pacificação nacional, mas sim a consagração da impunidade como regra institucional. Este jornal sempre defendeu a harmonia entre os poderes; contudo, a harmonia verdadeira nasce do império da lei, e não da capitulação perante a chantagem daqueles que atentaram contra as urnas.'\nEsse fragmento é exemplar de qual gênero jornalístico e por quais razões?",
        "alternativas": {
            "a": "Editorial jornalístico, evidenciado pela voz institucional explícita ('Este jornal sempre defendeu...'), uso da primeira pessoa do plural corporativa ('Não nos enganemos') e tom de sobriedade cívica.",
            "b": "Notícia factual pura, pois apenas descreve de maneira neutra e imparcial a votação de um projeto legislativo no plenário.",
            "c": "Reportagem investigativa, pois apresenta transcrições sigilosas de escutas telefônicas judiciais.",
            "d": "Artigo científico especializado em direito penal com notas de rodapé de tratados alemães.",
            "e": "Crônica de entretenimento voltada ao humor e à diversão da família durante as férias de verão."
        },
        "gabarito": "a",
        "resolucao": "A marca enunciativa 'Este jornal...' associada à 1ª pessoa plural ('Não nos enganemos') e à defesa de valores institucionais estatais demarca com absoluta clareza a voz do Editorial."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Analise a estratégia argumentativa presente neste parágrafo de artigo de opinião assinado por uma jurista:\n'É inegável que a tecnologia das câmeras corporais gera desconforto em setores operacionais da segurança pública que se sentem sob permanente desconfiança. Reconheço a legitimidade do anseio policial por autonomia de ação. No entanto, os números são soberanos e irrefutáveis: onde as câmeras foram adotadas com protocolo rigoroso, a letalidade policial despencou 60% e a morte de policiais em serviço caiu pela metade.'\nA articulista empregou com maestria qual mecanismo retórico?",
        "alternativas": {
            "a": "A concessão retórica com acolhimento da objeção dos policiais seguida de refutação esmagadora baseada em dados empíricos incontestáveis.",
            "b": "O ataque pessoal agressivo aos servidores públicos com objetivo de desmoralizar a corporação armada.",
            "c": "A contradição lógica irremediável que anula completamente a tese da autora no restante do texto.",
            "d": "A fuga do tema com mudança repentina de assunto para agradar a audiência de redes sociais.",
            "e": "A subordinação da argumentação racional a crenças astrológicas sobre segurança pública urbana."
        },
        "gabarito": "a",
        "resolucao": "A autora começa acolhendo o lado contrário ('É inegável que...', 'Reconheço a legitimidade...'), para em seguida contra-atacar com dados estatísticos contundentes ('No entanto, os números são soberanos...'). Trata-se de concessão + refutação clássica."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Em uma proposta de vestibular da Unicamp, foi solicitado aos candidatos que escrevessem um ARTIGO DE OPINIÃO assinado por um líder comunitário sobre a importância de hortas urbanas nas periferias. Qual postura enunciativa cumpre com perfeição o comando da prova?",
        "alternativas": {
            "a": "Adotar a máscara social indicada (líder comunitário), redigir em primeira pessoa (singular ou plural) com engajamento local e assinar com o pseudônimo prescrito no enunciado da prova.",
            "b": "Escrever um texto impessoal em terceira pessoa sem máscara social e assinar com o nome civil do estudante e CPF.",
            "c": "Escrever um editorial apócrifo representando o jornal Folha de S.Paulo e recusar-se a assinar no final.",
            "d": "Copiar a tabela de preços de legumes e verduras do entreposto municipal mais próximo do local do exame.",
            "e": "Redigir uma carta de amor aos feirantes locais sem qualquer argumentação sobre hortas comunitárias."
        },
        "gabarito": "a",
        "resolucao": "Vestibulares como a Unicamp avaliam a adequação à situação de interlocução (máscara discursiva, público-alvo, gênero e assinatura conforme expressamente solicitada no enunciado)."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Leia as duas manchetes sobre a mesma votação de corte de gastos:\nVeículo 1: 'Congresso aprova com responsabilidade fiscal o ajuste de contas necessário para o país.'\nVeículo 2: 'Congresso impõe cortes brutais na saúde e educação, penalizando os mais pobres.'\nA comparação entre os dois títulos comprova que:",
        "alternativas": {
            "a": "A escolha vocabular e a adjetivação ('com responsabilidade fiscal' vs 'cortes brutais') revelam a linha editorial e o enquadramento ideológico de cada veículo sobre o mesmo fato.",
            "b": "Um dos dois veículos cometeu erro tipográfico involuntário que será corrigido na edição do dia seguinte.",
            "c": "Ambos os jornais são absolutamente neutros e objetivos, relatando apenas a verdade matemática dos fatos.",
            "d": "A língua portuguesa é incapaz de transmitir informações com clareza para a sociedade contemporânea.",
            "e": "Os dois jornais pertencem obrigatoriamente ao mesmo grupo econômico proprietário."
        },
        "gabarito": "a",
        "resolucao": "Todo texto carrega enquadramento (*framing*): as palavras selecionadas ('ajuste responsável' vs 'corte brutal') revelam a postura política e os valores da linha editorial de cada jornal."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Na teoria dos gêneros discursivos de Mikhail Bakhtin, o artigo de opinião e o editorial classificam-se como 'gêneros discursivos secundários' (complexos) porque:",
        "alternativas": {
            "a": "Surgem em condições de comunicação cultural mais complexas, relativamente mais desenvolvidas e organizadas (escrita formal, imprensa, debate público institucional).",
            "b": "São textos de segunda categoria que possuem menos valor literário do que os poemas medievais.",
            "c": "Precisam de uma segunda leitura obrigatória para que o leitor consiga decifrar seu sentido oculto.",
            "d": "São publicados apenas no segundo caderno dos jornais dominicais de grande circulação.",
            "e": "Foram inventados na segunda metade do século XX após o encerramento da Guerra Fria."
        },
        "gabarito": "a",
        "resolucao": "Bakhtin divide os gêneros em primários (espontâneos, orais cotidianos) e secundários (ideológicos, elaborados, mediados pela escrita e pelas instituições, como a literatura, a ciência e a imprensa formal)."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere o uso de recursos de modalização epistêmica no seguinte período de um artigo de opinião:\n'É forçoso reconhecer que a crise climática não é uma ameaça do futuro distante, mas uma catástrofe que já bate às nossas portas com enchentes devastadoras e secas históricas.'\nA expressão 'É forçoso reconhecer que' desempenha o papel discursivo de:",
        "alternativas": {
            "a": "Modalizador de certeza e necessidade inevitável, constrangendo o interlocutor a aceitar a urgência do problema sob a força dos fatos.",
            "b": "Marcador de dúvida e hesitação que revela a insegurança do autor em relação aos dados meteorológicos.",
            "c": "Conjunção temporal que indica que o fato ocorrerá somente após o término do próximo século.",
            "d": "Expressão arcaica sem função textual que sobrecarrega a clareza da oração subordinada.",
            "e": "Tentativa deliberada de culpar os leitores pelo aquecimento das calotas polares."
        },
        "gabarito": "a",
        "resolucao": "'É forçoso reconhecer' é um modalizador asseverativo de necessidade lógica: impõe a evidência factual como incontornável, reforçando a persuasão argumentativa."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Leia o desfecho formulado para um editorial de jornal:\n'O Congresso tem diante de si uma escolha histórica: ou cede aos interesses corporativos e perpetua privilégios insustentáveis, ou tem a coragem cívica de aprovar a reforma tributária justa e equilibrada de que o Brasil precisa com tanta urgência. A história cobrará essa decisão.'\nSob o prisma dos recursos retóricos de conclusão, o editorial utilizou:",
        "alternativas": {
            "a": "A técnica do falso dilema polarizado como ultimato moral aos parlamentares, arrematando com advertência de responsabilização histórica.",
            "b": "Uma proposta de intervenção social detalhada em cinco elementos orçamentários segundo a grade do ENEM.",
            "c": "Uma despedida carinhosa aos deputados federais agradecendo pelos serviços prestados à pátria.",
            "d": "O anúncio de greve geral dos funcionários gráficos da editora do jornal a partir do dia seguinte.",
            "e": "Um pedido formal de fechamento imediato do parlamento brasileiro em caráter provisório."
        },
        "gabarito": "a",
        "resolucao": "O editorial fecha em tom grave de ultimato cívico ('ou A ou B... A história cobrará'), recurso clássico da retórica jornalística institucional para pressionar os tomadores de decisão."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Ao redigir um artigo de opinião em exame vestibular, o candidato que escreve em tom de conversa de WhatsApp ('E aí, galera? Tudo suave? Hoje vim falar sobre fake news...') é penalizado principalmente por:",
        "alternativas": {
            "a": "Inadequação do registro formal, violando a norma-padrão e a dignidade estilística exigida pelo debate público no gênero artigo de opinião.",
            "b": "Falta de citação direta do valor em dinheiro das multas cobradas pelas plataformas digitais.",
            "c": "Uso de termos em língua inglesa como fake news que são proibidos em vestibulares estaduais.",
            "d": "Assinar o texto com apelido de infância em vez de usar as iniciais do nome de batismo.",
            "e": "Não ter colocado uma foto pessoal anexada no canto superior esquerdo da folha de redação."
        },
        "gabarito": "a",
        "resolucao": "Embora o artigo de opinião admita a 1ª pessoa e interlocução com o leitor, ele continua sendo um gênero de circulação pública na imprensa formal, exigindo norma-padrão e registro culto respeitoso."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Em relação à polifonia discursiva, a introdução da 'voz do outro' por meio de aspas irônicas (ex.: os 'especialistas' que defendem remédios ineficazes) tem como objetivo argumentativo:",
        "alternativas": {
            "a": "Desqualificar a autoridade atribuída aos interlocutores citados, marcando o distanciamento crítico do enunciador.",
            "b": "Prestar homenagem acadêmica aos pesquisadores que formularam as hipóteses testadas.",
            "c": "Proteger o autor do texto contra possíveis ações por infração de direitos de patente comercial.",
            "d": "Indicar que a palavra entre aspas foi incorretamente digitada na composição tipográfica.",
            "e": "Cumprir uma exigência do código de trânsito sobre circulação de veículos de emergência."
        },
        "gabarito": "a",
        "resolucao": "As aspas de distanciamento ou 'aspas de desconfiança' sinalizam que o autor rejeita o rótulo: ao escrever 'especialistas', o texto sugere que eles não são de fato peritos confiáveis."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "O conceito de 'responsabilidade civil e jurídica da imprensa' relaciona-se à natureza apócrifa do editorial porque:",
        "alternativas": {
            "a": "Como a instituição assina o texto como pessoa jurídica, o veículo responde legalmente e patrimonialmente por calúnia, injúria ou danos causados pela opinião expressa.",
            "b": "O veículo fica imune a qualquer processo judicial pelo simples fato de não colocar a assinatura de uma pessoa física.",
            "c": "O diretor do jornal pode transferir a culpa de eventuais crimes de imprensa para os entregadores de jornal matutinos.",
            "d": "A legislação brasileira obriga que todos os editoriais sejam revisados por delegados de polícia antes de irem para as bancas.",
            "e": "Os textos de editorial não possuem validade jurídica perante o Superior Tribunal de Justiça."
        },
        "gabarito": "a",
        "resolucao": "Ao não individualizar o redator, a empresa jornalística assume como pessoa jurídica a responsabilidade integral pelo editorial perante a lei e a sociedade."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere o seguinte título de artigo de opinião: 'O silêncio ensurdecedor da sociedade diante da tragédia escolar'. A figura de linguagem presente nesse título e seu impacto retórico são:",
        "alternativas": {
            "a": "O paradoxo ou oxímoro ('silêncio ensurdecedor'), que provoca choque e enfatiza a gravidade da omissão coletiva perante a violência.",
            "b": "A pleonasmo vicioso ('subir para cima'), que revela pobreza vocabular do articulista.",
            "c": "A aliteração excessiva em sons consonantais que prejudica a dicção do leitor do jornal.",
            "d": "A elipse da palavra escola para manter segredo sobre o local exato do ocorrido.",
            "e": "A metáfora pura sem qualquer relação de oposição conceitual entre os termos reunidos."
        },
        "gabarito": "a",
        "resolucao": "A união de termos aparentemente contraditórios ('silêncio' e 'ensurdecedor') forma um oximoro de alto impacto poético e retórico, denunciando que a apatia pública é escandalosamente ruidosa."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Na redação de um artigo de opinião, qual estratégia garante maior adesão do leitor que inicialmente discorda da tese do autor?",
        "alternativas": {
            "a": "Acolher com respeito as preocupações legítimas do opositor, demonstrar que compreende seus motivos e, em seguida, expor com serenidade as evidências que sustentam a alternativa proposta.",
            "b": "Xingar o leitor adversário de ignorante e afirmar que apenas os gênios concordam com a tese do autor.",
            "c": "Esconder totalmente a opinião real até a última linha e terminar o texto com um enigma indecifrável.",
            "d": "Apresentar tabelas numéricas ilegíveis sem nenhuma explicação em língua portuguesa.",
            "e": "Recusar o debate público afirmando que certas verdades são sagradas e inquestionáveis."
        },
        "gabarito": "a",
        "resolucao": "A persuasão madura apoia-se no diálogo respeitoso: demonstrar que compreende as razões do adversário antes de refutá-las constrói uma ponte de credibilidade (ethos benévolo) que atrai o indeciso."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Um estudante recebeu a seguinte proposta em um vestibular: redigir um artigo de opinião com o tema 'A dependência dos jovens aos algoritmos de telas'. Ele escreveu uma dissertação rigorosamente no modelo ENEM com quatro parágrafos e uma proposta de intervenção de 5 elementos detalhados com MEC e parcerias no final. Qual o diagnóstico da avaliação da banca?",
        "alternativas": {
            "a": "O texto cumpriu a tipologia argumentativa, mas demonstrou engessamento estilístico e falta de flexibilidade ao decalcar mecanicamente a fórmula do ENEM em um gênero com convenções próprias.",
            "b": "O candidato receberá nota máxima em todas as universidades do país por demonstrar fidelidade ao modelo ministerial federal.",
            "c": "A redação é anulada imediatamente por conter a palavra algoritmo grafada de acordo com o acordo ortográfico.",
            "d": "A banca atribuirá nota zero por entender que a dependência de telas é tema exclusivo de revistas de medicina psiquiátrica.",
            "e": "Haverá uma bonificação pelo uso de parcerias com o Ministério da Educação na resolução da proposta."
        },
        "gabarito": "a",
        "resolucao": "Cada gênero tem sua dinâmica: aplicar rigidamente o 'esqueleto ENEM' (com introdução em 3 partes e intervenção burocrática em 5 elementos) em um artigo de opinião empobrece a autoria, a fluidez e a voz do gênero."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A seção 'Carta do Leitor' ou 'Painel do Leitor' em um grande jornal desempenha no ecossistema democrático a função de:",
        "alternativas": {
            "a": "Garantir espaço para a manifestação direta dos cidadãos, permitindo o contraditório, elogios, correções de fatos ou divergências com os articulistas e editoriais.",
            "b": "Testar a rapidez dos serviços postais governamentais na entrega de correspondências em papel.",
            "c": "Preencher espaços em branco que sobraram da diagramação dos anúncios publicitários.",
            "d": "Publicar recados românticos anônimos entre assinantes do jornal impresso na cidade.",
            "e": "Divulgar receitas culinárias tradicionais das famílias do interior do estado."
        },
        "gabarito": "a",
        "resolucao": "A Carta do Leitor é a válvula de escape do leitor: assegura a polifonia real do jornalismo, permitindo que o público dialogue, critique e conteste o posicionamento da própria imprensa."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Em uma democracia constitucional, a existência de jornais com diferentes linhas editoriais (alguns de perfil liberal na economia, outros de centro-esquerda com foco em direitos sociais) garante:",
        "alternativas": {
            "a": "O pluralismo de ideias, a liberdade de imprensa e o debate público diversificado e sadio na esfera civil.",
            "b": "A confusão mental definitiva da população que não saberá mais em quem confiar.",
            "c": "O surgimento de conflitos armados entre as equipes de reportagem dos veículos rivais.",
            "d": "A perda de validade de todas as notícias veiculadas pelos meios de comunicação de massa.",
            "e": "O monopólio do Estado sobre a produção e veiculação de todo material informativo."
        },
        "gabarito": "a",
        "resolucao": "O pluralismo editorial é oxigênio da democracia: diferentes olhares sobre os fatos garantem que o cidadão tenha acesso a múltiplas análises para formar seu próprio juízo de valor com autonomia."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere o seguinte trecho conclusivo de um artigo de opinião assinado por um sociólogo:\n'Não nos enganemos: enquanto a universidade pública for tratada como gasto e não como alicerce civilizatório, o Brasil continuará condenado ao papel subalterno de exportador de commodities e importador de inteligência. A escolha entre o futuro e a decadência cabe a cada um de nós, nas urnas e nas ruas.'\nEm relação à estratégia de fechamento, o articulista empregou:",
        "alternativas": {
            "a": "Um chamamento cívico mobilizador que transfere a corresponsabilidade histórica ao leitor e à coletividade política.",
            "b": "Uma proposta de intervenção social com os cinco elementos burocráticos do edital do ENEM.",
            "c": "Um pedido formal de fechamento das universidades públicas para corte de despesas correntes.",
            "d": "A confissão de que o tema debatido é insolúvel e não merece mais atenção da sociedade civil.",
            "e": "Um erro de sintaxe por empregar a palavra 'commodities' sem o respectivo código aduaneiro."
        },
        "gabarito": "a",
        "resolucao": "O fechamento do artigo de opinião costuma convocar a ação e a responsabilidade cívica ('cabe a cada um de nós, nas urnas e nas ruas'), mobilizando o auditório com vigor retórico."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "No debate sobre a regulação das plataformas de redes sociais, um editorial afirma:\n'A liberdade de expressão não pode ser convertida em salvo-conduto para o cometimento de crimes contra o Estado Democrático de Direito ou para a monetização do ódio e da mentira organizada.'\nA tese central sintetizada nessa oração é que:",
        "alternativas": {
            "a": "Os direitos e liberdades fundamentais não são absolutos e encontram limites na proteção da ordem democrática e na dignidade alheia.",
            "b": "A internet deve ser desligada no Brasil para evitar que os cidadãos conversem sobre temas políticos.",
            "c": "A liberdade de expressão deve ser irrestrita mesmo quando incitar assassinatos ou golpes violentos.",
            "d": "A imprensa escrita tradicional deve ser a única instituição autorizada a emitir opiniões no país.",
            "e": "O Estado não possui qualquer poder regulatório sobre as corporações multinacionais de tecnologia."
        },
        "gabarito": "a",
        "resolucao": "A doutrina constitucional e a imprensa democrática convergem: nenhuma liberdade fundamental é absoluta. A liberdade de expressão não abrange a imunidade para praticar crimes e destruir a democracia."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Ao redigir um artigo de opinião, qual é a principal vantagem de abrir o texto com uma 'pergunta provocativa' bem formulada?",
        "alternativas": {
            "a": "Despertar imediatamente a curiosidade intelectual do leitor e envolvê-lo ativamente no nó do debate desde a primeira frase.",
            "b": "Isentar o autor da responsabilidade de ter que responder ou argumentar sobre a questão nos parágrafos seguintes.",
            "c": "Preencher linhas iniciais para atingir a contagem mínima exigida pelos organizadores do concurso.",
            "d": "Confundir os corretores da banca avaliadora com um enigma poético de difícil decifração.",
            "e": "Transformar o texto dissertativo em um roteiro instrucional com respostas de múltipla escolha."
        },
        "gabarito": "a",
        "resolucao": "No artigo de opinião (ao contrário do ENEM, onde perguntas soltas costumam virar lacunas), a pergunta provocativa de abertura é recurso de sedução retórica, fisgando o leitor para o debate que se desenrolará."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Analise a seguinte passagem de artigo de opinião:\n'Dizem os defensores da privatização irrestrita que a gestão privada é sempre mais eficiente que a pública. Esquecem-se, porém, do colapso no fornecimento de energia elétrica e saneamento que privatizações mal fiscalizadas causaram em diversas capitais do país.'\nO termo 'Dizem os defensores...' atua no texto como:",
        "alternativas": {
            "a": "Operador polifônico de atribuição de voz a outrem (alteridade discursiva) para posterior contestação fundamentada.",
            "b": "Marcador de tempo cronológico que remete à história das primeiras corporações mercantis britânicas.",
            "c": "Citação direta formal com identificação do número da página do livro dos economistas consultados.",
            "d": "Confissão de culpa do autor por concordar que as empresas públicas devem ser extintas.",
            "e": "Desvio grave de concordância verbal em orações com sujeito paciente indeterminado."
        },
        "gabarito": "a",
        "resolucao": "'Dizem os defensores...' convoca a voz adversária (alteridade polifônica) para a arena textual com o propósito de, na frase seguinte ('Esquecem-se, porém...'), desmontar a tese alheia."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A distinção entre 'fato' e 'opinião' é fundamental para a leitura crítica da imprensa. Assinale a alternativa que apresenta estritamente um FATO verificável:",
        "alternativas": {
            "a": "'O desmatamento na Amazônia Legal caiu 30% no último período de medição segundo dados oficiais do INPE.'",
            "b": "'A queda do desmatamento na Amazônia é uma façanha extraordinária que enche de orgulho todos os brasileiros de bem.'",
            "c": "'As políticas ambientais adotadas pelo atual governo são as mais eficientes e perfeitas de toda a nossa história.'",
            "d": "'Nenhum país estrangeiro possui autoridade moral para dar conselhos sobre a preservação de florestas no Brasil.'",
            "e": "'Os ambientalistas são heróis abnegados que sacrificam suas vidas confortáveis pela salvação dos animais.'"
        },
        "gabarito": "a",
        "resolucao": "A opção A expressa um fato objetivo com base em medição quantitativa oficial de satélites (INPE). As demais alternativas expressam juízos de valor subjetivos, elogios, desabafos ou crenças morais (opiniões)."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em 2 Etapas Obrigatórias
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere o seguinte trecho de um editorial sobre a urgência de transição energética:\n'Não há mais espaço para meias-medidas ou discursos conciliadores que apenas adiam o inevitável. Enquanto potências industriais insistem em prolongar subsídios bilionários a combustíveis fósseis, populações vulneráveis do Sul Global sofrem tragédias humanitárias sem precedentes. Este jornal reitera sua posição histórica: a riqueza gerada pela destruição ambiental é uma miragem que cobra tributos impagáveis da vida. É hora de agir com responsabilidade ética antes que o ponto de não retorno seja ultrapassado.'\nAnalise a polifonia, a postura enunciativa e o tom desse fragmento.",
        "alternativas": {
            "a": "O fragmento exibe o tom grave e institucional do editorial, usando a primeira pessoa corporativa ('Este jornal reitera sua posição histórica'), construindo oposição ética entre países emissores e vítimas do clima, e arrematando com um imperativo moral enfático.",
            "b": "O texto é um artigo de opinião em primeira pessoa do singular assinado por um militante de organização não governamental.",
            "c": "O trecho configura notícia descritiva pura, desprovida de adjetivos avaliativos ou juízos de valor sobre o clima.",
            "d": "O parágrafo apresenta falha estrutural por defender o fechamento imediato de todas as indústrias automotivas do mundo.",
            "e": "Houve plágio do manifesto comunista de Karl Marx sem a devida citação das páginas da edição original."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar as marcas linguísticas da enunciação: 'Este jornal reitera sua posição histórica' assinala categoricamente a voz institucional da empresa de comunicação (Editorial), descartando a autoria pessoal individual.\n- **Etapa 2:** Analisar os recursos retóricos e valorativos: o texto mobiliza oposição geográfica e ética (potências poluidoras vs Sul Global vulnerável), léxico avaliativo denso ('meias-medidas', 'miragem', 'tributos impagáveis') e fecha com urgência moral soberana."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Em um vestibular de prestígio, o candidato deparou-se com o seguinte comando de redação:\n'Redija um artigo de opinião assinado como Maria Santos, professora da rede pública, debatendo os riscos do uso precoce de smartphones nas salas de aula de ensino fundamental.'\nO estudante escreveu o texto de forma primorosa, mas assinou ao final: 'Lucas Silva (seu próprio nome real de inscrição)'.\nAvalie a consequência técnica e pedagógica desse ato na correção do vestibular.",
        "alternativas": {
            "a": "A redação sofrerá sanção severa ou anulação imediata por quebra de comando de máscara social e por quebra do anonimato da prova, violando as regras de sigilo e a máscara solicitada na proposta.",
            "b": "A banca desconsiderará o erro com bonificação pela honestidade do estudante em revelar sua verdadeira identidade.",
            "c": "O candidato receberá nota máxima na competência de gramática pela perfeita caligrafia da assinatura pessoal.",
            "d": "A prova será avaliada normalmente com desconto simbólico de apenas um décimo na nota de pontuação.",
            "e": "O candidato será transferido automaticamente para o curso de jornalismo da universidade aplicadora."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o comando de máscara discursiva: o enunciado estipulava que a voz enunciativa era 'Maria Santos, professora pública'. Adotar o próprio nome desobedece a tarefa de simulação comunicativa do gênero.\n- **Etapa 2:** Identificar a quebra de sigilo vestibular: assinar o próprio nome real na folha definitiva quebra o anonimato obrigatório para a correção cega, acarretando desclassificação sumária (nota zero) na maioria dos vestibulares (Unicamp, Fuvest, etc.)."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere o seguinte artigo de opinião assinado por um crítico literário sobre o analfabetismo digital:\n'Em tempos de imediatismo espasmódico, ler um livro de quatrocentas páginas transformou-se em um ato de resistência quase heroico. Acostumados ao carrossel hipnótico dos vídeos de trinta segundos, nossos cérebros vêm perdendo a capacidade de sustentação do pensamento longo e da dúvida fecunda. Tornamo-nos peritos em manchetes e analfabetos em profundidade. Se a escola não resgatar o silêncio da leitura demorada, estaremos formando gerações de tagarelas digitais desprovidos de espessura reflexiva.'\nQual é o recurso estilístico-argumentativo predominante nesse trecho?",
        "alternativas": {
            "a": "A antítese e a metáfora crítica ('carrossel hipnótico', 'peritos em manchetes e analfabetos em profundidade', 'tagarelas digitais sem espessura'), criando imagens conceituais marcantes que desestabilizam o leitor.",
            "b": "O relato descritivo neutro de dados estatísticos sem qualquer posicionamento crítico da voz autoral.",
            "c": "A transcrição literal do manual de instruções de um aparelho receptor de televisão inteligente.",
            "d": "A argumentação por autoridade baseada exclusivamente na citação de decretos da presidência da república.",
            "e": "A defesa apaixonada do fim imediato da língua escrita e da valorização exclusiva dos vídeos curtos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a arquitetura metafórica do texto: o autor não recorre a clichês burocráticos; cria metáforas afiadas ('carrossel hipnótico', 'espessura reflexiva') e antíteses mordazes ('peritos em manchetes' vs 'analfabetos em profundidade').\n- **Etapa 2:** Avaliar a função persuasiva: a linguagem estética e provocativa engaja o leitor de forma muito mais profunda do que um relatório frio, cumprindo a essência retórica do grande artigo de opinião cultural."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Leia a comparação entre dois parágrafos sobre a implantação de pedágios em rodovias estaduais:\nTexto A: 'O governo do estado publicou ontem no Diário Oficial o edital de concessão de 400 quilômetros de rodovias para a iniciativa privada. A licitação prevê investimentos de 5 bilhões de reais em duplicações ao longo dos próximos trinta anos.'\nTexto B: 'A entrega das rodovias públicas à iniciativa privada é a consumação de um modelo que privatiza lucros e socializa prejuízos. O cidadão, que já paga uma das cargas tributárias mais pesadas do planeta, será duplamente espoliado nas praças de pedágio para poder trafegar por vias que seus próprios impostos deveriam custear.'\nEm relação à tipologia e aos gêneros discursivos, é correto afirmar que:",
        "alternativas": {
            "a": "O Texto A é uma notícia (gênero informativo de relato fático e objetivo), enquanto o Texto B é um fragmento de artigo ou editorial (gênero opinativo centrado no julgamento crítico e na denúncia política).",
            "b": "O Texto A é um editorial de esquerda e o Texto B é uma reportagem neutra de cunho estritamente financeiro.",
            "c": "Ambos os textos pertencem à tipologia instrucional por ensinarem os motoristas a economizar dinheiro nas estradas.",
            "d": "O Texto B é uma cópia literal do edital governamental publicado no diário oficial do estado.",
            "e": "Nenhum dos textos possui função jornalística, tratando-se de composições de ficção poética modernista."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar o Texto A: responde às perguntas clássicas do *lead* jornalístico (quem, o que, quando, onde, quanto), com linguagem neutra e referencial -> Gênero Notícia.\n- **Etapa 2:** Examinar o Texto B: constrói julgamento de valor indignado ('privatiza lucros', 'duplamente espoliado'), defendendo uma tese contrária à cobrança de pedágios -> Gênero Opinativo (Artigo/Editorial)."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Patrick Charaudeau, em sua obra Discurso das Mídias, estuda a construção da credibilidade da imprensa através de dois contratos: o 'contrato de informação' (compromisso com a verdade factual) e o 'contrato de captação' (estratégias para seduzir a atenção do público). No caso do EDITORIAL, como esses dois contratos se harmonizam?",
        "alternativas": {
            "a": "O editorial apoia-se no contrato de informação ao ancorar sua análise em acontecimentos reais e checados, ao mesmo tempo em que cumpre a captação pela força de sua retórica opinativa e posicionamento corajoso.",
            "b": "O editorial ignora completamente a verdade factual para inventar escândalos fictícios que atraiam cliques rápidos.",
            "c": "O contrato de informação anula a possibilidade de emitir qualquer juízo de valor ético ou político.",
            "d": "O contrato de captação obriga o jornal a publicar fotografias humorísticas dos seus colunistas.",
            "e": "Os editoriais não participam do discurso das mídias por serem textos de circulação interna nas redações."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Aplicar a teoria de Charaudeau ao editorial: o editorial não é ficção; sua legitimidade depende de partir de fatos incontroversos (contrato de informação / visada de verdade).\n- **Etapa 2:** Analisar a visada de captação: a captação no editorial não reside no sensacionalismo barato, mas na eloquência argumentativa, na clareza do julgamento e no impacto cívico da voz institucional perante o leitor."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Leia o parágrafo a seguir:\n'Alega-se com frequência que a inteligência artificial generativa democratiza a criação artística ao permitir que qualquer pessoa gere imagens e textos com um clique. Trata-se, contudo, de uma ilusão sedutora. A verdadeira arte não nasce da compilação estatística de padrões pré-existentes surrupiados de criadores sem remuneração, mas da dor, da experiência corpórea e do atrito singular do sujeito com o mundo.'\nO movimento retórico executado pelo autor neste período é caracterizado por:",
        "alternativas": {
            "a": "Apresentação da premissa adversária ('Alega-se com frequência...') seguida de desqualificação categórica ('Trata-se, contudo, de uma ilusão sedutora') e redefinição conceitual da essência da arte.",
            "b": "Defesa incondicional da inteligência artificial como o ápice da história da sensibilidade humana.",
            "c": "Ataque nominal aos engenheiros de software responsáveis pelo desenvolvimento de grandes modelos de linguagem.",
            "d": "Substituição da norma culta da língua portuguesa por figuras de linguagem poéticas medievais.",
            "e": "Uso de termos de informática em desacordo com as diretrizes do Ministério da Ciência e Tecnologia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmontar as frases: 1) Voz contrária ('Alega-se...'); 2) Ruptura adversativa ('Trata-se, contudo, de uma ilusão sedutora'); 3) Tese do autor com antítese profunda ('A verdadeira arte não nasce de compilação... mas da dor e do atrito singular...').\n- **Etapa 2:** Reconhecer o padrão de excelência: essa dialética entre o que 'alegam' e a 'realidade desvelada' pelo autor é um dos formatos mais persuasivos e sofisticados do artigo de opinião."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A respeito do 'pacto de leitura' estabelecido entre o jornal e seu público leitor por meio do editorial, é correto afirmar que:",
        "alternativas": {
            "a": "O leitor sabe previamente que encontrará um posicionamento orientado pela linha editorial do jornal, buscando confrontar suas próprias convicções com os argumentos formulados pelo veículo.",
            "b": "O leitor é obrigado a concordar com 100% das palavras do editorial sob pena de cancelamento de sua assinatura.",
            "c": "O jornal finge ser um indivíduo comum do povo para enganar os leitores e esconder seus proprietários.",
            "d": "O editorial não pode conter adjetivos ou termos opinativos para manter a falsa ilusão de neutralidade matemática.",
            "e": "O pacto de leitura exige que o editorial seja escrito em ordem alfabética inversa da primeira à última linha."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Conceituar o pacto de leitura (Eliseo Verón): o contrato comunicativo estabelece as expectativas recíprocas entre emissor e receptor em cada gênero textual.\n- **Etapa 2:** Aplicar ao editorial: ninguém lê um editorial esperando uma notícia fria de trânsito; o leitor busca exatamente a interpretação qualificada e a tomada de posição do jornal diante da crise em curso."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere as afirmações sobre a linguagem do artigo de opinião:\nI. O autor pode lançar mão de recursos estilísticos ricos como metáforas, ironias, perguntas retóricas e gradações emotivas para persuadir seu auditório.\nII. Por se tratar de um texto assinado, o articulista está isento de qualquer responsabilidade legal por acusações caluniosas que venha a proferir.\nIII. A interlocução direta com o leitor e o uso de marcas de primeira pessoa singular ou plural diferenciam o artigo da impessoalidade estrita da redação ENEM.\nEstá correto o que se afirma em:",
        "alternativas": {
            "a": "I e III, apenas.",
            "b": "II, apenas.",
            "c": "I, II e III.",
            "d": "II e III, apenas.",
            "e": "Nenhuma das afirmações está correta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar os itens I e III: ambos estão corretos. O artigo de opinião permite recursos estilísticos ricos e interlocução direta com o leitor em 1ª pessoa.\n- **Etapa 2:** Avaliar o item II: é falso. A liberdade de manifestação do pensamento é garantida, mas o autor responde civil e penalmente por ofensas, calúnias ou incitação ao crime cometidas no texto."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Em um editorial sobre segurança viária, lê-se:\n'Argumentam setores contrários à redução dos limites de velocidade que a medida prejudicará a fluidez do trânsito nas artérias urbanas. Trata-se de uma alegação cínica: não há velocidade que justifique o massacre de vidas de pedestres e ciclistas que os hospitais atendem diariamente. Entre o tempo de deslocamento do automóvel e a preservação de vidas humanas, a escolha civilizatória de uma metrópole moderna não admite hesitações.'\nO argumento ético central mobilizado pelo editorial apoia-se no princípio de:",
        "alternativas": {
            "a": "Hierarquia valorativa incondicional da vida humana sobre a conveniência de tempo ou fluidez material dos motoristas.",
            "b": "Supremacia dos interesses econômicos da indústria automotiva sobre os direitos de pedestres e ciclistas.",
            "c": "Descentralização tributária para que cada motorista defina livremente a velocidade de seu próprio veículo.",
            "d": "Defesa do retorno imediato ao transporte por tração animal para eliminação total dos acidentes urbanos.",
            "e": "Proibição expressa de circulação de veículos de emergência médica durante os horários de pico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o conflito de valores posto no texto: de um lado, a comodidade/tempo do motorista; de outro, a vida de pedestres e ciclistas.\n- **Etapa 2:** Identificar a solução ética do editorial: o editorial estabelece uma hierarquia de valores categórica — a vida e a integridade física têm primazia absoluta sobre a pressa individual no trânsito."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A respeito do papel dos articulistas em veículos de comunicação plurais, por que é comum encontrar colunistas com visões econômicas e políticas antagônicas em um mesmo jornal?",
        "alternativas": {
            "a": "Porque o espaço do artigo de opinião reflete a pluralidade da sociedade civil e valoriza o contraditório, diferenciando-se da voz institucional unificada do editorial.",
            "b": "Porque o jornal não possui uma equipe de editores capaz de verificar a coerência das matérias publicadas.",
            "c": "Para confundir o governo federal e evitar o pagamento de tributos sobre a venda de jornais impressos.",
            "d": "Porque os colunistas pagam quantias em dinheiro aos proprietários do jornal para publicar suas opiniões pessoais.",
            "e": "Porque a Constituição brasileira proíbe que qualquer veículo de imprensa tenha uma linha editorial fixa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a arquitetura das páginas de opinião: enquanto o Editorial expressa A visão institucional do jornal, as colunas de opinião abrem espaço para vozes diversas e contrastantes.\n- **Etapa 2:** Valorizar a função cívica da imprensa: a convivência de articulistas plurais enriquece a reflexão pública, oferecendo aos leitores um panorama amplo e equilibrado dos debates nacionais."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere o seguinte título e subtítulo de editorial:\n'O PREÇO DA OMISSÃO\nAo ignorar os alertas reiterados de cientistas sobre enchentes, o poder público municipal tornou-se cúmplice da tragédia que desabrigou milhares de cidadãos.'\nSob a perspectiva da análise crítica do discurso jornalístico, a palavra 'cúmplice' cumpre a função de:",
        "alternativas": {
            "a": "Promover a criminalização moral e política da inação estatal, qualificando o descaso governamental como coparticipação ativa na ocorrência do desastre.",
            "b": "Informar que os prefeitos foram formalmente condenados pelo Tribunal Penal Internacional de Haia.",
            "c": "Atenuar a responsabilidade dos governantes ao compará-los a testemunhas inocentes dos acontecimentos.",
            "d": "Desviar a atenção do leitor das causas meteorológicas reais das chuvas torrenciais de verão.",
            "e": "Cometer um erro léxico imperdoável por aplicar termo jurídico a agentes públicos da administração."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a carga semântica do termo 'cúmplice': remete a direito penal e coautoria delitiva (quem ajuda a cometer o crime).\n- **Etapa 2:** Julgar o efeito discursivo: ao usar 'cúmplice da tragédia', o editorial transforma a suposta 'falha imprevista' em negligência criminosa consciente, elevando a gravidade da denúncia institucional."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Leia com atenção este segmento de um artigo de opinião sobre inteligência artificial e direitos autorais:\n'Dizem os entusiastas da novidade tecnológica que barrar o treinamento de modelos em obras protegidas é impedir o progresso da ciência. Ora, a ciência nunca precisou da pilhagem descarada do trabalho alheio para avançar. Chamar apropriação indevida de democratização é mero cinismo corporativo.'\nNesse trecho, a interjeição 'Ora' e a expressão 'mero cinismo corporativo' funcionam como:",
        "alternativas": {
            "a": "Operadores de ruptura argumentativa e léxico avaliativo cáustico que desmascaram o discurso das corporações de tecnologia com contundência autoral.",
            "b": "Desvios graves da norma culta que devem ser expurgados de qualquer texto que pretenda circular na imprensa formal.",
            "c": "Expressões de natureza exclusivamente religiosa que visam abençoar as obras literárias consagradas.",
            "d": "Tentativa inútil de esconder que o articulista concorda plenamente com os entusiastas da inteligência artificial.",
            "e": "Citações indiretas extraídas literalmente da declaração de independência dos povos indígenas da Amazônia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a função discursiva de 'Ora': a partícula expressa indignação e ruptura com a premissa anterior, assinalando ao leitor que o argumento adversário não merece ser levado a sério.\n- **Etapa 2:** Avaliar a contundência da adjetivação: 'mero cinismo corporativo' expõe a visão crítica e desabrida do articulista, conferindo autenticidade, paixão e autoria à dissertação."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Na teoria da argumentação de Chaïm Perelman e Olbrechts-Tyteca (Tratado da Argumentação), o auditório é classificado em 'auditório universal' (conjunto de todos os seres humanos racionais) e 'auditório particular' (grupo específico com valores determinados). Em comparação com o editorial, o ARTIGO DE OPINIÃO frequentemente dialoga com:",
        "alternativas": {
            "a": "Tanto o auditório universal quanto parcelas específicas de seu auditório particular, ajustando o tom, as referências culturais e a paixão argumentativa ao nicho de leitores que busca mobilizar.",
            "b": "Exclusivamente pessoas que nunca frequentaram bancos escolares de ensino básico no Brasil.",
            "c": "Apenas juízes de tribunais superiores que julgam recursos extraordinários constitucionais.",
            "d": "Robôs e algoritmos programados para arquivar edições antigas de bibliotecas públicas.",
            "e": "Crianças em fase de alfabetização inicial que apreciam ilustrações coloridas de contos de fadas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a teoria dos auditórios de Perelman: o orador calibra seus argumentos conforme o auditório que deseja convencer ou persuadir.\n- **Etapa 2:** Analisar a versatilidade do artigo de opinião: articulistas renomados mobilizam princípios universais da razão (auditório universal), mas também dialogam de forma cúmplice com a sua comunidade de leitores e pares (auditório particular)."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere o seguinte fecho de editorial sobre a proteção das terras indígenas:\n'Proteger os povos originários e demarcar seus territórios não é favor estatal, mas dever constitucional inegociável. A República não pode ser cúmplice do esbulho possessório e do genocídio silencioso que mancham nossa soberania perante a comunidade das nações livres.'\nO encerramento do texto destaca-se por:",
        "alternativas": {
            "a": "Reafirmar a tese institucional com forte ancoragem nos deveres constitucionais e na dignidade internacional da República, selando a posição ética do jornal.",
            "b": "Apresentar uma proposta de intervenção social com cinco elementos detalhados voltados à contratação de servidores públicos.",
            "c": "Defender a extinção imediata de todas as reservas florestais para expansão da mineração predatória de ouro.",
            "d": "Confundir deliberadamente os conceitos de república e de monarquia absolutista hereditária.",
            "e": "Despedir-se dos leitores pedindo desculpas pelos incômodos causados pela leitura do jornal matutino."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o tom institucional e o vocabulário ético: expressões como 'dever constitucional inegociável' e 'soberania perante a comunidade das nações' conferem solenidade e autoridade máxima ao editorial.\n- **Etapa 2:** Coroar a função do gênero: o editorial não precisa de planos práticos de 5 elementos; seu papel é emitir a palavra definitiva e inequívoca da instituição em defesa dos valores civilizatórios."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A respeito do fenômeno contemporâneo da 'polarização afetiva' nas redes digitais e seu impacto nos artigos de opinião da grande imprensa, constata-se que:",
        "alternativas": {
            "a": "O artigo de opinião de qualidade resiste à histeria dos cancelamentos e à polarização rasteira, oferecendo reflexão matizada, ponderação entre princípios e argumentos fundamentados.",
            "b": "Os artigos de opinião tornaram-se idênticos a postagens agressivas de redes sociais, dispensando qualquer checagem de fatos.",
            "c": "Os articulistas passaram a ser proibidos pelos tribunais eleitorais de manifestar qualquer ponto de vista sobre a realidade do país.",
            "d": "Todos os jornais do planeta passaram a ter exatamente a mesma linha editorial determinada por algoritmos internacionais.",
            "e": "A polarização afetiva extinguiu definitivamente a necessidade de os jornais manterem páginas de debate público."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Refletir sobre a missão crítica da imprensa na era dos algoritmos: as redes sociais tendem a incentivar a indignação fácil e a divisão em bolhas antagônicas.\n- **Etapa 2:** Afirmar o valor do artigo de opinião na imprensa profissional: o articulista de referência tem o dever de elevar o debate, recusar o maniqueísmo vulgar e construir argumentos complexos e bem embasados."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Leia o trecho de um artigo assinado por um cientista político:\n'Afirmam os saudosistas do autoritarismo que regimes de exceção garantem a paz nas ruas. Trata-se de uma paz fictícia: a paz dos cemitérios e do silêncio forçado pela tortura e pela mordaça. O verdadeiro termômetro da grandeza de uma civilização é sua capacidade de gerenciar conflitos à luz do sol, no parlamento livre e com a imprensa independente.'\nSob o ponto de vista da lógica argumentativa, a analogia 'a paz dos cemitérios e do silêncio forçado' funciona como:",
        "alternativas": {
            "a": "Uma refutação contundente por redefinição conceitual que desmascara a falácia autoritária, opondo a ordem da força à legitimidade democrática.",
            "b": "Uma homenagem lírica aos heróis anônimos que tombaram nas frentes de batalha da Primeira Guerra Mundial.",
            "c": "Uma falha de coerência textual decorrente da mistura imprópria de conceitos de arquitetura urbana e de medicina legal.",
            "d": "Um argumento de autoridade empírico baseado em tabelas quantitativas de índices de criminalidade comparada.",
            "e": "Uma proposta de intervenção social com vistas à construção de novos cemitérios públicos municipais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a metáfora clássica 'paz dos cemitérios' (presente em Immanuel Kant e na tradição iluminista): a ausência de protestos sob ditaduras não é paz cívica, mas aniquilação violenta da dissidência.\n- **Etapa 2:** Compreender a força da refutação: ao confrontar essa pseudopaz com a ordem democrática real ('gerenciar conflitos à luz do sol no parlamento'), o autor desmonta com brilhantismo a falácia saudosista."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Considere a utilização da técnica do 'argumento por redução ao absurdo' em um artigo de opinião que combate propostas de censura a livros em bibliotecas escolares:\n'Se aceitarmos o princípio de que qualquer livro contendo conflitos morais ou violência deve ser banido das escolas para proteger a juventude, teremos que começar queimando os exemplares da Ilíada de Homero, os contos de Machado de Assis e, inevitavelmente, o próprio texto bíblico, repleto de guerras e traições.'\nEssa estratégia retórica demonstra que:",
        "alternativas": {
            "a": "A tese da censura, quando levada às suas últimas consequências lógicas, desemboca em uma contradição insustentável e em um apagamento irracional de todo o patrimônio cultural humano.",
            "b": "O candidato cometeu crime de profanação religiosa ao comparar textos literários ficcionais a escrituras sagradas da tradição judaico-cristã.",
            "c": "O articulista concorda plenamente com a queima de livros clássicos como medida higienista indispensável à educação moral.",
            "d": "O parágrafo apresenta erro de concordância verbal na correlação entre o verbo 'aceitar' e o verbo 'ter'.",
            "e": "O texto dissertativo perdeu a validade acadêmica em razão do uso de referências à mitologia grega arcaica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a mecânica da 'redução ao absurdo' (*reductio ad absurdum*): consiste em assumir a premissa do adversário como verdadeira para provar que sua aplicação irrestrita leva a consequências absurdas, perigosas ou ridículas.\n- **Etapa 2:** Avaliar o impacto persuasivo: ao mostrar que banir 'conflitos morais' exigiria censurar Homero, Machado e a Bíblia, o articulista desmascara a insensatez da proposta censória."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Ao redigir a conclusão de um artigo de opinião para um vestibular com banca exigente, qual dos seguintes encerramentos reflete o padrão de maior maturidade discursiva do gênero?",
        "alternativas": {
            "a": "'Resta saber se a sociedade brasileira terá a coragem de encarar seus abismos históricos no espelho, ou se continuará entorpecida pelo canto de sereia dos populistas de plantão. A escolha é nossa, mas o tempo para hesitar já se esgotou.'",
            "b": "'Portanto, o governo deve criar uma secretaria com orçamento de 100 milhões de reais para resolver tudo até o final do ano que vem com certeza.'",
            "c": "'E assim chegamos ao fim deste artigo de opinião esperando que a banca examinadora do vestibular atribua nota dez a esta estudante.'",
            "d": "'Nada mais tenho a declarar sobre o assunto, pois tudo o que precisava ser dito já foi exposto nos três parágrafos anteriores.'",
            "e": "'Que Deus ilumine os corações de todos os deputados para que o Brasil volte a ser feliz como na época dos meus antepassados.'",
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar os registros das opções: as opções B, C, D e E recaem em fórmula engessada do ENEM (B), pedido pessoal de nota (C), desistência burocrática (D) e apelo confessional infantil (E).\n- **Etapa 2:** Reconhecer a excelência da opção A: o fechamento apresenta elegância retórica, metáfora reflexiva ('encarar abismos no espelho', 'canto de sereia'), senso de urgência e chamamento cívico maduro, típico dos grandes articulistas da imprensa."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "Em relação à independência da imprensa e à credibilidade de um jornal perante seus leitores, qual atitude editorial revela maturidade institucional exemplar?",
        "alternativas": {
            "a": "Ter a grandeza de publicar editoriais críticos a governos ou medidas econômicas mesmo quando tais medidas beneficiem diretamente os anunciantes ou proprietários do próprio veículo.",
            "b": "Publicar apenas notícias favoráveis às empresas que pagam as maiores cotas de publicidade nas edições de domingo.",
            "c": "Demitir imediatamente qualquer articulista que ouse discordar da opinião pessoal da família proprietária do jornal.",
            "d": "Recusar-se terminantemente a publicar cartas de leitores que apontem erros de informação em suas reportagens.",
            "e": "Fazer campanha aberta para que os leitores comprem apenas produtos fabricados pelas indústrias da região."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Resgatar a ética jornalística e a teoria da separação entre publicidade e redação (*Chinese Wall*): a redação jornalística não deve ser balcão de negócios de interesses comerciais privados.\n- **Etapa 2:** Confirmar a grandeza editorial: a credibilidade da imprensa assenta-se na coragem de sustentar a verdade dos fatos e o interesse público coletivo, mesmo contrariando interesses econômicos imediatos."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "artigo-opiniao-editorial-jornalistico",
        "enunciado": "A redação nota máxima em um vestibular que cobra ARTIGO DE OPINIÃO (como Fuvest ou Unicamp) diferencia-se de uma redação nota máxima do ENEM fundamentalmente porque:",
        "alternativas": {
            "a": "Valoriza a originalidade da voz autoral, a ousadia reflexiva, a liberdade de estilo e a organicidade dos argumentos, dispensando a aplicação mecânica de fórmulas prontas de introdução, conectivos engessados e intervenções burocráticas.",
            "b": "Exige obrigatoriamente a citação literal em língua grega clássica dos diálogos socráticos de Platão.",
            "c": "Proíbe expressamente o uso de qualquer conectivo coordenativo ou subordinativo ao longo do texto.",
            "d": "Obriga o candidato a redigir o texto em versos decassílabos com rimas alternadas emparelhadas.",
            "e": "Exige que o estudante anexe um comprovante de residência no município sede da universidade aplicadora."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Comparar as matrizes avaliativas: o ENEM possui grade analítica fixa (5 competências, 5 elementos na C5, 2 conectivos interparágrafos em posições iniciais marcadas).\n- **Etapa 2:** Compreender a avaliação nos grandes vestibulares: bancas como Unicamp e Fuvest premiam o autor autêntico — texto com pensamento crítico vigoroso, estilo fluido, sem muletas ou frases feitas de cursinho, demonstrando inteligência e personalidade discursiva."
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
    print(f"Distribuição de Gabarito Cap 29: {contagem}")
    
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "Artigo de Opinião e Editorial Jornalístico: Autoria Pessoal, Voz Institucional e Retórica da Imprensa"')
    md.append('ebook_fonte: "em-lp-c29-obj1-artigo-opiniao-editorial-jornalistico.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP03, EM13LP05, EM13LP12"')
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
    md.append("- BAKHTIN, Mikhail. Os gêneros do discurso. In: Estética da criação verbal. São Paulo: Martins Fontes, 2003.")
    md.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Ensino Médio. Brasília: MEC, 2018.")
    md.append("- CHARAUDEAU, Patrick. Discurso das mídias. Tradução de Angela M. S. Corrêa. São Paulo: Contexto, 2006.")
    md.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e compreender: os sentidos do texto. 3. ed. São Paulo: Contexto, 2008.")
    md.append("- MARCUSCHI, Luiz Antônio. Produção textual, análise de gêneros e compreensão. São Paulo: Parábola Editorial, 2008.")
    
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
    draft_path = "temp_draft_lp_em_c29.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-29-artigo-opiniao-editorial/ebooks/em-lp-c29-obj1-artigo-opiniao-editorial-jornalistico-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador oficial falhou com exit code {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 29 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()

# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 31: A Arquitetura do Jornalismo: Notícia, Reportagem Investigativa, Enquadramento e o Mito da Imparcialidade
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
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A técnica de redação jornalística conhecida como 'pirâmide invertida' consiste fundamentalmente em:",
        "alternativas": {
            "a": "Apresentar as informações mais importantes e impactantes logo no início do texto, seguidas por detalhes gradativamente secundários.",
            "b": "Escrever o texto em formato triangular gráfico para facilitar a impressão nas rotativas de jornais de grande porte.",
            "c": "Guardar a informação principal em segredo para revelá-la unicamente na última linha do último parágrafo da notícia.",
            "d": "Distribuir as palavras em ordem alfabética decrescente para demonstrar erudição ortográfica ao leitor.",
            "e": "Obrigar o jornalista a redigir o texto do fim para o começo utilizando verbos no particípio passado."
        },
        "gabarito": "a",
        "resolucao": "A pirâmide invertida estrutura o texto informativo de modo hierárquico: o topo da pirâmide (a base mais larga/importante) abre a matéria (Lead), e os detalhes contextuais vão se afunilando até o encerramento."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "No jornalismo profissional, o parágrafo de abertura que responde às perguntas essenciais sobre o fato é denominado:",
        "alternativas": {
            "a": "Lead (ou lide).",
            "b": "Editorial.",
            "c": "Expediente.",
            "d": "Epígrafe.",
            "e": "Manchete de rodapé."
        },
        "gabarito": "a",
        "resolucao": "O lead (do inglês 'to lead', conduzir) é o parágrafo inicial da notícia, respondendo às seis perguntas cardeais: Quem? O quê? Onde? Quando? Como? Por quê?"
    },
    {
        "id": "q03",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Quais são as perguntas clássicas da apuração jornalística que o lead canônico da notícia visa responder?",
        "alternativas": {
            "a": "Quem? O quê? Onde? Quando? Como? Por quê?",
            "b": "Quanto custa? Quem pagará? Qual o desconto? Onde comprar?",
            "c": "Qual o signo? Qual a cor favorita? Qual o filme preferido?",
            "d": "Para quem doar? Qual a chave de transferência bancária?",
            "e": "Quem é o culpado? Qual a pena de prisão? Onde fica o presídio?"
        },
        "gabarito": "a",
        "resolucao": "O lead jornalístico clássico organiza-se em torno das seis perguntas universais: quem realizou o ato, o que aconteceu, onde ocorreu, quando foi, como se deu e por que motivos ocorreu."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O 'mito da imparcialidade' no jornalismo contemporâneo expressa a constatação crítica de que:",
        "alternativas": {
            "a": "Nenhum texto é totalmente neutro, pois a seleção de fatos, a escolha de palavras, de fontes e de ângulos sempre carrega um ponto de vista discursivo.",
            "b": "Os jornalistas são obrigados por lei a mentir em 50% de todas as matérias que publicam na imprensa.",
            "c": "Apenas as notícias publicadas em redes sociais conseguem atingir a verdade matemática absoluta e pura dos fatos.",
            "d": "A imparcialidade perfeita existe e é alcançada por meio do uso obrigatório de computadores sem teclado físico.",
            "e": "As redações de jornais não possuem seres humanos contratados, funcionando com máquinas mecânicas autônomas."
        },
        "gabarito": "a",
        "resolucao": "Os estudos do discurso e do jornalismo demonstram que a neutralidade asséptica é uma ilusão: enquadrar um fato já é interpretá-lo, fazendo escolhas lexicais e hierárquicas inevitáveis."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A 'reportagem investigativa' diferencia-se da 'notícia diária factual' prioritariamente pela:",
        "alternativas": {
            "a": "Maior profundidade analítica, tempo prolongado de apuração, cruzamento documental de múltiplas fontes e contextualização histórica dos fatos.",
            "b": "Obrigatoriedade de ser redigida em versos poéticos rimados com métrica alexandrina clássica.",
            "c": "Falta de compromisso com a veracidade dos dados noticiados perante o público leitor.",
            "d": "Exclusividade de circulação em formato de programas radiofônicos de humor matutino.",
            "e": "Proibição expressa de conter fotografias, infográficos ou ilustrações explicativas."
        },
        "gabarito": "a",
        "resolucao": "Enquanto a notícia relata o fato imediato com brevidade (urgência do factual), a grande reportagem investiga os meandros, causas estruturais, desdobramentos e consequências de longo prazo com densidade polifônica."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O conceito de 'Critérios de Noticiabilidade' (ou valores-notícia), formulado por teóricos como Nelson Traquina e Mauro Wolf, refere-se:",
        "alternativas": {
            "a": "Ao conjunto de parâmetros profissionais que definem quais acontecimentos da realidade possuem relevância para se transformarem em notícia.",
            "b": "À tabela de preços cobrada pelos jornais para a publicação de anúncios comerciais de páginas inteiras.",
            "c": "Ao número de erros ortográficos permitidos aos estagiários de jornalismo durante os primeiros meses de trabalho.",
            "d": "À lista de nomes de ministros do governo que não podem ser mencionados em reportagens sobre política.",
            "e": "Às normas técnicas da ABNT destinadas à encadernação de dissertações de mestrado universitário."
        },
        "gabarito": "a",
        "resolucao": "Valores-notícia são os critérios operacionais da imprensa (impacto, conflito, notoriedade, proximidade geográfica, ineditismo, drama humano) que determinam se um fato merece cobertura e destaque."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A Teoria do Enquadramento (Framing) no jornalismo sustenta que a mídia:",
        "alternativas": {
            "a": "Enquadra a realidade ao selecionar determinados aspectos de um evento e torná-los mais salientes na comunicação, orientando a percepção pública.",
            "b": "Fabrica molduras de madeira para expor notícias impressas em galerias de artes plásticas contemporâneas.",
            "c": "Tem o dever legal de publicar apenas fotografias em preto e branco para poupar tinta de impressão.",
            "d": "Substitui os textos escritos por quadros de pintura impressionista pintados à mão livre pelos repórteres.",
            "e": "Obriga os leitores a utilizarem óculos de realidade virtual para leitura das manchetes diárias."
        },
        "gabarito": "a",
        "resolucao": "O enquadramento (*framing*) é o recorte interpretativo: a imprensa decide que ângulo destacar (ex.: a perspectiva econômica, policial ou humanitária de uma greve), balizando a compreensão do público."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "No texto jornalístico informativo, o uso de 'aspas' para introduzir declarações literais de entrevistados cumpre a função de:",
        "alternativas": {
            "a": "Demarcar a polifonia do discurso direto, atribuindo com exatidão a responsabilidade das palavras à fonte citada.",
            "b": "Indicar que o repórter discorda e sente profunda vergonha do que a pessoa entrevistada declarou.",
            "c": "Avisar ao leitor que a frase entre aspas foi traduzida automaticamente de uma língua alienígena.",
            "d": "Demonstrar que o jornalista cometeu um erro de concordância verbal que não pôde ser corrigido a tempo.",
            "e": "Permitir que o entrevistado receba pagamentos em dinheiro vivo por cada palavra pronunciada."
        },
        "gabarito": "a",
        "resolucao": "As aspas em matérias informativas delimitam a fala literal da fonte (discurso direto), garantindo transparência, fidelidade e isenção da voz do repórter em relação às declarações prestadas."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Em um jornal diário, a frase curta de grande destaque visual localizada acima do lead que sintetiza a matéria é chamada de:",
        "alternativas": {
            "a": "Manchete (ou título principal).",
            "b": "Colofão.",
            "c": "Aresto.",
            "d": "Glosa.",
            "e": "Acróstico."
        },
        "gabarito": "a",
        "resolucao": "A manchete é o título em destaque visual de maior porte na capa ou no topo da página, atraindo a atenção do leitor e sintetizando o acontecimento capital da edição."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O conceito de 'furo jornalístico' (ou furo de reportagem) refere-se:",
        "alternativas": {
            "a": "À publicação pioneira e exclusiva de uma informação relevante antes de todos os veículos concorrentes.",
            "b": "A um erro mecânico na impressora rotativa que rasga o papel durante a tiragem matutina.",
            "c": "À desistência voluntária de publicar uma matéria para proteger amigos pessoais da redação.",
            "d": "A um espaço em branco deixado na primeira página em razão de censura judicial governamental.",
            "e": "À contratação de espiões corporativos para invadir sistemas de telecomunicações militares."
        },
        "gabarito": "a",
        "resolucao": "No jargão da imprensa, 'dar um furo' é noticiar em primeira mão uma informação inédita e de grande repercussão, superando a concorrência."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O valor-notícia da 'proximidade' estabelece que um acontecimento ganha maior relevância editorial quando:",
        "alternativas": {
            "a": "Ocorre em espaço geográfico, cultural ou afetivo próximo ao público leitor daquele veículo.",
            "b": "Envolve exclusivamente personalidades que residem em planetas do sistema solar vizinho.",
            "c": "Aconteceu há mais de duzentos anos em um país do continente europeu ocidental.",
            "d": "Pode ser lido apenas por pessoas que estejam a menos de dez metros de distância da banca de jornais.",
            "e": "Trata de temas de biologia molecular que não possuem aplicação prática na saúde humana."
        },
        "gabarito": "a",
        "resolucao": "A proximidade (geográfica e cultural) é critério básico de interesse: um alagamento no bairro vizinho desperta muito mais atenção do leitor local do que um evento idêntico a milhares de quilômetros."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A 'linha fina' (ou subtítulo / olho) localizada logo abaixo da manchete de uma notícia cumpre a função de:",
        "alternativas": {
            "a": "Complementar o título com informações adicionais relevantes sem repetir as mesmas palavras da manchete.",
            "b": "Indicar o endereço da gráfica onde o jornal foi originalmente impresso em papel reciclado.",
            "c": "Listar o número do CPF de todos os repórteres que trabalharam na apuração do fato.",
            "d": "Pedir desculpas aos leitores por possíveis erros de digitação cometidos no título.",
            "e": "Exibir a cotação das moedas internacionais convertidas pela taxa de câmbio comercial."
        },
        "gabarito": "a",
        "resolucao": "A linha fina desdobra o título, fornecendo dados contextuais cruciais que preparam o leitor para o texto integral do lead."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Em uma reportagem sobre conflito fundiário, a atitude ética exigida pelo jornalismo profissional com base no contraditório é:",
        "alternativas": {
            "a": "Ouvir e registrar com equilíbrio as diferentes partes envolvidas na disputa (ex.: trabalhadores rurais, proprietários e órgãos governamentais de mediação).",
            "b": "Ouvir apenas uma das partes e declarar a outra como culpada antes de qualquer apuração pericial.",
            "c": "Recusar-se a conversar com os envolvidos e inventar depoimentos fictícios na redação.",
            "d": "Cobrar quantias em dinheiro para decidir qual versão será publicada com destaque na matéria.",
            "e": "Publicar a matéria apenas dez anos após o término definitivo do conflito agrário."
        },
        "gabarito": "a",
        "resolucao": "O princípio do contraditório é pedra fundamental do jornalismo ético: assegura que todos os lados de uma controvérsia tenham voz para apresentar suas versões e documentos."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A 'pirâmide normal' (oposta à pirâmide invertida) é frequentemente adotada em narrativas literárias e no jornalismo literário porque:",
        "alternativas": {
            "a": "Constrói o suspense de forma progressiva, culminando no desfecho ou clímax no final do relato.",
            "b": "Impede que o leitor entenda qualquer parágrafo antes de concluir a leitura do texto inteiro.",
            "c": "Obriga o uso de desenhos em quadrinhos para explicar o significado de palavras polissêmicas.",
            "d": "Exige a presença de animais de estimação como narradores principais da história.",
            "e": "Elimina a necessidade de uso de pontuação em todos os períodos do texto."
        },
        "gabarito": "a",
        "resolucao": "Na narrativa de suspense ou crônica literária, a estrutura cronológica linear (pirâmide normal) segura a revelação até o final para prender o leitor pelo ritmo da história."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O termo 'off the record' (ou simplesmente 'em off') significa no relacionamento entre jornalistas e fontes que a informação:",
        "alternativas": {
            "a": "Pode ser utilizada para orientar a investigação, mas a identidade da fonte não pode ser revelada publicamente.",
            "b": "Foi gravada em estúdio musical profissional com instrumentos de corda e percussão.",
            "c": "É uma mentira inventada para enganar a equipe de reportagem do jornal concorrente.",
            "d": "Só pode ser lida por pessoas que tenham acesso a computadores desconectados da internet.",
            "e": "Deve ser publicada com letras maiúsculas em todas as páginas do caderno esportivo."
        },
        "gabarito": "a",
        "resolucao": "A conversa 'em off' é protegida pelo sigilo da fonte (garantia constitucional, CF/88, art. 5º, XIV): o jornalista usa a pista para investigar, mas preserva a identidade de quem forneceu o dado."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O valor-notícia da 'notoriedade' (ou personificação) estabelece que:",
        "alternativas": {
            "a": "Acontecimentos envolvendo figuras públicas, celebridades ou governantes conhecidos atraem maior interesse da audiência do que eventos idênticos envolvendo anônimos.",
            "b": "Apenas notícias sobre cientistas premiados com o Prêmio Nobel podem circular na primeira página.",
            "c": "O repórter deve colocar seu próprio nome em tamanho maior do que a manchete principal.",
            "d": "Pessoas comuns estão proibidas de figurar como personagens em reportagens de televisão.",
            "e": "As notícias devem ser redigidas exclusivamente na primeira pessoa do singular."
        },
        "gabarito": "a",
        "resolucao": "Fatos com personalidades públicas (presidentes, artistas, atletas) têm alto apelo de notoriedade: uma gripe de um chefe de Estado vira manchete internacional, ao passo que a de um anônimo tem circulação privada."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Em relação à temporalidade, a Notícia distingue-se da Reportagem por ser marcada predominantemente pela:",
        "alternativas": {
            "a": "Urgência do tempo presente e caráter passageiro do acontecimento imediato.",
            "b": "Pesquisa histórica sobre fatos ocorridos na Idade da Pedra lascada.",
            "c": "Previsão astrológica de acontecimentos que ocorrerão no próximo milênio.",
            "d": "Ausência total de qualquer menção a datas, dias da semana ou horários.",
            "e": "Eternização estética similar à dos romances clássicos do século XIX."
        },
        "gabarito": "a",
        "resolucao": "A notícia é perecível: seu valor reside no frescor da novidade imediata ('ontem', 'nesta manhã'), enquanto a reportagem tem vida útil mais longa por ser investigativa e aprofundada."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A garantia constitucional do 'sigilo da fonte' no jornalismo brasileiro (CF/88, art. 5º, inciso XIV) existe para:",
        "alternativas": {
            "a": "Proteger o informante contra retaliações e assegurar o livre fluxo de informações de interesse público para a sociedade.",
            "b": "Permitir que repórteres inventem escândalos falsos sem serem responsabilizados perante a justiça.",
            "c": "Impedir que a polícia civil investigue crimes de tráfico de drogas em bairros nobres.",
            "d": "Obrigar os cidadãos a prestar depoimentos compulsórios em emissoras de televisão aberta.",
            "e": "Garantir a cobrança de impostos sobre todas as notícias veiculadas pela internet."
        },
        "gabarito": "a",
        "resolucao": "O sigilo da fonte protege o cidadão que denuncia corrupção ou crimes às redações, viabilizando o jornalismo investigativo sem o qual a sociedade ficaria refém do silêncio e do medo."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "No jargão editorial das redações, o 'nariz de cera' é considerado um defeito estilístico porque consiste em:",
        "alternativas": {
            "a": "Uma introdução prolixa, longa e vazia antes do relato do fato principal, atrasando o lead da notícia.",
            "b": "Um erro de impressão que mancha o papel jornal com excesso de cera gráfica colorida.",
            "c": "Uma mentira descarada contada por um político durante uma entrevista coletiva à imprensa.",
            "d": "Um desenho cômico publicado no rodapé da página ao lado do anúncio publicitário.",
            "e": "O uso de palavras arcaicas retiradas de dicionários de língua portuguesa medieval."
        },
        "gabarito": "a",
        "resolucao": "'Nariz de cera' é o enrolamento de frases genéricas ('Desde os primórdios da humanidade...', 'Em uma tarde de sol...') antes de dar a notícia real, quebrando a objetividade jornalística."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O conceito sociológico de 'Campo Jornalístico', desenvolvido por Pierre Bourdieu, aponta que as redações de imprensa vivem sob permanente tensão entre:",
        "alternativas": {
            "a": "A busca pela legitimidade cultural/ética profissional e as pressões econômicas de concorrência comercial e anunciantes.",
            "b": "A necessidade de usar papel branco ou papel reciclado na tiragem das edições dominicais.",
            "c": "A escolha de contratar apenas jornalistas que tenham nascido na capital do estado federativo.",
            "d": "A obrigatoriedade de publicar apenas notícias sobre campeonatos de natação olímpica.",
            "e": "O conflito armado físico entre os repórteres que cobrem esportes e os que cobrem política."
        },
        "gabarito": "a",
        "resolucao": "Bourdieu demonstra a ambivalência do campo jornalístico: de um lado, a missão cívica e a integridade da verdade; de outro, a dependência do mercado, da audiência imediata e da receita comercial."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Análise de Aplicação e Mecanismos
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Considere as duas manchetes sobre a mesma manifestação de trabalhadores:\nVeículo Alfa: 'Vândalos mascarados bloqueiam avenida central e causam caos no trânsito matutino.'\nVeículo Beta: 'Trabalhadores da saúde paralisam via pública em protesto por salários dignos e melhores condições hospitalares.'\nSob o prisma da Teoria do Enquadramento (Framing), a análise comparativa evidencia que:",
        "alternativas": {
            "a": "O Veículo Alfa enquadrou o fato pela ótica da ordem urbana e da perturbação criminal, enquanto o Veículo Beta enquadrou pelo prisma da cidadania legítima e da pauta trabalhista.",
            "b": "Ambos os veículos foram totalmente neutros e objetivos na transmissão matemática do acontecimento.",
            "c": "O Veículo Alfa desconhece as normas gramaticais de concordância verbal entre sujeito e verbo.",
            "d": "O Veículo Beta cometeu crime de calúnia ao chamar os manifestantes de trabalhadores da saúde.",
            "e": "As duas manchetes foram redigidas pelo mesmo repórter utilizando pseudônimos alternados."
        },
        "gabarito": "a",
        "resolucao": "A escolha dos substantivos e adjetivos ('Vândalos mascarados / caos' vs 'Trabalhadores da saúde / salários dignos') constrói dois enquadramentos antagônicos sobre o exato mesmo fato real."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Analise o seguinte lead de notícia:\n'A Agência Nacional de Vigilância Sanitária (Anvisa) aprovou nesta terça-feira (12), em Brasília, o uso emergencial de um novo imunizante contra o vírus sincicial respiratório para bebês e idosos, com o objetivo de reduzir hospitalizações durante o período de inverno.'\nIdentifique a correspondência correta dos elementos essenciais do lead nesse período:",
        "alternativas": {
            "a": "Quem = Anvisa; O quê = aprovou uso de imunizante; Quando = nesta terça-feira; Onde = em Brasília; Por quê/Para quê = reduzir hospitalizações.",
            "b": "Quem = os bebês e idosos; O quê = a chegada do inverno; Quando = no próximo ano; Onde = nos hospitais particulares.",
            "c": "Quem = os fabricantes estrangeiros; O quê = a venda de remédios; Quando = de madrugada; Onde = nas farmácias.",
            "d": "Quem = o vírus respiratório; O quê = o ataque à população; Quando = em data incerta; Onde = em todo o país.",
            "e": "Quem = os jornalistas de saúde; O quê = a entrevista coletiva; Quando = no mês passado; Onde = na internet."
        },
        "gabarito": "a",
        "resolucao": "O lead é exemplar e responde com precisão milimétrica às perguntas do leitor: Quem realizou a ação (Anvisa), o que foi aprovado (uso do imunizante), quando (terça-feira), onde (Brasília) e para que (reduzir hospitalizações)."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Observe o emprego de verbos de elocução (verbos dicendi) nestes dois trechos jornalísticos:\nTrecho 1: 'O secretário afirmou que as obras serão entregues no prazo estipulado.'\nTrecho 2: 'O secretário alegou que as obras serão entregues no prazo estipulado.'\nA diferença semântica e discursiva entre 'afirmou' e 'alegou' reside no fato de que:",
        "alternativas": {
            "a": "'Afirmou' possui neutralidade informativa referencial, enquanto 'alegou' introduz uma sombra de desconfiança e dúvida sobre a veracidade da declaração da autoridade.",
            "b": "'Alegou' expressa certeza científica absoluta respaldada por laudos periciais da polícia civil.",
            "c": "'Afirmou' é um verbo proscrito pela norma culta formal da língua portuguesa contemporânea.",
            "d": "Ambos os verbos têm exatamente a mesma carga semântica em todos os gêneros jornalísticos.",
            "e": "'Alegou' transforma o texto dissertativo em um soneto lírico com rimas ricas emparelhadas."
        },
        "gabarito": "a",
        "resolucao": "Verbos de dizer carregam peso discursivo: 'afirmar/declarar' é neutro; 'alegar/insinuar' sugere ao leitor que a declaração da autoridade pode ser desculpa esfarrapada ou inverdade."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A respeito do gênero 'Entrevista Pingue-Pongue' no jornalismo de imprensa, assinale a opção que descreve com exatidão sua estrutura formal:",
        "alternativas": {
            "a": "Alternância explícita entre as perguntas do entrevistador e as respostas textuais do entrevistado, sinalizadas por marcas tipográficas (negrito, siglas ou nomes).",
            "b": "Um texto corrido em prosa narrativa em que o repórter inventa o que a fonte pensou em silêncio.",
            "c": "Um campeonato de tênis de mesa organizado pela diretoria de esportes do jornal matutino.",
            "d": "Uma lista de compras de materiais de escritório necessárias ao funcionamento da redação.",
            "e": "Um poema épico cantado por dois jograis medievais em feiras públicas de artesanato."
        },
        "gabarito": "a",
        "resolucao": "O modelo 'pingue-pongue' reproduz o diálogo estruturado da entrevista com as perguntas do repórter identificadas e as respostas do entrevistado logo abaixo, garantindo leitura dinâmica."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Ao produzir uma grande reportagem sobre o aumento da evasão escolar no ensino médio, qual procedimento garante a maior densidade polifônica ao trabalho?",
        "alternativas": {
            "a": "Entrevistar estudantes evadidos, professores, gestores públicos do MEC, sociólogos da educação e apresentar dados comparados de rendimento socioeconômico.",
            "b": "Entrevistar unicamente o ministro da educação em uma sala climatizada de hotel de luxo.",
            "c": "Copiar a tabela de horários de ônibus intermunicipais do estado federativo.",
            "d": "Publicar apenas fotografias da fachada das escolas sem nenhuma linha de texto explicativo.",
            "e": "Inventar relatos ficcionais com atores profissionais encenando papéis dramáticos gravados."
        },
        "gabarito": "a",
        "resolucao": "A polifonia exige cruzar múltiplas vozes sociais: o jovem que abandonou os estudos para trabalhar (voz vivencial), o professor em sala (voz pedagógica), o gestor (voz oficial) e o pesquisador (voz acadêmica)."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O conceito de 'Gatekeeper' (ou selecionador de notícias), formulado por David Manning White, refere-se ao profissional de imprensa que:",
        "alternativas": {
            "a": "Atua como porteiro do fluxo informativo, decidindo quais acontecimentos devem 'passar pela portaria' para virar notícia e quais devem ser descartados.",
            "b": "Trabalha exclusivamente na segurança patrimonial e física do prédio da empresa de comunicação.",
            "c": "Tem como única função instalar portas de segurança eletrônica nas salas da diretoria do jornal.",
            "d": "Distribui os jornais impressos nas portas das residências dos assinantes antes do amanhecer.",
            "e": "Controla os horários de entrada e saída dos funcionários terceirizados de limpeza pública."
        },
        "gabarito": "a",
        "resolucao": "O *gatekeeper* (editor, pauteiro) filtra o oceano de acontecimentos: ele decide o que é relevante para entrar no jornal e o que é relegado ao esquecimento da não notícia."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Analise a seguinte oração em uma matéria policial:\n'O suspeito, que já possuía três passagens por furto qualificado, foi detido pelas autoridades em um bairro periférico.'\nO trecho intercalado 'que já possuía três passagens por furto qualificado' opera discursivamente como:",
        "alternativas": {
            "a": "Um elemento de pré-julgamento que constrói a imagem de culpabilidade prévia do suspeito perante a opinião pública antes do julgamento formal.",
            "b": "Um elogio sincero à capacidade de regeneração moral do indivíduo perante a comunidade de vizinhos.",
            "c": "Uma oração subordinada adverbial condicional que anula a necessidade de processo judicial legal.",
            "d": "Um dado puramente meteorológico sobre as condições de temperatura no momento da prisão civil.",
            "e": "Um erro de sintaxe por inclusão de pronome relativo sem antecedente substantivo expresso."
        },
        "gabarito": "a",
        "resolucao": "Mencionar antecedentes policiais de um mero 'suspeito' ancora a leitura na presunção tácita de culpa: induz o leitor a crer que, se ele já praticou furtos no passado, certamente é culpado no presente."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A 'reportagem multimídia' veiculada em portais de jornalismo digital na internet caracteriza-se pela convergência de:",
        "alternativas": {
            "a": "Texto verbal escrito, hiperlinks contextuais, galerias fotográficas, áudios/podcasts e infográficos interativos em uma mesma narrativa.",
            "b": "Apenas texto em preto e branco sem nenhum tipo de link para evitar distrações do leitor da página.",
            "c": "Transmissões de rádio amador captadas por antenas parabólicas instaladas no telhado da residência.",
            "d": "Páginas impressas em papel de alta gramatura enviadas pelo correio aos assinantes trimestrais.",
            "e": "Imagens estáticas gravadas em fitas de vídeo cassete analógicas da década de 1980."
        },
        "gabarito": "a",
        "resolucao": "O ciberjornalismo explora a multimodalidade: texto, imagem estática e em movimento, som, dados interativos e hiperlinks somam-se para enriquecer a experiência de compreensão do leitor imersivo."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Em relação à ética jornalística, o que é o 'sensacionalismo' (ou imprensa marrom)?",
        "alternativas": {
            "a": "A espetacularização exagerada da violência, do sofrimento humano e da intimidade alheia com o objetivo mesquinho de atrair audiência e cliques fáceis.",
            "b": "A apuração criteriosa de dados econômicos com auxílio de softwares de auditoria fiscal de bancos.",
            "c": "A publicação de ensaios filosóficos sobre a beleza da literatura clássica universal da antiguidade.",
            "d": "A utilização de tinta de cor marrom para imprimir os títulos principais de jornais populares de bairro.",
            "e": "A contratação exclusiva de jornalistas que tenham conquistado medalhas em olimpíadas esportivas."
        },
        "gabarito": "a",
        "resolucao": "O sensacionalismo mercantiliza a dor e o escândalo: deforma a função social da imprensa, apelando para o mórbido, o bizarro e a violação da dignidade humana para inflar números de audiência."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O valor-notícia da 'negatividade' (frequente na cobertura cotidiana) explica por que fatos como tragédias, acidentes, escândalos de corrupção e crises econômicas:",
        "alternativas": {
            "a": "Ganham mais espaço e destaque na mídia do que realizações pacíficas cotidianas, pois rupturas dramáticas da ordem possuem maior apelo de noticiabilidade.",
            "b": "São censurados compulsoriamente pelas leis de imprensa para não abalar a saúde mental dos leitores.",
            "c": "Só podem ser noticiados uma única vez a cada cinco anos civis de acordo com o código eleitoral.",
            "d": "Não despertam nenhum interesse do público leitor que prefere comprar jornais sem manchetes.",
            "e": "São proibidos em países que assinaram a declaração universal dos direitos humanos fundamentais."
        },
        "gabarito": "a",
        "resolucao": "Como diz o aforismo jornalístico clássico: 'Quando um cachorro morde um homem, não é notícia; quando um homem morde um cachorro, é notícia'. Eventos negativos rompem o fluxo normal da vida, tornando-se hipersensíveis."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Considere o uso de advérbios de modo e adjetivos expressivos nesta frase de matéria jornalística:\n'O ministro justificou arrogantemente sua decisão antipopular durante um evento fechado.'\nAvalie a adequação desse período aos princípios da notícia informativa formal:",
        "alternativas": {
            "a": "O período transgride a convenção da notícia informativa ao emitir juízos de valor subjetivos ('arrogantemente', 'antipopular') que pertencem ao artigo de opinião ou editorial.",
            "b": "A frase é exemplar e deve ser adotada como modelo de neutralidade objetiva em todos os manuais de redação.",
            "c": "O repórter agiu com perfeição por transcrever o que a maioria dos eleitores de oposição pensava no momento.",
            "d": "O texto apresenta erro gramatical por usar um advérbio de modo antes de uma locução prepositiva de tempo.",
            "e": "A matéria deve ser premiada com o Prêmio Pulitzer de reportagem investigativa internacional."
        },
        "gabarito": "a",
        "resolucao": "Em textos estritamente noticiosos, termos opinativos e adjetivos moralizantes ('arrogantemente', 'antipopular') violam a objetividade informativa referencial, revelando opinião disfarçada."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O 'ombudsman' (ou ouvidor de imprensa) existente em alguns grandes jornais e emissoras de comunicação tem como atribuição institucional:",
        "alternativas": {
            "a": "Criticar publicamente os erros, desvios éticos e imprecisões do próprio veículo em que trabalha, acolhendo as queixas dos leitores com autonomia editorial.",
            "b": "Aumentar os lucros comerciais da empresa atraindo novos patrocinadores do mercado financeiro.",
            "c": "Censurar matérias de jovens repórteres que não concordem com o governo do município sede do jornal.",
            "d": "Distribuir prêmios em dinheiro aos leitores que enviarem cartas contendo elogios aos diretores.",
            "e": "Representar os jornalistas perante os tribunais trabalhistas em disputas de aumento salarial."
        },
        "gabarito": "a",
        "resolucao": "O ombudsman é a consciência crítica interna do jornal: pago pela empresa com estabilidade para criticar as próprias falhas da publicação, garantindo transparência perante os assinantes."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A 'infografia' (ou jornalismo visual de dados) desempenha papel estratégico na arquitetura das notícias contemporâneas porque:",
        "alternativas": {
            "a": "Traduz conjuntos complexos de dados, processos geográficos ou sequências históricas em esquemas visuais claros e de apreensão rápida.",
            "b": "Substitui a necessidade de redação de qualquer palavra em língua portuguesa em todo o caderno de jornal.",
            "c": "Serve apenas como enfeite decorativo colorido para diminuir a quantidade de papel impresso pela gráfica.",
            "d": "É permitida apenas em revistas em quadrinhos voltadas ao público infantil de ensino fundamental.",
            "e": "Obriga o leitor a realizar cálculos matemáticos com lápis e borracha para descobrir a notícia."
        },
        "gabarito": "a",
        "resolucao": "Infográficos integram semiótica visual e verbal: mapas de rotas, gráficos de barras e esquemas de cortes de máquinas tornam acessíveis dados numéricos densos que seriam maçantes em texto corrido."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Em uma investigação sobre trabalho escravo contemporâneo em fazendas do interior, o repórter utiliza a técnica da 'imersão':",
        "alternativas": {
            "a": "Vivencia de perto a rotina dos trabalhadores e das comunidades, observando as dinâmicas sociais in loco para além dos relatórios oficiais de gabinete.",
            "b": "Mergulha em piscinas olímpicas com aparelhos de respiração submarina para treinar a capacidade pulmonar.",
            "c": "Inventa nomes fictícios de fazendas que não existem no mapa geográfico nacional do território.",
            "d": "Passa a noite inteira acordado jogando jogos eletrônicos na sala da redação do jornal de notícias.",
            "e": "Exige que os fiscais do trabalho paguem as despesas de sua viagem aérea em primeira classe."
        },
        "gabarito": "a",
        "resolucao": "O jornalismo de imersão (escola clássica de Euclides da Cunha, John Reed e Truman Capote) exige que o repórter pise a terra, veja as condições materiais reais e sinta o pulso dos fatos no local."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A expressão 'espiral do silêncio', teoria da comunicação formulada por Elisabeth Noelle-Neumann, estabelece que indivíduos que percebem que sua opinião é minoritária na mídia tendem a:",
        "alternativas": {
            "a": "Calar-se e omitir seu ponto de vista em público por medo do isolamento social, fazendo com que a opinião majoritária aparente ser unânime.",
            "b": "Comprar canais de televisão abertos para transmitir seus pensamentos durante vinte e quatro horas diárias.",
            "c": "Gritar em megafones no meio da rua para forçar os pedestres a concordarem com suas ideias políticas.",
            "d": "Escrever cartas em línguas estrangeiras arcaicas endereçadas aos juízes dos tribunais federais de justiça.",
            "e": "Desistir voluntariamente de utilizar aparelhos de telefone móvel e computadores com acesso à internet."
        },
        "gabarito": "a",
        "resolucao": "A 'espiral do silêncio' demonstra o poder formador da mídia: ao projetar uma determinada visão como amplamente majoritária, desencoraja as vozes dissidentes a se manifestarem, ampliando o silêncio de quem pensa diferente."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Em matérias que cobrem o mercado imobiliário e a habitação urbana, a escolha do termo 'ocupação' em oposição a 'invasão' reflete:",
        "alternativas": {
            "a": "Enquadramentos discursivos e políticos contrastantes: 'ocupação' vincula o ato à reivindicação de moradia digna, enquanto 'invasão' vincula o ato a crime contra a propriedade privada.",
            "b": "Mero erro de digitação involuntário cometido pelos operadores de teleprompter da emissora de televisão.",
            "c": "Uma regra gramatical de concordância nominal obrigatória prevista no acordo ortográfico vigente.",
            "d": "A decisão judicial de anulação de todas as certidões de nascimento registradas naquele município.",
            "e": "A inexistência de qualquer diferença de sentido entre os dois vocábulos na língua portuguesa."
        },
        "gabarito": "a",
        "resolucao": "A batalha das palavras é o centro do enquadramento: 'invasão' é a linguagem policial/proprietária que criminaliza; 'ocupação' é a linguagem dos movimentos sociais que destaca o direito constitucional à moradia."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O 'Código de Ética dos Jornalistas Brasileiros' estabelece como dever fundamental da profissão:",
        "alternativas": {
            "a": "A checagem rigorosa da veracidade das informações, o respeito ao direito de resposta e a rejeição categórica a qualquer forma de censura prévia.",
            "b": "A obediência cega a todas as ordens e vontades políticas dos prefeitos e governadores de plantão.",
            "c": "A proibição de entrevistar pessoas que não tenham concluído cursos de graduação em faculdades privadas.",
            "d": "A obrigação de publicar apenas fotografias coloridas de flores e paisagens durante as edições de fim de ano.",
            "e": "A cobrança de valores em dinheiro para emitir certidões de boa conduta moral aos cidadãos noticiados."
        },
        "gabarito": "a",
        "resolucao": "O código de ética profissional da categoria vincula o exercício do jornalismo à busca da verdade factual, ao interesse público da informação e ao respeito aos direitos humanos."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Na diagramação de uma página de jornal ou portal de internet, o uso de 'olho de texto' (frase destacada em fonte grande no meio da coluna) serve para:",
        "alternativas": {
            "a": "Chamar a atenção visual do leitor para uma declaração ou dado de alto impacto e quebrar a monotonia de blocos longos de leitura.",
            "b": "Substituir a necessidade de inclusão de título principal e de data de publicação na capa do periódico.",
            "c": "Identificar o número do registro civil do fotógrafo que capturou as imagens da matéria jornalística.",
            "d": "Obrigar o leitor a consultar imediatamente um oftalmologista para verificação de acuidade visual.",
            "e": "Impedir que pessoas com deficiência auditiva tenham acesso às informações veiculadas na página."
        },
        "gabarito": "a",
        "resolucao": "O olho (ou puxada) cumpre função de design e sedução de leitura: quebra a massa cinzenta de texto corrido e fisga o leitor com uma frase forte que estimula a continuidade da leitura."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A respeito do 'jornalismo de dados' (Data Journalism), qual é a sua contribuição contemporânea para a reportagem investigativa?",
        "alternativas": {
            "a": "A análise computacional de grandes bases de dados públicos (Big Data), cruzando informações de receitas, despesas e contratos para revelar desvios ocultos.",
            "b": "A substituição total de repórteres humanos por computadores que inventam histórias de ficção em formato de poesia.",
            "c": "A obrigação de que todos os leitores sejam formados em ciências da computação e engenharia de software.",
            "d": "A proibição expressa de usar fotografias de pessoas reais em reportagens sobre investimentos federais.",
            "e": "O cancelamento de todas as matérias sobre saúde pública para focar unicamente no preço de peças de automóveis."
        },
        "gabarito": "a",
        "resolucao": "O jornalismo de dados democratizou a investigação de grandes esquemas: cruzando bases de dados do Portal da Transparência, Receita Federal e tribunais de contas, jornalistas desvendam corrupção que antes ficava invisível."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "O 'Lead de Suspense' (ou lead narrativo), frequente em grandes reportagens literárias, diferencia-se do 'Lead Clássico' de notícia porque:",
        "alternativas": {
            "a": "Começa descrevendo uma cena dramática, um detalhe sensorial ou uma ação em andamento para envolver o leitor, postergando o resumo fático para o segundo parágrafo.",
            "b": "Recusa o uso de verbos flexionados no modo indicativo em todos os períodos do texto dissertativo.",
            "c": "É utilizado apenas em matérias esportivas que relatam partidas de futebol disputadas sem torcida nos estádios.",
            "d": "Comete deliberadamente erros de ortografia para criar um enigma de mistério na mente dos examinadores.",
            "e": "Exige que o leitor pague quantias adicionais em dinheiro para poder ler o restante da página de jornal."
        },
        "gabarito": "a",
        "resolucao": "No jornalismo narrativo e literário, o lead começa como um conto: pinta a cena, ambienta a atmosfera e captura os sentidos do leitor, para só depois entregar os dados convencionais de quem e onde."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em 2 Etapas Obrigatórias
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Considere a análise discursiva de duas manchetes de grandes portais sobre a divulgação de dados do Produto Interno Bruto (PIB):\nPortal A: 'PIB avança 2,9% no ano e surpreende economistas, impulsionado pela safra recorde do agronegócio.'\nPortal B: 'Apesar de alta de 2,9% puxada pelo campo, indústria estagna e consumo das famílias desacelera no fim do ano.'\nAnalise como os operadores argumentativos e a hierarquia temática operam o enquadramento em cada veículo.",
        "alternativas": {
            "a": "O Portal A constrói um enquadramento celebratório ancorado no verbo 'avançar' e na 'safra recorde', enquanto o Portal B utiliza o operador concessivo 'Apesar de' para direcionar a atenção do leitor para as fragilidades estruturais da indústria e do consumo familiar.",
            "b": "Ambos os portais mentiram e divulgaram dados econômicos falsos que foram desmentidos pelo Banco Central no dia seguinte.",
            "c": "O Portal A cometeu infração gramatical grave por empregar o verbo avançar em sentido figurado econômico.",
            "d": "O Portal B adotou uma postura totalmente neutra e matemática desprovida de qualquer recurso linguístico interpretativo.",
            "e": "A divergência comprova que os dois veículos pertencem ao mesmo partido político de oposição parlamentar."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o enquadramento do Portal A: a manchete seleciona o número positivo (2,9%), usa léxico triunfante ('avança', 'surpreende', 'safra recorde'), construindo um clima de otimismo e sucesso econômico.\n- **Etapa 2:** Analisar o enquadramento do Portal B: a conjunção concessiva 'Apesar de alta...' rebaixa o número positivo para o plano secundário, colocando o holofote principal sobre a estagnação fabril e a queda do consumo, revelando a parcialidade constitutiva da linguagem."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Leia o seguinte trecho de uma reportagem investigativa sobre contaminação por agrotóxicos em escolas rurais:\n'O laudo emitido pela Universidade Federal comprovou a presença de glifosato na água da torneira em níveis quatro vezes superiores ao limite tolerado pela lei. Procurada insistentemente por telefone e correio eletrônico ao longo de cinco dias úteis, a diretoria da fazenda vizinha limitou-se a enviar uma nota seca afirmando que 'todas as aplicações respeitam a legislação em vigor', recusando-se a responder aos questionamentos específicos da equipe de reportagem.'\nSob a ótica do rigor deontológico e da retórica jornalística, o procedimento do repórter demonstra:",
        "alternativas": {
            "a": "Cumprimento exemplar do dever de concessão de direito de resposta com registro objetivo da recusa e da resposta genérica da fonte acusada, preservando a transparência pública do processo de apuração.",
            "b": "Violação do código de ética ao citar o nome da substância química glifosato sem autorização da empresa química multinacional.",
            "c": "Conduta desleal que prejudica a imagem dos produtores rurais sem apresentar nenhuma comprovação laboratorial válida.",
            "d": "Erro metodológico insanável decorrente da insistência em procurar a fonte por correio eletrônico em vez de pombos correios.",
            "e": "Abandono da profissão jornalística para atuar como advogado de acusação em processo criminal estadual."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar o protocolo ético do contraditório: a matéria deu prazo amplo e razoável (5 dias úteis, múltiplos canais) para que a empresa apresentasse seus esclarecimentos e defesas.\n- **Etapa 2:** Registrar a resposta da fonte com transparência: quando a fonte opta por uma nota genérica e foge das perguntas, o dever do jornalista ético é transcrever a nota fielmente e relatar que a empresa se recusou a responder às perguntas técnicas."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Miquel Rodrigo Alsina, em sua obra clássica 'A Construção da Notícia', divide o processo produtivo do jornalismo em três fases: 1) Produção (seleção de acontecimentos); 2) Circulação (difusão do produto); 3) Reconhecimento (leitura e decodificação pelo público). A respeito da fase de PRODUÇÃO, o autor demonstra que a notícia:",
        "alternativas": {
            "a": "Não é um espelho passivo que reflete o mundo, mas o resultado de um complexo processo de fabricação social mediado por rotinas de trabalho, valores-notícia e ideologias institucionais.",
            "b": "É a cópia fotográfica exata da realidade espiritual cósmica garantida pela honestidade inata dos seres humanos.",
            "c": "Resulta unicamente da vontade arbitrária e autoritária dos entregadores de jornal matutinos de cada bairro.",
            "d": "Não possui nenhuma ligação com acontecimentos reais, tratando-se de obras de ficção poética criadas por poetas barrocos.",
            "e": "É decidida por sorteio eletrônico em que todos os fatos do mundo possuem exatamente a mesma probabilidade de publicação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a teoria ingênua do espelho (mirror theory): a notícia não 'reflete' a realidade como ela é; milhões de fatos ocorrem a cada segundo e apenas uma fração mínima é selecionada.\n- **Etapa 2:** Confirmar a tese construtivista de Alsina: o acontecimento é trabalhado, filtrado, reescrito segundo prazos (deadlines), espaço de página e valores da empresa, configurando uma verdadeira construção social da realidade."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Considere o uso de recursos de passivização sintática em matérias policiais:\nManchete 1: 'Policial militar atira e mata jovem desarmado durante abordagem em viela.'\nManchete 2: 'Jovem é morto por disparo de arma de fogo durante operação policial em comunidade.'\nSob o prisma da gramática discursiva e da responsabilidade da ação, a Manchete 2 opera qual efeito de sentido?",
        "alternativas": {
            "a": "Apassiva a vítima e apaga o agente causador do disparo por meio da voz passiva e da locução instrumental ('por disparo'), diluindo a responsabilidade direta do autor do tiro.",
            "b": "Acusa o policial militar de assassinato premeditado qualificado com pedido de prisão preventiva imediata.",
            "c": "Demonstra que a arma de fogo disparou de maneira mágica e autônoma sem a interferência de nenhum dedo humano.",
            "d": "Comete erro imperdoável de concordância verbal entre o particípio 'morto' e o substantivo 'jovem'.",
            "e": "Isenta a vítima de qualquer ligação com a comunidade onde residia desde a sua infância."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a sintaxe da Manchete 1: voz ativa ('Policial atira e mata'), colocando o agente da ação no papel temático de sujeito da oração.\n- **Etapa 2:** Analisar a sintaxe da Manchete 2: voz passiva com apagamento ou dispersão causal ('Jovem é morto por disparo...'), transformando a morte em evento quase acidental e diminuindo o peso da responsabilidade institucional do Estado."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Em uma reportagem de fôlego sobre a crise dos povos indígenas isolados na Amazônia, o jornalista utiliza dados de satélite do Inpe, depoimentos de antropólogos e declarações em áudio de lideranças indígenas locais traduzidas por intérpretes da Funai. Essa estratégia de confluência investigativa visa:",
        "alternativas": {
            "a": "Promover a triangulação metodológica de fontes (dados técnicos, perícia acadêmica e a voz viva dos sujeitos afetados), conferindo solidez probatória inatacável à narrativa jornalística.",
            "b": "Criar confusão mental nos leitores para impedir que as pessoas compreendam a gravidade da situação florestal.",
            "c": "Atribuir a autoria da reportagem exclusivamente aos satélites que orbitam a atmosfera terrestre.",
            "d": "Isentar o repórter do dever de viajar até a região para verificar in loco as pistas fornecidas.",
            "e": "Fazer campanha publicitária gratuita para as empresas que fabricam sensores fotográficos de satélites."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o conceito de 'triangulação de fontes': consiste em cruzar dados quantitativos oficiais (Inpe) com análise técnica de especialistas (antropólogos) e a vivência direta dos atingidos (indígenas).\n- **Etapa 2:** Avaliar a blindagem contra contestações: a triangulação assegura que a matéria não dependa de uma única fonte ou versão, garantindo o mais elevado padrão de rigor investigativo da imprensa de referência."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP04",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A respeito do fenômeno do 'jornalismo declaratório' (ou jornalismo de aspas), teóricos da comunicação criticam essa prática cotidiana porque ela:",
        "alternativas": {
            "a": "Limita-se a reproduzir passivamente as declarações de autoridades sem checar a veracidade dos dados ou investigar a realidade dos fatos, transformando a imprensa em mero megafone de versões oficiais.",
            "b": "Exige que os jornalistas declarem seus bens patrimoniais à Receita Federal a cada nova edição impressa.",
            "c": "Proíbe que os entrevistados utilizem pronomes de tratamento formal durante entrevistas coletivas.",
            "d": "Obriga a equipe de reportagem a transcrever todas as declarações em línguas indígenas originárias.",
            "e": "Resulta sempre na premiação máxima do veículo em festivais internacionais de literatura contemporânea."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o vício do jornalismo declaratório: o repórter ouve o Político A que diz 'o hospital está ótimo', ouve o Político B que diz 'o hospital está em ruínas', publica as duas frases e acha que cumpriu o dever de neutralidade.\n- **Etapa 2:** Apontar a falha crítica: jornalismo de verdade não é dizer quem falou o que; é ir até o hospital, checar se há remédios e leitos e confrontar as declarações com a realidade factual comprovada."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Analise a escolha dos verbos introcessores de discurso nos seguintes fragmentos:\nTexto X: 'O advogado do réu pontuou que o cliente agiu em legítima defesa.'\nTexto Y: 'O advogado do réu insistiu em sustentar que o cliente agiu em legítima defesa.'\nA expressão verbal 'insistiu em sustentar' introduz no Texto Y qual modulação implícita?",
        "alternativas": {
            "a": "Um efeito de teimosia estéril ou de tese fragilizada, sugerindo ao leitor que o defensor repete um argumento pouco crível diante do peso das evidências contrárias.",
            "b": "Uma homenagem sincera à coragem e ao brilhantismo jurídico do defensor perante os jurados do tribunal.",
            "c": "A certeza jurídica absoluta de que o réu será inocentado pelo júri popular por unanimidade de votos.",
            "d": "Um erro de colocação pronominal em períodos compostos por subordinação adjetiva explicativa.",
            "e": "Uma declaração de apoio financeiro do jornal aos honorários profissionais do escritório de advocacia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Comparar 'pontuou' com 'insistiu em sustentar': a perífrase com o verbo 'insistir' carrega uma conotação discursiva negativa de perseverança cega ou obstinação inútil.\n- **Etapa 2:** Evidenciar a quebra de neutralidade: o jornalista não apenas relata a defesa; ele emite uma avaliação velada que enfraquece a credibilidade da tese do advogado perante o auditório leitor."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Considere o caso histórico da 'Escola Base' (São Paulo, 1994), onde proprietários de uma escola infantil foram acusados de abuso sexual por policiais, amplamente linchados pelas manchetes sensacionalistas da imprensa e, meses depois, a investigação provou que eram totalmente inocentes.\nEsse caso tornou-se símbolo máximo nos cursos de jornalismo para alertar sobre os perigos da:",
        "alternativas": {
            "a": "Ausência de checagem independente de dados, dependência cega e acrítica de fontes policiais e condenação midiática prévia baseada no sensacionalismo desenfreado.",
            "b": "Utilização indevida de computadores conectados à internet durante as aulas de alfabetização escolar.",
            "c": "Cobrança de mensalidades escolares acima do teto estipulado pelo Ministério da Fazenda.",
            "d": "Publicação de matérias jornalísticas sem a inclusão de ilustrações coloridas desenhadas por crianças.",
            "e": "Contratação de professores que não possuíam diploma de licenciatura plena em pedagogia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Recordar a tragédia da Escola Base: a imprensa embarcou na versão precipitada de um delegado, destruiu a reputação, a escola e a vida física e psíquica de pessoas inocentes sem checar laudos periciais.\n- **Etapa 2:** Extrair a lição ética permanente: a pressa pelo 'furo' e a sede de linchamento moral violam o mandamento sagrado da presunção de inocência e da checagem cética de todas as fontes oficiais."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "No livro 'Estrutura da Notícia', Nilson Lage conceitua o 'sub-lead' (ou segundo parágrafo da notícia) como a unidade textual encarregada de:",
        "alternativas": {
            "a": "Ampliar, explicar ou detalhar os elementos essenciais apresentados de forma condensada no lead inicial, servindo de ponte para o corpo da matéria.",
            "b": "Publicar a tabela de classificação de campeonatos de futebol do final de semana esportivo.",
            "c": "Apresentar a assinatura completa com pseudônimo do jornalista redator da reportagem.",
            "d": "Encerrar a matéria com uma pergunta em aberto deixando o leitor sem nenhuma resposta concreta.",
            "e": "Fazer propaganda de aparelhos de televisão de alta definição fabricados por empresas multinacionais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a mecânica da pirâmide invertida segundo Nilson Lage: o lead condensa a informação máxima em um ou dois períodos curtos.\n- **Etapa 2:** Definir o papel do sub-lead: o sub-lead desdobra o que o lead apenas enunciou (como o evento se desdobrou, as primeiras declarações da autoridade), garantindo fluidez e transição harmoniosa para os detalhes subsequentes."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A respeito do 'enquadramento por equivalência' e do 'enquadramento por ênfase', assinale a opção que ilustra corretamente o enquadramento por ÊNFASE:",
        "alternativas": {
            "a": "Uma reportagem sobre a crise hídrica foca quase que exclusivamente no sofrimento de pequenos agricultores familiares que perderam suas safras, deixando em segundo plano a discussão sobre tarifas de energia elétrica.",
            "b": "Um texto apresenta exatamente o mesmo dado numérico dizendo 'taxa de sucesso de 90%' em um parágrafo e 'taxa de falha de 10%' em outro.",
            "c": "Um jornal decide publicar a previsão do tempo na última página e os resultados das loterias na penúltima página.",
            "d": "O repórter transcreve a receita completa de um prato típico regional sem fazer nenhuma alteração de palavras.",
            "e": "A emissora de rádio toca a mesma música instrumental de abertura em todos os programas diários."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Distinguir os tipos de enquadramento (Kahneman e Tversky / Entman): enquadramento por equivalência usa formatos lógicos idênticos (90% sobrevive vs 10% morre).\n- **Etapa 2:** Definir o enquadramento por ênfase: o jornalista seleciona um subconjunto de considerações (o drama humano do agricultor) para torná-lo predominante na mente do público, eclipsando outros aspectos possíveis da questão."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP04",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Considere o seguinte recurso retórico em um lead de jornalismo literário assinado por Eliane Brum:\n'O menino não sabia que a morte tinha o formato de uma bala perdida. Corria atrás da pipa de papel de seda quando o ferro quente atravessou a tarde e silenciou o seu riso na calçada da favela.'\nSob o prisma estilístico e tipológico, esse fragmento caracteriza-se por:",
        "alternativas": {
            "a": "Transgredir a frieza burocrática da pirâmide invertida tradicional para humanizar a tragédia social por meio de recursos líricos, foco na subjetividade da vítima e alta voltagem estética.",
            "b": "Constituir um boletim de ocorrência policial formal redigido por um escrivão da delegacia de homicídios.",
            "c": "Apresentar dados estatísticos orçamentários sobre os gastos do governo com a compra de munições bélicas.",
            "d": "Fazer apologia à violência armada incentivando que crianças abandonem a escola para empinar pipas.",
            "e": "Cometer erro grave de ortografia na escrita da palavra calçada que deveria ser grafada com dois esses."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar os traços do jornalismo literário/narrativo: recusa o lead seco ('Uma criança de 8 anos foi morta ontem...') e investe na densidade humana ('o ferro quente atravessou a tarde').\n- **Etapa 2:** Reconhecer a função social da forma estética: transformar o número estatístico em vida arrancada devolve a dignidade e a humanidade às vítimas da violência urbana, comovendo e provocando reflexão cidadã profunda."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Em relação à regulação constitucional da comunicação social no Brasil (CF/88, Artigos 220 a 224), a Carta Magna estabelece expressamente que:",
        "alternativas": {
            "a": "É vedada toda e qualquer censura de natureza política, ideológica e artística, sendo a manifestação do pensamento e a informação jornalística livres de embaraço legal, observado o disposto na Constituição.",
            "b": "O governo federal tem autoridade prévia para aprovar ou proibir todas as matérias jornalísticas antes de sua publicação.",
            "c": "As empresas de comunicação pertencentes a estrangeiros podem controlar 100% das emissoras de rádio e TV aberta no país.",
            "d": "Os jornalistas são obrigados a submeter suas matérias à revisão dos comandantes das forças armadas da nação.",
            "e": "A imprensa escrita tradicional deve pagar impostos dobrados para cada notícia crítica veiculada sobre deputados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Consultar o texto do Artigo 220 da CF/88: 'A manifestação do pensamento, a criação, a expressão e a informação, sob qualquer forma, processo ou veículo não sofrerão qualquer restrição... É vedada toda e qualquer censura de natureza política, ideológica e artística'.\n- **Etapa 2:** Confirmar o marco democrático: a liberdade de imprensa é garantia pétrea do Estado de Direito contra o retorno da censura prévia da ditadura militar."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "No modelo de análise de enquadramentos de Robert Entman (1993), 'enquadrar é selecionar alguns aspectos de uma realidade percebida e torná-los mais salientes em um texto comunicativo, de modo a promover uma particular definição do problema, interpretação causal, avaliação moral e/ou recomendação de tratamento'. Quando a imprensa enquadra o desmatamento na Amazônia como 'questão de soberania e segurança de fronteira', ela tende a induzir o leitor a:",
        "alternativas": {
            "a": "Ver as fiscalizações ambientais e denúncias de ONGs internacionais com desconfiança nacionalista, priorizando a ocupação militar sobre a preservação ecológica.",
            "b": "Exigir a doação gratuita da floresta amazônica para organismos financeiros multilaterais internacionais.",
            "c": "Considerar que o clima do planeta Terra não possui nenhuma relação com a queima de florestas tropicais.",
            "d": "Substituir o plantio de árvores nativas pela criação de tanques de criação de peixes ornamentais marinhos.",
            "e": "Declarar que todos os indígenas da região são cidadãos de nacionalidade estrangeira européia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Aplicar as 4 funções de Entman (definição do problema, causa, julgamento moral e solução): enquadrar como 'ameaça à soberania' muda a causa — a ameaça não é a grilagem ilegal de terras, mas 'os estrangeiros de olho nas riquezas'.\n- **Etapa 2:** Prever o efeito cognitivo: o leitor é induzido a apoiar a militarização da área e a hostilizar ativistas ecológicos, demonstrando como o *frame* determina o julgamento político do público."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Analise a estratégia de 'adjetivação invisível' ou dissimulada no seguinte período de matéria factual:\n'A pacata e ordeira cidade do interior viu sua rotina rompida por ruidosos manifestantes que protestavam contra o projeto de lei da câmara municipal.'\nOs adjetivos 'pacata' e 'ordeira' contrapostos a 'ruidosos' constroem discursivamente:",
        "alternativas": {
            "a": "Uma simpatia ideológica prévia pela cidade tradicional em oposição aos manifestantes, caracterizados sutilmente como agentes invasores de desordem e perturbação.",
            "b": "Uma homenagem lírica e neutra à beleza arquitetônica das praças históricas do município interiorano.",
            "c": "Um dado puramente acústico medido por aparelhos de decibéis calibrados pelo corpo de bombeiros militar.",
            "d": "Um erro imperdoável de ortografia pela presença da consoante 'r' na raiz das palavras adjetivas empregadas.",
            "e": "A comprovação de que o repórter é natural da cidade onde ocorreu o protesto e reside no mesmo bairro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a contraposição semântica: de um lado, 'pacata e ordeira' (termos de carga valorativa positiva e acolhedora); de outro, 'ruidosos manifestantes' (carga pejorativa de barulho incômodo).\n- **Etapa 2:** Desvelar a ideologia da frase: mesmo sem emitir uma opinião explícita em 1ª pessoa, a seleção lexical opera o enquadramento contra o protesto, provando que a adjetivação nunca é neutra."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A respeito do 'jornalismo colaborativo' (ou jornalismo cidadão) nas plataformas digitais contemporâneas, assinale a opção que atesta suas potencialidades e seus riscos:",
        "alternativas": {
            "a": "Potencializa a agilidade e a pluralidade de registros em tempo real por cidadãos com celulares, mas traz o risco de circulação de desinformação sem checagem profissional e sem rigor ético de verificação.",
            "b": "Extinguiu definitivamente a necessidade de formação acadêmica e de existência de veículos de imprensa profissional no planeta.",
            "c": "É proibido no Brasil por portarias do Ministério das Comunicações sob pena de prisão imediata dos usuários.",
            "d": "Garante que 100% dos vídeos postados na internet sejam rigorosamente verdadeiros e periciados pela polícia científica.",
            "e": "Não possui qualquer impacto na produção de notícias das grandes emissoras de televisão e portais de notícias."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a força do cidadão-testemunha: vídeos de celulares gravam violência policial, desabamentos e protestos em locais onde não havia repórteres (agilidade e democratização da imagem).\n- **Etapa 2:** Ponderar os riscos: sem as rotinas de verificação, checagem cruzada e código de ética da profissão, o material bruto pode ser manipulado, descontextualizado ou falsificado, exigindo curadoria profissional."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP04",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Considere o seguinte trecho de reportagem sobre inteligência artificial no diagnóstico médico:\n'Em testes clínicos conduzidos pelo Hospital das Clínicas, o algoritmo alcançou 94% de precisão na detecção precoce de nódulos pulmonares em tomografias, superando a média de 88% de médicos residentes. Médicos seniores ouvidos pela reportagem ponderam, contudo, que o software não substitui a sensibilidade clínica na avaliação integral do paciente e na decisão do tratamento.'\nO parágrafo destaca-se pelo equilíbrio deontológico porque:",
        "alternativas": {
            "a": "Apresenta o avanço tecnológico embasado em dados comparativos concretos, mas tempera o otimismo ingênuo com a ponderação prudente da experiência médica sênior sobre a relação humana.",
            "b": "Comete agressão moral contra os médicos residentes ao divulgar dados comparativos de testes clínicos.",
            "c": "Proíbe a utilização de aparelhos de tomografia computadorizada em hospitais públicos do território nacional.",
            "d": "Substitui a apuração dos fatos por declarações publicitárias pagas pelas corporações criadoras do software.",
            "e": "Apresenta contradição lógica insanável que anula a validade acadêmica do periódico onde foi veiculado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a primeira parte do texto: traz o dado empírico factual (94% vs 88%), reconhecendo a eficácia da ferramenta tecnológica na triagem de imagens.\n- **Etapa 2:** Analisar a segunda parte: traz a voz prudente dos especialistas seniores, alertando que medicina é mais que escanear pixels — envolve escuta empática e decisão clínica integral, oferecendo uma cobertura madura e sem oba-oba sensacionalista."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "No livro 'Teorias do Jornalismo', Nelson Traquina identifica o paradigma da 'Nova Sociologia da Notícia' (Newsmaking), que investiga:",
        "alternativas": {
            "a": "Como as rotinas burocráticas e produtivas das redações (horários de fechamento, hierarquia de chefias, divisões de editorias) moldam diretamente a forma e o conteúdo das notícias veiculadas.",
            "b": "O comportamento dos animais silvestres em cativeiro quando expostos a câmeras de televisão de alta definição.",
            "c": "A velocidade máxima permitida aos motoboys durante a entrega de exemplares impressos de jornais de domingo.",
            "d": "O tipo de fibra de celulose ideal para a fabricação de papel jornal resistente à umidade amazônica.",
            "e": "As técnicas de memorização mnemônica utilizadas pelos primeiros oradores gregos da época clássica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a abordagem do *Newsmaking*: o foco não é a biografia do repórter individual, mas a 'fábrica da notícia' (rotinas, prazos fatais/deadlines, constrangimentos organizacionais).\n- **Etapa 2:** Consolidar a teoria: as notícias são como são não por conspiração, mas porque precisam ser produzidas todos os dias dentro de horários rígidos e limites de custos corporativos."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "Leia a comparação entre dois leads sobre a aprovação de uma nova lei ambiental:\nLead 1: 'Sob aplausos de ativistas, o Senado aprovou nesta quarta-feira o projeto que endurece penas para desmatamento ilegal.'\nLead 2: 'Apesar de fortes protestos do setor agropecuário, o Senado aprovou nesta quarta-feira o projeto que endurece penas para desmatamento ilegal.'\nEm relação ao 'ponto de observação' adotado pelo jornalista em cada texto, conclui-se que:",
        "alternativas": {
            "a": "O Lead 1 posicionou o holofote discursivo sobre a comemoração e a vitória dos ambientalistas, enquanto o Lead 2 colocou em evidência a insatisfação e a resistência dos produtores rurais.",
            "b": "Ambos os textos cometeram crime de calúnia ao afirmarem que senadores participaram de votações parlamentares.",
            "c": "O Lead 1 é falso e foi redigido por pessoas que não residem na capital federal da república.",
            "d": "O Lead 2 foi pago pela bancada ruralista para anular a validade jurídica da lei aprovada no congresso.",
            "e": "Não existe nenhuma diferença de perspectiva ou de enquadramento entre os dois textos apresentados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Observar os marcadores de abertura de cada lead: 'Sob aplausos de ativistas...' (enquadramento pró-meio ambiente e celebração) vs 'Apesar de fortes protestos do setor agropecuário...' (enquadramento no atrito com a produção rural).\n- **Etapa 2:** Confirmar a teoria do ponto de vista: o mesmo fato histórico (a votação no Senado) é perspectivado por lentes sociais divergentes, demonstrando a inescapável mediação subjetiva da cobertura jornalística."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A respeito do 'Direito de Resposta' previsto no Artigo 5º, inciso V, da Constituição Federal e regulado pela Lei nº 13.188/2015, assinale a opção correta:",
        "alternativas": {
            "a": "O direito de resposta é proporcional ao agravo, devendo ser veiculado no mesmo veículo, espaço, horário e destaque da matéria ofensiva ou errônea, de forma gratuita.",
            "b": "O direito de resposta autoriza a pessoa ofendida a invadir fisicamente os estúdios de televisão armada para interromper a programação.",
            "c": "O direito de resposta é restrito unicamente a governadores de estado e ministros de tribunais superiores de justiça.",
            "d": "O veículo de imprensa pode cobrar valores comerciais em dinheiro para publicar a resposta do cidadão injustiçado.",
            "e": "A publicação do direito de resposta isenta o veículo de responder a processos civis por danos morais na justiça comum."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Consultar o mandamento constitucional (CF/88, art. 5º, V): 'é assegurado o direito de resposta, proporcional ao agravo, além da indenização por dano material, moral ou à imagem'.\n- **Etapa 2:** Confirmar as regras da Lei 13.188/2015: a resposta deve ter o mesmo tamanho, espaço e horário em que a ofensa ocorreu, gratuitamente, garantindo a paridade de armas na esfera pública."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "noticia-reportagem-enquadramento-parcialidade",
        "enunciado": "A formação do 'leitor crítico' de notícias e reportagens, preconizada pelas diretrizes da BNCC para o Ensino Médio, exige do estudante a capacidade de:",
        "alternativas": {
            "a": "Comparar diferentes coberturas jornalísticas do mesmo fato, identificar os enquadramentos ideológicos, avaliar a consistência das fontes citadas e desconfiar da suposta neutralidade absoluta dos discursos da mídia.",
            "b": "Acreditar cegamente na primeira manchete que encontrar compartilhada em grupos de mensagens de aplicativos familiares.",
            "c": "Deixar de ler jornais e revistas informativas por considerá-los totalmente desprovidos de utilidade social no mundo moderno.",
            "d": "Memorizar o nome de todos os proprietários de emissoras de rádio do país sem analisar os conteúdos das matérias.",
            "e": "Apenas ler matérias que concordem integralmente com suas próprias crenças e preconceitos pessoais prévios."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Resgatar a competência leitora crítica da BNCC (EM13LP02 e EM13LP12): o estudante emancipado não engole passivamente versões prontas nem cai no cinismo de achar que 'tudo é mentira'.\n- **Etapa 2:** Confirmar a atitude analítica madura: o leitor culto cruza fontes, rastreia interesses institucionais, compreende que a linguagem constrói sentidos e sabe separar fatos demonstrados de enquadramentos tendenciosos."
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
    print(f"Distribuição de Gabarito Cap 31: {contagem}")
    
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "A Arquitetura do Jornalismo: Notícia, Reportagem Investigativa, Enquadramento e o Mito da Imparcialidade"')
    md.append('ebook_fonte: "em-lp-c31-obj1-noticia-reportagem-enquadramento-parcialidade.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP03, EM13LP04, EM13LP12"')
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
    md.append("- ALSINA, Miquel Rodrigo. A construção da notícia. Tradução de Carlos Bártolo. Petrópolis: Vozes, 2009.")
    md.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Ensino Médio. Brasília: MEC, 2018.")
    md.append("- CHARAUDEAU, Patrick. Discurso das mídias. Tradução de Angela M. S. Corrêa. São Paulo: Contexto, 2006.")
    md.append("- LAGE, Nilson. Estrutura da notícia. 5. ed. São Paulo: Ática, 2001.")
    md.append("- TRAQUINA, Nelson. Teorias do jornalismo: porque as notícias são como são. 2. ed. Florianópolis: Insular, 2005. v. 1.")
    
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
    draft_path = "temp_draft_lp_em_c31.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-31-campo-jornalistico-etica-noticia/ebooks/em-lp-c31-obj1-noticia-reportagem-enquadramento-parcialidade-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador oficial falhou com exit code {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 31 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()

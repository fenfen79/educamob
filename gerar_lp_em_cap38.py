# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 38: Gêneros Literários: Lírico, Épico/Narrativo, Dramático e as Formas Híbridas Contemporâneas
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
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A teoria clássica e a tradição dos estudos literários ocidentais consagraram a tríade fundamental dos gêneros literários constituída por:",
        "alternativas": {
            "a": "Gênero Lírico (subjetividade e estado de alma), Gênero Épico/Narrativo (ações no tempo e espaço com narrador) e Gênero Dramático (texto escrito para encenação teatral direta).",
            "b": "Artigo de Opinião, Reportagem Investigativa e Entrevista Jornalística de Televisão.",
            "c": "Receita Culinária, Manual de Instruções de Aparelhos e Bula de Medicamentos Farmacêuticos.",
            "d": "Certidão de Casamento, Escritura Pública de Imóveis e Sentença Judicial de Falência.",
            "e": "Tabela de Preços, Cupom Fiscal Eletrônico e Relatório Mensal de Faturamento de Varejo."
        },
        "gabarito": "a",
        "resolucao": "Desde Aristóteles e consagrada na estética clássica e moderna (como em Hegel), a literatura organiza-se tradicionalmente nos três gêneros fundamentais: o lírico (interioridade), o épico/narrativo (exterioridade em movimento) e o dramático (ação viva no palco)."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "O 'Gênero Lírico' caracteriza-se estrutural e discursivamente pela predominância de:",
        "alternativas": {
            "a": "Expressão da subjetividade e do mundo interior por meio de uma voz poética (o eu lírico), com ênfase na musicalidade verbal, no ritmo e no tempo presente psicológico.",
            "b": "Relatos de guerras internacionais travadas por impérios militares ao longo de séculos da antiguidade.",
            "c": "Instruções cirúrgicas minuciosas destinadas a médicos residentes de pronto-socorro.",
            "d": "Regulamentos de trânsito que estipulam limites de velocidade em estradas estaduais.",
            "e": "Formulários burocráticos de cadastramento de contas bancárias em agências postais."
        },
        "gabarito": "a",
        "resolucao": "O lírico centra-se no sentimento e no estado de alma: é a voz íntima do eu lírico que canta suas emoções, desejos e perplexidades diante da existência, unindo o verbo à cadência rítmica."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Em contraposição ao lírico, o 'Gênero Épico/Narrativo' destaca-se por centrar-se fundamentalmente em:",
        "alternativas": {
            "a": "Uma sucessão de acontecimentos e ações humanas desdobradas no tempo e no espaço, articuladas por uma voz intermediária (o narrador) e protagonizadas por personagens.",
            "b": "Um diálogo falado exclusivamente por atores em um palco sem a intervenção de nenhum narrador.",
            "c": "Um desabafo emotivo e confessional solitário sem qualquer relato de fatos exteriores da vida.",
            "d": "Anotações contábeis que registram despesas diárias de materiais de escritório escolar.",
            "e": "Listas de nomes de plantas medicinais organizadas em estrita ordem alfabética."
        },
        "gabarito": "a",
        "resolucao": "O épico e a narrativa tratam da ação exterior no mundo: contam uma história com início, meio e fim, situada em um tempo e lugar determinados e mediada pelo foco narrativo."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "O traço distintivo que individualiza o 'Gênero Dramático' em relação aos gêneros narrativo e lírico é o fato de que o texto dramático:",
        "alternativas": {
            "a": "Foi concebido fundamentalmente para a representação teatral direta por atores diante de uma plateia, dispensando a mediação de uma voz narrativa intermediária.",
            "b": "Deve ser cantado obrigatoriamente por corais infantis em cerimônias religiosas de batizado.",
            "c": "Ocupa no máximo três linhas impressas na primeira folha de um jornal matutino diário.",
            "d": "É escrito exclusivamente em algarismos romanos sem qualquer utilização do alfabeto moderno.",
            "e": "Proíbe expressamente a presença de diálogos falados entre as personagens da trama."
        },
        "gabarito": "a",
        "resolucao": "No gênero dramático, a ação acontece 'aqui e agora' diante dos nossos olhos: não há um narrador dizendo o que aconteceu no passado; as próprias personagens encarnam a ação através da fala e do corpo."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No texto dramático teatral, as indicações cênicas colocadas entre parênteses ou em itálico pelo dramaturgo (chamadas de 'Rubricas Cênicas' ou didascálias) têm como função técnica:",
        "alternativas": {
            "a": "Orientar a encenação, descrevendo a cenografia, a iluminação, os gestos, a entonação de voz e a movimentação dos atores no palco.",
            "b": "Ser lidas em voz alta pelos atores durante as apresentações como parte dos diálogos da peça.",
            "c": "Listar o preço cobrado pelos alfaiates para confeccionar os figurinos dos personagens teatrais.",
            "d": "Pedir desculpas aos espectadores por eventuais atrasos no início do espetáculo teatral.",
            "e": "Proibir que a plateia aplauda os atores ao término da encenação dramática."
        },
        "gabarito": "a",
        "resolucao": "As rubricas cênicas são instruções do autor para a equipe de teatro e para o leitor: indicam se a personagem chora, grita, se a luz apaga ou se a porta se fecha, desenhando a atmosfera visual e sonora."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Muitas pessoas confundem os termos 'Poema' e 'Poesia'. A teoria literária estabelece a distinção precisa indicando que:",
        "alternativas": {
            "a": "O poema é uma forma textual concreta estruturada em versos e estrofes, ao passo que a poesia é uma qualidade estética e expressiva que pode se manifestar em poemas, romances, fotos, pinturas e na própria vida.",
            "b": "O poema é escrito exclusivamente em língua estrangeira e a poesia é redigida em português formal.",
            "c": "A poesia é uma disciplina obrigatória de cursos de engenharia civil e o poema é um documento bancário.",
            "d": "Não existe absolutamente nenhuma diferença conceitual entre os dois vocábulos na língua portuguesa.",
            "e": "O poema deve ser queimado após a leitura e a poesia deve ser guardada em cofres de ferro fundido."
        },
        "gabarito": "a",
        "resolucao": "Poema é a estrutura física do texto (versos, estrofes); poesia é o estado de encantamento e densidade estética que transcende o gênero e pode pulsar em uma cena de cinema, numa escultura ou num romance."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "É fundamental não confundir 'Gênero Literário' com 'Tipologia Textual'. A distinção correta reside no fato de que:",
        "alternativas": {
            "a": "Os gêneros literários são categorias históricas e artísticas de criação (lírico, épico, dramático), enquanto as tipologias textuais são matrizes linguísticas gerais de organização do discurso (narrativa, descritiva, dissertativa, injuntiva).",
            "b": "As tipologias textuais só existem na literatura antiga e os gêneros literários foram criados no século vinte.",
            "c": "Os gêneros literários são tabelados em resoluções da polícia federal e as tipologias textuais são fiscais.",
            "d": "A tipologia textual refere-se à quantidade de folhas de papel utilizadas para imprimir um livro encadernado.",
            "e": "Não há qualquer distinção teórica entre gênero literário e tipologia textual na linguística moderna."
        },
        "gabarito": "a",
        "resolucao": "Tipologia é modo de composição verbal (descrever, narrar, dissertar); gênero é a forma cultural e histórica que acolhe essas tipologias (um romance narrativo pode conter passagens descritivas e reflexões líricas)."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A 'Escansão Poética' é o método de medição métrica dos versos. A regra de ouro da escansão poética determina que a contagem das sílabas poéticas deve:",
        "alternativas": {
            "a": "Encerrar-se obrigatoriamente na última sílaba tônica do verso, descartando todas as sílabas átonas que venham após ela.",
            "b": "Seguir exatamente a divisão silábica gramatical do dicionário com o uso de hifens separadores.",
            "c": "Contar apenas as vogais que possuam acento circunflexo ou til em sua grafia externa.",
            "d": "Somar todas as consoantes do verso e dividir o resultado final pelo número de palavras escritas.",
            "e": "Ignorar a sonoridade real das palavras e contar unicamente os espaços em branco entre as letras."
        },
        "gabarito": "a",
        "resolucao": "A métrica poética baseia-se no ritmo auditivo: conta-se até a última sílaba forte (tônica) do verso. As sílabas átonas finais que sobram não contam para o ritmo métrico (ex: em 'canto', conta-se até 'can')."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na escansão poética, o fenômeno sonoro da 'Elisão' (ou sinalefa) ocorre quando:",
        "alternativas": {
            "a": "A vogal final átona de uma palavra se funde foneticamente com a vogal inicial da palavra seguinte na emissão vocal, formando uma única sílaba métrica sonora.",
            "b": "O poeta esquece de digitar a última estrofe do poema antes de enviar os originais à gráfica.",
            "c": "O verso termina com uma palavra proparoxítona que possui mais de quatro sílabas gramaticais.",
            "d": "A rima entre duas palavras ocorre exclusivamente por meio do uso de consoantes oclusivas.",
            "e": "Todas as palavras de um período gramatical iniciam com a mesma letra maiúscula do alfabeto."
        },
        "gabarito": "a",
        "resolucao": "A elisão é a fusão rítmica das vogais na fala fluida: ao recitar 'De_amor', as duas vogais fundem-se em um único golpe de voz ('Dea-mor'), valendo como uma só sílaba métrica poética."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na métrica tradicional da poesia em língua portuguesa, os versos mais consagrados e seus respectivos números de sílabas poéticas são classificados como:",
        "alternativas": {
            "a": "Redondilha Menor (5 sílabas), Redondilha Maior (7 sílabas), Decassílabo (10 sílabas) e Alexandrino (12 sílabas).",
            "b": "Verso Curto (1 sílaba), Verso Médio (2 sílabas), Verso Comprido (3 sílabas) e Verso Gigante (4 sílabas).",
            "c": "Verso Simples (8 sílabas), Verso Composto (9 sílabas), Verso Misto (11 sílabas) e Verso Nulo (13 sílabas).",
            "d": "Métrica Primária (15 sílabas), Métrica Secundária (20 sílabas) e Métrica Terciária (30 sílabas).",
            "e": "Verso Prosaico (6 sílabas), Verso Épico (14 sílabas) e Verso Lírico (16 sílabas poéticas)."
        },
        "gabarito": "a",
        "resolucao": "A tradição poética lusófona celebra a redondilha menor (pentassílabo) e maior (heptassílabo, a medida velha medieval e popular), além do decassílabo (medida nova renascentista camoniana) e do alexandrino (dodecassílabo)."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A forma poética fixa do 'Soneto' (criada na Itália medieval e aperfeiçoada no Renascimento) caracteriza-se por ter rigorosamente:",
        "alternativas": {
            "a": "Catorze versos distribuídos em quatro estrofes: dois quartetos (estrofes de quatro versos) seguidos de dois tercetos (estrofes de três versos).",
            "b": "Vinte versos distribuídos em cinco estrofes de quatro versos cada uma com rimas emparelhadas.",
            "c": "Dez versos livres organizados em um único parágrafo contínuo sem nenhuma quebra estrófica.",
            "d": "Três versos curtos inspirados nas estações do ano de acordo com a tradição clássica japonesa.",
            "e": "Cinquenta estrofes numeradas que narram viagens de caravelas pelo oceano Atlântico sul."
        },
        "gabarito": "a",
        "resolucao": "O soneto é a rainha das formas fixas: estrutura-se matematicamente em 4-4-3-3 (14 versos no total), desafiando o poeta a sintetizar o pensamento e arrematar a reflexão na famosa 'chave de ouro' do último terceto."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Quanto à disposição dos sons semelhantes no final dos versos, o esquema de rimas 'ABAB' denomina-se:",
        "alternativas": {
            "a": "Rimas Cruzadas (ou Alternadas).",
            "b": "Rimas Emparelhadas (ou Paralelas).",
            "c": "Rimas Interpoladas (ou Opostas).",
            "d": "Rimas Mistas (ou Aleatórias).",
            "e": "Rimas Brancas (ou Desprovidas de Som)."
        },
        "gabarito": "a",
        "resolucao": "No esquema ABAB, o primeiro verso rima com o terceiro e o segundo rima com o quarto, configurando o entrelaçamento característico das rimas cruzadas ou alternadas."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A análise da estrutura narrativa clássica identifica cinco elementos constitutivos essenciais sem os quais não há narrativa de ficção:",
        "alternativas": {
            "a": "Enredo (a trama dos fatos), Narrador (a voz que conta), Personagens (os agentes da ação), Tempo (a duração) e Espaço (o cenário).",
            "b": "Rima, Métrica, Estrofe, Ritmo Sonoro e Escansão Poética.",
            "c": "Palco Teatral, Cortina de Tecido, Refletores de Luz, Figurino e Maquiagem Cênica.",
            "d": "Título, Resumo, Palavras-chave, Referências Bibliográficas e Anexos.",
            "e": "Manchete, Lide Jornalístico, Subtítulo, Fotografias e Legendas Explicativas."
        },
        "gabarito": "a",
        "resolucao": "Toda narrativa apoia-se no pentágono estrutural: quem conta (narrador), quem vive (personagens), o que acontece (enredo), onde acontece (espaço) e quando acontece (tempo)."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "O 'Narrador-Onisciente' diferencia-se estruturalmente dos demais tipos de narrador porque:",
        "alternativas": {
            "a": "Narra em terceira pessoa e conhece absolutamente tudo sobre a história, penetrando nos pensamentos secretos, sentimentos íntimos, passado e destino de todas as personagens.",
            "b": "Participa como personagem principal do enredo e narra os fatos a partir de sua visão pessoal em primeira pessoa.",
            "c": "Limita-se a relatar apenas aquilo que uma câmera de vídeo externa conseguiria filmar na calçada de uma rua.",
            "d": "Comete erros contínuos de memória e inventa nomes falsos para as cidades onde a ação se desenvolve.",
            "e": "Escreve exclusivamente em versos rimados de métrica decassílaba e nunca utiliza a prosa corrida."
        },
        "gabarito": "a",
        "resolucao": "Onisciente significa 'aquele que sabe tudo': esse narrador paira sobre o mundo ficcional como um demiurgo, revelando o que se passa na mente oculta das personagens e antecipando acontecimentos futuros."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na teoria da narrativa literária formulada por E. M. Forster, uma 'Personagem Redonda' (ou esférica) caracteriza-se por:",
        "alternativas": {
            "a": "Apresentar complexidade psicológica, ambiguidades morais, contradições internas e capacidade de evoluir e surpreender o leitor ao longo da trama.",
            "b": "Possuir formato geométrico circular e rolar pelas ruas como se fosse uma bola de futebol de couro.",
            "c": "Ser definida por um único traço de personalidade previsível e caricato que nunca se altera do início ao fim.",
            "d": "Trabalhar exclusivamente como equilibrista de circo ou ginasta em competições esportivas.",
            "e": "Desaparecer da história logo no primeiro parágrafo sem deixar vestígios para o leitor."
        },
        "gabarito": "a",
        "resolucao": "Personagens planas encarnam tipos previsíveis (o avarento, a mocinha pura); personagens redondas têm a espessura da vida humana real: duvidam, erram, mudam de ideia e guardam contradições profundas."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A 'Tragédia' clássica grega estrutura-se em torno da figura do herói nobre que sucumbe diante de seu destino trágico. A causa nuclear da queda desse herói é a 'hamartia', conceito que designa:",
        "alternativas": {
            "a": "A falha trágica, o erro de julgamento ou o excesso de orgulho humano (húbris) que desencadeia a cadeia fatal de infortúnios e sofrimento sobre o protagonista.",
            "b": "A falta de armas de combate militar durante os treinamentos no pátio do exército ateniense.",
            "c": "Uma dívida financeira contraída com bancos internacionais que não pôde ser quitada no prazo legal.",
            "d": "A perda da voz do ator que interpretava o papel principal durante os ensaios no anfiteatro.",
            "e": "A recusa em participar de competições olímpicas de corrida de revezamento no verão grego."
        },
        "gabarito": "a",
        "resolucao": "A falha trágica (hamartia) é o erro do herói: movido pelo orgulho ou pela ignorância dos desígnios divinos, ele toma uma decisão que sela seu próprio infortúnio, despertando a compaixão trágica da plateia."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "O gênero dramático da 'Comédia' diferencia-se da tragédia clássica pelo fato de colocar em cena:",
        "alternativas": {
            "a": "Personagens comuns do povo ou da classe média, satirizando seus vícios morais, vaidades, hipocrisias e avarezas por meio do riso pedagógico, com desfecho conciliador.",
            "b": "Semideuses imortais que travam batalhas cósmicas com raios atômicos no topo de montanhas sagradas.",
            "c": "Funerais solenes de imperadores falecidos acompanhados de discursos fúnebres tristes e silenciosos.",
            "d": "Sentenças judiciais que condenam todos os cidadãos à prisão perpétua em masmorras subterrâneas.",
            "e": "Treinamentos militares rigorosos de soldados que marcham sob temporais de inverno rigoroso."
        },
        "gabarito": "a",
        "resolucao": "A comédia olha o homem por baixo: expõe as fraquezas cotidianas e ridiculariza o charlatão, o avarento e o hipócrita; pelo riso, a sociedade expurga seus vícios e restabelece a ordem com um final feliz."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "O 'Auto' teatral, consagrado na Península Ibérica por Gil Vicente e recriado no Brasil moderno por Ariano Suassuna em 'O Auto da Compadecida', caracteriza-se por:",
        "alternativas": {
            "a": "Uma peça dramática alegórica em versos, com temática moral, religiosa ou popular, em que virtudes, pecados e figuras celestiais e diabólicas são personificados em cena.",
            "b": "Um manual mecânico ensinando a consertar motores automotivos de veículos de passeio.",
            "c": "Um documento de fiscalização tributária lavrado por auditores fiscais em barreiras de trânsito.",
            "d": "Uma certidão de óbito emitida por médicos legistas após exames necroscópicos em hospitais.",
            "e": "Um contrato comercial de locação de galpões industriais em condomínios de logística."
        },
        "gabarito": "a",
        "resolucao": "O auto é a celebração do teatro popular e sacro: com raízes medievais e linguagem poética rimada, coloca santos, demônios e tipos populares em confronto moral direto e bem-humorado."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A 'Farsa' teatral é uma modalidade cômica que se distingue da comédia clássica por apoiar-se em:",
        "alternativas": {
            "a": "Situações absurdas, exageros burlescos, enganos de identidade e peripécias grotescas do cotidiano, provocando o riso espontâneo sem preocupação com rigor moralizante ou nobreza de linguagem.",
            "b": "Monólogos trágicos solenes recitados em língua latina por magistrados de cortes supremas de justiça.",
            "c": "Equações de física teórica projetadas em telas gigantes durante congressos de astronomia.",
            "d": "Leis de comércio internacional aprovadas por parlamentos de nações industrializadas desenvolvidas.",
            "e": "Cerimônias religiosas fúnebres acompanhadas de orações em silêncio absoluto dos participantes."
        },
        "gabarito": "a",
        "resolucao": "A farsa é a comicidade física e rápida: explora o tropeção, o disfarce, a trapaça e a confusão doméstica (como na 'Farsa de Inês Pereira'), arrancando o riso popular pelo escândalo cômico das situações."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A prática da leitura dramatizada e da encenação de textos teatrais nas aulas de Língua Portuguesa do Ensino Médio é valorizada pela BNCC porque promove:",
        "alternativas": {
            "a": "O desenvolvimento da oralidade expressiva, a consciência corporal e da entonação, o trabalho colaborativo e a compreensão viva das tensões e conflitos humanos encarnados na cena.",
            "b": "O treinamento obrigatório para que todos os estudantes sejam contratados como atores de comerciais de televisão.",
            "c": "A substituição total de todas as disciplinas científicas por momentos livres de descanso em sofás escolares.",
            "d": "A obrigatoriedade de memorizar os nomes de todos os teatros municipais construídos na Europa ocidental.",
            "e": "A eliminação da leitura de romances e contos em virtude do consumo exclusivo de peças de teatro breves."
        },
        "gabarito": "a",
        "resolucao": "O teatro na escola dá corpo à palavra: ao encarnar um papel, o jovem trabalha a voz, perde a timidez, escuta o colega e vivencia os dilemas morais da dramaturgia como experiência humana concreta."
    },
    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Aplicação Prática e Análise Contextual
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Considere o seguinte quarteto clássico de Camões:\n'Sete anos de pastor Jacob servia\nLabão, pai de Raquel, serrana bela;\nMas não servia ao pai, servia a ela,\nE a ela só de prêmio pretendia.'\nA análise da métrica e do esquema de rimas desse quarteto revela que os versos são:",
        "alternativas": {
            "a": "Decassílabos (dez sílabas poéticas), com esquema de rimas interpoladas (ABBA), em que o primeiro verso rima com o quarto ('servia' / 'pretendia') e o segundo com o terceiro ('bela' / 'ela').",
            "b": "Redondilhas menores (cinco sílabas), com rimas emparelhadas (AABB) de ritmo puramente popular.",
            "c": "Alexandrinos (doze sílabas poéticas), estruturados sem nenhuma preocupação com esquemas regulares de rima.",
            "d": "Versos livres contemporâneos desprovidos de métrica regular ou contagem silábica poética.",
            "e": "Formulados em prosa corrida sem quebra estrófica e com vocabulário estritamente comercial."
        },
        "gabarito": "a",
        "resolucao": "Camões emprega o padrão da medida nova renascentista: versos de 10 sílabas poéticas (decassílabos) e o elegante esquema interpolado ABBA, modelo que marcou a lírica clássica em língua portuguesa."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Ao realizar a escansão poética do verso 'Alma minha gentil, que te partiste', o leitor atento nota que o encontro entre as palavras 'Alma' e 'minha' e entre 'que' e 'te' deve ser analisado com base na regra de que:",
        "alternativas": {
            "a": "A contagem métrica se encerra na sílaba tônica 'tis' de 'partiste' (décima sílaba poética), descartando a sílaba átona final 'te', confirmando a estrutura do verso decassílabo.",
            "b": "O verso possui exatamente catorze sílabas gramaticais que devem ser contadas com hífens ortográficos do dicionário.",
            "c": "Todas as vogais do verso devem ser eliminadas e substituídas por sinais de pontuação de interrogação.",
            "d": "A palavra 'gentil' deve ser pronunciada duas vezes seguidas para que a métrica alcance o ritmo alexandrino.",
            "e": "O verso é classificado como pentassílabo por conter cinco palavras separadas por espaços em branco."
        },
        "gabarito": "a",
        "resolucao": "Escandindo o verso: Al-ma / mi-nha / gen-til, / que / te / par-TIS-(te). A décima sílaba é a tônica 'tis'; a última sílaba átona 'te' não conta na métrica clássica decassílaba."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Considere o seguinte trecho de 'O Auto da Compadecida', de Ariano Suassuna:\n'JOÃO GRILO (aproximando-se, com ar de esperteza): Padre João! Padre João!\nPADRE (saindo da igreja com ar enfadado): Que há? Que barulho é esse?\nJOÃO GRILO: Uma desgraça, uma grande desgraça! A cachorra de dona Ivone está morrendo e ela quer que o senhor a benza!'\nA leitura do trecho demonstra que a dinâmica do gênero dramático constrói-se mediante:",
        "alternativas": {
            "a": "A alternância direta de falas das personagens indicada pelos nomes em caixa alta e as rubricas cênicas entre parênteses que prescrevem a expressão corporal e a intenção dos atores.",
            "b": "A narração detalhada de uma voz onisciente que explica o passado dos personagens antes de cada diálogo.",
            "c": "A recitação solitária de um poema lírico confessional sem a presença de interlocutores no palco.",
            "d": "A leitura formal de uma certidão de óbito animal expedida por veterinários da prefeitura municipal.",
            "e": "A transcrição literal de um interrogatório policial realizado em delegacias de polícia civil."
        },
        "gabarito": "a",
        "resolucao": "O texto dramático teatral vive do diálogo e da rubrica: a fala direta estabelece o conflito cômico imediato, enquanto as indicações entre parênteses orientam o tom e o gesto dos atores em cena."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na transição histórica da 'Epopeia Clássica em Verso' (como 'Os Lusíadas') para o 'Romance Moderno em Prosa' (como 'Dom Quixote' ou romances do século dezenove), a teoria literária assinala uma profunda mudança de paradigma social:",
        "alternativas": {
            "a": "A epopeia celebrava feitos heroicos e valores coletivos grandiosos de um povo sob a tutela de deuses; o romance moderno emerge na sociedade burguesa para investigar as crises, dúvidas e contradições do indivíduo comum.",
            "b": "O romance é um gênero inferior e descartável que não possui nenhum valor para os estudos da linguagem.",
            "c": "A epopeia foi inventada no século vinte para substituir as reportagens de jornais de economia política.",
            "d": "Os romances modernos são escritos exclusivamente em versos rimados de métrica decassílaba e heroica.",
            "e": "A epopeia clássica era representada no palco de teatros e o romance moderno é cantado por menestréis."
        },
        "gabarito": "a",
        "resolucao": "Como apontou Hegel, o romance é a 'epopeia da sociedade burguesa': o herói mítico infalível da epopeia coletiva cede lugar ao homem problemático e imperfeito do romance moderno, lutando com suas próprias ambiguidades."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Em 'Dom Casmurro', Bentinho narra sua própria história em primeira pessoa e afirma: 'Capitu era Capitu, isto é, uma criatura mui particular... Olhos de ressaca? Vá, de ressaca. É o que me dá ideia daquela feição de olhos.' A escolha de um 'Narrador-Personagem' em primeira pessoa nesse romance produz o efeito estético de:",
        "alternativas": {
            "a": "Instaurar a dúvida e a subjetividade na narrativa, fazendo com que o leitor receba apenas a versão ciumenta e parcial de Bentinho sobre os fatos, sem garantia de verdade absoluta sobre a suposta traição.",
            "b": "Comprovar cientificamente que Capitu traiu o marido com seu melhor amigo Escobar sem deixar dúvidas.",
            "c": "Garantir a total imparcialidade e neutralidade factual do relato como se fosse uma sentença de juiz togada.",
            "d": "Demonstrar a incapacidade de Machado de Assis de criar personagens femininas autônomas e inteligentes.",
            "e": "Substituir a trama de ficção por um manual jurídico de procedimentos de separação conjugal do Império."
        },
        "gabarito": "a",
        "resolucao": "O foco em primeira pessoa limita o ponto de vista: o leitor não vê Capitu como ela é, mas através das lentes deformadoras do ciúme obsessivo de Bentinho, consagrando a genial ambiguidade do romance machadiano."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Considere o seguinte haicai de Paulo Leminski:\n'confiram:\numa flor que cheira\né uma flor que respira'\nA forma poética do Haicai, incorporada da tradição japonesa pela literatura brasileira moderna, caracteriza-se por:",
        "alternativas": {
            "a": "Uma estrutura poética concisa de apenas três versos (tradicionalmente de 5, 7 e 5 sílabas), que captura de maneira luminosa e instantânea uma percepção sutil da natureza ou da existência.",
            "b": "Uma longa narrativa épica de mais de mil estrofes que descreve batalhas navais no oceano Índico.",
            "c": "Um texto dramático encenado exclusivamente por atores mascarados em templos religiosos antigos.",
            "d": "Um conjunto de regras de concordância nominal e verbal aprovado por academias de ciências.",
            "e": "Uma estrofe rimada em esquema de soneto italiano com catorze versos decassílabos heroicos."
        },
        "gabarito": "a",
        "resolucao": "O haicai é a arte da síntese instantânea: três versos breves capturam o fugaz e o revelam como momento de epifania poética, aliando precisão vocabular e profundidade intuitiva."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A 'Crônica' é considerada um dos gêneros mais híbridos e fecundos da literatura brasileira contemporânea (cultivada por mestres como Rubem Braga, Fernando Sabino e Clarice Lispector). O caráter híbrido da crônica reside no fato de:",
        "alternativas": {
            "a": "Transitar na fronteira fluida entre o jornalismo cotidiano (registro passageiro de fatos do dia) e a literatura (olhar poético, humor sutil, narrativa confessional e reflexão filosófica duradoura).",
            "b": "Ser redigida exclusivamente em forma de tabelas estatísticas com cálculos de despesas do governo federal.",
            "c": "Exigir que todas as crônicas sejam assinadas por correspondentes de guerra internacionais no exterior.",
            "d": "Proibir que o autor expresse sentimentos de ternura, espanto ou poesia em relação aos acontecimentos comuns.",
            "e": "Ser publicada apenas em cartazes de propaganda colados em postes de iluminação pública."
        },
        "gabarito": "a",
        "resolucao": "A crônica é a poesia do cotidiano no jornal: parte de um fato corriqueiro (um passarinho na janela, uma conversa de ônibus) e o transfigura em reflexão literária sensível, humanizando a frieza do noticiário diário."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No final do século dezenove, poetas simbolistas como Charles Baudelaire na França e Cruz e Sousa no Brasil consagraram o 'Poema em Prosa'. Esse gênero híbrido destaca-se por:",
        "alternativas": {
            "a": "Dispensar a divisão formal em versos regulares, estruturando-se em parágrafos corridos sem abrir mão da intensidade rítmica, da riqueza imagética, das aliterações e do lirismo concentrado.",
            "b": "Copiar notícias de acidentes automobilísticos de jornais impressos sem qualquer alteração estilística.",
            "c": "Eliminar todas as metáforas e figuras de pensamento do vocabulário da língua portuguesa.",
            "d": "Obrigar os leitores a lerem o texto de trás para a frente com a ajuda de espelhos planos de vidro.",
            "e": "Ser escrito com a única finalidade de ensinar operações matemáticas de divisão com números decimais."
        },
        "gabarito": "a",
        "resolucao": "O poema em prosa quebra a fronteira clássica: não precisa de versos quebrados para ser poesia; o ritmo sonoro, a densidade metafórica e o lirismo habitam a própria prosa trabalhada como joia artística."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A teoria da narrativa distingue o 'Tempo Cronológico' do 'Tempo Psicológico'. O tempo psicológico caracteriza-se pelo fato de:",
        "alternativas": {
            "a": "Fluir de acordo com o ritmo das lembranças, das emoções e dos devaneios interiores das personagens, dilatando instantes breves ou saltando anos sem obedecer ao relógio ou ao calendário linear.",
            "b": "Seguir rigorosamente o tique-taque dos ponteiros de relógios analógicos mecânicos de pulso.",
            "c": "Ser medido exclusivamente pelos calendários solares de doze meses aprovados pelo congresso nacional.",
            "d": "Ocorrer apenas em narrativas que tenham sido impressas no mesmo dia em que os fatos aconteceram.",
            "e": "Impedir que personagens lembrem de acontecimentos ocorridos durante a sua infância passada."
        },
        "gabarito": "a",
        "resolucao": "O tempo psicológico é o tempo subjetivo da mente humana: um segundo de dor ou paixão pode parecer uma eternidade interior, enquanto dez anos de rotina monótona podem ser resumidos em meia frase."
    },
        {
        "id": "q30",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na consagrada peça teatral 'O Auto da Compadecida', de Ariano Suassuna, a vitalidade do gênero dramático manifesta-se no confronto cômico e ético entre as artimanhas dos sertanejos (como João Grilo) e a ganância dos poderosos locais. A força dramática dessa encenação reside no fato de que:",
        "alternativas": {
            "a": "O conflito entre a sobrevivência popular e a hipocrisia moral é encenado diretamente no palco pela ação viva e pelo diálogo dos atores, sem a mediação de uma voz narrativa exterior, provocando a reflexão crítica por meio do riso.",
            "b": "Todos os personagens calam-se e a história é narrada por um locutor invisível que lê um romance em prosa do início ao fim.",
            "c": "A apresentação rejeita qualquer elemento cênico ou diálogo humano, restringindo-se à projeção silenciosa de gravuras acadêmicas.",
            "d": "A obra constitui uma tragédia clássica grega inflexível que condena todos os personagens à desgraça irremediável sem humor.",
            "e": "O texto dispensa completamente as falas dos personagens para converter-se em um tratado didático de filosofia moral abstrata."
        },
        "gabarito": "a",
        "resolucao": "No gênero dramático teatral, a ausência de narrador mediador confere urgência à história: em Suassuna, as tensões sociais do sertão ganham corpo no diálogo dinâmico e na ação imediata dos atores, despertando a empatia crítica da plateia."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No texto dramático teatral, a convenção conhecida como 'Aparte' (indicada na rubrica como 'à parte') ocorre quando:",
        "alternativas": {
            "a": "Uma personagem profere um comentário em voz audível para a plateia ou para si mesma, sob a convenção de que os outros atores presentes na cena não conseguem ouvi-la.",
            "b": "O ator tropeça acidentalmente nas tábuas do palco e precisa ser atendido pela equipe de socorristas.",
            "c": "A iluminação do teatro se apaga completamente devido a temporais de vento e chuva forte.",
            "d": "O diretor da peça sobe ao palco para pedir que os espectadores façam silêncio na plateia.",
            "e": "Todos os atores se retiram de cena para trocar de roupa durante o intervalo do espetáculo."
        },
        "gabarito": "a",
        "resolucao": "O aparte é a cumplicidade direta entre ator e espectador: finge-se que as outras personagens não escutam, permitindo revelar pensamentos secretos, ironias e intenções íntimas diretamente à plateia."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No manifesto poético do Modernismo de 1922, poemas como os de Oswald de Andrade adotaram versos curtíssimos, piadas poéticas e ausência total de rimas fixas (poema-piada). Essa escolha formal representou:",
        "alternativas": {
            "a": "Uma ruptura iconoclasta contra o academicismo parnasiano engessado, afirmando a liberdade de criação poética, a síntese bem-humorada e a linguagem coloquial brasileira.",
            "b": "Uma tentativa comercial de economizar papel em virtude da escassez de celulose nas fábricas nacionais.",
            "c": "A comprovação de que os modernistas de São Paulo não sabiam ler nem escrever na língua culta formal.",
            "d": "Uma imposição autoritária de leis federais que proibiram o soneto clássico no início da República Velha.",
            "e": "Uma homenagem solene à literatura medieval clássica do período do feudalismo português."
        },
        "gabarito": "a",
        "resolucao": "Oswald desconsagrou a pompa parnasiana: com o poema-minuto e o verso livre descontraído, abriu as janelas da poesia brasileira para a brisa fresca da fala real do povo e da ironia moderna."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No romance naturalista 'O Cortiço' (1890), de Aluísio Azevedo, a estalagem de João Romão não atua como mero cenário inerte de fundo, mas sim como:",
        "alternativas": {
            "a": "Um verdadeiro personagem coletivo e um organismo biológico vivo que pulsa, cresce, se multiplica e molda deterministamente as condutas e os instintos dos seres humanos que nele habitam.",
            "b": "Um hotel de luxo cinco estrelas destinado a hospedar delegações diplomáticas internacionais na capital.",
            "c": "Uma repartição pública federal que expede documentos de viagem e certidões de nascimento gratuitas.",
            "d": "Um museu de belas artes construído em mármore italiano com obras de escultores renascentistas.",
            "e": "Um hospital psiquiátrico de custódia mantido por ordens religiosas da igreja católica imperial."
        },
        "gabarito": "a",
        "resolucao": "No Naturalismo, o espaço é força motriz: o cortiço é descrito com metáforas biológicas (ferve, germina, acorda), operando como personagem que condiciona o destino moral e físico de seus moradores."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A 'Poesia Concreta', lançada em São Paulo na década de 1950 pelo grupo Noigandres (Haroldo de Campos, Augusto de Campos e Décio Pignatari), revolucionou o gênero lírico ao:",
        "alternativas": {
            "a": "Suprimir a estrutura sintática linear e o verso tradicional discursivo, transformando o espaço gráfico em branco da página em elemento ativo de composição verbo-voco-visual do poema.",
            "b": "Obrigar os poetas a utilizarem exclusivamente cimento e concreto armado como suportes de escrita artística.",
            "c": "Retornar às regras medievais das cantigas trovadorescas galego-portuguesas de amor e de amigo.",
            "d": "Exigir que todas as estrofes fossem redigidas em rimas ricas emparelhadas com métrica alexandrina.",
            "e": "Proibir o uso de letras do alfabeto e substituí-las por notas musicais gravadas em fitas de áudio."
        },
        "gabarito": "a",
        "resolucao": "O Concretismo dinamitou o verso linear: a palavra virou objeto visual, sonoro e espacial (verbo-voco-visual); ver a palavra na página passou a ser tão importante quanto o seu significado no dicionário."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na arquitetura de um conto narrativo bem construído, a distinção entre 'Clímax' e 'Desfecho' reside no fato de que o Clímax é:",
        "alternativas": {
            "a": "O ponto culminante de máxima tensão dramática e suspense do enredo, enquanto o Desfecho é a resolução e o desenlace final do conflito das personagens.",
            "b": "O primeiro parágrafo do texto em que os personagens são apresentados pela primeira vez ao leitor.",
            "c": "A lista de livros consultados pelo autor que consta impressa na última folha da brochura.",
            "d": "A data oficial em que o livro foi registrado no departamento de direitos autorais da biblioteca nacional.",
            "e": "O valor em dinheiro cobrado pelas distribuidoras de livros para entregar os exemplares em livrarias."
        },
        "gabarito": "a",
        "resolucao": "O clímax é o instante de tirar o fôlego: onde as forças do conflito entram em colisão definitiva; o desfecho é o apaziguamento posterior, onde as consequências da colisão encontram seu destino final."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No 'Teatro Épico' desenvolvido por Bertolt Brecht, observa-se um notável hibridismo entre o gênero dramático e o gênero épico/narrativo, evidenciado pela presença de:",
        "alternativas": {
            "a": "Narradores em cena, projeções de legendas com dados históricos, canções críticas que interrompem a trama e quebra explícita da ilusão da quarta parede.",
            "b": "Atores mudos que se comunicam exclusivamente por meio de códigos telegráficos de luz infravermelha.",
            "c": "Espetáculos encenados dentro de cavernas escuras sem a presença de luz artificial ou tochas de fogo.",
            "d": "Dramaturgos que expulsam a plateia do auditório logo após a leitura do primeiro parágrafo da peça.",
            "e": "Comédias românticas sentimentais que terminam invariavelmente em casamentos grandiosos e perfeitos."
        },
        "gabarito": "a",
        "resolucao": "Brecht introduziu a atitude épica dentro do teatro: o ator não apenas 'é' a personagem, mas 'narra e demonstra' suas ações para que o público julgue suas escolhas políticas em vez de apenas chorar com ela."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A 'Redondilha Maior' (verso de sete sílabas poéticas, também chamado de heptassílabo) é a fôrma rítmica mais constante e consagrada da tradição popular e da Literatura de Cordel brasileira porque:",
        "alternativas": {
            "a": "Possui uma cadência musical espontânea e agradável ao ouvido que favorece a memorização rápida, o canto ritmado e a declamação oral dos repentistas nas praças e feiras.",
            "b": "É a única métrica autorizada pelos regulamentos municipais de feiras de artesanato regional.",
            "c": "Exige o uso exclusivo de palavras proparoxítonas no final de todas as estrofes do folheto impresso.",
            "d": "Foi criada por matemáticos de universidades europeias para o ensino de geometria analítica plana.",
            "e": "Impede a presença de rimas sonoras e obriga os cantadores a recitarem em sussurros silenciosos."
        },
        "gabarito": "a",
        "resolucao": "A redondilha maior é o compasso do coração da fala popular: sete sílabas têm o tempo exato da respiração humana falada, sendo a base secular das cantigas, dos provérbios e dos folhetos de cordel."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Ao ler uma peça de Shakespeare ou de Nelson Rodrigues em um livro impresso, o leitor realiza uma experiência literária autônoma e plena. Essa afirmação fundamenta-se no princípio de que:",
        "alternativas": {
            "a": "O texto dramático teatral possui densidade poética, psicológica e estilística própria que pode ser apreciada na leitura solitária como grande literatura, para além da encenação cênica.",
            "b": "O teatro só pode ser compreendido por pessoas que tenham feito cursos profissionais de atuação cênica.",
            "c": "A leitura de peças teatrais impressas é expressamente proibida pelas leis de proteção aos atores de palco.",
            "d": "O texto teatral lido em livro não possui qualquer valor estético se os atores não estiverem presentes ao lado.",
            "e": "Todas as peças de teatro devem ser transformadas em romances em prosa para poderem ser lidas."
        },
        "gabarito": "a",
        "resolucao": "A literatura dramática é arte da palavra: a imaginação do leitor atua como encenador interno; ler os diálogos de Hamlet ou Vestido de Noiva é fruir da genialidade da linguagem teatral em sua plena autonomia estética."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na poesia lírica moderna, o recurso do 'Monólogo Dramático' (cultivado por poetas como Robert Browning, Fernando Pessoa e Carlos Drummond de Andrade) ocorre quando:",
        "alternativas": {
            "a": "O eu lírico assume a voz de uma personagem fictícia ou histórica claramente individualizada, que profere um discurso denso em primeira pessoa revelando suas motivações e conflitos a um ouvinte silencioso.",
            "b": "O poeta fica mudo durante toda a leitura de seu livro e gesticula apenas com a mão esquerda.",
            "c": "Dois coros teatrais cantam ao mesmo tempo hinos patrióticos em honra a governantes da antiguidade.",
            "d": "Um narrador de futebol transmite os gols de uma partida esportiva por meio de estações de rádio AM.",
            "e": "Todas as estrofes são substituídas por fotos de satélite coloridas tiradas em dias de céu limpo."
        },
        "gabarito": "a",
        "resolucao": "No monólogo dramático, o lírico veste a máscara do teatro: o poema não fala em nome do poeta biográfico, mas dá vida a uma personagem (como Ricardo Reis ou o Conselheiro Acácio) que desvenda sua alma no solilóquio poético."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No ensino de literatura no Ensino Médio, a encenação de esquetes e cenas curtas pelos próprios estudantes atua pedagogicamente para:",
        "alternativas": {
            "a": "Aproximar o estudante da experiência cênica, permitindo que ele compreenda como o ritmo, o silêncio, a respiração e os gestos corporais dão vida concreta aos conflitos éticos e estéticos da dramaturgia.",
            "b": "Obrigar os jovens a abandonarem os estudos regulares de redação e dedicarem-se unicamente ao teatro comercial.",
            "c": "Garantir a demolição de auditórios escolares que não possuam cortinas de veludo vermelho importado.",
            "d": "Comprovar que a literatura clássica não tem nenhuma relevância para as juventudes contemporâneas.",
            "e": "Substituir a avaliação de todas as disciplinas da área de linguagens por competições de dança de salão."
        },
        "gabarito": "a",
        "resolucao": "A encenação escolar transforma a teoria em vivência: ao colocar o corpo em cena, o estudante compreende que o teatro é conflito vivo em movimento, fortalecendo sua empatia, oratória e expressividade cidadã."
    },
    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Análise Crítica e Situações-Problema
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Nos 'Cursos de Estética', Georg Wilhelm Friedrich Hegel formula a célebre definição do romance moderno como a 'epopeia burguesa moderna'. Sob a perspectiva filosófica e histórica hegeliana, essa transformação do gênero épico decorre do fato de que:",
        "alternativas": {
            "a": "O romance moderno floresce em um mundo secularizado e prosaico onde os deuses e heróis míticos se calaram, retratando o conflito doloroso entre a subjetividade poética do coração humano e as leis frias da realidade social mecânica.",
            "b": "As caravelas marítimas deixaram de navegar nos oceanos e foram substituídas por trens de ferro movidos a vapor.",
            "c": "Os escritores europeus foram proibidos por ordens imperiais de compor histórias em versos rimados decassílabos.",
            "d": "A prosa literária passou a ser produzida exclusivamente por aparelhos de inteligência artificial de universidades.",
            "e": "A totalidade da população mundial aprendeu a ler e escrever simultaneamente no início da Revolução Francesa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o conceito hegeliano: a epopeia antiga cantava um mundo integrado e harmonioso, onde deuses e homens partilhavam o mesmo destino glorioso.\n- **Etapa 2:** Compreender o nascimento do romance: na sociedade moderna capitalista (o mundo da prosa), o indivíduo sente-se isolado e desajustado; o romance é a narrativa dessa busca angustiada de sentido em meio às engrenagens burocráticas da vida cotidiana."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A reflexão sobre a forma poética do 'Soneto' coloca em relevo uma aparente contradição estética formulada por poetas como Baudelaire e Vinicius de Moraes: o paradoxo do 'cárcere que liberta'. Esse paradoxo explica que:",
        "alternativas": {
            "a": "A exigência matemática e rigorosa da fôrma fixa de catorze versos não limita a imaginação poética, mas força o poeta a condensar o pensamento, apurar o vocabulário e atingir o ápice da liberdade inventiva expressiva.",
            "b": "Os sonetos eram escritos obrigatoriamente por presidiários que cumpriam penas em penitenciárias de segurança máxima.",
            "c": "A poesia lírica só pode ser declamada quando o poeta estiver trancado dentro de uma jaula de ferro no palco.",
            "d": "As regras de métrica parnasiana foram criadas para punir estudantes que não memorizavam tabelas de gramática.",
            "e": "O soneto impede qualquer tipo de expressão sentimental genuína e deve ser descartado da literatura moderna."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a restrição da forma: escrever um soneto exige rigor métrico, rimas perfeitas e limite estrito de 14 versos, operando como um molde desafiador.\n- **Etapa 2:** Descobrir a libertação criativa: ao submeter-se à disciplina da forma, o poeta elimina o supérfluo; o esforço de lapidação faz brilhar a gema poética, provando que a verdadeira liberdade na arte nasce do domínio da técnica."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na tragédia moderna brasileira 'O Pagador de Promessas' (1960), de Dias Gomes, o protagonista Zé do Burro cumpre a promessa feita em terreiro de candomblé para salvar seu burro, carregando uma cruz pesada por léguas até a igreja de Santa Bárbara, mas é barrado pelo padre intransigente. A dimensão trágica dessa obra apoia-se no fato de que:",
        "alternativas": {
            "a": "A inocência pura e a fidelidade inegociável de Zé à sua promessa colidem fatalmente com o dogmatismo e a hipocrisia das instituições opressoras (Igreja, polícia, imprensa sensacionalista), culminando em seu sacrifício no portal do templo.",
            "b": "O burro Nicolau era um animal falante que profetizava catástrofes climáticas em dialetos medievais antigos.",
            "c": "A peça teatral é uma comédia romântica alegre cujo único objetivo é promover o turismo na cidade de Salvador.",
            "d": "O padre e o delegado municipal eram atores contratados para divulgar um festival de cinema estrangeiro na Bahia.",
            "e": "A cruz de madeira carregada por Zé era feita de plástico inflável para não causar fadiga física ao ator cênico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o herói trágico popular: Zé do Burro é o homem simples do povo dotado de uma integridade moral inabalável que recusa a mentira e o suborno das convenções sociais.\n- **Etapa 2:** Identificar a fatalidade do destino trágico: a intransigência fanática do padre e a manipulação dos poderosos encurralam o herói; sua morte sobre a cruz é o clímax catártico que purifica a plateia pela denúncia da intolerância humana."
    },
        {
        "id": "q44",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No romance lírico e reflexivo 'Água Viva', de Clarice Lispector, a dissolução das fronteiras rígidas entre os gêneros literários atinge uma das expressões mais radicais da literatura brasileira. Esse hibridismo contemporâneo manifesta-se esteticamente porque:",
        "alternativas": {
            "a": "A autora abandona a estrutura de enredo linear causal e a sucessão cronológica de acontecimentos, fundindo prosa ficcional, fluxo confessional e densa intensidade lírica para capturar o instante fugaz da existência e da criação verbal.",
            "b": "A narrativa segue rigorosamente a métrica decassílaba e a estrutura em dez cantos das epopeias renascentistas clássicas.",
            "c": "O texto organiza-se estritamente como peça teatral em três atos com rubricas de iluminação e marcações cênicas para palco italiano.",
            "d": "A obra funciona como manual técnico de biologia marinha destinado à catalogação científica de espécies aquáticas tropicais.",
            "e": "O livro elimina todas as palavras da língua portuguesa para ser impresso exclusivamente com caracteres tipográficos aleatórios e números."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a recusa das formas canônicas tradicionais: o romance clássico ancora-se no enredo, na trama e em personagens com papéis sociais definidos, enquanto a contemporaneidade busca a expressão estética híbrida.\n- **Etapa 2:** Analisar a proposta de Clarice Lispector: em *Água Viva*, o romance aproxima-se do poema em prosa e do bioensaio; a matéria central da obra não é a ação externa, mas o ritmo interior da subjetividade e a vibração imediata da própria linguagem."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "O filósofo e linguista Mikhail Bakhtin formulou o conceito de 'Polifonia' para descrever o romance moderno (com destaque para a obra de Fiódor Dostoiévski). Sob a ótica da teoria bakhtiniana, o romance polifônico caracteriza-se por:",
        "alternativas": {
            "a": "Apresentar uma multiplicidade de vozes e consciências plenivalentes e autônomas, nas quais as personagens debatem suas visões de mundo em pé de igualdade, sem que a voz do autor ou do narrador se sobreponha autoritariamente às demais.",
            "b": "Um coral de ópera lírica que canta sinfonias italianas clássicas no início de cada capítulo do livro em prosa.",
            "c": "A repetição contínua da mesma oração gramatical proferida pelo narrador em todos os parágrafos do romance.",
            "d": "A ausência total de personagens humanos na trama ficcional, que é conduzida unicamente por animais falantes.",
            "e": "Uma cartilha burocrática em que o autor impõe sua única visão de mundo dogmática a todas as personagens do livro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar o romance monológico do polifônico: no monológico, todas as personagens são marionetes que repetem a ideologia do autor.\n- **Etapa 2:** Consagrar a polifonia: no romance polifônico, cada personagem possui uma voz plena, ideologicamente consistente e livre para confrontar os outros pontos de vista, espelhando a complexidade democrática da vida humana em sociedade."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A 'quebra da quarta parede' no teatro moderno e contemporâneo ocorre quando os atores desmontam a ilusão cênica e dirigem-se abertamente ao público da plateia. Do ponto de vista da recepção estética e política, esse recurso atua para:",
        "alternativas": {
            "a": "Destruir a passividade confortável do espectador, forçando-o a reconhecer sua cumplicidade no espetáculo e convocando-o a refletir criticamente sobre os conflitos sociais encenados no palco.",
            "b": "Derrubar fisicamente as paredes de alvenaria dos edifícios teatrais utilizando tratores de demolição pesada.",
            "c": "Obrigar os membros da plateia a subirem ao palco para lavar o chão e limpar os refletores de iluminação.",
            "d": "Avisar os espectadores de que a apresentação foi cancelada em virtude de falha no fornecimento de energia elétrica.",
            "e": "Cobrar ingressos adicionais das pessoas sentadas nas primeiras filas do auditório teatral municipal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a quarta parede clássica: é a convenção invisível que separa o palco da plateia, fingindo que o público é um observador secreto que espia pela fechadura sem ser visto.\n- **Etapa 2:** Analisar a ruptura contemporânea: ao falar diretamente com o espectador, o ator quebra o feitiço ilusionista; a plateia deixa de ser voyeur passivo e é chamada à responsabilidade ética e política perante o drama encenado."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na obra monumental 'Os Sertões' (1902), Euclides da Cunha constrói uma narrativa híbrida magistral dividida em três partes: A Terra, O Homem e A Luta. A crítica literária consagra essa obra como uma 'epopeia moderna às avessas' porque:",
        "alternativas": {
            "a": "Subverte a celebração triunfalista da epopeia clássica ao denunciar que o massacre do arraial sertanejo de Canudos pelas forças do exército republicano constituiu um crime de lesa-pátria e uma vergonha moral nacional.",
            "b": "Foi escrita originalmente em versos rimados de métrica alexandrina traduzidos de canções militares francesas.",
            "c": "Comprova que o sertão da Bahia era habitado exclusivamente por imigrantes de países nórdicos do norte europeu.",
            "d": "Constitui um romance policial ficcional que inventa personagens e acontecimentos sem respaldo histórico real.",
            "e": "Teve como única finalidade comemorar as vitórias gloriosas e impecáveis dos generais militares brasileiros."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o modelo da epopeia tradicional: os poemas épicos cantavam os heróis fundadores e as glórias do Império com fanfarras triunfais.\n- **Etapa 2:** Desvelar a epopeia trágica euclidiana: Euclides parte do determinismo positivista, mas diante da resistência heróica dos jagunços de Canudos e da brutalidade militar do Estado, conclui que a campanha foi uma 'degolação bárbara', invertendo o canto de vitória em libelo acusatório."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A técnica do 'Fluxo de Consciência' (stream of consciousness), consagrada no Modernismo universal por James Joyce e Virginia Woolf e no Brasil por Clarice Lispector, revoluciona o gênero narrativo ao:",
        "alternativas": {
            "a": "Reproduzir a torrente ininterrupta, caótica e associativa dos pensamentos íntimos da mente humana, subvertendo a pontuação gramatical linear e a cronologia lógica tradicional do enredo exterior.",
            "b": "Registrar a velocidade das correntes marítimas do oceano Atlântico com apoio de bóias de sinalização náutica.",
            "c": "Copiar prontuários médicos psiquiátricos de enfermarias públicas de hospitais da capital paulista.",
            "d": "Exigir que todos os romances sejam digitados exclusivamente com a tecla de letras maiúsculas ativada no teclado.",
            "e": "Eliminar completamente a presença de personagens humanos em romances de ficção contemporânea."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a psique humana: a mente não pensa em frases completas de sujeito, verbo e predicado; ela salta de memórias de infância para sensações físicas em milissegundos.\n- **Etapa 2:** Aplicar a inovação estilística: o fluxo de consciência capta essa correnteza psicológica viva, fundindo passado, presente, delírio e epifania em uma prosa de imensa densidade poética e existencial."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "O movimento dos 'Slams' (campeonatos de poesia falada e performática nascidos nos Estados Unidos e consagrados nas periferias urbanas brasileiras) renova o gênero lírico na contemporaneidade ao:",
        "alternativas": {
            "a": "Reconectar a poesia à sua raiz oral e comunitária originária, transformando o corpo do poeta em instrumento performático e a palavra poética em arma discursiva de denúncia do racismo, da violência e das desigualdades sociais.",
            "b": "Obrigar os poetas a vestirem casacas formais e recitarem sonetos em latim arcaico em salões fechados de luxo.",
            "c": "Proibir que temas sociais, políticos ou de direitos humanos sejam abordados em poemas de jovens poetas.",
            "d": "Exigir que todos os participantes comprovem cursos superiores de teoria literária antes de subirem ao palco.",
            "e": "Substituir a voz humana por gravações sonoras industriais de turbinas de aviões a jato supersônicos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Recuperar a oralidade da lírica: antes de ser texto mudo impresso no papel, a poesia era canto e performance vocal pública na Grécia e nas tradições orais africanas e indígenas.\n- **Etapa 2:** Reconhecer o Slam periférico: o slam devolve a poesia para a rua; sem adereços ou música gravada, o poeta usa a voz, o gesto e a rima afiada para sacudir a consciência coletiva com versos urgentes de sobrevivência."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No 'Teatro do Absurdo' (consagrado por Samuel Beckett na peça 'Esperando Godot', de 1952), a desconstrução das convenções dramáticas tradicionais é levada a um nível radical por meio de:",
        "alternativas": {
            "a": "Diálogos circulares e desconexos, ausência de ação e enredo resolutivo e personagens que esperam indefinidamente por alguém que nunca chega, espelhando o vazio e o desespero existencial do pós-guerra.",
            "b": "Batalhas campais gloriosas travadas entre exércitos medievais com centenas de cavaleiros armados em cena.",
            "c": "Casamentos aristocráticos suntuosos celebrados em palácios imperiais com música sacra de orquestras sinfônicas.",
            "d": "Discursos políticos inflamados que apresentam planos econômicos detalhados para o crescimento industrial do país.",
            "e": "Comédias cômicas infantis de circo protagonizadas por mágicos e trapezistas profissionais de entretenimento."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o contexto histórico do pós-Segunda Guerra: após Auschwitz e Hiroshima, a crença ingênua no progresso racional da humanidade desmoronou.\n- **Etapa 2:** Desvelar a estética do absurdo: em 'Esperando Godot', nada acontece, duas vezes; a desconstrução da fala lógica e a espera sem sentido corporificam a angústia de um homem sem bússola cósmica no mundo contemporâneo."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Ao confrontar a disciplina métrica renascentista de Camões com a poética moderna de Carlos Drummond de Andrade, a teoria da versificação evidencia que a passagem do 'metro fixo' para o 'verso livre' representou:",
        "alternativas": {
            "a": "A substituição do modelo de harmonia cósmica e proporção geométrica fechada por um ritmo orgânico e fragmentado, que pulsa no compasso da fala coloquial, das incertezas e das dores do homem moderno.",
            "b": "A incapacidade dos escritores modernistas de contarem até dez nos dedos das mãos durante a escrita de poemas.",
            "c": "A proibição do uso de instrumentos musicais em orquestras sinfônicas em todo o território sul-americano.",
            "d": "Uma imposição autoritária decretada pelo comitê central do partido comunista soviético para a arte internacional.",
            "e": "O abandono definitivo de qualquer tipo de preocupação estética e a morte irreparável da poesia ocidental."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a cosmovisão clássica: a métrica decassílaba camoniana espelhava a ordem racional e perfeita do universo renascentista platônico.\n- **Etapa 2:** Celebrar o verso livre moderno: em um século de guerras mundiais e crises psíquicas, a harmonia clássica soaria artificial; o verso livre drummondiano acolhe a hesitação, o tropeço na pedra e o espanto sincero da alma humana."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "O reconhecimento das 'Graphic Novels' (novelas gráficas como 'Maus', de Art Spiegelman, ou 'Angola Janga', de Marcelo D'Salete) no cânone literário contemporâneo e em premiações consagradas (como o Prêmio Jabuti) fundamenta-se no princípio de que:",
        "alternativas": {
            "a": "A combinação indissociável de texto verbal sofisticado e narrativa visual pictórica constrói um gênero narrativo multimodal autônomo de altíssima densidade histórica, estética e psicológica.",
            "b": "Os quadrinhos são destinados exclusivamente a crianças em fase de alfabetização inicial que não sabem ler palavras longas.",
            "c": "A presença de ilustrações coloridas serve unicamente para esconder a total falta de talento literário do roteirista.",
            "d": "As obras em quadrinhos deixaram de existir após a popularização dos livros didáticos sem ilustrações em papel bíblia.",
            "e": "A leitura de imagens visuais deve ser eliminada de todos os currículos de linguagens do ensino médio nacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmontar o preconceito contra os quadrinhos: durante décadas, a crítica elitista tratou as HQs como subliteratura infantil menor.\n- **Etapa 2:** Reconhecer a obra de arte total: em 'Maus' (Holocausto) e 'Angola Janga' (Quilombo dos Palmares), a montagem dos quadros, o claro-escuro do desenho e a palavra escrita articulam narrativas profundas e comoventes que enriquecem o patrimônio literário universal."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na peça musical 'Ópera do Malandro' (1978), Chico Buarque promove um hibridismo fecundo entre teatro dramático, música popular brasileira e sátira política, inspirando-se em 'A Ópera dos Três Vinténs' de Bertolt Brecht. A estratégia discursiva central da obra de Chico consiste em:",
        "alternativas": {
            "a": "Utilizar a malandragem carioca dos anos 1940 como alegoria mordaz para desvelar a cumplicidade entre o crime organizado, a especulação financeira e o autoritarismo político do Brasil contemporâneo.",
            "b": "Ensinar aos espectadores como fabricar moedas falsas de cobre em fundições clandestinas de subúrbios.",
            "c": "Exigir que todas as canções de música popular brasileira sejam cantadas exclusivamente por tenores de ópera italiana.",
            "d": "Comemorar publicamente os decretos de censura prévia aprovados por órgãos de segurança militar do regime.",
            "e": "Substituir a encenação teatral por uma palestra burocrática sobre comércio exterior e tarifas aduaneiras de portos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o diálogo intertextual com Brecht: assim como Brecht satirizou o capitalismo na figura dos gângsteres londrinos, Chico Buarque transporta a trama para a Lapa carioca da Era Vargas.\n- **Etapa 2:** Desvelar a alegoria política: através de Max Overseas e Chaves, Chico mostra com humor afiado que os verdadeiros malandros do país não usam navalha no bolso, mas terno, gravata e caneta nas salas de diretoria do poder."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "O filósofo Theodor Adorno formulou em 1949 a provocação radical de que 'escrever um poema lírico após Auschwitz é um ato de barbárie'. Poetas como Paul Celan (com 'Fuga da Morte') e Carlos Drummond de Andrade (com 'A Rosa do Povo') responderam a esse dilema ético ao:",
        "alternativas": {
            "a": "Reinventar a lírica por dentro, recusando o lirismo ingênuo e puramente ornamental em favor de uma poesia ferida, fraturada e ética, que assume o dever doloroso de testemunhar o horror para não esquecê-lo.",
            "b": "Parar definitivamente de escrever versos e passar a dedicar-se unicamente ao comércio de tecidos industriais.",
            "c": "Publicar poemas alegres e despreocupados que comemorassem as férias de verão em praias tropicais paradisíacas.",
            "d": "Exigir que todas as pessoas do planeta Terra fossem obrigadas a queimar seus cadernos manuscritos de juventude.",
            "e": "Escrever apenas manuais de instalação de equipamentos elétricos residenciais para evitar qualquer tipo de emoção."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a advertência de Adorno: rimar com belas palavras como se o Holocausto não tivesse existido seria cumplicidade com a barbárie civilizatória.\n- **Etapa 2:** Afirmar a resistência poética: Celan e Drummond provaram que calar seria a vitória definitiva dos algozes; a poesia pós-Auschwitz desiste da rima fácil e torna-se pedra, grito e cinza, salvando a memória e a dignidade humana do abismo."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No romance moderno brasileiro, a figuração do 'anti-herói' (desde Macunaíma, o 'herói sem nenhum caráter' de Mário de Andrade, até os personagens de Lima Barreto) subverte a tradição épica clássica porque:",
        "alternativas": {
            "a": "Substitui as virtudes heróicas puras, a força física imbatível e a retidão moral por tipos imperfeitos, contraditórios, astutos e ambíguos, que encarnam as fraturas e a ginga de sobrevivência do povo brasileiro real.",
            "b": "Demonstra que os personagens de literatura brasileira são robôs eletrônicos desprovidos de sentimentos humanos.",
            "c": "Exige que todos os protagonistas de livros usem armaduras medievais de ferro fundido durante toda a narrativa.",
            "d": "Proíbe que personagens cometam erros ou tenham dúvidas morais sobre o que devem fazer no dia a dia.",
            "e": "Comprova que o Brasil foi colonizado por civilizações extraterrestres que construíram as cidades históricas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir o herói clássico: o herói mítico da epopeia era um monumento estático de perfeição moral e coragem militar inatingível.\n- **Etapa 2:** Celebrar o anti-herói modernista: Macunaíma dorme, mente, ama, briga e sobrevive; a genialidade do anti-herói brasileiro é espelhar a nossa gente de carne e osso, com toda a sua beleza caótica, malícia e fragilidade histórica."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Na célebre peça 'Seis Personagens à Procura de um Autor' (1921), do dramaturgo italiano Luigi Pirandello, seis criaturas ficcionais abandonadas por seu criador invadem o ensaio de uma companhia teatral e exigem representar seu próprio drama. Essa obra revolucionou o gênero dramático porque:",
        "alternativas": {
            "a": "Instaura o teatro dentro do teatro (metateatro), borrando as fronteiras entre realidade e ilusão cênica e questionando a autoridade absoluta do autor sobre a verdade viva e trágica de suas personagens.",
            "b": "Obriga os atores a permanecerem calados durante duas horas seguidas olhando fixamente para a porta de saída do teatro.",
            "c": "Constitui um código penal de normas de segurança contra incêndios em edifícios teatrais históricos de madeira.",
            "d": "Proíbe que peças de teatro sejam apresentadas em cidades que tenham menos de cem mil habitantes cadastrados.",
            "e": "Exige que todos os espectadores de teatro comprovem diplomas de atores profissionais antes de comprarem ingressos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o dispositivo pirandelliano: ao colocar personagens 'incompletas' para disputar com o diretor a encenação de sua própria dor, Pirandello desestabiliza o edifício da representação teatral.\n- **Etapa 2:** Confirmar a vertigem existencial: quem é mais real, o ator que finge ou a personagem que sofre eternamente no texto? A peça faz do palco uma inquietante interrogação sobre a própria identidade humana."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "A produção literária contemporânea de autorias indígenas e afro-brasileiras (como Conceição Evaristo com a 'escrevivência' e Eliane Potiguara) desafia as taxonomias tradicionais ocidentais dos gêneros literários porque:",
        "alternativas": {
            "a": "Funde em uma mesma tessitura a memória ancestral oral, o canto lírico sagrado, a crônica de denúncia política e o testemunho comunitário, criando formas híbridas decoloniais de imensa potência artística.",
            "b": "Obriga os leitores a abandonarem a língua portuguesa e comunicarem-se exclusivamente por dialetos europeus medievais.",
            "c": "Proíbe que livros didáticos circulem em escolas públicas que tenham estudantes matriculados no ensino médio.",
            "d": "Exige a destruição de bibliotecas públicas comunitárias em bairros populares e territórios quilombolas nativos.",
            "e": "Recusa qualquer tipo de diálogo poético com os direitos humanos e com a defesa da dignidade da pessoa humana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Superar gavetas conceituais rígidas: a divisão estrita em lírico, épico e dramático foi pensada na Europa antiga e não dá conta de cosmologias onde canto, corpo e história comunitária são inseparáveis.\n- **Etapa 2:** Celebrar a escrevivência e a palavra ancestral: ao tecer a vida real com a poética do sagrado e a luta coletiva, essas autoras refundam a literatura brasileira, alargando os horizontes de nossa humanidade comum."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "Em companhias teatrais contemporâneas brasileiras (como o Teatro da Vertigem e o Grupo Galpão), a encenação abandona o palco tradicional italiano fechado e ocupa presídios abandonados, leitos de rios poluídos, praças públicas e viadutos urbanos. A semiótica do espaço teatral nessa proposta atua para:",
        "alternativas": {
            "a": "Fazer da cidade viva o próprio tecido dramático da peça, rompendo a barreira burguesa dos auditórios climatizados e confrontando o público diretamente com as feridas e contradições do espaço urbano.",
            "b": "Reduzir o consumo de energia elétrica de geradores municipais de bairros periféricos durante a noite.",
            "c": "Impedir que pessoas de classes populares tenham acesso a espetáculos teatrais de atores consagrados.",
            "d": "Substituir a arte do teatro por treinamentos militares de combate armado em locais públicos abandonados.",
            "e": "Obrigar os atores a realizarem serviços braçais de pavimentação asfáltica de ruas e rodovias federais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Criticar a caixa cênica tradicional: o teatro italiano burguês isola o espectador do mundo real em poltronas aveludadas, facilitando a fuga alienada da realidade.\n- **Etapa 2:** Consagrar o teatro de invasão urbana: encenar a Paixão no leito poluído do Tietê ou no Carandiru faz do espaço físico um signo eloquente; a cidade respira no espetáculo e o espectador é sacudido pela urgência da história viva."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No romance pós-moderno contemporâneo (como nas narrativas fragmentárias de Bernardo Carvalho ou Milton Hatoum), a presença de 'narradores não confiáveis' e de versões contraditórias dos mesmos fatos exige do leitor uma postura de:",
        "alternativas": {
            "a": "Detetive investigativo e coconstrutor ativo do sentido, que desconfia das aparências do relato, confronta versões parciais e assume a responsabilidade crítica de montar o quebra-cabeça da verdade possível.",
            "b": "Consumidor passivo que aceita de olhos fechados a primeira frase dita pelo narrador como dogma infalível.",
            "c": "Censor inquisitorial que devolve o livro à livraria e exige a devolução do dinheiro pago pelo exemplar.",
            "d": "Funcionário público que arquiva o romance em pastas de processos administrativos municipais sem leitura.",
            "e": "Estudante desatento que pula todos os parágrafos de diálogo para ler apenas o ponto final da última página."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Despedir-se do narrador onisciente onipotente: na pós-modernidade, a verdade tornou-se instável e perspectivista; narradores erram, mentem, esquecem e têm interesses escusos no relato.\n- **Etapa 2:** Confirmar a maioridade do leitor: ao ser desafiado por lacunas e versões conflitantes, o leitor deixa de ser criança tutelada; ele precisa pensar por conta própria, pesar evidências e interpretar o labirinto da condição humana com lucidez crítica."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "generos-lirico-epico-narrativo-dramatico",
        "enunciado": "No horizonte formativo da BNCC para a área de Linguagens no Ensino Médio, o domínio estético e analítico dos gêneros literários (lírico, épico/narrativo, dramático e suas formas híbridas) consolida-se como compromisso com:",
        "alternativas": {
            "a": "A emancipação leitora e expressiva do jovem, capacitando-o a reconhecer a pluralidade das formas artísticas humanas, a fruir da beleza polifônica da palavra e a expressar sua própria voz cidadã no mundo com criatividade, sensibilidade e rigor ético.",
            "b": "O adestramento mecânico para preencher formulários burocráticos de repartições públicas sem qualquer reflexão.",
            "c": "A destruição da herança cultural de séculos passados em favor de modismos passageiros sem qualquer densidade estética.",
            "d": "A padronização autoritária de todas as manifestações artísticas do país sob a tutela de ministérios estatais.",
            "e": "A exclusão do ensino de artes e literatura da grade curricular de todas as escolas públicas do território nacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Integrar as dimensões pedagógicas da BNCC: aprender sobre gêneros literários não é decorar classificações empoeiradas; é compreender os múltiplos modos pelos quais a humanidade deu forma à sua dor, ao seu amor, ao seu riso e à sua indignação.\n- **Etapa 2:** Afirmar o destino humanizador da arte: quem domina a lírica do sentimento, a narrativa da ação e o drama do conflito descobre que a palavra poética é a chave mestra para entender a si mesmo, dialogar com a alteridade e construir uma sociedade verdadeiramente justa, bela e livre."
    }
]


def rebalancear_gabarito(questoes):
    PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
    GABARITO_ALVO = PADRAO_20 * 3
    
    assert len(GABARITO_ALVO) == 60
    
    from collections import Counter
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 38: {dict(contagem)}")
    
    questoes_balanceadas = []
    
    for i, q in enumerate(questoes):
        nova_q = dict(q)
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"]
        
        if alvo != orig:
            novas_alt = dict(q["alternativas"])
            texto_correto = q["alternativas"][orig]
            texto_alvo = q["alternativas"][alvo]
            
            novas_alt[alvo] = texto_correto
            novas_alt[orig] = texto_alvo
            
            nova_q["alternativas"] = novas_alt
            nova_q["gabarito"] = alvo
        else:
            nova_q["alternativas"] = dict(q["alternativas"])
            nova_q["gabarito"] = orig
            
        questoes_balanceadas.append(nova_q)
        
    return questoes_balanceadas


def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "Gêneros Literários: Lírico, Épico/Narrativo, Dramático e as Formas Híbridas Contemporâneas"')
    md.append('ebook_fonte: "em-lp-c38-obj1-generos-lirico-epico-narrativo-dramatico.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP48"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: Gêneros Literários: Lírico, Épico/Narrativo, Dramático e as Formas Híbridas Contemporâneas")
    md.append("")
    
    for i, q in enumerate(questoes, 1):
        if i == 1:
            md.append("## Nível Básico (Questões 1-20)")
            md.append("")
        elif i == 21:
            md.append("## Nível Intermediário (Questões 21-40)")
            md.append("")
        elif i == 41:
            md.append("## Nível Difícil (Questões 41-60)")
            md.append("")
            
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"### Questão {i}")
        md.append("")
        md.append(q["enunciado"])
        md.append("")
        for opt in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt}) {q['alternativas'][opt]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            md.append(f"**Resolução Detalhada:**")
            md.append(q["resolucao"])
        else:
            md.append(f"**Resolução:** {q['resolucao']}")
        md.append("")
        
    md.append("## Referências")
    md.append("")
    md.append("- ARISTÓTELES. *Poética*. Tradução, prefácio e notas de Eudoro de Sousa. São Paulo: Abril Cultural, 1984.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Ensino Médio*. Brasília: MEC, 2018.")
    md.append("- HEGEL, Georg Wilhelm Friedrich. *Cursos de estética*. Tradução de Marco Aurélio Werle. São Paulo: Edusp, 2001. v. 4.")
    md.append("- MOISÉS, Massaud. *A criação literária: poesia e prosa*. 20. ed. São Paulo: Cultrix, 2006.")
    md.append("- STAIGER, Emil. *Conceitos fundamentais da poética*. Tradução de Celeste Aída Galeão. Rio de Janeiro: Tempo Brasileiro, 1975.")
    md.append("")
    
    return "\n".join(md)


def validar_e_gerar():
    questoes = rebalancear_gabarito(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # Validação rigorosa de Blacklist no corpo das questões (antes das Referências)
    corpo_questoes = conteudo_md.split("## Referências")[0]
    
    blacklist = [
        r'\bdicotomi\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bhegem[oó]nic\w*\b',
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
        ocorrencias = re.findall(padrao, corpo_questoes, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada no corpo das questões: padrão '{padrao}', ocorrências: {ocorrencias}")
            
    # Proibição de R$
    if "R$" in conteudo_md:
        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")
        
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c38.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-38-generos-literarios-classicos-transgressoes/ebooks/em-lp-c38-obj1-generos-lirico-epico-narrativo-dramatico-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 38 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()

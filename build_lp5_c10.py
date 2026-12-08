# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 10: Fluência Leitora, Autonomia, Prosódia e Apreciação Crítica: Fato vs. Opinião
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
Linguagem simples, direta e adequada aos 10 anos (5º Ano EF1).
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-10-fluencia-fato-vs-opiniao\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef35lp05-fato-opiniao-apreciacao-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

OBJETO_SLUG = "fluencia-leitora-prosodia-fato-vs-opiniao"
HAB = "EF35LP05"

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "Um acontecimento real, que pode ser medido, provado por documentos ou experimentos e não depende do gosto pessoal, é um:",
        "a": "Fato.",
        "b": "Palpite.",
        "c": "Sonho.",
        "d": "Elogio.",
        "e": "Gosto pessoal.",
        "res": "Alternativa (A). O fato é um dado concreto e verificável na realidade, independentemente do que cada pessoa acha."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Quando alguém expressa seu gosto, sentimento, preferência ou julgamento pessoal sobre alguma coisa, está dando uma:",
        "a": "Medida exata.",
        "b": "Opinião.",
        "c": "Data histórica.",
        "d": "Lei da Física.",
        "e": "Regra de tabuada.",
        "res": "Alternativa (B). A opinião reflete o ponto de vista, a preferência ou o sentimento de quem fala, podendo variar de pessoa para pessoa."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Qual das frases abaixo apresenta um FATO que pode ser comprovado na realidade?",
        "a": "O inverno é a estação mais bonita e charmosa do ano.",
        "b": "Sorvete de morango é muito mais gostoso que o de limão.",
        "c": "A água pura ao nível do mar ferve a 100 graus Celsius.",
        "d": "Aquele filme de aventura foi o mais emocionante da história.",
        "e": "Estudar à tarde é melhor do que estudar de manhã.",
        "res": "Alternativa (C). A temperatura de ebulição da água (100 graus Celsius ao nível do mar) pode ser medida com termômetro e comprovada por qualquer pessoa."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Assinale a alternativa que contém uma OPINIÃO pessoal (e não um fato comprovável):",
        "a": "O livro possui cento e vinte páginas numeradas.",
        "b": "A cidade de São Paulo foi fundada no ano de 1554.",
        "c": "O Brasil fica localizado na América do Sul.",
        "d": "As ilustrações deste livro são deslumbrantes e perfeitas.",
        "e": "Uma semana inteira tem sete dias.",
        "res": "Alternativa (D). Achar as ilustrações 'deslumbrantes e perfeitas' é uma avaliação de gosto pessoal (opinião)."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Na frase 'Eu acho que o livro de mistério é mais divertido', qual expressão deixa claro que se trata de uma opinião?",
        "a": "O livro.",
        "b": "De mistério.",
        "c": "É mais.",
        "d": "Ponto final.",
        "e": "Eu acho que (verbo de opinião pessoal).",
        "res": "Alternativa (E). Verbos como 'achar', 'acreditar', 'preferir' e 'considerar' anunciam o ponto de vista pessoal do falante."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Em 'O atleta correu os cem metros em dez segundos', temos um fato. Qual palavra transforma a frase em opinião em 'O atleta fez uma corrida genial'?",
        "a": "O adjetivo 'genial', que expressa admiração pessoal.",
        "b": "O substantivo 'atleta'.",
        "c": "O artigo definido 'uma'.",
        "d": "O verbo 'fez'.",
        "e": "O substantivo 'corrida'.",
        "res": "Alternativa (A). Adjetivos valorativos ('genial', 'lindo', 'horrível', 'maravilhoso') mostram a opinião e o sentimento de quem escreve."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Na leitura em voz alta, a musicalidade da voz (subir ou descer o tom e fazer pausas conforme a pontuação) chama-se:",
        "a": "Ordem alfabética.",
        "b": "Prosódia.",
        "c": "Caligrafia.",
        "d": "Dicionário.",
        "e": "Margem.",
        "res": "Alternativa (B). Prosódia é a entonação, o ritmo e a melodia que damos à voz durante a leitura oral."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Quando lemos uma frase afirmativa terminada com ponto final (.), o que acontece com o tom da nossa voz no final da frase?",
        "a": "A voz sobe bem agudo como se fosse uma pergunta.",
        "b": "A voz dá um grito de susto.",
        "c": "O tom de voz desce suavemente, mostrando que a ideia terminou.",
        "d": "A voz para no meio da primeira palavra.",
        "e": "O leitor precisa sussurrar todas as sílabas.",
        "res": "Alternativa (C). O ponto final pede uma cadência descendente (a voz desce no fim), indicando certeza e encerramento da frase."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Ao ler a pergunta 'Você terminou a tarefa de casa?', como deve ficar a entonação da voz na última palavra?",
        "a": "Baixa e sem nenhuma expressão.",
        "b": "Cortada por cinco pausas longas.",
        "c": "Igual à leitura de uma lista de números.",
        "d": "Com tom ascendente (subindo a voz no final), indicando que esperamos uma resposta.",
        "e": "Em silêncio total na última sílaba.",
        "res": "Alternativa (D). Nas perguntas diretas com ponto de interrogação (?), nossa voz sobe de tom no final da frase."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Na frase 'Infelizmente, a chuva cancelou o piquenique da turma', a palavra 'Infelizmente' mostra:",
        "a": "Quantos milímetros de chuva caíram do céu.",
        "b": "O horário exato em que o piquenique ia começar.",
        "c": "Um fato científico sobre as nuvens.",
        "d": "O nome do parque onde a turma ia brincar.",
        "e": "O sentimento de tristeza e a avaliação pessoal de quem falou sobre a chuva.",
        "res": "Alternativa (E). Advérbios como 'infelizmente' e 'felizmente' revelam o sentimento pessoal do falante diante do fato."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Qual sinal de pontuação orienta o leitor a fazer apenas uma pausa curta na voz, sem derrubar o tom, pois a frase ainda vai continuar?",
        "a": "Vírgula (,).",
        "b": "Ponto final (.).",
        "c": "Ponto de interrogação (?).",
        "d": "Ponto de exclamação (!).",
        "e": "Aspas (\" \").",
        "res": "Alternativa (A). A vírgula marca uma pequena pausa rítmica para respirar e organizar os termos dentro da mesma frase."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "O que significa fazer a 'apreciação crítica' de um texto que acabamos de ler?",
        "a": "Falar mal de todos os livros da biblioteca sem ler nenhum.",
        "b": "Refletir sobre as ideias do texto, separar fatos de opiniões e formar um ponto de vista próprio com bons argumentos.",
        "c": "Decorar o número de todas as páginas do capítulo.",
        "d": "Copiar o texto inteiro com letra de forma.",
        "e": "Achar que tudo o que aparece na internet é verdade.",
        "res": "Alternativa (B). Ser um leitor crítico é pensar sobre o que leu, avaliar os argumentos do autor e posicionar-se com respeito e razão."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Na frase 'A escola possui seiscentos alunos matriculados neste ano', temos um:",
        "a": "Julgamento de beleza.",
        "b": "Gosto musical.",
        "c": "Fato (dado numérico que pode ser conferido na secretaria da escola).",
        "d": "Sentimento de medo.",
        "e": "Conselho de amigo.",
        "res": "Alternativa (C). A quantidade de estudantes matriculados é um fato objetivo comprovável nos registros da escola."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Se um colega diz 'Seiscentos alunos é gente demais e deixa o pátio muito barulhento', ele está expressando:",
        "a": "Uma lei da matemática.",
        "b": "Um fato histórico do século passado.",
        "c": "Uma regra de ortografia.",
        "d": "Uma opinião pessoal sobre o número de alunos.",
        "e": "A data de fundação do colégio.",
        "res": "Alternativa (D). Achar que 'é gente demais' é uma avaliação pessoal; outro colega pode achar ótimo ter muitos amigos no pátio."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Para que a leitura em voz alta seja agradável de ouvir, a velocidade do leitor do 5º ano deve ser:",
        "a": "Lenta como uma tartaruga, parando dez segundos em cada sílaba.",
        "b": "Disparada como um foguete, engolindo o final das palavras.",
        "c": "Sem respirar do começo ao fim da página.",
        "d": "Aos gritos em todas as frases afirmativas.",
        "e": "Equilibrada e natural (nem silabada nem apressada), permitindo entender cada ideia com clareza.",
        "res": "Alternativa (E). A fluência ideal combina ritmo natural de conversa, respiração tranquila e pronúncia clara das palavras."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Quando o texto traz reticências (...), como em 'Não sei se devo entrar naquela caverna...', como fica a voz na leitura?",
        "a": "Com o fôlego suspenso, transmitindo dúvida, hesitação ou mistério.",
        "b": "Rápida e alegre como quem ganhou um prêmio.",
        "c": "Igual a um ponto final definitivo.",
        "d": "Com voz de ordem militar severa.",
        "e": "Soletrando letra por letra.",
        "res": "Alternativa (A). As reticências pedem que a voz fique em suspensão no final, mostrando ao ouvinte que o pensamento ficou no ar."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Qual palavra abaixo costuma funcionar como pista de OPINIÃO quando aparece qualificando um filme ou passeio?",
        "a": "Brasileiro.",
        "b": "Maravilhoso.",
        "c": "Mensal.",
        "d": "Gratuito.",
        "e": "Escolar.",
        "res": "Alternativa (B). 'Maravilhoso' é um adjetivo que expressa encantamento e avaliação pessoal, ao contrário de adjetivos objetivos como 'gratuito' ou 'escolar'."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Em 'O livro O Menino das Estrelas foi escrito pelo autor paulista Roberto Ramos', temos:",
        "a": "Uma crítica negativa contra o livro.",
        "b": "Um elogio exagerado à capa da obra.",
        "c": "Um fato sobre o título e a autoria do livro.",
        "d": "Uma dúvida sem resposta.",
        "e": "Uma opinião sobre o preço do papel.",
        "res": "Alternativa (C). O título da obra e o nome do autor impresso na capa são fatos objetivos e verificáveis."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Ao ler uma frase terminada com ponto de exclamação (!), como 'Nós conseguimos vencer o torneio!', a voz deve transmitir:",
        "a": "Sono e desânimo total.",
        "b": "Dúvida sobre quem jogou.",
        "c": "Falta de ar na primeira palavra.",
        "d": "Energia, entusiasmo e emoção viva.",
        "e": "Silêncio absoluto.",
        "res": "Alternativa (D). O ponto de exclamação orienta uma entonação cheia de vida, expressando alegria, surpresa ou admiração."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Por que duas pessoas honestas podem ter opiniões diferentes sobre o mesmo quadro de pintura?",
        "a": "Porque uma delas não sabe enxergar as cores.",
        "b": "Porque quadros de pintura não existem na realidade.",
        "c": "Porque é proibido gostar de arte na escola.",
        "d": "Porque o nome do pintor muda a cada minuto.",
        "e": "Porque a opinião sobre beleza depende do gosto, da sensibilidade e da experiência pessoal de cada observador.",
        "res": "Alternativa (E). Ao contrário dos fatos (que são únicos), as opiniões estéticas e de gosto pessoal admitem pontos de vista diferentes."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Se um jogador de futebol muito famoso disser na televisão 'O sorvete de flocos é o melhor do mundo', essa frase vira um fato?",
        "a": "Não; continua sendo apenas a opinião pessoal dele, pois a fama de alguém não transforma gosto pessoal em fato científico.",
        "b": "Sim, porque tudo o que uma pessoa famosa fala vira lei da natureza.",
        "c": "Sim, porque o sabor do sorvete pode ser medido com uma régua.",
        "d": "Não, porque jogadores de futebol não podem tomar sorvete.",
        "e": "Sim, desde que ele fale a frase usando ponto final.",
        "res": "Alternativa (A). Mesmo autoridades, cientistas ou pessoas famosas têm preferências pessoais; gosto individual nunca deixa de ser opinião."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Leia: 'A praia de Boa Viagem fica no Recife e é a praia mais encantadora de todo o litoral'. O que há nesse período?",
        "a": "Apenas duas opiniões pessoais sem nenhum dado geográfico.",
        "b": "Uma mistura de fato ('fica no Recife') com opinião pessoal ('é a praia mais encantadora de todo o litoral').",
        "c": "Apenas dois fatos comprovados por satélite espacial.",
        "d": "Uma pergunta direta sobre a temperatura da água do mar.",
        "e": "Uma regra de matemática sobre a largura da areia.",
        "res": "Alternativa (B). A localização no mapa ('fica no Recife') é um fato geográfico; já o elogio ('mais encantadora') é uma opinião subjetiva."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Compare a leitura oral de 'Você terminou a tarefa.' (1), 'Você terminou a tarefa?' (2) e 'Você terminou a tarefa!' (3). O que muda?",
        "a": "As palavras escritas mudam completamente de uma frase para a outra.",
        "b": "Apenas a frase 1 possui verbo conjugado no passado.",
        "c": "As palavras são as mesmas, mas a pontuação e a entonação transformam a frase em certeza (1), pergunta (2) ou admiração (3).",
        "d": "Nas três frases o leitor deve manter o mesmo tom robótico de voz.",
        "e": "A frase 3 indica que o aluno não fez nenhuma lição.",
        "res": "Alternativa (C). A prosódia guiada pela pontuação muda totalmente a intenção comunicativa das mesmas quatro palavras."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Por que a frase 'Infelizmente choveu ontem no sertão' mostra como uma avaliação depende do ponto de vista de quem fala?",
        "a": "Porque no sertão nunca cai nenhuma gota de chuva.",
        "b": "Porque a palavra 'ontem' é um adjetivo de beleza.",
        "c": "Porque a chuva não é um fenômeno da natureza.",
        "d": "Porque o fato é que choveu, mas enquanto um turista pode achar ruim ('infelizmente'), para o agricultor a chuva é uma alegria ('felizmente').",
        "e": "Porque 'infelizmente' significa que choveu muito pouco.",
        "res": "Alternativa (D). O mesmo fato ('choveu ontem') pode receber avaliações opostas dependendo da necessidade de cada pessoa."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Qual erro de prosódia acontece quando um estudante lê afirmações comuns subindo o tom da voz no final de cada frase?",
        "a": "Ele transforma todas as frases em gritos de socorro.",
        "b": "Ele lê rápido demais e engole as sílabas iniciais.",
        "c": "Ele troca os substantivos por verbos no infinitivo.",
        "d": "Ele faz pausas de um minuto em cada vírgula.",
        "e": "Ele faz as afirmações soarem como perguntas inseguras, confundindo quem está ouvindo a explicação.",
        "res": "Alternativa (E). Subir o tom no final é a marca da interrogação (?); frases declarativas pedem que a voz desça com firmeza no ponto final."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Em um texto sobre reciclagem de lixo, qual é a diferença entre o 'tema do texto' e a 'opinião do autor'?",
        "a": "O tema é o assunto geral ('a reciclagem do lixo'), e a opinião é a ideia que o autor defende sobre como resolver esse problema.",
        "b": "O tema é sempre uma mentira e a opinião é sempre um número.",
        "c": "Não existe diferença entre assunto e opinião.",
        "d": "O tema só aparece na última linha e a opinião fica no dicionário.",
        "e": "A opinião do autor é o nome da cidade onde o lixo é coletado.",
        "res": "Alternativa (A). O tema responde a 'sobre o que o texto fala?'; a opinião (ou tese) responde a 'o que o autor defende sobre esse assunto?'."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Por que mesmo durante a leitura silenciosa (com os olhos) é importante respeitar mentalmente o ritmo das vírgulas e pontos?",
        "a": "Para que as pessoas da sala ao lado escutem nossa voz.",
        "b": "Porque nossa mente também 'ouve' a estrutura da frase, e respeitar as pausas evita misturar ideias de orações diferentes.",
        "c": "Porque sem falar alto é impossível entender uma palavra.",
        "d": "Para gastar mais tempo olhando para o papel em branco.",
        "e": "Porque na leitura silenciosa os pontos finais desaparecem.",
        "res": "Alternativa (B). A pontuação organiza os blocos lógicos do pensamento tanto quando lemos em voz alta quanto quando lemos em silêncio."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Como podemos aplicar o 'teste da contestação' para descobrir se a frase 'Aquele filme é longo, tem três horas, e é muito chato' tem fato ou opinião?",
        "a": "Riscando todos os números que aparecem na frase.",
        "b": "Perguntando se o cinema vende pipoca doce ou salgada.",
        "c": "Verificando no relógio que 'tem três horas' é um fato inegável, mas 'é muito chato' é opinião, pois outra pessoa pode achar o filme ótimo.",
        "d": "Dizendo que três horas duram apenas dez minutos.",
        "e": "Classificando toda a frase apenas como fato científico.",
        "res": "Alternativa (C). A duração de 3 horas é medida pelo relógio (fato); já achar 'chato' ou 'longo demais' varia conforme o gosto do espectador (opinião)."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Em 'Os especialistas consideram essa vacina muito importante, pois ela reduziu os casos da doença em 90%', separe a avaliação do fato:",
        "a": "Fato: consideram importante; Opinião: reduziu em 90%.",
        "b": "As duas partes são apenas palpites sem comprovação.",
        "c": "O número 90% é um adjetivo que indica beleza artística.",
        "d": "A avaliação dos especialistas está em 'consideram muito importante', apoiada no fato estatístico comprovado de que 'reduziu os casos em 90%'.",
        "e": "Não há nenhum verbo nem número na frase.",
        "res": "Alternativa (D). O dado medido ('reduziu em 90%') é o fato concreto que serve de base para o julgamento ('consideram muito importante')."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "O que acontece quando um leitor troca palavras durante a leitura por falta de atenção (lendo 'cadeira' onde está escrito 'cabeça')?",
        "a": "A história fica mais engraçada e mais fácil de resumir.",
        "b": "Ele demonstra alta precisão na decodificação.",
        "c": "As duas palavras são sinônimas e não mudam nada.",
        "d": "Ele ganha tempo e compreende melhor o parágrafo.",
        "e": "Ele perde a precisão da leitura e destrói a coerência da frase, precisando voltar e reler com atenção.",
        "res": "Alternativa (E). A precisão em ler exatamente a palavra escrita é o primeiro pilar da fluência; adivinhar palavras parecidas distorce o sentido."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Quando um aluno lê uma reportagem cheia de dados verdadeiros sobre o clima, mas discorda da opinião final do jornalista, o que ele deve fazer?",
        "a": "Respeitar e aproveitar os dados verdadeiros da pesquisa, mesmo tendo uma opinião diferente sobre a conclusão final.",
        "b": "Dizer que todos os dados científicos e medições de temperatura são mentira.",
        "c": "Nunca mais ler nenhum jornal ou livro de ciências.",
        "d": "Ser obrigado a concordar com tudo sem pensar.",
        "e": "Apagar os números da reportagem com caneta preta.",
        "res": "Alternativa (A). O leitor maduro sabe separar os fatos comprovados (que devem ser respeitados) da interpretação opinativa (sobre a qual se pode debater)."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Por que dizer 'Todo mundo sabe que futebol é melhor que vôlei' é um erro de argumentação?",
        "a": "Porque vôlei não é considerado um esporte escolar.",
        "b": "Porque tenta disfarçar uma preferência pessoal (opinião) como se fosse uma verdade universal aceita por todas as pessoas.",
        "c": "Porque a palavra futebol não existe no dicionário.",
        "d": "Porque esportes só podem ser comparados no inverno.",
        "e": "Porque é um fato provado em laboratório que futebol é melhor.",
        "res": "Alternativa (B). Generalizar um gosto pessoal usando 'todo mundo sabe' tenta impor uma opinião subjetiva como se fosse um fato indiscutível."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Na leitura teatral da fala '— Você terminou a tarefa antes do almoço?!', o sinal combinado '?!' orienta o ator a usar uma entonação de:",
        "a": "Certeza calma e voz bem baixa.",
        "b": "Leitura de uma lista de compras do mercado.",
        "c": "Pergunta carregada de surpresa, espanto ou desconfiança.",
        "d": "Pausa silenciosa de cinco minutos.",
        "e": "Tristeza profunda por ter perdido o caderno.",
        "res": "Alternativa (C). A união da interrogação com a exclamação ('?!') pede que a voz suba em tom de pergunta misturada com grande espanto."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Assinale a alternativa em que TODAS as palavras são verbos que costumam introduzir uma OPINIÃO ou crença pessoal:",
        "a": "Nascer, medir, pesar, ferver.",
        "b": "Fundar, localizar, somar, dividir.",
        "c": "Chover, ventar, amanhecer, anoitecer.",
        "d": "Achar, acreditar, preferir, supor.",
        "e": "Caminhar, correr, pular, nadar.",
        "res": "Alternativa (D). Verbos de julgamento e sentimento ('achar, acreditar, preferir, supor') marcam a visão subjetiva de quem fala."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Em História, quando lemos a carta de um navegador de 1500 dizendo 'Encontramos um rio largo (1) e costumes muito estranhos nos nativos (2)', temos:",
        "a": "Duas opiniões pessoais sem nenhum fato.",
        "b": "Dois fatos científicos medidos com aparelhos.",
        "c": "Em (1) uma opinião e em (2) um fato geográfico.",
        "d": "Nenhuma informação sobre a viagem de navio.",
        "e": "Em (1) um fato físico observável (a presença do rio) e em (2) uma opinião pessoal baseada na visão dos europeus ('costumes estranhos').",
        "res": "Alternativa (E). Existir um rio no local é um fato geográfico; julgar a cultura indígena como 'estranha' era a opinião pessoal do navegador europeu."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Como podemos reescrever 'O basquete é o esporte mais divertido do mundo' para deixar claro e honesto que se trata de uma opinião pessoal?",
        "a": "'Na minha opinião, o basquete é o esporte mais divertido de praticar.'",
        "b": "'A ciência provou hoje que o basquete é o mais divertido.'",
        "c": "'É proibido por lei gostar de outro esporte além do basquete.'",
        "d": "'O basquete não usa bola nem cesta na quadra.'",
        "e": "'Todos os habitantes da Terra preferem o basquete.'",
        "res": "Alternativa (A). Usar expressões como 'na minha opinião', 'para mim' ou 'eu considero' mostra respeito à diversidade de gostos."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Durante a leitura em voz alta de um parágrafo longo, em que momentos o leitor deve aproveitar para respirar e renovar o fôlego?",
        "a": "No meio das sílabas de uma mesma palavra comprida.",
        "b": "Nas pausas naturais indicadas pelas vírgulas, pontos e vírgulas e pontos finais.",
        "c": "Somente quando terminar de ler o capítulo inteiro.",
        "d": "Entre o artigo 'o' e o substantivo 'menino'.",
        "e": "Apenas nas palavras escritas com letra maiúscula.",
        "res": "Alternativa (B). Respeitar a pontuação permite respirar nos intervalos certos sem cortar o sentido das frases ao meio."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Leia a propaganda: 'Compre o caderno Estrela: tem 200 folhas com pauta (1) e vai deixar sua letra mil vezes mais linda na hora (2)!'. Analise (1) e (2):",
        "a": "Tanto (1) quanto (2) são fatos comprovados na fábrica.",
        "b": "(1) é um exagero publicitário e (2) é a medida do papel.",
        "c": "(1) é um fato sobre o produto (quantidade de folhas), e (2) é uma promessa opinativa e exagerada para convencer o comprador.",
        "d": "A propaganda não traz nenhuma informação sobre cadernos.",
        "e": "O número 200 é um adjetivo que indica sentimento.",
        "res": "Alternativa (C). Ter 200 folhas pautadas é um fato verificável; prometer 'letra mil vezes mais linda na hora' é um apelo opinativo de propaganda."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Qual estudante fez uma leitura com erro de precisão por suprimir (cortar) o final das palavras?",
        "a": "Ana leu 'Os meninos foram ao parque' pronunciando claramente os plurais.",
        "b": "Beto fez uma pausa curta na vírgula e desceu o tom no ponto.",
        "c": "Carla subiu a voz ao ler a pergunta do personagem.",
        "d": "Diego leu 'Os menino foi no parque' onde estava escrito 'Os meninos foram ao parque'.",
        "e": "Elena leu cerca de 120 palavras por minuto com clareza.",
        "res": "Alternativa (D). Cortar o '-s' do plural ou alterar a forma verbal impressa no texto prejudica a precisão e a concordância da leitura."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Qual das frases abaixo usa um advérbio para mostrar que o autor ficou surpreso com o fato narrado?",
        "a": "A tartaruga caminhou lentamente pela areia da praia.",
        "b": "O ônibus escolar estacionou aqui em frente ao portão.",
        "c": "Ontem os alunos visitaram o museu de ciências.",
        "d": "Não encontramos a chave da biblioteca na gaveta.",
        "e": "Surpreendentemente, a pequena equipe estreante venceu o campeão do torneio.",
        "res": "Alternativa (E). O advérbio modalizador 'Surpreendentemente' revela a reação de espanto e admiração do autor diante da vitória."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Leia a resenha: 'O filme dura 90 minutos e foi dirigido por Ana Luz (I). É uma obra-prima emocionante que faz qualquer pessoa chorar de alegria (II)'. Classifique:",
        "a": "O trecho I apresenta fatos objetivos da ficha técnica; o trecho II apresenta a opinião entusiasmada do crítico de cinema.",
        "b": "O trecho I é uma opinião subjetiva; o trecho II é um fato medido por relógio.",
        "c": "Ambos os trechos trazem apenas fatos comprovados em cartório.",
        "d": "Ambos os trechos trazem apenas opiniões sem nenhuma informação real.",
        "e": "O nome da diretora Ana Luz é um adjetivo valorativo.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A duração ('90 minutos') e a direção ('Ana Luz') no trecho I são dados concretos e verificáveis.\n\n- **Etapa 2:** Chamar de 'obra-prima emocionante' e dizer que 'faz qualquer pessoa chorar' (trecho II) são julgamentos pessoais do resenhista."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Compare as duas frases sobre o mesmo jogador: 1. 'Lucas marcou três gols na final do campeonato.' / 2. 'Lucas é o jogador mais genial da escola.' Por que diferem?",
        "a": "Porque a frase 1 tem adjetivos de opinião e a frase 2 tem apenas números.",
        "b": "Porque a frase 1 registra um fato incontestável (basta olhar a súmula do jogo), enquanto a frase 2 emite um juízo de valor ('mais genial').",
        "c": "Porque ninguém pode contar quantos gols ocorrem em uma partida.",
        "d": "Porque a palavra 'três' é uma opinião pessoal do juiz.",
        "e": "Porque as duas frases dizem que Lucas não jogou a partida final.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Marcar três gols é um evento físico e numérico que pode ser checado por qualquer espectador (fato).\n\n- **Etapa 2:** O superlativo 'mais genial da escola' expressa admiração subjetiva e pode gerar discordância entre os torcedores (opinião)."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Analise: 'Lamentavelmente, apenas 30% do lixo daquela cidade é enviado para a reciclagem'. Quais elementos constroem a opinião e o fato nessa frase?",
        "a": "Tudo na frase é opinião porque números sempre mentem.",
        "b": "A palavra 'Lamentavelmente' é um fato e '30%' é uma opinião.",
        "c": "O dado '30% é enviado para a reciclagem' é o fato; já 'Lamentavelmente' e 'apenas' mostram a crítica do autor ao índice baixo.",
        "d": "A frase elogia a prefeitura por reciclar todo o lixo da cidade.",
        "e": "Não existe nenhuma marca de avaliação pessoal na sentença.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O percentual de 30% é um dado medido pela coleta urbana (fato).\n\n- **Etapa 2:** O advérbio 'Lamentavelmente' e a palavra 'apenas' revelam o posicionamento crítico do autor, que julga essa quantidade insuficiente."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Em uma discussão na sala, Pedro disse: 'Você não sabe nada, sua ideia para a feira é horrível!'. Já Sofia disse: 'Entendo sua ideia, mas acho que a maquete de vulcão cabe melhor na mesa'. Quem fez uma boa apreciação crítica?",
        "a": "Pedro, porque gritar e ofender o colega convence mais rápido.",
        "b": "Nenhum dos dois, pois é proibido conversar sobre a feira de ciências.",
        "c": "Ambos agiram com educação e apresentaram fatos científicos.",
        "d": "Sofia, pois ouviu com respeito e apresentou um argumento lógico e prático ('cabe melhor na mesa'), sem atacar o colega.",
        "e": "Pedro, porque a palavra 'horrível' é um dado matemático.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A apreciação crítica cidadã baseia-se no respeito mútuo e na apresentação de motivos racionais.\n\n- **Etapa 2:** Enquanto Pedro usou ofensa pessoal sem argumento, Sofia dialogou com educação e justificou sua preferência com um critério prático."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Observe como um ator lê três linhas de um roteiro: 1. 'Chove lá fora.' (voz firme que desce) / 2. 'Chove lá fora?' (voz que sobe) / 3. 'Que chuva forte!' (voz intensa). Essa variação é:",
        "a": "Um defeito grave de leitura que confunde a plateia.",
        "b": "Uma prova de que o ator não sabe ler palavras com CH.",
        "c": "O uso de sinônimos e antônimos no dicionário.",
        "d": "Uma leitura silabada de quem está aprendendo o alfabeto.",
        "e": "O domínio da prosódia expressiva, em que a entonação da voz traduz fielmente a pontuação e o sentido de cada frase.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Na escrita, os sinais '.', '?' e '!' marcam diferentes intenções comunicativas.\n\n- **Etapa 2:** Na leitura oral, a prosódia transforma esses sinais gráficos em curvas melódicas da voz (descendente na afirmação, ascendente na pergunta e enfática na exclamação)."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Como diferenciar um adjetivo que indica FATO ('mesa redonda de madeira') de um adjetivo que indica OPINIÃO ('mesa maravilhosa e elegante')?",
        "a": "'Redonda' descreve o formato físico verificável por todos; 'maravilhosa e elegante' expressam um julgamento de beleza que depende do gosto pessoal.",
        "b": "'Redonda' é uma opinião e 'maravilhosa' é uma medida geométrica.",
        "c": "Todos os adjetivos da língua portuguesa expressam apenas opinião.",
        "d": "'Madeira' é um verbo e 'elegante' é um pronome pessoal.",
        "e": "Não é possível saber se uma mesa é redonda olhando para ela.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Existem adjetivos objetivos que descrevem formato, matéria ou origem ('redonda', 'escolar', 'brasileira') e constituem fatos.\n\n- **Etapa 2:** Já os adjetivos valorativos ('maravilhosa', 'elegante', 'feia') traduzem a impressão estética subjetiva do observador (opinião)."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Leia: 'O rio Tietê nasce em Salesópolis e atravessa o estado de São Paulo (1). É muito triste e vergonhoso ver que as pessoas jogam lixo em suas águas (2)'. Temos:",
        "a": "Em (1) uma opinião política e em (2) um dado geográfico.",
        "b": "Em (1) um fato geográfico sobre a nascente do rio; em (2) um julgamento de indignação ('triste e vergonhoso') diante da poluição.",
        "c": "Duas frases sem nenhum verbo e sem sentido completo.",
        "d": "Apenas opiniões contra o estado de São Paulo.",
        "e": "Uma notícia que defende jogar lixo nos rios brasileiros.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O local onde o rio nasce e o caminho que percorre no mapa (1) são fatos geográficos comprovados.\n\n- **Etapa 2:** Na frase (2), além do fato da poluição, os adjetivos 'triste e vergonhoso' expressam a avaliação moral e cidadã do autor."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Por que um cidadão precisa saber separar fatos de opiniões quando assiste a propagandas comerciais ou discursos na televisão?",
        "a": "Para decorar o nome de todos os apresentadores de tevê.",
        "b": "Para comprar todos os produtos anunciados sem olhar o preço.",
        "c": "Para não ser enganado por elogios exagerados ou promessas sem provas, baseando suas escolhas em informações reais e verificáveis.",
        "d": "Porque na televisão é proibido falar qualquer fato verdadeiro.",
        "e": "Para aprender a falar rápido sem usar vírgulas.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Propagandas e discursos costumam misturar dados reais com adjetivos exagerados para persuadir o público.\n\n- **Etapa 2:** O leitor crítico filtra os apelos emocionais e verifica quais afirmações possuem comprovação factual."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Um aluno leu a frase 'O gato preto dormia, tranquilo, no sofá da sala' sem fazer nenhuma pausa nas vírgulas e parando no meio de 'dormia'. Qual foi o efeito?",
        "a": "A leitura ficou muito mais expressiva e fácil de entender.",
        "b": "O gato da história mudou de cor para branco.",
        "c": "Ele acertou a prosódia recomendada para o quinto ano.",
        "d": "O ritmo da frase quebrou, prejudicando tanto a beleza da leitura oral quanto a compreensão de quem escutava.",
        "e": "As vírgulas perderam sua função sintática no caderno.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** As vírgulas em ', tranquilo,' existem justamente para destacar o estado calmo do animal com duas breves pausas.\n\n- **Etapa 2:** Ignorar as vírgulas e parar dentro de um verbo ('dor-mia') destrói a fluência rítmica e dificulta a escuta."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Analise as três frases sobre o Sol: I. 'O Sol é a estrela central do Sistema Solar.' / II. 'O pôr do sol na praia é o espetáculo mais poético da Terra.' / III. 'A luz do Sol leva cerca de 8 minutos para chegar à Terra.' Quais são fatos?",
        "a": "Apenas a frase II é um fato astronômico.",
        "b": "As frases I e II são fatos, e a III é opinião.",
        "c": "Nenhuma das três é fato científico.",
        "d": "Todas as três são opiniões poéticas.",
        "e": "As frases I e III são fatos científicos da Astronomia, enquanto a frase II é uma opinião estética e poética.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Ser a estrela central (I) e o tempo de viagem da luz no espaço (III) são medições astronômicas comprovadas (fatos).\n\n- **Etapa 2:** Classificar o pôr do sol como 'o espetáculo mais poético' (II) é uma apreciação de beleza pessoal (opinião)."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Na frase 'Felizmente, o bombeiro salvou o cachorrinho que havia caído no buraco', o que restará se retirarmos a palavra de opinião 'Felizmente,'?",
        "a": "Restará apenas o relato puro do fato ocorrido: 'O bombeiro salvou o cachorrinho que havia caído no buraco'.",
        "b": "A frase ficará sem nenhum verbo e perderá todo o sentido.",
        "c": "O cachorrinho continuará preso dentro do buraco.",
        "d": "A frase passará a ser uma pergunta direta ao bombeiro.",
        "e": "Restará apenas uma opinião sem nenhum acontecimento real.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O advérbio 'Felizmente' é a marca que expressa o alívio emocional do narrador diante do resgate.\n\n- **Etapa 2:** Ao retirar esse comentador subjetivo, permanece o núcleo factual objetivo da notícia ('o bombeiro salvou o cachorrinho...')."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Qual conjunto reúne os quatro pilares que sustentam uma excelente fluência na leitura em voz alta no 5º ano?",
        "a": "Gritar alto, ler correndo, pular palavras difíceis e ignorar pontos.",
        "b": "Precisão na leitura das palavras, velocidade adequada (110 a 130 palavras/min), prosódia expressiva (entonação) e controle da respiração.",
        "c": "Soletrar sílaba por sílaba, subir o tom nos pontos finais e não respirar.",
        "d": "Decorar o texto sem olhar para o papel e inventar finais diferentes.",
        "e": "Ler apenas palavras curtas e pular todas as frases com vírgula.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O leitor fluente decodifica com exatidão e mantém ritmo natural (cerca de 110 a 130 palavras por minuto no 5º ano).\n\n- **Etapa 2:** Além disso, modula a voz pela pontuação (prosódia) e coordena o fôlego nas pausas sintáticas."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Leia: 'A Feira do Livro recebeu dois mil visitantes no sábado (1). Na minha visão, o evento foi um sucesso extraordinário e merece acontecer todo mês (2)'. Qual a relação entre (1) e (2)?",
        "a": "(1) é uma mentira e (2) é uma conta matemática.",
        "b": "(1) e (2) são fatos registrados na portaria do evento.",
        "c": "O autor apresenta primeiro um fato concreto (os dois mil visitantes em 1) para fundamentar e dar força à sua opinião favorável em (2).",
        "d": "O autor critica a feira e pede que ela seja proibida na cidade.",
        "e": "A expressão 'Na minha visão' transforma os dois mil visitantes em fantasia.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Uma boa opinião não surge do nada; ela se apoia em fatos da realidade.\n\n- **Etapa 2:** O número real de público ('dois mil visitantes') serve como base sólida para o autor defender a opinião de que o evento foi um sucesso."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Observe a entonação nas duas frases: A) 'O capitão disse: — Avançar!' / B) 'O soldado respondeu baixinho: — Mas... está tão escuro lá fora...'. Como a voz deve mudar de A para B?",
        "a": "Em A a voz deve ser tímida e com medo; em B a voz deve gritar com força.",
        "b": "Em ambas as falas a voz deve ser igual à leitura de um dicionário.",
        "c": "Em A a voz sobe como pergunta; em B a voz lê rápido sem pausas.",
        "d": "Em A a exclamação pede voz firme e energética de comando; em B as reticências pedem voz baixa, pausada e hesitante de medo.",
        "e": "O leitor deve pular os travessões e não ler nenhuma das duas falas.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A ordem '— Avançar!' com ponto de exclamação exige energia acústica e autoridade.\n\n- **Etapa 2:** Já a resposta do soldado com duas reticências ('— Mas... está tão escuro lá fora...') exige pausas de hesitação e tom contido."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Em qual das alternativas abaixo o autor misturou uma palavra de OPINIÃO dentro de uma frase que parecia apenas informar um fato?",
        "a": "O museu de história natural possui cinquenta esqueletos de dinossauros em exposição.",
        "b": "A partida de vôlei começou às quatorze horas na quadra coberta do colégio.",
        "c": "O livro de poemas foi publicado no ano de 2024 em Belo Horizonte.",
        "d": "A receita leva três xícaras de farinha de trigo e dois ovos.",
        "e": "O museu inaugurou ontem uma exposição chata e cansativa com cinquenta quadros antigos.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** As alternativas A, B, C e D trazem apenas dados objetivos (quantidades, horários, datas, locais e ingredientes).\n\n- **Etapa 2:** Na alternativa E, no meio dos fatos ('inaugurou ontem', 'cinquenta quadros'), o autor infiltrou os adjetivos opinativos 'chata e cansativa'."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Por que quando uma pessoa lê entendendo perfeitamente a pontuação (prosódia correta), quem está ouvindo percebe na hora que o leitor compreendeu o texto?",
        "a": "Porque para dar a emoção, as pausas e a curva certa da voz, o leitor precisa ter compreendido a estrutura e o sentido da frase.",
        "b": "Porque qualquer pessoa consegue fazer a entonação certa mesmo em uma língua que não conhece.",
        "c": "Porque a prosódia depende apenas de ter uma voz muito grossa.",
        "d": "Porque quem lê bonito nunca olha para as palavras impressas.",
        "e": "Porque a pontuação só existe nos livros do primeiro ano.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A entonação expressiva não é um enfeite separado da inteligência do texto.\n\n- **Etapa 2:** Dar a melodia exata a uma pergunta, ironia ou explicação entre vírgulas comprova que o leitor processou o sentido sintático da oração."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Leia dois comentários sobre o mesmo jogo de tabuleiro: 1. 'O jogo tem 40 cartas e regras para 4 participantes.' / 2. 'As regras são confusas demais e o jogo dá sono.' O que concluímos?",
        "a": "O comentário 1 é uma opinião e o comentário 2 é um fato matemático.",
        "b": "O comentário 1 traz fatos verificáveis na caixa do jogo; o comentário 2 traz a opinião negativa de um jogador que não gostou da partida.",
        "c": "O comentário 2 prova que a caixa do jogo veio sem cartas.",
        "d": "Os dois comentários elogiam a beleza do tabuleiro.",
        "e": "Ninguém pode verificar quantas cartas vêm dentro da caixa.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Contar 40 cartas e ler no manual que cabem 4 participantes (1) são fatos objetivos.\n\n- **Etapa 2:** Julgar as regras 'confusas demais' e dizer que 'dá sono' (2) representam a experiência subjetiva e opinativa daquele jogador."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Se um colega escrever no jornal mural da escola: 'Acho que deveríamos plantar árvores no pátio, porque o termômetro mostrou que a sombra reduz o calor em 4 graus', ele usou:",
        "a": "Apenas um palpite sem nenhuma justificativa.",
        "b": "Uma mentira sobre o funcionamento dos termômetros.",
        "c": "Uma opinião propositiva ('Acho que deveríamos plantar...') muito bem sustentada por um fato científico medido ('reduz o calor em 4 graus').",
        "d": "Uma ordem autoritária proibindo os alunos de irem ao pátio.",
        "e": "Uma frase nominal sem nenhum verbo nem conectivo.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O estudante inicia apresentando sua proposta/opinião com 'Acho que deveríamos...'.\n\n- **Etapa 2:** Em seguida, fortalece seu ponto de vista com um fato comprovado por medição ('o termômetro mostrou que a sombra reduz o calor em 4 graus')."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Qual das frases abaixo apresenta APENAS fatos objetivos, sem nenhum adjetivo elogioso, sem advérbio de avaliação e sem verbo de opinião?",
        "a": "Infelizmente, o ônibus atrasou dez minutos na avenida.",
        "b": "Eu acredito que a biblioteca nova ficou maravilhosa.",
        "c": "O talentoso cantor apresentou uma música belíssima ontem.",
        "d": "A biblioteca municipal funciona de segunda a sexta-feira e conta com três mil livros infantis.",
        "e": "Sorvete de creme é claramente a sobremesa mais saborosa do verão.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Nas opções A, B, C e E aparecem marcas claras de opinião ('Infelizmente', 'Eu acredito/maravilhosa', 'talentoso/belíssima', 'claramente/mais saborosa').\n\n- **Etapa 2:** A opção D informa exclusivamente os dias de funcionamento e o acervo numérico da biblioteca, sendo 100% factual."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Por que unir 'fluência leitora' e 'senso crítico (fato vs. opinião)' forma um estudante autônomo ao final do 5º ano?",
        "a": "Porque ele passa a ler sem precisar respeitar os pontos finais.",
        "b": "Porque ele aprende a decorar textos sem saber o que significam.",
        "c": "Porque ele passa a discordar até das contas da tabuada.",
        "d": "Porque ele nunca mais precisará consultar um dicionário.",
        "e": "Porque a fluência permite ler com clareza e naturalidade, enquanto o senso crítico permite avaliar as informações com inteligência.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** A dimensão expressiva (fluência e prosódia) garante que o aluno leia sem tropeços e compreenda a melodia do texto.\n\n- **Etapa 2:** A dimensão reflexiva (distinguir fato de opinião) garante que ele não seja manipulado e saiba construir seus próprios argumentos."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 10)...")

assert len(questions) == 60, f"Total incorreto: {len(questions)}"

gabs = [q["gab"] for q in questions]
cont_gabs = Counter(gabs)
print(f"Distribuição de Gabaritos: {dict(cont_gabs)}")
for letra in ["A", "B", "C", "D", "E"]:
    assert cont_gabs[letra] == 12, f"Letra {letra} não tem 12 ocorrências (tem {cont_gabs[letra]})"

streak = 1
for i in range(1, len(gabs)):
    if gabs[i] == gabs[i-1]:
        streak += 1
        assert streak <= 3, f"Streak de {gabs[i]} maior que 3 na questão {i+1}"
    else:
        streak = 1

for q in questions:
    q_id = q["id"]
    enunc = q["enunciado"]
    assert len(enunc) <= 340, f"Questão {q_id}: Enunciado longo ({len(enunc)} chars): {enunc}"
    for alt_letra in ["a", "b", "c", "d", "e"]:
        alt_txt = q[alt_letra]
        assert len(alt_txt) <= 150, f"Questão {q_id} ({alt_letra}): Alternativa longa ({len(alt_txt)} chars): {alt_txt}"

enuncs = [(q["id"], q["enunciado"]) for q in questions]
too_similar = []
for i in range(len(enuncs)):
    for j in range(i + 1, len(enuncs)):
        id1, t1 = enuncs[i]
        id2, t2 = enuncs[j]
        ratio = difflib.SequenceMatcher(None, t1, t2).ratio()
        if ratio >= 0.55:
            too_similar.append((id1, id2, ratio, t1, t2))

if too_similar:
    print(f"ALERTA: {len(too_similar)} pares com similaridade >= 55%:")
    for id1, id2, r, t1, t2 in too_similar:
        print(f" - [{id1} e {id2}] {r:.1%}: '{t1[:50]}' vs '{t2[:50]}'")
    for id1, id2, r, t1, t2 in too_similar:
        assert r < 0.60, f"Similaridade excessiva ({r:.1%}) entre questão {id1} e {id2}"

prefixos = []
for _, txt in enuncs:
    palavras = txt.split()
    if len(palavras) >= 3:
        prefixo = " ".join([re.sub(r'[^\w\s]', '', p).lower() for p in palavras[:3]])
        prefixos.append(prefixo)
cont_pref = Counter(prefixos)
top_pref, top_qtd = cont_pref.most_common(1)[0]
print(f"Prefixo mais comum: '{top_pref}' ({top_qtd} vezes)")
assert top_qtd <= 6, f"Prefixo '{top_pref}' repetiu {top_qtd} vezes (máximo 6)"

print("--> Todas as checagens preliminares passaram com 100% de sucesso!")

lines = []
lines.append("---")
lines.append('série: "5º Ano"')
lines.append('disciplina: "Língua Portuguesa"')
lines.append('unidade_temática: "Leitura/escuta (compartilhada e autônoma)"')
lines.append('objeto_de_conhecimento: "Fluência Leitora, Autonomia na Leitura Oral e Silenciosa, Prosódia e Apreciação Crítica: Distinção Rigorosa entre Fato e Opinião"')
lines.append('ebook_fonte: "ef35lp05-fato-opiniao-apreciacao.md"')
lines.append('habilidades: "EF35LP05, EF35LP06, EF15LP17"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Fluência Leitora", "Prosódia", "Entonação", "Pontuação Expressiva", "Apreciação Crítica", "Fato e Opinião", "Julgamento de Valor", "Subjetividade e Objetividade", "Posicionamento do Leitor", "Senso Crítico"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Ler e Compreender: Os Sentidos do Texto (Ingedore Koch e Vanda Maria Elias); Do Mundo da Leitura para a Leitura do Mundo (Marisa Lajolo); Linguagem e Persuasão (Adilson Citelli); A Leitura e seus Múltiplos Sentidos (Ezequiel Theodoro da Silva)."')
lines.append("---\n")

lines.append("# Exercícios: Fluência Leitora, Autonomia, Prosódia e Apreciação Crítica: Fato vs. Opinião\n")

for q in questions:
    q_id = q["id"]
    if q_id == 1:
        lines.append("## Nível Básico (Questões 01-20)\n")
    elif q_id == 21:
        lines.append("## Nível Intermediário (Questões 21-40)\n")
    elif q_id == 41:
        lines.append("## Nível Difícil (Questões 41-60)\n")

    lines.append(f"<!-- id: q{q_id:02d} | tipo: multipla-escolha | habilidade: {HAB} | dificuldade: {q['dif']} | objeto: {OBJETO_SLUG} -->")
    lines.append(f"### Questão {q_id}")
    lines.append(f"{q['enunciado']}\n")
    lines.append(f"- (A) {q['a']}")
    lines.append(f"- (B) {q['b']}")
    lines.append(f"- (C) {q['c']}")
    lines.append(f"- (D) {q['d']}")
    lines.append(f"- (E) {q['e']}\n")
    lines.append(f"> **Gabarito:** {q['res']}\n")

lines.append("## Referências\n")
lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.")
lines.append("- CITELLI, Adilson. Linguagem e Persuasão. 16. ed. São Paulo: Ática, 2011.")
lines.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e Compreender: Os Sentidos do Texto. 3. ed. São Paulo: Contexto, 2016.")
lines.append("- LAJOLO, Marisa. Do Mundo da Leitura para a Leitura do Mundo. 6. ed. São Paulo: Ática, 2014.")
lines.append("- SILVA, Ezequiel Theodoro da. A Leitura e seus Múltiplos Sentidos. São Paulo: Global, 2012.")

md_content = "\n".join(lines)

with open(TEMP_FILE, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"--> Arquivo rascunho salvo em: {TEMP_FILE}")
print("--> Acionando validador_educamob.py contra o destino final...")

res = subprocess.run(["python", VALIDATOR, TEMP_FILE, DEST_FILE], capture_output=True, text=True, encoding="utf-8")
print(res.stdout)
if res.stderr:
    print("STDERR:", res.stderr)

if res.returncode == 0:
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 10 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)

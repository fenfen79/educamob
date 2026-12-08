# -*- coding: utf-8 -*-
import os
import subprocess
import sys

TEMP_DRAFT = "temp_draft_c17.md"
TARGET_PATH = "content/fundamental-1/5-ano/lingua-portuguesa/cap-17-texto-dramatico-teatral-rubricas/ebooks/ef05lp24-texto-dramatico-teatral-exercicios.md"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Leitura/escuta (compartilhada e autônoma)"
objeto_de_conhecimento: "Texto Dramático (Teatral): Diálogo Cênico, Rubricas, Espaço e Conflito"
habilidades: "EF35LP24, EF15LP15, EF35LP31"
ebook_fonte: "ef05lp24-texto-dramatico-teatral.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Texto Dramático (Teatral): Diálogo Cênico, Rubricas, Espaço e Conflito
"""

QUESTIONS = [
    # ================= NÍVEL BÁSICO (q01 - q20) =================
    {
        "num": 1, "nivel": "basico", "correta": "a",
        "enunciado": "Para qual finalidade principal o texto dramático (ou texto teatral) é escrito pelo autor?",
        "opcoes": {
            "a": "Para ser encenado no palco por atores diante de um público.",
            "b": "Para ser colado em caixas de remédio na farmácia.",
            "c": "Para explicar fórmulas matemáticas em uma calculadora.",
            "d": "Para servir como lista de compras na feira livre.",
            "e": "Para dar notícias sobre o trânsito nas estradas."
        },
        "explicacao": "O texto dramático nasce com o objetivo de ganhar vida no palco por meio da atuação, da voz e do movimento dos atores.",
        "tag": "finalidade-texto-dramatico"
    },
    {
        "num": 2, "nivel": "basico", "correta": "b",
        "enunciado": "Como é chamado o autor que escreve textos teatrais (peças de teatro)?",
        "opcoes": {
            "a": "Cartógrafo.",
            "b": "Dramaturgo.",
            "c": "Maquinista.",
            "d": "Repórter.",
            "e": "Bibliotecário."
        },
        "explicacao": "O escritor especializado na criação de peças de teatro recebe o nome de dramaturgo.",
        "tag": "conceito-de-dramaturgo"
    },
    {
        "num": 3, "nivel": "basico", "correta": "c",
        "enunciado": "No texto teatral, o que são as 'rubricas' (ou indicações cênicas), que geralmente aparecem entre parênteses e em letra itálica?",
        "opcoes": {
            "a": "Frases que o público deve gritar durante o espetáculo.",
            "b": "Propagandas de lojas que patrocinam o teatro da cidade.",
            "c": "Orientações do autor sobre gestos, tom de voz, emoções, cenário, luzes e sons da cena.",
            "d": "Erros de ortografia que o autor esqueceu de apagar.",
            "e": "Nomes das ruas onde moram os atores da peça."
        },
        "explicacao": "As rubricas guiam atores e equipe técnica sobre como a cena deve acontecer e como as falas devem ser ditas no palco.",
        "tag": "conceito-de-rubrica-cenica"
    },
    {
        "num": 4, "nivel": "basico", "correta": "d",
        "enunciado": "Durante a apresentação da peça no palco, o ator deve ler as palavras das rubricas em voz alta para a plateia?",
        "opcoes": {
            "a": "Sim, ele deve ler apenas as rubricas e ficar calado nas falas.",
            "b": "Sim, inclusive dizendo a palavra 'abre parênteses' no microfone.",
            "c": "Depende se o teatro fica em São Paulo ou na Bahia.",
            "d": "Não! O ator diz apenas as falas e transforma a rubrica em gesto, movimento ou expressão.",
            "e": "Sim, mas somente quando a cortina estiver fechada."
        },
        "explicacao": "As rubricas são instruções de bastidores e atuação; no palco, elas viram ação, sentimento, luz ou som, nunca fala lida.",
        "tag": "execucao-das-rubricas-no-palco"
    },
    {
        "num": 5, "nivel": "basico", "correta": "e",
        "enunciado": "Como o leitor ou o ator sabe quem vai falar cada frase em um texto teatral?",
        "opcoes": {
            "a": "Adivinhando pela cor da folha do caderno.",
            "b": "Contando quantas vogais existem na linha.",
            "c": "Olhando o gráfico de barras no fim do livro.",
            "d": "Perguntando ao porteiro do teatro antes da peça.",
            "e": "Pelo nome da personagem escrito em destaque (geralmente em letras maiúsculas) antes da fala."
        },
        "explicacao": "Antes de cada fala, o texto dramático traz o nome da personagem em destaque (ex: JULIANA: ou PEDRO:) indicando de quem é a vez.",
        "tag": "identificacao-da-personagem-antes-da-fala"
    },
    {
        "num": 6, "nivel": "basico", "correta": "a",
        "enunciado": "Qual elemento comum nos contos e romances costuma NÃO existir na maioria dos textos teatrais?",
        "opcoes": {
            "a": "O narrador, pois no teatro a história acontece diretamente pelas falas e ações das personagens.",
            "b": "As personagens que vivem a história.",
            "c": "O diálogo entre duas ou mais pessoas.",
            "d": "O lugar onde a cena acontece.",
            "e": "O conflito que movimenta a história."
        },
        "explicacao": "No teatro, em vez de um narrador contar o que houve, o público vê e ouve os próprios personagens agindo ao vivo.",
        "tag": "ausencia-de-narrador-no-teatro"
    },
    {
        "num": 7, "nivel": "basico", "correta": "b",
        "enunciado": "Como se chama o conjunto de roupas, chapéus, capas e acessórios que os atores vestem para representar suas personagens?",
        "opcoes": {
            "a": "Sonoplastia.",
            "b": "Figurino.",
            "c": "Bilheteria.",
            "d": "Sumário.",
            "e": "Manchete."
        },
        "explicacao": "O figurino compreende todas as vestimentas e acessórios usados pelo ator para caracterizar visualmente a personagem.",
        "tag": "elementos-do-teatro-figurino"
    },
    {
        "num": 8, "nivel": "basico", "correta": "c",
        "enunciado": "Qual é o nome da parte técnica do teatro responsável pelos barulhos de chuva, trovão, passos na mata e músicas durante a peça?",
        "opcoes": {
            "a": "Figurino de época.",
            "b": "Maquiagem artística.",
            "c": "Sonoplastia.",
            "d": "Ordem alfabética.",
            "e": "Pintura de tela."
        },
        "explicacao": "A sonoplastia cria e opera todos os efeitos sonoros e trilhas musicais que ajudam a construir o clima da cena.",
        "tag": "elementos-do-teatro-sonoplastia"
    },
    {
        "num": 9, "nivel": "basico", "correta": "d",
        "enunciado": "Os móveis, árvores de papelão, painéis pintados e objetos colocados no palco para mostrar onde a história acontece formam o:",
        "opcoes": {
            "a": "Ingresso da plateia.",
            "b": "Microfone de lapela.",
            "c": "Verbete de dicionário.",
            "d": "Cenário.",
            "e": "Abaixo-assinado."
        },
        "explicacao": "O cenário (ou cenografia) constrói visualmente o espaço físico onde as personagens atuam no palco.",
        "tag": "elementos-do-teatro-cenario"
    },
    {
        "num": 10, "nivel": "basico", "correta": "e",
        "enunciado": "Quem é o profissional que coordena os ensaios, orienta a posição dos atores no palco e integra luz, som e cenário na montagem?",
        "opcoes": {
            "a": "O espectador da primeira fila.",
            "b": "O vendedor de pipoca.",
            "c": "O motorista do ônibus escolar.",
            "d": "O autor do dicionário.",
            "e": "O diretor (ou encenador) teatral."
        },
        "explicacao": "O diretor de teatro é o responsável por transformar o texto escrito em um espetáculo vivo e harmonioso no palco.",
        "tag": "funcao-do-diretor-teatral"
    },
    {
        "num": 11, "nivel": "basico", "correta": "a",
        "enunciado": "Na Grécia Antiga, o teatro ocidental nasceu em festas populares dedicadas a qual figura da mitologia grega?",
        "opcoes": {
            "a": "Dionísio.",
            "b": "Curupira.",
            "c": "Pedro Álvares Cabral.",
            "d": "Dom Pedro.",
            "e": "Tiradentes."
        },
        "explicacao": "O teatro grego surgiu a partir das celebrações e cantos corais em homenagem a Dionísio.",
        "tag": "origem-do-teatro-grecia-dionisio"
    },
    {
        "num": 12, "nivel": "basico", "correta": "b",
        "enunciado": "As duas famosas máscaras que simbolizam o teatro (uma chorando e outra sorrindo) representam quais dois gêneros clássicos gregos?",
        "opcoes": {
            "a": "A notícia e a reportagem.",
            "b": "A tragédia e a comédia.",
            "c": "O conto e a fábula.",
            "d": "A carta e o e-mail.",
            "e": "O gráfico e a tabela."
        },
        "explicacao": "A máscara séria/triste simboliza a tragédia (temas solenes e dramáticos) e a máscara sorridente simboliza a comédia (humor e crítica).",
        "tag": "mascaras-do-teatro-tragedia-e-comedia"
    },
    {
        "num": 13, "nivel": "basico", "correta": "c",
        "enunciado": "Quando uma peça de teatro é longa, ela costuma ser dividida em grandes blocos (marcados pelo fechar da cortina) chamados de:",
        "opcoes": {
            "a": "Estrofes rimadas.",
            "b": "Verbetes curtos.",
            "c": "Atos.",
            "d": "Manchetes.",
            "e": "Parágrafos."
        },
        "explicacao": "Os Atos (Primeiro Ato, Segundo Ato...) são as grandes divisões estruturais de uma peça teatral.",
        "tag": "divisao-da-peca-atos"
    },
    {
        "num": 14, "nivel": "basico", "correta": "d",
        "enunciado": "Dentro de um Ato teatral, cada parte menor — que muda toda vez que uma personagem entra ou sai do palco — é chamada de:",
        "opcoes": {
            "a": "Capítulo de romance.",
            "b": "Verso branco.",
            "c": "Legenda de mapa.",
            "d": "Cena.",
            "e": "Bibliografia."
        },
        "explicacao": "As cenas são as unidades menores dentro de um ato, demarcadas pela movimentação de entrada e saída de personagens.",
        "tag": "divisao-da-peca-cenas"
    },
    {
        "num": 15, "nivel": "basico", "correta": "e",
        "enunciado": "No início do texto de uma peça teatral, antes do Primeiro Ato começar, o que o dramaturgo apresenta na 'Lista de Personagens'?",
        "opcoes": {
            "a": "O preço do estacionamento ao lado do teatro.",
            "b": "O resumo do final da peça para ninguém ter surpresa.",
            "c": "Uma tabela com as notas de matemática dos alunos.",
            "d": "A lista de todas as cidades do Brasil.",
            "e": "O nome de todas as personagens da peça acompanhado de uma breve descrição de quem são."
        },
        "explicacao": "A lista inicial apresenta o elenco da obra (ex: 'JULIANA, menina curiosa de 10 anos; CURUPIRA, guardião da floresta').",
        "tag": "lista-inicial-de-personagens"
    },
    {
        "num": 16, "nivel": "basico", "correta": "a",
        "enunciado": "Quando uma única personagem fica sozinha no palco e faz um discurso longo falando consigo mesma ou com a plateia, temos um:",
        "opcoes": {
            "a": "Monólogo.",
            "b": "Coro de cem vozes.",
            "c": "Abaixo-assinado.",
            "d": "Infográfico.",
            "e": "Dicionário."
        },
        "explicacao": "O monólogo ocorre quando apenas uma personagem fala em cena, revelando seus pensamentos e conflitos internos.",
        "tag": "conceito-de-monologo"
    },
    {
        "num": 17, "nivel": "basico", "correta": "b",
        "enunciado": "Na peça 'O Mistério da Clareira', Juliana e Pedro entram na mata e encontram o Curupira. O que move a tensão dessa história teatral?",
        "opcoes": {
            "a": "A leitura silenciosa de um livro de receitas de bolo.",
            "b": "O conflito dramático (o problema da ameaça às árvores que precisa ser resolvido pelas personagens).",
            "c": "A ausência total de diálogos e de movimentos no palco.",
            "d": "O sorteio de brindes para os moradores do bairro.",
            "e": "A explicação de uma conta de divisão na lousa."
        },
        "explicacao": "Toda peça teatral gira em torno de um conflito dramático — um desafio, choque de vontades ou mistério que impulsiona a ação.",
        "tag": "conflito-dramatico-conceito"
    },
    {
        "num": 18, "nivel": "basico", "correta": "c",
        "enunciado": "Como se chama o momento de maior tensão, suspense e emoção de uma peça teatral, pouco antes de o problema se resolver?",
        "opcoes": {
            "a": "Lista de elenco.",
            "b": "Intervalo comercial.",
            "c": "Clímax.",
            "d": "Cabeçalho.",
            "e": "Índice."
        },
        "explicacao": "O clímax é o ponto mais alto do conflito dramático, onde a decisão principal acontece antes do desfecho.",
        "tag": "climax-no-texto-dramatico"
    },
    {
        "num": 19, "nivel": "basico", "correta": "d",
        "enunciado": "Qual recurso técnico do teatro usa refletores, focos de luz e cores claras ou escuras para indicar se é dia, noite ou destacar um ator?",
        "opcoes": {
            "a": "Sonoplastia de sopro.",
            "b": "Costura de figurino.",
            "c": "Correção ortográfica.",
            "d": "Iluminação cênica.",
            "e": "Pintura facial."
        },
        "explicacao": "A iluminação cênica cria a atmosfera visual do espetáculo, indicando passagem de tempo e direcionando o olhar da plateia.",
        "tag": "elementos-do-teatro-iluminacao"
    },
    {
        "num": 20, "nivel": "basico", "correta": "e",
        "enunciado": "Como se chama a parte final da peça teatral, em que o conflito é solucionado e a história chega ao seu encerramento?",
        "opcoes": {
            "a": "Prólogo inicial.",
            "b": "Complicação.",
            "c": "Rubrica de entrada.",
            "d": "Primeiro ato.",
            "e": "Desfecho."
        },
        "explicacao": "O desfecho é o encerramento da peça, momento em que os problemas enfrentados pelas personagens encontram solução.",
        "tag": "desfecho-no-texto-dramatico"
    },

    # ================= NÍVEL INTERMEDIÁRIO (q21 - q40) =================
    {
        "num": 21, "nivel": "intermediario", "correta": "c",
        "enunciado": "Leia o trecho teatral:\n**PEDRO** *(olhando para o chão, assustado)*: — Juliana, veja! Essas pegadas estão viradas para trás!\nPara quem serve a informação entre parênteses?",
        "opcoes": {
            "a": "Para o vendedor de ingressos cobrar mais caro na entrada.",
            "b": "Para ser lida em voz alta pelo narrador no microfone.",
            "c": "Para orientar o ator que faz Pedro sobre para onde olhar (para o chão) e qual emoção demonstrar na voz e no rosto (susto).",
            "d": "Para mandar o iluminador desligar todas as lâmpadas do prédio.",
            "e": "Para avisar que o personagem Pedro saiu da peça e foi embora."
        },
        "explicacao": "A rubrica de atuação orienta o gesto físico ('olhando para o chão') e o estado emocional ('assustado') do ator em cena.",
        "tag": "funcao-rubrica-de-atuacao-e-emocao"
    },
    {
        "num": 22, "nivel": "intermediario", "correta": "d",
        "enunciado": "Observe esta rubrica no início da Cena 1:\n*(Luz azulada e fraca de fim de tarde. Ouve-se o som de grilos e folhas secas estalando.)*\nQuais dois profissionais da equipe técnica precisam agir a partir dessa rubrica?",
        "opcoes": {
            "a": "O figurinista e o maquiador.",
            "b": "O bilheteiro e o motorista.",
            "c": "O autor do dicionário e o professor de matemática.",
            "d": "O iluminador (para colocar a luz azulada e fraca) e o sonoplasta (para tocar o som de grilos e folhas secas).",
            "e": "Apenas os espectadores que estão sentados na última fileira."
        },
        "explicacao": "A primeira frase orienta a iluminação cênica ('Luz azulada e fraca') e a segunda orienta a sonoplastia ('som de grilos e folhas').",
        "tag": "rubrica-tecnica-iluminacao-e-sonoplastia"
    },
    {
        "num": 23, "nivel": "intermediario", "correta": "e",
        "enunciado": "O que é um 'aparte' durante um diálogo teatral, indicado pela rubrica *(virando-se rapidamente para a plateia e falando baixinho)*?",
        "opcoes": {
            "a": "É a hora em que a peça acaba e todo mundo vai para casa.",
            "b": "É um defeito no microfone do teatro que impede o público de ouvir.",
            "c": "É uma briga real entre dois atores que esqueceram o texto.",
            "d": "É a leitura de uma notícia de jornal no meio do espetáculo.",
            "e": "É um comentário curto que a personagem faz diretamente para o público, fingindo que as outras personagens no palco não estão ouvindo."
        },
        "explicacao": "O aparte cria cumplicidade e humor com a plateia: a personagem compartilha um segredo com o público sem que os colegas de cena 'ouçam'.",
        "tag": "conceito-de-aparte-teatral"
    },
    {
        "num": 24, "nivel": "intermediario", "correta": "a",
        "enunciado": "Compare os dois trechos:\nTexto 1: 'Juliana caminhava pela mata quando ouviu um barulho estranho atrás do tronco.'\nTexto 2: '**JULIANA** *(parando de repente)*: — Quem está aí atrás desse tronco?'\nQual é a diferença de gênero entre eles?",
        "opcoes": {
            "a": "O Texto 1 é uma narrativa em prosa com narrador em 3ª pessoa; o Texto 2 é um texto dramático feito de rubrica e fala direta.",
            "b": "O Texto 1 é uma peça de teatro e o Texto 2 é um verbete de enciclopédia.",
            "c": "Ambos são poemas visuais escritos em estrofes de seis versos.",
            "d": "O Texto 2 tem um narrador observador e o Texto 1 tem rubricas de palco.",
            "e": "Nenhum dos dois textos conta uma história com personagens."
        },
        "explicacao": "O Texto 1 narra a cena por meio de um narrador; o Texto 2 estrutura a cena teatralmente com nome da personagem, rubrica e fala direta.",
        "tag": "comparacao-prosa-narrativa-vs-texto-dramatico"
    },
    {
        "num": 25, "nivel": "intermediario", "correta": "b",
        "enunciado": "Na Grécia Antiga, autores como Sófocles escreviam Tragédias e autores como Aristófanes escreviam Comédias. Qual era a diferença entre esses dois espetáculos?",
        "opcoes": {
            "a": "A tragédia era feita sem atores e a comédia era proibida de ter público.",
            "b": "A tragédia tratava de temas sérios e profundos do destino humano, enquanto a comédia usava o humor e o riso para divertir e criticar costumes.",
            "c": "A comédia servia para fazer o público chorar de tristeza e a tragédia contava piadas.",
            "d": "Ambas eram lidas apenas em silêncio dentro de bibliotecas fechadas.",
            "e": "A tragédia durava cinco segundos e a comédia durava dez anos."
        },
        "explicacao": "Na tradição grega, a tragédia despertava forte emoção e reflexão solene, ao passo que a comédia trabalhava o riso e a sátira social.",
        "tag": "diferenca-tragedia-sofloces-e-comedia-aristofanes"
    },
    {
        "num": 26, "nivel": "intermediario", "correta": "c",
        "enunciado": "Por que uma peça de teatro NÃO dispensa os ensaios coletivos antes do dia da estreia?",
        "opcoes": {
            "a": "Porque os atores precisam decorar o dicionário inteiro de trás para frente.",
            "b": "Porque o ensaio serve apenas para tirar fotos para o jornal da escola.",
            "c": "Porque no ensaio os atores treinam o tempo das falas, os movimentos no palco e a sincronia com a luz e os sons.",
            "d": "Porque é proibido ler o texto escrito antes do dia da apresentação.",
            "e": "Porque o ensaio substitui a presença da plateia no dia do espetáculo."
        },
        "explicacao": "A encenação exige trabalho em equipe: ensaiar garante que falas, gestos, entradas, luzes e efeitos sonoros aconteçam na hora exata.",
        "tag": "importancia-do-ensaio-teatral"
    },
    {
        "num": 27, "nivel": "intermediario", "correta": "d",
        "enunciado": "Se no meio da Cena 1 a rubrica diz *(Entra o CURUPIRA dando um salto ágil)*, por que esse momento geralmente marca o início da Cena 2?",
        "opcoes": {
            "a": "Porque o teatro precisa fechar as portas para limpeza a cada cinco minutos.",
            "b": "Porque toda vez que alguém salta no palco a peça muda de nome.",
            "c": "Porque o Curupira é o diretor técnico da iluminação da escola.",
            "d": "Porque a entrada (ou saída) de uma personagem no palco altera a configuração do diálogo e marca uma nova cena.",
            "e": "Porque cada ator só pode falar uma única palavra por ato."
        },
        "explicacao": "Na organização clássica do texto dramático, a entrada ou saída de personagens divide o ato em diferentes cenas.",
        "tag": "mudanca-de-cena-entrada-de-personagem"
    },
    {
        "num": 28, "nivel": "intermediario", "correta": "e",
        "enunciado": "Leia:\n**CURUPIRA** *(cruzando os braços, com voz firme e protetora)*: — Ninguém vai derrubar as árvores desta clareira enquanto eu estiver aqui!\nQual pontuação no final da fala reforça a indicação da rubrica?",
        "opcoes": {
            "a": "A vírgula, que indica uma pergunta cheia de dúvida.",
            "b": "Os parênteses, que mostram que o personagem está dormindo.",
            "c": "O ponto de interrogação, que faz um pedido de desculpas.",
            "d": "As reticências, que provam que ele esqueceu o que ia dizer.",
            "e": "O ponto de exclamação, que marca na escrita a energia e a firmeza da voz pedidas na rubrica."
        },
        "explicacao": "O ponto de exclamação (!) trabalha em conjunto com a rubrica ('voz firme e protetora'), orientando a entonação decidida do ator.",
        "tag": "pontuacao-expressiva-e-rubrica-de-voz"
    },
    {
        "num": 29, "nivel": "intermediario", "correta": "a",
        "enunciado": "Ao transformar um conto tradicional em uma peça de teatro escolar (adaptação teatral), o que fazemos com as descrições do lugar que eram ditas pelo narrador?",
        "opcoes": {
            "a": "Transformamos essas descrições em rubricas de cenário, iluminação e objetos visíveis no palco.",
            "b": "Apagamos o lugar da história para que ninguém saiba onde a cena acontece.",
            "c": "Pedimos para o público imaginar tudo de olhos fechados no escuro.",
            "d": "Escrevemos a descrição em uma prova de ciências para a plateia responder.",
            "e": "Colocamos todos os atores para lerem o conto sentados em cadeiras."
        },
        "explicacao": "Na adaptação da prosa para o teatro, o espaço narrado vira cenário físico e indicação cênica (rubrica de ambiente).",
        "tag": "adaptacao-de-conto-para-teatro-espaco"
    },
    {
        "num": 30, "nivel": "intermediario", "correta": "b",
        "enunciado": "Em uma leitura dramática feita em sala de aula (quando os alunos leem a peça interpretando as vozes sem precisar montar todo o cenário), qual cuidado é fundamental?",
        "opcoes": {
            "a": "Ler todas as falas com voz de robô, na mesma velocidade e sem emoção.",
            "b": "Mudar a entonação da voz conforme as rubricas e a pontuação, dando vida às emoções de cada personagem.",
            "c": "Ler apenas os nomes em letras maiúsculas e pular os diálogos.",
            "d": "Falar o mais baixo possível para que os colegas da frente não escutem.",
            "e": "Misturar as falas de todas as personagens ao mesmo tempo."
        },
        "explicacao": "Na leitura dramática, a expressividade da voz (prosódia, pausas, entonação de susto, alegria ou firmeza) constrói o espetáculo sonoro.",
        "tag": "leitura-dramatica-entonacao-e-expressividade"
    },
    {
        "num": 31, "nivel": "intermediario", "correta": "c",
        "enunciado": "Qual é a função da maquiagem e dos adereços (como pintar cabelos vermelhos e usar calçados com os pés virados para trás no ator que faz o Curupira)?",
        "opcoes": {
            "a": "Deixar o ator desconfortável para ele esquecer as falas no palco.",
            "b": "Esconder o rosto do ator para que seus pais não o reconheçam.",
            "c": "Ajudar na caracterização visual imediata da personagem folclórica diante dos olhos da plateia.",
            "d": "Substituir o texto escrito pelo dramaturgo por uma aula de pintura.",
            "e": "Impedir que o iluminador acenda os refletores do teatro."
        },
        "explicacao": "O figurino, os adereços e a caracterização visual comunicam instantaneamente ao público quem é a personagem antes mesmo da primeira fala.",
        "tag": "caracterizacao-visual-figurino-e-aderecos"
    },
    {
        "num": 32, "nivel": "intermediario", "correta": "d",
        "enunciado": "Leia:\n**JULIANA**: — Mas nós não viemos cortar árvores, Curupira! Viemos fotografar as nascentes para o projeto de proteção da escola!\nEm que parte do conflito dramático essa fala se encaixa?",
        "opcoes": {
            "a": "Na lista inicial de elenco antes de abrir a cortina.",
            "b": "Em um verbete de dicionário sobre máquinas fotográficas.",
            "c": "No momento em que a peça muda para um jornal televisivo.",
            "d": "No momento de esclarecimento do mal-entendido, encaminhando o conflito para um desfecho de aliança e paz.",
            "e": "No início de uma briga sem solução entre os estudantes."
        },
        "explicacao": "Ao revelar o verdadeiro objetivo da visita (proteger as nascentes), a personagem desfaz a suspeita do Curupira e prepara a resolução do conflito.",
        "tag": "evolucao-do-conflito-para-o-desfecho"
    },
    {
        "num": 33, "nivel": "intermediario", "correta": "e",
        "enunciado": "Quando o texto teatral apresenta reticências (...) no meio da fala de Pedro: '— Eu... eu acho que ouvi um assobio vindo daquela árvore...', o que esse sinal indica ao ator?",
        "opcoes": {
            "a": "Que ele deve gritar a frase correndo pelo palco.",
            "b": "Que o autor não sabia escrever a palavra 'assobio'.",
            "c": "Que a peça terminou naquele exato segundo.",
            "d": "Que o sonoplasta deve tocar uma música de carnaval bem alta.",
            "e": "Que o ator deve fazer pequenas pausas de hesitação, mostrando receio, dúvida ou nervosismo na voz."
        },
        "explicacao": "No diálogo teatral, as reticências marcam pausas expressivas na fala, revelando medo, insegurança ou interrupção do pensamento.",
        "tag": "efeito-das-reticencias-na-fala-teatral"
    },
    {
        "num": 34, "nivel": "intermediario", "correta": "a",
        "enunciado": "Em algumas peças infantis e populares, aparece uma personagem chamada 'Apresentador' ou 'Contadores' no cantinho do palco comentando a cena. Qual é o papel desse recurso?",
        "opcoes": {
            "a": "Resgatar de forma criativa uma função parecida com a do antigo coro grego ou de um narrador cênico que conversa com o público.",
            "b": "Proibir os demais atores de falarem durante todo o espetáculo.",
            "c": "Vender lanches e refrigerantes no meio das cenas.",
            "d": "Transformar a peça de teatro em um abaixo-assinado municipal.",
            "e": "Substituir o diretor e o iluminador da peça."
        },
        "explicacao": "Embora o drama puro dispense o narrador, algumas peças usam um apresentador ou coro no palco para situar o público ou comentar a história.",
        "tag": "coro-ou-narrador-cenico-no-teatro"
    },
    {
        "num": 35, "nivel": "intermediario", "correta": "b",
        "enunciado": "Observe a rubrica:\n*(Pausa longa. Juliana e Pedro se entreolham em silêncio enquanto o som do vento aumenta.)*\nO que essa rubrica prova sobre a linguagem do teatro?",
        "opcoes": {
            "a": "Que no teatro só existe comunicação quando alguém está gritando.",
            "b": "Que o silêncio, a troca de olhares dos atores e o som ambiente também comunicam tensão e sentido para a plateia.",
            "c": "Que os atores esqueceram suas falas e precisam de ajuda do professor.",
            "d": "Que o espetáculo foi cancelado por causa do vento forte.",
            "e": "Que rubricas sem falas devem ser arrancadas do caderno."
        },
        "explicacao": "O teatro é uma arte visual e sonora: uma pausa silenciosa combinada com expressões faciais e sonoplastia transmite grande emoção.",
        "tag": "expressividade-do-silencio-e-olhar-no-palco"
    },
    {
        "num": 36, "nivel": "intermediario", "correta": "c",
        "enunciado": "Por que o texto dramático é considerado um texto que une várias linguagens artísticas (verbal, corporal, visual e sonora) quando vai para o palco?",
        "opcoes": {
            "a": "Porque é escrito em cinco línguas estrangeiras diferentes ao mesmo tempo.",
            "b": "Porque mistura contas de somar com mapas de geografia na folha.",
            "c": "Porque combina a palavra falada (texto verbal) com gestos e voz (corpo), cenário/figurino/luz (visual) e músicas/ruídos (sonora).",
            "d": "Porque só pode ser assistido pela televisão com legendas.",
            "e": "Porque não utiliza palavras da língua portuguesa."
        },
        "explicacao": "Na encenação teatral, o texto escrito do dramaturgo encontra o corpo do ator, as artes visuais do palco e a sonoplastia.",
        "tag": "multissemiose-do-espetaculo-teatral"
    },
    {
        "num": 37, "nivel": "intermediario", "correta": "d",
        "enunciado": "Qual é a diferença entre uma rubrica de 'movimentação cênica' e uma rubrica de 'estado emocional'?",
        "opcoes": {
            "a": "A primeira é lida pelo público e a segunda é lida pelo diretor.",
            "b": "Ambas indicam apenas a cor das lâmpadas do teto.",
            "c": "Não existe diferença, pois rubricas só falam de roupas.",
            "d": "A de movimentação indica deslocamento no palco (ex: 'caminha até a árvore'); a emocional indica sentimento (ex: 'com alegria e alívio').",
            "e": "A de movimentação serve para o sonoplasta e a emocional serve para o marceneiro."
        },
        "explicacao": "As rubricas podem guiar a ação espacial do ator no palco (onde ir, o que pegar) ou a carga afetiva da sua interpretação.",
        "tag": "rubrica-movimentacao-vs-emocional"
    },
    {
        "num": 38, "nivel": "intermediario", "correta": "e",
        "enunciado": "Em uma peça escolar sobre 'O Uso Consciente da Água', qual situação abaixo cria um verdadeiro CONFLITO DRAMÁTICO para iniciar a história no palco?",
        "opcoes": {
            "a": "Dois colegas concordando em tudo e bebendo um copo de água em silêncio por meia hora.",
            "b": "Um ator lendo a conta de água sem acontecer nada na cena.",
            "c": "O palco ficar vazio e escuro do começo ao fim da apresentação.",
            "d": "A professora entregar um dicionário para cada pessoa da plateia.",
            "e": "O reservatório do bairro quase secar na véspera da festa da escola enquanto um morador teimoso insiste em lavar a calçada com mangueira."
        },
        "explicacao": "O conflito dramático surge do choque entre uma necessidade urgente coletiva (economizar água) e uma atitude contrária que precisa ser transformada.",
        "tag": "construcao-de-conflito-dramatico-escolar"
    },
    {
        "num": 39, "nivel": "intermediario", "correta": "a",
        "enunciado": "Quando a rubrica final de uma peça diz *(Os três dão as mãos no centro do palco. A luz vai diminuindo devagar até apagar. Fecha-se a cortina.)*, o que ela sinaliza?",
        "opcoes": {
            "a": "O encerramento visual do espetáculo, marcando o fim do ato ou da peça para que o público possa aplaudir.",
            "b": "Que faltou energia elétrica na rua da escola por acidente.",
            "c": "Que os atores vão começar o Primeiro Ato novamente.",
            "d": "Que a plateia deve subir no palco para desmontar o cenário.",
            "e": "Que o dramaturgo desistiu de terminar a história."
        },
        "explicacao": "A redução gradual da luz e o fechamento da cortina são convenções clássicas que indicam o término da encenação.",
        "tag": "rubrica-de-encerramento-e-cortina"
    },
    {
        "num": 40, "nivel": "intermediario", "correta": "b",
        "enunciado": "Por que nos textos teatrais NÃO costumamos usar o travessão seguido de verbos como '— disse Pedro' ou '— perguntou Juliana' no final da linha?",
        "opcoes": {
            "a": "Porque no teatro ninguém faz perguntas nem responde nada.",
            "b": "Porque o nome em destaque antes da fala e a própria atuação do ator no palco já mostram quem está falando e como está perguntando.",
            "c": "Porque os dramaturgos não conhecem os sinais de pontuação.",
            "d": "Porque o texto teatral é escrito em versos rimados sem letras maiúsculas.",
            "e": "Porque apenas o iluminador pode usar verbos no teatro."
        },
        "explicacao": "Na prosa, o narrador precisa dizer 'perguntou Juliana'; no texto dramático, a rubrica e o nome **JULIANA:** antes da fala cumprem essa função.",
        "tag": "ausencia-de-verbos-de-elocucao-do-narrador"
    },

    # ================= NÍVEL DIFÍCIL (q41 - q60) =================
    {
        "num": 41, "nivel": "dificil", "correta": "e",
        "enunciado": "Leia o trecho em prosa:\n'Ana entrou correndo na sala, muito ofegante, deixou a mochila cair no tapete e gritou para Lucas que o cachorrinho tinha fugido pelo portão.'\nQual opção converte esse trecho perfeitamente para o formato de TEXTO DRAMÁTICO?",
        "opcoes": {
            "a": "Narrador: Ana entrou correndo e disse que o cachorrinho fugiu pelo portão.",
            "b": "**ANA**: Eu entrei correndo muito ofegante, deixei a mochila cair no tapete e gritei para você, Lucas, que o cachorrinho fugiu!",
            "c": "*(Ana grita para Lucas que o cachorrinho fugiu pelo portão enquanto a mochila cai no tapete.)*",
            "d": "Ana e Lucas conversam sobre o cachorrinho que fugiu pelo portão da casa.",
            "e": "**ANA** *(entrando correndo na sala, muito ofegante, e deixando a mochila cair no tapete)*: — Lucas! O cachorrinho fugiu pelo portão!"
        },
        "explicacao": "- **Etapa 1:** Separam-se as ações físicas e o modo ('entrando correndo, ofegante, deixando a mochila cair'), que viram rubrica entre parênteses e itálico.\n- **Etapa 2:** Transforma-se o conteúdo dito ('que o cachorrinho tinha fugido') em fala direta precedida pelo nome **ANA** em destaque.",
        "tag": "conversao-prosa-para-texto-dramatico"
    },
    {
        "num": 42, "nivel": "dificil", "correta": "a",
        "enunciado": "Leia:\n**CURUPIRA** *(apontando uma lata no chão, triste)*: — Quem deixou esse lixo perto do riacho?\n**PEDRO** *(guardando a lata na sacola)*: — Não fomos nós! Viemos limpar a trilha!\nComo as rubricas ajudam no sentido?",
        "opcoes": {
            "a": "A primeira mostra a prova visual da reclamação do Curupira, e a segunda comprova por um gesto imediato a sinceridade de Pedro.",
            "b": "Ambas as rubricas contradizem o que as personagens estão dizendo em voz alta.",
            "c": "As rubricas servem apenas para o sonoplasta tocar música alta durante a conversa.",
            "d": "A segunda rubrica mostra que Pedro jogou mais lixo na água do riacho.",
            "e": "Nenhuma das duas rubricas pode ser representada por gestos de atores no palco."
        },
        "explicacao": "- **Etapa 1:** Na fala do Curupira, o gesto de apontar para a lata e a expressão triste dão base concreta e emocional ao seu questionamento.\n- **Etapa 2:** Na resposta de Pedro, o ato de recolher a lata imediatamente confirma na prática que as crianças vieram cuidar da floresta.",
        "tag": "articulacao-entre-gesto-da-rubrica-e-argumento-da-fala"
    },
    {
        "num": 43, "nivel": "dificil", "correta": "b",
        "enunciado": "Durante um ensaio na escola, o aluno que interpretava Pedro leu em voz alta: '— Pedro, abaixando-se rapidamente: Não fomos nós!'. O diretor parou a cena para orientá-lo. Qual orientação correta o diretor deu?",
        "opcoes": {
            "a": "Pediu que ele lesse o nome 'Pedro' e a frase 'abaixando-se rapidamente' ainda mais alto no microfone.",
            "b": "Explicou que o nome indica a vez e a rubrica vira gesto do corpo, devendo dizer em voz alta apenas '— Não fomos nós!'.",
            "c": "Disse que no teatro os atores devem ficar imóveis e ler apenas o que está entre parênteses.",
            "d": "Mandou apagar todas as falas da peça e transformar o texto em um poema mudo.",
            "e": "Explicou que quem deve ler a fala de Pedro é o iluminador da escola."
        },
        "explicacao": "- **Etapa 1:** Identifica-se o erro comum de iniciantes: ler em voz alta as marcações gráficas do texto dramático (nome da personagem e rubrica).\n- **Etapa 2:** Orienta-se a distinção fundamental entre texto de indicação cênica (que vira ação silenciosa do corpo) e texto de fala (pronunciado para a plateia).",
        "tag": "correcao-de-leitura-de-rubrica-em-ensaio"
    },
    {
        "num": 44, "nivel": "dificil", "correta": "c",
        "enunciado": "Leia a abertura de um ato:\n**ATO I — CENA 1**\n*(O palco representa a biblioteca de uma escola antiga. Estantes altas ao fundo, uma mesa com uma lupa no centro. Luz amarelada de abajur. SOFIA está sozinha, folheando um mapa antigo com olhar curioso.)*\nQuais elementos teatrais estão definidos nessa rubrica inicial?",
        "opcoes": {
            "a": "Apenas a sonoplastia musical e o preço dos livros da biblioteca.",
            "b": "O desfecho final da peça e o agradecimento aos patrocinadores.",
            "c": "O cenário (biblioteca com estantes, mesa e lupa), a iluminação (luz amarelada de abajur) e a posição/atitude inicial da atriz em cena.",
            "d": "Um diálogo rápido entre cinco personagens diferentes ao mesmo tempo.",
            "e": "A biografia completa do dramaturgo que escreveu o livro."
        },
        "explicacao": "- **Etapa 1:** Decompõem-se os elementos visuais do espaço: estantes, mesa e lupa compõem o cenário; a luz amarelada de abajur define a iluminação.\n- **Etapa 2:** A frase final situa a personagem Sofia no palco e indica sua ação e expressão ('folheando um mapa antigo com olhar curioso') ao abrir a cortina.",
        "tag": "decomposicao-de-rubrica-ambiental-inicial"
    },
    {
        "num": 45, "nivel": "dificil", "correta": "d",
        "enunciado": "Em uma comédia teatral, o personagem **CARLOS** diz para a mãe:\n**CARLOS** *(com voz mansa)*: — Claro, mamãe, adoro arrumar meu quarto todo dia! *(Vira-se para a plateia, faz cara de cansaço e sussurra)*: — Se ela descobrir que escondi a bagunça debaixo da cama, estou perdido!\nQuais dois recursos teatrais aparecem nessa fala?",
        "opcoes": {
            "a": "Um soneto clássico e uma notícia policial.",
            "b": "Uma tragédia grega de Sófocles e um infográfico científico.",
            "c": "Duas rubricas de iluminação noturna sem nenhuma fala de ator.",
            "d": "A mudança intencional de tom e expressão orientada pelas rubricas e o recurso do 'aparte' (confidência cômica feita para a plateia).",
            "e": "O uso do discurso indireto narrado em 3ª pessoa pelo diretor."
        },
        "explicacao": "- **Etapa 1:** Na primeira parte, Carlos fala diretamente com a personagem da mãe em tom manso.\n- **Etapa 2:** Na segunda parte, guiado pela rubrica, ele quebra a conversa interna e faz um 'aparte' bem-humorado para o público, revelando a verdade engraçada.",
        "tag": "analise-de-aparte-comico-e-mudanca-de-tom"
    },
    {
        "num": 46, "nivel": "dificil", "correta": "e",
        "enunciado": "Como podemos converter uma fala do texto teatral:\n**JULIANA** *(com alegria)*: — Amanhã nós plantaremos dez mudas de ipê aqui na escola!\npara o DISCURSO INDIRETO em um resumo narrativo sobre a peça?",
        "opcoes": {
            "a": "Juliana perguntou com tristeza quem tinha cortado as dez mudas de ipê da escola.",
            "b": "— Amanhã nós plantaremos dez mudas de ipê! — gritou Juliana.",
            "c": "*(Juliana planta dez mudas de ipê na escola em silêncio.)*",
            "d": "Juliana disse com alegria que amanhã nós plantaremos dez mudas aqui.",
            "e": "Juliana disse, com alegria, que no dia seguinte eles plantariam dez mudas de ipê lá na escola."
        },
        "explicacao": "- **Etapa 1:** Incorpora-se a emoção da rubrica ('com alegria') ao verbo introdutório do narrador ('Juliana disse, com alegria, que...').\n- **Etapa 2:** Fazem-se os ajustes gramaticais do discurso indireto: 'nós plantaremos' vira 'eles plantariam', 'amanhã' vira 'no dia seguinte' e 'aqui' vira 'lá'.",
        "tag": "transposicao-fala-teatral-para-discurso-indireto"
    },
    {
        "num": 47, "nivel": "dificil", "correta": "a",
        "enunciado": "Analise a progressão desta peça em 4 momentos:\n1) Moradores descobrem que a praça vai virar estacionamento.\n2) Crianças procuram o prefeito e organizam uma assembleia.\n3) Na votação decisiva, falta apenas um voto e todos prendem a respiração.\n4) O voto aprova o parque ecológico e todos comemoram.\nOnde está o CLÍMAX?",
        "opcoes": {
            "a": "No momento 3, pois a votação decisiva por um voto concentra o ponto máximo de suspense e tensão do conflito.",
            "b": "No momento 1, pois é apenas a apresentação inicial do lugar.",
            "c": "No momento 4, que é a apresentação inicial das personagens.",
            "d": "Antes do momento 1, quando o público ainda está comprando pipoca.",
            "e": "Não existe clímax nem conflito nessa história teatral."
        },
        "explicacao": "- **Etapa 1:** Identificam-se as fases da ação dramática: 1 é a apresentação do conflito, 2 é o desenvolvimento/complicação e 4 é o desfecho.\n- **Etapa 2:** O momento 3 representa o ápice da tensão (clímax), em que o destino da praça é decidido no último instante.",
        "tag": "identificacao-do-climax-na-estrutura-dramatica"
    },
    {
        "num": 48, "nivel": "dificil", "correta": "b",
        "enunciado": "Imagine que na mesma fala — **PEDRO**: — Você chegou cedo hoje. — o dramaturgo teste duas rubricas diferentes:\nTeste A: *(sorrindo e abrindo os braços com entusiasmo)*\nTeste B: *(olhando para o relógio de parede na marca do meio-dia, com tom irônico)*\nO que muda entre A e B?",
        "opcoes": {
            "a": "Não muda nada, pois as palavras da fala continuam escritas com as mesmas letras.",
            "b": "As palavras são iguais, mas a rubrica muda o sentido: no Teste A é elogio sincero; no Teste B vira ironia por causa do atraso.",
            "c": "No Teste A a peça vira uma notícia de jornal e no Teste B vira uma receita culinária.",
            "d": "O ator deve trocar de roupa três vezes durante a frase.",
            "e": "No Teste B o ator é proibido de pronunciar a palavra 'hoje'."
        },
        "explicacao": "- **Etapa 1:** Observa-se que o texto verbal da fala ('Você chegou cedo hoje') permanece idêntico nos dois testes.\n- **Etapa 2:** Entretanto, a indicação cênica (gesto e entonação) inverte o sentido real em cena: de acolhimento alegre no Teste A para crítica bem-humorada no Teste B.",
        "tag": "mudanca-de-sentido-pela-rubrica-de-entonacao"
    },
    {
        "num": 49, "nivel": "dificil", "correta": "c",
        "enunciado": "Por que dizemos que o texto dramático escrito no papel é ao mesmo tempo uma 'obra literária' e um 'roteiro de montagem'?",
        "opcoes": {
            "a": "Porque metade das páginas vem em branco para o leitor desenhar.",
            "b": "Porque só pode ser lido por engenheiros civis que constroem prédios.",
            "c": "Porque pode ser lido pelo prazer literário dos diálogos e, ao mesmo tempo, traz as rubricas técnicas para ser montado no palco.",
            "d": "Porque deixa de existir assim que a peça é apresentada pela primeira vez.",
            "e": "Porque mistura poemas concretos com gráficos de matemática."
        },
        "explicacao": "- **Etapa 1:** Como literatura dramática, o texto oferece enredo, personagens e diálogos ricos para o leitor.\n- **Etapa 2:** Como guia cênico, suas rubricas de luz, som, espaço e atuação servem de planta viva para diretor, atores e técnicos erguerem o espetáculo.",
        "tag": "dupla-natureza-do-texto-dramatico"
    },
    {
        "num": 50, "nivel": "dificil", "correta": "d",
        "enunciado": "Leia:\n**RAFAEL** *(sozinho no banco da praça, olhando uma fotografia antiga sob um foco único de luz branca)*: — Como o tempo passa depressa... Parece que foi ontem que brincávamos todos aqui nesta rua.\nComo se classifica esse momento e como a iluminação reforça o sentido?",
        "opcoes": {
            "a": "É um diálogo coletivo com dez atores e luz colorida de festa.",
            "b": "É uma rubrica sem fala em que o ator dorme no escuro.",
            "c": "É uma entrevista jornalística ao vivo com microfone.",
            "d": "É um monólogo reflexivo, e o foco único de luz isolando o ator no palco destaca sua lembrança íntima e solitária.",
            "e": "É uma cena de comédia pastelão com barulhos de buzina."
        },
        "explicacao": "- **Etapa 1:** Como Rafael está sozinho em cena expressando suas memórias em voz alta, classifica-se a fala como um monólogo.\n- **Etapa 2:** O recurso técnico do 'foco único de luz branca' isola visualmente o personagem do resto do cenário, acentuando a intimidade da recordação.",
        "tag": "analise-monologo-e-foco-de-iluminacao"
    },
    {
        "num": 51, "nivel": "dificil", "correta": "e",
        "enunciado": "Em uma peça sobre o folclore brasileiro, a transição do Ato I (na cidade barulhenta) para o Ato II (no coração da floresta encantada) precisa ser percebida pelo público assim que a cortina abre, antes de qualquer fala. Como cenário, luz e som fazem isso juntos?",
        "opcoes": {
            "a": "Deixando o mesmo cenário cinza de prédios, com som de buzinas e luz de escritório.",
            "b": "Colocando um cartaz pequeno com letra miúda que ninguém na plateia consegue enxergar.",
            "c": "Apagando todas as luzes e deixando o teatro em silêncio absoluto por uma hora.",
            "d": "Pedindo para os atores distribuírem panfletos na porta da escola.",
            "e": "Trocando os painéis de prédios por árvores e cipós (cenário), usando luz esverdeada filtrada (iluminação) e som de pássaros e riacho (sonoplastia)."
        },
        "explicacao": "- **Etapa 1:** No teatro, a mudança espacial entre atos é comunicada primeiro pelos signos visuais e acústicos do palco.\n- **Etapa 2:** A união de cenografia florestal, iluminação esverdeada e sonoplastia da natureza transporta imediatamente a plateia da cidade para a mata.",
        "tag": "integracao-cenario-luz-e-som-na-mudanca-de-ato"
    },
    {
        "num": 52, "nivel": "dificil", "correta": "a",
        "enunciado": "Compare o papel dos parênteses em dois gêneros diferentes:\n1. Artigo científico (Cap. 12): 'A bioluminescência (luz produzida por seres vivos) ocorre no mar.'\n2. Texto dramático (Cap. 17): '**PEDRO** *(escondendo-se atrás da árvore)*: — Silêncio!'\nQual é a função de cada um?",
        "opcoes": {
            "a": "No artigo científico, os parênteses explicam o significado de um termo técnico; no texto dramático, delimitam a rubrica de ação para o ator.",
            "b": "Em ambos os textos, os parênteses indicam que o leitor deve subir num palco e se esconder.",
            "c": "No artigo científico, os parênteses são falas de teatro; na peça, são verbetes de dicionário.",
            "d": "Nos dois casos, o que está entre parênteses é um erro que deve ser apagado.",
            "e": "No texto dramático, os parênteses mostram a tradução da palavra 'silêncio' para o inglês."
        },
        "explicacao": "- **Etapa 1:** No texto expositivo de divulgação científica, os parênteses abrigam uma explicação conceitual (glossário interno) para o leitor.\n- **Etapa 2:** No texto teatral, os parênteses (com itálico) cumprem a convenção gráfica de separar a rubrica cênica da fala pronunciada.",
        "tag": "comparacao-parenteses-divulgacao-cientifica-vs-rubrica-teatral"
    },
    {
        "num": 53, "nivel": "dificil", "correta": "b",
        "enunciado": "Leia a sequência:\n**CENA 3**\n*(Estão no palco JULIANA e PEDRO.)*\n**JULIANA**: — Onde será que o guardião foi?\n*(Abre-se a porta da cabana e entra HELENA trazendo uma lanterna acesa.)*\n**CENA 4**\nPor que o dramaturgo escreveu 'CENA 4' logo após a rubrica da porta?",
        "opcoes": {
            "a": "Porque a lanterna acesa quebrou o cenário da cabana.",
            "b": "Porque a entrada de uma nova personagem (Helena) altera o grupo em atuação no palco, iniciando uma nova cena dentro do mesmo ato.",
            "c": "Porque cada cena só pode ter uma única frase de cinco palavras.",
            "d": "Porque a peça mudou de comédia para tragédia grega.",
            "e": "Porque o público precisa sair da sala e voltar depois."
        },
        "explicacao": "- **Etapa 1:** Na Cena 3, apenas duas personagens (Juliana e Pedro) dividiam o espaço cênico.\n- **Etapa 2:** A entrada de Helena modifica a composição de personagens no palco, critério tradicional usado pelos dramaturgos para numerar uma nova cena.",
        "tag": "divisao-tecnica-entre-cena-3-e-cena-4"
    },
    {
        "num": 54, "nivel": "dificil", "correta": "c",
        "enunciado": "Beatriz está escrevendo uma peça teatral com sua turma e quer mostrar que o personagem **LUCAS** está com muito frio, sem que Lucas precise dizer a frase 'Estou com muito frio!'. Como ela pode resolver isso usando recursos teatrais?",
        "opcoes": {
            "a": "Escrevendo uma carta de reclamação para o serviço de meteorologia.",
            "b": "Deixando Lucas de camiseta regata, abanando-se com um leque sob sol forte.",
            "c": "Criando uma rubrica de figurino, gesto e som: *(De casaco e cachecol, Lucas entra batendo os dentes enquanto o vento sopra forte)*.",
            "d": "Colocando um gráfico de temperaturas no caderno do diretor.",
            "e": "Tirando o personagem Lucas da peça para ninguém passar frio."
        },
        "explicacao": "- **Etapa 1:** No bom texto teatral, nem tudo precisa ser dito em palavras quando pode ser mostrado pela ação cênica.\n- **Etapa 2:** Ao combinar figurino de inverno, expressão corporal ('batendo os dentes', 'esfregando as mãos') e sonoplastia de vento, a plateia compreende o frio visualmente.",
        "tag": "construcao-cenica-mostrar-em-vez-de-apenas-dizer"
    },
    {
        "num": 55, "nivel": "dificil", "correta": "d",
        "enunciado": "Analise o diálogo:\n**TIAGO** *(olhando para os lados, falando muito rápido e baixinho)*: — Depressa, Clara! Eles já estão subindo a escada!\n**CLARA** *(tentando abrir a gaveta trancada, com as mãos tremendo)*: — A chave... a chave sumiu!\nQual clima dramático esse trecho constrói?",
        "opcoes": {
            "a": "Um clima de calma, sono e preguiça numa tarde de domingo.",
            "b": "Um clima de festa de aniversário com música alegre e balões.",
            "c": "Uma aula expositiva sobre como fabricar chaves de metal.",
            "d": "Um clima de urgência, suspense e tensão, criado pela fala rápida, pelas mãos trêmulas, pelas reticências e pelo obstáculo da gaveta trancada.",
            "e": "Um encerramento tranquilo em que todos os problemas já foram resolvidos."
        },
        "explicacao": "- **Etapa 1:** As rubricas orientam velocidade ('muito rápido e baixinho') e nervosismo físico ('mãos tremendo').\n- **Etapa 2:** As falas curtas com exclamações e reticências ('A chave... a chave sumiu!') somadas à chegada de alguém na escada elevam o suspense dramático.",
        "tag": "construcao-de-suspense-e-urgencia-no-dialogo-teatral"
    },
    {
        "num": 56, "nivel": "dificil", "correta": "e",
        "enunciado": "Por que conhecer a estrutura do texto dramático no 5º ano ajuda o estudante tanto na leitura quanto na oralidade em grupo?",
        "opcoes": {
            "a": "Porque obriga todos os alunos a desistirem das outras matérias da escola.",
            "b": "Porque ensina a falar sem ouvir a vez do colega.",
            "c": "Porque substitui a escrita de textos em prosa para sempre.",
            "d": "Porque serve apenas para quem mora na Grécia Antiga.",
            "e": "Porque desenvolve a leitura expressiva em voz alta, a escuta atenta da vez do outro, a expressão corporal e o trabalho cooperativo da turma."
        },
        "explicacao": "- **Etapa 1:** Na dimensão da leitura e oralidade, interpretar diálogos teatrais exercita a entonação, o ritmo e a clareza da voz.\n- **Etapa 2:** Na convivência escolar, montar ou ler uma peça exige empatia, respeito ao turno de fala do colega e cooperação coletiva.",
        "tag": "importancia-pedagogica-do-teatro-na-escola"
    },
    {
        "num": 57, "nivel": "dificil", "correta": "a",
        "enunciado": "Compare a forma como o conflito aparece em três gêneros:\n1. No Conto (Cap. 14), o narrador conta o problema.\n2. Na Carta de Reclamação (Cap. 13), o cidadão argumenta sobre o problema real.\n3. Na Peça Teatral (Cap. 17), como o conflito se apresenta?",
        "opcoes": {
            "a": "Acontece ao vivo diante da plateia por meio do embate de falas, atitudes e objetivos das personagens em cena.",
            "b": "Vem explicado em uma tabela de porcentagens e gráficos de pizza.",
            "c": "É contado apenas por um jornalista no lide da manchete.",
            "d": "Aparece em ordem alfabética como nas entradas de um dicionário.",
            "e": "Não pode aparecer no palco para não atrapalhar o figurino."
        },
        "explicacao": "- **Etapa 1:** Diferentemente do conto (mediado pelo narrador) e da carta (argumentação direta ao poder público), o drama é ação presente.\n- **Etapa 2:** No palco, o conflito se desenrola diante dos olhos do espectador pelo confronto direto de diálogos e gestos dos atores.",
        "tag": "comparacao-intergeneros-conflito-no-teatro"
    },
    {
        "num": 58, "nivel": "dificil", "correta": "b",
        "enunciado": "Leia o trecho:\n**SOFIA**: — Mas se a ponte de madeira caiu com a chuva, como vamos atravessar o rio para entregar os livros?\n**GABRIEL** *(apontando para um barco encostado na margem)*: — Olhem ali! O pescador deixou o barco amarrado perto da pedra!\nQual é o papel da fala e do gesto de Gabriel no enredo?",
        "opcoes": {
            "a": "Criar o problema inicial que impede as crianças de viajarem.",
            "b": "Apresentar o caminho de solução para o obstáculo da ponte caída, conduzindo a cena rumo ao desfecho positivo.",
            "c": "Fazer uma crítica contra o hábito de ler livros na escola.",
            "d": "Indicar para o iluminador que a peça deve parar imediatamente.",
            "e": "Mostrar que Gabriel não ouviu a pergunta feita por Sofia."
        },
        "explicacao": "- **Etapa 1:** A fala de Sofia expõe o obstáculo dramático (a queda da ponte que impede a travessia).\n- **Etapa 2:** O gesto da rubrica ('apontando para um barco') e a fala de Gabriel oferecem a saída prática para superar o conflito.",
        "tag": "superacao-de-obstaculo-na-cena-teatral"
    },
    {
        "num": 59, "nivel": "dificil", "correta": "c",
        "enunciado": "Em uma montagem escolar com poucos recursos financeiros, a turma precisa representar uma viagem de barco no palco sem ter um barco de madeira de verdade. Como a criatividade teatral resolve isso?",
        "opcoes": {
            "a": "Desistindo de apresentar a peça porque o teatro só existe com objetos caros.",
            "b": "Pedindo para os espectadores irem até uma praia distante.",
            "c": "Usando um tecido azul movimentado no chão como ondas, cabos de vassoura como remos, o balanço do corpo dos atores e som de água na sonoplastia.",
            "d": "Lendo apenas um livro de geografia sobre rios sem nenhum ator no palco.",
            "e": "Deixando os atores parados em pé sem fazer nenhum gesto de remar."
        },
        "explicacao": "- **Etapa 1:** O teatro baseia-se no jogo simbólico e na imaginação compartilhada entre atores e plateia.\n- **Etapa 2:** Objetos simples (tecido azul, cabos como remos) somados à mímica corporal do balanço e ao som de água criam a ilusão cênica perfeita do barco.",
        "tag": "jogo-simbolico-e-criatividade-cenica-escolar"
    },
    {
        "num": 60, "nivel": "dificil", "correta": "d",
        "enunciado": "Qual alternativa sintetiza corretamente os elementos estruturais e cênicos que caracterizam o gênero Texto Dramático (Teatral)?",
        "opcoes": {
            "a": "Manchete, lide, pirâmide invertida e entrevistas gravadas na rua.",
            "b": "Estrofes fixas, rimas consoantes, eu lírico e ausência de diálogos.",
            "c": "Vocativo formal, abaixo-assinado, citação do ECA e assinatura dos moradores.",
            "d": "Divisão em atos e cenas, nomes antes das falas, diálogos diretos, rubricas e união de atuação, cenário, figurino, luz e som.",
            "e": "Parágrafos longos em 3ª pessoa, gráficos estatísticos e glossário técnico."
        },
        "explicacao": "- **Etapa 1:** No plano do texto escrito, o drama organiza-se em atos/cenas, identificação de personagens, falas diretas e rubricas indicativas.\n- **Etapa 2:** No plano do espetáculo, articula a interpretação dos atores com cenografia, figurino, iluminação e sonoplastia.",
        "tag": "sintese-geral-estrutura-e-encenacao-texto-dramatico"
    }
]

def format_question(q):
    num_str = f"{q['num']:02d}"
    tag_line = f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: EF35LP24 | dificuldade: {q['nivel']} | objeto: texto-dramatico-teatral-rubricas-conflito -->"
    lines = [
        tag_line,
        f"### Questão {num_str}",
        "",
        f"{q['enunciado']}",
        ""
    ]
    for letter in ["a", "b", "c", "d", "e"]:
        lines.append(f"{letter}) {q['opcoes'][letter]}")
    lines.extend([
        "",
        f"> **Gabarito:** {q['correta'].upper()}",
        ">",
        f"> **Resolução:** Alternativa ({q['correta'].upper()}). {q['explicacao']}",
        "",
        "---",
        ""
    ])
    return "\n".join(lines)

def main():
    content = [FRONTMATTER]
    
    content.append("## Nível Básico (Questões 01 a 20)\n")
    for q in QUESTIONS[:20]:
        content.append(format_question(q))
        
    content.append("## Nível Intermediário (Questões 21 a 40)\n")
    for q in QUESTIONS[20:40]:
        content.append(format_question(q))
        
    content.append("## Nível Difícil (Questões 41 a 60)\n")
    for q in QUESTIONS[40:60]:
        content.append(format_question(q))
        
    content.append("## Referências\n")
    content.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    content.append("- KOUDELA, Ingrid Dormien. Jogos Teatrais. 7. ed. São Paulo: Perspectiva, 2011.")
    content.append("- SPOLIN, Viola. Improvisação para o Teatro. 5. ed. São Paulo: Perspectiva, 2010.")
        
    full_text = "\n".join(content)
    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(full_text)
        
    print(f"--> Rascunho salvo em: {TEMP_DRAFT}")
    cmd = [sys.executable, "validador_educamob.py", TEMP_DRAFT, TARGET_PATH]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
    if res.returncode != 0:
        sys.exit(res.returncode)
    else:
        if os.path.exists(TEMP_DRAFT):
            os.remove(TEMP_DRAFT)

if __name__ == "__main__":
    main()

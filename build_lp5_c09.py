# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 09: Estratégias Cognitivas de Leitura: Decodificação, Fluência, Inferência e Checagem
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
Linguagem simples, direta e adequada aos 10 anos (5º Ano EF1).
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-09-estrategias-leitura-inferencia\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef15lp01-ef15lp04-estrategias-leitura-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

OBJETO_SLUG = "estrategias-cognitivas-leitura-inferencia-checagem"
HAB = "EF15LP03"

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "A informação que está escrita claramente com todas as palavras na superfície do texto é chamada de:",
        "a": "Informação explícita.",
        "b": "Informação secreta.",
        "c": "Adivinhação sem pista.",
        "d": "Erro de impressão.",
        "e": "Rima de poema.",
        "res": "Alternativa (A). A informação explícita aparece diretamente escrita no texto, bastando ler e localizar o trecho."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Quando descobrimos uma ideia que não está escrita diretamente, mas que o autor deixou sugerida nas entrelinhas, fazemos uma:",
        "a": "Cópia mecânica.",
        "b": "Inferência (dedução a partir de pistas).",
        "c": "Troca de letras.",
        "d": "Separacão de sílabas.",
        "e": "Leitura sem atenção.",
        "res": "Alternativa (B). A inferência é o raciocínio pelo qual juntamos as pistas do texto com o que já sabemos para descobrir o implícito."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Leia: 'Mariana acordou às seis horas da manhã e vestiu seu casaco de lã'. A que horas Mariana acordou?",
        "a": "Ao meio-dia.",
        "b": "Às oito horas da noite.",
        "c": "Às seis horas da manhã (informação explícita no texto).",
        "d": "À meia-noite em ponto.",
        "e": "O texto não diz o horário.",
        "res": "Alternativa (C). O horário ('às seis horas da manhã') está escrito com todas as letras na frase, sendo um dado explícito."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Na frase 'Mariana vestiu seu casaco de lã mais grosso e calçou botas forradas', qual pista nos faz deduzir que estava frio?",
        "a": "O nome próprio da menina ser Mariana.",
        "b": "O uso do ponto final no fim da linha.",
        "c": "A presença da palavra 'e' ligando as ações.",
        "d": "O fato de ela vestir casaco de lã grosso e botas forradas, roupas usadas no frio.",
        "e": "A quantidade de letras do verbo calçou.",
        "res": "Alternativa (D). Mesmo sem a palavra 'frio' aparecer escrita, as pistas ('casaco de lã grosso' e 'botas forradas') permitem inferir a baixa temperatura."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Segundo a pesquisadora Isabel Solé, em quais três momentos organizamos nossas estratégias de leitura?",
        "a": "Apenas no recreio, no almoço e no jantar.",
        "b": "Somente depois que fechamos o livro.",
        "c": "Na capa, na contracapa e na lombada.",
        "d": "Na primeira letra, na sílaba do meio e no ponto.",
        "e": "Antes da leitura, durante a leitura e depois da leitura.",
        "res": "Alternativa (E). O bom leitor prepara a mente antes de ler, monitora o sentido durante a leitura e resume ou avalia depois de ler."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Antes de começar a ler um texto, observar o título, o subtítulo e as fotos ajuda o leitor a:",
        "a": "Antecipar o assunto e levantar hipóteses sobre o que o texto vai tratar.",
        "b": "Decorar todas as vírgulas da última página.",
        "c": "Saber que não precisa mais ler os parágrafos.",
        "d": "Contar quantos verbos existem no dicionário.",
        "e": "Trocar o nome do autor da reportagem.",
        "res": "Alternativa (A). O título e as imagens funcionam como bússolas que preparam nossa mente para o tema que será lido."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Quando lembramos do que já sabemos sobre 'oceanos e peixes' ao ver um livro sobre o mar, estamos:",
        "a": "Esquecendo a matéria de ciências.",
        "b": "Ativando nossos conhecimentos prévios guardados na memória.",
        "c": "Lendo em voz alta sem respirar.",
        "d": "Inventando palavras que não existem.",
        "e": "Apagando as informações explícitas.",
        "res": "Alternativa (B). Ativar o conhecimento prévio é buscar na memória o que já aprendemos na vida para entender melhor o novo texto."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Por que lemos uma receita de bolo de um jeito bem diferente de quando lemos uma história em quadrinhos?",
        "a": "Porque receitas de bolo são escritas sem letras.",
        "b": "Porque histórias em quadrinhos não têm nenhum sentido.",
        "c": "Porque o nosso objetivo de leitura muda: na receita queremos seguir passos, e no gibi queremos nos divertir.",
        "d": "Porque é proibido ler receitas em silêncio.",
        "e": "Porque apenas a receita possui substantivos.",
        "res": "Alternativa (C). Definir o objetivo da leitura (estudar, cozinhar, divertir-se, achar um horário) orienta nossa atenção."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Durante a leitura, o que significa ter 'precisão na decodificação' das palavras?",
        "a": "Ler pulando metade das linhas da página.",
        "b": "Trocar palavras difíceis por qualquer outra parecida.",
        "c": "Gritar bem alto todas as palavras com acento.",
        "d": "Ler as palavras exatamente como estão escritas, sem trocar letras (como trocar 'pato' por 'prato').",
        "e": "Olhar apenas as figuras e ignorar as frases.",
        "res": "Alternativa (D). A precisão consiste em reconhecer corretamente cada palavra escrita, sem inventar nem omitir letras."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Depois de terminar a leitura de um texto informativo, qual atividade ajuda a guardar o que foi aprendido?",
        "a": "Jogar o caderno fora imediatamente.",
        "b": "Esquecer o título e as ideias principais.",
        "c": "Contar quantas letras A apareceram no papel.",
        "d": "Ler apenas a primeira palavra de trás para frente.",
        "e": "Fazer um resumo das ideias principais com as próprias palavras e checar se as hipóteses estavam certas.",
        "res": "Alternativa (E). Após a leitura, sintetizar o tema central e conferir nossas previsões consolida o aprendizado."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Em 'O relógio bateu meia-noite e Lucas levantou-se na ponta dos pés sem acender a luz', onde está a informação explícita?",
        "a": "O relógio bateu meia-noite e Lucas não acendeu a luz.",
        "b": "Lucas tinha doze anos e gostava de futebol.",
        "c": "A casa ficava no alto de uma montanha gelada.",
        "d": "O menino estava indo viajar de navio.",
        "e": "O cachorro da família dormia no tapete da sala.",
        "res": "Alternativa (A). Esses dados estão diretamente declarados nas palavras da frase."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "No mesmo trecho ('levantou-se na ponta dos pés sem acender a luz para não acordar os irmãos'), o que podemos inferir sobre Lucas?",
        "a": "Ele queria fazer bastante barulho para acordar a casa.",
        "b": "Ele estava agindo com cuidado e em silêncio para que ninguém percebesse sua saída.",
        "c": "Ele não sabia onde ficava a porta do quarto.",
        "d": "A casa não tinha telhado nem janelas.",
        "e": "Era meio-dia e o Sol brilhava forte lá fora.",
        "res": "Alternativa (B). Andar na ponta dos pés e no escuro são pistas claras de que ele queria sair sem ser notado."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Quando um leitor percebe que leu um parágrafo inteiro distraído, pensando no recreio, o que ele deve fazer na hora?",
        "a": "Continuar lendo até o fim do livro sem entender nada.",
        "b": "Pular três páginas para terminar mais rápido.",
        "c": "Parar, voltar ao começo do parágrafo e reler o trecho com atenção.",
        "d": "Inventar uma história diferente na cabeça.",
        "e": "Desistir de estudar pelo resto da semana.",
        "res": "Alternativa (C). Monitorar a própria leitura significa notar quando a atenção escapou e reler imediatamente o parágrafo."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Na frase 'Pedro deixou de comer doces durante a semana', qual informação fica garantida pela expressão 'deixou de'?",
        "a": "Pedro nunca provou um doce na vida.",
        "b": "Pedro só come doces na segunda-feira.",
        "c": "Pedro não gosta de escovar os dentes.",
        "d": "Antes, Pedro costumava comer doces durante a semana.",
        "e": "Pedro trabalha em uma fábrica de chocolates.",
        "res": "Alternativa (D). Só pode 'deixar de fazer' algo quem fazia aquilo antes; essa pista gramatical garante que antes ele comia doces."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Uma pessoa entra em uma sala fechada e diz: 'Puxa, que calor abafado está fazendo aqui!'. O que fica subentendido nessa fala?",
        "a": "Um elogio à pintura das paredes da sala.",
        "b": "Uma reclamação sobre o frio do inverno.",
        "c": "Uma pergunta sobre o preço das cadeiras.",
        "d": "Um aviso de que está chovendo lá fora.",
        "e": "Um pedido indireto para que alguém abra a janela ou ligue o ventilador.",
        "res": "Alternativa (E). Pelo contexto da situação, a frase funciona como uma sugestão indireta (subentendido) para refrescar o ambiente."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Dar a entonação certa à voz quando lemos em voz alta, respeitando as vírgulas e pontos, é o que chamamos de:",
        "a": "Prosódia (musicalidade e ritmo da leitura).",
        "b": "Cópia silenciosa.",
        "c": "Ordem alfabética.",
        "d": "Erro de pronúncia.",
        "e": "Abreviatura.",
        "res": "Alternativa (A). A prosódia é a capacidade de colocar ritmo, pausas e melodia na voz de acordo com a pontuação e o sentido do texto."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Se você encontra uma palavra difícil que não conhece no meio de uma história, qual estratégia ajuda antes mesmo de abrir o dicionário?",
        "a": "Parar de ler na mesma hora e fechar o caderno.",
        "b": "Ler a frase inteira até o ponto final e tentar deduzir o sentido aproximado pelas pistas do contexto.",
        "c": "Trocar a palavra pelo nome de uma cor qualquer.",
        "d": "Apagar a palavra com borracha para ela sumir.",
        "e": "Ler apenas as consoantes da palavra em voz alta.",
        "res": "Alternativa (B). Muitas vezes as palavras vizinhas na frase dão pistas suficientes para entendermos o sentido de um termo novo."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Qual atitude faz parte da leitura ativa para não perder a concentração enquanto estudamos um texto longo?",
        "a": "Ligar a televisão bem alto enquanto lê.",
        "b": "Ler correndo sem olhar os pontos finais.",
        "c": "Sublinhar as palavras-chave e perguntar mentalmente 'O que este parágrafo explicou?'.",
        "d": "Pular todos os títulos e legendas das fotos.",
        "e": "Ler apenas a última linha de cada página.",
        "res": "Alternativa (C). Destacar ideias importantes e conversar mentalmente com o texto mantém o cérebro atento e ativo."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Na frase 'O trânsito da avenida voltou a fluir bem após o meio-dia', a expressão 'voltou a' prova que:",
        "a": "Nunca houve carros naquela avenida.",
        "b": "O trânsito ficou lento a tarde inteira.",
        "c": "A avenida foi fechada para sempre.",
        "d": "Antes de ficar lento, o trânsito já fluía bem, parou por um tempo e depois normalizou.",
        "e": "Apenas bicicletas podiam passar ao meio-dia.",
        "res": "Alternativa (D). O verbo 'voltar a' traz o pressuposto garantido de que aquele estado já acontecia antes, foi interrompido e retornou."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Por que ler rápido demais, atropelando todas as vírgulas e pontos, prejudica a fluência leitora?",
        "a": "Porque gasta a tinta das letras do livro.",
        "b": "Porque transforma as frases em perguntas de matemática.",
        "c": "Porque quem lê rápido demais sempre entende tudo melhor.",
        "d": "Porque a velocidade apaga o nome do autor.",
        "e": "Porque fluência não é pressa descontrolada; sem pausas e ritmo, nem quem lê nem quem ouve entende o sentido.",
        "res": "Alternativa (E). A verdadeira fluência equilibra velocidade natural, precisão nas palavras e respeito às pausas da pontuação."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Qual é a diferença fundamental entre fazer uma 'inferência válida' e fazer uma 'invencionice sem base no texto'?",
        "a": "A inferência válida apoia-se em pistas reais deixadas no texto; a invencionice imagina coisas que o texto não sugere.",
        "b": "A inferência copia palavras explícitas e a invencionice usa o dicionário.",
        "c": "Não há diferença, pois na leitura cada pessoa pode inventar o final que quiser.",
        "d": "A inferência só vale para poemas e a invencionice vale para notícias.",
        "e": "A invencionice é sempre a resposta certa nas provas de português.",
        "res": "Alternativa (A). Toda inferência verdadeira precisa ser provada por pistas do próprio texto somadas ao conhecimento de mundo."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Leia: 'Guiando-se pela fresta prateada que a Lua cheia desenhava no chão, Lucas caminhou pelo quarto com a lâmpada apagada'. Como ele enxergava?",
        "a": "Ele usava uma lanterna de pilha muito forte na mão.",
        "b": "Pela claridade natural da Lua cheia que entrava pela fresta da janela.",
        "c": "A lâmpada elétrica do teto estava acesa o tempo todo.",
        "d": "Ele acendeu uma vela em cima da cômoda.",
        "e": "Era meio-dia e o Sol iluminava o quarto.",
        "res": "Alternativa (B). A pista 'fresta prateada que a Lua cheia desenhava no chão' permite inferir que a luz luar iluminava o ambiente."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "No trecho 'Com o coração martelando forte no peito, ele escondeu o pacote na mochila', o que a pista 'coração martelando' revela?",
        "a": "Que o menino estava com muito sono e calmo.",
        "b": "Que ele carregava um martelo de ferro no bolso da camisa.",
        "c": "Que o personagem sentia nervosismo, ansiedade ou medo de ser descoberto.",
        "d": "Que ele estava fazendo aula de música com tambores.",
        "e": "Que ele tinha acabado de almoçar tranquilamente.",
        "res": "Alternativa (C). Sabemos pela nossa experiência que o coração bate acelerado ('martelando') quando sentimos medo, tensão ou ansiedade."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Se o texto diz que 'Lucas pulou silenciosamente a janela térrea para o quintal', o que podemos deduzir sobre a altura do quarto?",
        "a": "Ficava no décimo andar de um prédio muito alto.",
        "b": "Ficava embaixo da terra, em uma caverna funda.",
        "c": "Ficava no topo de uma torre de castelo.",
        "d": "Ficava no andar do nível do chão (térreo), permitindo pular sem se machucar.",
        "e": "Não tinha nenhuma janela dando para o lado de fora.",
        "res": "Alternativa (D). A palavra 'térrea' é a pista linguística que informa que a janela ficava baixa, no nível do solo."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Uma reportagem traz o título 'ENGENHEIROS DA FLORESTA' e a foto de um macaco quebrando uma noz com uma pedra. O que o título antecipa?",
        "a": "Que homens com capacetes estão construindo prédios na mata.",
        "b": "Que os macacos não sabem procurar comida sozinhos.",
        "c": "Que as pedras da floresta são feitas de plástico.",
        "d": "Que o texto vai ensinar uma receita de bolo de nozes.",
        "e": "Que o texto mostrará como esses macacos usam pedras como ferramentas inteligentes, comparando-os a engenheiros.",
        "res": "Alternativa (E). Ao juntar o título figurado ('Engenheiros da floresta') com a foto do macaco usando a pedra, antecipamos o tema do uso de ferramentas por animais."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Na frase 'Apenas dois alunos ainda não entregaram a maquete de ciências', o que a palavra 'ainda' deixa pressuposto?",
        "a": "Que a maioria já entregou e espera-se que esses dois alunos entreguem a maquete em breve.",
        "b": "Que o prazo acabou no ano passado e ninguém vai entregar.",
        "c": "Que nenhum aluno da escola inteira fez o trabalho.",
        "d": "Que a professora cancelou a atividade de ciências.",
        "e": "Que os dois alunos já entregaram a maquete ontem.",
        "res": "Alternativa (A). O advérbio 'ainda' ('ainda não') indica que a situação é temporária e que a entrega pelos dois restantes continua sendo aguardada."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Compare: 1. 'O diretor imaginou que a turma estava animada.' / 2. 'O diretor percebeu a animação da turma.' Qual frase garante que a animação era real?",
        "a": "A frase 1, pois imaginar significa comprovar com certeza.",
        "b": "A frase 2, pois o verbo 'percebeu' indica que a animação realmente existia antes de o diretor notar.",
        "c": "Nenhuma das duas, pois os alunos estavam tristes.",
        "d": "Apenas a frase 1, porque o diretor nunca entra na sala.",
        "e": "As duas frases provam que a turma não gostava do torneio.",
        "res": "Alternativa (B). 'Imaginar' pode ser apenas um pensamento falso; já 'perceber' pressupõe que o fato percebido (a animação) era verdadeiro."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Por que um aluno que ainda lê soletrando bem devagar (sílaba por sílaba) tem mais dificuldade para entender a história inteira?",
        "a": "Porque palavras lidas devagar mudam de significado no dicionário.",
        "b": "Porque livros de histórias não possuem informações explícitas.",
        "c": "Porque ele gasta quase toda a sua atenção tentando juntar as letras e sobra pouca energia mental para ligar as ideias do texto.",
        "d": "Porque a leitura silenciosa é proibida no quinto ano.",
        "e": "Porque quem soletra sempre pula todas as consoantes.",
        "res": "Alternativa (C). Quando o reconhecimento das palavras se torna automático e fluente, a mente fica livre para se concentrar no sentido e nas inferências."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Antes da leitura, um aluno achou pelo título 'O Gigante Adormecido' que o texto falava de um monstro, mas ao ler viu que falava de um vulcão. Ele deve:",
        "a": "Teimar que o texto fala de um monstro de desenho animado.",
        "b": "Rasgar a folha porque sua primeira ideia estava errada.",
        "c": "Parar de fazer previsões em todos os livros futuros.",
        "d": "Checar sua hipótese inicial e ajustá-la ao que o texto realmente mostrou (o vulcão inativo).",
        "e": "Ignorar os parágrafos e responder a prova falando de monstros.",
        "res": "Alternativa (D). As hipóteses iniciais servem para despertar o interesse, mas o bom leitor sempre corrige sua previsão diante das provas do texto."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "Em uma pergunta de interpretação que pede 'Por que a personagem ficou triste?', por que não basta copiar a primeira frase solta do texto?",
        "a": "Porque é proibido usar palavras do texto na resposta.",
        "b": "Porque perguntas com 'por que' não têm resposta certa.",
        "c": "Porque a resposta está sempre escondida no número da página.",
        "d": "Porque toda personagem de livro está sempre alegre.",
        "e": "Porque perguntas sobre motivos e sentimentos costumam exigir inferência: ligar as pistas do texto e explicar com clareza.",
        "res": "Alternativa (E). Questões de causa e sentimento exigem que o leitor compreenda a relação entre os acontecimentos e explique o motivo com sentido."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Como a estratégia de 'levantar hipóteses antes de ler e checá-las no texto' se parece com o trabalho de um cientista na aula de Ciências?",
        "a": "O cientista também observa pistas da natureza, cria uma hipótese e faz testes para ver se sua ideia estava certa.",
        "b": "O cientista nunca lê livros nem faz perguntas sobre o mundo.",
        "c": "Na ciência todas as hipóteses iniciais são aceitas sem precisar de testes.",
        "d": "A leitura de textos não tem nenhuma utilidade nos laboratórios.",
        "e": "Os cientistas só leem textos que não possuem títulos nem gráficos.",
        "res": "Alternativa (A). O hábito de prever a partir de indícios e depois testar/confirmar com evidências é a base tanto da leitura quanto do método científico."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Em um problema de Matemática: 'Ana comprou 3 caixas com 12 lápis cada e deu 6 lápis ao irmão. Quantos restaram?', como a leitura ajuda?",
        "a": "Fazendo o aluno somar todos os números sem ler a história (3 + 12 + 6).",
        "b": "Ajudando a localizar os dados explícitos (3 caixas de 12) e a deduzir que 'deu ao irmão' exige subtrair 6 do total de 36.",
        "c": "Mostrando que problemas de matemática não têm verbos.",
        "d": "Ensinando a desenhar caixas de lápis em vez de calcular.",
        "e": "Dizendo que a resposta certa é sempre o último número do texto.",
        "res": "Alternativa (B). A interpretação leitora identifica os valores explícitos e traduz as pistas ('cada', 'deu', 'restaram') nas operações certas (3 x 12 = 36; 36 - 6 = 30)."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Qual sinal de alerta mostra que o estudante precisa usar uma estratégia para recuperar a compreensão durante a leitura?",
        "a": "Quando ele entende perfeitamente o exemplo dado pelo autor.",
        "b": "Quando ele consegue explicar o parágrafo com suas próprias palavras.",
        "c": "Quando ele percebe uma contradição estranha entre duas frases e não entende como o autor chegou àquela conclusão.",
        "d": "Quando ele reconhece o significado de todas as palavras da linha.",
        "e": "Quando ele respeita a pausa da vírgula e do ponto final.",
        "res": "Alternativa (C). Estranhar uma conclusão ou sentir que perdeu o fio da meada é o sinal para parar, voltar e reler o trecho anterior."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Leia: 'O cachorro recebeu o dono na porta abanando o rabo rapidamente e dando pulinhos'. O que o leitor infere dessa cena?",
        "a": "Que o cachorro estava com muita raiva e queria morder o dono.",
        "b": "Que o animal estava machucado e não conseguia andar.",
        "c": "Que o dono nunca tinha visto aquele cachorro antes.",
        "d": "Que o cachorro estava muito feliz e empolgado com a chegada do dono.",
        "e": "Que estava chovendo granizo dentro da sala de estar.",
        "res": "Alternativa (D). Pelo nosso conhecimento de mundo sobre cães, abanar o rabo e dar pulinhos na chegada do dono são pistas claras de alegria."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Qual é a diferença entre o 'pressuposto' e o 'subentendido' nas informações implícitas?",
        "a": "O pressuposto é mentira e o subentendido é sempre verdade.",
        "b": "Ambos estão escritos com letras maiúsculas no título do texto.",
        "c": "O subentendido vem marcado por um verbo e o pressuposto é uma adivinhação.",
        "d": "Nenhum dos dois faz parte da compreensão de textos no quinto ano.",
        "e": "O pressuposto é garantido por uma palavra da própria frase (como 'parou de'), enquanto o subentendido é uma insinuação que depende da situação.",
        "res": "Alternativa (E). No pressuposto há uma marca na frase que prova a ideia; no subentendido a pessoa sugere algo indiretamente pelo contexto da conversa."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Ao ler uma notícia assinada por 'Dra. Beatriz Guimarães (Bióloga do Museu Nacional)', o que essa informação permite antecipar sobre o texto?",
        "a": "Que se trata de um texto de divulgação científica confiável, escrito por uma especialista da área.",
        "b": "Que o texto é um conto de fadas sobre dragões voadores.",
        "c": "Que as informações não têm base na realidade nem na ciência.",
        "d": "Que o texto é uma lista de preços de supermercado.",
        "e": "Que a autora não conhece nada sobre animais e florestas.",
        "res": "Alternativa (A). Observar quem escreveu o texto e a instituição científica de origem ajuda o leitor a avaliar a confiabilidade da leitura."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Leia: 'Quando o juiz apitou o fim da partida, os jogadores sentaram no gramado, enxugaram o suor da testa e olharam o placar de 0 a 2'. Infere-se que:",
        "a": "A partida ainda ia começar no dia seguinte.",
        "b": "O jogo foi cansativo ('suor da testa') e o time da casa provavelmente perdeu por 0 a 2.",
        "c": "Os jogadores estavam disputando um torneio de natação na piscina.",
        "d": "Faziam temperaturas abaixo de zero com neve no campo.",
        "e": "O juiz cancelou o jogo antes do primeiro minuto.",
        "res": "Alternativa (B). As pistas ('fim da partida', 'sentaram no gramado', 'suor' e 'placar 0 a 2') permitem deduzir o esforço físico e o resultado adverso."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Na frase 'O pequeno esquilo guardou dezenas de nozes no oco do tronco porque os dias estavam ficando mais curtos e as folhas caíam', qual é a inferência?",
        "a": "O verão estava começando com calor intenso.",
        "b": "O esquilo queria vender as nozes na feira da cidade.",
        "c": "O outono e o inverno estavam se aproximando, época em que falta alimento na floresta.",
        "d": "As árvores da floresta eram feitas de cimento.",
        "e": "O esquilo não gostava de comer sementes nem nozes.",
        "res": "Alternativa (C). Dias mais curtos, queda das folhas e estoque de comida por esquilos são pistas clássicas da chegada do frio (outono/inverno)."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Quando um aluno precisa apenas achar o horário de saída de um ônibus em um quadro da rodoviária, que estratégia de leitura ele usa?",
        "a": "Lê todas as placas da rodoviária em voz alta com emoção.",
        "b": "Decora o nome de todas as empresas de ônibus do país.",
        "c": "Procura sentidos figurados e rimas poéticas na tabela.",
        "d": "Faz uma leitura rápida de localização para rastrear o dado explícito (nome da cidade e hora).",
        "e": "Escreve um resumo de três páginas sobre o trânsito.",
        "res": "Alternativa (D). Como o objetivo é localizar um dado pontual em uma tabela, o leitor direciona os olhos diretamente para a linha e coluna desejadas."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Por que devemos primeiro entender o que o autor quis dizer no texto antes de dar a nossa opinião pessoal sobre a história?",
        "a": "Porque o leitor é proibido de ter opinião própria sobre livros.",
        "b": "Porque o autor está sempre errado em tudo o que escreve.",
        "c": "Porque textos escolares não possuem nenhum ponto de vista.",
        "d": "Porque dar opinião significa copiar o título do texto.",
        "e": "Porque só podemos concordar ou discordar com justiça depois de compreender bem a mensagem e os motivos apresentados no texto.",
        "res": "Alternativa (E). A boa avaliação crítica respeita primeiro a compreensão fiel do que o texto diz, para depois dialogar com ele."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Leia: 'Clara abriu o guarda-chuva assim que saiu da padaria, mas o vento forte virou o pano pelo avesso'. Separe o dado explícito da inferência:",
        "a": "Explícito: Clara saiu da padaria e o vento virou o guarda-chuva; Inferência: estava chovendo e ventando muito lá fora.",
        "b": "Explícito: fazia sol forte na rua; Inferência: Clara trabalhava como padeira.",
        "c": "Explícito: o guarda-chuva era azul; Inferência: a padaria estava fechada.",
        "d": "Explícito: estava chovendo granizo; Inferência: Clara não tinha guarda-chuva.",
        "e": "Não há nenhuma informação explícita nem implícita na frase.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na superfície do texto está escrito que Clara saiu da padaria, abriu o guarda-chuva e o vento virou o objeto.\n\n- **Etapa 2:** Pela ação de abrir o guarda-chuva ao sair na rua, inferimos logicamente que estava chovendo no momento."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "No relato: 'O vaso quebrado estava no chão da sala. Ao lado dele, o gato lambia a pata, enquanto o cachorro dormia preso na casinha do quintal'. Quem derrubou?",
        "a": "O cachorro, pois ele dormia longe da sala.",
        "b": "Provavelmente o gato, pois as pistas mostram que ele estava solto ao lado do vaso quebrado, enquanto o cão estava preso lá fora.",
        "c": "Nenhum dos dois, pois o texto diz explicitamente que o vento quebrou o vaso.",
        "d": "O vizinho da rua de cima, que nem aparece na história.",
        "e": "Não é possível fazer nenhuma dedução a partir das pistas da cena.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O leitor analisa as pistas espaciais: o vaso caiu na sala, o cão estava trancado no quintal e o gato estava ao lado dos cacos.\n\n- **Etapa 2:** Cruzando os indícios como um detetive, infere-se que o gato foi o responsável pela queda do vaso."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Analise a frase: 'Marina finalmente conseguiu resolver o desafio de frações'. O que a palavra 'finalmente' e o verbo 'conseguiu' nos permitem concluir?",
        "a": "Que a conta era tão fácil que ela nem precisou pensar.",
        "b": "Que Marina desistiu do exercício e deixou o caderno em branco.",
        "c": "Que o desafio exigiu esforço e várias tentativas anteriores até ela alcançar o resultado certo.",
        "d": "Que Marina nunca estudou matemática na escola.",
        "e": "Que o professor resolveu a conta no quadro para ela copiar.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O dado explícito informa que Marina resolveu o desafio de frações.\n\n- **Etapa 2:** A marca linguística 'finalmente' combinada a 'conseguiu' pressupõe que houve demora, esforço e persistência antes do sucesso."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Durante a leitura de um texto sobre tubarões, Pedro encontrou: 'O tubarão-baleia é um animal dócil e inofensivo aos banhistas'. Se ele não souber o que é 'dócil', como deduzir?",
        "a": "Achando que dócil significa feroz e perigoso.",
        "b": "Trocando a palavra dócil por sabor doce de açúcar.",
        "c": "Pulando o parágrafo e achando que o tubarão ataca barcos.",
        "d": "Observando a pista vizinha 'e inofensivo aos banhistas', que mostra que 'dócil' significa manso, calmo e pacífico.",
        "e": "Olhando apenas o tamanho das barbatanas na foto.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O leitor aplica a estratégia de inferência pelo contexto da própria frase.\n\n- **Etapa 2:** Como 'dócil' está somado a 'inofensivo aos banhistas', conclui-se com segurança que o termo significa manso e pacífico."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Um convidado olha para o relógio de pulso três vezes seguidas, boceja e diz ao anfitrião: 'Amanhã eu preciso acordar às cinco da manhã'. Qual é o subentendido?",
        "a": "Ele está pedindo para jantar novamente na casa do amigo.",
        "b": "Ele quer comprar o relógio de parede da sala.",
        "c": "Ele está dizendo que não trabalha na sexta-feira.",
        "d": "Ele quer começar uma partida de xadrez agora mesmo.",
        "e": "Ele está avisando de modo educado e indireto que está com sono e precisa ir embora descansar.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Somam-se os gestos (olhar o relógio e bocejar) à fala explícita sobre acordar muito cedo no dia seguinte.\n\n- **Etapa 2:** O subentendido social é uma despedida educada, indicando que já é hora de encerrar a visita."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Em História, um documento antigo diz apenas: 'Foi proibido aos colonos tecer panos finos na colônia'. O que o historiador infere nas entrelinhas dessa proibição?",
        "a": "Que antes da lei os colonos já produziam panos na colônia e isso incomodava o comércio de Portugal.",
        "b": "Que ninguém na colônia sabia o que era um tecido ou uma roupa.",
        "c": "Que o rei queria dar roupas de ouro de graça para os moradores.",
        "d": "Que faziam temperaturas congelantes em todo o litoral brasileiro.",
        "e": "Que os navios portugueses nunca trouxeram mercadorias.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O texto explícito traz apenas a ordem de proibição das tecelagens locais.\n\n- **Etapa 2:** Pela inferência histórica, só se proíbe por lei uma atividade que estava acontecendo e competindo com os interesses da metrópole."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Qual alternativa associa corretamente as três etapas da leitura (Antes, Durante e Depois) com a ação mental correspondente?",
        "a": "Antes: fazer resumo; Durante: fechar o livro; Depois: olhar a capa.",
        "b": "Antes: ativar conhecimentos prévios e prever pelo título; Durante: localizar explícitos e fazer inferências; Depois: resumir e checar hipóteses.",
        "c": "Antes: decorar o dicionário; Durante: ler sem pontuação; Depois: apagar o texto.",
        "d": "Antes: copiar o último parágrafo; Durante: ignorar dúvidas; Depois: adivinhar o título.",
        "e": "As três etapas acontecem apenas depois que o aluno entrega a prova.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Antes de ler, preparamos o cérebro ativando o que sabemos e antecipando ideias pelo título e imagens.\n\n- **Etapa 2:** Durante a leitura, compreendemos o explícito e o implícito; depois de ler, sintetizamos a ideia central e avaliamos as previsões."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Leia: 'O fazendeiro olhou para o céu cinzento, ouviu o trovão distante e guardou depressa o milho que secava no terreiro'. Por que ele guardou o milho?",
        "a": "Porque os pássaros estavam cantando nas árvores.",
        "b": "Porque já era meia-noite e ele queria dormir.",
        "c": "Porque as pistas ('céu cinzento' e 'trovão') indicavam que ia chover logo, e a água molharia o milho que estava secando.",
        "d": "Porque o milho já estava cozido dentro da panela.",
        "e": "Porque o fazendeiro não gostava da cor amarela do milho.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O texto fornece três pistas: 'céu cinzento', 'trovão distante' e 'milho que secava no terreiro'.\n\n- **Etapa 2:** Articulando essas pistas, o leitor infere que a chuva se aproximava e estragaria a secagem dos grãos."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Compare as frases: 1. 'O menino continuou calado durante o passeio.' / 2. 'O menino ficou calado durante o passeio.' O que muda no pressuposto?",
        "a": "Na frase 1 o menino falava muito antes; na frase 2 ele sempre foi mudo.",
        "b": "As duas frases dizem que o menino cantou músicas no ônibus.",
        "c": "Na frase 1 o passeio foi cancelado; na frase 2 o passeio durou um mês.",
        "d": "Na 1, 'continuou calado' prova que ele já estava quieto antes; na 2, 'ficou calado' mostra que falava antes e silenciou.",
        "e": "Nenhuma das duas frases informa se o menino estava em silêncio.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O verbo 'continuar' pressupõe a permanência de um estado que já vinha ocorrendo antes.\n\n- **Etapa 2:** Já o verbo de mudança 'ficar' ('ficou calado') indica a passagem de um estado anterior (falando) para o novo estado (em silêncio)."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Ao ler uma fábula com diálogo: '— Socorro! Uma raposa! — gritou o galo no galho', como o leitor fluente usa a prosódia em voz alta?",
        "a": "Lê a fala do galo bem baixinho e com voz de sono, ignorando as exclamações.",
        "b": "Pronuncia a palavra travessão e a palavra exclamação no meio da frase.",
        "c": "Lê tudo na mesma velocidade robótica sem separar a fala do narrador.",
        "d": "Faz uma pergunta subindo a voz na palavra galho.",
        "e": "Dá tom de alerta e emoção nas exclamações da fala do galo e volta ao tom firme de narrador após o segundo travessão.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Os pontos de exclamação em '— Socorro! Uma raposa!' pedem entonação expressiva de susto e urgência.\n\n- **Etapa 2:** Após o travessão ('— gritou o galo no galho'), a voz retoma a cadência declarativa normal do narrador."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Leia: 'Beatriz abriu a geladeira, olhou a jarra de suco vazia, suspirou e pegou o espremedor e seis laranjas na fruteira'. O que inferimos que ela fará?",
        "a": "Ela vai preparar um suco de laranja natural, pois viu que a jarra estava vazia e separou o espremedor e as frutas.",
        "b": "Ela vai guardar o espremedor dentro da geladeira vazia.",
        "c": "Ela vai sair de casa para comprar refrigerante no mercado.",
        "d": "Ela não gosta de suco de laranja e vai fazer um bolo de chocolate.",
        "e": "Ela vai plantar as seis laranjas no quintal da vizinha.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O problema encontrado por Beatriz foi a jarra de suco vazia na geladeira.\n\n- **Etapa 2:** A seleção do espremedor e das seis laranjas permite inferir com total certeza que sua próxima ação será espremer as frutas para fazer suco."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Um estudante leu um texto sobre abelhas e disse: 'As abelhas produzem mel e também fabricam carros elétricos'. Onde está o erro dessa resposta?",
        "a": "Na primeira parte, pois abelhas não produzem mel.",
        "b": "Na segunda parte, pois ele misturou um dado explícito do texto ('produzem mel') com uma fantasia sem nenhuma pista ('fabricam carros').",
        "c": "Não há erro, pois toda inferência permite inventar máquinas.",
        "d": "O erro foi usar o conectivo 'e também' na frase.",
        "e": "A palavra abelhas está escrita no plural.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A primeira informação ('produzem mel') tem base real e textual.\n\n- **Etapa 2:** A segunda afirmação extrapola o texto e a realidade sem nenhum indício, violando a regra básica da interpretação leitora."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Como um leitor separa a 'ideia central' dos 'exemplos secundários' ao fazer o resumo de um parágrafo depois da leitura?",
        "a": "Copiando apenas os nomes próprios e apagando todos os verbos.",
        "b": "Escolhendo sempre a frase mais curta que tiver parênteses.",
        "c": "Identificando qual é o assunto principal que o parágrafo quer ensinar e vendo quais frases servem apenas para ilustrar essa ideia.",
        "d": "Contando quantas linhas o parágrafo tem e dividindo por dois.",
        "e": "Trocando todas as palavras do autor por antônimos.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Todo parágrafo bem escrito tem uma ideia-núcleo (o ponto principal defendido ou explicado).\n\n- **Etapa 2:** Na síntese pós-leitura, o estudante guarda essa ideia central e não precisa repetir todos os casos ilustrativos."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Leia: 'Embora o despertador tivesse tocado no horário certo, Rafael chegou atrasado à escola com os sapatos sujos de lama'. Qual hipótese explica o atraso?",
        "a": "O despertador estava quebrado e não tocou de manhã.",
        "b": "Rafael acordou ao meio-dia porque não tinha relógio.",
        "c": "A escola estava fechada porque era domingo de sol.",
        "d": "Algo aconteceu no caminho (como chuva ou rua enlameada), fazendo o trajeto demorar mais, já que ele acordou na hora certa e sujou os sapatos de lama.",
        "e": "Rafael foi para a escola voando de helicóptero.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O texto descarta o atraso ao acordar ('o despertador tivesse tocado no horário certo').\n\n- **Etapa 2:** A pista 'sapatos sujos de lama' leva à inferência lógica de que uma dificuldade no percurso até a escola causou o atraso."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Por que ler o título, os gráficos e os quadros de uma página de Ciências ANTES de ler o texto corrido economiza esforço do cérebro?",
        "a": "Porque quem olha o gráfico fica dispensado de ler o capítulo.",
        "b": "Porque os gráficos trazem apenas desenhos sem nenhuma informação.",
        "c": "Porque o título sempre conta uma piada diferente do assunto da aula.",
        "d": "Porque as letras do título são maiores e cansam mais a vista.",
        "e": "Porque eles funcionam como um mapa do caminho, ativando a memória sobre o tema e preparando a mente para encaixar as explicações dos parágrafos.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Elementos visuais e títulos dão uma visão panorâmica imediata do assunto.\n\n- **Etapa 2:** Com esse 'mapa' ativado na mente, o cérebro compreende os parágrafos detalhados com muito mais facilidade e rapidez."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Na frase 'Até o aluno mais tímido da sala participou da peça de teatro', qual ideia fica sugerida pela palavra 'Até'?",
        "a": "Que a peça foi tão envolvente que todos participaram, inclusive quem menos se esperava por ter vergonha de falar em público.",
        "b": "Que apenas um único aluno participou da peça inteira.",
        "c": "Que os alunos falantes foram proibidos de entrar no palco.",
        "d": "Que o aluno tímido não quis ir à escola no dia do teatro.",
        "e": "Que a palavra 'até' indica apenas a distância em metros.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A palavra 'até' marca o ponto máximo de uma escala (aquilo que seria mais difícil de acontecer).\n\n- **Etapa 2:** Se até o estudante mais tímido atuou, deduz-se que o entusiasmo tomou conta de toda a turma."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Leia: 'Dona Helena colocou os óculos na ponta do nariz, aproximou a bula de remédio bem perto da lâmpada e franziu a testa'. O que inferimos dessa cena?",
        "a": "As letras da bula eram gigantescas e fáceis de enxergar no escuro.",
        "b": "As letras da bula eram muito miúdas e Dona Helena estava tendo dificuldade visual para conseguir lê-las.",
        "c": "Dona Helena não sabia ler nenhuma palavra em português.",
        "d": "A lâmpada da sala estava queimada e apagada.",
        "e": "Ela estava lendo um cartaz colado do outro lado da rua.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** As pistas do texto mostram três gestos: colocar óculos, aproximar o papel da luz e franzir a testa.\n\n- **Etapa 2:** Esses comportamentos combinados com nosso conhecimento sobre bulas indicam esforço para ler letras muito pequenas."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Qual estudante abaixo demonstrou ter o melhor controle metacognitivo (monitoramento do próprio pensamento) durante o estudo?",
        "a": "João leu cinco páginas rápido sem entender o tema e fechou o livro satisfeito.",
        "b": "Lucas achou a primeira palavra difícil e desistiu de estudar para a prova.",
        "c": "Sofia percebeu que não tinha entendido a diferença entre dois conceitos, voltou ao parágrafo anterior, releu devagar e anotou.",
        "d": "Pedro copiou o texto inteiro no caderno pensando no jogo de videogame.",
        "e": "Carla leu apenas as palavras em negrito e inventou o resto da matéria.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Ser um leitor metacognitivo é vigiar se a mente está realmente compreendendo o texto.\n\n- **Etapa 2:** Ao detectar a dúvida, Sofia parou na hora e aplicou a estratégia reparadora correta: reler com foco e anotar."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Leia: 'O museu abre de terça a domingo, das 9h às 17h, com entrada gratuita às quartas-feiras'. Se uma turma for na segunda-feira às 10h, o que acontecerá?",
        "a": "Entrará de graça porque é de manhã.",
        "b": "Pagará meia-entrada na bilheteria.",
        "c": "Verá apenas a exposição do primeiro andar.",
        "d": "Encontrará o museu fechado, pois a informação explícita 'de terça a domingo' permite inferir que às segundas-feiras ele não abre.",
        "e": "Será atendida pelo diretor às dez horas.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O dado explícito informa o funcionamento 'de terça a domingo'.\n\n- **Etapa 2:** Por exclusão lógica (inferência direta), conclui-se que na segunda-feira o museu permanece fechado ao público."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Por que dizemos que a leitura é um 'diálogo ativo' entre o autor e o leitor, e não uma simples recepção passiva de letras?",
        "a": "Porque o leitor precisa conversar em voz alta com a foto do autor.",
        "b": "Porque o autor deixa todas as páginas em branco para o leitor escrever.",
        "c": "Porque na leitura não importa o que está escrito nas frases.",
        "d": "Porque apenas os livros de teatro possuem sentido completo.",
        "e": "Porque o autor deixa pistas no texto e o leitor participa ativamente usando sua memória, atenção e raciocínio para construir o sentido.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Um texto não entrega tudo mastigado; ele conta com a inteligência de quem lê.\n\n- **Etapa 2:** O leitor decodifica com fluência, localiza o explícito, infere o que está nas entrelinhas e reflete sobre a mensagem, completando a comunicação."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 09)...")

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
lines.append('objeto_de_conhecimento: "Estratégias Cognitivas de Leitura: Decodificação, Fluência, Ativação de Conhecimentos Prévios, Antecipação, Inferência e Checagem de Hipóteses"')
lines.append('ebook_fonte: "ef15lp01-ef15lp04-estrategias-leitura.md"')
lines.append('habilidades: "EF15LP01, EF15LP02, EF15LP03, EF15LP04, EF35LP01, EF35LP02, EF35LP03, EF35LP04"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Estratégias de Leitura", "Inferência Textual", "Informação Explícita", "Informação Implícita", "Antecipação", "Checagem de Hipóteses", "Compreensão Leitora", "Conhecimento Prévio", "Subentendido", "Metacognição"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Estratégias de Leitura (Isabel Solé); Oficina de Leitura: Teoria e Prática (Ângela Kleiman); Ler e Compreender: Os Sentidos do Texto (Ingedore Koch e Vanda Maria Elias); Para Viver Juntos: Língua Portuguesa 5º Ano (Dileta Delmanto)."')
lines.append("---\n")

lines.append("# Exercícios: Estratégias Cognitivas de Leitura: Decodificação, Fluência, Inferência e Checagem\n")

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
lines.append("- DELMANTO, Dileta; CARVALHO, Laiz B. de. Para Viver Juntos: Língua Portuguesa - 5º Ano. 4. ed. São Paulo: Edições SM, 2018.")
lines.append("- KLEIMAN, Ângela. Oficina de Leitura: Teoria e Prática. 12. ed. Campinas: Pontes Editores, 2013.")
lines.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e Compreender: Os Sentidos do Texto. 3. ed. São Paulo: Contexto, 2016.")
lines.append("- SOLÉ, Isabel. Estratégias de Leitura. 6. ed. Porto Alegre: Artmed, 1998.")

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
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 09 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)

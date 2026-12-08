# -*- coding: utf-8 -*-
import os
import subprocess
import sys
from collections import Counter
import difflib
import re

DESTINO = os.path.join(
    "content", "fundamental-1", "5-ano", "lingua-portuguesa",
    "cap-15-discurso-direto-indireto-narrador", "ebooks",
    "ef35lp22-discurso-direto-indireto-exercicios.md"
)
TEMP_DRAFT = "temp_draft.md"

HABILIDADE = "EF35LP22"
OBJETO_SLUG = "vozes-da-narrativa-narrador-discurso-direto-indireto"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Leitura/escuta (compartilhada e autônoma)"
objeto_de_conhecimento: "As Vozes da Narrativa: Tipos de Narrador (Personagem e Observador), Discurso Direto, Discurso Indireto, Verbos de Dizer (Elocução) e Pontuação do Diálogo"
habilidades: "EF35LP22, EF35LP23, EF05LP26"
ebook_fonte: "ef35lp22-discurso-direto-indireto.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: As Vozes da Narrativa: Tipos de Narrador, Discurso Direto e Indireto
"""

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "Quem é o 'narrador' de uma história?",
        "a": "A voz criada pelo autor para contar os acontecimentos da história.",
        "b": "A pessoa que vende o livro no balcão da livraria.",
        "c": "O caminhão que transporta o papel da gráfica.",
        "d": "O dicionário usado para procurar palavras.",
        "e": "A estante onde o livro fica guardado.",
        "res": "Alternativa (A). O narrador é a voz imaginária que relata o que acontece com os personagens no tempo e no espaço."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Quando o narrador participa da história como uma das personagens e usa 'eu' ou 'nós' ('Eu abri a porta e vi meu cão'), ele é chamado de:",
        "a": "Narrador-observador.",
        "b": "Narrador-personagem.",
        "c": "Jornalista esportivo.",
        "d": "Leitor silencioso.",
        "e": "Autor de enciclopédia.",
        "res": "Alternativa (B). O narrador-personagem conta a história em 1ª pessoa porque viveu os fatos por dentro da trama."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Qual é o tipo de narrador que fica de fora dos acontecimentos e relata tudo em 3ª pessoa ('ele', 'ela', 'eles')?",
        "a": "Narrador-personagem.",
        "b": "Protagonista em 1ª pessoa.",
        "c": "Narrador-observador.",
        "d": "Entrevistado.",
        "e": "Remetente da carta.",
        "res": "Alternativa (C). O narrador-observador relata os fatos de fora, usando a 3ª pessoa ('ele', 'ela', 'eles')."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Como chamamos o modo de escrever em que a personagem fala diretamente com a própria voz, geralmente após dois-pontos e travessão?",
        "a": "Discurso indireto.",
        "b": "Resumo sem fala.",
        "c": "Verbete científico.",
        "d": "Discurso direto.",
        "e": "Lista de compras.",
        "res": "Alternativa (D). No discurso direto, escutamos a voz exata da personagem na cena, marcada por travessão ou aspas."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Quando o narrador conta com as suas próprias palavras o que a personagem falou, usando 'que' ou 'se' (ex.: 'Mariana disse que estava cansada'), temos o:",
        "a": "Discurso direto com travessão.",
        "b": "Título da notícia.",
        "c": "Poema com rimas.",
        "d": "Abaixo-assinado.",
        "e": "Discurso indireto.",
        "res": "Alternativa (E). No discurso indireto, a fala da personagem vem filtrada pela voz do narrador, sem travessão."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Qual sinal de pontuação o narrador usa no fim da sua frase para anunciar que a fala da personagem vai começar na linha de baixo?",
        "a": "Dois-pontos (:).",
        "b": "Ponto de interrogação (?).",
        "c": "Vírgula (,).",
        "d": "Parênteses ( ).",
        "e": "Hífen (-).",
        "res": "Alternativa (A). Os dois-pontos encerram a frase do narrador avisando que um diálogo direto virá logo a seguir."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Qual sinal gráfico longo deve ser colocado no início da nova linha para abrir a fala da personagem?",
        "a": "Ponto-final (.).",
        "b": "Travessão (—).",
        "c": "Ponto e vírgula (;).",
        "d": "Reticências (...).",
        "e": "Porcentagem (%).",
        "res": "Alternativa (B). O travessão no começo do parágrafo marca o início da voz direta da personagem."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Em 'O menino perguntou: — Onde está a minha bola?', qual palavra é o verbo de dizer (verbo de elocução) usado pelo narrador?",
        "a": "Menino.",
        "b": "Bola.",
        "c": "Perguntou.",
        "d": "Onde.",
        "e": "Minha.",
        "res": "Alternativa (C). 'Perguntou' é o verbo de dizer que anuncia a fala da personagem e já indica que se trata de uma pergunta."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Se a personagem falou bem baixinho no ouvido do amigo para ninguém mais escutar, qual verbo de dizer representa melhor essa ação?",
        "a": "Gritou.",
        "b": "Berrou.",
        "c": "Esbravejou.",
        "d": "Sussurrou (ou murmurou).",
        "e": "Gargalhou.",
        "res": "Alternativa (D). Verbos como 'sussurrou', 'murmurou' e 'segredou' mostram ao leitor que a voz saiu bem baixa e em segredo."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Se a personagem falou muito alto, com raiva ou dando uma ordem forte, qual verbo de dizer mostra essa emoção?",
        "a": "Sussurrou.",
        "b": "Choramingou.",
        "c": "Gaguejou.",
        "d": "Suspirou.",
        "e": "Gritou (ou bradou/esbravejou).",
        "res": "Alternativa (E). Verbos como 'gritou', 'bradou', 'berrou' e 'ordenou' pintam a força e a intensidade alta da voz."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Leia: 'Corri até o portão, chamei minha irmã e nós dois fomos para a escola'. Esse trecho tem foco narrativo em:",
        "a": "1ª pessoa (narrador-personagem: 'corri', 'minha', 'nós').",
        "b": "3ª pessoa (narrador de fora).",
        "c": "Linguagem de tabela numérica.",
        "d": "Forma de entrevista com perguntas.",
        "e": "Artigo de lei com incisos.",
        "res": "Alternativa (A). O verbo 'corri', o possessivo 'minha' e o pronome 'nós' mostram que quem narra está vivendo a cena (1ª pessoa)."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Leia: 'Lucas guardou os lápis na mochila e saiu da sala conversando com seus amigos'. Esse trecho está em:",
        "a": "1ª pessoa (narrador-personagem).",
        "b": "3ª pessoa (narrador-observador).",
        "c": "Discurso direto com travessão.",
        "d": "Versos rimados de poema.",
        "e": "Primeira pessoa do plural ('nós').",
        "res": "Alternativa (B). O narrador conta de fora o que Lucas fez ('guardou', 'saiu', 'seus amigos'), usando a 3ª pessoa."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Além do travessão, qual outro sinal gráfico pode ser usado para marcar a fala exata de uma personagem dentro do parágrafo?",
        "a": "Ponto de interrogação.",
        "b": "Vírgula simples.",
        "c": "Aspas (\" \").",
        "d": "Sinal de mais (+).",
        "e": "Colchetes vazios.",
        "res": "Alternativa (C). As aspas também servem para abrir e fechar a fala direta ou o pensamento exato de uma personagem."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Qual das frases abaixo está escrita no DISCURSO DIRETO?",
        "a": "Pedro disse que ia jogar bola à tarde.",
        "b": "A mãe avisou que o almoço já estava na mesa.",
        "c": "Sofia contou à professora que tinha lido o livro.",
        "d": "O goleiro comemorou: — Defendi o pênalti mais difícil do campeonato!",
        "e": "O capitão respondeu que todos estavam prontos.",
        "res": "Alternativa (D). Os dois-pontos, o travessão e o verbo na 1ª pessoa ('Defendi') mostram a fala viva do próprio goleiro (discurso direto)."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Em qual alternativa o narrador conta a fala da personagem sem usar travessão (DISCURSO INDIRETO)?",
        "a": "— Socorro! — gritou o marinheiro.",
        "b": "Ana perguntou: — Que horas começa o filme?",
        "c": "— Eu adorei o passeio! — exclamou Beatriz.",
        "d": "O professor disse: — Abram o livro na página dez.",
        "e": "Beatriz exclamou que tinha adorado o passeio.",
        "res": "Alternativa (E). Em 'Beatriz exclamou que tinha adorado o passeio', é o narrador quem conta a fala dela usando a palavra 'que'."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Quando o narrador em 3ª pessoa sabe tudo o que passa dentro da cabeça, dos sonhos e dos segredos mais escondidos das personagens, ele é:",
        "a": "Narrador onisciente (aquele que sabe tudo).",
        "b": "Narrador distraído.",
        "c": "Personagem secundário.",
        "d": "Leitor iniciante.",
        "e": "Fotógrafo de jornal.",
        "res": "Alternativa (A). 'Onisciente' significa que conhece tudo: até as emoções silenciosas e os pensamentos secretos de todos os personagens."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Por que um bom escritor evita repetir só 'ele disse', 'ela disse', 'o menino disse' em todos os diálogos da história?",
        "a": "Porque a palavra 'disse' foi proibida pelo dicionário.",
        "b": "Para o texto não ficar repetitivo e para mostrar com precisão a emoção de cada fala (usando 'perguntou', 'gritou', 'pediu', 'sorriu').",
        "c": "Porque diálogos não podem ter verbos.",
        "d": "Para deixar o livro com menos páginas.",
        "e": "Porque o verbo dizer só existe no futuro.",
        "res": "Alternativa (B). Variar os verbos de dizer deixa a cena muito mais viva e ajuda o leitor a imaginar o tom exato da voz."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Qual é a diferença entre o 'Autor' (ex.: Ruth Rocha ou Monteiro Lobato) e o 'Narrador' do livro?",
        "a": "Não há diferença; se o narrador for um cachorro falante, o autor também é um cachorro.",
        "b": "O narrador é quem imprime o livro na gráfica e o autor é quem lê.",
        "c": "O autor é a pessoa real de carne e osso que escreveu a obra; o narrador é a voz imaginária inventada por ele para contar a história.",
        "d": "O autor nunca sabe o final da história que o narrador conta.",
        "e": "Apenas livros sem capa possuem autor e narrador.",
        "res": "Alternativa (C). Um escritor adulto real (autor) pode inventar como narrador uma criança, uma avó ou até um animal."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Se a personagem fala pedindo por favor, quase chorando e precisando muito de ajuda, qual verbo de dizer expressa esse sentimento?",
        "a": "Zombou.",
        "b": "Ordenou.",
        "c": "Gargalhou.",
        "d": "Implorou (ou suplicou).",
        "e": "Confirmou.",
        "res": "Alternativa (D). Verbos como 'implorou' e 'suplicou' indicam um pedido feito com grande emoção e humildade."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Quando passamos a fala direta '— Eu estou feliz' para o discurso indireto ('Ele disse que...'), como fica o verbo 'estou'?",
        "a": "Fica 'estarei'.",
        "b": "Continua 'eu estou'.",
        "c": "Some da frase.",
        "d": "Vira 'estamos'.",
        "e": "Muda para 'estava' ('Ele disse que estava feliz').",
        "res": "Alternativa (E). Ao passar para o discurso indireto no passado, 'eu estou' (presente) transforma-se em 'ele estava' (pretérito imperfeito)."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Qual é a diferença no que o leitor fica sabendo quando a história tem um 'Narrador-Personagem' (1ª pessoa) em vez de um 'Narrador Onisciente' (3ª pessoa)?",
        "a": "O narrador-personagem só sabe o que ele mesmo viu, ouviu ou sentiu; já o onisciente conhece o que todos os personagens pensam em segredo.",
        "b": "O narrador-personagem sabe ler a mente de todas as pessoas da cidade.",
        "c": "O narrador onisciente usa sempre a palavra 'eu' para contar sua vida.",
        "d": "Nenhum dos dois narradores consegue contar onde a história acontece.",
        "e": "O narrador-personagem não participa de nenhuma cena do conto.",
        "res": "Alternativa (A). Quem narra em 1ª pessoa tem uma visão limitada à sua própria experiência; já o narrador onisciente em 3ª pessoa vê tudo por dentro e por fora."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Passe a fala para o discurso indireto: Mariana disse: — Eu vou viajar amanhã. Qual é a forma correta?",
        "a": "Mariana disse que eu vou viajar amanhã.",
        "b": "Mariana disse que ela iria (ou ia) viajar no dia seguinte.",
        "c": "Mariana disse: — Ela viajou ontem.",
        "d": "Mariana perguntou se nós viajamos hoje.",
        "e": "Mariana disse que tu viajarás aqui.",
        "res": "Alternativa (B). Na passagem para o indireto, 'eu' vira 'ela', 'vou viajar' vira 'iria/ia viajar' e 'amanhã' vira 'no dia seguinte'."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Observe a frase: '— Cuidado com o degrau! — avisou Pedro, segurando o braço da avó'. Para que serviu o travessão colocado antes de 'avisou Pedro'?",
        "a": "Para mostrar que uma terceira pessoa começou a falar.",
        "b": "Para separar as sílabas da palavra degrau.",
        "c": "Para separar a fala da personagem ('Cuidado com o degrau!') do comentário explicativo do narrador ('avisou Pedro...').",
        "d": "Porque o autor errou e colocou um travessão a mais.",
        "e": "Para transformar a frase em discurso indireto.",
        "res": "Alternativa (C). Quando o comentário do narrador vem logo depois da fala da personagem na mesma linha, usa-se um travessão para separar as duas vozes."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Leia: '— Se não corrermos agora — sussurrou o capitão com a voz trêmula —, a porta vai se fechar!'. Por que foram usados DOIS travessões no meio da frase?",
        "a": "Porque existem três capitães falando ao mesmo tempo.",
        "b": "Para apagar a frase 'sussurrou o capitão'.",
        "c": "Porque em toda frase da língua portuguesa é obrigatório usar dois travessões.",
        "d": "Para isolar (emparedar) o comentário do narrador bem no meio da fala do capitão, que depois continua falando ('..., a porta vai se fechar!').",
        "e": "Para indicar que o capitão estava gritando muito alto.",
        "res": "Alternativa (D). O travessão duplo intercalado permite ao narrador explicar o tom da voz no meio da frase da personagem sem confundir o leitor."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Quando passamos uma pergunta do discurso direto ('Lucas perguntou: — O museu está aberto?') para o discurso indireto, qual palavrinha de ligação entra no lugar do travessão e da interrogação?",
        "a": "Mas.",
        "b": "Portanto.",
        "c": "Nunca.",
        "d": "Embora.",
        "e": "Se ('Lucas perguntou SE o museu estava aberto.').",
        "res": "Alternativa (E). Nas perguntas indiretas de sim/não, usamos a palavra 'se' e terminamos a frase com ponto-final."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Como ficam as palavras de lugar e demonstrativos ('aqui' e 'este livro') quando passamos a fala direta '— Eu deixei este livro aqui' para o discurso indireto?",
        "a": "Mudam para 'aquele livro' e 'ali / lá' ('Ele disse que tinha deixado aquele livro ali').",
        "b": "Continuam exatamente 'este livro' e 'aqui'.",
        "c": "Viram 'meu caderno' e 'amanhã'.",
        "d": "Desaparecem da frase sem deixar pista.",
        "e": "Mudam para 'nós' e 'ontem'.",
        "res": "Alternativa (A). Como o narrador conta de longe o que aconteceu, 'este' vira 'aquele' e 'aqui' vira 'ali' ou 'lá'."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Qual conjunto de verbos de elocução (verbos de dizer) serve especificamente para introduzir PERGUNTAS feitas pelas personagens?",
        "a": "Gritar, berrar, rugir.",
        "b": "Perguntar, indagar, questionar, interrogar.",
        "c": "Sussurrar, murmurar, segredar.",
        "d": "Implorar, suplicar, rogar.",
        "e": "Garantir, afirmar, confirmar.",
        "res": "Alternativa (B). 'Indagar', 'questionar' e 'interrogar' são sinônimos expressivos de 'perguntar', ideais para variar os diálogos investigativos."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Um aluno escreveu tudo colado na mesma linha e misturado: 'O juiz ordenou que — calem-se todos agora!'. Qual erro ele cometeu?",
        "a": "Usou um verbo de dizer muito bonito ('ordenou').",
        "b": "Escreveu a palavra juiz com a letra Z.",
        "c": "Misturou o começo do discurso indireto ('ordenou que') com o travessão do discurso direto ('— calem-se!') na mesma frase.",
        "d": "Colocou ponto de exclamação em uma ordem.",
        "e": "Não cometeu nenhum erro; essa é a forma recomendada.",
        "res": "Alternativa (C). Não devemos misturar os dois modelos na mesma estrutura: ou escrevemos direto ('O juiz ordenou:\n— Calem-se!') ou indireto ('O juiz ordenou que todos se calassem')."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Por que não devemos confundir o HÍFEN (-) com o TRAVESSÃO (—) ao escrever uma história?",
        "a": "Porque o hífen é maior que o travessão.",
        "b": "Porque o travessão serve para ligar palavras como 'guarda-chuva'.",
        "c": "Porque o hífen é usado apenas em contas de somar.",
        "d": "Porque o hífen (-) liga palavras compostas ou separa sílabas, enquanto o travessão (—) é o traço longo que marca as falas do diálogo.",
        "e": "Porque ambos foram proibidos na escrita escolar.",
        "res": "Alternativa (D). Cada traço tem sua função: o hífen atua dentro das palavras ('beija-flor'), e o travessão atua na frase marcando diálogos e explicações."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "Qual efeito o uso do DISCURSO DIRETO (diálogos vivos com travessão) provoca na leitura de um conto ou fábula?",
        "a": "Deixa o texto parecido com uma lista telefônica sem emoção.",
        "b": "Impede o leitor de saber quem são os personagens.",
        "c": "Faz a história demorar dez anos para acontecer.",
        "d": "Transforma o conto em um gráfico de barras.",
        "e": "Torna a cena mais ágil, viva e teatral, fazendo o leitor sentir que está ouvindo os próprios personagens conversarem.",
        "res": "Alternativa (E). O discurso direto dá ritmo de cena ao vivo, revelando o jeito de falar e a personalidade de cada personagem."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "E qual é a vantagem de o escritor usar o DISCURSO INDIRETO em certos trechos da narrativa?",
        "a": "Permite resumir conversas ou avisos de forma rápida e fluida pela voz do narrador, sem precisar abrir vários parágrafos de diálogo.",
        "b": "É a única forma de colocar pontos de exclamação na história.",
        "c": "Faz os personagens falarem em primeira pessoa ('eu').",
        "d": "Obriga o leitor a ler tudo em voz alta gritando.",
        "e": "Transforma o narrador em um personagem invisível que não sabe nada.",
        "res": "Alternativa (A). Quando o autor quer avançar a história com rapidez sem reproduzir palavra por palavra de uma conversa longa, o discurso indireto é perfeito."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Leia: 'Clara olhou a vitrine; seu coração bateu acelerado ao lembrar da boneca que tivera aos cinco anos, e ela pensou consigo mesma que nunca esqueceria a avó'. Que tipo de narrador escreveu isso?",
        "a": "Narrador-personagem em 1ª pessoa.",
        "b": "Narrador onisciente em 3ª pessoa, pois ele está de fora ('Clara olhou', 'ela pensou'), mas conhece as lembranças e os pensamentos íntimos dela.",
        "c": "Narrador-observador que só vê o lado de fora sem saber o que ela pensa.",
        "d": "A própria avó de Clara narrando em 1ª pessoa.",
        "e": "Um jornalista escrevendo uma notícia policial.",
        "res": "Alternativa (B). Como o narrador usa a 3ª pessoa ('Clara', 'ela') e mergulha na memória e no pensamento silencioso da personagem, ele é onisciente."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Transforme o discurso indireto em DIRETO: 'O médico garantiu ao menino que aquele remédio não ardia nada'. Qual opção está correta?",
        "a": "O médico garantiu que aquele remédio não ardia.",
        "b": "— Aquele remédio não ardia nada — perguntou o menino.",
        "c": "O médico garantiu ao menino:\n— Este remédio não arde nada!",
        "d": "O médico disse: — Eu sou um remédio que não ardia.",
        "e": "— O médico garantiu que não arde!",
        "res": "Alternativa (C). Voltando para a fala direta do médico no momento da cena, 'aquele' volta a ser 'este' e 'ardia' volta para o presente 'arde', com dois-pontos e travessão."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Na frase '— Claro que você vai acertar o alvo de olhos fechados! — IRONIZOU o rival dando risada', o verbo destacado ensina ao leitor que o rival estava:",
        "a": "Elogiando sinceramente a pontaria do colega.",
        "b": "Pedindo ajuda com muita humildade.",
        "c": "Morrendo de medo do escuro.",
        "d": "Fazendo deboche (dizendo o contrário do que pensava para caçoar do colega).",
        "e": "Fazendo uma pergunta científica sobre os olhos.",
        "res": "Alternativa (D). O verbo de dizer 'ironizou' (assim como 'zombou' ou 'caçoou') avisa ao leitor que a fala da personagem foi dita em tom de deboche."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Em '— Eu... eu não... não queria quebrar o vaso... — GAGUEJOU o garoto olhando para o chão', o verbo destacado e as reticências revelam:",
        "a": "Coragem e autoridade de um capitão.",
        "b": "Alegria imensa por ganhar um presente.",
        "c": "Voz firme de quem está lendo uma notícia no jornal.",
        "d": "Pressa de quem está narrando um gol de futebol.",
        "e": "Nervosismo, medo e insegurança da personagem ao confessar o acidente.",
        "res": "Alternativa (E). Tanto as pausas das reticências quanto o verbo de elocução 'gaguejou' mostram o nervosismo da personagem na cena."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Leia: 'O cientista anunciou aos jornalistas: — Eu farei uma nova expedição a esta caverna amanhã'. No discurso indireto, a palavra 'amanhã' deve virar:",
        "a": "No dia seguinte.",
        "b": "No dia anterior.",
        "c": "Hoje mesmo.",
        "d": "Aqui perto.",
        "e": "Semana passada.",
        "res": "Alternativa (A). Quando o narrador relata no passado o que alguém disse, 'hoje' vira 'naquele dia', 'ontem' vira 'no dia anterior' e 'amanhã' vira 'no dia seguinte'."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "No romance 'Memórias Póstumas de Brás Cubas', de Machado de Assis, quem conta a história em 1ª pessoa é o próprio personagem Brás Cubas. Isso prova que:",
        "a": "Machado de Assis e Brás Cubas são a mesma pessoa no cartório.",
        "b": "Machado de Assis é o autor real que criou a obra, e Brás Cubas é o narrador-personagem ficcional inventado por ele.",
        "c": "O livro não possui narrador porque está em 1ª pessoa.",
        "d": "Todo livro de Machado de Assis é um jornal de notícias.",
        "e": "O narrador está em 3ª pessoa observadora.",
        "res": "Alternativa (B). Esse é um exemplo clássico da diferença entre o escritor real (Machado de Assis) e o narrador inventado na ficção (Brás Cubas)."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Se um aluno colocar travessão no começo de TODOS os parágrafos do conto, até mesmo quando é só o narrador descrevendo a paisagem sem ninguém falar, o que acontece?",
        "a": "O texto fica muito mais bonito e organizado.",
        "b": "É a regra certa para escrever contos no 5º ano.",
        "c": "Comete um erro de pontuação, pois o travessão de abertura é exclusivo para as falas diretas das personagens, e não para a narração comum.",
        "d": "Transforma a paisagem em um personagem que fala.",
        "e": "Substitui a necessidade de usar letras maiúsculas.",
        "res": "Alternativa (C). Parágrafos narrativos comuns começam apenas com o espaço de recuo (parágrafo); o travessão só entra quando uma personagem abre a boca para falar."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Onde pode aparecer o verbo de elocução ('perguntou', 'respondeu', 'gritou') em relação à fala direta da personagem?",
        "a": "Somente no título do livro.",
        "b": "Apenas na última página do capítulo.",
        "c": "Nunca pode aparecer perto da fala da personagem.",
        "d": "Pode vir ANTES da fala (com dois-pontos), DEPOIS da fala (após um travessão) ou NO MEIO da fala (isolado entre dois travessões).",
        "e": "Somente dentro de parênteses no rodapé.",
        "res": "Alternativa (D). O escritor pode colocar o verbo do narrador antes ('Ana disse: — Oi!'), depois ('— Oi! — disse Ana.') ou no meio da fala ('— Oi — disse Ana —, tudo bem?')."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Na frase 'A professora ASSEGUROU aos alunos que a prova seria tranquila', o verbo de dizer destacado transmite a ideia de:",
        "a": "Dúvida e medo da professora.",
        "b": "Raiva e gritaria na sala.",
        "c": "Tristeza e choro.",
        "d": "Deboche e piada.",
        "e": "Firmeza, certeza e confiança para acalmar a turma.",
        "res": "Alternativa (E). Verbos como 'assegurar', 'garantir' e 'confirmar' mostram que quem falou deu sua palavra com total segurança."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Compare os três trechos:\n1. 'Entrei na caverna escura e senti minhas mãos tremerem.'\n2. 'Tiago entrou na caverna escura; suas mãos tremiam.'\n3. 'Tiago entrou na caverna; por dentro, lembrava do avô e tinha medo de falhar.'\nClassifique o narrador de 1, 2 e 3:",
        "a": "1: Narrador-personagem (1ª pessoa) | 2: Narrador-observador (3ª pessoa externa) | 3: Narrador onisciente (3ª pessoa que lê a mente e a memória).",
        "b": "1: Narrador-observador | 2: Narrador-personagem | 3: Sem narrador.",
        "c": "Todos os três trechos estão em 1ª pessoa do singular.",
        "d": "1: Onisciente | 2: Personagem | 3: Observador.",
        "e": "Nenhum dos três trechos pertence a uma narrativa.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Em (1), 'entrei' e 'minhas' provam o narrador-personagem (1ª pessoa); em (2), o narrador vê apenas o gesto visível de fora ('suas mãos tremiam' - observador).\n\n- **Etapa 2:** Em (3), o narrador em 3ª pessoa penetra nas lembranças e sentimentos invisíveis de Tiago (onisciente)."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Faça a conversão completa do discurso direto para o INDIRETO:\n'O explorador disse ao amigo: — Eu encontrei este mapa antigo aqui ontem.'\nQual alternativa realizou todas as seis adaptações necessárias?",
        "a": "O explorador disse ao amigo que eu encontrei este mapa antigo aqui ontem.",
        "b": "O explorador disse ao amigo que ele tinha encontrado (ou encontrara) aquele mapa antigo ali no dia anterior.",
        "c": "O explorador perguntou se nós encontramos o mapa amanhã.",
        "d": "O explorador disse: — Ele encontrou aquele mapa hoje.",
        "e": "O explorador disse ao amigo que encontraria este mapa aqui amanhã.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Retiramos os dois-pontos/travessão, colocamos 'que', mudamos 'eu' para 'ele' e o verbo 'encontrei' para 'tinha encontrado'.\n\n- **Etapa 2:** Ajustamos as referências de espaço e tempo: 'este' vira 'aquele', 'aqui' vira 'ali' e 'ontem' vira 'no dia anterior'."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Analise a pontuação deste diálogo:\n'— Na verdade... — gaguejou Lucas, engolindo em seco — a bússola parou de funcionar.'\nPor que a palavra 'a' depois do segundo travessão foi escrita com letra MINÚSCULA?",
        "a": "Porque o autor cometeu um erro de digitação.",
        "b": "Porque a palavra bússola não aceita letra maiúscula antes dela.",
        "c": "Porque 'a bússola parou de funcionar' é a continuação da mesma frase de Lucas, que só foi interrompida no meio pelo narrador.",
        "d": "Porque depois de travessão é proibido usar letra maiúscula em qualquer texto.",
        "e": "Porque quem diz 'a bússola parou de funcionar' é o narrador, e não Lucas.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** A fala inteira de Lucas é: '— Na verdade... a bússola parou de funcionar.'.\n\n- **Etapa 2:** Como o comentário do narrador ('— gaguejou Lucas, engolindo em seco —') entrou intercalado no meio dessa única frase, a segunda metade continua com letra minúscula."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Em uma cena de tempestade, o autor trocou quatro vezes o verbo 'disse' por: (1) 'indagou Tiago'; (2) 'gaguejou Lucas'; (3) 'esbravejou Tiago'; (4) 'suplicou Lucas'. Como essa sequência de verbos constrói a evolução dramática da cena?",
        "a": "Mostra que os dois amigos estavam rindo e contando piadas na chuva.",
        "b": "Não muda nada, pois todos os quatro verbos significam falar baixinho.",
        "c": "Prova que apenas Tiago sabia falar português na trilha.",
        "d": "Mostra a subida da tensão: começa na dúvida ('indagou'), passa pelo medo ('gaguejou'), vai à raiva ('esbravejou') e ao desespero ('suplicou').",
        "e": "Indica que a tempestade já havia acabado em paz.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Os verbos de elocução funcionam como um termômetro das emoções das personagens.\n\n- **Etapa 2:** A escolha precisa de 'indagou -> gaguejou -> esbravejou -> suplicou' guia o leitor pela subida dramática do conflito até o clímax."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Converta esta frase do discurso indireto de volta para o DISCURSO DIRETO:\n'A bióloga respondeu aos estudantes que eles veriam os peixes brilhantes naquele tanque no dia seguinte.'\nQual é a forma exata da fala original da bióloga?",
        "a": "A bióloga respondeu: — Eles viam os peixes naquele tanque ontem.",
        "b": "— Eu vi os peixes neste tanque hoje — perguntou a bióloga.",
        "c": "A bióloga respondeu que vocês verão os peixes aqui.",
        "d": "— Nós veremos os peixes lá no ano passado — disse ela.",
        "e": "A bióloga respondeu aos estudantes:\n— Vocês verão os peixes brilhantes neste tanque amanhã.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Ao devolver a voz direta à bióloga falando com os alunos na frente dela, 'eles veriam' volta a ser 'Vocês verão' (futuro do presente).\n\n- **Etapa 2:** As marcas distantes 'naquele tanque' e 'no dia seguinte' voltam para a proximidade da cena viva: 'neste tanque' e 'amanhã'."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Por que quando uma história é contada por um 'Narrador-Personagem' (1ª pessoa) o leitor atento precisa lembrar que aquele relato tem um 'ponto de vista parcial (subjetivo)'?",
        "a": "Porque como o narrador participa da trama, ele conta tudo do jeito que sentiu e viu, podendo exagerar ou não saber o lado do outro.",
        "b": "Porque narradores em 1ª pessoa são proibidos de dizer onde moram.",
        "c": "Porque em 1ª pessoa não existem outros personagens na história.",
        "d": "Porque o narrador-personagem sabe tudo o que acontece no planeta inteiro.",
        "e": "Porque textos em 1ª pessoa não têm começo, meio e fim.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O narrador em 1ª pessoa está dentro da cena, sentindo medo, alegria, ciúme ou orgulho.\n\n- **Etapa 2:** Por isso, o leitor inteligente percebe que está ouvindo a versão daquela personagem sobre os fatos."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Em uma reportagem ou notícia de jornal (Cap. 11), o repórter também usa Discurso Direto e Discurso Indireto ao entrevistar testemunhas. Compare:\n1. 'Segundo o bombeiro, o fogo começou na fiação.'\n2. '— Conseguimos salvar todos os animais — declarou o bombeiro.'\nO que temos em 1 e 2?",
        "a": "Em 1 temos discurso direto; em 2 temos discurso indireto.",
        "b": "Em 1 o repórter resumiu a fala em discurso indireto; em 2 o repórter reproduziu a fala exata do bombeiro em discurso direto com travessão.",
        "c": "Nos dois casos quem está falando em 1ª pessoa é o próprio repórter.",
        "d": "Em 2 o bombeiro não falou nada e o texto não tem verbo de dizer.",
        "e": "Discurso direto e indireto só existem em fábulas com animais.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Na frase 1, o jornalista parafraseia a informação com suas palavras ('Segundo o bombeiro, o fogo começou...'), usando discurso indireto.\n\n- **Etapa 2:** Na frase 2, ele abre travessão para a voz literal do entrevistado ('— Conseguimos salvar...') e fecha com o verbo de elocução ('declarou o bombeiro')."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Um estudante escreveu o seguinte diálogo:\n'Helena olhou para o irmão e disse: — Vamos brincar no quintal? O irmão sorriu e respondeu: — Vamos agora mesmo!'\nEmbora as palavras estejam certas, o que falta na organização visual das linhas?",
        "a": "Falta apagar todos os travessões e pontos de interrogação.",
        "b": "Falta trocar os nomes Helena e irmão por números.",
        "c": "Falta mudar de linha e abrir novo parágrafo antes de cada travessão e da fala do narrador, sem colar todas as vozes num bloco só.",
        "d": "Falta colocar a palavra 'Atenciosamente' no meio da frase.",
        "e": "Não falta nada; diálogos devem ser escritos numa linha só sem parágrafo.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Na pontuação de diálogos escolares, cada turno de fala direta pede mudança de linha e novo parágrafo.\n\n- **Etapa 2:** Separar a fala de Helena, a narração e a resposta do irmão em parágrafos próprios permite ao leitor visualizar imediatamente quem está falando."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Leia: 'O rei ordenou ao guarda: — Feche o portão do castelo imediatamente!'. Se passarmos essa ordem (no modo imperativo: 'Feche') para o discurso indireto ('O rei ordenou ao guarda que...'), como fica o verbo?",
        "a": "O rei ordenou ao guarda que feche o portão ontem.",
        "b": "O rei ordenou ao guarda que fechará o portão amanhã.",
        "c": "O rei ordenou ao guarda que fechou o portão.",
        "d": "O rei ordenou ao guarda que fechasse o portão do castelo imediatamente.",
        "e": "O rei ordenou ao guarda que eu fecho o portão.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** No discurso direto, a ordem direta usa o imperativo ('Feche!').\n\n- **Etapa 2:** Ao passar para o discurso indireto após 'O rei ordenou que...', o verbo adapta-se para 'fechasse' ('que fechasse o portão')."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Compare o papel do narrador em um CONTO (Cap. 14/15) com o modo como as falas aparecem em uma PEÇA DE TEATRO escrita para o palco. Qual é a grande diferença?",
        "a": "No teatro só existe discurso indireto e ninguém fala no palco.",
        "b": "No conto é proibido usar discurso direto com travessão.",
        "c": "No teatro o narrador lê o livro inteiro sozinho e os atores ficam mudos.",
        "d": "Não há nenhuma diferença entre um conto e um roteiro de teatro.",
        "e": "No conto o narrador conduz a história e anuncia as falas; já no teatro os personagens falam diretamente entre si no palco sem narrador.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Na narrativa (conto, romance, fábula), o narrador é o mediador que descreve as cenas e introduz os diálogos.\n\n- **Etapa 2:** No texto teatral (dramático), a história acontece inteiramente pelo discurso direto dos atores em cena."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Observe os dois modos de pontuar a mesma fala direta:\nModo 1:\nSofia abriu a janela e exclamou:\n— Que manhã ensolarada!\nModo 2:\nSofia abriu a janela e exclamou: \"Que manhã ensolarada!\".\nSobre esses dois modos, é correto afirmar que:",
        "a": "Ambos estão certos: o Modo 1 usa mudança de linha com travessão (padrão dos contos) e o Modo 2 usa aspas para marcar a fala direta.",
        "b": "O Modo 2 é discurso indireto porque não tem travessão.",
        "c": "O Modo 1 está errado porque mudou de linha depois dos dois-pontos.",
        "d": "No Modo 2 quem está falando 'Que manhã ensolarada!' é o narrador.",
        "e": "As aspas só podem ser usadas quando a personagem fala chorando.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O discurso direto é definido pela reprodução literal da voz da personagem ('Que manhã ensolarada!').\n\n- **Etapa 2:** Tanto o parágrafo com travessão (Modo 1) quanto o isolamento entre aspas após dois-pontos (Modo 2) são formas legítimas de demarcar essa fala direta."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Na frase '— Onde você escondeu a chave do cofre? — INQUIRIU a detetive olhando nos olhos do suspeito', por que o verbo 'inquiriu' foi uma escolha muito melhor que 'falou'?",
        "a": "Porque 'inquiriu' significa que a detetive começou a cantar uma música.",
        "b": "Porque 'inquiriu' (assim como 'interrogou') significa fazer uma pergunta investigativa séria e firme, combinando perfeitamente com uma detetive.",
        "c": "Porque o verbo 'falou' não existe nos dicionários brasileiros.",
        "d": "Porque 'inquiriu' mostra que a detetive estava dormindo no sofá.",
        "e": "Porque 'inquiriu' transforma a pergunta em uma resposta afirmativa.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O verbo 'falou' é neutro e não serve bem para uma pergunta tensa.\n\n- **Etapa 2:** Já o verbo de elocução 'inquiriu' carrega o sentido exato de investigar e interrogar com autoridade."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Um aluno tentou passar a frase 'Pedro disse: — Meu pai consertou minha bicicleta' para o discurso indireto e escreveu: 'Pedro disse que meu pai consertou minha bicicleta'. Qual confusão esse erro gerou?",
        "a": "Não gerou nenhuma confusão; a frase ficou perfeita.",
        "b": "Deu a entender que a bicicleta nunca foi consertada.",
        "c": "Ao manter 'meu pai' e 'minha bicicleta' no discurso indireto, parece que o pai do NARRADOR consertou a bicicleta do NARRADOR, e não a de Pedro.",
        "d": "Transformou Pedro no pai do narrador.",
        "e": "Faltou colocar um ponto de interrogação no final.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** No discurso indireto, quem fala a frase inteira é o narrador.\n\n- **Etapa 2:** Se o narrador diz 'meu pai', a palavra 'meu' aponta para o narrador; para apontar para Pedro (3ª pessoa), é obrigatório mudar para 'seu pai' e 'sua bicicleta' (ou 'a bicicleta dele')."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Leia o trecho: 'A tartaruga olhou para a lebre que dormia debaixo da árvore, deu um sorriso silencioso e continuou caminhando passo a passo. Lá na linha de chegada, a raposa perguntou aos bichos se alguém tinha visto quem estava vencendo'. O que encontramos nesse trecho?",
        "a": "Apenas discurso direto com vários travessões.",
        "b": "Um narrador em 1ª pessoa ('eu caminhei').",
        "c": "Nenhuma personagem falando ou perguntando nada.",
        "d": "Um narrador em 3ª pessoa que descreve as ações da tartaruga e registra a pergunta da raposa em discurso indireto ('perguntou se...').",
        "e": "Um texto informativo sobre a alimentação das raposas.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O foco narrativo está em 3ª pessoa ('A tartaruga olhou...', 'continuou caminhando').\n\n- **Etapa 2:** Na segunda frase, a fala da raposa é incorporada à voz do narrador pela conjunção 'se' ('perguntou aos bichos se alguém tinha visto...'), caracterizando o discurso indireto."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Analise a pontuação: '— Eu já terminei toda a lição de casa! — comemorou Gabriel. — Agora posso jogar bola no pátio.'. Por que depois de 'comemorou Gabriel' há um PONTO-FINAL e a fala seguinte começa com letra MAIÚSCULA ('Agora...')?",
        "a": "Porque quem diz 'Agora posso jogar bola' é o narrador, e não Gabriel.",
        "b": "Porque depois de 'Gabriel' nunca se pode usar vírgula.",
        "c": "Porque outra pessoa desconhecida entrou na sala para falar.",
        "d": "Porque o ponto de exclamação anulou a frase seguinte.",
        "e": "Porque a primeira frase de Gabriel terminou na exclamação; após a fala do narrador, Gabriel inicia uma segunda frase nova ('Agora...').",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Gabriel disse duas frases completas: 1ª 'Eu já terminei toda a lição de casa!' e 2ª 'Agora posso jogar bola no pátio.'.\n\n- **Etapa 2:** Como o comentário do narrador ('— comemorou Gabriel.') ficou entre as duas frases completas, fecha-se com ponto-final e abre-se a segunda frase de Gabriel com letra maiúscula."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Qual par abaixo relaciona corretamente a EMOÇÃO da personagem com o VERBO DE ELOCUÇÃO mais expressivo para anunciá-la?",
        "a": "Dor ou tristeza profunda -> lamentou / suspirou / choramingou.",
        "b": "Segredo dito bem baixinho -> berrou / esbravejou.",
        "c": "Ordem dita com muita autoridade -> gaguejou / balbuciou.",
        "d": "Certeza absoluta -> duvidou / hesitou.",
        "e": "Alegria e risada -> chorou / implorou.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Verbos como 'lamentar', 'suspirar' e 'choramingar' traduzem tristeza e abatimento.\n\n- **Etapa 2:** Nas outras opções os pares estão invertidos ('berrar' é alto, 'gaguejar' é insegurança, 'hesitar' é dúvida e 'implorar' é súplica)."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Se você reescrever um conto que estava em 3ª pessoa ('Rafael abriu o mapa, sorriu para a irmã e disse que sabia o caminho') passando o foco narrativo para 1ª PESSOA (com Rafael sendo o narrador-personagem), como ficará a frase?",
        "a": "Eles abriram o mapa, sorriram e disseram que sabiam o caminho.",
        "b": "Abri o mapa, sorri para a minha irmã e disse que eu sabia o caminho.",
        "c": "Rafael abriu o meu mapa e disse para mim que ele sabia.",
        "d": "Tu abriste o mapa e sorriste para a irmã dele.",
        "e": "O mapa foi aberto por Rafael no caminho.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Assumindo a voz de Rafael em 1ª pessoa, 'Rafael abriu' e 'sorriu' passam para 'Abri' e 'sorri', e 'a irmã' ganha o possessivo 'minha irmã'.\n\n- **Etapa 2:** Na parte final, 'disse que sabia' ajusta-se para 'disse que eu sabia o caminho'."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Por que para um historiador que entrevista um morador idoso sobre o passado do bairro (História Oral) é tão importante dominar a pontuação do discurso direto e os verbos de dizer ao escrever seu livro?",
        "a": "Para inventar falas que o morador idoso nunca disse.",
        "b": "Para corrigir a memória do idoso e trocar os nomes das ruas.",
        "c": "Para registrar com fidelidade e respeito as palavras exatas da testemunha histórica, bem como a emoção, as pausas e a saudade presentes na voz dela.",
        "d": "Porque historiadores só escrevem livros de contos de fadas.",
        "e": "Para apagar o nome do entrevistado da pesquisa.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Na História e no Jornalismo, os depoimentos orais são fontes preciosas de memória coletiva.\n\n- **Etapa 2:** Usar corretamente o discurso direto e os verbos expressivos preserva tanto a verdade do que foi dito quanto a humanidade de quem falou."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Analise as duas frases:\n1. 'A menina garantiu à mãe que já tinha guardado os brinquedos.'\n2. 'A menina respondeu à mãe:\n— Eu já guardei os meus brinquedos!'\nQual tempo verbal foi usado em 'tinha guardado' (1) e em 'guardei' (2), e por que houve essa mudança?",
        "a": "Ambos estão no tempo futuro porque ela ainda vai guardar.",
        "b": "Em 1 está no presente e em 2 está no futuro.",
        "c": "A mudança foi um erro, pois os dois verbos deveriam ser 'guardo'.",
        "d": "Na fala direta (2) ela usa 'guardei'; no indireto (1), como 'garantiu' já está no passado, o verbo muda para 'tinha guardado'.",
        "e": "Em nenhuma das duas frases os brinquedos foram guardados.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** No momento da fala direta (2), a ação de guardar já havia ocorrido ('já guardei' - pretérito perfeito).\n\n- **Etapa 2:** No relato indireto do narrador (1), trata-se de um passado anterior a outro passado (guardar aconteceu antes de garantir), exigindo 'tinha guardado'."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Qual alternativa resume com perfeição o estudo das Vozes da Narrativa realizado neste capítulo?",
        "a": "Autor e narrador são sempre a mesma pessoa; discurso direto usa 'que' e discurso indireto usa travessão.",
        "b": "Narrador-personagem usa 3ª pessoa; narrador-observador usa 1ª pessoa; e verbos de elocução são proibidos.",
        "c": "O travessão serve para separar sílabas e o hífen serve para abrir diálogos.",
        "d": "Em todas as histórias só pode existir o verbo 'disse' repetido do começo ao fim.",
        "e": "O narrador (1ª ou 3ª pessoa) traz a voz das personagens em discurso direto (com travessão e verbos de dizer) ou indireto (com 'que/se').",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Distinguimos o foco narrativo (1ª vs. 3ª pessoa observadora ou onisciente) e a riqueza dos verbos de elocução.\n\n- **Etapa 2:** Consolidamos a pontuação do diálogo direto e as regras de adaptação de pronomes, tempos e advérbios para o discurso indireto."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 15)...")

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
assert top_qtd <= 6, f"Prefixo '{top_pref}' repete {top_qtd} vezes (máximo permitido: 6)"

print("--> Todas as checagens preliminares passaram com 100% de sucesso!")

lines = [FRONTMATTER.strip(), ""]

for idx, q in enumerate(questions):
    q_id = q["id"]
    dif = q["dif"]
    
    if q_id == 1:
        lines.append("## Nível Básico (Questões 01 a 20)")
        lines.append("")
    elif q_id == 21:
        lines.append("## Nível Intermediário (Questões 21 a 40)")
        lines.append("")
    elif q_id == 41:
        lines.append("## Nível Difícil (Questões 41 a 60)")
        lines.append("")
        
    tag = f"<!-- id: q{q_id:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: {dif} | objeto: {OBJETO_SLUG} -->"
    lines.append(tag)
    lines.append(f"### Questão {q_id:02d}")
    lines.append("")
    lines.append(q["enunciado"])
    lines.append("")
    lines.append(f"a) {q['a']}")
    lines.append(f"b) {q['b']}")
    lines.append(f"c) {q['c']}")
    lines.append(f"d) {q['d']}")
    lines.append(f"e) {q['e']}")
    lines.append("")
    lines.append("> **Gabarito:** " + q["gab"])
    lines.append(">")
    res_lines = q["res"].split("\n")
    for rl in res_lines:
        if rl.strip() == "":
            lines.append(">")
        else:
            if rl == res_lines[0]:
                lines.append(f"> **Resolução:** {rl}")
            else:
                lines.append(f"> {rl}")
    lines.append("")
    lines.append("---")
    lines.append("")

lines.append("## Referências")
lines.append("")
lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
lines.append("- FIORIN, José Luiz. As Astúcias da Enunciação. 3. ed. São Paulo: Contexto, 2016.")
lines.append("- GANCHO, Cândida Vilares. Como Analisar Narrativas. 9. ed. São Paulo: Ática, 2006.")

conteudo_final = "\n".join(lines)

with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
    f.write(conteudo_final)

print(f"--> Arquivo rascunho salvo em: {os.path.abspath(TEMP_DRAFT)}")
print("--> Acionando validador_educamob.py contra o destino final...")

cmd = [sys.executable, "validador_educamob.py", TEMP_DRAFT, DESTINO]
res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")

print(res.stdout)
if res.stderr:
    print("STDERR:", res.stderr)

if res.returncode != 0:
    print(f"[ERRO] Validador retornou código {res.returncode}")
    sys.exit(res.returncode)
else:
    print("[SUCESSO ABSOLUTO] Capítulo 15 homologado com Exit Code 0!")

# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 06: Pontuação Expressiva, Sintaxe de Frase e Delimitação de Parágrafos
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
Linguagem simples, direta e adequada aos 10 anos (5º Ano EF1).
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-06-pontuacao-sintaxe-frase\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef05lp04-pontuacao-sintaxe-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

OBJETO_SLUG = "pontuacao-expressiva-sintaxe-frase-paragrafos"
HAB = "EF05LP04"

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "Qual sinal de pontuação marca o fim de uma frase afirmativa ou negativa com uma pausa completa da voz?",
        "a": "Ponto final (.).",
        "b": "Vírgula (,).",
        "c": "Dois-pontos (:).",
        "d": "Travessão (—).",
        "e": "Parênteses ( ).",
        "res": "Alternativa (A). O ponto final marca a pausa máxima da voz e encerra frases declarativas afirmativas ou negativas."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Para fazer uma pergunta direta em um bilhete, como em 'Que horas começa o recreio?', usamos no final o:",
        "a": "Ponto e vírgula (;).",
        "b": "Ponto de interrogação (?).",
        "c": "Sinal de dois-pontos (:).",
        "d": "Hífen pequeno (-).",
        "e": "Par de aspas (\" \").",
        "res": "Alternativa (B). O ponto de interrogação é usado no final de frases que fazem uma pergunta direta."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Em 'Que brinquedo incrível!', o sinal usado no fim da frase serve para demonstrar:",
        "a": "Uma lista de compras do mercado.",
        "b": "A separação do nome da cidade na data.",
        "c": "Emoção forte, entusiasmo ou admiração.",
        "d": "Uma pausa curta entre dois nomes.",
        "e": "A fala de um personagem no diálogo.",
        "res": "Alternativa (C). O ponto de exclamação transmite sentimentos fortes, como alegria, espanto, surpresa ou admiração."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Todo enunciado com sentido completo que consegue transmitir uma mensagem, tendo verbo ou não, é chamado de:",
        "a": "Sílaba átona.",
        "b": "Abreviatura.",
        "c": "Margem do papel.",
        "d": "Frase.",
        "e": "Letra maiúscula.",
        "res": "Alternativa (D). Frase é qualquer enunciado com sentido completo capaz de estabelecer comunicação entre quem fala e quem ouve."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Avisos curtos como 'Silêncio!', 'Bom dia!' e 'Fogo!' não têm nenhum verbo. Por isso, são chamados de:",
        "a": "Períodos compostos.",
        "b": "Frases verbais.",
        "c": "Orações com dois verbos.",
        "d": "Parágrafos longos.",
        "e": "Frases nominais.",
        "res": "Alternativa (E). A frase nominal tem sentido completo sem precisar de verbo, apoiando-se em substantivos, adjetivos ou interjeições."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Quando um enunciado se organiza obrigatoriamente em torno de um verbo, como em 'O vento soprou', ele recebe o nome de:",
        "a": "Oração.",
        "b": "Frase sem verbo.",
        "c": "Aposto explicativo.",
        "d": "Vocativo isolado.",
        "e": "Sinal gráfico.",
        "res": "Alternativa (A). Oração é todo enunciado (ou parte dele) que gira obrigatoriamente ao redor de um verbo ou locução verbal."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Na frase 'Comprei cadernos, lápis, borrachas e canetas', a vírgula foi usada com a função de:",
        "a": "Marcar a fala de um personagem.",
        "b": "Separar itens de uma lista ou enumeração.",
        "c": "Indicar uma pergunta cheia de dúvida.",
        "d": "Fechar o parágrafo com pausa longa.",
        "e": "Destacar uma gíria engraçada.",
        "res": "Alternativa (B). A vírgula separa elementos que fazem parte de uma mesma lista ou enumeração na frase."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Ao começar um novo parágrafo no caderno, qual cuidado visual devemos ter na primeira linha?",
        "a": "Escrever tudo com letras minúsculas.",
        "b": "Colocar um ponto final antes da primeira palavra.",
        "c": "Deixar um recuo de margem à esquerda e iniciar com letra maiúscula.",
        "d": "Sublinhar todas as palavras da primeira linha.",
        "e": "Abrir parênteses no começo do texto.",
        "res": "Alternativa (C). Todo parágrafo deve começar com um espaço de recuo em relação à margem esquerda e letra inicial maiúscula."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Nos diálogos de histórias, qual sinal em forma de traço longo indica o início da fala de uma personagem?",
        "a": "Vírgula (,).",
        "b": "Ponto e vírgula (;).",
        "c": "Reticências (...).",
        "d": "Travessão (—).",
        "e": "Ponto final (.).",
        "res": "Alternativa (D). O travessão (—) é o traço longo colocado no início do parágrafo para indicar a fala direta das personagens."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Em 'A professora perguntou: — Todos entenderam?', qual sinal foi usado para anunciar que a personagem ia falar?",
        "a": "Parênteses.",
        "b": "Aspas.",
        "c": "Reticências.",
        "d": "Vírgula.",
        "e": "Dois-pontos.",
        "res": "Alternativa (E). Os dois-pontos (:) anunciam que logo a seguir virá a fala direta de uma personagem, uma lista ou uma explicação."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Quantos pontos formam corretamente o sinal de reticências na escrita da Língua Portuguesa?",
        "a": "Exatamente três pontos (...).",
        "b": "Apenas dois pontos seguidos (..).",
        "c": "Cinco ou seis pontos (......).",
        "d": "Quatro pontos separados (. . . .).",
        "e": "Um único ponto grande (.).",
        "res": "Alternativa (A). Pela regra ortográfica oficial, as reticências são sempre formadas por exatamente três pontos (...)."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "No cabeçalho de uma carta, como devemos usar a vírgula para separar o nome da cidade e a data?",
        "a": "Brasília 6, de novembro de 2026.",
        "b": "Brasília, 6 de novembro de 2026.",
        "c": "Brasília, 6, de novembro, de 2026.",
        "d": "Brasília 6 de novembro, de 2026.",
        "e": ",Brasília 6 de novembro de 2026.",
        "res": "Alternativa (B). Usa-se obrigatoriamente a vírgula para separar o nome do lugar (cidade) da data que vem a seguir."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Em 'Mariana, guarde os brinquedos agora', a palavra 'Mariana' seguida de vírgula serve para chamar a menina. Esse termo é o:",
        "a": "Verbo da oração.",
        "b": "Período composto.",
        "c": "Vocativo.",
        "d": "Abreviatura.",
        "e": "Ponto final.",
        "res": "Alternativa (C). O termo usado para chamar ou se dirigir diretamente a alguém na frase chama-se vocativo e vem sempre isolado por vírgula."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Qual sinal de pontuação é formado por três pontinhos (...) e indica dúvida, timidez, suspense ou pensamento interrompido?",
        "a": "Ponto de exclamação.",
        "b": "Ponto e vírgula.",
        "c": "Dois-pontos.",
        "d": "Reticências.",
        "e": "Travessão.",
        "res": "Alternativa (D). As reticências (...) marcam uma interrupção da frase, uma hesitação na fala ou um clima de suspense."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "O período que possui apenas um verbo e, portanto, uma única oração é classificado como:",
        "a": "Frase nominal sem verbo.",
        "b": "Período composto por três verbos.",
        "c": "Parágrafo de diálogo.",
        "d": "Vocativo de chamamento.",
        "e": "Período simples.",
        "res": "Alternativa (E). O período simples apresenta apenas uma oração (um único verbo ou locução verbal) até o ponto de fechamento."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Qual sinal gráfico colocamos ao redor de uma frase copiada exatamente igual ao que outro autor escreveu?",
        "a": "Aspas (\" \").",
        "b": "Ponto de interrogação (?).",
        "c": "Ponto e vírgula (;).",
        "d": "Vírgula simples (,).",
        "e": "Ponto de exclamação (!).",
        "res": "Alternativa (A). As aspas abrem e fecham citações diretas, mostrando que aquelas palavras pertencem a outro autor."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Em 'O médico chegou rapidamente.', temos uma frase com o verbo 'chegou'. Por ter verbo, ela é chamada de:",
        "a": "Frase nominal.",
        "b": "Frase verbal.",
        "c": "Abreviatura médica.",
        "d": "Lista de palavras.",
        "e": "Reticências.",
        "res": "Alternativa (B). Quando a frase se organiza em torno de um ou mais verbos, ela é classificada como frase verbal."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Para acrescentar uma informação rápida ou uma explicação extra no meio da frase sem atrapalhar o texto, podemos usar:",
        "a": "Dois pontos de interrogação.",
        "b": "Vários pontos finais seguidos.",
        "c": "Os parênteses ( ).",
        "d": "O ponto de exclamação no início.",
        "e": "O hífen de separar sílabas.",
        "res": "Alternativa (C). Os parênteses ( ) isolam comentários laterais, datas ou explicações extras dentro da frase."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Quando reduzimos palavras como 'Doutor' para 'Dr.' e 'página' para 'pág.', qual sinal é obrigatório no fim da abreviatura?",
        "a": "Vírgula.",
        "b": "Travessão.",
        "c": "Exclamação.",
        "d": "Ponto.",
        "e": "Interrogação.",
        "res": "Alternativa (D). O ponto abreviativo é usado para indicar que a palavra foi reduzida na escrita (Dr., Sr., pág.)."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Em 'Na mochila havia três itens: uma lanterna, uma bússola e um mapa', os dois-pontos servem para:",
        "a": "Fazer uma pergunta ao leitor.",
        "b": "Separar o sujeito do seu verbo.",
        "c": "Encerrar o texto definitivamente.",
        "d": "Mostrar que o personagem gaguejou.",
        "e": "Iniciar uma enumeração ou lista explicativa.",
        "res": "Alternativa (E). Os dois-pontos anunciam a lista dos três objetos que estavam guardados na mochila."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Quantas orações existem no período: 'O vento soprou forte e a chuva começou no pátio'?",
        "a": "Duas orações, porque há dois verbos ('soprou' e 'começou').",
        "b": "Apenas uma oração, porque só existe um ponto final.",
        "c": "Três orações, contando cada substantivo da frase.",
        "d": "Nenhuma oração, pois trata-se de uma frase nominal.",
        "e": "Quatro orações, porque a frase tem oito palavras.",
        "res": "Alternativa (A). O número de orações é igual ao número de verbos: 'soprou' (1ª oração) e 'começou' (2ª oração), formando um período composto."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "De acordo com a Regra de Ouro da vírgula, por que a frase 'O aluno dedicado, leu o livro' está errada?",
        "a": "Porque faltou colocar ponto de interrogação no final.",
        "b": "Porque é proibido usar vírgula para separar o sujeito ('O aluno dedicado') do seu verbo ('leu').",
        "c": "Porque antes da palavra 'livro' deveria haver dois-pontos.",
        "d": "Porque sujeitos com três palavras exigem ponto e vírgula.",
        "e": "Porque o verbo 'leu' não aceita nenhum ponto final na frase.",
        "res": "Alternativa (B). Jamais se separa o sujeito do seu verbo com uma única vírgula, mesmo quando o sujeito é longo."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Analise o erro na frase: 'O professor explicou, a matéria ontem'. Qual regra da vírgula foi desrespeitada?",
        "a": "Faltou colocar aspas na palavra professor.",
        "b": "Deveria haver um travessão antes de ontem.",
        "c": "Não se pode separar com vírgula o verbo ('explicou') do seu complemento ('a matéria').",
        "d": "O nome 'matéria' é um vocativo e pede duas vírgulas.",
        "e": "A palavra 'ontem' proibiu o uso do ponto final.",
        "res": "Alternativa (C). O verbo e o seu complemento direto formam um bloco unido e nunca podem ser separados por vírgula."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Em 'Curitiba, a capital paranaense, tem belos parques', o trecho entre vírgulas ('a capital paranaense') funciona como:",
        "a": "Vocativo usado para chamar um morador.",
        "b": "Frase interrogativa direta sobre o mapa.",
        "c": "Verbo principal da oração.",
        "d": "Aposto explicativo, pois explica o nome Curitiba.",
        "e": "Fala direta de um personagem em diálogo.",
        "res": "Alternativa (D). O termo 'a capital paranaense' explica e detalha o substantivo anterior ('Curitiba'), sendo um aposto explicativo isolado por vírgulas."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Qual das frases abaixo usa a vírgula corretamente para isolar o vocativo (chamamento) no meio da frase?",
        "a": "Por favor Mariana, guarde os brinquedos.",
        "b": "Por, favor Mariana guarde os brinquedos.",
        "c": "Por favor Mariana guarde, os brinquedos.",
        "d": "Por favor, Mariana guarde os brinquedos.",
        "e": "Por favor, Mariana, guarde os brinquedos.",
        "res": "Alternativa (E). Quando o vocativo ('Mariana') aparece no meio da frase, ele precisa ficar cercado por duas vírgulas (uma antes e outra depois)."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Observe: 'Ontem à tarde, os alunos fizeram a prova'. Por que a expressão 'Ontem à tarde' foi seguida de vírgula?",
        "a": "Porque é uma expressão de tempo que foi deslocada para o começo da frase.",
        "b": "Porque 'Ontem à tarde' é a pessoa que estamos chamando na sala.",
        "c": "Porque separa uma lista de cinco materiais escolares.",
        "d": "Porque substitui o ponto de interrogação nas perguntas.",
        "e": "Porque é o sujeito que praticou a ação de fazer a prova.",
        "res": "Alternativa (A). Quando expressões que indicam tempo ou lugar saem do final e vão para o início da frase, usamos vírgula após elas."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Compare as duas mensagens: 1. 'Não espere.' e 2. 'Não, espere.' O que mudou com a entrada da vírgula na segunda frase?",
        "a": "As duas frases continuam mandando a pessoa ir embora rápido.",
        "b": "A frase 1 manda não esperar, enquanto a frase 2 pede que a pessoa pare e espere.",
        "c": "A frase 2 virou uma pergunta sobre o horário do ônibus.",
        "d": "A vírgula transformou o verbo 'espere' em um nome de cidade.",
        "e": "A frase 1 pede calma e a frase 2 manda correr imediatamente.",
        "res": "Alternativa (B). Sem vírgula ('Não espere'), ordena-se que a pessoa não aguarde; com vírgula ('Não, espere'), nega-se a saída e pede-se que ela aguarde."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Por que é essencial colocar a vírgula na frase 'Vamos comer, crianças!' em vez de escrever 'Vamos comer crianças!'?",
        "a": "Porque sem a vírgula a frase fica sem nenhum verbo.",
        "b": "Porque a vírgula serve apenas para o leitor respirar mais devagar.",
        "c": "Porque a vírgula mostra que 'crianças' é quem estamos chamando para a refeição, e não a comida.",
        "d": "Porque antes de qualquer ponto de exclamação a vírgula é obrigatória.",
        "e": "Porque a palavra 'crianças' passa a ser um verbo no passado.",
        "res": "Alternativa (C). A vírgula isola o vocativo 'crianças' (chamando-as para comer). Sem vírgula, 'crianças' vira o complemento do verbo comer, gerando um sentido absurdo."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Na frase 'Ele foi um \"anjo\", bagunçando toda a sala de aula', as aspas na palavra 'anjo' foram usadas para:",
        "a": "Ensinar a separação de sílabas da palavra anjo.",
        "b": "Copiar um trecho da Constituição Federal.",
        "c": "Indicar uma palavra estrangeira em inglês.",
        "d": "Marcar uma ironia, mostrando que ele agiu de modo oposto a um anjo.",
        "e": "Substituir a vírgula que faltou no final da frase.",
        "res": "Alternativa (D). As aspas podem indicar ironia, dando a entender exatamente o contrário do sentido comum da palavra destacada."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "Em 'E a porta do porão abriu-se devagarinho...', as reticências no final criam para o leitor um efeito de:",
        "a": "Ordem severa de um guarda de trânsito.",
        "b": "Certeza científica comprovada em laboratório.",
        "c": "Lista completa de objetos de madeira.",
        "d": "Alegria exagerada em uma festa de aniversário.",
        "e": "Suspense e mistério, convidando o leitor a imaginar o que vem depois.",
        "res": "Alternativa (E). Em narrativas de mistério, as reticências deixam o pensamento no ar para criar suspense na cena."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Qual é a falha de pontuação na frase: 'No lanche comemos pão, queijo, e fruta'?",
        "a": "Não se usa vírgula antes da palavra 'e' que encerra uma lista simples.",
        "b": "Faltou colocar uma vírgula logo depois da palavra 'comemos'.",
        "c": "Deveria haver um ponto de interrogação depois de 'pão'.",
        "d": "A palavra 'fruta' precisava estar entre parênteses.",
        "e": "A frase não tem verbo e não aceita ponto final.",
        "res": "Alternativa (A). Em listas normais de termos com a mesma função, a palavrinha 'e' já liga o último item, dispensando a vírgula antes dela."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Quando um aluno escreve uma história inteira em um bloco único, sem dividir em parágrafos, qual problema acontece no texto?",
        "a": "O texto ganha mais velocidade e fica muito fácil de ler.",
        "b": "As ideias, as mudanças de tempo e as falas das personagens ficam amontoadas e confusas.",
        "c": "Todas as palavras passam a ser frases nominais sem verbo.",
        "d": "Os pontos finais deixam de funcionar dentro da página.",
        "e": "O texto se transforma automaticamente em um poema com rimas.",
        "res": "Alternativa (B). A divisão em parágrafos organiza cada ideia central e separa as falas e momentos da história, facilitando a leitura."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Em qual situação abaixo o escritor deve obrigatoriamente mudar de linha e abrir um novo parágrafo em uma narrativa?",
        "a": "Sempre que escrever um substantivo próprio no meio da frase.",
        "b": "Toda vez que usar uma vírgula em uma lista de compras.",
        "c": "Ao passar a palavra para a fala direta de outra personagem no diálogo.",
        "d": "Depois de cada adjetivo que qualifica o lugar da história.",
        "e": "Apenas quando terminar de escrever toda a folha do caderno.",
        "res": "Alternativa (C). Nos diálogos narrativos, cada mudança de quem fala exige a abertura de um novo parágrafo com recuo e travessão."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Qual é a diferença de uso entre o hífen pequeno (-) e o travessão longo (—) na escrita?",
        "a": "O hífen fecha perguntas e o travessão separa a cidade da data.",
        "b": "Ambos têm exatamente a mesma função e podem ser trocados livremente.",
        "c": "O travessão une palavras compostas como guarda-chuva e o hífen abre diálogos.",
        "d": "O hífen une palavras compostas ou separa sílabas, enquanto o travessão inicia falas ou destaca explicações.",
        "e": "O hífen só aparece em textos de teatro e o travessão só em listas de mercado.",
        "res": "Alternativa (D). O hífen (-) liga partes de palavras (guarda-chuva); já o travessão (—) é mais longo e marca diálogos ou trechos explicativos."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Na frase 'Aquele casarão antigo — construído há cem anos — guarda muitas histórias', o duplo travessão foi usado para:",
        "a": "Mostrar que duas pessoas estão brigando em voz alta.",
        "b": "Transformar a frase afirmativa em uma pergunta difícil.",
        "c": "Separar as sílabas da palavra casarão.",
        "d": "Indicar que o autor esqueceu como terminava a frase.",
        "e": "Destacar uma explicação intercalada no meio da frase, no lugar de vírgulas ou parênteses.",
        "res": "Alternativa (E). Dois travessões podem isolar e dar destaque a uma explicação inserida no meio do período."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Por que não devemos usar vários pontos de exclamação em uma notícia de jornal sobre economia ou ciência?",
        "a": "Porque notícias informativas pedem um tom neutro e objetivo, usando preferencialmente o ponto final.",
        "b": "Porque o ponto de exclamação é proibido na língua portuguesa atual.",
        "c": "Porque textos de ciência só podem ser escritos com reticências.",
        "d": "Porque o ponto de exclamação apaga os verbos da notícia.",
        "e": "Porque jornais não utilizam divisão de parágrafos nem letras maiúsculas.",
        "res": "Alternativa (A). O ponto de exclamação expressa emoção pessoal intensa; por isso, notícias e relatórios informativos priorizam o ponto final."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Em 'Você realmente teve coragem de fazer isso?!', o uso combinado dos sinais '? !' expressa ao mesmo tempo:",
        "a": "Uma lista de materiais e uma pausa para respirar.",
        "b": "Uma pergunta misturada com grande espanto ou surpresa.",
        "c": "O início da fala de um personagem e uma citação científica.",
        "d": "Uma ordem silenciosa sem nenhuma emoção.",
        "e": "A abreviação de uma palavra estrangeira.",
        "res": "Alternativa (B). A combinação '?!' junta a dúvida da pergunta (?) com a forte carga emocional de espanto ou indignação (!)."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Leia: 'O grupo 1 estudou os peixes; o grupo 2, as aves; o grupo 3, os mamíferos'. Por que foi usado o ponto e vírgula (;)?",
        "a": "Para fazer três perguntas seguidas aos alunos da turma.",
        "b": "Para separar o sujeito 'grupo 1' do verbo 'estudou'.",
        "c": "Para separar partes de um período longo que já possuem vírgulas internas.",
        "d": "Para indicar que o professor parou de falar por timidez.",
        "e": "Para substituir as aspas em uma gíria juvenil.",
        "res": "Alternativa (C). O ponto e vírgula cria uma pausa intermediária ideal para organizar partes de uma frase que já contêm vírgulas dentro delas."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Classifique a estrutura: 'Quando o sinal tocou, todos guardaram o caderno e saíram para o pátio'. Trata-se de um:",
        "a": "Enunciado sem verbo (frase nominal).",
        "b": "Período simples com apenas um verbo.",
        "c": "Vocativo isolado por ponto e vírgula.",
        "d": "Período composto, pois possui três verbos ('tocou', 'guardaram' e 'saíram').",
        "e": "Título de notícia sem pontuação final.",
        "res": "Alternativa (D). Como há três verbos conjugados ('tocou', 'guardaram', 'saíram'), temos três orações reunidas em um período composto."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Na fala 'Eu ia contar toda a verdade agora, mas...', as reticências depois da palavra 'mas' demonstram que:",
        "a": "A personagem gritou uma ordem com muita autoridade.",
        "b": "A frase terminou com uma relação completa de objetos.",
        "c": "O falante leu uma lei oficial dividida em itens.",
        "d": "A personagem fez uma pergunta direta sobre as horas.",
        "e": "A personagem interrompeu o próprio pensamento e desistiu de concluir a frase.",
        "res": "Alternativa (E). As reticências mostram que a fala foi interrompida antes do fim, indicando hesitação ou mudança de ideia."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Compare: 1. 'Doutor Silva, o paciente chegou.' e 2. 'O Doutor Silva, médico do posto, chegou.' Qual é a função dos termos com vírgula?",
        "a": "Na frase 1 é vocativo (chamamento); na frase 2 é aposto (explicação sobre o Doutor Silva).",
        "b": "Na frase 1 é aposto explicativo; na frase 2 é vocativo de chamamento direto.",
        "c": "Em ambas as frases os termos isolados são sujeitos separados do verbo por erro.",
        "d": "Na frase 1 há uma lista de compras; na frase 2 há uma fala de diálogo.",
        "e": "Em ambas as frases as vírgulas servem apenas para separar o nome da cidade da data.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na frase 1, fala-se diretamente com o médico ('Doutor Silva'), configurando um vocativo isolado por vírgula.\n\n- **Etapa 2:** Na frase 2, a expressão 'médico do posto' explica quem é o Doutor Silva, atuando como aposto explicativo entre vírgulas."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Um juiz precisa decidir um caso lendo duas mensagens: A) 'Perdoar não é crime.' e B) 'Perdoar não, é crime.' Qual é a diferença?",
        "a": "A mensagem A proíbe o perdão; a mensagem B libera o perdão para todos.",
        "b": "A mensagem A diz que perdoar é permitido; a mensagem B nega o perdão e diz que ele é um crime.",
        "c": "As duas mensagens têm exatamente o mesmo sentido jurídico.",
        "d": "A mensagem B transforma a palavra crime em um vocativo de chamamento.",
        "e": "A mensagem A faz uma pergunta ao réu; a mensagem B responde com ironia.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Em 'Perdoar não é crime', o 'não' acompanha o verbo 'é', afirmando que o ato de perdoar é legal.\n\n- **Etapa 2:** Em 'Perdoar não, é crime', a vírgula trava o 'não' logo após 'Perdoar' (proibindo perdoar) e declara a seguir que isso 'é crime'."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Qual opção pontua corretamente o diálogo entre a mãe e o filho sem cometer nenhum erro de sinais gráficos?",
        "a": "A mãe perguntou, - Filho você já guardou o material.",
        "b": "A mãe, perguntou: — Filho você já guardou o material!",
        "c": "A mãe perguntou: — Filho, você já guardou o material?",
        "d": "A mãe perguntou; — Filho, você já guardou, o material?",
        "e": "A mãe perguntou: (Filho) você já guardou o material...",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O verbo 'perguntou' exige dois-pontos (:) para anunciar a fala e travessão (—) para iniciá-la.\n\n- **Etapa 2:** O chamamento 'Filho' deve ser isolado por vírgula e a pergunta direta deve fechar com ponto de interrogação (?)."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Analise os enunciados: I. 'Bom dia!' / II. 'O sol nasceu cedo.' / III. 'O sol nasceu e iluminou a praia.' Eles são, na ordem:",
        "a": "I. Período composto; II. Frase nominal; III. Período simples.",
        "b": "I. Oração verbal; II. Frase nominal; III. Vocativo.",
        "c": "I. Frase verbal; II. Período composto; III. Período simples.",
        "d": "I. Frase nominal; II. Período simples (1 verbo); III. Período composto (2 verbos).",
        "e": "I. Aposto; II. Vocativo; III. Frase sem verbo.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** 'Bom dia!' não tem verbo (frase nominal); 'O sol nasceu cedo' tem apenas o verbo 'nasceu' (período simples).\n\n- **Etapa 2:** 'O sol nasceu e iluminou a praia' possui dois verbos ('nasceu' e 'iluminou'), formando um período composto."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Leia: 'Os alunos do quinto ano, montaram a feira de ciências e apresentaram, os experimentos'. Como corrigir as vírgulas erradas?",
        "a": "Colocando mais uma vírgula antes da conjunção 'e'.",
        "b": "Trocando as duas vírgulas por dois pontos de interrogação.",
        "c": "Mantendo a primeira vírgula e apagando apenas a segunda.",
        "d": "Colocando uma vírgula depois de cada palavra da frase.",
        "e": "Retirando as duas vírgulas, pois a primeira separa o sujeito do verbo e a segunda separa o verbo do complemento.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** A primeira vírgula está errada porque separa o sujeito ('Os alunos do quinto ano') do verbo ('montaram').\n\n- **Etapa 2:** A segunda vírgula também está errada porque separa o verbo ('apresentaram') do seu complemento ('os experimentos')."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Na frase 'Os atletas, com muito esforço, venceram a corrida ontem', por que a expressão 'com muito esforço' está entre vírgulas?",
        "a": "Porque é uma expressão que indica modo e foi colocada no meio da oração, entre o sujeito e o verbo.",
        "b": "Porque é o nome próprio da pessoa com quem os atletas estão conversando.",
        "c": "Porque toda frase com mais de seis palavras exige duas vírgulas no meio.",
        "d": "Porque substitui o travessão na fala direta do treinador da equipe.",
        "e": "Porque é uma lista de três objetos usados na prova esportiva.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O lugar comum da expressão adverbial ('com muito esforço') seria no final da frase, após o verbo e o complemento.\n\n- **Etapa 2:** Como ela foi deslocada e intercalada no meio da oração (entre o sujeito e o verbo), deve ficar isolada entre duas vírgulas."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Ao escrever as regras da biblioteca em itens ('a) fazer silêncio; b) cuidar dos livros; c) devolver no prazo.'), o sinal ';' serve para:",
        "a": "Encerrar o texto na letra A e proibir a leitura das outras linhas.",
        "b": "Separar de forma organizada cada item da lista de regras antes do ponto final no último item.",
        "c": "Mostrar que os alunos estão fazendo perguntas ao bibliotecário.",
        "d": "Indicar ironia para dizer que ninguém precisa cumprir as regras.",
        "e": "Substituir o recuo de margem na abertura do título.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Em regulamentos, leis e listas divididas em alíneas (a, b, c), cada item representa uma orientação autônoma.\n\n- **Etapa 2:** O ponto e vírgula (;) separa os itens intermediários com pausa organizada, até que o último item seja fechado com ponto final."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "No trecho teatral: 'PEDRO (olhando para os lados com medo): — Quem está aí?', para que servem os parênteses?",
        "a": "Para mostrar as palavras que Pedro deve gritar bem alto no microfone.",
        "b": "Para indicar que aquela frase foi copiada de um dicionário antigo.",
        "c": "Para isolar a orientação de cena (gesto e emoção do ator), separando-a da fala que será dita.",
        "d": "Para separar o nome da cidade da data em que a peça foi escrita.",
        "e": "Para corrigir um erro de ortografia no nome do personagem.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Nos textos de teatro, o ator precisa saber tanto o que vai falar quanto como deve agir no palco.\n\n- **Etapa 2:** Os parênteses isolam a rubrica (indicação de ação e sentimento: 'olhando para os lados com medo'), enquanto o travessão abre a fala."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Na frase 'O sábio grego Sócrates deixou um ensinamento famoso: \"Conhece-te a ti mesmo\".', por que usamos dois-pontos e aspas?",
        "a": "Porque o autor do texto quis mostrar ironia e zombar do filósofo grego.",
        "b": "Porque a frase dentro das aspas é uma lista de compras da Grécia Antiga.",
        "c": "Porque Sócrates é um vocativo e as aspas substituem o ponto de interrogação.",
        "d": "Porque os dois-pontos anunciam a citação e as aspas marcam as palavras exatas ditas pelo filósofo.",
        "e": "Porque todo substantivo próprio exige dois-pontos e aspas logo depois dele.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Os dois-pontos (:) preparam o leitor anunciando que virá a reprodução de um pensamento famoso.\n\n- **Etapa 2:** As aspas (\" \") delimitam o início e o fim da citação direta, preservando exatamente a frase atribuída a Sócrates."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Observe onde está o vocativo 'meu amigo' nas 3 frases: 1. 'Meu amigo, venha cá.' / 2. 'Venha, meu amigo, cá.' / 3. 'Venha cá, meu amigo.' Qual está certa?",
        "a": "Apenas a frase 1 está pontuada corretamente.",
        "b": "Apenas a frase 3 está pontuada corretamente.",
        "c": "Apenas as frases 1 e 3 estão corretas, pois o vocativo não pode ir no meio.",
        "d": "Nenhuma delas, pois vocativo nunca recebe vírgula.",
        "e": "Todas as três estão corretas, pois o vocativo é isolado por vírgula no começo, no meio ou no fim.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O vocativo é um termo de chamamento independente e deve ser sempre separado do restante da oração por vírgula.\n\n- **Etapa 2:** No início usa-se uma vírgula depois (1); no meio usam-se duas vírgulas ao redor (2); no final usa-se uma vírgula antes (3)."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Em 'Santos Dumont, o Pai da Aviação, construiu o 14-Bis em Paris', o que acontece se retirarmos as duas vírgulas da frase?",
        "a": "Comete-se um erro gramatical, pois a explicação 'o Pai da Aviação' (aposto) precisa ficar isolada entre vírgulas.",
        "b": "A frase fica mais correta, porque nunca se usa vírgula perto de nomes próprios.",
        "c": "O nome 'Paris' passa a ser o sujeito que construiu o avião.",
        "d": "A frase se transforma em uma pergunta sobre a história da França.",
        "e": "A expressão '14-Bis' deixa de ter hífen e vira um verbo.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A expressão 'o Pai da Aviação' explica quem foi Santos Dumont, funcionando como aposto explicativo.\n\n- **Etapa 2:** Na escrita correta, todo aposto explicativo intercalado entre o sujeito e o verbo deve ficar obrigatoriamente entre duas vírgulas."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Um aluno escreveu na redação: 'Eu gosto muito de estudar ciências..... é a minha matéria favorita!!!!'. O que deve ser corrigido?",
        "a": "Trocar todas as palavras por letras maiúsculas e manter os pontos repetidos.",
        "b": "Usar exatamente três pontos nas reticências (...) e apenas um ponto de exclamação (!), sem exageros.",
        "c": "Apagar todos os sinais e deixar a frase sem nenhuma pontuação.",
        "d": "Colocar dez pontos nas reticências para aumentar o suspense da redação.",
        "e": "Substituir os pontos de exclamação por um hífen pequeno.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O sinal de reticências possui forma fixa na gramática com exatamente três pontos (...), nunca cinco.\n\n- **Etapa 2:** Na escrita culta, um único ponto de exclamação (!) já cumpre o papel expressivo de entusiasmo, evitando a repetição exagerada."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Compare: 1. 'Na matemática, a vírgula separa os números inteiros dos centavos (50,50 reais).' / 2. 'No texto, a vírgula organiza a frase.' Isso mostra que:",
        "a": "A vírgula só tem utilidade nas contas de somar e subtrair.",
        "b": "Na língua portuguesa a vírgula serve para somar letras maiúsculas.",
        "c": "Os sinais gráficos funcionam como organizadores lógicos tanto na leitura de textos quanto na linguagem da matemática.",
        "d": "Não se pode escrever números e palavras na mesma página do caderno.",
        "e": "O ponto final foi proibido nas aulas de matemática e programação.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Na matemática brasileira, a vírgula delimita com exatidão a parte inteira e a parte decimal de valores (como 50,50 reais).\n\n- **Etapa 2:** Na escrita de textos e até na programação de computadores, a pontuação também atua como delimitador lógico para evitar erros."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Por que a frase 'A chuva forte alagou a rua e derrubou o muro' NÃO leva vírgula antes do 'e', mas 'Comprei maçã, banana, uva e pera' leva vírgulas antes?",
        "a": "Porque a palavra 'chuva' proíbe o uso de qualquer vírgula no parágrafo.",
        "b": "Porque nomes de frutas só podem ser escritos com ponto e vírgula.",
        "c": "Porque antes da letra E é sempre obrigatório colocar dois-pontos.",
        "d": "Porque na primeira o 'e' liga apenas duas ações do mesmo sujeito, e na segunda as vírgulas separam os primeiros itens da lista.",
        "e": "Porque a primeira frase é nominal e a segunda tem cinco verbos.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Na primeira frase, o conectivo 'e' une diretamente as duas ações ('alagou' e 'derrubou'), sem necessidade de vírgula.\n\n- **Etapa 2:** Na segunda frase, há uma enumeração de quatro frutas: usam-se vírgulas entre os primeiros itens e o 'e' fecha o último item sem vírgula."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Leia o trecho: 'O marinheiro olhou o céu escuro e disse: — A tempestade vem aí... Precisamos voltar agora!'. Quais efeitos têm '...' e '!' na fala?",
        "a": "As reticências indicam alegria e a exclamação indica uma pergunta calma.",
        "b": "Ambos os sinais mostram que o marinheiro estava lendo uma lista de peixes.",
        "c": "As reticências marcam o nome do barco e a exclamação separa a data.",
        "d": "As reticências mostram ironia e a exclamação indica que ele dormiu.",
        "e": "As reticências criam uma pausa de tensão e suspense, e a exclamação dá tom firme de urgência ao aviso final.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** As reticências após 'vem aí...' criam uma pausa dramática diante do perigo das nuvens escuras.\n\n- **Etapa 2:** O ponto de exclamação em 'Precisamos voltar agora!' imprime energia e urgência à decisão do marinheiro."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Qual das alternativas apresenta um período simples seguido de um período composto?",
        "a": "1. 'Os alunos concluíram o projeto.' / 2. 'O sinal tocou e todos saíram para o pátio.'",
        "b": "1. 'Silêncio na biblioteca!' / 2. 'Que manhã ensolarada!'",
        "c": "1. 'A menina abriu o livro e leu a história.' / 2. 'O gato dormiu.'",
        "d": "1. 'Corri, pulei e venci.' / 2. 'Estudei muito ontem.'",
        "e": "1. 'Entrada franca.' / 2. 'Bom passeio a todos!'",
        "res": "Alternativa (A).\n\n- **Etapa 1:** 'Os alunos concluíram o projeto' possui apenas um verbo ('concluíram'), sendo um período simples.\n\n- **Etapa 2:** 'O sinal tocou e todos saíram para o pátio' possui dois verbos ('tocou' e 'saíram'), formando um período composto."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Na frase 'Na manhã seguinte, o explorador atravessou a ponte com cuidado', se passarmos 'Na manhã seguinte' para o final da frase, como fica?",
        "a": "O explorador, atravessou a ponte com cuidado na manhã seguinte.",
        "b": "O explorador atravessou a ponte com cuidado na manhã seguinte.",
        "c": "O explorador atravessou, a ponte com cuidado, na manhã seguinte.",
        "d": "Na manhã, seguinte o explorador atravessou a ponte com cuidado.",
        "e": "O explorador: atravessou a ponte com cuidado na manhã seguinte.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** No início da frase, 'Na manhã seguinte' estava deslocado e por isso recebia vírgula obrigatória.\n\n- **Etapa 2:** Quando a expressão de tempo volta para a ordem direta (no final da oração), a frase flui normalmente sem precisar daquela vírgula."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Em 'O campeonato escolar (realizado todos os anos em outubro) reuniu vinte turmas', por que o trecho nos parênteses não quebra a frase?",
        "a": "Porque os parênteses transformam o verbo 'reuniu' em um substantivo próprio.",
        "b": "Porque tudo o que fica entre parênteses deve ser apagado com borracha.",
        "c": "Porque os parênteses guardam uma informação extra sem separar o sujeito 'O campeonato escolar' do seu verbo 'reuniu'.",
        "d": "Porque outubro é um vocativo usado para chamar o mês do ano.",
        "e": "Porque os parênteses funcionam como ponto final definitivo na metade da linha.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** A estrutura principal da oração é 'O campeonato escolar reuniu vinte turmas'.\n\n- **Etapa 2:** Os parênteses encaixam a informação complementar sobre a data sem prejudicar a ligação lógica entre o sujeito e o verbo."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Qual opção reúne três elementos que exigem o uso obrigatório da vírgula dentro de uma frase?",
        "a": "Ligação entre sujeito e verbo; ligação entre verbo e complemento; final de pergunta.",
        "b": "Início de fala em diálogo; palavra com sentido irônico; abreviatura de Doutor.",
        "c": "Antes da palavra 'e' no fim da lista; depois de ponto final; dentro de hifens.",
        "d": "Isolamento de vocativo; isolamento de aposto explicativo; separação de cidade e data.",
        "e": "Separação de sílabas; indicação de suspense no fim; abertura de citação de autor.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O vocativo ('Pedro, venha cá') e o aposto explicativo ('Recife, capital de Pernambuco, ...') exigem isolamento por vírgula.\n\n- **Etapa 2:** Nas datas ('São Paulo, 10 de maio'), a vírgula também é obrigatória para separar o nome do local."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Analise a estrutura de um bom parágrafo: ele começa com uma frase principal que apresenta o assunto e continua com frases que explicam essa ideia. Isso garante:",
        "a": "Que o parágrafo tenha pelo menos cinquenta linhas sem nenhum ponto final.",
        "b": "Que o leitor precise adivinhar sozinho onde começa cada fala de personagem.",
        "c": "Que todas as frases do texto sejam nominais e sem nenhum verbo.",
        "d": "Que o escritor nunca precise usar letras maiúsculas depois do ponto.",
        "e": "A unidade temática e a organização clara das ideias, evitando misturar assuntos desconexos no mesmo bloco.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Um parágrafo bem construído gira em torno de uma ideia central clara, desenvolvida pelas frases seguintes.\n\n- **Etapa 2:** Essa organização dá clareza ao texto e indica o momento exato de abrir um novo parágrafo quando o assunto mudar."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 06)...")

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
lines.append('unidade_temática: "Análise linguística/semiótica (Ortografização)"')
lines.append('objeto_de_conhecimento: "Pontuação Expressiva, Sintaxe de Frase e Delimitação de Parágrafos"')
lines.append('ebook_fonte: "ef05lp04-pontuacao-sintaxe.md"')
lines.append('habilidades: "EF35LP09, EF05LP04, EF05LP26"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Pontuação", "Sintaxe", "Frase, Oração e Período", "Parágrafo", "Vírgula", "Dois-pontos", "Aspas e Travessão", "Efeitos de Sentido"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Gramática Normativa da Língua Portuguesa (Rocha Lima); Nova Gramática do Português Contemporâneo (Cunha & Cintra); Moderna Gramática Portuguesa (Evanildo Bechara); Manual de Redação da Presidência da República."')
lines.append("---\n")

lines.append("# Exercícios: Pontuação Expressiva, Sintaxe de Frase e Delimitação de Parágrafos\n")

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
lines.append("- BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.")
lines.append("- BRASIL. Presidência da República. Manual de Redação da Presidência da República. 3. ed. rev. e atual. Brasília: Presidência da República, 2018.")
lines.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017.")
lines.append("- ROCHA LIMA, Carlos Henrique da. Gramática Normativa da Língua Portuguesa. 53. ed. Rio de Janeiro: José Olympio, 2016.")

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
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 06 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)

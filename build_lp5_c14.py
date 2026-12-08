# -*- coding: utf-8 -*-
import os
import subprocess
import sys
from collections import Counter
import difflib
import re

DESTINO = os.path.join(
    "content", "fundamental-1", "5-ano", "lingua-portuguesa",
    "cap-14-narrativas-ficcionais-cronica-conto", "ebooks",
    "ef35lp21-ef35lp22-narrativas-ficcionais-exercicios.md"
)
TEMP_DRAFT = "temp_draft.md"

HABILIDADE = "EF35LP21"
OBJETO_SLUG = "narrativas-ficcionais-conto-cronica-fabula-enredo"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Leitura/escuta (compartilhada e autônoma)"
objeto_de_conhecimento: "Campo Artístico-Literário: Narrativas Ficcionais (Conto Popular, Conto de Enigma, Crônica e Fábula), Elementos da Narrativa (Enredo, Personagens, Tempo, Espaço, Clímax e Desfecho)"
habilidades: "EF35LP21, EF35LP22, EF35LP25, EF35LP26, EF35LP29, EF05LP24"
ebook_fonte: "ef35lp21-ef35lp22-narrativas-ficcionais.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Narrativas Ficcionais: Conto, Crônica, Fábula e Elementos do Enredo
"""

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "Quais são os cinco elementos principais que formam toda história narrativa (lembrados pela palavra PENTE)?",
        "a": "Personagem, Enredo, Narrador, Tempo e Espaço.",
        "b": "Pergunta, Entrevista, Notícia, Título e Endereço.",
        "c": "Ponto, Exclamação, Número, Tabela e Esquema.",
        "d": "Palavra, Estrofe, Nota, Travessão e Entrada.",
        "e": "Prefeito, Escola, Natureza, Trabalho e Esporte.",
        "res": "Alternativa (A). Toda narrativa precisa de quem vive a ação (Personagem), o que acontece (Enredo), quem conta (Narrador), quando (Tempo) e onde (Espaço)."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Em uma história, como é chamado o personagem principal, em torno de quem acontecem as aventuras?",
        "a": "Jornalista.",
        "b": "Protagonista.",
        "c": "Destinatário.",
        "d": "Entrevistador.",
        "e": "Dicionário.",
        "res": "Alternativa (B). O protagonista é a figura central da narrativa, que busca resolver o problema principal da trama."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Como se chama o personagem (ou força) que atrapalha o protagonista e cria obstáculos contra ele na história?",
        "a": "Ajudante.",
        "b": "Narrador.",
        "c": "Antagonista (ou vilão/opositor).",
        "d": "Leitor.",
        "e": "Autor.",
        "res": "Alternativa (C). O antagonista é quem se opõe aos objetivos do protagonista, gerando o conflito da narrativa."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Qual gênero literário curto tem animais que falam e agem como seres humanos e termina com um ensinamento (moral da história)?",
        "a": "Notícia de jornal.",
        "b": "Carta de reclamação.",
        "c": "Verbete de enciclopédia.",
        "d": "Fábula.",
        "e": "Lista de compras.",
        "res": "Alternativa (D). A fábula usa animais com atitudes humanas para ensinar valores éticos e refletir sobre o nosso comportamento."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Como se chama a parte do enredo em que acontece um problema inesperado que quebra a tranquilidade inicial das personagens?",
        "a": "Capa do livro.",
        "b": "Situação inicial.",
        "c": "Desfecho feliz.",
        "d": "Bibliografia.",
        "e": "Conflito gerador.",
        "res": "Alternativa (E). O conflito gerador é o problema ou desafio que tira os personagens da rotina e põe a história em movimento."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Qual é o nome do momento de maior emoção, suspense e tensão da narrativa, quando o problema chega ao seu ponto máximo?",
        "a": "Clímax.",
        "b": "Começo.",
        "c": "Sumário.",
        "d": "Cabeçalho.",
        "e": "Rodapé.",
        "res": "Alternativa (A). O clímax é o ponto mais alto e emocionante da história, logo antes de o problema ser resolvido."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Como se chama a parte final da narrativa, em que o mistério se resolve e tudo encontra um novo equilíbrio?",
        "a": "Conflito.",
        "b": "Desfecho.",
        "c": "Manchete.",
        "d": "Lead.",
        "e": "Prefácio.",
        "res": "Alternativa (B). O desfecho é o encerramento da história, mostrando como ficou a vida dos personagens após o clímax."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "O lugar físico onde os acontecimentos da história se passam (uma floresta, uma escola, um castelo ou uma rua) é chamado de:",
        "a": "Tempo.",
        "b": "Enredo.",
        "c": "Espaço (ou cenário).",
        "d": "Moral.",
        "e": "Rima.",
        "res": "Alternativa (C). O espaço é o ambiente ou cenário onde as personagens circulam e vivem as cenas da história."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Qual texto literário curto fala sobre fatos simples do nosso dia a dia (como uma fila de padaria ou uma conversa no ônibus) com humor ou poesia?",
        "a": "Bula de remédio.",
        "b": "Abaixo-assinado.",
        "c": "Conto de fadas medieval.",
        "d": "Crônica.",
        "e": "Artigo de lei.",
        "res": "Alternativa (D). A crônica observa as pequenas cenas comuns do cotidiano e mostra a graça, a beleza ou a reflexão escondidas nelas."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Em qual tipo de conto há um segredo, um sumiço misterioso e um investigador que segue pistas lógicas para descobrir a verdade?",
        "a": "Fábula de animais.",
        "b": "Receita culinária.",
        "c": "Poema lírico.",
        "d": "Carta de solicitação.",
        "e": "Conto de enigma (ou mistério).",
        "res": "Alternativa (E). O conto de enigma desafia o raciocínio do leitor, espalhando pistas até a revelação final do mistério."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Nas histórias de Pedro Malasartes, passadas de geração em geração pela voz do povo, temos exemplos de:",
        "a": "Conto popular (ou folclórico).",
        "b": "Notícia de jornal.",
        "c": "Infográfico científico.",
        "d": "Entrevista médica.",
        "e": "Texto de lei federal.",
        "res": "Alternativa (A). O conto popular nasce da tradição oral da comunidade e costuma destacar a esperteza do personagem humilde."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Quando o autor escreve 'A lua sorriu no céu e o vento cantou uma canção', dando atitudes humanas a seres sem vida, ele usa:",
        "a": "Ordem alfabética.",
        "b": "Personificação.",
        "c": "Linguagem matemática.",
        "d": "Citação científica.",
        "e": "Pirâmide invertida.",
        "res": "Alternativa (B). A personificação acontece quando damos sentimentos, falas ou ações humanas a animais, plantas, objetos ou forças da natureza."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Quando o tempo da história é contado pelas horas do relógio e pelos dias da semana ('Na manhã seguinte, às oito horas...'), ele é chamado de:",
        "a": "Tempo espacial.",
        "b": "Tempo de rima.",
        "c": "Tempo cronológico.",
        "d": "Tempo sem fim.",
        "e": "Tempo de dicionário.",
        "res": "Alternativa (C). O tempo cronológico é o tempo medido pelo relógio e pelo calendário, seguindo a ordem natural dos acontecimentos."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Na fábula 'A Cigarra e a Formiga', o que essas duas personagens animais representam na verdade?",
        "a": "Explicações científicas sobre as patas dos insetos.",
        "b": "Regras para dedetizar o jardim de casa.",
        "c": "Apenas bichos que não sabem falar.",
        "d": "Comportamentos e atitudes diferentes dos próprios seres humanos diante do trabalho e do futuro.",
        "e": "Uma notícia sobre o verão na floresta.",
        "res": "Alternativa (D). Nas fábulas, os animais funcionam como espelhos das qualidades e defeitos humanos."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Na frase 'Os olhos do gato brilhavam no escuro COMO duas estrelas', a palavra destacada constrói uma:",
        "a": "Pergunta direta.",
        "b": "Negação absoluta.",
        "c": "Ordem severa.",
        "d": "Despedida de carta.",
        "e": "Comparação entre o brilho dos olhos e as estrelas.",
        "res": "Alternativa (E). O uso de 'como' (ou 'igual a', 'tal qual') estabelece uma comparação explícita entre dois elementos."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Quem são os personagens secundários (ou coadjuvantes) em um conto?",
        "a": "Os amigos, ajudantes ou moradores que participam da história ajudando a trama a andar, mas sem serem a figura principal.",
        "b": "As pessoas que compram o livro na livraria.",
        "c": "Os desenhistas que pintam a capa do livro.",
        "d": "As palavras difíceis do dicionário.",
        "e": "Os números das páginas do capítulo.",
        "res": "Alternativa (A). Os personagens secundários acompanham e interagem com o protagonista ao longo do enredo."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "No início de um conto: 'Marina morava numa vila tranquila e todos os dias regava suas flores cantando', qual fase do enredo temos aqui?",
        "a": "O clímax de tensão máxima.",
        "b": "A situação inicial (apresentação da personagem e de sua rotina em paz).",
        "c": "O desfecho final do livro.",
        "d": "A moral da fábula.",
        "e": "A resolução do crime.",
        "res": "Alternativa (B). A situação inicial mostra como era a vida normal das personagens antes de surgir o problema da história."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "O que significa dizer que um conto ou romance é uma obra de 'ficção'?",
        "a": "Que é uma mentira criminosa para enganar a polícia.",
        "b": "Que é um relatório médico de hospital.",
        "c": "Que é uma criação artística da imaginação do escritor, mesmo quando parece com a vida real.",
        "d": "Que só pode ter fadas e bruxas voadoras.",
        "e": "Que é proibido sentir emoção ao ler.",
        "res": "Alternativa (C). Ficção é toda história inventada pela arte literária para emocionar, divertir e fazer pensar."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Qual famoso detetive da literatura mundial, citado no capítulo, ficou conhecido por resolver contos de enigma observando pequenas pistas?",
        "a": "Pedro Malasartes.",
        "b": "Esopo.",
        "c": "Rubem Braga.",
        "d": "Sherlock Holmes.",
        "e": "Monteiro Lobato.",
        "res": "Alternativa (D). Sherlock Holmes é o exemplo clássico do investigador que usa a observação atenta e a dedução lógica nos contos de enigma."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Por que ler contos, crônicas e fábulas é tão importante para a nossa formação humana?",
        "a": "Apenas para decorar o nome das editoras.",
        "b": "Porque substitui a necessidade de conversar com a família.",
        "c": "Para aprender a viver dentro de uma biblioteca fechada.",
        "d": "Porque a literatura proíbe a imaginação das crianças.",
        "e": "Porque desenvolve nossa imaginação, nossa sensibilidade e a empatia de compreender os sentimentos das outras pessoas.",
        "res": "Alternativa (E). A literatura amplia nosso olhar sobre o mundo e nos ajuda a compreender melhor as emoções humanas."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Qual é a diferença entre o CLÍMAX e o DESFECHO de uma narrativa?",
        "a": "O clímax é o momento de maior suspense ou decisão (o ponto alto da tensão); o desfecho é a solução final que vem logo depois.",
        "b": "O clímax fica na primeira linha do texto e o desfecho fica no título.",
        "c": "O clímax é calmo e sem ação; o desfecho é onde começa o problema.",
        "d": "Não há diferença, são dois nomes para a capa do livro.",
        "e": "Apenas notícias de jornal possuem clímax e desfecho.",
        "res": "Alternativa (A). Muita gente confunde os dois: o clímax é a hora decisiva (ex.: a descoberta do culpado), e o desfecho é a conclusão tranquila que fecha o conto."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Quando um personagem olha para um brinquedo antigo e sua mente viaja por páginas lembrando da infância, sem que o relógio da sala avance quase nada, temos o:",
        "a": "Tempo meteorológico da chuva.",
        "b": "Tempo psicológico (o tempo interno das lembranças, saudades e sentimentos da personagem).",
        "c": "Tempo apenas do calendário oficial.",
        "d": "Erro do autor que esqueceu de olhar as horas.",
        "e": "Espaço geográfico da cidade.",
        "res": "Alternativa (B). O tempo psicológico acompanha a mente e a memória da personagem, podendo parecer muito longo mesmo em poucos minutos do relógio."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Em um conto de suspense, o autor descreve: 'A casa abandonada rangia no alto da colina escura, enquanto relâmpagos cortavam a neblina fria'. Para que serve essa descrição do espaço?",
        "a": "Apenas para encher linguiça, podendo ser pulada pelo leitor.",
        "b": "Para ensinar geografia sobre o clima das montanhas.",
        "c": "Para criar uma atmosfera de mistério e medo, preparando a emoção do leitor para o que vai acontecer.",
        "d": "Para fazer um anúncio de venda daquela casa.",
        "e": "Para mostrar que era um dia alegre de sol na praia.",
        "res": "Alternativa (C). Na literatura, o cenário (espaço) ajuda a construir o clima emocional da cena (medo, alegria, paz ou suspense)."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Compare uma NOTÍCIA de jornal com uma CRÔNICA narrativa. Como elas costumam se relacionar?",
        "a": "A notícia é sempre inventada e a crônica é um gráfico matemático.",
        "b": "A crônica usa Pirâmide Invertida e é proibida de ter humor ou poesia.",
        "c": "Não têm nada em comum, pois a crônica só fala de dragões medievais.",
        "d": "Muitas vezes o cronista lê uma notícia comum do dia a dia e transforma aquele pequeno fato em uma história leve, bem-humorada ou reflexiva.",
        "e": "A notícia é escrita em versos e a crônica é uma lei federal.",
        "res": "Alternativa (D). A crônica nasceu nos jornais justamente conversando com os fatos cotidianos, mas olhando para eles com arte, afeto e reflexão."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "No conto 'O Mistério do Relógio de Ouro', as janelas estavam trancadas por dentro, havia pó de giz no chão e o gato bravo não miou. Por que o autor colocou esses detalhes?",
        "a": "Porque o autor gostava de gatos e de limpar o chão.",
        "b": "Apenas por acaso, sem nenhuma importância para o sumiço do relógio.",
        "c": "Para provar que o relógio saiu voando sozinho pela chaminé.",
        "d": "Para ensinar como trancar janelas de ferro.",
        "e": "Porque no conto de enigma esses detalhes são pistas lógicas que permitem à inspetora (e ao leitor) deduzir quem pegou o relógio.",
        "res": "Alternativa (E). No conto de enigma, nada é gratuito: o gato calmo mostrava que o culpado era conhecido da casa, e o pó de giz apontava para a poda das plantas."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Compare a frase 1: 'O coração do menino batia forte COMO um tambor' com a frase 2: 'O coração do menino ERA um tambor desgovernado'. Qual a diferença entre esses dois recursos?",
        "a": "A frase 1 faz uma comparação usando a palavra 'como'; a frase 2 faz uma metáfora (afirma diretamente que o coração era um tambor).",
        "b": "A frase 1 diz que o menino engoliu um instrumento musical.",
        "c": "A frase 2 é um texto científico de medicina sobre o coração.",
        "d": "Nenhuma das duas frases expressa emoção ou susto.",
        "e": "A frase 1 é uma metáfora e a frase 2 usa a palavra 'como'.",
        "res": "Alternativa (A). Na comparação usa-se o conectivo ('como', 'igual a'); na metáfora junta-se uma ideia à outra diretamente para criar uma imagem forte."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Em uma história de aventura no mar, um marinheiro tenta voltar para casa, mas uma tempestade gigantesca quebra o leme do barco. Quem faz o papel de 'antagonista' nessa cena?",
        "a": "O próprio marinheiro.",
        "b": "A tempestade violenta, pois mesmo não sendo uma pessoa, é a força que cria o obstáculo contra o protagonista.",
        "c": "O peixe que nada tranquilo lá no fundo.",
        "d": "O leitor que está sentado no sofá lendo o livro.",
        "e": "Não existe conflito quando um barco quebra no meio do mar.",
        "res": "Alternativa (B). O antagonista nem sempre é um vilão humano; pode ser uma força da natureza, um monstro ou uma situação difícil que desafia o herói."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Qual é a característica marcante dos heróis dos Contos Populares brasileiros (como Pedro Malasartes)?",
        "a": "Eles têm superpoderes mágicos de voar pelos planetas.",
        "b": "Eles são reis milionários que moram em palácios de ouro.",
        "c": "Eles são pessoas simples do povo que usam a inteligência, o bom humor e a esperteza para vencer patrões orgulhosos ou perigos.",
        "d": "Eles resolvem tudo usando computadores e robôs do futuro.",
        "e": "Eles nunca conversam com ninguém na história.",
        "res": "Alternativa (C). O conto popular celebra a astúcia e a sabedoria prática da gente humilde diante dos poderosos."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Um aluno leu a fábula da Lebre e da Tartaruga e disse: 'Esse texto é um estudo biológico que prova que tartarugas correm mais rápido que lebres na natureza'. O que há de errado nessa análise?",
        "a": "Nada, pois fábulas são artigos de divulgação científica.",
        "b": "Na fábula é a lebre quem chega em primeiro lugar.",
        "c": "Tartarugas e lebres não existem na natureza.",
        "d": "A fábula não é um texto de Biologia, mas uma história simbólica para ensinar aos humanos o valor da persistência contra a vaidade.",
        "e": "O erro foi chamar a história de fábula em vez de notícia.",
        "res": "Alternativa (D). A fábula usa animais de modo figurado (simbólico) para transmitir um ensinamento ético sobre a vida humana."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "O que aconteceria com um conto se o autor escrevesse apenas a 'Situação Inicial' e nunca colocasse um 'Conflito Gerador'?",
        "a": "O conto ficaria muito mais emocionante e cheio de suspense.",
        "b": "O texto viraria um conto de enigma policial.",
        "c": "O clímax aconteceria na primeira palavra do título.",
        "d": "Os personagens teriam que lutar contra um dragão.",
        "e": "A história ficaria parada, sendo apenas a descrição de uma rotina onde nada de diferente acontece para movimentar a trama.",
        "res": "Alternativa (E). O conflito é o motor da narrativa: é o problema que faz os personagens agirem e prende a curiosidade do leitor."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Por que NÃO devemos confundir o 'Narrador' com o 'Protagonista' quando a história é contada em 3ª pessoa ('Pedro correu pela floresta e salvou o amigo')?",
        "a": "Porque nesse caso o protagonista é Pedro (quem vive a aventura), enquanto o narrador é apenas a voz invisível de fora que conta o que Pedro fez.",
        "b": "Porque o protagonista nunca aparece dentro da história.",
        "c": "Porque em toda história quem conta é sempre o vilão.",
        "d": "Porque o narrador em 3ª pessoa é o próprio leitor.",
        "e": "Porque Pedro não realizou nenhuma ação na frase.",
        "res": "Alternativa (A). O narrador só é igual ao protagonista quando a história é narrada em 1ª pessoa pelo próprio herói; em 3ª pessoa, são figuras diferentes."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Leia: 'No Brasil Colonial, no século XVIII, um jovem tropeiro viajava pelas estradas de Minas Gerais'. Que tipo de informação de TEMPO a expressão 'No Brasil Colonial, no século XVIII' fornece?",
        "a": "Apenas a hora exata do relógio de pulso.",
        "b": "O tempo histórico (a época do passado em que a história está ambientada).",
        "c": "O tempo psicológico de um sonho futuro.",
        "d": "A previsão do tempo meteorológico para amanhã.",
        "e": "Nenhuma informação sobre quando a história acontece.",
        "res": "Alternativa (B). Situar a narrativa em um século ou período da História ajuda o leitor a imaginar as roupas, os costumes e o cenário daquela época."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Qual das frases abaixo utiliza o recurso literário da PERSONIFICAÇÃO?",
        "a": "O menino abriu o caderno e resolveu a conta de dividir.",
        "b": "A chuva caiu forte durante duas horas na fazenda.",
        "c": "O velho relógio da parede bocejou cansado e reclamou da preguiça das horas.",
        "d": "A biblioteca da escola possui quatrocentos livros de contos.",
        "e": "Marina correu rápido como uma flecha no pátio.",
        "res": "Alternativa (C). Relógios são objetos e não bocejam, não sentem cansaço nem reclamam; dar essas ações humanas ao relógio é personificação."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Um estudante leu uma crônica de Rubem Braga sobre um passarinho que pousou na janela do apartamento e reclamou: 'Nesse texto não apareceu nenhum super-herói nem nave espacial!'. O que ele precisa compreender sobre a crônica?",
        "a": "Que o autor esqueceu de colocar a nave espacial no final.",
        "b": "Que crônicas são textos científicos de astronomia.",
        "c": "Que só vale a pena ler histórias com explosões e monstros.",
        "d": "Que a beleza da crônica está justamente em olhar com poesia, humor e sensibilidade para as pequenas cenas simples da vida cotidiana.",
        "e": "Que passarinhos não podem aparecer em textos literários.",
        "res": "Alternativa (D). A crônica não busca grandes feitos épicos; sua arte é transformar um instante comum do dia a dia em reflexão emocionante ou divertida."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Nos contos de enigma, o que é uma 'pista falsa' colocada de propósito pelo escritor no meio da história?",
        "a": "Um erro de impressão da gráfica do livro.",
        "b": "A resposta certa revelada já na primeira linha.",
        "c": "Uma página rasgada que falta no capítulo.",
        "d": "A assinatura do autor na capa.",
        "e": "Um detalhe suspeito que faz o leitor desconfiar do personagem errado, aumentando o suspense antes da revelação verdadeira.",
        "res": "Alternativa (E). Para tornar o mistério mais desafiador, o autor coloca suspeitos inocentes e pistas que despistam o leitor apressado."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Ordene os fatos no enredo (Situação Inicial -> Conflito -> Clímax -> Desfecho):\nI. O cão volta feliz.\nII. Lucas passeava com o cão.\nIII. Lucas acha o cão preso no arbusto.\nIV. O cão solta-se e some.",
        "a": "II (Situação Inicial) -> IV (Conflito) -> III (Clímax) -> I (Desfecho).",
        "b": "I -> II -> III -> IV.",
        "c": "IV -> III -> II -> I.",
        "d": "III -> I -> IV -> II.",
        "e": "II -> I -> IV -> III.",
        "res": "Alternativa (A). O passeio tranquilo é a Situação Inicial (II); o sumiço é o Conflito (IV); o momento de achar o cão é o Clímax (III); e a volta feliz é o Desfecho (I)."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Por que os Contos Populares costumam ter várias versões parecidas espalhadas por diferentes regiões do Brasil (Sul, Nordeste, interior de Minas, Amazônia)?",
        "a": "Porque foram copiados ontem da mesma página da internet.",
        "b": "Porque nasceram da tradição oral (contados de boca em boca pelos avós e viajantes), ganhando o sotaque e os costumes de cada região.",
        "c": "Porque existe uma lei que obriga todos a mudarem o final.",
        "d": "Porque ninguém gosta de ouvir histórias contadas em voz alta.",
        "e": "Porque são textos escritos apenas em latim antigo.",
        "res": "Alternativa (B). Como o conto popular viaja pela memória e pela voz do povo (“quem conta um conto aumenta um ponto”), ele se adapta à cultura de cada lugar."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Em algumas fábulas modernas, o autor não escreve a frase da 'Moral da história' separada no final. Como o leitor descobre o ensinamento nesses casos?",
        "a": "Não há como descobrir, pois sem a frase final o texto perde o sentido.",
        "b": "Olhando apenas o número da página no sumário.",
        "c": "Pela inferência: observando as atitudes das personagens e as consequências que elas sofreram no desfecho da história.",
        "d": "Procurando a palavra moral no dicionário.",
        "e": "Perguntando para o animal de estimação de casa.",
        "res": "Alternativa (C). A moral pode ser explícita (escrita numa linha final) ou implícita (deduzida pelo leitor ao refletir sobre o que aconteceu com os personagens)."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Qual a semelhança estrutural entre um conto escrito em um livro e um filme de animação que assistimos no cinema?",
        "a": "Nenhum dos dois possui personagens nem cenário.",
        "b": "O filme não tem história e o conto não tem palavras.",
        "c": "Ambos são feitos apenas para ensinar contas de matemática.",
        "d": "O roteiro do filme usa a mesma arquitetura do conto: apresenta personagens em um espaço/tempo, cria um conflito, chega ao clímax e fecha no desfecho.",
        "e": "Nos filmes nunca existe antagonista nem problema para resolver.",
        "res": "Alternativa (D). A estrutura clássica da narrativa literária (PENTE e as 4 fases do enredo) é a base dos roteiros de cinema, teatro e séries."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Por que o crítico brasileiro Antonio Candido dizia que a literatura é um 'direito humano' que todas as pessoas e crianças precisam ter?",
        "a": "Porque todo mundo é obrigado a trabalhar vendendo livros.",
        "b": "Porque a literatura serve apenas para decorar regras difíceis.",
        "c": "Porque quem lê histórias nunca mais precisa comer nem dormir.",
        "d": "Porque apenas livros de leis são considerados literatura.",
        "e": "Porque sonhar, imaginar histórias e sentir a beleza da palavra poética e narrativa é uma necessidade profunda da mente e do coração humano.",
        "res": "Alternativa (E). Assim como precisamos de alimento, moradia e saúde para o corpo, precisamos de arte, imaginação e histórias para alimentar a nossa humanidade."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Leia o miniconto: 'Sofia treinou piano o ano inteiro na sala de casa (1). No dia do recital, a partitura sumiu minutos antes de ela entrar no palco (2). Respirando fundo, Sofia fechou os olhos e tocou a música inteira de cor no momento decisivo (3). A plateia aplaudiu de pé e ela sorriu aliviada (4)'. Classifique as 4 fases:",
        "a": "(1) Situação Inicial; (2) Conflito Gerador; (3) Clímax; (4) Desfecho.",
        "b": "(1) Desfecho; (2) Clímax; (3) Situação Inicial; (4) Conflito.",
        "c": "(1) Conflito; (2) Situação Inicial; (3) Desfecho; (4) Clímax.",
        "d": "Todas as quatro frases são apenas a Situação Inicial.",
        "e": "O texto não possui conflito nem clímax.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A preparação rotineira (1) é a Situação Inicial; o sumiço da partitura (2) rompe a paz e instala o Conflito.\n\n- **Etapa 2:** Tocar de cor sob tensão máxima no palco (3) é o Clímax; os aplausos e o alívio final (4) formam o Desfecho."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Classifique os 4 textos: 1. Raposa engana o corvo para pegar o queijo. / 2. Inspetora analisa pegadas para achar colar sumido. / 3. Autor conta com humor que perdeu o ônibus. / 4. Malasartes engana fazendeiro avarento.",
        "a": "1: Crônica | 2: Fábula | 3: Conto Popular | 4: Conto de Enigma.",
        "b": "1: Fábula | 2: Conto de Enigma | 3: Crônica | 4: Conto Popular.",
        "c": "1: Notícia | 2: Reportagem | 3: Carta | 4: Verbete.",
        "d": "1: Conto Popular | 2: Crônica | 3: Fábula | 4: Conto de Enigma.",
        "e": "Todos os quatro textos são fábulas de Esopo.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Animais personificados em conflito moral (1) caracterizam a Fábula; investigação de crime por pistas (2) caracteriza o Conto de Enigma.\n\n- **Etapa 2:** O olhar bem-humorado sobre um contratempo urbano (3) é a Crônica; e a astúcia folclórica de Malasartes (4) é o Conto Popular."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "No conto 'O Mistério do Relógio de Ouro', a inspetora Clara junta três pistas: a janela estava trancada por dentro, o gato arisco dormia calmo e havia pó de giz de jardinagem no tapete. Como ela chega à conclusão no clímax?",
        "a": "Adivinhando na sorte depois de jogar uma moeda para o alto.",
        "b": "Acusando o gato persa de ter engolido o relógio de bolso.",
        "c": "Cruzando as pistas: não veio ninguém de fora (janela trancada), o gato conhecia a pessoa e o pó de giz ligava o furto ao jardineiro.",
        "d": "Pedindo para o professor comprar outro relógio na loja.",
        "e": "Concluindo que o relógio nunca existiu na biblioteca.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Cada pista isolada elimina uma hipótese (a tranca descarta invasor externo; o gato manso confirma alguém da casa).\n\n- **Etapa 2:** A pista material específica (pó de giz usado nas videiras) fecha o cerco lógico sobre o culpado, solucionando o enigma sem mágica."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Analise o trecho: 'O relógio da estação marcou cinco horas da tarde (1). Enquanto esperava o trem naqueles dez minutos, Dona Helena fechou os olhos e reviveu os trinta anos felizes que morou naquela vila (2)'. Como o tempo funciona em (1) e (2)?",
        "a": "Em (1) e em (2) existe apenas o tempo psicológico dos sonhos.",
        "b": "Em (1) o relógio está quebrado e em (2) o trem já partiu.",
        "c": "O texto diz que Dona Helena ficou trinta anos parada na plataforma da estação.",
        "d": "Em (1) temos o tempo cronológico (5h da tarde); em (2) temos o tempo psicológico (a memória revivendo 30 anos em poucos minutos).",
        "e": "Não há nenhuma marca de tempo no trecho lido.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** As marcações 'cinco horas da tarde' e 'dez minutos' medem o tempo externo do relógio (tempo cronológico).\n\n- **Etapa 2:** A viagem da memória pelos 'trinta anos felizes' dentro da mente da personagem representa o tempo interno (tempo psicológico)."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Na fábula 'A Cigarra e a Formiga', a Cigarra passa o verão cantando e a Formiga trabalha guardando grãos. Por que um debate na sala de aula pode enxergar valor tanto na Formiga quanto na Cigarra?",
        "a": "Porque nenhuma das duas fez nada durante o verão inteiro.",
        "b": "Porque a fábula proíbe que os leitores pensem sobre o texto.",
        "c": "Porque formigas reais gostam de tocar violão no inverno.",
        "d": "Porque o texto é uma lei que obriga todo mundo a ser formiga.",
        "e": "Porque a Formiga ensina a importância do trabalho e do planejamento, enquanto a Cigarra lembra o valor da música, da arte e da alegria para a vida.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Na leitura tradicional da fábula, valoriza-se o esforço previdente da Formiga para enfrentar tempos difíceis.\n\n- **Etapa 2:** Na reflexão literária ampla, reconhece-se que a arte e a beleza (representadas pelo canto da Cigarra) também são essenciais à comunidade humana."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Leia: 'As árvores secas estendiam seus dedos retorcidos na estrada escura (1), e a lua era uma moeda de prata fria vigiando os viajantes (2)'. Quais recursos poéticos foram usados pelo narrador?",
        "a": "Em (1) personificação e metáfora (galhos como dedos que se estendem); em (2) metáfora ('a lua era uma moeda de prata') e personificação ('vigiando').",
        "b": "Apenas termos técnicos de biologia vegetal e astronomia.",
        "c": "Uma lista de compras com moedas de prata e sementes.",
        "d": "Linguagem de notícia policial sem nenhuma figura de linguagem.",
        "e": "Comparação com a palavra 'como' nas duas frases.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Chamar galhos de 'dedos' e dizer que a lua 'era uma moeda de prata' são metáforas visuais.\n\n- **Etapa 2:** Atribuir a ação humana de estender dedos e de 'vigiar' os viajantes às árvores e à lua constitui personificação."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Identifique os 5 elementos da narrativa (PENTE) neste resumo: 'Em 1920, numa fazenda do interior paulista, o pequeno Tiago enfrentou uma seca terrível para salvar seu cavalo Dourado, conforme nos conta seu avô'.",
        "a": "Personagem: 1920 | Espaço: Tiago | Tempo: fazenda | Conflito: avô | Narrador: seca.",
        "b": "Personagens: Tiago e o cavalo | Espaço: fazenda paulista | Tempo: 1920 | Enredo: luta para salvar o cavalo | Narrador: o avô.",
        "c": "O resumo não apresenta onde nem quando a história aconteceu.",
        "d": "O protagonista da história é o estado de São Paulo.",
        "e": "Trata-se de um texto sem narrador e sem enredo.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Localizamos o Tempo ('Em 1920'), o Espaço ('numa fazenda do interior paulista') e as Personagens ('Tiago' e 'seu cavalo Dourado').\n\n- **Etapa 2:** Identificamos o Enredo/Conflito ('enfrentou uma seca terrível para salvar seu cavalo') e o Narrador ('conforme nos conta seu avô')."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Por que uma crônica publicada no jornal de domingo e uma notícia publicada na página ao lado pertencem a campos de atuação diferentes, apesar de estarem no mesmo jornal?",
        "a": "Porque a crônica é escrita por robôs e a notícia é escrita por poetas.",
        "b": "Porque a notícia é literária e a crônica é uma tabela estatística.",
        "c": "Porque a notícia é do campo jornalístico (relato objetivo de fatos) e a crônica é do campo artístico-literário (olhar poético sobre o cotidiano).",
        "d": "Porque é proibido publicar crônicas em jornais impressos.",
        "e": "Não há diferença; toda crônica é uma notícia com lead e linha-fina.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Embora circule historicamente em jornais e revistas, a crônica tem finalidade estética e literária (liberdade de estilo, humor e emoção).\n\n- **Etapa 2:** Já a notícia tem compromisso estrito com a informação factual objetiva do campo jornalístico."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Em um conto popular indígena sobre 'Como surgiu a noite', os personagens abrem um caroço de tucumã proibido e a escuridão espalha-se pela floresta, fazendo os animais da mata se transformarem nos bichos noturnos. Qual é o valor cultural desse texto?",
        "a": "Nenhum, pois só textos escritos em laboratórios têm valor.",
        "b": "Servir como notícia policial sobre o roubo de uma fruta.",
        "c": "Ensinar a receita de suco de tucumã na cozinha.",
        "d": "Preservar a memória, a imaginação poética e a visão de mundo dos povos originários que formam a cultura brasileira.",
        "e": "Proibir as crianças de saírem de casa à noite.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Os mitos e contos tradicionais guardam a sabedoria ancestral e a explicação poética da natureza de um povo.\n\n- **Etapa 2:** Ler e valorizar as narrativas indígenas e africanas conecta o estudante às raízes históricas da identidade brasileira."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Compare dois finais para um conto de mistério: Final 1: O detetive descobre o ladrão juntando as três pistas que apareceram nas páginas anteriores. / Final 2: No último segundo, aparece um mago que nunca tinha sido citado no livro e resolve tudo com um estalar de dedos. Qual final respeita melhor o gênero 'Conto de Enigma'?",
        "a": "O Final 2, porque em contos de detetive as pistas não servem para nada.",
        "b": "Nenhum dos dois, pois contos de enigma não têm desfecho.",
        "c": "O Final 2, porque o leitor gosta de ser enganado sem lógica.",
        "d": "Tanto faz, pois pistas lógicas são proibidas em histórias de mistério.",
        "e": "O Final 1, pois a regra do conto de enigma é resolver o mistério pelo raciocínio lógico a partir das pistas dadas no texto.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O conto de enigma estabelece um jogo intelectual honesto entre o autor e o leitor-detetive.\n\n- **Etapa 2:** Por isso, a solução revelada no clímax deve decorrer logicamente dos indícios espalhados na trama (Final 1), e não de um milagre repentino sem ligação com as pistas."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Leia o trecho de uma crônica: 'Entrei no elevador apressado, apertei o botão do oitavo andar e só então reparei que estava calçando um pé de tênis azul e outro de sapato preto. O vizinho olhou para baixo, sorriu discretamente e disse que eu estava lançando moda'. Que traços confirmam que esse texto é uma CRÔNICA?",
        "a": "Retrata um pequeno imprevisto comum da rotina urbana (trocar os sapatos no elevador) com olhar leve, bem-humorado e próximo da conversa cotidiana.",
        "b": "Apresenta animais falantes na floresta e uma lição de moral severa.",
        "c": "Explica com fórmulas químicas como a borracha do tênis é fabricada.",
        "d": "Relata uma batalha medieval entre reis e dragões voadores.",
        "e": "Cobra da prefeitura o conserto do elevador citando artigos do ECA.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O tema escolhido é um episódio miúdo e reconhecível da vida diária nas cidades (a pressa matinal e o sapato trocado).\n\n- **Etapa 2:** O tom coloquial, afetuoso e bem-humorado transforma o pequeno tropeço em cena literária divertida, marca registrada da crônica."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Como a mudança do ESPAÇO acompanha a mudança emocional do protagonista neste resumo: 'Enquanto estava perdido, Rafael caminhava sob uma mata fechada, escura e cheia de espinhos (1); quando finalmente avistou a casa dos avós, abriu-se uma clareira iluminada pelo sol da manhã e perfumada por laranjeiras (2)'?",
        "a": "O espaço não tem nenhuma relação com o que Rafael sentia.",
        "b": "Em (1) a mata escura e espinhosa reflete o medo de estar perdido; em (2) a clareira ensolarada reflete o alívio e a alegria do reencontro.",
        "c": "Em (1) Rafael estava feliz e em (2) ele ficou com muito medo.",
        "d": "O texto é um relatório agrícola sobre o plantio de laranjas.",
        "e": "As árvores de espinhos eram os personagens protagonistas.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Na construção literária, o espaço físico espelha o estado interior da personagem.\n\n- **Etapa 2:** A passagem da 'mata escura de espinhos' para a 'clareira ensolarada' acompanha a passagem do conflito angustiante para a paz do desfecho."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Na fábula 'A Raposa e a Cegonha', a Raposa convida a Cegonha para jantar e serve a sopa num prato raso (que o bico longo da ave não alcança). Depois, a Cegonha retribui o convite servindo o jantar num jarro comprido e estreito (onde o focinho da Raposa não entra). Qual é a moral construída por esse enredo?",
        "a": "Raposas e cegonhas devem comer apenas frutas nas árvores.",
        "b": "Pratos rasos são mais caros que jarros de vidro compridos.",
        "c": "Quem prega uma peça ou trata o outro com maldade não pode reclamar quando recebe de volta o mesmo tratamento.",
        "d": "As aves não gostam de tomar sopa no jantar.",
        "e": "Devemos sempre enganar os convidados que visitam nossa casa.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Analisamos a ação inicial (a armadilha egoísta da Raposa com o prato raso) e a reação proporcional da Cegonha (o jarro estreito).\n\n- **Etapa 2:** Deduzimos a lição ética de reciprocidade e respeito ao próximo."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Um aluno está planejando escrever um conto de aventura e anotou: 'Protagonista: Marina (10 anos) | Espaço: Ilha da Neblina | Tempo: férias de julho'. O que falta ele planejar antes de começar a escrever para que o texto tenha um ENREDO completo?",
        "a": "Falta apenas escolher a cor da caneta que vai usar.",
        "b": "Não falta nada, pois personagem, espaço e tempo já formam o enredo inteiro.",
        "c": "Falta colocar uma tabela de preços e um gráfico de barras.",
        "d": "Falta definir o Conflito Gerador (o desafio na ilha), o Clímax (o momento mais difícil) e o Desfecho (como ela resolverá a aventura).",
        "e": "Falta apagar o nome de Marina e escrever uma carta ao prefeito.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O aluno já definiu quem (Personagem), onde (Espaço) e quando (Tempo).\n\n- **Etapa 2:** Para que haja história (Enredo), é indispensável planejar a sequência de ações movida pelo Conflito, atingindo o Clímax e chegando ao Desfecho."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Compare o uso das palavras em dois textos sobre a chuva: Texto A (Científico): 'A precipitação ocorre quando as gotículas de água nas nuvens ficam pesadas e caem pela gravidade'. / Texto B (Literário): 'A chuva dançava alegre nos telhados, lavando a tristeza da tarde cinzenta'. Qual é a diferença na linguagem?",
        "a": "O Texto A usa personificação e o Texto B usa termos técnicos.",
        "b": "O Texto B está errado porque a chuva não tem pés para dançar.",
        "c": "Ambos usam apenas sentido próprio de dicionário.",
        "d": "O Texto A é um poema e o Texto B é um verbete de enciclopédia.",
        "e": "O Texto A usa sentido próprio para explicar o fenômeno físico; o Texto B usa sentido figurado e personificação ('dançava alegre') para criar poesia.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** No campo científico (Texto A), a linguagem busca exatidão e clareza informativa.\n\n- **Etapa 2:** No campo artístico-literário (Texto B), a palavra ganha liberdade poética e múltiplos sentidos para despertar emoções e imagens no leitor."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Em um conto popular, um viajante pobre aposta com um rei orgulhoso que consegue fazer o rei dizer a palavra 'Mentira!'. Contando casos cada vez mais absurdos, o viajante faz o rei gritar 'Mentira!' sem perceber e ganha o saco de moedas. Quem é o protagonista e quem é o antagonista?",
        "a": "O viajante pobre e esperto é o protagonista; o rei orgulhoso que o desafia é o antagonista.",
        "b": "O saco de moedas é o protagonista e a estrada é o antagonista.",
        "c": "O rei é o narrador e o viajante não participa da história.",
        "d": "Não há conflito nessa história porque ninguém brigou com espadas.",
        "e": "Ambos são personagens secundários sem importância.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O viajante conduz a ação central usando sua astúcia para vencer o desafio (protagonista).\n\n- **Etapa 2:** O rei representa o poder e o obstáculo a ser superado no duelo de inteligência (antagonista)."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Leia: 'Quando Lucas abriu o baú empoeirado no sótão, encontrou o diário que seu bisavô havia escrito em 1910 durante uma viagem de navio'. Quantos planos de tempo se cruzam nesse momento da narrativa?",
        "a": "Nenhum, pois sótãos ficam fora do tempo.",
        "b": "Dois tempos: o presente da narrativa (em que Lucas abre o baú) e o passado de 1910 (registrado nas páginas do diário do bisavô).",
        "c": "Apenas o futuro do ano 3000.",
        "d": "Somente cinco segundos do relógio sem nenhuma lembrança do passado.",
        "e": "O texto fala apenas do espaço e não menciona datas nem épocas.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A ação de Lucas abrir o baú ocorre no presente da história principal.\n\n- **Etapa 2:** A leitura do diário abre uma janela para um segundo tempo histórico (o ano de 1910 vivido pelo bisavô), enriquecendo o enredo."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Por que quando lemos um conto ou romance sobre uma criança que vive em outro país ou época distante conseguimos chorar com as dores dela e torcer por suas vitórias?",
        "a": "Porque achamos que a história aconteceu no nosso próprio quarto.",
        "b": "Porque somos obrigados a decorar o texto para a chamada oral.",
        "c": "Porque a narrativa desperta a empatia, permitindo nos colocarmos no lugar do outro e sentirmos o mundo pelos olhos da personagem.",
        "d": "Porque livros de ficção só falam de pessoas que a gente conhece na rua.",
        "e": "Porque na leitura não usamos o pensamento nem os sentimentos.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** A literatura constrói personagens com medos, sonhos e afetos profundos.\n\n- **Etapa 2:** Ao mergulhar no enredo, o leitor exercita a empatia, compreendendo vivências diferentes da sua e tornando-se mais humano e solidário."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Qual das frases abaixo constrói o melhor CONFLITO GERADOR para iniciar a ação de um conto de mistério na escola?",
        "a": "A escola tinha dez salas de aula pintadas de branco e um pátio grande.",
        "b": "Todos os alunos assistiram à aula de matemática, lancharam e foram para casa em paz.",
        "c": "O sol brilhava forte na manhã de terça-feira no bairro.",
        "d": "Na manhã da grande final do torneio de ciências, a chave do laboratório e o caderno de projetos sumiram misteriosamente da mesa trancada.",
        "e": "E assim todos comemoraram a vitória com muita alegria.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** As opções A, B e C descrevem apenas cenários ou rotinas calmas (Situação Inicial), e a opção E é um Desfecho.\n\n- **Etapa 2:** A opção D introduz um acontecimento inesperado e intrigante (o sumiço na sala trancada no dia da final), disparando a investigação."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Qual alternativa sintetiza com exatidão os elementos da narrativa e os quatro gêneros literários estudados neste capítulo?",
        "a": "Os 5 elementos são Manchete, Lead, Corpo, Foto e Legenda, usados em notícias e fábulas.",
        "b": "Fábula tem detetives; Conto de enigma tem animais com moral; Crônica é lei; Conto popular é gráfico.",
        "c": "No enredo, o Desfecho vem antes da Situação Inicial e o Clímax não tem emoção.",
        "d": "Personificação é quando contamos os números em ordem crescente no dicionário.",
        "e": "A narrativa une Personagem, Enredo (com Conflito e Clímax), Narrador, Tempo e Espaço em contos populares, de enigma, crônicas e fábulas.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Os cinco pilares (PENTE) e as quatro fases do enredo sustentam a construção de qualquer história ficcional.\n\n- **Etapa 2:** Cada subgênero (conto popular, conto de enigma, crônica e fábula) aplica essa estrutura com seu estilo e propósito artístico próprio."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 14)...")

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
lines.append("- CASCUDO, Luís da Câmara. Contos Tradicionais do Brasil. São Paulo: Global, 2014.")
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
    print("[SUCESSO ABSOLUTO] Capítulo 14 homologado com Exit Code 0!")

# -*- coding: utf-8 -*-
import os
import subprocess
import sys

TEMP_DRAFT = "temp_draft_c18.md"
TARGET_PATH = "content/fundamental-1/5-ano/lingua-portuguesa/cap-18-producao-texto-planejamento-revisao/ebooks/ef15lp05-ef15lp06-producao-texto-exercicios.md"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Produção de textos (escrita compartilhada e autônoma)"
objeto_de_conhecimento: "Oficina de Produção de Texto: Planejamento, Textualização, Paragrafação, Revisão e Edição"
habilidades: "EF15LP05, EF15LP06, EF15LP07, EF35LP07, EF35LP08, EF35LP09"
ebook_fonte: "ef15lp05-ef15lp06-producao-texto.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Oficina de Produção de Texto: Planejamento, Textualização, Paragrafação e Revisão
"""

QUESTIONS = [
    # ================= NÍVEL BÁSICO (q01 - q20) =================
    {
        "num": 1, "nivel": "basico", "correta": "a",
        "enunciado": "Quais são as quatro grandes etapas que organizam a produção de um bom texto na escola?",
        "opcoes": {
            "a": "Planejamento, textualização (rascunho), revisão e edição (publicação).",
            "b": "Compra do caderno, pintura da capa, colagem e sorteio.",
            "c": "Leitura de bula, conta de somar, corrida no pátio e recreio.",
            "d": "Cópia sem ler, apagamento total, dobra da folha e arquivo.",
            "e": "Apenas escrever na última linha sem pensar no assunto."
        },
        "explicacao": "Escrever bem é um processo construído passo a passo: planejar as ideias, escrever o rascunho, revisar com atenção e editar a versão final.",
        "tag": "quatro-etapas-producao-textual"
    },
    {
        "num": 2, "nivel": "basico", "correta": "b",
        "enunciado": "O que o estudante faz na etapa de PLANEJAMENTO, antes mesmo de começar a escrever as frases do texto?",
        "opcoes": {
            "a": "Passa o texto a limpo com caneta colorida sem saber sobre o que vai falar.",
            "b": "Define o tema, quem vai ler o texto, qual é o objetivo, qual gênero vai usar e anota um roteiro de ideias.",
            "c": "Entrega a folha em branco para a professora corrigir.",
            "d": "Procura apenas erros de acentuação em um texto que ainda não existe.",
            "e": "Recorta figuras de supermercado para colar no dicionário."
        },
        "explicacao": "Planejar é preparar o caminho do texto, decidindo assunto, gênero, leitor, finalidade e a ordem das ideias principais.",
        "tag": "etapa-planejamento-textual"
    },
    {
        "num": 3, "nivel": "basico", "correta": "c",
        "enunciado": "Como se chama a etapa em que transformamos o nosso roteiro de ideias no primeiro rascunho escrito em frases e parágrafos?",
        "opcoes": {
            "a": "Encadernação gráfica.",
            "b": "Leitura silenciosa.",
            "c": "Textualização.",
            "d": "Ordem alfabética.",
            "e": "Sonoplastia."
        },
        "explicacao": "A textualização é o momento de redigir o rascunho do texto, articulando as ideias planejadas em períodos e parágrafos.",
        "tag": "etapa-textualizacao-rascunho"
    },
    {
        "num": 4, "nivel": "basico", "correta": "d",
        "enunciado": "Qual sinal visual na folha do caderno mostra onde começa um novo parágrafo em um texto escrito à mão?",
        "opcoes": {
            "a": "Um desenho de estrela vermelha no meio da página.",
            "b": "Uma palavra inteira escrita de cabeça para baixo.",
            "c": "O uso obrigatório de ponto de interrogação na primeira letra.",
            "d": "O recuo na margem esquerda (aquele espaço em branco antes da primeira palavra com letra maiúscula).",
            "e": "Uma linha cortada com tesoura escolar."
        },
        "explicacao": "Na escrita no caderno, iniciamos cada novo parágrafo deixando um pequeno espaço (recuo) a partir da margem esquerda.",
        "tag": "recuo-de-paragrafo-na-margem"
    },
    {
        "num": 5, "nivel": "basico", "correta": "e",
        "enunciado": "O que é um parágrafo dentro da organização de um texto em prosa?",
        "opcoes": {
            "a": "Uma linha solta de um poema rimado.",
            "b": "A capa dura que protege as folhas de um livro.",
            "c": "Uma lista de compras escrita sem verbos.",
            "d": "O nome do autor colocado no rodapé da página.",
            "e": "Um bloco de uma ou mais frases que desenvolvem juntas uma ideia central dentro do texto."
        },
        "explicacao": "Cada parágrafo funciona como um degrau do texto, reunindo frases ligadas a um mesmo subtema ou momento da história.",
        "tag": "conceito-de-paragrafo"
    },
    {
        "num": 6, "nivel": "basico", "correta": "a",
        "enunciado": "Em quantas grandes partes costumamos organizar a estrutura geral de um texto (como uma redação ou narrativa)?",
        "opcoes": {
            "a": "Três partes: introdução (início), desenvolvimento (meio) e conclusão ou desfecho (fim).",
            "b": "Apenas uma parte: somente o título sem nenhuma frase abaixo.",
            "c": "Duas partes: índice de páginas e lista de preços.",
            "d": "Cinco partes iguais chamadas de manchetes policiais.",
            "e": "Dez partes escritas apenas com números romanos."
        },
        "explicacao": "A arquitetura clássica do texto divide-se em introdução (apresentação), desenvolvimento (detalhamento/conflito) e conclusão (fechamento).",
        "tag": "estrutura-introducao-desenvolvimento-conclusao"
    },
    {
        "num": 7, "nivel": "basico", "correta": "b",
        "enunciado": "Para que serve a etapa de REVISÃO depois que terminamos de escrever o primeiro rascunho?",
        "opcoes": {
            "a": "Para rasgar o caderno e desistir de contar a história.",
            "b": "Para reler o texto com atenção, melhorar a clareza das frases, cortar repetições e corrigir ortografia e pontuação.",
            "c": "Para trocar todas as palavras por desenhos sem letras.",
            "d": "Para apagar o título e os pontos finais de todas as frases.",
            "e": "Para esconder o texto dentro da mochila sem ninguém ler."
        },
        "explicacao": "Revisar é aperfeiçoar o rascunho: avaliamos se o leitor vai entender bem as ideias e ajustamos vocabulário, pontuação e grafia.",
        "tag": "finalidade-da-etapa-de-revisao"
    },
    {
        "num": 8, "nivel": "basico", "correta": "c",
        "enunciado": "Na frase 'Bernardo pegou a bola. Bernardo chutou a bola. Bernardo fez um gol', qual problema aparece e precisa ser corrigido na revisão?",
        "opcoes": {
            "a": "Falta de letras maiúsculas no começo dos nomes.",
            "b": "Uso de palavras em língua estrangeira.",
            "c": "Repetição excessiva do nome 'Bernardo' e da palavra 'bola' muito perto uma da outra.",
            "d": "Excesso de pontos de exclamação e de travessões.",
            "e": "Tamanho exagerado das frases, que ocupam dez linhas."
        },
        "explicacao": "Repetir o mesmo nome várias vezes seguidas deixa a leitura cansativa e truncada.",
        "tag": "problema-repeticao-excessiva-de-nomes"
    },
    {
        "num": 9, "nivel": "basico", "correta": "d",
        "enunciado": "Qual palavra podemos usar na segunda frase de 'Mariana abriu o caderno. _____ começou a desenhar' para não repetir o nome 'Mariana'?",
        "opcoes": {
            "a": "Eles.",
            "b": "Nós.",
            "c": "Onde.",
            "d": "Ela.",
            "e": "Quem."
        },
        "explicacao": "O pronome pessoal 'Ela' retoma 'Mariana' com perfeição, evitando a repetição desnecessária do nome próprio.",
        "tag": "retomada-por-pronome-pessoal"
    },
    {
        "num": 10, "nivel": "basico", "correta": "e",
        "enunciado": "Quando falamos com amigos no recreio, costumamos repetir 'aí... daí... então...'. Na hora de escrever um texto, o que devemos fazer com esse excesso?",
        "opcoes": {
            "a": "Colocar a palavra 'daí' no começo de todas as linhas do texto.",
            "b": "Escrever apenas a palavra 'aí' cinquenta vezes.",
            "c": "Deixar exatamente igual, pois não existem outras palavras na língua.",
            "d": "Substituir todas as palavras por números de telefone.",
            "e": "Trocar o excesso de 'aí' e 'daí' por pontuação adequada ou por conectivos variados como 'depois', 'em seguida', 'por isso' e 'mas'."
        },
        "explicacao": "Marcadores da conversa falada ('aí', 'daí') devem ser substituídos na escrita por conectivos mais precisos e variados.",
        "tag": "substituicao-de-marcadores-orais-ai-dai"
    },
    {
        "num": 11, "nivel": "basico", "correta": "a",
        "enunciado": "Em um conto ou história com diálogo direto, o que devemos fazer na página toda vez que uma personagem começa a falar?",
        "opcoes": {
            "a": "Mudar para uma nova linha, fazer o recuo de parágrafo e iniciar a fala com travessão (—).",
            "b": "Continuar na mesma linha sem nenhum sinal de pontuação.",
            "c": "Escrever a fala inteira dentro de uma tabela de matemática.",
            "d": "Apagar o nome das personagens e colocar apenas pontos finais.",
            "e": "Colocar a fala no rodapé da folha com letra minúscula."
        },
        "explicacao": "No discurso direto, cada fala de personagem ganha um novo parágrafo próprio iniciado por travessão.",
        "tag": "paragrafacao-no-dialogo-direto"
    },
    {
        "num": 12, "nivel": "basico", "correta": "b",
        "enunciado": "O que significa cuidar da 'EDIÇÃO' final do texto antes de publicá-lo no mural da escola ou no livro da turma?",
        "opcoes": {
            "a": "Inventar o tema do texto pela primeira vez.",
            "b": "Passar o texto a limpo com capricho visual, destacando o título, alinhando as margens e organizando ilustrações se houver.",
            "c": "Riscar todas as frases com caneta preta para ninguém conseguir ler.",
            "d": "Misturar as folhas fora de ordem para criar um quebra-cabeça.",
            "e": "Cortar todas as vogais das palavras do último parágrafo."
        },
        "explicacao": "A edição prepara o suporte visual e gráfico do texto revisado para que ele chegue limpo, atraente e legível ao leitor.",
        "tag": "etapa-edicao-e-publicacao"
    },
    {
        "num": 13, "nivel": "basico", "correta": "c",
        "enunciado": "Por que todo texto precisa de um TÍTULO bem pensado?",
        "opcoes": {
            "a": "Para ocupar a folha inteira e não precisar escrever os parágrafos.",
            "b": "Para esconder do leitor qual é o assunto do texto.",
            "c": "Para anunciar o tema principal e despertar o interesse do leitor logo no início da página.",
            "d": "Para substituir a assinatura do autor e a data.",
            "e": "Para repetir a última palavra da conclusão dez vezes."
        },
        "explicacao": "O título é a porta de entrada do texto: ele antecipa a ideia central e convida o leitor para a leitura.",
        "tag": "funcao-do-titulo-no-texto"
    },
    {
        "num": 14, "nivel": "basico", "correta": "d",
        "enunciado": "Na frase 'O cachorro pulou a cerca. O animalzinho só queria brincar no jardim', a expressão 'O animalzinho' foi usada para:",
        "opcoes": {
            "a": "Mudar de assunto e falar sobre um pássaro na árvore.",
            "b": "Mostrar que havia dois animais diferentes brigando.",
            "c": "Apagar a primeira frase do parágrafo.",
            "d": "Retomar 'O cachorro' usando uma palavra de sentido próximo, evitando repetir a mesma palavra.",
            "e": "Transformar a história em uma receita de culinária."
        },
        "explicacao": "Usar um termo equivalente ou mais amplo ('o animalzinho', 'o cão') mantém a referência ao mesmo ser com elegância.",
        "tag": "retomada-por-sinonimo-ou-termo-equivalente"
    },
    {
        "num": 15, "nivel": "basico", "correta": "e",
        "enunciado": "Qual pergunta faz parte da decisão sobre o DESTINATÁRIO (leitor) durante o planejamento do texto?",
        "opcoes": {
            "a": "Quantos centímetros tem a borracha do meu estojo?",
            "b": "Qual é a cor da mochila do meu vizinho?",
            "c": "Quantas cadeiras existem no refeitório da escola?",
            "d": "A que horas passa o caminhão de coleta na rua?",
            "e": "Quem vai ler o meu texto (meus colegas de 5º ano, crianças menores, os pais ou o prefeito)?"
        },
        "explicacao": "Saber para quem escrevemos (o destinatário) define se usaremos linguagem mais simples, mais formal ou mais explicativa.",
        "tag": "planejamento-escolha-do-destinatario"
    },
    {
        "num": 16, "nivel": "basico", "correta": "a",
        "enunciado": "O que acontece quando alguém escreve um texto longo de trinta linhas em um único bloco gigante, sem dividir em parágrafos?",
        "opcoes": {
            "a": "A leitura fica cansativa e confusa, pois todas as ideias (início, meio e fim) ficam misturadas sem pausa visual.",
            "b": "O texto fica muito mais bonito e fácil de ler rapidamente.",
            "c": "O texto vira automaticamente um poema com quadras rimadas.",
            "d": "Os erros de ortografia desaparecem sozinhos da folha.",
            "e": "É a regra obrigatória para escrever notícias e contos."
        },
        "explicacao": "A falta de paragrafação ('bloco único') mistura subtemas e momentos diferentes, dificultando o fôlego e a compreensão do leitor.",
        "tag": "problema-do-texto-em-bloco-unico-sem-paragrafos"
    },
    {
        "num": 17, "nivel": "basico", "correta": "b",
        "enunciado": "Em qual parte do texto (introdução, desenvolvimento ou conclusão) costumamos apresentar a ideia inicial ou situar onde e com quem a história começa?",
        "opcoes": {
            "a": "Na bibliografia final.",
            "b": "Na introdução (primeiro parágrafo).",
            "c": "Na última linha da conclusão.",
            "d": "Na legenda da contracapa.",
            "e": "Apenas no rodapé da folha."
        },
        "explicacao": "O parágrafo de introdução abre o texto, situando o leitor quanto ao tema ou aos elementos iniciais da narrativa.",
        "tag": "funcao-do-paragrafo-de-introducao"
    },
    {
        "num": 18, "nivel": "basico", "correta": "c",
        "enunciado": "Na revisão de ortografia e concordância, o que está errado na frase 'Os menino da minha turma organizou a feira de livros'?",
        "opcoes": {
            "a": "A palavra 'feira' deveria ser escrita com letra maiúscula.",
            "b": "Faltou colocar um ponto de interrogação depois de 'minha'.",
            "c": "Faltou combinar o plural: o correto na escrita padrão é 'Os meninos da minha turma organizaram a feira de livros'.",
            "d": "A palavra 'livros' não pode ficar no plural.",
            "e": "Não existe nenhum ajuste necessário nessa frase."
        },
        "explicacao": "Na revisão gramatical, verificamos se substantivos e verbos concordam no plural ('Os meninos... organizaram').",
        "tag": "revisao-de-concordancia-plural"
    },
    {
        "num": 19, "nivel": "basico", "correta": "d",
        "enunciado": "Por que pedir para um colega de turma ler o nosso rascunho (revisão compartilhada) ajuda tanto a melhorar o texto?",
        "opcoes": {
            "a": "Para o colega fazer todo o nosso trabalho sozinho enquanto brincamos.",
            "b": "Porque o colega vai apagar nossa história e escrever a dele no lugar.",
            "c": "Porque ninguém consegue ler o próprio caderno na escola.",
            "d": "Porque um leitor de fora percebe mais facilmente se alguma parte ficou confusa, incompleta ou com palavra repetida.",
            "e": "Para competir quem escreve com a letra menor do mundo."
        },
        "explicacao": "Quem escreve já sabe o que queria dizer na cabeça; o olhar do colega testa na prática se o texto escrito realmente comunica tudo com clareza.",
        "tag": "importancia-da-revisao-compartilhada"
    },
    {
        "num": 20, "nivel": "basico", "correta": "e",
        "enunciado": "Em qual parte do texto encerramos as explicações ou mostramos como o problema da história foi finalmente resolvido?",
        "opcoes": {
            "a": "No cabeçalho da escola.",
            "b": "Na chuva de ideias do rascunho.",
            "c": "No título principal.",
            "d": "No primeiro parágrafo de introdução.",
            "e": "No parágrafo de conclusão (ou desfecho)."
        },
        "explicacao": "O parágrafo conclusivo amarra os fios do texto, trazendo o desfecho da narrativa ou a síntese final do tema.",
        "tag": "funcao-do-paragrafo-de-conclusao"
    },

    # ================= NÍVEL INTERMEDIÁRIO (q21 - q40) =================
    {
        "num": 21, "nivel": "intermediario", "correta": "c",
        "enunciado": "Bernardo escreveu no rascunho:\n'Bernardo acordou cedo. Bernardo tomou café. Bernardo pegou a mochila.'\nComo podemos reescrever esse trecho em uma única frase fluida sem repetir o nome 'Bernardo'?",
        "opcoes": {
            "a": "Bernardo, Bernardo e Bernardo acordou, tomou café e pegou.",
            "b": "Acordou cedo porque a mochila tomou café com Bernardo.",
            "c": "Bernardo acordou cedo, tomou café e pegou a mochila.",
            "d": "Eles acordaram cedo, tomaram café e deixaram a mochila.",
            "e": "Tomou café antes de acordar cedo sem mochila."
        },
        "explicacao": "Ao omitir o nome nas ações seguintes e separá-las por vírgula e 'e', o leitor continua sabendo que foi Bernardo quem praticou as três ações.",
        "tag": "coesao-omissao-estrategica-do-nome"
    },
    {
        "num": 22, "nivel": "intermediario", "correta": "d",
        "enunciado": "Se a turma vai escrever um texto sobre 'Como economizar energia elétrica', o que muda no planejamento se o gênero escolhido for um CARTAZ para o corredor em vez de um ARTIGO para o jornal escolar?",
        "opcoes": {
            "a": "Não muda nada, pois todo texto tem sempre dez páginas de tamanho.",
            "b": "No cartaz é proibido usar letras maiúsculas ou desenhos.",
            "c": "No artigo de jornal só podemos escrever três palavras no total.",
            "d": "O cartaz pede frases curtas de impacto e imagens grandes para leitura rápida; já o artigo pede parágrafos explicativos mais detalhados.",
            "e": "Ambos devem ser escritos em forma de peça teatral com rubricas."
        },
        "explicacao": "No planejamento, o gênero e o veículo de circulação (corredor vs jornal) determinam o tamanho das frases e o uso de imagens.",
        "tag": "adequacao-ao-genero-e-suporte-no-planejamento"
    },
    {
        "num": 23, "nivel": "intermediario", "correta": "e",
        "enunciado": "Em uma narrativa escolar, o 1º parágrafo conta que Lucas estava brincando no quintal à tarde. Quando o autor começa a frase 'Na manhã seguinte, lá na sala de aula da escola...', o que ele deve fazer?",
        "opcoes": {
            "a": "Apagar o primeiro parágrafo porque não pode mudar de dia.",
            "b": "Colocar essa frase dentro de parênteses como rubrica de teatro.",
            "c": "Continuar colado na última palavra sem ponto final nem espaço.",
            "d": "Transformar o texto em uma lista de compras.",
            "e": "Abrir um novo parágrafo, pois houve mudança importante de tempo ('Na manhã seguinte') e de espaço ('na sala de aula')."
        },
        "explicacao": "Em textos narrativos, mudanças claras de tempo cronológico ou de cenário pedem a abertura de um novo parágrafo para orientar o leitor.",
        "tag": "criterio-mudanca-de-paragrafo-tempo-e-espaco"
    },
    {
        "num": 24, "nivel": "intermediario", "correta": "a",
        "enunciado": "O que é a 'frase-núcleo' (ou tópico frasal) que costuma aparecer logo no início de um parágrafo informativo?",
        "opcoes": {
            "a": "É a frase principal que resume a ideia central daquele parágrafo, que será explicada ou exemplificada nas frases seguintes.",
            "b": "É a assinatura do diretor da escola no final do boletim.",
            "c": "É uma pergunta sem resposta sobre outro assunto diferente.",
            "d": "É a legenda de uma fotografia colocada na capa do livro.",
            "e": "É uma lista de palavras difíceis em ordem alfabética."
        },
        "explicacao": "Começar o parágrafo com uma frase-guia clara ajuda tanto quem escreve a manter o foco quanto quem lê a compreender o subtema.",
        "tag": "conceito-de-frase-nucleo-do-paragrafo"
    },
    {
        "num": 25, "nivel": "intermediario", "correta": "b",
        "enunciado": "Leia o rascunho de Sofia:\n'A gente fomos no museu ontem aí nós viu o esqueleto de um dinossauro gigante aí todo mundo gostaram muito.'\nQuais dois ajustes principais Sofia deve fazer na revisão para publicar no jornal da escola?",
        "opcoes": {
            "a": "Trocar 'museu' por 'praia' e apagar a palavra 'dinossauro'.",
            "b": "Ajustar a concordância dos verbos ('Nós fomos ao museu... vimos... todos gostaram') e pontuar as frases retirando o excesso de 'aí'.",
            "c": "Colocar mais cinco vezes a palavra 'aí' entre as palavras.",
            "d": "Escrever tudo sem espaço entre as letras para economizar linha.",
            "e": "Manter exatamente assim, pois o jornal escolar não usa pontuação."
        },
        "explicacao": "Na revisão para o jornal escolar, substituímos marcas orais ('aí') por pontuação/conectivos e fazemos a concordância verbal padrão.",
        "tag": "revisao-pratica-concordancia-e-oralidade"
    },
    {
        "num": 26, "nivel": "intermediario", "correta": "c",
        "enunciado": "Qual é o problema de um parágrafo que diz: 'Reciclar o lixo é muito importante porque ajuda a natureza, pois quando reciclamos o lixo ajudamos a natureza a ficar limpa com a reciclagem do lixo'?",
        "opcoes": {
            "a": "Ele traz informações científicas demais sobre química.",
            "b": "Ele muda de assunto três vezes na mesma linha.",
            "c": "Falta progressão temática: a frase fica dando voltas repetindo a mesma ideia sem acrescentar nenhum dado ou exemplo novo.",
            "d": "Ele usa palavras de cinco línguas diferentes.",
            "e": "Ele está escrito em versos de cordel nordestino."
        },
        "explicacao": "Para o texto progredir (avançar), cada nova frase precisa somar uma explicação, causa ou exemplo concreto, em vez de apenas repetir as mesmas palavras.",
        "tag": "falta-de-progressao-tematica-texto-circular"
    },
    {
        "num": 27, "nivel": "intermediario", "correta": "d",
        "enunciado": "Ao planejar um texto informativo sobre 'As Tartarugas Marinhas' com 3 parágrafos, qual roteiro abaixo organiza melhor as ideias?",
        "opcoes": {
            "a": "1º: Despedida final; 2º: Receita de bolo; 3º: Quem são as tartarugas.",
            "b": "1º: Falar de aviões; 2º: Falar de futebol; 3º: Falar de tartarugas.",
            "c": "Repetir a mesma frase sobre o casco da tartaruga nos três parágrafos.",
            "d": "1º (Introdução): Quem são e onde vivem; 2º (Desenvolvimento): Alimentação, desova na praia e ameaças; 3º (Conclusão): Como proteger a espécie.",
            "e": "Escrever apenas perguntas sem nenhuma resposta nos três blocos."
        },
        "explicacao": "Um bom roteiro distribui os subtemas em ordem lógica: apresentação da espécie (1º), características e desafios (2º) e proposta de preservação (3º).",
        "tag": "roteiro-de-planejamento-em-tres-paragrafos"
    },
    {
        "num": 28, "nivel": "intermediario", "correta": "e",
        "enunciado": "Leia o trecho:\n'Pedro treinou corrida durante o mês inteiro, _____ queria participar da maratona estudantil da sua cidade.'\nQual conectivo preenche a lacuna explicando o MOTIVO (a causa) do treino de Pedro?",
        "opcoes": {
            "a": "mas ao contrário",
            "b": "embora nunca",
            "c": "ontem de manhã",
            "d": "apesar disso",
            "e": "porque (ou 'pois' / 'já que')"
        },
        "explicacao": "Os conectivos 'porque', 'pois' e 'já que' ligam a ação de treinar à razão/motivo que levou Pedro a se preparar.",
        "tag": "uso-de-conectivo-explicativo-causal"
    },
    {
        "num": 29, "nivel": "intermediario", "correta": "a",
        "enunciado": "Na revisão de um conto, Julia percebeu que escreveu:\n'A menina abriu a caixa misteriosa e lá dentro não tinha nada.'\nA professora elogiou a frase, mas perguntou: 'E o que ela sentiu nessa hora? Como era a caixa?'. O que a professora está sugerindo?",
        "opcoes": {
            "a": "Enriquecer o desenvolvimento com detalhes descritivos e sensoriais (cores, sons, emoções da personagem) para envolver mais o leitor.",
            "b": "Apagar a história inteira porque caixas não existem em contos.",
            "c": "Trocar o conto por uma tabela de preços de papelaria.",
            "d": "Cortar todos os verbos da frase para deixar só uma palavra.",
            "e": "Mudar o título para um assunto que não fale da menina."
        },
        "explicacao": "Na reescrita literária, acrescentar adjetivos e reações emocionais ('caixa de madeira antiga', 'coração batendo forte') dá vida à cena.",
        "tag": "reescrita-expansao-descritiva-e-sensorial"
    },
    {
        "num": 30, "nivel": "intermediario", "correta": "b",
        "enunciado": "Observe como Bernardo reescreveu seu texto:\nAntes: 'A baleia-jubarte nada nos oceanos. A baleia-jubarte canta no mar. A baleia-jubarte salta fora da água.'\nDepois: 'A baleia-jubarte nada nos oceanos. Esse gigante marinho canta no fundo das águas e realiza saltos impressionantes.'\nQual recurso ele usou ao escrever 'Esse gigante marinho'?",
        "opcoes": {
            "a": "Erro de informação, pois a baleia é um inseto terrestre.",
            "b": "Substituição por uma expressão equivalente que caracteriza o animal e evita repetir 'baleia-jubarte'.",
            "c": "Abertura de um diálogo teatral com travessão.",
            "d": "Onomatopeia que imita o barulho da água do mar.",
            "e": "Rima consoante de um soneto clássico."
        },
        "explicacao": "Retomar 'baleia-jubarte' por 'Esse gigante marinho' evita a repetição e ainda adiciona informação sobre o porte e o habitat do animal.",
        "tag": "coesao-substituicao-por-expressao-equivalente"
    },
    {
        "num": 31, "nivel": "intermediario", "correta": "c",
        "enunciado": "Quando um aluno termina de escrever uma pergunta feita pelo personagem no diálogo — '— Onde você guardou as sementes da horta.' —, qual ajuste de pontuação a revisão deve apontar?",
        "opcoes": {
            "a": "Trocar o travessão inicial por uma vírgula.",
            "b": "Apagar a palavra 'Onde' do começo da frase.",
            "c": "Trocar o ponto final por um ponto de interrogação (?), já que a frase é uma pergunta direta.",
            "d": "Escrever todas as palavras sem espaço.",
            "e": "Colocar dois-pontos depois de cada palavra da frase."
        },
        "explicacao": "Frases interrogativas diretas iniciadas por pronomes como 'Onde', 'Como', 'Quando' exigem o ponto de interrogação no fechamento.",
        "tag": "revisao-de-pontuacao-interrogativa"
    },
    {
        "num": 32, "nivel": "intermediario", "correta": "d",
        "enunciado": "Por que fazer uma 'chuva de ideias' (anotar palavras, lembranças e fatos soltos no papel) antes do rascunho ajuda quem tem medo da 'folha em branco'?",
        "opcoes": {
            "a": "Porque a chuva de ideias já é a versão final pronta para ganhar nota sem precisar escrever frases.",
            "b": "Porque molha o caderno com água da chuva de verdade.",
            "c": "Porque obriga o aluno a copiar o dicionário inteiro.",
            "d": "Porque destrava a memória e reúne matéria-prima no papel, permitindo depois escolher e ordenar as melhores ideias antes de montar os parágrafos.",
            "e": "Porque impede o estudante de usar verbos ou substantivos."
        },
        "explicacao": "Anotar ideias livremente tira o peso de tentar fazer tudo perfeito de primeira; depois, basta selecionar e organizar os tópicos.",
        "tag": "estrategia-chuva-de-ideias-no-planejamento"
    },
    {
        "num": 33, "nivel": "intermediario", "correta": "e",
        "enunciado": "Leia o parágrafo:\n'No sábado choveu muito forte na nossa rua. _____, o jogo de futebol no campo de terra precisou ser adiado para o outro fim de semana.'\nQual conectivo indica a CONSEQUÊNCIA (o resultado) da chuva forte?",
        "opcoes": {
            "a": "Enquanto ontem",
            "b": "Mesmo que nunca",
            "c": "Antes de nascer",
            "d": "Ao contrário disso",
            "e": "Por isso (ou 'Portanto' / 'Como resultado')"
        },
        "explicacao": "Expressões como 'Por isso' e 'Portanto' introduzem a conclusão ou consequência lógica do fato anterior (a chuva forte).",
        "tag": "uso-de-conectivo-conclusivo-consequencia"
    },
    {
        "num": 34, "nivel": "intermediario", "correta": "a",
        "enunciado": "Na etapa de revisão, qual é a diferença entre olhar para o 'sentido global do texto' (coerência) e olhar para a 'superfície gramatical' (ortografia)?",
        "opcoes": {
            "a": "Olhar o sentido global é ver se as ideias são claras e não se contradizem; olhar a superfície é corrigir a escrita das palavras e acentos.",
            "b": "Ambos significam apenas contar quantas linhas foram escritas no caderno.",
            "c": "Olhar o sentido global é ver a cor da caneta e olhar a superfície é desenhar na capa.",
            "d": "Não é permitido corrigir o sentido do texto depois de escrever o rascunho.",
            "e": "A ortografia avalia o tamanho da margem e a coerência avalia a tabuada."
        },
        "explicacao": "Uma boa revisão olha primeiro para o conteúdo (se as ideias fazem sentido e cumprem o objetivo) e depois refina a ortografia, acentuação e concordância.",
        "tag": "revisao-coerencia-global-vs-ortografia"
    },
    {
        "num": 35, "nivel": "intermediario", "correta": "b",
        "enunciado": "O que acontece com a coerência de uma história se no 1º parágrafo o autor escreve 'Era uma noite escura sem lua' e no 2º parágrafo, no mesmo minuto da cena, escreve 'O sol quente do meio-dia iluminava o chapéu de Pedro'?",
        "opcoes": {
            "a": "A história fica mais científica e ganha um prêmio de astronomia.",
            "b": "Surge uma contradição lógica (incoerência temporal), pois não pode ser meia-noite escura e meio-dia ensolarado no mesmo instante e lugar.",
            "c": "Isso é obrigatório em todas as fábulas e crônicas.",
            "d": "Trata-se apenas de um erro de separação de sílabas no fim da linha.",
            "e": "O texto vira uma carta de solicitação para a prefeitura."
        },
        "explicacao": "A revisão de coerência verifica se as informações de tempo, espaço e ações das personagens mantêm lógica interna sem se desmentirem.",
        "tag": "revisao-contradicao-logica-incoerencia"
    },
    {
        "num": 36, "nivel": "intermediario", "correta": "c",
        "enunciado": "Quando uma palavra não cabe inteira no final da linha do caderno (ex: 'es-co-la'), como devemos fazer a translineação (quebra de linha)?",
        "opcoes": {
            "a": "Escrever as letras que faltam em cima da carteira de madeira.",
            "b": "Deixar a palavra pela metade ('es-') e esquecer o resto na outra linha.",
            "c": "Separar exatamente na divisão correta das sílabas usando um hífen (-) no fim da linha e continuar o resto da palavra no começo da linha de baixo.",
            "d": "Cortar a palavra no meio de uma consoante dupla sem colocar sinal nenhum.",
            "e": "Começar um novo parágrafo com recuo para terminar a palavra."
        },
        "explicacao": "Na edição manuscrita, quando a linha acaba, dividimos a palavra respeitando suas sílabas e marcamos a quebra com hífen.",
        "tag": "edicao-separacao-silabica-no-fim-da-linha"
    },
    {
        "num": 37, "nivel": "intermediario", "correta": "d",
        "enunciado": "Leia o trecho de rascunho:\n'A feira de ciências foi ontem aí a nossa equipe mostrou o vulcão aí o vulcão soltou espuma vermelha aí todo mundo bateu palma.'\nQual reescrita melhora a pontuação e os conectivos?",
        "opcoes": {
            "a": "A feira aí foi ontem aí mostrou aí soltou espuma aí bateu palma.",
            "b": "Ontem teve feira mas ninguém foi porque o vulcão bateu palma.",
            "c": "Vulcão. Espuma vermelha. Ontem. Palma.",
            "d": "Ontem aconteceu a feira de ciências. Quando a nossa equipe apresentou o vulcão e ele soltou espuma vermelha, todo mundo bateu palmas!",
            "e": "A feira de ciências vai ser no ano que vem sem nenhum vulcão."
        },
        "explicacao": "A reescrita substitui os três 'aí' por ponto final, conectivo temporal ('Quando') e aditivo ('e'), além de omitir a repetição de 'o vulcão' ('ele').",
        "tag": "reescrita-eliminacao-de-ai-e-pontuacao"
    },
    {
        "num": 38, "nivel": "intermediario", "correta": "e",
        "enunciado": "Se na revisão você percebe que esqueceu de colocar uma palavra importante no meio da frase do rascunho, por que o rascunho permite riscar, usar setas e escrever nas entrelinhas?",
        "opcoes": {
            "a": "Porque o rascunho nunca será lido nem passado a limpo por ninguém.",
            "b": "Porque quanto mais rabiscada estiver a versão final, maior é a nota.",
            "c": "Porque é proibido usar borracha ou reescrever no 5º ano.",
            "d": "Porque o rascunho deve ser colado no mural cheio de setas tortas.",
            "e": "Porque o rascunho é um laboratório de testes onde o autor experimenta, corta, acrescenta e melhora as frases antes de passar a limpo na edição."
        },
        "explicacao": "O rascunho é uma ferramenta de trabalho do escritor: nele é natural riscar, substituir e reordenar ideias antes da versão final.",
        "tag": "natureza-do-rascunho-como-laboratorio"
    },
    {
        "num": 39, "nivel": "intermediario", "correta": "a",
        "enunciado": "Em um texto de opinião sobre 'A importância da leitura', qual frase funciona melhor como CONCLUSÃO no último parágrafo?",
        "opcoes": {
            "a": "Portanto, incentivar a leitura desde a infância é abrir portas para o conhecimento, a imaginação e a cidadania.",
            "b": "Era uma vez um coelhinho branco que morava na floresta encantada.",
            "c": "Ingredientes: duas xícaras de farinha de trigo e três ovos.",
            "d": "No primeiro parágrafo eu ainda vou começar a escolher o tema deste texto.",
            "e": "Assinado: Associação dos Moradores do Bairro Central."
        },
        "explicacao": "Iniciada pelo conectivo conclusivo 'Portanto', a frase retoma a tese central e fecha o texto com uma síntese valorativa forte.",
        "tag": "construcao-de-frase-conclusiva"
    },
    {
        "num": 40, "nivel": "intermediario", "correta": "b",
        "enunciado": "Ao editar um texto no computador ou tablet para o blog da escola, quais recursos visuais ajudam a organizar a leitura na tela?",
        "opcoes": {
            "a": "Escrever tudo em letras minúsculas amarelas sobre fundo branco sem espaço.",
            "b": "Usar títulos e subtítulos em negrito, separar os parágrafos com clareza e inserir imagens com legendas explicativas.",
            "c": "Misturar dez fontes de letras ilegíveis na mesma palavra.",
            "d": "Apagar todos os sinais de pontuação para o arquivo ficar mais leve.",
            "e": "Colocar o final do texto antes do começo."
        },
        "explicacao": "Na edição digital, o uso consciente de negrito em títulos/subtítulos, espaçamento entre parágrafos e imagens legendadas facilita a leitura.",
        "tag": "edicao-digital-formatacao-e-legibilidade"
    },

    # ================= NÍVEL DIFÍCIL (q41 - q60) =================
    {
        "num": 41, "nivel": "dificil", "correta": "e",
        "enunciado": "Leia este texto em bloco único:\n'Na sexta-feira a turma visitou o jardim botânico da cidade. Lá dentro o guia mostrou árvores centenárias e plantas curiosas. Ao final do passeio todos voltaram para a escola cheios de novidades.'\nQuantos parágrafos existem aí e onde deveriam ser divididos?",
        "opcoes": {
            "a": "Apenas 1 parágrafo, pois textos curtos não podem ter ponto final.",
            "b": "10 parágrafos, dividindo uma palavra por linha como num poema visual.",
            "c": "2 parágrafos, cortando a palavra 'jardim' ao meio.",
            "d": "Não é possível dividir porque não há travessões de diálogo.",
            "e": "3 parágrafos: 1º na ida ('Na sexta-feira...'), 2º nas descobertas ('Lá dentro...') e 3º no retorno ('Ao final do passeio...')."
        },
        "explicacao": "- **Etapa 1:** Identificam-se os três momentos distintos do relato: a chegada ao passeio (introdução), a exploração guiada (desenvolvimento) e o encerramento (conclusão).\n- **Etapa 2:** Cada marcador temporal/espacial ('Na sexta-feira...', 'Lá dentro...', 'Ao final do passeio...') inaugura um novo parágrafo.",
        "tag": "segmentacao-de-bloco-unico-em-tres-paragrafos"
    },
    {
        "num": 42, "nivel": "dificil", "correta": "a",
        "enunciado": "Analise o rascunho de Lucas:\n'A arara-azul vive na floresta. A arara-azul come sementes duras. Hoje a arara-azul corre perigo de desaparecer.'\nQual reescrita aplica três formas diferentes de coesão (expressão equivalente, pronome e omissão) para eliminar as repetições?",
        "opcoes": {
            "a": "A arara-azul vive na floresta e come sementes duras. Hoje, essa bela ave corre o risco de desaparecer, por isso devemos protegê-la.",
            "b": "A arara-azul vive na floresta, a arara-azul come sementes e a arara-azul corre perigo.",
            "c": "Vive na floresta, come sementes duras e corre perigo sem dizer de qual animal estamos falando.",
            "d": "O cachorro vive na floresta, o gato come sementes e o peixe corre perigo.",
            "e": "A arara-azul não vive na floresta nem come sementes duras."
        },
        "explicacao": "- **Etapa 1:** Na primeira frase, omite-se o nome antes de 'alimenta-se' (ligado por 'e').\n- **Etapa 2:** Na segunda frase, retoma-se o animal pela expressão equivalente 'essa bela ave brasileira' e, no final, pelo pronome '-la' ('protegê-la').",
        "tag": "aplicacao-integrada-de-mecanismos-de-coesao"
    },
    {
        "num": 43, "nivel": "dificil", "correta": "b",
        "enunciado": "Clara escreveu uma história em que o diálogo ficou escondido dentro do parágrafo:\n'Pedro olhou para a árvore e perguntou você viu o ninho ali no galho e Ana respondeu eu vi sim tem três ovinhos.'\nComo a revisão deve organizar e pontuar esse trecho?",
        "opcoes": {
            "a": "Manter tudo na mesma linha e colocar apenas uma vírgula no final.",
            "b": "Usar dois-pontos após o narrador e abrir novos parágrafos com travessão e pontuação para as falas de Pedro (?) e de Ana (!).",
            "c": "Apagar as falas de Pedro e Ana e deixar apenas os nomes deles.",
            "d": "Colocar pontos de interrogação depois de todas as palavras.",
            "e": "Transformar o diálogo em um gráfico de colunas."
        },
        "explicacao": "- **Etapa 1:** Separa-se a voz do narrador ('Pedro olhou para a árvore e perguntou:') da fala direta usando dois-pontos e mudança de linha.\n- **Etapa 2:** Cada fala ganha parágrafo com travessão e pontuação adequada: '— Você viu o ninho ali no galho?' e '— Eu vi, sim! Tem três ovinhos!'.",
        "tag": "revisao-estrutural-pontuacao-e-paragrafacao-de-dialogo"
    },
    {
        "num": 44, "nivel": "dificil", "correta": "c",
        "enunciado": "Durante o planejamento de um texto sobre 'O desperdício de merenda no refeitório', a turma decidiu escrever dois textos: 1) Uma Carta de Solicitação para a diretora; 2) Uma História em Quadrinhos para as crianças do 1º ano. Por que eles não podem usar exatamente o mesmo texto nos dois?",
        "opcoes": {
            "a": "Porque é proibido falar de alimentos em histórias em quadrinhos.",
            "b": "Porque a diretora não sabe ler histórias em quadrinhos.",
            "c": "Porque mudam o leitor e o gênero: a diretora pede uma carta formal; já as crianças do 1º ano entendem melhor balões curtos e desenhos.",
            "d": "Porque a carta de solicitação não usa palavras da língua portuguesa.",
            "e": "Porque o tema da merenda só pode ser escrito em versos de soneto."
        },
        "explicacao": "- **Etapa 1:** No planejamento, o destinatário (diretora adulta vs crianças em alfabetização) exige níveis diferentes de formalidade e vocabulário.\n- **Etapa 2:** O gênero escolhido (carta reivindicatória vs HQ visual) determina toda a estrutura gráfica e textual da produção.",
        "tag": "adaptacao-de-producao-conforme-leitor-e-genero"
    },
    {
        "num": 45, "nivel": "dificil", "correta": "d",
        "enunciado": "Examine os três períodos abaixo:\n(1) Contudo, o plástico jogado nos rios ameaça os peixes.\n(2) Por isso, reduzir embalagens descartáveis é dever de todos.\n(3) Os rios brasileiros abrigam grande variedade de peixes.\nQual é a ordem lógica para formar um parágrafo coerente?",
        "opcoes": {
            "a": "(1) -> (2) -> (3).",
            "b": "(2) -> (1) -> (3).",
            "c": "(2) -> (3) -> (1).",
            "d": "(3) apresentação do tema -> (1) problema introduzido por 'Contudo' -> (2) conclusão introduzida por 'Por isso'.",
            "e": "Qualquer ordem serve, pois os conectivos não mudam a posição das frases."
        },
        "explicacao": "- **Etapa 1:** A frase (3) apresenta a ideia inicial positiva (a riqueza de vida nos rios), não podendo começar com 'Contudo' nem 'Por isso'.\n- **Etapa 2:** A frase (1) traz a oposição/problema ('Contudo, o excesso de plástico...') e a frase (2) fecha com a conclusão lógica ('Por isso, reduzir...').",
        "tag": "ordenacao-logica-de-periodos-no-paragrafo"
    },
    {
        "num": 46, "nivel": "dificil", "correta": "e",
        "enunciado": "Leia o rascunho de Tiago:\n'Meu avô plantou uma mangueira no quintal quando eu nasci. Hoje ela já dá sombra para a família inteira, mas ontem ela ainda era uma semente que ainda vai ser comprada na loja amanhã.'\nQual falha de revisão aparece na segunda frase?",
        "opcoes": {
            "a": "Uso incorreto da letra maiúscula na palavra 'Hoje'.",
            "b": "Repetição da palavra 'mangueira' cinco vezes seguidas.",
            "c": "Falta de rimas consoantes entre 'quintal' e 'família'.",
            "d": "Excesso de linguagem científica difícil sobre botânica.",
            "e": "Quebra da coerência de tempo: se a árvore já dá sombra hoje, não faz sentido dizer que a semente ainda será comprada amanhã."
        },
        "explicacao": "- **Etapa 1:** Na primeira metade, estabelece-se a linha do tempo: plantio no nascimento (passado) -> árvore grande dando sombra (presente).\n- **Etapa 2:** Na segunda metade, o rascunho mistura tempos incompatíveis ('ontem era semente que vai ser comprada amanhã'), exigindo correção de sentido.",
        "tag": "diagnostico-de-incoerencia-temporal-na-revisao"
    },
    {
        "num": 47, "nivel": "dificil", "correta": "a",
        "enunciado": "Beatriz escreveu um texto informativo sobre 'O Tamanduá-bandeira', mas terminou o último parágrafo assim: 'O tamanduá come formigas e cupins com sua língua comprida e no ano passado eu ganhei uma bicicleta azul de aniversário'. Qual ajuste estrutural é necessário?",
        "opcoes": {
            "a": "Retirar a informação sobre a bicicleta (que foge totalmente ao tema) e escrever uma frase conclusiva sobre a importância do tamanduá no cerrado.",
            "b": "Mudar o título do texto para 'Minha Bicicleta Azul' e apagar tudo sobre o tamanduá.",
            "c": "Dizer que o tamanduá-bandeira gosta de andar de bicicleta azul.",
            "d": "Deixar exatamente assim, pois todo texto científico deve terminar falando de brinquedos.",
            "e": "Transformar a última frase em uma rubrica de iluminação teatral."
        },
        "explicacao": "- **Etapa 1:** Identifica-se uma fuga parcial ao tema no fechamento: a frase sobre a bicicleta quebra a unidade temática do texto expositivo.\n- **Etapa 2:** Na revisão, suprime-se o trecho desconexo e constrói-se uma conclusão pertinente ao animal estudado.",
        "tag": "correcao-de-fuga-ao-tema-no-fechamento"
    },
    {
        "num": 48, "nivel": "dificil", "correta": "b",
        "enunciado": "Observe como duas frases soltas podem ser unidas na revisão:\nFrase 1: 'O time da nossa sala treinou com muita união.'\nFrase 2: 'O time da nossa sala não venceu a partida final.'\nQual reescrita une as duas ideias em um único período coeso, mostrando o contraste entre o esforço e o resultado?",
        "opcoes": {
            "a": "O time da nossa sala treinou com muita união, por isso não precisou jogar a partida final.",
            "b": "O time da nossa sala treinou com muita união, mas não venceu a partida final.",
            "c": "Como não venceu a partida final, o time da nossa sala nunca treinou.",
            "d": "O time da nossa sala treinou porque perdeu a partida antes de começar.",
            "e": "Treinou com união e venceu todas as partidas do campeonato."
        },
        "explicacao": "- **Etapa 1:** Reconhece-se a relação de oposição/contraste entre treinar bastante e não vencer o jogo.\n- **Etapa 2:** Une-se o período com a conjunção adversativa 'mas' (ou 'porém') e omite-se a repetição do sujeito 'O time da nossa sala'.",
        "tag": "articulacao-de-periodos-com-conectivo-adversativo"
    },
    {
        "num": 49, "nivel": "dificil", "correta": "c",
        "enunciado": "Na frase 'Gabriel encontrou Rafael no corredor da escola e disse que o caderno dele tinha ficado na quadra', por que o pronome 'dele' deixou a frase ambígua (com duplo sentido) e precisa de revisão?",
        "opcoes": {
            "a": "Porque a palavra 'caderno' não existe na língua portuguesa.",
            "b": "Porque 'dele' só pode ser usado para objetos e nunca para pessoas.",
            "c": "Porque o leitor não consegue saber com certeza se o caderno esquecido na quadra pertence a Gabriel ou a Rafael.",
            "d": "Porque dois meninos não podem conversar no corredor da escola.",
            "e": "Porque faltou colocar um ponto de exclamação depois de 'Gabriel'."
        },
        "explicacao": "- **Etapa 1:** Há dois nomes masculinos antes do pronome ('Gabriel' e 'Rafael').\n- **Etapa 2:** O uso de 'dele' gera dúvida sobre quem é o dono do caderno; na revisão, pode-se esclarecer escrevendo 'disse ao amigo: — Seu caderno ficou na quadra' ou 'disse que o próprio caderno...'.",
        "tag": "revisao-de-ambiguidade-no-uso-de-pronome"
    },
    {
        "num": 50, "nivel": "dificil", "correta": "d",
        "enunciado": "Compare dois começos de conto escritos por Bernardo:\nVersão 1 (Rascunho): 'Tinha um menino que foi numa casa velha e viu um gato.'\nVersão 2 (Revisada): 'Naquela tarde chuvosa de outono, Bernardo empurrou o portão enferrujado do casarão abandonado e deu de cara com um gato preto de olhos brilhantes.'\nO que tornou a Versão 2 muito superior?",
        "opcoes": {
            "a": "A Versão 2 trocou a história do gato por uma notícia sobre economia.",
            "b": "A Versão 2 tirou todos os substantivos e deixou apenas verbos no futuro.",
            "c": "A Versão 1 é mais rica porque não diz quando nem como a cena aconteceu.",
            "d": "A escolha precisa de vocabulário ('empurrou' em vez de 'foi', 'casarão abandonado' em vez de 'casa velha') e a ambientação de tempo e clima.",
            "e": "O uso de rimas alternadas nos quatro versos da Versão 2."
        },
        "explicacao": "- **Etapa 1:** Na Versão 1, os verbos ('tinha', 'foi', 'viu') e substantivos são vagos e genéricos.\n- **Etapa 2:** Na Versão 2, a revisão substituiu termos vagos por palavras expressivas e visuais, criando atmosfera de mistério logo na abertura.",
        "tag": "qualidade-da-reescrita-escolha-lexical-e-ambientacao"
    },
    {
        "num": 51, "nivel": "dificil", "correta": "e",
        "enunciado": "Ao revisar a ortografia e a acentuação deste trecho:\n'Na proxima terça-feira, as crianças apresentarão uma pesquisa sobre a agua dos rios e a preservação da floresta.'\nQuais duas palavras precisam receber acento gráfico?",
        "opcoes": {
            "a": "'terça' e 'pesquisa'.",
            "b": "'crianças' e 'floresta'.",
            "c": "'rios' e 'sobre'.",
            "d": "'uma' e 'dos'.",
            "e": "'próxima' (proparoxítona) e 'água' (paroxítona terminada em ditongo)."
        },
        "explicacao": "- **Etapa 1:** Examina-se cada palavra da frase quanto às regras de acentuação gráfica.\n- **Etapa 2:** Identifica-se a falta do acento agudo em 'próxima' (toda proparoxítona é acentuada) e em 'água' (paroxítona terminada em ditongo crescente).",
        "tag": "revisao-ortografica-acentuacao-no-texto"
    },
    {
        "num": 52, "nivel": "dificil", "correta": "a",
        "enunciado": "Leia o parágrafo de Sofia:\n'(1) Criar uma horta escolar traz grandes benefícios. (2) Nela, as turmas acompanham a germinação das sementes e aprendem o valor dos alimentos naturais. (3) Desse modo, o espaço transforma a teoria em prática viva.'\nQual é a função de cada uma das 3 frases?",
        "opcoes": {
            "a": "A (1) é a frase-núcleo que apresenta a ideia central; a (2) desenvolve o argumento com exemplos práticos; a (3) fecha o raciocínio do parágrafo.",
            "b": "A (1) é a despedida final; a (2) é o título; a (3) é uma pergunta sem resposta.",
            "c": "As três frases dizem exatamente a mesma coisa com as mesmas palavras.",
            "d": "A (2) contradiz a frase (1) e a frase (3) muda de assunto para falar de esportes.",
            "e": "Trata-se de um diálogo teatral entre três personagens diferentes."
        },
        "explicacao": "- **Etapa 1:** Analisa-se a anatomia interna de um parágrafo bem construído.\n- **Etapa 2:** A frase (1) estabelece o tópico central (benefícios da horta), a (2) comprova como isso ocorre na prática ('Nela, as turmas...') e a (3) conclui o bloco ('Desse modo...').",
        "tag": "anatomia-interna-de-um-paragrafo-bem-estruturado"
    },
    {
        "num": 53, "nivel": "dificil", "correta": "b",
        "enunciado": "Durante a revisão de uma narrativa, o aluno percebeu que escreveu:\n'Helena correu até a janela. Depois viu o arco-íris. Depois chamou o irmão. Depois eles tiraram uma foto.'\nComo variar os marcadores de tempo sem repetir 'Depois' três vezes?",
        "opcoes": {
            "a": "Trocando os três 'Depois' por três 'Aí'.",
            "b": "'Helena correu até a janela e avistou o arco-íris. No mesmo instante, chamou o irmão e, juntos, registraram o momento em uma foto.'",
            "c": "'Depois Helena correu, depois viu, depois chamou e depois tirou foto.'",
            "d": "Apagando as ações de ver o arco-íris e de chamar o irmão.",
            "e": "Colocando 'Antigamente' antes de cada verbo da frase."
        },
        "explicacao": "- **Etapa 1:** Identifica-se a repetição monótona do advérbio 'Depois' no início de todas as frases.\n- **Etapa 2:** Agrupam-se ações próximas com a conjunção 'e' e substitui-se o marcador seguinte por uma expressão mais viva ('No mesmo instante').",
        "tag": "variacao-de-marcadores-temporais-na-reescrita"
    },
    {
        "num": 54, "nivel": "dificil", "correta": "c",
        "enunciado": "Por que na revisão de uma Notícia Jornalística (Cap. 11) devemos cortar adjetivos opinativos do repórter ('Eu acho o campeonato maravilhoso'), mas na revisão de um Conto Literário (Cap. 14) os adjetivos expressivos ('floresta misteriosa e encantada') são muito bem-vindos?",
        "opcoes": {
            "a": "Porque nos contos é proibido usar verbos ou substantivos.",
            "b": "Porque as notícias são escritas em versos rimados sem adjetivos.",
            "c": "Porque cada gênero tem um objetivo: a notícia pede relato objetivo dos fatos, enquanto o conto busca criar clima e encantamento literário.",
            "d": "Porque o dicionário proíbe a palavra 'maravilhoso' na língua portuguesa.",
            "e": "Porque na revisão todos os textos devem ficar iguais, sem diferença de gênero."
        },
        "explicacao": "- **Etapa 1:** A revisão textual sempre leva em conta as regras do gênero planejado.\n- **Etapa 2:** O que é virtude estética no conto (adjetivação expressiva e imaginativa) seria desvio de imparcialidade no lide de uma notícia factual.",
        "tag": "criterio-de-revisao-conforme-o-genero-textual"
    },
    {
        "num": 55, "nivel": "dificil", "correta": "d",
        "enunciado": "Leia o trecho:\n'Os alunos do 5º ano arrecadaram duzentos livros usados no bairro. Com _____, montaram uma biblioteca comunitária na praça.'\nQual expressão retoma perfeitamente os 'duzentos livros usados' mantendo a coesão?",
        "opcoes": {
            "a": "aquela bicicleta",
            "b": "esse problema grave",
            "c": "um único caderno",
            "d": "essas obras doadas (ou 'esse acervo arrecadado')",
            "e": "nenhuma página"
        },
        "explicacao": "- **Etapa 1:** Busca-se uma expressão nominal que substitua 'duzentos livros usados' sem repetir a palavra 'livros'.\n- **Etapa 2:** As expressões 'essas obras doadas' ou 'esse acervo arrecadado' resumem e retomam o termo anterior com exatidão semântica.",
        "tag": "retomada-coesiva-por-expressao-nominal-resumitiva"
    },
    {
        "num": 56, "nivel": "dificil", "correta": "e",
        "enunciado": "Na fase final de Edição de um livro coletivo de contos da turma, além de passar os textos a limpo sem erros, quais elementos de apoio ajudam o leitor a navegar pela obra?",
        "opcoes": {
            "a": "Riscar o nome dos autores e misturar as páginas de cabeça para baixo.",
            "b": "Colocar uma bula de remédio entre cada história.",
            "c": "Deixar todas as páginas sem numeração e sem título.",
            "d": "Escrever os contos apenas na borda estreita da folha.",
            "e": "Criar uma capa com título e autores, um sumário (índice) com o número das páginas de cada conto e uma breve apresentação da turma."
        },
        "explicacao": "- **Etapa 1:** A edição transforma os textos individuais revisados em um objeto de leitura completo (livro ou coletânea).\n- **Etapa 2:** Elementos como capa, apresentação e sumário paginado orientam e valorizam a experiência do leitor.",
        "tag": "edicao-de-coletanea-capa-sumario-apresentacao"
    },
    {
        "num": 57, "nivel": "dificil", "correta": "a",
        "enunciado": "Analise a pontuação deste trecho:\n'Na mochila de acampamento, Mariana guardou lanterna, cantil de água, bússola, capa de chuva e um bloco de notas.'\nPor que as vírgulas foram usadas entre os primeiros itens, mas NÃO antes de 'um bloco de notas'?",
        "opcoes": {
            "a": "Porque as vírgulas separam os elementos de uma lista (enumeração), e o último item já está ligado pela conjunção aditiva 'e'.",
            "b": "Porque a palavra 'bloco' não pode aparecer perto de vírgulas.",
            "c": "Porque Mariana esqueceu de levar o bloco de notas no passeio.",
            "d": "Porque é proibido usar mais de três vírgulas no mesmo parágrafo.",
            "e": "Porque 'capa de chuva' e 'bloco de notas' são a mesma coisa."
        },
        "explicacao": "- **Etapa 1:** Identifica-se uma enumeração de cinco objetos guardados na mochila.\n- **Etapa 2:** Na escrita padrão, separamos os itens da lista com vírgula e introduzimos o último elemento com a conjunção 'e'.",
        "tag": "revisao-uso-da-virgula-em-enumeracoes"
    },
    {
        "num": 58, "nivel": "dificil", "correta": "b",
        "enunciado": "Pedro escreveu um texto de três parágrafos, mas ao reler notou que o 1º parágrafo estava em 1ª pessoa ('Eu fui ao parque com meu primo') e o 2º mudou sem motivo para 3ª pessoa ('O menino Pedro viu os pássaros e foi embora'). O que ele deve corrigir?",
        "opcoes": {
            "a": "Trocar 'pássaros' por 'peixes' e manter a mistura de pessoas.",
            "b": "Manter o mesmo foco narrativo do começo ao fim (tudo em 1ª pessoa com 'Eu vi os pássaros e fui embora' ou tudo em 3ª pessoa).",
            "c": "Apagar o primeiro e o segundo parágrafos e deixar apenas o título.",
            "d": "Colocar o terceiro parágrafo em forma de tabela matemática.",
            "e": "Não mexer em nada, pois mudar de narrador no meio da frase é obrigatório."
        },
        "explicacao": "- **Etapa 1:** Detecta-se uma quebra involuntária de foco narrativo (oscilação entre narrador-personagem em 1ª pessoa e narrador em 3ª pessoa).\n- **Etapa 2:** Na revisão, padroniza-se a voz narrativa escolhida para garantir unidade e fluidez ao relato.",
        "tag": "revisao-consistencia-do-foco-narrativo"
    },
    {
        "num": 59, "nivel": "dificil", "correta": "c",
        "enunciado": "Montando um 'Guia de Revisão' rápido no caderno antes de passar o texto a limpo, quais perguntas o próprio estudante deve fazer ao reler seu rascunho?",
        "opcoes": {
            "a": "Apenas se a folha tem cheiro de perfume e se o lápis é novo.",
            "b": "Se o texto não tem nenhum verbo e se todas as palavras rimam.",
            "c": "1) Cumpri o tema e o gênero? 2) Dividi em parágrafos (início, meio e fim)? 3) Evitei repetições? 4) Pontuei e acentuei bem?",
            "d": "Se todas as frases começam com a palavra 'daí' e terminam sem ponto.",
            "e": "Se o texto ficou com menos de três palavras no total."
        },
        "explicacao": "- **Etapa 1:** Um checklist de revisão eficiente percorre do macro (tema, gênero e paragrafação) ao micro (coesão, pontuação e ortografia).\n- **Etapa 2:** Responder a essas quatro perguntas garante autonomia escritora ao estudante do 5º ano.",
        "tag": "checklist-completo-de-autorrevisao-textual"
    },
    {
        "num": 60, "nivel": "dificil", "correta": "d",
        "enunciado": "Qual conclusão resume melhor o que aprendemos nesta Oficina de Produção de Texto?",
        "opcoes": {
            "a": "Bons escritores nascem prontos e nunca precisam planejar nem corrigir seus textos.",
            "b": "Planejar e revisar são perdas de tempo; o certo é entregar a primeira frase que vier à cabeça.",
            "c": "A revisão serve apenas para procurar letras feias, sem importar se o texto faz sentido ou não.",
            "d": "Escrever é um processo: planejar dá direção, textualizar cria os parágrafos, revisar lapida o sentido e a forma, e editar prepara a entrega.",
            "e": "Textos escolares não têm destinatário real e não precisam de pontuação."
        },
        "explicacao": "- **Etapa 1:** Supera-se o mito de que escrever bem é apenas 'inspiração instantânea'.\n- **Etapa 2:** Compreende-se que todo grande texto é fruto da articulação consciente entre planejamento, rascunho paragrafado, revisão cuidadosa e edição caprichosa.",
        "tag": "sintese-geral-processo-de-producao-textual"
    }
]

def format_question(q):
    num_str = f"{q['num']:02d}"
    tag_line = f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: EF15LP05 | dificuldade: {q['nivel']} | objeto: producao-texto-planejamento-paragrafacao-revisao -->"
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
    content.append("- GARCIA, Othon Moacyr. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: FGV, 2010.")
    content.append("- KOCH, Ingedore Villaça; ELIAS, Vanda Maria. Ler e Escrever: Estratégias de Produção Textual. 2. ed. São Paulo: Contexto, 2014.")
        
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

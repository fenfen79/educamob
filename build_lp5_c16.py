# -*- coding: utf-8 -*-
import os
import subprocess
import sys

TEMP_DRAFT = "temp_draft_c16.md"
TARGET_PATH = "content/fundamental-1/5-ano/lingua-portuguesa/cap-16-poesia-formas-estroficas-recursos-sonoros/ebooks/ef35lp23-ef35lp27-poesia-versos-exercicios.md"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Leitura/escuta (compartilhada e autônoma)"
objeto_de_conhecimento: "Apreciação de poemas e textos versificados; Escrita de textos em versos; Forma de composição de textos poéticos e visuais"
habilidades: "EF35LP23, EF35LP27, EF35LP31"
ebook_fonte: "ef35lp23-ef35lp27-poesia-versos.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Poesia, Formas Estróficas, Ritmo e Recursos Sonoros
"""

QUESTIONS = [
    # ================= NÍVEL BÁSICO (q01 - q20) =================
    {
        "num": 1, "nivel": "basico", "correta": "a",
        "enunciado": "Em um poema tradicional, como é chamada cada linha individual que compõe o texto?",
        "opcoes": {
            "a": "Verso.",
            "b": "Parágrafo longo.",
            "c": "Capítulo de livro.",
            "d": "Manchete de jornal.",
            "e": "Rubrica de teatro."
        },
        "explicacao": "Na estrutura poética, cada linha escrita do poema recebe o nome de verso.",
        "tag": "estrutura-do-poema-verso"
    },
    {
        "num": 2, "nivel": "basico", "correta": "b",
        "enunciado": "Como se chama o conjunto de versos agrupados em um bloco e separados dos outros blocos por um espaço em branco?",
        "opcoes": {
            "a": "Margem direita.",
            "b": "Estrofe.",
            "c": "Legenda de foto.",
            "d": "Índice geral.",
            "e": "Lista de compras."
        },
        "explicacao": "O agrupamento de versos separados por um espaço em branco na página é chamado de estrofe.",
        "tag": "estrutura-do-poema-estrofe"
    },
    {
        "num": 3, "nivel": "basico", "correta": "c",
        "enunciado": "Qual é a principal diferença visual entre um texto escrito em prosa e um texto escrito em versos?",
        "opcoes": {
            "a": "O texto em prosa nunca usa letras maiúsculas nem pontos finais.",
            "b": "O texto em versos só pode ser escrito com caneta vermelha.",
            "c": "A prosa ocupa a linha inteira em parágrafos, enquanto o poema se organiza em versos e estrofes.",
            "d": "O poema ocupa sempre todas as páginas sem deixar nenhum espaço em branco.",
            "e": "A prosa é proibida de contar histórias ou descrever lugares."
        },
        "explicacao": "Na prosa as linhas vão de margem a margem formando parágrafos; no poema, as linhas são quebradas intencionalmente em versos e estrofes.",
        "tag": "prosa-vs-poesia"
    },
    {
        "num": 4, "nivel": "basico", "correta": "d",
        "enunciado": "Como é chamada a voz poética ficcional criada pelo autor para expressar sentimentos e emoções dentro do poema?",
        "opcoes": {
            "a": "Apresentador de telejornal.",
            "b": "Revisor de imprensa.",
            "c": "Diretor de iluminação.",
            "d": "Eu lírico.",
            "e": "Entrevistador oficial."
        },
        "explicacao": "O eu lírico (ou sujeito poético) é a voz que fala no poema, criada artisticamente pelo poeta.",
        "tag": "conceito-de-eu-lirico"
    },
    {
        "num": 5, "nivel": "basico", "correta": "e",
        "enunciado": "Uma estrofe formada por exatamente quatro versos, muito comum nas quadrinhas populares e parlendas, recebe o nome de:",
        "opcoes": {
            "a": "Dístico.",
            "b": "Terceto.",
            "c": "Quintilha.",
            "d": "Sextilha.",
            "e": "Quadra ou quarteto."
        },
        "explicacao": "A estrofe de quatro versos é denominada quadra ou quarteto, sendo muito popular na tradição oral brasileira.",
        "tag": "formas-estroficas-quadra"
    },
    {
        "num": 6, "nivel": "basico", "correta": "a",
        "enunciado": "Como se chama a repetição de sons iguais ou parecidos no final de dois ou mais versos, como em 'janela' e 'estrela'?",
        "opcoes": {
            "a": "Rima.",
            "b": "Silêncio.",
            "c": "Parágrafo.",
            "d": "Título.",
            "e": "Citação."
        },
        "explicacao": "A rima é a semelhança sonora no final (ou no interior) dos versos, criando musicalidade e ritmo no poema.",
        "tag": "conceito-de-rima"
    },
    {
        "num": 7, "nivel": "basico", "correta": "b",
        "enunciado": "Qual nome recebem os versos que NÃO apresentam rimas no final das linhas, embora mantenham ritmo poético?",
        "opcoes": {
            "a": "Versos rimados.",
            "b": "Versos brancos.",
            "c": "Versos de notícia.",
            "d": "Versos de dicionário.",
            "e": "Versos invisíveis."
        },
        "explicacao": "Os versos que não possuem rima final são chamados de versos brancos (ou soltos).",
        "tag": "versos-brancos"
    },
    {
        "num": 8, "nivel": "basico", "correta": "c",
        "enunciado": "Uma estrofe pequena formada por apenas dois versos é classificada como:",
        "opcoes": {
            "a": "Sextilha.",
            "b": "Oitava.",
            "c": "Dístico.",
            "d": "Décima.",
            "e": "Quarteto."
        },
        "explicacao": "O dístico é o agrupamento estrófico composto por exatamente dois versos.",
        "tag": "formas-estroficas-distico"
    },
    {
        "num": 9, "nivel": "basico", "correta": "d",
        "enunciado": "Na literatura de cordel nordestina, é muito tradicional o uso da estrofe de seis versos, que recebe o nome de:",
        "opcoes": {
            "a": "Terceto.",
            "b": "Dístico.",
            "c": "Quadra.",
            "d": "Sextilha.",
            "e": "Quintilha."
        },
        "explicacao": "A estrofe composta por seis versos chama-se sextilha e é uma das marcas mais famosas do cordel brasileiro.",
        "tag": "formas-estroficas-sextilha-cordel"
    },
    {
        "num": 10, "nivel": "basico", "correta": "e",
        "enunciado": "No verso 'O rato roeu a roupa do rei de Roma', a repetição proposital do som da consoante 'r' é chamada de:",
        "opcoes": {
            "a": "Rima externa.",
            "b": "Sumário.",
            "c": "Prosa científica.",
            "d": "Ordem alfabética.",
            "e": "Aliteração."
        },
        "explicacao": "A aliteração consiste na repetição de sons consonantais iguais ou semelhantes para criar efeito sonoro e rítmico.",
        "tag": "recursos-sonoros-aliteracao"
    },
    {
        "num": 11, "nivel": "basico", "correta": "a",
        "enunciado": "Quando um poema usa palavras como 'tic-tac' para imitar o barulho do relógio ou 'chuá' para o som da água, ele utiliza:",
        "opcoes": {
            "a": "Onomatopeia.",
            "b": "Verbete técnico.",
            "c": "Gráfico de barras.",
            "d": "Abaixo-assinado.",
            "e": "Discurso indireto."
        },
        "explicacao": "A onomatopeia é o recurso sonoro que reproduz por meio de palavras os sons reais de objetos, animais ou fenômenos da natureza.",
        "tag": "recursos-sonoros-onomatopeia"
    },
    {
        "num": 12, "nivel": "basico", "correta": "b",
        "enunciado": "Como se chama a repetição musical de sons de vogais (como 'a', 'e', 'o') ao longo de um verso poético?",
        "opcoes": {
            "a": "Aliteração de consoantes.",
            "b": "Assonância.",
            "c": "Pontuação de diálogo.",
            "d": "Divisão de capítulos.",
            "e": "Legenda de mapa."
        },
        "explicacao": "A repetição intencional dos mesmos sons vocálicos em um verso recebe o nome de assonância.",
        "tag": "recursos-sonoros-assonancia"
    },
    {
        "num": 13, "nivel": "basico", "correta": "c",
        "enunciado": "Quando lemos um bloco poético que reúne apenas três linhas de versos, qual classificação damos a ele?",
        "opcoes": {
            "a": "Quarteto.",
            "b": "Dístico.",
            "c": "Terceto.",
            "d": "Sextilha.",
            "e": "Décima."
        },
        "explicacao": "O terceto é a estrofe constituída por três versos.",
        "tag": "formas-estroficas-terceto"
    },
    {
        "num": 14, "nivel": "basico", "correta": "d",
        "enunciado": "No verso 'A lua é uma moeda de prata brilhando no céu', a palavra 'moeda' foi usada em sentido figurado e poético, chamado de:",
        "opcoes": {
            "a": "Sentido de dicionário médico.",
            "b": "Sentido denotativo literal.",
            "c": "Sentido de notícia policial.",
            "d": "Sentido conotativo.",
            "e": "Sentido de tabela numérica."
        },
        "explicacao": "O sentido conotativo (ou figurado) amplia os significados das palavras para criar imagens poéticas e criativas.",
        "tag": "sentido-conotativo-na-poesia"
    },
    {
        "num": 15, "nivel": "basico", "correta": "e",
        "enunciado": "Quando o poeta escreve 'O vento cantava uma canção triste na janela', dando uma ação humana ao vento, ele usa a:",
        "opcoes": {
            "a": "Tabela estatística.",
            "b": "Ordem cronológica.",
            "c": "Linguagem de manual.",
            "d": "Lista telefônica.",
            "e": "Personificação."
        },
        "explicacao": "A personificação atribui sentimentos, falas ou ações humanas a seres inanimados ou elementos da natureza.",
        "tag": "figuras-linguagem-personificacao"
    },
    {
        "num": 16, "nivel": "basico", "correta": "a",
        "enunciado": "O que é um poema visual (ou caligrama)?",
        "opcoes": {
            "a": "Um poema em que as palavras são organizadas na página formando um desenho ou imagem ligada ao tema.",
            "b": "Um texto de jornal sem nenhuma letra, feito apenas com fotografias.",
            "c": "Uma lista de exercícios de matemática sem palavras.",
            "d": "Um livro de receitas culinárias escrito em parágrafos longos.",
            "e": "Uma bula de remédio com letras muito pequenas."
        },
        "explicacao": "No poema visual, a posição gráfica das palavras e letras no papel cria uma imagem que dialoga com o sentido do texto.",
        "tag": "poema-visual-conceito"
    },
    {
        "num": 17, "nivel": "basico", "correta": "b",
        "enunciado": "Quando o poeta cria versos com tamanhos variados, sem seguir uma contagem fixa de sílabas em cada linha, esses versos são chamados de:",
        "opcoes": {
            "a": "Versos de dicionário.",
            "b": "Versos livres.",
            "c": "Parágrafos de jornal.",
            "d": "Manchetes fixas.",
            "e": "Rubricas de palco."
        },
        "explicacao": "Os versos livres não obedecem a uma medida fixa de sílabas poéticas, dando liberdade rítmica ao autor.",
        "tag": "versos-livres"
    },
    {
        "num": 18, "nivel": "basico", "correta": "c",
        "enunciado": "No verso 'Seus olhos brilham como duas estrelas no escuro', a presença da palavra 'como' indica qual recurso expressivo?",
        "opcoes": {
            "a": "Onomatopeia de barulho.",
            "b": "Abaixo-assinado formal.",
            "c": "Comparação explícita.",
            "d": "Terceto sem rima.",
            "e": "Verbete de enciclopédia."
        },
        "explicacao": "A aproximação entre dois elementos usando conectivos explícitos ('como', 'feito', 'tal qual') constitui uma comparação.",
        "tag": "figuras-linguagem-comparacao"
    },
    {
        "num": 19, "nivel": "basico", "correta": "d",
        "enunciado": "Qual forma poética clássica possui exatamente 14 versos divididos em dois quartetos e dois tercetos?",
        "opcoes": {
            "a": "Quadrinha popular.",
            "b": "Parlenda infantil.",
            "c": "Dístico curto.",
            "d": "Soneto.",
            "e": "Manchete."
        },
        "explicacao": "O soneto é uma forma fixa tradicional composta por duas estrofes de quatro versos (quartetos) e duas de três versos (tercetos).",
        "tag": "forma-fixa-soneto"
    },
    {
        "num": 20, "nivel": "basico", "correta": "e",
        "enunciado": "Como classificamos na poesia o bloco estrófico que agrupa cinco linhas seguidas?",
        "opcoes": {
            "a": "Quadra.",
            "b": "Terceto.",
            "c": "Dístico.",
            "d": "Sextilha.",
            "e": "Quintilha."
        },
        "explicacao": "A quintilha é a estrofe formada pelo agrupamento de cinco versos.",
        "tag": "formas-estroficas-quintilha"
    },

    # ================= NÍVEL INTERMEDIÁRIO (q21 - q40) =================
    {
        "num": 21, "nivel": "intermediario", "correta": "c",
        "enunciado": "Compare as palavras 'coração / canção' com o par 'vida / menina'. Qual é a diferença entre esses dois tipos de rima?",
        "opcoes": {
            "a": "O primeiro par não tem rima nenhuma, e o segundo par é uma onomatopeia.",
            "b": "Ambos os pares são versos brancos porque terminam com letras diferentes.",
            "c": "Em 'coração/canção' a rima é consoante (vogais e consoantes iguais); em 'vida/menina' é toante (só as vogais coincidem).",
            "d": "Em 'vida/menina' há rima consoante perfeita, enquanto 'coração/canção' é prosa jornalística.",
            "e": "Rimas só existem quando as duas palavras têm o mesmo significado no dicionário."
        },
        "explicacao": "Na rima consoante coincidem vogais e consoantes a partir da vogal tônica; na rima toante coincidem apenas as vogais ('i' e 'a').",
        "tag": "rima-consoante-vs-toante"
    },
    {
        "num": 22, "nivel": "intermediario", "correta": "d",
        "enunciado": "Em uma quadra cujos finais de verso terminam com as palavras: 1º 'mar' (A), 2º 'vento' (B), 3º 'luar' (A), 4º 'tempo' (B), o esquema de rimas é:",
        "opcoes": {
            "a": "Emparelhado (AABB).",
            "b": "Interpolado (ABBA).",
            "c": "Sem rima (versos brancos).",
            "d": "Alternado ou cruzado (ABAB).",
            "e": "Terceto fixo (ABC)."
        },
        "explicacao": "Quando o 1º verso rima com o 3º (A) e o 2º rima com o 4º (B), temos rimas alternadas ou cruzadas (ABAB).",
        "tag": "esquema-rimas-alternadas-abab"
    },
    {
        "num": 23, "nivel": "intermediario", "correta": "e",
        "enunciado": "Quando os versos de uma quadra rimam dois a dois em sequência — o 1º com o 2º (AA) e o 3º com o 4º (BB), como em 'estrela/janela' e 'chão/balão' —, as rimas são:",
        "opcoes": {
            "a": "Cruzadas (ABAB).",
            "b": "Opostas (ABBA).",
            "c": "Versos brancos.",
            "d": "Onomatopeias.",
            "e": "Emparelhadas (AABB)."
        },
        "explicacao": "As rimas que se sucedem em pares seguidos (AABB) são classificadas como rimas emparelhadas.",
        "tag": "esquema-rimas-emparelhadas-aabb"
    },
    {
        "num": 24, "nivel": "intermediario", "correta": "a",
        "enunciado": "Qual é a diferença entre a comparação e a metáfora nos versos: 'Meu coração é um passarinho livre' e 'Meu coração voa como um passarinho'?",
        "opcoes": {
            "a": "O primeiro é uma metáfora (afirmação direta sem conectivo) e o segundo é uma comparação (usa a palavra 'como').",
            "b": "O primeiro é uma notícia de jornal e o segundo é um verbete de enciclopédia.",
            "c": "O primeiro usa uma comparação com conectivo e o segundo é uma onomatopeia.",
            "d": "Nenhum dos dois usa sentido figurado, pois ambos falam de biologia animal.",
            "e": "O segundo é um poema visual e o primeiro é uma rubrica de teatro."
        },
        "explicacao": "A metáfora transforma diretamente um elemento no outro ('é um passarinho'), enquanto a comparação usa o termo comparativo ('como').",
        "tag": "metafora-vs-comparacao"
    },
    {
        "num": 25, "nivel": "intermediario", "correta": "b",
        "enunciado": "Nos versos 'Vozes veladas, veludosas vozes / Volúpia dos violões', a repetição constante do som de /v/ provoca qual efeito expressivo?",
        "opcoes": {
            "a": "Imita o barulho forte de uma explosão de pedras.",
            "b": "Cria uma aliteração suave que lembra o sopro do vento e o murmúrio macio dos violões.",
            "c": "Transforma o poema em uma tabela de matemática financeira.",
            "d": "Indica que o autor esqueceu de consultar o dicionário de sinônimos.",
            "e": "Mostra que o texto deve ser lido gritando como em um estádio."
        },
        "explicacao": "A aliteração da consoante /v/ produz uma sonoridade contínua e suave, sugerindo o som do vento e das cordas musicais.",
        "tag": "efeito-expressivo-aliteracao"
    },
    {
        "num": 26, "nivel": "intermediario", "correta": "c",
        "enunciado": "Por que não devemos confundir a pessoa real do poeta (autor biográfico) com o eu lírico de um poema?",
        "opcoes": {
            "a": "Porque os poemas nunca têm autor e surgem sozinhos nos livros.",
            "b": "Porque o poeta é proibido de assinar seu próprio nome na capa da obra.",
            "c": "Porque o poeta pode inventar uma voz poética com idade, vivências e sentimentos diferentes dos seus na vida real.",
            "d": "Porque o eu lírico é sempre o editor da gráfica que imprimiu o livro.",
            "e": "Porque todo poema é uma notícia policial baseada apenas em documentos oficiais."
        },
        "explicacao": "Na criação artística, um poeta adulto pode criar o eu lírico de uma criança, de uma árvore ou de alguém vivendo uma emoção ficcional.",
        "tag": "autor-biografico-vs-eu-lirico"
    },
    {
        "num": 27, "nivel": "intermediario", "correta": "d",
        "enunciado": "Em um poema sobre um relógio antigo, o poeta alterna palavras curtas de uma sílaba ('vem / vai / luz / paz') em ritmo constante. Qual é o efeito desse ritmo?",
        "opcoes": {
            "a": "Deixar o leitor confuso sobre o horário de funcionamento da escola.",
            "b": "Imitar uma carta de reclamação enviada à prefeitura da cidade.",
            "c": "Explicar como consertar engrenagens de ferro com ferramentas.",
            "d": "Reproduzir no próprio compasso da leitura a batida regular e contínua dos ponteiros do relógio.",
            "e": "Eliminar toda a musicalidade do poema para transformá-lo em notícia."
        },
        "explicacao": "O ritmo marcado por palavras curtas e compassadas imita musicalmente o movimento repetitivo do relógio no tempo.",
        "tag": "ritmo-poetico-efeito-de-sentido"
    },
    {
        "num": 28, "nivel": "intermediario", "correta": "e",
        "enunciado": "No movimento da Poesia Concreta no Brasil (com poetas como Augusto de Campos, Haroldo de Campos e Décio Pignatari), qual elemento ganhou grande destaque?",
        "opcoes": {
            "a": "O uso exclusivo de parágrafos longos de dez páginas sem nenhuma pausa.",
            "b": "A proibição de usar consoantes e vogais da língua portuguesa.",
            "c": "A cópia de leis municipais e tabelas de preços de supermercado.",
            "d": "A obrigação de escrever apenas sonetos antigos de quatorze versos.",
            "e": "O aproveitamento do espaço visual da página, do formato das letras e dos sons das palavras como parte da mensagem."
        },
        "explicacao": "A Poesia Concreta integrou palavra, som e imagem visual no espaço gráfico da página, rompendo com o verso linear tradicional.",
        "tag": "poesia-concreta-espaco-visual"
    },
    {
        "num": 29, "nivel": "intermediario", "correta": "a",
        "enunciado": "Em uma quadra onde o 1º verso rima com o 4º (A) e o 2º verso rima com o 3º (B), formando o desenho ABBA, temos rimas:",
        "opcoes": {
            "a": "Interpoladas ou opostas.",
            "b": "Emparelhadas simples.",
            "c": "Alternadas cruzadas.",
            "d": "Brancas sem som.",
            "e": "De dístico duplo."
        },
        "explicacao": "No esquema ABBA, as rimas A abraçam as rimas B no centro da estrofe, sendo chamadas de interpoladas ou opostas.",
        "tag": "esquema-rimas-interpoladas-abba"
    },
    {
        "num": 30, "nivel": "intermediario", "correta": "b",
        "enunciado": "Imagine um poema sobre uma 'xícara de café fumegante' em que os versos da parte de cima sobem em linhas onduladas finas. O que essas linhas visuais representam?",
        "opcoes": {
            "a": "O preço do pó de café vendido na feira do bairro.",
            "b": "A fumaça quentinha e perfumada subindo da xícara de café.",
            "c": "Um erro da impressora que entortou as palavras sem querer.",
            "d": "A assinatura do gerente da cafeteria no recibo de pagamento.",
            "e": "Um mapa das estradas de terra do interior de Minas Gerais."
        },
        "explicacao": "No poema visual, as linhas onduladas acima da base desenham graficamente o vapor/fumaça subindo da bebida quente.",
        "tag": "interpretacao-poema-visual-xicara"
    },
    {
        "num": 31, "nivel": "intermediario", "correta": "c",
        "enunciado": "Qual é o papel do espaço em branco e das pausas entre os versos e as estrofes na leitura de um poema?",
        "opcoes": {
            "a": "Servem apenas para gastar mais folhas de papel no caderno escolar.",
            "b": "Mostram que o poeta esqueceu o resto da história que ia contar.",
            "c": "Funcionam como pausas de respiração e silêncio que dão ritmo, destaque e emoção às palavras.",
            "d": "Indicam o lugar onde o leitor deve colar figurinhas de futebol.",
            "e": "Proíbem o leitor de continuar lendo até a última estrofe."
        },
        "explicacao": "Na poesia, o branco da página e as quebras de verso criam silêncios expressivos e marcam o compasso da leitura em voz alta.",
        "tag": "funcao-espaco-em-branco-e-pausa"
    },
    {
        "num": 32, "nivel": "intermediario", "correta": "d",
        "enunciado": "Leia os versos de Castro Alves: 'Auriverde pendão de minha terra / Que a brisa do Brasil beija e balança'. Além da aliteração do /b/, há qual figura em 'a brisa beija'?",
        "opcoes": {
            "a": "Gráfico estatístico.",
            "b": "Linguagem técnica de geografia.",
            "c": "Onomatopeia de trovão.",
            "d": "Personificação, pois atribui à brisa o gesto humano de beijar a bandeira.",
            "e": "Discurso indireto jornalístico."
        },
        "explicacao": "Dar à brisa (vento suave) a ação humana de beijar o pendão (bandeira) é um exemplo clássico de personificação.",
        "tag": "analise-castro-alves-aliteracao-personificacao"
    },
    {
        "num": 33, "nivel": "intermediario", "correta": "e",
        "enunciado": "Por que a literatura de cordel utiliza rimas bem marcadas e ritmo constante em suas sextilhas?",
        "opcoes": {
            "a": "Porque é proibida de contar histórias engraçadas ou aventuras do povo.",
            "b": "Para dificultar a leitura das crianças e dos moradores da cidade.",
            "c": "Porque os folhetos de cordel são leis oficiais votadas no congresso.",
            "d": "Para imitar os relatórios médicos dos hospitais públicos.",
            "e": "Para facilitar a memorização, o canto e a declamação oral em voz alta nas feiras e praças."
        },
        "explicacao": "A regularidade métrica e as rimas fortes do cordel nascem da tradição oral, ajudando o poeta popular a recitar e encantar o público.",
        "tag": "cordel-musicalidade-e-oralidade"
    },
    {
        "num": 34, "nivel": "intermediario", "correta": "a",
        "enunciado": "Nos versos 'Sino de Belém, bate bem-bom / Sino da Paixão, bate bão-bão', a repetição de vogais nasais ('em', 'om', 'ão') e sons de batida cria qual efeito?",
        "opcoes": {
            "a": "Imita sonoramente o badalar musical e ressonante dos sinos da igreja.",
            "b": "Informa o endereço exato da fábrica de metais da cidade.",
            "c": "Critica o barulho dos carros no trânsito das grandes avenidas.",
            "d": "Apresenta uma regra de ortografia sobre o uso do hífen.",
            "e": "Descreve o silêncio absoluto de uma biblioteca vazia."
        },
        "explicacao": "A combinação de assonância nasal, aliteração do /b/ e onomatopeia ('bem-bom', 'bão-bão') reproduz o som dos sinos tocando.",
        "tag": "efeito-sonoro-badalar-dos-sinos"
    },
    {
        "num": 35, "nivel": "intermediario", "correta": "b",
        "enunciado": "Segundo o estudioso Antonio Candido, por que o contato com a poesia e a literatura é considerado uma necessidade importante para todas as pessoas?",
        "opcoes": {
            "a": "Porque substitui a necessidade de beber água e comer alimentos saudáveis.",
            "b": "Porque humaniza o leitor, desenvolve a sensibilidade, a imaginação e a capacidade de compreender sentimentos.",
            "c": "Porque serve apenas para decorar nomes de estrofes para provas de concurso.",
            "d": "Porque ensina a preencher formulários bancários sem errar números.",
            "e": "Porque obriga todas as crianças a trabalharem como jornalistas."
        },
        "explicacao": "A literatura e a poesia enriquecem nossa experiência humana, despertando empatia, imaginação e sensibilidade estética.",
        "tag": "papel-humanizador-da-poesia"
    },
    {
        "num": 36, "nivel": "intermediario", "correta": "c",
        "enunciado": "Qual é a diferença entre uma estrofe classificada como 'oitava' e uma estrofe classificada como 'décima'?",
        "opcoes": {
            "a": "A oitava tem 8 palavras na linha e a décima tem 10 páginas inteiras.",
            "b": "A oitava só usa vogais e a décima só usa consoantes.",
            "c": "A oitava é uma estrofe formada por 8 versos, enquanto a décima é formada por 10 versos.",
            "d": "Ambas possuem apenas 2 versos, mas mudam o tamanho da letra.",
            "e": "A oitava é escrita em prosa e a décima é escrita em tabela."
        },
        "explicacao": "A classificação refere-se ao número de linhas poéticas do bloco: 8 versos na oitava e 10 versos na décima.",
        "tag": "formas-estroficas-oitava-e-decima"
    },
    {
        "num": 37, "nivel": "intermediario", "correta": "d",
        "enunciado": "Se um aluno escreve um poema visual sobre uma 'escada' organizando cada palavra um degrau abaixo e à direita da anterior, ele está:",
        "opcoes": {
            "a": "Cometendo um erro de margem que estraga a leitura do poema.",
            "b": "Escrevendo uma carta comercial para uma loja de materiais de construção.",
            "c": "Criando um soneto clássico de quatorze versos rimados.",
            "d": "Unindo a forma gráfica dos degraus na folha ao sentido da palavra 'escada'.",
            "e": "Fazendo um resumo científico sobre a história da arquitetura."
        },
        "explicacao": "Nos poemas visuais, a disposição espacial das palavras constrói visualmente o próprio objeto ou movimento tematizado.",
        "tag": "criacao-poema-visual-escada"
    },
    {
        "num": 38, "nivel": "intermediario", "correta": "e",
        "enunciado": "Nos versos 'Chove, chove, chuvisquinho / Cai na folha devagarinho', o uso de palavras no diminutivo e dos sons de /ch/ produz qual sensação?",
        "opcoes": {
            "a": "A sensação de um terremoto violento destruindo uma ponte.",
            "b": "O aviso urgente da defesa civil sobre um furacão perigoso.",
            "c": "A explicação química sobre a fórmula da água no laboratório.",
            "d": "O barulho de um caminhão pesado subindo uma ladeira.",
            "e": "Delicadeza, ternura e o som leve de uma chuva fina caindo suavemente."
        },
        "explicacao": "A aliteração do /ch/ imita o chiado da água e os diminutivos ('chuvisquinho', 'devagarinho') transmitem suavidade e afeto.",
        "tag": "sonoridade-diminutivo-e-aliteracao"
    },
    {
        "num": 39, "nivel": "intermediario", "correta": "a",
        "enunciado": "Quando um verso se interrompe no final da linha sem pontuação e a frase continua diretamente no verso de baixo, qual efeito isso cria na leitura?",
        "opcoes": {
            "a": "Gera uma expectativa e um movimento contínuo que convida o olho do leitor a avançar para a linha seguinte.",
            "b": "Indica que o leitor deve parar de ler por cinco minutos antes de continuar.",
            "c": "Mostra que a frase perdeu totalmente o sentido gramatical.",
            "d": "Transforma o poema em um diálogo de teatro com travessões.",
            "e": "Obriga o leitor a ler o poema de trás para frente."
        },
        "explicacao": "A continuidade de uma ideia de um verso para o outro cria fluidez rítmica e surpresa ao revelar o complemento na linha seguinte.",
        "tag": "quebra-de-verso-e-continuidade"
    },
    {
        "num": 40, "nivel": "intermediario", "correta": "b",
        "enunciado": "Compare as duas frases: 1) 'O sol nasceu às seis horas da manhã.' e 2) 'O sol abriu seu sorriso de ouro na janela do dia.' Qual delas usa linguagem poética conotativa?",
        "opcoes": {
            "a": "Apenas a frase 1, porque traz números exatos do relógio.",
            "b": "A frase 2, pois usa personificação e metáfora ('sorriso de ouro') para descrever o amanhecer com beleza.",
            "c": "Nenhuma das duas, pois o sol não pode ser tema de poesia.",
            "d": "Apenas a frase 1, pois usa onomatopeia e aliteração.",
            "e": "Ambas são textos de leis municipais sobre iluminação pública."
        },
        "explicacao": "A frase 1 é informativa e denotativa; a frase 2 utiliza sentido figurado (conotativo), personificando o sol e chamando sua luz de 'sorriso de ouro'.",
        "tag": "comparacao-frase-denotativa-vs-poetica"
    },

    # ================= NÍVEL DIFÍCIL (q41 - q60) =================
    {
        "num": 41, "nivel": "dificil", "correta": "e",
        "enunciado": "Leia a quadra:\n'Passa o vento na varanda, (1)\nLeva o cheiro do jasmim, (2)\nCanta uma ciranda branda (3)\nPerto do nosso jardim.' (4)\nComo se classificam a estrofe e o seu esquema de rimas?",
        "opcoes": {
            "a": "Terceto com rimas emparelhadas (AABB).",
            "b": "Sextilha com versos brancos sem rima.",
            "c": "Dístico com rimas opostas (ABBA).",
            "d": "Quintilha com onomatopeias de trovão.",
            "e": "Quadra (ou quarteto) com rimas alternadas ou cruzadas (ABAB: varanda/branda e jasmim/jardim)."
        },
        "explicacao": "- **Etapa 1:** Conta-se o número de versos do bloco: são 4 versos, formando uma quadra ou quarteto.\n- **Etapa 2:** Analisam-se os sons finais: o 1º ('varanda') rima com o 3º ('branda' = A), e o 2º ('jasmim') rima com o 4º ('jardim' = B), configurando rimas alternadas (ABAB).",
        "tag": "analise-integrada-quadra-e-rima-abab"
    },
    {
        "num": 42, "nivel": "dificil", "correta": "a",
        "enunciado": "No verso 'Sussurra o vento frio entre as folhas secas da floresta', quais recursos sonoros e de sentido trabalham juntos para criar a imagem da cena?",
        "opcoes": {
            "a": "A aliteração dos sons de /s/ e /f/ (imitando o sopro do vento) somada à personificação do vento que 'sussurra'.",
            "b": "O uso exclusivo de números matemáticos e gráficos de barras sobre o desmatamento.",
            "c": "Uma rima emparelhada entre quatro estrofes de dez versos cada uma.",
            "d": "O sentido denotativo de um boletim meteorológico de telejornal.",
            "e": "A ausência total de consoantes para representar o calor do deserto."
        },
        "explicacao": "- **Etapa 1:** Identifica-se a repetição das consoantes fricativas /s/ e /f/ ('Sussurra', 'frio', 'folhas', 'secas', 'floresta'), que produz aliteração chiada semelhante ao vento nas folhas.\n- **Etapa 2:** Observa-se o verbo 'sussurra', que personifica o vento ao atribuir-lhe um ato da voz humana.",
        "tag": "analise-integrada-aliteracao-e-personificacao"
    },
    {
        "num": 43, "nivel": "dificil", "correta": "b",
        "enunciado": "Sofia leu um poema dividido em quatro blocos: o 1º tem 4 versos, o 2º tem 4 versos, o 3º tem 3 versos e o 4º tem 3 versos. Qual forma poética fixa ela leu?",
        "opcoes": {
            "a": "Uma sextilha de cordel popular nordestino com apenas seis linhas.",
            "b": "Um soneto, composto por dois quartetos (8 versos) e dois tercetos (6 versos), totalizando 14 versos.",
            "c": "Um poema visual concreto sem divisão em linhas ou palavras.",
            "d": "Um dístico simples formado por apenas duas linhas curtas.",
            "e": "Uma crônica narrativa escrita em parágrafos de margem a margem."
        },
        "explicacao": "- **Etapa 1:** Soma-se a estrutura das estrofes descritas: dois blocos de 4 versos (dois quartetos) mais dois blocos de 3 versos (dois tercetos).\n- **Etapa 2:** Conclui-se que a soma 4 + 4 + 3 + 3 = 14 versos corresponde exatamente à forma clássica fixa do soneto.",
        "tag": "reconhecimento-estrutural-do-soneto"
    },
    {
        "num": 44, "nivel": "dificil", "correta": "c",
        "enunciado": "Analise a estrofe:\n'Olha a estrela lá no céu (1)\nBrilhando feito um farol, (2)\nVeste a noite com seu véu (3)\nEsperando vir o sol.' (4)\nComo funcionam as rimas entre 'céu/véu' e 'farol/sol'?",
        "opcoes": {
            "a": "São rimas toantes imperfeitas dispostas no formato ABBA.",
            "b": "São versos brancos sem nenhuma semelhança sonora no final.",
            "c": "São rimas consoantes (perfeitas) dispostas de maneira alternada (ABAB).",
            "d": "São onomatopeias que imitam o barulho de carros na avenida.",
            "e": "São rimas emparelhadas (AABB) escritas em prosa científica."
        },
        "explicacao": "- **Etapa 1:** Verifica-se a sonoridade a partir da vogal tônica: 'céu/véu' (-éu) e 'farol/sol' (-ol) possuem coincidência total de sons, sendo rimas consoantes.\n- **Etapa 2:** Observa-se a posição: 1º com 3º (A) e 2º com 4º (B), formando o esquema alternado ABAB.",
        "tag": "classificacao-rima-consoante-e-esquema-abab"
    },
    {
        "num": 45, "nivel": "dificil", "correta": "d",
        "enunciado": "Compare os versos:\nI. 'A saudade é um espinho silencioso no peito.'\nII. 'A saudade dói tal qual um espinho no peito.'\nQual análise explica corretamente os recursos de sentido usados em I e II?",
        "opcoes": {
            "a": "Ambos usam sentido literal de medicina para explicar um machucado físico na pele.",
            "b": "O verso I é uma comparação explícita e o verso II é uma aliteração de vogais.",
            "c": "O verso I é uma onomatopeia e o verso II é um poema visual em forma de flor.",
            "d": "Ambos usam sentido conotativo, mas I faz uma metáfora direta ('é um espinho') e II faz uma comparação explícita ('tal qual').",
            "e": "Nenhum dos versos possui ritmo ou figura de linguagem porque falam de sentimentos."
        },
        "explicacao": "- **Etapa 1:** Reconhece-se que aproximar 'saudade' de 'espinho' ocorre no campo figurado (conotativo).\n- **Etapa 2:** Diferencia-se a estrutura: o verso I afirma diretamente sem conectivo (metáfora), enquanto o verso II emprega a locução comparativa 'tal qual' (comparação).",
        "tag": "distincao-analitica-metafora-e-comparacao"
    },
    {
        "num": 46, "nivel": "dificil", "correta": "e",
        "enunciado": "Um poeta escreveu um texto em que a palavra 'PINGO' aparece repetida na vertical, descendo da parte alta da folha até formar a palavra 'POÇA' espalhada na base. Como ler essa obra?",
        "opcoes": {
            "a": "Como uma lista de compras de materiais hidráulicos para encanadores.",
            "b": "Como um texto com defeito de digitação que precisa ser reescrito em parágrafo único.",
            "c": "Como uma notícia de jornal sobre a falta de chuva no interior do estado.",
            "d": "Como um terceto tradicional com rimas interpoladas.",
            "e": "Como um poema visual em que a queda vertical de 'PINGO' desenha a gota caindo e 'POÇA' na base mostra a água acumulada no chão."
        },
        "explicacao": "- **Etapa 1:** Observa-se o arranjo espacial na folha: a descida vertical da palavra 'PINGO' representa visualmente o movimento da gota de chuva caindo.\n- **Etapa 2:** Na parte inferior, a palavra 'POÇA' na horizontal representa o espalhamento da água ao atingir o solo.",
        "tag": "leitura-semiotica-poema-visual-pingo-poca"
    },
    {
        "num": 47, "nivel": "dificil", "correta": "a",
        "enunciado": "Leia a sextilha de cordel:\n'Vou contar uma história (1)\nDo sertão do meu lugar, (2)\nOnde o povo tem memória (3)\nE gosta de trabalhar, (4)\nGuardando a sua vitória (5)\nNa beleza do cantar.' (6)\nQuais versos rimam entre si?",
        "opcoes": {
            "a": "Os versos ímpares (1, 3 e 5: história/memória/vitória) e os versos pares (2, 4 e 6: lugar/trabalhar/cantar).",
            "b": "Apenas o primeiro verso com o último verso, sendo os demais versos brancos.",
            "c": "Nenhum verso rima, pois o cordel é escrito em prosa jornalística.",
            "d": "O 1º com o 2º, o 3º com o 4º e o 5º com o 6º em pares iguais.",
            "e": "Todos os seis versos terminam com a mesma sílaba '-ar'."
        },
        "explicacao": "- **Etapa 1:** Analisam-se as terminações dos versos 1, 3 e 5: 'história', 'memória' e 'vitória' rimam em '-ória'.\n- **Etapa 2:** Analisam-se os versos 2, 4 e 6: 'lugar', 'trabalhar' e 'cantar' rimam em '-ar', demonstrando a musicalidade rica da sextilha.",
        "tag": "analise-rimas-em-sextilha-de-cordel"
    },
    {
        "num": 48, "nivel": "dificil", "correta": "b",
        "enunciado": "Em um poema sobre um trem antigo, o autor repete nos versos: 'Café com pão, café com pão, café com pão / Pouca fumaça, muita faísca, tique-taque, tique-taque!'. Qual é o objetivo sonoro desse trecho?",
        "opcoes": {
            "a": "Ensinar uma receita de café da manhã para os passageiros da estação.",
            "b": "Recriar, por meio do ritmo repetitivo das sílabas, das aliterações e da onomatopeia, o barulho do trem andando nos trilhos.",
            "c": "Apresentar um relatório técnico sobre o preço do carvão mineral.",
            "d": "Mostrar que o eu lírico está com fome e quer descer na lanchonete.",
            "e": "Criticar o atraso dos ônibus urbanos nas grandes capitais."
        },
        "explicacao": "- **Etapa 1:** Percebe-se que a cadência repetida de 'café com pão' tem o mesmo compasso rítmico das rodas de ferro da locomotiva.\n- **Etapa 2:** A aliteração de /f/, /p/, /t/ e /q/ junto à onomatopeia 'tique-taque' imita acusticamente o movimento mecânico do trem.",
        "tag": "ritmo-imitativo-trem-de-ferro"
    },
    {
        "num": 49, "nivel": "dificil", "correta": "c",
        "enunciado": "Uma autora de 40 anos escreveu um poema em que a voz poética diz: 'Tenho sete anos, perdi meu dente da frente e guardei na caixinha esperando a fada'. Quem fala nesse poema?",
        "opcoes": {
            "a": "Uma dentista profissional dando orientações médicas em um posto de saúde.",
            "b": "A própria autora contando uma notícia real acontecida com ela ontem à tarde.",
            "c": "Um eu lírico infantil criado pela imaginação poética da autora para expressar a vivência de uma criança de sete anos.",
            "d": "Um jornalista cobrindo uma campanha de vacinação escolar.",
            "e": "Um narrador de crônica esportiva narrando um jogo de vôlei."
        },
        "explicacao": "- **Etapa 1:** Distingue-se a autora real (adulta de 40 anos) da voz construída dentro do texto.\n- **Etapa 2:** Identifica-se que quem fala no poema é o eu lírico ficcional de uma criança de sete anos vivendo a fantasia da troca do dente de leite.",
        "tag": "distincao-pratica-autora-vs-eu-lirico-infantil"
    },
    {
        "num": 50, "nivel": "dificil", "correta": "d",
        "enunciado": "Analise a quadra:\n'No silêncio da floresta (1)\nDorme o rio devagar, (2)\nA lua faz uma festa (3)\nPara a noite se enfeitar.' (4)\nAlém das rimas alternadas, quais duas personificações aparecem na estrofe?",
        "opcoes": {
            "a": "A floresta ter árvores altas e o rio ter água doce.",
            "b": "A palavra 'silêncio' ter três sílabas e a palavra 'lua' ter duas sílabas.",
            "c": "O uso do ponto final no quarto verso e da vírgula no segundo verso.",
            "d": "O rio 'dormir', a lua 'fazer uma festa' e a noite 'se enfeitar', que são ações humanas atribuídas à natureza.",
            "e": "A repetição de números estatísticos sobre o volume de água do rio."
        },
        "explicacao": "- **Etapa 1:** Localizam-se os elementos da natureza na quadra: o rio, a lua e a noite.\n- **Etapa 2:** Observa-se que 'dormir', 'fazer festa' e 'se enfeitar' são comportamentos humanos atribuídos poeticamente a seres inanimados (personificação).",
        "tag": "identificacao-multipla-personificacao-na-quadra"
    },
    {
        "num": 51, "nivel": "dificil", "correta": "e",
        "enunciado": "No verso 'Bate, bate, coração, dentro do peito apertado / Toda vez que o caminhão passa no portão fechado', onde ocorre uma rima INTERNA (dentro do próprio verso)?",
        "opcoes": {
            "a": "Entre as palavras 'bate' e 'dentro' no início da primeira linha.",
            "b": "Entre as palavras 'toda' e 'vez' no começo da segunda linha.",
            "c": "Não existe rima interna nem externa nesses dois versos.",
            "d": "Entre 'apertado' e 'coração' porque ambas têm quatro letras.",
            "e": "Entre 'caminhão' e 'portão' no interior do segundo verso (além de rimarem com 'coração' do primeiro verso)."
        },
        "explicacao": "- **Etapa 1:** Verifica-se que 'apertado' e 'fechado' fazem a rima externa no final dos dois versos.\n- **Etapa 2:** No meio dos versos, 'coração', 'caminhão' e 'portão' repetem a terminação '-ão' no interior das linhas, criando rima interna e reforçando a batida rítmica.",
        "tag": "identificacao-rima-interna"
    },
    {
        "num": 52, "nivel": "dificil", "correta": "a",
        "enunciado": "Examine os pares de palavras tirados de dois poemas:\nPar 1: 'aurora / fora'\nPar 2: 'estrela / menina'\nPar 3: 'pedra / serra'\nQual alternativa classifica corretamente os três pares quanto ao tipo de rima?",
        "opcoes": {
            "a": "O Par 1 é rima consoante (-ora); o Par 2 não rima (tônicas 'e' e 'i' diferentes); o Par 3 é rima toante (mesmas vogais 'e-a', consoantes diferentes).",
            "b": "Todos os três pares são rimas consoantes perfeitas.",
            "c": "O Par 1 é verso branco, o Par 2 é rima consoante e o Par 3 é onomatopeia.",
            "d": "Nenhum dos três pares apresenta semelhança de vogais ou consoantes.",
            "e": "O Par 3 é rima consoante porque 'd' e 'r' têm o mesmo som no dicionário."
        },
        "explicacao": "- **Etapa 1:** Em 'aurora/fora' há igualdade total de vogais e consoantes a partir da tônica (-ora = consoante); em 'estrela/menina' as vogais tônicas (/ê/ e /i/) não coincidem.\n- **Etapa 2:** Em 'pedra/serra', as vogais a partir da tônica são idênticas (é - a), mas as consoantes mudam (dr / rr), caracterizando rima toante.",
        "tag": "triangulacao-tipos-de-rima"
    },
    {
        "num": 53, "nivel": "dificil", "correta": "b",
        "enunciado": "Pedro escreveu na oficina de poesia:\n'O mar brilha lá fora (1)\nCom sua espuma de prata, (2)\nO vento sopra na mata (3)\nBeijando a luz da aurora.' (4)\nQual é o esquema de rimas que Pedro construiu nessa quadra?",
        "opcoes": {
            "a": "Emparelhado (AABB).",
            "b": "Interpolado ou oposto (ABBA: fora/aurora e prata/mata).",
            "c": "Alternado ou cruzado (ABAB).",
            "d": "Versos livres e brancos sem nenhuma rima.",
            "e": "Sextilha popular nordestina."
        },
        "explicacao": "- **Etapa 1:** Identifica-se a terminação do 1º verso ('fora' = A) que rima com o 4º verso ('aurora' = A).\n- **Etapa 2:** Identifica-se a terminação do 2º verso ('prata' = B) que rima com o 3º verso ('mata' = B), formando o esquema interpolado ABBA.",
        "tag": "reconhecimento-pratico-esquema-abba"
    },
    {
        "num": 54, "nivel": "dificil", "correta": "c",
        "enunciado": "No verso 'O relógio faz tic-tac, tic-tac, enquanto o tempo é um rio que corre sem voltar', quais dois recursos poéticos aparecem combinados?",
        "opcoes": {
            "a": "Linguagem científica denotativa e rubrica de iluminação teatral.",
            "b": "Gráfico de colunas e entrevista jornalística ao vivo.",
            "c": "Onomatopeia ('tic-tac' imitando o som do relógio) e metáfora ('o tempo é um rio' para expressar a passagem contínua das horas).",
            "d": "Abaixo-assinado reivindicatório e citação de lei federal.",
            "e": "Verso de duas palavras e estrofe de dez linhas."
        },
        "explicacao": "- **Etapa 1:** Reconhece-se em 'tic-tac' a onomatopeia que reproduz sonoramente o mecanismo do relógio.\n- **Etapa 2:** Na afirmação 'o tempo é um rio', identifica-se a metáfora que associa a passagem irreversível do tempo à correnteza das águas.",
        "tag": "combinacao-onomatopeia-e-metafora"
    },
    {
        "num": 55, "nivel": "dificil", "correta": "d",
        "enunciado": "Por que um poema escrito em versos livres e brancos (sem medida fixa de sílabas e sem rimas finais) continua sendo considerado um texto poético?",
        "opcoes": {
            "a": "Porque qualquer lista de supermercado sem rima vira automaticamente um soneto clássico.",
            "b": "Porque o autor usou letra cursiva e papel colorido para imprimir o texto.",
            "c": "Porque ele apresenta gráficos matemáticos e tabelas de pesquisa científica.",
            "d": "Porque constrói ritmo interno, imagens figuradas (conotativas), sonoridades (aliteração/assonância) e emoção pela escolha e posição das palavras.",
            "e": "Porque é proibido existir poesia com rimas na língua portuguesa atual."
        },
        "explicacao": "- **Etapa 1:** Compreende-se que a rima final e a métrica fixa são recursos tradicionais, mas não os únicos elementos da poesia.\n- **Etapa 2:** Mesmo em versos livres e brancos, a poesia se realiza pela musicalidade interna, pelas pausas dos versos, pelas metáforas e pela carga expressiva da linguagem.",
        "tag": "poeticidade-nos-versos-livres-e-brancos"
    },
    {
        "num": 56, "nivel": "dificil", "correta": "e",
        "enunciado": "Leia o trecho:\n'Boi, boi, boi,\nBoi da cara preta,\nPega essa criança\nQue tem medo de careta.'\nQual é o efeito da repetição da palavra 'boi' e do ritmo curto dessa cantiga popular?",
        "opcoes": {
            "a": "Assustar os adultos com informações econômicas sobre a criação de gado.",
            "b": "Explicar cientificamente a visão noturna dos mamíferos do campo.",
            "c": "Transformar a cantiga em um requerimento formal para a secretaria da escola.",
            "d": "Criar um soneto de quatorze versos com linguagem difícil.",
            "e": "Criar um balanço rítmico suave e repetitivo (com assonância em 'oi' e aliteração do /b/) que embala o sono da criança."
        },
        "explicacao": "- **Etapa 1:** Observa-se a repetição cadenciada de 'Boi, boi, boi' no primeiro verso, que funciona como um balanço musical.\n- **Etapa 2:** O ritmo curto da quadra popular e a rima entre 'preta' e 'careta' conferem musicalidade afetiva própria das cantigas de ninar.",
        "tag": "analise-ritmica-cantiga-popular"
    },
    {
        "num": 57, "nivel": "dificil", "correta": "a",
        "enunciado": "Mariana quer transformar a frase informativa 'A biblioteca tem muitos livros interessantes para viajar na imaginação' em uma metáfora poética. Qual verso realiza essa transformação?",
        "opcoes": {
            "a": "'A biblioteca é um porto de navios de papel prontos para navegar pelos mares da imaginação.'",
            "b": "'A biblioteca abre das oito horas da manhã até as cinco horas da tarde de segunda a sexta.'",
            "c": "'Os livros da biblioteca parecem navios de papel quando lemos na sala.'",
            "d": "'Precisamos devolver os livros da biblioteca dentro do prazo de sete dias.'",
            "e": "'Quantos livros existem nas prateleiras da biblioteca da nossa escola?'"
        },
        "explicacao": "- **Etapa 1:** Descartam-se as alternativas informativas/denotativas (b, d, e) e a comparação explícita com o verbo 'parecem' (c).\n- **Etapa 2:** Na alternativa 'a', a biblioteca é afirmada diretamente como 'um porto de navios de papel', construindo uma metáfora poética.",
        "tag": "transformacao-frase-em-metafora-poetica"
    },
    {
        "num": 58, "nivel": "dificil", "correta": "b",
        "enunciado": "Em um poema visual chamado 'Caracol', o texto começa no centro da folha e vai girando em espiral até a borda: 'Devagar... devagarinho... carrego minha casa pelo caminho'. Como forma e conteúdo se unem?",
        "opcoes": {
            "a": "A forma em espiral contradiz o tema, pois caracóis andam apenas em linhas retas.",
            "b": "O desenho em espiral reproduz a concha do caracol e obriga o leitor a girar a folha lentamente, sentindo na leitura o ritmo vagaroso do animal.",
            "c": "O formato circular serve apenas para economizar tinta da caneta na hora de imprimir.",
            "d": "O poema deixa de ter palavras e passa a ser apenas uma fotografia científica.",
            "e": "O texto vira uma notícia esportiva sobre corridas de velocidade na pista."
        },
        "explicacao": "- **Etapa 1:** Analisa-se a dimensão gráfica: a linha em espiral imita o formato da concha ('casa') do caracol.\n- **Etapa 2:** Analisa-se a experiência de leitura: acompanhar o giro da espiral desacelera o olhar do leitor, harmonizando-se com 'devagar... devagarinho'.",
        "tag": "relacao-forma-conteudo-poema-visual-caracol"
    },
    {
        "num": 59, "nivel": "dificil", "correta": "c",
        "enunciado": "Observe os versos:\n'Lá longe a onda rola, a onda tomba, a onda ronca no mar.'\nComo a assonância das vogais nasais ('on') somada às palavras 'rola, tomba, ronca' contribui para o sentido do verso?",
        "opcoes": {
            "a": "Descreve o barulho agudo de um passarinho cantando no galho da árvore.",
            "b": "Mostra que o mar está completamente seco e sem nenhuma gota de água.",
            "c": "Cria uma sonoridade grave e cheia que imita o movimento pesado e o estrondo das ondas quebrando na praia.",
            "d": "Informa a temperatura exata da água para os banhistas no verão.",
            "e": "Substitui o sentido poético por uma regra de pontuação sobre o uso de aspas."
        },
        "explicacao": "- **Etapa 1:** Identifica-se a repetição da vogal nasal fechada /õ/ ('longe', 'onda', 'tomba', 'ronca').\n- **Etapa 2:** Esse som grave e prolongado, aliado ao ritmo triplo das ações da onda, sugere acusticamente o volume e o barulho profundo do mar.",
        "tag": "efeito-assonancia-nasal-ondas-do-mar"
    },
    {
        "num": 60, "nivel": "dificil", "correta": "d",
        "enunciado": "Lucas escreveu um poema com três estrofes: a 1ª tem 2 versos (AABB não cabe), a 2ª tem 3 versos e a 3ª tem 4 versos. Como se classificam, na ordem, as três estrofes que Lucas criou?",
        "opcoes": {
            "a": "Quarteto, terceto e dístico.",
            "b": "Sextilha, quintilha e oitava.",
            "c": "Soneto, cordel e caligrama.",
            "d": "Dístico (2 versos), terceto (3 versos) e quadra ou quarteto (4 versos).",
            "e": "Três parágrafos de prosa jornalística."
        },
        "explicacao": "- **Etapa 1:** Conta-se a quantidade de versos de cada bloco na ordem apresentada: 2 versos na primeira, 3 na segunda e 4 na terceira.\n- **Etapa 2:** Aplica-se a nomenclatura estrófica correspondente: dístico (2), terceto (3) e quadra/quarteto (4).",
        "tag": "classificacao-sequencial-estrofes"
    }
]

def format_question(q):
    num_str = f"{q['num']:02d}"
    tag_line = f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: EF35LP23 | dificuldade: {q['nivel']} | objeto: poesia-formas-estroficas-recursos-sonoros -->"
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
    content.append("- CANDIDO, Antonio. O Estudo Analítico do Poema. 6. ed. São Paulo: Associação Editorial Humanitas, 2006.")
    content.append("- GOLDSTEIN, Norma. Versos, Sons, Ritmos. 14. ed. São Paulo: Ática, 2006.")
        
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

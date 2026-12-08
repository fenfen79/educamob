# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 03: Morfologia I: Substantivos, Adjetivos e Relações de Concordância
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-03-morfologia-substantivos-adjetivos\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef05lp05-substantivos-adjetivos-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

OBJETO_SLUG = "morfologia-substantivos-adjetivos-concordancia-nominal"
HAB = "EF05LP05"

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "A classe de palavras que dá nome aos seres vivos, objetos, lugares, sentimentos e ações é chamada de:",
        "a": "Substantivo.",
        "b": "Verbo no infinitivo.",
        "c": "Preposição essencial.",
        "d": "Ponto de exclamação.",
        "e": "Pronome oblíquo átono.",
        "res": "Alternativa (A). O substantivo é a classe gramatical variável responsável por nomear todos os seres e noções do mundo."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Quando um substantivo nomeia um ser específico de forma individual, sendo escrito com letra maiúscula, ele é:",
        "a": "Substantivo comum.",
        "b": "Substantivo próprio.",
        "c": "Adjetivo explicativo.",
        "d": "Pronome indefinido.",
        "e": "Locução adverbial.",
        "res": "Alternativa (B). O substantivo próprio individualiza um ser em sua espécie (ex: Curitiba, Lucas, Rio Amazonas)."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Substantivos que nomeiam sentimentos e qualidades que dependem de alguém para existir, como alegria e bondade, são:",
        "a": "Coletivos numéricos.",
        "b": "Substantivos primitivos.",
        "c": "Substantivos abstratos.",
        "d": "Substantivos compostos.",
        "e": "Adjetivos pátrios.",
        "res": "Alternativa (C). Substantivos abstratos designam sentimentos, qualidades ou ações que não possuem existência física autônoma."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Qual dos termos a seguir é um exemplo clássico de substantivo composto formado por duas palavras unidas com hífen?",
        "a": "Maresia forte da praia.",
        "b": "Pedregulho solto na estrada.",
        "c": "Floricultura florida.",
        "d": "Guarda-chuva aberto no temporal.",
        "e": "Livraria cheia de crianças.",
        "res": "Alternativa (D). 'Guarda-chuva' é um substantivo composto formado pela união de dois radicais interligados por hífen."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "O substantivo comum que, mesmo estando no singular, indica um conjunto estruturado de seres da mesma espécie é o:",
        "a": "Substantivo derivado.",
        "b": "Adjetivo uniforme.",
        "c": "Pronome pessoal reto.",
        "d": "Substantivo abstrato.",
        "e": "Substantivo coletivo.",
        "res": "Alternativa (E). Substantivo coletivo designa um conjunto ou agrupamento de seres da mesma espécie (ex: cardume, enxame)."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Qual substantivo coletivo designa um conjunto ordenado de estrelas no céu noturno?",
        "a": "Constelação.",
        "b": "Arquipélago.",
        "c": "Alcateia.",
        "d": "Cardume.",
        "e": "Pinacoteca.",
        "res": "Alternativa (A). Constelação é o coletivo que representa um conjunto de estrelas visíveis no espaço celeste."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Ao falarmos de animais como a cobra e o jacaré, que necessitam das palavras macho ou fêmea para marcar o sexo, temos:",
        "a": "Substantivos sobrecomuns.",
        "b": "Substantivos epicenos.",
        "c": "Substantivos biformes flexíveis.",
        "d": "Substantivos comuns de dois gêneros.",
        "e": "Adjetivos compostos.",
        "res": "Alternativa (B). Substantivos epicenos têm uma só forma para o animal, distinguindo o sexo pelas palavras macho e fêmea."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Palavras como a criança, a testemunha e a vítima, que usam um único artigo para homens e mulheres, são chamadas de:",
        "a": "Substantivos biformes.",
        "b": "Adjetivos pátrios.",
        "c": "Substantivos sobrecomuns.",
        "d": "Substantivos próprios.",
        "e": "Substantivos epicenos.",
        "res": "Alternativa (C). Substantivos sobrecomuns possuem apenas uma forma e um só gênero gramatical para referir-se a homens e mulheres."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "No caso de o estudante e a estudante, o substantivo não muda e o gênero é marcado apenas pelo artigo. Essa classe é:",
        "a": "Substantivo epiceno.",
        "b": "Substantivo sobrecomum.",
        "c": "Substantivo abstrato derivado.",
        "d": "Substantivo comum de dois gêneros.",
        "e": "Locução adjetiva restritiva.",
        "res": "Alternativa (D). Os substantivos comuns de dois gêneros mantêm a forma idêntica, diferenciando o gênero pelo artigo (o/a estudante)."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "A classe de palavras variável que se junta ao substantivo para caracterizá-lo, atribuindo-lhe qualidade ou estado, é o:",
        "a": "Artigo definido.",
        "b": "Pronome demonstrativo.",
        "c": "Numeral multiplicativo.",
        "d": "Substantivo próprio.",
        "e": "Adjetivo.",
        "res": "Alternativa (E). O adjetivo é a classe de palavras que qualifica, caracteriza ou delimita o substantivo a que se refere."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Qual das palavras destacadas a seguir desempenha o papel de adjetivo caracterizador na oração?",
        "a": "O garoto esperto respondeu à pergunta.",
        "b": "O garoto correu para a escola.",
        "c": "O garoto comeu uma maçã vermelha.",
        "d": "O garoto guardou o caderno novo.",
        "e": "O garoto acordou bem cedo hoje.",
        "res": "Alternativa (A). Na oração 'O garoto esperto respondeu à pergunta', a palavra 'esperto' atua como adjetivo caracterizador de garoto."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Adjetivos que indicam a procedência geográfica, país, estado ou cidade de onde alguém ou algo veio são chamados de:",
        "a": "Adjetivos explicativos.",
        "b": "Adjetivos pátrios ou gentílicos.",
        "c": "Adjetivos compostos invariáveis.",
        "d": "Substantivos primitivos.",
        "e": "Pronomes de tratamento.",
        "res": "Alternativa (B). Adjetivos pátrios ou gentílicos expressam a nacionalidade ou a origem geográfica de pessoas e produtos."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Uma expressão formada por preposição e substantivo com valor equivalente ao de um adjetivo (como amor de mãe) é uma:",
        "a": "Frase exclamativa de tempo.",
        "b": "Conjunção explicativa.",
        "c": "Locução adjetiva.",
        "d": "Flexão de superlativo.",
        "e": "Forma verbal de particípio.",
        "res": "Alternativa (C). Locução adjetiva é o conjunto de duas ou mais palavras que equivale funcionalmente a um adjetivo (amor de mãe = materno)."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Qual adjetivo erudito corresponde perfeitamente ao sentido da locução adjetiva 'água de chuva'?",
        "a": "Água solar.",
        "b": "Água marinha.",
        "c": "Água noturna.",
        "d": "Água pluvial.",
        "e": "Água fluvial.",
        "res": "Alternativa (D). A locução 'de chuva' corresponde ao adjetivo 'pluvial' (água pluvial = água procedente das chuvas)."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Qual é a regra geral da concordância nominal na língua portuguesa?",
        "a": "O substantivo deve sempre terminar com a letra S no início.",
        "b": "Os artigos não precisam concordar com o sujeito.",
        "c": "O adjetivo deve ficar sempre no masculino singular.",
        "d": "Os numerais mudam de forma conforme o verbo.",
        "e": "O adjetivo concorda em gênero e número com o substantivo.",
        "res": "Alternativa (E). Na concordância nominal, adjetivos, artigos e pronomes ajustam-se ao gênero e número do substantivo que acompanham."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Na frase: 'As alunas dedicadas resolveram as provas difíceis', todos os termos do sintagma concordam no:",
        "a": "Gênero feminino e número plural.",
        "b": "Gênero masculino e número singular.",
        "c": "Gênero neutro com pronome oblíquo.",
        "d": "Gênero masculino plural apenas.",
        "e": "Tempo pretérito imperfeito.",
        "res": "Alternativa (A). Em 'As alunas dedicadas', artigo, substantivo e adjetivo estão em perfeita harmonia no feminino plural."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Qual é a forma correta do plural do substantivo rapaz, que termina na consoante Z?",
        "a": "Rapazes com acento agudo.",
        "b": "Rapazes com a terminação -es.",
        "c": "Rapais com a letra I no meio.",
        "d": "Rapazos com vogal trocada.",
        "e": "Rapazis com a terminação -is.",
        "res": "Alternativa (B). Substantivos terminados na consoante Z formam o plural com o acréscimo de -es (rapaz -> rapazes; cruz -> cruzes)."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Substantivos terminados em -M, como jardim e álbum, formam o plural substituindo o M por:",
        "a": "Apenas a letra S final.",
        "b": "A terminação -ão com til.",
        "c": "O dígrafo nasal -NS.",
        "d": "A letra Z sem vogal.",
        "e": "Dois L na última sílaba.",
        "res": "Alternativa (C). Palavras terminadas em M formam o plural trocando essa consoante por -ns (jardim -> jardins; álbum -> álbuns)."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Qual é o plural correto do substantivo cidadão, seguindo a regra culta da língua?",
        "a": "Cidadões com a terminação -ões.",
        "b": "Cidadães com a terminação -ães.",
        "c": "Cidadons com a consoante N.",
        "d": "Cidadãos com o simples acréscimo de S.",
        "e": "Cidadãos com acento circunflexo.",
        "res": "Alternativa (D). O plural do substantivo cidadão é cidadãos, obtido pelo acréscimo regular da terminação S ao final."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Sobre a palavra 'menos', muito utilizada em comparações, qual é a regra gramatical de seu uso?",
        "a": "Pode variar para 'menas' diante de palavras femininas.",
        "b": "Deve concordar com o plural virando 'menoses'.",
        "c": "É um adjetivo pátrio que recebe acento circunflexo.",
        "d": "Exige que o substantivo fique no tempo futuro.",
        "e": "É uma palavra invariável; a forma 'menas' não existe.",
        "res": "Alternativa (E). A palavra 'menos' é estritamente invariável; a forma *menas* não existe na norma culta da Língua Portuguesa."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Em um texto médico lemos: 'O socorrista atendeu a vítima com atenção. Ela estava ferida.' Sobre a palavra vítima:",
        "a": "É substantivo sobrecomum feminino, mesmo que a pessoa atendida seja homem.",
        "b": "Deveria mudar para 'o vítima' caso o paciente fosse do sexo masculino.",
        "c": "É um adjetivo que caracteriza o médico que fez o socorro.",
        "d": "Funciona como substantivo coletivo de várias pessoas feridas.",
        "e": "Classifica-se como substantivo epiceno de animais da floresta.",
        "res": "Alternativa (A). 'Vítima' é substantivo sobrecomum com gênero feminino fixo; adjetivos e artigos concordam no feminino (a vítima ferida)."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Considere o sintagma 'aquelas duas canetas azuis'. Qual palavra exerce o papel de núcleo dessa estrutura?",
        "a": "A palavra 'aquelas' por vir na frente.",
        "b": "O substantivo 'canetas' em torno do qual giram os outros termos.",
        "c": "O numeral 'duas' que indica quantidade exata.",
        "d": "O adjetivo 'azuis' que dá a cor da tinta.",
        "e": "Nenhuma das palavras atua como centro do grupo.",
        "res": "Alternativa (B). O núcleo do sintagma nominal é o substantivo 'canetas'; os demais termos (aquelas, duas, azuis) são satélites concordantes."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Na oração 'Comprei um casaco e um chapéu novos', por que o adjetivo 'novos' foi flexionado no masculino plural?",
        "a": "Porque o adjetivo concorda apenas com a palavra casaco.",
        "b": "Porque substantivos masculinos nunca aceitam singular.",
        "c": "Porque qualifica dois substantivos masculinos ligados por conjunção.",
        "d": "Porque a palavra chapéu exige plural com a letra Z.",
        "e": "Porque o adjetivo novos é uma palavra invariável na língua.",
        "res": "Alternativa (C). Ao qualificar dois ou mais substantivos masculinos no singular, o adjetivo vai preferencialmente para o masculino plural."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Em 'Encontramos belas flores e jardins durante o passeio', por que o adjetivo anteposto ficou no feminino plural?",
        "a": "Porque o adjetivo concorda com a palavra mais distante da frase.",
        "b": "Porque jardins é uma palavra feminina na norma culta.",
        "c": "Porque o substantivo flores é o único termo importante.",
        "d": "Porque, quando anteposto, o adjetivo concorda com o substantivo mais próximo.",
        "e": "Porque palavras no plural não obedecem a regras gramaticais.",
        "res": "Alternativa (D). Quando o adjetivo precede múltiplos substantivos, a preferência da norma culta é concordar com o mais próximo (belas flores)."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Ao comparar os plurais pães, leões e irmãos, o que explica a existência de três terminações diferentes para palavras em -ão?",
        "a": "Erros de escrita cometidos pelos poetas no passado.",
        "b": "A quantidade de sílabas que cada palavra apresenta.",
        "c": "A presença de consoantes mudas na raiz de cada uma.",
        "d": "A vontade de cada pessoa em falar de um jeito diferente.",
        "e": "A evolução histórica distinta das terminações vindas do latim.",
        "res": "Alternativa (E). As três terminações plurais de palavras em -ão (-ões, -ães, -ãos) derivam de diferentes terminações do latim."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Quem nasce no Estado do Rio de Janeiro é fluminense, e quem nasce na cidade do Rio é carioca. Esses adjetivos são:",
        "a": "Adjetivos pátrios ou gentílicos.",
        "b": "Substantivos próprios com letra minúscula.",
        "c": "Locuções adverbiais de lugar.",
        "d": "Substantivos sobrecomuns de regiões.",
        "e": "Palavras compostas com hífen invisível.",
        "res": "Alternativa (A). Fluminense e carioca são adjetivos pátrios (gentílicos), indicando origem geográfica no estado e na capital, respectivamente."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Na expressão 'olhar de anjo', a locução adjetiva 'de anjo' pode ser perfeitamente substituída por qual adjetivo?",
        "a": "Olhar celestial.",
        "b": "Olhar angelical.",
        "c": "Olhar brilhante.",
        "d": "Olhar solar.",
        "e": "Olhar sereno.",
        "res": "Alternativa (B). A locução adjetiva 'de anjo' equivale morfologicamente ao adjetivo 'angelical' (olhar de anjo = olhar angelical)."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Em 'A alcateia fugiu rapidamente para a mata fechada', qual é o número gramatical do sujeito da oração?",
        "a": "Plural, porque alcateia significa vários lobos reunidos.",
        "b": "Neutro, porque se refere a animais selvagens da serra.",
        "c": "Singular, pois a palavra 'alcateia' é um coletivo no singular.",
        "d": "Plural composto com concordância facultativa no verbo.",
        "e": "Indefinido, pois não sabemos quantos lobos estavam lá.",
        "res": "Alternativa (C). 'Alcateia' é substantivo coletivo grafado na forma singular; logo, o sujeito gramatical é singular (a alcateia fugiu)."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Analise a frase: 'Ele é um amigão do peito'. O aumentativo 'amigão' expressa fundamentalmente qual ideia?",
        "a": "Que o amigo tem altura física gigantesca.",
        "b": "Que o amigo é uma pessoa muito pesada na balança.",
        "c": "Que o amigo mora em uma casa com muitos cômodos.",
        "d": "Um valor afetivo de carinho, apreço e admiração sincera.",
        "e": "Uma crítica disfarçada ao comportamento do colega.",
        "res": "Alternativa (D). Os graus aumentativo e diminutivo frequentemente assumem valor expressivo de afeto (amigão) ou ternura/ironia (casinha)."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "Em 'O jornalista dedicado entrevistou a pianista famosa', como o gênero foi identificado nas palavras jornalista e pianista?",
        "a": "Pela troca da letra final A por uma consoante.",
        "b": "Pela terminação -oso nos substantivos analisados.",
        "c": "Pela presença de um hífen separando as sílabas.",
        "d": "Pelo significado das profissões no dicionário.",
        "e": "Pelos artigos (o/a) e adjetivos determinantes concordantes.",
        "res": "Alternativa (E). Substantivos comuns de dois gêneros definem seu gênero através dos artigos (o/a) e adjetivos adjacentes (dedicado/famosa)."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Qual dos pares a seguir apresenta um substantivo primitivo e seu respectivo substantivo derivado correto?",
        "a": "Livro e livraria.",
        "b": "Mesa e cadeira.",
        "c": "Janela e porta.",
        "d": "Sol e lua.",
        "e": "Caderno e caneta.",
        "res": "Alternativa (A). 'Livro' é primitivo (base primária) e 'livraria' é derivado por acréscimo de sufixo indicador de estabelecimento."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Ao reunir dois sujeitos de gêneros distintos em 'Lucas e Mariana são estudiosos', qual critério gramatical orienta a terminação do adjetivo?",
        "a": "Porque a palavra menina atrai o gênero masculino.",
        "b": "Porque qualificou substantivos de gêneros diferentes juntos.",
        "c": "Porque o adjetivo estudiosos é invariável no idioma.",
        "d": "Porque a palavra menino apareceu primeiro na oração.",
        "e": "Porque houve uma falha de digitação na concordância.",
        "res": "Alternativa (B). Quando o adjetivo pós-posto qualifica dois ou mais substantivos de gêneros diferentes, vai para o masculino plural."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Identifique a opção em que todos os substantivos são uniformes do tipo sobrecomum (uma só forma para ambos os sexos):",
        "a": "Gato, cachorro e cavalo.",
        "b": "O estudante, o pianista e o dentista.",
        "c": "A testemunha, a vítima e o indivíduo.",
        "d": "A cobra macho, o jacaré e a pulga.",
        "e": "Menino, professor e diretor.",
        "res": "Alternativa (C). 'Testemunha', 'vítima' e 'indivíduo' são sobrecomuns, mantendo gênero e artigo fixos para homens e mulheres."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "A frase: 'Havia menos pessoas na fila da cantina' está correta segundo a norma padrão culta porque:",
        "a": "Deveria ter sido usada a palavra 'menas' no feminino.",
        "b": "A palavra pessoas exige concordância no tempo passado.",
        "c": "Faltou colocar a palavra fila no grau diminutivo.",
        "d": "A palavra 'menos' é invariável em gênero e número.",
        "e": "A palavra cantina é um substantivo próprio da escola.",
        "res": "Alternativa (D). A forma correta é 'menos pessoas', pois 'menos' não flexiona para o gênero feminino (*menas* é desvio gramatical)."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Em 'Luz do sol' e 'luz solar', qual é a relação de sentido e função entre as duas expressões destacadas?",
        "a": "A primeira é um verbo e a segunda é um pronome pessoal.",
        "b": "A primeira está errada e a segunda é a única permitida.",
        "c": "As duas expressões possuem significados completamente opostos.",
        "d": "A segunda expressão perdeu todo o sentido na escrita.",
        "e": "'Do sol' é locução adjetiva equivalente ao adjetivo 'solar'.",
        "res": "Alternativa (E). 'Do sol' (preposição de + substantivo sol) atua como locução adjetiva equivalente ao adjetivo correspondente 'solar'."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Qual dos seguintes substantivos forma o plural com a terminação -ãos, mantendo a regra regular de acréscimo de S?",
        "a": "Irmão (irmãos).",
        "b": "Leão (leões).",
        "c": "Pão (pães).",
        "d": "Balão (balões).",
        "e": "Capitão (capitães).",
        "res": "Alternativa (A). O plural de irmão é irmãos (-ãos), enquanto leão faz leões (-ões) e pão/capitão fazem pães/capitães (-ães)."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Na oração 'A bióloga resgatou a onça macho no pantanal', a palavra 'macho' foi empregada para:",
        "a": "Mudar o gênero gramatical da palavra onça para masculino.",
        "b": "Especificar o sexo biológico do substantivo epiceno 'onça'.",
        "c": "Transformar o animal em um substantivo sobrecomum.",
        "d": "Indicar que a onça estava acompanhada de filhotes.",
        "e": "Formar um substantivo coletivo de felinos selvagens.",
        "res": "Alternativa (B). Em substantivos epicenos (como onça e jacaré), os termos 'macho' e 'fêmea' indicam o sexo biológico do espécime."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Analise: 'Aquele rapaz comprou dois pastéis deliciosos'. A terminação do plural da palavra 'pastéis' ocorreu porque:",
        "a": "Substantivos terminados em L são sempre invariáveis.",
        "b": "O plural substituiu a letra S por uma consoante nasal.",
        "c": "Oxítonas terminadas em -el trocam a consoante L por -is.",
        "d": "A palavra pastel veio da língua espanhola sem flexão.",
        "e": "O adjetivo deliciosos obrigou a troca de todas as letras.",
        "res": "Alternativa (C). Palavras oxítonas terminadas em -el trocam a consoante L pelo dígrafo vocálico -éis com acento agudo (pastel -> pastéis)."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Em 'Ela usava uma blusa e uma saia amarela', a concordância da palavra 'amarela' foi estabelecida:",
        "a": "De forma errada, pois deveria estar no plural masculino.",
        "b": "Com a palavra blusa, que é a primeira da frase.",
        "c": "No grau aumentativo analítico de intensidade.",
        "d": "Por atração com o substantivo feminino mais próximo (saia).",
        "e": "Com o pronome pessoal reto que inicia a oração.",
        "res": "Alternativa (D). Quando posposto a dois substantivos de mesmo gênero, o adjetivo pode concordar no plural ou com o mais próximo (saia amarela)."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Por que o substantivo 'fogo' em 'o fogo queimou a lenha' é classificado gramaticalmente como concreto?",
        "a": "Porque o fogo é um sentimento que nasce no coração.",
        "b": "Porque a palavra fogo tem apenas quatro letras escritas.",
        "c": "Porque depende de uma pessoa bondosa para ser aceso.",
        "d": "Porque não podemos vê-lo nem senti-lo na natureza.",
        "e": "Porque nomeia uma realidade do mundo físico com existência própria.",
        "res": "Alternativa (E). 'Fogo' é substantivo concreto porque designa um elemento ou fenômeno da matéria com existência física independente."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Em um texto sobre cidadania estava escrito: 'Todos os cidadões têm direitos iguais'. Como corrigir o desvio de concordância?",
        "a": "Substituir 'cidadões' por 'cidadãos', mantendo o plural correto em -ãos.",
        "b": "Escrever 'cidadães' com o sufixo -ães dos substantivos antigos.",
        "c": "Mudar a frase para o singular escrevendo 'cada cidadão tem'.",
        "d": "Trocar o substantivo por 'cidadãozes' com acréscimo de Z.",
        "e": "Manter 'cidadões' e colocar o verbo ter sem acento circunflexo.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A palavra 'cidadão' é paroxítona e forma seu plural histórico no português pelo padrão regular de acréscimo de S.\n\n- **Etapa 2:** A forma *cidadões* é um desvio morfológico clássico; a única flexão culta reconhecida é 'cidadãos'."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Em uma notícia policial: 'O homem foi o testemunha chave do crime.' Qual é o erro morfológico presente na oração?",
        "a": "A palavra crime deveria estar no grau aumentativo sintético.",
        "b": "O termo 'testemunha' é sobrecomum feminino, exigindo o artigo 'a'.",
        "c": "A palavra chave deveria ser substituída por um adjetivo pátrio.",
        "d": "O verbo ser deveria ter sido conjugado no tempo futuro do indicativo.",
        "e": "O substantivo homem não aceita concordância com adjetivos.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O vocábulo 'testemunha' classifica-se como substantivo sobrecomum de gênero feminino imutável.\n\n- **Etapa 2:** Mesmo referindo-se a um indivíduo do sexo masculino, o gênero gramatical não se altera: o correto é 'a testemunha'."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Ao descrever uma paisagem: 'Comprei belos _____ e _____ para decorar a varanda.' Como completar com casa e jardim anteposto?",
        "a": "Casas e jardins, forçando o adjetivo belos a concordar com casas.",
        "b": "Jardim e casa, sem respeitar a pluralidade indicada em belos.",
        "c": "Jardins e casas, pois o adjetivo masculino plural concorda com jardins.",
        "d": "Casas e jardim, deixando o segundo termo sem determinante.",
        "e": "Flor e vaso, trocando completamente as palavras do texto.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O adjetivo 'belos' encontra-se anteposto no gênero masculino plural.\n\n- **Etapa 2:** Para respeitar a atração do elemento imediato, o substantivo vizinho deve ser masculino plural: 'belos jardins e casas'."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Na fala: 'Hoje havia menas alunas na aula de ciências', qual é a inadequação gramatical segundo a norma padrão?",
        "a": "A palavra alunas deveria estar flexionada no singular.",
        "b": "A palavra ciências deveria ser substituída por física.",
        "c": "O verbo haver deveria concordar no plural com as alunas.",
        "d": "A palavra 'menos' é invariável e nunca assume a forma 'menas'.",
        "e": "Faltou colocar o pronome demonstrativo antes de alunas.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A palavra 'menos' desempenha papel de modificador quantificador invariável em gênero e número.\n\n- **Etapa 2:** Não existe flexão feminina para esse vocábulo; a formulação culta correta é 'menos alunas'."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Em 'A manada de elefantes destruíram a cerca da fazenda', qual é o problema de concordância com o substantivo coletivo?",
        "a": "O substantivo fazenda deveria estar no grau diminutivo.",
        "b": "A palavra elefantes deveria estar antes de manada na frase.",
        "c": "O substantivo cerca deveria ir para o plural cercas.",
        "d": "Deveria ter sido usada a palavra alcateia no lugar de manada.",
        "e": "O verbo deve concordar com o núcleo singular do sujeito: 'destruiu'.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O núcleo do sujeito gramatical é o substantivo coletivo 'manada', que se encontra na forma singular.\n\n- **Etapa 2:** O verbo deve concordar em número com esse núcleo singular: 'A manada de elefantes destruiu a cerca'."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "No anúncio de jornal: 'Vende-se camisa e calça _____.' Para qualificar ambas as peças no plural masculino, como grafar?",
        "a": "Novos (masculino plural engloba termos de gêneros diferentes).",
        "b": "Novas (feminino plural concordando apenas com camisa).",
        "c": "Novo (singular concordando com a palavra calça).",
        "d": "Nova (singular concordando atrativamente com camisa).",
        "e": "Novinho (diminutivo sintático sem flexão de gênero).",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Temos substantivos de gêneros diferentes (o substantivo calça e o substantivo paletó/calçado, ou camisa e calça com gênero comum).\n\n- **Etapa 2:** Na regra geral da concordância com substantivos coordenados, o plural masculino 'novos' abrange o conjunto."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Considere o adjetivo pátrio daquele que nasce no Estado de São Paulo e daquele que nasce na Capital. Quais são eles?",
        "a": "Paulistano (para o Estado) e paulista (para a Capital).",
        "b": "Paulista (para o Estado) e paulistano (para a Capital).",
        "c": "Carioca (para o Estado) e fluminense (para a Capital).",
        "d": "Paulista (para ambos os locais sem nenhuma diferença).",
        "e": "Bandeirante (para a Capital) e paulistano (para o Estado).",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A tradição dos gentílicos paulistas distingue quem nasce no território estadual de quem nasce no município da capital.\n\n- **Etapa 2:** Quem nasce no Estado de São Paulo é 'paulista'; quem nasce no Município de São Paulo (capital) é 'paulistano'."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Ao substituir as expressões em destaque: 'tratamento de fígado' e 'amor de pai', quais adjetivos eruditos devem ser usados?",
        "a": "Tratamento estomacal e amor fraterno.",
        "b": "Tratamento renal e amor materno.",
        "c": "Tratamento hepático e amor paterno.",
        "d": "Tratamento cardíaco e amor angelical.",
        "e": "Tratamento pulmonar e amor filial.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** A locução 'de fígado' provém da raiz grega hepar, correspondendo ao adjetivo erudito 'hepático'.\n\n- **Etapa 2:** A locução 'de pai' provém do latim pater, correspondendo ao adjetivo 'paterno'."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Analise a lista: amor, dor, pedra e beleza. Quais desses substantivos são abstratos e por qual critério conceitual?",
        "a": "Apenas pedra, porque tem dureza física comprovada.",
        "b": "Todos são concretos, pois podemos senti-los e vê-los.",
        "c": "Apenas dor e pedra, porque causam sensações ruins.",
        "d": "Amor, dor e beleza, pois necessitam de um ser para se manifestarem.",
        "e": "Nenhum é abstrato, pois todos constam nos dicionários.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Sentimentos (amor), sensações físicas (dor) e qualidades estéticas (beleza) não têm corpo físico independente.\n\n- **Etapa 2:** Dependem obrigatoriamente de um indivíduo que os experimente ou avalie, enquadrando-se como substantivos abstratos."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "No sintagma 'aquelas duas pequenas raposas velozes', como se classificam morfologicamente as palavras pequenas e velozes?",
        "a": "Substantivos próprios primitivos no singular.",
        "b": "Pronomes demonstrativos que substituem raposas.",
        "c": "Numerais cardinais que contam os animais.",
        "d": "Verbos transitivos no tempo pretérito perfeito.",
        "e": "Adjetivos restritivos concordando com o núcleo raposas.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O núcleo do sintagma nominal é o substantivo comum 'raposas', flexionado no feminino plural.\n\n- **Etapa 2:** Os termos 'pequenas' e 'velozes' atuam como adjetivos qualificadores, concordando em gênero e número com o núcleo."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Em uma frase lemos: 'O guarda socorreu o jacaré fêmea no lago'. Por que a palavra jacaré não virou jacaroa?",
        "a": "Porque 'jacaré' é substantivo epiceno, que não muda o final da palavra.",
        "b": "Porque a palavra jacaré veio do francês e não tem feminino.",
        "c": "Porque o guarda cometeu um erro de fala ao identificar o bicho.",
        "d": "Porque palavras da natureza não possuem gênero gramatical.",
        "e": "Porque o feminino de jacaré é uma palavra proparoxítona secreta.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Determinadas espécies animais pertencem à categoria dos substantivos uniformes epicenos.\n\n- **Etapa 2:** Não possuem terminação feminina mórfica; a indicação de sexo faz-se com o acréscimo das palavras 'macho' ou 'fêmea'."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Ao passar para o plural os substantivos capitão, pão e leão, qual alternativa apresenta as formas corretas?",
        "a": "Capitãos, pãos e leãos com a terminação -ãos.",
        "b": "Capitães, pães e leões com suas terminações históricas.",
        "c": "Capitões, pões e leães misturando as terminações.",
        "d": "Capitãozes, pãozinhos e leãozões no aumentativo.",
        "e": "Capitães, pãos e leões com duas formas corretas apenas.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A evolução fonética a partir do latim consagrou plurais distintos para cada um desses étimos.\n\n- **Etapa 2:** Capitão flexiona-se em capitães; pão flexiona-se em pães; e leão flexiona-se no plural majoritário leões."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "No diálogo: 'O dentista atendeu a jovem paciente com carinho', como identificar o gênero da palavra paciente?",
        "a": "Pelo tamanho da palavra na linha do caderno.",
        "b": "Pela consoante P que indica substantivo masculino.",
        "c": "Pelo artigo feminino 'a' e pelo adjetivo 'jovem' associados.",
        "d": "Pela regra de que todo paciente é do sexo feminino.",
        "e": "Pelo fato de ser uma palavra proparoxítona acentuada.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** 'Paciente' classifica-se como substantivo comum de dois gêneros, mantendo a mesma forma para homens e mulheres.\n\n- **Etapa 2:** O gênero feminino é identificado de maneira inequívoca pela presença do artigo definido 'a' que a precede."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "No exemplo 'O rapaz vestia paletó e camisa pretos', o que justifica o adjetivo pós-posto flexionar-se no masculino plural?",
        "a": "Porque o substantivo capa é masculino na norma culta.",
        "b": "Porque o adjetivo novos não aceita flexão feminina.",
        "c": "Porque a palavra chapéu veio antes da palavra capa.",
        "d": "Porque o masculino plural abrange termos de gêneros diferentes.",
        "e": "Porque a frase está no tempo pretérito imperfeito.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Temos dois substantivos de gêneros distintos coordenados: 'paletó' (masculino) e 'camisa' (feminino).\n\n- **Etapa 2:** A regra geral de concordância determina que o adjetivo posposto vá para o masculino plural para abarcar ambos os elementos."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Considere: 1. Conjunto de lobos; 2. Conjunto de ilhas; 3. Conjunto de quadros. Quais são os substantivos coletivos exatos?",
        "a": "1. Cardume; 2. Constelação; 3. Resma.",
        "b": "1. Manada; 2. Enxame; 3. Arquipélago.",
        "c": "1. Esquadrilha; 2. Alcateia; 3. Pinacoteca.",
        "d": "1. Arquipélago; 2. Alcateia; 3. Cardume.",
        "e": "1. Alcateia; 2. Arquipélago; 3. Pinacoteca.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Agrupamento de lobos denomina-se alcateia; agrupamento geográfico de ilhas denomina-se arquipélago.\n\n- **Etapa 2:** Agrupamento ordenado de obras de arte e pinturas em museu denomina-se pinacoteca."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Em 'Encontramos linda praia e bosque durante a viagem', o adjetivo 'linda' concorda com qual elemento e por qual regra?",
        "a": "Concorda atrativamente com o substantivo feminino mais próximo (praia).",
        "b": "Concorda com a palavra bosque, que é masculina no português.",
        "c": "Está no singular porque o bosque não é considerado belo.",
        "d": "Deveria estar no plural masculinos 'lindos praia e bosque'.",
        "e": "Concorda com o pronome oculto 'nós' da oração principal.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O adjetivo 'linda' encontra-se anteposto a dois substantivos de gêneros diferentes ('praia' e 'bosque').\n\n- **Etapa 2:** Na posição anteposta, a norma culta consagra a concordância atrativa com o substantivo imediatamente vizinho (linda praia)."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Na análise de 'aquele cãozarrão latiu alto', o termo cãozarrão expressa qual processo morfológico e estilístico?",
        "a": "Grau diminutivo sintético com valor de desprezo.",
        "b": "Grau aumentativo sintético construído pelo sufixo -zarrão.",
        "c": "Grau comparativo de igualdade entre dois animais.",
        "d": "Substantivo composto formado por derivação prefixal.",
        "e": "Adjetivo pátrio referente a cães da serra gaúcha.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A palavra base é o substantivo primitivo 'cão', que recebe o sufixo aumentativo culto '-zarrão'.\n\n- **Etapa 2:** Esse processo morfológico constitui o grau aumentativo sintético, indicando grande porte físico do animal."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Ao comparar 'o lápis azul' e 'os lápis azuis', por que a palavra lápis não ganhou a terminação -es no plural?",
        "a": "Porque substantivos que começam com L não mudam no plural.",
        "b": "Porque a palavra lápis é uma oxítona terminada em S.",
        "c": "Porque paroxítonas terminadas em S são invariáveis no plural.",
        "d": "Porque a letra Z substituiu o plural do substantivo.",
        "e": "Porque faltou espaço para acrescentar a letra E na palavra.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** 'Lápis' classifica-se como palavra paroxítona terminada na consoante S (lá-pis).\n\n- **Etapa 2:** Pela regra morfológica, paroxítonas em S não sofrem acréscimo de terminação, marcando o plural apenas nos artigos (os lápis)."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "No diálogo: 'O motorista socorreu o indivíduo que estava desmaiado', sobre o substantivo indivíduo:",
        "a": "Viraria 'a indivídua' caso a pessoa atendida fosse uma mulher.",
        "b": "É um substantivo epiceno que exige a palavra macho ou fêmea.",
        "c": "Classifica-se como comum de dois gêneros mudando só o artigo.",
        "d": "É sobrecomum masculino fixo, servindo tanto para homens quanto mulheres.",
        "e": "É um adjetivo restritivo que qualifica o motorista da ambulância.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** 'Indivíduo' é um substantivo sobrecomum que possui unicamente o gênero gramatical masculino ('o indivíduo').\n\n- **Etapa 2:** Aplica-se a pessoas de qualquer sexo biológico sem variação de artigo ou de terminação (*a indivídua* não existe)."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Em 'As crianças construíram ninhos seguros com gravetos secos', qual análise dos adjetivos seguros e secos é correta?",
        "a": "Ambos são pronomes adjetivos que indicam dúvida no texto.",
        "b": "São substantivos primitivos no grau aumentativo analítico.",
        "c": "São formas verbais no particípio que funcionam como sujeito.",
        "d": "São adjetivos pátrios que indicam o local de nascimento das aves.",
        "e": "São adjetivos restritivos concordando em gênero e número com ninhos e gravetos.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** 'Seguros' vincula-se ao substantivo 'ninhos' (masculino plural) e 'secos' vincula-se a 'gravetos' (masculino plural).\n\n- **Etapa 2:** Atuam como adjetivos qualificadores restritivos em perfeita concordância nominal com seus respectivos núcleos."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões...")

assert len(questions) == 60, f"Total incorreto: {len(questions)}"

gabs = [q["gab"] for q in questions]
cont_gabs = Counter(gabs)
print(f"Distribuição de Gabaritos: {dict(cont_gabs)}")
for letra in ["A", "B", "C", "D", "E"]:
    assert cont_gabs[letra] == 12, f"Letra {letra} não tem 12 ocorrências (tem {cont_gabs[letra]})"

# Checa repetição consecutiva (max streak <= 3)
streak = 1
for i in range(1, len(gabs)):
    if gabs[i] == gabs[i-1]:
        streak += 1
        assert streak <= 3, f"Streak de {gabs[i]} maior que 3 na questão {i+1}"
    else:
        streak = 1

# Checa limites de caracteres (5º Ano: Enunciado <= 340, Alternativas <= 150)
for q in questions:
    q_id = q["id"]
    enunc = q["enunciado"]
    assert len(enunc) <= 340, f"Questão {q_id}: Enunciado longo ({len(enunc)} chars)"
    for alt_letra in ["a", "b", "c", "d", "e"]:
        alt_txt = q[alt_letra]
        assert len(alt_txt) <= 150, f"Questão {q_id} ({alt_letra}): Alternativa longa ({len(alt_txt)} chars)"

# Checa similaridade entre enunciados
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

print("--> Todas as checagens preliminares passaram com 100% de sucesso!")

# Montagem do Conteúdo Markdown
lines = []
lines.append("---")
lines.append('série: "5º Ano"')
lines.append('disciplina: "Língua Portuguesa"')
lines.append('unidade_temática: "Análise linguística/semiótica (Ortografização)"')
lines.append('objeto_de_conhecimento: "Morfologia I: Substantivos, Adjetivos e Relações de Concordância"')
lines.append('ebook_fonte: "ef05lp05-substantivos-adjetivos.md"')
lines.append('habilidades: "EF35LP14, EF05LP05"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Morfologia", "Substantivos", "Adjetivos", "Concordância Nominal", "Gênero e Número", "Substantivos Uniformes", "Locução Adjetiva"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Gramática Normativa da Língua Portuguesa (Rocha Lima); Nova Gramática do Português Contemporâneo (Cunha & Cintra); Moderna Gramática Portuguesa (Evanildo Bechara); Dicionário Houaiss da Língua Portuguesa."')
lines.append("---\n")

lines.append("# Exercícios: Morfologia I: Substantivos, Adjetivos e Relações de Concordância\n")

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
lines.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017.")
lines.append("- HOUAISS, Antônio; VILLAR, Mauro de Salles. Dicionário Houaiss da Língua Portuguesa. Rio de Janeiro: Objetiva, 2009.")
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
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 03 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)

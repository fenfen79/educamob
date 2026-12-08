# -*- coding: utf-8 -*-
import os
import subprocess
import sys
from collections import Counter
import difflib
import re

DESTINO = os.path.join(
    "content", "fundamental-1", "5-ano", "lingua-portuguesa",
    "cap-12-textos-divulgacao-cientifica-graficos", "ebooks",
    "ef05lp22-ef05lp23-divulgacao-cientifica-exercicios.md"
)
TEMP_DRAFT = "temp_draft.md"

HABILIDADE = "EF05LP22"
OBJETO_SLUG = "divulgacao-cientifica-verbetes-infograficos"

FRONTMATTER = """---
tipo: "lista-exercicios"
série: "5º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Leitura/escuta (compartilhada e autônoma)"
objeto_de_conhecimento: "Campo das Práticas de Estudo e Pesquisa: Texto de Divulgação Científica, Verbete de Enciclopédia, Leitura de Infográficos e Recursos Visuais Expositivos"
habilidades: "EF35LP17, EF05LP22, EF05LP23, EF05LP24"
ebook_fonte: "ef05lp22-ef05lp23-divulgacao-cientifica.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Divulgação Científica, Verbetes e Infográficos
"""

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "Qual é a função principal de um texto de divulgação científica?",
        "a": "Explicar descobertas e conhecimentos da ciência de um jeito claro e acessível para o público geral.",
        "b": "Contar uma piada engraçada sobre animais da fazenda.",
        "c": "Inventar uma lenda mágica sem nenhuma comprovação.",
        "d": "Vender ingressos para um show de música.",
        "e": "Ensinar as regras de um jogo de futebol.",
        "res": "Alternativa (A). O texto de divulgação científica funciona como uma ponte entre as pesquisas dos laboratórios e os leitores comuns."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "A quem se destina uma revista ou artigo de divulgação científica infantil?",
        "a": "Apenas aos médicos mais velhos do hospital.",
        "b": "A crianças, estudantes e leitores curiosos que querem aprender sobre ciência.",
        "c": "Somente aos astronautas que já viajaram para a Lua.",
        "d": "Apenas a quem sabe ler em cinco línguas diferentes.",
        "e": "A ninguém, pois fica trancado em um cofre.",
        "res": "Alternativa (B). Esse gênero é escrito justamente para que leitores não especialistas compreendam como a natureza e a ciência funcionam."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Como se chama o texto de consulta (impresso ou na internet) que explica a fundo o que é um conceito, um animal ou um fato histórico?",
        "a": "Bilhete de geladeira.",
        "b": "Convite de aniversário.",
        "c": "Verbete de enciclopédia.",
        "d": "Cardápio de pizzaria.",
        "e": "Fábula rimada.",
        "res": "Alternativa (C). O verbete de enciclopédia reúne informações completas, história e características sobre um tema de estudo."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Qual recurso visual junta informações escritas, números, desenhos e setas explicativas em uma única imagem?",
        "a": "Poema sem figuras.",
        "b": "Dicionário de bolso.",
        "c": "Lista de chamada.",
        "d": "Infográfico.",
        "e": "Carta pessoal.",
        "res": "Alternativa (D). A palavra 'infográfico' vem de informação + gráfico, unindo texto curto e imagem para explicar um assunto."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Em um verbete de enciclopédia sobre 'Fotossíntese', como se chama a palavra 'Fotossíntese' que aparece destacada no topo?",
        "a": "Rodapé.",
        "b": "Moral da história.",
        "c": "Desfecho.",
        "d": "Rima final.",
        "e": "Entrada (ou título do verbete).",
        "res": "Alternativa (E). A palavra em destaque que abre o verbete e indica o tema explicado chama-se entrada."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Para explicar como o coração bombeia o sangue, o autor escreveu: 'O coração funciona como uma bomba hidráulica'. Esse recurso é uma:",
        "a": "Comparação (ou analogia) com algo conhecido para facilitar o entendimento.",
        "b": "Mentira para confundir os estudantes.",
        "c": "Regra de pontuação com travessão.",
        "d": "Ordem para consertar canos de água.",
        "e": "Lista de compras de supermercado.",
        "res": "Alternativa (A). A divulgação científica usa comparações com objetos do dia a dia para ajudar o leitor a imaginar processos difíceis."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Em um esquema visual sobre o ciclo da água, para que servem as SETAS desenhadas entre a nuvem, a chuva e o rio?",
        "a": "Apenas para pintar a folha de azul.",
        "b": "Para mostrar a direção do movimento e a ordem em que cada etapa acontece.",
        "c": "Para indicar que o desenho está errado.",
        "d": "Para substituir todas as palavras da língua portuguesa.",
        "e": "Para apontar onde fica o número da página.",
        "res": "Alternativa (B). Nos diagramas e infográficos, as setas guiam o olhar do leitor mostrando a sequência de passos ou a relação de causa e efeito."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Por que os textos de divulgação científica citam nomes de cientistas e instituições (como NASA, Fiocruz ou Instituto Butantan)?",
        "a": "Para deixar o texto mais comprido e cansativo.",
        "b": "Porque o autor não sabe o assunto e copia nomes qualquer.",
        "c": "Para mostrar que as informações têm base em pesquisas sérias e confiáveis.",
        "d": "Para fazer propaganda de lojas de roupas.",
        "e": "Porque é proibido falar de animais sem pedir licença à NASA.",
        "res": "Alternativa (C). Citar os pesquisadores e centros de ciência dá autoridade e comprovação às explicações apresentadas."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Palavras próprias de uma área da ciência (como 'clorofila', 'bioluminescência' ou 'evaporação') são chamadas de:",
        "a": "Gírias da internet.",
        "b": "Erros de digitação.",
        "c": "Apelidos carinhosos.",
        "d": "Termos técnicos (ou vocabulário científico).",
        "e": "Onomatopeias de barulhos.",
        "res": "Alternativa (D). Termos técnicos são os nomes exatos que os cientistas usam para identificar fenômenos, substâncias e processos naturais."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Em uma enciclopédia digital na internet (como a Wikipédia), para que servem as palavras azuis sublinhadas e a seção 'Veja também'?",
        "a": "Para desligar o computador imediatamente.",
        "b": "Para mostrar que aquelas palavras estão escritas errado.",
        "c": "Para apagar o texto da tela.",
        "d": "Apenas para mudar a cor do fundo da página.",
        "e": "São links (hiperlinks) que levam o leitor a outros verbetes relacionados para continuar a pesquisa.",
        "res": "Alternativa (E). Os hiperlinks e remissões conectam assuntos parecidos, permitindo que o estudante aprofunde seu estudo em rede."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Quando um texto científico usa a expressão 'isto é' ou 'ou seja' logo depois de uma palavra difícil, o que vem em seguida?",
        "a": "Uma explicação mais simples do significado daquela palavra difícil.",
        "b": "Uma pergunta sem resposta.",
        "c": "O fim imediato do capítulo.",
        "d": "Uma mudança total para outro assunto.",
        "e": "Uma fala de personagem de conto de fadas.",
        "res": "Alternativa (A). Expressões como 'isto é', 'ou seja' e 'em outras palavras' servem para traduzir e esclarecer um conceito técnico."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Para organizar as etapas de uma experiência científica em ordem, quais palavras o autor costuma usar?",
        "a": "Talvez, quem sabe, nunca.",
        "b": "Primeiramente, em seguida, finalmente.",
        "c": "Era uma vez, felizes para sempre.",
        "d": "Socorro, atenção, pare.",
        "e": "Meu, teu, nosso.",
        "res": "Alternativa (B). Esses organizadores mostram claramente o passo a passo (o que vem primeiro, o que vem no meio e o que vem por último)."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Qual é a diferença principal entre um verbete de DICIONÁRIO e um verbete de ENCICLOPÉDIA?",
        "a": "O dicionário só tem fotos e a enciclopédia não tem letras.",
        "b": "O dicionário conta piadas e a enciclopédia traz receitas.",
        "c": "O dicionário explica o significado e a classe da palavra; a enciclopédia aprofunda a história, a ciência e o funcionamento do tema.",
        "d": "A enciclopédia serve apenas para corrigir acentos gráficos.",
        "e": "Não há nenhuma diferença entre dicionário e enciclopédia.",
        "res": "Alternativa (C). O dicionário foca na língua (significados e gramática da palavra), enquanto a enciclopédia foca no conhecimento amplo sobre o mundo."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Em um mapa ou infográfico de temperatura, por que o autor costuma usar a cor vermelha para regiões muito quentes e a cor azul para regiões frias?",
        "a": "Porque acabaram as outras tintas da gráfica.",
        "b": "Para esconder os nomes dos países.",
        "c": "Porque azul significa fogo e vermelho significa gelo.",
        "d": "Porque as cores funcionam como um código visual rápido para o leitor identificar calor e frio.",
        "e": "Apenas para deixar a página com as cores do time do autor.",
        "res": "Alternativa (D). Nos infográficos científicos, as cores transmitem informações importantes (como temperatura, altitude ou alerta)."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Ao fazer um trabalho escolar pesquisando em uma enciclopédia, qual é a atitude correta do estudante?",
        "a": "Copiar o texto inteiro igualzinho sem ler e dizer que foi ele quem escreveu.",
        "b": "Arrancar a folha do livro da biblioteca.",
        "c": "Inventar dados falsos sem olhar a pesquisa.",
        "d": "Copiar apenas o título e entregar a folha em branco.",
        "e": "Ler com atenção, compreender as ideias principais e escrever o resumo com suas próprias palavras, citando a fonte.",
        "res": "Alternativa (E). Estudar de verdade exige compreender o texto e explicá-lo com nossas palavras, respeitando os autores consultados."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Na frase 'As plantas precisam de luz solar, por exemplo, para realizar a fotossíntese', para que serve 'por exemplo'?",
        "a": "Para apresentar um caso concreto que ilustra a afirmação anterior.",
        "b": "Para negar que as plantas precisam de sol.",
        "c": "Para fazer uma pergunta ao jardineiro.",
        "d": "Para indicar tempo passado.",
        "e": "Para encerrar uma carta pessoal.",
        "res": "Alternativa (A). Os marcadores de exemplificação ('por exemplo', 'como') ajudam o leitor a ver uma aplicação real do conceito."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Para que servem os subtítulos (ou intertítulos) colocados ao longo de um verbete de enciclopédia?",
        "a": "Para confundir quem está procurando uma informação.",
        "b": "Para dividir o assunto em partes organizadas (como 'Alimentação', 'Habitat', 'Reprodução'), facilitando a leitura.",
        "c": "Para repetir o nome do autor em todas as linhas.",
        "d": "Para transformar o verbete em uma música.",
        "e": "Para avisar que o livro acabou na metade.",
        "res": "Alternativa (B). Os subtítulos organizam textos expositivos longos em blocos temáticos claros e fáceis de consultar."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "O que é um 'glossário' que muitas vezes aparece num quadro ao lado de um texto de divulgação científica?",
        "a": "Uma lista com o preço das revistas da banca.",
        "b": "Um calendário com os feriados do ano.",
        "c": "Um pequeno vocabulário que explica de forma simples as palavras técnicas mais difíceis do texto.",
        "d": "Uma fotografia ampliada de um inseto.",
        "e": "O endereço da casa do cientista.",
        "res": "Alternativa (C). O glossário acompanha o texto de estudo para socorrer o leitor imediatamente quando aparece um termo científico novo."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Em qual pessoa gramatical os verbetes de enciclopédia e artigos científicos costumam ser escritos?",
        "a": "Na 1ª pessoa do singular ('Eu acho que o Sol é quente').",
        "b": "Apenas com gírias e recados para um amigo.",
        "c": "Sem nenhum verbo nem substantivo.",
        "d": "Na 3ª pessoa ('O Sol é a estrela central...'), de forma objetiva e impessoal.",
        "e": "Em forma de diálogo com travessões entre planetas.",
        "res": "Alternativa (D). Textos científicos e enciclopédicos priorizam a 3ª pessoa para transmitir o conhecimento com neutralidade e precisão."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Por que NÃO devemos pular as tabelas e os infográficos quando estamos lendo uma página de Ciências ou Geografia?",
        "a": "Porque é proibido ler os parágrafos do texto.",
        "b": "Porque as figuras são apenas enfeites sem importância.",
        "c": "Porque o professor só cobra a cor das bordas da página.",
        "d": "Porque os gráficos trazem piadas escondidas.",
        "e": "Porque eles trazem dados, medidas e explicações visuais que completam o texto escrito.",
        "res": "Alternativa (E). Em textos de estudo, imagem e texto trabalham juntos: ler o infográfico é indispensável para entender o conteúdo completo."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Por que dizemos que o texto de divulgação científica usa uma 'linguagem híbrida (mista)'?",
        "a": "Porque une o rigor dos conceitos científicos com uma linguagem clara, didática e cheia de exemplos do dia a dia.",
        "b": "Porque metade do texto é escrita em português e a outra metade em japonês.",
        "c": "Porque mistura fatos científicos com mentiras inventadas.",
        "d": "Porque junta receitas de bolo com regras de basquete.",
        "e": "Porque não usa nenhum termo da ciência.",
        "res": "Alternativa (A). O divulgador mantém a verdade científica e os termos necessários, mas conversa com o leitor de modo simples e acolhedor."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Leia o trecho: 'Esse fenômeno chama-se bioluminescência — a capacidade de certos seres vivos de produzir luz própria no corpo'. Para que serviu o travessão aqui?",
        "a": "Para iniciar a fala de um peixe falante como nas fábulas.",
        "b": "Para isolar e apresentar imediatamente a definição do termo técnico 'bioluminescência'.",
        "c": "Para mostrar que o autor esqueceu o que ia escrever.",
        "d": "Para separar as sílabas da palavra bioluminescência.",
        "e": "Para transformar a frase em uma pergunta direta.",
        "res": "Alternativa (B). Nos textos de divulgação científica, travessões, parênteses ou dois-pontos são muito usados para explicar na hora um termo difícil."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "No artigo sobre peixes das profundezas, o autor diz que eles piscam no escuro 'como se fossem vaga-lumes marinhos' e usam uma 'lanterna biológica'. Qual o efeito disso?",
        "a": "Prova que existem insetos terrestres morando no fundo do mar.",
        "b": "Mostra que os peixes compram lanternas de pilha na loja.",
        "c": "Ajuda o leitor de 10 anos a visualizar um fenômeno desconhecido do fundo do oceano comparando-o com coisas que ele já conhece.",
        "d": "Torna o texto confuso e sem valor científico.",
        "e": "Transforma o artigo em um poema sem informação real.",
        "res": "Alternativa (C). Comparar o peixe abissal ao vaga-lume e à lanterna cria uma ponte imediata na imaginação do estudante."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Qual é a estrutura típica da abertura (1º parágrafo) de um verbete de enciclopédia?",
        "a": "Começa com 'Era uma vez, num reino muito distante...'.",
        "b": "Começa fazendo dez perguntas de adivinhação ao leitor.",
        "c": "Começa com a assinatura e a despedida 'Atenciosamente'.",
        "d": "Apresenta logo de início a definição clara do que é aquele ser, objeto ou fenômeno e a qual grupo ele pertence.",
        "e": "Começa listando os livros que o autor leu na infância.",
        "res": "Alternativa (D). O parágrafo definidor do verbete responde diretamente 'O que é isso?', situando o conceito em sua categoria geral."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Em um infográfico sobre um vulcão, há o desenho da montanha cortada ao meio com os números 1, 2 e 3 apontando para partes internas, e caixinhas de texto ao lado com os mesmos números. Como devemos ler?",
        "a": "Olhando apenas para o desenho e ignorando as caixinhas numeradas.",
        "b": "Lendo apenas o número 3 e fechando o livro.",
        "c": "Somando 1 + 2 + 3 para achar a altura do vulcão.",
        "d": "Lendo as caixinhas de trás para frente sem olhar a figura.",
        "e": "Relacionando cada número marcado na ilustração com a explicação correspondente na legenda numerada ao lado.",
        "res": "Alternativa (E). Os números funcionam como elos que ligam o ponto exato do desenho à sua explicação escrita."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Na frase 'A água dos oceanos aquece com o sol; POR ISSO, parte dela evapora e sobe para a atmosfera', a expressão destacada indica:",
        "a": "Uma consequência (efeito) provocada pelo aquecimento solar.",
        "b": "Uma oposição contrária ao calor do sol.",
        "c": "Uma dúvida sobre a existência dos oceanos.",
        "d": "Um lugar distante onde nunca chove.",
        "e": "Uma comparação entre a água e a areia.",
        "res": "Alternativa (A). Conectivos como 'por isso', 'portanto' e 'assim' introduzem o resultado ou consequência de uma causa científica."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Observe a transformação: na frase 1 temos 'O calor DILATA o metal'. Na frase 2 temos 'A DILATAÇÃO do metal ocorre pelo calor'. Por que textos de estudo usam tanto a forma da frase 2?",
        "a": "Porque é proibido usar verbos na língua portuguesa.",
        "b": "Porque transformar a ação ('dilata') no nome do fenômeno ('a dilatação') permite dar nome aos conceitos científicos estudados.",
        "c": "Porque a palavra 'dilatação' é um adjetivo que elogia o metal.",
        "d": "Para deixar a frase sem sentido para os estudantes.",
        "e": "Porque 'dilatação' significa que o metal derreteu na água.",
        "res": "Alternativa (B). Na linguagem de estudo, transformar ações (evaporar, respirar, dilatar) em nomes de processos (evaporação, respiração, dilatação) ajuda a definir os fenômenos."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Por que um texto de divulgação científica muitas vezes começa com uma pergunta curiosa no título ou no primeiro parágrafo (ex.: 'Por que bocejamos quando estamos com sono?')?",
        "a": "Porque o cientista não sabe a resposta e quer que o aluno responda na prova.",
        "b": "Porque é proibido dar respostas em revistas de ciência.",
        "c": "Para despertar a curiosidade do leitor com um enigma do cotidiano e guiá-lo até a explicação científica.",
        "d": "Para mostrar que bocejar é um erro de educação.",
        "e": "Porque toda notícia de jornal precisa ter título com interrogação.",
        "res": "Alternativa (C). A ciência nasce de perguntas e dúvidas; abrir o artigo com uma questão instigante prende a atenção do leitor desde a primeira linha."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Um aluno começou a escrever um verbete de enciclopédia sobre o leão assim: 'Era uma vez um leãozinho muito simpático que adorava brincar de esconde-esconde'. Qual foi o desvio?",
        "a": "Ele acertou em cheio, pois enciclopédias são livros de contos de fadas.",
        "b": "O erro foi falar do leão em vez de falar do tigre.",
        "c": "Ele deveria ter escrito o texto em versos rimados.",
        "d": "Ele confundiu o verbete expositivo (que exige dados reais sobre a espécie, habitat e hábitos) com uma história infantil inventada.",
        "e": "A palavra 'leãozinho' não existe na língua portuguesa.",
        "res": "Alternativa (D). O verbete enciclopédico é um texto informativo de pesquisa científica, e não uma narrativa ficcional com animais personificados."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "No diagrama do Ciclo da Água, a última seta sai de 'Condensação na Atmosfera' e aponta de volta para 'Nuvens' no topo. O que essa seta voltando ao início ensina?",
        "a": "Que o desenhista errou o caminho da linha.",
        "b": "Que a água desaparece para sempre depois da primeira chuva.",
        "c": "Que as nuvens caem inteiras no chão como pedras.",
        "d": "Que nunca chove sobre os oceanos e lagos.",
        "e": "Que o movimento da água na natureza não tem fim: é um ciclo contínuo que se repete sem parar.",
        "res": "Alternativa (E). A disposição circular das setas mostra visualmente que a mesma água evapora, condensa, chove e recomeça o circuito."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Compare dois textos sobre abelhas: Texto A usa fórmulas químicas avançadas para doutores em biologia. Texto B explica a polinização com desenhos e exemplos para alunos do 5º ano. O Texto B é:",
        "a": "Um texto de divulgação científica adaptado ao público escolar.",
        "b": "Uma notícia falsa sem nenhum valor educativo.",
        "c": "Uma carta de reclamação para a prefeitura.",
        "d": "Um texto menos verdadeiro porque é fácil de entender.",
        "e": "Uma peça de teatro para ser encenada no palco.",
        "res": "Alternativa (A). Explicar com clareza para crianças e jovens sem perder a verdade dos fatos é exatamente a missão da divulgação científica."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Na frase 'Os peixes abissais vivem na escuridão total, VISTO QUE a luz do sol não chega a dois mil metros de profundidade', a expressão destacada indica:",
        "a": "O tempo futuro em que o sol vai brilhar no fundo do mar.",
        "b": "A causa (o motivo físico) de existir escuridão total naquela profundidade.",
        "c": "Uma dúvida da cientista sobre a profundidade do mar.",
        "d": "Uma ordem para os submarinos apagarem os faróis.",
        "e": "O nome de uma espécie de peixe luminoso.",
        "res": "Alternativa (B). Expressões como 'visto que', 'já que' e 'porque' introduzem a explicação da causa de um fenômeno natural."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Para que serve a linha de 'Créditos da Fonte' (ex.: 'Fonte: IBGE / Instituto Nacional de Pesquisas Espaciais') que fica no rodapé de gráficos e infográficos?",
        "a": "Para cobrar dinheiro de quem está olhando o gráfico.",
        "b": "Para enfeitar a borda de baixo do desenho.",
        "c": "Para informar de qual instituição oficial saíram aqueles dados e permitir que qualquer pessoa confira sua veracidade.",
        "d": "Para indicar o nome do aluno que vai ler a página.",
        "e": "Para dizer que os números foram inventados pelo desenhista.",
        "res": "Alternativa (C). Todo gráfico sério informa a origem dos dados no rodapé, garantindo transparência e confiabilidade científica."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Quando um artigo de divulgação científica mostra no último parágrafo como o estudo das bactérias luminosas ajuda engenheiros a criarem lâmpadas mais econômicas, ele está mostrando:",
        "a": "Que estudar os seres vivos do mar é perda de tempo.",
        "b": "Que os engenheiros querem colocar peixes dentro das tomadas.",
        "c": "Que a biologia e a engenharia são inimigas.",
        "d": "A aplicação prática das descobertas científicas para melhorar a vida das pessoas e proteger o planeta.",
        "e": "Que as lâmpadas elétricas foram inventadas pelos peixes.",
        "res": "Alternativa (D). Conectar a pesquisa da natureza com invenções úteis para a sociedade mostra a importância prática da ciência no nosso cotidiano."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Se você precisa descobrir rapidamente apenas 'do que a baleia-jubarte se alimenta' dentro de um verbete de enciclopédia longo, qual estratégia é mais eficiente?",
        "a": "Ler todas as páginas desde a letra A da enciclopédia.",
        "b": "Fechar a enciclopédia e adivinhar a resposta.",
        "c": "Olhar apenas a foto da cauda da baleia.",
        "d": "Copiar o primeiro parágrafo sem olhar o resto.",
        "e": "Passar os olhos pelos subtítulos do verbete até encontrar a seção 'Alimentação' (ou 'Dieta') e ler aquele trecho com atenção.",
        "res": "Alternativa (E). Os subtítulos temáticos do verbete funcionam como placas sinalizadoras que permitem localizar dados específicos rapidamente."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Em um infográfico sobre reciclagem, ao lado da palavra 'Vidro' há o desenho de uma garrafa e o número '4.000 anos (tempo de decomposição)'. Como texto, ícone e número funcionam ali?",
        "a": "O nome identifica o material, o desenho facilita o reconhecimento rápido e o número informa o dado científico do tempo na natureza.",
        "b": "O desenho diz que é proibido usar garrafas de vidro em casa.",
        "c": "O número 4.000 indica quantas garrafas cabem em uma sacola.",
        "d": "Os três elementos estão ali por acaso e não têm ligação entre si.",
        "e": "Apenas o desenho importa; o número pode ser apagado.",
        "res": "Alternativa (A). No infográfico, palavra, ícone visual e medida numérica se unem para transmitir a informação completa num piscar de olhos."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Qual das frases abaixo possui o tom adequado para fazer parte de um verbete de enciclopédia sobre o Planeta Marte?",
        "a": "Eu acho Marte o planeta mais bonitinho e simpático do céu!",
        "b": "Marte é o quarto planeta a partir do Sol e possui coloração avermelhada devido à presença de óxido de ferro em seu solo.",
        "c": "Compre já sua passagem promocional de férias para Marte!",
        "d": "— Socorro, um marciano verde! — gritou o astronauta no filme.",
        "e": "Na minha opinião, ninguém deveria estudar os planetas.",
        "res": "Alternativa (B). O verbete enciclopédico apresenta linguagem objetiva, em 3ª pessoa, com dados astronômicos e químicos comprovados."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Na frase 'Enquanto as raízes absorvem água do solo, as folhas captam a luz do sol AO MESMO TEMPO', a expressão destacada indica que os dois processos ocorrem:",
        "a": "Um muitos anos depois do outro.",
        "b": "Apenas durante a noite escura.",
        "c": "De modo simultâneo (juntos, no mesmo momento).",
        "d": "Somente quando a planta está seca.",
        "e": "Por acaso, sem ajudar a planta a crescer.",
        "res": "Alternativa (C). Marcadores como 'ao mesmo tempo' e 'simultaneamente' mostram ações que acontecem juntas em um processo natural."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Por que a ciência NÃO deve ser vista pelo estudante como um conjunto de 'verdades mágicas prontas', mas sim como uma construção humana?",
        "a": "Porque os cientistas inventam qualquer coisa sem testar.",
        "b": "Porque nenhuma descoberta científica funciona na vida real.",
        "c": "Porque os laboratórios usam varinhas mágicas nas pesquisas.",
        "d": "Porque toda descoberta exige observação, hipóteses, muitos testes em laboratório, checagem de dados e revisão constante pelos cientistas.",
        "e": "Porque cada pessoa pode escolher se a Terra gira ou não.",
        "res": "Alternativa (D). O conhecimento científico é fruto do método científico: investigação rigorosa, experimentos repetidos e provas concretas."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "O que significa fazer uma 'paráfrase' ao estudar um texto de divulgação científica para apresentar um seminário na sala?",
        "a": "Decorar todas as vírgulas e falar como um robô sem entender nada.",
        "b": "Mudar os números da pesquisa para valores inventados.",
        "c": "Ler apenas as legendas das fotos em voz baixa.",
        "d": "Trocar o tema de Ciências por uma música de carnaval.",
        "e": "Reescrever ou explicar a mesma informação científica do texto original usando as suas próprias palavras com clareza e fidelidade.",
        "res": "Alternativa (E). Parafrasear é manter o sentido verdadeiro da fonte consultada, mas expressando-o com a nossa própria construção de frase."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Leia o trecho: 'A reação envolve uma substância chamada luciferina que, acelerada por uma enzima denominada luciferase, libera luz quase sem gerar calor'. Como o autor equilibra ciência e didática?",
        "a": "Apresenta os nomes químicos ('luciferina' e 'luciferase'), mas explica antes o que cada um é ('substância', 'enzima') e seu efeito.",
        "b": "Esconde os nomes científicos porque crianças não conseguem ler palavras com mais de três sílabas.",
        "c": "Usa apenas termos difíceis sem explicar se são animais, plantas ou substâncias.",
        "d": "Diz que a luz do peixe queima como fogo quente no fundo do mar.",
        "e": "Transforma a explicação química em uma opinião pessoal contra os peixes.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O texto de divulgação científica não infantiliza o conteúdo: ele mantém os termos técnicos reais ('luciferina', 'luciferase').\n\n- **Etapa 2:** Ao mesmo tempo, apoia o leitor classificando cada termo ('substância chamada...', 'enzima denominada...') e explicando o resultado ('libera luz quase sem gerar calor')."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Analise o diagrama do Ciclo da Água: há duas setas diferentes que sobem em direção a 'Condensação na Atmosfera': uma vem de 'Oceanos e Lagos (Evaporação Solar)' e outra de 'Rios e Vegetação (Transpiração Vegetal)'. O que concluímos?",
        "a": "Que apenas a água salgada do mar consegue subir para formar nuvens.",
        "b": "Que o vapor de água que forma as nuvens tem duas origens complementares: a evaporação das águas abertas e a transpiração das plantas e florestas.",
        "c": "Que as árvores bebem toda a chuva e impedem a formação de nuvens.",
        "d": "Que a chuva sobe da terra para o céu em forma de gelo.",
        "e": "Que os rios não têm nenhuma relação com as florestas ao redor.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Seguindo as duas setas que convergem para a condensação, identificamos dois caminhos paralelos.\n\n- **Etapa 2:** Conclui-se visualmente que tanto os corpos d'água (pelo calor do sol) quanto a vegetação (pela transpiração das folhas) abastecem a atmosfera com vapor."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Compare dois textos sobre 'Fotossíntese': 1. 'Fotossíntese (s.f.): síntese de substâncias orgânicas sob ação da luz.' / 2. Texto de duas páginas com definição, etapas bioquímicas, papel da clorofila, esquema da folha e links para 'Cloroplasto'. Classifique-os:",
        "a": "O 1 é uma reportagem de jornal e o 2 é um bilhete.",
        "b": "O 1 é um verbete de enciclopédia e o 2 é um poema.",
        "c": "O 1 é verbete de dicionário (definição curta da palavra); o 2 é verbete de enciclopédia (explicação ampla com seções e esquemas).",
        "d": "Ambos são fábulas sobre plantas que conversam com o Sol.",
        "e": "O texto 2 está errado porque colocou um desenho da folha vegetal.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O texto 1 traz a marca gramatical '(s.f.)' e o significado curto do vocábulo, padrão do dicionário.\n\n- **Etapa 2:** O texto 2 aprofunda o fenômeno biológico em subseções temáticas, diagramas visuais e remissões ('Cloroplasto'), padrão do verbete enciclopédico."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "No artigo sobre os peixes brilhantes, a bióloga Dra. Amanda Fontes declara: '— Os peixes abissais utilizam a bioluminescência como uma lanterna biológica para atrair presas, encontrar parceiros e espantar predadores'. Qual é o papel dessa fala?",
        "a": "Mostrar que a bióloga discorda da existência de peixes no oceano.",
        "b": "Contar uma história engraçada sem relação com a ciência.",
        "c": "Substituir o título do artigo pelo nome da cidade de Santos.",
        "d": "Apresentar, com a autoridade de uma cientista especialista, as três funções biológicas daquela luz para a sobrevivência dos peixes.",
        "e": "Provar que os peixes usam luz apenas para enfeitar o fundo do mar.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A citação direta traz a voz de uma pesquisadora credenciada (Dra. Amanda Fontes), aumentando a confiabilidade do texto.\n\n- **Etapa 2:** Em sua fala, ela resume de forma didática para que serve o fenômeno: alimentação (atrair presas), reprodução (encontrar parceiros) e defesa (espantar predadores)."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Para explicar o tamanho do átomo a uma turma de 5º ano, um físico escreveu: 'Se o núcleo do átomo fosse uma bola de futebol no meio do campo, o elétron seria uma formiguinha lá na última fileira da arquibancada'. Por que essa analogia é tão eficaz?",
        "a": "Porque prova que os átomos são feitos de couro e grama.",
        "b": "Porque mostra que as formigas jogam futebol nos laboratórios.",
        "c": "Porque dispensa o uso de microscópios nas universidades.",
        "d": "Porque diz que o átomo é maior que um estádio de futebol.",
        "e": "Porque transforma uma medida microscópica invisível a olho nu em uma proporção espacial concreta que a criança consegue imaginar perfeitamente.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O átomo é pequeno demais para ser visto diretamente no dia a dia.\n\n- **Etapa 2:** Ao comparar a distância proporcional entre núcleo e elétron com um estádio de futebol e uma formiga, o autor torna a relação de tamanho imediatamente compreensível."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Leia: 'Nas fossas abissais, a luz solar não penetra (1). NO ENTANTO, se um submarino apagar os faróis, verá pontos de luz piscando na escuridão (2)'. Qual é a relação construída por 'NO ENTANTO'?",
        "a": "Cria uma oposição: apesar de não haver luz do sol em (1), existem luzes produzidas pelos próprios seres vivos em (2).",
        "b": "Indica que a frase (2) aconteceu milhões de anos antes da frase (1).",
        "c": "Mostra que os faróis do submarino são mais fortes que o Sol.",
        "d": "Conclui que não existe nenhuma luz no fundo do oceano.",
        "e": "Explica a receita de como construir um submarino amarelo.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A informação (1) leva o leitor a pensar que não haveria absolutamente nenhuma luz a dois mil metros de profundidade.\n\n- **Etapa 2:** O conectivo 'No entanto' introduz o contraste surpreendente: a presença da luz biológica dos peixes abissais."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Em um infográfico sobre a dengue, há o desenho do mosquito ampliado, setas mostrando os 4 estágios (ovo -> larva -> pupa -> mosquito adulto) em 7 dias e um quadro amarelo dizendo 'Elimine água parada!'. Como esses elementos se completam?",
        "a": "O desenho elogia o mosquito e o quadro amarelo pede para criar larvas.",
        "b": "O desenho mostra o inseto, as setas explicam sua reprodução rápida na água e o quadro amarelo orienta como evitá-la.",
        "c": "O ciclo de setas mostra que o mosquito leva dez anos para nascer.",
        "d": "As imagens substituem a necessidade de limpar os quintais.",
        "e": "Cada parte fala de uma doença diferente sem nenhuma ligação.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A ilustração detalhada e o fluxograma de 7 dias explicam a biologia do transmissor (identificação e velocidade de reprodução na água).\n\n- **Etapa 2:** Compreendendo que o ovo e a larva dependem da água, o alerta visual amarelo ('Elimine água parada!') ganha total sentido científico e prático."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Analise os conectivos deste trecho expositivo: 'PRIMEIRAMENTE, a semente absorve água do solo úmido. EM SEGUIDA, a casca se rompe e surge a pequena raiz. FINALMENTE, o broto sobe em direção à luz, RESULTANDO EM uma nova planta'. Qual é o papel deles?",
        "a": "Deixar o texto poético com rimas no começo das frases.",
        "b": "Mostrar que todas as etapas acontecem no mesmo segundo.",
        "c": "Os três primeiros organizam a ordem temporal das etapas da germinação, e o último ('resultando em') apresenta a consequência final do processo.",
        "d": "Indicar que o autor tem dúvida se a semente vai brotar ou não.",
        "e": "Fazer uma reclamação contra a qualidade da terra do jardim.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** 'Primeiramente', 'Em seguida' e 'Finalmente' marcam a sequência cronológica exata do desenvolvimento da semente.\n\n- **Etapa 2:** Já a expressão 'resultando em' amarra o fechamento lógico, apontando o efeito final (o surgimento da nova planta)."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Pedro precisa fazer uma pesquisa sobre 'Energia Solar'. Ele encontrou o Texto 1 (um blog sem autor dizendo que painéis solares atraem raios alienígenas) e o Texto 2 (um artigo da revista Ciência Hoje das Crianças assinado por dois físicos da universidade). Qual escolher?",
        "a": "O Texto 1, porque falar de alienígenas deixa o trabalho mais divertido.",
        "b": "Qualquer um dos dois, pois tudo o que está na internet tem o mesmo valor científico.",
        "c": "Nenhum dos dois, pois pesquisas escolares não devem consultar textos.",
        "d": "O Texto 2, pois pertence a uma publicação de divulgação científica reconhecida e é assinado por especialistas identificados.",
        "e": "O Texto 1, porque blogs anônimos são mais rápidos de copiar.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Na prática de estudo e pesquisa, o primeiro critério é avaliar a confiabilidade e a autoria da fonte.\n\n- **Etapa 2:** O Texto 2 traz respaldo acadêmico (físicos de universidade e revista científica séria), enquanto o Texto 1 é boato sem fundamento."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Como podemos reescrever o trecho técnico 'A ingestão insuficiente de líquidos ocasiona a desidratação do organismo' para uma linguagem de divulgação científica adequada ao 5º ano, sem perder o termo 'desidratação'?",
        "a": "Beber água é chato e ninguém gosta de tomar suco no calor.",
        "b": "A desidratação é o nome de um planeta seco que fica perto do Sol.",
        "c": "Quando bebemos muita água, o corpo fica seco e sem energia.",
        "d": "Ingerir líquidos insuficientes provoca a desidratação orgânica.",
        "e": "Beber pouca água durante o dia faz o corpo perder mais líquido do que recebe, causando a desidratação, que deixa a pessoa fraca e com muita sede.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Trocamos as palavras pesadas ('ingestão insuficiente', 'ocasiona') por termos diretos ('beber pouca água', 'causando').\n\n- **Etapa 2:** Preservamos o conceito científico ('desidratação') e explicamos seu mecanismo e sintomas de forma clara para a criança."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Em um verbete de enciclopédia digital sobre 'Sistema Solar', aparecem em azul sublinhado os termos: 'Estrela', 'Órbita', 'Gravidade' e 'Via Láctea'. Por que essas palavras específicas receberam hiperlinks?",
        "a": "Porque são conceitos ligados ao tema; se o leitor tiver dúvida sobre algum, pode clicar e abrir o verbete explicativo na hora.",
        "b": "Porque o computador marcou automaticamente todas as palavras com letra maiúscula como erro.",
        "c": "Porque são propagandas de lojas que vendem telescópios.",
        "d": "Para obrigar o aluno a sair da página sem terminar de ler sobre o Sistema Solar.",
        "e": "Porque apenas palavras azuis podem ser copiadas no caderno.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na leitura hipertextual de enciclopédias digitais, um conceito apoia-se em outros conceitos científicos.\n\n- **Etapa 2:** Transformar 'Órbita' ou 'Gravidade' em hiperlinks permite ao estudante construir uma trilha de estudo personalizada conforme sua necessidade."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Observe uma tabela em um artigo sobre animais velozes: Guepardo (115 km/h na terra), Falcão-peregrino (320 km/h no mergulho aéreo) e Peixe-vela (110 km/h na água). Qual conclusão correta extraímos cruzando as colunas?",
        "a": "O guepardo é mais rápido que o falcão-peregrino em qualquer ambiente.",
        "b": "Cada animal listado é campeão de velocidade em um meio diferente (terra, ar e água), sendo o mergulho do falcão o mais veloz dos três.",
        "c": "O peixe-vela corre na terra a 110 quilômetros por hora.",
        "d": "Todos os três animais têm exatamente a mesma velocidade.",
        "e": "A tabela mostra quantos quilos cada animal pesa.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Lemos conjuntamente os valores numéricos (115, 320 e 110 km/h) e a condição ambiental (terra, ar e água).\n\n- **Etapa 2:** Concluímos que a tabela compara os recordistas dos três ambientes e que o falcão-peregrino atinge a maior marca absoluta (320 km/h)."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Sofia leu um parágrafo sobre as abelhas: 'As abelhas operárias coletam o néctar das flores e levam o pólen grudado nas patinhas de uma planta para outra, ajudando as flores a gerarem frutos e sementes'. Qual é o melhor resumo de uma frase?",
        "a": "As abelhas têm patinhas pequenas e gostam de flores amarelas.",
        "b": "As flores produzem néctar doce apenas no mês de setembro.",
        "c": "Ao buscar néctar, as abelhas transportam o pólen entre as flores, realizando a polinização que gera novos frutos e sementes.",
        "d": "As abelhas operárias moram sozinhas e não produzem mel.",
        "e": "Os frutos nascem nas árvores sem precisar de flores nem de insetos.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Identificamos a ação principal (transporte de pólen ao coletar néctar) e sua consequência ecológica (geração de frutos e sementes).\n\n- **Etapa 2:** Sintetizamos esses dois pontos essenciais em uma frase própria, clara e fiel ao texto científico."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "No esquema do Ciclo da Água, quando a chuva cai sobre 'Montanhas e Solos', a seta aponta para baixo com a legenda 'Infiltração e Lençol'. O que aconteceria na leitura se o aluno olhasse só as palavras soltas sem a seta?",
        "a": "Entenderia tudo melhor, pois setas atrapalham a leitura.",
        "b": "Acharia que as montanhas evaporam junto com o solo.",
        "c": "Saberia o nome de todos os rios do Brasil.",
        "d": "Perderia a informação visual de que parte da água da chuva penetra para dentro da terra, abastecendo os lençóis subterrâneos e os rios.",
        "e": "Concluiria que não chove em cima das montanhas.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A seta apontando de 'Precipitação/Montanhas' para baixo até 'Rios e Vegetação' com o rótulo 'Infiltração' representa o caminho subterrâneo da água.\n\n- **Etapa 2:** Sem seguir o trajeto da seta, o leitor não percebe como a chuva que cai no solo alimenta os lençóis de água e os rios."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Leia: 'As plantas verdes realizam a fotossíntese — ISTO É, usam a luz do sol, a água e o gás carbônico para produzir seu próprio alimento e liberar oxigênio'. Se trocarmos 'ISTO É' por outra expressão sem mudar o sentido, qual usar?",
        "a": "Mas ao contrário.",
        "b": "Apesar disso.",
        "c": "Antigamente.",
        "d": "Nunca mais.",
        "e": "Ou seja (ou 'Em outras palavras').",
        "res": "Alternativa (E).\n\n- **Etapa 1:** A expressão 'isto é' introduz uma explicação ou reformulação mais clara do termo científico 'fotossíntese'.\n\n- **Etapa 2:** As expressões 'ou seja' e 'em outras palavras' cumprem exatamente a mesma função explicativa."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Por que em um infográfico sobre o corpo humano as artérias costumam ser pintadas de vermelho vivo e as veias de azul, mesmo que o nosso sangue nunca seja azul na vida real?",
        "a": "Porque nos esquemas as cores servem como código visual para diferenciar o sangue rico em oxigênio (vermelho) do sangue rico em gás carbônico (azul).",
        "b": "Porque os médicos acreditam que metade das pessoas tem sangue azul de tinta.",
        "c": "Porque é proibido usar duas tonalidades de vermelho no mesmo desenho.",
        "d": "Para enganar os estudantes do quinto ano sobre a cor do sangue.",
        "e": "Porque as veias são feitas de plástico azul.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Um esquema científico não é uma fotografia comum; ele usa convenções visuais para ensinar funções.\n\n- **Etapa 2:** O contraste entre vermelho e azul permite ao estudante acompanhar com clareza os dois caminhos da circulação sanguínea sem se perder no desenho."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Compare a finalidade de uma 'Notícia sobre a descoberta de um fóssil ontem' (Cap. 11) com a de um 'Verbete de Enciclopédia sobre Fósseis' (Cap. 12). Qual é a diferença central?",
        "a": "A notícia explica toda a biologia dos fósseis em ordem alfabética e o verbete conta quem achou o osso ontem.",
        "b": "A notícia relata o fato recente (quem achou e onde); já o verbete explica o conceito científico geral (o que são fósseis e como se formam).",
        "c": "A notícia usa apenas desenhos e o verbete é proibido de ter imagens.",
        "d": "O verbete de enciclopédia envelhece no dia seguinte e a notícia dura para sempre.",
        "e": "Ambos são textos de opinião pessoal escritos em 1ª pessoa.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A notícia pertence ao campo jornalístico e foca na novidade factual imediata.\n\n- **Etapa 2:** O verbete pertence ao campo das práticas de estudo e pesquisa, sistematizando o conceito científico permanente para consulta escolar."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Em um artigo sobre vulcões, o autor escreveu: 'O magma (rocha derretida extremamente quente que fica abaixo da crosta terrestre) sobe pela chaminé vulcânica'. Que estratégia didática foi usada nos parênteses?",
        "a": "Uma citação direta da fala de um morador assustado.",
        "b": "Uma piada para deixar o texto menos sério.",
        "c": "Uma explicação rápida embutida na própria frase (como um minivocabulário imediato) para que o leitor entenda 'magma' sem parar a leitura.",
        "d": "Uma indicação de cena teatral para o ator gritar.",
        "e": "Uma correção de erro de ortografia da palavra rocha.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Ao usar o termo técnico 'magma', o autor antecipa que um estudante de 5º ano pode não conhecer seu significado exato.\n\n- **Etapa 2:** Por isso, insere entre parênteses a definição simples ('rocha derretida extremamente quente...'), garantindo compreensão contínua."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Ao preparar um cartaz com infográfico sobre 'Economia de Água na Escola', qual combinação de elementos tornará o trabalho da turma um verdadeiro texto multissemiótico de estudo?",
        "a": "Escrever três folhas de caderno com letra miúda sem nenhum título, desenho ou número.",
        "b": "Colar apenas uma foto de praia sem nenhuma palavra nem dado explicativo.",
        "c": "Copiar um poema sobre o mar sem mencionar a escola.",
        "d": "Unir título claro, ícones das torneiras, gráfico comparando o gasto antes e depois, setas de dicas práticas e a fonte dos dados.",
        "e": "Fazer uma lista com o nome dos alunos em ordem alfabética.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Um infográfico eficaz articula texto verbal curto, dados numéricos reais (gráfico) e elementos visuais (ícones e setas).\n\n- **Etapa 2:** Essa combinação permite que qualquer colega que passe pelo corredor entenda o problema, os números e como economizar água."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Qual alternativa resume com perfeição os três gêneros do Campo das Práticas de Estudo e Pesquisa trabalhados neste capítulo?",
        "a": "Divulgação científica: contos de fadas; Verbete: notícia policial; Infográfico: poema sem imagem.",
        "b": "Todos os três gêneros servem para contar histórias inventadas em 1ª pessoa.",
        "c": "Divulgação científica: texto só para doutores; Verbete: lista de preços; Infográfico: pintura a óleo.",
        "d": "Nenhum dos três gêneros utiliza dados reais ou pesquisas de universidades.",
        "e": "Divulgação científica: explica a ciência com clareza; Verbete enciclopédico: define conceitos em seções; Infográfico: une imagem, setas e dados.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O artigo de divulgação científica aproxima a ciência do público; o verbete sistematiza o saber em entradas e subseções.\n\n- **Etapa 2:** O infográfico integra linguagem verbal e visual para explicar processos e dados com alta clareza."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 12)...")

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
lines.append("- KOCH, Ingedore Villaça; ELIAS, Vanda Maria. Ler e Compreender: Os Sentidos do Texto. São Paulo: Contexto, 2016.")
lines.append("- ROJO, Roxane; MOURA, Eduardo (Orgs.). Multiletramentos na Escola. São Paulo: Parábola Editorial, 2012.")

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
    print("[SUCESSO ABSOLUTO] Capítulo 12 homologado com Exit Code 0!")

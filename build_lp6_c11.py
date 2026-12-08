# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 11 de Língua Portuguesa - 6º Ano:
Objeto: Pontuação Sintática e Expressiva: O Emprego da Vírgula nos Termos da Oração, Dois-Pontos e Ponto e Vírgula
Habilidades: EF06LP07, EF06LP11
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-11-pontuacao-sintatica-expressiva/ebooks/ef06lp07-ef06lp11-pontuacao-expressiva-exercicios.md"
TEMP_DRAFT = "temp_draft.md"

GABARITO = [
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A"
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "6º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Sintaxe"
objeto_de_conhecimento: "Pontuação Sintática e Expressiva: O Emprego da Vírgula nos Termos da Oração, Dois-Pontos e Ponto e Vírgula"
habilidades: "EF06LP07, EF06LP11"
ebook_fonte: "ef06lp07-ef06lp11-pontuacao-expressiva.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Pontuação Sintática e Expressiva

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "De acordo com a sintaxe da língua portuguesa, qual é o papel essencial da pontuação?",
            [
                "Organizar as relações lógicas e sintáticas da frase, garantindo clareza e precisão ao texto.",
                "Indicar as paradas obrigatórias para respirar durante a leitura em voz alta.",
                "Enfeitar o texto visualmente para torná-lo mais longo e formal nos cadernos.",
                "Substituir o uso de adjetivos e substantivos nas orações narrativas.",
                "Marcar exclusivamente o fim de histórias em quadrinhos infantis."
            ],
            "A pontuação é um recurso sintático e expressivo que estrutura as relações lógicas e afasta ambiguidades."
        ),
        # Q02 (B)
        (
            "Qual é a estrutura típica da ordem direta na oração da Língua Portuguesa?",
            [
                "Verbo seguido de adjunto adverbial e sem sujeito expresso.",
                "Sujeito acompanhado de Verbo, Complementos Verbais e Adjuntos Adverbiais.",
                "Vocativo no início, seguido de aposto e ponto de exclamação.",
                "Adjunto adverbial no início, verbo no final e sujeito no meio.",
                "Dois-pontos abrindo a oração e reticências no encerramento."
            ],
            "A ordem direta canônica organiza os termos na sequência: Sujeito + Verbo + Complementos + Adjuntos."
        ),
        # Q03 (C)
        (
            "Por que é terminantemente proibido colocar uma vírgula solitária entre o sujeito e o verbo?",
            [
                "Porque o sujeito deve ser sempre uma palavra escrita em letras maiúsculas.",
                "Porque o verbo precisa de pontos de interrogação para ser identificado.",
                "Porque entre o sujeito e o predicado existe um vínculo sintático imediato de concordância.",
                "Porque as orações afirmativas não aceitam sinais de pontuação no meio.",
                "Porque o sujeito é sempre um vocativo independente na narrativa."
            ],
            "O sujeito e o verbo mantêm ligação sintática direta; uma vírgula simples quebra artificialmente essa relação."
        ),
        # Q04 (D)
        (
            "Identifique a oração que viola a proibição de separar o sujeito do predicado por vírgula:",
            [
                "Os pássaros cantavam alegremente no topo da árvore.",
                "A menina estudiosa revisou todas as matérias da prova.",
                "O atleta veloz cruzou a linha de chegada no estádio.",
                "Os novos alunos do colégio, participaram da gincana esportiva.",
                "O vento forte balançava as cortinas brancas da sala."
            ],
            "Em 'Os novos alunos do colégio, participaram...', a vírgula separa indevidamente o sujeito de seu predicador."
        ),
        # Q05 (E)
        (
            "Qual das seguintes frases exemplifica a proibição de separar o verbo de seus complementos por vírgula?",
            [
                "A cozinheira preparou uma sopa deliciosa para a família.",
                "O jardineiro regou as roseiras do parque ao entardecer.",
                "O jovem comprou ingressos para o espetáculo musical.",
                "Eles entregaram o trabalho com antecedência ao professor.",
                "O menino ofereceu, um presente especial para sua mãe querida."
            ],
            "Em 'ofereceu, um presente', a vírgula separa erroneamente o verbo transitivo direto de seu objeto direto."
        ),
        # Q06 (B)
        (
            "Como se conceitua o vocativo no estudo da estrutura oracional?",
            [
                "O termo que qualifica o núcleo do sujeito em orações descritivas.",
                "Um termo independente usado para chamar, invocar ou atrair a atenção do interlocutor.",
                "O verbo auxiliar que forma tempos compostos no modo indicativo.",
                "A palavra que indica o tempo exato em que a ação verbal ocorreu.",
                "O elemento que substitui o ponto-final em diálogos informais."
            ],
            "O vocativo é um chamamento independente e deve ser obrigatoriamente isolado por pontuação."
        ),
        # Q07 (C)
        (
            "Como o vocativo deve ser pontuado na frase segundo as normas gramaticais?",
            [
                "Nunca deve receber vírgulas ao redor de suas letras.",
                "Deve vir sempre entre parênteses no meio do parágrafo.",
                "Deve ser obrigatoriamente isolado por vírgula em qualquer posição da oração.",
                "Deve ser acompanhado unicamente por ponto e vírgula.",
                "Deve ser sublinhado com traço duplo nas redações escolares."
            ],
            "O vocativo deve ser sempre separado por vírgula (no início, meio ou fim da frase)."
        ),
        # Q08 (D)
        (
            "Assinale o enunciado em que o vocativo está pontuado com inteira correção:",
            [
                "Mariana traga o caderno de anotações para mim agora.",
                "Traga Mariana, o caderno de anotações para mim agora.",
                "Traga o caderno de anotações Mariana para mim agora.",
                "Mariana, traga o caderno de anotações para mim agora.",
                "Mariana traga, o caderno de anotações para mim agora."
            ],
            "No início da frase, o vocativo 'Mariana' exige vírgula logo após para marcar o chamamento."
        ),
        # Q09 (E)
        (
            "Qual é a definição gramatical de aposto explicativo no texto?",
            [
                "Um termo que nega a existência do predicado nominal.",
                "Uma palavra estrangeira sem tradução no dicionário escolar.",
                "Um tipo de verbo impessoal que exprime chuva e vento.",
                "Um conectivo de conclusão equivalente a portanto.",
                "Um termo substantivo que explica ou detalha outro termo nominal, devendo vir isolado por vírgulas."
            ],
            "O aposto explicativo esclarece ou detalha um termo anterior e deve vir entre vírgulas."
        ),
        # Q10 (A)
        (
            "Aponte a oração que contém um aposto explicativo perfeitamente pontuado entre vírgulas:",
            [
                "Brasília, a capital do Brasil, foi inaugurada na década de sessenta.",
                "Brasília a capital do Brasil foi inaugurada na década de sessenta.",
                "Brasília a capital, do Brasil foi inaugurada na década de sessenta.",
                "Brasília, a capital do Brasil foi inaugurada, na década de sessenta.",
                "Brasília a capital do Brasil, foi inaugurada na década de sessenta."
            ],
            "'a capital do Brasil' é o aposto explicativo de Brasília, devendo vir delimitado por dupla vírgula."
        ),
        # Q11 (C)
        (
            "Em relação ao aposto especificativo, como a norma culta orienta o uso da pontuação?",
            [
                "Deve vir sempre entre aspas e separado por ponto e vírgula.",
                "Exige travessão duplo obrigatório no início de cada frase.",
                "Não deve ser separado por vírgulas do nome genérico ao qual se liga diretamente.",
                "Deve vir precedido de dois-pontos e ponto de interrogação.",
                "Pode ser pontuado com qualquer sinal sonoro disponível."
            ],
            "O aposto especificativo particulariza um nome comum (ex.: 'o rio Amazonas') e não aceita vírgula."
        ),
        # Q12 (D)
        (
            "Na oração 'Na mochila escolar, havia lápis, canetas, borrachas e réguas', por que as vírgulas foram empregadas entre os objetos?",
            [
                "Para separar o sujeito de seu predicado verbal.",
                "Para isolar um vocativo que interpela o leitor do texto.",
                "Para indicar dúvida quanto à quantidade de materiais.",
                "Para separar elementos coordenados de mesma função sintática em enumeração.",
                "Para destacar o adjetivo escolar no início da oração."
            ],
            "Em enumerações, os termos coordenados de idêntica função sintática são separados por vírgula."
        ),
        # Q13 (E)
        (
            "Qual é a função básica do sinal de dois-pontos (:) na pontuação da escrita?",
            [
                "Encerrar definitivamente um parágrafo longo e complexo.",
                "Indicar uma pergunta retórica sem intenção de resposta.",
                "Marcar uma surpresa alegre com tom enfático.",
                "Substituir o ponto-final em cartas de agradecimento formal.",
                "Anunciar uma enumeração, uma citação direta, uma fala de personagem ou uma explicação."
            ],
            "Os dois-pontos funcionam como marcador de suspensão que anuncia fala, enumeração ou esclarecimento."
        ),
        # Q14 (A)
        (
            "Considere a frase: 'O professor fez um pedido importante: prestem atenção ao recado'. Qual é a função dos dois-pontos?",
            [
                "Introduzir uma fala ou esclarecimento explicativo sobre o pedido feito.",
                "Indicar que o professor teve uma crise de tosse na sala.",
                "Substituir a conjunção aditiva e em período composto.",
                "Marcar o fim da aula de modo inesperado.",
                "Separar o sujeito do predicado nominal na oração."
            ],
            "Os dois-pontos introduzem a declaração esclarecedora que detalha o pedido mencionado anteriormente."
        ),
        # Q15 (B)
        (
            "Quando devemos usar a vírgula antes da conjunção adversativa 'mas'?",
            [
                "Nunca, pois conjunções não aceitam sinais de pontuação.",
                "Sempre que ela unir orações introduzindo ideia de contraste ou oposição.",
                "Apenas se o período tiver mais de dez palavras difíceis.",
                "Somente quando a oração for terminada por ponto de exclamação.",
                "Apenas em títulos de livros de ficção científica."
            ],
            "A conjunção adversativa 'mas' que une orações coordenadas de sentido oposto deve ser precedida de vírgula."
        ),
        # Q16 (D)
        (
            "Qual das opções abaixo apresenta pontuação correta com a conjunção adversativa 'mas'?",
            [
                "O menino queria brincar no parque mas começou a chover forte.",
                "O menino queria, brincar no parque mas começou a chover forte.",
                "O menino queria brincar no parque mas, começou a chover forte.",
                "O menino queria brincar no parque, mas começou a chover forte.",
                "O menino, queria brincar no parque mas começou a chover, forte."
            ],
            "A vírgula antecede obrigatoriamente a conjunção 'mas' ao introduzir a oração adversativa."
        ),
        # Q17 (E)
        (
            "Em que situação o ponto e vírgula (;) é especialmente indicado no texto?",
            [
                "Para abrir diálogos entre duas personagens no conto.",
                "Para fazer perguntas diretas com tom de desconfiança.",
                "Para destacar nomes de cidades famosas no mapa.",
                "Para encerrar a introdução de redações escolares.",
                "Para separar orações coordenadas longas que já possuam vírgulas internas ou itens de uma lista."
            ],
            "O ponto e vírgula é ideal para organizar períodos extensos com divisões internas ou enumerações em tópicos."
        ),
        # Q18 (A)
        (
            "Analise a oração: 'Ontem, os estudantes visitaram a biblioteca'. Como a gramática classifica a vírgula após 'Ontem'?",
            [
                "Facultativa, pois trata-se de um adjunto adverbial de tempo de pequena extensão.",
                "Proibida, porque quebra a concordância entre ontem e estudantes.",
                "Obrigatória, por se tratar de um vocativo de tempo verbal.",
                "Incorreta, pois advérbios temporais só aceitam ponto e vírgula.",
                "Condicional, válida somente em dias úteis da semana."
            ],
            "Adjuntos adverbiais curtos (1 ou 2 palavras) antepostos admitem vírgula facultativa."
        ),
        # Q19 (B)
        (
            "Na oração 'Durante as férias de verão no litoral sul, nós descansamos muito', o uso da vírgula é:",
            [
                "Facultativo, pois advérbios de lugar nunca exigem vírgula.",
                "Obrigatório, porque o adjunto adverbial é de grande extensão e está anteposto.",
                "Proibido, porque separa o predicado do sujeito elíptico nós.",
                "Desnecessário, devendo ser trocado por travessão simples.",
                "Incorreto, pois orações narrativas não aceitam adjuntos no início."
            ],
            "Adjunto adverbial longo (3 ou mais palavras) deslocado para o início da oração exige vírgula obrigatória."
        ),
        # Q20 (C)
        (
            "Observe as expressões: 'ou seja', 'isto é', 'por exemplo'. Como devem ser pontuadas na frase?",
            [
                "Sempre sem nenhuma vírgula antes ou depois.",
                "Apenas com ponto de exclamação no encerramento.",
                "Obrigatoriamente isoladas por vírgulas por serem expressões explicativas.",
                "Entre aspas duplas e sem qualquer sinal gráfico.",
                "Com dois-pontos antes e ponto e vírgula depois."
            ],
            "Expressões retificativas e explicativas ('isto é', 'ou seja', 'por exemplo') devem vir delimitadas por vírgulas."
        )
    ]

    q_data_int = [
        # Q21 (E)
        (
            "Compare os enunciados:\nI. 'Vamos comer, crianças!'\nII. 'Vamos comer crianças!'\nQual é a diferença de sentido provocada pela vírgula?",
            [
                "Em I e II as crianças praticam a ação de cozinhar o jantar.",
                "Em II as crianças são chamadas com muito carinho para a mesa.",
                "Em I a palavra crianças funciona como sujeito paciente da oração.",
                "A vírgula não altera o sentido gramatical da frase em nenhuma língua.",
                "Em I 'crianças' é vocativo (chamamento); em II 'crianças' passa a ser objeto direto de comer."
            ],
            "A presença da vírgula marca o vocativo em I; a ausência em II transforma 'crianças' no alimento ingerido."
        ),
        # Q22 (A)
        (
            "Examine as frases:\nI. 'O poeta Carlos Drummond nasceu em Minas Gerais.'\nII. 'Carlos Drummond, o poeta de Itabira, nasceu em Minas Gerais.'\nPor que apenas a frase II possui vírgulas?",
            [
                "Porque em I temos aposto especificativo (sem vírgula) e em II temos aposto explicativo (entre vírgulas).",
                "Porque em I o sujeito é indeterminado e em II o sujeito é composto.",
                "Porque o nome Carlos Drummond só aceita pontuação quando estiver no meio da frase.",
                "Porque a palavra poeta é um verbo de ligação que atrai vírgulas em II.",
                "Porque Minas Gerais é um substantivo que exige travessão duplo em I."
            ],
            "O aposto especificativo não aceita vírgula ('o poeta Carlos Drummond'); já o explicativo exige vírgulas."
        ),
        # Q23 (B)
        (
            "Considere a frase: 'O diretor da instituição de ensino, convocou os professores para uma reunião'. Qual é a falha de pontuação?",
            [
                "Falta um ponto e vírgula logo após a palavra instituição.",
                "O sujeito 'O diretor da instituição de ensino' foi indevidamente separado de seu verbo pela vírgula.",
                "A palavra reunião deveria estar isolada por travessões duplos.",
                "O verbo convocou deveria vir acompanhado de ponto de interrogação.",
                "O termo professores é um vocativo que exige exclamação."
            ],
            "Uma vírgula solitária nunca pode separar o sujeito de seu predicado verbal, configurando erro sintático."
        ),
        # Q24 (C)
        (
            "Como se deve pontuar a frase caso o adjunto adverbial seja intercalado entre o sujeito e o verbo?",
            [
                "Colocando apenas uma vírgula antes do verbo principal.",
                "Colocando ponto-final antes do adjunto e vírgula depois.",
                "Isolando o adjunto adverbial por duas vírgulas (uma antes e outra depois).",
                "Retirando todos os sinais gráficos de pontuação da oração.",
                "Substituindo o verbo por uma conjunção coordenativa."
            ],
            "O termo intercalado deve vir entre duas vírgulas para não quebrar incorretamente o nexo sujeito-verbo."
        ),
        # Q25 (D)
        (
            "Assinale o enunciado em que o adjunto adverbial intercalado está corretamente isolado por dupla vírgula:",
            [
                "Os pesquisadores durante a conferência internacional, apresentaram o novo relatório.",
                "Os pesquisadores, durante a conferência internacional apresentaram o novo relatório.",
                "Os pesquisadores durante a conferência, internacional apresentaram o novo relatório.",
                "Os pesquisadores, durante a conferência internacional, apresentaram o novo relatório.",
                "Os pesquisadores durante a conferência internacional apresentaram, o novo relatório."
            ],
            "O adjunto adverbial longo intercalado 'durante a conferência internacional' está corretamente delimitado por vírgulas."
        ),
        # Q26 (A)
        (
            "Em qual das frases abaixo a vírgula foi empregada para marcar a elipse (omissão) de um verbo anteriormente citado?",
            [
                "Lucas prefere suco de maracujá; seu irmão, água de coco fresca.",
                "Lucas, seu irmão e seus primos compraram água de coco no quiosque.",
                "Ontem à tarde, Lucas tomou água de coco na orla da praia.",
                "Lucas comprou água de coco, mas esqueceu o dinheiro em casa.",
                "O rapaz tomou água de coco, pois estava com muita sede."
            ],
            "A vírgula em 'seu irmão, água de coco' assinala a omissão por elipse do verbo 'prefere'."
        ),
        # Q27 (B)
        (
            "Considere o trecho: 'A tecnologia trouxe muitos benefícios para a sociedade contemporânea; todavia, gerou novos desafios éticos'. Qual é o papel do ponto e vírgula e da vírgula?",
            [
                "Marcar uma dúvida sobre o progresso e abrir um diálogo fictício.",
                "Separar duas orações coordenadas extensas e isolar a conjunção adversativa deslocada 'todavia'.",
                "Indicar que a frase foi transcrita de uma mensagem em redes sociais.",
                "Separar o sujeito composto do predicado nominal da segunda oração.",
                "Substituir o ponto-final em períodos poéticos de rima livre."
            ],
            "O ponto e vírgula separa as orações e a vírgula isola a conjunção adversativa 'todavia'."
        ),
        # Q28 (C)
        (
            "Na oração 'Ela comprou pães, queijos, frutas e sucos', por que não há vírgula imediatamente antes da palavra 'sucos'?",
            [
                "Porque sucos é um substantivo próprio que rejeita pontuação.",
                "Porque frutas e sucos formam uma locução adverbial de causa.",
                "Porque o último elemento da enumeração já vem introduzido pela conjunção aditiva 'e'.",
                "Porque palavras terminadas em s dispensam sinais gráficos na frase.",
                "Porque o predicado é nominal e anula o uso de vírgulas no final."
            ],
            "A conjunção aditiva 'e' já cumpre o papel de conectar o último elemento da série, dispensando a vírgula."
        ),
        # Q29 (D)
        (
            "Em que circunstância a conjunção aditiva 'e' PODE vir precedida de vírgula na norma culta?",
            [
                "Sempre que o verbo da oração seguinte for transitivo direto.",
                "Apenas quando a oração falar sobre acontecimentos históricos do passado.",
                "Nunca, pois a conjunção e anula categoricamente qualquer sinal de pontuação.",
                "Quando unir orações que possuem sujeitos diferentes no período composto.",
                "Somente quando a primeira palavra for um advérbio de intensidade."
            ],
            "A vírgula antes do 'e' é permitida e recomendada quando as orações coordenadas têm sujeitos diferentes."
        ),
        # Q30 (E)
        (
            "Assinale o exemplo em que a vírgula antes do 'e' é legítima por conectar orações com sujeitos distintos:",
            [
                "O menino correu para casa, e tomou um banho quente bem rápido.",
                "A aluna estudou toda a matéria, e tirou nota dez na prova final.",
                "Nós compramos os ingressos pela internet, e entramos logo no cinema.",
                "O vento soprava forte nas montanhas, e derrubava os galhos secos.",
                "O sol despontou radiante no horizonte, e os pescadores lançaram as redes ao mar."
            ],
            "A primeira oração tem sujeito 'O sol'; a segunda oração tem sujeito 'os pescadores'. Sujeitos distintos autorizam a vírgula."
        ),
        # Q31 (B)
        (
            "Analise a oração: 'A cidade de São Paulo abriga milhões de habitantes de diversas origens'. Qual é a justificativa para a ausência de vírgulas?",
            [
                "A frase está em ordem indireta e os advérbios são muito curtos.",
                "A oração está rigorosamente na ordem direta e 'de São Paulo' é aposto especificativo.",
                "São Paulo é uma capital de estado e capitais não aceitam pontuação.",
                "O sujeito é composto por milhões de pessoas anônimas.",
                "O verbo abrigar é impessoal e não admite vírgulas no predicado."
            ],
            "Na ordem direta canônica e com aposto especificativo ('de São Paulo'), não há justificativa sintática para vírgulas."
        ),
        # Q32 (C)
        (
            "Considere a fala de uma personagem: 'A professora afirmou: — Amanhã faremos o experimento no laboratório'. Qual sinal de pontuação introduz a fala no diálogo?",
            [
                "O ponto e vírgula posicionado antes do travessão.",
                "As reticências indicando hesitação da professora.",
                "Os dois-pontos que anunciam a reprodução do discurso direto.",
                "A vírgula simples após o adjunto adverbial de lugar.",
                "Os parênteses curvos que isolam o nome do colégio."
            ],
            "Os dois-pontos anunciam a fala direta da personagem, sucedidos pelo travessão de diálogo."
        ),
        # Q33 (D)
        (
            "Em relação ao uso das aspas (\" \"), qual é a sua principal função sintática e expressiva em textos jornalísticos?",
            [
                "Indicar que a frase está escrita com erros propositais de concordância.",
                "Substituir o ponto-final ao término de parágrafos expositivos.",
                "Destacar nomes próprios de presidentes da república.",
                "Demarcar citações textuais diretas de falas de entrevistados ou palavras em sentido irônico/figurado.",
                "Separar o predicado verbal do sujeito paciente na passiva."
            ],
            "As aspas demarcam falas literais citadas de fontes jornalísticas ou expressões usadas com sentido especial/irônico."
        ),
        # Q34 (E)
        (
            "Observe o enunciado: 'Ele comprou tudo o que precisava: ferramentas novas, pregos, martelo e tintas'. Qual é a função dos dois-pontos?",
            [
                "Encerrar a oração com tom de mistério e desconfiança.",
                "Separar o verbo transitivo de seu sujeito indeterminado.",
                "Introduzir um vocativo apelativo que interpela o vendedor.",
                "Substituir a conjunção explicativa porque em oração narrativa.",
                "Anunciar um aposto enumerativo que especifica a palavra 'tudo'."
            ],
            "Os dois-pontos anunciam a enumeração explicativa ('ferramentas novas, pregos...') que desdobra o termo 'tudo'."
        ),
        # Q35 (A)
        (
            "Qual das seguintes frases apresenta pontuação adequada segundo a norma culta?",
            [
                "Caros colegas, apresentamos com alegria o novo projeto da turma.",
                "Caros colegas apresentamos, com alegria o novo projeto da turma.",
                "Caros, colegas apresentamos com alegria o novo projeto da turma.",
                "Caros colegas apresentamos com alegria, o novo projeto da turma.",
                "Caros colegas apresentamos com alegria o novo projeto, da turma."
            ],
            "O vocativo 'Caros colegas' no início da oração está perfeitamente delimitado pela vírgula."
        ),
        # Q36 (C)
        (
            "Em 'A lua brilhava no céu escuro; as estrelas piscavam suavemente', qual foi a razão do uso do ponto e vírgula?",
            [
                "Isolar um aposto especificativo que define as estrelas da noite.",
                "Indicar que o falante realizou uma parada para tossir durante o conto.",
                "Separar duas orações coordenadas assindéticas que possuem estreita relação de sentido.",
                "Anunciar uma pergunta direta formulada pelos astrônomos.",
                "Substituir as aspas duplas de uma citação científica da NASA."
            ],
            "O ponto e vírgula separa orações coordenadas assindéticas paralelas que formam uma unidade temática harmoniosa."
        ),
        # Q37 (D)
        (
            "Assinale o enunciado em que a vírgula é OBRIGATÓRIA devido à extensão do adjunto adverbial anteposto:",
            [
                "Aqui nós encontramos paz e sossego para estudar.",
                "Ontem os alunos assistiram ao documentário sobre o clima.",
                "Hoje todos os funcionários compareceram ao trabalho cedo.",
                "Nas primeiras horas da manhã de domingo na praia, muitos esportistas já treinavam.",
                "Sempre ele chegava pontualmente às reuniões do clube."
            ],
            "O adjunto 'Nas primeiras horas da manhã de domingo na praia' é de grande extensão (nove palavras), exigindo vírgula mandatória."
        ),
        # Q38 (E)
        (
            "Identifique a oração com pontuação INCORRETA pela quebra indevida da regência verbal:",
            [
                "O escritor autografou os livros de poesias para os admiradores.",
                "A diretora anunciou a data oficial do início das aulas presenciais.",
                "Os estudantes entregaram as redações corrigidas ao professor.",
                "O jardineiro podou os arbustos secos da entrada do casarão.",
                "O médico receitou aos pacientes debilitados, os medicamentos necessários para a recuperação."
            ],
            "Em 'receitou aos pacientes debilitados, os medicamentos...', a vírgula separa indevidamente o verbo de seu objeto direto."
        ),
        # Q39 (A)
        (
            "Na oração 'Sim, nós aceitamos o convite para a festa junina', qual é a justificativa gramatical para o uso da vírgula?",
            [
                "Isolar a palavra de afirmação enfática colocada no início da oração.",
                "Separar o sujeito do predicado nominal do período.",
                "Indicar uma dúvida do falante sobre o comparecimento à festa.",
                "Transformar a frase afirmativa em uma pergunta indireta formal.",
                "Substituir o ponto e vírgula em respostas muito rápidas."
            ],
            "Palavras de afirmação ('sim') ou negação ('não') no início da frase exigem vírgula para marcar a ênfase discursiva."
        ),
        # Q40 (B)
        (
            "Considere o período: 'Não desista dos seus objetivos, pois o sucesso virá com dedicação'. Por que a vírgula foi inserida antes de 'pois'?",
            [
                "Porque a palavra sucesso é um substantivo que atrai pontuação.",
                "Porque a vírgula antecede obrigatoriamente a oração coordenada explicativa introduzida por pois.",
                "Porque o sujeito da segunda oração é indeterminado e impessoal.",
                "Porque frases com verbos no imperativo proíbem pontos-finais.",
                "Porque o advérbio dedicação exige pausa respiratória do leitor."
            ],
            "Orações coordenadas explicativas iniciadas por 'pois', 'porque' ou 'que' devem vir precedidas de vírgula."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise as três orações quanto à pontuação:\n1. 'O cientista brasileiro, dedicou anos de estudo à física.'\n2. 'O cientista brasileiro dedicou, anos de estudo à física.'\n3. 'O cientista brasileiro dedicou anos de estudo, à física.'\nO que podemos afirmar?",
            [
                "Todas as orações estão perfeitamente pontuadas segundo a gramática normativa.",
                "Apenas a oração 1 está correta porque valoriza o sujeito da oração.",
                "Apenas a oração 2 está correta porque isola o verbo transitivo direto.",
                "Todas as três orações contêm erros de pontuação por inserirem vírgulas solitárias que quebram a ordem direta.",
                "A oração 3 é a única correta porque separa o objeto direto do indireto."
            ],
            "Alternativa (D).",
            "Identificar as três proibições capitais da vírgula sintática na ordem direta da oração.",
            "Constatar que 1 separa sujeito e verbo, 2 separa verbo e objeto direto, e 3 separa objeto direto de indireto, sendo todas erradas."
        ),
        # Q42 (E)
        (
            "Considere o texto: 'O experiente arqueólogo que descobriu as ruínas incas participou da conferência em Lima'. Como a inserção de vírgulas em torno de 'que descobriu as ruínas incas' altera o sentido da oração?",
            [
                "Torna a frase incoerente e gramaticalmente incorreta para o padrão culto.",
                "Indica que o arqueólogo não encontrou ruína nenhuma durante as escavações.",
                "Transforma o verbo descobriu em um verbo impessoal meteorológico.",
                "Altera a regência do verbo participar para transitivo direto.",
                "Muda o sentido de restritivo (apenas aquele arqueólogo específico) para explicativo (uma característica de todos ou do único arqueólogo do contexto)."
            ],
            "Alternativa (E).",
            "Diferenciar a oração subordinada adjetiva restritiva (sem vírgulas) da adjetiva explicativa (entre vírgulas).",
            "Reconhecer que sem vírgulas restringe-se o universo dos arqueólogos; com vírgulas, atribui-se uma explicação definidora ao sujeito."
        ),
        # Q43 (A)
        (
            "Avalie o emprego das vírgulas no período: 'O rio Tietê, o mais importante curso de água do estado de São Paulo, nasce em Salesópolis, no interior paulista'. Qual é a função sintática dos dois blocos entre vírgulas?",
            [
                "O primeiro bloco é um aposto explicativo; o segundo bloco é um adjunto adverbial de lugar explicativo.",
                "O primeiro bloco é um vocativo enfático; o segundo bloco é um objeto indireto preposicionado.",
                "Ambos os blocos são sujeitos compostos coordenados por vírgula assindética.",
                "O primeiro bloco é predicativo do sujeito; o segundo bloco é predicado verbal.",
                "Ambos os blocos são orações subordinadas substantivas sem conectivo."
            ],
            "Alternativa (A).",
            "Identificar o primeiro termo entre vírgulas ('o mais importante curso...') como aposto explicativo de Tietê.",
            "Identificar o termo após Salesópolis ('no interior paulista') como adjunto adverbial explicativo/restritivo da localidade."
        ),
        # Q44 (B)
        (
            "Examine a pontuação em: 'Se todos colaborarem ativamente na coleta seletiva, a cidade ficará mais limpa e sustentável'. Por que a vírgula é obrigatória após 'seletiva'?",
            [
                "Porque separa o sujeito cidade do adjetivo sustentável.",
                "Porque a oração subordinada adverbial condicional está anteposta à oração principal.",
                "Porque a conjunção se proíbe o uso de ponto-final no encerramento.",
                "Porque a palavra cidade exige isolamento gráfico na norma-padrão.",
                "Porque verbos de colaboração não aceitam períodos simples."
            ],
            "Alternativa (B).",
            "Identificar a estrutura do período composto por subordinação com a oração adverbial no início ('Se todos colaborarem...').",
            "Aplicar a regra sintática: toda oração subordinada adverbial anteposta à principal exige vírgula obrigatória de separação."
        ),
        # Q45 (C)
        (
            "Considere a frase: 'O escritor produziu contos, crônicas e ensaios; a artista plástica, gravuras e esculturas'. O que justificou o emprego do ponto e vírgula e da vírgula na segunda oração?",
            [
                "O ponto e vírgula encerra o livro e a vírgula marca um vocativo.",
                "O ponto e vírgula indica ironia e a vírgula separa dois sujeitos compostos.",
                "O ponto e vírgula separa duas orações com estruturas paralelas e a vírgula marca a elipse do verbo 'produziu'.",
                "O ponto e vírgula introduz uma pergunta direta e a vírgula isola um advérbio longo.",
                "Ambos os sinais foram utilizados por mera escolha decorativa sem base na gramática."
            ],
            "Alternativa (C).",
            "Analisar o paralelismo sintático entre as orações coordenadas extensas que já possuem enumeração interna.",
            "Reconhecer que o ponto e vírgula delimita as orações paralelas e a vírgula substitui por elipse a forma verbal 'produziu'."
        ),
        # Q46 (D)
        (
            "Analise a ambiguidade na manchete: 'O presidente da assembleia cumprimentou o deputado preocupado'. Como o uso da vírgula pode esclarecer quem estava de fato preocupado?",
            [
                "Não há como esclarecer a frase sem trocar todos os substantivos por pronomes.",
                "Basta colocar uma vírgula após a palavra presidente para isolar o sujeito.",
                "Deve-se colocar ponto de interrogação no início e aspas no final da frase.",
                "Se a vírgula for colocada antes de 'preocupado' ('deputado, preocupado'), o termo passa a referir-se ao estado do deputado no momento.",
                "A vírgula antes de preocupado tornaria a oração incompreensível e incoerente."
            ],
            "Alternativa (D).",
            "Examinar a ambiguidade sintática: 'preocupado' pode ser adjunto adnominal do deputado ou predicativo do sujeito/objeto.",
            "Constatar que a vírgula ('deputado, preocupado') isola o predicativo, esclarecendo com precisão o estado do referente."
        ),
        # Q47 (E)
        (
            "Considere a pontuação: 'Pedro não compareceu à cerimônia de formatura, contudo enviou uma mensagem calorosa'. Se deslocarmos a conjunção 'contudo' para depois de 'enviou', como fica a pontuação?",
            [
                "Pedro não compareceu à formatura; enviou contudo uma mensagem calorosa.",
                "Pedro não compareceu à formatura, enviou, contudo uma mensagem calorosa.",
                "Pedro não compareceu à formatura enviou contudo, uma mensagem calorosa.",
                "Pedro não compareceu à formatura: enviou contudo uma mensagem calorosa.",
                "Pedro não compareceu à cerimônia de formatura; enviou, contudo, uma mensagem calorosa."
            ],
            "Alternativa (E).",
            "Identificar o deslocamento da conjunção adversativa para o interior da oração coordenada.",
            "Aplicar a regra: conjunções adversativas deslocadas devem vir obrigatoriamente isoladas por vírgulas (entre vírgulas)."
        ),
        # Q48 (A)
        (
            "Examine a oração: 'Não coma doces em excesso, porque isso prejudica sua saúde bucal'. Qual é a razão sintática da vírgula antes de 'porque'?",
            [
                "Separar a oração coordenada explicativa que fornece a justificativa para a recomendação imperativa anterior.",
                "Isolar um vocativo que interpela o dentista responsável pela saúde.",
                "Indicar que a oração principal possui sujeito indeterminado plural.",
                "Marcar uma dúvida retórica sobre o consumo de açúcar na infância.",
                "Transformar a frase afirmativa em período simples com elipse verbal."
            ],
            "Alternativa (A).",
            "Identificar a correlação lógica entre a primeira oração imperativa ('Não coma doces...') e a justificativa subsequente.",
            "Concluir que orações explicativas iniciadas por 'porque' exigem vírgula obrigatória para delimitar a relação de coordenação."
        ),
        # Q49 (B)
        (
            "Observe as duas versões de um bilhete:\nVersão 1: 'Perdão impossível esquecer seu aniversário.'\nVersão 2A: 'Perdão, impossível esquecer seu aniversário.'\nVersão 2B: 'Perdão impossível, esquecer seu aniversário.'\nO que esse exemplo demonstra sobre a vírgula?",
            [
                "Demonstra que a pontuação não tem nenhum efeito sobre a comunicação humana.",
                "Demonstra que a posição da vírgula define o sentido discursivo, podendo salvar ou arruinar o recado transmitido.",
                "Demonstra que o bilhete deveria ter sido redigido apenas em letras minúsculas sem espaços.",
                "Demonstra que a palavra perdão só pode ser utilizada no tempo futuro do indicativo.",
                "Demonstra que frases nominais exigem obrigatoriamente ponto e vírgula."
            ],
            "Alternativa (B).",
            "Comparar 2A ('Perdão, impossível esquecer...' = pede perdão e diz que jamais esqueceria) com 2B ('Perdão impossível...' = afirma que não há perdão).",
            "Reconhecer o poder semântico da vírgula em definir e transformar por completo o sentido do discurso."
        ),
        # Q50 (C)
        (
            "Na oração 'O talentoso maestro brasileiro, regeu a orquestra com precisão impecável', como corrigir o erro segundo a norma culta?",
            [
                "Acrescentando outra vírgula após a palavra orquestra.",
                "Substituindo a vírgula por dois-pontos e travessão.",
                "Eliminando a vírgula após a palavra 'brasileiro', restabelecendo a união direta entre sujeito e verbo.",
                "Colocando a palavra orquestra entre aspas duplas no final.",
                "Trocando a forma verbal regeu por uma locução no futuro."
            ],
            "Alternativa (C).",
            "Identificar a quebra sintática indevida entre o sujeito ('O talentoso maestro brasileiro') e o verbo nocional ('regeu').",
            "Aplicar a correção normativa: suprimir a vírgula solitária para restabelecer o encadeamento direto da oração."
        ),
        # Q51 (D)
        (
            "Considere o enunciado: 'Eram necessários três elementos para a expedição científica: mapas precisos, bússola confiável e mantimentos'. Que função os dois-pontos exercem?",
            [
                "Separar o predicativo do sujeito de uma oração nominal incompleta.",
                "Introduzir uma oração interrogativa com ponto de interrogação oculto.",
                "Marcar uma hesitação do narrador diante dos perigos da floresta.",
                "Anunciar uma enumeração esclarecedora que funciona como aposto dos elementos citados.",
                "Substituir o travessão de diálogo em texto sem personagens falantes."
            ],
            "Alternativa (D).",
            "Verificar a presença de termo resumidor ou catafórico ('três elementos') que cria expectativa informativa no leitor.",
            "Reconhecer que os dois-pontos abrem o segmento enumerativo que detalha quais são os três elementos necessários."
        ),
        # Q52 (E)
        (
            "Em 'Os alunos estudaram com afinco, e os professores prepararam testes estimulantes', qual critério gramatical autoriza a vírgula antes do 'e'?",
            [
                "O fato de os verbos estarem conjugados na 3ª pessoa do singular.",
                "A presença de adjuntos adverbiais longos no meio de cada oração.",
                "A exigência de que a palavra professores seja sempre isolada por pontuação.",
                "A existência de apostos explicativos em ambas as metades do período.",
                "O fato de as duas orações coordenadas aditivas possuírem sujeitos gramaticais diferentes ('Os alunos' e 'os professores')."
            ],
            "Alternativa (E).",
            "Identificar os sujeitos de cada oração: na 1ª oração é 'Os alunos'; na 2ª oração é 'os professores'.",
            "Aplicar a regra facultativa culta: quando orações coordenadas unidas por 'e' têm sujeitos distintos, a vírgula é plenamente admitida."
        ),
        # Q53 (A)
        (
            "Considere a sentença: 'Machado de Assis, fundador da Academia Brasileira de Letras, imortalizou personagens memoráveis'. Se substituirmos as vírgulas por travessões duplos, o que ocorre com a correção gramatical?",
            [
                "A correção gramatical é mantida integralmente, pois travessões duplos podem isolar apostos explicativos.",
                "A frase torna-se incorreta porque travessões só são usados em diálogos teatrais.",
                "O termo Machado de Assis deixa de ser o sujeito e passa a ser vocativo.",
                "O verbo imortalizou perde sua transitividade direta no predicado verbal.",
                "O período transforma-se obrigatoriamente em uma pergunta retórica sem sentido."
            ],
            "Alternativa (A).",
            "Verificar as opções estilísticas de isolamento do aposto explicativo na escrita culta.",
            "Constatar que a tradição gramatical aceita indistintamente o uso de vírgulas, travessões duplos ou parênteses para isolar apostos."
        ),
        # Q54 (B)
        (
            "Em relação ao uso de reticências (...) em textos narrativos e literários, qual é o seu principal efeito de sentido?",
            [
                "Indicar certeza absoluta e encerramento categórico da narrativa.",
                "Sugerir interrupção de pensamento, hesitação, continuidade em aberto ou mistério para a imaginação do leitor.",
                "Substituir os dois-pontos na abertura de citações bibliográficas da ABNT.",
                "Corrigir erros de ortografia cometidos por personagens infantis.",
                "Garantir que todos os substantivos da frase fiquem no plural coletivo."
            ],
            "Alternativa (B).",
            "Analisar o valor expressivo e estilístico das reticências na prosa literária.",
            "Reconhecer que o sinal suspende o fluxo da oração, sugerindo ideias não verbalizadas, suspense ou hesitação emocional."
        ),
        # Q55 (C)
        (
            "Analise a oração: 'Muito obrigado pela sua atenção, estimada professora'. Por que a vírgula é estritamente necessária antes de 'estimada professora'?",
            [
                "Porque estimada professora é o sujeito simples do verbo agradecer.",
                "Porque agradecimentos formais não aceitam pontos-finais no encerramento.",
                "Porque o termo funciona como vocativo no final da frase, exigindo isolamento por vírgula.",
                "Porque palavras terminadas em a no vocabulário exigem pausa silábica.",
                "Porque a frase está em ordem direta e exige vírgula para marcar o objeto indireto."
            ],
            "Alternativa (C).",
            "Identificar o papel discursivo de 'estimada professora' como chamamento direcionado à interlocutora.",
            "Aplicar a regra universal do vocativo: o termo independente deve vir sempre isolado por vírgula em qualquer posição."
        ),
        # Q56 (D)
        (
            "Considere a pontuação no trecho: 'A água do lago estava límpida, calma, transparente e convidativa'. O que orienta o uso das vírgulas nessa frase?",
            [
                "A separação do sujeito composto do seu verbo de ligação.",
                "O isolamento de orações subordinadas substantivas reduzidas de infinitivo.",
                "A introdução de falas de personagens em discurso direto de conto.",
                "A separação de predicativos do sujeito coordenados em enumeração.",
                "A indicação de que o lago secou durante o período de estiagem severa."
            ],
            "Alternativa (D).",
            "Identificar os adjetivos que funcionam como predicativo do sujeito associados ao verbo 'estava'.",
            "Reconhecer que elementos de mesma função sintática dispostos em série enumerativa devem ser separados por vírgula."
        ),
        # Q57 (E)
        (
            "Examine o período: 'Embora a chuva estivesse forte, os atletas compareceram ao treino no estádio'. Qual é a regra de pontuação aplicada?",
            [
                "Vírgula facultativa porque a palavra forte é um adjetivo singular.",
                "Vírgula proibida porque separa a causa da consequência do treino.",
                "Vírgula recomendada apenas em textos esportivos de jornalismo.",
                "Vírgula que marca a elipse do verbo treinar na segunda oração.",
                "Vírgula obrigatória porque a oração subordinada adverbial concessiva está anteposta à oração principal."
            ],
            "Alternativa (E).",
            "Identificar a conjunção concessiva 'Embora' introduzindo oração subordinada adverbial no início do período.",
            "Aplicar a regra normativa: orações subordinadas adverbiais antepostas à oração principal exigem vírgula obrigatória."
        ),
        # Q58 (A)
        (
            "Observe a frase: 'Durante o recreio na quadra de esportes, os alunos do 6º ano organizaram um torneio de queimada'. Como a vírgula organiza o raciocínio do leitor?",
            [
                "Delimita a circunstância de tempo e lugar anteposta, permitindo identificar com clareza o sujeito 'os alunos' e a ação desenvolvida.",
                "Impede que o torneio de queimada seja realizado em dias de chuva no colégio.",
                "Indica que apenas os alunos que gostam de esportes participaram da atividade recreativa.",
                "Substitui o uso de pronomes demonstrativos para indicar o local da partida.",
                "Transforma a palavra quadra em um vocativo que chama a atenção dos juízes."
            ],
            "Alternativa (A).",
            "Analisar o efeito cognitivo e discursivo da pontuação sintática na leitura.",
            "Reconhecer que delimitar o adjunto adverbial longo anteposto afasta ambiguidades e permite ao leitor focar no núcleo oracional."
        ),
        # Q59 (B)
        (
            "Considere as opções abaixo. Em qual delas o emprego do ponto e vírgula está plenamente de acordo com as recomendações da norma culta?",
            [
                "O pássaro voou; para o alto da montanha verdejante ao entardecer.",
                "Uns preferiam caminhar pela praia ao nascer do sol; outros, pedalar pela ciclovia da orla.",
                "A menina comprou; frutas frescas na feira livre do bairro.",
                "Todos os convidados chegaram pontualmente; à comemoração de aniversário.",
                "O professor explicou; as normas de convivência na primeira semana de aula."
            ],
            "Alternativa (B).",
            "Verificar as situações de emprego do ponto e vírgula: orações coordenadas antitéticas ou paralelas com elipse verbal.",
            "Constatar que na alternativa B o ponto e vírgula articula duas orações paralelas e a vírgula marca a elipse do verbo 'preferiam'."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão a relevância do domínio dos sinais de pontuação para o estudante de 6º ano?",
            [
                "Serve apenas para evitar que o leitor fique sem fôlego ao ler parágrafos compridos em sala de aula.",
                "É um recurso mecânico que só deve ser memorizado na véspera de provas de língua portuguesa.",
                "Permite ao estudante estruturar seu pensamento por escrito com clareza, organizar as relações sintáticas e garantir a expressividade adequada de seus textos.",
                "Substitui o aprendizado de vocabulário e ortografia no desenvolvimento da competência leitora.",
                "Garante que todos os períodos devam ter obrigatoriamente a mesma quantidade de vírgulas e dois-pontos."
            ],
            "Alternativa (C).",
            "Sintetizar o papel formativo da pontuação sintática e expressiva no Ensino Fundamental II.",
            "Reconhecer que pontuar com consciência capacita o jovem autor a expressar nuances de sentido, clareza e autonomia textual."
        )
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data_basico, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_int, 1):
        idx = idx_offset + 20
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "intermediario"))
    # 41-60
    for idx_offset, (enunc, alts, res, et1, et2) in enumerate(q_data_dif, 1):
        idx = idx_offset + 40
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, (res, et1, et2), "dificil"))

    body = frontmatter
    current_sec = "basico"
    for q in all_q:
        idx, enunc, alts, gab, res_data, dif = q
        if dif == "intermediario" and current_sec == "basico":
            body += "\n## Nível Intermediário (Questões 21 a 40)\n\n"
            current_sec = "intermediario"
        elif dif == "dificil" and current_sec == "intermediario":
            body += "\n## Nível Difícil (Questões 41 a 60)\n\n"
            current_sec = "dificil"

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP07 | dificuldade: {dif} | objeto: pontuacao-sintatica-expressiva -->\n"
        body += tag
        body += f"### Questão {idx:02d}\n\n"
        body += f"{enunc}\n\n"
        body += f"a) {alts[0]}\n"
        body += f"b) {alts[1]}\n"
        body += f"c) {alts[2]}\n"
        body += f"d) {alts[3]}\n"
        body += f"e) {alts[4]}\n\n"
        body += f"> **Gabarito:** {gab}\n>\n"

        if dif in ("basico", "intermediario"):
            body += f"> **Resolução:** Alternativa ({gab}). {res_data}\n\n"
        else:
            res_txt, et1, et2 = res_data
            body += f"> **Resolução:** {res_txt}\n>\n"
            body += f"> - **Etapa 1:** {et1}\n>\n"
            body += f"> - **Etapa 2:** {et2}\n\n"

    body += """---

## Referências

- BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
- GARCIA, Othon M. **Comunicação em Prosa Moderna**. 27. ed. Rio de Janeiro: FGV, 2010.
- KURY, Adriano da Gama. **Lições de Análise Sintática**. 9. ed. Rio de Janeiro: Lexikon, 2013.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

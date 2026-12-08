# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 02
Tema: Período Composto por Subordinação: Orações Subordinadas Substantivas
Habilidades: EF08LP11, EF08LP12, EF08LP13
"""
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-02-periodo-composto-subordinacao-oracoes-substantivas/ebooks/ef08lp11-ef08lp12-oracoes-substantivas-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Período Composto por Subordinação: Orações Subordinadas Substantivas, Conjunções Integrantes (Que/Se) e Funções Sintáticas"
habilidades: "EF08LP11, EF08LP12, EF08LP13"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp11-ef08lp12-oracoes-substantivas.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CASTILHO, Ataliba Teixeira de. Nova Gramática do Português Brasileiro. São Paulo: Contexto, 2010; CEGALLA, Domingos Paschoal. Novíssima Gramática da Língua Portuguesa. 48. ed. São Paulo: Companhia Editora Nacional, 2008; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017."
---

# Banco de Exercícios: Orações Subordinadas Substantivas

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "O que caracteriza uma oração subordinada em relação à oração principal?",
        "Desempenhar uma função sintática como termo integrante da oração principal.",
        "Possuir sentido isolado completo sem qualquer ligação gramatical prévia.",
        "Apresentar apenas conectivos de valor temporal ou comparativo.",
        "Funcionar exclusivamente como sujeito composto de verbos impessoais.",
        "Manter total independência sintática em relação a qualquer outro termo.",
        "A oração subordinada caracteriza-se por exercer papel de termo sintático da oração principal."
    ),
    (
        2, "basico",
        "Quais palavras atuam tipicamente como conjunções integrantes no período composto?",
        "Mas e porém.",
        "Que e se.",
        "Logo e portanto.",
        "Porque e visto que.",
        "Quando e enquanto.",
        "As palavras 'que' e 'se' são as conjunções integrantes típicas que introduzem orações substantivas."
    ),
    (
        3, "basico",
        "Qual recurso prático ajuda a identificar se uma oração é subordinada substantiva?",
        "Substituir toda a oração subordinada pelo pronome demonstrativo 'isso'.",
        "Trocar o verbo da oração subordinada por um particípio passado regular.",
        "Eliminar a oração principal e verificar se o período continua com sentido.",
        "Inserir uma conjunção adversativa entre o verbo e o substantivo.",
        "Contar a quantidade exata de adjetivos presentes no parágrafo estudado.",
        "Se a oração puder ser substituída por 'isso' (ou 'disso', 'nisso'), confirma-se seu valor substantivo."
    ),
    (
        4, "basico",
        "Na frase 'O professor disse que a prova seria adiada', a oração destacada funciona como:",
        "Predicativo do sujeito da oração principal.",
        "Adjunto adverbial de tempo do verbo dizer.",
        "Objeto indireto regido pela preposição de.",
        "Objeto direto do verbo transitivo direto disse.",
        "Aposto explicativo separado por dois-pontos.",
        "Quem diz, diz algo; a oração 'que a prova seria adiada' funciona como objeto direto de 'disse'."
    ),
    (
        5, "basico",
        "Em 'É necessário que todos colaborem com a limpeza', a oração destacada desempenha função de:",
        "Objeto direto.",
        "Objeto indireto.",
        "Predicativo.",
        "Complemento nominal.",
        "Sujeito da oração principal.",
        "A oração 'que todos colaborem com a limpeza' é o sujeito do predicado nominal 'É necessário'."
    ),
    (
        6, "basico",
        "Qual oração subordinada substantiva completa o sentido de um nome por meio de preposição?",
        "Completiva nominal.",
        "Objetiva direta.",
        "Subjetiva.",
        "Apositiva.",
        "Predicativa.",
        "A completiva nominal integra o sentido de um substantivo, adjetivo ou advérbio, sempre com preposição."
    ),
    (
        7, "basico",
        "Em 'A verdade é que nós treinamos muito pouco', a oração subordinada atua como:",
        "Sujeito.",
        "Predicativo do sujeito.",
        "Objeto direto.",
        "Complemento nominal.",
        "Aposto.",
        "Ligada pelo verbo de ligação 'é', a oração 'que nós treinamos muito pouco' atua como predicativo."
    ),
    (
        8, "basico",
        "Qual oração subordinada substantiva vem frequentemente após dois-pontos explicando um termo?",
        "Subjetiva.",
        "Objetiva indireta.",
        "Apositiva.",
        "Predicativa.",
        "Completiva nominal.",
        "A oração subordinada substantiva apositiva funciona como aposto, comumente pontuada por dois-pontos."
    ),
    (
        9, "basico",
        "Na frase 'Eu não sei se eles virão ao ensaio musical', a conjunção integrante 'se' expressa:",
        "Certeza indiscutível do narrador.",
        "Dúvida ou incerteza em uma interrogação indireta.",
        "Condição indispensável para que o ensaio ocorra.",
        "Tempo cronológico em que o ensaio se iniciará.",
        "Conclusão lógica extraída de fatos passados.",
        "A conjunção 'se' introduz oração substantiva em contextos de dúvida, incerteza ou pergunta indireta."
    ),
    (
        10, "basico",
        "Em 'O jovem necessita de que todos o incentivem', a oração subordinada é classificada como:",
        "Subjetiva.",
        "Objetiva direta.",
        "Predicativa.",
        "Apositiva.",
        "Objetiva indireta.",
        "O verbo 'necessita' é transitivo indireto; a oração iniciada por 'de que' funciona como objeto indireto."
    ),
    (
        11, "basico",
        "Na oração 'Tenho certeza de que faremos um ótimo trabalho', a oração iniciada por 'de que' completa:",
        "O substantivo certeza, funcionando como completiva nominal.",
        "O verbo transitivo direto tenho, funcionando como objeto direto.",
        "O predicativo do sujeito, funcionando como oração subjetiva.",
        "O sujeito elíptico eu, funcionando como aposto especificativo.",
        "O advérbio ótimo, funcionando como adjunto adverbial de modo.",
        "'Certeza' é um substantivo abstrato que exige complemento preposicionado, gerando oração completiva nominal."
    ),
    (
        12, "basico",
        "Assinale a frase que contém uma oração subordinada substantiva subjetiva:",
        "O diretor pediu que todos chegassem no horário correto.",
        "Convém que você revise os apontamentos antes da prova.",
        "Nossa esperança é que os exames apresentem melhoras.",
        "Ela tem receio de que as notas não sejam divulgadas hoje.",
        "Desejo apenas isto: que você encontre sua verdadeira paz.",
        "O verbo impessoal 'convém' rege como sujeito a oração 'que você revise os apontamentos antes da prova'."
    ),
    (
        13, "basico",
        "Em 'Só desejo uma coisa: que você seja feliz no novo colégio', a oração destacada é:",
        "Subordinada substantiva objetiva direta.",
        "Subordinada substantiva completiva nominal.",
        "Subordinada substantiva apositiva.",
        "Subordinada substantiva predicativa.",
        "Subordinada substantiva subjetiva.",
        "A oração esclarece o termo antecedente 'uma coisa' após dois-pontos, atuando como oração apositiva."
    ),
    (
        14, "basico",
        "Identifique a oração subordinada substantiva objetiva direta entre as alternativas:",
        "Constatou-se que a água do poço estava própria para consumo.",
        "O orientador pedagógico avisou que o seminário começaria às oito.",
        "A certeza de que tudo daria certo tranquilizou os alunos.",
        "O maior problema era que ninguém havia trazido o mapa.",
        "Lembramos a todos de que a entrega dos livros encerra hoje.",
        "O verbo 'avisou' é transitivo direto; a oração 'que o seminário começaria' exerce papel de objeto direto."
    ),
    (
        15, "basico",
        "Na oração 'Ela estava convicta de que seria selecionada', o termo completado pela oração é:",
        "O verbo estava, que é intransitivo.",
        "O sujeito ela, que é pronome pessoal.",
        "O pronome que, que retoma a seleção.",
        "O predicado todo, sem ligação com termos.",
        "O adjetivo convicta, funcionando como completiva nominal.",
        "'Convicta' é um adjetivo que exige complemento com preposição, sendo completado por oração completiva nominal."
    ),
    (
        16, "basico",
        "Qual regra de pontuação se aplica entre a oração principal e a subordinada substantiva direta?",
        "Não se deve usar vírgula separando o verbo do seu objeto direto.",
        "É obrigatório usar vírgula sempre antes da conjunção integrante.",
        "Deve-se empregar ponto e vírgula se a oração tiver mais de três palavras.",
        "Usa-se travessão duplo para isolar a conjunção integrante do verbo.",
        "Recomenda-se o uso de dois-pontos após qualquer verbo transitivo direto.",
        "Não se separa por vírgula o verbo transitivo de seu complemento direto, nem a oração principal da subordinada."
    ),
    (
        17, "basico",
        "Em 'Meu sonho de infância sempre foi que a paz reinasse', a oração destacada é:",
        "Subordinada substantiva completiva nominal.",
        "Subordinada substantiva predicativa.",
        "Subordinada substantiva objetiva indireta.",
        "Subordinada substantiva subjetiva.",
        "Subordinada substantiva apositiva.",
        "Após o verbo de ligação 'foi', a oração subordinada atua como predicativo do sujeito 'meu sonho'."
    ),
    (
        18, "basico",
        "Assinale a alternativa em que a palavra 'que' atua como conjunção integrante:",
        "O livro que li na biblioteca é excelente para a pesquisa.",
        "Ela viu a mensagem que o colega enviou pelo aplicativo.",
        "O médico afirmou que o repouso aceleraria a cura do jovem.",
        "As árvores que plantamos no jardim cresceram rapidamente.",
        "Este é o caminho que leva ao laboratório de ciências.",
        "Em 'afirmou que...', o 'que' introduz oração substantiva ('afirmou isso'), sendo conjunção integrante."
    ),
    (
        19, "basico",
        "Na frase 'Perguntei ao monitor se haveria aula prática amanhã', a oração destacada é:",
        "Subordinada substantiva completiva nominal.",
        "Subordinada substantiva subjetiva impessoal.",
        "Subordinada substantiva apositiva pontuada.",
        "Subordinada substantiva objetiva direta.",
        "Subordinada substantiva predicativa formal.",
        "O verbo 'perguntei' tem objeto indireto ('ao monitor') e objeto direto oracional ('se haveria aula prática')."
    ),
    (
        20, "basico",
        "O que distingue a oração desenvolvida da oração reduzida no período composto subordinado?",
        "A desenvolvida usa conjunção integrante e verbo conjugado; a reduzida usa forma nominal.",
        "A desenvolvida tem sujeito oculto e a reduzida tem obrigatoriamente sujeito composto.",
        "A desenvolvida só aceita predicado verbal e a reduzida só aceita predicado nominal.",
        "A desenvolvida é sempre pontuada por vírgulas e a reduzida usa apenas ponto final.",
        "A desenvolvida não possui verbo e a reduzida apresenta dois verbos no modo subjuntivo.",
        "As orações desenvolvidas trazem conectivo e verbo flexionado; as reduzidas trazem formas nominais sem conectivo."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "Qual é a diferença funcional entre a oração objetiva indireta e a oração completiva nominal?",
        "A objetiva indireta completa um verbo transitivo e a completiva nominal completa um nome.",
        "A objetiva indireta vem sem preposição e a completiva nominal exige sempre dois-pontos.",
        "A objetiva indireta funciona como sujeito e a completiva nominal atua como predicativo do sujeito.",
        "A objetiva indireta usa a conjunção se e a completiva nominal só aceita a conjunção que.",
        "A objetiva indireta só ocorre no passado e a completiva nominal restringe-se ao tempo futuro.",
        "Ambas exigem preposição, mas a objetiva indireta completa verbos, enquanto a completiva nominal completa nomes."
    ),
    (
        22, "intermediario",
        "Em 'Parece que o tempo vai esfriar bastante esta noite', a oração destacada classifica-se como:",
        "Subordinada substantiva objetiva direta.",
        "Subordinada substantiva subjetiva.",
        "Subordinada substantiva predicativa.",
        "Subordinada substantiva completiva nominal.",
        "Subordinada substantiva apositiva.",
        "O verbo 'parece' não tem sujeito na oração principal; a oração 'que o tempo vai esfriar' exerce papel de sujeito."
    ),
    (
        23, "intermediario",
        "Na frase 'Sabe-se que a água limpa é fundamental para a saúde', a oração subordinada atua como:",
        "Objeto direto do verbo sabe.",
        "Complemento nominal do vocábulo limpa.",
        "Adjunto adverbial de causa da vida saudável.",
        "Sujeito paciente da oração principal em voz passiva sintética.",
        "Predicativo do sujeito do verbo pronominal.",
        "Com o verbo 'sabe' acompanhado da partícula apassivadora 'se', a oração subordinada atua como sujeito."
    ),
    (
        24, "intermediario",
        "Identifique a alternativa em que a oração subordinada substantiva se encontra na forma reduzida:",
        "É fundamental estudar com regularidade para obter bom aprendizado.",
        "O professor exigiu que todos entregassem o texto no prazo marcado.",
        "Tenho receio de que as chuvas destruam as mudas plantadas ontem.",
        "Nossa meta diária é que todos participem do debate de leitura.",
        "Ele informou aos colegas que o projeto fora premiado pelo colégio.",
        "A oração 'estudar com regularidade' não tem conjunção e traz o verbo no infinitivo, sendo oração reduzida."
    ),
    (
        25, "intermediario",
        "Assinale a frase em que o termo sublinhado exerce a função de oração completiva nominal:",
        "Todos desejavam que a comemoração terminasse bem mais tarde.",
        "Ele estava seguro de que suas respostas estavam fundamentadas.",
        "Aconselharam o atleta a que mantivesse o repouso completo hoje.",
        "O importante é que a amizade permaneça forte entre vocês dois.",
        "Convém que o grupo organize os slides da apresentação escolar.",
        "A oração 'de que suas respostas...' completa o sentido do adjetivo 'seguro', sendo completiva nominal."
    ),
    (
        26, "intermediario",
        "Em 'Gosto de que me tratem com respeito e sinceridade', a oração subordinada substantiva é:",
        "Objetiva indireta.",
        "Objetiva direta.",
        "Completiva nominal.",
        "Predicativa.",
        "Subjetiva.",
        "Quem gosta, gosta de algo; o verbo transitivo indireto 'gosto' rege a oração como seu objeto indireto."
    ),
    (
        27, "intermediario",
        "Na oração 'Urge que tomemos uma providência imediata', a oração subordinada classifica-se como:",
        "Objetiva direta.",
        "Subjetiva.",
        "Completiva nominal.",
        "Predicativa.",
        "Apositiva.",
        "O verbo 'urge' (unipessoal) não possui sujeito interno na oração principal; a oração seguinte é o seu sujeito."
    ),
    (
        28, "intermediario",
        "Qual frase apresenta erro de pontuação segundo as normas da gramática padrão?",
        "O monitor explicou que a quadra esportiva estaria fechada.",
        "É indispensável, que todos tragam o documento de identidade.",
        "A diretoria comunicou aos alunos que o festival fora antecipado.",
        "Temos a esperança de que a paz prevaleça entre os povos.",
        "Nossa proposta é esta: trabalhar unidos pelo bem da comunidade.",
        "É proibido separar a oração principal da subordinada substantiva subjetiva por vírgula ('É indispensável que...')."
    ),
    (
        29, "intermediario",
        "Em 'Duvido de que o resultado saia ainda nesta tarde', a preposição 'de' é obrigatória porque:",
        "O verbo duvidar é transitivo direto e exige complemento sem preposição.",
        "O substantivo dúvida exige complemento nominal acompanhado de preposição.",
        "O verbo duvidar é transitivo indireto e rege a preposição de antes do objeto.",
        "A oração subordinada exerce função de predicativo de um verbo de ligação.",
        "A conjunção integrante que exige o uso de preposição em qualquer situação.",
        "O verbo 'duvidar' é transitivo indireto na norma-padrão ('quem duvida, duvida de algo'), exigindo a preposição."
    ),
    (
        30, "intermediario",
        "Assinale a opção em que a oração subordinada atua como oração predicativa:",
        "A verdade era que ninguém sabia a resposta correta da pergunta.",
        "Constatamos que os relatórios foram arquivados com zelo pela equipe.",
        "A professora pediu aos alunos que mantivessem a sala limpa e arejada.",
        "Faz-se necessário que todos assinem a lista de presença do evento.",
        "Temos certeza de que os ensaios trarão excelentes resultados ao grupo.",
        "Na estrutura 'A verdade era que...', o verbo de ligação 'era' liga o sujeito à oração predicativa."
    ),
    (
        31, "intermediario",
        "Na frase 'A mãe fez um pedido: que os filhos voltassem antes do anoitecer', a oração é:",
        "Subordinada substantiva apositiva.",
        "Subordinada substantiva subjetiva.",
        "Subordinada substantiva objetiva direta.",
        "Subordinada substantiva completiva nominal.",
        "Subordinada substantiva predicativa.",
        "A oração atua como aposto explicativo do termo 'um pedido', pontuada por dois-pontos."
    ),
    (
        32, "intermediario",
        "Como se classifica a oração 'Ouvir atentamente as orientações' em 'É essencial ouvir atentamente'?",
        "Subordinada substantiva objetiva direta reduzida de infinitivo.",
        "Subordinada substantiva completiva nominal desenvolvida com que.",
        "Subordinada substantiva subjetiva reduzida de infinitivo.",
        "Subordinada substantiva predicativa reduzida de gerúndio.",
        "Subordinada substantiva apositiva desenvolvida com pronome relativo.",
        "A oração exerce a função de sujeito do predicado nominal 'É essencial' e está no infinitivo sem conectivo."
    ),
    (
        33, "intermediario",
        "Em 'Não permitirei que desrespeitem as regras do laboratório', a oração subordinada atua como:",
        "Objeto indireto do verbo permitir.",
        "Complemento nominal do termo regras.",
        "Predicativo do sujeito da oração principal.",
        "Sujeito oracional do verbo intransitivo.",
        "Objeto direto do verbo permitir.",
        "O verbo 'permitir' atua como transitivo direto; a oração 'que desrespeitem as regras' é o objeto direto."
    ),
    (
        34, "intermediario",
        "Na frase 'Estou certo de alcançar o sucesso nos estudos', a oração reduzida é classificada como:",
        "Subordinada substantiva completiva nominal.",
        "Subordinada substantiva objetiva direta.",
        "Subordinada substantiva subjetiva.",
        "Subordinada substantiva predicativa.",
        "Subordinada substantiva apositiva.",
        "A oração 'de alcançar o sucesso' completa o sentido do adjetivo 'certo', sendo completiva nominal reduzida."
    ),
    (
        35, "intermediario",
        "Identifique a frase em que o 'se' NÃO funciona como conjunção integrante:",
        "Não sei se o ônibus da excursão já passou pelo ponto.",
        "Perguntaram ao jovem se ele precisava de informações.",
        "Se você fizer a sua tarefa agora, iremos ao parque hoje.",
        "Ela quis saber se o museu histórico abriria no feriado.",
        "Verifique se todas as janelas do colégio foram trancadas.",
        "Na frase 'Se você fizer...', o 'se' é conjunção subordinada adverbial condicional, e não integrante."
    ),
    (
        36, "intermediario",
        "Em 'Importa que cumpramos nossos deveres de cidadão', a oração subordinada é classificada como:",
        "Subordinada substantiva subjetiva.",
        "Subordinada substantiva objetiva direta.",
        "Subordinada substantiva completiva nominal.",
        "Subordinada substantiva predicativa.",
        "Subordinada substantiva apositiva.",
        "O verbo unipessoal 'importa' exige a oração 'que cumpramos nossos deveres' na função de sujeito gramatical."
    ),
    (
        37, "intermediario",
        "Na frase 'O medo de que a ponte desabasse paralisou os motoristas', a oração subordinada é:",
        "Objetiva direta.",
        "Objetiva indireta.",
        "Completiva nominal.",
        "Subjetiva.",
        "Predicativa.",
        "A oração 'de que a ponte desabasse' completa o substantivo abstrato 'medo', funcionando como completiva nominal."
    ),
    (
        38, "intermediario",
        "Diferencie o conectivo 'que' em 'Desejo que venha' e 'O casaco que comprei é quente':",
        "No primeiro é conjunção integrante; no segundo é pronome relativo.",
        "No primeiro é pronome relativo; no segundo é conjunção coordenativa.",
        "Em ambos os casos o vocábulo é pronome demonstrativo invariável.",
        "No primeiro é conjunção explicativa; no segundo é conjunção condicional.",
        "Em ambos os casos a palavra atua como conjunção integrante adverbial.",
        "Em 'Desejo que venha' introduz substantiva (conjunção integrante); em 'casaco que comprei' retoma nome (pronome relativo)."
    ),
    (
        39, "intermediario",
        "Em 'O treinador insistiu em que os atletas mantivessem a calma', o verbo insistir rege:",
        "Uma oração subordinada substantiva objetiva indireta.",
        "Uma oração subordinada substantiva objetiva direta.",
        "Uma oração subordinada substantiva completiva nominal.",
        "Uma oração subordinada substantiva predicativa.",
        "Uma oração subordinada substantiva apositiva.",
        "O verbo 'insistir' é transitivo indireto regido pela preposição 'em', tornando a oração um objeto indireto."
    ),
    (
        40, "intermediario",
        "Ao transpor a reduzida 'Convém prestar atenção' para a forma desenvolvida, obtém-se:",
        "Convém para que preste atenção às falas.",
        "Convém quando prestarmos atenção aos avisos.",
        "Convém que prestemos atenção às aulas.",
        "Convém porque prestamos atenção nas tarefas.",
        "Convém se prestássemos atenção no horário.",
        "A forma desenvolvida correspondente introduz a conjunção integrante 'que' e conjuga o verbo: 'Convém que prestemos...'."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise a estrutura de 'Aconselhou-se aos jovens que guardassem os materiais escolares com cuidado'.",
        "A oração introduzida por 'que' atua como sujeito passivo do verbo principal acompanhado da partícula 'se'.",
        "A oração introduzida por 'que' atua como objeto direto tradicional de um verbo sem sujeito na oração.",
        "A oração introduzida por 'que' é completiva nominal do termo preposicionado aos jovens na oração.",
        "A oração introduzida por 'que' exerce a função sintática de predicativo do sujeito composto do período.",
        "A oração introduzida por 'que' funciona como adjunto adverbial de modo indicando o zelo com os cadernos.",
        "A oração subordinada substantiva atua como sujeito da passiva sintética.\n- **Etapa 1:** O verbo 'aconselhou-se' vem acompanhado do pronome apassivador 'se' e do objeto indireto 'aos jovens'.\n- **Etapa 2:** A oração 'que guardassem os materiais' funciona como sujeito gramatical de 'aconselhou-se' (oração subjetiva)."
    ),
    (
        42, "dificil",
        "Em 'Ninguém duvidava de ser ele o autor da pintura premiada', a oração reduzida classifica-se como:",
        "Subordinada substantiva objetiva indireta reduzida de infinitivo.",
        "Subordinada substantiva completiva nominal reduzida de gerúndio.",
        "Subordinada substantiva subjetiva desenvolvida com sujeito posposto.",
        "Subordinada substantiva predicativa reduzida de particípio passado.",
        "Subordinada substantiva apositiva reduzida com elipse de conectivo.",
        "A oração reduzida completa o verbo transitivo indireto.\n- **Etapa 1:** O verbo principal 'duvidava' é transitivo indireto e rege a preposição 'de' ('duvidar de algo').\n- **Etapa 2:** A oração 'de ser ele o autor' atua como complemento verbal preposicionado no infinitivo (objetiva indireta)."
    ),
    (
        43, "dificil",
        "Avalie a omissão da preposição em 'Tenho certeza que venceremos' em relação à norma culta escrita:",
        "A norma culta recomenda o uso da preposição 'de' por regência do substantivo certeza (certeza de que).",
        "A omissão da preposição é obrigatória na escrita culta para evitar cacofonia antes da conjunção que.",
        "A presença da preposição transformaria a oração em subordinada adverbial causal incoerente no período.",
        "A omissão da preposição altera a classificação da oração para subordinada substantiva objetiva direta.",
        "A norma-padrão proíbe o uso de conjunções integrantes após substantivos que expressam sentimentos humanos.",
        "Trata-se de uma questão clássica de regência nominal.\n- **Etapa 1:** O substantivo 'certeza' é um nome que rege compulsoriamente a preposição 'de' ('ter certeza de algo').\n- **Etapa 2:** Embora comum na oralidade, na norma-padrão formal prescreve-se 'Tenho certeza de que venceremos'."
    ),
    (
        44, "dificil",
        "No período 'O receio era de que as chuvas atrasassem a colheita', a oração iniciada por 'de que' exerce papel de:",
        "Predicativo do sujeito em período articulado por verbo de ligação.",
        "Objeto indireto do verbo de ligação era conjugado no pretérito imperfeito.",
        "Complemento nominal do sujeito o receio posicionado antes do verbo de ligação.",
        "Sujeito da oração principal com inversão estilística típica de textos literários.",
        "Aposto especificativo do termo colheita introduzido por preposição facultativa.",
        "A oração funciona como predicativo do sujeito.\n- **Etapa 1:** A oração principal apresenta o sujeito 'O receio' seguido do verbo de ligação 'era'.\n- **Etapa 2:** A oração 'de que as chuvas atrasassem a colheita' caracteriza o sujeito por meio do verbo de ligação (predicativa)."
    ),
    (
        45, "dificil",
        "Distinga com precisão sintática a oração completiva nominal da oração subordinada adjetiva:",
        "A completiva nominal integra o sentido de um nome incompleto; a adjetiva qualifica um substantivo pleno.",
        "A completiva nominal é sempre reduzida de gerúndio; a adjetiva é sempre iniciada por conjunção integrante.",
        "A completiva nominal não aceita preposição; a adjetiva exige duas preposições antes do pronome relativo.",
        "A completiva nominal atua como sujeito da frase; a adjetiva funciona sempre como complemento verbal direto.",
        "A completiva nominal só se liga a verbos no infinitivo; a adjetiva restringe-se a modificar pronomes oblíquos.",
        "A distinção assenta-se na relação semântico-sintática com o antecedente.\n- **Etapa 1:** A completiva nominal completa substantivo, adjetivo ou advérbio que exige complemento ('certeza de que...').\n- **Etapa 2:** A adjetiva é introduzida por pronome relativo e restringe ou explica um substantivo antecedente já completo."
    ),
    (
        46, "dificil",
        "Em 'Urge que as medidas sanitárias sejam implementadas', identifique o sujeito da oração principal:",
        "A oração subordinada inteira 'que as medidas sanitárias sejam implementadas'.",
        "O pronome impessoal implícito antes da forma verbal defectiva urge.",
        "O substantivo medidas sanitárias que concorda com o particípio implementadas.",
        "Um sujeito indeterminado indicado pela terceira pessoa do singular do verbo.",
        "Inexistente, pois o verbo urgir é estritamente impessoal na língua portuguesa.",
        "Trata-se de verbo unipessoal com oração subjetiva.\n- **Etapa 1:** O verbo 'urgir' (ter urgência) é conjugado na terceira pessoa do singular e não tem sujeito simples na oração principal.\n- **Etapa 2:** Toda a oração seguinte ('que as medidas... sejam implementadas') atua como seu sujeito sintático."
    ),
    (
        47, "dificil",
        "Analise a função de 'se' em 'Ela perguntou se os livros chegariam a tempo para a Feira Literária':",
        "Conjunção subordinada integrante introduzindo oração subordinada substantiva objetiva direta.",
        "Conjunção subordinada adverbial condicional indicando hipótese indispensável para a feira.",
        "Pronome apassivador que converte o verbo perguntar para a voz passiva sintética formal.",
        "Partícula de realce que poderia ser suprimida sem qualquer impacto sintático no período.",
        "Pronome reflexivo que indica ação praticada e recebida pela própria personagem narradora.",
        "O conectivo 'se' atua como conjunção integrante em interrogação indireta.\n- **Etapa 1:** O verbo 'perguntou' é transitivo direto e introduz uma pergunta indireta com valor de incerteza.\n- **Etapa 2:** O conectivo 'se' opera como conjunção integrante, introduzindo oração substantiva objetiva direta."
    ),
    (
        48, "dificil",
        "Assinale o período em que a oração subordinada substantiva subjetiva se encontra anteposta à oração principal:",
        "Que você tenha sucesso nos exames finais é o meu maior desejo.",
        "Meu maior desejo sempre foi que você tivesse pleno sucesso nos exames.",
        "É fundamental que você mantenha o foco e a serenidade nos exames finais.",
        "Todos desejamos sinceramente que você tenha sucesso em seus exames escolares.",
        "Temos a convicção profunda de que você terá pleno sucesso nas provas finais.",
        "Há uma inversão sintática no período.\n- **Etapa 1:** A oração subordinada 'Que você tenha sucesso nos exames finais' inicia o período.\n- **Etapa 2:** Essa oração funciona como sujeito do predicado nominal 'é o meu maior desejo' (oração subjetiva anteposta)."
    ),
    (
        49, "dificil",
        "Em 'Sou favorável a que se construam ciclovias nas avenidas', a oração iniciada por 'a que' é:",
        "Subordinada substantiva completiva nominal completando o adjetivo favorável.",
        "Subordinada substantiva objetiva indireta completando a forma verbal sou.",
        "Subordinada subordinada predicativa regida por preposição de valor final.",
        "Subordinada substantiva subjetiva atuando como sujeito do verbo de ligação.",
        "Subordinada adverbial proporcional indicando o avanço das obras viárias.",
        "A oração subordinada completa um termo adjetivo.\n- **Etapa 1:** Na oração principal 'Sou favorável', 'favorável' é predicativo do sujeito com natureza adjetiva transitiva.\n- **Etapa 2:** A oração 'a que se construam ciclovias' complementa 'favorável' com preposição 'a', sendo completiva nominal."
    ),
    (
        50, "dificil",
        "Avalie a correção gramatical de 'Chegou à conclusão que o projeto era viável' segundo o padrão culto:",
        "Inadequada, pois a regência do nome conclusão exige a preposição 'de' antes da conjunção integrante.",
        "Perfeita, pois substantivos cognatos de verbos transitivos diretos dispensam preposição antes do que.",
        "Inadequada, porque o verbo chegar proíbe o uso da crase diante do substantivo feminino conclusão.",
        "Perfeita, visto que a conjunção integrante 'que' atrai o verbo era sem necessidade de nexos prepositivos.",
        "Inadequada, uma vez que a oração subordinada deveria obrigatoriamente estar na forma reduzida de particípio.",
        "O substantivo exige complemento nominal preposicionado.\n- **Etapa 1:** A locução 'chegar à conclusão' coloca o substantivo 'conclusão' como regente de complemento.\n- **Etapa 2:** Quem chega à conclusão, chega à conclusão 'de algo'; logo, a norma culta prescreve 'conclusão de que'."
    ),
    (
        51, "dificil",
        "Na oração 'Disseram-me que o prazo da pesquisa foi prorrogado', os termos 'me' e a oração com 'que' são:",
        "Objeto indireto e oração subordinada substantiva objetiva direta, respectivamente.",
        "Objeto direto e oração subordinada substantiva subjetiva na voz passiva, respectivamente.",
        "Adjunto adnominal e oração subordinada substantiva completiva nominal, respectivamente.",
        "Sujeito paciente e oração subordinada substantiva predicativa invertida, respectivamente.",
        "Complemento nominal e oração subordinada coordenada sindética explicativa, respectivamente.",
        "O verbo 'dizer' é transitivo direto e indireto no contexto.\n- **Etapa 1:** O pronome 'me' recebe a ação como destinatário (objeto indireto: 'disseram a mim').\n- **Etapa 2:** A oração 'que o prazo da pesquisa foi prorrogado' é o que foi dito (objeto direto oracional)."
    ),
    (
        52, "dificil",
        "Qual reescrita no padrão culto preserva o sentido de 'Nosso lema é trabalhar pelo bem de todos' na forma desenvolvida?",
        "Nosso lema é que trabalhemos pelo bem de todos.",
        "Nosso lema é porque trabalhamos pelo bem de todos.",
        "Nosso lema é se trabalharmos pelo bem de todos.",
        "Nosso lema é visto que trabalhamos pelo bem de todos.",
        "Nosso lema é embora trabalhemos pelo bem de todos.",
        "A transformação converte a oração reduzida em desenvolvida mantendo a função predicativa.\n- **Etapa 1:** A oração original 'trabalhar pelo bem de todos' é substantiva predicativa reduzida de infinitivo.\n- **Etapa 2:** A forma desenvolvida insere a conjunção integrante 'que' e conjuga o verbo no presente do subjuntivo: 'que trabalhemos'."
    ),
    (
        53, "dificil",
        "No fragmento 'Consta nos autos do processo que o acusado agiu em legítima defesa', a oração destacada é:",
        "Subordinada substantiva subjetiva funcionando como sujeito de consta.",
        "Subordinada substantiva objetiva direta completando o verbo transitivo direto consta.",
        "Subordinada substantiva completiva nominal integrando o sentido do termo autos.",
        "Subordinada substantiva predicativa qualificando o sujeito oculto do tribunal.",
        "Subordinada substantiva apositiva explicando o conteúdo material dos documentos.",
        "O verbo 'constar' funciona como intransitivo com adjunto adverbial de lugar.\n- **Etapa 1:** 'Nos autos do processo' é adjunto adverbial de lugar que localiza a informação registrada.\n- **Etapa 2:** O que consta? A oração 'que o acusado agiu em legítima defesa' funciona como sujeito gramatical de 'consta'."
    ),
    (
        54, "dificil",
        "Em 'A diretora opôs-se a que os alunos saíssem sem autorização escrita', a oração em destaque é:",
        "Subordinada substantiva objetiva indireta.",
        "Subordinada substantiva completiva nominal.",
        "Subordinada substantiva subjetiva.",
        "Subordinada substantiva predicativa.",
        "Subordinada substantiva apositiva.",
        "O verbo pronominal exige preposição 'a'.\n- **Etapa 1:** O verbo 'opor-se' é transitivo indireto regido pela preposição 'a' ('opor-se a algo').\n- **Etapa 2:** A oração 'a que os alunos saíssem...' desempenha a função de objeto indireto do verbo pronominal."
    ),
    (
        55, "dificil",
        "Identifique a oração substantiva apositiva que esclarece um pronome demonstrativo na oração principal:",
        "Ele só almejava isto: que a família vivesse em segurança e paz.",
        "Ele almejava que a família vivesse em plena segurança e paz no campo.",
        "O almejado por ele era que a família vivesse com dignidade e paz.",
        "Sentia a certeza de que a família viveria em total segurança no interior.",
        "Convinha a ele que a família vivesse em uma cidade segura e tranquila.",
        "A oração explicita o demonstrativo neutro 'isto'.\n- **Etapa 1:** Na oração principal 'Ele só almejava isto', o pronome 'isto' anuncia um esclarecimento posterior.\n- **Etapa 2:** A oração 'que a família vivesse em segurança e paz' funciona como aposto do pronome 'isto' após dois-pontos."
    ),
    (
        56, "dificil",
        "Em relação à pontuação, assinale a única frase estruturada de acordo com o padrão gramatical:",
        "O cientista garantiu que os dados laboratoriais foram rigorosamente verificados.",
        "O cientista garantiu, que os dados laboratoriais foram rigorosamente verificados.",
        "O cientista garantiu que, os dados laboratoriais foram rigorosamente verificados.",
        "O cientista, garantiu que os dados laboratoriais foram rigorosamente verificados.",
        "O cientista garantiu que os dados laboratoriais, foram rigorosamente verificados.",
        "A pontuação veda vírgula entre termos diretamente ligados.\n- **Etapa 1:** Não se deve separar o sujeito 'o cientista' do verbo 'garantiu'.\n- **Etapa 2:** Não se deve separar o verbo 'garantiu' de sua oração subordinada objetiva direta por vírgula."
    ),
    (
        57, "dificil",
        "No trecho 'Importava aos pesquisadores descobrir a cura da enfermidade', a oração reduzida é:",
        "Subordinada substantiva subjetiva reduzida de infinitivo.",
        "Subordinada substantiva objetiva direta reduzida de gerúndio.",
        "Subordinada substantiva completiva nominal reduzida de particípio.",
        "Subordinada substantiva predicativa reduzida de infinitivo flexionado.",
        "Subordinada substantiva apositiva reduzida sem pontuação expressiva.",
        "O verbo 'importar' é unipessoal e tem a oração como sujeito.\n- **Etapa 1:** 'Aos pesquisadores' atua como objeto indireto na oração principal.\n- **Etapa 2:** A oração no infinitivo 'descobrir a cura da enfermidade' é o sujeito gramatical de 'importava' (oração subjetiva)."
    ),
    (
        58, "dificil",
        "Analise os períodos: I. 'Vi que o dia clareava'; II. 'O dia que clareava estava frio'. Os termos 'que' são:",
        "Conjunção integrante em I e pronome relativo em II.",
        "Pronome relativo em I e conjunção integrante em II.",
        "Conjunção explicativa em I e pronome demonstrativo em II.",
        "Conjunção integrante em I e conjunção explicativa em II.",
        "Pronome relativo em ambos os períodos analisados pelo estudante.",
        "A análise morfossintática diferencia conectivo e pronome.\n- **Etapa 1:** Em I, 'que' introduz o objeto direto de 'vi' ('Vi isso'), atuando como conjunção integrante.\n- **Etapa 2:** Em II, 'que' retoma o substantivo antecedente 'o dia' ('O qual clareava'), atuando como pronome relativo."
    ),
    (
        59, "dificil",
        "Em 'Tive a impressão de ter ouvido passos no corredor escuro', a oração subordinada é:",
        "Subordinada substantiva completiva nominal reduzida de infinitivo.",
        "Subordinada substantiva objetiva indireta reduzida de infinitivo.",
        "Subordinada substantiva subjetiva reduzida de infinitivo pessoal.",
        "Subordinada substantiva predicativa reduzida de particípio verbal.",
        "Subordinada adverbial temporal reduzida de infinitivo impessoal.",
        "A oração reduzida completa um substantivo abstrato.\n- **Etapa 1:** O termo 'impressão' é um substantivo abstrato que necessita de complemento com preposição 'de'.\n- **Etapa 2:** A oração no infinitivo 'de ter ouvido passos' completa o substantivo 'impressão', sendo completiva nominal reduzida."
    ),
    (
        60, "dificil",
        "Assinale a afirmativa gramatical correta a respeito do período composto por subordinação substantiva:",
        "As orações subordinadas substantivas exercem funções próprias de nomes como sujeito, objeto, complemento, predicativo e aposto.",
        "As orações subordinadas substantivas são sempre separadas da oração principal por vírgula obrigatória antes da conjunção que.",
        "A conjunção subordinada integrante se só pode ser empregada em orações que expressam condição temporal futura.",
        "A oração completiva nominal pode completar diretamente verbos transitivos diretos sem exigência de preposição.",
        "As orações substantivas reduzidas caracterizam-se por apresentarem verbos flexionados no modo subjuntivo sem conjunção.",
        "A definição sintetiza o papel sintático das substantivas.\n- **Etapa 1:** Substantivos na oração simples exercem papéis de sujeito, complementos verbais, complemento nominal, predicativo e aposto.\n- **Etapa 2:** As orações subordinadas substantivas reproduzem exatamente essas mesmas funções sintáticas no período composto."
    ),
]

target_keys = ["a", "b", "c", "d", "e"] * 12

formatted_questions = []
for i, data in enumerate(questions_data):
    num, dif, stem, opt_correct, opt_w1, opt_w2, opt_w3, opt_w4, res = data
    target_key = target_keys[i]
    
    if num == 1:
        formatted_questions.append("## Nível Básico\n")
    elif num == 21:
        formatted_questions.append("## Nível Intermediário\n")
    elif num == 41:
        formatted_questions.append("## Nível Difícil\n")
        
    options = {}
    wrongs = [opt_w1, opt_w2, opt_w3, opt_w4]
    
    keys = ["a", "b", "c", "d", "e"]
    w_idx = 0
    for k in keys:
        if k == target_key:
            options[k] = opt_correct
        else:
            options[k] = wrongs[w_idx]
            w_idx += 1
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP11, EF08LP12, EF08LP13 | dificuldade: {dif} | objeto: Período Composto por Subordinação: Orações Substantivas -->\n"
    q_str += f"**Questão {num:02d}** ({dif.capitalize()}): {stem}\n\n"
    for k in ["a", "b", "c", "d", "e"]:
        q_str += f"{k}) {options[k]}\n"
    q_str += f"\n> **Gabarito:** {target_key.upper()}\n"
    q_str += f">\n> **Resolução:** {res}\n\n---\n"
    formatted_questions.append(q_str)

full_content = header + "\n".join(formatted_questions) + """
## Referências Bibliográficas

1. BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Brasília: MEC, 2018.
3. CASTILHO, Ataliba Teixeira de. *Nova Gramática do Português Brasileiro*. São Paulo: Contexto, 2010.
4. CEGALLA, Domingos Paschoal. *Novíssima Gramática da Língua Portuguesa*. 48. ed. São Paulo: Companhia Editora Nacional, 2008.
5. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 02!")

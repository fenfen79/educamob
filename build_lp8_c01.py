# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 01
Tema: Período Composto por Coordenação: Orações Coordenadas Assindéticas e Sindéticas
Habilidades: EF08LP11, EF08LP13
"""
import difflib
import re
import subprocess
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-01-periodo-composto-coordenacao-oracoes-coordenadas/ebooks/ef08lp11-ef08lp13-oracoes-coordenadas-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Período Composto por Coordenação: Orações Coordenadas Assindéticas e Sindéticas, Valores Semânticos das Conjunções e Pontuação"
habilidades: "EF08LP11, EF08LP13"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp11-ef08lp13-oracoes-coordenadas.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CASTILHO, Ataliba Teixeira de. Nova Gramática do Português Brasileiro. São Paulo: Contexto, 2010; CEGALLA, Domingos Paschoal. Novíssima Gramática da Língua Portuguesa. 48. ed. São Paulo: Companhia Editora Nacional, 2008; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017."
---

# Banco de Exercícios: O Período Composto por Coordenação

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é o critério gramatical que define um período como composto?",
        "Apresentar duas ou mais orações com seus respectivos verbos.",
        "Conter apenas um verbo com sentido completo e isolado.",
        "Possuir pontuação expressiva como exclamação ou reticências.",
        "Apresentar substantivos próprios acompanhados de adjetivos.",
        "Conter termos acessórios sem ligação com formas verbais.",
        "O período composto se caracteriza pela presença de duas ou mais orações articuladas entre si."
    ),
    (
        2, "basico",
        "Como se caracterizam sintaticamente as orações coordenadas em um período?",
        "Dependem mutuamente para completar o sentido de sujeito e verbo.",
        "Possuem independência sintática e sentido compreensível entre si.",
        "Exigem sempre um pronome relativo para introduzir a mensagem.",
        "Funcionam exclusivamente como complementos verbais diretos.",
        "Apresentam sempre verbos conjugados no pretérito imperfeito.",
        "As orações coordenadas possuem estrutura sintática independente, não funcionando como termo da outra."
    ),
    (
        3, "basico",
        "Quando uma oração coordenada é classificada como assindética?",
        "Se ela vier introduzida por duas conjunções coordenativas.",
        "Caso ela exerça a função de sujeito da oração principal.",
        "Quando não vem introduzida por nenhuma conjunção conectiva.",
        "Se ela apresentar termos invertidos no início do período.",
        "Caso contenha apenas verbos de ligação sem predicativo.",
        "A oração assindética liga-se a outra sem conjunção, usando pontuação como vírgula ou ponto e vírgula."
    ),
    (
        4, "basico",
        "Assinale a alternativa que apresenta uma conjunção aditiva típica.",
        "Contudo.",
        "Portanto.",
        "Todavia.",
        "E.",
        "Porquanto.",
        "A conjunção 'e' é o principal conectivo coordenativo aditivo, somando pensamentos ou ações."
    ),
    (
        5, "basico",
        "Qual conjunção coordenativa introduz uma ideia de contraste ou oposição?",
        "Logo.",
        "Pois.",
        "Nem.",
        "Ora.",
        "Mas.",
        "A conjunção 'mas' é classificada como adversativa por expressar oposição ou quebra de expectativa."
    ),
    (
        6, "basico",
        "Em 'Estude agora ou perderá o prazo da prova', o conectivo destacado indica:",
        "Alternância.",
        "Adição.",
        "Conclusão.",
        "Explicação.",
        "Causa.",
        "O conectivo 'ou' introduz uma alternativa ou exclusão entre duas possibilidades de ação."
    ),
    (
        7, "basico",
        "Qual valor semântico é estabelecido pela conjunção em 'Choveu muito, logo a terra molhou'?",
        "Contraste.",
        "Conclusão.",
        "Alternância.",
        "Adição.",
        "Exclusão.",
        "A conjunção 'logo' expressa uma dedução lógica ou conclusão decorrente do fato anterior."
    ),
    (
        8, "basico",
        "No trecho 'Entre em casa, porque o vento está frio', a oração destacada é:",
        "Coordenada sindética explicativa.",
        "Coordenada sindética conclusiva.",
        "Coordenada sindética adversativa.",
        "Coordenada sindética alternativa.",
        "Coordenada assindética aditiva.",
        "A oração introduzida por 'porque' justifica o pedido anterior, classificando-se como explicativa."
    ),
    (
        9, "basico",
        "Na frase 'O sino tocou, a aula acabou, os alunos saíram', temos um período formado por:",
        "Três orações coordenadas sindéticas aditivas.",
        "Três orações subordinadas substantivas diretas.",
        "Três orações coordenadas assindéticas sucessivas.",
        "Uma oração principal e duas orações adjetivas restritivas.",
        "Três orações subordinadas adjetivas explicativas.",
        "Todas as orações estão justapostas por vírgula sem conectivos, sendo coordenadas assindéticas."
    ),
    (
        10, "basico",
        "Qual pontuação é recomendada antes de conjunções adversativas como 'mas' e 'porém'?",
        "Dois-pontos.",
        "Ponto final.",
        "Ponto de interrogação.",
        "Travessão simples.",
        "Vírgula.",
        "A norma-padrão recomenda o emprego da vírgula antes de conjunções adversativas no período composto."
    ),
    (
        11, "basico",
        "Em 'Ele não comeu a salada nem bebeu o suco', a palavra 'nem' expressa:",
        "Soma de duas informações com sentido negativo.",
        "Conclusão lógica de um raciocínio anterior.",
        "Explicação de um fato ocorrido no passado.",
        "Escolha obrigatória entre duas alternativas.",
        "Oposição entre dois fatos contraditórios.",
        "A conjunção 'nem' equivale a 'e não', operando a adição de duas orações com sentido negativo."
    ),
    (
        12, "basico",
        "Identifique a frase que contém uma oração coordenada sindética conclusiva.",
        "O atleta treinou com afinco, mas perdeu a corrida.",
        "O jovem estudou bastante; foi, portanto, aprovado.",
        "Venha depressa, porque precisamos da sua ajuda.",
        "Ou você viaja de ônibus, ou você vai de trem.",
        "Ela cantou na festa e dançou com os colegas.",
        "O conectivo 'portanto' expressa o resultado lógico e conclusivo do estudo dedicado."
    ),
    (
        13, "basico",
        "Na oração 'Ora chove no litoral, ora faz calor intenso', as conjunções expressam:",
        "Conclusão direta.",
        "Oposição firme.",
        "Alternância.",
        "Justificativa clara.",
        "Adição contínua.",
        "A repetição 'ora... ora' indica alternância regular de estados ou ações no período."
    ),
    (
        14, "basico",
        "Qual frase apresenta uma oração coordenada sindética adversativa?",
        "O dia amanheceu limpo e os pássaros cantaram.",
        "Saia da tempestade, pois pode cair um raio.",
        "O carro era novo, todavia apresentou defeito.",
        "Eles leram o texto, logo entenderam o tema.",
        "Quer faça frio, quer faça sol, iremos ao jogo.",
        "A conjunção 'todavia' introduz um contraste evidente em relação à qualidade do carro novo."
    ),
    (
        15, "basico",
        "Em 'Não deixe lixo na praça, pois a cidade é de todos', a conjunção 'pois' atua como:",
        "Conectivo explicativo que justifica o pedido.",
        "Conectivo adversativo que opõe duas realidades.",
        "Conectivo aditivo que lista novas tarefas.",
        "Conectivo conclusivo que deduz um resultado.",
        "Conectivo alternativo que oferece duas opções.",
        "A conjunção 'pois' anteposta ao verbo justifica a recomendação feita na oração anterior."
    ),
    (
        16, "basico",
        "Quantas orações existem em 'Ele acordou cedo, tomou café e partiu para a escola'?",
        "Três orações ligadas por coordenação.",
        "Apenas uma oração com sujeito composto.",
        "Duas orações subordinadas objetivas.",
        "Quatro orações reduzidas de particípio.",
        "Duas orações coordenadas sem sujeito.",
        "Há três formas verbais (acordou, tomou, partiu), constituindo um período de três orações coordenadas."
    ),
    (
        17, "basico",
        "Em 'Trabalhou com afinco, por conseguinte alcançou a meta', o conectivo expressa ideia de:",
        "Oposição de conceitos.",
        "Conclusão de fato.",
        "Alternância de tarefas.",
        "Justificativa de ação.",
        "Soma de ocorrências.",
        "A locução conjuntiva 'por conseguinte' indica a consequência lógica ou conclusão do esforço realizado."
    ),
    (
        18, "basico",
        "Qual conectivo completa a ideia aditiva em 'Ela não só canta com beleza, ___ dança muito bem'?",
        "mas também.",
        "porém.",
        "portanto.",
        "todavia.",
        "conquanto.",
        "A locução correlativa 'não só... mas também' é típica da coordenação aditiva enfática."
    ),
    (
        19, "basico",
        "Qual termo coordenativo indica explicação ao justificar uma recomendação anterior?",
        "Todavia.",
        "Contudo.",
        "Logo.",
        "Que.",
        "Nem.",
        "A conjunção 'que' equivale a 'porque' quando introduz uma justificativa após uma ordem ou conselho."
    ),
    (
        20, "basico",
        "Na frase 'Vim, vi, venci', as orações são classificadas morfossintaticamente como:",
        "Subordinadas substantivas subjetivas.",
        "Coordenadas sindéticas aditivas.",
        "Coordenadas sindéticas adversativas.",
        "Coordenadas sindéticas explicativas.",
        "Coordenadas assindéticas.",
        "As orações estão justapostas sem conectivos entre si, constituindo orações coordenadas assindéticas."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "Em 'Pediu socorro repetidas vezes, e ninguém apareceu', o conectivo 'e' assume valor semântico de:",
        "Adversidade por indicar quebra de expectativa.",
        "Adição pura de eventos harmônicos no tempo.",
        "Alternância entre duas condutas possíveis.",
        "Conclusão esperada para o pedido de ajuda.",
        "Explicação fática sobre o motivo do clamor.",
        "O conectivo 'e' introduz uma surpresa ou quebra de expectativa, equivalendo a 'mas' ou 'porém'."
    ),
    (
        22, "intermediario",
        "Quando é obrigatório ou fortemente recomendado usar vírgula antes da conjunção aditiva 'e'?",
        "Quando as orações coordenadas possuem sujeitos diferentes.",
        "Apenas quando o verbo da oração for intransitivo pleno.",
        "Somente quando a segunda oração for formada por um adjetivo.",
        "Quando o predicado for nominal e o verbo for de ligação.",
        "Apenas se a oração antecedente for interrogativa direta.",
        "A vírgula antes do 'e' é recomendada quando as orações coordenadas têm sujeitos gramaticais distintos."
    ),
    (
        23, "intermediario",
        "Qual é a função da conjunção 'pois' quando posicionada entre vírgulas e após o verbo da oração?",
        "Assumir valor explicativo justificando o fato.",
        "Assumir valor conclusivo equivalente a 'portanto'.",
        "Indicar valor alternativo oferecendo opção clara.",
        "Expressar valor aditivo somando novos elementos.",
        "Marcar valor comparativo entre duas realidades.",
        "O 'pois' posposto ao verbo tem valor conclusivo, operando como sinônimo de 'portanto' ou 'por isso'."
    ),
    (
        24, "intermediario",
        "Em qual frase a conjunção 'e' conecta orações que expressam ideias de adição estrita?",
        "O tempo estava chuvoso e a partida de futebol foi mantida.",
        "Correu durante a maratona e não alcançou o índice da prova.",
        "O vento abriu as portas e a chuva molhou o tapete da sala.",
        "Ele treinou durante anos e não conseguiu vencer o torneio.",
        "Ela pediu calma aos amigos e todos continuaram agitados.",
        "Em 'O vento abriu... e a chuva molhou', há a soma natural de dois acontecimentos sem quebra de expectativa."
    ),
    (
        25, "intermediario",
        "Assinale a alternativa em que a conjunção adversativa foi empregada de forma adequada ao sentido.",
        "O jovem comeu bastante fruta, todavia sentia muita fome.",
        "O atleta machucou o joelho, contudo continuou correndo bem.",
        "O sol brilhava no céu azul, portanto o dia estava escuro.",
        "Ela estudou as regras da prova, logo errou todas as respostas.",
        "Eles saíram muito cedo de casa, porém chegaram na hora marcada.",
        "A conjunção 'contudo' marca a adversidade: apesar da dor no joelho, o atleta continuou na corrida."
    ),
    (
        26, "intermediario",
        "Diferencie a oração explicativa da oração conclusiva observando a relação lógica estabelecida:",
        "A explicativa justifica uma ordem e a conclusiva deduz um fato.",
        "A explicativa indica alternância e a conclusiva nega um evento.",
        "A explicativa soma fatos e a conclusiva quebra a expectativa.",
        "A explicativa compara dois seres e a conclusiva aponta uma causa.",
        "A explicativa repete o verbo e a conclusiva omite o sujeito.",
        "A oração explicativa fundamenta um comando ou afirmação anterior, enquanto a conclusiva deduz o efeito lógico."
    ),
    (
        27, "intermediario",
        "Na frase 'Ou você cumpre o compromisso assumido, ou perderá a confiança de todos', a relação é de:",
        "Exclusão recíproca entre duas alternativas.",
        "Adição cumulativa de comportamentos éticos.",
        "Conclusão evidente decorrente da pontualidade.",
        "Oposição branda entre dois conceitos idênticos.",
        "Explicação lógica para acalmar os envolvidos.",
        "A dupla de conectivos 'ou... ou' estabelece uma relação de exclusão mútua entre cumprir a palavra ou perder a confiança."
    ),
    (
        28, "intermediario",
        "O recurso expressivo de repetir a mesma conjunção aditiva em uma frase recebe o nome de:",
        "Assíndeto expressivo.",
        "Elipse oracional.",
        "Polissíndeto estilístico.",
        "Zeugma verbal.",
        "Pleonasmo de objeto.",
        "A repetição contínua e estilística de conjunções coordenativas (especialmente 'e') chama-se polissíndeto."
    ),
    (
        29, "intermediario",
        "Qual é o efeito de sentido gerado pelo emprego predominante de orações coordenadas assindéticas?",
        "Sensação de lentidão e detalhamento burocrático.",
        "Criação de ritmo ágil, dinâmico e sucessão de fatos.",
        "Geração de dúvida e insegurança na narrativa.",
        "Estabelecimento de subordinação profunda no texto.",
        "Eliminação total do sujeito e dos complementos.",
        "O encadeamento de orações sem conectivos (assíndeto) confere velocidade e dinamismo à narrativa."
    ),
    (
        30, "intermediario",
        "Em 'A biblioteca estava aberta; pudemos, pois, consultar as enciclopédias', o conectivo destacado é:",
        "Conjunção coordenativa explicativa.",
        "Conjunção subordinada adverbial causal.",
        "Conjunção subordinada substantiva subjetiva.",
        "Conjunção coordenativa alternativa.",
        "Conjunção coordenativa conclusiva.",
        "Estando posposto ao verbo e isolado por vírgulas, 'pois' classifica-se como conjunção coordenativa conclusiva."
    ),
    (
        31, "intermediario",
        "Assinale o período que apresenta tanto oração coordenada assindética quanto sindética:",
        "Abriu o livro da escola, leu duas páginas e fez anotações.",
        "Estudou bastante ontem e descansou com a família hoje.",
        "Chegou cedo, sentou na cadeira, guardou a pasta escolar.",
        "Ou fale agora a verdade, ou fique em silêncio na aula.",
        "Ele comeu a maçã vermelha e tomou um copo com água limpa.",
        "As duas primeiras orações são assindéticas (sem conjunção) e a terceira é sindética aditiva ('e fez anotações')."
    ),
    (
        32, "intermediario",
        "O ponto e vírgula é especialmente útil no período composto por coordenação para:",
        "Substituir o ponto final encerrando o texto do autor.",
        "Separar orações coordenadas extensas que já possuem vírgulas internas.",
        "Introduzir uma citação direta de um especialista renomado.",
        "Indicar a presença de orações subordinadas adjetivas.",
        "Marcar uma pergunta indireta na fala de um personagem.",
        "O ponto e vírgula organiza orações coordenadas longas, evitando confusão quando já há vírgulas internas."
    ),
    (
        33, "intermediario",
        "Na frase 'Não compareceu ao treino, contudo justificou a ausência', a conjunção equivale a:",
        "Por isso.",
        "Portanto.",
        "Porém.",
        "Porque.",
        "Logo.",
        "A conjunção 'contudo' é adversativa e pode ser perfeitamente substituída por 'porém' ou 'todavia'."
    ),
    (
        34, "intermediario",
        "Em 'O jardineiro podou os arbustos e adubou o canteiro', o sujeito da segunda oração está:",
        "Indeterminado pela presença do conectivo aditivo.",
        "Oculto ou elíptico, referindo-se ao mesmo sujeito da primeira oração.",
        "Inexistente por indicar um fenômeno da natureza.",
        "Posposto ao verbo na oração coordenada aditiva.",
        "Classificado como composto por conter dois verbos.",
        "O sujeito de 'adubou' é o mesmo ('o jardineiro'), mantendo-se elíptico na segunda oração coordenada."
    ),
    (
        35, "intermediario",
        "Qual conectivo completa a lacuna expressando dedução lógica em 'O céu escureceu; ___, choverá'?",
        "mas",
        "contudo",
        "todavia",
        "logo",
        "embora",
        "O conectivo 'logo' estabelece a dedução lógica de que a chuva ocorrerá devido ao céu escuro."
    ),
    (
        36, "intermediario",
        "Na oração 'Quer você queira, quer você discorde, a reunião terá início pontual', as conjunções indicam:",
        "Alternância entre duas posições contrárias.",
        "Adição acumulada de justificativas éticas.",
        "Causa direta da realização do evento matinal.",
        "Conclusão indiscutível do conselho escolar.",
        "Explicação suave da opinião da diretoria.",
        "A estrutura par correlativa 'quer... quer' marca a alternância de posturas sem que isso impeça a ação principal."
    ),
    (
        37, "intermediario",
        "Em manchetes como 'Time joga bem, mas perde o título', a conjunção adversativa produz o efeito de:",
        "Destacar o contraste dramático entre o bom desempenho e a derrota.",
        "Mostrar que os dois acontecimentos são complementares e esperados.",
        "Explicar por que o time preferiu perder a disputa na etapa final.",
        "Oferecer ao leitor duas alternativas de leitura para a reportagem.",
        "Deduzir logicamente que jogar bem acarreta a perda do campeonato.",
        "O 'mas' enfatiza a contradição entre a qualidade esportiva demonstrada e o resultado final desfavorável."
    ),
    (
        38, "intermediario",
        "A pontuação com vírgula é obrigatória em orações coordenadas alternativas quando:",
        "Houver repetição dos conectivos como 'ou... ou' ou 'ora... ora'.",
        "Apenas se a oração estiver escrita em ordem inversa.",
        "Somente quando o sujeito for composto por nomes próprios.",
        "A oração apresentar verbos no modo imperativo afirmativo.",
        "O período for iniciado por conjunção subordinada causal.",
        "Nas estruturas alternativas com conectivos repetidos ('ou... ou', 'ora... ora'), a vírgula é obrigatória entre elas."
    ),
    (
        39, "intermediario",
        "Qual oração apresenta conjunção que expressa uma justificativa do que se recomendou antes?",
        "Proteja os animais da chuva, porque eles sentem muito frio.",
        "Ele acordou antes do despertador e preparou o café quente.",
        "Eles saíram cedo da escola, portanto pegaram o ônibus vazio.",
        "A menina comprou o ingresso, contudo não assistiu ao filme.",
        "Ou você come agora a fruta, ou guarda para a merenda da tarde.",
        "A oração iniciada por 'porque' justifica o comando inicial de cuidar e proteger os animais da chuva."
    ),
    (
        40, "intermediario",
        "Na reescrita 'Ele não descansou. Ele continuou cansado', o período coordenado conclusivo adequado é:",
        "Ele não descansou, mas continuou cansado.",
        "Ele não descansou, pois continuou cansado.",
        "Ele não descansou, ou continuou cansado.",
        "Ele não descansou; ficou, logo, muito cansado.",
        "Ele não descansou, embora continuasse cansado.",
        "A oração 'ficou, logo, muito cansado' articula a relação de dedução lógica e consequência necessária do cansaço."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise o valor sintático-semântico do conectivo 'e' no trecho 'Fizemos todos os acordos, e o conflito persistiu'.",
        "Exerce função adversativa, ligando orações que trazem uma oposição fática inesperada.",
        "Exerce função aditiva típica, apenas agrupando dois eventos sucessivos sem qualquer atrito semântico.",
        "Exerce função explicativa, fundamentando o motivo pelo qual as partes procuraram o diálogo inicial.",
        "Exerce função conclusiva, deduzindo que o conflito é consequência matemática da formalização de acordos.",
        "Exerce função alternativa, indicando que a assinatura do termo excluía a manifestação das partes.",
        "A conjunção 'e' atua com valor adversativo evidente.\n- **Etapa 1:** A oração inicial narra a celebração de acordos, gerando a expectativa de paz.\n- **Etapa 2:** A segunda oração quebra essa expectativa com a persistência do conflito, equivalendo a 'mas'."
    ),
    (
        42, "dificil",
        "No período 'O réu era primário; obteve, pois, o benefício legal', a posição do termo 'pois' determina que ele é:",
        "Uma conjunção coordenativa explicativa que fundamenta a decisão judicial.",
        "Uma conjunção coordenativa conclusiva que deduz o direito a partir da primariedade.",
        "Uma conjunção subordinada causal que indica a origem cronológica do processo.",
        "Uma conjunção adversativa atípica que atenua a rigidez da sentença aplicada.",
        "Um advérbio de tempo que localiza temporalmente a concessão do benefício da lei.",
        "O conectivo 'pois' posposto ao verbo expressa dedução lógica.\n- **Etapa 1:** Ao surgir deslocado entre vírgulas e após o verbo, 'pois' perde o caráter explicativo.\n- **Etapa 2:** Converte-se em conectivo conclusivo, sinônimo exato de 'portanto' ou 'por conseguinte'."
    ),
    (
        43, "dificil",
        "Assinale a reescrita que preserva o nexo coordenativo de 'O projeto era audacioso, todavia faltavam verbas'.",
        "O projeto era audacioso; no entanto, faltavam recursos financeiros.",
        "O projeto era audacioso, por isso faltavam os recursos orçamentários.",
        "O projeto era audacioso, visto que faltavam recursos para o seu término.",
        "O projeto era audacioso, de modo que os recursos foram totalmente liberados.",
        "O projeto era audacioso, porque faltavam recursos financeiros para a equipe.",
        "A substituição mantém o nexo de oposição e quebra de expectativa.\n- **Etapa 1:** Identifica-se que 'todavia' introduz oração coordenada sindética adversativa.\n- **Etapa 2:** A locução 'no entanto' preserva com rigor a relação de contraste sem alterar o sentido."
    ),
    (
        44, "dificil",
        "Avalie o impacto da vírgula em 'O professor explicou a matéria, e os alunos compreenderam tudo'.",
        "A vírgula é recomendada pela norma-padrão por marcar a alternância de sujeitos entre as duas orações.",
        "A vírgula é incorreta, pois a conjunção aditiva 'e' proíbe o uso de pontuação em qualquer situação.",
        "A vírgula transforma a segunda oração em uma oração subordinada adjetiva de caráter explicativo.",
        "A vírgula atribui valor de oposição obrigatório ao conectivo 'e', indicando rivalidade em sala.",
        "A vírgula indica que o sujeito da segunda oração é indeterminado na estrutura do período.",
        "A presença da vírgula organiza o período com clareza sintática.\n- **Etapa 1:** A primeira oração tem como sujeito 'o professor' e a segunda tem como sujeito 'os alunos'.\n- **Etapa 2:** A norma-padrão recomenda a vírgula antes de 'e' quando as orações coordenadas têm sujeitos diferentes."
    ),
    (
        45, "dificil",
        "Como diferenciar a oração coordenada explicativa da oração subordinada adverbial causal?",
        "A explicativa justifica uma ordem ou hipótese; a causal expressa o fato real que motivou outro fato.",
        "A explicativa sempre vem com verbos no subjuntivo; a causal só aceita verbos no modo indicativo.",
        "A explicativa expressa uma comparação de igualdade; a causal revela uma quebra de expectativa.",
        "A explicativa nunca aceita vírgula; a causal exige ponto e vírgula antes da conjunção integrante.",
        "A explicativa é introduzida por pronomes relativos; a causal liga-se apenas por locuções prepositivas.",
        "A distinção funda-se na relação semântica do enunciado.\n- **Etapa 1:** A explicativa justifica um comando ou dedução anterior ('Venha cá, porque está chovendo').\n- **Etapa 2:** A causal apresenta o evento objetivo no mundo real que gerou o efeito ('A terra molhou porque choveu')."
    ),
    (
        46, "dificil",
        "Em um texto científico, a frase 'O experimento falhou três vezes; os cientistas, porém, ajustaram as variáveis' expressa:",
        "Resiliência metodológica expressa pela quebra de expectativa da adversidade.",
        "Dedução matemática automática baseada no erro de cálculo do grupo.",
        "Alternância caótica de condutas que desvaloriza o método científico.",
        "Justificativa prévia que desculpa o insucesso do laboratório escolar.",
        "Soma de fracassos sem perspectivas de continuidade na pesquisa.",
        "A relação de adversidade expressa persistência científica.\n- **Etapa 1:** Três falhas consecutivas sugerem abandono do teste ou desânimo da equipe.\n- **Etapa 2:** O conectivo 'porém' quebra essa dedução ao registrar a persistência e o ajuste técnico das variáveis."
    ),
    (
        47, "dificil",
        "Identifique a inadequação coesiva no período: 'O atleta sofreu uma lesão grave no treino; portanto, venceu a prova final'.",
        "A conjunção inclusiva gerou contradição.",
        "A conjunção 'portanto' expressa conclusão indevida diante de um fato que pedia um conectivo adversativo.",
        "O verbo da segunda oração deveria estar no futuro do pretérito para indicar probabilidade.",
        "Faltou uma conjunção explicativa para justificar o motivo da lesão muscular do corredor.",
        "O período deveria ser composto por coordenação alternativa para excluir uma das corridas.",
        "Há uma incoerência lógica no emprego do conectivo conclusivo.\n- **Etapa 1:** Uma lesão grave acarreta desvantagem física, tornando a vitória um fato surpreendente.\n- **Etapa 2:** O nexo exigido é adversativo ('contudo/todavia'), e não conclusivo ('portanto'), que gerou contradição."
    ),
    (
        48, "dificil",
        "No trecho 'Estude com foco e seriedade, senão os resultados serão insatisfatórios', a palavra 'senão' expressa:",
        "Oposição com sentido de 'caso contrário' no desfecho.",
        "Adição cumulativa de recomendações pedagógicas.",
        "Causa física necessária para a realização dos exames.",
        "Conclusão festiva após a verificação das notas escolares.",
        "Comparação analógica entre diferentes métodos de ensino.",
        "O termo 'senão' atua como conectivo alternativo-condicional.\n- **Etapa 1:** A oração inicial estabelece uma diretriz de conduta ('Estude com foco').\n- **Etapa 2:** 'Senão' introduz a consequência negativa da não adoção dessa conduta, equivalendo a 'do contrário'."
    ),
    (
        49, "dificil",
        "Em 'A cidade dormia sob a garoa — logo, as ruas estavam silenciosas', o travessão antes de 'logo' produz efeito de:",
        "Pausa enfática que valoriza a dedução lógica do silêncio urbano.",
        "Isolamento de um comentário irônico e depreciativo do narrador.",
        "Introdução da fala direta de um personagem da narrativa noturna.",
        "Marcação de uma oração subordinada adjetiva restritiva breve.",
        "Substituição incorreta de vírgula que quebra a norma gramatical.",
        "O travessão substitui a vírgula conferindo ênfase expressiva.\n- **Etapa 1:** A primeira oração descreve o cenário de repouso noturno sob a chuva.\n- **Etapa 2:** O travessão prolonga a pausa antes do conectivo conclusivo, destacando a dedução do silêncio."
    ),
    (
        50, "dificil",
        "No provérbio 'A palavra é de prata, mas o silêncio é de ouro', a estrutura coordenada sindética adversativa expressa:",
        "Negação do valor da fala humana perante o silêncio.",
        "Hierarquização moral e contraste reflexivo de conduta.",
        "Sucessão cronológica de eventos sem reflexão moral.",
        "Explicação empírica sobre a mineração de metais nobres.",
        "Alternância obrigatória que proíbe o uso da palavra falada.",
        "A estrutura constrói uma ponderação ética comparativa.\n- **Etapa 1:** Reconhece-se o valor positivo da palavra humana associando-a à prata.\n- **Etapa 2:** O conectivo 'mas' estabelece um contraste que eleva o silêncio sábio a um patamar ainda mais alto."
    ),
    (
        51, "dificil",
        "Na sequência 'Chegou, olhou os relatórios, mas não assinou o parecer', temos uma combinação sintática de:",
        "Duas orações coordenadas assindéticas e uma oração coordenada sindética adversativa.",
        "Três orações coordenadas sindéticas aditivas com conectivos implícitos.",
        "Uma oração principal seguida de duas orações subordinadas substantivas.",
        "Duas orações subordinadas adjetivas restritivas e uma oração conclusiva.",
        "Três orações coordenadas assindéticas sem qualquer conectivo presente.",
        "A análise estrutural revela a mescla típica de coordenação.\n- **Etapa 1:** 'Chegou' e 'olhou os relatórios' unem-se por vírgula sem conectivos (assindéticas).\n- **Etapa 2:** A terceira oração é introduzida por 'mas', configurando coordenada sindética adversativa."
    ),
    (
        52, "dificil",
        "Qual reescrita elimina a ambiguidade e mantém o valor conclusivo em 'O teste foi difícil logo ele reprovou'?",
        "O teste foi difícil; ele, por isso, não obteve a nota mínima exigida.",
        "O teste foi difícil porque ele não estudou os conceitos fundamentais.",
        "O teste foi difícil, contudo todos os alunos alcançaram média excelente.",
        "O teste foi difícil ou os candidatos estavam despreparados para o exame.",
        "O teste foi difícil, visto que o conteúdo programático era muito extenso.",
        "A reescrita pontua a dedução lógica e clarifica os sentidos.\n- **Etapa 1:** A ausência de pontuação unia temporalmente o vocábulo 'logo' ao verbo, gerando leitura confusa.\n- **Etapa 2:** O emprego de ponto e vírgula e a locução 'por isso' delimitam perfeitamente o nexo conclusivo."
    ),
    (
        53, "dificil",
        "Em 'A leitura não apenas amplia o vocabulário, como também desenvolve o senso crítico', a estrutura correlata atua para:",
        "Enfatizar a soma de dois benefícios essenciais proporcionados pelo ato de ler.",
        "Indicar que a ampliação vocabular opõe-se ao amadurecimento do raciocínio.",
        "Apresentar uma dúvida irremediável sobre qual habilidade cognitiva priorizar.",
        "Justificar que a leitura só tem valor se houver provas escolares regulares.",
        "Deduzir que o senso crítico dispensa o domínio das palavras no cotidiano.",
        "A locução correlativa opera como reforço argumentativo aditivo.\n- **Etapa 1:** O primeiro termo ('não apenas') projeta a expectativa de uma complementação relevante.\n- **Etapa 2:** O segundo termo ('como também') soma um segundo benefício ainda mais nobre com grande expressividade."
    ),
    (
        54, "dificil",
        "No verso 'Ora o vento sussurrava nas copas, ora calava-se de repente', os conectivos coordenativos sugerem:",
        "Alternância contínua e dinâmica dos estados da natureza.",
        "Oposição violenta e contraditória entre o ar e as árvores.",
        "Causa objetiva para a formação de tempestades tropicais.",
        "Conclusão definitiva de que a calmaria encerrou a ventania.",
        "Explicação científica baseada em leis da termodinâmica.",
        "O par correlativo expressa mobilidade e ritmo.\n- **Etapa 1:** A repetição de 'ora... ora' introduz duas ações que se alternam ciclicamente no tempo.\n- **Etapa 2:** Cria-se o efeito poético da mutabilidade dos ventos na paisagem da floresta."
    ),
    (
        55, "dificil",
        "Identifique o período coordenado que apresenta omissão de verbo já citado anteriormente (zeugma):",
        "Muitos estudantes preferiam matemática; outros, história e geografia.",
        "Os jovens entraram na sala, sentaram e começaram a resolver a prova.",
        "Ela leu o conto policial com rapidez, mas não desvendou o mistério.",
        "Ou você entrega a pesquisa hoje, ou receberá nota com penalidade.",
        "Choveu durante toda a madrugada, portanto o rio transbordou na várzea.",
        "A segunda oração traz a elipse do verbo mencionado.\n- **Etapa 1:** Na oração 'Muitos estudantes preferiam matemática', o verbo 'preferiam' é explicitado.\n- **Etapa 2:** Na oração 'outros, história e geografia', a vírgula marca a omissão (zeugma) do mesmo verbo."
    ),
    (
        56, "dificil",
        "No artigo 'A educação é direito de todos e o Estado deve garantir seu acesso', a coesão é garantida por:",
        "Coordenação aditiva que articula o direito subjetivo ao dever institucional.",
        "Coordenação adversativa que expõe a impossibilidade prática de universalização.",
        "Coordenação alternativa que desobriga as famílias de matricularem os filhos.",
        "Coordenação explicativa que restringe os recursos apenas aos anos finais.",
        "Coordenação conclusiva que condiciona o direito à aprovação em exame prévio.",
        "O conectivo 'e' soma duas faces inseparáveis da cidadania.\n- **Etapa 1:** A primeira oração consagra a educação como direito universal do cidadão.\n- **Etapa 2:** A conjunção 'e' soma a esse princípio a contrapartida obrigatória do poder público em viabilizá-lo."
    ),
    (
        57, "dificil",
        "No período 'Não se afaste do grupo, que a trilha pela floresta é perigosa', o vocábulo 'que' opera como:",
        "Pronome relativo que retoma o substantivo grupo.",
        "Conjunção coordenativa explicativa com sentido de 'pois'.",
        "Conjunção integrante que introduz oração substantiva objetiva.",
        "Advérbio de intensidade que modifica o verbo afastar.",
        "Preposição acidental com valor de direção espacial.",
        "A palavra 'que' justifica o aviso dado na oração anterior.\n- **Etapa 1:** O verbo da oração inicial está no modo imperativo ('Não se afaste'), expressando aviso ou conselho.\n- **Etapa 2:** O conectivo 'que' introduz a razão ou justificativa desse comando, atuando como conjunção explicativa."
    ),
    (
        58, "dificil",
        "Em 'Participe do mutirão comunitário ou lamente a sujeira da praça', o uso da conjunção alternativa objetiva:",
        "Estimular o engajamento cívico ao confrontar ação participativa e queixa inútil.",
        "Explicar detalhadamente o cronograma de limpeza adotado pela prefeitura.",
        "Apresentar uma narrativa neutra sobre os hábitos de higiene dos moradores.",
        "Concluir que as praças públicas são espaços destinados ao abandono social.",
        "Demonstrar que o mutirão é uma atividade que dispensa trabalho coletivo.",
        "A estrutura alternativa atua no convencimento do interlocutor.\n- **Etapa 1:** Coloca-se a participação cidadã como atitude positiva e responsável diante da comunidade.\n- **Etapa 2:** A alternativa ('ou lamente') desvaloriza o comodismo da simples reclamação, persuadindo o leitor a agir."
    ),
    (
        59, "dificil",
        "Sobre o uso de 'porém' no início de período ('Choveu. Porém fomos.'), a gramática normativa recomenda:",
        "Evitar em textos formais, preferindo a articulação interna no mesmo período com pontuação.",
        "Incentivar o uso irrestrito por conferir elegância moderna à produção textual.",
        "Considerar erro grave e insanável que anula a coesão de qualquer documento.",
        "Substituir obrigatoriamente por 'porque' para manter a lógica do período.",
        "Empregar apenas se a oração anterior contiver um sujeito indeterminado.",
        "A tradição normativa prescreve certas cautelas de estilo.\n- **Etapa 1:** Em contextos de alta formalidade, recomenda-se manter a oração adversativa no mesmo período da ideia que contrasta.\n- **Etapa 2:** O início de período com 'porém' é comum no jornalismo, mas no padrão clássico prefere-se 'No entanto' ou vírgula interna."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta a respeito da pontuação e dos valores semânticos no período composto por coordenação:",
        "As conjunções coordenativas articulam pensamentos independentes, exigindo pontuação adequada ao sentido pretendido.",
        "As orações coordenadas assindéticas exigem sempre travessões duplos para separar termos acessórios.",
        "As conjunções alternativas dispensam totalmente o uso de vírgulas, mesmo quando surgem duplicadas na frase.",
        "O conectivo 'mas' pode ser substituído livremente por 'portanto' sem alterar a intenção comunicativa.",
        "A conjunção 'e' nunca aceita vírgula antes de si, independentemente da diversidade dos sujeitos envolvidos.",
        "A síntese contempla a essência morfossintática da coordenação.\n- **Etapa 1:** As orações coordenadas mantêm independência sintática entre si, conectando-se por justaposição ou conjunção.\n- **Etapa 2:** O domínio da pontuação e dos valores (adição, adversidade, alternância, conclusão, explicação) garante coesão precisa."
    ),
]

# Balanceamento de gabarito: 12 A, 12 B, 12 C, 12 D, 12 E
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
        
    # Monta opções com base na chave alvo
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP11, EF08LP13 | dificuldade: {dif} | objeto: Período Composto por Coordenação -->\n"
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

# Verificações de segurança antes de gravar rascunho
print(f"Total de questões: {len(questions_data)}")
key_counts = Counter(target_keys)
print(f"Distribuição do gabarito: {key_counts}")

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso!")

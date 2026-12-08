# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 08
Objeto: Semântica e Coesão Referencial: Hiperonímia, Hiponímia, Campo Semântico, Cadeias Coesivas e Mecanismos de Substituição
Habilidades BNCC: EF07LP11, EF07LP12, EF07LP13
"""

import sys
import difflib
import re

gabaritos = [
    # 01-05
    'A', 'B', 'C', 'D', 'E',
    # 06-10
    'B', 'C', 'D', 'E', 'A',
    # 11-15
    'C', 'D', 'E', 'A', 'B',
    # 16-20
    'D', 'E', 'A', 'B', 'C',
    # 21-25
    'E', 'A', 'B', 'C', 'D',
    # 26-30
    'A', 'C', 'E', 'B', 'D',
    # 31-35
    'B', 'D', 'A', 'C', 'E',
    # 36-40
    'C', 'E', 'B', 'D', 'A',
    # 41-45
    'D', 'A', 'C', 'E', 'B',
    # 46-50
    'E', 'B', 'D', 'A', 'C',
    # 51-55
    'A', 'B', 'D', 'C', 'E',
    # 56-60
    'E', 'D', 'C', 'B', 'A'
]

counts = {k: gabaritos.count(k) for k in 'ABCDE'}
assert counts == {'A': 12, 'B': 12, 'C': 12, 'D': 12, 'E': 12}, f"Desbalanceado: {counts}"

raw_questions = [
    # -------------------------------------------------------------
    # BÁSICO (Q01 - Q20)
    # -------------------------------------------------------------
    # Q01 (A)
    (
        "Como se define a relação semântica de hiperonímia entre as palavras?",
        [
            "Relação em que uma palavra de sentido geral e abrangente inclui sentidos mais específicos.",
            "Relação entre palavras que possuem exatamente a mesma grafia e pronúncia.",
            "Relação de oposição absoluta e contradição entre dois vocábulos.",
            "Relação em que uma palavra passa a soar de forma desagradável no texto.",
            "Relação morfológica exclusiva entre verbos transitivos no gerúndio."
        ],
        "O hiperônimo é um vocábulo de significado amplo que engloba termos mais restritos (ex: 'veículo' é hiperônimo de 'carro')."
    ),
    # Q02 (B)
    (
        "Qual é o termo específico que estabelece relação de hiponímia com a palavra 'fruta'?",
        [
            "Alimento vegetal.",
            "Laranja.",
            "Sobremesa doce.",
            "Nutrição diária.",
            "Cardápio saudável."
        ],
        "'Laranja' é um tipo específico de fruta; logo, é um hipônimo da palavra abrangente 'fruta'."
    ),
    # Q03 (C)
    (
        "Em 'Comprei rosas, cravos e margaridas para o jardim', como as três flores se relacionam entre si?",
        [
            "São antônimos perfeitos no vocabulário.",
            "São palavras homônimas homógrafas.",
            "São co-hipônimos, pois pertencem ao mesmo hiperônimo 'flor'.",
            "São termos hiperônimos em relação ao jardim.",
            "São palavras desprovidas de campo semântico comum."
        ],
        "Termos específicos que compartilham a mesma categoria hierárquica geral chamam-se co-hipônimos."
    ),
    # Q04 (D)
    (
        "No trecho 'O canário fugiu da gaiola. A ave voou livre pelo quintal', a palavra 'ave' funciona como:",
        [
            "Hipônimo que restringe o sentido de canário.",
            "Antônimo que contradiz o animal da narrativa.",
            "Vocativo que chama a atenção do pássaro.",
            "Hiperônimo que retoma 'canário', evitando repetição viciosa no texto.",
            "Predicativo do sujeito paciente na voz passiva."
        ],
        "'Ave' é hiperônimo de 'canário', permitindo retomar o referente sem repetir a mesma palavra (coesão referencial)."
    ),
    # Q05 (E)
    (
        "Qual par de termos apresenta, respectivamente, uma relação de hiperônimo e hipônimo?",
        [
            "Mesa e cadeira.",
            "Bicicleta e transporte.",
            "Tristeza e alegria.",
            "Médico e enfermeiro.",
            "Animal e gato."
        ],
        "'Animal' é a categoria geral e abrangente (hiperônimo); 'gato' é a espécie específica inclusa (hipônimo)."
    ),
    # Q06 (B)
    (
        "O que caracteriza o mecanismo textual de anáfora na coesão referencial?",
        [
            "Antecipar um elemento que só será revelado no final da oração.",
            "Retomar um termo ou ideia que já foi mencionado anteriormente no texto.",
            "Omitir termos essenciais tornando o texto ambíguo e confuso.",
            "Substituir todos os verbos da frase por locuções substantivas.",
            "Introduzir uma contradição de sentido entre dois parágrafos."
        ],
        "A anáfora é o processo coesivo de apontar para trás, recuperando um elemento já introduzido no discurso."
    ),
    # Q07 (C)
    (
        "Em 'Lucas comprou uma bicicleta nova. O jovem estava muito empolgado', o termo 'O jovem' atua como:",
        [
            "Catáfora que antecipa o nome do garoto.",
            "Hiperônimo que contradiz a personagem principal.",
            "Expressão anafórica que retoma o referente 'Lucas'.",
            "Aposto enumerativo de valor quantitativo.",
            "Adjunto adverbial de tempo matinal."
        ],
        "'O jovem' retoma a personagem 'Lucas', mantendo a cadeia de referência viva sem repetir o nome próprio."
    ),
    # Q08 (D)
    (
        "Assinale o exemplo clássico de catáfora (antecipação de um termo na oração):",
        [
            "A casa era antiga, mas ela continuava firme.",
            "Os alunos estudaram muito; eles passaram no teste.",
            "Mariana telefonou cedo. A menina parecia apressada.",
            "Só desejo isto: que todos tenham muito sucesso nos exames.",
            "O carro freou rápido. O automóvel parou no acostamento."
        ],
        "O pronome 'isto' antecipa a informação que só será explicitada na oração seguinte ('que todos tenham muito sucesso')."
    ),
    # Q09 (E)
    (
        "O que chamamos de elipse na estruturação coesiva de um parágrafo?",
        [
            "A introdução de um vocábulo com erro de grafia.",
            "O uso repetido da mesma palavra em várias linhas seguidas.",
            "A substituição de adjetivos por numerais ordinais.",
            "A inclusão de figuras de linguagem rítmicas sonoras.",
            "A omissão de um termo que fica facilmente subentendido pelo contexto."
        ],
        "A elipse ocorre quando um termo já citado é omitido sem prejudicar a clareza, pois a frase anterior permite deduzi-lo."
    ),
    # Q10 (A)
    (
        "Em 'A médica examinou os pacientes. Depois, redigiu os relatórios', que recurso foi empregado na segunda frase?",
        [
            "Elipse do sujeito 'A médica', mantendo a fluidez da leitura.",
            "Uso de catáfora misteriosa para criar suspense narrativo.",
            "Emprego de hiperônimo incorreto para qualificar o hospital.",
            "Repetição desnecessária do pronome demonstrativo neutro.",
            "Inversão anômala entre sujeito e predicativo do objeto."
        ],
        "O sujeito 'A médica' não precisou ser repetido antes de 'redigiu', configurando uma elipse coesiva perfeita."
    ),
    # Q11 (C)
    (
        "Quais das palavras abaixo pertencem claramente ao mesmo campo semântico de 'escola'?",
        [
            "Martelo, alicate, serrote e prego.",
            "Oceano, onda, recife e baleia.",
            "Professor, lousa, recreio, caderno e lição.",
            "Volante, freio, marcha e acelerador.",
            "Estrela, galáxia, cometa e telescópio."
        ],
        "O campo semântico reúne palavras que compartilham a mesma área de conhecimento, tema ou ambiente vivencial."
    ),
    # Q12 (D)
    (
        "No trecho 'O violão soou doce. O instrumento encantou a todos', a relação entre 'violão' e 'instrumento' é de:",
        [
            "Sinonímia perfeita e idêntica.",
            "Antonímia e contradição melódica.",
            "Co-hiponímia entre dois objetos sonoros.",
            "Hipônimo específico para hiperônimo abrangente.",
            "Duas palavras de campos lexicais incompatíveis."
        ],
        "'Violão' é a espécie (hipônimo) e 'instrumento' é a categoria genérica que o engloba (hiperônimo)."
    ),
    # Q13 (E)
    (
        "Por que o uso equilibrado de sinônimos e hiperônimos é considerado fundamental na produção de textos?",
        [
            "Porque permite alongar o texto para atingir o limite de páginas.",
            "Porque confunde o leitor, tornando a narrativa indecifrável.",
            "Porque é uma exigência das regras de métrica da poesia parnasiana.",
            "Porque substitui a necessidade de utilizar pontuação sintática.",
            "Porque evita repetições cansativas e garante a progressão contínua das ideias."
        ],
        "Substituir termos por equivalentes ou palavras mais amplas garante coesão, elegância e ritmo ao texto."
    ),
    # Q14 (A)
    (
        "Identifique a oração em que o pronome destacado cumpre função anafórica:",
        [
            "Gabriel venceu a maratona. Ele treinou durante meses para o evento.",
            "Só digo isto: a paciência é a melhor conselheira.",
            "Este é o meu grande lema: nunca desistir dos sonhos.",
            "Apenas uma coisa me alegra: ver meus amigos felizes.",
            "Guardem bem esta lição: a honestidade vale mais que o ouro."
        ],
        "'Ele' retoma a personagem 'Gabriel' previamente mencionada na primeira frase, cumprindo papel anafórico."
    ),
    # Q15 (B)
    (
        "Em 'Marta e Sofia foram ao shopping. A primeira comprou sapatos; a segunda, um vestido', que recurso foi usado?",
        [
            "Catáfora indefinida de tempo futuro.",
            "Retomada anafórica distributiva por numerais ordinais.",
            "Hiperonímia descontextualizada entre parentes.",
            "Omissão involuntária do predicado nominal completo.",
            "Uso de antônimos que anulam o sentido das compras."
        ],
        "'A primeira' e 'a segunda' retomam, de forma ordenada e elegante, os referentes antecedentes Marta e Sofia."
    ),
    # Q16 (D)
    (
        "Qual é o hiperônimo mais abrangente para a série 'futebol, basquete, natação e judô'?",
        [
            "Passatempos digitais.",
            "Jogos de tabuleiro.",
            "Atividades escolares.",
            "Esportes.",
            "Festividades populares."
        ],
        "'Esportes' é o termo genérico e superior que abriga todas essas modalidades físicas específicas."
    ),
    # Q17 (E)
    (
        "Observe o texto: 'Os operários reformaram o telhado. Trabalharam com dedicação'. Na segunda oração há:",
        [
            "Catáfora de mistério sobre a identidade das personagens.",
            "Erro de concordância verbal com sujeito oculto.",
            "Repetição desnecessária do vocábulo operários.",
            "Introdução de um novo hiperônimo industrial.",
            "Elipse do sujeito, que é facilmente recuperado pelo verbo 'trabalharam'."
        ],
        "O sujeito 'Os operários' foi omitido na segunda oração por elipse, assegurando concisão e boa coesão textual."
    ),
    # Q18 (A)
    (
        "Em relação ao termo 'meio de transporte', como podemos classificar 'navio, trem e avião'?",
        [
            "Hipônimos em relação ao termo geral.",
            "Hiperônimos que englobam a frota terrestre.",
            "Palavras antônimas quanto à velocidade de deslocamento.",
            "Termos desvinculados do mesmo campo de significado.",
            "Substantivos abstratos que indicam estados de movimento."
        ],
        "Navio, trem e avião são modalidades específicas (hipônimos) da categoria maior 'meio de transporte'."
    ),
    # Q19 (B)
    (
        "Considere: 'A escritora lançou novo livro. A obra chamou atenção da crítica'. A expressão 'A obra' atua como:",
        [
            "Catáfora que antecipa o título secreto do volume.",
            "Hiperônimo/sinônimo contextual que retoma 'novo livro'.",
            "Hipônimo que diminui o valor cultural da publicação.",
            "Aposto especificativo isolado por vírgula sintática.",
            "Termo sem qualquer relação coesiva com o contexto."
        ],
        "'A obra' retoma anaforicamente 'novo livro' por meio de um termo de classe mais nobre e ampla."
    ),
    # Q20 (C)
    (
        "Em qual das opções encontramos palavras reunidas pelo mesmo campo lexical da 'aviação'?",
        [
            "Plantio, colheita, trator, adubo e semente.",
            "Batelão, remo, anzol, isca e carretilha.",
            "Aeronave, piloto, pista, decolagem e altitude.",
            "Palco, cortina, figurino, plateia e aplauso.",
            "Quadro, giz, apagador, carteira e recreio."
        ],
        "Aeronave, piloto, pista, decolagem e altitude formam o vocabulário específico do universo da aviação."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Analise: 'O leão avistou a presa. O felino aproximou-se devagar'. Por que o autor escolheu 'O felino'?",
        [
            "Para indicar que o leão havia se transformado em outro animal.",
            "Para demonstrar dúvida científica sobre a espécie do predador.",
            "Para cometer uma catáfora deliberada e surpreender o leitor.",
            "Para rimar com a palavra presa na segunda frase do conto.",
            "Para empregar um hiperônimo que retoma 'leão', enriquecendo o vocabulário da narrativa."
        ],
        "'Felino' é a família zoológica mais ampla (hiperônimo); seu uso evita a repetição infantil da palavra 'leão'."
    ),
    # Q22 (A)
    (
        "Observe o parágrafo: 'Todos sabiam isto: que a perseverança traria a vitória'. O pronome 'isto' desempenha função:",
        [
            "Catafórica, pois antecipa o conteúdo da oração subordinada.",
            "Anafórica, pois retoma a palavra todos do início da frase.",
            "Expletiva, podendo ser suprimido sem que haja sentido no texto.",
            "Hiperonímica em relação à palavra perseverança.",
            "Elíptica, pois omite o verbo principal da ação narrativa."
        ],
        "'Isto' aponta para a frente no texto, preparando o leitor para o que será revelado na sequência (catáfora)."
    ),
    # Q23 (B)
    (
        "Diferencie anáfora de catáfora em termos de movimento no tecido do texto:",
        [
            "A anáfora sempre projeta para o futuro e a catáfora remete ao passado histórico.",
            "A anáfora aponta para trás (retomada); a catáfora aponta para a frente (antecipação).",
            "A anáfora é um erro de coesão e a catáfora é a solução recomendada pelas gramáticas.",
            "A anáfora só pode ser feita por substantivos e a catáfora por verbos no particípio.",
            "A anáfora depende de rimas poéticas e a catáfora de números percentuais."
        ],
        "Na progressão textual, anáfora olha para o que já foi dito; catáfora aponta para o que ainda vai ser apresentado."
    ),
    # Q24 (C)
    (
        "Em 'A dengue, a febre amarela e a malária preocupam médicos. Essas _____ afetam populações vulneráveis'. Que hiperônimo preenche a lacuna?",
        [
            "vacinas",
            "medicações",
            "doenças",
            "terapias",
            "pesquisas"
        ],
        "'Doenças' é o hiperônimo que abrange sinteticamente dengue, febre amarela e malária em uma cadeia coesiva coesa."
    ),
    # Q25 (D)
    (
        "Considere: 'Carlos comprou um celular e um tablet. Este era moderno; aquele, tradicional'. A que se referem os pronomes?",
        [
            "'Este' refere-se ao celular e 'aquele' refere-se ao tablet.",
            "'Este' refere-se a Carlos e 'aquele' refere-se ao vendedor.",
            "Ambos os pronomes referem-se unicamente ao computador de mesa.",
            "'Este' refere-se ao termo mais próximo ('tablet'); 'aquele', ao mais distante ('celular').",
            "Os pronomes foram invertidos e tornam o período incoerente."
        ],
        "Regra anafórica clássica: 'este' retoma o antecedente imediatamente mais próximo (tablet); 'aquele' retoma o mais distante (celular)."
    ),
    # Q26 (A)
    (
        "Qual problema textual ocorre quando uma redação repete 'Aí o menino fez... aí o menino viu... aí ele foi'?",
        [
            "Pobreza de mecanismos coesivos e repetição viciosa da palavra denotativa.",
            "Excesso de hipônimos raros que dificultam a leitura rápida.",
            "Uso indevido de catáforas simultâneas no mesmo parágrafo.",
            "Falta de adjetivos superlativos na qualificação do menino.",
            "Inadequação à norma culta por ausência de orações coordenadas."
        ],
        "A reiteração mecânica de 'aí' e a repetição do sujeito revelam escassez de recursos de coesão referencial e sequencial."
    ),
    # Q27 (C)
    (
        "Como a substituição por hiperônimo ('O cão latiu. O animal guardava o portão') contribui para a qualidade do texto?",
        [
            "Diminui a clareza do texto ao utilizar termos ambíguos.",
            "Obriga o leitor a consultar obras enciclopédicas de zoologia.",
            "Promove a progressão temática sem redundância vocabular monótona.",
            "Converte uma crônica narrativa em um relatório técnico formal.",
            "Elimina a necessidade de manter a concordância verbal no singular."
        ],
        "O hiperônimo garante variedade de vocabulário e mantém a continuidade do tema de modo fluente e maduro."
    ),
    # Q28 (E)
    (
        "Em 'O atleta venceu a prova. O campeão comemorou com a torcida', a expressão 'O campeão' atua como:",
        [
            "Catáfora de suspense sobre quem conquistou a corrida.",
            "Hipônimo que restringe a identidade do corredor.",
            "Antônimo irônico que desvaloriza o esforço do atleta.",
            "Vocativo que conclama o público do estádio a festejar.",
            "Sinônimo contextual de valor apreciativo que retoma 'O atleta'."
        ],
        "'O campeão' é uma expressão nominal qualificativa que retoma o referente anterior enriquecendo a imagem da personagem."
    ),
    # Q29 (B)
    (
        "Considere: 'Ele só desejava o seguinte: ser aprovado no teste'. A palavra 'seguinte' tem função:",
        [
            "Anafórica, pois retoma a vontade pretérita do sujeito.",
            "Catafórica, pois anuncia antecipadamente a meta que será explicada.",
            "De hiperônimo em relação ao teste de avaliação.",
            "Elíptica, suprimindo o verbo desejar da primeira frase.",
            "De vocativo isolado antes do sinal de dois-pontos."
        ],
        "'O seguinte' projeta a atenção do leitor para o segmento que vem logo após os dois-pontos (catáfora)."
    ),
    # Q30 (D)
    (
        "Em qual das opções a relação de hiperonímia está INCORRETA?",
        [
            "'Móvel' é hiperônimo de 'mesa'.",
            "'Sentimento' é hiperônimo de 'esperança'.",
            "'Aparelho' é hiperônimo de 'televisor'.",
            "'Cão' é hiperônimo de 'mamífero'.",
            "'Cor' é hiperônimo de 'amarelo'."
        ],
        "'Mamífero' é a categoria maior (hiperônimo); 'cão' é a espécie inclusa (hipônimo). A relação foi invertida na opção D."
    ),
    # Q31 (B)
    (
        "Observe: 'A conferência tratou de biologia, química e física. As _____ evoluíram rapidamente no século XX'. Qual palavra preenche a lacuna?",
        [
            "profissões",
            "ciências",
            "literaturas",
            "artes",
            "escolas"
        ],
        "'Ciências' funciona como hiperônimo unificador das disciplinas acadêmicas mencionadas anteriormente."
    ),
    # Q32 (D)
    (
        "Em 'Clarice Lispector publicou obras memoráveis. A escritora ucraniana naturalizada brasileira marcou a literatura', que técnica foi usada?",
        [
            "Elipse que apaga a identidade da autora do romance.",
            "Catáfora misteriosa para ocultar o nome da ficcionista.",
            "Uso de hipônimos informais típicos de gírias juvenis.",
            "Retomada anafórica por epíteto e paráfrase informativa.",
            "Substituição antagônica que desqualifica a produção literária."
        ],
        "A paráfrase informativa ('A escritora ucraniana...') retoma o nome próprio trazendo dados adicionais sobre a autora."
    ),
    # Q33 (A)
    (
        "O que distingue um campo semântico de um campo lexical?",
        [
            "Campo semântico abrange relações de significado em contexto; campo lexical reúne palavras com a mesma raiz morfológica.",
            "Campo semântico só aceita substantivos próprios; campo lexical só aceita verbos irregulares.",
            "Campo semântico é privativo da poesia lírica; campo lexical só ocorre em artigos científicos.",
            "Ambos os termos são idênticos e intercambiáveis em qualquer tratado de linguística.",
            "Campo lexical é a tradução em língua estrangeira do campo semântico tradicional."
        ],
        "O campo lexical agrupa palavras derivadas da mesma raiz/família; o campo semântico agrupa termos afins pelo sentido."
    ),
    # Q34 (C)
    (
        "Assinale a alternativa em que a coesão do período foi prejudicada por repetição desnecessária:",
        [
            "O cientista pesquisou a vacina. Ele dedicou noites de estudo ao projeto.",
            "O trem partiu da plataforma pontualmente. A composição seguiu para o norte.",
            "O professor entrou na sala. O professor pegou o giz. O professor começou a aula.",
            "A orquestra afinou os violinos. Logo após, os músicos iniciaram o concerto.",
            "A cidade acordou coberta de neblina. O fenômeno meteorológico surpreendeu todos."
        ],
        "A repetição mecânica de 'O professor' três vezes empobrece o texto, que deveria usar elipse ou pronomes."
    ),
    # Q35 (E)
    (
        "No trecho 'Os alunos leram o poema. Emocionaram-se com os versos', qual elemento coesivo liga as duas orações?",
        [
            "Um pronome demonstrativo que anuncia catáfora.",
            "A repetição de hipônimos de valor melancólico.",
            "Um hiperônimo abstrato colocado entre vírgulas.",
            "Uma oração subordinada adjetiva restritiva sem conectivo.",
            "A elipse do sujeito 'Os alunos', mantido no verbo 'emocionaram-se'."
        ],
        "O sujeito plural foi omitido na segunda oração por elipse, assegurando coesão fluida e econômica."
    ),
    # Q36 (C)
    (
        "Em 'A Amazônia abriga castanheiras, seringueiras e ipês. A flora regional é exuberante', a palavra 'flora' atua como:",
        [
            "Hipônimo de uma única árvore da floresta.",
            "Antônimo da palavra castanheiras.",
            "Hiperônimo coletivo que sintetiza as espécies vegetais citadas.",
            "Catáfora de mistério sobre a floresta equatorial.",
            "Adjunto adverbial de tempo intercalado."
        ],
        "'Flora' é o termo botânico genérico que reúne toda a diversidade de plantas e árvores (hiperônimo coletivo)."
    ),
    # Q37 (E)
    (
        "Considere: 'Muitos países enfrentam o desemprego, a inflação e a miséria. Esses _____ exigem políticas urgentes'. O termo hiperonímico adequado é:",
        [
            "benefícios",
            "projetos",
            "recursos",
            "acordos",
            "problemas"
        ],
        "'Problemas' sintetiza anaforicamente as situações desfavoráveis (desemprego, inflação, miséria) como hiperônimo."
    ),
    # Q38 (B)
    (
        "Na frase 'Esta é a grande meta: reduzir pela metade o desperdício de alimentos', o pronome 'Esta' tem valor:",
        [
            "Anafórico, pois retoma a quantidade de alimentos desperdiçados.",
            "Catafórico, pois projeta o leitor para o anúncio da meta que vem a seguir.",
            "De hipônimo em relação a todas as metas governamentais.",
            "Expletivo, não desempenhando papel estrutural na frase.",
            "De predicativo do sujeito na voz passiva analítica."
        ],
        "'Esta' antecede os dois-pontos e antecipa a revelação da meta, caracterizando uma catáfora."
    ),
    # Q39 (D)
    (
        "Qual das seguintes frases apresenta coesão referencial por meio de pronome possessivo?",
        [
            "A chuva caiu forte durante a noite inteira sobre o vale.",
            "O menino caminhou depressa para não chegar atrasado à aula.",
            "A médica atendeu todos os pacientes que esperavam no saguão.",
            "Mariana terminou a prova e entregou seu gabarito ao fiscal da sala.",
            "Eles viajaram cedo para aproveitar o dia ensolarado na praia."
        ],
        "O pronome possessivo 'seu' retoma anaforicamente 'Mariana', garantindo que o gabarito pertencia a ela."
    ),
    # Q40 (A)
    (
        "Em 'Os pandas, os ursos-polares e os coalas estão ameaçados. Esses animais precisam de proteção', o termo 'Esses animais' funciona como:",
        [
            "Hiperônimo anafórico que engloba as três espécies mencionadas.",
            "Catáfora que anuncia o nome de novos mamíferos em risco.",
            "Hipônimo que diminui o impacto ambiental da caça ilegal.",
            "Elipse imprópria que gera ambiguidade no parágrafo.",
            "Aposto explicativo dependente do predicado verbal."
        ],
        "'Esses animais' opera como sintagma hiperonímico que resume anaforicamente as espécies listadas."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: 'A pneumonia e a bronquite preocupam as famílias no inverno. Ambas as enfermidades exigem repouso'. Como avaliar a tessitura coesiva?",
        [
            "O texto apresenta erro de coesão porque enfermidades não pode se referir a pulmões.",
            "Ocorre catáfora viciosa, pois as doenças deveriam ter sido citadas após o repouso.",
            "Há elipse inadequada do sujeito agente em uma oração passiva truncada.",
            "O termo 'enfermidades' atua como hiperônimo e 'Ambas' como determinante anafórico dual.",
            "A substituição prejudica a clareza porque pneumonia e bronquite são termos semanticos opostos."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** 'Pneumonia' e 'bronquite' são duas afecções respiratórias específicas introduzidas na primeira frase.\n>\n"
            "> - **Etapa 2:** O sintagma 'Ambas as enfermidades' combina o numeral dual 'ambas' (retomando as duas patologias) com o hiperônimo 'enfermidades' (termo geral), garantindo coesão referencial perfeita."
        )
    ),
    # Q42 (A)
    (
        "Considere: 'O cientista isolou o vírus em laboratório. O microrganismo foi neutralizado por anticorpos'. Qual a relação semântica entre os termos?",
        [
            "'Vírus' é hipônimo específico e 'microrganismo' é o hiperônimo que o retoma anaforicamente.",
            "'Microrganismo' é o hipônimo que restringe o sentido geral de vírus.",
            "Os termos são sinônimos perfeitos e intercambiáveis em qualquer contexto zoológico.",
            "Trata-se de uma catáfora em que o microrganismo antecipa a fórmula da vacina.",
            "Há uma relação de antonímia clínica entre a causa da infecção e a cura biológica."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Na taxonomia biológica, 'microrganismo' constitui a categoria genérica que engloba bactérias, protozoários e vírus (hiperônimo).\n>\n"
            "> - **Etapa 2:** Ao usar 'O microrganismo' na segunda oração, o autor realiza uma substituição anafórica ascendente, evitando a repetição monótona do hipônimo 'vírus'."
        )
    ),
    # Q43 (C)
    (
        "Examine o período: 'Prestem atenção a isto: a honestidade é inegociável'. Como classificar o mecanismo coesivo do pronome 'isto'?",
        [
            "Mecanismo anafórico, pois retoma a atenção mencionada no verbo imperativo.",
            "Elipse de sujeito, pois omite o interlocutor direto da mensagem.",
            "Mecanismo catafórico, pois cria expectativa e antecipa a declaração que vem após os dois-pontos.",
            "Hiperônimo abstrato que engloba todas as virtudes humanas conhecidas.",
            "Voz reflexiva em que o emissor aconselha a si próprio perante o grupo."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O pronome demonstrativo neutro 'isto' localiza-se na primeira parte do enunciado antes da pontuação pausativa (dois-pontos).\n>\n"
            "> - **Etapa 2:** Seu papel semântico não é olhar para trás, mas projetar o foco do leitor para a tese que será revelada a seguir ('a honestidade é inegociável'), operando como catáfora."
        )
    ),
    # Q44 (E)
    (
        "Observe: 'A Amazônia e o Pantanal abrigam rica biodiversidade. Esses biomas necessitam de fiscalização rigorosa'. Qual é a função de 'Esses biomas'?",
        [
            "Catáfora de mistério que esconde a localização geográfica das florestas.",
            "Hipônimo que restringe as florestas a pequenos parques urbanos municipais.",
            "Antônimo ambiental que contrasta duas regiões áridas do continente.",
            "Oração intercalada sem função coesiva dentro do parágrafo temático.",
            "Sintagma hiperonímico anafórico que sintetiza e retoma as duas unidades ecológicas."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** 'Amazônia' e 'Pantanal' são ecossistemas singulares e específicos com características ecológicas próprias.\n>\n"
            "> - **Etapa 2:** O conceito geográfico 'bioma' atua como categoria superior e abrangente (hiperônimo), permitindo reuni-los e retomá-los de forma elegante por anáfora."
        )
    ),
    # Q45 (B)
    (
        "Em 'A médica atendeu a criança ferida. A profissional limpou os ferimentos com cuidado', como a progressão do texto se sustenta?",
        [
            "Pela inversão violenta da ordem sintática dos termos oracionais.",
            "Pela substituição do hipônimo 'médica' pelo hiperônimo 'profissional'.",
            "Pelo uso de catáfora que adia a revelação da identidade do paciente.",
            "Pela inclusão de palavras estrangeiras que impressionam o leitor comum.",
            "Pela omissão completa do sujeito e do predicado da segunda oração."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** 'Médica' é uma profissão particular e determinada; 'profissional' é um termo mais amplo que abarca diversas ocupações.\n>\n"
            "> - **Etapa 2:** O emprego de 'A profissional' como termo anafórico mantém a coesão referencial sem redundância vocabular, conferindo maturidade ao texto."
        )
    ),
    # Q46 (E)
    (
        "Considere: 'Machado de Assis fundou a Academia Brasileira de Letras. O Bruxo do Cosme Velho revolucionou nossa prosa'. A expressão destacada é:",
        [
            "Um hipônimo de natureza fantástica que contradiz a biografia do escritor.",
            "Uma catáfora que oculta a verdadeira identidade do presidente da Academia.",
            "Uma elipse confusa que induz o leitor a erro de interpretação histórica.",
            "Um erro de concordância nominal em oração subordinada adjetiva.",
            "Uma anáfora por antonomásia (epíteto cultural) que enriquece a referência ao autor."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** 'O Bruxo do Cosme Velho' é a consagrada alcunha cultural e literária associada à figura histórica de Machado de Assis.\n>\n"
            "> - **Etapa 2:** Essa expressão nominal definida recupera anaforicamente o escritor na cadeia coesiva, acrescentando um traço estilístico e cultural sofisticado."
        )
    ),
    # Q47 (B)
    (
        "Observe o trecho falho: 'A menina chegou na casa da menina e pegou a mochila da menina'. Como reescrever com recursos do 7º ano?",
        [
            "'A menina chegou na casa dela e a menina pegou a mochila dela mesma'.",
            "'A menina chegou a sua casa e pegou sua mochila'.",
            "'Aí a menina chegou onde ela morava e aí pegou a mochila de novo'.",
            "'Chegando a menina na casa dela, foi a menina pegar a bolsa da menina'.",
            "'A jovem chegou na residência da jovem e agarrou os cadernos da jovem'."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O período original peca pela repetição exaustiva e infantil do substantivo 'menina' por três vezes no mesmo enunciado curto.\n>\n"
            "> - **Etapa 2:** A reescrita ideal utiliza pronomes possessivos coesivos ('sua casa', 'sua mochila') e elipse do sujeito no segundo verbo, eliminando toda a redundância."
        )
    ),
    # Q48 (D)
    (
        "Em 'A rosa, o jasmim e a orquídea desabrocharam na primavera. Essas flores perfumaram o jardim', qual a relação semântica operada?",
        [
            "Co-hiponímia entre primavera e jardim como espaços físicos.",
            "Catáfora lírica que promete explicar a botânica no parágrafo seguinte.",
            "Antonímia entre a brevidade das flores e a eternidade do jardim.",
            "Coesão referencial com o hiperônimo 'flores' sintetizando os três hipônimos.",
            "Elipse obrigatória do predicativo do sujeito na voz passiva sintética."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** 'Rosa', 'jasmim' e 'orquídea' funcionam como co-hipônimos (espécies particulares de flores).\n>\n"
            "> - **Etapa 2:** O sintagma 'Essas flores' utiliza o hiperônimo antecedido por pronome demonstrativo para sintetizar os termos anteriores em um nó coesivo perfeito."
        )
    ),
    # Q49 (A)
    (
        "Considere: 'Pedro e Tiago foram selecionados para o torneio. Este competirá no judô; aquele, na natação'. Como funcionam 'este' e 'aquele'?",
        [
            "'Este' retoma o termo imediatamente anterior ('Tiago'); 'aquele' retoma o termo mais afastado ('Pedro').",
            "'Este' retoma o primeiro termo citado ('Pedro'); 'aquele' retoma o segundo ('Tiago').",
            "Ambos os pronomes atuam como catáforas que anunciam a premiação dos atletas.",
            "Os pronomes atuam como hipônimos das modalidades esportivas judô e natação.",
            "A construção é rejeitada pela norma culta por gerar ambiguidade irremediável."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Na coesão referencial distributiva entre dois elementos, os pronomes demonstrativos possuem posições fixadas pela norma-padrão.\n>\n"
            "> - **Etapa 2:** O pronome 'este' resgata o referente vizinho mais próximo ('Tiago'); o pronome 'aquele' alcança o referente remoto ('Pedro')."
        )
    ),
    # Q50 (C)
    (
        "Observe o parágrafo: 'O violino chorava na orquestra. O instrumento de cordas comovia o público'. Como analisar a cadeia referencial?",
        [
            "Ocorre um erro de semântica, pois violinos não choram fisicamente.",
            "Há catáfora de suspense que só revela a orquestra no desfecho da apresentação.",
            "O termo 'instrumento de cordas' expande o referente 'violino' com precisão enciclopédica hiperonímica.",
            "A repetição de hipônimos enfraquece a descrição auditiva da melodia clássica.",
            "Trata-se de uma anáfora truncada que necessita de conjunção causal explícita."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** 'Violino' é o hipônimo de partida; sua especificação acústica pertence ao grupo maior dos instrumentos de cordas.\n>\n"
            "> - **Etapa 2:** A locução 'O instrumento de cordas' atua como hiperônimo restrito e enriquecido, mantendo a coesão temática com elegância descritiva."
        )
    ),
    # Q51 (A)
    (
        "Em 'A poluição plástica ameaça tartarugas, peixes e baleias. Esses seres marinhos sofrem diariamente', a expressão em destaque opera como:",
        [
            "Hiperônimo qualificado que abrange anaforicamente os animais citados.",
            "Catáfora ecológica que adverte sobre novas espécies ainda desconhecidas.",
            "Hipônimo que exclui os peixes da contaminação oceânica por plásticos.",
            "Elipse inadequada que elimina o verbo principal do predicado oracional.",
            "Antônimo conceitual que divide o ecossistema em partes desconexas."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** As três espécies citadas ('tartarugas', 'peixes', 'baleias') compartilham o mesmo habitat aquático e vulnerabilidade biológica.\n>\n"
            "> - **Etapa 2:** 'Esses seres marinhos' atua como hiperônimo contextual qualificado, reunindo os diferentes animais em uma única categoria anafórica coesa."
        )
    ),
    # Q52 (B)
    (
        "Considere: 'Desejo apenas isto: paz e saúde para todos'. Por que o pronome 'isto' não pode ser substituído por 'isso' nessa frase?",
        [
            "Porque 'isso' só pode ser empregado diante de substantivos masculinos plurais.",
            "Porque 'isto' exerce papel catafórico (aponta para a frente); 'isso' tem papel anafórico (aponta para trás).",
            "Porque a gramática normativa baniu a palavra 'isso' de textos jornalísticos e acadêmicos.",
            "Porque o verbo desejar proíbe o emprego de pronomes demonstrativos com a letra s.",
            "Porque 'isso' exigiria obrigatoriamente a presença de vírgula em vez de dois-pontos."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** Na norma culta da língua portuguesa, os pronomes demonstrativos neutros possuem funções discursivas especializadas no texto escrito.\n>\n"
            "> - **Etapa 2:** O pronome 'isto' é utilizado para a catáfora (anunciar o que ainda será dito); o pronome 'isso' destina-se à anáfora (recuperar o que já foi dito)."
        )
    ),
    # Q53 (D)
    (
        "Analise: 'Os ambientalistas reflorestaram a encosta da serra. Plantaram mais de mil mudas'. Como a coesão se estabelece entre os períodos?",
        [
            "Por catáfora que esconde a espécie das árvores plantadas na serra.",
            "Por um hiperônimo botânico que substitui o substantivo encosta.",
            "Por repetição exaustiva dos nomes próprios dos biólogos envolvidos.",
            "Pela elipse do sujeito ('Os ambientalistas'), recuperável pela desinência do verbo 'Plantaram'.",
            "Por quebra de coesão sequencial motivada pela ausência de preposição."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A primeira oração introduz o sujeito pleno e determinado: 'Os ambientalistas'.\n>\n"
            "> - **Etapa 2:** A segunda oração inicia-se diretamente pela forma verbal 'Plantaram', operando a elipse do sujeito sem qualquer perda de clareza ou coesão."
        )
    ),
    # Q54 (C)
    (
        "Observe: 'A maçã, o pêssego e a uva são ricos em fibras. As frutas auxiliam na digestão'. Qual é o papel de 'As frutas'?",
        [
            "Hipônimo que restringe a propriedade alimentar unicamente à maçã.",
            "Catáfora poética que convida o leitor a provar alimentos desconhecidos.",
            "Hiperônimo anafórico que condensa os três alimentos sob uma categoria abrangente.",
            "Termo expletivo que sobrecarrega o texto sem função semântica real.",
            "Antônimo alimentar que contradiz a presença das fibras vegetais."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** 'Maçã', 'pêssego' e 'uva' são co-hipônimos integrados ao universo botânico das frutas.\n>\n"
            "> - **Etapa 2:** 'As frutas' é o hiperônimo direto que retoma o trio de alimentos na oração consecutiva, garantindo progressão temática limpa."
        )
    ),
    # Q55 (E)
    (
        "Em 'Ele disse que viria à reunião; contudo, não compareceu'. Como se estruturam os mecanismos de coesão referencial desse período?",
        [
            "Por meio de catáfora dupla com dois pronomes demonstrativos.",
            "Pelo uso de hiperônimos que qualificam a reunião como solene.",
            "Pela repetição proposital do pronome pessoal reto em ambas as orações.",
            "Pelo emprego de sinônimos perfeitos entre vir e comparecer na passiva.",
            "Pela elipse do pronome 'Ele' na oração adversativa introduzida por 'contudo'."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A primeira oração apresenta o pronome 'Ele' atuando como sujeito do verbo de elocução 'disse'.\n>\n"
            "> - **Etapa 2:** Na segunda oração ('não compareceu'), o pronome 'Ele' é elidido após a conjunção adversativa, mantendo a referência sem repetição desnecessária."
        )
    ),
    # Q56 (E)
    (
        "Considere: 'A enchente destruiu pontes, estradas e casas. A catástrofe comoveu o país'. Qual a classificação de 'A catástrofe'?",
        [
            "Hipônimo de pontes e estradas no espaço urbano.",
            "Catáfora de mistério que precede uma notícia sensacionalista.",
            "Antônimo irônico que ameniza os estragos causados pelo temporal.",
            "Elipse do objeto direto na estrutura do predicado nominal.",
            "Hiperônimo/rótulo anafórico que sintetiza os eventos destrutivos sob um conceito geral."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A primeira oração descreve uma sucessão de tragédias materiais provocadas pela elevação das águas.\n>\n"
            "> - **Etapa 2:** O substantivo 'catástrofe' atua como rótulo hiperonímico encapsulador que sintetiza todo o episódio anterior em uma única expressão anafórica."
        )
    ),
    # Q57 (D)
    (
        "Observe: 'Santos Dumont construiu o 14-Bis. O Pai da Aviação inscreveu seu nome na história'. Que recurso anafórico foi empregado?",
        [
            "Catáfora indefinida sem conexão factual histórica.",
            "Uso de hipônimos informais típicos de correspondência militar.",
            "Elipse que apaga a participação brasileira na invenção do avião.",
            "Retomada anafórica por epíteto consagrado (antonomásia cultural).",
            "Substituição antagônica que desvaloriza o pioneirismo do inventor."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** 'O Pai da Aviação' é o título honorífico atribuído historicamente ao inventor Alberto Santos Dumont.\n>\n"
            "> - **Etapa 2:** Essa expressão nominal substitui o nome próprio na oração subsequente, mantendo a cadeia coesiva viva e agregando prestígio e densidade cultural ao texto."
        )
    ),
    # Q58 (C)
    (
        "Em 'A física e a química fascinam os jovens. Estas disciplinas despertam a vocação científica', o termo 'Estas disciplinas' opera como:",
        [
            "Hipônimo restrito que diminui a importância das ciências exatas.",
            "Catáfora que anuncia as matérias do currículo escolar do próximo ano.",
            "Hiperônimo anafórico que engloba as duas ciências mencionadas no período anterior.",
            "Elipse involuntária que gera ambiguidade sobre o interesse juvenil.",
            "Antônimo conceitual que divide o conhecimento humano em blocos rivais."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** 'Física' e 'química' constituem dois ramos particulares do saber científico (co-hipônimos).\n>\n"
            "> - **Etapa 2:** O sintagma 'Estas disciplinas' alia o demonstrativo anafórico ao hiperônimo escolar 'disciplinas', garantindo a progressão temática fluente."
        )
    ),
    # Q59 (B)
    (
        "Analise: 'Só desejo uma vitória: que a solidariedade prevaleça'. O termo 'uma vitória' desempenha função:",
        [
            "Anafórica, pois recupera um triunfo conquistado em torneio anterior.",
            "Catafórica, pois projeta a expectativa para a oração que vem após os dois-pontos.",
            "De hipônimo restritivo em relação a todas as virtudes da sociedade.",
            "De vocativo que interpela o leitor para agir com caridade cristã.",
            "De predicativo do objeto na voz passiva analítica com verbo de ligação."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A expressão 'uma vitória' surge antes do sinal de pontuação explicativa no interior do predicado verbal.\n>\n"
            "> - **Etapa 2:** Sua significação plena só se completa com a revelação da oração subsequente ('que a solidariedade prevaleça'), exercendo o papel clássico de catáfora."
        )
    ),
    # Q60 (A)
    (
        "Observe: 'A guitarra, o contrabaixo e a bateria entraram no ritmo. O som dos instrumentos agitou o público'. O termo 'instrumentos' é:",
        [
            "Hiperônimo anafórico que engloba os objetos musicais introduzidos no início.",
            "Hipônimo que diminui o volume acústico da apresentação musical.",
            "Catáfora de suspense que oculta o gênero musical executado pela banda.",
            "Elipse inadequada que elimina o verbo intransitivo do período composto.",
            "Antônimo sonoro que contrasta os instrumentos com o silêncio da plateia."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** 'Guitarra', 'contrabaixo' e 'bateria' são co-hipônimos que compartilham o mesmo campo lexical de equipamentos musicais.\n>\n"
            "> - **Etapa 2:** A palavra 'instrumentos' funciona como hiperônimo anafórico, sintetizando o conjunto sonoro sem a necessidade de reescrever os três nomes."
        )
    )
]

print(f"Total de questões carregadas: {len(raw_questions)}")
assert len(raw_questions) == 60, f"Esperado 60, obtido {len(raw_questions)}"

# Check pairwise similarity of questions before generation
high_similarity = []
for i in range(len(raw_questions)):
    for j in range(i + 1, len(raw_questions)):
        q1_txt = raw_questions[i][0]
        q2_txt = raw_questions[j][0]
        ratio = difflib.SequenceMatcher(None, q1_txt, q2_txt).ratio()
        if ratio >= 0.55:
            high_similarity.append((ratio, i + 1, j + 1, q1_txt, q2_txt))

if high_similarity:
    print(f"AVISO: Encontrados {len(high_similarity)} pares com similaridade >= 55%:")
    for r, q1, q2, t1, t2 in high_similarity:
        print(f"  Ratio {r:.1%}: Q{q1} vs Q{q2}")
        print(f"    Q{q1}: {t1}")
        print(f"    Q{q2}: {t2}")
else:
    print("Diversidade temática excelente! Nenhum par com similaridade >= 55%.")

# Check prefix repetition
prefixos = {}
for idx, (enunc, _, _) in enumerate(raw_questions):
    words = enunc.split()
    if len(words) >= 3:
        pref = " ".join([re.sub(r'[^\w\s]', '', w).lower() for w in words[:3]])
        prefixos[pref] = prefixos.get(pref, 0) + 1

max_pref = max(prefixos.values())
print(f"Máximo de repetições de prefixo de 3 palavras: {max_pref} (limite: 6)")
for p, c in prefixos.items():
    if c > 4:
        print(f"  Prefixo frequente ({c}x): '{p}'")

# Check length of questions and alternatives
for idx, (enunc, alts, res) in enumerate(raw_questions):
    q_num = idx + 1
    if len(enunc) > 420:
        print(f"ALERTA: Q{q_num:02d} enunciado com {len(enunc)} caracteres (> 420)")
    for alt_idx, alt in enumerate(alts):
        if len(alt) > 210:
            print(f"ALERTA: Q{q_num:02d} alt {chr(97+alt_idx)}) com {len(alt)} caracteres (> 210)")

header = """---
tipo: "lista-exercicios"
série: "7º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Semântica e Coesão Referencial: Hiperonímia, Hiponímia, Campo Semântico, Cadeias Coesivas e Mecanismos de Substituição Anafórica e Catafórica"
habilidades: "EF07LP11, EF07LP12, EF07LP13"
ebook_fonte: "ef07lp11-ef07lp13-hiperonimia-coesao.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Semântica, Hiperonímia e Coesão Referencial

"""

body = []

for idx, (enunc, alts, res) in enumerate(raw_questions):
    q_num = idx + 1
    gab = gabaritos[idx]
    
    if q_num == 1:
        body.append("## Nível Básico (Questões 01 a 20)\n\n")
    elif q_num == 21:
        body.append("## Nível Intermediário (Questões 21 a 40)\n\n")
    elif q_num == 41:
        body.append("## Nível Difícil (Questões 41 a 60)\n\n")
        
    dif = "basico" if q_num <= 20 else ("intermediario" if q_num <= 40 else "dificil")
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF07LP11 | dificuldade: {dif} | objeto: semantica-hiperonimia-coesao-referencial -->\n"
    body.append(tag)
    body.append(f"### Questão {q_num:02d}\n\n")
    body.append(f"{enunc}\n\n")
    
    for alt_letter, alt_text in zip("abcde", alts):
        body.append(f"{alt_letter}) {alt_text}\n")
    body.append("\n")
    
    body.append(f"> **Gabarito:** {gab}\n>\n")
    if q_num <= 40:
        body.append(f"> **Resolução:** Alternativa ({gab}). {res}\n\n")
    else:
        body.append(f"> **Resolução:** {res}\n\n")

footer = """## Referências Bibliográficas

1. BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
2. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
3. FIORIN, José Luiz. **Elementos de Análise do Discurso**. 14. ed. São Paulo: Contexto, 2006.
4. ILARI, Rodolfo; GERALDI, João Wanderley. **Semântica**. 10. ed. São Paulo: Ática, 2003.
5. KOCH, Ingedore Grunfeld Villaça. **A Coesão Textual**. 22. ed. São Paulo: Contexto, 2010.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 08!")

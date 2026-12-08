# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 09
Tema: O Artigo de Opinião: Estrutura Dissertativo-Argumentativa e Persuasão Ética
Habilidades: EF08LP03, EF89LP03, EF89LP04
"""
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-09-artigo-opiniao-argumentacao-tese/ebooks/ef08lp03-ef89lp03-artigo-opiniao-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Jornalístico-Midiático"
objeto_de_conhecimento: "O Artigo de Opinião: Estrutura Dissertativo-Argumentativa, Formulação de Tese, Tipos de Argumento (Autoridade, Dados, Causa-Consequência, Exemplificação) e Persuasão Ética"
habilidades: "EF08LP03, EF89LP03, EF89LP04"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp03-ef89lp03-artigo-opiniao.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CASTILHO, Ataliba Teixeira de. Nova Gramática do Português Brasileiro. São Paulo: Contexto, 2010; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017; KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e Escrever: Estratégias de Produção Textual. 2. ed. São Paulo: Contexto, 2011."
---

# Banco de Exercícios: O Artigo de Opinião e a Argumentação

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a finalidade comunicativa primordial de um artigo de opinião?",
        "Defender uma tese fundamentada sobre um tema social relevante, buscando convencer o leitor.",
        "Relatar acontecimentos do dia a dia com neutralidade absoluta sem qualquer juízo de valor.",
        "Ensinar o leitor a montar um aparelho eletrônico por meio de instruções passo a passo.",
        "Narrar uma história de ficção fantástica com personagens mágicos e seres imaginários.",
        "Anunciar a venda de produtos comerciais oferecendo descontos promocionais imediatos.",
        "O artigo de opinião visa defender um ponto de vista (tese) por meio de argumentos para persuadir o interlocutor."
    ),
    (
        2, "basico",
        "O que é a 'tese' na estrutura de um texto dissertativo-argumentativo?",
        "A ideia central ou ponto de vista defendido pelo autor ao longo do texto.",
        "O dado estatístico copiado de uma instituição pública de pesquisas demográficas.",
        "A narrativa cronológica de um fato histórico acontecido no século passado.",
        "A citação textual de um filósofo renomado apresentada entre aspas duplas.",
        "O título do jornal no qual o texto de opinião foi impresso originalmente.",
        "A tese é a proposição central, a ideia mestra que o articulista defende e sustenta por meio de argumentos."
    ),
    (
        3, "basico",
        "Qual elemento formal diferencia o artigo de opinião do editorial jornalístico?",
        "O artigo de opinião é assinado por um autor individual (articulista).",
        "O artigo de opinião expressa a opinião institucional anônima do jornal.",
        "O artigo de opinião nunca pode circular na internet ou em redes digitais.",
        "O artigo de opinião não aceita o uso de argumentos baseados em fatos reais.",
        "O artigo de opinião deve ser escrito exclusivamente em versos rimados.",
        "Enquanto o editorial expressa a voz da empresa de comunicação, o artigo de opinião traz a assinatura do articulista."
    ),
    (
        4, "basico",
        "Qual tipo de argumento baseia-se na citação de um especialista ou pesquisador de renome?",
        "Argumento de autoridade.",
        "Argumento por analogia simples.",
        "Argumento de causa e efeito.",
        "Argumento por exemplificação fática.",
        "Argumento de senso comum universal.",
        "O argumento de autoridade recorre à palavra de um especialista ou instituição com legitimidade no assunto."
    ),
    (
        5, "basico",
        "O argumento baseado em porcentagens, censos e pesquisas quantitativas classifica-se como:",
        "Argumento por evidência (ou dados estatísticos).",
        "Argumento de autoridade espiritual.",
        "Argumento por presunção poética.",
        "Argumento ad hominem depreciativo.",
        "Argumento de apelo emocional.",
        "O argumento por evidência apoia-se em dados objetivos e verificáveis (pesquisas, índices numéricos e estatísticas)."
    ),
    (
        6, "basico",
        "Em qual parte do artigo de opinião a tese deve ser preferencialmente introduzida?",
        "Na introdução, contextualizando o tema contemporâneo.",
        "Apenas na última linha do parágrafo de conclusão.",
        "No meio da citação do argumento de autoridade.",
        "Em notas explicativas de rodapé fora do texto.",
        "Exclusivamente no título com letras maiúsculas.",
        "A tese deve ser explicitada logo no parágrafo introdutório, orientando a leitura e a argumentação posterior."
    ),
    (
        7, "basico",
        "O que caracteriza a conclusão de um artigo de opinião bem estruturado?",
        "Retomar a tese e apresentar uma reflexão ou proposta de intervenção social.",
        "Inserir novos dados estatísticos que nunca foram mencionados no texto.",
        "Pedir desculpas aos leitores pelas falhas de concordância da redação.",
        "Iniciar uma narrativa de suspense sobre a infância do articulista.",
        "Copiar integralmente o primeiro parágrafo sem mudar nenhuma palavra.",
        "A conclusão fecha o raciocínio, reafirmando a tese e apontando caminhos, soluções ou reflexões éticas."
    ),
    (
        8, "basico",
        "Qual conectivo atua tipicamente como operador argumentativo de conclusão em um parágrafo?",
        "Portanto.",
        "Todavia.",
        "Porquanto.",
        "Entretanto.",
        "Contudo.",
        "O conectivo 'portanto' expressa dedução lógica e fechamento conclusivo do pensamento."
    ),
    (
        9, "basico",
        "Em 'A poluição aumentou porque o número de veículos dobrou', o argumento baseia-se em:",
        "Relação de causa e consequência.",
        "Citação de autoridade filosófica.",
        "Exemplificação ficcional narrativa.",
        "Apelo à fé e às tradições orais.",
        "Inversão de dados demográficos.",
        "O conectivo 'porque' estabelece a relação de causa (aumento de carros) que gerou a consequência (mais poluição)."
    ),
    (
        10, "basico",
        "Identifique a frase que expressa uma OPINIÃO, e não um mero fato objetivo:",
        "A preservação das florestas é o dever mais nobre e urgente da humanidade.",
        "A Floresta Amazônica possui a maior bacia hidrográfica do planeta Terra.",
        "O Brasil tem fronteiras terrestres com quase todos os países da América do Sul.",
        "A água potável congela a zero grau Celsius ao nível do mar na física.",
        "O ano bissexto possui trezentos e sessenta e seis dias no calendário gregoriano.",
        "Classificar a preservação como 'o dever mais nobre' envolve julgamento de valor, caracterizando uma opinião."
    ),
    (
        11, "basico",
        "Qual pronome ou pessoa do discurso é comum e legítimo no artigo de opinião?",
        "Primeira pessoa (eu/nós) ou terceira pessoa formal.",
        "Apenas segunda pessoa do plural em tom cerimonioso.",
        "Exclusivamente verbos defectivos sem sujeito expresso.",
        "Apenas pronomes de tratamento destinados à nobreza.",
        "Exclusivamente a forma pronominal recíproca passiva.",
        "O articulista pode assumir sua voz na 1ª pessoa ('acredito', 'defendemos') ou usar a 3ª pessoa para tom mais formal."
    ),
    (
        12, "basico",
        "O que significa 'contra-argumentar' em um debate ou artigo de opinião?",
        "Reconhecer e refutar pontos de vista contrários para fortalecer a própria tese.",
        "Agredir verbalmente quem discorda do ponto de vista do autor do texto.",
        "Concordar integralmente com o adversário e abandonar a sua tese inicial.",
        "Escrever palavras ilegíveis para confundir os leitores do artigo impresso.",
        "Eliminar todas as fontes de pesquisa citadas pelos outros articulistas.",
        "A contra-argumentação consiste em antecipar as objeções dos opositores e demonstrar sua inconsistência ou limitação."
    ),
    (
        13, "basico",
        "Qual argumento baseia-se na narração de um caso real e concreto para ilustrar a tese?",
        "Argumento por exemplificação.",
        "Argumento de autoridade clássica.",
        "Argumento estatístico percentual.",
        "Argumento de senso comum universal.",
        "Argumento por dedução geométrica.",
        "O argumento por exemplificação recorre a fatos históricos ou episódios reais para concretizar o raciocínio."
    ),
    (
        14, "basico",
        "Em 'Embora muitos critiquem o uso de telas, elas são vitais para o estudo', a oração com 'embora' é:",
        "Uma concessão argumentativa que antecede a tese.",
        "Uma conclusão indiscutível sobre a tecnologia.",
        "Uma causa física da fabricação de computadores.",
        "Um exemplo numérico extraído de uma pesquisa.",
        "Uma agressão direta aos leitores que discordam.",
        "A conjunção 'embora' introduz uma concessão tática: reconhece o ponto adverso para depois reafirmar sua posição."
    ),
    (
        15, "basico",
        "Qual é o papel dos operadores argumentativos como 'além disso', 'contudo' e 'portanto' no texto?",
        "Garantir a coesão sequencial e orientar o sentido da argumentação entre as frases.",
        "Substituir o uso de substantivos para reduzir a contagem de palavras do artigo.",
        "Inserir pontuação incorreta para tornar a leitura mais rápida e informal.",
        "Garantir que o texto de opinião seja aceito como uma notícia neutra de jornal.",
        "Eliminar a necessidade de o articulista assinar o artigo no final da folha.",
        "Os operadores argumentativos sinalizam as relações lógicas de soma, contraste e conclusão entre os parágrafos."
    ),
    (
        16, "basico",
        "Assinale a alternativa que apresenta uma falácia de generalização apressada:",
        "Conheci dois jovens preguiçosos; logo, toda a juventude atual é desinteressada.",
        "Segundo o IBGE, a população idosa brasileira vem crescendo nas últimas décadas.",
        "A prática de esportes fortalece a saúde cardiovascular segundo médicos do esporte.",
        "O investimento em saneamento básico reduz as internações hospitalares na cidade.",
        "A leitura de livros clássicos enriquece o domínio do vocabulário da língua portuguesa.",
        "Concluir que toda uma geração é preguiçosa com base em apenas dois indivíduos é generalização apressada."
    ),
    (
        17, "basico",
        "Em um artigo sobre preservação da água, citar a Organização Mundial da Saúde constitui:",
        "Argumento de autoridade institucional confiável.",
        "Argumento emocional sem respaldo na realidade fática.",
        "Tentativa desleal de coagir o leitor pela intimidação.",
        "Figura de linguagem baseada em hipérboles exageradas.",
        "Falha grave que invalida a fundamentação do articulista.",
        "Recorrer a órgãos globais como a OMS confere autoridade e credibilidade técnico-científica à argumentação."
    ),
    (
        18, "basico",
        "Qual título melhor expressa o posicionamento crítico de um artigo de opinião sobre mobilidade?",
        "Bicicletas nas cidades: uma urgência sustentável para o trânsito moderno.",
        "A história da invenção dos pneus de borracha no século dezenove na Europa.",
        "Lista com os preços médios das bicicletas nas lojas do comércio local.",
        "Fotografia colorida de ciclistas passeando pelo parque no domingo à tarde.",
        "Manual de instruções para a troca da corrente quebrada da bicicleta.",
        "O título 'uma urgência sustentável' explicita a tese e o engajamento opinativo do autor sobre o tema urbano."
    ),
    (
        19, "basico",
        "O que significa 'modalizar' o discurso em um texto opinativo?",
        "Graduar o grau de certeza, necessidade ou probabilidade das afirmações do autor.",
        "Inserir gírias regionais para disfarçar o desconhecimento sobre a matéria tratada.",
        "Copiar parágrafos inteiros de outros jornais sem citar as fontes originais.",
        "Eliminar todos os verbos no modo indicativo das orações coordenadas do texto.",
        "Traduzir o artigo para diferentes línguas estrangeiras no mesmo parágrafo.",
        "Modalizadores (como 'certamente', 'indiscutivelmente', 'é indispensável') revelam a atitude do autor perante o fato."
    ),
    (
        20, "basico",
        "Ao finalizar um artigo de opinião, qual postura ética deve orientar o articulista?",
        "Respeitar a dignidade humana, os direitos fundamentais e os preceitos democráticos.",
        "Propor medidas violentas e autoritárias contra as pessoas que pensam diferente.",
        "Desconsiderar a legislação vigente em busca de soluções populares imediatistas.",
        "Atacar a vida íntima de figuras públicas com o objetivo de desmoralizá-las no debate.",
        "Inventar números falsos para garantir que os leitores apoiem sua proposta final.",
        "A persuasão ética exige total respeito aos direitos humanos, à verdade fática e aos princípios da democracia."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "Analise o trecho: 'Dados do IBGE revelam que 80% dos lares têm acesso à internet; contudo, a inclusão digital exige letramento crítico'. O articulista utilizou:",
        "Dado estatístico seguido de contra-argumento adversativo delimitador.",
        "Citação de autoridade bíblica seguida de pedido de desculpas público.",
        "Generalização apressada que anula a validade da pesquisa governamental.",
        "Narrativa de ficção científica sobre o futuro das conexões de satélites.",
        "Opinião sem respaldo que ignora a realidade técnica dos provedores de rede.",
        "O autor combina a evidência estatística do IBGE com a ressalva crítica introduzida pelo conectivo 'contudo'."
    ),
    (
        22, "intermediario",
        "Qual é a função do operador argumentativo 'além disso' no início de um parágrafo de desenvolvimento?",
        "Somar um novo argumento consistente que reforça a tese defendida.",
        "Anunciar a desistência do articulista em relação à tese anterior.",
        "Concluir definitivamente o texto sem necessidade de propostas.",
        "Introduzir uma dúvida que destrói o argumento apresentado antes.",
        "Opôr duas realidades incompatíveis que geram um paradoxo lógico.",
        "'Além disso' opera como marcador de adição argumentativa, acumulando razões para sustentar a tese."
    ),
    (
        23, "intermediario",
        "Em 'Aquele cientista defende a vacinação, mas ele é antipático; logo, as vacinas são perigosas', temos a falácia:",
        "Ad hominem (ataque à pessoa do debatedor em vez de rebater suas ideias).",
        "De falsa causa, ligando dois eventos coincidentes sem qualquer nexo fático.",
        "Petição de princípio, repetindo a mesma conclusão nas premissas iniciais.",
        "Generalização estatística amparada em dados da vigilância sanitária nacional.",
        "Apelo à autoridade legítima que fortalece a credibilidade da medicina preventiva.",
        "Desqualificar a vacina acusando o cientista de antipatia é a clássica falácia 'ad hominem' (atacar a pessoa)."
    ),
    (
        24, "intermediario",
        "Diferencie o argumento de causa e consequência da mera correlação temporal acidental:",
        "A causa produz o efeito por nexo lógico real; a correlação temporal é mera coincidência no relógio.",
        "A causa exige números percentuais e a correlação temporal apoia-se em poemas líricos.",
        "A causa só ocorre em textos literários e a correlação temporal é exclusiva de leis jurídicas.",
        "Não existe distinção prática, sendo qualquer evento anterior considerado causa necessária.",
        "A causa expressa dúvida hipotética e a correlação temporal expressa uma ordem de imperativo.",
        "Para haver causalidade real, deve haver vínculo de determinação lógica entre o antecedente e o consequente."
    ),
    (
        25, "intermediario",
        "No trecho 'É indiscutível que a leitura transforma vidas', a palavra 'indiscutível' atua como:",
        "Modalizador de certeza absoluta que confere força afirmativa à tese.",
        "Advérbio de tempo que localiza a leitura nos primeiros anos da infância.",
        "Conjunção concessiva que relativiza o impacto dos livros na sociedade.",
        "Pronome indefinido que omite os nomes dos leitores beneficiados pela obra.",
        "Preposição acidental que liga o sujeito ao predicado nominal da oração.",
        "Modalizadores epistêmicos de certeza ('indiscutível', 'certamente') expressam a convicção segura do autor."
    ),
    (
        26, "intermediario",
        "Assinale a alternativa que apresenta uma proposta de intervenção social completa e ética para o problema do lixo:",
        "As prefeituras devem implantar a coleta seletiva e as escolas devem promover campanhas educativas de reciclagem.",
        "A população deve simplesmente parar de consumir qualquer produto industrializado no comércio.",
        "O governo deveria multar severamente todos os cidadãos sem fornecer recipientes adequados nas ruas.",
        "Os jovens deveriam abandonar os estudos para recolher resíduos sólidos nas rodovias estaduais.",
        "Não há solução possível para os resíduos urbanos, devendo as cidades conviver com a sujeira diária.",
        "A proposta viável e equilibrada combina ação do poder público (coleta seletiva) com conscientização pedagógica."
    ),
    (
        27, "intermediario",
        "Em 'Se o investimento em educação infantil continuar deficitário, o país colherá baixos índices de desenvolvimento', a estrutura é:",
        "Argumento por causa e efeito condicionado ao futuro.",
        "Citação de autoridade baseada em pareceres jurídicos.",
        "Exemplificação histórica da Grécia clássica arcaica.",
        "Falácia populista baseada em crenças populares antigas.",
        "Concessão que desqualifica a importância dos colégios.",
        "A frase constrói uma relação lógica de causa (baixo investimento) e consequência negativa no desenvolvimento futuro."
    ),
    (
        28, "intermediario",
        "Qual é o efeito de sentido ao empregar a primeira pessoa do plural ('precisamos agir', 'devemos mudar') em um artigo de opinião?",
        "Aproximar o articulista do leitor, criando cumplicidade e responsabilidade compartilhada pela causa.",
        "Demonstrar que o autor não tem opinião própria e depende do pensamento dos outros para escrever.",
        "Transferir a responsabilidade pelas soluções exclusivamente para os governantes do estado.",
        "Evitar que o artigo seja identificado como texto de opinião nos tribunais de justiça.",
        "Tornar o texto excessivamente técnico e inacessível para o leitor comum de jornais de bairro.",
        "O 'nós' inclusivo estabelece identificação cívica com o leitor, convocando a coletividade à reflexão e à ação."
    ),
    (
        29, "intermediario",
        "Assinale o trecho em que o articulista antecipa uma objeção contrária (estratégia de concessão):",
        "É verdade que a tecnologia facilita o acesso à informação, mas ela não substitui a reflexão crítica da leitura.",
        "A tecnologia revolucionou completamente as formas de comunicação entre as pessoas no século vinte e um.",
        "Todas as escolas devem proibir imediatamente qualquer aparelho eletrônico em suas dependências internas.",
        "Os jovens passam horas conectados às redes sociais jogando partidas de videogames de aventura.",
        "O primeiro computador pessoal foi lançado nos Estados Unidos na década de setenta do século passado.",
        "'É verdade que...' reconhece o benefício da tecnologia para, com o 'mas', demarcar a necessidade de reflexão crítica."
    ),
    (
        30, "intermediario",
        "Em 'A poluição sonora urbana atinge índices alarmantes; segundo a OMS, o ruído excessivo eleva o estresse', temos:",
        "Argumento de fato fático reforçado por argumento de autoridade médica internacional.",
        "Dois exemplos fictícios extraídos de obras literárias de autores contemporâneos.",
        "Uma dedução puramente matemática que ignora a biologia e a psicologia humanas.",
        "Um caso de ironia sutil que busca divertir o leitor com os barulhos das avenidas.",
        "Uma falácia de falso dilema que divide a cidade em apenas dois grupos sociais.",
        "O autor inicia com o fato objetivo do barulho e ancora a gravidade citando a Organização Mundial da Saúde."
    ),
    (
        31, "intermediario",
        "Qual falácia argumentativa consiste em apresentar apenas duas opções extremas, ignorando alternativas intermediárias?",
        "Falso dilema (ou falsa divisão).",
        "Ataque pessoal (argumento ad hominem).",
        "Apelo à tradição imutável do passado.",
        "Generalização de evidências singulares.",
        "Causa falsa por sequência cronológica.",
        "O falso dilema reduz arbitrariamente uma realidade complexa a apenas dois extremos opostos ('ou faz X ou tudo estará perdido')."
    ),
    (
        32, "intermediario",
        "No trecho 'Em primeiro lugar... por outro lado... por fim...', os conectivos atuam para:",
        "Organizar a progressão temática e hierarquizar as etapas do raciocínio argumentativo.",
        "Inverter a ordem sintática das orações subordinadas adjetivas restritivas do artigo.",
        "Eliminar a necessidade de o leitor compreender os conceitos debatidos na introdução.",
        "Indicar que os argumentos são irrelevantes e contraditórios entre si no texto dissertativo.",
        "Transformar o artigo de opinião em um roteiro teatral com divisão de atos e cenas.",
        "Os operadores de ordenação organizam a arquitetura lógica do texto, guiando o leitor pelas fases da demonstração."
    ),
    (
        33, "intermediario",
        "Assinale a alternativa que apresenta uma TESE clara e defensável sobre a leitura na adolescência:",
        "O hábito de ler obras literárias na juventude é determinante para o desenvolvimento da empatia e do senso crítico.",
        "Muitos livros possuem capas coloridas e são comercializados em livrarias de grandes shoppings centers.",
        "A invenção da imprensa por Gutenberg ocorreu na Europa na transição para a Idade Moderna ocidental.",
        "Os estudantes costumam frequentar as aulas de língua portuguesa quatro vezes por semana no colégio.",
        "Existem bibliotecas escolares que contam com acervo variado de contos policiais e dicionários clássicos.",
        "Apenas a primeira opção expressa uma tese clara (defesa do hábito de ler como formador de empatia e senso crítico)."
    ),
    (
        34, "intermediario",
        "Em 'O projeto de lei foi aprovado porque atende às aspirações populares', a relação lógica é de:",
        "Causa e efeito entre a aprovação legislativa e a legitimidade das demandas sociais.",
        "Contraste radical entre a conduta dos parlamentares e os anseios da população local.",
        "Tempo cronológico marcando o momento exato em que a votação ocorreu no plenário.",
        "Condição hipotética que exige a assinatura imediata do presidente da câmara municipal.",
        "Proporcionalidade entre o número de eleitores e a quantidade de leis promulgadas anualmente.",
        "A conjunção 'porque' fundamenta a causa legítima que determinou a aprovação do projeto de lei."
    ),
    (
        35, "intermediario",
        "Qual estratégia retórica confere credibilidade ética ao articulista que debate temas polêmicos?",
        "Fundamentar suas teses em dados científicos verificáveis e respeitar a diversidade de opiniões.",
        "Usar letras garrafais e palavras ofensivas para intimidar quem pensa de modo divergente.",
        "Distorcer os números de relatórios oficiais para garantir que sua tese pareça vitoriosa.",
        "Ocultar sua autoria e publicar o texto sem assinatura para fugir da responsabilidade cívica.",
        "Negar a existência de leis fundamentadas na Constituição Federal e nos tratados internacionais.",
        "A credibilidade ética constrói-se pela fundamentação rigorosa, transparência de dados e respeito ao debate democrático."
    ),
    (
        36, "intermediario",
        "No período 'Não basta criar leis rigorosas; é essencial que haja fiscalização eficiente e contínua', o autor defende que:",
        "A eficácia da legislação depende da aplicação prática e da fiscalização no mundo real.",
        "As leis são totalmente inúteis e deveriam ser sumariamente revogadas pelo parlamento.",
        "A fiscalização pública dispensa a existência de normas escritas aprovadas pela sociedade.",
        "O rigor das penalidades impede qualquer tipo de transgressão no trânsito da cidade.",
        "Os cidadãos devem fiscalizar os vizinhos sem a interferência dos órgãos oficiais do estado.",
        "O ponto de vista contrapõe a letra morta da lei à necessidade indispensável da fiscalização operacional contínua."
    ),
    (
        37, "intermediario",
        "Identifique o tipo de argumento presente em 'A história comprova que o diálogo sempre foi mais eficaz que a guerra nas crises':",
        "Argumento por evidência histórica e experiência humana acumulada.",
        "Argumento por citação literal de autoridade com uso de aspas duplas.",
        "Falácia do apelo à força militar em conjunturas geopolíticas tensas.",
        "Dedução geométrica cartesiana aplicada aos acordos de cooperação internacional.",
        "Opinião isolada sem qualquer correspondência com fatos do passado diplomático.",
        "Recorrer às lições documentadas da história mundial constitui consistente argumento por evidência histórica."
    ),
    (
        38, "intermediario",
        "Em 'Talvez seja o momento de repensar nossos hábitos de consumo', o modalizador 'talvez' produz efeito de:",
        "Atenuação e polidez, convidando o leitor à reflexão sem impor uma ordem autoritária.",
        "Dúvida dramática que desvaloriza a relevância do debate sobre sustentabilidade ecológica.",
        "Incerteza do autor que confessa desconhecer o impacto dos resíduos plásticos na natureza.",
        "Ironia cáustica voltada a ridicularizar os ambientalistas que promovem a reciclagem de lixo.",
        "Erro gramatical que quebra a concordância no modo subjuntivo da oração subordinada.",
        "O advérbio 'talvez' modaliza o enunciado com delicadeza reflexiva, convidando à mudança de atitude sem imposição rígida."
    ),
    (
        39, "intermediario",
        "Qual é a falácia conhecida como 'apelo à tradição' (argumentum ad antiquitatem)?",
        "Defender que algo é correto ou bom unicamente porque sempre foi feito dessa forma no passado.",
        "Afirmar que uma tese é verdadeira porque a maioria das pessoas do bairro votou a favor dela.",
        "Atacar a moral e a família do adversário para desviar o foco da discussão política municipal.",
        "Exagerar as consequências de uma ação até limites absurdos e desprovidos de plausibilidade.",
        "Citar dados estatísticos oficiais do governo como se fossem opiniões pessoais do articulista.",
        "A falácia da tradição sustenta que o costume passado valida automaticamente uma conduta, impedindo o progresso moral."
    ),
    (
        40, "intermediario",
        "Em 'Diante do exposto, torna-se imperativo investir na qualificação dos educadores', a expressão 'diante do exposto' é:",
        "Operador argumentativo de síntese e conclusão que retoma os dados demonstrados anteriormente.",
        "Conectivo adversativo que quebra a coerência lógica estabelecida nos parágrafos de introdução.",
        "Locução temporal que restringe a aplicação das verbas escolares apenas ao primeiro trimestre letivo.",
        "Pronome demonstrativo neutro que exerce papel de sujeito paciente na voz passiva analítica.",
        "Marcador de hipótese irreal que anula a necessidade de recursos orçamentários para o ensino.",
        "'Diante do exposto' fecha o ciclo argumentativo, conectando as conclusões às evidências apresentadas no desenvolvimento."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise a estrutura argumentativa do trecho: 'Embora o agronegócio gere divisas para o país, a destruição de biomas ameaça o abastecimento hídrico; logo, a sustentabilidade é condição indispensável para a própria economia'.",
        "O autor emprega concessão tática para valorizar a economia e, em seguida, introduz argumento ecológico de causa e efeito que sustenta a tese conclusiva.",
        "O trecho constrói um paradoxo insolúvel que impede qualquer reconciliação entre produção agropecuária e preservação dos recursos naturais.",
        "A argumentação fundamenta-se exclusivamente em autoridade religiosa tradicional que condena a exploração comercial dos recursos da terra.",
        "Trata-se de uma falácia ad hominem que ataca pessoalmente os produtores rurais sem apresentar justificativas ecológicas consistentes.",
        "A oração final expressa uma hipótese irreal desprovida de nexo com a tese apresentada na introdução do artigo jornalístico.",
        "A argumentação move-se com precisão lógica e persuasiva.\n- **Etapa 1:** A concessão com 'embora' reconhece a relevância econômica imediata, desarmando a objeção de setores produtivos.\n- **Etapa 2:** O argumento de causa (destruição ameaça água) fundamenta a dedução conclusiva com 'logo': sustentabilidade é pré-requisito econômico."
    ),
    (
        42, "dificil",
        "No debate sobre inteligência artificial nas escolas, qual formulação articula contra-argumentação e defesa ética no padrão culto?",
        "Embora ferramentas digitais agilizem tarefas mecânicas, o julgamento ético e a sensibilidade humana permanecem insubstituíveis na formação cidadã.",
        "A tecnologia digital deve ser sumariamente banida das instituições educacionais para evitar a contaminação do pensamento dos jovens estudantes.",
        "Todos os professores que rejeitam o uso irrestrito da inteligência artificial são retrógrados e ignoram os avanços da sociedade contemporânea.",
        "A inteligência artificial resolveu integralmente todos os problemas pedagógicos das redes escolares públicas e privadas do território nacional.",
        "A leitura de livros impressos é um hábito anacrônico que deve ser abandonado em favor de resumos automatizados gerados por aplicativos.",
        "A formulação ponderada equilibra o avanço tecnológico com o valor ético humano.\n- **Etapa 1:** A oração concessiva ('Embora agilizem...') admite os benefícios práticos da ferramenta sem endeusá-la.\n- **Etapa 2:** A oração principal firma a tese de que o julgamento crítico e a empatia humana são o núcleo insubstituível da educação."
    ),
    (
        43, "dificil",
        "Avalie o impacto da falácia do 'espantalho' (straw man) em artigos de opinião que abordam debates sociais:",
        "Distorce e caricatura a tese do oponente para torná-la fácil de refutar, fugindo do debate leal e consistente dos argumentos reais.",
        "Consiste na citação de estatísticas verdadeiras retiradas de censos demográficos oficiais para comprovar a tese do articulista.",
        "Expressa uma figura de linguagem baseada em metáforas agrícolas que valorizam a vida no campo perante o ritmo das capitais.",
        "Constitui um recurso de polidez retórica que elogia as virtudes do oponente antes de apresentar as conclusões da pesquisa escolar.",
        "Representa uma técnica científica de amostragem populacional utilizada para mapear os índices de analfabetismo digital.",
        "A falácia do espantalho desrespeita as regras do debate honesto.\n- **Etapa 1:** Em vez de enfrentar o argumento autêntico do adversário, o debatedor cria uma versão frágil, exagerada ou caricata dele.\n- **Etapa 2:** Ao derrubar essa versão falsa (o 'espantalho'), finge ter vencido o debate, evitando os argumentos reais e consistentes."
    ),
    (
        44, "dificil",
        "Em um artigo sobre liberdade de expressão nas redes, o articulista afirma: 'O direito de manifestação não confere licença para a calúnia e a desinformação criminosa'. Ele sustenta a tese recorrendo a:",
        "Argumento por princípio jurídico e demarcação de limites constitucionais à luz dos direitos fundamentais.",
        "Narrativa de ficção policial que dramatiza a perseguição de criminosos cibernéticos pela polícia federal.",
        "Generalização apressada que pretende censurar preventivamente todas as postagens feitas em aplicativos de mensagens.",
        "Ironia sarcástica com o propósito de entreter o público leitor de colunas de fofocas de celebridades digitais.",
        "Eufemismo burocrático destinado a suavizar os crimes contra a honra praticados no ambiente escolar virtual.",
        "A argumentação alinha-se ao ordenamento constitucional das democracias.\n- **Etapa 1:** A premissa reconhece a liberdade de manifestação como direito fundamental sagrado.\n- **Etapa 2:** O articulista delimita eticamente esse direito demonstrando que ele encontra fronteiras intransponíveis nos direitos alheios e na verdade."
    ),
    (
        45, "dificil",
        "Analise a progressão argumentativa em: 'Em primeiro lugar, a vacina protege o indivíduo; além disso, bloqueia a transmissão coletiva; por conseguinte, a imunização é um pacto de cidadania'. Os operadores cumprem a função de:",
        "Hierarquizar a demonstração, somar uma evidência de saúde pública e deduzir a tese final de responsabilidade ética.",
        "Quebrar a harmonia temporal entre os parágrafos dissertativos com a finalidade de provocar perplexidade no auditório.",
        "Inverter a ordem sintática da oração subordinada substantive subjetiva para destacar os custos orçamentários das doses.",
        "Introduzir uma dúvida insolúvel sobre a eficácia biológica dos imunizantes aprovados pelas agências reguladoras de saúde.",
        "Eliminar a necessidade de fundamentação científica mediante o emprego reiterado de figuras de linguagem populares.",
        "A coesão sequencial tece uma cadeia argumentativa impecável.\n- **Etapa 1:** 'Em primeiro lugar' e 'além disso' ordenam e acumulam duas evidências biológicas incontestáveis (proteção individual e coletiva).\n- **Etapa 2:** 'Por conseguinte' extrai dessas premissas a conclusão ética irrefutável: vacinar-se é compromisso cívico compartilhado."
    ),
    (
        46, "dificil",
        "No fragmento 'Se permitirmos a destruição de uma única espécie, amanhã todos os ecossistemas do planeta entrarão em colapso total', identifica-se a falácia de:",
        "Bola de neve (ou declive escorregadio), por encadear consequências catastróficas desproporcionais sem comprovação causal.",
        "Ataque pessoal à moral dos biólogos e conservacionistas que atuam nos parques nacionais da Amazônia.",
        "Apelo à autoridade legítima respaldado em relatórios da conferência do clima das Nações Unidas sobre espécies ameaçadas.",
        "Falso dilema que obriga a sociedade a escolher entre a industrialização pesada e a sobrevivência das florestas.",
        "Petição de princípio que repete as mesmas premissas científicas nas orações subordinadas adjetivas restritivas.",
        "O declive escorregadio projeta o apocalipse sem mediação fática.\n- **Etapa 1:** Embora a perda de biodiversidade seja grave, a perda de um único organismo não gera matematicamente o fim instantâneo do planeta.\n- **Etapa 2:** O exagero em cadeia sem comprovação da causalidade intermediária caracteriza a falácia da bola de neve (slippery slope)."
    ),
    (
        47, "dificil",
        "Identifique a proposta de intervenção social que atende rigorosamente aos critérios de clareza, exequibilidade, agente, ação e finalidade cidadã:",
        "O Ministério da Educação, em parceria com os municípios, deve capacitar os docentes em letramento digital crítico a fim de orientar os estudantes contra fake news.",
        "A sociedade inteira precisa mudar seus sentimentos profundos para que o planeta Terra se torne um paraíso de harmonia cósmica absoluta.",
        "As pessoas deveriam ser proibidas de acessar a internet durante os finais de semana para garantir a preservação da saúde psicológica familiar.",
        "Os governantes deveriam aprovar uma lei mágica que eliminasse instantaneamente todos os problemas econômicos do território brasileiro.",
        "Os pais devem confiscar os celulares dos filhos por tempo indeterminado sempre que eles apresentarem notas baixas na escola.",
        "A proposta atende aos cinco elementos estruturantes de uma intervenção responsável.\n- **Etapa 1:** Aponta com precisão o agente institucional competente (MEC/municípios) e a ação concreta exequível (capacitação docente em letramento digital).\n- **Etapa 2:** Delimita o meio de execução e a finalidade cívica clara e positiva: instrumentalizar os jovens contra a desinformação."
    ),
    (
        48, "dificil",
        "Em 'A juventude não pode ser reduzida a consumidores passivos de algoritmos; é mister formá-la como sujeitos críticos da cultura digital', a tese sustenta que:",
        "A educação digital deve emancipar o jovem como cidadão autônomo, superando a mera submissão ao consumo comercial orientado por redes.",
        "Os jovens devem se afastar totalmente do ecossistema digital para evitar a influência de corporações estrangeiras de tecnologia.",
        "Os algoritmos das redes sociais são ferramentas perfeitas e neutras que dispensam qualquer mediação pedagógica ou análise ética.",
        "A formação crítica é uma habilidade inata dos seres humanos que não necessita de programas escolares formais na área de informática.",
        "O comércio eletrônico deve ser a principal disciplina curricular das escolas de ensino fundamental para estimular o empreendedorismo.",
        "O articulista formula uma tese emancipatória no campo dos direitos digitais.\n- **Etapa 1:** O texto recusa a redução utilitária do adolescente a mero alvo de mercado algorítmico.\n- **Etapa 2:** Propõe a educação emancipatória, capacitando o jovem como protagonista crítico e autônomo da cultura digital contemporânea."
    ),
    (
        49, "dificil",
        "Analise o emprego dos modalizadores em: 'É provável que as temperaturas subam; portanto, é imperativo que as cidades adotem planos de arborização urbana'. Os termos denotam:",
        "Probabilidade científica nas premissas e necessidade mandatória urgente na conclusão de intervenção pública.",
        "Dúvida absoluta sobre a física atmosférica e desistência total das autoridades municipais em relação ao urbanismo.",
        "Certeza indiscutível de que as árvores urbanas são capazes de eliminar sozinhas todos os gases de efeito estufa da Terra.",
        "Tentativa de confundir o eleitorado local com promessas ecológicas inviáveis antes das eleições para a prefeitura municipal.",
        "Incoerência semântica provocada pela combinação indevida de verbos no pretérito com advérbios de intensidade no futuro.",
        "A modulação do discurso combina o diagnóstico prudente com a ação resolutiva.\n- **Etapa 1:** 'É provável' modaliza a projeção meteorológica com base em modelos probabilísticos consistentes.\n- **Etapa 2:** 'É imperativo' eleva o tom para a categoria de necessidade inadiável, exigindo políticas públicas de adaptação urbana."
    ),
    (
        50, "dificil",
        "No fragmento 'Defender a censura sob o pretexto de proteger a harmonia social é abrir as portas para o arbítrio e a opressão', o articulista combate:",
        "A relativização de direitos fundamentais em favor de justificativas autoritárias de controle da esfera pública.",
        "A existência de tribunais de justiça encarregados de punir calúnias e difamações veiculadas na imprensa tradicional.",
        "O direito de os cidadãos se manifestarem pacificamente nas praças públicas em favor de reformas administrativas municipais.",
        "O papel mediador dos professores de história na discussão de momentos históricos autoritários do passado nacional.",
        "A publicação de matérias de jornal que investigam casos de corrupção envolvendo autoridades do governo federal.",
        "A argumentação apoia-se no valor inegociável da liberdade democrática.\n- **Etapa 1:** Desmascara a armadilha retórica que tenta legitimar a censura sob a máscara benévola de 'harmonia'.\n- **Etapa 2:** Demonstra que suprimir a liberdade de crítica fragiliza as instituições democráticas, abrindo caminho para o autoritarismo."
    ),
    (
        51, "dificil",
        "Avalie a coerência argumentativa: 'Todos os estudos comprovam os benefícios da merenda escolar nutritiva; contudo, ela deve ser mantida com alimentos frescos da agricultura familiar'. O articulista:",
        "Deveria ter empregado um conectivo aditivo ou conclusivo ('portanto/além disso'), pois 'contudo' introduz oposição onde há continuidade lógica de valor.",
        "Empregou perfeitamente o conectivo 'contudo' para demonstrar que a agricultura familiar é contrária à qualidade nutricional da alimentação.",
        "Deveria substituir a conjunção por um conectivo de valor temporal para indicar que as refeições ocorrem apenas durante o horário de almoço.",
        "Estruturou um paradoxo poético que tem como objetivo primordial divertir a equipe de nutricionistas da secretaria de educação.",
        "Comprovou que a merenda escolar é um gasto financeiro desnecessário que compromete o orçamento destinado aos livros didáticos.",
        "Há uma inadequação coesiva no emprego do conectivo adversativo.\n- **Etapa 1:** A primeira oração elogia a merenda e a segunda propõe fortalecê-la com agricultura familiar (ideias complementares e harmônicas).\n- **Etapa 2:** O uso de 'contudo' gera uma falsa ideia de atrito; a relação exigia conectivo conclusivo ('logo/portanto') ou aditivo ('além disso')."
    ),
    (
        52, "dificil",
        "Em 'A história da ciência ensina que o erro metodológico não é um fracasso definitivo, mas um degrau indispensável para a descoberta da verdade', o recurso é:",
        "Ressignificação conceitual fundamentada em antítese e argumento por evidência histórica da ciência.",
        "Hipérbole descritiva sobre a quantidade de experimentos laboratoriais descartados pelos pesquisadores modernos.",
        "Ironia sarcástica que ridiculariza as teorias químicas desenvolvidas por cientistas dos séculos passados.",
        "Eufemismo que busca encobrir a incompetência técnica de laboratórios farmacêuticos em crises sanitárias.",
        "Anacoluto em que o substantivo método perde o vínculo sintático com a oração subordinada adjetiva restritiva.",
        "A argumentação reelabora o significado do erro no método investigativo.\n- **Etapa 1:** Contrapõe antiteticamente 'fracasso definitivo' e 'degrau indispensável', desfazendo a visão punitiva do equívoco.\n- **Etapa 2:** Fundamenta-se na história da ciência para valorizar o processo de retificação experimental como motor da descoberta."
    ),
    (
        53, "dificil",
        "No trecho 'Se a cidade for pensada apenas para automóveis, as pessoas serão empurradas para as margens da vida comunitária', o autor formula:",
        "Uma tese humanista de urbanismo articulada por argumento condicional de causa e exclusão social.",
        "Uma apologia irrestrita à indústria automotiva como principal motor de crescimento da economia moderna.",
        "Um elogio formal aos engenheiros de tráfego que priorizam vias expressas em áreas residenciais antigas.",
        "Um paradoxo insolúvel que demonstra a impossibilidade matemática de construir calçadas para pedestres.",
        "Uma falácia ad hominem que desqualifica os motoristas de aplicativos de transporte de passageiros.",
        "A argumentação critica o modelo rodoviarista de planejamento urbano.\n- **Etapa 1:** Aponta a causa do problema: o planejamento urbano focado com exclusividade em veículos individuais motorizados.\n- **Etapa 2:** Demonstra a consequência desumanizadora: o isolamento dos pedestres e a precarização dos espaços públicos coletivos."
    ),
    (
        54, "dificil",
        "Identifique o tipo de argumento que sustenta a frase: 'O Estatuto da Criança e do Adolescente determina a absoluta prioridade na garantia de direitos fundamentais à juventude':",
        "Argumento por princípio normativo e legal de base constitucional e estatutária.",
        "Argumento de senso comum fundamentado em provérbios populares de sabedoria ancestral.",
        "Argumento por analogia entre as fases biológicas do desenvolvimento animal e humano.",
        "Falácia populista voltada a obter vantagens tributárias para organizações não governamentais.",
        "Exemplificação ficcional inspirada em personagens infantis de contos de fadas tradicionais.",
        "Invocar a legislação protetiva confere respaldo jurídico irrefutável.\n- **Etapa 1:** O ECA é uma lei federal (Lei 8.069/1990) que regulamenta o art. 227 da Constituição Brasileira.\n- **Etapa 2:** Citar seus preceitos categóricos configura argumento baseado em princípios legais e normativos vinculantes."
    ),
    (
        55, "dificil",
        "Em 'A empatia não é uma virtude decorativa, mas a ferramenta essencial para desarmar a polarização odiosa', o autor mobiliza:",
        "Definição conceitual e antítese para elevar a empatia à condição de competência cidadã e política indispensável.",
        "Eufemismo diplomático para suavizar a atuação de grupos radicais em redes sociais durante o período eleitoral.",
        "Ironia bem-humorada com a intenção de divertir o público de debates televisivos em horário nobre.",
        "Generalização estatística sem respaldo em pesquisas sociológicas sobre o comportamento das massas urbanas.",
        "Falácia do falso dilema que obriga o leitor a escolher entre a amizade familiar e a militância partidária.",
        "O texto resgata a dimensão ativa e prática da empatia social.\n- **Etapa 1:** Desmistifica a visão ingênua da empatia como mero enfeite moral ('virtude decorativa').\n- **Etapa 2:** Afirma seu valor operativo como ferramenta indispensável de convivência democrática e mediação de conflitos."
    ),
    (
        56, "dificil",
        "Avalie a estratégia de contra-argumentação em: 'Alguns afirmam que a preservação encarece os produtos; contudo, ignoram que as perdas climáticas geram custos infinitamente maiores para a sociedade'. O articulista:",
        "Desmonta o argumento econômico de curto prazo do opositor demonstrando que os prejuízos ecológicos de longo prazo são muito mais devastadores.",
        "Concorda integralmente com a premissa de que a proteção ambiental deve ser suspensa em períodos de inflação elevada.",
        "Comete a falácia ad hominem ao acusar todos os empresários industriais de falta de conhecimento sobre matemática contábil.",
        "Utiliza uma hipérbole poética sem relevância fática para desqualificar o comércio internacional de matérias-primas.",
        "Abandona a tese ecológica inicial e passa a defender a supressão de impostos sobre produtos da cesta básica.",
        "A contra-argumentação opera por superação lógica do cálculo econômico.\n- **Etapa 1:** Assume a alegação adversária (o custo da preservação) e expõe sua miopia temporal de curto prazo.\n- **Etapa 2:** Demonstra que a inação climática cobra um preço financeiro e humano incomensuravelmente superior da coletividade."
    ),
    (
        57, "dificil",
        "No período 'Investir no saneamento é investir na dignidade; afinal, água limpa é a primeira e mais eficaz vacina contra as enfermidades infantis', temos:",
        "Metáfora argumentativa e fundamentação de causa e efeito entre saúde preventiva e infraestrutura básica.",
        "Falsa analogia biológica que pretende substituir a imunização médica oficial por consumo de água mineral engarrafada.",
        "Paradoxo sanitário que impede os médicos pediatras de diagnosticarem enfermidades infecciosas nos postos de saúde.",
        "Anacoluto em que o substantivo dignidade perde o vínculo morfossintático com o predicativo verbal da oração.",
        "Citação de autoridade eclesiástica que condena o uso de medicamentos químicos no tratamento de crianças febris.",
        "A metáfora da água como vacina sintetiza a eficácia da medicina preventiva.\n- **Etapa 1:** A oração estabelece vínculo causal direto: saneamento e água limpa barram o surgimento de patógenos.\n- **Etapa 2:** A metáfora 'água limpa é a primeira vacina' traduz com expressividade a dignidade do investimento em saúde pública."
    ),
    (
        58, "dificil",
        "Assinale a alternativa em que a formulação da tese atende perfeitamente ao gênero artigo de opinião, evitando o tom neutro da notícia:",
        "É inaceitável que o desperdício de alimentos coexista com a insegurança alimentar; combater essa contradição é uma urgência ética e política indeclinável.",
        "O relatório divulgado nesta manhã pelo ministério apontou que vinte toneladas de grãos foram colhidas na região centro-oeste do país.",
        "A feira livre do bairro funciona todos os sábados a partir das seis horas da manhã oferecendo verduras e legumes de pequenos produtores.",
        "O caminhão de transporte de frutas sofreu uma avaria mecânica na rodovia e o tráfego de veículos permaneceu lento durante duas horas.",
        "O tomate é um fruto originário das Américas que passou a ser amplamente cultivado na culinária mediterrânea a partir do século dezesseis.",
        "A primeira formulação traz marcas inequívocas de posicionamento opinativo ('inaceitável', 'urgência ética indeclinável').\n- **Etapa 1:** Textos informativos apenas relatam ocorrências factuais sem assumir julgamentos de valor sobre o mundo.\n- **Etapa 2:** A tese opinativa exige engajamento crítico, avaliação moral e proposição transformadora perante o problema focado."
    ),
    (
        59, "dificil",
        "Em 'A escola não deve ser um museu de informações mortas, mas um laboratório vivo de cidadania e reflexão', a eficácia argumentativa resulta de:",
        "Oposição metafórica contrastiva que redefine o papel pedagógico e social da instituição escolar na democracia.",
        "Ironia cáustica voltada a ridicularizar o trabalho dos museólogos e conservadores de patrimônios históricos nacionais.",
        "Eufemismo burocrático destinado a justificar a falta de computadores e internet de alta velocidade nos colégios públicos.",
        "Falácia do declive escorregadio que prevê o fechamento de todas as bibliotecas escolares no próximo ano letivo.",
        "Zeugma múltiplo de substantivos coletivos que impede a identificação das disciplinas curriculares do ensino fundamental.",
        "A estrutura antitética mobiliza imagens de grande poder persuasivo.\n- **Etapa 1:** Recusa a metáfora do 'museu de informações mortas' (ensino conteudista, passivo e descolado da vida).\n- **Etapa 2:** Projeta a metáfora do 'laboratório vivo de cidadania' (aprendizagem ativa, crítica, participativa e transformadora)."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a arquitetura do artigo de opinião e os princípios da persuasão ética na esfera pública:",
        "O artigo de opinião articula tese, desenvolvimento fundamentado e conclusão propositiva; a persuasão ética subordina o convencimento ao respeito à dignidade humana e aos fatos verificáveis.",
        "O articulista tem licença poética para forjar dados estatísticos e atacar adversários, visto que o gênero prioriza a vitória no debate sobre a verdade empírica.",
        "A estrutura dissertativa dispensa a presença de operadores argumentativos, pois o encadeamento de ideias deve ser intuitivo e livre de normas de coesão formal.",
        "O artigo de opinião deve obrigatoriamente evitar a contra-argumentação para não dar visibilidade pública aos pontos de vista divergentes dos oponentes.",
        "A tese deve ser mantida oculta até a última linha da conclusão para criar um clímax de suspense típico das narrativas de ficção policial e enigma.",
        "A afirmativa resume com perfeição teórica a identidade e a deontologia do gênero.\n- **Etapa 1:** A espinha dorsal do texto opinativo repousa no encadeamento de tese, evidências multivariadas e desfecho reflexivo/propositivo.\n- **Etapa 2:** A persuasão ética recusa falácias e difamações, orientando o debate democrático com base na verdade fática e nos direitos humanos."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP03, EF89LP03, EF89LP04 | dificuldade: {dif} | objeto: O Artigo de Opinião: Estrutura Dissertativo-Argumentativa e Persuasão Ética -->\n"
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

print("temp_draft.md gravado com sucesso para o Cap 09!")

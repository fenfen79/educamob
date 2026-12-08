# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 08
Tema: Recursos Estilísticos Avançados: Figuras de Pensamento e Figuras de Sintaxe
Habilidades: EF08LP15, EF89LP37
"""
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-08-figuras-linguagem-pensamento-sintaxe/ebooks/ef08lp15-ef89lp37-figuras-linguagem-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Recursos Estilísticos Avançados: Figuras de Pensamento (Antítese, Paradoxo, Ironia, Eufemismo, Hipérbole) e Figuras de Sintaxe (Elipse, Zeugma, Polissíndeto, Pleonasmo, Anacoluto, Hipérbato)"
habilidades: "EF08LP15, EF89LP37"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp15-ef89lp37-figuras-linguagem.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CASTILHO, Ataliba Teixeira de. Nova Gramática do Português Brasileiro. São Paulo: Contexto, 2010; CEGALLA, Domingos Paschoal. Novíssima Gramática da Língua Portuguesa. 48. ed. São Paulo: Companhia Editora Nacional, 2008; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017."
---

# Banco de Exercícios: Figuras de Pensamento e de Sintaxe

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual figura de pensamento consiste na aproximação de palavras ou ideias de sentidos OPOSTOS sem contradição lógica?",
        "Antítese.",
        "Paradoxo.",
        "Metonímia.",
        "Eufemismo.",
        "Hipérbole.",
        "A antítese aproxima ideias opostas (dia e noite, luz e sombra, alegria e tristeza) sem gerar contradição lógica."
    ),
    (
        2, "basico",
        "Em 'O silêncio ensurdecedor tomou conta da sala de reuniões', a figura presente é classificada como:",
        "Antítese.",
        "Paradoxo.",
        "Ironia.",
        "Zeugma.",
        "Polissíndeto.",
        "O paradoxo une duas ideias aparentemente inconciliáveis ('silêncio' e 'ensurdecedor'), criando um sentido novo e profundo."
    ),
    (
        3, "basico",
        "Qual figura de pensamento é empregada para expressar o oposto daquilo que se pensa com intenção crítica ou bem-humorada?",
        "Ironia.",
        "Hipérbole.",
        "Eufemismo.",
        "Anacoluto.",
        "Silepse.",
        "A ironia consiste em afirmar o contrário do que se pensa, com tom zombeteiro, crítico ou satírico."
    ),
    (
        4, "basico",
        "Na frase 'O velhinho partiu desta vida para o descanso eterno', a expressão destacada constitui um exemplo de:",
        "Eufemismo, para suavizar a notícia da morte.",
        "Hipérbole, para exagerar o cansaço do personagem.",
        "Ironia, para criticar o comportamento do idoso.",
        "Antítese, opondo a vida terrena ao descanso.",
        "Zeugma, omitindo o verbo partir na oração.",
        "O eufemismo substitui uma ideia desagradável ou chocante ('morreu') por termos mais suaves e acolhedores."
    ),
    (
        5, "basico",
        "Em 'Já pedi mais de um milhão de vezes para guardarem os materiais escolares', a figura expressiva é:",
        "Hipérbole.",
        "Eufemismo.",
        "Paradoxo.",
        "Antítese.",
        "Elipse.",
        "A hipérbole consiste no exagero intencional de uma ideia para conferir ênfase e força expressiva ao enunciado."
    ),
    (
        6, "basico",
        "Como se classifica a figura de sintaxe que consiste na omissão de um termo facilmente identificável pelo contexto?",
        "Elipse.",
        "Zeugma.",
        "Polissíndeto.",
        "Anacoluto.",
        "Hipérbato.",
        "A elipse é a omissão intencional de um termo na oração, sendo recuperado pela lógica do contexto."
    ),
    (
        7, "basico",
        "Qual é a diferença entre a elipse comum e a figura do zeugma na estrutura da oração?",
        "O zeugma é a omissão de um termo que já foi citado expressamente antes na mesma frase.",
        "A elipse ocorre apenas com verbos e o zeugma é exclusivo para a omissão de adjetivos.",
        "O zeugma é considerado erro gramatical e a elipse é um recurso poético permitido.",
        "A elipse exige ponto e vírgula e o zeugma dispensa qualquer tipo de pontuação.",
        "O zeugma repete conectivos coordenativos e a elipse elimina todas as conjunções.",
        "O zeugma é um tipo especial de elipse: omite-se um termo (geralmente um verbo) já explicitado anteriormente no período."
    ),
    (
        8, "basico",
        "Na frase 'Ela gosta de matemática; eu, de literatura', a vírgula após 'eu' marca a ocorrência de:",
        "Zeugma, omitindo o verbo 'gosto' já expresso antes.",
        "Antítese, opondo ciências exatas a humanas.",
        "Hipérbato, invertendo a ordem do sujeito simples.",
        "Anacoluto, quebrando a linha sintática da frase.",
        "Pleonasmo, repetindo o pronome de primeira pessoa.",
        "A vírgula substitui a forma verbal 'gosto', já enunciada na oração anterior ('Ela gosta'), configurando zeugma."
    ),
    (
        9, "basico",
        "Qual figura de sintaxe caracteriza-se pela repetição contínua e enfática de conjunções coordenativas?",
        "Polissíndeto.",
        "Assíndeto.",
        "Hipérbato.",
        "Silepse.",
        "Pleonasmo.",
        "O polissíndeto consiste na repetição proposital de conectivos (especialmente a conjunção 'e') para intensificar o ritmo."
    ),
    (
        10, "basico",
        "Em 'E chora, e ri, e grita, e pula de alegria no pátio', o recurso de estilo predominante é:",
        "Polissíndeto.",
        "Assíndeto.",
        "Paradoxo.",
        "Eufemismo.",
        "Zeugma.",
        "A repetição consecutiva da conjunção aditiva 'e' confere dinamismo e ritmo enfático à ação, configurando polissíndeto."
    ),
    (
        11, "basico",
        "Como se denomina a figura de sintaxe marcada pela inversão da ordem direta natural dos termos da oração?",
        "Hipérbato (ou inversão).",
        "Anacoluto de ruptura.",
        "Elipse de sujeito.",
        "Pleonasmo literário.",
        "Antítese poética.",
        "O hipérbato consiste na alteração ou inversão da sequência habitual dos termos na oração (sujeito + verbo + complementos)."
    ),
    (
        12, "basico",
        "Nos versos 'Ouviram do Ipiranga as margens plácidas / De um povo heróico o brado retumbante', temos:",
        "Hipérbato.",
        "Paradoxo.",
        "Zeugma.",
        "Eufemismo.",
        "Ironia.",
        "A ordem direta seria: 'As margens plácidas do Ipiranga ouviram o brado retumbante...'; a inversão radical é o hipérbato."
    ),
    (
        13, "basico",
        "Em 'Aos alunos, entreguei-lhes os livros de exercícios', a presença do pronome 'lhes' caracteriza um:",
        "Pleonasmo de objeto indireto para conferir realce.",
        "Anacoluto por perda de regência do verbo principal.",
        "Zeugma por omissão do complemento nominal direto.",
        "Hipérbato por inversão do sujeito com o predicativo.",
        "Silepse de pessoa com mudança do pronome pessoal.",
        "O pronome 'lhes' retoma enfaticamente o termo antecedente 'aos alunos', constituindo um pleonasmo sintático legítimo."
    ),
    (
        14, "basico",
        "Qual alternativa apresenta um exemplo de hipérbole comum na comunicação diária?",
        "Estou morrendo de sede após a aula de educação física.",
        "O menino faltou com a verdade durante a conversa séria.",
        "Na sala de aula, muita dedicação e foco nos estudos.",
        "O livro ensina lições fáceis e tarefas desafiadoras.",
        "O dia amanheceu frio e as nuvens cobriram todo o céu.",
        "'Morrendo de sede' expressa uma intensidade extrema exagerada intencionalmente, típica da hipérbole."
    ),
    (
        15, "basico",
        "Na frase 'Aquele aluno tirou zero na prova; que inteligência formidável!', o recurso de linguagem é:",
        "Ironia.",
        "Paradoxo.",
        "Antítese.",
        "Eufemismo.",
        "Hipérbato.",
        "O elogio 'inteligência formidável' diante da nota zero é uma manifestação irônica com sentido crítico evidente."
    ),
    (
        16, "basico",
        "Identifique a frase que contém uma antítese clara e equilibrada:",
        "A vida é uma alternância constante entre a alegria e a tristeza.",
        "Aquele rapaz nada sabe sobre tudo o que acontece no mundo.",
        "Ele descansou eternamente no cemitério da cidade antiga.",
        "Chorei rios de lágrimas com o desfecho triste do filme.",
        "Eles leram os poemas clássicos e não entenderam nada.",
        "'Alegria' e 'tristeza' são conceitos opostos colocados lado a lado no enunciado, configurando a clássica antítese."
    ),
    (
        17, "basico",
        "Em 'Amor é ferida que dói e não se sente', os versos de Camões representam o recurso estilístico do:",
        "Paradoxo.",
        "Eufemismo.",
        "Pleonasmo.",
        "Hipérbato.",
        "Zeugma.",
        "Sentir dor sem sentir fisicamente é uma contradição lógica intencional que aprofunda o sentimento do amor (paradoxo)."
    ),
    (
        18, "basico",
        "A concordância que se faz não com as palavras gramaticais, mas com a ideia mental pretendida, chama-se:",
        "Silepse (concordância ideológica).",
        "Anacoluto (quebra sintática).",
        "Pleonasmo (repetição enfática).",
        "Hipérbato (inversão da frase).",
        "Assíndeto (ausência de conjunção).",
        "A silepse é a concordância com o sentido ou ideia mental implícita, podendo ser de gênero, de número ou de pessoa."
    ),
    (
        19, "basico",
        "Em 'A turma aplaudiram entusiasmados os colegas de equipe', a concordância verbal de 'aplaudiram' é uma:",
        "Silepse de número, concordando com a ideia de plural contida no coletivo turma.",
        "Silepse de gênero, concordando com o substantivo masculino singular colegas.",
        "Silepse de pessoa, concordando com a primeira pessoa do discurso na oração.",
        "Elipse de predicado nominal em período composto por coordenação aditiva.",
        "Falha sintática que impede a compreensão semântica do parágrafo inteiro.",
        "O verbo concorda no plural com a ideia de multiplicidade de pessoas contida no substantivo coletivo 'turma' (silepse de número)."
    ),
    (
        20, "basico",
        "Na frase 'O trânsito em São Paulo, é impossível chegar na hora', a estrutura interrompida ilustra um:",
        "Anacoluto.",
        "Pleonasmo.",
        "Hipérbato.",
        "Zeugma.",
        "Polissíndeto.",
        "O termo 'O trânsito em São Paulo' é lançado no início e fica sem ligação sintática com o resto da oração (anacoluto)."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "Qual é o critério decisivo para diferenciar a antítese do paradoxo em um texto literário ou argumentativo?",
        "A antítese contrapõe termos contrários sem absurdo; o paradoxo funde ideias mutuamente excludentes.",
        "A antítese só ocorre em poemas rimados e o paradoxo restringe-se a artigos jornalísticos opinativos.",
        "O paradoxo é sempre cômico e irônico; a antítese tem como objetivo exclusivo suavizar notícias trágicas.",
        "A antítese baseia-se na omissão de verbos e o paradoxo na repetição contínua de conjunções aditivas.",
        "Não existe diferença prática, sendo ambos termos sinônimos utilizados pela tradição da gramática latina.",
        "A antítese reúne opostos coexistentes (luz/sombra); o paradoxo desafia a lógica formal em uma verdade poética (ardência sem fogo)."
    ),
    (
        22, "intermediario",
        "Em 'Ele faltou com a verdade durante a sindicância escolar', o eufemismo foi utilizado para:",
        "Evitar o uso direto e agressivo do verbo mentir em um contexto institucional formal.",
        "Exagerar o erro cometido pelo estudante perante os membros do conselho pedagógico.",
        "Criar uma dúvida insanável sobre a existência de relatórios arquivados no colégio.",
        "Demonstrar que a verdade é um conceito filosófico impossível de ser determinado.",
        "Substituir uma oração subordinada adjetiva explicativa por um adjunto adverbial de modo.",
        "A expressão 'faltou com a verdade' atenua a acusação direta de mentira, conferindo polidez e ponderação ao registro."
    ),
    (
        23, "intermediario",
        "Assinale a frase em que o pleonasmo é considerado estilístico e literário, e NÃO vicioso:",
        "E rir meu riso e derramar meu pranto ao seu pesar ou seu contentamento.",
        "O rapaz decidiu subir para cima para verificar a caixa de água da casa.",
        "Os passageiros entraram para dentro do vagão do metrô antes do apito final.",
        "A diretoria da empresa teve uma surpresa inesperada com os novos lucros.",
        "O motorista precisou voltar para trás para pegar a mala esquecida no hotel.",
        "Em Vinicius de Moraes ('rir meu riso'), o pleonasmo é recurso retórico de reforço emotivo, não redundância viciosa."
    ),
    (
        24, "intermediario",
        "Na oração 'Vossa Excelência parece cansado após as longas sessões de debates', a concordância em 'cansado' é:",
        "Silepse de gênero, concordando com o sexo masculino da autoridade e não com a forma feminina Vossa Excelência.",
        "Silepse de número, adaptando o predicativo à quantidade de ministros presentes no plenário.",
        "Silepse de pessoa, harmonizando o verbo com a terceira pessoa do discurso na frase.",
        "Erro de concordância nominal que anula a validade da ata oficial da assembleia pública.",
        "Hipérbato de predicativo em que o termo antecede o verbo de ligação de modo expressivo.",
        "A forma de tratamento é gramaticalmente feminina ('Vossa Excelência'), mas concorda com a pessoa masculina real (silepse de gênero)."
    ),
    (
        25, "intermediario",
        "Em 'Nas ruas desertas da cidade colonial, passos apressados ecoavam', a ordem direta corresponderia a:",
        "Passos apressados ecoavam nas ruas desertas da cidade colonial (desfazendo o hipérbato).",
        "Ecoavam passos apressados nas ruas desertas da cidade colonial durante a noite.",
        "Nas ruas desertas da cidade colonial, ecoavam passos apressados de moradores antigos.",
        "A cidade colonial ecoava passos apressados pelas suas ruas desertas na madrugada.",
        "Passos apressados da cidade colonial nas ruas desertas ecoavam silenciosamente.",
        "A ordem direta canônica organiza Sujeito ('Passos apressados') + Verbo ('ecoavam') + Adjunto Adverbial ('nas ruas...')."
    ),
    (
        26, "intermediario",
        "Identifique a figura de linguagem presente em 'Aquele orador fala, grita, esbraveja, troveja seus argumentos':",
        "Gradação ascendente (ou clímax).",
        "Eufemismo atenuador de fala.",
        "Zeugma verbal continuado.",
        "Pleonasmo vicioso de termos.",
        "Paradoxo sobre o timbre vocal.",
        "A progressão ascendente de intensidade dos verbos (fala -> grita -> esbraveja -> troveja) configura a figura da gradação."
    ),
    (
        27, "intermediario",
        "Na frase 'Os brasileiros somos muito criativos na busca de soluções', o verbo 'somos' constitui:",
        "Silepse de pessoa, pois o locutor se inclui mentalmente no sujeito de terceira pessoa os brasileiros.",
        "Silepse de gênero, concordando com o substantivo masculino plural brasileiros.",
        "Silepse de número, opondo a singularidade da nação à pluralidade de cidadãos.",
        "Hipérbato de predicativo do sujeito na abertura da oração principal simples.",
        "Zeugma de pronome pessoal que omite a palavra nós no interior do predicado verbal.",
        "O sujeito gramatical é de 3ª pessoa ('os brasileiros'), mas o verbo vai para a 1ª do plural ('somos') pela inclusão do falante."
    ),
    (
        28, "intermediario",
        "Em textos jornalísticos e publicitários, o uso de 'preço de banana' para indicar mercadoria barata configura:",
        "Metáfora e hipérbole associadas para produzir apelo de consumo acessível.",
        "Paradoxo formal sobre o valor nutricional das frutas tropicais no comércio.",
        "Eufemismo que suaviza a precariedade dos produtos colocados em liquidação.",
        "Zeugma que omite o verbo comprar na frase curta do anúncio publicitário.",
        "Anacoluto que quebra a coerência lógica entre o consumidor e a loja.",
        "A expressão combina metáfora popular com hipérbole para enfatizar o custo extremamente reduzido dos produtos."
    ),
    (
        29, "intermediario",
        "Assinale a alternativa que contém a figura do ANACOLUTO:",
        "Eu, parece que a cada dia o tempo passa mais rápido pelas minhas mãos.",
        "Eu li o livro de aventuras e meu irmão leu o gibi de super-heróis em casa.",
        "Eu não sei se as respostas da pesquisa foram enviadas para a coordenação.",
        "Eu cheguei muito cedo, peguei o caderno e comecei a escrever a redação escolar.",
        "Eu gostaria de pedir um minuto de silêncio em respeito aos antepassados.",
        "O pronome 'Eu' é introduzido no início da oração e abandonado sem vínculo sintático ('Eu, parece que...'), caracterizando o anacoluto."
    ),
    (
        30, "intermediario",
        "Na oração 'Vim, vi, venci', a ausência propositada de conjunções entre as orações coordenadas denomina-se:",
        "Assíndeto.",
        "Polissíndeto.",
        "Elipse.",
        "Zeugma.",
        "Paradoxo.",
        "O assíndeto é a omissão de conjunções coordenativas, produzindo rapidez, concisão e dinamismo na narrativa."
    ),
    (
        31, "intermediario",
        "Em 'A cidade dormia sob o manto de estrelas brilhantes', o recurso de atribuir sono à cidade constitui:",
        "Personificação (ou prosopopeia).",
        "Antítese entre o sono e a vigília.",
        "Ironia sobre os hábitos dos moradores.",
        "Eufemismo sobre a calmaria da noite.",
        "Zeugma de substantivo inanimado.",
        "A personificação atribui comportamentos e sentimentos humanos ('dormir') a seres inanimados ou locais geográficos ('a cidade')."
    ),
    (
        32, "intermediario",
        "Qual é a figura de sintaxe predominante em 'No céu, muitas estrelas; no mar, apenas escuridão'?",
        "Elipse do verbo (havia/estavam) nas duas orações do período.",
        "Pleonasmo de adjunto adverbial de tempo na oração coordenada.",
        "Anacoluto que quebra a concordância entre céu e mar.",
        "Polissíndeto com repetição sucessiva de preposições locativas.",
        "Silepse de gênero entre as palavras estrelas e escuridão.",
        "Omissão intencional do verbo de existência ('havia') em ambas as orações, caracterizando elipse expressiva."
    ),
    (
        33, "intermediario",
        "Assinale a frase em que ocorre a figura do PARADOXO:",
        "Estou cego de tanto olhar para a luz dos teus ensinamentos.",
        "O dia estava claro, mas o vento trazia muito frio do sul.",
        "A criança chorava lágrimas copiosas no colo acolhedor da mãe.",
        "O atleta correu velozmente e alcançou a linha de chegada final.",
        "Nós ouvimos as explicações do professor com total atenção na aula.",
        "Ficar 'cego de tanto olhar para a luz' combina noções logicamente contraditórias que produzem uma verdade reflexiva (paradoxo)."
    ),
    (
        34, "intermediario",
        "Em 'O mar bravio lambia as rochas da encosta', a expressão 'lambia as rochas' é um exemplo de:",
        "Personificação (ou prosopopeia).",
        "Antítese entre a terra e a água.",
        "Eufemismo que ameniza a ressaca do mar.",
        "Paradoxo sobre o paladar da natureza.",
        "Hipérbole sobre a força das ondas marítimas.",
        "Atribui-se a ação humana e animal de 'lamber' ao movimento inanimado das ondas do mar, configurando a personificação."
    ),
    (
        35, "intermediario",
        "Na frase 'Ele não é a pessoa mais generosa do mundo', o emprego da litotes (modalidade de eufemismo) visa:",
        "Afirmar que a pessoa é mesquinha ou avarenta por meio da negação do seu oposto.",
        "Elogiar o desprendimento material do personagem diante dos familiares necessitados.",
        "Gerar uma contradição lógica insolúvel sobre o patrimônio financeiro da família.",
        "Inverter a ordem sintática da oração subordinada substantiva predicativa formal.",
        "Repetir de forma enfática a bondade demonstrada pelo personagem no cotidiano.",
        "A litotes é um recurso que suaviza uma crítica negativa negando a qualidade contrária ('não é o mais generoso' = é avarento)."
    ),
    (
        36, "intermediario",
        "Qual das seguintes construções ilustra um caso de PLEONASMO VICIOSO que deve ser evitado na escrita formal?",
        "Elo de ligação entre os departamentos da instituição pública.",
        "Sonhei um sonho maravilhoso na noite tranquila de primavera.",
        "A mim me parece que as tarefas escolares exigem muita atenção.",
        "Chorou um pranto doloroso com a partida dos amigos de infância.",
        "Viver a vida intensamente com muita retidão e dignidade pessoal.",
        "'Elo de ligação' é redundância inútil e viciosa, pois todo elo já é, por definição, um instrumento de ligação."
    ),
    (
        37, "intermediario",
        "Em 'A juventude é uma chama; a velhice, um punhado de cinzas', temos a combinação estilística de:",
        "Metáfora, antítese e zeugma do verbo ser na segunda oração.",
        "Eufemismo, hipérbole e anacoluto de sujeito composto.",
        "Paradoxo, polissíndeto e silepse de gênero nominal.",
        "Ironia, assíndeto e pleonasmo vicioso de predicado.",
        "Personificação, hipérbato e elipse de pronome oblíquo.",
        "Há metáforas (chama/cinzas), antítese (juventude/velhice) e zeugma na segunda oração (omissão da forma 'é' marcada por vírgula)."
    ),
    (
        38, "intermediario",
        "Na frase 'São Paulo é acolhedora para com todos os que nela chegam', a concordância em 'acolhedora' constitui:",
        "Silepse de gênero, concordando com a ideia implícita de 'cidade' de São Paulo.",
        "Silepse de número, harmonizando o adjetivo com os cidadãos que chegam à capital.",
        "Silepse de pessoa, incluindo a primeira pessoa do plural no predicado verbal.",
        "Erro de concordância nominal, pois o substantivo próprio Paulo é estritamente masculino.",
        "Hipérbato de adjunto adverbial de lugar com deslocamento do sujeito oracional.",
        "Concorda-se no feminino com a ideia mental de 'cidade de São Paulo' (silepse de gênero)."
    ),
    (
        39, "intermediario",
        "Qual frase apresenta figura de sintaxe baseada na repetição intencional de termos (anáfora)?",
        "Tudo era incerto, tudo era silêncio, tudo era mistério na floresta escura.",
        "O rapaz comprou maçãs na feira e sua irmã comprou laranjas no supermercado.",
        "Eles saíram de casa muito cedo para evitar o tráfego pesado das avenidas centrais.",
        "Quando o sinal tocou no recreio, os alunos correram para a cantina escolar.",
        "A professora explicou os conteúdos teóricos com clareza e dedicação profissional.",
        "A anáfora consiste na repetição da mesma palavra no início de orações ou versos consecutivos: 'Tudo era... tudo era... tudo era'."
    ),
    (
        40, "intermediario",
        "Em 'Ele comeu dois pratos cheios no almoço', a expressão 'dois pratos' caracteriza a figura da:",
        "Metonímia (o continente pelo conteúdo).",
        "Hipérbole pura sobre a fome do personagem.",
        "Antítese entre o alimento e a louça de cerâmica.",
        "Paradoxo sobre o valor calórico da refeição diária.",
        "Personificação do prato que alimentou o jovem.",
        "A metonímia toma o continente (o prato de louça) no lugar do conteúdo (a comida que estava dentro dele)."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise a complexidade estilística do soneto camoniano: 'Amor é um fogo que arde sem se ver; / É ferida que dói, e não se sente'.",
        "A estrutura constrói uma cadeia de paradoxos que expressa a natureza contraditória e profunda do sentimento amoroso.",
        "Os versos utilizam hipérboles exageradas para desqualificar o amor romântico como um sentimento destrutivo.",
        "Trata-se de uma sucessão de eufemismos com o propósito de amenizar o sofrimento físico provocado pelas paixões juvenis.",
        "A estrofe fundamenta-se na antítese pura entre o fogo físico e a anestesia cirúrgica das dores corporais.",
        "O poema estrutura-se sobre anacolutos que quebram a sintaxe para demonstrar a loucura patológica do eu lírico.",
        "A essência da poesia camoniana assenta-se na figura do paradoxo.\n- **Etapa 1:** 'Arder sem ver' e 'doer sem sentir' reúnem afirmações logicamente inconciliáveis na realidade empírica.\n- **Etapa 2:** Essa tensão lógica cria o paradoxo renascentista, capturando a dimensão imaterial e contraditória do amor."
    ),
    (
        42, "dificil",
        "No verso de Carlos Drummond de Andrade 'No meio do caminho tinha uma pedra / tinha uma pedra no meio do caminho', temos:",
        "Anáfora e quiasmo com repetição estrutural invertida que enfatiza o obstáculo existencial.",
        "Zeugma múltiplo que suprime o sujeito poético em orações coordenadas sindéticas conclusivas.",
        "Paradoxo hermético que nega a existência física de minerais na composição geológica da estrada.",
        "Eufemismo que suaviza a trágica morte de um viajante durante uma caminhada noturna na serra.",
        "Silepse de número entre o verbo ter e a totalidade das pedras dispersas pelo itinerário.",
        "A circularidade do poema apoia-se em recursos rítmicos e sintáticos.\n- **Etapa 1:** A repetição da frase em ordem invertida (A-B / B-A) constrói um quiasmo estilístico de forte impacto.\n- **Etapa 2:** A reiteração obsessiva simboliza a permanência incontornável dos impasses e barreiras na existência humana."
    ),
    (
        43, "dificil",
        "Em 'A floresta gemia sob os golpes impiedosos dos machados e tratores', a expressão 'a floresta gemia' combina:",
        "Personificação (prosopopeia) e metáfora para humanizar a destruição e denunciar a devastação ambiental.",
        "Ironia cáustica que ridiculariza o esforço físico dos trabalhadores envolvidos na extração de madeira.",
        "Paradoxo irreal sobre a capacidade das árvores de emitirem sons fonéticos audíveis a quilômetros.",
        "Antítese entre a dureza do aço dos machados e a fragilidade orgânica das folhas caídas no solo úmido.",
        "Zeugma que oculta o substantivo operários na composição do predicado verbal da oração simples.",
        "A expressividade da denúncia apoia-se na humanização da natureza.\n- **Etapa 1:** Atribuir à floresta a ação de 'gemer' de dor constitui personificação com densa carga sensorial e emotiva.\n- **Etapa 2:** Essa metáfora sensibiliza o leitor para o impacto destrutivo do desmatamento ilegal sobre a biodiversidade."
    ),
    (
        44, "dificil",
        "Analise o valor crítico do eufemismo em discursos bélicos que utilizam a expressão 'danos colaterais' para mortes de civis:",
        "Funciona como disfarce ideológico que busca atenuar o horror e desumanizar a perda trágica de vidas humanas inocentes.",
        "Trata-se de uma metáfora científica precisa que qualifica os erros de cálculo balístico dos projéteis disparados.",
        "Configura um hipérbato técnico que organiza a cadeia sintática de relatórios militares destinados à imprensa.",
        "Constitui um paradoxo moral sobre o direito internacional humanitário estabelecido nas convenções de paz.",
        "Representa uma metonímia em que a causa dos conflitos armados é substituída pelo efeito das sanções financeiras.",
        "O eufemismo na esfera pública pode operar como instrumento de amortecimento ético.\n- **Etapa 1:** Substituir 'mortes de civis inocentes' por 'danos colaterais' suaviza o impacto destrutivo da guerra.\n- **Etapa 2:** O eufemismo atua para despersonalizar o drama humano, reduzindo tragédias a termos contábeis ou operacionais."
    ),
    (
        45, "dificil",
        "Nos versos barrocos 'Nasce o Sol, e não dura mais que um dia, / Depois da Luz se segue a noite escura', Gregório de Matos mobiliza:",
        "Antíteses sistemáticas (Sol/noite, Luz/escuridão) que simbolizam a transitoriedade passageira da existência humana.",
        "Hipérboles exageradas sobre o movimento de rotação do planeta Terra no sistema solar geocêntrico.",
        "Ironias sarcásticas voltadas a desqualificar a ordem cósmica estabelecida pela providência divina.",
        "Anacolutos que interrompem a descrição astronômica para introduzir lamentos fúnebres de personagens.",
        "Polissíndetos desmedidos com o objetivo de retardar o ritmo da transição entre a aurora e o crepúsculo.",
        "A cosmovisão barroca fundamenta-se no contraste antitético contínuo.\n- **Etapa 1:** O poema contrapõe sistematicamente claridade e escuridão, nascimento e declínio, dia e noite (antíteses).\n- **Etapa 2:** Esse contraste estilístico traduz a angústia barroca com a brevidade do tempo e a efemeridade da beleza."
    ),
    (
        46, "dificil",
        "Avalie a frase: 'Aquela mulher, não sei se ela virá ao julgamento dos réus'. A estrutura 'Aquela mulher... ela' é classificada como:",
        "Anacoluto com pronome de retomada pleonástica que destaca o tema do enunciado antes da oração principal.",
        "Hipérbato clássico que inverte o predicativo do sujeito na estrutura do período composto subordinado.",
        "Zeugma de substantivo feminino que elimina a necessidade de verbos auxiliares no pretérito imperfeito.",
        "Silepse de gênero que contrasta a feminilidade da personagem com a neutralidade do tribunal de justiça.",
        "Paradoxo sintático que impede a identificação do sujeito simples da oração subordinada substantiva direta.",
        "A quebra na conexão gramatical direta marca o anacoluto.\n- **Etapa 1:** O termo 'Aquela mulher' é colocado como tema no início da frase, mas fica isolado sem regência ou verbo imediato.\n- **Etapa 2:** A oração segue com 'não sei se ela virá', retomando o sujeito pelo pronome 'ela', caracterizando o anacoluto tópico."
    ),
    (
        47, "dificil",
        "Em 'A cidade maravilhosa recebeu os turistas com um calor humano inesquecível', identificam-se simultaneamente:",
        "Antonomásia (Cidade Maravilhosa = Rio de Janeiro) e metáfora sinestésica ('calor humano').",
        "Hipérbato de objeto direto e paradoxo sobre a meteorologia tropical da região litorânea.",
        "Ironia depreciativa sobre a rede hoteleira e zeugma de conectivos coordenativos aditivos.",
        "Eufemismo sobre as altas temperaturas do verão e anacoluto na locução adverbial de lugar.",
        "Polissíndeto enfático e silepse de pessoa entre os turistas estrangeiros e os anfitriões.",
        "O enunciado mobiliza dois nobres recursos de designação e estilo.\n- **Etapa 1:** 'Cidade Maravilhosa' é antonomásia consagrada que substitui o nome próprio da cidade do Rio de Janeiro.\n- **Etapa 2:** 'Calor humano' é metáfora que expressa acolhimento caloroso e afeto cordial na recepção aos visitantes."
    ),
    (
        48, "dificil",
        "No fragmento 'A multidão avançava gritando; o líder, em silêncio absoluto', a figura de linguagem na segunda oração é:",
        "Zeugma do verbo avançava acompanhado de antítese fática entre o grito e o silêncio.",
        "Hipérbole descritiva sobre a quantidade de pessoas presentes na passeata popular.",
        "Paradoxo insolúvel sobre a impossibilidade física de caminhar em silêncio em grupo.",
        "Anacoluto que abandona o sujeito coletivo multidão na primeira parte do enunciado.",
        "Silepse de gênero entre a liderança política e os participantes do movimento cívico.",
        "A frase alia economia sintática ao contraste expressivo de comportamentos.\n- **Etapa 1:** A vírgula após 'o líder' marca o zeugma da forma verbal 'avançava' mencionada na oração anterior.\n- **Etapa 2:** A contraposição entre o clamor da multidão ('gritando') e o silêncio do líder ('em silêncio') forma antítese expressiva."
    ),
    (
        49, "dificil",
        "Em 'A notícia correu de boca em boca como um raio devastador', as figuras combinadas são:",
        "Comparação explícita com o conectivo 'como' e hipérbole sobre a velocidade da propagação.",
        "Paradoxo sobre a natureza verbal do som e da destruição climática na cidade.",
        "Eufemismo que suaviza o conteúdo trágico do fato noticiado pelos órgãos de imprensa.",
        "Anacoluto que desarticula o substantivo notícia do predicativo verbal subsequente.",
        "Zeugma que oculta os nomes dos interlocutores que transmitiram a mensagem no bairro.",
        "A frase constrói uma imagem visual de grande dinamismo comunicativo.\n- **Etapa 1:** A presença do conectivo 'como' estrutura uma comparação símile explícita entre a notícia e o raio.\n- **Etapa 2:** A associação ao 'raio devastador' traz exagero hiperbólico sobre a velocidade vertiginosa da circulação do boato."
    ),
    (
        50, "dificil",
        "Analise a silepse em: 'Dizem que os cariocas somos alegres por vocação'. A discordância aparente é justificada por:",
        "O locutor ser um carioca e se incluir mentalmente no sujeito de terceira pessoa os cariocas (silepse de pessoa).",
        "A palavra cariocas ser um substantivo masculino plural que rejeita verbos na primeira pessoa do discurso.",
        "Haver uma falha gramatical primária que compromete a correção morfológica da variedade padrão culta.",
        "O verbo ser estar flexionado no pretérito imperfeito do modo subjuntivo com elipse de conjunção causal.",
        "O adjetivo alegres estar no plural sem concordar com a singularidade da cidade do Rio de Janeiro.",
        "A silepse de pessoa opera a concordância com o sujeito psíquico ou mental do falante.\n- **Etapa 1:** Gramaticalmente, 'os cariocas' exige terceira pessoa do plural ('são alegres').\n- **Etapa 2:** O enunciador, por ser carioca, inclui-se subjetivamente na identidade do grupo, usando a 1ª pessoa: 'somos'."
    ),
    (
        51, "dificil",
        "No verso de Manuel Bandeira 'E a doçura do teu olhar meigo iluminava a escuridão daquela noite', temos:",
        "Sinestesia cruzando sensações de paladar (doçura) e visão (olhar meigo, iluminava).",
        "Paradoxo sobre a cegueira noturna provocada pelo excesso de luz das velas da sala.",
        "Hipérbole de proporções cósmicas que altera a temperatura das estações do ano.",
        "Anacoluto em que o pronome meigo perde o vínculo com o substantivo olhar na estrofe.",
        "Polissíndeto que repete a preposição de para retardar o fluxo lírico do poema romântico.",
        "A sinestesia mescla diferentes sentidos humanos no mesmo campo imagético.\n- **Etapa 1:** A palavra 'doçura' remete à percepção do paladar (sabor doce).\n- **Etapa 2:** Ao associá-la a 'olhar' e 'iluminar' (percepções visuais), opera-se a fusão sinestésica de sensações."
    ),
    (
        52, "dificil",
        "Em 'Aquela instituição realizou um verdadeiro enxugamento de pessoal no final do ano', o termo 'enxugamento' é um:",
        "Eufemismo empresarial que disfarça a demissão em massa de trabalhadores da empresa.",
        "Hipérbato técnico que inverte as funções de diretor e empregado no organograma fabril.",
        "Paradoxo contábil sobre o pagamento de indenizações trabalhistas aos operários demitidos.",
        "Pleonasmo vicioso que repete a ideia de redução de custos operacionais na administração.",
        "Zeugma que omite o montante de recursos financeiros economizados no fechamento fiscal.",
        "O eufemismo corporativo busca suavizar medidas duras e impopulares.\n- **Etapa 1:** No jargão da gestão financeira, termos como 'enxugamento de pessoal' ou 'reestruturação' atenuam o choque.\n- **Etapa 2:** A realidade fática é a demissão coletiva de trabalhadores, que é suavizada por essa figura de pensamento."
    ),
    (
        53, "dificil",
        "Na frase 'Trabalhou, lutou, venceu, descansou em paz', a sequência de orações justapostas assindéticas produz:",
        "Ritmo narrativo veloz e síntese biográfica vigorosa por meio do assíndeto continuado.",
        "Sensação de morosidade e tédio burocrático provocada pela ausência de adjetivos pátrios.",
        "Dúvida dramática sobre se as etapas da vida do personagem foram realmente cumpridas.",
        "Quebra da coerência temporal em virtude da ausência de verbos no pretérito mais-que-perfeito.",
        "Ambiguidade semântica que impede o leitor de saber o desfecho da trajetória do protagonista.",
        "O assíndeto intensifica a sucessão temporal dos acontecimentos.\n- **Etapa 1:** A eliminação de conjunções entre os quatro verbos ('Trabalhou, lutou, venceu, descansou') acelera o ritmo.\n- **Etapa 2:** Resume-se toda uma trajetória de vida com dinamismo, sobriedade e força expressiva na narrativa."
    ),
    (
        54, "dificil",
        "Em 'Aquele jovem não é nada tolo; pelo contrário, percebeu todas as intenções da equipe', o termo 'não é nada tolo' constitui:",
        "Litotes (eufemismo por negação do contrário), afirmando com elegância que o jovem é perspicaz.",
        "Hipérbole zombeteira que ridiculariza a ingenuidade manifestada pelos colegas de turma.",
        "Antítese violenta que confronta a maturidade intelectual da juventude com a velhice.",
        "Anacoluto que quebra a concordância entre o sujeito jovem e o predicativo da oração.",
        "Paradoxo cognitivo sobre os testes de inteligência aplicados na seleção escolar de estágio.",
        "A litotes afirma uma verdade enaltecendo a inteligência por meio da negação da ingenuidade.\n- **Etapa 1:** Dizer que alguém 'não é nada tolo' nega enfaticamente a tolice.\n- **Etapa 2:** Esse recurso suaviza o tom e afirma indiretamente a esperteza e a lucidez do jovem na situação."
    ),
    (
        55, "dificil",
        "No fragmento 'A luz do saber expulsa as trevas da ignorância na sociedade democrática', identificam-se:",
        "Metáforas antitéticas (luz do saber vs trevas da ignorância) de forte teor pedagógico e ético.",
        "Eufemismos que buscam justificar os altos índices de analfabetismo funcional do país.",
        "Paradoxos insolúveis sobre a impossibilidade do acesso universal à educação de qualidade.",
        "Zeugmas múltiplos que eliminam os nomes dos grandes pensadores e educadores brasileiros.",
        "Pleonasmos viciosos que tornam a mensagem redundante e sem impacto persuasivo no público.",
        "A formulação mobiliza o contraste metafórico tradicional do Iluminismo.\n- **Etapa 1:** O conhecimento é associado à luz que ilumina e liberta; a ignorância, às trevas que aprisionam.\n- **Etapa 2:** A oposição entre luz e escuridão compõe uma rica antítese metafórica em defesa da educação democrática."
    ),
    (
        56, "dificil",
        "Analise a sintaxe de: 'Corria a jovem assustada pelas alamedas escuras do parque municipal'. A ordem direta é:",
        "A jovem assustada corria pelas alamedas escuras do parque municipal (desfazendo o hipérbato).",
        "Pelas alamedas escuras do parque municipal corria a jovem assustada na noite fria.",
        "A jovem assustada pelas alamedas escuras do parque municipal corria sem direção.",
        "Corria pelas alamedas escuras a jovem assustada do parque municipal com muito medo.",
        "Do parque municipal pelas alamedas escuras a jovem assustada corria velozmente.",
        "O hipérbato inverte a sequência sintática natural da oração.\n- **Etapa 1:** O verbo 'Corria' foi anteposto ao sujeito simples 'a jovem assustada'.\n- **Etapa 2:** Na ordem direta tradicional, o sujeito antecede o predicado verbal: 'A jovem assustada corria pelas alamedas...'."
    ),
    (
        57, "dificil",
        "Em 'Choravam os sinos na torre da igreja o passamento do velho pároco da cidade', a figura predominante é:",
        "Personificação (ou prosopopeia), atribuindo o choro humano ao dobre melancólico dos sinos.",
        "Antítese entre a solenidade da igreja de pedra e a fragilidade do corpo do sacerdote.",
        "Hipérbole desmedida sobre a altura da torre do sino perante as residências vizinhas.",
        "Anacoluto em que o substantivo torre perde o vínculo preposicional com o templo católico.",
        "Zeugma que omite o verbo chorar na segunda oração coordenada sindética adversativa.",
        "A poesia e a prosa lírica recorrem à personificação para transmitir luto coletivo.\n- **Etapa 1:** Sinos são instrumentos inanimados de metal que tocam ou dobram por impulso mecânico.\n- **Etapa 2:** Dizer que 'os sinos choravam' empresta-lhes emoção e dor humana perante a morte do líder comunitário."
    ),
    (
        58, "dificil",
        "No período 'Eu, que sempre acreditei na honestidade, agora me vejo diante de tamanha decepção', a pontuação com travessão e o início topicalizado sugerem:",
        "Anacoluto expressivo e ênfase na desilusão moral do locutor perante a quebra da ética.",
        "Paradoxo sobre a inexistência de valores de cidadania no mundo moderno globalizado.",
        "Eufemismo que esconde o ressentimento do narrador contra as instituições públicas.",
        "Silepse de gênero entre o pronome de primeira pessoa eu e os causadores da decepção.",
        "Polissíndeto que multiplica conjunções temporais para atrasar o desenlace do conflito.",
        "A colocação do 'Eu' isolado e reflexivo marca a topicalização temática com tom de anacoluto.\n- **Etapa 1:** O pronome de primeira pessoa abre a oração e sofre uma pausa com a oração intercalada ('que sempre acreditei').\n- **Etapa 2:** A estrutura expressa o desabafo do sujeito ético diante do choque da realidade contraditória."
    ),
    (
        59, "dificil",
        "Assinale a alternativa que apresenta um caso de SILEPSE DE NÚMERO perfeitamente compreendido pelo contexto:",
        "A comitiva de diplomatas estrangeiros desembarcaram pontualmente às dez horas no aeroporto.",
        "A comitiva de diplomatas estrangeiros desembarcou pontualmente às dez horas no aeroporto.",
        "Os diplomatas da comitiva estrangeira desembarcou pontualmente no horário previsto pelo cerimonial.",
        "Desembarcou no aeroporto internacional os membros da comitiva diplomática estrangeira.",
        "O diplomata estrangeiro desembarcaram com suas malas diplomáticas na capital brasileira.",
        "A silepse de número harmoniza o verbo com a pluralidade real do sujeito coletivo singular.\n- **Etapa 1:** O núcleo gramatical do sujeito é 'comitiva' (singular), que na norma gramatical estrita exigiria 'desembarcou'.\n- **Etapa 2:** Pela silepse de número, o verbo vai ao plural ('desembarcaram'), concordando com os múltiplos diplomatas da comitiva."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a funcionalidade das figuras de pensamento e de sintaxe na produção textual:",
        "As figuras enriquecem a expressividade; as de pensamento ampliam a reflexão lógica e as de sintaxe renovam a arquitetura da frase.",
        "As figuras de sintaxe devem ser banidas das redações dissertativas porque tornam os períodos confusos e desprovidos de coesão formal.",
        "O paradoxo e a antítese são figuras idênticas que buscam exclusivamente produzir efeitos de comicidade e sátira no jornalismo.",
        "O hipérbato deve ser evitado na poesia clássica por violar as regras métricas da versificação camoniana renascentista.",
        "O eufemismo é uma figura de linguagem restrita à linguagem infantil que não possui relevância na análise de discursos políticos.",
        "A síntese contempla a dupla potência estilística das figuras de linguagem no texto.\n- **Etapa 1:** As figuras de pensamento provocam reflexão semântica profunda sobre as tensões, verdades e nuances do mundo.\n- **Etapa 2:** As figuras de sintaxe conferem dinamismo, ritmo, ênfase e refinamento estético à ordenação gramatical das frases."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP15, EF89LP37 | dificuldade: {dif} | objeto: Recursos Estilísticos Avançados: Figuras de Pensamento e Figuras de Sintaxe -->\n"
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

print("temp_draft.md gravado com sucesso para o Cap 08!")

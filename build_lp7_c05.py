# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 05
Objeto: Vozes Verbais: Voz Ativa, Voz Passiva (Analítica e Sintética), Voz Reflexiva e Recíproca, Agente da Passiva e Transposição Sintática
Habilidades BNCC: EF07LP05, EF07LP06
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
        "Como se caracteriza a voz ativa na relação entre o sujeito e a ação expressa pelo verbo?",
        [
            "O sujeito é o agente que pratica a ação verbal.",
            "O sujeito sofre passivamente a ação executada por outro termo.",
            "O sujeito pratica e recebe a ação ao mesmo tempo.",
            "A oração não possui sujeito determinado na estrutura sintática.",
            "O verbo concorda obrigatoriamente com o predicativo do sujeito."
        ],
        "Na voz ativa, o sujeito gramatical funciona como agente, realizando diretamente o processo verbal."
    ),
    # Q02 (B)
    (
        "Em qual das alternativas a oração encontra-se estruturada na voz passiva analítica?",
        [
            "Os engenheiros projetaram a nova ponte sobre o rio.",
            "O romance foi lido com muito entusiasmo pelos estudantes.",
            "A garota olhou-se no espelho da sala antes de sair.",
            "Todos os voluntários chegaram cedo ao centro comunitário.",
            "Os competidores cumprimentaram-se após a partida decisiva."
        ],
        "'Foi lido pelos estudantes' apresenta a estrutura canônica da passiva analítica: verbo auxiliar + particípio + agente."
    ),
    # Q03 (C)
    (
        "Na voz passiva analítica, como se denomina o termo que realiza a ação sofrida pelo sujeito?",
        [
            "Objeto direto preposicionado.",
            "Adjunto adnominal atributivo.",
            "Agente da passiva.",
            "Predicativo do objeto direto.",
            "Vocativo oracional de chamamento."
        ],
        "O agente da passiva é o elemento que executa o ato expresso pelo verbo quando a oração está na voz passiva."
    ),
    # Q04 (D)
    (
        "Observe a sentença: 'O atleta machucou-se durante o treino matinal'. Em que voz verbal ela se encontra?",
        [
            "Voz passiva sintética impessoal.",
            "Voz ativa com sujeito oculto.",
            "Voz passiva analítica composta.",
            "Voz reflexiva, pois o atleta praticou e sofreu a ação.",
            "Voz recíproca entre múltiplos agentes."
        ],
        "O sujeito 'o atleta' praticou o ato de machucar e ao mesmo tempo sofreu o ferimento, caracterizando a voz reflexiva."
    ),
    # Q05 (E)
    (
        "Qual elemento morfológico é indispensável para formar a locução verbal da voz passiva analítica?",
        [
            "Um verbo no gerúndio associado a um pronome indefinido.",
            "Um verbo no infinitivo regido pela preposição contra.",
            "Dois verbos intransitivos conjugados no modo imperativo.",
            "Apenas uma conjunção integrante subordinativa.",
            "O verbo auxiliar (geralmente ser) acompanhado do particípio do verbo principal."
        ],
        "A passiva analítica exige a composição do verbo auxiliar (ser/estar) seguido pelo particípio do verbo pleno."
    ),
    # Q06 (B)
    (
        "Identifique o enunciado que exemplifica o uso da voz passiva sintética (ou pronominal):",
        [
            "A comissão julgadora avaliou minuciosamente as redações.",
            "Divulgaram-se os resultados da pesquisa científica ontem.",
            "Os atletas felicitaram-se após a conquista da medalha de ouro.",
            "O garoto penteou-se calmamente em frente ao espelho do quarto.",
            "A árvore centenária foi derrubada pela tempestade de verão."
        ],
        "'Divulgaram-se os resultados' é voz passiva sintética: verbo transitivo direto na 3ª pessoa + pronome apassivador 'se'."
    ),
    # Q07 (C)
    (
        "Em 'Os dois amigos abraçaram-se fraternalmente na despedida', o pronome indica ideia de:",
        [
            "Indeterminação do sujeito da ação verbal.",
            "Passividade estrita de um sujeito paciente inanimado.",
            "Reciprocidade, indicando ação mútua entre dois seres.",
            "Realce de um verbo intransitivo de movimento corporal.",
            "Posse exclusiva em relação ao predicado da oração."
        ],
        "Quando dois seres realizam e recebem a ação um sobre o outro mutuamente, a voz é reflexiva recíproca."
    ),
    # Q08 (D)
    (
        "Qual preposição costuma introduzir o Agente da Passiva na norma-padrão da língua portuguesa?",
        [
            "Apenas a preposição sobre.",
            "Exclusivamente a preposição sem.",
            "A preposição para em qualquer contexto.",
            "A preposição por (ou sua contração pelo/pela).",
            "A preposição contra acompanhada de artigo."
        ],
        "O agente da passiva é introduzido tradicionalmente pela preposição 'por' (pelo, pela, pelos, pelas) ou, raramente, 'de'."
    ),
    # Q09 (E)
    (
        "Na frase 'A peça de teatro foi elogiada pelos críticos', qual é a função sintática de 'A peça de teatro'?",
        [
            "Agente da passiva oracional.",
            "Objeto direto do verbo elogiar.",
            "Adjunto adnominal do predicado verbal.",
            "Predicativo do sujeito paciente.",
            "Sujeito paciente que recebe a ação do verbo."
        ],
        "'A peça de teatro' sofre a ação verbal de ser elogiada, classificando-se como sujeito paciente na passiva analítica."
    ),
    # Q10 (A)
    (
        "Selecione a oração formulada estritamente na voz ativa:",
        [
            "O jardineiro regou todas as plantas do canteiro pela manhã.",
            "O casarão antigo foi restaurado pela prefeitura municipal.",
            "Organizaram-se novos grupos de estudo na biblioteca.",
            "A jovem vestiu-se com um traje elegante para o festival.",
            "Muitas canções foram interpretadas pelo coral jovem."
        ],
        "Em 'O jardineiro regou', o sujeito pratica voluntariamente a ação transitiva direta sobre o objeto."
    ),
    # Q11 (C)
    (
        "No caso da oração 'Consertam-se relógios antigos', a palavra 'se' atua como:",
        [
            "Índice de indeterminação do sujeito simples.",
            "Pronome reflexivo com valor de objeto indireto.",
            "Partícula apassivadora que torna o termo sujeito paciente.",
            "Conjunção condicional que introduz uma hipótese de serviço.",
            "Partícula expletiva ou de realce sem função sintática."
        ],
        "Com verbo transitivo direto ('consertar'), o pronome 'se' atua como partícula apassivadora e 'relógios' é sujeito."
    ),
    # Q12 (D)
    (
        "Em 'As cartas foram enviadas pelo correio', o termo 'pelo correio' expressa circunstância de:",
        [
            "Agente humano consciente da passiva.",
            "Tempo decorrido de transporte.",
            "Finalidade planejada da mensagem.",
            "Meio ou instrumento pelo qual as cartas foram remetidas.",
            "Causa voluntária que determinou o envio."
        ],
        "'Pelo correio' exprime o meio ou canal logístico de remessa, atuando como adjunto adverbial de meio."
    ),
    # Q13 (E)
    (
        "Qual é a voz verbal do enunciado: 'O gato lambeu-se após a refeição'?",
        [
            "Voz passiva analítica de ação contínua.",
            "Voz ativa transitiva indireta preposicionada.",
            "Voz passiva sintética de sujeito indeterminado.",
            "Voz passiva recíproca entre animais domésticos.",
            "Voz reflexiva, pois a ação recai sobre o próprio agente."
        ],
        "O sujeito 'o gato' realizou a limpeza sobre o seu próprio corpo, praticando e sofrendo a ação (voz reflexiva)."
    ),
    # Q14 (A)
    (
        "Na frase 'As novas regras foram anunciadas pela diretoria', o termo 'pela diretoria' classifica-se como:",
        [
            "Agente da passiva.",
            "Objeto indireto do verbo anunciar.",
            "Adjunto adnominal da palavra regras.",
            "Adjunto adverbial de modo formal.",
            "Complemento nominal de anúncio."
        ],
        "'Pela diretoria' representa o elemento que executou o ato de anunciar na voz passiva analítica."
    ),
    # Q15 (B)
    (
        "Observe as orações: 'O cão latiu' e 'O menino dormiu'. Por que esses verbos não admitem voz passiva?",
        [
            "Porque verbos de ação sempre exigem sujeito paciente no singular.",
            "Porque são verbos intransitivos e não possuem objeto direto.",
            "Porque expressam sentimentos humanos e animais incompatíveis com a passividade.",
            "Porque estão flexionados no pretérito perfeito do indicativo.",
            "Porque o particípio desses verbos é proibido na norma culta."
        ],
        "Apenas verbos transitivos diretos (que possuem objeto direto passível de virar sujeito paciente) admitem voz passiva."
    ),
    # Q16 (D)
    (
        "Em 'Venderam-se todos os ingressos para o espetáculo', o núcleo do sujeito paciente da oração é:",
        [
            "O pronome se apassivador.",
            "O espetáculo cultural promovido.",
            "Um sujeito indeterminado oculto no verbo.",
            "O substantivo ingressos.",
            "A ação verbal de vender ingressos."
        ],
        "Na voz passiva sintética, o termo que seria objeto direto torna-se o sujeito: 'todos os ingressos' é o sujeito paciente."
    ),
    # Q17 (E)
    (
        "Quando dizemos 'Os debatedores ofenderam-se mutuamente no plenário', temos um exemplo de:",
        [
            "Voz ativa com predicado nominal puro.",
            "Voz passiva analítica de tempo presente.",
            "Voz passiva sintética com sujeito coletivo.",
            "Voz reflexiva pura de automutilação.",
            "Voz reflexiva recíproca, com troca mútua de ações."
        ],
        "O advérbio 'mutuamente' e o contexto evidenciam que a agressão foi mútua entre os participantes (ação recíproca)."
    ),
    # Q18 (A)
    (
        "Em qual das alternativas encontramos uma oração ativa cujo sujeito é composto?",
        [
            "Mariana e Lucas organizaram os livros na estante da sala.",
            "Os livros e cadernos foram organizados pelos estudantes na estante.",
            "Organizaram-se muitos documentos e relatórios na secretaria.",
            "Os colegas ajudaram-se durante as tarefas mais difíceis da semana.",
            "A reunião e o congresso foram cancelados pela comissão técnica."
        ],
        "'Mariana e Lucas' formam sujeito composto que pratica ativamente a ação de organizar."
    ),
    # Q19 (B)
    (
        "Na oração 'A cidade foi atingida por fortes enchentes', o termo preposicionado exerce a função de:",
        [
            "Adjunto adverbial de lugar alagado.",
            "Agente da passiva causador da ação verbal.",
            "Objeto direto preposicionado do predicado.",
            "Complemento nominal do substantivo cidade.",
            "Predicativo do sujeito paciente atingido."
        ],
        "'Por fortes enchentes' representa o agente causador do impacto sofrido pela cidade na passiva analítica."
    ),
    # Q20 (C)
    (
        "O que acontece com o tempo verbal do verbo auxiliar na transposição da voz ativa para a passiva analítica?",
        [
            "O verbo auxiliar deve ser conjugado sempre no modo subjuntivo.",
            "O verbo auxiliar assume compulsoriamente a terminação de futuro do pretérito.",
            "O verbo auxiliar mantém o mesmo tempo e modo do verbo principal da voz ativa.",
            "O verbo auxiliar transforma-se em um particípio invariável em gênero.",
            "O verbo auxiliar passa a concordar unicamente com o agente da passiva."
        ],
        "Na transposição, o verbo auxiliar 'ser' assume exatamente o tempo e o modo do verbo da oração na voz ativa."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Indique a forma passiva analítica exata que corresponde ao enunciado: 'O comitê aprovará o novo regulamento':",
        [
            "O novo regulamento foi aprovado pelo comitê.",
            "O novo regulamento era aprovado pelo comitê gestor.",
            "Aprovar-se-ia o novo regulamento pelo comitê responsável.",
            "O novo regulamento tinha sido aprovado pelo comitê.",
            "O novo regulamento será aprovado pelo comitê."
        ],
        "'Aprovará' está no futuro do presente; logo, o auxiliar 'ser' fica no futuro do presente: 'será aprovado'."
    ),
    # Q22 (A)
    (
        "Transponha para a voz passiva analítica a oração: 'A tempestade destruiu as plantações de café':",
        [
            "As plantações de café foram destruídas pela tempestade.",
            "As plantações de café seriam destruídas pela tempestade súbita.",
            "As plantações de café tinham sido destruídas pela chuva.",
            "Destruíram-se as plantações de café com a força da tempestade.",
            "As plantações de café foram sendo destruídas pela tempestade."
        ],
        "'Destruiu' (pretérito perfeito) gera 'foram destruídas' concordando com o sujeito paciente plural 'as plantações'."
    ),
    # Q23 (B)
    (
        "Em 'Precisa-se de novos voluntários para o projeto', por que a oração NÃO está na voz passiva sintética?",
        [
            "Porque novos voluntários é um sujeito paciente concordando com o verbo.",
            "Porque o verbo precisar é transitivo indireto; logo, o 'se' é índice de indeterminação do sujeito.",
            "Porque a preposição para impede qualquer análise de transitividade verbal.",
            "Porque todo verbo terminado na primeira conjugação recusa a voz passiva.",
            "Porque o sujeito da oração é composto e encontra-se posposto ao verbo."
        ],
        "Com verbo transitivo indireto regido de preposição ('precisar de'), o pronome 'se' indetermina o sujeito e a voz é ativa."
    ),
    # Q24 (C)
    (
        "Observe a manchete: 'Construiu-se uma nova represa na região'. Qual é o sujeito gramatical da oração?",
        [
            "Um sujeito indeterminado que realizou a obra civil.",
            "O pronome se na qualidade de pronome reto agente.",
            "Uma nova represa, que atua como sujeito paciente.",
            "A região geográfica onde o reservatório se localiza.",
            "Não há sujeito por se tratar de fenômeno natural de engenharia."
        ],
        "Com VTD + 'se', o termo que seria objeto direto ('uma nova represa') torna-se sujeito paciente singular."
    ),
    # Q25 (D)
    (
        "Assinale a frase que apresenta erro de concordância verbal segundo a norma-padrão da voz passiva sintética:",
        [
            "Aluga-se sala comercial no centro financeiro da capital.",
            "Reformaram-se antigas casas no bairro histórico da cidade.",
            "Vende-se automóvel seminovo em perfeito estado de conservação.",
            "Vende-se apartamentos modernos em frente à praia do norte.",
            "Publicaram-se novos editais para o concurso público regional."
        ],
        "Em voz passiva sintética com sujeito paciente plural ('apartamentos modernos'), o verbo deve ir para o plural: 'Vendem-se'."
    ),
    # Q26 (A)
    (
        "Ao transpor 'Muitos voluntários apoiavam a campanha comunitária' para a voz passiva analítica, obtém-se:",
        [
            "A campanha comunitária era apoiada por muitos voluntários.",
            "A campanha comunitária foi apoiada por muitos voluntários.",
            "A campanha comunitária será apoiada por muitos voluntários.",
            "Apoiou-se a campanha comunitária pelos dedicados voluntários.",
            "A campanha comunitária tem sido apoiada pelos voluntários."
        ],
        "'Apoiavam' está no pretérito imperfeito; portanto, o verbo auxiliar assume a mesma forma no pretérito imperfeito: 'era apoiada'."
    ),
    # Q27 (C)
    (
        "Por que notícias jornalísticas frequentemente utilizam a voz passiva analítica com omissão do agente da passiva?",
        [
            "Para cumprir uma proibição das leis de imprensa sobre nomes próprios.",
            "Para obrigar os leitores a consultarem dicionários de termos jurídicos.",
            "Para enfatizar o fato ocorrido ou quando o autor da ação é desconhecido ou irrelevante.",
            "Para converter textos informativos em poesias líricas rimadas.",
            "Para evitar o uso de verbos transitivos diretos na língua escrita."
        ],
        "A omissão do agente focaliza a atenção no fato ou na vítima, conferindo impessoalidade ou ocultando a responsabilidade."
    ),
    # Q28 (E)
    (
        "Aponte o período que pode ser convertido normalmente para a voz passiva por conter verbo transitivo direto:",
        [
            "O jovem atleta correu durante duas horas no parque municipal.",
            "A família viajou tranquilamente para o litoral no fim de semana.",
            "Todos os alunos compareceram à assembleia na quadra poliesportiva.",
            "A população necessita de investimentos urgentes em saneamento básico.",
            "A comissão organizadora premiou os melhores autores do concurso escolar."
        ],
        "'Premiou os melhores autores' possui verbo transitivo direto e objeto direto; logo, pode virar: 'Os melhores autores foram premiados'."
    ),
    # Q29 (B)
    (
        "Em 'O cientista feriu-se com a lâmina durante a preparação da amostra', os termos destacados classificam-se como:",
        [
            "Objeto direto agente e agente da passiva instrumental.",
            "Pronome reflexivo objeto direto e adjunto adverbial de instrumento.",
            "Partícula apassivadora e objeto indireto regido pela preposição com.",
            "Índice de indeterminação do sujeito e complemento nominal de ferimento.",
            "Predicativo do sujeito agente e adjunto adnominal restritivo."
        ],
        "'Se' representa o próprio cientista ferido (pronome reflexivo) e 'com a lâmina' expressa a ferramenta causadora (instrumento)."
    ),
    # Q30 (D)
    (
        "Analise: (1) 'Trabalhou-se muito ontem' e (2) 'Abriu-se a porta'. Qual é a função da palavra 'se' nas duas frases?",
        [
            "Partícula apassivadora em ambas as construções verbais.",
            "Pronome reflexivo em (1) e índice de indeterminação do sujeito em (2).",
            "Conjunção integrante subordinativa em (1) e advérbio de dúvida em (2).",
            "Índice de indeterminação do sujeito em (1) e partícula apassivadora em (2).",
            "Partícula de realce estilístico em ambas as formulações sintáticas."
        ],
        "Em (1), 'trabalhar' é intransitivo -> índice de indeterminação do sujeito. Em (2), 'abrir' é VTD -> partícula apassivadora."
    ),
    # Q31 (B)
    (
        "Dentre as seguintes orações na voz passiva analítica, em qual delas o Agente da Passiva encontra-se EXPLÍCITO?",
        [
            "O novo hospital regional foi inaugurado com imensa festa cívica.",
            "As árvores do parque foram podadas pela equipe de jardinagem.",
            "Muitas encomendas foram extraviadas durante o transporte aéreo.",
            "Os trabalhos escolares foram entregues dentro do prazo estipulado.",
            "A ponte centenária foi interditada preventivamente pela manhã."
        ],
        "'Pela equipe de jardinagem' explicita quem realizou o ato da poda, atuando como agente da passiva."
    ),
    # Q32 (D)
    (
        "Em 'A jovem escritora dedicava-se apaixonadamente à produção de contos', a voz verbal é:",
        [
            "Passiva analítica de tempo pretérito imperfeito.",
            "Ativa pura com sujeito paciente indeterminado.",
            "Passiva sintética com predicado verbo-nominal.",
            "Reflexiva, pois o sujeito dedica a si mesma aos estudos.",
            "Recíproca entre autores e leitores de literatura infanto-juvenil."
        ],
        "A escritora dedica a si mesma à atividade literária, caracterizando o emprego reflexivo do verbo dedicar."
    ),
    # Q33 (A)
    (
        "Considere: 'O renomado arquiteto traçará as plantas do complexo cultural'. Na voz passiva analítica, o verbo auxiliar será:",
        [
            "Serão (no futuro do presente plural).",
            "Foram (no pretérito perfeito plural).",
            "Seriam (no futuro do pretérito plural).",
            "Tinham sido (no pretérito mais-que-perfeito).",
            "Eram (no pretérito imperfeito plural)."
        ],
        "'Traçará' (futuro do presente) -> sujeito paciente plural 'as plantas' -> 'serão traçadas'."
    ),
    # Q34 (C)
    (
        "Qual é a função estilística da voz passiva sintética em avisos formais como 'Aceitam-se doações'?",
        [
            "Criar uma rima poética com o objeto direto.",
            "Indicar que a ação é executada exclusivamente por máquinas.",
            "Conferir impessoalidade e objetividade ao comunicado público.",
            "Destacar a identidade do proprietário do estabelecimento comercial.",
            "Substituir o predicado verbal por um vocativo apelativo."
        ],
        "A passiva sintética oculta o agente humano particular, dando tom institucional, impessoal e universal ao comunicado."
    ),
    # Q35 (E)
    (
        "Em 'O texto foi redigido com cuidado pelo aluno', o termo 'com cuidado' exerce a função sintática de:",
        [
            "Agente da passiva coordenado.",
            "Objeto indireto do verbo redigir.",
            "Adjunto adnominal do substantivo aluno.",
            "Predicativo do sujeito paciente texto.",
            "Adjunto adverbial de modo na voz passiva."
        ],
        "'Com cuidado' expressa a circunstância de modo com que a redação foi elaborada, enquanto 'pelo aluno' é o agente da passiva."
    ),
    # Q36 (C)
    (
        "Identifique a opção em que a passagem para a passiva analítica cometeu um equívoco de tempo verbal:",
        [
            "'O fogo consumiu a floresta' -> 'A floresta foi consumida pelo fogo'.",
            "'O vento espalhou as folhas' -> 'As folhas foram espalhadas pelo vento'.",
            "'O atleta venceu a corrida' -> 'A corrida tinha sido vencida pelo atleta'.",
            "'A diretora assinou o documento' -> 'O documento foi assinado pela diretora'.",
            "'Os guardas fecharam o portão' -> 'O portão foi fechado pelos guardas'."
        ],
        "'Venceu' está no pretérito perfeito simples; sua correspondência na passiva é 'foi vencida', e não 'tinha sido vencida'."
    ),
    # Q37 (E)
    (
        "Por que a oração 'Os passageiros simpatizaram com a tripulação' NÃO pode ser convertida para a voz passiva?",
        [
            "Porque os verbos da língua portuguesa rejeitam sujeitos humanos na passiva.",
            "Porque simpatizaram é uma forma verbal no modo imperativo afirmativo.",
            "Porque o verbo está acompanhado de um pronome possessivo indefinido.",
            "Porque toda oração com adjunto adverbial de lugar recusa passivação.",
            "Porque o verbo simpatizar é transitivo indireto e não admite voz passiva."
        ],
        "Verbos transitivos indiretos regem preposição ('com a tripulação' = objeto indireto) e não admitem transposição passiva analítica."
    ),
    # Q38 (B)
    (
        "Em 'As testemunhas entreolharam-se espantadas diante da revelação', a locução pronominal indica:",
        [
            "Passividade mecânica de seres inanimados.",
            "Reciprocidade da ação de olhar entre as pessoas presentes.",
            "Indeterminação do sujeito por motivo de segurança jurídica.",
            "Ação reflexiva em que cada uma olhou para si mesma no espelho.",
            "Construção de voz passiva sintética de valor causal."
        ],
        "'Entreolhar-se' denota que uma testemunha olhou para a outra em resposta mútua, caracterizando a reciprocidade."
    ),
    # Q39 (D)
    (
        "Na oração 'Esperam-se dias melhores para a comunidade', o verbo flexiona-se no plural porque:",
        [
            "Concorda com um sujeito indeterminado que está no plural.",
            "Trata-se de uma exigência das regras de estilo do jornalismo moderno.",
            "Harmoniza-se com o adjunto adverbial de tempo intercalado.",
            "Concorda com o sujeito paciente posposto 'dias melhores'.",
            "O pronome se atua como pronome pessoal reto do plural."
        ],
        "Na voz passiva sintética, o verbo concorda obrigatoriamente com o sujeito paciente posposto ('dias melhores' = plural)."
    ),
    # Q40 (A)
    (
        "Dentre os termos a seguir, qual exerce a função de Agente da Passiva em: 'A peça foi aplaudida com entusiasmo pelo público'?",
        [
            "Pelo público.",
            "Com entusiasmo.",
            "A peça teatral.",
            "Foi aplaudida.",
            "Com entusiasmo pelo público."
        ],
        "'Pelo público' indica quem executou o ato de aplaudir o sujeito paciente, constituindo o agente da passiva."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: 'Construíram-se modernos hospitais na capital durante a última década'. Qual é a análise sintática de 'modernos hospitais'?",
        [
            "Objeto direto preposicionado do verbo construir.",
            "Agente da passiva com omissão da preposição regente.",
            "Adjunto adverbial de lugar hospitalar.",
            "Sujeito paciente que determina a flexão plural do verbo na passiva sintética.",
            "Predicativo do sujeito paciente em ordem invertida."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O verbo 'construir' é transitivo direto e está acompanhado da partícula apassivadora 'se', caracterizando a voz passiva sintética.\n>\n"
            "> - **Etapa 2:** O sintagma nominal 'modernos hospitais' exerce o papel sintático de sujeito paciente, impondo a concordância verbal no plural ('construíram-se')."
        )
    ),
    # Q42 (A)
    (
        "Considere: (1) 'A comissão encarregou o jovem da pesquisa' e transponha para a passiva analítica. A forma correta é:",
        [
            "O jovem foi encarregado da pesquisa pela comissão.",
            "O jovem tinha sido encarregado da pesquisa pela comissão.",
            "A pesquisa foi encarregada ao jovem pela comissão.",
            "Encarregou-se o jovem da pesquisa com eficiência.",
            "O jovem seria encarregado da pesquisa pela comissão."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O verbo 'encarregar' é transitivo direto e indireto (VTD/VTI); o objeto direto é 'o jovem' e o objeto indireto é 'da pesquisa'.\n>\n"
            "> - **Etapa 2:** Na passiva analítica, o objeto direto transforma-se em sujeito paciente ('O jovem foi encarregado'), enquanto o objeto indireto permanece inalterado."
        )
    ),
    # Q43 (C)
    (
        "Examine as sentenças: (1) 'Trata-se de assuntos urgentes' e (2) 'Discutem-se assuntos urgentes'. O pronome 'se' funciona como:",
        [
            "Partícula apassivadora em ambas as ocorrências oracionais.",
            "Pronome reflexivo em (1) e índice de indeterminação do sujeito em (2).",
            "Índice de indeterminação do sujeito em (1) e partícula apassivadora em (2).",
            "Partícula expletiva de realce em (1) e conjunção condicional em (2).",
            "Objeto direto recíproco em (1) e objeto indireto reflexivo em (2)."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Em (1), o verbo 'tratar de' é transitivo indireto; com a presença da preposição 'de', o 'se' indetermina o sujeito (verbo no singular).\n>\n"
            "> - **Etapa 2:** Em (2), o verbo 'discutir' é transitivo direto; associado ao 'se', forma passiva sintética, tornando 'assuntos urgentes' o sujeito paciente."
        )
    ),
    # Q44 (E)
    (
        "Em relatórios de laboratório, por que a redação padrão adota 'Aqueceram-se as soluções' em vez de 'Nós aquecemos as soluções'?",
        [
            "Porque os pronomes retos de primeira pessoa foram banidos da língua portuguesa.",
            "Porque a voz ativa é sintaticamente incorreta em textos que contenham tabelas.",
            "Porque o verbo aquecer torna-se intransitivo sempre que aplicado a soluções líquidas.",
            "Porque a norma-padrão exige que substâncias químicas figurem como agentes ativos.",
            "Para assegurar a impessoalidade científica, mantendo o foco no procedimento experimental e não no pesquisador."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O método científico valoriza a reprodutibilidade dos experimentos por qualquer observador, demandando objetividade e distanciamento autoral.\n>\n"
            "> - **Etapa 2:** O emprego da voz passiva sintética oculta o agente empírico ('nós'), destacando o fenômeno ocorrido com as substâncias analisadas."
        )
    ),
    # Q45 (B)
    (
        "Considere: 'A cidade era cercada por densas florestas de pinheiros'. Qual é a classificação e a natureza do agente da passiva?",
        [
            "Agente humano consciente que realizou a ação de cercar militarmente.",
            "Agente inanimado ou da natureza que cumpre a função de agente da passiva.",
            "Adjunto adverbial de causa introduzido por preposição acidental.",
            "Adjunto adverbial de instrumento náutico utilizado para transporte.",
            "Complemento nominal dependente do particípio adjetivado cercada."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A oração está na voz passiva analítica com o verbo auxiliar no imperfeito ('era') e o particípio ('cercada').\n>\n"
            "> - **Etapa 2:** 'Por densas florestas de pinheiros' indica o elemento que exerce a ação de rodear a cidade, atuando como agente da passiva inanimado."
        )
    ),
    # Q46 (E)
    (
        "Observe: 'O menino feriu-se com o caco de vidro'. Qual é a análise das funções de 'se' e 'com o caco de vidro'?",
        [
            "Partícula apassivadora e agente da passiva, respectivamente.",
            "Índice de indeterminação do sujeito e objeto indireto, respectivamente.",
            "Partícula expletiva de realce e adjunto adnominal restritivo.",
            "Conjunção integrante subordinativa e adjunto adverbial de companhia.",
            "Pronome reflexivo objeto direto e adjunto adverbial de instrumento, respectivamente."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** 'O menino' pratica a ação de ferir e sofre a lesão; o pronome 'se' recebe o processo como objeto direto reflexivo do verbo transitivo.\n>\n"
            "> - **Etapa 2:** O termo preposicionado 'com o caco de vidro' expressa a ferramenta cortante utilizada involuntariamente no fato (instrumento)."
        )
    ),
    # Q47 (B)
    (
        "Ao converter para a voz ativa a sentença 'O livro havia sido publicado pelo jovem editor no ano passado', obtemos:",
        [
            "O jovem editor publicou o livro no ano passado.",
            "O jovem editor havia publicado o livro no ano passado.",
            "O jovem editor publicará o livro no ano passado.",
            "O jovem editor publicava o livro no ano passado com entusiasmo.",
            "Publicou-se o livro pelo jovem editor no ano passado."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A passiva analítica apresenta locução de tempo composto: 'havia sido publicado' (pretérito mais-que-perfeito composto do indicativo).\n>\n"
            "> - **Etapa 2:** Na voz ativa, o tempo verbal deve ser rigorosamente preservado na mesma forma composta: 'havia publicado'."
        )
    ),
    # Q48 (D)
    (
        "Em qual das opções a oração pode ser interpretada tanto como voz reflexiva quanto como voz recíproca fora de contexto?",
        [
            "O jovem estudante penteou-se diante do espelho do camarim.",
            "O atleta premiado machucou-se sozinho na pista de atletismo.",
            "A menina olhou-se atentamente na vitrine da loja de roupas.",
            "Os dois irmãos abraçaram-se longamente na estação ferroviária.",
            "O paciente cortou-se com a lâmina durante a consulta médica."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Em construções com sujeito plural e pronome reflexivo ('abraçaram-se'), pode haver ambiguidade se não houver um advérbio esclarecedor.\n>\n"
            "> - **Etapa 2:** Embora o sentido natural seja a troca de abraços (reciprocidade), a estrutura gramatical pura admite teoricamente a ação reflexiva individual."
        )
    ),
    # Q49 (A)
    (
        "Considere: 'Divulgaram-se amplamente as notícias sobre o tratado de paz'. Como se classifica a oração?",
        [
            "Voz passiva sintética, cujo sujeito paciente é 'as notícias sobre o tratado de paz'.",
            "Voz ativa com sujeito indeterminado e objeto direto no plural.",
            "Voz reflexiva em que as notícias praticam a ação de divulgar a si mesmas.",
            "Voz passiva analítica com elipse involuntária do verbo auxiliar ser.",
            "Oração sem sujeito constituída por verbo defectivo de comunicação."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A forma verbal 'divulgaram' (VTD) combina-se com o pronome apassivador 'se', gerando a voz passiva sintética.\n>\n"
            "> - **Etapa 2:** O sintagma 'as notícias sobre o tratado de paz' funciona como sujeito paciente plural, exigindo o verbo na terceira pessoa do plural."
        )
    ),
    # Q50 (C)
    (
        "Passando para a modalidade passiva pronominal (sintética) a oração 'Os alunos lerão as obras clássicas', temos:",
        [
            "As obras clássicas foram lidas pelos dedicados alunos.",
            "Ler-se-ão as obras clássicas pelos aplicados estudantes.",
            "Ler-se-ão as obras clássicas no próximo semestre escolar.",
            "Lê-se as obras clássicas com grande interesse acadêmico.",
            "Tinham sido lidas as obras clássicas pelos jovens alunos."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O verbo 'ler' está no futuro do presente ('lerão'); na voz passiva sintética, preserva-se o tempo com o pronome 'se'.\n>\n"
            "> - **Etapa 2:** O sujeito paciente plural 'as obras clássicas' impõe a concordância no plural com colocação pronominal adequada ('ler-se-ão')."
        )
    ),
    # Q51 (A)
    (
        "Em 'As tarefas foram concluídas pelos estudantes com rapidez', qual é a função dos termos preposicionados?",
        [
            "'Pelos estudantes' é agente da passiva e 'com rapidez' é adjunto adverbial de modo.",
            "'Pelos estudantes' é objeto indireto e 'com rapidez' é predicativo do sujeito.",
            "Ambos os termos são adjuntos adverbiais com valor de companhia e causa.",
            "Ambos os termos são agentes da passiva com funções coordenadas no predicado.",
            "'Pelos estudantes' é adjunto adnominal e 'com rapidez' é objeto direto preposicionado."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O termo 'pelos estudantes' responde por quem executou a conclusão das tarefas (agente da passiva na voz passiva analítica).\n>\n"
            "> - **Etapa 2:** O termo 'com rapidez' expressa o ritmo e a agilidade da execução (circunstância de modo -> adjunto adverbial de modo)."
        )
    ),
    # Q52 (B)
    (
        "Observe a manchete: 'Incêndio florestal é contido por bombeiros voluntários'. Qual é a transposição perfeita para a voz ativa?",
        [
            "Bombeiros voluntários continham um incêndio florestal de grandes proporções.",
            "Bombeiros voluntários contêm o incêndio florestal com técnica e coragem.",
            "Bombeiros voluntários conterão o incêndio florestal nas próximas horas.",
            "O incêndio florestal conteve os bravos bombeiros voluntários na serra.",
            "Contiveram-se os incêndios florestais pelos bombeiros voluntários da região."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O verbo auxiliar 'é' está no presente do indicativo; na transposição para a voz ativa, o verbo principal deve ir para o presente do indicativo.\n>\n"
            "> - **Etapa 2:** O agente da passiva 'bombeiros voluntários' torna-se o sujeito ativo plural: 'Bombeiros voluntários contêm o incêndio florestal'."
        )
    ),
    # Q53 (D)
    (
        "No trecho 'Diversos jovens se candidataram aos postos voluntários', a palavra 'se' atua como:",
        [
            "Partícula apassivadora de oração na voz passiva sintética.",
            "Índice de indeterminação do sujeito paciente em predicado verbal.",
            "Pronome reflexivo com função canônica de objeto direto paciente.",
            "Parte integrante de verbo pronominal essencial ('candidatar-se').",
            "Partícula expletiva de realce que pode ser suprimida sem alteração."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O verbo 'candidatar-se' é essencialmente pronominal; não existe a forma não pronominal 'candidatar alguém' nesse contexto de postulação.\n>\n"
            "> - **Etapa 2:** Por ser indissociável da raiz verbal, o pronome 'se' classifica-se como parte integrante do verbo (PIV)."
        )
    ),
    # Q54 (C)
    (
        "Em 'As cartas de agradecimento foram entregues ontem pelo mensageiro', qual é a análise dos termos sintáticos?",
        [
            "'De agradecimento' é objeto indireto e 'pelo mensageiro' é adjunto adverbial de meio.",
            "'De agradecimento' é adjunto adverbial e 'pelo mensageiro' é predicativo do sujeito.",
            "'De agradecimento' é adjunto adnominal e 'pelo mensageiro' é agente da passiva.",
            "Ambos os termos são adjuntos adnominais ligados ao substantivo cartas.",
            "'De agradecimento' é complemento nominal e 'pelo mensageiro' é objeto direto passivo."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** 'De agradecimento' especifica o tipo de cartas dentro do sintagma nominal do sujeito paciente -> adjunto adnominal.\n>\n"
            "> - **Etapa 2:** 'Pelo mensageiro' introduz o executor físico da entrega na voz passiva analítica -> agente da passiva."
        )
    ),
    # Q55 (E)
    (
        "Por que na voz passiva analítica o particípio verbal concorda em gênero e número com o sujeito paciente?",
        [
            "Porque o particípio perde seu sentido verbal e vira uma conjunção integrante.",
            "Porque se trata de uma regra facultativa que os autores literários podem ignorar.",
            "Porque o particípio precisa rimar compulsoriamente com o agente da passiva.",
            "Porque o particípio é uma palavra invariável que só assume formas masculinas no plural.",
            "Porque o particípio assume natureza adjetiva na locução verbal, harmonizando com o sujeito."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Na locução passiva (ser + particípio), o particípio adquire comportamento funcional análogo ao de um adjetivo predicativo.\n>\n"
            "> - **Etapa 2:** Como adjetivo associado ao sujeito paciente, deve flexionar-se em gênero e número (ex: 'a carta foi escrita' / 'os livros foram lidos')."
        )
    ),
    # Q56 (E)
    (
        "Considere: 'Os debatedores cumprimentaram-se calorosamente no início do evento'. A classificação da voz verbal é:",
        [
            "Voz ativa intransitiva com sujeito oculto.",
            "Voz passiva sintética de sujeito indeterminado.",
            "Voz passiva analítica com elipse do verbo auxiliar.",
            "Voz reflexiva pura de ação individual egoísta.",
            "Voz reflexiva recíproca, denotando cumprimento mútuo entre as partes."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Há uma pluralidade de sujeitos ('os debatedores') engajados na mesma ação de cumprimento interpessoal.\n>\n"
            "> - **Etapa 2:** Cada participante realiza o gesto e simultaneamente o recebe do outro debatedor, configurando a reciprocidade da ação."
        )
    ),
    # Q57 (D)
    (
        "Observe as sentenças: (1) 'Alugam-se quartos' e (2) 'Precisa-se de serventes'. Qual a diferença de concordância?",
        [
            "Em (1) o verbo fica no singular e em (2) vai para o plural.",
            "Ambos os verbos deveriam estar obrigatoriamente no singular na norma-padrão.",
            "Ambos os verbos deveriam estar obrigatoriamente no plural na norma culta.",
            "Em (1) o verbo vai ao plural pelo sujeito paciente; em (2) fica no singular por ter sujeito indeterminado.",
            "A concordância é livre em ambos os casos segundo os manuais contemporâneos."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Em (1), o verbo é VTD e 'quartos' é sujeito paciente no plural -> concordância obrigatória no plural ('alugam-se').\n>\n"
            "> - **Etapa 2:** Em (2), o verbo é VTI com preposição, o 'se' é índice de indeterminação do sujeito e o verbo permanece fixo no singular."
        )
    ),
    # Q58 (C)
    (
        "Em 'A exposição fotográfica foi muito elogiada por todos os visitantes', o termo 'muito' classifica-se como:",
        [
            "Pronome adjetivo adjunto adnominal de elogio.",
            "Agente da passiva intensificador do sujeito paciente.",
            "Adjunto adverbial de intensidade que modula o particípio verbal.",
            "Predicativo do agente da passiva posposto.",
            "Objeto direto preposicionado na voz passiva."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O verbo da oração está na voz passiva analítica ('foi elogiada por todos os visitantes').\n>\n"
            "> - **Etapa 2:** A palavra 'muito' intensifica o grau de valorização expresso pelo particípio, atuando sintaticamente como adjunto adverbial de intensidade."
        )
    ),
    # Q59 (B)
    (
        "Como fica a conversão de 'O comitê organizador cancelou as atividades ao ar livre' na voz passiva analítica:",
        [
            "As atividades ao ar livre tinham sido canceladas pelo comitê organizador.",
            "As atividades ao ar livre foram canceladas pelo comitê organizador.",
            "As atividades ao ar livre seriam canceladas pelo comitê gestor.",
            "Cancelou-se as atividades ao ar livre pelo comitê organizador.",
            "As atividades ao ar livre foram sendo canceladas pela diretoria."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O verbo da oração ativa está no pretérito perfeito do indicativo simples ('cancelou').\n>\n"
            "> - **Etapa 2:** O sujeito paciente plural ('as atividades') exige o auxiliar 'ser' no pretérito perfeito plural: 'foram canceladas'."
        )
    ),
    # Q60 (A)
    (
        "Considere: 'Os artigos do regulamento foram revisados minuciosamente pela comissão'. Qual é a função de 'pela comissão'?",
        [
            "Agente da passiva, pois indica quem efetuou a revisão dos artigos.",
            "Adjunto adverbial de modo formal de revisão textual.",
            "Objeto indireto exigido pela regência do verbo revisar.",
            "Complemento nominal dependente do substantivo artigos.",
            "Predicativo do sujeito paciente na voz passiva analítica."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A oração encontra-se na voz passiva analítica ('foram revisados minuciosamente').\n>\n"
            "> - **Etapa 2:** O termo introduzido pela contração prepositiva 'pela comissão' representa o agente que realizou a ação, atuando como agente da passiva."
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
objeto_de_conhecimento: "Vozes Verbais: Voz Ativa, Voz Passiva (Analítica e Sintética), Voz Reflexiva e Recíproca, Agente da Passiva e Mecanismos de Transposição Sintática"
habilidades: "EF07LP05, EF07LP06"
ebook_fonte: "ef07lp05-ef07lp06-vozes-verbais.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Vozes Verbais, Agente da Passiva e Transposição Sintática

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
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF07LP05 | dificuldade: {dif} | objeto: vozes-verbais-ativa-passiva-reflexiva -->\n"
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
3. CASTILHO, Ataliba Teixeira de. **Nova Gramática do Português Brasileiro**. São Paulo: Contexto, 2010.
4. CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
5. PERINI, Mário A. **Gramática Descritiva do Português**. São Paulo: Ática, 2001.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 05!")

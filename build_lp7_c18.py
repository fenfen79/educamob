# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 18: Conto Policial, Enigma e Narrativas de Terror (7º Ano - Língua Portuguesa)
Habilidades: EF67LP27, EF67LP28, EF69LP44, EF69LP47
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis com resoluções em duas etapas)
Gabarito equilibrado: 12 A, 12 B, 12 C, 12 D, 12 E
"""

import sys
import difflib

# Gabaritos equilibrados (12 A, 12 B, 12 C, 12 D, 12 E)
gabaritos = [
    # Q01 - Q20 (Básicas): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    # Q21 - Q40 (Intermediárias): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    # Q41 - Q60 (Difíceis): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E"
]

raw_questions = [
    # =============================================================
    # BÁSICO (Q01 - Q20)
    # =============================================================
    # Q01 (A)
    (
        "Quem é tradicionalmente considerado na história literária o criador do conto policial moderno com o detetive Dupin?",
        [
            "O escritor norte-americano Edgar Allan Poe, com o conto Os Assassinatos da Rua Morgue.",
            "O dramaturgo renascentista inglês William Shakespeare com suas tragédias reais.",
            "O autor modernista brasileiro Mário de Andrade em suas pesquisas sobre o folclore.",
            "O escritor francês Júlio Verne com suas viagens extraordinárias pelo fundo do mar.",
            "O poeta grego Homero com os cantos épicos narrando a histórica Guerra de Troia."
        ],
        "Edgar Allan Poe inaugurou o gênero policial moderno em 1841 ao criar o investigador C. Auguste Dupin."
    ),
    # Q02 (B)
    (
        "Na estrutura clássica do conto de enigma, qual é o papel desempenhado pelo companheiro do detetive (como o Dr. Watson)?",
        [
            "Cometer os delitos investigados para confundir a polícia local no desfecho.",
            "Atuar como narrador testemunha que compartilha as dúvidas e espantos do leitor comum.",
            "Resolver todos os mistérios antes do detetive utilizando poderes mágicos secretos.",
            "Prender os suspeitos à força sem necessidade de apresentar provas materiais aos juízes.",
            "Atrapalhar propositalmente as investigações para proteger os membros de sua família."
        ],
        "O companheiro atua como a voz do leitor comum, registrando os passos do mestre da dedução com admiração."
    ),
    # Q03 (C)
    (
        "Como se denominam na literatura policial os indícios falsos inseridos pelo autor para desviar a atenção do leitor?",
        [
            "Pistas verídicas inquestionáveis.",
            "Ementas normativas regulamentares.",
            "Pistas falsas ou despistes propositais (red herrings).",
            "Paráfrases conceituais acadêmicas.",
            "Clímax de encerramento pacífico."
        ],
        "As pistas falsas (red herrings) desviam as suspeitas para personagens inocentes, aumentando o suspense."
    ),
    # Q04 (D)
    (
        "Qual momento da narrativa de mistério representa o ponto mais alto de tensão dramática de toda a história?",
        [
            "A introdução serena com a descrição do café da manhã dos personagens.",
            "A lista final de referências com os nomes das editoras comerciais.",
            "O momento em que os vizinhos conversam sobre a previsão do tempo no pátio.",
            "O clímax, instante decisivo em que o enigma atinge sua tensão máxima.",
            "O índice temático que orienta a localização das páginas do volume impresso."
        ],
        "O clímax é o ápice do suspense, antecedendo imediatamente a revelação do culpado e a resolução da trama."
    ),
    # Q05 (E)
    (
        "O que caracteriza a atmosfera psicológica criada nos contos clássicos de terror e mistério?",
        [
            "Cenários ensolarados com piqueniques alegres de famílias em praças arborizadas.",
            "Linguagem cômica repleta de piadas de trocadilhos que provocam risos contínuos.",
            "Uso exclusivo de dados estatísticos retirados de relatórios demográficos oficiais.",
            "Poemas cantados em coro por personagens que comemoram vitórias desportivas.",
            "Construção progressiva de tensão através de sentidos, ambientes fechados e medo do desconhecido."
        ],
        "A atmosfera de terror mobiliza a sensorialidade, o silêncio, a escuridão e a incerteza psicológica."
    ),
    # Q06 (A)
    (
        "Qual método lógico de raciocínio é a principal ferramenta do detetive Sherlock Holmes para decifrar enigmas?",
        [
            "O raciocínio dedutivo baseado na observação microscópica de vestígios materiais.",
            "A consulta a adivinhos e astrólogos para prever o comportamento dos criminosos.",
            "O uso de força bruta física para obrigar os suspeitos a assinarem confissões.",
            "A escolha do culpado por sorteio de nomes em cédulas de papel dobradas.",
            "A leitura de romances medievais que contam histórias de cavaleiros andantes."
        ],
        "Holmes utiliza a dedução lógica, partindo de minúcias ignoradas pelos outros para reconstruir a verdade."
    ),
    # Q07 (B)
    (
        "Em contos de terror, como o autor costuma manipular a percepção da passagem do tempo para aumentar a angústia?",
        [
            "Acelerando a história de modo que anos inteiros passem em apenas duas palavras soltas.",
            "Desacelerando a narrativa, gastando parágrafos detalhados em segundos de expectativa.",
            "Interrompendo o texto para apresentar tabelas financeiras de empresas multinacionais.",
            "Repetindo os mesmos diálogos de trás para frente para cansar a atenção do leitor.",
            "Eliminando os verbos de ação para fazer o livro parecer uma lista de compras de feira."
        ],
        "Descrever minuciosamente cada segundo (como a mão girando a maçaneta) dilata o tempo e amplifica o medo."
    ),
    # Q08 (C)
    (
        "Qual é o pacto clássico de lealdade que o escritor de narrativa de enigma firma com o seu leitor?",
        [
            "Revelar o culpado logo na primeira linha da história para evitar cansaço mental.",
            "Proibir que o leitor tente adivinhar a solução antes da chegada da última página.",
            "Apresentar no texto todas as pistas necessárias para que o leitor possa deduzir o mistério.",
            "Mudar o nome dos personagens principais no meio da trama sem nenhuma explicação.",
            "Resolver o enigma trazendo um mago que nunca havia sido citado na narrativa."
        ],
        "O escritor deve espalhar as pistas ao longo da narrativa, permitindo ao leitor jogar de igual com o detetive."
    ),
    # Q09 (D)
    (
        "Qual tipo de espaço é frequentemente utilizado para ambientar narrativas clássicas de horror e enigma?",
        [
            "Praias tropicais movimentadas em dias de sol e campeonatos de surfe.",
            "Feiras livres barulhentas com comércio de frutas frescas e verduras.",
            "Parques de diversão lotados com brinquedos iluminados e música eletrônica.",
            "Mansões isoladas, casarões antigos, sótãos empoeirados e ruas com neblina espessa.",
            "Estádios de futebol durante a comemoração de títulos esportivos nacionais."
        ],
        "Espaços ermos, escuros ou claustrofóbicos potencializam o sentimento de vulnerabilidade e isolamento."
    ),
    # Q10 (E)
    (
        "De acordo com a teoria literária, como se define a 'hesitação fantástica' vivenciada pelo leitor de mistério?",
        [
            "A certeza absoluta de que todos os acontecimentos são frutos de mágica e feitiçaria.",
            "A desistência do leitor em continuar lendo a história por considerar o texto muito longo.",
            "A decisão do autor em transformar um conto policial em uma crônica esportiva de jornal.",
            "O ato de o detetive esquecer o nome das testemunhas durante o depoimento oficial.",
            "A dúvida entre uma explicação lógica natural ou uma causa sobrenatural para o mistério."
        ],
        "A hesitação fantástica (Todorov) é a dúvida entre o delírio/fraude racional ou o sobrenatural genuíno."
    ),
    # Q11 (A)
    (
        "Como se define o 'círculo dos suspeitos' em uma narrativa investigativa clássica?",
        [
            "Um grupo delimitado de personagens em que todos tinham motivo e chance para o crime.",
            "Todos os habitantes de um país que possuem documentos de identidade com foto.",
            "Os policiais da delegacia que não participaram da reconstituição dos fatos.",
            "Os leitores que compraram a edição de luxo da obra em livrarias da capital.",
            "Os autores que concorreram a premiações de romances no mesmo ano letivo."
        ],
        "O círculo dos suspeitos reúne indivíduos com razões plausíveis para cometer o delito investigado."
    ),
    # Q12 (B)
    (
        "Em uma narrativa de suspense, o que significa o recurso estilístico conhecido como 'reviravolta' (plot twist)?",
        [
            "A troca do nome da cidade onde se passa a história por decisão editorial.",
            "Uma mudança surpreendente e imprevista nos rumos da trama que choca o leitor.",
            "A eliminação de todos os parágrafos descritivos para apressar a leitura escolar.",
            "O retorno do personagem principal à sua infância para recomeçar o enredo.",
            "A inserção de ilustrações coloridas no meio dos capítulos de maior suspense."
        ],
        "A reviravolta desconstrói as expectativas prévias do leitor com uma revelação lógica e inesperada."
    ),
    # Q13 (C)
    (
        "Qual sentido humano é explorado na frase: 'o assoalho rangeu sob passos lentos e abafados no andar superior'?",
        [
            "O paladar, que reconhece o gosto salgado de alimentos guardados na despensa.",
            "O olfato, que identifica o cheiro agradável de flores colhidas no jardim.",
            "A audição, que desperta o alerta sonoro e constrói a expectativa do suspense.",
            "A visão panorâmica, que permite contemplar a linha do horizonte distante.",
            "O tato térmico, que avalia a temperatura do fogo aceso na lareira da sala."
        ],
        "Os sons discretos e ameaçadores mobilizam a audição e disparam a imaginação apreensiva do leitor."
    ),
    # Q14 (D)
    (
        "O que diferencia fundamentalmente o conto policial tradicional do conto de terror gótico?",
        [
            "O conto policial foi criado no Brasil e o conto de terror nasceu na Austrália.",
            "O conto policial usa apenas diálogos orais e o conto de terror utiliza tabelas.",
            "O conto policial exige personagens crianças e o de terror aborda apenas idosos.",
            "O conto policial celebra a vitória da razão lógica; o de terror explora o medo e o inexplicável.",
            "O conto policial é publicado em jornais e o de terror circula apenas em teatros."
        ],
        "No conto policial a razão triunfa sobre o caos; no conto de terror o mistério e o medo desafiam a lógica."
    ),
    # Q15 (E)
    (
        "Em contos de mistério, o que significa a expressão 'crime de quarto fechado' (locked-room mystery)?",
        [
            "Um delito que ocorre em locais abertos como estádios de atletismo e praias.",
            "Um roubo cometido por crianças que esqueceram a chave dentro da sala de aula.",
            "Um furto de documentos em que o autor confessa o crime perante a delegacia local.",
            "Uma infração de trânsito ocorrida em rodovias interestaduais durante o dia.",
            "Um crime aparentemente impossível ocorrido em recinto trancado por dentro sem saídas visíveis."
        ],
        "O mistério do quarto fechado é um clássico enigma em que o acesso e a fuga parecem fisicamente impossíveis."
    ),
    # Q16 (A)
    (
        "Qual elemento narrativo atua como a 'ruptura da ordem' no início de um conto policial?",
        [
            "O acontecimento do crime ou o sumiço misterioso de um objeto de grande valor.",
            "O casamento pacífico dos personagens principais com a bênção dos familiares.",
            "A formatura escolar de jovens estudantes que ingressam no mercado de trabalho.",
            "O nascer do sol em uma manhã tranquila de domingo em uma fazenda centenária.",
            "A entrega de correspondências comuns pelo carteiro do bairro residencial."
        ],
        "O delito rompe o equilíbrio inicial da comunidade, disparando a necessidade da investigação."
    ),
    # Q17 (B)
    (
        "Por que o detetive deve manter a calma e a frieza analítica diante de um enigma complexo?",
        [
            "Para demonstrar desprezo pelos sentimentos dos familiares da vítima da história.",
            "Para evitar que as emoções subjetivas atrapalhem a análise rigorosa dos fatos materiais.",
            "Para permitir que os verdadeiros culpados fujam antes da chegada da polícia oficial.",
            "Para fazer com que a leitura do conto demore mais tempo nas salas de aula da escola.",
            "Para conseguir dormir durante os turnos de vigília noturna nas imediações do local."
        ],
        "A neutralidade e a lucidez impedem que preconceitos ou emoções cegas distorçam as pistas verdadeiras."
    ),
    # Q18 (C)
    (
        "Qual figura de linguagem destaca a atmosfera de suspense na frase: 'a mansão parecia respirar na escuridão'?",
        [
            "Hipérbole com exagero matemático de medidas físicas.",
            "Ironia zombeteira sobre o preço do imóvel no mercado urbano.",
            "Personificação ou prosopopeia, atribuindo vida a um elemento inanimado.",
            "Eufemismo que busca suavizar uma notícia fúnebre aos parentes.",
            "Antítese entre o valor de compra e o custo de manutenção predial."
        ],
        "Dar atributos vivos à casa ('respirar') personifica o cenário e acentua a sensação de ameaça constante."
    ),
    # Q19 (D)
    (
        "Ao encerrar a investigação, que função cumpre a reconstituição metódica das pistas pelo detetive?",
        [
            "Preencher o tempo de leitura com frases repetidas de capítulos anteriores.",
            "Permitir que os suspeitos criem novas versões mentirosas para tentar escapar.",
            "Convidar os leitores a votarem sobre qual personagem deveria receber um prêmio.",
            "Conectar todas as pistas espalhadas, demonstrando a lógica irrefutável da solução.",
            "Anular as deduções anteriores para declarar que o mistério não tem resposta."
        ],
        "A explicação final do detetive amarra os vestígios, desmonta álibis e revela a mecânica do delito."
    ),
    # Q20 (E)
    (
        "O que os autores de narrativas de terror buscam despertar na imaginação do leitor de livros?",
        [
            "Vontade imediata de abandonar os estudos regulares para trabalhar no comércio.",
            "Alegria ruidosa comparável à comemoração de um gol em partida de campeonato.",
            "Desejo de memorizar fórmulas de química orgânica e regras da gramática latina.",
            "Indiferença total em relação aos sentimentos e dilemas vivenciados pelos humanos.",
            "Sentimento de empatia, tremor estético perante o mistério e reflexão sobre medos profundos."
        ],
        "A literatura de terror confronta o leitor com as fragilidades, sombras e mistérios da condição humana."
    ),

    # =============================================================
    # INTERMEDIÁRIO (Q21 - Q40)
    # =============================================================
    # Q21 (A)
    (
        "Em um conto de enigma, o mordomo tremia de pavor e escondeu uma faca ensanguentada. No final, descobre-se que ele apenas cortava carne na cozinha. O mordomo foi:",
        [
            "Uma pista falsa (red herring) criada pelo autor para desviar a atenção do verdadeiro culpado.",
            "O assassino confesso que conseguiu escapar da condenação por falta de testemunhas visuais.",
            "Um detetive disfarçado que tentava testar a capacidade analítica da polícia metropolitana.",
            "O narrador onisciente encarregado de revelar os pensamentos secretos de todos os convidados.",
            "Um personagem secundário inserido por engano tipográfico pelos revisores da editora."
        ],
        "O nervosismo e a faca atuaram como despiste clássico para induzir o leitor a uma conclusão precipitada."
    ),
    # Q22 (B)
    (
        "Analise: 'A chuva fustigava as vidraças com fúria cega enquanto o vento gemia entre as frestas'. Que efeito expressivo essa descrição produz?",
        [
            "Indica que a história se passa em um ambiente agrícola com alta produtividade de grãos.",
            "Constrói uma atmosfera sombria e hostil que amplifica o sentimento de isolamento dos personagens.",
            "Demonstra que os personagens deveriam ter fechado as portas para evitar resfriados comuns.",
            "Informa de modo puramente meteorológico os índices pluviométricos registrados pelo sensor.",
            "Serve para anunciar que os personagens sairão para uma caminhada descontraída no bosque."
        ],
        "A tempestade personificada reflete e amplia o conflito interior e o clima de tensão da narrativa."
    ),
    # Q23 (C)
    (
        "O detetive nota que o cão de guarda da mansão não latiu durante a noite do roubo. A dedução lógica imediata é:",
        [
            "O cão de guarda sofria de problemas vocais crônicos desde a sua infância na fazenda.",
            "O invasor utilizava sapatos com solados de borracha que não produziam atrito no chão.",
            "O criminoso era uma pessoa conhecida e familiar ao animal, o que evitou o alerta sonoro.",
            "O animal havia sido levado para um hospital veterinário antes do temporal começar.",
            "O roubo ocorreu em horário comercial quando o cachorro costumava passear no parque."
        ],
        "A ausência de latido ('o cão que não ladrou', clássico de Conan Doyle) revela familiaridade do invasor."
    ),
    # Q24 (D)
    (
        "Por que em contos de terror psicológico a figura do narrador em primeira pessoa costuma ser perturbadora?",
        [
            "Porque o narrador em primeira pessoa comete erros de concordância gramatical contínuos.",
            "Porque narradores que dizem 'eu' são proibidos em todas as academias literárias do mundo.",
            "Porque o leitor tem acesso unicamente às certidões judiciais protocoladas na polícia.",
            "Porque a mente do narrador pode estar distorcida pela culpa, medo ou loucura, gerando desconfiança.",
            "Porque o uso da primeira pessoa garante que todos os fatos relatados são cem por cento verdadeiros."
        ],
        "O narrador não confiável (como em Edgar Allan Poe) faz o leitor duvidar se o terror é real ou fruto da mente."
    ),
    # Q25 (E)
    (
        "Em uma investigação, encontram-se cinzas de um cigarro importado raro na sala do crime. Essa evidência material é:",
        [
            "Uma figura poética inserida pelo escritor para embelezar o vocabulário da prosa.",
            "Um detalhe insignificante que deve ser ignorado pelos peritos que analisam a cena.",
            "Uma tentativa do mordomo de limpar o assoalho antes da chegada dos policiais civis.",
            "Um comprovante fiscal que indica o pagamento de taxas de importação na alfândega.",
            "Uma pista genuína que permite restringir a autoria a quem consome aquele produto específico."
        ],
        "Pistas genuínas ligam características materiais raras ao perfil estrito de quem esteve no local."
    ),
    # Q26 (A)
    (
        "Qual é a função da 'reunião final dos suspeitos na biblioteca' consagrada pelos clássicos da narrativa policial?",
        [
            "Permitir que o detetive encene publicamente a desconstrução dos álibis e aponte o culpado.",
            "Distribuir os bens do falecido de forma igualitária entre todos os empregados da residência.",
            "Promover uma confraternização amigável para encerrar os conflitos ocorridos na semana.",
            "Apresentar uma palestra sobre métodos de catalogação de livros raros em arquivos públicos.",
            "Aguardar que a tempestade passe para que todos possam retornar para suas próprias casas."
        ],
        "O encontro coletivo cria clímax dramático onde o detetive expõe a lógica da dedução e desmascara o autor."
    ),
    # Q27 (B)
    (
        "Analise: 'Ouvia-se o gotejar lento: tique... tique... tique... e a cada gota o coração parecia falhar'. Que recurso sensorial predomina?",
        [
            "Olfato associado a aromas de perfumes franceses em ambientes fechados.",
            "Audição rítmica desacelerada associada ao estado de ansiedade extrema da personagem.",
            "Visão panorâmica que revela detalhes arquitetônicos da fachada do casarão.",
            "Tato de superfícies ásperas como pedras vulcânicas encontradas em montanhas.",
            "Paladar que distingue substâncias açucaradas servidas durante as refeições matinais."
        ],
        "O som ritmado e compassado da gota funciona como metrônomo do suspense, sincronizando o medo da personagem."
    ),
    # Q28 (C)
    (
        "Se o autor resolver o enigma trazendo na última página um irmão gêmeo secreto nunca antes mencionado, o leitor sentirá:",
        [
            "Entusiasmo pleno por presenciar a aplicação rigorosa do método científico dedutivo.",
            "Orgulho por ter desvendado o mistério com auxílio das pistas espalhadas nos capítulos.",
            "Frustração e sentimento de trapaça, pois o desfecho violou o pacto de lealdade com o leitor.",
            "Vontade de parabenizar a editora pela fidelidade às convenções do gênero de mistério.",
            "Alívio por perceber que histórias policiais dispensam qualquer esforço de raciocínio."
        ],
        "Soluções tiradas do nada (Deus ex machina) quebram o jogo leal de dedução entre o texto e a audiência."
    ),
    # Q29 (D)
    (
        "Em contos de terror, qual é o papel dos detalhes aparentemente banais que se tornam sinistros com a repetição?",
        [
            "Fazer o leitor rir das manias estranhas das personagens da casa antiga.",
            "Preencher o número de linhas exigido pelos concursos literários da temporada.",
            "Ensinar noções de limpeza doméstica e conservação de móveis de madeira de lei.",
            "Construir a estranheza do cotidiano, mostrando que o perigo mora no que parecia familiar.",
            "Comprovar que os eletrodomésticos antigos possuem maior durabilidade que os modernos."
        ],
        "O horror do 'estranho familiar' (Freud) nasce quando o objeto comum do dia a dia ganha conotações ameaçadoras."
    ),
    # Q30 (E)
    (
        "O detetive descobre que o relógio de bolso da vítima quebrou ao cair no chão e parou às 22h15. Essa pista serve para:",
        [
            "Estimar o valor de mercado da joia em leilões de antiguidades da cidade.",
            "Calcular o tempo que a equipe gastará para consertar a engrenagem mecânica do vidro.",
            "Descobrir o nome do relojoeiro responsável pela fabricação da peça artesanal.",
            "Saber a que horas o sol costuma se pôr nas diferentes estações do ano no país.",
            "Determinar o momento exato do crime e confrontar os álibis dos suspeitos naquele horário."
        ],
        "O relógio parado fixa a linha do tempo material do delito, desmascarando falsos relatos de presença."
    ),
    # Q31 (A)
    (
        "Por que muitos contos de terror terminam com finais abertos ou ambíguos?",
        [
            "Para deixar o medo ecoando na mente do leitor, preservando a incerteza do mistério.",
            "Porque os autores esquecem como finalizar a história antes do prazo da editora.",
            "Para obrigar os leitores a comprarem enciclopédias médicas de anatomia geral.",
            "Porque a legislação educacional proíbe a revelação de desfechos em obras de mistério.",
            "Para que os personagens possam participar de outras histórias infantis no ano seguinte."
        ],
        "A ausência de resposta definitiva alimenta a hesitação fantástica e prolonga a inquietação psicológica."
    ),
    # Q32 (B)
    (
        "Em uma investigação sobre furto de joias, o testamento do coronel beneficiava apenas a sobrinha. Essa informação revela:",
        [
            "A prova cabal e definitiva de que a sobrinha é culpada sem necessidade de apurar fatos.",
            "O motivo plausível que insere a sobrinha no círculo de suspeitos sob investigação.",
            "Uma infração aos regulamentos de herança previstos no código comercial marítimo.",
            "A certeza de que as joias roubadas foram enterradas no jardim dos fundos do palacete.",
            "Que o coronel sofria de perda de memória e não sabia redigir documentos em cartório."
        ],
        "O móvel (motivação financeira) coloca a herdeira no rol de investigados, cabendo averiguar seu álibi."
    ),
    # Q33 (C)
    (
        "Analise: 'A porta entreaberta revelava a escuridão do porão, de onde subia um odor fétido de terra molhada'. Esse excerto mobiliza:",
        [
            "O paladar apurado de degustadores de pratos tradicionais de restaurantes.",
            "A audição de melodias suaves tocadas em instrumentos de corda clássicos.",
            "A visão da escuridão e o olfato de mofo para criar sensação de repulsa e perigo.",
            "O tato confortável de roupas de lã utilizadas em estações frias de inverno.",
            "O senso de equilíbrio corporal de atletas em competições de salto em altura."
        ],
        "A combinação de escuridão visual com odor repugnante dispara repulsa instintiva e prepara o clima de suspense."
    ),
    # Q34 (D)
    (
        "Qual é a diferença entre o medo provocado por um susto repentino e o suspense psicológico sustentado?",
        [
            "O susto dura meses seguidos e o suspense desaparece em menos de um segundo.",
            "O susto utiliza explicações científicas e o suspense depende de truques de mágica.",
            "O susto é exclusivo da poesia lírica e o suspense só existe no teatro dramático.",
            "O susto é choque físico imediato e passageiro; o suspense é expectativa prolongada e tensa.",
            "O susto depende de relatórios e o suspense exige apenas leituras de enciclopédias."
        ],
        "O susto (jump scare) é reação biológica fugaz; o suspense mantém a mente sob expectativa aflitiva constante."
    ),
    # Q35 (E)
    (
        "Em um conto policial, um suspeito apresenta como álibi ter assistido a um filme no cinema às 20h. Para checar o álibi, o detetive deve:",
        [
            "Pedir que o suspeito recite todos os nomes dos atores que participaram do filme.",
            "Exigir que o suspeito compre dez ingressos adicionais para presentear os policiais.",
            "Acreditar prontamente no relato por entender que cidadãos comuns nunca mentem.",
            "Escrever uma resenha crítica sobre o roteiro da produção cinematográfica na internet.",
            "Averiguar bilhetes, câmeras de segurança e testemunhas para comprovar sua presença real no local."
        ],
        "Verificar um álibi exige confronto com dados objetivos e materiais que atestem onde a pessoa se encontrava."
    ),
    # Q36 (A)
    (
        "No conto O Coração Delator de Edgar Allan Poe, o narrador assassina o velho e esconde o corpo sob o assoalho, mas confessa o crime porque:",
        [
            "Ouve em sua mente enlouquecida a batida ensurdecedora do coração da vítima acusando sua culpa.",
            "A polícia descobre as impressões digitais utilizando aparelhos eletrônicos de satélites.",
            "Os vizinhos filmaram toda a ação através de câmeras de segurança instaladas no portão.",
            "A vítima acorda no dia seguinte e relata o acontecimento ao juiz da vara criminal da cidade.",
            "O testamento do idoso exigia a presença de advogados na abertura do cofre da mansão."
        ],
        "A culpa insuportável projeta o som alucinatório das batidas cardíacas, levando o criminoso à confissão."
    ),
    # Q37 (B)
    (
        "Qual é o objetivo de um escritor ao inserir detalhes contraditórios nos depoimentos das testemunhas de um crime?",
        [
            "Demonstrar que as testemunhas precisam de aulas adicionais de gramática da língua pátria.",
            "Criar um quebra-cabeça desafiador, forçando o detetive e o leitor a separar verdades de mentiras.",
            "Fazer o livro ficar com número par de páginas para facilitar o trabalho gráfico da editora.",
            "Provar que crimes cometidos durante o dia dispensam a atuação de peritos de laboratório.",
            "Convencer o leitor a não prestar depoimentos em delegacias de polícia no mundo real."
        ],
        "Contradições em depoimentos testam o discernimento do investigador e do leitor na busca por consistência."
    ),
    # Q38 (C)
    (
        "Analise: 'A casa não estava vazia: sentia olhos invisíveis cravados na minha nuca a cada passo'. O efeito pretendido é:",
        [
            "Comprovar que a residência contava com modernos espelhos reflexivos de decoração.",
            "Explicar que a iluminação solar atingia as janelas de vidro com intensidade excessiva.",
            "Provocar a sensação claustrofóbica de perseguição e vigilância sobrenatural ou oculta.",
            "Narrar uma consulta oftalmológica de rotina realizada em ambulatório comunitário.",
            "Descrever um jogo infantil de esconde-esconde realizado entre irmãos durante a tarde."
        ],
        "A sensação de estar sendo observado no escuro aciona o instinto de alerta e paranoia na narrativa de suspense."
    ),
    # Q39 (D)
    (
        "Ao investigar um roubo em uma joalheria, o detetive descobre que a vitrine foi quebrada de dentro para fora. Isso indica que:",
        [
            "O vento da tempestade noturna tinha força suficiente para estilhaçar vidros temperados.",
            "Os vidros da loja foram fabricados com defeitos estruturais na fábrica especializada.",
            "Os ladrões usaram um guindaste de obras pesadas para retirar as pedras preciosas da rua.",
            "O crime foi uma simulação planejada por alguém que já estava no interior do estabelecimento.",
            "Os compradores de joias esqueceram de pagar as contas antes de saírem do prédio comercial."
        ],
        "A direção dos estilhaços revela se o impacto partiu do exterior ou se tratou de forjação interna do delito."
    ),
    # Q40 (E)
    (
        "Qual é a importância pedagógica de analisar narrativas de enigma e terror no 7º ano do Ensino Fundamental?",
        [
            "Incentivar os estudantes a praticarem pegadinhas assustadoras contra vizinhos da escola.",
            "Substituir o estudo das ciências naturais por histórias inventadas de assombração antiga.",
            "Ensinar os alunos a criarem perfis falsos nas redes sociais para contar mentiras a amigos.",
            "Eliminar a necessidade de leitura de obras poéticas e crônicas do currículo escolar oficial.",
            "Desenvolver o raciocínio dedutivo, a sensibilidade estética e a leitura crítica e investigativa."
        ],
        "O estudo desses gêneros afia o pensamento lógico dedutivo, amplia o repertório literário e apura a interpretação."
    ),

    # =============================================================
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # =============================================================
    # Q41 (A)
    (
        "Em um conto policial clássico, o barão é encontrado morto em seu escritório trancado por dentro. Não há marcas de arrombamento. Como o investigador deve abordar a hipótese de crime impossível?",
        [
            "Investigar passagens ocultas, mecanismos de tranca acionados por fios externos ou substâncias de efeito retardado.",
            "Declarar que o crime foi cometido por espíritos invisíveis e arquivar o inquérito policial.",
            "Acusar o primeiro criado da casa sem necessidade de apresentar provas materiais perante o tribunal.",
            "Concluir que o barão faleceu por causas naturais sem necessidade de laudos periciais médicos.",
            "Abandonar o caso afirmando que a física moderna não consegue explicar portas com fechaduras de ferro."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** No mistério de quarto fechado, a aparente impossibilidade física desafia a inteligência dedutiva do investigador.\n>\n"
            "> - **Etapa 2:** O detetive investiga mecanismos mecânicos sutis (fios, venenos lentos, truques de tranca) ou saídas ocultas, preservando a coerência racional."
        )
    ),
    # Q42 (B)
    (
        "Considere o trecho: 'O assoalho rangia em passos compassados. Olhou pelo buraco da fechadura e viu apenas um olho vermelho fitando-o do outro lado'. Analise o efeito estético produzido.",
        [
            "A cena expressa o triunfo da pesquisa biológica sobre o estudo de tecidos oculares de primatas.",
            "A cena conjuga suspense auditivo e choque visual simétrico, gerando terror psicológico de confronto direto.",
            "O texto apresenta relato técnico de engenharia de segurança residencial para fechaduras de portas.",
            "O excerto tem caráter estritamente humorístico, visando arrancar risos do leitor no recreio.",
            "A passagem é um exemplo de crônica jornalística sobre os perigos da falta de luz nas cidades."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A narrativa constrói tensão gradual pelo som dos passos que se aproximam da porta trancada.\n>\n"
            "> - **Etapa 2:** A revelação do olho vigiando pelo outro lado subverte a expectativa do espião, transformando o observador em presa acuada."
        )
    ),
    # Q43 (C)
    (
        "Durante um interrogatório, o suspeito afirma que às 21h caminhava sob forte chuva na avenida central, mas suas botas e calças estavam totalmente secas às 21h15. O detetive conclui que:",
        [
            "O tecido da calça foi confeccionado com tecnologia impermeável espacial desconhecida na época.",
            "A chuva que caiu na cidade era invisível e não possuía a capacidade de molhar pedestres na rua.",
            "O depoimento é falso e o álibi desmorona perante a evidência material de ausência de umidade.",
            "O suspeito utilizou um guarda-chuva de aço que cobria todo o seu corpo até a altura do chão.",
            "A polícia deve pedir desculpas ao depoente por notar detalhes de vestuário durante o depoimento."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A contradição entre o relato verbal (caminhada na tempestade) e a realidade física (roupas secas) expõe a inconsistência do depoimento.\n>\n"
            "> - **Etapa 2:** O vestígio material desmente o álibi, demonstrando que o suspeito estava abrigado em recinto fechado no momento do crime."
        )
    ),
    # Q44 (D)
    (
        "Analise: Um conto de terror descreve durante três páginas um vulto preto parado na ponta da cama. No final, descobre-se que era apenas um casaco esquecido no cabide. Essa conclusão pode frustrar o leitor porque:",
        [
            "Casacos de inverno não possuem autorização legal para permanecerem pendurados em dormitórios.",
            "A literatura de terror exige que todos os personagens sejam atacados por monstros gigantescos.",
            "O leitor esperava que o casaco fosse confeccionado em tecido colorido de algodão egípcio.",
            "A montanha de tensão criada resultou em uma explicação anticlimática e excessivamente banal.",
            "O autor cometeu plágio ao descrever móveis que já existiam em outros contos do século dezenove."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Criar expectativa aterrorizante desmedida para resolvê-la com engano trivial configura o recurso do anticlímax defeituoso.\n>\n"
            "> - **Etapa 2:** A quebra desproporcional entre a carga emocional acumulada e a futilidade da revelação gera decepção e quebra de tensão estética."
        )
    ),
    # Q45 (E)
    (
        "Em uma mansão isolada na serra, a linha telefônica é cortada, a ponte de acesso desmorona com a chuva e um dos convidados desaparece. O que essa configuração espacial produz na narrativa?",
        [
            "Permite que os moradores organizem uma gincana de pesca esportiva no lago próximo ao jardim.",
            "Facilita o atendimento médico de emergência através de ambulâncias de cidades vizinhas.",
            "Garante que os convidados tenham tempo livre para terminar a leitura de romances policiais.",
            "Elimina a necessidade de investigação, pois acidentes geográficos dispensam apuração policial.",
            "Cria o isolamento claustrofóbico clássico, onde os personagens sabem que o perigo está entre eles."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O corte dos meios de fuga e comunicação isola o grupo, estabelecendo o confinamento espacial dramático.\n>\n"
            "> - **Etapa 2:** Com as saídas bloqueadas, o culpado é necessariamente um dos presentes, amplificando a paranoia e a suspeição recíproca."
        )
    ),
    # Q46 (A)
    (
        "O detetive observa que na mesa do banquete havia três xícaras de café: duas com manchas de batom vermelho e uma limpa. Duas mulheres e um homem jantaram no local. A dedução lógica primária é:",
        [
            "O homem utilizou a xícara sem batom, ou uma das mulheres não usava cosmético nos lábios.",
            "Todos os convidados da mesa resolveram tomar café utilizando apenas uma colher de prata.",
            "O mordomo da casa esqueceu de lavar a louça antes de colocar os talheres sobre a toalha.",
            "As duas mulheres dividiram a mesma xícara para economizar o café preparado na cozinha.",
            "O homem não tomou nenhuma bebida quente durante o jantar por preferir sucos gelados."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O vestígio cosmético correlaciona-se diretamente com o hábito de maquiagem dos presentes à mesa.\n>\n"
            "> - **Etapa 2:** A dedução orienta o cruzamento de dados: mapear quem usava batom naquela noite delimita quem manipulou cada utensílio."
        )
    ),
    # Q47 (B)
    (
        "Em contos de terror como os de Lygia Fagundes Telles, o mistério muitas vezes não apresenta monstros sobrenaturais, mas sim crueldades humanas cotidianas. Essa escolha artística demonstra que:",
        [
            "A autora desconhecia os contos de fadas tradicionais que trazem dragões e bruxas com vassouras.",
            "O verdadeiro horror pode residir nas relações humanas, na frieza afetiva e no abandono moral.",
            "Histórias de terror sem sangue e monstros são proibidas pelo regulamento das feiras literárias.",
            "A literatura brasileira não tem competência técnica para descrever cenários de ficção científica.",
            "Os leitores preferem histórias sem conflitos dramáticos para ler antes de dormir à noite."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O terror contemporâneo desloca o medo do fantástico externo para os abismos psicológicos e a perversidade da vida real.\n>\n"
            "> - **Etapa 2:** O leitor confronta-se com a frieza de pessoas comuns, gerando inquietação ética e profunda reflexão existencial."
        )
    ),
    # Q48 (C)
    (
        "Um investigador descobre que a carta ameaçadora foi digitada em uma máquina de escrever mecânica com a letra 'e' ligeiramente torta e gasta no canto superior. Qual é o valor pericial desse dado?",
        [
            "Permite calcular o preço cobrado pela manutenção de teclados em oficinas especializadas.",
            "Indica que o autor da carta desconhecia as regras de acentuação gráfica da língua portuguesa.",
            "Constitui pista genuína de confronto mecânico que vincula a carta a um aparelho específico.",
            "Comprova que a carta foi redigida por uma criança que ainda aprendia a digitar textos.",
            "Obriga a polícia a apreender todas as máquinas de escrever existentes no território nacional."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Defeitos mecânicos singulares funcionam como 'assinatura pericial' indelével de instrumentos de escrita pré-digitais.\n>\n"
            "> - **Etapa 2:** Localizar o aparelho que produz o mesmo defeito na letra 'e' vincula o documento ao seu proprietário com segurança probatória."
        )
    ),
    # Q49 (D)
    (
        "Analise: 'A cada batida na porta, a madeira gemia. Ele sabia que se abrisse, encontraria o horror; se não abrisse, a porta cederia'. Que dilema psicológico se estabelece?",
        [
            "Uma hesitação esportiva sobre qual jogo de tabuleiro os convidados escolherão para a noite.",
            "Um conflito contábil sobre o custo de compra de uma nova porta reforçada com barras de aço.",
            "Uma dúvida de trânsito sobre a direção correta para sair da garagem do casarão antigo.",
            "Uma armadilha claustrofóbica em que ambas as opções conduzem ao confronto inevitável com o terror.",
            "Um desacordo familiar sobre o horário de atendimento de corretores de imóveis no bairro."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A narrativa retira as opções de fuga do personagem, fechando o cerco dramático em torno de sua vulnerabilidade.\n>\n"
            "> - **Etapa 2:** O dilema entre a ação aterrorizante e a inação fatal estica a angústia psicológica até o ápice do clímax narrativo."
        )
    ),
    # Q50 (E)
    (
        "Em uma trama policial, o herdeiro milionário tinha dívidas de jogo e precisava do dinheiro da herança, mas no horário do crime estava em um banquete com cinquenta testemunhas. Como o detetive avalia esse suspeito?",
        [
            "O detetive descarta o herdeiro de forma definitiva por entender que milionários nunca cometem crimes.",
            "O detetive prende o herdeiro na hora por considerar que dívidas financeiras comprovam homicídio.",
            "O detetive obriga as cinquenta testemunhas a pagarem as dívidas de jogo acumuladas pelo jovem.",
            "O detetive cancela o inquérito policial e declara que a vítima faleceu por vontade própria.",
            "O detetive reconhece o móvel forte, mas investiga a possibilidade de o crime ter sido executado por mandante."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O álibi pessoal sólido afasta a autoria material direta daquele suspeito no horário do crime.\n>\n"
            "> - **Etapa 2:** A motivação financeira contundente impõe a hipótese de mandante: o investigado planejou o delito contratando terceiros para a execução."
        )
    ),
    # Q51 (A)
    (
        "Considere: 'O narrador descreve minuciosamente o olhar vidrado de um corvo pousado sobre um busto, repetindo a palavra Nunca mais'. O efeito pretendido por Edgar Allan Poe é:",
        [
            "Construir a obsessão fúnebre e a tortura psicológica do homem que lamenta a perda eterna da amada.",
            "Apresentar uma aula prática de ornitologia sobre hábitos migratórios de aves silvestres pretas.",
            "Demonstrar que estátuas de mármore atraem pássaros durante as noites de tempestade de inverno.",
            "Fazer uma crítica cômica contra a presença de animais de penas em bibliotecas domésticas.",
            "Explicar como adestrar aves para que aprendam palavras em língua inglesa com facilidade."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O corvo atua como símbolo fúnebre implacável que não dialoga, apenas reitera a palavra de desespero ('Nevermore').\n>\n"
            "> - **Etapa 2:** A repetição hipnótica corrói a lucidez do narrador, materializando a dor incurável do luto e a descida à loucura."
        )
    ),
    # Q52 (B)
    (
        "Um conto policial relata que o assassino deixou uma pegada profunda de barro perto do corpo. Ao examinar a pegada, o detetive nota que o pé direito afundou muito mais que o esquerdo. O que isso revela?",
        [
            "O criminoso usava sapatos de números diferentes comprados em lojas de calçados populares.",
            "O agressor claudicava da perna direita ou carregava um fardo muito pesado sobre esse mesmo lado.",
            "A terra do jardim possuía composições químicas desiguais ao longo da mesma linha de passos.",
            "O assassino dançava passos de valsa enquanto fugia da mansão durante a tempestade noturna.",
            "A pegada foi forjada por crianças que brincavam de modelar argila no canteiro da casa."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A física da pressão e da massa determina que maior afundamento decorre de sobrecarga de peso ou defeito de marcha.\n>\n"
            "> - **Etapa 2:** A dedução fornece traços físicos cruciais do suspeito (manco da perna direita ou transportando carga pesada do corpo da vítima)."
        )
    ),
    # Q53 (C)
    (
        "Analise: 'No quarto de hotel, tudo estava impecável, exceto por um quadro antigo levemente torto na parede'. Em uma história de suspense, esse detalhe opera como:",
        [
            "Uma prova de que os funcionários da limpeza urbana esqueceram de espanar o pó da moldura.",
            "Uma tentativa do arquiteto de criar um ambiente moderno e descontraído para os turistas da serra.",
            "Uma pista sutil que atrai o olhar atento, sugerindo a existência de cofre ou passagem secreta.",
            "Um comprovante de que o quadro foi pintado por artistas expressionistas do século passado.",
            "Uma declaração de que os quadros antigos perdem o alinhamento com a força da gravidade terrestre."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Em ambientes simétricos, a assimetria pontual (o quadro torto) funciona como quebra visual propositada pelo autor.\n>\n"
            "> - **Etapa 2:** O elemento orienta a investigação do detetive para o esconderijo oculto atrás da tela, impulsionando a revelação do enigma."
        )
    ),
    # Q54 (D)
    (
        "Em um conto de terror, o protagonista decide passar a noite em uma capela abandonada para provar que não tem medo de lendas. Essa escolha narrativa serve para:",
        [
            "Comprovar que o estudante domina as regras de convivência comunitária em templos sagrados.",
            "Garantir que a prefeitura realize reformas de restauração patrimonial nas colunas do prédio.",
            "Permitir que os leitores aprendam noções de arquitetura barroca e gótica em manuais escolares.",
            "Estabelecer a desmesura (húbris) do herói cético que desafia o perigo e sofrerá as consequências.",
            "Avisar as famílias de que capelas antigas possuem correntes de ar frias durante as madrugadas."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O ceticismo desafiador do protagonista coloca-o conscientemente em território vulnerável e isolado.\n>\n"
            "> - **Etapa 2:** A postura arrogante prepara a punição dramática clássica do terror, onde a razão desmorona diante do horror desconhecido."
        )
    ),
    # Q55 (E)
    (
        "O detetive Dupin encontra a carta roubada não dentro de um cofre secreto blindado, mas aberta e amarrotada em um porta-cartas visível a todos. Essa solução genial demonstra que:",
        [
            "O ladrão da carta sofria de perda crônica de memória e não sabia onde guardar papéis de valor.",
            "A polícia já havia revistado a mansão inteira e encontrado a carta no primeiro dia de buscas.",
            "O dono da casa contratou advogados para devolver o documento confidencial aos cofres públicos.",
            "Os correios entregaram a correspondência no endereço errado por erro na leitura do código postal.",
            "A melhor forma de ocultar um objeto é deixá-lo tão exposto e evidente que ninguém desconfie de sua relevância."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** No conto clássico A Carta Roubada de Poe, a polícia procurou em esconderijos complexos e microscópicos.\n>\n"
            "> - **Etapa 2:** Dupin aplicou psicologia dedutiva superior: antecipou que o criminoso usaria a obviedade extrema para despistar as buscas obsessivas."
        )
    ),
    # Q56 (A)
    (
        "Analise: 'O autor de mistério faz o leitor suspeitar do sobrinho ganancioso, da viúva misteriosa e do cocheiro nervoso'. Esse procedimento estrutural visa:",
        [
            "Distribuir suspeitas equilibradas no círculo de personagens, mantendo o suspense e o enigma ativos.",
            "Obrigar que a polícia municipal prenda os três personagens para que confessem crimes do passado.",
            "Demonstrar que pessoas que exercem a profissão de cocheiro não merecem confiança comunitária.",
            "Aumentar o preço de venda dos livros impressos por conterem maior quantidade de páginas escritas.",
            "Provar que heranças familiares devem ser sempre doadas para instituições de acolhimento de idosos."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O suspense policial requer que múltiplos suspeitos possuam motivações concorrentes e oportunidades viáveis.\n>\n"
            "> - **Etapa 2:** A dispersão calculada de indícios desafia o discernimento do leitor, preservando o impacto surpresa do desfecho final."
        )
    ),
    # Q57 (B)
    (
        "Em contos de terror, a hesitação entre uma explicação racional (delírio febril) e uma causa sobrenatural (fantasma real) é sustentada até o fim quando o autor:",
        [
            "Afirma categoricamente no primeiro capítulo que todos os fantasmas da história são verdadeiros.",
            "Deixa vestígios materiais ambíguos que podem ser explicados tanto pela mente quanto pelo sobrenatural.",
            "Explica de forma didática todas as fórmulas de medicamentos usados para combater alucinações.",
            "Faz o narrador acordar de um sonho tranquilo e comemorar com os amigos em um parque de diversões.",
            "Solicita que os leitores façam uma votação em sala de aula para escolher o final da narrativa."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A hesitação fantástica (Todorov) vive da sustentação da dúvida: o texto não fecha portas para nenhuma das duas leituras.\n>\n"
            "> - **Etapa 2:** Ao fornecer indícios que comportam leitura psicológica ou mística, o autor transfere a decisão inquietante para a mente do leitor."
        )
    ),
    # Q58 (C)
    (
        "O detetive analisa a mensagem de resgate: 'Entregue o dinheiro no porto às 23h sem polícia'. A frase foi montada recortando palavras de jornais do mesmo dia. Isso revela que:",
        [
            "O criminoso não sabia escrever à mão por falta de escolaridade comprovada em certidões.",
            "O autor do crime utilizava tesouras cirúrgicas de titânio de alta precisão em sua profissão.",
            "O sequestrador agiu preventivamente para ocultar sua caligrafia e planejou o ato no mesmo dia.",
            "O jornal diário publicou anúncios publicitários incentivando a prática de crimes nas docas.",
            "O resgate foi pago em moeda estrangeira sem necessidade de conversão pelas casas de câmbio."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O recorte de periódicos é método clássico de disfarce gráfico para burlar exames grafotécnicos de escrita.\n>\n"
            "> - **Etapa 2:** O fato de o jornal ser daquela data específica atesta contemporaneidade e premeditação imediata no local da ocorrência."
        )
    ),
    # Q59 (D)
    (
        "Considere: Um conto de suspense narra o som de passos se aproximando de uma porta. O autor gasta quatro parágrafos descrevendo o coração, a respiração e a sombra sob a soleira. Essa técnica chama-se:",
        [
            "Antítese lírica de rimas poéticas aplicada à descrição de mobílias antigas de madeira.",
            "Ironia dramática utilizada em esquetes de comédia para divertir plateias de teatro infantil.",
            "Resumo conciso de fatos históricos ocorrido em batalhas marítimas de séculos passados.",
            "Dilatação temporal psicológica, desacelerando a ação para esticar o suspense ao limite.",
            "Hipérbole descritiva para justificar a compra de novas portas reforçadas para o quarto."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O tempo psicológico descola-se do tempo cronológico: segundos reais transformam-se em minutos de leitura intensa.\n>\n"
            "> - **Etapa 2:** A desaceleração sensorial estica a ansiedade do leitor, construindo a atmosfera perfeita para o clímax."
        )
    ),
    # Q60 (E)
    (
        "Ao término da leitura de uma antologia de contos de enigma e terror, qual síntese teórica expressa o valor formativo dessas narrativas para o jovem?",
        [
            "Ensinar receitas culinárias tradicionais que utilizam ingredientes colhidos em florestas úmidas.",
            "Aprender a fabricar gazuas e chaves falsas para abrir fechaduras trancadas em salas de aula.",
            "Acreditar que os problemas sociais e criminais das metrópoles devem ser resolvidos por justiceiros.",
            "Substituir o estudo de gramática e redação por campeonatos de jogos de fuga em tabuleiros.",
            "Aprimorar o raciocínio dedutivo, a sensibilidade estética e a compreensão das luzes e sombras humanas."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O conto policial desenvolve o rigor da razão analítica, da lógica probatória e do valor da verdade e da justiça.\n>\n"
            "> - **Etapa 2:** O conto de terror refina a empatia com as fragilidades humanas, ensinando o leitor a encarar seus medos com sensibilidade poética."
        )
    )
]

def validar_regras():
    print(f"Total de questões: {len(raw_questions)}")
    assert len(raw_questions) == 60, f"Esperava 60 questões, obteve {len(raw_questions)}"
    
    # 1. Contagem do gabarito
    cont = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    for g in gabaritos:
        cont[g] += 1
    print("Contagem do gabarito:", cont)
    for letra, qtd in cont.items():
        assert qtd == 12, f"Erro no gabarito: {letra} possui {qtd} ocorrências!"

    # 2. Comprimento e termos proibidos
    termos_proibidos = [
        "consubstancia", "prerrogativa", "prescinde", "inexorável", "efêmera",
        "estamental", "macroeconômico", "deixis", "dêitico", "oração reduzida",
        "mesóclise", "dicotomia", "assertiva", "elucubração", "ensejando", "R$"
    ]
    for idx, (enunc, alts, res) in enumerate(raw_questions):
        q_num = idx + 1
        assert len(enunc) <= 420, f"Q{q_num}: Enunciado com {len(enunc)} chars (> 420)"
        for a_idx, alt in enumerate(alts):
            assert len(alt) <= 210, f"Q{q_num} alt {chr(97+a_idx)}: {len(alt)} chars (> 210)"
        
        texto_completo = enunc + " " + " ".join(alts) + " " + (res if isinstance(res, str) else "")
        for t in termos_proibidos:
            assert t.lower() not in texto_completo.lower(), f"Q{q_num}: termo proibido '{t}' detectado!"

    # 3. Similaridade cruzada (< 55%)
    enunciados = [q[0] for q in raw_questions]
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            r = difflib.SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            assert r < 0.55, f"Q{i+1} e Q{j+1} similares ({r*100:.1f}%): '{enunciados[i][:40]}' vs '{enunciados[j][:40]}'"

    # 4. Prefixo de 3 palavras (<= 6)
    prefixos = {}
    for enunc in enunciados:
        palavras = enunc.strip().split()
        if len(palavras) >= 3:
            pfx = " ".join(palavras[:3]).lower()
            prefixos[pfx] = prefixos.get(pfx, 0) + 1
    max_pfx = max(prefixos.values())
    print(f"Máximo de repetição de prefixo de 3 palavras: {max_pfx}")
    assert max_pfx <= 6, f"Prefixo excedeu limite de 6 repetições: {prefixos}"

def gerar_markdown():
    header = """---
série: "7º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Artístico-Literário"
objeto_de_conhecimento: "A Narrativa de Enigma, Contos Policiais e de Terror/Mistério: Estrutura da Trama, Pistas Verdadeiras e Falsas, Clímax e Atmosfera"
habilidades: "EF67LP27, EF67LP28, EF69LP44, EF69LP47"
ebook_fonte: "ef67lp27-ef67lp28-conto-policial-enigma.md"
total_exercicios: 60
distribuicao: "20 básicos, 20 intermediários, 20 difíceis"
distribuicao_gabarito: "12 A, 12 B, 12 C, 12 D, 12 E"
tempo_estimado_resolucao: "120-150 minutos"
status_de_revisao: "Homologado"
fonte_bibliografica: "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CANDIDO, Antonio. O Direito à Literatura. In: Vários Escritos. 5. ed. Rio de Janeiro: Ouro sobre Azul, 2011; DOYLE, Arthur Conan. As Aventuras de Sherlock Holmes. Tradução de Maria Luiza X. de A. Borges. Rio de Janeiro: Zahar, 2012; POE, Edgar Allan. Ficção Completa, Poesia & Ensaios. Tradução de Oscar Mendes. Rio de Janeiro: Nova Aguilar, 2008; TODOROV, Tzvetan. As Estruturas Narrativas. São Paulo: Perspectiva, 2003."
---

# Banco de Exercícios: A Narrativa de Enigma, Contos Policiais e de Terror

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
        tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF67LP27, EF67LP28, EF69LP44, EF69LP47 | dificuldade: {dif} | objeto: narrativa-enigma-policial-terror -->\n"
        body.append(tag)
        body.append(f"### Questão {q_num:02d}\n\n")
        body.append(f"{enunc}\n\n")
        
        for alt_letter, alt_text in zip("abcde", alts):
            body.append(f"{alt_letter}) {alt_text}\n")
        body.append("\n")
        
        body.append(f"> **Gabarito:** ({gab})\n>\n")
        if q_num <= 40:
            body.append(f"> **Resolução:** Alternativa ({gab}). {res}\n\n")
        else:
            body.append(f"> **Resolução:** {res}\n\n")

    footer = """## Referências Bibliográficas

1. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
2. CANDIDO, Antonio. **O Direito à Literatura**. In: Vários Escritos. 5. ed. Rio de Janeiro: Ouro sobre Azul, 2011.
3. DOYLE, Arthur Conan. **As Aventuras de Sherlock Holmes**. Tradução de Maria Luiza X. de A. Borges. Rio de Janeiro: Zahar, 2012.
4. POE, Edgar Allan. **Ficção Completa, Poesia & Ensaios**. Tradução de Oscar Mendes. Rio de Janeiro: Nova Aguilar, 2008.
5. TODOROV, Tzvetan. **As Estruturas Narrativas**. São Paulo: Perspectiva, 2003.
"""

    return header + "".join(body) + footer

if __name__ == "__main__":
    validar_regras()
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 18!")

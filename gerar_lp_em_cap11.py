# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 11
Objeto: Figuras de Linguagem I: Figuras de Palavra (Tropos) e Figuras de Pensamento
Habilidades: EM13LP06, EM13LGG103
Destino: content/medio/volume-unico/lingua-portuguesa/cap-11-figuras-palavra-pensamento/ebooks/em-lp-c11-obj1-tropos-figuras-pensamento-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-11-figuras-palavra-pensamento\ebooks\em-lp-c11-obj1-tropos-figuras-pensamento-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c11.md"
habilidade = "EM13LP06"
slug_objeto = "figuras-palavra-pensamento"
ebook_fonte = "em-lp-c11-obj1-tropos-figuras-pensamento.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "Como a teoria literária define a figura de linguagem denominada metáfora?",
        [
            "Comparação implícita sem conectivo, fundada em analogia subjetiva entre termos.",
            "Exagero proposital e desmedido com o objetivo de impressionar o ouvinte.",
            "Substituição de um termo por outro em virtude de contiguidade material real.",
            "Invocação solene e apaixonada dirigida a elementos inanimados da natureza.",
            "Atenuação de expressões duras com o propósito de evitar constrangimentos sociais."
        ],
        "A",
        "A metáfora opera uma transferência de significado por semelhança ou analogia implícita, dispensando conectivos comparativos formais (ex: 'Seus olhos são faróis')."
    ),
    # q02 - B
    (
        "No fragmento 'Aquele jovem devorou três pratos de feijoada no almoço', qual modalidade de metonímia se verifica?",
        [
            "Substituição do autor pela obra literária.",
            "Emprego do continente pelo conteúdo.",
            "Troca do instrumento pelo profissional habilitado.",
            "Utilização da matéria pelo objeto manufaturado.",
            "Substituição do efeito pela causa antecedente."
        ],
        "B",
        "Em 'devorou três pratos', o continente (o recipiente de louça) é utilizado metonimicamente para designar o conteúdo (a comida contida nele)."
    ),
    # q03 - C
    (
        "Dentre as expressões a seguir, qual constitui um exemplo consagrado de catacrese na língua portuguesa?",
        [
            "O vento sussurrava segredos aos amantes.",
            "Ele chorou rios de lágrimas no enterro.",
            "O dente de alho foi picado pelo cozinheiro.",
            "Aquele diplomata possui um coração de ouro.",
            "Os sinos de bronze dobraram na catedral."
        ],
        "C",
        "'Dente de alho' é catacrese: uma metáfora fossilizada pelo uso comum que supre a carência de um termo anatômico específico no idioma."
    ),
    # q04 - D
    (
        "Qual verso exemplifica de maneira irrefutável o recurso estilístico da sinestesia?",
        [
            "A cidade adormeceu sob o manto frio da noite escura.",
            "O sol despontou radiante no horizonte azul do oceano.",
            "O guerreiro lutou como um leão bravo na trincheira.",
            "A cantora entoou uma canção com voz doce e aveludada.",
            "O silêncio do deserto era quebrado pelo vento forte."
        ],
        "D",
        "'Voz doce e aveludada' cruza sensações auditivas (voz) com sensações gustativas (doce) e táteis (aveludada), caracterizando a sinestesia."
    ),
    # q05 - E
    (
        "Ao referir-se a Castro Alves como 'O Poeta dos Escravos', qual figura de linguagem foi empregada?",
        [
            "Metáfora animalizadora.",
            "Eufemismo abolicionista.",
            "Paradoxo histórico.",
            "Hipérbole retórica.",
            "Antonomásia (ou perífrase célebre)."
        ],
        "E",
        "Antonomásia é a substituição de um nome próprio por um epíteto ou perífrase consagrada que ressalta um atributo notável da personalidade."
    ),
    # q06 - B
    (
        "Considere os versos: 'Alegria e tristeza / habitam o mesmo peito'. Que figura de pensamento estrutura essa composição?",
        [
            "Hipérbole dramática.",
            "Antítese conceitual.",
            "Eufemismo consolador.",
            "Prosopopeia romântica.",
            "Apóstrofe lírica."
        ],
        "B",
        "A antítese aproxima conceitos opostos ('alegria' versus 'tristeza') que coexistem sem quebra da lógica formal do pensamento humano."
    ),
    # q07 - C
    (
        "Qual alternativa expressa um paradoxo (ou oxímoro) em sua formulação textual?",
        [
            "O aluno chegou muito atrasado para a aula matinal.",
            "Os operários construíram um arranha-céu altíssimo no centro.",
            "Vivia em uma alegre tristeza que não encontrava consolo.",
            "O homem simples vestia uma camisa de linho branco.",
            "As crianças corriam depressa pela praia deserta da ilha."
        ],
        "C",
        "'Alegre tristeza' reúne dois atributos logicamente incompatíveis no mesmo estado de espírito, gerando um paradoxo insolúvel na razão linear."
    ),
    # q08 - D
    (
        "Na oração 'Ele faltou com a verdade durante o depoimento na comissão', qual recurso semântico atenuador foi mobilizado?",
        [
            "Catacrese discursiva.",
            "Ironia sarcástica.",
            "Hipérbole jurídica.",
            "Eufemismo.",
            "Metonímia acidental."
        ],
        "D",
        "A locução 'faltou com a verdade' atua como eufemismo para suavizar a declaração direta de que a testemunha mentiu perante o colegiado."
    ),
    # q09 - E
    (
        "Identifique a sentença que recorre à hipérbole para enfatizar o sentimento do enunciador:",
        [
            "O atleta caminhou lentamente até a linha de chegada.",
            "A mãe abraçou o filho carinhosamente no aeroporto.",
            "O professor explicou a teoria com calma e paciência.",
            "O jovem leu o romance policial em duas tardes de chuva.",
            "Já te pedi um milhão de vezes para ter mais cuidado com os livros."
        ],
        "E",
        "'Um milhão de vezes' é um manifesto exagero intencional (hipérbole) para realçar a insistência reiterada do pedido."
    ),
    # q10 - A
    (
        "No fragmento 'A lua espiava os amantes através da fresta da cortina', qual figura de pensamento atribui traços humanos ao astro celeste?",
        [
            "Personificação (ou prosopopeia).",
            "Antítese cósmica.",
            "Eufemismo amoroso.",
            "Gradação ascendente.",
            "Paradoxo visual."
        ],
        "A",
        "A personificação (ou prosopopeia) consiste em atribuir ações, sentimentos ou comportamentos humanos a seres inanimados ou animais (a lua espiar)."
    ),
    # q11 - C
    (
        "Qual é a distinção estrutural entre uma metáfora e uma comparação explícita (símile)?",
        [
            "A metáfora exige obrigatoriamente verbos no pretérito e a comparação no presente.",
            "A metáfora ocorre apenas na poesia e a comparação pertence à prosa científica.",
            "A comparação explícita utiliza conectivos comparativos (como, tal qual); a metáfora dispensa conectivo.",
            "A comparação expressa ideias absurdas e a metáfora descreve a realidade de fato.",
            "Não existe nenhuma distinção estilística, sendo ambos os termos sinônimos absolutos."
        ],
        "C",
        "A comparação explícita declara formalmente o nexo comparativo por meio de conectivos ('Ela é forte como uma leoa'); a metáfora funde os termos diretamente ('Ela é uma leoa')."
    ),
    # q12 - D
    (
        "Em 'Gosto de ler Machado de Assis antes de dormir', a figura de linguagem presente classifica-se como:",
        [
            "Hipérbole de intensidade literária.",
            "Catacrese de suporte de papel.",
            "Sinestesia visual e tátil.",
            "Metonímia (o autor pela obra).",
            "Antítese entre vigília e sono."
        ],
        "D",
        "Ninguém lê o corpo biológico do escritor; lê-se a sua produção literária. A substituição do livro pelo nome do autor é a clássica metonímia 'autor pela obra'."
    ),
    # q13 - E
    (
        "No verso de Gonçalves Dias 'O céu, a terra, o mar, tudo me fala de ti', qual progressão oratória se faz presente?",
        [
            "Eufemismo atenuador.",
            "Ironia depreciativa.",
            "Apóstrofe invocativa com paradoxo.",
            "Catacrese marinha.",
            "Gradação enumerativa com síntese conclusiva."
        ],
        "E",
        "O encadeamento progressivo dos elementos do cosmos ('o céu, a terra, o mar') culminando no pronome 'tudo' caracteriza a gradação enumerativa ascendente."
    ),
    # q14 - A
    (
        "Assinale o enunciado que contém um exemplo autêntico de apóstrofe segundo a tradição clássica:",
        [
            "Deus! ó Deus! onde estás que não respondes?",
            "O tempo passou rapidamente durante as férias escolares.",
            "Aquele casarão antigo possuía mais de vinte janelas.",
            "O vento soprava com violência sobre a colina rochosa.",
            "Eles compraram todos os mantimentos na feira semanal."
        ],
        "A",
        "A apóstrofe consiste na interrupção do discurso para dirigir uma interpelação ou invocação apaixonada a uma entidade real ou sobrenatural ('Deus! ó Deus!')."
    ),
    # q15 - B
    (
        "Considere a afirmação: 'Que beleza de pontualidade: a reunião marcada para as oito começou às dez!'. Qual figura de linguagem comanda o tom crítico?",
        [
            "Metonímia orçamentária.",
            "Ironia sarcástica.",
            "Sinestesia temporal.",
            "Paradoxo numérico.",
            "Catacrese administrativa."
        ],
        "B",
        "A ironia afirma o oposto do que se pretende comunicar ('Que beleza de pontualidade!') com o propósito inequívoco de censurar e satirizar o atraso manifesto."
    ),
    # q16 - D
    (
        "Na locução cotidiana 'embarcar no avião', qual fenômeno semântico justifica o emprego do verbo?",
        [
            "Metonímia por contiguidade territorial aérea.",
            "Hipérbole de velocidade de cruzeiro.",
            "Sinestesia que mistura o voo e o mar.",
            "Catacrese, estendendo o verbo do meio náutico (barco) para a navegação aérea.",
            "Antítese que contrapõe a água e o ar atmosférico."
        ],
        "D",
        "Por carência de um verbo exclusivo para entrar no avião, o português adotou a catacrese 'embarcar' (originalmente restrito a entrar em barco/barca)."
    ),
    # q17 - E
    (
        "Em 'A Cidade Maravilhosa continua encantando turistas do mundo inteiro', o termo em destaque constitui:",
        [
            "Eufemismo turístico.",
            "Hipérbole geográfica.",
            "Sinestesia sensorial visual.",
            "Catacrese urbanística.",
            "Antonomásia (perífrase designativa do Rio de Janeiro)."
        ],
        "E",
        "'A Cidade Maravilhosa' é a antonomásia consagrada pela cultura popular e literária para nomear a cidade do Rio de Janeiro."
    ),
    # q18 - A
    (
        "Qual das seguintes frases fundamenta sua expressividade no cruzamento entre sensações de paladar e audição?",
        [
            "O maestro produziu um acorde amargo que incomodou os espectadores.",
            "A lâmpada amarela iluminava o quarto pequeno da pensão.",
            "O vento gelado soprava forte pela fresta da porta de madeira.",
            "A mãe sentiu o perfume das flores trazidas pelos filhos.",
            "O automóvel veloz cruzou a avenida em alta velocidade."
        ],
        "A",
        "A expressão 'acorde amargo' combina um estímulo auditivo ('acorde musical') com uma percepção gustativa ('amargo'), configurando sinestesia genuína."
    ),
    # q19 - B
    (
        "No fragmento 'A espada de ferro cortou as esperanças daquele povo', como se classificam as duas figuras presentes respectivamente?",
        [
            "Catacrese na primeira palavra e eufemismo na segunda.",
            "Metonímia da matéria pelo objeto ('espada de ferro') e metáfora na 'espada que corta esperanças'.",
            "Hipérbole militar e sinestesia gustativa alimentar.",
            "Antítese moral e prosopopeia da arma bélica.",
            "Apóstrofe lírica e antonomásia de guerra colonial."
        ],
        "B",
        "'Espada de ferro' é metonímia (matéria pelo instrumento militar) e 'cortar esperanças' é uma metáfora conotativa que projeta a lâmina sobre um sentimento abstrato."
    ),
    # q20 - C
    (
        "Ao ler a frase 'O silêncio gritava no corredor vazio do hospital', qual paradoxo e recurso de personificação se revelam?",
        [
            "A frase comete erro gramatical de concordância verbal com o sujeito singular.",
            "Trata-se de uma hipérbole cômica criada para assustar os funcionários noturnos.",
            "A ausência de som é personificada como um grito paradoxal, expressando angústia extrema no ambiente.",
            "O texto apresenta uma metonímia do hospital pelos médicos plantonistas.",
            "A oração é um eufemismo que busca suavizar a alta médica dos pacientes."
        ],
        "C",
        "O paradoxo 'o silêncio gritava' alia a personificação da mudez ao ato de berrar, transmitindo uma sensação desconcertante e aflitiva de vazio e tensão."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Considere o soneto barroco de Gregório de Matos: 'Nasce o Sol, e não dura mais que um dia, / Depois da Luz se segue a noite escura, / Em tristes sombras morre a formosura, / Em contínuas tristezas a alegria'. Quais figuras de linguagem comandam a visão trágica do mundo barroco nesses versos?",
        [
            "Catacrese temporal e eufemismo funerário.",
            "Sinestesia gustativa e antonomásia lírica.",
            "Metonímia do instrumento e hipérbole militar.",
            "Apóstrofe aos céus e gradação descendente cômica.",
            "Antíteses marcantes (Sol/noite, Luz/sombras, formosura/tristeza, alegria/tristezas) e personificação da efemeridade da vida."
        ],
        "E",
        "O Barroco brasileiro assenta-se na tensão constante de antíteses fundamentais (luz versus trevas, beleza versus morte, alegria versus tristeza), corporificando a angústia diante da fugacidade do tempo terreno."
    ),
    # q22 - A
    (
        "Em um romance naturalista, o autor escreve: 'A cidade era uma fera insaciável que devorava as levas de migrantes que desembarcavam na estação'. Qual análise estilística descreve o mecanismo dessa metáfora?",
        [
            "Trata-se de uma metáfora zoomórfica que animaliza a metrópole industrial, conferindo-lhe apetite predatório e desumanizador sobre os trabalhadores vulneráveis.",
            "Trata-se de uma comparação explícita com o emprego do conectivo subordinativo comparativo como.",
            "Constitui uma catacrese comum que supre a ausência de termos de engenharia urbana no idioma.",
            "Representa um eufemismo social que visa minimizar o sofrimento dos migrantes acolhidos pela cidade.",
            "É um exemplo de antonomásia que identifica o nome do prefeito responsável pela estação de trem."
        ],
        "A",
        "A zoomorfização da metrópole ('a cidade era uma fera insaciável') é uma metáfora poderosa da estética naturalista, na qual o meio urbano é retratado como um monstro biológico cruel que tritura a dignidade humana."
    ),
    # q23 - B
    (
        "Observe a oração: 'O navio singrou os mares bravios com seus vinte mastros imponentes'. Que figura de linguagem particular se manifesta no emprego da palavra 'mastros'?",
        [
            "Metáfora fundada na semelhança entre velas e tecidos finos.",
            "Metonímia do tipo sinédoque, na qual a parte ('mastros') é empregada para representar o todo ('navios').",
            "Catacrese de navegação colonial consagrada pelas caravelas portuguesas.",
            "Sinestesia que cruza a imponência visual com a bravura do mar tempestuoso.",
            "Paradoxo estilístico que torna a embarcação imune ao ataque das ondas oceânicas."
        ],
        "B",
        "Dizer 'vinte mastros' em lugar de 'vinte embarcações' exemplifica a sinédoque (modalidade de metonímia), na qual uma parte estrutural do objeto é tomada para designar a totalidade da embarcação."
    ),
    # q24 - C
    (
        "Considere o texto publicitário de um café especial: 'Experimente o calor aveludado e o aroma escuro da nossa torra artesanal'. Qual figura sensorial predomina no anúncio?",
        [
            "Antítese que contrapõe a temperatura do líquido à xícara de porcelana.",
            "Hipérbole comercial que promete acordar o consumidor instantaneamente.",
            "Sinestesia múltipla, combinando tato ('calor aveludado') e visão com olfato ('aroma escuro').",
            "Personificação dos grãos de café colhidos nas montanhas de Minas Gerais.",
            "Eufemismo que suaviza o amargor do produto perante os jurados de degustação."
        ],
        "C",
        "O anúncio explora a sinestesia ao conectar sensações térmicas e táteis ('calor aveludado') e visuais a estímulos olfativos ('aroma escuro'), provocando uma experiência sensorial imersiva no leitor."
    ),
    # q25 - D
    (
        "Em um discurso de denúncia social, o ativista afirma: 'Chamam o massacre de civis de pacificação; chamam a fome crônica de ajuste fiscal'. Que crítica George Orwell formulou contra esse tipo de procedimento linguístico?",
        [
            "Orwell defendeu que tais figuras constituem recursos poéticos indispensáveis ao embelezamento dos parlamentos.",
            "O pensador britânico considerava que a língua deveria abolir todas as regras gramaticais em prol da liberdade individual.",
            "A crítica orwelliana apoiava o uso de termos técnicos para afastar as massas do debate sobre as contas públicas.",
            "A denúncia de que regimes políticos utilizam o eufemismo e a inversão semântica para anestesiar a consciência pública e mascarar violências atrozes.",
            "Orwell argumentava que as figuras de linguagem não possuem nenhuma influência sobre o comportamento social das nações."
        ],
        "D",
        "Em *1984* e em seus ensaios, George Orwell advertiu que o uso cínico de eufemismos burocráticos ('pacificação' para chacina; 'ajuste' para miséria) corrompe o pensamento humano, anestesia a indignação cívica e viabiliza a tirania estatal."
    ),
    # q26 - A
    (
        "Considere a estrofe de Manuel Bandeira no poema 'Pneumotórax': '— Febre, hemoptise, dispneia e suores noturnos. / A vida inteira que podia ter sido e que não foi. / Doutor, tem remédio? / — Não. A única coisa a fazer é tocar um tango argentino'. Qual é o tom e a figura de pensamento que sela o desfecho do poema?",
        [
            "Ironia trágica com humor ácido, contrastando a gravidade irreversível da tuberculose com o conselho desconcertante e inútil do médico.",
            "Eufemismo lírico que busca tranquilizar o paciente garantindo-lhe cura plena pela música.",
            "Hipérbole dramática que exagera os sintomas clínicos descritos no primeiro verso.",
            "Apóstrofe solene aos deuses da medicina pedindo a salvação dos enfermos desvalidos.",
            "Metonímia médica que substitui a dor humana pelas notas do violino de Buenos Aires."
        ],
        "A",
        "O desfecho de 'Pneumotórax' apoia-se em uma ironia cortante e amarga: diante da morte iminente e sem remédio, o conselho clínico de 'tocar um tango argentino' traduz a impotência da ciência e o desespero existencial com um humor doloroso e moderno."
    ),
    # q27 - B
    (
        "No fragmento 'A velhice chegou de mansinho, roubou-lhe os passos ágeis e pintou-lhe os cabelos de prata', quais figuras de linguagem atuam em harmonia?",
        [
            "Antítese de cores e hipérbole de idade avançada.",
            "Prosopopeia (a velhice personificada como ladra sutil) combinada com metáfora ('cabelos de prata').",
            "Catacrese anatômica e eufemismo de saúde pública.",
            "Antonomásia histórica e apóstrofe aos idosos da comunidade.",
            "Sinestesia gustativa e metonímia do instrumento pelo agente."
        ],
        "B",
        "A passagem personifica a 'velhice' como um ser com ações humanas ('chegou de mansinho', 'roubou os passos') e mobiliza a metáfora clássica 'cabelos de prata' para evocar a cor branca e o valor venerável dos cabelos encanecidos."
    ),
    # q28 - C
    (
        "Analise a oração: 'Os operários suaram sangue para erguer a ponte dentro do cronograma contratual'. Que recurso de expressão sustenta a intensidade do enunciado?",
        [
            "Eufemismo que disfarça a exploração da mão de obra na construção civil.",
            "Ironia que questiona a qualidade técnica da engenharia estrutural da ponte.",
            "Hipérbole visceral aliada à metáfora, ampliando o sacrifício corporal exaustivo dos trabalhadores.",
            "Catacrese de cimento armado que preenche a falta de vocabulário metalúrgico.",
            "Antítese que contrapõe a água do rio ao sangue que circula nos corpos dos operários."
        ],
        "C",
        "A expressão 'suar sangue' é uma hipérbole de forte impacto visual e emocional, associando metaforicamente o cansaço extremo e o sofrimento físico dos operários a uma hemorragia heroica em prol da obra."
    ),
    # q29 - D
    (
        "Em um conto realista, lê-se: 'O patriarca era uma sombra que vagueava pelos corredores do casarão decadente'. Qual operação semântica governa a caracterização do personagem?",
        [
            "Metonímia em que a escuridão da noite substitui a mobília dos aposentos.",
            "Comparação explícita que analisa o tamanho das sombras projetadas pelas velas.",
            "Catacrese que designa os cantos desprovidos de iluminação artificial na casa.",
            "Metáfora conotativa que despoja o indivíduo de sua substância física e vitalidade, retratando-o como um espectro desprovido de poder.",
            "Paradoxo temporal que impede o envelhecimento biológico dos moradores da fazenda."
        ],
        "D",
        "Chamar o patriarca de 'uma sombra' opera uma metáfora existencial: o homem perdeu a força, a autoridade e a vitalidade de outrora, restando apenas um vulto melancólico que assombra as ruínas de seu antigo domínio."
    ),
    # q30 - E
    (
        "Considere a afirmação em um ensaio sociológico: 'O dinheiro é um excelente servo, mas um péssimo senhor'. Qual articulação retórica comanda o argumento?",
        [
            "Sinestesia sensorial que combina o tato das moedas com o som dos cofres.",
            "Apóstrofe ao sistema financeiro internacional formulada com revolta moral.",
            "Hipérbole de consumo que exagera o preço das mercadorias de luxo.",
            "Catacrese de banco público que impede a circulação de cheques nominais.",
            "Antítese conceitual personificada, contrapondo os papéis de 'servo' (instrumento a serviço da vida) e 'senhor' (tirano que escraviza a existência)."
        ],
        "E",
        "A frase constrói uma antítese lapidar e personificada: o dinheiro é útil quando submetido às necessidades humanas ('servo'), mas torna-se destrutivo quando a busca pelo lucro passa a governar a moral e a dignidade humana ('senhor')."
    ),
    # q31 - B
    (
        "No fragmento 'A plateia explodiu em aplausos assim que o telão anunciou a premiação', qual figura de linguagem expressa a reação do público?",
        [
            "Eufemismo que suaviza o barulho excessivo das palmas no teatro.",
            "Metáfora conotativa aliada à hipérbole, traduzindo a intensidade estrondosa do entusiasmo coletivo.",
            "Catacrese que preenche a falta de substantivos sonoros no vocabulário cênico.",
            "Paradoxo entre o silêncio da sala escura e a explosão de pólvora militar.",
            "Antonomásia que identifica o nome do diretor responsável pela peça teatral."
        ],
        "B",
        "'Explodir em aplausos' funde metáfora e hipérbole: a ideia de detonação repentina e estrondosa projeta no imaginário a força incontrolável e ruidosa da aclamação calorosa da multidão."
    ),
    # q32 - C
    (
        "Considere o texto: 'O atleta correu como um leopardo faminto pela savana'. Se retirarmos a palavra 'como' e dissermos 'O atleta era um leopardo faminto', qual mutação estilística ocorre?",
        [
            "A frase converte-se em um eufemismo com valor de proteção ecológica aos felinos.",
            "A estrutura passa a ser um paradoxo que confunde seres humanos com predadores africanos.",
            "A comparação explícita (símile) transforma-se em uma metáfora implícita direta.",
            "A oração transforma-se em uma metonímia em que a caça substitui a pista de corrida.",
            "A frase perde o sentido gramatical e passa a ser classificada como solecismo de regência."
        ],
        "C",
        "Ao suprimir o conectivo comparativo ('como'), a relação sintática de símile deixa de ser uma mera comparação de qualidades e opera uma identificação direta e instantânea, consolidando uma metáfora pura."
    ),
    # q33 - D
    (
        "Em um conto fantástico de Murilo Rubião, lê-se: 'A solidão batia palmas na sala deserta enquanto os móveis choravam a ausência do dono'. Quais recursos poéticos sustentam a atmosfera do parágrafo?",
        [
            "Antítese entre os móveis de madeira e o piso de mármore do casarão.",
            "Sinestesia gustativa que mistura o sal das lágrimas com a mobília antiga.",
            "Eufemismo fúnebre que descreve a herança deixada para os sobrinhos da família.",
            "Prosopopeias encadeadas (personificação), atribuindo condutas e sentimentos humanos tanto à abstração ('solidão') quanto aos objetos inanimados ('móveis').",
            "Catacrese de carpintaria que impede a identificação do autor dos disparos."
        ],
        "D",
        "A passagem corporifica o realismo mágico rubiano através da dupla personificação: a solidão assume gestos sarcásticos ('bater palmas') e os móveis manifestam luto humano ('choravam'), gerando uma poética de estranhamento insólito."
    ),
    # q34 - E
    (
        "Observe a construção retórica: 'Ele aspirava ao poder, mas conquistou apenas o desterro; buscava a glória, mas colheu a infâmia'. Qual figura de linguagem comanda o paralelismo da sentença?",
        [
            "Hipérbole de desespero amoroso.",
            "Catacrese de exílio político.",
            "Sinestesia olfativa da derrota militar.",
            "Eufemismo que suaviza a demissão do ministro.",
            "Antíteses simétricas em paralelismo sintático (poder/desterro; glória/infâmia)."
        ],
        "E",
        "A estrutura organiza-se por meio de antíteses perfeitamente simétricas articuladas em paralelismo sintático, confrontando as ambições exaltadas do indivíduo com as ruínas dolorosas de sua realidade final."
    ),
    # q35 - A
    (
        "No soneto barroco, o poeta exclama: 'Ardor em firme coração nascido; / Pranto por belos olhos derramado; / Incêndio em mares de água disfarçado; / Rio de neve em fogo convertido!'. Qual figura culmina nos dois últimos versos?",
        [
            "Paradoxos (ou oxímoros) barrocos que fundem elementos antagônicos da física da matéria (fogo/água; neve/fogo) para traduzir a contradição do amor.",
            "Eufemismos que buscam acalmar o sofrimento do poeta com água gelada.",
            "Metonímias do instrumento que substituem os olhos pelas lágrimas salgadas.",
            "Catacreses de hidrografia colonial desprovidas de qualquer emoção lírica.",
            "Antonomásias mitológicas que invocam o deus Apolo perante a amada esquiva."
        ],
        "A",
        "Os versos 'Incêndio em mares de água disfarçado' e 'Rio de neve em fogo convertido' constituem o cume do paradoxo barroco: fundem o fogo da paixão com o gelo do desdém, criando imagens que desafiam as leis naturais da matéria."
    ),
    # q36 - C
    (
        "Considere a afirmação de um historiador sobre a antiguidade: 'Roma conquistou o mundo com a força de suas legiões'. Qual modalidade de metonímia opera no substantivo 'Roma'?",
        [
            "O instrumento utilizado pelos soldados em substituição à bandeira civil.",
            "O conteúdo que substitui o continente das muralhas da capital italiana.",
            "O lugar (cidade/sede do poder) empregado para designar o Estado, o exército e o Império Romano como um todo.",
            "A causa biológica que gerou o nascimento dos imperadores no monte Palatino.",
            "A matéria mineral que foi extraída das pedreiras para erguer o Coliseu."
        ],
        "C",
        "Ao afirmar que 'Roma conquistou o mundo', a cidade capital (o lugar geográfico) atua metonimicamente para representar toda a estrutura política, bélica e humana do Império Romano."
    ),
    # q37 - D
    (
        "Em uma crônica sobre a brevidade dos dias, lê-se: 'A infância brincou no quintal; a juventude sonhou acordada; a maturidade lutou bravamente; a velhice descansou na poltrona'. Qual procedimento estilístico governa o período?",
        [
            "Metonímia em que a mobília do quintal substitui a presença dos filhos.",
            "Eufemismo que oculta a data de nascimento dos personagens da crônica.",
            "Antítese que impede a compreensão cronológica da história familiar.",
            "Gradação temporal ascendente associada à personificação de cada fase do ciclo vital humano.",
            "Paradoxo entre a velocidade da corrida das crianças e a imobilidade da poltrona."
        ],
        "D",
        "O texto estrutura-se por uma gradação cronológica impecável, percorrendo linearmente as quatro estações da vida (infância -> juventude -> maturidade -> velhice), personificando cada ciclo como um sujeito autônomo que cumpre seu papel."
    ),
    # q38 - E
    (
        "Observe a fala em um romance intimista: 'Ela me olhou com uns olhos de veludo molhado'. Qual é a densidade sensorial da metáfora construída pelo narrador?",
        [
            "Trata-se de uma hipérbole que mede a circunferência dos olhos da mulher amada.",
            "Constitui uma catacrese que substitui a palavra pupila por falta de termos médicos.",
            "A frase é um eufemismo que visa esconder a cegueira da personagem principal.",
            "Representa uma antonomásia que identifica a atriz famosa do cinema mudo.",
            "Trata-se de uma rica sinestesia que alia a percepção visual do olhar à maciez tátil do veludo e à umidade brilhante das lágrimas contidas."
        ],
        "E",
        "A imagem 'olhos de veludo molhado' funde a visão com o tato ('veludo' = maciez sedosa; 'molhado' = umidade e frescor), traduzindo uma mirada densa, terna, nostálgica e de profunda atração afetiva."
    ),
    # q39 - A
    (
        "Na tragédia de Shakespeare, Macbeth declara: 'A vida é uma história contada por um idiota, cheia de som e de fúria, sem nenhum sentido'. Qual operação retórica fundamenta essa definição amarga?",
        [
            "Uma metáfora existencial desmistificadora, que rebaixa o sentido da vida humana a uma farsa incoerente e caótica.",
            "Uma comparação explícita fundamentada em dados estatísticos da demografia inglesa.",
            "Um eufemismo consolador que promete redenção moral após a queda do tirano da Escócia.",
            "Uma catacrese que preenche a falta de substantivos teatrais no vocabulário renascentista.",
            "Uma antonomásia que invoca o nome do rei Duncan perante os nobres no castelo."
        ],
        "A",
        "A passagem shakespeariana opera uma metáfora desoladora: a vida é despojada de qualquer teleologia ou plano providencial sagrado, sendo igualada a uma encenação tola, ruidosa e sem significado contada por um néscio."
    ),
    # q40 - B
    (
        "Considere a invocação de Castro Alves no poema 'O Navio Negreiro': 'Senhor Deus dos desgraçados! / Dizei-me vós, Senhor Deus! / Se é loucura... se é verdade / Tanto horror perante os céus?!'. Que figura de linguagem domina o clamor lírico?",
        [
            "Eufemismo que busca amenizar a crueldade da escravidão no oceano Atlântico.",
            "Apóstrofe solene e dramática, pela qual o poeta interpela a própria divindade diante da tragédia dos cativos.",
            "Metonímia que troca o navio de madeira pelas correntes de ferro dos escravos.",
            "Sinestesia gustativa que mistura o sal marinho com o suor dos marinheiros da nau.",
            "Antítese que contrapõe o número de remos ao tamanho das ondas no mar alto."
        ],
        "B",
        "A apóstrofe clamatória ('Senhor Deus dos desgraçados!') é o recurso supremo do condoreirismo de Castro Alves: o eu lírico rompe o discurso narrativo e interpela diretamente o Criador em um brado indignado contra a infâmia da escravidão."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Em 'Memórias Póstumas de Brás Cubas', Machado de Assis inicia o capítulo 'O Delírio' narrando a cavalgada do protagonista no lombo de um hipopótamo voador através dos séculos. Analise a função das figuras de pensamento nesse episódio mítico da literatura brasileira:",
        [
            "O autor cometeu um disparate cronológico que a crítica literária descarta como erro de juventude.",
            "Trata-se de uma série de catacreses zoológicas destinadas a ensinar geografia histórica ao leitor comum.",
            "O texto baseia-se exclusivamente em eufemismos que buscam evitar o tema da morte iminente de Brás Cubas.",
            "A hipérbole visionária e a personificação da Natureza/Pandora corporificam a ironia cósmica machadiana, ridicularizando a presunção humana diante da indiferença infinita do tempo.",
            "A passagem é uma metonímia simples em que o hipopótamo representa a frota de navios a vapor do Rio de Janeiro."
        ],
        "D",
        "- **Etapa 1:** A viagem no hipopótamo alado e o confronto com a deusa Pandora articulam hipérboles delirantes e personificações grandiosas das forças do universo.\n- **Etapa 2:** Sob a máscara do absurdo fantástico, Machado desconstrói o antropocentrismo burguês: a Natureza revela-se indiferente ao sofrimento dos homens, transformando o delírio em uma alegoria irônica sobre a insignificância da ambição humana."
    ),
    # q42 - E
    (
        "Considere a estrofe de Augusto dos Anjos no poema 'Psicologia de um Vencido': 'Eu, filho do carbono e do amoníaco, / Monstro de escuridão e rutilância, / Sofro, desde a epigênese da infância, / A influência má dos signos do zodíaco'. Analise o choque de tropos e figuras conceituais nesses versos:",
        [
            "O poeta utiliza a metonímia biológica para sugerir que o homem deve alimentar-se apenas de gases minerais.",
            "Os versos expressam uma comparação explícita com o emprego do conectivo subordinativo tal qual.",
            "O autor comete uma falha de estilo ao tentar rimar química inorgânica com a beleza da poesia clássica.",
            "Trata-se de uma apóstrofe aos astros celestes que promete a salvação eterna da alma do eu lírico.",
            "A metonímia cientificista da matéria biológica ('filho do carbono...') choca-se com o paradoxo expressivo ('monstro de escuridão e rutilância'), fundindo o materialismo determinista com a angústia cósmica do decadentismo pré-modernista."
        ],
        "E",
        "- **Etapa 1:** A autodefinição como 'filho do carbono e do amoníaco' opera uma metonímia crua da matéria química primordial, desmistificando qualquer nobreza espiritual da origem humana.\n- **Etapa 2:** O oxímoro/paradoxo 'monstro de escuridão e rutilância' (trevas versus luz brilhante) sintetiza o dilema de Augusto dos Anjos: a consciência que aspira à luz do conhecimento aprisionada na matéria corruptível que apodrece na cova."
    ),
    # q43 - A
    (
        "No conto 'A Hora e Vez de Augusto Matraga', Guimarães Rosa descreve o desfecho do protagonista afirmando que ele 'morreu de morte bem morrida'. Analise a articulação das figuras de linguagem no pleonasmo e sua ressonância na trajetória do personagem:",
        [
            "O pleonasmo enfático ('morte bem morrida') transcende a redundância viciosa para tornar-se uma figura de pensamento que consagra a redenção ética, o cumprimento do destino heróico e o sacrifício deliberado de Matraga.",
            "Trata-se de um erro de sintaxe típico do dialeto caipira que a editora manteve por descuido de revisão.",
            "A frase constitui um eufemismo funerário criado para poupar o leitor da violência dos tiros dos jagunços.",
            "A expressão é uma catacrese médica que confirma o atestado de óbito fornecido pelas autoridades de Minas Gerais.",
            "O autor utilizou uma antonomásia mitológica para transformar Augusto Matraga no deus grego Ares."
        ],
        "A",
        "- **Etapa 1:** A repetição enfática do radical ('morreu de morte') é um poliptoto/pleonasmo estilístico de profunda raiz popular e arcaica.\n- **Etapa 2:** O qualificador 'bem morrida' sela a trajetória de purgação e santidade do sertanejo: Matraga não foi assassinado em vão como outrora; deu a vida para salvar inocentes, convertendo a morte física em coroamento moral de sua 'hora e vez'."
    ),
    # q44 - B
    (
        "Considere o ensaio *Metáforas da Vida Cotidiana*, de George Lakoff e Mark Johnson: 'As metáforas não são meros artifícios de linguagem poética, mas princípios organizadores da cognição humana'. Como esse postulado linguístico se evidencia no enunciado comum 'Ele investiu tempo e gastou energia nesse projeto'?",
        [
            "O enunciado é um erro de contabilidade comercial que confunde relógios com dinheiro em papel.",
            "A frase ancora-se na metáfora conceptual de base 'Tempo é Dinheiro', projetando o vocabulário das finanças (investir, gastar) sobre a experiência abstrata da duração temporal.",
            "Trata-se de uma sinestesia gustativa que aproxima as horas do sabor dos alimentos consumidos.",
            "A sentença expressa uma antonomásia moderna que glorifica o capitalismo digital de Silicon Valley.",
            "O texto constitui um paradoxo insolúvel por igualar horas cronológicas a calorias corporais."
        ],
        "B",
        "- **Etapa 1:** A linguística cognitiva comprova que conceitos abstratos (como o tempo) são compreendidos por mapeamento de domínios concretos (como bens materiais quantificáveis).\n- **Etapa 2:** A metáfora conceptual fundamental 'TEMPO É DINHEIRO' estrutura os verbos 'investir', 'gastar', 'economizar' e 'perder tempo', provando que as metáforas governam a forma como organizamos a ação humana na sociedade contemporânea."
    ),
    # q45 - C
    (
        "Em um manifesto pacifista contemporâneo, lê-se: 'A guerra é uma carnificina que as lideranças políticas perfumam com a retórica da pátria'. Analise a operação semântica dos termos 'carnificina' e 'perfumam':",
        [
            "Ambos os termos foram empregados em sentido puramente denotativo e zoológico sem valor político.",
            "A frase é um eufemismo governamental que busca incentivar o alistamento voluntário de jovens nas forças armadas.",
            "O texto articula uma metonímia brutal ('carnificina' = retalhamento de corpos de jovens) e uma metáfora crítica ('perfumar com a retórica' = uso de eufemismos nacionalistas como camuflagem estética do horror).",
            "Trata-se de uma catacrese de quartel militar que não possui nenhum alcance ético ou social.",
            "Os termos formam um parônimo sonoro que confunde os soldados nos campos de batalha."
        ],
        "C",
        "- **Etapa 1:** 'Carnificina' ancora o discurso na metonímia material violenta: o conflito armado é despojado de nobreza e reduzido ao seu efeito real de esquartejamento e abate de seres humanos indefesos.\n- **Etapa 2:** O verbo 'perfumar' opera como metáfora cáustica e irônica: a propaganda de Estado utiliza valores abstratos ('pátria', 'honra') como cosmético linguístico para disfarçar o cheiro fétido da matança e convencer a sociedade a aceitar a barbárie."
    ),
    # q46 - E
    (
        "Observe o soneto 'Alma Solitária', de Cruz e Sousa: 'Ó Formas alvas, brancas, Formas claras / De luares, de neves, de neblinas!... / Ó Formas vagas, fluidas, cristalinas... / Incensos dos turíbulos das aras...'. Quais figuras caracterizam a busca mística do Simbolismo nesses versos?",
        [
            "Antíteses violentas entre o calor dos trópicos e a frieza dos metais industriais de fábricas.",
            "Eufemismos burocráticos que atenuam a dor do preconceito racial sofrido pelo poeta negro em Santa Catarina.",
            "Hipérboles cômicas desenhadas para entreter os frequentadores dos cafés boêmios de Paris.",
            "Catacreses de alfaiataria que analisam a confecção dos tecidos das túnicas religiosas da igreja.",
            "Apóstrofe solene ('Ó Formas...') associada à sinestesia translúcida e à gradação cromática do branco (alvas, neves, luares), simbolizando a aspiração de transcendência espiritual e purificação da matéria."
        ],
        "E",
        "- **Etapa 1:** A interpelação inicial 'Ó Formas...' é a apóstrofe espiritual que abre o poema, convocando visões ideais além do mundo sensível.\n- **Etapa 2:** A acumulação sinestésica e etérea de atributos luminosos e impalpáveis ('alvas, brancas, claras, luares, neves, incensos') reflete o projeto simbolista: desmaterializar o signo verbal para tentar capturar a pureza inefável do espírito através da cor branca."
    ),
    # q47 - A
    (
        "No conto 'A Cartomante', de Machado de Assis, lê-se sobre Camilo: 'Camilo ria-se do medo; mas o medo era uma aranha silenciosa que tecia sua teia no fundo de sua alma'. Analise a transformação semântica operada pela metáfora da aranha:",
        [
            "A metáfora da 'aranha silenciosa' concretiza a invasão insidiosa, invisível e implacável da culpa e do temor supersticioso na mente do cético, prendendo-o na armadilha que culminará em seu assassinato.",
            "A frase é um erro de zoologia, pois aranhas não sobrevivem no interior do organismo biológico humano.",
            "Trata-se de uma comparação explícita com o emprego do conectivo subordinativo causal porquanto.",
            "O texto constitui um eufemismo romântico destinado a confortar a personagem Rita.",
            "A metáfora representa uma antonomásia que identifica o nome do marido traído, Vilela."
        ],
        "A",
        "- **Etapa 1:** O narrador machadiano desmonta o ceticismo superficial do protagonista ('ria-se do medo') ao introduzir a metáfora predatória da aranha tecendo a teia.\n- **Etapa 2:** A imagem traduz plasticamente a mecânica da neurose e do remorso: o medo não ataca de frente; ele envolve a consciência de Camilo fio a fio, em silêncio, paralisando sua lucidez até entregá-lo indefeso à armadilha fatal no gabinete de Vilela."
    ),
    # q48 - B
    (
        "Considere a estrofe de João Cabral de Melo Neto em 'Morte e Vida Severina': '— E não há melhor resposta / à fratura da vida / que a vida com outra vida, / que a vida que brota e fita'. Qual é a resolução poética e a figura de pensamento que encerra o auto de natal pernambucano?",
        [
            "O poema encerra-se com uma ironia cínica que desaconselha o nascimento de novas crianças no semiárido.",
            "A antítese entre a morte ('a fratura da vida') e a germinação de uma nova existência é superada pela celebração da vitória teimosa e afirmativa da vida contra o determinismo da miséria sertaneja.",
            "O desfecho constrói um eufemismo consolador que promete terras férteis no céu para os retirantes famintos.",
            "Trata-se de uma apóstrofe desesperada aos carpinteiros do Recife para que parem de fabricar caixões de defunto.",
            "A estrofe constitui um paradoxo insolúvel que equipara a morte física ao nascimento espiritual das pedras."
        ],
        "B",
        "- **Etapa 1:** A trajetória de Severino é pontuada pela onipresença da 'morte' severina (a secura, a fome, o homicídio de emboscada, o cemitério).\n- **Etapa 2:** Diante da tentação do suicídio no rio Capibaribe, o nascimento do filho do mestre José opera a sublime resposta antitética: a vida não precisa de explicações teóricas abstratas; ela se afirma contra o nada pelo milagre teimoso e mineral de seu próprio florescimento."
    ),
    # q49 - C
    (
        "Em um panfleto ecológico contra o desmatamento na Amazônia, destaca-se a frase: 'A motosserra canta o réquiem da floresta tropical'. Analise a articulação entre as figuras de linguagem presentes:",
        [
            "Trata-se de uma frase denotativa que descreve o som acústico medido em decibéis por técnicos do Ibama.",
            "A oração é um eufemismo governamental que busca legalizar a extração clandestina de madeira nobre.",
            "A personificação irônica da máquina ('motosserra canta') articula-se com a metáfora fúnebre do 'réquiem', denunciando com amargura a destruição da biodiversidade sob a máscara do progresso.",
            "A frase constitui uma catacrese de serralheria que não produz impacto sensorial no leitor comum.",
            "O texto apresenta um paradoxo químico entre a queima de gasolina e a absorção de oxigênio vegetal."
        ],
        "C",
        "- **Etapa 1:** A personificação 'motosserra canta' choca pela ironia amarga: a máquina de destruição mecânica é descrita como se entoasse uma melodia artística.\n- **Etapa 2:** A metáfora do 'réquiem' (missa fúnebre cristã pelos mortos) sela a denúncia: a canção da serra não celebra a vida, mas anuncia e executa o funeral trágico de um patrimônio ecológico milenar."
    ),
    # q50 - D
    (
        "Observe o aforismo de Friedrich Nietzsche: 'Quando você olha muito tempo para dentro de um abismo, o abismo também olha para dentro de você'. Qual operação conceitual de personificação e reversão semântica sustenta essa reflexão filosófica?",
        [
            "O abismo é uma catacrese geográfica que indica valas profundas nas cordilheiras dos Alpes suíços.",
            "Nietzsche cometeu um erro de ótica fisiológica ao sugerir que buracos de pedra possuem globos oculares.",
            "Trata-se de uma comparação explícita com o uso do conectivo subordinativo condicional contanto que.",
            "A personificação do 'abismo' (o vazio profundo, a maldade ou a loucura) converte o observador em observado, alertando que o contato obsessivo com as trevas corrompe e transforma a própria alma humana.",
            "O aforismo é um eufemismo consolador que promete segurança espiritual para quem estuda o mal."
        ],
        "D",
        "- **Etapa 1:** O filósofo personifica o 'abismo' (metáfora do abismo moral, da violência ou do niilismo), atribuindo-lhe a capacidade ativa de fitar o indivíduo de volta.\n- **Etapa 2:** A reversão da perspectiva (o sujeito que investiga torna-se o objeto contaminado pela investigação) opera um alerta ético supremo: a contemplação desmedida da sombra destrói os anteparos da consciência, assimilando o observador à natureza daquilo que ele combate."
    ),
    # q51 - A
    (
        "Considere a estrofe de Mário de Andrade no poema 'Ode ao Burguês': 'Eu insulto o burguês! O burguês-níquel, / o burguês-burguês! / A digestão bem-feita de São Paulo! / O homem-curva! o homem-nádegas!'. Analise a violência dos tropos e a função retórica da apóstrofe nessa obra-prima do Modernismo de 22:",
        [
            "A apóstrofe agressiva combinada com metáforas reificadoras ('homem-nádegas', 'digestão bem-feita') opera a desumanização satírica da elite paulistana, reduzindo-a às funções digestivas e à mediocridade materialista.",
            "O poeta utilizou eufemismos corteses para elogiar o progresso financeiro das indústrias de tecidos da capital.",
            "Trata-se de uma série de catacreses médicas que diagnosticavam problemas intestinais da população operária.",
            "A estrofe fundamenta-se em paradoxos teológicos que buscam converter os industriais ao catolicismo medieval.",
            "O autor empregou a antonomásia épica para transformar os cafeicultores paulistas em heróis de Camões."
        ],
        "A",
        "- **Etapa 1:** A interpelação indignada e frontal ('Eu insulto o burguês!') rompe com a polidez parnasiana, instalando a apóstrofe combativa da vanguarda de 1922.\n- **Etapa 2:** As metáforas degradantes ('burguês-níquel', 'homem-curva', 'digestão bem-feita') operam uma zoomorfização e reificação sarcástica: a burguesia é despojada de espírito crítico e rebaixada à condição de mero estômago insaciável e conformista da Belle Époque."
    ),
    # q52 - B
    (
        "Em um romance memorialista, o autor escreve: 'Naquela tarde cinzenta, enterramos nosso pai; com ele, sepultamos também as brincadeiras solares da nossa infância'. Analise a relação entre o fato denotativo e a transposição conotativa nos verbos do período:",
        [
            "O enterro do pai e das brincadeiras são ambos fatos denotativos comprovados por certidão de cartório.",
            "O primeiro verbo ('enterramos') opera no plano denotativo e literal do funeral físico; o segundo ('sepultamos') opera por metáfora conotativa, marcando o fim irrevogável da inocência e da infância dos órfãos.",
            "Trata-se de uma contradição de datas que demonstra a confusão mental do narrador idoso.",
            "A oração é um exemplo de sinestesia acústica que combina o som dos sinos com a lama do cemitério.",
            "O texto constitui uma antonomásia que identifica a infância como a capital da república velha."
        ],
        "B",
        "- **Etapa 1:** 'Enterramos nosso pai' ancora a cena no evento fúnebre concreto, doloroso e denotativo da perda biológica.\n- **Etapa 2:** O paralelismo 'sepultamos também as brincadeiras solares' projeta o rito fúnebre sobre a dimensão existencial: junto à cova do patriarca, morre a aurora dourada e protegida da meninice, inaugurando compulsoriamente a maturidade amarga da orfandade."
    ),
    # q53 - C
    (
        "Considere a fala do personagem Bentinho em 'Dom Casmurro': 'Capitu era Capitu, isto é, uma flor muito formosa, mas que tinha um cheiro esquisito de veneno'. Qual tensão semântica essa metáfora floral instala na narrativa machadiana?",
        [
            "A afirmação é uma descrição botânica exata das plantas venenosas cultivadas nos jardins de Matacavalos.",
            "Bentinho pretendeu elogiar Capitu perante a mãe, sugerindo que ela estudasse química farmacêutica.",
            "A metáfora condensa a fascinação e o terror paranóico do narrador: a beleza sedutora ('flor formosa') é inseparável da ameaça de traição e destruição mortal ('cheiro de veneno'), justificando seu ciúme obsessivo.",
            "Trata-se de um eufemismo que busca suavizar as discussões matrimoniais entre os dois protagonistas.",
            "A frase é uma catacrese que substitui o perfume francês por extratos de vegetais tropicais."
        ],
        "C",
        "- **Etapa 1:** A imagem da 'flor formosa' estabelece o polo do encantamento estético e erótico: a fascinação irresistível que a jovem Capitu exercia sobre Bentinho.\n- **Etapa 2:** A associação com o 'cheiro de veneno' instala o polo da desconfiança mórbida e da paranoia machadiana: Bentinho não suporta a autonomia da mulher amada e enxerga em cada gesto de sedução uma cilada letal, plantando a semente de sua ruína psicológica."
    ),
    # q54 - D
    (
        "Observe a sentença: 'A comissão examinou os autos com olhos de lince, mas não enxergou o elefante que estava na sala'. Analise os tropos em jogo e a crítica institucional formulada:",
        [
            "A frase descreve um zoológico florestal onde animais selvagens conviviam com juízes e promotores.",
            "Trata-se de uma comparação explícita que mede a acuidade visual dos peritos criminais em laboratório.",
            "O autor cometeu um erro de concordância nominal ao associar olhos de lince a animais de grande porte.",
            "A oposição entre a metáfora da hipervigilância microscópica ('olhos de lince') e a expressão idiomática do 'elefante na sala' (o problema gigantesco que todos ignoram) constrói uma sátira contundente à hipocrisia e à seletividade das auditorias oficiais.",
            "Constitui um eufemismo tributário criado para isentar as grandes empresas do pagamento de impostos."
        ],
        "D",
        "- **Etapa 1:** 'Olhos de lince' é metáfora animalizadora que denota visão aguçadíssima para caçar detalhes minúsculos e irrelevantes.\n- **Etapa 2:** O contraste com a metáfora hiperbólica do 'elefante na sala' (a fraude escandalosa e evidente que salta aos olhos) desmascara a farsa do controle institucional: o rigor com as minúcias serve de cortina de fumaça para a cumplicidade silenciosa com os grandes escândalos do poder."
    ),
    # q55 - E
    (
        "Em um conto modernista, o narrador afirma: 'O silêncio da casa era uma faca cega que cortava a carne da nossa paciência sem sangrar'. Qual é a complexidade semântica da figura construída pelo autor?",
        [
            "Trata-se de um manual de primeiros socorros que ensina a tratar ferimentos domésticos na cozinha.",
            "O texto comete um erro lógico por afirmar que facas cegas são capazes de cortar carnes bovinas duras.",
            "A frase constitui uma antonomásia que identifica o fabricante de facas de ferro do município.",
            "Representa um eufemismo que visa tranquilizar os parentes sobre a saúde do avô enfermo.",
            "Funde metáfora ('o silêncio era uma faca'), paradoxo ('faca cega que corta sem sangrar') e personificação dolorosa da angústia ('carne da paciência'), materializando a agressividade invisível e torturante da mudez familiar."
        ],
        "E",
        "- **Etapa 1:** A transformação do 'silêncio' em 'faca' opera uma metáfora de extrema violência física para traduzir a incomunicabilidade entre as pessoas.\n- **Etapa 2:** O detalhamento paradoxal ('faca cega que corta sem sangrar') potencializa o horror: a lâmina cega não produz corte limpo; ela esmaga, machuca e prolonga a agonia, personificando a paciência dos moradores como um tecido vivo torturado pelo ressentimento mudo."
    ),
    # q56 - B
    (
        "Considere a estrofe de Cecília Meireles no poema 'Motivo': 'Eu canto porque o instante existe / e a minha vida está completa. / Não sou alegre nem sou triste: / sou poeta'. Como a poeta desconstrói a antítese clássica das emoções para refundar a identidade lírica?",
        [
            "Cecília afirma que os poetas devem chorar obrigatoriamente para ter credibilidade perante a crítica.",
            "Ao negar os dois polos antitéticos tradicionais ('Não sou alegre nem sou triste'), a poeta supera a gangorra emocional comum e define o ser poético como uma testemunha lúcida, serena e contemplativa da totalidade do instante vivido.",
            "A estrofe é uma paronímia sonora criada para facilitar a memorização das rimas pelas crianças.",
            "Trata-se de uma hipérbole dramática que expressa a indiferença fria da escritora perante a morte dos amigos.",
            "O texto constitui uma catacrese de gabinete que substitui a palavra escritora pelo substantivo poeta."
        ],
        "B",
        "- **Etapa 1:** O senso comum divide a experiência humana na antítese binária simplista: ou se está 'alegre' ou se está 'triste'.\n- **Etapa 2:** Cecília Meireles recusa ambos os rótulos psicológicos fragmentários; a síntese 'sou poeta' instaura um estado de consciência superior, onde a alegria e a tristeza são acolhidas e integradas na plenitude da criação artística que transcende o tempo fugaz."
    ),
    # q57 - C
    (
        "Em um romance memorialista, lê-se: 'A voz daquele orador era um trovão rouco que rolava pelas colinas da assembleia'. Analise a cooperação entre tropos que confere grandiosidade ao enunciado:",
        [
            "O autor cometeu um erro de meteorologia ao comparar discursos políticos com tempestades elétricas.",
            "Trata-se de uma comparação explícita que mede a intensidade sonora dos microfones do plenário.",
            "A frase articula uma metáfora telúrica ('a voz era um trovão') associada a uma sinestesia ('trovão rouco'), personificando a fala do tribuno como uma força elemental e imponente da natureza.",
            "A expressão é uma catacrese forense sem qualquer valor de encantamento lírico no texto.",
            "O enunciado é um eufemismo que visa esconder a fraqueza física do palestrante idoso."
        ],
        "C",
        "- **Etapa 1:** A metáfora 'a voz era um trovão' empresta ao timbre humano a potência acústica e o terror ancestral de um fenômeno cósmico.\n- **Etapa 2:** O adjetivo auditivo/tátil 'rouco' modula esse trovão com uma aspereza cansada e humana, pintando a imagem de um veterano guerreiro da palavra cuja retórica reverbera como uma força viva na imaginação do leitor."
    ),
    # q58 - D
    (
        "Observe a passagem de Padre Antônio Vieira no 'Sermão da Sexagésima': 'O trigo que caiu entre as pedras nasceu, mas secou logo, porque não tinha raiz. As pedras são os corações duros; a terra é a alma que ouve e frutifica'. Qual procedimento retórico Vieira mobiliza para pregar o Evangelho?",
        [
            "Uma sequência de piadas populares destinadas a divertir os nobres da corte de Lisboa.",
            "Uma antítese puramente gramatical que confronta pronomes pessoais retos e oblíquos.",
            "Um eufemismo pastoral que busca desculpar os pecados dos colonizadores no Brasil.",
            "A construção da alegoria sacra, desdobrando a metáfora evangélica em correspondências semânticas sistemáticas entre o plano material (trigo, pedra, terra) e o plano espiritual/moral dos fiéis.",
            "Uma catacrese agrícola criada por falta de palavras para designar sementes no século dezessete."
        ],
        "D",
        "- **Etapa 1:** A metáfora bíblica inicial do semeador é expandida por Vieira em uma alegoria doutrinária contínua e rigorosa.\n- **Etapa 2:** Cada termo físico do mundo rural é decodificado em seu equivalente moral exato ('pedras = corações insensíveis'; 'terra fértil = alma receptiva'), erigindo a clássica pedagogia conceptista barroca: persuadir o intelecto pela arquitetura perfeita das analogias entre a natureza e a salvação."
    ),
    # q59 - E
    (
        "Considere a afirmação em um editorial sobre sustentabilidade: 'Os rios da nossa pátria não correm mais: arrastam-se como cadáveres líquidos sob o peso do veneno industrial'. Analise a gradação expressiva e os tropos que culminam no período:",
        [
            "O texto apresenta um laudo laboratorial neutro elaborado por engenheiros ambientais de multinacionais.",
            "Trata-se de uma hipérbole cômica criada para atrair curtidas nas redes sociais digitais.",
            "A frase é um eufemismo corporativo que protege as mineradoras de processos indenizatórios.",
            "O editorial comete um erro geográfico ao sugerir que rios poluídos deixam de desaguar no mar.",
            "O texto opera a degradação trágica da paisagem: desqualifica o movimento natural das águas ('não correm; arrastam-se'), formula a símile fúnebre ('cadáveres líquidos') e culmina na metáfora do 'veneno industrial', corporificando o ecocídio com altíssima força de denúncia ética."
        ],
        "E",
        "- **Etapa 1:** A oposição entre o verbo dinâmico de vida ('correr') e o verbo arrastado de agonia ('arrastar-se') desmonta a visão idílica da natureza brasileira.\n- **Etapa 2:** A comparação explícita somada à metáfora ('cadáveres líquidos') e à personificação do 'veneno' projeta a imagem aterradora dos rios mortos pela poluição, transformando a crise ambiental em um massacre fúnebre que interpela a consciência da nação."
    ),
    # q60 - A
    (
        "Considere a estrofe de Mário Quintana: 'Eles passarão... / eu passarinho!'. Qual prodígio poético e semântico se opera no confronto entre as duas frases?",
        [
            "Um trocadilho poético genial fundado na homofonia e polissemia do verbo 'passar' (eles passarão = verbo passar no futuro do indicativo / passarinho = substantivo diminutivo e verbo poético do voo livre), contrapondo o poder transitório dos tiranos à leveza imortal da poesia.",
            "Um erro gramatical primário em que o poeta confundiu conjugação verbal com aves da fauna gaúcha.",
            "Um eufemismo orçamentário destinado a reduzir os impostos sobre a venda de passarinhos em gaiolas.",
            "Uma catacrese de ornitologia que não possui nenhum significado metafórico ou filosófico.",
            "Uma antítese restrita à gramática que confronta o plural das pessoas com o singular dos substantivos."
        ],
        "A",
        "- **Etapa 1:** A aparente identidade fônica entre 'passarão' (3ª pessoa do plural do futuro de passar) e 'passarinho' (ave diminutiva) é o gatilho semântico da criação quintaniana.\n- **Etapa 2:** O poeta desconstrói a tirania dos poderosos que se acreditam eternos: eles 'passarão' (são transitórios, passageiros e serão esquecidos pela história); o poeta, pelo contrário, 'passarinha' (é livre, leve, voa sobre os muros do autoritarismo e atinge a eternidade na imaginação dos homens)."
    )
]

# Verificação de integridade e contagem
assert len(q_basicas) == 20, f"Básicas: {len(q_basicas)}"
assert len(q_intermediarias) == 20, f"Intermediárias: {len(q_intermediarias)}"
assert len(q_dificeis) == 20, f"Difíceis: {len(q_dificeis)}"

todas_questoes = q_basicas + q_intermediarias + q_dificeis
assert len(todas_questoes) == 60, f"Total: {len(todas_questoes)}"

# Validação do balanceamento de gabaritos
gabaritos = [q[2] for q in todas_questoes]
contagem = {letra: gabaritos.count(letra) for letra in ["A", "B", "C", "D", "E"]}
print(f"Distribuição de Gabarito Cap 11: {contagem}")
for letra, qtd in contagem.items():
    assert qtd == 12, f"Erro: Letra {letra} possui {qtd} ocorrências (esperado: 12)."

# Verificação de repetição consecutiva (máximo 3)
for i in range(len(gabaritos) - 3):
    assert not (gabaritos[i] == gabaritos[i+1] == gabaritos[i+2] == gabaritos[i+3]), f"Repetição viciada na posição {i+1}: {gabaritos[i:i+4]}"

# Montagem do documento Markdown
linhas = []
linhas.append("---")
linhas.append('série: "Ensino Médio"')
linhas.append('disciplina: "Língua Portuguesa"')
linhas.append('objeto_de_conhecimento: "Figuras de Linguagem I: Figuras de Palavra (Tropos) e Figuras de Pensamento"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Figuras de Linguagem I: Figuras de Palavra (Tropos) e Figuras de Pensamento")
linhas.append("")
linhas.append("## Nível Básico (Questões 1-20)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_basicas, 1):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: basico | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append(f"**Resolução:** {resol}")
    linhas.append("")

linhas.append("## Nível Intermediário (Questões 21-40)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_intermediarias, 21):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: intermediario | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append(f"**Resolução:** {resol}")
    linhas.append("")

linhas.append("## Nível Difícil (Questões 41-60)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_dificeis, 41):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: dificil | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append("**Resolução Detalhada:**")
    linhas.append(resol)
    linhas.append("")

linhas.append("## Referências")
linhas.append("")
linhas.append("- BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
linhas.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2016.")
linhas.append("- FIORIN, José Luiz. *Figuras de Retórica*. 2. ed. São Paulo: Contexto, 2014.")
linhas.append("- GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.")
linhas.append("- LAKOFF, George; JOHNSON, Mark. *Metáforas da Vida Cotidiana*. Tradução coordenada por Mara Sophia Zanotto. Campinas: Mercado de Letras, 2002.")
linhas.append("")

conteudo_final = "\n".join(linhas)

with open(arquivo_temporario, "w", encoding="utf-8") as f:
    f.write(conteudo_final)

print(f"[OK] Draft gerado com sucesso em: {arquivo_temporario}")

# Acionar o validador oficial
print("Acionando validador_educamob.py...")
res = subprocess.run(
    ["python", "validador_educamob.py", arquivo_temporario, caminho_final],
    capture_output=True,
    text=True,
    encoding="utf-8"
)

print(res.stdout)
if res.stderr:
    print(res.stderr)

if res.returncode == 0:
    print(f"\n🏆 SUCESSO: Capítulo 11 100% Validado e Salvo em {caminho_final}")
else:
    print(f"\n❌ ERRO: Falha na validação do Capítulo 11 (Exit Code {res.returncode})")
    sys.exit(1)

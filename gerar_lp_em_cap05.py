# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 05
Objeto: Morfologia e Processos de Formação de Palavras: Estrutura Mórfica, Derivação e Neologismos
Habilidades: EM13LP06, EM13LP08
Destino: content/medio/volume-unico/lingua-portuguesa/cap-05-morfologia-formacao-palavras/ebooks/em-lp-c05-obj1-estrutura-formacao-palavras-neologismos-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-05-morfologia-formacao-palavras\ebooks\em-lp-c05-obj1-estrutura-formacao-palavras-neologismos-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c05.md"
habilidade = "EM13LP06"
slug_objeto = "morfologia-formacao-palavras"
ebook_fonte = "em-lp-c05-obj1-estrutura-formacao-palavras-neologismos.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "Como a morfologia define a menor unidade dotada de significado ou função gramatical em uma palavra?",
        [
            "Morfema.",
            "Fonema.",
            "Grafema.",
            "Sílaba.",
            "Ortoepia."
        ],
        "A",
        "O morfema é a unidade mínima significativa da língua, podendo ser lexical (radical) ou gramatical (afixos, desinências)."
    ),
    # q02 - B
    (
        "Qual elemento mórfico abriga o significado primordial comum a toda uma família de palavras cognatas?",
        [
            "A vogal temática.",
            "O radical.",
            "A desinência de número.",
            "A consoante de ligação.",
            "O sufixo nominal."
        ],
        "B",
        "O radical é a base semântica primordial irredutível da palavra, em torno do qual se agrupam os cognatos."
    ),
    # q03 - C
    (
        "O que resulta da união direta do radical com a vogal temática em um verbo ou substantivo?",
        [
            "Um afixo flexional.",
            "Uma desinência modo-temporal.",
            "O tema.",
            "Um encontro consonantal.",
            "Uma abreviação vocabular."
        ],
        "C",
        "Tema é o bloco formado pelo radical acrescido da vogal temática (ex: cant- + -a- = canta-)."
    ),
    # q04 - D
    (
        "No verbo 'cantávamos', qual função é desempenhada pelo segmento mórfico '-va-'?",
        [
            "Radical com significado de canto.",
            "Vogal temática da primeira conjugação.",
            "Desinência número-pessoal de plural.",
            "Desinência modo-temporal de pretérito imperfeito do indicativo.",
            "Consoante de ligação eufônica."
        ],
        "D",
        "O morfema '-va-' indica o tempo cronológico e o modo verbal (pretérito imperfeito do modo indicativo)."
    ),
    # q05 - E
    (
        "Qual alternativa exemplifica um caso legítimo de derivação prefixal?",
        [
            "Lealdade.",
            "Felizmente.",
            "Boiada.",
            "Pedregulho.",
            "Desfazer."
        ],
        "E",
        "Em 'desfazer', o prefixo 'des-' foi anexado antes do radical 'fazer', caracterizando derivação prefixal."
    ),
    # q06 - B
    (
        "O que caracteriza o processo específico de derivação parassintética?",
        [
            "A junção de dois radicais sem perda de nenhuma letra na pronúncia.",
            "O acréscimo simultâneo e obrigatório de prefixo e sufixo ao radical.",
            "A redução de um verbo transitivo para formar um substantivo concreto.",
            "A mudança de classe gramatical da palavra sem nenhuma alteração gráfica.",
            "A união de raízes provenientes de idiomas antigos diferentes."
        ],
        "B",
        "A parassíntese exige o acréscimo simultâneo de prefixo e sufixo ao radical (ex: en-tard-ecer, a-noit-ecer)."
    ),
    # q07 - C
    (
        "Por qual razão a palavra 'deslealdade' não é considerada parassintética, mas sim derivada por prefixação e sufixação?",
        [
            "Porque é uma palavra formada por dois radicais diferentes.",
            "Porque foi importada da língua francesa no século passado.",
            "Porque as formas 'desleal' e 'lealdade' existem de maneira independente na língua.",
            "Porque não possui nenhuma vogal temática nominal no final da raiz.",
            "Porque apresenta um dígrafo consonantal na primeira sílaba."
        ],
        "C",
        "Se retirarmos o prefixo 'des-', 'lealdade' existe; se retirarmos o sufixo '-dade', 'desleal' existe. Os afixos são independentes."
    ),
    # q08 - D
    (
        "Qual vocábulo foi formado pelo processo de derivação regressiva (deverbal)?",
        [
            "Infelizmente.",
            "Passatempo.",
            "Amanhecer.",
            "O debate (do verbo debater).",
            "Girassol."
        ],
        "D",
        "A derivação regressiva cria substantivos abstratos indicadores de ação pela redução da terminação verbal (debater -> o debate)."
    ),
    # q09 - E
    (
        "Em 'O jantar estava maravilhoso', a palavra 'jantar' exemplifica qual processo de formação?",
        [
            "Derivação prefixal com neologismo.",
            "Composição por aglutinação histórica.",
            "Derivação parassintética alimentar.",
            "Abreviação vocabular cotidiana.",
            "Derivação imprópria (conversão de verbo em substantivo)."
        ],
        "E",
        "A derivação imprópria ocorre quando a palavra muda de classe gramatical sem alteração de forma (o verbo 'jantar' virou substantivo pelo artigo)."
    ),
    # q10 - A
    (
        "Qual é a diferença fundamental entre composição por justaposição e composição por aglutinação?",
        [
            "Na justaposição, os radicais mantêm sua integridade fônica; na aglutinação, há perda ou fusão de sons.",
            "Na justaposição, juntam-se três línguas mortas; na aglutinação, usam-se apenas palavras indígenas.",
            "Na justaposição, a palavra resultante é sempre um verbo; na aglutinação, vira sempre um advérbio.",
            "Na justaposição, usa-se obrigatoriamente acento agudo; na aglutinação, é proibido usar vogais.",
            "Não existe diferença, sendo ambos processos idênticos na gramática descritiva."
        ],
        "A",
        "Na justaposição não há alteração fonética dos elementos (passatempo); na aglutinação ocorre supressão ou fusão (planalto = plano + alto)."
    ),
    # q11 - C
    (
        "O substantivo 'planalto' (plano + alto) é um exemplo canônico de qual processo?",
        [
            "Derivação parassintética geográfica.",
            "Composição por justaposição simples.",
            "Composição por aglutinação.",
            "Derivação regressiva deverbal.",
            "Hibridismo de grego com latim."
        ],
        "C",
        "Planalto une 'plano' e 'alto' com perda fonética da vogal 'o', caracterizando composição por aglutinação."
    ),
    # q12 - D
    (
        "Como se classifica a palavra 'sociologia', formada pela união do latim 'socius' com o grego 'logos'?",
        [
            "Neologismo literário regional.",
            "Derivação imprópria acadêmica.",
            "Composição por aglutinação simples.",
            "Hibridismo.",
            "Onomatopeia conceitual."
        ],
        "D",
        "Hibridismo é a formação de palavras pela junção de morfemas procedentes de línguas diferentes (socius do latim + logos do grego)."
    ),
    # q13 - E
    (
        "O surgimento de novos vocábulos na era digital como 'deletar', 'escanear' e 'printar' exemplifica qual fenômeno?",
        [
            "Degradação da língua que deve ser punida por lei.",
            "Arcaísmos medievais resgatados das cantigas de amigo.",
            "Derivação regressiva de substantivos abstratos.",
            "Aglutinação de termos do latim clássico.",
            "Neologismos lexicais criados para nomear novas práticas tecnológicas."
        ],
        "E",
        "Neologismos lexicais são palavras recém-criadas na língua para suprir novas demandas da realidade tecnológica e sociocultural."
    ),
    # q14 - A
    (
        "A redução de 'motocicleta' para 'moto' e de 'fotografia' para 'foto' corresponde a qual processo?",
        [
            "Abreviação vocabular ou redução.",
            "Derivação parassintética oral.",
            "Composição por justaposição urbana.",
            "Derivação imprópria mecânica.",
            "Neologismo semântico de trânsito."
        ],
        "A",
        "Abreviação vocabular (ou redução) consiste na eliminação de parte da palavra primitiva para agilizar a comunicação (foto, moto, pneu)."
    ),
    # q15 - B
    (
        "Palavras como 'tique-taque', 'zunzum' e 'pingue-pongue' foram criadas a partir de qual expediente expressivo?",
        [
            "Derivação prefixal e sufixal erudita.",
            "Onomatopeia, buscando imitar ruídos e sons da realidade.",
            "Composição por aglutinação de termos latinos.",
            "Derivação regressiva a partir de verbos de movimento.",
            "Hibridismo de dialetos indígenas e africanos."
        ],
        "B",
        "Onomatopeia é a criação de signos linguísticos cuja pronúncia imita acusticamente sons ou ruídos da natureza e de objetos."
    ),
    # q16 - D
    (
        "Na palavra 'cafeteira', qual é o papel desempenhado pela letra 't' entre o radical e o sufixo?",
        [
            "Radical secundário com significado de bebida.",
            "Afixo derivacional de sentido pejorativo.",
            "Vogal temática da segunda conjugação verbal.",
            "Consoante de ligação eufônica.",
            "Desinência de gênero masculino."
        ],
        "D",
        "A letra 't' em cafeteira atua como consoante de ligação puramente eufônica, facilitando a pronúncia entre o radical e o sufixo."
    ),
    # q17 - E
    (
        "Dentre os termos a seguir, aponte o conjunto no qual todos os vocábulos mantiveram a integridade fonética de seus radicais primitivos durante o processo de composição:",
        [
            "Hidrelétrica, pernalta e vinagre.",
            "Fidalgo, planalto e pontiagudo.",
            "Boquiaberto, lobisomem e embora.",
            "Malmequer, aguardente e pernilongo.",
            "Amor-perfeito, porta-bandeira e beija-flor."
        ],
        "E",
        "Amor-perfeito, porta-bandeira e beija-flor preservam plenamente a estrutura sonora e gráfica de cada radical primitivo reunido na composição."
    ),
    # q18 - A
    (
        "Quando o substantivo 'cinza' é empregado na frase 'Comprei um casaco cinza', ocorre qual processo morfológico?",
        [
            "Derivação imprópria, com substantivo funcionando como adjetivo.",
            "Derivação regressiva, com redução da raiz primitiva.",
            "Composição por aglutinação de cores primárias.",
            "Derivação parassintética de vestuário.",
            "Abreviação vocabular de cinzento."
        ],
        "A",
        "Em 'casaco cinza', o substantivo 'cinza' atua contextualmente como adjetivo invariável, caracterizando derivação imprópria."
    ),
    # q19 - B
    (
        "A palavra 'embora' formou-se historicamente pela fusão da expressão 'em boa hora'. Trata-se de:",
        [
            "Derivação prefixal temporal.",
            "Composição por aglutinação.",
            "Derivação parassintética arcaica.",
            "Hibridismo de grego com tupi.",
            "Onomatopeia de despedida."
        ],
        "B",
        "Embora resultou da fusão secular com perda fonética de 'em + boa + hora', exemplo histórico de composição por aglutinação."
    ),
    # q20 - C
    (
        "Como se denomina a variação na forma de um radical ao longo da flexão, como em 'dizer' (diz-, dig-, dir-)?",
        [
            "Afixação anômala.",
            "Metátese consonantal.",
            "Alomorfia do radical.",
            "Neologia flexional.",
            "Aglutinação irregular."
        ],
        "C",
        "Alomorfes são as diferentes variantes formais de um mesmo morfema que desempenham idêntica função (alomorfia do radical)."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Ao examinar o verbo 'anoitecer', percebe-se que ele deriva da raiz nominal 'noit-'. Qual critério morfológico determina que esse vocábulo seja um caso de parassíntese genuína?",
        [
            "Apresenta um radical de origem germânica articulado a uma preposição átona.",
            "Pode ser conjugado em todos os tempos do modo subjuntivo e do modo indicativo.",
            "Possui consoantes de ligação eufônicas distribuídas em duas sílabas consecutivas.",
            "O segmento mórfico -ecer atua como substantivo concreto no final do período.",
            "Inexiste no léxico da língua a forma isolada 'anoite' nem a forma isolada 'noitecer'."
        ],
        "E",
        "O teste da parassíntese comprova que a anexação de 'a-' e '-ecer' à base 'noite' foi simultânea, pois nenhuma das formas existe separada."
    ),
    # q22 - A
    (
        "Considere os pares de vocábulos: I. 'pescar / a pesca'; II. 'lutar / a luta'; III. 'amparar / o amparo'. Qual processo gerou os substantivos?",
        [
            "Derivação regressiva deverbal, formando substantivos abstratos de ação a partir de verbos.",
            "Composição por justaposição, unindo radicais que não perderam suas vogais.",
            "Derivação imprópria, alterando o sentido dos verbos sem modificar sua estrutura.",
            "Hibridismo morfológico, combinando desinências latinas com raízes gregas arcaicas.",
            "Derivação parassintética, com acréscimo simultâneo de vogais temáticas no início."
        ],
        "A",
        "Os substantivos abstratos indicadores de ação formam-se por derivação regressiva pela redução das formas verbais correspondentes."
    ),
    # q23 - B
    (
        "No vocábulo 'girassol', houve a duplicação da letra 's'. Sob as regras morfológicas da composição, por que ela é por justaposição?",
        [
            "Porque houve perda do fonema /o/ na transição entre o verbo e o substantivo.",
            "Porque a duplicação do 's' é mera convenção ortográfica para manter o som /s/, sem perda de fonemas.",
            "Porque se trata de um neologismo criado pela botânica no final do século vinte.",
            "Porque o vocábulo é formado por um radical nominal associado a um prefixo latino.",
            "Porque o primeiro elemento perdeu sua acentuação tônica original durante a fusão."
        ],
        "B",
        "A duplicação gráfica do s visa unicamente preservar a pronúncia surda /s/ entre vogais, sem que tenha havido supressão de nenhum som."
    ),
    # q24 - C
    (
        "Observe o emprego da palavra 'monstro' na oração: 'Aquele atleta teve um desempenho monstro na competição'. Qual fenômeno ocorreu?",
        [
            "Derivação regressiva de um verbo de ação física.",
            "Composição por aglutinação de termos esportivos.",
            "Derivação imprópria, atuando o substantivo como adjetivo de valor intensificador.",
            "Neologismo literário copiado das obras de ficção científica.",
            "Abreviação vocabular de monstruosidade atlética."
        ],
        "C",
        "O substantivo 'monstro' foi convertido em adjetivo qualificativo com valor de extraordinário ou imenso, caso típico de derivação imprópria."
    ),
    # q25 - D
    (
        "Dentre as sequências abaixo, identifique o trio cujos vocábulos exigem obrigatoriamente a presença simultânea de prefixo e sufixo para terem existência no idioma:",
        [
            "Ultramarino, deslealdade e predestinado.",
            "Internacional, antiético e recém-nascido.",
            "Desonestidade, submerso e desgoverno.",
            "Ajoelhar, esquentar e engarrafar.",
            "Televisão, automobilismo e sociologia."
        ],
        "D",
        "Ajoelhar (joelho), esquentar (quente) e engarrafar (garrafa) dependem do acréscimo conjunto de afixos à base nominal: suprimido qualquer afixo, a forma resultante inexiste."
    ),
    # q26 - A
    (
        "Considere as palavras 'petróleo' (petra + oleum) e 'vinagre' (vinho + acre). Sob a ótica da estrutura lexical, como se classificam?",
        [
            "Compostos por aglutinação, com fusão e perda de integridade fonética dos radicais primitivos.",
            "Derivados por prefixação com morfemas gregos e desinências modo-temporais.",
            "Derivados regressivos que transformaram verbos de movimento em substantivos minerais.",
            "Onomatopeias que buscam reproduzir o ruído da queima de combustíveis líquidos.",
            "Abreviações vocabulares populares consagradas pelo comércio colonial de especiarias."
        ],
        "A",
        "Petróleo e vinagre são compostos por aglutinação histórica: os étimos fundiram-se com desgaste fônico substancial de suas raízes."
    ),
    # q27 - B
    (
        "O termo 'fidalgo' originou-se historicamente da contração da locução 'filho de algo'. De que modo a gramática histórica classifica essa composição?",
        [
            "Derivação sufixal aumentativa da nobreza.",
            "Composição por aglutinação com alteração fonética dos componentes.",
            "Derivação parassintética com perda de desinências nominais.",
            "Hibridismo de termos do latim clássico com o tupi arcaico.",
            "Derivação imprópria de um pronome indefinido medieval."
        ],
        "B",
        "Fidalgo aglutinou a expressão secular 'filho d'algo', alterando profundamente a forma dos radicais em uma única palavra indivisível."
    ),
    # q28 - C
    (
        "No conto 'A Terceira Margem do Rio', Guimarães Rosa utiliza a palavra 'deslembrar'. Sob a análise mórfica, como esse vocábulo foi construído?",
        [
            "Por derivação regressiva deverbal com valor de esquecimento total.",
            "Por composição por aglutinação unindo dois verbos transitivos diretos.",
            "Por derivação prefixal com acréscimo de 'des-' de valor negativo ao verbo 'lembrar'.",
            "Por derivação imprópria de um substantivo abstrato da cultura sertaneja.",
            "Por hibridismo poético articulando raízes gregas e dialetos populares."
        ],
        "C",
        "Guimarães Rosa mobiliza a derivação prefixal (des- + lembrar), criando um neologismo poético de altíssima densidade expressiva."
    ),
    # q29 - D
    (
        "Observe o vocábulo 'gasômetro': qual é a classificação do elemento '-o-' inserido entre os radicais?",
        [
            "Radical secundário com significado de pressão atmosférica.",
            "Desinência nominal de gênero masculino da primeira declinação.",
            "Sufixo aumentativo de instrumentos científicos industriais.",
            "Vogal de ligação eufônica para facilitar a junção dos radicais.",
            "Vogal temática verbal da segunda conjugação no infinitivo."
        ],
        "D",
        "O 'o' em gasômetro é vogal de ligação: não veicula significado, atuando como elemento eufônico de junção entre gás e metro."
    ),
    # q30 - E
    (
        "Em qual das alternativas temos um caso de neologismo semântico (atribuição de novo sentido a uma palavra preexistente)?",
        [
            "A criação do vocábulo 'anticonstitucionalissimamente'.",
            "A fabricação de termos técnicos como 'fotossíntese' e 'clorofila'.",
            "A junção de 'passa' com 'tempo' para formar 'passatempo'.",
            "A abreviação de 'fotografia' para a forma popular 'foto'.",
            "O uso da palavra 'gato' para designar uma ligação elétrica clandestina."
        ],
        "E",
        "Neologismo semântico ocorre quando um vocábulo antigo adquire uma acepção inteiramente nova no contexto social (ex: gato = ligação clandestina)."
    ),
    # q31 - B
    (
        "Considere a palavra 'incompatibilidade': identifique a sequência correta de seus elementos estruturais mórficos:",
        [
            "Radical + vogal temática + desinência modo-temporal + desinência de número.",
            "Prefixo de negação (in-) + radical (compat-) + vogal de ligação (-i-) + sufixo nominal (-bilidade).",
            "Dois radicais justapostos sem nenhum afixo derivacional intermediário.",
            "Prefixo de tempo anterior + radical grego + desinência de gênero feminino.",
            "Palavra primitiva indivisível que não possui morfemas menores em sua constituição."
        ],
        "B",
        "Incompatibilidade estrutura-se por prefixo (in-) + radical latino (compat-) + vogal de ligação (-i-) + sufixo formador de substantivo (-bilidade)."
    ),
    # q32 - C
    (
        "No enunciado 'Ele falou grosso com os funcionários durante a reunião', a palavra 'grosso' passou por qual processo?",
        [
            "Derivação prefixal intensificadora de voz.",
            "Derivação regressiva deverbal com supressão de fonemas.",
            "Derivação imprópria, atuando o adjetivo com valor de advérbio de modo.",
            "Composição por justaposição com sentido de autoritarismo corporativo.",
            "Neologismo lexical criado exclusivamente pelo direito do trabalho."
        ],
        "C",
        "Em 'falou grosso' (equivalente a falou asperamente), o adjetivo 'grosso' foi convertido em advérbio de modo (derivação imprópria)."
    ),
    # q33 - D
    (
        "Qual das seguintes palavras é formada por derivação prefixal e sufixal independente, e NÃO por parassíntese?",
        [
            "Amanhecer.",
            "Envernizar.",
            "Desalmado.",
            "Infidelidade.",
            "Aterissar."
        ],
        "D",
        "Em 'infidelidade', existem as formas independentes 'fidelidade' e 'infiel'. A anexação dos afixos não foi simultânea, afastando a parassíntese."
    ),
    # q34 - E
    (
        "A palavra 'burocracia' resulta da fusão do francês 'bureau' (escritório) com o grego 'kratos' (poder). Como ela se classifica?",
        [
            "Onomatopeia política.",
            "Abreviação vocabular administrativa.",
            "Composição por justaposição simples.",
            "Derivação parassintética institucional.",
            "Hibridismo de raízes procedentes de idiomas distintos."
        ],
        "E",
        "A união de morfemas procedentes de idiomas diferentes (bureau do francês + kratos do grego) constitui hibridismo lexical."
    ),
    # q35 - A
    (
        "Observe o termo 'chaleira': qual é a análise correta da consoante 'l' presente na estrutura morfológica da palavra?",
        [
            "Consoante de ligação eufônica que une a base 'chá' ao sufixo '-eira'.",
            "Radical independente com significado de vasilha de porcelana.",
            "Desinência verbal indicadora de ação contínua em alta temperatura.",
            "Prefixo latino que indica instrumento de aquecimento de água potável.",
            "Vogal temática anômala transformada em consoante fricativa surda."
        ],
        "A",
        "O 'l' em chaleira (chá + eira) é uma consoante de ligação puramente eufônica para evitar o hiato dissonante /ʃa-ej-ra/."
    ),
    # q36 - C
    (
        "Em qual das opções abaixo o substantivo em destaque foi formado por derivação regressiva?",
        [
            "O plantio de soja bateu recordes históricos de exportação neste ano.",
            "O motorista comprou um lindo automóvel novo na concessionária da cidade.",
            "A pesca da sardinha foi suspensa pelas autoridades durante o período de defeso.",
            "A lealdade do velho amigo confortou o coração do poeta na velhice.",
            "O passatempo predileto das crianças era jogar xadrez nas tardes de domingo."
        ],
        "C",
        "'A pesca' deriva do verbo 'pescar' pela redução da desinência infinitiva e acréscimo da vogal temática nominal (derivação regressiva)."
    ),
    # q37 - D
    (
        "Qual é a correta identificação dos morfemas da forma verbal 'partiríamos'?",
        [
            "Part- (radical), -i- (vogal temática), -ría- (DMT), -mos (DNP).",
            "Parti- (radical), -ria- (desinência de gênero), -mos (consoante de ligação).",
            "Part- (tema), -iría- (vogal temática verbal), -mos (desinência flexional nominal).",
            "Part- (radical), -i- (vogal temática da 3ª conjugação), -ría- (desinência modo-temporal de futuro do pretérito), -mos (desinência número-pessoal).",
            "Partir- (radical pleno), -ía- (sufixo derivacional verbal), -mos (morfema nulo)."
        ],
        "D",
        "A análise estrutural é: part- (radical) + -i- (vogal temática da 3ª conjugação) + -ría- (DMT de futuro do pretérito) + -mos (DNP 1ª pessoa plural)."
    ),
    # q38 - E
    (
        "Na expressão popular 'sextou', muito utilizada para comemorar a chegada da sexta-feira, qual mecanismo morfológico foi acionado?",
        [
            "Derivação regressiva com perda de consoantes nasais.",
            "Composição por aglutinação de termos medievais religiosos.",
            "Hibridismo de raiz latina com sufixos da língua inglesa.",
            "Abreviação vocabular que reduziu a palavra sexta-feira.",
            "Neologismo derivacional, transformando substantivo em verbo flexionado no pretérito perfeito."
        ],
        "E",
        "'Sextou' é neologismo lúdico contemporâneo: pegou o substantivo 'sexta' e aplicou a desinência verbal de pretérito perfeito '-ou' como verbo intransitivo."
    ),
    # q39 - A
    (
        "Considere as palavras 'pé-de-meia', 'segunda-feira' e 'couve-flor'. Por que todas são compostas por justaposição?",
        [
            "Porque os elementos que as compõem mantêm sua autonomia fônica sem perda de fonemas.",
            "Porque foram inventadas por agricultores rurais durante a colheita de alimentos.",
            "Porque possuem hífen duplo obrigatório estabelecido pelo Acordo Ortográfico.",
            "Porque todas resultam da redução de verbos de primeira conjugação no imperativo.",
            "Porque são palavras que exercem exclusivamente a função de advérbios de tempo."
        ],
        "A",
        "Nos compostos por justaposição, os radicais unem-se preservando sua integridade fonética e acentuação própria, sem supressão de sons."
    ),
    # q40 - B
    (
        "Por que o estudo sistemático dos processos de formação de palavras enriquece a capacidade de interpretação textual do estudante?",
        [
            "Porque permite decorar listas de palavras para nunca mais errar contas matemáticas.",
            "Porque capacita o leitor a deduzir o significado de termos desconhecidos pela análise de suas raízes e afixos.",
            "Porque proíbe os escritores contemporâneos de utilizarem palavras que não constem em dicionários antigos.",
            "Porque garante que os jovens passem a falar apenas em latim arcaico durante o horário de almoço.",
            "Porque elimina a necessidade de existir professores de redação e literatura no ensino médio."
        ],
        "B",
        "Compreender a morfologia permite desmembrar palavras complexas em seus blocos significativos, decodificando sentidos inéditos pela etimologia e afixos."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "No conto 'A Hora e Vez de Augusto Matraga', Guimarães Rosa utiliza a criação vocabular 'enxadrezar' para descrever a disposição visual em xadrez. Qual é o processo morfológico dessa formação e o efeito estilístico gerado na narrativa?",
        [
            "Derivação regressiva que reduziu o substantivo xadrez a um jogo de tabuleiro infantil.",
            "Composição por aglutinação que uniu o substantivo xadrez ao advérbio de intensidade já.",
            "Hibridismo de termos árabes com desinências verbais da primeira conjugação latina.",
            "Derivação parassintética (en- + xadrez + -ar), criando um neologismo poético de forte valor plástico visual.",
            "Derivação imprópria que transformou uma jogada de mestre em um substantivo abstrato comum."
        ],
        "D",
        "- **Etapa 1:** Analisar a morfologia: a base 'xadrez' recebeu simultaneamente o prefixo 'en-' e o sufixo verbal '-ar'. Não existem as formas isoladas 'enxadrez' nem 'xadrezar' no português comum.\n- **Etapa 2:** Concluir que a parassíntese poética constrói uma metáfora visual poderosa, traduzindo o arranjo espacial do sertão em uma imagem geométrica vívida."
    ),
    # q42 - E
    (
        "Em um manifesto político, os autores denunciam o 'sucateamento' dos serviços essenciais e o 'empoderamento' das comunidades vulneráveis. Sob a ótica da produtividade mórfica, como esses neologismos são legitimados no discurso contemporâneo?",
        [
            "São erros de vocabulário que desrespeitam a história da gramática normativa de Portugal.",
            "Foram criados por tradução automática de computadores sem nenhuma utilidade prática real.",
            "Deveriam ser substituídos por palavras em latim clássico para terem validade documental pública.",
            "São gírias passageiras que desaparecerão do idioma assim que a eleição municipal for concluída.",
            "Atendem a demandas sociais e históricas reais, aplicando sufixos nominais altamente produtivos (-mento) sobre bases legítimas."
        ],
        "E",
        "- **Etapa 1:** Identificar a estrutura dos termos: sucatear + -mento (ação de sucatear) e empoderar + -mento (processo de conquista de poder coletivo).\n- **Etapa 2:** Reconhecer que o sufixo formador de substantivos de ação '-mento' é plenamente produtivo, nomeando com precisão técnica novas dinâmicas sociopolíticas legítimas."
    ),
    # q43 - A
    (
        "Considere a estrofe de Augusto dos Anjos no poema 'Versos Íntimos': 'O homem, que, nesta terra miserável, / Mora, entre feras, sente inevitável / Necessidade de também ser fera'. Analise a formação mórfica do vocábulo 'inevitável':",
        [
            "Derivação prefixal e sufixal a partir do verbo evitar: prefixo de negação 'in-' + radical 'evit-' + sufixo de possibilidade '-ável'.",
            "Derivação parassintética na qual o prefixo e o sufixo foram anexados de forma obrigatória e simultânea.",
            "Composição por justaposição unindo a preposição em com o adjetivo qualificativo evitável.",
            "Derivação regressiva que eliminou a última sílaba de um substantivo grego antigo da tragédia clássica.",
            "Palavra primitiva indivisível que não aceita divisão em morfemas menores na fonologia moderna."
        ],
        "A",
        "- **Etapa 1:** Localizar a raiz primitiva: o verbo 'evitar'. A partir dele, forma-se o adjetivo 'evitável' com o sufixo de possibilidade '-ável'.\n- **Etapa 2:** O prefixo negativo 'in-' agrega-se à forma adjetiva autônoma existente ('evitável' -> 'inevitável'), configurando derivação prefixal e sufixal independente."
    ),
    # q44 - B
    (
        "Em uma crônica jornalística sobre inteligência artificial, o autor escreve: 'A robotização do trabalho assusta, mas a humanização do atendimento encanta'. Como se dá a cadeia derivacional da palavra 'humanização'?",
        [
            "Formou-se diretamente do latim 'homo' por composição por aglutinação em etapa única secular.",
            "Partiu do adjetivo 'humano', gerou o verbo 'humanizar' (-izar) e culminou no substantivo de ação 'humanização' (-ção).",
            "Resultou da soma de dois radicais gregos justapostos sem nenhuma vogal temática de ligação.",
            "Trata-se de uma abreviação vocabular que reduziu a expressão humanidade em ação no mundo moderno.",
            "Formou-se por derivação imprópria ao substantivar um pronome demonstrativo clássico arcaico."
        ],
        "B",
        "- **Etapa 1:** Identificar a base primeira: o adjetivo 'humano'. Dele deriva o verbo causativo 'humanizar' pelo acréscimo do sufixo verbal '-izar'.\n- **Etapa 2:** Do verbo 'humanizar', extrai-se a raiz para a anexação do sufixo nominal '-ção', formando o substantivo abstrato de processo 'humanização' em derivação sufixal sucessiva."
    ),
    # q45 - C
    (
        "Sob a ótica da morfologia descritiva, o adjetivo 'desalmado' exemplifica um caso rigoroso de parassíntese. O que fundamenta categoricamente essa classificação técnica?",
        [
            "Porque a palavra alma é um substantivo concreto que não pode receber sufixos adjetivais na escrita.",
            "Porque apresenta um encontro vocálico duplo que se separa obrigatoriamente na divisão em sílabas.",
            "Porque a supressão do prefixo 'des-' geraria 'almado' (inexistente), e a supressão de '-ado' geraria 'desalma' (inexistente).",
            "Porque foi importada do vocabulário da alquimia medieval para designar pessoas sem coração físico.",
            "Porque o prefixo 'des-' atua como elemento eufônico que não altera o significado do radical primitivo."
        ],
        "C",
        "- **Etapa 1:** Aplicar o teste da simultaneidade mórfica: isolar o radical 'alm-' (de alma) e testar os afixos isoladamente.\n- **Etapa 2:** Constatar que no léxico português não existem 'almado' como adjetivo autônomo nem 'desalma'. A dependência mútua comprova a parassíntese pura."
    ),
    # q46 - E
    (
        "Em um poema experimental contemporâneo, lê-se: 'O mar maresiava meus pensamentos azuis'. Como a análise linguística explica a criação e o efeito poético do verbo 'maresiava'?",
        [
            "O poeta cometeu um erro de concordância verbal que a editora esqueceu de corrigir na publicação final.",
            "O termo é uma cópia literal de verbos defectivos da língua inglesa que não aceitam tempo passado.",
            "A palavra resultou da composição por aglutinação entre o substantivo mar e o adjetivo azul marinho.",
            "Trata-se de uma abreviação vocabular criada para economizar espaço físico na folha de papel do livro.",
            "O autor acionou a produtividade sufixal verbal, convertendo o substantivo 'maresia' em verbo poético de ação sensorial."
        ],
        "E",
        "- **Etapa 1:** Identificar a base nominal 'maresia' (odor e brisa salina do mar) e o processo de verbalização com desinência de imperfeito (-va).\n- **Etapa 2:** Compreender que o neologismo literário expande a expressividade poética, transformando uma sensação ambiental estática em uma ação dinâmica que invade a mente do eu lírico."
    ),
    # q47 - A
    (
        "Considere a formação dos substantivos 'o combate' e 'a combatente'. Qual distinção morfológica governa a gênese desses dois vocábulos a partir do verbo 'combater'?",
        [
            "'Combate' é formado por derivação regressiva (deverbal); 'combatente' é formado por derivação sufixal (-ente).",
            "Ambos são compostos por aglutinação com perda de consoantes nasais na raiz primária.",
            "'Combate' é derivação imprópria; 'combatente' é derivação parassintética de sentido guerreiro.",
            "Ambos são arcaísmos latinos que entraram na língua sem nenhuma alteração morfológica.",
            "'Combate' é uma onomatopeia do choque de espadas; 'combatente' é um hibridismo greco-romano."
        ],
        "A",
        "- **Etapa 1:** Analisar 'o combate': forma-se pela redução da desinência verbal de combater com acréscimo de vogal temática nominal (derivação regressiva de ação).\n- **Etapa 2:** Analisar 'combatente': forma-se pelo acréscimo do sufixo nominal de agente participial '-ente' sobre o tema verbal (derivação sufixal)."
    ),
    # q48 - B
    (
        "Ao comparar os verbos 'anoitecer' e 'amanhecer', ambos indicando transições temporais da natureza, que arquitetura mórfica comum conecta a gênese dessas duas palavras?",
        [
            "Composição por justaposição de advérbios de tempo e substantivos concretos.",
            "Derivação parassintética com o prefixo 'a-' e o sufixo inceptivo incoativo '-ecer'.",
            "Derivação regressiva que eliminou as vogais tônicas dos substantivos noite e manhã.",
            "Hibridismo de termos do grego antigo com desinências verbais germânicas medievais.",
            "Derivação imprópria que converteu dois adjetivos qualificativos em verbos de ligação."
        ],
        "B",
        "- **Etapa 1:** Identificar as bases substantivas: 'noite' e 'manhã'.\n- **Etapa 2:** Verificar o acréscimo simultâneo do prefixo 'a-' e do sufixo '-ecer' (que indica início de processo ou mudança de estado), configurando parassíntese em ambos os casos."
    ),
    # q49 - C
    (
        "Em um tratado de ecologia, o pesquisador escreve: 'A bioacumulação de metais pesados nos ecossistemas aquáticos ameaça a cadeia alimentar'. Analise a arquitetura mórfica da palavra 'bioacumulação':",
        [
            "É uma palavra primitiva indivisível originada diretamente do hebraico antigo da antiguidade.",
            "É um composto por aglutinação com perda de fonemas vocálicos na raiz acumulativa.",
            "É formada pelo elemento grego 'bio-' (vida) associado ao substantivo derivado sufixalmente 'acumulação'.",
            "É uma derivação imprópria na qual um verbo no infinitivo foi transformado em substantivo mineral.",
            "É uma onomatopeia que imita o ruído da água corrente nos rios poluídos por mercúrio."
        ],
        "C",
        "- **Etapa 1:** Reconhecer o elemento composicional erudito 'bio-' (do grego bios = vida).\n- **Etapa 2:** Notar que ele se une à palavra 'acumulação' (já derivada do verbo acumular com o sufixo -ção), formando vocábulo técnico da biologia por composição com elemento de origem erudita."
    ),
    # q50 - D
    (
        "Considere a oração: 'O silêncio do deserto era um não ensurdecedor'. Como a morfologia e a estilística analisam a função e o sentido da palavra 'não' nesse contexto poético?",
        [
            "O vocábulo atua como advérbio de negação simples sem nenhuma alteração de valor gramatical.",
            "A palavra cometeu um erro de sintaxe por não ter sido acompanhada de um verbo de ligação.",
            "O termo deve ser substituído por uma conjunção adversativa para que o período faça sentido lógico.",
            "Trata-se de derivação imprópria: o advérbio foi substantivado pelo artigo, ganhando densidade existencial dramática.",
            "Trata-se de uma abreviação vocabular que reduziu o substantivo negação à sua primeira sílaba."
        ],
        "D",
        "- **Etapa 1:** Observar a presença do artigo indefinido 'um' anteposto à palavra 'não'.\n- **Etapa 2:** Concluir que a anteposição do artigo opera derivação imprópria (conversão), transformando o advérbio em substantivo conceitual profundo ('o não' = a recusa cósmica, a ausência plena)."
    ),
    # q51 - A
    (
        "Ao dissecar a anatomia mórfica do advérbio modalizador 'infelizmente', qual descrição discrimina com precisão cirúrgica seus constituintes e seu processo formativo?",
        [
            "Radical feliz; prefixo in- e sufixo -mente; derivação prefixal e sufixal independente.",
            "Radical infeliz; vogal temática nominal -e; derivação parassintética pura.",
            "Dois radicais independentes (in + mente); composição por aglutinação modal.",
            "Radical felizmente; prefixo de intensidade in-; derivação regressiva adverbial.",
            "Palavra primitiva da primeira conjugação sem afixos derivacionais em sua raiz."
        ],
        "A",
        "- **Etapa 1:** Isolar a base: 'feliz'. O prefixo 'in-' cria o adjetivo 'infeliz'. O sufixo '-mente' cria o advérbio de modo 'felizmente'.\n- **Etapa 2:** Como ambas as etapas existem de forma independente ('infeliz' e 'felizmente'), o vocábulo é formado por derivação prefixal e sufixal (e não parassintética)."
    ),
    # q52 - B
    (
        "No vocábulo 'antidoping', frequentemente utilizado no noticiário esportivo, ocorre a junção de um prefixo grego ('anti-') com uma raiz da língua inglesa ('doping'). Esse vocábulo constitui qual tipo de formação?",
        [
            "Derivação regressiva de um verbo de ação química esportiva.",
            "Hibridismo, articulando elementos morfológicos de línguas diferentes em uma nova unidade.",
            "Composição por aglutinação secular com perda da última sílaba do radical.",
            "Onomatopeia que reproduz o ruído das seringas nos exames laboratoriais.",
            "Derivação imprópria de um substantivo próprio de um atleta olímpico famoso."
        ],
        "B",
        "- **Etapa 1:** Analisar a procedência dos elementos: prefixo grego 'anti-' + substantivo inglês 'doping'.\n- **Etapa 2:** Confirmar a definição clássica de hibridismo: vocábulo forjado a partir de elementos procedentes de idiomas distintos em cooperação lexical."
    ),
    # q53 - C
    (
        "Considere a forma verbal 'amássemos': qual é a correta segmentação mórfica dos seus constituintes e suas respectivas classificações gramaticais?",
        [
            "Am- (tema), -á- (vogal de ligação), -sse- (sufixo verbal), -mos (desinência de gênero).",
            "Amá- (radical pleno), -sse- (vogal temática nominal), -mos (consoante eufônica de plural).",
            "Am- (radical), -á- (vogal temática da 1ª conjugação), -sse- (DMT pretérito imperfeito do subjuntivo), -mos (DNP 1ª pessoa plural).",
            "Am- (prefixo de amor), -asse- (radical secundário), -mos (desinência de particípio passado).",
            "A- (morfema nulo), -mas- (radical), -se- (pronome apassivador), -mos (desinência nominal)."
        ],
        "C",
        "- **Etapa 1:** Radical 'am-' + vogal temática 'a' (1ª conjugação verbal), formando o tema 'ama-'.\n- **Etapa 2:** Morfema '-sse-' (DMT = pretérito imperfeito do modo subjuntivo) + '-mos' (DNP = primeira pessoa do plural). Análise perfeitamente canônica."
    ),
    # q54 - D
    (
        "Em um romance policial, o detetive afirma: 'O suspeito não deu um pio durante todo o interrogatório na delegacia'. Qual é a explicação morfológica para o substantivo 'pio'?",
        [
            "Derivação regressiva deverbal que reduziu o verbo piar a um substantivo de sentido negativo.",
            "Composição por justaposição de termos arcaicos da inquisição medieval europeia.",
            "Hibridismo de raiz latina com desinências nominais de línguas indígenas amazônicas.",
            "Substantivo onomatopeico (derivado do ruído 'piu' das aves), substantivado e empregado em sentido figurado.",
            "Derivação imprópria de um adjetivo latino que indicava virtude religiosa e moral."
        ],
        "D",
        "- **Etapa 1:** Recordar a raiz onomatopeica de 'piar' / 'pio' (imitação do canto das aves pequeninas).\n- **Etapa 2:** Concluir que a onomatopeia substantivada foi cristalizada na locução popular ('não dar um pio' = manter silêncio absoluto), aliando recurso fônico à expressividade da língua."
    ),
    # q55 - E
    (
        "Tomando o verbo primitivo 'alcançar' como ponto de partida, qual sequência reconstitui fielmente os passos sucessivos de derivação que deram origem a 'inalcançável'?",
        [
            "Alcançar gerou o composto aglutinado alcançável que recebeu um pronome reflexivo átono.",
            "Alcançar virou substantivo por derivação regressiva e depois recebeu o sufixo causativo -izar.",
            "Trata-se de uma formação parassintética na qual o prefixo in- e o sufixo -ável foram anexados juntos.",
            "O verbo primitivo alcançou o status de monossílabo átono antes de receber a vogal temática nominal.",
            "De alcançar (verbo) derivou-se alcançável (adjetivo com sufixo de possibilidade -vel); a este agregou-se o prefixo de negação in-."
        ],
        "E",
        "- **Etapa 1:** Base primitiva verbal: 'alcançar'. Pelo acréscimo do sufixo de possibilidade/capacidade '-ável', forma-se o adjetivo 'alcançável'.\n- **Etapa 2:** Sobre o adjetivo autônomo 'alcançável', opera a prefixação negativa com 'in-', resultando em 'inalcançável' (derivação sufixal seguida de prefixal)."
    ),
    # q56 - B
    (
        "No conto 'Grande Sertão: Veredas', Riobaldo declara: 'O senhor vá e veja o que é um transviver de paixão'. Qual mecanismo Guimarães Rosa mobilizou para forjar a palavra 'transviver'?",
        [
            "Abreviação vocabular que uniu as palavras transporte e sobrevivência no sertão.",
            "Prefixação com o prefixo erudito 'trans-' (além de, através de) acoplado ao verbo 'viver', criando um neologismo metafísico.",
            "Composição por aglutinação que suprimiu a primeira sílaba de um substantivo africano colonial.",
            "Derivação regressiva que transformou a travessia de jagunços em um verbo de primeira conjugação.",
            "Onomatopeia que reproduz o galope dos cavalos atravessando as veredas mortas."
        ],
        "B",
        "- **Etapa 1:** Identificar o prefixo latino 'trans-' (que denota passagem para o outro lado, travessia ou transcendência).\n- **Etapa 2:** Compreender que anexá-lo ao verbo comum 'viver' cria um neologismo poético de rara beleza existencial, significando viver além dos limites convencionais da condição humana."
    ),
    # q57 - C
    (
        "Considere os vocábulos 'pesquisador' e 'pesquisa'. Sob a perspectiva cronológica e lógica da derivação regressiva, qual deles é a palavra primitiva?",
        [
            "O substantivo pesquisa é a palavra primitiva que deu origem ao verbo pesquisar por sufixação.",
            "O adjetivo pesquisador é o termo mais antigo da língua portuguesa, originado no século dez.",
            "O verbo 'pesquisar' é a base primitiva de ação; 'pesquisa' é o substantivo derivado regressivo e 'pesquisador' é o derivado sufixal.",
            "Ambas as palavras nasceram simultaneamente por composição por justaposição em documentos do império.",
            "Nenhuma das palavras possui relação morfológica ou etimológica com a atividade científica moderna."
        ],
        "C",
        "- **Etapa 1:** Recordar o princípio da derivação regressiva: o verbo primitivo nomeia a ação de pesquisar.\n- **Etapa 2:** O substantivo abstrato que nomeia o evento da ação ('a pesquisa') é derivado regressivo do verbo; já o agente da pesquisa ('o pesquisador') é formado pelo sufixo de agente '-dor' sobre o mesmo verbo."
    ),
    # q58 - D
    (
        "Empregando os sufixos '-mento' e '-ção', o português formou os substantivos 'repatriamento' e 'repatriação' a partir do mesmo verbo primitivo. Que reflexão linguística esse fenômeno suscita sobre a produtividade morfológica?",
        [
            "Que uma das duas palavras deve ser proibida imediatamente pelos dicionários por ser cópia defeituosa da outra.",
            "Que a língua portuguesa não possui regras para formar palavras e aceita qualquer combinação aleatória.",
            "Que os sufixos da língua portuguesa só podem ser utilizados com palavras de origem indígena tropical.",
            "Que a língua dispõe de sufixos concorrentes (-mento e -ção) para a formação de substantivos de ação a partir de verbos.",
            "Que os substantivos terminados em -mento são exclusivamente masculinos e os em -ção são neutros."
        ],
        "D",
        "- **Etapa 1:** Observar que tanto '-mento' quanto '-ção' são sufixos nominais formadores de substantivos a partir de bases verbais.\n- **Etapa 2:** Concluir que a concorrência entre sufixos cognatos é manifestação da extraordinária riqueza e flexibilidade do sistema derivacional português (repatriamento / repatriação; salvamento / salvação)."
    ),
    # q59 - E
    (
        "Ao examinar a sigla 'Petrobras' (de Petróleo Brasileiro S.A.), os linguistas a classificam não apenas como sigla simples, mas como um acrônimo. Qual é a justificativa técnica para essa distinção?",
        [
            "Porque é uma palavra que foi inventada por engenheiros mecânicos em refinarias de combustível fóssil.",
            "Porque o nome da empresa deve ser grafado obrigatoriamente com letras maiúsculas em documentos oficiais.",
            "Porque é uma palavra formada exclusivamente por três consoantes nasais sem nenhuma vogal articulada.",
            "Porque as siglas só podem ser formadas por palavras procedentes do latim eclesiástico medieval.",
            "Porque ela é lida e pronunciada sílaba por sílaba como uma palavra comum, e não soletrada letra por letra."
        ],
        "E",
        "- **Etapa 1:** Distinguir sigla soletrada (ex: CPF = cê-pê-éfe; RG = érre-gê) de acrônimo silábico.\n- **Etapa 2:** Como 'Petrobras' ou 'Embraer' aglutinam sílabas ou pedaços de palavras formando uma unidade pronunciável com fluidez silábica natural (pe-tro-bras), trata-se tecnicamente de um acrônimo."
    ),
    # q60 - A
    (
        "Qual é a síntese definitiva sobre a importância do estudo da morfologia e dos processos de formação de palavras para a autonomia intelectual do estudante do Ensino Médio?",
        [
            "A morfologia revela a arquitetura criativa da língua, capacitando o jovem a decodificar textos complexos e a criar novos sentidos com precisão.",
            "O domínio da estrutura das palavras serve exclusivamente para decorar tabelas e tirar nota dez em provas de classificação mecânica.",
            "A ciência dos morfemas foi criada para proibir as pessoas de usarem a criatividade e a poesia na comunicação cotidiana.",
            "O estudo dos radicais prova que o vocabulário da língua portuguesa é estático e que nenhuma palavra nova pode ser inventada.",
            "A análise mórfica transforma o estudante em um mero repetidor passivo de regras antiquadas sem relação com a vida prática."
        ],
        "A",
        "- **Etapa 1:** Resgatar as competências da BNCC (EM13LP06, EM13LP08): análise da estrutura interna dos vocábulos e reflexão sobre a dinamicidade lexical.\n- **Etapa 2:** Consolidar a visão de que a morfologia liberta o pensamento, capacitando o estudante a compreender o patrimônio das palavras existentes e a participar ativamente da renovação constante do idioma com maturidade e cidadania."
    )
]

# Construção do Documento Markdown
linhas = []
linhas.append("---")
linhas.append('série: "Ensino Médio"')
linhas.append('disciplina: "Língua Portuguesa"')
linhas.append('objeto_de_conhecimento: "Morfologia e Processos de Formação de Palavras: Estrutura Mórfica, Derivação e Neologismos"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Morfologia e Processos de Formação de Palavras: Estrutura Mórfica, Derivação e Neologismos")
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
linhas.append("- BASÍLIO, Margarida. *Teoria Lexical*. 8. ed. São Paulo: Ática, 2004.")
linhas.append("- BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
linhas.append("- CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.")
linhas.append("- KEHDI, Valter. *Morfemas do Português*. 7. ed. São Paulo: Ática, 2007.")

conteudo_md = "\n".join(linhas)

with open(arquivo_temporario, "w", encoding="utf-8") as f:
    f.write(conteudo_md)

print(f"[OK] Draft gerado com sucesso em: {arquivo_temporario}")
print("Acionando validador_educamob.py...")

cmd = [
    sys.executable,
    r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py",
    arquivo_temporario,
    caminho_final
]

res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
print(res.stdout)
if res.stderr:
    print(res.stderr)

if res.returncode == 0:
    print(f"🏆 SUCESSO: Capítulo 05 100% Validado e Salvo em {caminho_final}")
else:
    print(f"❌ ERRO: Falha na validação do Capítulo 05 (Exit Code {res.returncode})")
    sys.exit(res.returncode)

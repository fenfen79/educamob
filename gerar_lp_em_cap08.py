# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 08
Objeto: Morfossintaxe Verbal: Estrutura, Temporalidade, Modos, Correlação e Vozes Verbais
Habilidades: EM13LP07, EM13LP08
Destino: content/medio/volume-unico/lingua-portuguesa/cap-08-morfossintaxe-verbal-tempos-vozes/ebooks/em-lp-c08-obj1-verbo-conjugacao-temporalidade-vozes-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-08-morfossintaxe-verbal-tempos-vozes\ebooks\em-lp-c08-obj1-verbo-conjugacao-temporalidade-vozes-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c08.md"
habilidade = "EM13LP08"
slug_objeto = "morfossintaxe-verbal-tempos-vozes"
ebook_fonte = "em-lp-c08-obj1-verbo-conjugacao-temporalidade-vozes.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "Como a morfossintaxe define o elemento que reúne o radical e a vogal temática de um verbo?",
        [
            "Tema.",
            "Desinência modo-temporal.",
            "Desinência número-pessoal.",
            "Afixo derivacional derivado.",
            "Vogal de ligação eufônica."
        ],
        "A",
        "O tema verbal é formado pela junção direta do radical com a vogal temática (exemplo: cant- + -a- = canta-)."
    ),
    # q02 - B
    (
        "Por qual razão etimológica e histórica o verbo 'pôr' e seus derivados pertencem à segunda conjugação?",
        [
            "Porque apresenta desinência número-pessoal idêntica aos verbos da terceira conjugação.",
            "Porque deriva do étimo latino 'ponere', que possuía a vogal temática 'e' da segunda conjugação.",
            "Porque foi classificado arbitrariamente por gramáticos renascentistas portugueses.",
            "Porque forma o particípio passado com a terminação regular em -ido.",
            "Porque atua exclusivamente como verbo auxiliar nas locuções de particípio."
        ],
        "B",
        "Historicamente, 'pôr' origina-se do latim 'ponere' (poer em português arcaico), razão pela qual se vincula à 2ª conjugação."
    ),
    # q03 - C
    (
        "No verbo 'cantávamos', qual função mórfica é desempenhada pelo segmento '-va-'?",
        [
            "Vogal temática da primeira conjugação verbal.",
            "Desinência número-pessoal da primeira pessoa do plural.",
            "Desinência modo-temporal de pretérito imperfeito do indicativo.",
            "Radical semântico que expressa a ação de cantar.",
            "Morfema zero de aspecto pontual concluído."
        ],
        "C",
        "O morfema '-va-' indica simultaneamente o modo indicativo e o tempo pretérito imperfeito (DMT)."
    ),
    # q04 - D
    (
        "Qual modo verbal é caracterizado por expressar certeza factual, realidade e ações habituais?",
        [
            "Modo subjuntivo.",
            "Modo imperativo afirmativo.",
            "Modo imperativo negativo.",
            "Modo indicativo.",
            "Modo infinitivo pessoal flexionado."
        ],
        "D",
        "O modo indicativo é a modalidade verbal prototípica da certeza, dos fatos consumados ou tidos como certos pelo enunciador."
    ),
    # q05 - E
    (
        "Em qual das alternativas o verbo expressa uma ação hipotética ou de incerteza própria do modo subjuntivo?",
        [
            "O cientista comprovou a eficácia do tratamento.",
            "Eles viajarão para o exterior no final do ano letivo.",
            "Nós estudamos com afinco todos os dias.",
            "O candidato venceu a eleição com ampla maioria.",
            "Se eles comparecessem à reunião, o acordo seria firmado."
        ],
        "E",
        "A forma 'comparecessem' está no pretérito imperfeito do subjuntivo, expressando condição ou hipótese incerta."
    ),
    # q06 - B
    (
        "Como se forma legitimamente a segunda pessoa do singular ('tu') no imperativo afirmativo?",
        [
            "A partir da segunda pessoa do presente do subjuntivo sem alteração.",
            "A partir da segunda pessoa do singular do presente do indicativo, eliminando-se a letra 's'.",
            "Pelo acréscimo obrigatório da desinência modo-temporal do pretérito perfeito.",
            "A partir do infinitivo impessoal com a desinência número-pessoal -mos.",
            "Pela cópia integral da terceira pessoa do singular do futuro do presente."
        ],
        "B",
        "No imperativo afirmativo, a 2ª pessoa do singular (tu) deriva diretamente do presente do indicativo ('tu cantas'), suprimindo-se o 's' final ('canta tu')."
    ),
    # q07 - C
    (
        "Qual oração apresenta correta correlação verbal entre o pretérito imperfeito do subjuntivo e o futuro do pretérito?",
        [
            "Se eu tivesse tempo, farei o curso preparatório.",
            "Se eu tiver tempo, faria o curso preparatório.",
            "Se eu tivesse tempo, faria o curso preparatório.",
            "Se eu tinha tempo, fizesse o curso preparatório.",
            "Se eu tivera tempo, fizera o curso preparatório."
        ],
        "C",
        "A correlação canônica exige: Pretérito Imperfeito do Subjuntivo ('tivesse') harmonizado com Futuro do Pretérito do Indicativo ('faria')."
    ),
    # q08 - D
    (
        "No que diz respeito aos verbos abundantes, qual particípio deve ser empregado com os verbos auxiliares 'ter' e 'haver'?",
        [
            "O particípio irregular exclusivamente.",
            "O infinitivo flexionado preposicionado.",
            "A forma reduzida em gerúndio simples.",
            "O particípio regular com terminação em -ado ou -ido.",
            "A desinência modo-temporal do futuro simples."
        ],
        "D",
        "Com os auxiliares 'ter' e 'haver', a tradição culta prescreve o particípio regular ('havia imprimido', 'tinha aceitado'). Com 'ser' e 'estar', usa-se o irregular ('foi impresso', 'está aceito')."
    ),
    # q09 - E
    (
        "Identifique a frase em que o verbo está flexionado na voz passiva sintética (ou pronominal):",
        [
            "O jovem feriu-se com a ferramenta de trabalho.",
            "Eles abraçaram-se calorosamente no reencontro.",
            "O relatório foi elaborado por peritos renomados.",
            "O aluno queixou-se das condições da sala de aula.",
            "Vendem-se apartamentos confortáveis no centro da cidade."
        ],
        "E",
        "Em 'Vendem-se apartamentos', o pronome 'se' atua como partícula apassivadora de um verbo transitivo direto, com 'apartamentos confortáveis' atuando como sujeito paciente."
    ),
    # q10 - A
    (
        "Qual é o tempo verbal da forma 'estudáramos' segundo a nomenclatura gramatical brasileira?",
        [
            "Pretérito mais-que-perfeito do indicativo simples.",
            "Pretérito imperfeito do subjuntivo plural.",
            "Futuro do pretérito do indicativo composto.",
            "Pretérito perfeito do indicativo sintético.",
            "Presente do subjuntivo com vogal de ligação."
        ],
        "A",
        "O morfema '-ra-' átono indica o pretérito mais-que-perfeito do indicativo simples ('estudáramos' = havíamos estudado)."
    ),
    # q11 - C
    (
        "Como se classifica o verbo 'ir' quanto à sua flexão, considerando formas como 'vou', 'fui' e 'ia'?",
        [
            "Verbo regular da terceira conjugação.",
            "Verbo defectivo unipessoal.",
            "Verbo anômalo, pois apresenta radicais heterogêneos ao longo da conjugação.",
            "Verbo abundante com triplo particípio.",
            "Verbo impessoal intransitivo."
        ],
        "C",
        "Verbos anômalos (como 'ser' e 'ir') sofrem profundas mutações de raiz, apresentando radicais morfologicamente distintos durante a flexão."
    ),
    # q12 - D
    (
        "Dentre os verbos a seguir, qual se enquadra na categoria de verbo defectivo por não possuir conjugação completa?",
        [
            "Cantar.",
            "Vender.",
            "Partir.",
            "Falir.",
            "Amar."
        ],
        "D",
        "'Falir' é verbo defectivo: no presente do indicativo, conjuga-se apenas em 'nós falimos' e 'vós falis', carecendo das três pessoas do singular e da terceira do plural."
    ),
    # q13 - E
    (
        "Na oração 'A ponte foi inaugurada pelo prefeito na manhã de ontem', como se classifica sintaticamente o termo 'pelo prefeito'?",
        [
            "Objeto direto preposicionado.",
            "Adjunto adverbial de instrumento público.",
            "Complemento nominal de inauguração.",
            "Sujeito paciente da voz ativa.",
            "Agente da passiva."
        ],
        "E",
        "Na voz passiva analítica, o termo preposicionado que realiza a ação verbal sofrida pelo sujeito paciente classifica-se como agente da passiva."
    ),
    # q14 - A
    (
        "Qual forma verbal do verbo 'haver' completa adequadamente a oração no sentido de existir: 'Naquela época, ______ grandes manifestações'?",
        [
            "Havia.",
            "Haviam.",
            "Houveram.",
            "Haveriam.",
            "Haviam havido."
        ],
        "A",
        "No sentido de existir ou ocorrer, o verbo 'haver' é impessoal, não possui sujeito e deve permanecer obrigatoriamente na terceira pessoa do singular ('Havia grandes manifestações')."
    ),
    # q15 - B
    (
        "Em 'Espero que vocês venham à palestra amanhã', qual tempo e modo verbal caracterizam a forma 'venham'?",
        [
            "Pretérito perfeito do indicativo.",
            "Presente do modo subjuntivo.",
            "Futuro do presente do indicativo.",
            "Pretérito imperfeito do subjuntivo.",
            "Imperativo afirmativo irregular."
        ],
        "B",
        "'Venham' expressa um desejo introduzido pela oração principal 'Espero que', flexionando-se no presente do subjuntivo."
    ),
    # q16 - D
    (
        "Qual é o imperativo negativo correto para a segunda pessoa do singular ('tu') do verbo 'falar'?",
        [
            "Não fala tu.",
            "Não falas tu.",
            "Não falai vós.",
            "Não fales tu.",
            "Não faleis vós."
        ],
        "D",
        "O imperativo negativo é inteiramente copiado do presente do subjuntivo: 'que tu fales' -> 'não fales tu'."
    ),
    # q17 - E
    (
        "No fragmento 'Se nós virmos o relatório, tomaremos as providências cabíveis', o verbo 'virmos' deriva de qual verbo primitivo?",
        [
            "Do verbo vir (locomoção).",
            "Do verbo virar (mudança de direção).",
            "Do verbo viver (existência biológica).",
            "Do verbo vigiar (atenção contínua).",
            "Do verbo ver (visão/leitura)."
        ],
        "E",
        "O futuro do subjuntivo do verbo 'ver' é 'quando eu vir, quando tu vires, quando ele vir, quando nós virmos'. O verbo 'vir' (deslocar-se) faz 'quando nós viermos'."
    ),
    # q18 - A
    (
        "Assinale a alternativa que apresenta o verbo 'manter' corretamente flexionado na terceira pessoa do plural do presente do indicativo:",
        [
            "Eles mantêm suas convicções com firmeza.",
            "Eles mantém suas convicções com firmeza.",
            "Eles manteem suas convicções com firmeza.",
            "Eles mantiveram suas convicções com firmeza.",
            "Eles manterão suas convicções com firmeza."
        ],
        "A",
        "Pelas regras ortográficas, os derivados de 'ter' e 'vir' levam acento agudo na 3ª pessoa do singular (ele mantém) e acento circunflexo na 3ª pessoa do plural (eles mantêm)."
    ),
    # q19 - B
    (
        "Na voz reflexiva recíproca, como se estrutura a ação expressa pelo verbo?",
        [
            "A ação é praticada por um sujeito oculto e sofrida pela coletividade.",
            "Dois ou mais indivíduos praticam e sofrem a ação verbal mutuamente.",
            "O sujeito paciente é colocado antes do verbo sem nenhuma preposição.",
            "A ação ocorre de forma involuntária em virtude de forças da natureza.",
            "O agente da ação é completamente omitido do universo do discurso."
        ],
        "B",
        "Na voz recíproca, os sujeitos atuam simultaneamente como agentes e pacientes uns em relação aos outros ('Eles se cumprimentaram' = um cumprimentou o outro)."
    ),
    # q20 - C
    (
        "Qual tempo verbal é utilizado tradicionalmente em textos históricos e narrativos para conferir vivacidade e proximidade a eventos do passado?",
        [
            "Pretérito mais-que-perfeito analítico.",
            "Futuro do pretérito simples.",
            "Presente histórico (ou narrativo).",
            "Pretérito imperfeito do subjuntivo.",
            "Particípio passado absoluto."
        ],
        "C",
        "O 'presente histórico' consiste no emprego do presente do indicativo para narrar fatos passados, conferindo dinamismo e proximidade psicológica ao leitor."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Considere a manchete jornalística: 'Aprovou-se ontem o novo marco regulatório das telecomunicações'. Por que o verbo está flexionado no singular?",
        [
            "Porque o verbo aprovar atua como verbo impessoal desprovido de sujeito.",
            "Porque o pronome 'se' atua como índice de indeterminação do sujeito.",
            "Porque se trata de um caso de concordância atrativa com o advérbio ontem.",
            "Porque a presença da preposição de bloqueia o plural do predicado.",
            "Porque 'o novo marco regulatório' é o sujeito paciente da voz passiva e está no singular."
        ],
        "E",
        "Em 'Aprovou-se o novo marco regulatório', temos voz passiva sintética: o termo 'o novo marco regulatório' é o sujeito paciente singular, com o qual o verbo concorda obrigatoriamente."
    ),
    # q22 - A
    (
        "Analise o enunciado: 'Se o governo mantivesse o diálogo aberto, os sindicatos não convocariam a greve'. Qual justificativa sustenta essa estrutura temporal?",
        [
            "A correlação expressa uma condição contrafactual no passado com repercussão hipotética no futuro do pretérito.",
            "O verbo da oração subordinada cometeu erro de modo ao dispensar o futuro do indicativo.",
            "A conjunção se exige compulsoriamente a presença de verbos no infinitivo flexionado.",
            "Trata-se de uma oração causal que exige a utilização do presente do subjuntivo.",
            "A sentença expressa certeza absoluta e deveria estar inteiramente no pretérito perfeito."
        ],
        "A",
        "A correlação entre o imperfeito do subjuntivo ('mantivesse') e o futuro do pretérito ('convocariam') expressa uma condição irreal/contrafactual no campo da hipótese."
    ),
    # q23 - B
    (
        "Em qual das seguintes frases o particípio duplo do verbo 'imprimir' foi empregado com estrita observância à norma culta?",
        [
            "O secretário tinha impresso todas as atas antes do início da reunião.",
            "O secretário havia imprimido todas as atas antes do início da reunião.",
            "O secretário foi imprimido pela diretoria executiva da empresa.",
            "As atas estavam imprimidas sobre a bancada principal do plenário.",
            "A instituição tinha imprimido os folhetos mas foram imprimidos com falhas."
        ],
        "B",
        "Com os auxiliares 'ter' e 'haver', emprega-se o particípio regular ('havia imprimido'); com 'ser' e 'estar', emprega-se o particípio irregular ('foram impressas')."
    ),
    # q24 - C
    (
        "Observe a oração: 'Quando eles vierem a São Paulo, visitarão o museu'. Qual é a forma verbal correspondente do verbo 'ver' na mesma oração temporal?",
        [
            "Quando eles verem as obras, visitarão o museu.",
            "Quando eles virão as obras, visitarão o museu.",
            "Quando eles virem as obras, visitarão o museu.",
            "Quando eles vessem as obras, visitarão o museu.",
            "Quando eles viriam as obras, visitarão o museu."
        ],
        "C",
        "O futuro do subjuntivo da 3ª pessoa do plural do verbo 'ver' é 'virem' (quando eles virem). A forma 'verem' é infinitivo flexionado e inadequada nessa estrutura temporal com 'quando'."
    ),
    # q25 - D
    (
        "Considere as frases: I. 'Alugam-se salas comerciais no prédio novo'; II. 'Precisa-se de funcionários dedicados'. Qual é a função da partícula 'se' em cada caso?",
        [
            "Em ambas as orações o 'se' atua como pronome reflexivo simples.",
            "Na primeira é índice de indeterminação e na segunda é partícula apassivadora.",
            "Em ambas as orações o 'se' atua como partícula de realce expletiva.",
            "Na primeira é partícula apassivadora (VTD + sujeito paciente) e na segunda é índice de indeterminação do sujeito (VTI + preposição).",
            "Na primeira é conjunção condicional e na segunda é pronome oblíquo direto."
        ],
        "D",
        "Em I, 'alugar' é VTD, 'salas comerciais' é sujeito paciente e 'se' é partícula apassivadora (salas são alugadas). Em II, 'precisar' rege preposição 'de' (VTI), tornando 'se' índice de indeterminação do sujeito."
    ),
    # q26 - A
    (
        "No fragmento 'Se você intervier na disputa, causará um constrangimento generalizado', a forma verbal 'intervier' é legítima por qual razão?",
        [
            "Porque o verbo 'intervir' é derivado de 'vir' e deve seguir fielmente o seu modelo de conjugação.",
            "Porque os verbos da terceira conjugação nunca admitem formas irregulares no subjuntivo.",
            "Porque a conjunção subordinativa 'se' exige que todos os verbos terminem com o sufixo -ier.",
            "Porque se trata de um neologismo jurídico aceito apenas em processos judiciais de conciliação.",
            "Porque o verbo intervir perdeu suas desinências originais por assimilação fonética."
        ],
        "A",
        "Verbos derivados de 'vir' (intervir, convir, advir) conjugam-se exatamente como o primitivo: se ele vier -> se ele intervier (e não 'se ele intervir')."
    ),
    # q27 - B
    (
        "Em 'Espera-se que todos cumpram suas obrigações cívicas', como se analisa a oração 'que todos cumpram suas obrigações cívicas'?",
        [
            "Objeto direto da forma verbal transitiva direta espera-se.",
            "Oração subordinada substantiva subjetiva atuando como sujeito paciente da voz passiva pronominal.",
            "Complemento nominal do pronome apassivador se.",
            "Oração coordenada sindética explicativa desprovida de sujeito.",
            "Adjunto adverbial de finalidade com verbo no modo subjuntivo."
        ],
        "B",
        "Na estrutura 'Espera-se [isto]', o verbo esperar é VTD e a oração iniciada por 'que' cumpre o papel de sujeito oracional ('isto é esperado'), classificando-se como subordinada substantiva subjetiva."
    ),
    # q28 - C
    (
        "Considere a substituição do imperativo na frase 'Vem cá e traze teus documentos' para a forma de tratamento 'você'. Qual redação resultará?",
        [
            "Venha cá e traze seus documentos.",
            "Vem cá e traga seus documentos.",
            "Venha cá e traga seus documentos.",
            "Vais cá e tragas teus documentos.",
            "Venhas cá e trazei vossos documentos."
        ],
        "C",
        "Para a pessoa 'você', o imperativo deriva integralmente do presente do subjuntivo ('que você venha', 'que você traga') com pronome possessivo de terceira pessoa ('seus'): 'Venha cá e traga seus documentos'."
    ),
    # q29 - D
    (
        "Em um relatório policial, registra-se: 'Disparou-se contra a multidão durante o tumulto na avenida'. O que essa escolha linguística produz no plano discursivo?",
        [
            "Identifica com exatidão o autor dos disparos perante a autoridade judicial.",
            "Converte a ação em um fato poético desprovido de consequências penais.",
            "Confirma que o sujeito da ação verbal concordou no plural com o substantivo multidão.",
            "Opera o apagamento e a indeterminação do agente que realizou os disparos contra os cidadãos.",
            "Transforma o verbo intransitivo em verbo de ligação atributivo de modo."
        ],
        "D",
        "O emprego do verbo com índice de indeterminação do sujeito ('Disparou-se contra...') oculta deliberadamente quem efetuou os disparos, apagando o agente da ação no discurso institucional."
    ),
    # q30 - E
    (
        "Considere a conjugação do verbo 'requerer' na primeira pessoa do singular do presente do indicativo. Qual é a forma correta segundo o padrão culto?",
        [
            "Eu requero.",
            "Eu requero-me.",
            "Eu requeiro.",
            "Eu requisto.",
            "Eu requeiro."
        ],
        "E",
        "O verbo 'requerer' não segue a conjugação de 'querer' (eu quero); no presente do indicativo, a 1ª pessoa do singular é 'eu requeiro' (seguindo regular nas demais: tu requeres, ele requer)."
    ),
    # q31 - B
    (
        "Na passagem 'Se nós nos dispusermos a colaborar, o projeto avançará', a forma verbal 'dispusermos' fundamenta-se em qual regra?",
        [
            "Conjugação regular dos verbos terminados no sufixo derivacional -or.",
            "Conjugação fiel ao modelo do verbo primitivo 'pôr' no futuro do subjuntivo ('pusermos').",
            "Adaptação estilística livre permitida pela redação jornalística contemporânea.",
            "Concordância atrativa com o pronome reflexivo de primeira pessoa nós.",
            "Substituição analítica do pretérito imperfeito do modo subjuntivo simples."
        ],
        "B",
        "O verbo 'dispor' é derivado de 'pôr'. No futuro do subjuntivo, 'pôr' faz 'pusermos'; logo, o derivado faz legitimamente 'dispusermos' (e nunca 'dispormos')."
    ),
    # q32 - C
    (
        "Observe o período: 'O professor pediu que nós fizéssemos silêncio e nós o atendemos'. Qual distinção de aspecto verbal diferencia 'fizéssemos' de 'atendemos'?",
        [
            "Ambos expressam aspecto pontual concluído no passado remoto.",
            "'Fizéssemos' é ação instantânea e 'atendemos' é hábito repetitivo no presente.",
            "'Fizéssemos' expressa processo contínuo/hipotético no subjuntivo; 'atendemos' expressa ação pontual e perfectiva no indicativo.",
            "'Fizéssemos' denota certeza absoluta e 'atendemos' expressa incerteza futura.",
            "Nenhum dos verbos possui marcação aspectual na língua portuguesa."
        ],
        "C",
        "'Fizéssemos' situa a ação no plano durativo da expectativa/desejo hipotético; 'atendemos' situa o fato no aspecto perfectivo (ação concluída e consumada no passado)."
    ),
    # q33 - D
    (
        "Assinale a alternativa em que a transposição da voz ativa para a passiva analítica foi realizada com perfeita equivalência sintática:",
        [
            "Os alunos lerão o livro. -> O livro fora lido pelos alunos.",
            "Os alunos leram o livro. -> O livro é lido pelos alunos.",
            "Os alunos liam o livro. -> O livro foi lido pelos alunos.",
            "Os alunos lerão o livro. -> O livro será lido pelos alunos.",
            "Os alunos teriam lido o livro. -> O livro seria lido pelos alunos."
        ],
        "D",
        "Na voz ativa, 'lerão' está no futuro do presente do indicativo. Na passiva analítica, o auxiliar 'ser' deve manter o mesmo tempo ('será lido pelos alunos')."
    ),
    # q34 - E
    (
        "Em 'Caso eles refaçam os cálculos, encontrarão a divergência contábil', qual é a justificativa para a forma 'refaçam'?",
        [
            "O verbo refazer é anômalo e adota formas emprestadas do verbo falar.",
            "Trata-se de uma forma defectiva que só existe acompanhada da conjunção caso.",
            "O verbo foi flexionado no modo imperativo afirmativo da terceira pessoa.",
            "Houve erro de concordância, devendo a frase ser corrigida para 'refizerem'.",
            "O verbo conjuga-se pelo primitivo 'fazer': presente do subjuntivo 'façam' -> 'refaçam'."
        ],
        "E",
        "O verbo 'refazer' segue o primitivo 'fazer'. No presente do subjuntivo (que eles façam), obtém-se com absoluta regularidade mórfica a forma 'que eles refaçam'."
    ),
    # q35 - A
    (
        "No artigo de opinião lê-se: 'Destruíram-se as pontes de negociação entre os poderes'. Qual é a função sintática do sintagma 'as pontes de negociação'?",
        [
            "Sujeito paciente da oração em voz passiva sintética.",
            "Objeto direto preposicionado da forma verbal transitiva direta.",
            "Agente da passiva que executou a destruição das estruturas.",
            "Complemento nominal do substantivo deverbal destruição.",
            "Adjunto adverbial de causa associado à crise institucional."
        ],
        "A",
        "A oração equivale a 'As pontes de negociação foram destruídas'. O sintagma atua como sujeito paciente com o qual o verbo 'destruíram-se' concorda no plural."
    ),
    # q36 - C
    (
        "Considere o verbo 'precaver'. Por qual razão a construção 'eu me precavenho contra imprevistos' é recusada pela norma culta?",
        [
            "Porque o verbo precaver é unipessoal e só pode ser conjugado com sujeitos inanimados.",
            "Porque a norma exige o verbo no infinitivo flexionado acompanhado de preposição.",
            "Porque 'precaver' é defectivo e não possui a primeira pessoa do singular do presente do indicativo.",
            "Porque o verbo deve ser conjugado pelo modelo do verbo ver, gerando 'eu me prevejo'.",
            "Porque o pronome reflexivo me não pode acompanhar verbos da segunda conjugação."
        ],
        "C",
        "'Precaver' é verbo defectivo. No presente do indicativo, só se conjuga em 'nós nos precavemos' e 'vós vos precaveis' (não existem as formas eu precavenho, tu precavéns, ele precavém, eles precavêm)."
    ),
    # q37 - D
    (
        "Na frase 'A diretoria interveio imediatamente para solucionar a paralisação', qual é a base morfológica da forma verbal 'interveio'?",
        [
            "Formou-se pela junção do prefixo inter- ao verbo intervir no pretérito imperfeito.",
            "Trata-se de uma conjugação analógica baseada no verbo intermediar do indicativo.",
            "Constitui um arcaísmo colonial que deveria ser substituído por interviu.",
            "Segue a conjugação do verbo primitivo 'vir' no pretérito perfeito: 'ele veio' -> 'ele interveio'.",
            "Resulta de uma síncope fonética que eliminou a vogal temática da terceira conjugação."
        ],
        "D",
        "'Intervir' conjuga-se exatamente como 'vir'. No pretérito perfeito do indicativo, ele veio -> ele interveio (a forma 'interviu' é erro popular inexistente na norma culta)."
    ),
    # q38 - E
    (
        "Em qual das opções a oração expressa o emprego do pretérito imperfeito do indicativo com valor de ação habitual ou costumeira no passado?",
        [
            "Ele fechou a porta e saiu apressado da reunião.",
            "Os pesquisadores publicarão o estudo amanhã cedo no periódico.",
            "Nós tínhamos terminado o almoço quando o telefone tocou.",
            "Talvez eles venham nos visitar durante o feriado prolongado.",
            "Na infância, nós brincávamos na rua até o anoitecer todos os dias."
        ],
        "E",
        "O pretérito imperfeito do indicativo ('brincávamos') é o tempo consagrado para descrever ações contínuas, rotineiras ou habituais que se repetiam no passado."
    ),
    # q39 - A
    (
        "Considere o texto: 'O documento fora assinado pelo embaixador antes da conferência'. Como se reescreve essa frase com verbo composto preservando rigorosamente o sentido e o tempo?",
        [
            "O documento havia sido assinado pelo embaixador antes da conferência.",
            "O documento foi sendo assinado pelo embaixador durante a conferência.",
            "O documento seria assinado pelo embaixador antes da conferência.",
            "O documento tinha assinado pelo embaixador antes da conferência.",
            "O documento estará assinado pelo embaixador antes da conferência."
        ],
        "A",
        "'Fora assinado' é o pretérito mais-que-perfeito da voz passiva simples. Sua forma composta equivalente é 'havia sido assinado' (ou 'tinha sido assinado')."
    ),
    # q40 - B
    (
        "No enunciado 'Pediu que nós trouxéssemos os relatórios', qual elemento mórfico presente em 'trouxéssemos' indica o pretérito imperfeito do subjuntivo?",
        [
            "O radical irregular troux-.",
            "A desinência modo-temporal -sse-.",
            "A vogal temática -e- da segunda conjugação.",
            "A desinência número-pessoal -mos.",
            "O prefixo latino tra- anexado ao verbo."
        ],
        "B",
        "O morfema '-sse-' é a desinência modo-temporal universal que caracteriza o pretérito imperfeito do modo subjuntivo na língua portuguesa."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Em um tratado de direito constitucional, lê-se: 'Se o presidente vetar o projeto de lei, o parlamento poderá rejeitar o veto'. Analise a correlação temporal e modal estabelecida entre as duas orações:",
        [
            "Trata-se de uma correlação incorreta que deveria harmonizar imperfeito do subjuntivo com futuro do pretérito.",
            "A oração subordinada expressa um fato consumado no pretérito perfeito do indicativo.",
            "A correlação mistura indevidamente o modo imperativo com o modo infinitivo flexionado.",
            "Harmoniza o futuro do subjuntivo ('vetar') na oração condicional com o futuro do presente ('poderá') na oração principal, expressando hipótese provável e factível no futuro.",
            "Ambas as orações situam-se no pretérito mais-que-perfeito para marcar a solenidade do ato."
        ],
        "D",
        "- **Etapa 1:** A oração subordinada 'Se o presidente vetar' expressa uma condição contingente no futuro por meio do futuro do subjuntivo ('vetar').\n- **Etapa 2:** A oração principal 'o parlamento poderá rejeitar' responde com o verbo no futuro do presente do indicativo ('poderá'), configurando a correlação modelar e canônica da norma culta para eventos futuros prováveis."
    ),
    # q42 - E
    (
        "Considere o texto literário: 'Se ele previsse o desenlace trágico, teria intervindo para conter a violência'. Sob a ótica da norma culta contemporânea, como se avalia a correção gramatical dos verbos em destaque?",
        [
            "Ambas as formas estão perfeitamente corretas segundo os gramáticos modernos.",
            "A forma 'previsse' é incorreta e deveria ser substituída por 'previstasse'.",
            "O verbo 'intervir' deveria estar conjugado na forma reflexiva 'teria se intervisto'.",
            "A oração principal deveria conter o verbo no futuro do presente 'terá intervindo'.",
            "A oração contém erro no particípio de 'intervir': como verbo intransitivo derivado de 'vir', seu particípio é 'intervindo' (correto), mas o verbo derivado 'prever' faz 'previsse' (correto) e a correlação clássica prescreve 'teria intervindo' ou 'interviria'."
        ],
        "E",
        "- **Etapa 1:** 'Prever' conjuga-se pelo primitivo 'ver' (se ele visse -> se ele previsse), estando impecável a forma no pretérito imperfeito do subjuntivo.\n- **Etapa 2:** O particípio do verbo 'vir' é 'vindo'; logo, o derivado 'intervir' faz com absoluta regularidade 'intervindo' ('teria intervindo'). A correlação entre o pretérito imperfeito do subjuntivo e o tempo composto no futuro do pretérito é plenamente legítima."
    ),
    # q43 - A
    (
        "Em um discurso parlamentar, afirma-se: 'Exige-se que se mantenham abertos os canais de negociação'. Como a morfossintaxe analisa a dupla ocorrência da palavra 'se' no período?",
        [
            "No primeiro caso, 'Exige-se' é apassivador que introduz oração substantiva subjetiva; no segundo, 'se mantenham' é apassivador concordando com o sujeito plural 'os canais de negociação'.",
            "Em ambas as orações o vocábulo é índice de indeterminação do sujeito de verbos transitivos indiretos.",
            "No primeiro período é conjunção condicional e no segundo é pronome reflexivo recíproco.",
            "Trata-se de uma repetição viciosa que invalida a estrutura sintática da sentença legislativa.",
            "A primeira ocorrência é pronome pessoal reto e a segunda é partícula de realce expletiva."
        ],
        "A",
        "- **Etapa 1:** Na oração principal 'Exige-se [isto]', o verbo exigir é VTD e o 'se' atua como partícula apassivadora da oração subjetiva ('isto é exigido').\n- **Etapa 2:** Na oração subordinada 'que se mantenham abertos os canais', o verbo manter é VTD acompanhado de predicativo; o 'se' atua novamente como partícula apassivadora, exigindo a flexão plural para concordar com o sujeito paciente 'os canais de negociação' (que os canais sejam mantidos abertos)."
    ),
    # q44 - B
    (
        "Considere o soneto de Camões: 'Amor é fogo que arde sem se ver; / É ferida que dói, e não se sente'. Qual é a função sintática e discursiva da partícula 'se' nos versos?",
        [
            "Atua como pronome recíproco entre o poeta e a musa inspiradora.",
            "Funciona como partícula apassivadora que indetermina poeticamente o sujeito e universaliza a dor do amor para toda a humanidade.",
            "Opera como conjunção integrante que introduz orações subordinadas substantivas completivas.",
            "Classifica-se como pronome reflexivo direto com valor de ênfase teatral.",
            "Desempenha o papel de adjunto adnominal do substantivo abstrato ferida."
        ],
        "B",
        "- **Etapa 1:** Nos versos 'sem se ver' (sem que seja visto) e 'não se sente' (não é sentida), a partícula 'se' associa-se a verbos transitivos diretos na voz passiva sintética.\n- **Etapa 2:** No plano estilístico e filosófico, o apagamento do agente singulariza a definição camoniana: o amor não é apenas a dor do eu lírico, mas uma experiência cósmica, paradoxal e universal que se faz sentir por todos sem ser vista."
    ),
    # q45 - C
    (
        "Na transcrição de um depoimento, lê-se: 'O réu requereu a anulação da prova, mas o magistrado não o atendeu'. Se a oração for transposta para a primeira pessoa do singular no presente do indicativo, qual será a redação culta?",
        [
            "Eu requero a anulação da prova, mas o magistrado não me atende.",
            "Eu requisto a anulação da prova, mas o magistrado não me atende.",
            "Eu requeiro a anulação da prova, mas o magistrado não me atende.",
            "Eu requero-me da anulação da prova, mas o magistrado não me atende.",
            "Eu requeira a anulação da prova, mas o magistrado não me atende."
        ],
        "C",
        "- **Etapa 1:** O verbo 'requerer' afasta-se do modelo de 'querer' (eu quero) na 1ª pessoa do singular do presente do indicativo, conjugando-se obrigatoriamente como 'eu requeiro'.\n- **Etapa 2:** As demais pessoas seguem o padrão regular da 2ª conjugação: tu requeres, ele requer, nós requeremos, vós requereis, eles requerem. A alternativa C aplica com rigor essa forma vernácula."
    ),
    # q46 - E
    (
        "Observe a formulação: 'Quando nós obtivermos os dados e eles recompuserem o acervo, divulgaremos a pesquisa'. Qual justificativa sustenta as formas verbais 'obtivermos' e 'recompuserem'?",
        [
            "Ambas são formas do presente do subjuntivo que expressam fatos que ocorrem no instante da fala.",
            "Trata-se de formas arcaicas consagradas pelos documentos cartoriais do império colonial.",
            "Os verbos sofreram apócope da consoante temático-flexional por exigência eufônica.",
            "Houve erro na conjugação de ambos, devendo ser grafados como 'obtermos' e 'recomporem'.",
            "Ambos são derivados ('obter' de 'ter'; 'recompor' de 'pôr') e flexionam-se no futuro do subjuntivo exatamente como seus primitivos: 'tivermos' -> 'obtivermos'; 'puserem' -> 'recompuserem'."
        ],
        "E",
        "- **Etapa 1:** 'Obter' deriva de 'ter'. No futuro do subjuntivo de 'ter' temos 'quando nós tivermos'; logo, o derivado faz com precisão 'quando nós obtivermos' (e não 'obtermos').\n- **Etapa 2:** 'Recompor' deriva de 'pôr'. No futuro do subjuntivo de 'pôr' temos 'quando eles puserem'; logo, o derivado faz 'quando eles recompuserem' (e não 'recomporem')."
    ),
    # q47 - A
    (
        "Em uma ata de condomínio, o secretário registrou: 'Constatou-se que haviam muitos vazamentos na garagem e que haviam sido tomadas poucas providências'. Sob o prisma da norma culta, quais correções devem ser implementadas?",
        [
            "O primeiro verbo deve ficar no singular ('havia muitos vazamentos'), pois é impessoal; o segundo deve permanecer no plural ('haviam sido tomadas'), pois integra locução de voz passiva com sujeito paciente.",
            "Ambos os verbos deveriam estar no plural, pois concordam com os núcleos vazamentos e providências.",
            "Ambos os verbos deveriam estar no singular por serem derivados do mesmo étimo latino.",
            "O primeiro verbo deveria ser substituído por faziam e o segundo por tinham sido tomado.",
            "A partícula que deveria ser eliminada para forçar a concordância ideológica por silepse."
        ],
        "A",
        "- **Etapa 1:** Na primeira ocorrência, o verbo 'haver' atua no sentido de existir: é impessoal e não tem sujeito, permanecendo compulsoriamente no singular ('havia muitos vazamentos').\n- **Etapa 2:** Na segunda ocorrência, 'haver' atua como mero verbo auxiliar de uma locução passiva ('haviam sido tomadas poucas providências'); nessa estrutura, o verbo concorda obrigatoriamente com o sujeito paciente no plural ('poucas providências haviam sido tomadas')."
    ),
    # q48 - B
    (
        "Considere o fragmento: 'Se ele vir até a nossa cidade, verá as transformações urbanas'. Como a análise mórfica avalia o emprego da forma verbal 'vir'?",
        [
            "Está incorreta, pois deveria ter sido empregada a forma 'vier' derivada do verbo ver.",
            "Está incorreta, pois o verbo de deslocamento é 'vir', cujo futuro do subjuntivo na terceira pessoa do singular é 'vier' ('Se ele vier até nossa cidade').",
            "Está perfeitamente correta, pois 'vir' é a terceira pessoa do singular do futuro do verbo vir.",
            "Trata-se de uma forma defectiva que não pode ser antecedida pela conjunção se.",
            "Deveria ter sido empregada a forma no pretérito imperfeito 'visse' para marcar a certeza."
        ],
        "B",
        "- **Etapa 1:** O verbo da oração é 'vir' no sentido de locomover-se/deslocar-se (e não 'ver' no sentido de enxergar).\n- **Etapa 2:** O futuro do subjuntivo do verbo 'vir' conjuga-se como: se eu vier, se tu vieres, se ele vier, se nós viermos. A forma 'vir' pertence ao futuro do subjuntivo do verbo 'ver' (se ele vir o filme). Logo, a redação culta exige 'Se ele vier até a nossa cidade'."
    ),
    # q49 - C
    (
        "Na oração 'Eles teriam feito o acordo se as partes cedessem nas exigências', qual nuance semântico-temporal a forma composta 'teriam feito' expressa?",
        [
            "Uma ação totalmente concluída antes de outro fato passado no modo indicativo.",
            "Uma certeza indiscutível que se realizará assim que as exigências forem atendidas.",
            "Um fato passado que não se concretizou (contrafactual), condicionado a uma hipótese que também não ocorreu.",
            "Uma ordem direta disfarçada de pedido com força de imperativo negativo.",
            "Um hábito costumeiro da infância dos negociadores sindicais envolvidos."
        ],
        "C",
        "- **Etapa 1:** A locução 'teriam feito' está no futuro do pretérito composto do indicativo, articulada com o pretérito imperfeito do subjuntivo ('cedessem').\n- **Etapa 2:** Essa correlação expressa valor contrafactual pleno no passado: o acordo não foi feito porque a condição prévia (a cessão nas exigências) não se verificou na realidade factual."
    ),
    # q50 - D
    (
        "Considere a voz passiva na frase: 'A nova usina solar foi inaugurada pelos engenheiros'. Se essa sentença for transposta para a voz passiva sintética preservando a mesma informação lexical nuclear, qual redação resultará?",
        [
            "Inauguraram-se os engenheiros na nova usina solar.",
            "Os engenheiros inauguraram a nova usina solar no município.",
            "Inaugurou-se a nova usina solar pelos engenheiros responsáveis.",
            "Inaugurou-se a nova usina solar (com omissão típica do agente da passiva).",
            "Foi-se inaugurada a nova usina solar pelos técnicos ambientais."
        ],
        "D",
        "- **Etapa 1:** A voz passiva sintética constrói-se com: verbo transitivo direto ('inaugurou') + partícula apassivadora ('se') + sujeito paciente ('a nova usina solar').\n- **Etapa 2:** Na tradição da língua portuguesa, a voz passiva sintética rejeita ou evita a inclusão do agente da passiva expresso (*inaugurou-se pelos engenheiros é forma desaconselhada pela norma culta); logo, a conversão padrão opera o apagamento do agente ('Inaugurou-se a nova usina solar')."
    ),
    # q51 - A
    (
        "Em um romance histórico, lê-se: 'O general ordenou que as tropas se mantivessem alertas durante toda a madrugada'. Qual justificativa gramatical valida a flexão da forma 'mantivessem'?",
        [
            "O verbo 'manter' é derivado de 'ter' e deve flexionar no pretérito imperfeito do subjuntivo com a mesma base mórfica ('tivessem' -> 'mantivessem').",
            "Trata-se de uma formação irregular que copia as terminações dos verbos da primeira conjugação.",
            "O verbo conjuga-se como defectivo, adotando a terminação do futuro do pretérito.",
            "A oração principal exige que o verbo da subordinada fique compulsoriamente no infinitivo pessoal.",
            "Houve erro de concordância, devendo o verbo flexionar no singular por atração do substantivo tropa."
        ],
        "A",
        "- **Etapa 1:** 'Manter' segue integralmente o verbo 'ter'. No pretérito imperfeito do subjuntivo de 'ter' temos 'se eles tivessem'.\n- **Etapa 2:** O derivado com prefixo segue com exatidão matemática essa raiz: 'se eles mantivessem' (concordando no plural com o sujeito 'as tropas'). Forma plenamente culta e canônica."
    ),
    # q52 - B
    (
        "Considere o emprego do verbo 'vir' e 'ver' na frase: 'Quando você ______ seu irmão, diga-lhe que nós já ______ de viagem'. Quais formas preenchem respectivamente as lacunas com absoluta correção?",
        [
            "ver / viemos",
            "vir / viemos",
            "ver / chegamos",
            "vires / viemos",
            "vir / viéramos"
        ],
        "B",
        "- **Etapa 1:** O primeiro espaço exige o futuro do subjuntivo do verbo 'ver' na pessoa 'você' (quando você vir seu irmão).\n- **Etapa 2:** O segundo espaço expressa fato consumado no pretérito perfeito do indicativo do verbo 'vir' na pessoa 'nós' (nós já viemos de viagem). A combinação correta é 'vir / viemos'."
    ),
    # q53 - C
    (
        "No fragmento 'A bancada governista haverá de superar as resistências da oposição', qual nuance modal a locução 'haver de + infinitivo' confere ao enunciado?",
        [
            "Expressa uma hipótese remota desprovida de qualquer possibilidade de realização.",
            "Denota uma dúvida epistêmica que enfraquece a liderança partidária.",
            "Confere uma nuance de forte convicção, determinação, dever moral ou inevitabilidade no futuro.",
            "Expressa uma ação habitual que ocorria frequentemente no passado histórico.",
            "Converte a oração em uma prece religiosa de apelo sobrenatural."
        ],
        "C",
        "- **Etapa 1:** A locução perifrástica 'haver de + infinitivo' atua como modalizador deôntico e assertivo no português clássico e contemporâneo.\n- **Etapa 2:** Essa construção expressa convicção inabalável, certeza moral ou compromisso enfático de que a ação se concretizará no futuro ('haverá de superar' = certamente superará / tem a determinação de superar)."
    ),
    # q54 - D
    (
        "Considere a flexão do verbo 'prover' (abastecer) no pretérito perfeito do indicativo: 'O poder público ______ a cidade com mantimentos'. Qual forma completa a frase segundo o padrão culto?",
        [
            "Proviu.",
            "Provera.",
            "Proviesse.",
            "Proveu.",
            "Proverá."
        ],
        "D",
        "- **Etapa 1:** O verbo 'prover' (abastecer, suprir) afasta-se da conjugação do verbo 'ver' no pretérito perfeito e em seus tempos derivados.\n- **Etapa 2:** Enquanto 'prever' faz 'previu' (seguindo 'viu'), o verbo 'prover' conjuga-se regularmente como verbo da 2ª conjugação no pretérito perfeito: eu provi, tu proveste, ele proveu, nós provemos, eles proveram. Logo, o correto é 'proveu'."
    ),
    # q55 - E
    (
        "Em qual das opções a correlação verbal foi rompida, gerando uma inadequação sintática segundo a norma-padrão?",
        [
            "Se você vier amanhã, entregarei o pacote pessoalmente.",
            "Se nós pudéssemos ajudar, faríamos isso com alegria.",
            "Espero que ele compreenda as razões de nossa decisão.",
            "Caso eles insistam na proposta, recusaremos a oferta.",
            "Se eles mantivessem o rigor nas investigações, o inquérito alcançará os culpados."
        ],
        "E",
        "- **Etapa 1:** Na alternativa E, o verbo da oração subordinada condicional está no pretérito imperfeito do subjuntivo ('mantivessem').\n- **Etapa 2:** A norma exige que a oração principal correlacione com o futuro do pretérito ('o inquérito alcançaria os culpados') e não com o futuro do presente ('alcançará'). Esse desencontro quebra a harmonia temporal da frase."
    ),
    # q56 - B
    (
        "Considere a transformação da voz passiva: 'O edifício foi demolido pela construtora'. Se a oração for reescrita em ordem inversa na voz ativa, qual tempo verbal o verbo demolir assumirá?",
        [
            "Pretérito mais-que-perfeito do indicativo simples (demolira).",
            "Pretérito perfeito do indicativo simples (demoliu).",
            "Pretérito imperfeito do indicativo simples (demolia).",
            "Futuro do pretérito do indicativo simples (demoliria).",
            "Presente do modo subjuntivo composto (tenha demolido)."
        ],
        "B",
        "- **Etapa 1:** Na voz passiva 'foi demolido', o auxiliar 'foi' encontra-se no pretérito perfeito do indicativo.\n- **Etapa 2:** Ao transpor para a voz ativa, o sujeito agente 'A construtora' assume o verbo principal no mesmo tempo: 'A construtora demoliu o edifício'. O tempo é o pretérito perfeito do indicativo."
    ),
    # q57 - C
    (
        "Em um conto regionalista, o narrador relata: 'Quando o sol descambava na serra, os vaqueiros recolhiam o gado no curral'. Qual efeito de sentido decorre do emprego do pretérito imperfeito em ambas as orações?",
        [
            "Expressa a surpresa inesperada de um evento catastrófico que interrompeu a rotina sertaneja.",
            "Transforma a narrativa em uma reportagem jornalística de fact-checking factual imediato.",
            "Cria um efeito de duração temporal, continuidade e simultaneidade de hábitos cotidianos no passado.",
            "Indica que as ações foram interrompidas antes mesmo de terem sido iniciadas pelos vaqueiros.",
            "Denota a incerteza dos trabalhadores rurais quanto à existência real do rebanho bovino."
        ],
        "C",
        "- **Etapa 1:** Os verbos 'descambava' e 'recolhiam' estão flexionados no pretérito imperfeito do indicativo.\n- **Etapa 2:** Esse tempo verbal delineia um cenário de fundo durativo e contínuo, no qual duas ações habituais e rotineiras se desenrolam de forma simultânea no tempo passado, construindo a atmosfera pictórica do conto."
    ),
    # q58 - D
    (
        "Considere a forma verbal 'pusemos' em confronto com 'puséssemos'. Qual análise descreve com exatidão a distinção mórfica entre essas duas estruturas?",
        [
            "Em 'pusemos' o sufixo -mos é de gênero; em 'puséssemos' é de número distributivo.",
            "Ambas pertencem ao modo subjuntivo e possuem a mesma desinência modo-temporal.",
            "'Pusemos' é pretérito imperfeito do indicativo e 'puséssemos' é futuro do presente composto.",
            "'Pusemos' está no pretérito perfeito do indicativo com DMT nula; 'puséssemos' está no pretérito imperfeito do subjuntivo com DMT '-sse-'.",
            "Nenhuma das duas formas é aceita pela gramática do português contemporâneo."
        ],
        "D",
        "- **Etapa 1:** 'Pusemos' (nós pusemos) é pretérito perfeito do indicativo: radical 'pus-' + vogal temática 'e' + DNP '-mos' (com morfema zero de DMT).\n- **Etapa 2:** 'Puséssemos' (se nós puséssemos) é pretérito imperfeito do subjuntivo: radical 'pus-' + vogal temática 'e' + DMT '-sse-' + DNP '-mos'. A presença do morfema '-sse-' marca categoricamente o modo subjuntivo."
    ),
    # q59 - E
    (
        "Na oração 'Esperávamos que o comitê elegesse o novo coordenador', por que a forma 'elegesse' é requerida e não 'elegia'?",
        [
            "Porque o verbo da oração principal está no futuro do indicativo composto.",
            "Porque o verbo eleger rejeita conjugações no modo indicativo por ser abundante.",
            "Porque a oração subordinada expressa certeza consumada e comprovada por ata.",
            "Porque se trata de uma locução verbal modalizadora desprovida de sujeito paciente.",
            "Porque o verbo da oração principal ('Esperávamos') exprime desejo ou expectativa subjetiva, exigindo o pretérito imperfeito do subjuntivo na subordinada."
        ],
        "E",
        "- **Etapa 1:** O verbo 'esperar' no pretérito imperfeito ('Esperávamos') projeta uma atitude enunciativa de desejo, anseio ou expectativa incerta.\n- **Etapa 2:** Verbos de vontade, dúvida ou expectativa no passado regem obrigatoriamente a oração subordinada com verbo no pretérito imperfeito do subjuntivo ('que o comitê elegesse')."
    ),
    # q60 - A
    (
        "Considere a regra dos verbos defectivos quanto ao presente do subjuntivo: 'O verbo abolir não possui a primeira pessoa do singular do presente do indicativo'. Qual é a consequência direta desse fato para o presente do subjuntivo desse verbo?",
        [
            "O presente do subjuntivo do verbo abolir é inexistente em todas as pessoas gramaticais, pois esse modo deriva integralmente da 1ª pessoa do singular do presente do indicativo.",
            "O verbo conjuga-se livremente no subjuntivo tomando emprestado o radical do verbo falar.",
            "Apenas a primeira pessoa do singular do presente do subjuntivo deixa de existir na língua.",
            "O verbo perde a capacidade de ser flexionado no pretérito perfeito e no infinitivo.",
            "A consequência é que o verbo deve ser substituído obrigatoriamente pelo verbo anular em todos os tempos."
        ],
        "A",
        "- **Etapa 1:** Pela regra de formação morfológica, o presente do subjuntivo deriva organicamente da 1ª pessoa do singular do presente do indicativo (ex: canto -> cante; vendo -> venda).\n- **Etapa 2:** Como o verbo defectivo 'abolir' não possui a 1ª pessoa do singular do presente do indicativo (*eu abolo não existe), ele carece de base formativa, sendo INEXISTENTE todo o seu presente do subjuntivo (bem como o imperativo negativo e as formas derivadas do subjuntivo)."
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
print(f"Distribuição de Gabarito Cap 08: {contagem}")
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
linhas.append('objeto_de_conhecimento: "Morfossintaxe Verbal: Estrutura, Temporalidade, Modos, Correlação e Vozes Verbais"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Morfossintaxe Verbal: Estrutura, Temporalidade, Modos, Correlação e Vozes Verbais")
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
linhas.append("- CASTILHO, Ataliba Teixeira de. *Nova Gramática do Português Brasileiro*. 1. ed. São Paulo: Contexto, 2010.")
linhas.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2016.")
linhas.append("- PERINI, Mário Alberto. *Gramática do Português Brasileiro*. 1. ed. São Paulo: Parábola Editorial, 2010.")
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
    print(f"\n🏆 SUCESSO: Capítulo 08 100% Validado e Salvo em {caminho_final}")
else:
    print(f"\n❌ ERRO: Falha na validação do Capítulo 08 (Exit Code {res.returncode})")
    sys.exit(1)

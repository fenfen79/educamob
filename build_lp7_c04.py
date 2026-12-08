# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 04
Objeto: Termos Acessórios da Oração II: O Adjunto Adverbial – Circunstâncias, Deslocamentos e Pontuação Sintática
Habilidade BNCC: EF07LP09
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

# Check balance
counts = {k: gabaritos.count(k) for k in 'ABCDE'}
assert counts == {'A': 12, 'B': 12, 'C': 12, 'D': 12, 'E': 12}, f"Desbalanceado: {counts}"

raw_questions = [
    # -------------------------------------------------------------
    # BÁSICO (Q01 - Q20)
    # -------------------------------------------------------------
    # Q01 (A)
    (
        "Como se conceitua o Adjunto Adverbial dentro da análise sintática da oração?",
        [
            "Termo acessório que indica a circunstância em que ocorre um fato expresso pelo verbo.",
            "Termo essencial que concorda obrigatoriamente em gênero e número com o sujeito.",
            "Conectivo oracional encarregado de introduzir orações subordinadas substantivas.",
            "Palavra que substitui integralmente o núcleo do sujeito em frases interrogativas.",
            "Termo integrante que completa obrigatoriamente o sentido de um adjetivo abstrato."
        ],
        "O Adjunto Adverbial é um termo acessório cuja função sintática é indicar uma circunstância (tempo, modo, lugar, etc.)."
    ),
    # Q02 (B)
    (
        "Além do verbo, quais outras duas classes de palavras podem receber a modificação de um advérbio?",
        [
            "Substantivos concretos e pronomes indefinidos.",
            "Adjetivos e outros advérbios.",
            "Preposições essenciais e conjunções coordenativas.",
            "Artigos definidos e numerais ordinais.",
            "Interjeições emotivas e substantivos próprios."
        ],
        "Morfologicamente, o advérbio pode intensificar ou modificar um verbo, um adjetivo ou outro advérbio."
    ),
    # Q03 (C)
    (
        "Na oração 'A família viajou ontem bem cedinho', que circunstância temporal a palavra 'ontem' expressa?",
        [
            "Circunstância de modo suave.",
            "Circunstância de finalidade pretendida.",
            "Circunstância de tempo em que a ação ocorreu.",
            "Circunstância de instrumento de locomoção.",
            "Circunstância de dúvida sobre o trajeto."
        ],
        "O advérbio 'ontem' situa cronologicamente o momento em que o fato verbal ocorreu, expressando tempo."
    ),
    # Q04 (D)
    (
        "No trecho 'Os alunos esperavam no pátio da escola', qual é a circunstância expressa pelo termo destacado?",
        [
            "Circunstância de causa motora.",
            "Circunstância de intensidade crescente.",
            "Circunstância de companhia amigável.",
            "Circunstância de lugar físico onde a ação se desenvolve.",
            "Circunstância de afirmação categórica."
        ],
        "'No pátio da escola' é uma locução adverbial que indica a localização espacial, ou seja, circunstância de lugar."
    ),
    # Q05 (E)
    (
        "Em 'A jovem pesquisadora lia os relatórios silenciosamente', qual circunstância é indicada pelo termo em destaque?",
        [
            "Tempo decorrido.",
            "Lugar reservado.",
            "Instrumento óptico.",
            "Negação categórica.",
            "Modo como a ação de ler era executada."
        ],
        "Terminados no sufixo '-mente' costumam expressar o modo ou a maneira como a ação verbal foi desempenhada."
    ),
    # Q06 (B)
    (
        "Em qual exemplo encontramos um advérbio que intensifica o sentido de um adjetivo?",
        [
            "Os jovens acordaram cedo nesta manhã ensolarada.",
            "O cientista apresentou um projeto extremamente inovador.",
            "A comitiva viajou de trem durante o inverno rigoroso.",
            "Aquele estudante nunca desiste diante de desafios grandes.",
            "O atleta correu pelo parque com seus companheiros de treino."
        ],
        "'Extremamente' é um advérbio de intensidade que modifica diretamente o adjetivo 'inovador'."
    ),
    # Q07 (C)
    (
        "Observe a oração: 'Os pássaros cantavam alegremente na floresta'. Quantos adjuntos adverbiais existem no enunciado?",
        [
            "Apenas um adjunto adverbial de tempo.",
            "Nenhum, pois todos os termos são essenciais.",
            "Dois adjuntos adverbiais: um de modo ('alegremente') e um de lugar ('na floresta').",
            "Três adjuntos adverbiais, incluindo o sujeito composto da oração.",
            "Quatro adjuntos adverbiais distribuídos entre verbos e substantivos."
        ],
        "Há dois adjuntos adverbiais que modificam o verbo 'cantavam': 'alegremente' (modo) e 'na floresta' (lugar)."
    ),
    # Q08 (D)
    (
        "Em 'O desenhista traçou o esboço com uma caneta preta', que circunstância a expressão destacada expressa?",
        [
            "Circunstância de causa acidental.",
            "Circunstância de companhia próxima.",
            "Circunstância de tempo delimitado.",
            "Circunstância de instrumento utilizado para a tarefa.",
            "Circunstância de finalidade escolar."
        ],
        "'Com uma caneta preta' indica a ferramenta material utilizada na execução do desenho (instrumento)."
    ),
    # Q09 (E)
    (
        "Em 'Talvez a equipe chegue a tempo para a palestra', a palavra 'talvez' classifica-se sintaticamente como:",
        [
            "Adjunto adnominal do sujeito coletivo.",
            "Objeto indireto do verbo chegar.",
            "Predicativo do sujeito paciente.",
            "Vocativo isolado por pausa reflexiva.",
            "Adjunto adverbial com sentido de dúvida."
        ],
        "'Talvez' expressa uma incerteza ou possibilidade, funcionando sintaticamente como adjunto adverbial de dúvida."
    ),
    # Q10 (A)
    (
        "Localize a frase que expressa uma circunstância adverbial de recusa ou negação:",
        [
            "Nós jamais deixaremos de apoiar iniciativas comunitárias.",
            "Certamente visitaremos a exposição de arte na próxima semana.",
            "O jovem caminhava depressa em direção à estação de trem.",
            "Eles organizaram a conferência com muita dedicação coletiva.",
            "A chuva intensa caiu sobre os campos floridos da região."
        ],
        "'Jamais' exprime uma circunstância adverbial de negação temporal permanente."
    ),
    # Q11 (C)
    (
        "O que caracteriza formalmente uma locução adverbial em relação a um advérbio simples?",
        [
            "A locução é formada unicamente por verbos flexionados no infinitivo impessoal.",
            "A locução adverbial precisa conter obrigatoriamente um numeral multiplicativo.",
            "A locução é uma reunião de duas ou mais palavras que equivalem a um advérbio.",
            "A locução só pode ser empregada em orações que não possuam sujeito determinado.",
            "A locução tem a função exclusiva de caracterizar substantivos concretos."
        ],
        "A locução adverbial consiste em duas ou mais palavras (geralmente preposição + substantivo) com função de advérbio."
    ),
    # Q12 (D)
    (
        "Na frase 'Certamente resolveremos todos os enigmas propostos', a palavra 'certamente' desempenha a função de:",
        [
            "Adjunto adverbial de dúvida moderada.",
            "Adjunto adnominal do substantivo enigmas.",
            "Objeto direto com valor completivo verbal.",
            "Adjunto adverbial com circunstância de afirmação.",
            "Predicativo do objeto direto selecionado."
        ],
        "'Certamente' funciona como adjunto adverbial reforçando a certeza da realização da ação (afirmação)."
    ),
    # Q13 (E)
    (
        "Em 'A menina passeava pelo parque com a avó', o termo 'com a avó' denota:",
        [
            "Instrumento empregado na caminhada matinal.",
            "Causa involuntária da caminhada no parque.",
            "Modo apressado de andar pelas calçadas arborizadas.",
            "Finalidade previamente combinada para o encontro.",
            "Companhia com quem a ação foi compartilhada."
        ],
        "'Com a avó' introduz o ser que acompanha o sujeito na realização da ação verbal (companhia)."
    ),
    # Q14 (A)
    (
        "Dentre as opções a seguir, aponte a oração marcada por indicação temporal precisa:",
        [
            "A palestra começará pontualmente às oito horas da manhã.",
            "Os passageiros aguardavam ansiosamente na sala de embarque.",
            "O engenheiro desenhou a planta com precisão milimétrica.",
            "Eles caminharam até a colina para observar as estrelas.",
            "O atleta correu rapidamente para escapar do temporal súbito."
        ],
        "'Às oito horas da manhã' delimita com exatidão o momento em que a palestra terá início (tempo)."
    ),
    # Q15 (B)
    (
        "Na sequência 'O automóvel freou bruscamente na esquina', os termos destacados indicam, respectivamente:",
        [
            "Tempo e finalidade pretendida.",
            "Modo e lugar em que se deu a ação.",
            "Causa e instrumento de parada.",
            "Intensidade e afirmação expressa.",
            "Companhia e negação categórica."
        ],
        "'Bruscamente' indica o modo como a frenagem ocorreu e 'na esquina' indica a localização espacial do evento (lugar)."
    ),
    # Q16 (D)
    (
        "Em 'O grupo treinou bastante para o torneio de vôlei', qual é a função sintática da palavra 'bastante'?",
        [
            "Pronome adjetivo adjunto adnominal do torneio.",
            "Objeto direto do verbo intransitivo treinar.",
            "Predicativo do sujeito que indica estado transitório.",
            "Adjunto adverbial com valor de intensidade.",
            "Termo integrante essencial do predicado nominal."
        ],
        "'Bastante' modula quantitativamente o verbo 'treinou', atuando como adjunto adverbial de intensidade."
    ),
    # Q17 (E)
    (
        "Qual é a ordem direta dos termos na oração em língua portuguesa?",
        [
            "Adjunto adverbial, predicado, complemento e sujeito.",
            "Verbo, adjunto adverbial, sujeito e predicativo.",
            "Objeto direto, adjunto adverbial, verbo e sujeito.",
            "Conjunção, objeto indireto, verbo e sujeito agente.",
            "Sujeito, verbo, complementos e adjunto adverbial no final."
        ],
        "Na ordem canônica (direta), o adjunto adverbial ocupa naturalmente a posição de encerramento da frase."
    ),
    # Q18 (A)
    (
        "Quando o Adjunto Adverbial se encontra no final da oração (ordem direta), como é a regra de pontuação?",
        [
            "O uso da vírgula antes dele é, em regra, desnecessário.",
            "A vírgula é sempre obrigatória para marcar o final da oração.",
            "Deve-se colocar ponto e vírgula obrigatoriamente.",
            "O termo deve ser isolado obrigatoriamente por dois-pontos.",
            "A vírgula é proibida mesmo que haja ambiguidade sonora grave."
        ],
        "Na ordem direta (ao final do enunciado), o adjunto adverbial não exige pontuação distintiva."
    ),
    # Q19 (B)
    (
        "Identifique a opção em que a expressão em destaque representa uma circunstância de causa:",
        [
            "O jardineiro podou os galhos secos com uma tesoura grande.",
            "O menino tremia de medo durante a forte tempestade noturna.",
            "Nós nos reunimos ontem na biblioteca para concluir o trabalho.",
            "A aluna respondeu às questões da prova tranquilamente.",
            "O médico atendeu os pacientes com extrema rapidez e calma."
        ],
        "'De medo' exprime o motivo interno involuntário que provocou o tremor do menino (causa)."
    ),
    # Q20 (C)
    (
        "Em 'Os pesquisadores viajaram para a Amazônia a fim de catalogar plantas', o termo final denota:",
        [
            "Causa imediata da viagem científica.",
            "Instrumento tecnológico da expedição.",
            "Finalidade ou objetivo almejado pela equipe.",
            "Modo desorganizado com que viajaram.",
            "Tempo decorrido durante a expedição."
        ],
        "'A fim de catalogar plantas' indica o objetivo pretendido com a viagem (circunstância de finalidade)."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Como podemos diferenciar com segurança um Adjunto Adverbial de Lugar de um Objeto Indireto regido por preposição?",
        [
            "O objeto indireto só aceita verbos intransitivos de locomoção rápida.",
            "O adjunto adverbial de lugar é sempre iniciado pela preposição de posse 'com'.",
            "O adjunto adverbial de lugar é termo essencial e o objeto indireto é dispensável.",
            "O objeto indireto concorda obrigatoriamente em número com o adjunto adnominal.",
            "O adjunto indica espaço físico; o objeto completa a regência de verbo transitivo indireto."
        ],
        "O adjunto adverbial de lugar aponta onde o fato ocorre; o objeto indireto completa um verbo transitivo indireto sem valor espacial."
    ),
    # Q22 (A)
    (
        "Considere as frases: 'Moro em Salvador' e 'Gosto de música clássica'. Sintaticamente, os termos destacados são:",
        [
            "Adjunto adverbial de lugar e objeto indireto, respectivamente.",
            "Objeto indireto e complemento nominal, respectivamente.",
            "Objeto direto preposicionado e predicativo do sujeito.",
            "Dois adjuntos adverbiais com sentidos de tempo e modo.",
            "Dois objetos indiretos regidos por verbos de ligação."
        ],
        "'Morar' exige indicação de lugar (adjunto adverbial de lugar) e 'gostar' rege objeto indireto preposicionado."
    ),
    # Q23 (B)
    (
        "Qual critério sintático orienta o uso da vírgula quando um Adjunto Adverbial longo é deslocado para o início da frase?",
        [
            "A vírgula é sempre opcional, independentemente da extensão do adjunto.",
            "A vírgula torna-se obrigatória para sinalizar a inversão da ordem direta.",
            "O adjunto adverbial longo inicial dispensa pontuação na norma-padrão.",
            "Exige-se travessão duplo em vez de qualquer vírgula no período.",
            "A pontuação só deve ser inserida se o predicado possuir verbo no futuro."
        ],
        "Segundo o padrão culto da língua, adjuntos adverbiais de grande extensão deslocados para o início exigem vírgula."
    ),
    # Q24 (C)
    (
        "No caso de um Adjunto Adverbial de curta extensão deslocado (como 'Ontem'), qual é a orientação gramatical para a vírgula?",
        [
            "A vírgula é estritamente proibida pelas academias de letras.",
            "O uso de ponto final antes do verbo passa a ser mandatório.",
            "A vírgula é de uso facultativo, dependendo da ênfase desejada.",
            "É obrigatório colocar ponto e vírgula logo após o advérbio.",
            "O advérbio curto deve ser suprimido para evitar erros de pontuação."
        ],
        "Advérbios ou locuções adverbiais curtas (1 ou 2 palavras) antepostos admitem vírgula de forma facultativa."
    ),
    # Q25 (D)
    (
        "Na oração 'O menino, com muita paciência, montou o quebra-cabeça', por que a locução adverbial está entre vírgulas?",
        [
            "Porque exerce o papel de vocativo direcionado ao leitor.",
            "Porque funciona como aposto explicativo do quebra-cabeça.",
            "Porque indica o agente da passiva de uma construção reflexiva.",
            "Porque é um adjunto adverbial de modo intercalado no meio da oração.",
            "Porque substitui o predicativo obrigatório do sujeito simples."
        ],
        "Termos adverbiais intercalados entre o sujeito e o verbo rompem a ordem direta e devem vir entre vírgulas."
    ),
    # Q26 (A)
    (
        "Diferencie as circunstâncias em: (1) 'Chorou de dor' e (2) 'Treinou para vencer'. As frases expressam, na ordem:",
        [
            "Causa e finalidade.",
            "Finalidade e instrumento.",
            "Modo e causa.",
            "Tempo e proporção.",
            "Instrumento e dúvida."
        ],
        "(1) 'De dor' é o motivo causador da ação já ocorrida; (2) 'para vencer' é o objetivo futuro almejado (finalidade)."
    ),
    # Q27 (C)
    (
        "Aponte a alternativa na qual a locução em destaque expressa meio de locomoção utilizado:",
        [
            "O artesão moldou a cerâmica com as próprias mãos.",
            "A comitiva ministerial almoçou com diplomatas estrangeiros.",
            "Os estudantes chegaram à cidade histórica de trem.",
            "A menina observava as estrelas com um potente telescópio.",
            "O jovem pintor desenhou o retrato a carvão vegetal."
        ],
        "'De trem' exprime a condução ou meio de locomoção utilizado na viagem."
    ),
    # Q28 (E)
    (
        "Observe: 'Durante o recreio, os alunos conversavam calmamente'. A locução 'Durante o recreio' é classificada como:",
        [
            "Adjunto adnominal com valor de posse.",
            "Objeto indireto do verbo conversar.",
            "Predicativo do sujeito agente.",
            "Agente da passiva em construção sintética.",
            "Adjunto adverbial de tempo deslocado para o início da oração."
        ],
        "'Durante o recreio' situa temporalmente a ação verbal e encontra-se anteposta na oração, seguida de vírgula."
    ),
    # Q29 (B)
    (
        "Indique o caso em que um advérbio de intensidade modula outro advérbio vizinho:",
        [
            "O escritor publicou um romance muito extenso nesta semana.",
            "O jovem atleta acordou muito cedo para a sessão de treinos.",
            "A garota caminhou lentamente pelas ruas floridas do bairro.",
            "O aluno respondeu à chamada com voz firme e segura.",
            "Eles chegaram ao teatro exatamente no início do espetáculo."
        ],
        "Em 'muito cedo', o advérbio de intensidade 'muito' modula o advérbio de tempo 'cedo'."
    ),
    # Q30 (D)
    (
        "Descubra a oração na qual a expressão preposicionada indica a ferramenta empregada na tarefa:",
        [
            "O garoto correu para a quadra esportiva com entusiasmo.",
            "A médica conversou demoradamente com os responsáveis da criança.",
            "O professor cancelou o passeio ao zoológico por causa da chuva.",
            "O marceneiro cortou a madeira nobre com uma serra circular.",
            "Eles saíram à noite para caminhar tranquilamente pela orla."
        ],
        "'Com uma serra circular' expressa a ferramenta material empregada para realizar o corte (instrumento)."
    ),
    # Q31 (B)
    (
        "Em 'Infelizmente, não conseguimos ingressos para a sessão das sete', a palavra 'infelizmente' atua como:",
        [
            "Adjunto adnominal do substantivo ingressos.",
            "Adjunto adverbial modalizador que expressa a opinião do falante sobre o fato.",
            "Objeto direto preposicionado da oração principal.",
            "Predicativo do sujeito determinado em ordem inversa.",
            "Vocativo que chama a atenção do interlocutor."
        ],
        "'Infelizmente' atua sobre toda a oração, expressando a atitude valorativa (modalizador) do enunciador."
    ),
    # Q32 (D)
    (
        "Considere a frase: 'Chegamos ao museu ontem às dez horas'. Quantos adjuntos adverbiais estão presentes?",
        [
            "Nenhum, pois todos os termos completam verbos transitivos.",
            "Apenas um adjunto adverbial de meio de transporte.",
            "Dois adjuntos adverbiais de modo contínuo.",
            "Três adjuntos adverbiais: 'ao museu' (lugar) e dois temporais ('ontem' e 'às dez horas').",
            "Quatro adjuntos adverbiais distribuídos em simetria exata."
        ],
        "Temos três circunstâncias adverbiais: 'ao museu' (lugar), 'ontem' (tempo) e 'às dez horas' (tempo pontual)."
    ),
    # Q33 (A)
    (
        "Em 'O conferencista falava de improviso perante o auditório lotado', a locução 'de improviso' expressa:",
        [
            "Circunstância de modo.",
            "Circunstância de tempo futuro.",
            "Circunstância de causa inevitável.",
            "Circunstância de instrumento oratório.",
            "Circunstância de finalidade política."
        ],
        "'De improviso' traduz a maneira como o conferencista proferiu suas palavras, indicando modo."
    ),
    # Q34 (C)
    (
        "Qual das alternativas transgride as convenções gramaticais de pontuação na ordem direta da frase?",
        [
            "Ontem à tarde, os voluntários distribuíram refeições quentes.",
            "Os voluntários distribuíram refeições quentes ontem à tarde.",
            "Os voluntários, distribuíram refeições quentes ontem à tarde.",
            "No fim do expediente, todos os funcionários se despediram.",
            "Com muita calma, o perito avaliou os documentos arquivados."
        ],
        "É proibido separar o sujeito ('Os voluntários') do verbo ('distribuíram') por meio de uma vírgula simples."
    ),
    # Q35 (E)
    (
        "Na oração 'A aluna estuda diariamente a fim de passar no exame', o termo sublinhado estabelece relação de:",
        [
            "Causa originária do evento.",
            "Tempo decorrido de dedicação.",
            "Instrumento bibliográfico de apoio.",
            "Modo intenso de absorção conceitual.",
            "Finalidade ou objetivo almejado."
        ],
        "A locução conjuntiva/adverbial 'a fim de' expressa claramente a meta ou propósito pretendido (finalidade)."
    ),
    # Q36 (C)
    (
        "Em 'O navio cargueiro viajou pelos oceanos sob bandeira neutra', a expressão 'sob bandeira neutra' denota:",
        [
            "Instrumento náutico de propulsão.",
            "Causa econômica determinante do trajeto.",
            "Condição ou modo sob o qual a viagem se realizava.",
            "Tempo delimitado no calendário anual.",
            "Lugar geográfico de desembarque de passageiros."
        ],
        "'Sob bandeira neutra' expressa a condição jurídica ou modalidade em que a embarcação navegava."
    ),
    # Q37 (E)
    (
        "Qual é a diferença funcional entre o advérbio 'ontem' em 'Ontem, fizemos a prova' e 'Fizemos a prova ontem'?",
        [
            "Na primeira frase é objeto direto; na segunda é adjunto adverbial.",
            "Na primeira é adjunto adnominal; na segunda é predicativo.",
            "Na primeira expressa causa; na segunda expressa modo.",
            "Na primeira frase exige crase obrigatória; na segunda a crase é proibida.",
            "Mantém a mesma função de adjunto adverbial de tempo; muda apenas a posição e a ênfase discursiva."
        ],
        "A função sintática de adjunto adverbial de tempo é a mesma em ambas; o deslocamento serve para conferir relevo e foco."
    ),
    # Q38 (B)
    (
        "Em qual das opções a locução adverbial feminina recebe acento grave indicativo de crase de acordo com a norma-padrão?",
        [
            "Eles caminharam a passos firmes pela calçada arborizada.",
            "A reunião com o diretor pedagógico começará às pressas.",
            "O menino escreveu a redação a lápis grafite macio.",
            "O atleta viajou a convite da organização do evento esportivo.",
            "Nós assistimos a filmes clássicos durante o final de semana."
        ],
        "Locuções adverbiais formadas por substantivos femininos ('às pressas', 'à tarde', 'à noite') recebem acento grave indicativo de crase."
    ),
    # Q39 (D)
    (
        "Em 'Muitos turistas viajam a pé pelas trilhas da serra', o termo destacado expressa circunstância de:",
        [
            "Instrumento ortopédico.",
            "Tempo prolongado de caminhada.",
            "Causa do esforço físico moderado.",
            "Meio ou modo de locomoção corporal.",
            "Companhia entre os participantes do grupo."
        ],
        "'A pé' define a modalidade ou meio de locomoção utilizado na travessia das trilhas."
    ),
    # Q40 (A)
    (
        "Considere: 'Com a chegada das chuvas, os rios transbordaram'. O termo destacado funciona sintaticamente como:",
        [
            "Adjunto adverbial de causa deslocado para o início da oração.",
            "Objeto indireto do verbo intransitivo transbordar.",
            "Sujeito paciente de uma oração na voz passiva analítica.",
            "Adjunto adnominal do núcleo substantivo rios.",
            "Agente da passiva introduzido pela preposição com."
        ],
        "'Com a chegada das chuvas' indica o motivo originário (causa) pelo qual os rios encheram e transbordaram."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: 'A escritora respondeu à pergunta com delicadeza'. Qual é a classificação sintática dos termos preposicionados?",
        [
            "Dois adjuntos adverbiais de modo coordenados entre si.",
            "Objeto direto preposicionado e objeto indireto passivo.",
            "Adjunto adnominal atributivo e predicativo do sujeito.",
            "'À pergunta' é objeto indireto e 'com delicadeza' é adjunto adverbial de modo.",
            "Dois objetos indiretos regidos por regências verbais concorrentes."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O verbo 'responder' atua como transitivo indireto em relação àquilo a que se responde ('à pergunta' = objeto indireto regido pela preposição 'a' com crase).\n>\n"
            "> - **Etapa 2:** A expressão 'com delicadeza' não completa a regência do verbo, mas expressa a atitude e o modo como o ato de responder ocorreu, funcionando como adjunto adverbial de modo."
        )
    ),
    # Q42 (A)
    (
        "Na oração 'Naquele vilarejo silencioso, as crianças brincavam alegremente', qual é a regra gramatical para a primeira vírgula?",
        [
            "A vírgula é obrigatória por se tratar de adjunto adverbial de lugar de grande extensão deslocado.",
            "A vírgula é proibida porque não se pode separar o adjunto do sujeito composto.",
            "A pontuação decorre da presença de uma conjunção coordenativa implícita.",
            "O isolamento por vírgula ocorre apenas para destacar um vocativo infantil.",
            "A vírgula é inteiramente facultativa por conter apenas adjetivos de tempo."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A locução 'Naquele vilarejo silencioso' é constituída por três vocábulos e expressa localização espacial (adjunto adverbial de lugar).\n>\n"
            "> - **Etapa 2:** Por estar posicionada no início do período (anteposta à ordem direta) e possuir grande extensão sintática, o isolamento por vírgula torna-se obrigatório."
        )
    ),
    # Q43 (C)
    (
        "Considere: (1) 'A professora entrou com pressa' e (2) 'A professora de história entrou'. Como classificar os termos com preposição?",
        [
            "Ambos os termos são adjuntos adnominais modificadores do sujeito.",
            "Ambos os termos são adjuntos adverbiais de modo que qualificam o verbo entrar.",
            "(1) é adjunto adverbial de modo e (2) é adjunto adnominal do núcleo substantivo professora.",
            "(1) é objeto indireto do verbo intransitivo e (2) é predicativo do sujeito.",
            "(1) é complemento nominal e (2) é aposto especificativo isolado por pausa."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Em (1), 'com pressa' associa-se à ação do verbo 'entrou', indicando a circunstância da entrada (modo) -> adjunto adverbial.\n>\n"
            "> - **Etapa 2:** Em (2), 'de história' vincula-se diretamente ao substantivo 'professora', qualificando sua especialidade dentro do sintagma nominal -> adjunto adnominal."
        )
    ),
    # Q44 (E)
    (
        "Examine o enunciado ambíguo: 'O guarda observou o suspeito com os binóculos'. Por que ocorre duplicidade de sentido?",
        [
            "Porque 'observou' pode ser classificado como verbo de ligação.",
            "Porque 'o suspeito' pode atuar simultaneamente como sujeito e vocativo.",
            "Porque 'com os binóculos' é uma oração subordinada adjetiva sem conectivo.",
            "Porque o verbo observar não aceita complementos diretos preposicionados.",
            "O termo pode ser adjunto adverbial de instrumento do guarda ou adjunto adnominal do suspeito."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Se 'com os binóculos' liga-se ao verbo 'observou', representa o instrumento óptico utilizado pelo guarda (adjunto adverbial de instrumento).\n>\n"
            "> - **Etapa 2:** Se associa-se ao substantivo 'suspeito', indica que o suspeito portava o objeto (adjunto adnominal caracterizador). A posição gera ambiguidade sintática."
        )
    ),
    # Q45 (B)
    (
        "Em 'A comitiva viajou a Brasília no domingo', qual é a análise sintática dos dois termos iniciados por preposição?",
        [
            "Dois objetos indiretos que completam a transitividade do verbo viajar.",
            "'A Brasília' é adjunto adverbial de lugar e 'no domingo' é adjunto adverbial de tempo.",
            "Objeto direto preposicionado e adjunto adnominal restritivo de tempo.",
            "Complemento nominal de agente e objeto indireto regido pelo verbo.",
            "Predicativo do sujeito em ordem inversa e adjunto adverbial de finalidade."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O verbo 'viajar' é intransitivo quanto a complementos verbais, mas admite termos que indiquem direção e espacialidade ('a Brasília' = lugar).\n>\n"
            "> - **Etapa 2:** A expressão 'no domingo' especifica o momento cronológico do deslocamento, funcionando como adjunto adverbial de tempo."
        )
    ),
    # Q46 (E)
    (
        "Observe: 'Os passageiros, ansiosamente, aguardavam o início do embarque'. Como justificar o uso das vírgulas no termo sublinhado?",
        [
            "Trata-se de vocativo que convoca a atenção dos passageiros na estação.",
            "Trata-se de aposto enumerativo que exemplifica as emoções do grupo.",
            "Trata-se de predicativo do objeto direto separado por exigência rítmica.",
            "Trata-se de conjunção subordinativa adverbial causal intercalada.",
            "Trata-se de adjunto adverbial de modo intercalado entre o sujeito e o verbo principal."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** 'Ansiosamente' indica a maneira e o estado emocional como a espera ocorria em relação à ação verbal (adjunto adverbial de modo).\n>\n"
            "> - **Etapa 2:** Sua inserção ocorre entre o sujeito ('Os passageiros') e o verbo ('aguardavam'), rompendo a ordem direta; portanto, deve vir isolado por vírgulas duplas."
        )
    ),
    # Q47 (B)
    (
        "Compare: (1) 'Os alunos falaram de futebol' e (2) 'Os alunos falaram com clareza'. As expressões preposicionadas exercem, na ordem:",
        [
            "Adjunto adverbial de assunto e adjunto adnominal de modo.",
            "Objeto indireto e adjunto adverbial de modo.",
            "Adjunto adnominal restritivo e objeto direto preposicionado.",
            "Dois objetos indiretos regidos por preposições distintas.",
            "Dois adjuntos adverbiais com valor de matéria e instrumento."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** Em (1), 'de futebol' responde à pergunta 'de que falaram?', completando a regência transitiva indireta do verbo -> objeto indireto (ou adjunto de assunto).\n>\n"
            "> - **Etapa 2:** Em (2), 'com clareza' não indica o assunto, mas a forma qualitativa e límpida com que a fala foi produzida -> adjunto adverbial de modo."
        )
    ),
    # Q48 (D)
    (
        "Em 'A jovem cientista concluiu o experimento com sucesso graças a seu esforço constante', o último termo exprime:",
        [
            "Condição indispensável para realização do teste.",
            "Concessão contrária ao resultado científico alcançado.",
            "Finalidade planejada desde o início da pesquisa.",
            "Circunstância de causa motivadora do desfecho positivo.",
            "Instrumento técnico de medição laboratorial."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A locução prepositiva 'graças a' introduz o elemento motivador responsável pelo êxito do experimento.\n>\n"
            "> - **Etapa 2:** Termos que apontam o motivo gerador ou a razão do acontecimento exercem a função sintática de adjunto adverbial de causa."
        )
    ),
    # Q49 (A)
    (
        "Analise: 'Para garantir a segurança de todos, a defesa civil emitiu o alerta'. O termo anteposto expressa:",
        [
            "Finalidade com verbo no infinitivo, deslocada para o início do enunciado.",
            "Causa imediata com verbo flexionado no tempo pretérito.",
            "Consequência consumada logo após o acionamento do alarme.",
            "Modo imprevisto de funcionamento dos sistemas de comunicação.",
            "Tempo delimitado no passado que dispensa o emprego da vírgula."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A estrutura iniciada por verbo no infinitivo 'Para garantir a segurança de todos' introduz a finalidade ou intenção preventiva da ação do sujeito.\n>\n"
            "> - **Etapa 2:** Por atuar com valor de adjunto adverbial de finalidade e estar deslocada no início da oração, vem marcada obrigatoriamente por vírgula."
        )
    ),
    # Q50 (C)
    (
        "Considere: 'Os voluntários trabalharam arduamente durante todo o fim de semana pelo bem da comunidade'. Identifique as circunstâncias:",
        [
            "Instrumento, tempo e modo.",
            "Lugar, causa e companhia.",
            "Modo ('arduamente'), tempo ('durante todo o fim de semana') e finalidade ('pelo bem da comunidade').",
            "Negação, intensidade e afirmação categórica.",
            "Dúvida, concessão e proporcionalidade simétrica."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** 'Arduamente' expressa a maneira de trabalhar (modo); 'durante todo o fim de semana' define a extensão cronológica (tempo).\n>\n"
            "> - **Etapa 2:** 'Pelo bem da comunidade' aponta o propósito comunitário que direcionou o esforço dos voluntários (finalidade)."
        )
    ),
    # Q51 (A)
    (
        "Na frase 'Provavelmente, as inscrições para o concurso serão prorrogadas amanhã', os adjuntos adverbiais denotam:",
        [
            "Dúvida e tempo, respectivamente.",
            "Modo e afirmação, respectivamente.",
            "Negação e instrumento de divulgação.",
            "Finalidade e causa originária.",
            "Intensidade e lugar geográfico."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** 'Provavelmente' indica hipótese ou probabilidade não definitiva, classificando-se como adjunto adverbial de dúvida.\n>\n"
            "> - **Etapa 2:** 'Amanhã' localiza o momento temporal futuro em que o evento ocorrerá, classificando-se como adjunto adverbial de tempo."
        )
    ),
    # Q52 (B)
    (
        "Observe a sentença: 'Ele feriu-se com a faca de cozinha'. Qual é a análise das expressões preposicionadas destacadas?",
        [
            "'Com a faca' é objeto indireto e 'de cozinha' é adjunto adverbial de lugar.",
            "'Com a faca' é adjunto adverbial de instrumento e 'de cozinha' é adjunto adnominal.",
            "Ambos os termos são adjuntos adverbiais com sentidos de causa e matéria.",
            "Ambos os termos são complementos nominais subordinados ao pronome reflexivo.",
            "'Com a faca' é predicativo do sujeito e 'de cozinha' é aposto descritivo."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** 'Com a faca' indica a ferramenta utilizada no ato físico de ferir, exercendo a função de adjunto adverbial de instrumento.\n>\n"
            "> - **Etapa 2:** 'De cozinha' restringe o substantivo 'faca', indicando sua utilidade ou tipo dentro do sintagma nominal (adjunto adnominal)."
        )
    ),
    # Q53 (D)
    (
        "Considere: 'O orador discursou brilhantemente diante de centenas de estudantes'. O termo 'brilhantemente' modifica:",
        [
            "O substantivo orador, funcionando como adjetivo predicativo.",
            "A preposição diante, modificando a distância física entre os seres.",
            "O sintagma nominal centenas de estudantes na qualidade de atributo.",
            "O verbo discursou, acrescentando uma circunstância de modo com que a fala foi feita.",
            "A oração inteira na função de vocativo de introdução oratória."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Morfologicamente, 'brilhantemente' é um advérbio formado a partir do adjetivo 'brilhante' acrescido do sufixo '-mente'.\n>\n"
            "> - **Etapa 2:** Sintaticamente, ele incide diretamente sobre o verbo intransitivo 'discursou', atribuindo-lhe a circunstância qualitativa de modo."
        )
    ),
    # Q54 (C)
    (
        "Em 'Diante de tais evidências, o júri decidiu rapidamente o veredito', o termo inicial exprime:",
        [
            "Instrumento jurídico de deliberação.",
            "Tempo decorrido durante o julgamento civil.",
            "Circunstância de causa que fundamentou a tomada de decisão.",
            "Modo acelerado de pronúncia dos votos individuais.",
            "Finalidade punitiva pretendida pela acusação."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A locução prepositiva 'Diante de tais evidências' apresenta a motivação causal concreta que orientou o raciocínio dos jurados.\n>\n"
            "> - **Etapa 2:** Trata-se de adjunto adverbial de causa deslocado para o início do enunciado, razão pela qual se encontra devidamente pontuado por vírgula."
        )
    ),
    # Q55 (E)
    (
        "Assinale a oração em que a substituição da ordem dos termos gera alteração substancial no sentido e na pontuação:",
        [
            "'Ela cantou muito bem na festa' / 'Na festa, ela cantou muito bem'.",
            "'Os atletas chegaram hoje cedo' / 'Hoje cedo, os atletas chegaram'.",
            "'Eles estudaram com afinco ontem' / 'Ontem, eles estudaram com afinco'.",
            "'Nós viajaremos no próximo mês' / 'No próximo mês, nós viajaremos'.",
            "'Apenas João falou com clareza' / 'João apenas falou com clareza'."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Em 'Apenas João falou', a palavra denotativa de exclusão 'apenas' limita o sujeito (somente João falou, ninguém mais).\n>\n"
            "> - **Etapa 2:** Em 'João apenas falou', o termo 'apenas' passa a modificar a ação verbal (João limitou-se a falar, não agiu). Há mudança semântica profunda."
        )
    ),
    # Q56 (E)
    (
        "Quantas circunstâncias adverbiais distintas identificamos no trecho: 'Ele saiu às pressas de casa para não perder o transporte'?",
        [
            "Apenas um adjunto adverbial de tempo matinal.",
            "Dois adjuntos adverbiais de instrumento e matéria.",
            "Nenhum, pois todos os termos completam o predicado nominal.",
            "Dois adjuntos adverbiais de causa e negação recíproca.",
            "Três adjuntos adverbiais: de modo ('às pressas'), de lugar ('de casa') e de finalidade ('para não perder o transporte')."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** 'Às pressas' denota a velocidade e a afobação (modo); 'de casa' estabelece o ponto de origem espacial da saída (lugar).\n>\n"
            "> - **Etapa 2:** A oração com conectivo 'para não perder o transporte' exprime a finalidade da pressa do sujeito, totalizando três adjuntos adverbiais."
        )
    ),
    # Q57 (D)
    (
        "Em 'A jovem cientista nunca viajou de avião por medo da altitude', as circunstâncias presentes são, respectivamente:",
        [
            "Afirmação, instrumento e tempo pontual.",
            "Tempo, causa e finalidade premeditada.",
            "Modo, lugar de destino e dúvida moderada.",
            "Negação ('nunca'), meio ('de avião') e causa ('por medo da altitude').",
            "Intensidade, companhia e instrumento material."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** 'Nunca' rejeita a realização do evento (negação); 'de avião' descreve o meio de transporte utilizado (meio).\n>\n"
            "> - **Etapa 2:** 'Por medo da altitude' aponta a razão psicológica que causou a abstenção de viajar (causa)."
        )
    ),
    # Q58 (C)
    (
        "Considere as frases: (1) 'Chegamos ao cinema' e (2) 'Assistimos ao filme'. Como classificar 'ao cinema' e 'ao filme'?",
        [
            "Ambos os termos são objetos indiretos regidos por verbos transitivos.",
            "Ambos os termos são adjuntos adverbiais de lugar com preposição 'a'.",
            "'Ao cinema' é adjunto adverbial de lugar e 'ao filme' é objeto indireto do verbo assistir.",
            "'Ao cinema' é adjunto adnominal e 'ao filme' é predicativo do sujeito.",
            "'Ao cinema' é objeto direto preposicionado e 'ao filme' é complemento nominal."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O verbo 'chegar' é intransitivo de movimento e rege indicação espacial com a preposição 'a' ('ao cinema' = lugar -> adjunto adverbial).\n>\n"
            "> - **Etapa 2:** O verbo 'assistir' (no sentido de presenciar/ver) é transitivo indireto e exige complemento com preposição ('ao filme' = objeto indireto)."
        )
    ),
    # Q59 (B)
    (
        "Na oração 'Ontem, durante a reunião pedagógica, os docentes debateram as novas diretrizes', a pontuação inicial justifica-se por:",
        [
            "Presença de vocativo coletivo direcionado à comunidade escolar.",
            "Presença de adjuntos adverbiais de tempo deslocados e sobrepostos em sequência.",
            "Obrigatoriedade de separar o verbo transitivo direto de seu sujeito simples.",
            "Necessidade de indicar a fala direta de uma personagem em discurso livre.",
            "Existência de oração subordinada substantiva apositiva intercalada."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** 'Ontem' e 'durante a reunião pedagógica' exercem ambos a função sintática de adjuntos adverbiais de tempo.\n>\n"
            "> - **Etapa 2:** Estando ambos deslocados em cadeia para o início do enunciado antes do sujeito, devem ser devidamente demarcados por vírgulas."
        )
    ),
    # Q60 (A)
    (
        "Observe a oração: 'Os alunos caminhavam pela avenida com os colegas'. A função do termo 'com os colegas' é:",
        [
            "Adjunto adverbial de companhia, pois expressa com quem a caminhada foi realizada.",
            "Objeto indireto do verbo caminhar, completando compulsoriamente seu sentido.",
            "Adjunto adnominal do substantivo avenida, delimitando o tipo de via pública.",
            "Agente da passiva em construção sintática com sujeito indeterminado.",
            "Predicativo do sujeito que indica a profissão dos caminhantes."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O verbo 'caminhar' é intransitivo e o termo 'pela avenida' estabelece a localização (adjunto adverbial de lugar).\n>\n"
            "> - **Etapa 2:** O sintagma 'com os colegas' agrega a circunstância de parceria ou acompanhamento humano durante a ação verbal -> adjunto adverbial de companhia."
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

# Assemble content
header = """---
tipo: "lista-exercicios"
série: "7º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Sintaxe"
objeto_de_conhecimento: "Termos Acessórios da Oração II: O Adjunto Adverbial – Circunstâncias, Deslocamentos e Pontuação Sintática"
habilidades: "EF07LP09"
ebook_fonte: "ef07lp09-adjunto-adverbial.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Termos Acessórios da Oração e Adjunto Adverbial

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
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF07LP09 | dificuldade: {dif} | objeto: termos-acessorios-adjunto-adverbial -->\n"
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
3. CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
4. GARCIA, Othon M. **Comunicação em Prosa Moderna**. 27. ed. Rio de Janeiro: Editora FGV, 2010.
5. KURY, Adriano da Gama. **Lições de Análise Sintática**. 9. ed. Rio de Janeiro: Lexikon, 2013.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 04!")

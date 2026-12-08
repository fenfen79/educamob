# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 06
Objeto: Morfossintaxe Nominal: Substantivo, Adjetivo, Artigo e Numeral nos Textos Reais
Habilidades: EM13LP06, EM13LP08
Destino: content/medio/volume-unico/lingua-portuguesa/cap-06-morfossintaxe-classes-nominais/ebooks/em-lp-c06-obj1-substantivo-adjetivo-artigo-numeral-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-06-morfossintaxe-classes-nominais\ebooks\em-lp-c06-obj1-substantivo-adjetivo-artigo-numeral-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c06.md"
habilidade = "EM13LP06"
slug_objeto = "morfossintaxe-classes-nominais"
ebook_fonte = "em-lp-c06-obj1-substantivo-adjetivo-artigo-numeral.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "No interior da estrutura do sintagma nominal, qual elemento desempenha prototipicamente o papel de núcleo categórico?",
        [
            "O substantivo.",
            "O adjetivo relacional.",
            "O artigo definido.",
            "O numeral cardinal.",
            "A preposição acidental."
        ],
        "A",
        "O substantivo é a classe que atua como núcleo do sintagma nominal, em torno do qual orbitam seus determinantes e modificadores."
    ),
    # q02 - B
    (
        "Como se classifica semântica e gramaticalmente o vocábulo 'coragem'?",
        [
            "Substantivo próprio e concreto.",
            "Substantivo comum e abstrato.",
            "Adjetivo explicativo biforme.",
            "Numeral fracionário coletivo.",
            "Artigo definido substantivado."
        ],
        "B",
        "'Coragem' é um substantivo comum e abstrato, pois designa um estado ou sentimento que depende de um ser para existir."
    ),
    # q03 - C
    (
        "Dentre os termos a seguir, qual designa especificamente um substantivo sobrecomum na língua portuguesa?",
        [
            "O jacaré.",
            "O estudante.",
            "A testemunha.",
            "O pianista.",
            "A gazela."
        ],
        "C",
        "'A testemunha' é substantivo sobrecomum: possui um só gênero gramatical fixo para referir-se a homens ou mulheres."
    ),
    # q04 - D
    (
        "Em relação à distinção de gênero em 'o cabeça' e 'a cabeça', qual significado corresponde respectivamente a cada forma?",
        [
            "Massa encefálica e órgão corporal.",
            "Ponto de partida e conclusão lógica.",
            "Extremidade de um objeto e cume montanhoso.",
            "Líder de um grupo e parte do corpo biológico.",
            "Capital financeiro e cidade administrativa."
        ],
        "D",
        "'O cabeça' refere-se ao líder ou chefe de uma equipe; 'a cabeça' refere-se à parte anatômica do corpo humano."
    ),
    # q05 - E
    (
        "Qual é o plural correto do substantivo composto 'couve-flor' segundo as regras gramaticais?",
        [
            "Couve-flores.",
            "Couves-flor.",
            "As couve-flor.",
            "Couve-flors.",
            "Couves-flores."
        ],
        "E",
        "Formado por substantivo + substantivo, ambos os termos flexionam no plural: couves-flores."
    ),
    # q06 - B
    (
        "De acordo com a norma-padrão, como se forma o plural do substantivo composto 'guarda-roupa'?",
        [
            "Guardas-roupas.",
            "Guarda-roupas.",
            "Guardas-roupa.",
            "Os guarda-roupa.",
            "Guarda-roupa."
        ],
        "B",
        "Sendo composto por verbo (guardar) + substantivo (roupa), apenas o segundo elemento flexiona: guarda-roupas."
    ),
    # q07 - C
    (
        "Qual traço mórfico e sintático distingue de forma irrefutável um adjetivo relacional de um qualificativo comum?",
        [
            "Admite flexão em grau superlativo absoluto sintético livremente.",
            "Pode ser anteposto ao substantivo sem alterar seu sentido primário.",
            "Deriva de base substantiva e não aceita intensificação nem anteposição.",
            "Reflete sempre uma avaliação afetiva e pessoal do emissor.",
            "Atua prioritariamente como predicativo do sujeito na oração passiva."
        ],
        "C",
        "O adjetivo relacional (como em 'crise financeira' ou 'zona rural') deriva de substantivo, rejeita intensificação (*muito financeira) e tem posição fixa posposta."
    ),
    # q08 - D
    (
        "Observe a expressão 'pobre homem' em contraste com 'homem pobre'. Qual é o sentido assumido pelo adjetivo anteposto?",
        [
            "Indivíduo desprovido de rendimentos materiais.",
            "Cidadão que reside em habitação popular periférica.",
            "Profissional com baixa qualificação acadêmica.",
            "Pessoa digna de compaixão ou lástima.",
            "Sujeito sem nenhum pertencimento familiar."
        ],
        "D",
        "Anteposto ao substantivo ('pobre homem'), o adjetivo assume valor subjetivo, afetivo ou de comiseração (coitado); posposto ('homem pobre'), indica ausência de riqueza material."
    ),
    # q09 - E
    (
        "Sob as regras de concordância dos adjetivos compostos de cores, qual é a forma flexionada para 'camisas (verde-oliva)'?",
        [
            "Camisas verdes-olivas.",
            "Camisas verdes-oliva.",
            "Camisas verde-olivas.",
            "Camisas verde-olivares.",
            "Camisas verde-oliva."
        ],
        "E",
        "Quando o segundo elemento do adjetivo composto de cor é um substantivo ('oliva'), toda a locução fica estritamente invariável: camisas verde-oliva."
    ),
    # q10 - A
    (
        "Na frase 'O olhar daquela jovem revelava grande determinação', que papel morfossintático o artigo 'O' exerce sobre o verbo 'olhar'?",
        [
            "Opera a substantivação por derivação imprópria do verbo.",
            "Mantém o vocábulo em sua função originária de verbo intransitivo.",
            "Transforma a oração em uma estrutura subordinada adverbial.",
            "Converte o infinitivo em particípio passado irregular.",
            "Funciona como pronome oblíquo reflexivo da terceira pessoa."
        ],
        "A",
        "A anteposição do artigo definido converte o verbo em substantivo comum, processo conhecido como substantivação ou derivação imprópria."
    ),
    # q11 - C
    (
        "Qual distinção textual e semântica existe entre 'todo país' e 'todo o país' no uso corrente da língua?",
        [
            "'Todo país' refere-se ao território nacional; 'todo o país' indica áreas rurais.",
            "'Todo país' é termo informal; 'todo o país' é exclusivo da linguagem poética.",
            "'Todo país' equivale a qualquer país; 'todo o país' designa o país por inteiro.",
            "'Todo país' tem valor de numeral ordinal; 'todo o país' atua como substantivo.",
            "'Todo país' expressa negação enfática; 'todo o país' denota afirmação categórica."
        ],
        "C",
        "Sem o artigo definido, 'todo país' significa qualquer país (universalidade distributiva); com o artigo, 'todo o país' significa a totalidade do país (inteiro)."
    ),
    # q12 - D
    (
        "Como se classifica o numeral presente no enunciado 'Dois terços da comissão aprovaram o relatório final'?",
        [
            "Numeral multiplicativo progressivo.",
            "Numeral cardinal absoluto.",
            "Numeral ordinal distributivo.",
            "Numeral fracionário.",
            "Numeral coletivo temporal."
        ],
        "D",
        "'Dois terços' expressa a divisão ou parte de um todo, classificando-se como numeral fracionário."
    ),
    # q13 - E
    (
        "No designativo de reis e séculos na tradição vernácula, como se deve ler 'século XXI' e 'dom Pedro II'?",
        [
            "Século vigésimo primeiro e dom Pedro segundo.",
            "Século vinte e um e dom Pedro dois.",
            "Século vigésimo um e dom Pedro segundo.",
            "Século vinte e primeiro e dom Pedro dois.",
            "Século vinte e um e dom Pedro segundo."
        ],
        "E",
        "A tradição determina: de 1 a 10 usam-se ordinais (Pedro II = segundo); a partir de 11 usam-se cardinais (século XXI = vinte e um)."
    ),
    # q14 - A
    (
        "Qual vocábulo a seguir atua como substantivo comum de dois gêneros?",
        [
            "O/a jovem.",
            "O cadáver.",
            "A presa.",
            "A anta.",
            "O cônjuge."
        ],
        "A",
        "'Jovem' é comum de dois gêneros, pois a forma não se altera, distinguindo-se o gênero pelo artigo ('o jovem' / 'a jovem'). Cadáver e cônjuge são sobrecomuns; anta é epiceno."
    ),
    # q15 - B
    (
        "Ao examinar a expressão 'navios-escola', qual fundamento gramatical justifica a flexão exclusiva do primeiro termo?",
        [
            "O segundo elemento é um adjetivo de origem estrangeira invariável.",
            "O segundo substantivo desempenha papel delimitador do tipo ou finalidade do primeiro.",
            "O vocábulo 'navio' possui terminação vocálica que bloqueia a concordância mútua.",
            "Trata-se de uma formação parassintética consagrada pela Marinha colonial.",
            "O hífen elimina compulsoriamente a desinência plural do substantivo subordinado."
        ],
        "B",
        "Em substantivo + substantivo no qual o segundo especifica o tipo, finalidade ou semelhança do primeiro, flexiona-se preferencialmente apenas o primeiro termo (navios-escola)."
    ),
    # q16 - D
    (
        "Na oração 'Comprei cem gramas de queijo', qual justificativa explica o emprego do numeral no masculino?",
        [
            "O numeral concorda por atração com o pronome sujeito oculto.",
            "A regra geral exige concordância de numerais com produtos de consumo diário.",
            "O termo 'queijo' é masculino e impõe sua marca de gênero a todo o período.",
            "A unidade de massa 'o grama' é um substantivo masculino na língua portuguesa.",
            "A forma feminina 'cem gramas' é considerada arcaísmo pela Academia Brasileira de Letras."
        ],
        "D",
        "A unidade de medida de massa é 'o grama' (substantivo masculino), devendo os determinantes concordar no masculino (cem gramas, duzentos gramas)."
    ),
    # q17 - E
    (
        "Dentre as palavras compostas a seguir, qual flexiona ambos os constituintes ao passar para o plural?",
        [
            "Beija-flor.",
            "Guarda-chuva.",
            "Pica-pau.",
            "Porta-bandeira.",
            "Tenente-coronel."
        ],
        "E",
        "'Tenente-coronel' é formado por dois substantivos que mantêm autonomia e reciprocidade hierárquica, flexionando ambos: tenentes-coronéis."
    ),
    # q18 - A
    (
        "Identifique a oração na qual a palavra 'meio' desempenha estritamente o papel de numeral fracionário:",
        [
            "Bebeu meio copo de suco antes de iniciar os treinamentos matinais.",
            "A pesquisadora estava meio preocupada com o resultado preliminar.",
            "Ele encontrou um meio eficaz de resolver aquele impasse burocrático.",
            "Eles caminharam por meio da floresta densa durante a expedição.",
            "O meio acadêmico debateu intensamente as novas diretrizes científicas."
        ],
        "A",
        "Em 'meio copo', 'meio' atua como numeral fracionário adjetivo, concordando com o substantivo 'copo' (metade de um copo). Em 'meio preocupada', atua como advérbio invariável."
    ),
    # q19 - B
    (
        "Qual é o coletivo adequado para designar um agrupamento ordenado de publicações periódicas e jornais?",
        [
            "Pinacoteca.",
            "Hemeroteca.",
            "Glicoteca.",
            "Mapoteca.",
            "Cinemateca."
        ],
        "B",
        "Hemeroteca é a coleção ou arquivo especializado em jornais, revistas e publicações periódicas."
    ),
    # q20 - C
    (
        "No plano textual, qual função o artigo desempenha ao articular-se com o substantivo na progressão discursiva?",
        [
            "Eliminar todas as ambiguidades fonéticas de encontros consonantais.",
            "Indicar compulsoriamente a quantidade matemática precisa de termos.",
            "Operar a gestão da informação, alternando entre referente novo e dado.",
            "Substituir os pronomes relativos nas orações adjetivas explicativas.",
            "Forçar a conjugação uniforme dos verbos vicários de apoio."
        ],
        "C",
        "O artigo atua na gestão informacional: o indefinido costuma introduzir um referente novo ('um projeto'), enquanto o definido retoma o elemento já conhecido ('o projeto')."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Considere o enunciado: 'O governo implementou um novo plano econômico para conter a inflação'. Por que o adjetivo 'econômico' é classificado como relacional?",
        [
            "Porque qualifica a competência técnica da equipe ministerial envolvida.",
            "Porque aceita facilmente a anteposição enfática no início da sentença.",
            "Porque admite gradação em construções superlativas como planíssimo econômico.",
            "Porque reflete uma apreciação estética e subjetiva sobre as contas públicas.",
            "Porque deriva do substantivo economia e delimita objetivamente a esfera do plano."
        ],
        "E",
        "O adjetivo 'econômico' deriva de 'economia', indica uma relação de domínio ou tipo, não aceita gradação (*plano muito econômico no sentido de área) e não pode vir anteposto (*econômico plano)."
    ),
    # q22 - A
    (
        "Em 'Era um simples funcionário, mas tornou-se um funcionário simples após anos de dedicação', que efeito decorre da mudança de posição do termo?",
        [
            "'Simples funcionário' conota modéstia de cargo (mero); 'funcionário simples' denota humildade de conduta.",
            "'Simples funcionário' indica ignorância profissional; 'funcionário simples' aponta dedicação extrema.",
            "'Simples funcionário' tem sentido numérico exato; 'funcionário simples' expressa indefinição social.",
            "'Simples funcionário' representa erro de concordância; 'funcionário simples' obedece à norma culta.",
            "'Simples funcionário' expressa relação objetiva; 'funcionário simples' atua como substantivo composto."
        ],
        "A",
        "A anteposição de 'simples' atribui valor restritivo ou atenuador (mero, modesto funcionário); a posposição qualifica a personalidade (homem desprovido de arrogância, humilde)."
    ),
    # q23 - B
    (
        "Analise a concordância do adjetivo composto nas opções a seguir. Qual delas segue rigorosamente a norma-padrão da língua?",
        [
            "A instituição adquiriu cortinas azuis-escuras para os gabinetes.",
            "A instituição adquiriu cortinas azul-escuras para os gabinetes.",
            "A instituição adquiriu cortinas azul-escura para os gabinetes.",
            "A instituição adquiriu cortinas azuis-escura para os gabinetes.",
            "A instituição adquiriu cortinas azuis-escuro para os gabinetes."
        ],
        "B",
        "Nos adjetivos compostos formados por dois adjetivos (azul + escuro), apenas o segundo elemento concorda em gênero e número com o substantivo: cortinas azul-escuras."
    ),
    # q24 - C
    (
        "No trecho 'A jovem escritora conquistou o aplauso da crítica com seu livro de estreia', qual função o artigo 'o' e o pronome 'seu' desempenham em relação a 'aplauso' e 'livro'?",
        [
            "Atuam como núcleos de predicados nominais distributivos.",
            "Exercem a função de complementos nominais preposicionados obrigatórios.",
            "Operam como determinantes do sintagma nominal, delimitando os substantivos núcleos.",
            "Convertem os substantivos em orações subordinadas substantivas apositivas.",
            "Funcionam como advérbios modalizadores de certeza factual do enunciado."
        ],
        "C",
        "Artigos e pronomes possessivos funcionam como determinantes do sintagma nominal, especificando e delimitando o alcance dos substantivos que atuam como núcleo."
    ),
    # q25 - D
    (
        "Observe o emprego dos substantivos 'o capital' e 'a capital' no discurso jornalístico. O que justifica a alternância de gênero entre essas duas formas?",
        [
            "Trata-se de uma variação estilística livre que não afeta a coerência da mensagem.",
            "A forma feminina é um neologismo criado pelo planejamento urbano moderno.",
            "O masculino indica um vício de linguagem comum em relatórios contábeis.",
            "A mudança de gênero acarreta alteração semântica: recursos financeiros versus sede política.",
            "Ambas as palavras derivam de étimos distintos sem parentesco na língua latina."
        ],
        "D",
        "'O capital' designa patrimônio financeiro, bens ou moeda; 'a capital' designa o município onde reside a sede do poder político de um estado ou nação."
    ),
    # q26 - A
    (
        "Considere as seguintes frases: I. 'Encontrou o cônjuge no aeroporto'; II. 'O réu era uma pessoa fria'; III. 'A criança adormeceu no banco'. Quanto ao gênero, os substantivos em destaque são:",
        [
            "Sobrecomuns, pois mantêm um único gênero gramatical invariável independente do sexo.",
            "Comuns de dois gêneros, pois admitem mudança de gênero pelo artigo adjacente.",
            "Epicenos, pois necessitam dos qualificadores macho e fêmea para identificação.",
            "Biformes heterônimos, pois mudam totalmente de raiz ao alternar o sexo biológico.",
            "Substantivos de gênero vacilante, aceitando livremente ambos os artigos na escrita."
        ],
        "A",
        "Cônjuge, pessoa e criança são sobrecomuns: apresentam apenas uma forma e um só gênero gramatical (o cônjuge, a pessoa, a criança) para ambos os sexos."
    ),
    # q27 - B
    (
        "Ao redigir uma ata oficial, o relator empregou a expressão 'os abaixo-assinados'. Qual justificativa gramatical valida essa flexão plural?",
        [
            "O vocábulo 'abaixo' é adjetivo qualificativo e flexiona com o substantivo seguinte.",
            "O primeiro termo é advérbio invariável e o segundo é particípio adjetivado flexionado.",
            "Ambos os termos são substantivos simples e flexionam obrigatoriamente no plural.",
            "Trata-se de um composto por aglutinação no qual as consoantes se fundem.",
            "A expressão é invariável e deveria ter sido escrita como 'os abaixo-assinado'."
        ],
        "B",
        "No composto 'abaixo-assinado', 'abaixo' é advérbio (palavra invariável) e 'assinado' é particípio/adjetivo, flexionando-se apenas o segundo: os abaixo-assinados."
    ),
    # q28 - C
    (
        "No anúncio publicitário lê-se: 'O refrigerante dos jovens dinâmicos'. Se o anunciante pretendesse conferir um tom mais carinhoso e persuasivo, qual alteração posicional do adjetivo atingiria esse objetivo?",
        [
            "Colocar o adjetivo em grau comparativo de igualdade analítico.",
            "Substituir o substantivo por um pronome demonstrativo neutro.",
            "Antepor o adjetivo ao substantivo: 'O refrigerante dos dinâmicos jovens'.",
            "Eliminar completamente o artigo definido antes da palavra jovens.",
            "Converter o adjetivo relacional em locução adverbial temporal de modo."
        ],
        "C",
        "A anteposição do adjetivo ('dinâmicos jovens') atenua a mera classificação descritiva objetiva e confere uma nuance estilística afetiva, laudatória e persuasiva típica do discurso publicitário."
    ),
    # q29 - D
    (
        "Analise a oração: 'Aquele cidadão cometeu um deslize ético irreparável'. Como os adjetivos 'ético' e 'irreparável' se comportam respectivamente quanto à tipologia?",
        [
            "Ambos são adjetivos relacionais que rejeitam qualquer tipo de intensificação.",
            "Ambos são qualificativos subjetivos com mobilidade sintática irrestrita na frase.",
            "'Ético' é qualificativo subjetivo e 'irreparável' é relacional derivado de substantivo.",
            "'Ético' é relacional (área da moral) e 'irreparável' é qualificativo (qualidade/estado).",
            "Nenhum dos dois termos possui valor adjetivo, funcionando como núcleos nominais."
        ],
        "D",
        "'Ético' delimita a esfera do deslize (relacional: relativo à ética, não aceita gradação nesse contexto); 'irreparável' expressa uma propriedade qualitativa que qualifica a extensão do dano."
    ),
    # q30 - E
    (
        "Dentre os enunciados a seguir, em qual o artigo definido 'o' foi utilizado para indicar a totalidade genérica de uma espécie?",
        [
            "O aluno que chegou atrasado pediu licença para entrar na sala de aula.",
            "Comprei o livro que você me indicou na semana passada na livraria.",
            "O médico atendeu o paciente da manhã com bastante atenção e zelo.",
            "O relógio da catedral bateu doze badaladas anunciando o meio-dia exato.",
            "O ser humano precisa conviver em sociedade para desenvolver sua humanidade."
        ],
        "E",
        "Em 'O ser humano precisa conviver em sociedade', o artigo singular 'O' abrange a totalidade categórica da espécie humana no plano genérico."
    ),
    # q31 - B
    (
        "Qual é a forma correta do plural dos seguintes substantivos compostos: 'peixe-espada' e 'segunda-feira'?",
        [
            "Peixes-espadas e segundas-feira.",
            "Peixes-espada e segundas-feiras.",
            "Peixe-espadas e segunda-feiras.",
            "Peixes-espadas e segunda-feiras.",
            "Peixe-espada e segundas-feiras."
        ],
        "B",
        "Em 'peixe-espada', o segundo substantivo delimita o tipo do primeiro (peixes-espada, embora peixes-espadas seja aceito minoritariamente); em 'segunda-feira', numeral + substantivo, ambos flexionam: segundas-feiras."
    ),
    # q32 - C
    (
        "No fragmento 'A empresa registrou um crescimento de vinte e cinco por cento no trimestre', como o numeral atua no plano retórico-argumentativo?",
        [
            "Expressa uma hipótese subjetiva para atenuar as perdas patrimoniais.",
            "Funciona como recurso poético de rima no interior do relatório financeiro.",
            "Confere precisão factual e densidade probatória à demonstração de desempenho.",
            "Indica o grau comparativo superlativo dos investimentos em infraestrutura.",
            "Substitui desinências nominais com a finalidade de evitar cacofonias verbais."
        ],
        "C",
        "O emprego de dados numéricos precisos ('vinte e cinco por cento') confere autoridade empírica, exatidão factual e solidez comprobatória ao argumento exposto."
    ),
    # q33 - D
    (
        "Em 'A candidata ficou em primeiro lugar no concurso público', como se analisa o vocábulo 'primeiro'?",
        [
            "Substantivo comum com função de sujeito sintático simples.",
            "Numeral multiplicativo flexionado em grau superlativo relativo.",
            "Adjetivo relacional indicativo de procedência geográfica inicial.",
            "Numeral ordinal com função de determinante no sintagma nominal.",
            "Advérbio de tempo que modifica o verbo intransitivo ficar."
        ],
        "D",
        "'Primeiro' indica a posição ordenada de um ser em uma série sequencial, classificando-se como numeral ordinal e determinando 'lugar'."
    ),
    # q34 - E
    (
        "Considere o texto: 'Encontrei um relógio antigo no sótão. O relógio pertencia ao meu bisavô'. O que justifica a alternância de artigos?",
        [
            "A tentativa de criar ambiguidade intencional para prender a atenção do leitor.",
            "A substituição do sujeito oracional por uma oração coordenada sindética adversativa.",
            "A obediência a uma regra métrica poética de alternância entre sons abertos e fechados.",
            "A diferenciação entre objetos reais no presente e lembranças imaginárias no passado.",
            "O papel coesivo dos artigos: 'um' introduz referente novo e 'o' retoma elemento conhecido."
        ],
        "E",
        "Na coesão referencial anafórica, o artigo indefinido introduz uma entidade nova no universo do discurso ('um relógio'), enquanto o definido retoma o referente já compartilhado ('o relógio')."
    ),
    # q35 - A
    (
        "Na oração 'Ela estava meio tonta após a longa caminhada sob o sol forte', qual regra gramatical justifica a invariabilidade de 'meio'?",
        [
            "Atua como advérbio modificador de um adjetivo, classe essencialmente invariável.",
            "Funciona como pronome indefinido neutro em função predicativa circunstancial.",
            "Sofreu síncope fonética que impediu a concordância com o substantivo sujeito.",
            "Cometeu desvio da norma culta, devendo concordar obrigatoriamente como meia tonta.",
            "Trata-se de um numeral ordinal com regência preposicional oculta no predicado."
        ],
        "A",
        "Quando modifica adjetivos no sentido de 'um pouco' ou 'parcialmente', 'meio' é advérbio e, como tal, permanece rigorosamente invariável ('meio tonta')."
    ),
    # q36 - C
    (
        "Qual é o plural adequado da locução 'salário-família' quando empregada em documentos trabalhistas?",
        [
            "Salários-famílias exclusivamente.",
            "Os salário-família apenas.",
            "Salários-família (ou salários-famílias).",
            "Salário-famílias compulsoriamente.",
            "Salários-família sem possibilidade de flexão dupla."
        ],
        "C",
        "Por ser composto de substantivo + substantivo especificador, a regra clássica prescreve a flexão do primeiro ('salários-família'), sendo também admitida pela gramática normativa moderna a flexão de ambos ('salários-famílias')."
    ),
    # q37 - D
    (
        "Considere a sentença: 'Ouviram-se vários ais durante a manifestação dolorosa'. Como se analisa morfossintaticamente o termo 'ais'?",
        [
            "Interjeição que manteve sua natureza expressiva sem qualquer mutação de classe.",
            "Substantivo biforme primitivo do gênero feminino na norma culta contemporânea.",
            "Onomatopeia que opera como predicativo do objeto direto do verbo ouvir.",
            "Substantivo derivado por derivação imprópria a partir de uma interjeição.",
            "Numeral fracionário que quantifica o sentimento expresso pelos manifestantes."
        ],
        "D",
        "A interjeição de dor 'ai' foi precedida pelo determinante 'vários' e recebeu desinência plural (-s), operando-se derivação imprópria com conversão em substantivo."
    ),
    # q38 - E
    (
        "Em qual das alternativas a concordância do adjetivo composto está em perfeita harmonia com o padrão culto?",
        [
            "Ela usava sapatos marrons-claros no casamento.",
            "Comprei dois ternos cinzas-escuros na liquidação.",
            "Eles debateram questões econômicas-sociais complexas.",
            "As camisas eram amarelo-canários e chamavam a atenção.",
            "Adquirimos tecidos azul-marinho para confeccionar os uniformes."
        ],
        "E",
        "'Azul-marinho' e 'azul-celeste' são locuções adjetivas de cor universalmente invariáveis em gênero e número: tecidos azul-marinho."
    ),
    # q39 - A
    (
        "Ao examinar a locução 'pés de moleque', qual regra comanda a flexão de plural de substantivos compostos unidos por preposição?",
        [
            "Flexiona-se unicamente o primeiro elemento: pés de moleque.",
            "Flexiona-se unicamente o último elemento: pé de moleques.",
            "Flexionam-se ambos os substantivos: pés de moleques.",
            "O conjunto é invariável por referir-se a doce tradicional popular.",
            "A preposição transforma todo o composto em advérbio de modo alimentar."
        ],
        "A",
        "Substantivos compostos formados por termos unidos por preposição flexionam apenas o primeiro elemento: pés de moleque, mulas sem cabeça, copos de leite."
    ),
    # q40 - B
    (
        "No fragmento 'A decisão governamental causou protestos na capital', que relação sintático-semântica existe entre 'decisão' e 'governamental'?",
        [
            "O substantivo restringe uma oração subordinada adjetiva explicativa implícita.",
            "O adjetivo relacional substitui a locução 'do governo', indicando o agente da decisão.",
            "O substantivo abstrato atua como predicativo do objeto da oração principal.",
            "O adjetivo qualificativo expressa o julgamento emocional do jornalista redator.",
            "Ambos os termos compõem um predicado verbo-nominal de reciprocidade passiva."
        ],
        "B",
        "'Governamental' é adjetivo relacional correspondente à locução adjetiva 'do governo', desempenhando a função semântica de agente do processo nominalizado ('a decisão do governo')."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Em um manifesto científico sobre mudanças climáticas, lê-se: 'A crise hídrica global exige soluções sustentáveis imediatas'. Analise a morfossintaxe e o valor semântico dos adjetivos 'hídrica' e 'sustentáveis':",
        [
            "Ambos são qualificativos que expressam avaliação emocional do autor do texto.",
            "'Hídrica' é adjetivo qualificativo flexionado e 'sustentáveis' é adjetivo relacional fixo.",
            "Ambos são adjetivos relacionais que não admitem variação de grau superlativo.",
            "'Hídrica' é relacional (relativo à água, delimita a área) e 'sustentáveis' é qualificativo (atribui propriedade valorativa).",
            "Nenhum dos termos atua como modificador nominal no sintagma em que ocorrem."
        ],
        "D",
        "- **Etapa 1:** Analisar 'hídrica': deriva de 'hidro' (água), categoriza a natureza da crise (relacional: não aceita intensificação como 'crise hidriquíssima' nem anteposição como 'hídrica crise').\n- **Etapa 2:** Analisar 'sustentáveis': expressa uma propriedade qualitativa atribuída às soluções (qualificativo: aceita intensificação como 'soluções altamente sustentáveis' e graduação comparativa)."
    ),
    # q42 - E
    (
        "Considere o texto literário: 'O homem grande cruzou a praça deserta sob a chuva torrencial. Anos depois, todos reconheceriam nele um grande homem'. Qual análise explica a transformação semântico-estilística gerada pela mobilidade do adjetivo 'grande'?",
        [
            "O autor cometeu uma repetição viciosa de vocabulário que empobrece o valor literário da narrativa.",
            "Em ambas as posições, o termo preserva com exatidão a denotação de envergadura física corporal.",
            "A anteposição transformou o vocábulo em substantivo comum de dois gêneros no predicado.",
            "A posposição em 'homem grande' tem valor conotativo e a anteposição em 'grande homem' tem valor denotativo.",
            "Em 'homem grande' o adjetivo é descritivo/dimensional (estatura); em 'grande homem' torna-se avaliativo/estimativo (nobreza, estatura moral)."
        ],
        "E",
        "- **Etapa 1:** Avaliar 'homem grande': a posposição ao substantivo mantém a leitura denotativa, objetiva e dimensional, indicando indivíduo de porte físico elevado ou corpulento.\n- **Etapa 2:** Avaliar 'grande homem': a anteposição opera um deslizamento semântico para a dimensão estimativa e social, conotando notoriedade, grandeza moral, sabedoria e admiração pública."
    ),
    # q43 - A
    (
        "Em um relatório de auditoria fiscal sobre empresas multinacionais, o auditor escreveu: 'Foram apreendidos duzentos gramas de documentos fiscais e analisadas as propostas sócio-político-econômicas das filiais'. Como a norma culta avalia a flexão das expressões em destaque?",
        [
            "Ambas estão perfeitamente corretas: 'grama' de peso é masculino (duzentos) e nos compostos triplos só o último adjetivo flexiona.",
            "Houve erro na primeira expressão, pois unidade de papelaria exige concordância no feminino (duzentas gramas).",
            "Houve erro na segunda expressão, pois todos os três adjetivos deveriam concordar com o substantivo propostas.",
            "Ambas contêm desvios graves de concordância nominal previstos pela reforma ortográfica de 1990.",
            "A primeira expressão é masculina por atração fonética e a segunda deveria estar no singular genérico."
        ],
        "A",
        "- **Etapa 1:** A unidade de medida de massa 'o grama' é palavra masculina, exigindo determinante masculino ('duzentos gramas de documentos').\n- **Etapa 2:** Em adjetivos compostos encadeados (mesmo com três ou mais elementos), apenas o último constituinte recebe as marcas de gênero e número ('propostas sócio-político-econômicas'). Estrutura impecável."
    ),
    # q44 - B
    (
        "Considere a estrofe de Carlos Drummond de Andrade: 'Havia uma pedra no meio do caminho / No meio do caminho havia uma pedra / Nunca me esquecerei desse acontecimento'. Analise a função sintático-discursiva do substantivo 'pedra' e da locução 'no meio do caminho':",
        [
            "'Pedra' é predicativo do sujeito composto e a locução atua como adjunto adnominal restritivo.",
            "'Pedra' atua como objeto direto do verbo impessoal haver, e a locução opera como adjunto adverbial de lugar com forte densidade metafórica.",
            "'Pedra' é sujeito paciente da voz passiva pronominal e a locução é complemento nominal de caminho.",
            "'Pedra' atua como vocativo lírico e a locução funciona como agente da passiva desinencial.",
            "'Pedra' é aposto enumerativo de acontecimento e a locução expressa modo de locomoção."
        ],
        "B",
        "- **Etapa 1:** O verbo 'haver' no sentido de existir é impessoal e transitivo direto; logo, o sintagma nominal 'uma pedra' cumpre a função sintática de objeto direto.\n- **Etapa 2:** A locução 'no meio do caminho' atua sintaticamente como adjunto adverbial de lugar e, no plano metafórico do poema, corporifica os obstáculos existenciais incontornáveis da condição humana."
    ),
    # q45 - C
    (
        "Em um debate judicial, o promotor declarou: 'A ré alegou insanidade mental, mas a perícia constatou que a vítima era um indivíduo lúcido e plenamente capaz'. Sob a classificação de gênero, como se tipificam os substantivos 'vítima' e 'indivíduo'?",
        [
            "São substantivos comuns de dois gêneros, pois podem alternar de artigo conforme o sexo dos envolvidos.",
            "São substantivos epicenos, pois designam seres humanos com marcação suplementar de macho e fêmea.",
            "São substantivos sobrecomuns, pois possuem gênero gramatical único (feminino e masculino, respectivamente), aplicável a qualquer sexo.",
            "São substantivos biformes heterônimos, pois derivam de étimos arcaicos de classes gramaticais opostas.",
            "São substantivos coletivos institucionais que englobam a sociedade civil e os réus em processo penal."
        ],
        "C",
        "- **Etapa 1:** Identificar a gramaticalidade dos termos: 'a vítima' é substantivo feminino imutável; 'o indivíduo' é substantivo masculino imutável.\n- **Etapa 2:** Constatar que, mesmo se referindo a uma mulher, diz-se 'o indivíduo' (não existe 'a indivídua' na norma culta), e mesmo referindo-se a um homem, diz-se 'a vítima'. São casos clássicos de substantivos sobrecomuns."
    ),
    # q46 - E
    (
        "Observe a construção discursiva do artigo científico: 'O pesquisador observou uma anomalia térmica. A anomalia, porém, não alterou os resultados globais'. Como a teoria da coerência e coesão textual explica a função dos artigos empregados?",
        [
            "O artigo indefinido introduz uma incerteza metodológica que invalida a hipótese do cientista.",
            "O artigo definido substitui a oração principal por uma estrutura nominal desprovida de verbo.",
            "Ambos os artigos funcionam como pronomes demonstrativos anafóricos de valor distributivo causal.",
            "A troca do artigo visa exclusivamente atender a uma exigência estilística contra a repetição léxica.",
            "O artigo indefinido introduz um elemento novo no universo textual; o artigo definido retoma o mesmo elemento agora como dado compartilhado."
        ],
        "E",
        "- **Etapa 1:** No primeiro enunciado, 'uma anomalia' apresenta ao leitor um fato inédito no discurso (função catafórica/apresentadora do artigo indefinido).\n- **Etapa 2:** No segundo período, 'A anomalia' retoma anaforicamente a entidade já introduzida, marcando-a como elemento compartilhado e assegurando a progressão temática coesa do texto."
    ),
    # q47 - A
    (
        "Em um contrato de locação imobiliária, consta a seguinte cláusula: 'O locatário arcará com as despesas relativas aos bens semi-novos e aos materiais azul-turquesa do imóvel'. Sob o prisma da norma culta, como se avalia a grafia e a flexão desses termos?",
        [
            "Ambos apresentam desvios: 'seminovos' deve ser grafado sem hífen e 'azul-turquesa' deve ficar invariável por conter substantivo na base.",
            "Estão perfeitamente redigidos, respeitando integralmente o Acordo Ortográfico e as regras de flexão adjetiva.",
            "O primeiro termo deveria estar hifenizado como 'semi-novos' e o segundo flexionado como 'azuis-turquesas'.",
            "O primeiro termo está correto com hífen e o segundo comete erro ao não flexionar o gênero feminino.",
            "O prefixo semi- exige hífen antes de qualquer consoante e os adjetivos de cores nunca aceitam flexão."
        ],
        "A",
        "- **Etapa 1:** Pelo Acordo Ortográfico, o prefixo 'semi-' só se une com hífen quando o segundo elemento inicia por 'h' ou 'i'; diante de 'n', junta-se diretamente sem hífen: 'seminovos'.\n- **Etapa 2:** Em 'azul-turquesa', o segundo elemento ('turquesa') é um substantivo que designa uma pedra/mineral; por essa razão, o adjetivo composto de cor fica rigorosamente invariável ('materiais azul-turquesa')."
    ),
    # q48 - B
    (
        "Considere as seguintes frases extraídas de reportagens: I. 'O governo adquiriu novos navios-aeródromo para patrulhamento'; II. 'As equipes promoveram debates-relâmpago sobre a crise'. Qual critério fundamenta a flexão de apenas um dos termos nesses substantivos compostos?",
        [
            "O segundo elemento de cada composto pertence à classe das palavras invariáveis por derivação regressiva.",
            "O segundo substantivo funciona como determinante limitador ou especificador do primeiro, aceitando a flexão restrita ao núcleo.",
            "Trata-se de vocábulos que perderam a capacidade de concordância plural por serem de origem estrangeira recente.",
            "A presença do hífen impede a passagem do morfema de número para o segundo constituinte do par nominal.",
            "O primeiro termo é um prefixo erudito greco-latino que atrai a desinência número-pessoal da oração."
        ],
        "B",
        "- **Etapa 1:** Analisar a relação entre os constituintes: em 'navios-aeródromo' (navio que funciona como aeródromo) e 'debates-relâmpago' (debates que têm a rapidez de um relâmpago), o segundo substantivo atua como especificador analógico ou finalístico do primeiro.\n- **Etapa 2:** A tradição gramatical estabelece que, nessa estrutura delimitadora, flexiona-se preferencialmente apenas o primeiro termo ('navios-aeródromo', 'debates-relâmpago')."
    ),
    # q49 - C
    (
        "No conto 'A Cartomante', de Machado de Assis, lê-se: 'Camilo ria-se de tudo; achava as predições da cartomante um simples disparate'. Analise o valor semântico e a função sintática do segmento 'um simples disparate':",
        [
            "Atua como sujeito simples de uma oração subordinada reduzida de gerúndio no passado.",
            "Funciona como objeto indireto pleonástico regido pela preposição acidental presente no verbo rir.",
            "Desempenha a função de predicativo do objeto direto 'as predições da cartomante', com o adjetivo 'simples' anteposto em sentido depreciativo.",
            "Opera como aposto explicativo do sujeito Camilo, qualificando sua conduta cética diante do destino.",
            "Constitui um adjunto adverbial de modo que modula a intensidade da gargalhada do protagonista."
        ],
        "C",
        "- **Etapa 1:** O verbo 'achar' atua como transitivo direto acompanhado de predicativo do objeto: 'achava [objeto: as predições da cartomante] [predicativo do objeto: um simples disparate]'.\n- **Etapa 2:** O adjetivo 'simples', anteposto a 'disparate', assume conotação valorativa e depreciativa (mero, desprovido de qualquer substância ou importância), expressando o desprezo inicial de Camilo pela adivinhação."
    ),
    # q50 - D
    (
        "Considere os enunciados: I. 'Encontramos um guarda-noturno vigilante'; II. 'Compramos um sofá-cama confortável'. Se pluralizarmos ambas as frases, quais formas resultarão em obediência estrita às normas de concordância?",
        [
            "Guardas-noturno e sofás-camas.",
            "Guarda-noturnos e sofá-camas.",
            "Guarda-noturnos e sofás-cama.",
            "Guardas-noturnos e sofás-cama (ou sofás-camas).",
            "Guardas-noturno e sofá-cama."
        ],
        "D",
        "- **Etapa 1:** Em 'guarda-noturno' temos substantivo + adjetivo; ambos flexionam obrigatoriamente: 'guardas-noturnos'.\n- **Etapa 2:** Em 'sofá-cama' temos substantivo + substantivo delimitador (sofá que serve de cama); flexiona-se preferencialmente o primeiro ('sofás-cama'), admitindo-se também na norma culta 'sofás-camas'. A alternativa D reflete com exatidão a doutrina gramatical."
    ),
    # q51 - A
    (
        "Em um ensaio de sociologia urbana, afirma-se: 'O crescimento vertiginoso das cidades invisibilizou os sem-teto e os sem-terra'. Qual explicação morfológica justifica a ausência de desinência de plural no final desses vocábulos compostos?",
        [
            "São compostos formados por preposição ('sem') e substantivo; a invariabilidade do primeiro termo e a estrutura fixa mantêm a forma idêntica no singular e no plural.",
            "São vocábulos derivados por parassíntese que perderam as vogais temáticas por aférese histórica.",
            "Cometem um desvio sintático comum, devendo ser grafados obrigatoriamente como sem-tetos e sem-terras.",
            "Trata-se de locuções adjetivas estrangeiras que não aceitam concordância na língua portuguesa.",
            "A presença do artigo definido 'os' bloqueia automaticamente qualquer desinência de plural em substantivos concretos."
        ],
        "A",
        "- **Etapa 1:** Identificar a morfologia dos compostos: 'sem' (preposição invariável) + 'teto'/'terra' (substantivo singular).\n- **Etapa 2:** Substantivos compostos formados por frase preposicionada substantivada ('sem-teto', 'sem-terra', 'sem-vergonha') permanecem formalmente invariáveis no plural, sendo a marcação de número desempenhada pelos determinantes ('os sem-teto', 'os sem-terra')."
    ),
    # q52 - B
    (
        "Considere o período: 'A comissão examinou as diretrizes técnico-administrativas da nova política educacional'. Por qual razão o primeiro elemento do adjetivo composto permanece invariável?",
        [
            "Porque 'técnico' atua como advérbio modalizador independente no interior do composto.",
            "Porque nos adjetivos compostos apenas o último elemento assume a flexão de gênero e número para concordar com o substantivo.",
            "Porque o hífen anula a flexão de quaisquer palavras que possuam mais de três sílabas métricas.",
            "Porque o vocábulo 'técnico' sofreu apócope da terminação feminina por imposição eufônica.",
            "Porque se trata de um caso de substantivação imprópria no qual a concordância é facultativa."
        ],
        "B",
        "- **Etapa 1:** A regra geral dos adjetivos compostos (formados por adjetivo + adjetivo) estipula que a concordância se realiza unicamente no último elemento do par.\n- **Etapa 2:** Assim, em 'diretrizes técnico-administrativas', o termo 'técnico' mantém a forma reduzida neutra/masculina singular, enquanto 'administrativas' flexiona no feminino plural para concordar com 'diretrizes'."
    ),
    # q53 - C
    (
        "Em um poema moderno, lê-se: 'O silêncio era tanto que se podia ouvir o azul do entardecer'. Qual fenômeno morfossintático e qual figura de linguagem operam conjuntamente na expressão 'o azul'?",
        [
            "Derivação regressiva deverbal acompanhada de antítese poética.",
            "Hibridismo de radical grego com elipse de termo preposicionado.",
            "Derivação imprópria (substantivação do adjetivo pelo artigo) combinada com sinestesia (ouvir a cor azul).",
            "Abreviação vocabular coloquial associada a uma prosopopeia mitológica.",
            "Composição por aglutinação tonal articulada a um pleonasmo vicioso."
        ],
        "C",
        "- **Etapa 1:** Morfossintaxe: o adjetivo de cor 'azul' foi substantivado pela anteposição do artigo definido 'o', configurando derivação imprópria.\n- **Etapa 2:** Semântica e estilística: a associação sensorial entre o sentido da audição ('ouvir') e o sentido da visão ('o azul') constrói uma expressiva sinestesia lírica."
    ),
    # q54 - D
    (
        "Na oração 'Vossa Excelência designou dois ilustres juízes para a auditoria dos autos', qual análise classifica adequadamente o comportamento dos elementos nominais 'dois', 'ilustres' e 'juízes'?",
        [
            "'Dois' é adjetivo relacional; 'ilustres' é pronome adjetivo; 'juízes' é sobrecomum.",
            "'Dois' é substantivo cardinal; 'ilustres' é advérbio de modo; 'juízes' é epiceno.",
            "'Dois' é numeral ordinal; 'ilustres' é adjetivo relacional; 'juízes' é comum de dois gêneros.",
            "'Dois' é numeral cardinal quantificador; 'ilustres' é adjetivo qualificativo avaliativo; 'juízes' é o substantivo núcleo do sintagma.",
            "Todos os três elementos constituem adjetivos compostos que atuam como predicativos do sujeito."
        ],
        "D",
        "- **Etapa 1:** No sintagma nominal 'dois ilustres juízes', o substantivo 'juízes' atua como núcleo sintático.\n- **Etapa 2:** 'Dois' atua como determinante numeral cardinal (quantificação exata) e 'ilustres' opera como adjetivo qualificativo (atribuição laudatória/avaliativa de qualidade), ambos concordando em número e gênero com o núcleo."
    ),
    # q55 - E
    (
        "Considere os substantivos 'o moral' e 'a moral'. Em qual das frases o emprego de cada termo respeita integralmente o padrão culto da língua?",
        [
            "O comandante elevou a moral da tropa antes do ataque; o filósofo questionou o moral burguesa.",
            "A soldado manteve o moral elevada durante todo o cerco militar na floresta densa.",
            "Ambas as palavras significam rigorosamente a mesma coisa e seu gênero é intercambiável.",
            "O moral da história comoveu os jurados; a moral das tropas estava abalado pelas baixas.",
            "O comandante elevou o moral dos soldados para a batalha; o filósofo investigou os fundamentos da moral humana."
        ],
        "E",
        "- **Etapa 1:** 'O moral' (masculino) significa o estado de ânimo, a disposição psicológica, a autoconfiança ou o brio ('elevar o moral dos soldados').\n- **Etapa 2:** 'A moral' (feminino) refere-se ao conjunto de regras de conduta ética, princípios de retidão ou a lição conclusiva de uma narrativa ('a moral humana', 'a moral da fábula'). A alternativa E aplica com perfeição essa distinção semântica."
    ),
    # q56 - B
    (
        "Em um anúncio de imobiliária de alto padrão, destaca-se: 'Residências exclusivas com acabamento de primeira linha'. Se o corretor optar por transformar a locução adjetiva 'de primeira linha' em um único adjetivo equivalente, qual substituição preserva a precisão morfossintática?",
        [
            "Acabamento primeiramente concebido.",
            "Acabamento primoroso (ou de primeira qualidade).",
            "Acabamento primeiralizado por arquitetos.",
            "Acabamento primeiro-linearizado.",
            "Acabamento em primeiro lugar quantitativo."
        ],
        "B",
        "- **Etapa 1:** A locução adjetiva 'de primeira linha' expressa excelência qualitativa, primor ou acabamento superior.\n- **Etapa 2:** A conversão morfossintática em adjetivo qualificativo equivalente resulta em 'acabamento primoroso' ou 'acabamento sofisticado', preservando plenamente a elegância e a intenção persuasiva do anúncio."
    ),
    # q57 - C
    (
        "Ao ler a passagem bíblica 'Os últimos serão os primeiros', qual análise descreve com rigor a classe e o papel sintático dos vocábulos 'últimos' e 'primeiros'?",
        [
            "Permanecem como numerais ordinais puros que desempenham papel de advérbios de tempo.",
            "São adjetivos relacionais que funcionam como complementos nominais do verbo ser.",
            "São numerais ordinais substantivados pela anteposição do artigo, funcionando como sujeito e predicativo do sujeito.",
            "São substantivos próprios que designam categorias teológicas do apocalipse arcaico.",
            "Trata-se de pronomes demonstrativos neutros com valor de interjeição apassivadora."
        ],
        "C",
        "- **Etapa 1:** Os vocábulos 'últimos' e 'primeiros' têm origem na classe dos numerais ordinais (posição sequencial).\n- **Etapa 2:** A presença dos artigos definidos 'Os últimos' e 'os primeiros' opera sua substantivação (derivação imprópria): 'Os últimos' atua como sujeito sintático e 'os primeiros' desempenha o papel de predicativo do sujeito na oração copulativa."
    ),
    # q58 - D
    (
        "Considere o emprego da expressão 'alto-falante'. Por qual fundamento gramatical o plural dessa palavra é exclusivamente 'alto-falantes'?",
        [
            "Porque 'alto' é um adjetivo qualificativo que cometeu uma exceção na concordância.",
            "Porque o hífen obriga a flexão apenas do termo final em compostos sonoros.",
            "Porque se trata de um neologismo técnico que não segue as regras do português tradicional.",
            "Porque 'alto' atua como advérbio (falar alto = palavra invariável) e 'falante' é substantivo flexionado.",
            "Porque ambos os termos são verbos no particípio que não aceitam pluralização mútua."
        ],
        "D",
        "- **Etapa 1:** No composto 'alto-falante', 'alto' não qualifica tamanho físico, mas o modo e a intensidade sonora da emissão da voz (equivale a 'falar em tom alto', portanto advérbio invariável).\n- **Etapa 2:** 'Falante' é o elemento substantivo/adjetivo que recebe a flexão plural. Palavra invariável + palavra variável: apenas a variável se flexiona, resultando em 'alto-falantes'."
    ),
    # q59 - E
    (
        "Em um discurso de paraninfo universitário, o professor afirma: 'Vocês viveram três anos de formação intensa; estes anos marcarão para sempre suas trajetórias'. Sob a ótica da coesão referencial, qual é o papel desempenhado pelo pronome adjetivo demonstrativo 'estes' articulado ao substantivo 'anos'?",
        [
            "Funciona como mecanismo catafórico que antecipa um conceito ainda não mencionado.",
            "Comete erro gramatical de concordância, devendo ser substituído pelo pronome aqueles.",
            "Opera a substantivação imprópria do substantivo temporal anos na estrutura do período.",
            "Elimina a coesão textual ao introduzir um referente ambíguo no encerramento da fala.",
            "Opera a coesão anafórica, retomando o referente temporal recém-enunciado de forma precisa e coesa."
        ],
        "E",
        "- **Etapa 1:** O pronome demonstrativo 'estes' atua como pronome adjetivo determinante, modificando o substantivo núcleo 'anos'.\n- **Etapa 2:** No eixo da coesão textual referencial, 'estes anos' retoma anaforicamente o segmento temporal imediatamente antecedente ('três anos de formação intensa'), consolidando a progressão e a continuidade temática do discurso."
    ),
    # q60 - A
    (
        "Considere a concordância do adjetivo com múltiplos substantivos na frase: 'O governo anunciou investimento e reforma tributária urgentes'. Como a gramática normativa justifica a forma flexionada do adjetivo 'urgentes'?",
        [
            "Concorda em gênero e número com a totalidade dos substantivos no plural masculino (regra geral da soma).",
            "Concorda exclusivamente por atração com o substantivo feminino mais próximo (reforma tributária).",
            "Comete desvio de concordância, devendo permanecer no singular masculino urgente.",
            "Trata-se de uma concordância ideológica (silepse de número) restrita à linguagem poética.",
            "O adjetivo anteposto deveria flexionar compulsoriamente no singular feminino por ser relacional."
        ],
        "A",
        "- **Etapa 1:** Na presença de dois ou mais substantivos de gêneros diferentes ('investimento' = masculino; 'reforma' = feminino) seguidos por adjetivo, a regra geral estabelece que o adjetivo concorde no plural com a totalidade dos núcleos.\n- **Etapa 2:** Havendo a concorrência entre masculino e feminino, o gênero masculino prevalece no plural ('investimento e reforma urgentes'), garantindo a abrangência qualificativa sobre ambos os substantivos."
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
print(f"Distribuição de Gabarito Cap 06: {contagem}")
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
linhas.append('objeto_de_conhecimento: "Morfossintaxe Nominal: Substantivo, Adjetivo, Artigo e Numeral nos Textos Reais"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Morfossintaxe Nominal: Substantivo, Adjetivo, Artigo e Numeral nos Textos Reais")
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
linhas.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. *Ler e Compreender os Sentidos do Texto*. 3. ed. São Paulo: Contexto, 2015.")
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
    print(f"\n🏆 SUCESSO: Capítulo 06 100% Validado e Salvo em {caminho_final}")
else:
    print(f"\n❌ ERRO: Falha na validação do Capítulo 06 (Exit Code {res.returncode})")
    sys.exit(1)

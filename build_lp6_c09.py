# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Língua Portuguesa - 6º Ano - Capítulo 09
Objeto: Sintaxe I: Frase, Oração e Período (Simples e Composto) e Introdução aos Sintagmas
Total: 60 questões (20 B, 20 I, 20 D)
Gabarito balanceado: 12 A, 12 B, 12 C, 12 D, 12 E
"""
import os

TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
TARGET = r"content/fundamental-2/6-ano/lingua-portuguesa/cap-09-sintaxe-frase-oracao-periodo/ebooks/ef06lp07-ef06lp08-periodo-simples-composto-exercicios.md"

GABARITO = [
    # 1-20 (Básicas: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
    # 21-40 (Intermediárias: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
    # 41-60 (Difíceis: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "6º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Sintaxe"
objeto_de_conhecimento: "Sintaxe I: Frase, Oração e Período (Simples e Composto) e Introdução aos Sintagmas"
habilidades: "EF06LP07, EF06LP08"
ebook_fonte: "ef06lp07-ef06lp08-periodo-simples-composto.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Sintaxe I: Frase, Oração e Período (Simples e Composto) e Introdução aos Sintagmas

## Nível Básico (Questões 01 a 20)
"""

    q_data = [
        # Q01 (A)
        (
            "O que define o conceito gramatical de frase em nossa língua?",
            [
                "Todo enunciado linguístico que possui sentido completo em uma situação comunicativa.",
                "Qualquer conjunto de palavras que contenha obrigatoriamente três verbos no pretérito.",
                "Uma lista alfabética de nomes de cidades brasileiras.",
                "Um parágrafo longo que termina exclusivamente com ponto e vírgula.",
                "A união de duas sílabas proparoxítonas sem vogal temática."
            ],
            "A frase é um enunciado de sentido completo capaz de estabelecer comunicação em determinado contexto."
        ),
        # Q02 (B)
        (
            "Em relação à presença de verbos, como se classifica a frase nominal?",
            [
                "Frase que possui dois verbos transitivos diretos.",
                "Frase que é construída sem nenhum verbo, apoiando-se em nomes para produzir sentido.",
                "Enunciado que possui apenas verbos no infinitivo impessoal.",
                "Período composto formado por três orações coordenadas.",
                "Frase que não pode ter ponto de exclamação na escrita."
            ],
            "A frase nominal não possui verbo (ex.: 'Silêncio!', 'Que belo dia!', 'Fogo!')."
        ),
        # Q03 (C)
        (
            "Qual das opções a seguir exemplifica o uso de uma frase nominal pura?",
            [
                "O sol despontou no horizonte montanhoso.",
                "Nós lemos a crônica com muita atenção.",
                "Atenção redobrada na curva perigosa!",
                "Os estudantes resolveram os exercícios da prova.",
                "O vento soprava as folhas secas no quintal."
            ],
            "'Atenção redobrada na curva perigosa!' transmite mensagem completa sem a presença de nenhum verbo (frase nominal)."
        ),
        # Q04 (D)
        (
            "O que caracteriza formalmente uma oração na análise sintática?",
            [
                "A presença de rimas perfeitas entre o início e o fim do texto.",
                "O uso de pronomes possessivos em todas as frases.",
                "A ausência total de pontuação gráfica no período.",
                "Um enunciado estruturado e organizado em torno de um verbo ou locução verbal.",
                "Uma frase que só pode ter duas letras em cada palavra."
            ],
            "A oração é a unidade sintática que se articula obrigatoriamente ao redor de um verbo ou locução verbal."
        ),
        # Q05 (E)
        (
            "Como se define um período simples?",
            [
                "Aquele formado por mais de quatro orações coordenadas.",
                "Aquele que possui duas locuções verbais e nenhum substantivo.",
                "Aquele construído apenas por frases nominais curtas.",
                "Aquele que não possui sentido completo para o leitor.",
                "Aquele constituído por uma única oração, também chamada de oração absoluta."
            ],
            "O período simples é composto por apenas uma oração (uma só forma verbal ou locução verbal = oração absoluta)."
        ),
        # Q06 (B)
        (
            "O que caracteriza o período composto?",
            [
                "Ser formado por uma única palavra primitiva sem afixos.",
                "Ser constituído por duas ou mais orações, apresentando dois ou mais verbos ou locuções.",
                "Ser uma frase nominal longa sem verbos de ligação.",
                "Terminar obrigatoriamente com reticências em diálogos.",
                "Conter apenas adjetivos pátrios no predicado."
            ],
            "O período composto contém duas ou mais orações, contando-se a quantidade de orações pelo número de verbos/locuções."
        ),
        # Q07 (C)
        (
            "Na oração 'O talentoso cientista descobriu a fórmula', qual é o núcleo do Sintagma Nominal (SN) 'O talentoso cientista'?",
            [
                "O artigo O.",
                "O adjetivo talentoso.",
                "O substantivo cientista.",
                "O verbo descobriu.",
                "A palavra fórmula."
            ],
            "No sintagma nominal, o núcleo é o substantivo (ou pronome substantivo), em torno do qual se agrupam os determinantes."
        ),
        # Q08 (D)
        (
            "Em relação ao Sintagma Verbal (SV), qual elemento desempenha o papel de núcleo dessa estrutura?",
            [
                "O pronome demonstrativo que inicia a oração.",
                "O substantivo próprio que funciona como sujeito.",
                "O artigo indefinido singular.",
                "O verbo ou a locução verbal que expressa o processo central.",
                "O ponto-final que fecha o período."
            ],
            "O sintagma verbal tem como núcleo fundamental o verbo (ou locução verbal), que rege os complementos e adjuntos."
        ),
        # Q09 (E)
        (
            "Quantas orações encontramos no período: 'O atleta correu, saltou o obstáculo e comemorou a vitória'?",
            [
                "Apenas uma oração absoluta.",
                "Duas orações nominais.",
                "Quatro orações subordinadas.",
                "Nenhuma oração porque não há vírgula.",
                "Três orações, identificadas pelos três verbos: correu, saltou e comemorou."
            ],
            "Cada verbo ('correu', 'saltou', 'comemorou') estrutura uma oração, totalizando três orações no período composto."
        ),
        # Q10 (A)
        (
            "Em qual das alternativas encontramos uma frase interrogativa direta?",
            [
                "Você já terminou a leitura do livro indicado?",
                "Que dia maravilhoso e ensolarado na praia!",
                "Feche a porta com cuidado ao sair da sala.",
                "Espero que tudo dê certo na sua apresentação.",
                "Silêncio absoluto durante a realização do exame."
            ],
            "A frase interrogativa direta formula uma pergunta explícita, encerrada pelo ponto de interrogação."
        ),
        # Q11 (C)
        (
            "Como se classifica a frase 'Que susto inacreditável!' quanto à sua tipologia funcional?",
            [
                "Frase declarativa afirmativa neutra.",
                "Frase interrogativa indireta formal.",
                "Frase exclamativa, pois expressa uma emoção súbita com ponto de exclamação.",
                "Frase imperativa negativa de comando.",
                "Frase optativa que expressa um desejo futuro."
            ],
            "Frases exclamativas transmitem estados afetivos, admiração ou espanto, sendo pontuadas com ponto de exclamação."
        ),
        # Q12 (D)
        (
            "Na frase 'Deus te acompanhe nesta longa jornada!', temos um exemplo de frase:",
            [
                "Declarativa negativa.",
                "Interrogativa direta.",
                "Imperativa de ordem militar.",
                "Optativa, pois expressa formalmente um desejo sincero.",
                "Nominal sem nenhum sentido discursivo."
            ],
            "Frases optativas expressam votos ou desejos formulados pelo emissor (ex.: 'Deus te abençoe!', 'Bons ventos o levem!')."
        ),
        # Q13 (E)
        (
            "Qual das seguintes alternativas é um exemplo legítimo de período simples?",
            [
                "Ele acordou cedo e preparou o café da manhã.",
                "Quando cheguei ao colégio, o portão já estava fechado.",
                "Eles estudaram bastante, mas não passaram no teste.",
                "O menino correu porque viu o cachorro se aproximar.",
                "Os pássaros cantavam alegremente no topo da amendoeira."
            ],
            "A frase possui apenas um verbo ('cantavam'), configurando uma oração absoluta e um período simples."
        ),
        # Q14 (A)
        (
            "Na oração 'Mariana vai viajar amanhã cedo', a expressão 'vai viajar' atua como:",
            [
                "Locução verbal, funcionando sintaticamente como um único núcleo verbal.",
                "Duas orações separadas por preposição oculta.",
                "Frase nominal composta com dois substantivos.",
                "Sintagma nominal com adjetivo qualificativo.",
                "Conjunção coordenativa de tempo futuro."
            ],
            "A locução verbal (verbo auxiliar 'vai' + verbo principal 'viajar') conta como um único verbo para a contagem de orações."
        ),
        # Q15 (B)
        (
            "No período 'O sol brilhava no céu; os turistas caminhavam na areia', como as duas orações estão conectadas?",
            [
                "Por uma conjunção adversativa de oposição.",
                "Por coordenação assindética, separadas por ponto e vírgula sem conectivo.",
                "Por uma conjunção subordinada temporal.",
                "Por um pronome relativo que introduz adjetivo.",
                "Por um advérbio interrogativo de causa."
            ],
            "Orações assindéticas são unidas apenas pela pontuação (vírgula ou ponto e vírgula), sem conjunção conectiva."
        ),
        # Q16 (D)
        (
            "Identifique o conectivo coordenativo que expressa ideia de oposição ou contraste:",
            [
                "E.",
                "Portanto.",
                "Porque.",
                "Mas (ou porém, contudo).",
                "Assim."
            ],
            "'Mas', 'porém', 'contudo' e 'todavia' são conjunções coordenativas adversativas, indicando oposição de ideias."
        ),
        # Q17 (E)
        (
            "No período 'Ele estudou com afinco, logo obteve um excelente resultado', a palavra 'logo' expressa qual sentido?",
            [
                "Adição de tarefas escolares.",
                "Alternância entre duas opções.",
                "Explicação da causa do cansaço.",
                "Negação categórica dos fatos.",
                "Conclusão lógica decorrente da primeira oração (conjunção conclusiva)."
            ],
            "'Logo' atua como conjunção coordenativa conclusiva (equivale a 'portanto', 'por isso'), marcando a dedução lógica."
        ),
        # Q18 (A)
        (
            "Identifique a frase que exemplifica um período composto estruturado por coordenação aditiva:",
            [
                "A aluna revisou o texto e entregou a redação ao professor.",
                "Choveu muito, mas nós fomos ao cinema assim mesmo.",
                "Você prefere suco de laranja ou prefere limonada fresca?",
                "O menino chorou porque machucou o joelho no pátio.",
                "Eram cinco horas da tarde de um domingo ensolarado."
            ],
            "O conectivo 'e' soma duas ações verbais sucessivas ('revisou' + 'entregou'), caracterizando coordenação aditiva."
        ),
        # Q19 (B)
        (
            "Na oração 'Cuidado com o degrau molhado!', o que garante que ela seja considerada uma frase completa?",
            [
                "O fato de conter um verbo irregular oculto.",
                "O fato de possuir sentido completo e compreensível na situação comunicativa, mesmo sem verbo.",
                "A presença de um adjetivo pátrio de perigo.",
                "A separação das sílabas por hífen na escrita.",
                "A exigência de dois pontos no final do aviso."
            ],
            "Para ser frase, basta ter sentido comunicativo completo na situação de interação, não sendo obrigatório conter verbo."
        ),
        # Q20 (C)
        (
            "Como se classifica a frase 'Não fale alto durante a exibição do filme!' quanto ao seu propósito discursivo?",
            [
                "Frase declarativa de dúvida.",
                "Frase optativa com votos de saúde.",
                "Frase imperativa negativa, que expressa uma proibição ou instrução direta.",
                "Frase interrogativa indireta de cortesia.",
                "Frase nominal sem valor comunicativo."
            ],
            "A frase orienta o comportamento do receptor mediante uma interdição negativa direta (frase imperativa negativa)."
        ),
    ]

    q_data_int = [
        # Q21 (A)
        (
            "Analise o período: 'Embora o tempo estivesse nublado, os amigos foram ao parque e andaram de bicicleta'. Quantas orações compõem esse período?",
            [
                "Três orações, estruturadas pelos verbos 'estivesse', 'foram' e 'andaram'.",
                "Duas orações, pois foram e andaram contam como um só verbo.",
                "Apenas uma oração absoluta com adjuntos extensos.",
                "Quatro orações, pois nublado funciona como verbo.",
                "Nenhuma oração, pois se trata de uma frase nominal longa."
            ],
            "O período contém três núcleos verbais distintos ('estivesse', 'foram', 'andaram'), totalizando três orações."
        ),
        # Q22 (B)
        (
            "Considere o período: 'Aquele velho casarão da colina desabou durante o temporal da madrugada'. Como podemos segmentá-lo em seus dois grandes sintagmas?",
            [
                "SN: O temporal; SV: Aquele velho casarão desabou da colina.",
                "SN: 'Aquele velho casarão da colina'; SV: 'desabou durante o temporal da madrugada'.",
                "SN: Da madrugada; SV: Casarão desabou colina.",
                "SN: Aquele velho; SV: Casarão da colina desabou.",
                "O período não possui sintagmas porque é uma frase nominal."
            ],
            "O Sintagma Nominal (SN) é o sujeito expandido ('Aquele velho casarão da colina') e o Sintagma Verbal (SV) é o predicado ('desabou...')."
        ),
        # Q23 (C)
        (
            "Em uma crônica lemos: 'Silêncio. Um passo no corredor. A porta rangeu.'. Como o autor explora a alternância entre frases nominais e verbais?",
            [
                "Para confundir o leitor e impedir a identificação dos personagens.",
                "Para demonstrar que o narrador não sabe usar verbos no passado.",
                "As frases nominais criam suspense estático e expectativa; a frase verbal introduz a ação súbita com forte impacto.",
                "Para preencher as linhas da página com pontuações variadas.",
                "Para transformar o conto de suspense em uma receita culinária."
            ],
            "Frases nominais curtas intensificam a tensão e desaceleram a cena; a frase verbal subsequente deflagra a ação com impacto dramático."
        ),
        # Q24 (D)
        (
            "Observe as orações: 1. 'Ele não comeu a sobremesa'; 2. 'Nem tomou o suco de uva'. Qual relação de sentido o conectivo 'Nem' estabelece?",
            [
                "Oposição severa entre a comida e a bebida.",
                "Conclusão lógica de que ele estava satisfeito.",
                "Alternância entre almoçar e jantar na escola.",
                "Adição de duas ações com sentido negativo ('e não tomou').",
                "Explicação do motivo da recusa dos alimentos."
            ],
            "'Nem' equivale a 'e não', operando a adição de duas ideias ou fatos com polaridade negativa."
        ),
        # Q25 (E)
        (
            "No período 'O motorista parou o ônibus porque o sinal estava vermelho', qual é a função lógica da segunda oração?",
            [
                "Acrescentar uma ação simultânea de viagem.",
                "Indicar uma dúvida do motorista sobre a cor da luz.",
                "Apresentar uma oposição à parada do veículo.",
                "Expressar uma consequência futura da freada.",
                "Explicar a causa ou o motivo que determinou a parada do ônibus (oração explicativa/causal)."
            ],
            "A oração introduzida por 'porque' esclarece a razão ou motivo determinante da ação de parar o ônibus."
        ),
        # Q26 (B)
        (
            "Analise o enunciado: 'Ele ora lia o jornal, ora olhava pela janela do trem'. Que tipo de coordenação os termos 'ora... ora' constroem?",
            [
                "Coordenação adversativa de forte conflito.",
                "Coordenação alternativa, expressando alternância de ações no tempo.",
                "Coordenação conclusiva baseada em cálculo.",
                "Coordenação aditiva de dois fatos idênticos.",
                "Coordenação assindética sem nenhum conectivo."
            ],
            "O par correlativo 'ora... ora' introduz ideias que se alternam no comportamento do sujeito (coordenação alternativa)."
        ),
        # Q27 (C)
        (
            "Na oração 'Os médicos continuam pesquisando a cura da doença', a expressão 'continuam pesquisando' conta como quantas orações?",
            [
                "Duas orações, pois possui dois verbos conjugados.",
                "Três orações, incluindo o substantivo cura.",
                "Apenas uma oração, pois 'continuam pesquisando' é uma locução verbal que funciona como um único núcleo predicativo.",
                "Nenhuma oração, pois se trata de uma frase nominal.",
                "Quatro orações elípticas de medicina."
            ],
            "Locuções verbais contam como um único verbo para efeito de demarcação sintática, formando uma só oração."
        ),
        # Q28 (D)
        (
            "Considere a placa: 'Proibido fumar neste recinto fechado'. Como classificamos esse enunciado sintático?",
            [
                "Período composto por subordinação substantiva.",
                "Frase nominal pura sem nenhuma ação comunicada.",
                "Oração coordenada assindética com dois verbos.",
                "Frase verbal que constitui uma oração e um período simples com sentido de advertência.",
                "Frase optativa com votos de saúde pública."
            ],
            "Contém o verbo 'fumar' (no infinitivo), formando uma oração com mensagem completa de interdição (período simples)."
        ),
        # Q29 (E)
        (
            "No período 'O cientista explicou o experimento, porém ninguém compreendeu a fórmula', que efeito o conectivo 'porém' produz?",
            [
                "Soma duas ideias que se confirmam mutuamente.",
                "Indica que a fórmula foi inventada pelos alunos.",
                "Explica o motivo de o cientista ter viajado.",
                "Estabelece uma conclusão matemática irrefutável.",
                "Introduz uma quebra de expectativa ou contraste em relação à clareza esperada da explicação."
            ],
            "'Porém' é conjunção adversativa, contrapondo o esforço explicativo do cientista ao resultado frustrado da compreensão."
        ),
        # Q30 (A)
        (
            "Ao analisarmos o Sintagma Nominal 'Dois pequenos pássaros azuis', como se organiza a sua hierarquia interna?",
            [
                "O núcleo é 'pássaros', determinado pelo numeral 'Dois' e caracterizado pelos adjetivos 'pequenos' e 'azuis'.",
                "O núcleo é 'azuis', acompanhado por substantivos auxiliares.",
                "O núcleo é 'Dois', pois números mandam em todas as frases.",
                "Trata-se de um sintagma verbal com verbo elíptico na mata.",
                "Não possui núcleo porque é uma frase interrogativa."
            ],
            "No SN, o substantivo 'pássaros' é o núcleo que comanda a concordância de todos os adjuntos ao seu redor."
        ),
        # Q31 (C)
        (
            "Considere o período: 'O dia clareou, os pássaros cantaram, a cidade despertou'. Por que ele é classificado como coordenado assindético?",
            [
                "Porque possui conectivos aditivos e conclusivos em todas as partes.",
                "Porque contém apenas uma oração com três sujeitos compostos.",
                "Porque as três orações estão justapostas e separadas por vírgulas, sem nenhuma conjunção entre elas.",
                "Porque se trata de um texto poético sem pontuação formal.",
                "Porque todas as orações possuem verbos no modo subjuntivo."
            ],
            "A ausência de conjunções (síndetos) ligando as orações define a coordenação como assindética."
        ),
        # Q32 (D)
        (
            "Na oração 'Ela estava muito cansada, portanto decidiu dormir mais cedo', qual é o papel do conectivo 'portanto'?",
            [
                "Expressar uma dúvida sobre o horário do sono.",
                "Indicar uma oposição à sensação de cansaço.",
                "Adicionar uma nova tarefa ao dia de trabalho.",
                "Introduzir a conclusão natural decorrente do estado de cansaço físico.",
                "Explicar a causa que impediu a garota de adormecer."
            ],
            "'Portanto' introduz uma dedução ou desfecho lógico decorrente da constatação anterior (conjunção conclusiva)."
        ),
        # Q33 (E)
        (
            "Em relação ao período composto 'Venha depressa, pois a reunião vai começar', a palavra 'pois' exerce qual função semântica?",
            [
                "Expressa uma condição futura irrealizável.",
                "Indica uma contradição com a pressa do colega.",
                "Soma duas reuniões de negócios na mesma sala.",
                "Indica a consequência numérica do atraso.",
                "Introduz a justificativa ou explicação para o pedido de vir depressa."
            ],
            "'Pois' antecedido de vírgula funciona como conectivo explicativo, apresentando o motivo do comando imperativo."
        ),
        # Q34 (A)
        (
            "Na frase 'Choveu torrencialmente a noite toda', como se classifica esse período sintaticamente?",
            [
                "Período simples constituído por oração com verbo impessoal meteorológico.",
                "Período composto por duas orações subordinadas causais.",
                "Frase nominal que descreve uma tempestade no oceano.",
                "Oração coordenada assindética com sujeito indeterminado.",
                "Período composto por coordenação explicativa com vírgula."
            ],
            "Há apenas um verbo ('choveu'), que por exprimir fenômeno natural é impessoal, formando um período simples."
        ),
        # Q35 (B)
        (
            "Observe as duas orações: 'O garoto estudou muito' e 'O garoto tirou nota dez'. Como unilas em um período composto aditivo?",
            [
                "O garoto estudou muito, mas tirou nota dez.",
                "O garoto estudou muito e tirou nota dez.",
                "O garoto estudou muito porque tirou nota dez.",
                "O garoto estudou muito ou tirou nota dez.",
                "O garoto estudou muito caso tirasse nota dez."
            ],
            "A conjunção 'e' une as duas orações somando as ações em sequência harmoniosa (coordenação aditiva)."
        ),
        # Q36 (D)
        (
            "Assinale o enunciado cujo Sintagma Verbal (SV) é estruturado por uma locução verbal de tempo futuro:",
            [
                "Os estudantes resolveram todas as questões de matemática.",
                "O professor explicava as regras com serenidade na sala.",
                "A menina permaneceu calada durante toda a palestra.",
                "Nós vamos viajar para o campo no próximo feriado prolongado.",
                "Aquele casarão antigo necessita de reformas estruturais urgentes."
            ],
            "'Vamos viajar' é locução verbal que expressa o tempo futuro como núcleo do Sintagma Verbal da oração."
        ),
        # Q37 (E)
        (
            "Na oração 'Que dia radiante e acolhedor!', o que podemos afirmar sobre sua estrutura sintática?",
            [
                "É um período composto por duas orações coordenadas aditivas.",
                "É um período simples que possui verbo de ligação implícito.",
                "É uma frase verbal com sujeito indeterminado na praça.",
                "Trata-se de uma oração subordinada substantiva subjetiva.",
                "É uma frase nominal exclamativa, pois transmite sentido pleno sem possuir nenhum verbo estruturador."
            ],
            "A frase expressa deslumbramento sem apoiar-se em verbo, configurando frase nominal exclamativa."
        ),
        # Q38 (A)
        (
            "No período 'Não coma com pressa, que você pode engasgar', a palavra 'que' equivale a qual outro conectivo?",
            [
                "Equivale a 'porque' (ou 'pois'), introduzindo uma explicação justificadora do conselho.",
                "Equivale a 'mas', introduzindo uma oposição radical.",
                "Equivale a 'portanto', deduzindo uma conclusão matemática.",
                "Equivale a 'embora', estabelecendo uma concessão fraca.",
                "Equivale a 'se', formulando uma hipótese duvidosa."
            ],
            "Após frases imperativas, a conjunção 'que' funciona com valor explicativo (equivale a 'porque' ou 'pois')."
        ),
        # Q39 (B)
        (
            "Considere o período: 'Ele era talentoso, contudo faltava-lhe disciplina nos treinos'. Que ideia o conectivo 'contudo' introduz?",
            [
                "Adição de qualidades esportivas do atleta.",
                "Ressalva, contraste ou oposição em relação ao talento destacado na oração anterior.",
                "Explicação biológica sobre a fadiga muscular.",
                "Conclusão de que o atleta ganhou muitas medalhas.",
                "Alternância de horários de treino na academia."
            ],
            "'Contudo' é conjunção adversativa que aponta uma ressalva ou obstáculo em contraponto à primeira afirmação."
        ),
        # Q40 (C)
        (
            "Na frase 'Fogo! Corram todos para a saída de emergência!', como se classificam os dois enunciados consecutivos?",
            [
                "Dois períodos compostos por subordinação temporal.",
                "Duas frases nominais curtas sem nenhum verbo de ação.",
                "O primeiro é uma frase nominal ('Fogo!') e o segundo é uma frase verbal com verbo no imperativo ('Corram...').",
                "Duas orações optativas com votos de segurança pessoal.",
                "Dois períodos simples sem pontuação exclamativa."
            ],
            "'Fogo!' não tem verbo (frase nominal de alarme); 'Corram todos...' organiza-se pelo verbo no imperativo (frase verbal)."
        ),
    ]

    q_data_dif = [
        # Q41 (A)
        (
            "Analise o período: 'O vento uivava nas frestas da janela, a chuva fustigava as vidraças e o velho capitão permanecia imóvel'. Como se articulam as orações quanto à sintaxe e aos efeitos de sentido?",
            [
                "Três orações coordenadas (as duas primeiras assindéticas e a última sindética aditiva) que constroem uma atmosfera descritiva de tensão contínua.",
                "Duas orações subordinadas que anulam a ação do sujeito principal.",
                "Um período simples extenso com três adjuntos adverbiais compostos.",
                "Quatro frases nominais que descrevem uma tempestade no oceano Pacífico.",
                "Oração subordinada substantiva subjetiva sem sujeito definido."
            ],
            "Alternativa (A).",
            "Identificar os três verbos: 'uivava', 'fustigava' e 'permanecia', que estruturam três orações coordenadas.",
            "Constatar que a vírgula une as duas primeiras sem conectivo (assíndeto) e o 'e' liga a última (polissíndeto aditivo), criando ritmo dramático."
        ),
        # Q42 (B)
        (
            "Considere o trecho de um romance: 'Luzes apagadas. O silêncio era total. Ninguém respirava.'. Qual análise estética e estrutural explica a força expressiva dessa sequência?",
            [
                "O trecho comete uma falha sintática por misturar frases com e sem verbo.",
                "A abertura em frase nominal ('Luzes apagadas') cria o cenário estático imediato; em seguida, os períodos simples verbais aceleram a percepção de suspense.",
                "Todas as orações estão incompletas e não possuem sentido para o leitor.",
                "Trata-se de um período composto por subordinação adjetiva restritiva.",
                "O texto deveria ser unido em uma única frase com três conjunções aditivas."
            ],
            "Alternativa (B).",
            "Notar o impacto da frase nominal inicial ('Luzes apagadas'), que sintetiza visualmente o ambiente sem mediação verbal.",
            "Reconhecer que os períodos simples subsequentes ('O silêncio era total', 'Ninguém respirava') pontuam a progressão do suspense com agilidade."
        ),
        # Q43 (C)
        (
            "Examine as orações: I. 'Ele não só estudou as matérias como também realizou todos os simulados'. II. 'Ou você decide o seu futuro ou o destino escolherá por você'. III. 'O atleta tropeçou, no entanto cruzou a linha de chegada'. Quais classificações sindéticas estão corretas?",
            [
                "Apenas a oração I é sindética aditiva correta.",
                "Apenas as orações I e II são válidas perante a gramática.",
                "Todas as classificações I (aditiva correlativa), II (alternativa) e III (adversativa) estão perfeitamente corretas.",
                "A oração III possui erro, pois 'no entanto' só pode ser usado em textos jurídicos.",
                "Nenhuma das três frases apresenta coordenação sindética."
            ],
            "Alternativa (C).",
            "Validar I: 'não só... como também' forma locução conjuntiva coordenativa aditiva correlata.",
            "Validar II ('ou... ou' = alternativa) e III ('no entanto' = adversativa de oposição), confirmando a correção integral das três frases."
        ),
        # Q44 (D)
        (
            "Na oração 'Aquela jovem e dedicada professora de ciências explicou o funcionamento do sistema solar aos alunos', como se delimita rigorosamente o Sintagma Nominal sujeito?",
            [
                "O SN é apenas a palavra professora.",
                "O SN é 'de ciências explicou o funcionamento'.",
                "O SN é 'explicou o funcionamento do sistema solar'.",
                "O SN é 'Aquela jovem e dedicada professora de ciências', cujo núcleo semântico é o substantivo 'professora'.",
                "O período não possui sintagma nominal por ser impessoal."
            ],
            "Alternativa (D).",
            "Isolar o sujeito completo que antecede o verbo principal: 'Aquela jovem e dedicada professora de ciências'.",
            "Reconhecer que o núcleo do SN é 'professora', acompanhado do demonstrativo 'Aquela', dos adjetivos e da locução especificadora."
        ),
        # Q45 (E)
        (
            "Considere o período: 'Não desanime diante dos obstáculos, porque cada erro cometido representa uma valiosa oportunidade de aprendizado'. Como se estrutura a relação sintática entre as orações?",
            [
                "Duas orações nominais que expressam desespero pedagógico.",
                "Uma oração absoluta com adjunto adnominal subordinado.",
                "Dois períodos simples independentes sem vínculo comunicativo.",
                "Um período composto por coordenação adversativa que contrapõe erros e vitórias.",
                "Um período composto em que a segunda oração, introduzida por 'porque', justifica e fundamenta o comando da primeira oração imperativa."
            ],
            "Alternativa (E).",
            "Identificar na primeira oração o comando imperativo acolhedor: 'Não desanime'.",
            "Constatar que a oração iniciada por 'porque' funciona como justificativa explicativa que dá sentido ético ao conselho."
        ),
        # Q46 (B)
        (
            "Dadas as frases de placas informativas: 1. 'Atenção!'; 2. 'Mantenha a distância de segurança!'; 3. 'Curva sinuosa a cem metros'. Como se classificam quanto à presença de verbo?",
            [
                "Todas as três frases são frases verbais com orações completas.",
                "1 e 3 são frases nominais (sem verbo); 2 é uma frase verbal com oração simples (verbo 'mantenha').",
                "Apenas a frase 1 é uma frase completa reconhecida pela língua.",
                "2 e 3 são orações coordenadas sindéticas conclusivas.",
                "Nenhuma das três mensagens possui sentido completo no trânsito."
            ],
            "Alternativa (B).",
            "Verificar 1 ('Atenção!') e 3 ('Curva sinuosa a cem metros'): ausência total de verbo (frases nominais informativas).",
            "Verificar 2 ('Mantenha a distância...'): estruturada pelo verbo imperativo 'mantenha' (frase verbal)."
        ),
        # Q47 (C)
        (
            "Analise a oração: 'Ele não só compareceu à reunião como também defendeu veementemente os interesses da comunidade'. Qual é o papel da correlação conjuntiva?",
            [
                "Indicar uma dúvida sobre a presença do morador no encontro.",
                "Subtrair argumentos apresentados pelos participantes do debate.",
                "Operar a coordenação aditiva enfática, somando a presença física e a defesa ativa dos interesses.",
                "Estabelecer uma relação de causa e efeito meteorológico na cidade.",
                "Introduzir uma concessão que anula as conquistas populares."
            ],
            "Alternativa (C).",
            "Mapear a estrutura correlata aditiva 'não só... como também'.",
            "Reconhecer que esse recurso enfatiza a adição de duas ações que se reforçam positivamente no plano argumentativo."
        ),
        # Q48 (D)
        (
            "Considere o período: 'O trem partiu; os sinos dobraram na torre; a noite engoliu os trilhos vazios'. Qual recurso de estilo dinamiza essa descrição?",
            [
                "A repetição constante de conjunções explicativas longas.",
                "O uso exclusivo de verbos no infinitivo impessoal.",
                "A substituição de todos os substantivos por pronomes demonstrativos.",
                "A coordenação assindética por ponto e vírgula, criando um ritmo ágil de cortes cinematográficos sucessivos.",
                "A presença de uma oração subordinada adjetiva restritiva."
            ],
            "Alternativa (D).",
            "Notar a sucessão de três orações coordenadas independentes separadas apenas por ponto e vírgula.",
            "Compreender que o assíndeto confere concisão, cadência rápida e efeito de sobreposição visual direta das ações narradas."
        ),
        # Q49 (E)
        (
            "Na oração 'Ela estava muito cansada da maratona de estudos, contudo continuou revisando os apontamentos até tarde', como se analisa o contraste estabelecido?",
            [
                "O cansaço impediu que ela continuasse os estudos da noite.",
                "A oração introduz uma causa médica que explica o sono da aluna.",
                "O conectivo contudo atua como conjunção aditiva pura.",
                "Trata-se de uma frase optativa que deseja boa sorte no exame.",
                "O conectivo adversativo 'contudo' introduz um fato surpreendente que contraria a expectativa lógica gerada pelo cansaço extremo."
            ],
            "Alternativa (E).",
            "Constatar a premissa: estar exausta normalmente levaria à interrupção do trabalho.",
            "Identificar que 'contudo' introduz a persistência da personagem, configurando uma oposição adversativa expressiva."
        ),
        # Q50 (A)
        (
            "Analise a oração: 'O jovem escritor produziu um texto emocionante'. Se quisermos desmembrar o Sintagma Verbal predicativo, como ele se estrutura?",
            [
                "O SV é 'produziu um texto emocionante', tendo como núcleo o verbo transitivo 'produziu' regendo o complemento nominal.",
                "O SV é apenas o adjetivo emocionante que fecha o período.",
                "O SV é 'O jovem escritor' com núcleo no substantivo escritor.",
                "Trata-se de uma oração sem sintagma verbal por ser descritiva.",
                "O SV é 'um texto emocionante' sem nenhum verbo acoplado."
            ],
            "Alternativa (A).",
            "Identificar a fronteira sintática entre o sujeito e a declaração: o predicado verbal inicia-se em 'produziu'.",
            "Reconhecer que o núcleo do SV é o verbo transitivo direto 'produziu', que governa seu objeto direto ('um texto emocionante')."
        ),
        # Q51 (C)
        (
            "Considere o anúncio publicitário: 'Compre qualidade. Viva com tranquilidade. Economize sempre.'. O que essa sequência de períodos simples constrói textualmente?",
            [
                "Gera tédio e monotonia por falta de conectivos de subordinação.",
                "Demonstra que o anunciante não tem recursos financeiros para textos longos.",
                "Constrói uma mensagem persuasiva direta, incisiva e memorável por meio de orações imperativas concisas.",
                "Comete erros de pontuação ao colocar ponto-final antes de conjunções.",
                "Elimina a relação entre o produto comercial e a satisfação do cliente."
            ],
            "Alternativa (C).",
            "Examinar a cadência dos três períodos simples imperativos ('Compre...', 'Viva...', 'Economize...').",
            "Confirmar que no gênero publicitário a concisão de períodos simples imperativos maximiza o poder de persuasão e fixação na memória."
        ),
        # Q52 (D)
        (
            "Em relação ao período 'Ele não preparou a apresentação, nem revisou os slides do trabalho', como se analisa a função do conectivo 'nem'?",
            [
                "Conjunção adversativa que atenua a falta de estudo do aluno.",
                "Conjunção conclusiva que calcula a média das notas escolares.",
                "Pronome indefinido que expressa dúvida sobre o trabalho.",
                "Conjunção coordenativa aditiva que equivale a 'e não', somando duas omissões negativas no mesmo período.",
                "Advérbio de modo que indica rapidez na elaboração dos slides."
            ],
            "Alternativa (D).",
            "Verificar a presença de duas orações com sentido negativo consecutivo ('não preparou' + 'não revisou').",
            "Reconhecer que a conjunção 'nem' opera a adição coordenada de termos ou orações negativas sem precisar repetir 'e não'."
        ),
        # Q53 (E)
        (
            "Na leitura de uma fábula: 'A raposa olhou as uvas, tentou alcançá-las com pulos altos, mas fracassou em todas as tentativas'. Como se articulam as relações sindéticas?",
            [
                "Todas as orações estão subordinadas a um verbo de ligação místico.",
                "Trata-se de um período simples com três predicativos do sujeito.",
                "Há apenas orações assindéticas sem nenhuma conjunção escrita.",
                "O período contém apenas conjunções causais de desânimo.",
                "As duas primeiras orações somam-se por assíndeto; a terceira introduz-se pela conjunção adversativa 'mas', marcando a frustração da personagem."
            ],
            "Alternativa (E).",
            "Mapear a primeira transição: 'olhou as uvas, tentou alcançá-las' (justaposição assindética de ações).",
            "Mapear a segunda transição: 'mas fracassou' (coordenação sindética adversativa que coroa o desenlace com frustração)."
        ),
        # Q54 (A)
        (
            "Considere a oração: 'Ou os alunos participam dos debates ou a coordenação cancelará o evento cultural'. Qual é a relação lógica estabelecida?",
            [
                "Relação de alternância ou exclusão mútua introduzida pelas conjunções alternativas 'Ou... ou'.",
                "Relação de adição de eventos que acontecerão ao mesmo tempo.",
                "Relação de concessão que perdoa o cancelamento da palestra.",
                "Relação de causa e consequência meteorológica na quadra da escola.",
                "Relação de finalidade explicada por preposições acidentais."
            ],
            "Alternativa (A).",
            "Identificar o par conjuntivo alternativo 'Ou... ou' no início das duas orações coordenadas.",
            "Reconhecer que a estrutura impõe a realização de uma das opções com exclusão mandatória da outra."
        ),
        # Q55 (B)
        (
            "No período 'O menino correu bastante, portanto conseguiu chegar a tempo na aula', como se justifica a pontuação e o conectivo?",
            [
                "A vírgula é proibida antes de conjunções conclusivas.",
                "A vírgula isola a oração coordenada conclusiva introduzida por 'portanto', que deduz a consequência positiva do esforço prévio.",
                "O conectivo portanto deveria ser substituído pelo conectivo adversativo mas.",
                "Trata-se de um período simples sem nenhuma relação de causa e efeito.",
                "O período possui um erro de concordância entre correr e chegar."
            ],
            "Alternativa (B).",
            "Observar o papel de 'portanto' como conjunção conclusiva que encerra o raciocínio dedutivo.",
            "Validar o emprego da vírgula obrigatória para separar orações coordenadas conclusivas na norma culta."
        ),
        # Q56 (D)
        (
            "Analise o enunciado: 'Calma, rapaz! O mundo não vai acabar hoje.'. Como se classificam essas duas sentenças articuladas no diálogo?",
            [
                "Duas frases nominais optativas que desejam paz mundial.",
                "Um período composto por subordinação adjetiva explicativa.",
                "Duas orações subordinadas coordenadas sindéticas.",
                "A primeira é uma frase nominal com vocativo ('Calma, rapaz!'); a segunda é uma frase verbal que constitui um período simples ('O mundo não vai acabar hoje.').",
                "Dois períodos compostos por justaposição assindética de perigo."
            ],
            "Alternativa (D).",
            "Analisar 'Calma, rapaz!': ausência de verbo, com interjeição de alívio e termo de chamamento (frase nominal).",
            "Analisar 'O mundo não vai acabar hoje': organizada ao redor da locução verbal 'vai acabar' (período simples)."
        ),
        # Q57 (E)
        (
            "Em relação ao conectivo 'pois' no período 'Ele deve estar em casa, pois a luz da sala está acesa', qual é a sua correta classificação?",
            [
                "Conjunção coordenativa conclusiva de certeza.",
                "Conjunção adversativa que nega a iluminação.",
                "Pronome relativo que retoma o substantivo casa.",
                "Advérbio de lugar que aponta para a lâmpada.",
                "Conjunção coordenativa explicativa, posicionada antes do verbo e antecedida de vírgula, justificando a dedução do falante."
            ],
            "Alternativa (E).",
            "Observar a posição do conectivo: 'pois' antecede o verbo da segunda oração e vem após a vírgula.",
            "Reconhecer que apresenta o motivo ou a evidência empírica que sustenta a suposição da primeira oração (explicativa)."
        ),
        # Q58 (A)
        (
            "Considere a oração: 'Os antigos e experientes navegadores portugueses enfrentaram mares desconhecidos'. Qual é o núcleo do Sintagma Verbal?",
            [
                "O verbo transitivo direto 'enfrentaram', que governa o complemento 'mares desconhecidos'.",
                "O adjetivo experientes que qualifica os marinheiros.",
                "O substantivo mares que funciona como núcleo do sujeito.",
                "A palavra portugueses por ser um adjetivo pátrio de origem.",
                "O artigo definido Os que inicia a oração afirmativa."
            ],
            "Alternativa (A).",
            "Identificar o Sintagma Verbal completo: 'enfrentaram mares desconhecidos'.",
            "Confirmar que o núcleo do SV é o verbo predicador 'enfrentaram', em torno do qual se estruturam os termos complementares."
        ),
        # Q59 (B)
        (
            "Avalie a articulação entre as orações em: 'Ele não veio ao ensaio teatral, porque precisou cuidar do irmão doente'. Que papel discursivo a conjunção 'porque' desempenha na construção do sentido global?",
            [
                "Estabelece uma oposição enfática em relação à ausência do ator no ensaio.",
                "Introduz a justificativa ou causa que fundamenta e explica a ausência do ator.",
                "Indica uma conclusão deduzida a partir de um cálculo de tempo do ensaio.",
                "Acrescenta uma ação sucessiva que ocorreu no mesmo momento do ensaio teatral.",
                "Transforma o enunciado em uma frase nominal sem qualquer relação de sentido."
            ],
            "Alternativa (B).",
            "Examinar a presença do conectivo explicativo 'porque' ligando as duas orações do período.",
            "Reconhecer que a segunda oração apresenta a razão concreta e necessária que elucida o motivo de ele não ter ido ao ensaio."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão a relevância pedagógica do estudo de frase, oração, período e sintagmas para o estudante de 6º ano?",
            [
                "Serve apenas para aprender a contar verbos e colocar barras inclinadas em exercícios escolares.",
                "O estudo da sintaxe deve ser ignorado porque escrever bem depende apenas da inspiração individual.",
                "Permite ao estudante estruturar ideias com clareza, dominar a pontuação, evitar truncamentos e alternar entre enunciados simples e complexos na escrita.",
                "A análise sintática substitui o estudo da ortografia e da leitura literária no currículo escolar.",
                "Todas as orações da língua portuguesa possuem obrigatoriamente a mesma quantidade de sintagmas nominais."
            ],
            "Alternativa (C).",
            "Sintetizar o objetivo maior da sintaxe nos anos finais do Fundamental: articular o pensamento com coesão, precisão e variedade estrutural.",
            "Reconhecer que a compreensão de sintagmas e períodos capacita o jovem autor a manejar a pontuação consciente e a expressividade estilística."
        ),
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_int, 1):
        idx = idx_offset + 20
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "intermediario"))
    # 41-60
    for idx_offset, (enunc, alts, res, et1, et2) in enumerate(q_data_dif, 1):
        idx = idx_offset + 40
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, (res, et1, et2), "dificil"))

    body = frontmatter
    current_sec = "basico"
    for q in all_q:
        idx, enunc, alts, gab, res_data, dif = q
        if dif == "intermediario" and current_sec == "basico":
            body += "\n## Nível Intermediário (Questões 21 a 40)\n\n"
            current_sec = "intermediario"
        elif dif == "dificil" and current_sec == "intermediario":
            body += "\n## Nível Difícil (Questões 41 a 60)\n\n"
            current_sec = "dificil"

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP07 | dificuldade: {dif} | objeto: sintaxe-frase-oracao-periodo -->\n"
        body += tag
        body += f"### Questão {idx:02d}\n\n"
        body += f"{enunc}\n\n"
        body += f"a) {alts[0]}\n"
        body += f"b) {alts[1]}\n"
        body += f"c) {alts[2]}\n"
        body += f"d) {alts[3]}\n"
        body += f"e) {alts[4]}\n\n"
        body += f"> **Gabarito:** {gab}\n>\n"

        if dif in ("basico", "intermediario"):
            body += f"> **Resolução:** Alternativa ({gab}). {res_data}\n\n"
        else:
            res_txt, et1, et2 = res_data
            body += f"> **Resolução:** {res_txt}\n>\n"
            body += f"> - **Etapa 1:** {et1}\n>\n"
            body += f"> - **Etapa 2:** {et2}\n\n"

    body += """---

## Referências

- BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- CASTILHO, Ataliba Teixeira de. **Nova Gramática do Português Brasileiro**. São Paulo: Contexto, 2010.
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
- PERINI, Mário A. **Gramática Descritiva do Português**. São Paulo: Ática, 2001.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

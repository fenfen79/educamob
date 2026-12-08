# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 01 de Língua Portuguesa - 7º Ano:
Objeto: Predicação Verbal e Transitividade: O Verbo como Núcleo da Oração, Verbos Intransitivos e Transitivos (Diretos, Indiretos e Bitransitivos)
Habilidades: EF07LP04, EF07LP05
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/7-ano/lingua-portuguesa/cap-01-predicacao-transitividade-verbal/ebooks/ef07lp04-ef07lp05-transitividade-verbal-exercicios.md"
TEMP_DRAFT = "temp_draft.md"

GABARITO = [
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A"
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "7º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Predicação Verbal e Transitividade: O Verbo como Núcleo da Oração, Verbos Intransitivos e Transitivos (Diretos, Indiretos e Bitransitivos)"
habilidades: "EF07LP04, EF07LP05"
ebook_fonte: "ef07lp04-ef07lp05-transitividade-verbal.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Predicação Verbal e Transitividade

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Em relação à sintaxe da oração, como se define a predicação verbal?",
            [
                "A relação sintática e de sentido que o verbo estabelece com o sujeito e seus complementos.",
                "A contagem do número de letras do alfabeto que formam as palavras do parágrafo.",
                "A separação das sílabas poéticas para a criação de rimas sonoras em cantigas.",
                "A lista de nomes de cidades históricas que aparecem em livros de geografia.",
                "O valor financeiro cobrado para comprar livros didáticos em feiras escolares."
            ],
            "A predicação estuda como o verbo projeta suas exigências de sentido e complementação na oração."
        ),
        # Q02 (B)
        (
            "Qual é a característica de um verbo significativo ou nocional na oração?",
            [
                "Atuar apenas como uma ponte sem sentido entre o sujeito e uma característica.",
                "Expressar ação deliberada, processo, sensação ou fenômeno natural, sendo núcleo do predicado.",
                "Indicar exclusivamente o tempo cronológico em dias e meses do calendário civil.",
                "Exigir sempre a presença de rimas ricas com adjetivos terminados em consoante.",
                "Substituir o ponto final em frases afirmativas que encerram um texto informativo."
            ],
            "Verbos significativos trazem conteúdo lexical pleno e formam o núcleo do predicado verbal."
        ),
        # Q03 (C)
        (
            "Qual é o papel desempenhado pelos verbos de ligação em um predicado nominal?",
            [
                "Indicar uma corrida física veloz disputada entre atletas profissionais.",
                "Exigir um objeto direto sem preposição para completar o seu sentido de movimento.",
                "Ligar o sujeito a uma qualidade ou condição transitória, chamada de predicativo do sujeito.",
                "Apagar as marcas de pontuação gramatical nas frases interrogativas diretas.",
                "Descrever o barulho de trovões e tempestades que ocorrem nas matas nativas."
            ],
            "Verbos de ligação conectam o sujeito ao seu atributo ou estado (predicativo), como ser, estar e parecer."
        ),
        # Q04 (D)
        (
            "O que significa dizer que um verbo possui predicação intransitiva (Verbo Intransitivo)?",
            [
                "Que o verbo precisa de dois complementos com preposições diferentes para fazer sentido.",
                "Que a frase só pode ser lida por estudantes que frequentam aulas de idiomas estrangeiros.",
                "Que o verbo não aceita sujeitos formados por pronomes pessoais do caso reto.",
                "Que ele possui sentido autossuficiente e não exige complemento verbal para completar a ideia.",
                "Que ele expressa apenas desejos futuros que nunca acontecem na realidade do mundo."
            ],
            "O verbo intransitivo encerra em si mesmo a ação ou evento, dispensando termos pacientes (objetos)."
        ),
        # Q05 (E)
        (
            "Em qual das alternativas o verbo destacado é classificado como Intransitivo (VI)?",
            [
                "O estudante **comprou** um caderno novo na papelaria do centro comercial.",
                "A população ribeirinha **precisa** de auxílio médico urgente durante as enchentes.",
                "O professor experiente **ensinou** regras gramaticais aos jovens alunos dedicados.",
                "A diretoria da empresa **reuniu** os novos colaboradores na sala principal do prédio.",
                "Após uma longa noite de tempestade, o sol radiante finalmente **nasceu**."
            ],
            "O verbo 'nasceu' esgota em si a realização do fato natural, não requerendo objeto para ser compreendido."
        ),
        # Q06 (B)
        (
            "Considere a frase: 'O trem chegou à estação no horário previsto'. Por que o verbo 'chegar' é Intransitivo?",
            [
                "Porque o termo 'à estação' funciona como objeto direto da oração sem preposição.",
                "Porque 'à estação' e 'no horário' são adjuntos adverbiais de lugar e tempo, não objetos.",
                "Porque a frase foi redigida em versos rimados de acordo com a literatura de cordel.",
                "Porque o sujeito da frase é indeterminado e não realiza nenhuma ação física concreta.",
                "Porque o verbo expressa um estado emocional passageiro do maquinista da locomotiva."
            ],
            "Termos circunstanciais de lugar e tempo são adjuntos adverbiais; o verbo chegar é intransitivo."
        ),
        # Q07 (C)
        (
            "Como se dá a ligação sintática entre um Verbo Transitivo Direto (VTD) e seu complemento?",
            [
                "Aquele que indica apenas o clima frio ou quente em cidades montanhosas do sul.",
                "Aquele que só pode ser conjugado na primeira pessoa do plural com pronomes oblíquos.",
                "Aquele que se liga diretamente ao seu complemento sem a exigência de preposição regida.",
                "Aquele que exige simultaneamente dois objetos introduzidos pela preposição de.",
                "Aquele que nunca aceita a presença de advérbios de intensidade no final do período."
            ],
            "O VTD transita sua ação até o paciente diretamente, sem intermediação de preposição obrigatória."
        ),
        # Q08 (D)
        (
            "Como é denominado o complemento que preenche o sentido de um Verbo Transitivo Direto?",
            [
                "Predicativo do sujeito de ligação.",
                "Adjunto adverbial de modo suave.",
                "Aposto explicativo entre vírgulas.",
                "Objeto Direto (OD).",
                "Vocativo de chamamento solene."
            ],
            "O termo paciente que completa o sentido do VTD sem preposição rege-se como Objeto Direto."
        ),
        # Q09 (E)
        (
            "Qual pergunta o leitor pode fazer ao verbo para identificar com facilidade o Objeto Direto?",
            [
                "Para onde a caravana viajou durante a noite?",
                "Em que dia do mês o evento foi organizado?",
                "Com que ferramenta o muro de pedra foi erguido?",
                "Por qual motivo os pássaros voaram para o sul?",
                "O quê? ou Quem? logo após a pronúncia do verbo."
            ],
            "As perguntas diretas 'o quê?' ou 'quem?' apontam o termo paciente que recebe a ação do VTD."
        ),
        # Q10 (A)
        (
            "Em qual das opções encontramos um Verbo Transitivo Direto com seu Objeto Direto em destaque?",
            [
                "Os cientistas dedicados **descobriram uma nova vacina** contra o vírus.",
                "Muitas famílias antigas **moravam em casas de madeira** perto do grande rio.",
                "A professora carinhosa **sorriu para os alunos** no início das atividades da manhã.",
                "As flores do canteiro da escola **brotaram com rapidez** nas primeiras chuvas de março.",
                "Todos os passageiros do ônibus **permaneceram sentados** durante a longa descida da serra."
            ],
            "O verbo 'descobriram' é VTD e conecta-se diretamente a 'uma nova vacina' (Objeto Direto)."
        ),
        # Q11 (C)
        (
            "Na sintaxe da oração, por que determinados verbos exigem preposição e são chamados de Transitivos Indiretos (VTI)?",
            [
                "Possuir sentido completo e não aceitar nenhum termo complementar na frase.",
                "Exigir a repetição de rimas poéticas com sons consonantais em todas as orações.",
                "Ligar-se ao seu complemento de forma mediada por uma preposição gramatical obrigatória.",
                "Expressar apenas estados de espírito alegres ou tristes sem nenhuma ação prática.",
                "Ter como sujeito um pronome indefinido que não pode ser identificado pelo contexto."
            ],
            "O VTI requer obrigatoriamente preposição (de, a, com, em, etc.) para alcançar seu complemento."
        ),
        # Q12 (D)
        (
            "Como se chama o complemento verbal regido por preposição que completa o sentido de um VTI?",
            [
                "Adjunto adnominal adjetivo.",
                "Predicado verbo-nominal composto.",
                "Sujeito paciente da voz passiva.",
                "Objeto Indireto (OI).",
                "Agente da passiva com por."
            ],
            "O complemento introduzido pela preposição exigida pelo verbo é denominado Objeto Indireto."
        ),
        # Q13 (E)
        (
            "Quais são algumas das preposições gramaticais mais frequentes que introduzem o Objeto Indireto?",
            [
                "Mas, porém, contudo e todavia.",
                "O, a, os, as e um.",
                "Muito, pouco, bastante e demais.",
                "Eu, tu, ele, nós e vós.",
                "De, a, com, em, para e por."
            ],
            "Preposições como de, a, com, em, para são conectivos regidos por verbos transitivos indiretos."
        ),
        # Q14 (A)
        (
            "Em qual das orações o termo em destaque funciona como Objeto Indireto de um VTI?",
            [
                "A comunidade escolar **necessita de computadores novos** para as aulas de ciências.",
                "O agricultor dedicado **colheu os frutos maduros** antes da tempestade de granizo.",
                "As crianças pequenas **brincavam alegremente** no gramado verde da praça da cidade.",
                "O jovem nadador **atravessou a lagoa funda** com braçadas firmes e confiantes.",
                "Os pássaros cantores **voaram para longe** quando ouviram o ruído dos motores."
            ],
            "O verbo 'necessita' rege a preposição 'de' e completa-se com 'de computadores novos' (Objeto Indireto)."
        ),
        # Q15 (B)
        (
            "Qual é o conceito gramatical de Verbo Bitransitivo (Transitivo Direto e Indireto)?",
            [
                "Aquele que não aceita sujeitos simples nem sujeitos compostos em sua conjugação verbal.",
                "Aquele que exige simultaneamente dois complementos: um Objeto Direto e um Objeto Indireto.",
                "Aquele que só pode ser empregado em textos narrativos com personagens de fábulas antigas.",
                "Aquele que tem sentido completo e dispensa qualquer tipo de complemento ou advérbio.",
                "Aquele que funciona exclusivamente como verbo de ligação em predicados nominais de estado."
            ],
            "O verbo bitransitivo projeta dupla complementação: algo (coisa/OD) a alguém (destinatário/OI)."
        ),
        # Q16 (D)
        (
            "Identifique a oração que apresenta a estrutura típica de um Verbo Bitransitivo (VTDI):",
            [
                "O vento forte balançou as copas altas das palmeiras durante toda a madrugada chuvosa.",
                "Os estudantes estudiosos confiam plenamente na orientação segura de seus professores.",
                "O sino da pequena igreja colonial dobrou doze badaladas ao meio-dia ensolarado.",
                "A diretora entregou a medalha de honra ao jovem vencedor do concurso de poesias.",
                "Os operários da construção civil descansaram sob a sombra acolhedora das mangueiras."
            ],
            "O verbo 'entregou' é VTDI: 'a medalha de honra' (OD) + 'ao jovem vencedor' (OI)."
        ),
        # Q17 (E)
        (
            "Qual é a diferença fundamental entre o Objeto Direto e o Objeto Indireto?",
            [
                "O Objeto Direto é sempre formado por pronomes e o Indireto só aceita numerais ordinais.",
                "O Objeto Direto só aparece no plural e o Objeto Indireto é obrigatoriamente singular.",
                "O Objeto Indireto indica apenas animais e o Objeto Direto representa locais geográficos.",
                "O Objeto Direto não pode ser lido em voz alta durante as aulas de língua portuguesa.",
                "O Objeto Direto liga-se sem preposição regida; o Objeto Indireto requer preposição obrigatória."
            ],
            "A distinção central reside na mediação da preposição regida, presente no OI e ausente no OD."
        ),
        # Q18 (A)
        (
            "Na oração 'O céu estava límpido e azul', qual é a classificação funcional do verbo 'estava'?",
            [
                "Verbo de ligação, pois liga o sujeito 'O céu' às suas características de estado (predicativo).",
                "Verbo transitivo direto, pois exige um objeto direto que atua como paciente da ação.",
                "Verbo transitivo indireto, pois se conecta ao adjetivo por meio de preposições implícitas.",
                "Verbo bitransitivo, pois apresenta dois complementos com sentidos completamente opostos.",
                "Verbo intransitivo, pois indica uma ação física de movimento realizada pelo céu estrelado."
            ],
            "O verbo 'estar' funciona como cópula/ligação entre o sujeito e os atributos de estado (predicativo)."
        ),
        # Q19 (B)
        (
            "Em relação à predicação, o que caracteriza o Predicado Verbal?",
            [
                "Ter como núcleo significativo um nome substantivo ou adjetivo sem presença de verbo.",
                "Ter como núcleo significativo um verbo nocional (seja ele intransitivo ou transitivo).",
                "Ser formado exclusivamente por pronomes de tratamento em saudações de cartas oficiais.",
                "Exigir que todas as palavras da oração comecem com a mesma letra do alfabeto português.",
                "Apresentar apenas advérbios de negação colocados antes do sujeito da oração gramatical."
            ],
            "No predicado verbal, o núcleo informacional é obrigatoriamente um verbo significativo."
        ),
        # Q20 (C)
        (
            "O que caracteriza o Predicado Nominal em uma oração de língua portuguesa?",
            [
                "Possuir um verbo intransitivo acompanhado de três adjuntos adverbiais de modo.",
                "Apresentar uma ação física veloz realizada por atletas durante competições esportivas.",
                "Possuir um verbo de ligação e ter como núcleo significativo o Predicativo do Sujeito.",
                "Ser constituído por frases nominais que não possuem nenhum verbo conjugado no período.",
                "Exigir a concordância do verbo com o objeto direto em gênero e número gramatical."
            ],
            "O predicado nominal tem verbo de ligação e seu núcleo de sentido é o nome/predicativo do sujeito."
        )
    ]

    q_data_inter = [
        # Q21 (D)
        (
            "Considere a oração: 'Os viajantes cansados dormiram profundamente no hotel da serra durante o inverno'. Como o verbo 'dormiram' é classificado?",
            [
                "Verbo transitivo direto, tendo 'profundamente' como seu objeto direto de modo suave.",
                "Verbo transitivo indireto, tendo 'no hotel da serra' como objeto indireto com preposição.",
                "Verbo bitransitivo, pois apresenta dois complementos essenciais para a compreensão da frase.",
                "Verbo intransitivo, pois encerra ação completa e os outros termos são adjuntos adverbiais.",
                "Verbo de ligação, pois indica a condição física e o estado de cansaço dos viajantes da serra."
            ],
            "Dormir tem predicação completa; 'profundamente' (modo), 'no hotel' (lugar) e 'no inverno' (tempo) são adjuntos."
        ),
        # Q22 (E)
        (
            "Qual das opções abaixo diferencia com exatidão um Objeto Indireto de um Adjunto Adverbial com preposição?",
            [
                "O objeto indireto só aceita adjetivos e o adjunto adverbial é composto apenas por numerais.",
                "O objeto indireto é dispensável e o adjunto adverbial é termo integrante obrigatório.",
                "O adjunto adverbial responde às perguntas 'quem?' e o objeto indireto responde a 'quando?'.",
                "Nenhum dos dois termos pode ser utilizado em redações escolares de língua portuguesa.",
                "O objeto indireto é termo paciente exigido pelo verbo; o adjunto indica circunstância acessória."
            ],
            "O OI é complemento exigido pela regência; o adjunto expressa circunstâncias de tempo, lugar, modo, etc."
        ),
        # Q23 (A)
        (
            "Analise os três usos do verbo 'escrever':\n1. O poeta escreve muito bem.\n2. O aluno escreveu uma bela redação.\n3. A mãe escreveu uma carta ao filho distante.\nQual é a sequência correta de transitividade?",
            [
                "1: Intransitivo (VI); 2: Transitivo Direto (VTD); 3: Transitivo Direto e Indireto (VTDI).",
                "1: Transitivo Indireto (VTI); 2: Verbo de Ligação (VL); 3: Intransitivo (VI).",
                "1: Transitivo Direto (VTD); 2: Bitransitivo (VTDI); 3: Intransitivo (VI).",
                "1: Verbo de Ligação (VL); 2: Intransitivo (VI); 3: Transitivo Direto (VTD).",
                "1: Intransitivo (VI); 2: Transitivo Indireto (VTI); 3: Verbo de Ligação (VL)."
            ],
            "1: 'escreve' sem objeto (VI); 2: 'uma redação' (OD $\rightarrow$ VTD); 3: 'uma carta' (OD) 'ao filho' (OI $\rightarrow$ VTDI)."
        ),
        # Q24 (B)
        (
            "Na oração 'O diretor da escola entregou-lhe o diploma de honra', que função sintática o pronome 'lhe' exerce?",
            [
                "Objeto direto, pois indica a pessoa que recebeu o documento da secretaria.",
                "Objeto indireto, equivalendo a 'a ele' ou 'a ela' como destinatário da ação do verbo.",
                "Adjunto adnominal, pois acompanha o substantivo diploma caracterizando seu valor.",
                "Sujeito simples da oração, pois realiza o ato de receber o certificado escolar.",
                "Predicativo do sujeito, pois expressa uma qualidade passageira do diretor da escola."
            ],
            "Na norma culta, o pronome oblíquo 'lhe' atua canonicamente como Objeto Indireto ('entregou a ele')."
        ),
        # Q25 (C)
        (
            "De acordo com a norma-padrão da Língua Portuguesa, como se classifica o verbo 'assistir' no sentido de presenciar ou ver?",
            [
                "Verbo intransitivo que não aceita nenhum termo colocado após a sua pronúncia.",
                "Verbo transitivo direto, exigindo objeto direto sem preposição (ex: 'assistir o filme').",
                "Verbo transitivo indireto que rege a preposição 'a' (ex: 'assistir ao filme').",
                "Verbo de ligação que conecta o telespectador a um estado emocional temporário.",
                "Verbo bitransitivo que exige a presença simultânea de dois complementos com preposição."
            ],
            "No sentido de presenciar/ver, assistir é VTI e rege a preposição 'a' ('assistir ao espetáculo')."
        ),
        # Q26 (D)
        (
            "Em relação ao verbo 'obedecer', qual construção atende rigorosamente à regência culta da transitividade?",
            [
                "Os motoristas prudentes obedecem os limites de velocidade nas estradas estaduais.",
                "O menino pequeno desobedeceu o regulamento interno da biblioteca do colégio.",
                "A tripulação do navio obedeceu o comandante durante as manobras no porto da cidade.",
                "Todos os cidadãos conscientes devem obedecer às leis de proteção ao meio ambiente.",
                "Os estudantes estudiosos obedeceram os conselhos carinhosos de seus professores."
            ],
            "O verbo 'obedecer' é VTI e rege compulsoriamente a preposição 'a' ('obedecer a algo/alguém')."
        ),
        # Q27 (E)
        (
            "Observe as duas frases:\n1. O jovem atleta andava rápido pelas calçadas do parque.\n2. O jovem atleta andava muito preocupado com os exames.\nQual é a classificação dos verbos em 1 e 2?",
            [
                "Ambos são verbos de ligação que expressam o estado de espírito do atleta.",
                "Ambos são verbos transitivos diretos que exigem objetos pacientes da ação.",
                "Em 1 temos um verbo transitivo indireto e em 2 temos um verbo bitransitivo.",
                "Em 1 temos um verbo de ligação e em 2 temos um verbo intransitivo de ação.",
                "Em 1 temos um verbo intransitivo de movimento e em 2 temos um verbo de ligação de estado."
            ],
            "Em 1, 'andar' indica ação de locomoção física (VI); em 2, 'andar' denota estado psicológico passageiro (VL)."
        ),
        # Q28 (A)
        (
            "Em 'A comissão julgadora informou o resultado aos concorrentes', quais termos funcionam como Objeto Direto e Indireto?",
            [
                "Objeto Direto: 'o resultado'; Objeto Indireto: 'aos concorrentes'.",
                "Objeto Direto: 'A comissão julgadora'; Objeto Indireto: 'o resultado'.",
                "Objeto Direto: 'aos concorrentes'; Objeto Indireto: 'o resultado da prova'.",
                "Objeto Direto: 'informou'; Objeto Indireto: 'A comissão julgadora'.",
                "Ambos os termos funcionam como objetos diretos sem nenhuma preposição regida."
            ],
            "Informar é VTDI: informa-se algo ('o resultado' - OD) a alguém ('aos concorrentes' - OI)."
        ),
        # Q29 (B)
        (
            "Qual das opções abaixo apresenta uma oração com Predicado Verbo-Nominal?",
            [
                "O mar estava calmo e sereno durante toda a tarde de outono na enseada.",
                "Os atletas dedicados chegaram exaustos ao final da difícil corrida de montanha.",
                "O professor explicou os exercícios de matemática no quadro negro da sala.",
                "As árvores floridas perderam as folhas secas com a chegada do inverno rigoroso.",
                "Muitas crianças brincavam no pátio da escola durante o horário do recreio."
            ],
            "O predicado é verbo-nominal quando reúne um verbo de ação ('chegaram') e um predicativo do sujeito ('exaustos')."
        ),
        # Q30 (C)
        (
            "Considere a oração: 'A chuva caía mansamente sobre os telhados de barro'. Como se classifica o verbo 'caía'?",
            [
                "Verbo transitivo direto, tendo 'mansamente' como objeto direto da oração.",
                "Verbo transitivo indireto, tendo 'sobre os telhados' como objeto indireto com preposição.",
                "Verbo intransitivo, pois encerra ação física completa e os termos seguintes são adjuntos adverbiais.",
                "Verbo de ligação, pois liga a água da chuva ao barro avermelhado das telhas da casa.",
                "Verbo bitransitivo que exige dois complementos obrigatórios para ter sentido pleno."
            ],
            "Cair é verbo de sentido completo (VI); 'mansamente' (modo) e 'sobre os telhados' (lugar) são adjuntos."
        ),
        # Q31 (D)
        (
            "Quais pronomes oblíquos átonos atuam tipicamente como Objeto Direto na norma-padrão?",
            [
                "Os pronomes lhe e lhes em todas as situações sintáticas.",
                "Os pronomes mim, ti, ele e nós precedidos por preposição de.",
                "Os pronomes eu, tu, ele, nós, vós e eles do caso reto.",
                "Os pronomes o, a, os e as (e suas variantes lo, la, no, na).",
                "Os pronomes consigo, contigo e conosco em orações reflexivas."
            ],
            "Os pronomes 'o, a, os, as' exercem por excelência a função sintática de Objeto Direto."
        ),
        # Q32 (E)
        (
            "Por que os Verbos Transitivos Indiretos (VTI) puros não admitem conversão para a voz passiva analítica?",
            [
                "Porque os verbos transitivos indiretos só podem ser conjugados no modo imperativo.",
                "Porque as leis da gramática proíbem que verbos no pretérito sejam transformados em passiva.",
                "Porque a voz passiva só existe em orações que não possuem nenhum sujeito gramatical.",
                "Porque os verbos transitivos indiretos não podem ser acompanhados por advérbios de tempo.",
                "Porque a voz passiva exige um objeto direto que se transforme no sujeito paciente da nova oração."
            ],
            "A passivização requer a promoção do Objeto Direto a Sujeito Paciente; o VTI possui apenas Objeto Indireto."
        ),
        # Q33 (A)
        (
            "Em 'O fazendeiro pagou a dívida ao banco no prazo fixado', qual é a transitividade do verbo 'pagar'?",
            [
                "Verbo Transitivo Direto e Indireto (paga-se a coisa/OD a alguém/banco/OI).",
                "Verbo Intransitivo, pois a ideia de pagamento é clara e não requer complementação.",
                "Verbo Transitivo Direto simples, tendo 'ao banco' como adjunto adverbial de lugar.",
                "Verbo de Ligação, pois expressa o estado financeiro do fazendeiro perante os credores.",
                "Verbo Transitivo Indireto simples, pois a dívida é uma circunstância de modo comercial."
            ],
            "Pagar é VTDI: a coisa paga é OD ('a dívida') e o recebedor é OI ('ao banco')."
        ),
        # Q34 (B)
        (
            "Na oração 'Precisa-se de voluntários para a limpeza do parque comunitário', que termo 'de voluntários' representa?",
            [
                "Sujeito paciente da voz passiva sintética acompanhado de preposição.",
                "Objeto indireto regido pelo verbo transitivo indireto 'precisar' com partícula de indeterminação.",
                "Adjunto adnominal que modifica o substantivo limpeza indicando a sua finalidade.",
                "Aposto enumerativo que explica quem são os trabalhadores da secretaria de obras.",
                "Vocativo solene utilizado para chamar a atenção dos moradores do bairro."
            ],
            "Com VTI + se, o sujeito é indeterminado e o termo preposicionado atua como Objeto Indireto."
        ),
        # Q35 (C)
        (
            "Considere a oração: 'A notícia agradou a todos os moradores da cidade'. Como o verbo 'agradou' se comporta sintaticamente?",
            [
                "Como verbo intransitivo, sendo 'a todos os moradores' um adjunto adverbial de lugar.",
                "Como verbo transitivo direto, dispensando o uso de preposições em todas as suas formas.",
                "Como verbo transitivo indireto, regendo a preposição 'a' para introduzir o objeto indireto.",
                "Como verbo de ligação que une a notícia ao sentimento de satisfação dos moradores da vila.",
                "Como verbo impessoal sem sujeito que relata um acontecimento fortuito da história local."
            ],
            "Agradar no sentido de ser agradável/satisfazer é VTI e rege a preposição 'a' ('agradou a todos')."
        ),
        # Q36 (D)
        (
            "Em qual das opções o verbo 'olhar' foi empregado com predicação Intransitiva?",
            [
                "O menino curioso olhava as vitrines iluminadas das lojas de brinquedos do centro.",
                "A mãe atenta olhava com carinho o bebê que dormia profundamente no berço de madeira.",
                "O astrônomo experiente olhou as constelações distantes através da lente potente do telescópio.",
                "O vigia da noite olhou para os lados com muita atenção e não viu ninguém na rua escura.",
                "O professor olhou as redações escolares dos estudantes antes de lançar as notas finais."
            ],
            "'Olhou para os lados' traz adjunto adverbial de direção/lugar; o verbo atua intransitivamente."
        ),
        # Q37 (E)
        (
            "Qual é a importância de identificar a transitividade verbal para o correto emprego do sinal da crase?",
            [
                "A crase só deve ser utilizada em orações que possuem verbos intransitivos de movimento.",
                "A crase só ocorre antes de verbos conjugados na primeira pessoa do singular do pretérito.",
                "A crase é obrigatória sempre que o verbo for transitivo direto e o objeto for masculino.",
                "A crase serve apenas para embelezar o visual das palavras em títulos de obras literárias.",
                "A crase requer que o verbo exija a preposição 'a' e o termo seguinte admita o artigo feminino 'a'."
            ],
            "A crase decorre da regência: fusão da preposição 'a' exigida por verbo transitivo com o artigo 'a'."
        ),
        # Q38 (A)
        (
            "Na oração 'O cientista dedicou toda a sua vida aos estudos da genética', qual é a predicação de 'dedicou'?",
            [
                "Transitivo Direto e Indireto (dedicou o quê? 'toda a sua vida'; a quê? 'aos estudos da genética').",
                "Transitivo Direto simples, sendo 'aos estudos' um adjunto adverbial de finalidade científica.",
                "Transitivo Indireto simples, pois a vida é uma condição temporal passageira do ser humano.",
                "Intransitivo, pois o ato de dedicar esgota em si mesmo a mensagem transmitida pelo narrador.",
                "Verbo de Ligação, pois une a pessoa do cientista aos conceitos da biologia molecular moderna."
            ],
            "Dedicar é VTDI: 'toda a sua vida' é Objeto Direto e 'aos estudos da genética' é Objeto Indireto."
        ),
        # Q39 (B)
        (
            "Identifique a opção em que o verbo 'virar' atua como Verbo de Ligação:",
            [
                "O barqueiro assustado virou a canoa de madeira no meio das corredeiras do rio caudaloso.",
                "Após anos de muito estudo e dedicação na faculdade, o jovem humilde virou médico respeitado.",
                "O motorista do caminhão virou à direita na primeira avenida asfaltada do bairro comercial.",
                "O atleta saltador virou o corpo no ar antes de cair sobre o colchão de espuma da arena.",
                "O vento forte da tempestade virou os guarda-chuvas dos pedestres que passavam na calçada."
            ],
            "Em 'virou médico', virar indica mudança de estado/tornar-se, funcionando como Verbo de Ligação."
        ),
        # Q40 (C)
        (
            "Em 'A biblioteca municipal emprestou livros raros aos pesquisadores da universidade', o termo 'livros raros' é:",
            [
                "Objeto indireto, pois se liga ao verbo por meio de preposições implícitas na oração.",
                "Adjunto adverbial de instrumento com que os pesquisadores realizam seus estudos.",
                "Objeto direto, pois completa o sentido do verbo sem necessidade de preposição intermediária.",
                "Predicativo do sujeito, pois expressa uma qualidade marcante da biblioteca da cidade.",
                "Sujeito paciente que sofre as ações determinadas pela diretoria da universidade regional."
            ],
            "'Livros raros' é o termo paciente que completa diretamente o VTDI 'emprestou' sem preposição."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise os três contextos do verbo 'virar':\nI. O barqueiro virou o barco na curva do rio.\nII. Com o vento forte, a embarcação virou.\nIII. O jovem esforçado virou engenheiro de renome.\nQual análise sintática e de predicação é correta?",
            [
                "Em I temos um verbo intransitivo, em II um verbo de ligação e em III um verbo transitivo direto.",
                "Em I, II e III o verbo comporta-se como transitivo direto, pois a ação de virar é sempre a mesma.",
                "Em I temos verbo de ligação, em II verbo transitivo indireto e em III verbo intransitivo.",
                "Em I o verbo é VTD (objeto direto: 'o barco'); em II é VI (sentido completo de tombar); em III é VL (predicativo: 'engenheiro').",
                "Em I o verbo é VTDI, em II é VTD e em III é verbo intransitivo de estado emocional transitório."
            ],
            "Alternativa (D).",
            "Identificar as metamorfoses contextuais do verbo: I projeta ação sobre paciente ('o barco' $\rightarrow$ VTD); II encerra o evento físico em si (VI).",
            "Constatar que em III 'virou' expressa transmutação de estado ('tornou-se'), ligando o sujeito ao predicativo 'engenheiro' (VL)."
        ),
        # Q42 (E)
        (
            "Considere a oração complexa:\n'Durante a manhã ensolarada, a professora doou livros de aventura aos jovens leitores na biblioteca da escola.'\nQuais são, respectivamente, as funções sintáticas dos quatro termos destacados em relação ao verbo 'doou'?",
            [
                "Sujeito, Objeto Indireto, Objeto Direto e Adjunto Adverbial de Tempo.",
                "Adjunto Adverbial de Modo, Objeto Direto, Sujeito e Predicativo do Objeto.",
                "Objeto Direto, Objeto Indireto, Adjunto Adnominal e Agente da Passiva.",
                "Aposto Explicativo, Vocativo, Objeto Direto e Sujeito Composto Indeterminado.",
                "Adjunto Adverbial de Tempo ('Durante a manhã'), Objeto Direto ('livros'), Objeto Indireto ('aos jovens') e Adjunto Adverbial de Lugar ('na biblioteca')."
            ],
            "Alternativa (E).",
            "Separar os termos circunstanciais: 'Durante a manhã' (tempo) e 'na biblioteca' (lugar) operam como adjuntos adverbiais da oração.",
            "Identificar os complementos verbais do VTDI 'doou': a coisa doada ('livros de aventura' $\rightarrow$ OD) e os destinatários ('aos jovens' $\rightarrow$ OI)."
        ),
        # Q43 (A)
        (
            "Observe o par de orações com o verbo 'lembrar':\n1. O avô lembrou a história da juventude.\n2. O avô lembrou-se da história da juventude.\nDe acordo com a norma culta, qual é a diferença na predicação verbal?",
            [
                "Na oração 1 o verbo é VTD (rege objeto direto sem preposição); na oração 2 o verbo é pronominal e VTI (rege a preposição 'de').",
                "Na oração 1 o verbo é intransitivo e na oração 2 é um verbo de ligação que expressa saudade do passado.",
                "Ambas as orações são transitivas diretas, sendo a preposição 'da' um erro gramatical que deve ser eliminado.",
                "A oração 1 é passiva sintética e a oração 2 é ativa com sujeito indeterminado pela presença do pronome.",
                "Na oração 1 o verbo expressa tempo cronológico e na oração 2 expressa tempo psicológico de sonhos antigos."
            ],
            "Alternativa (A).",
            "Analisar a alternância de regência do verbo lembrar: sem pronome oblíquo, é VTD ('lembrar algo').",
            "Constatar que, ao assumir a forma pronominal reflexiva acidental ('lembrar-se'), torna-se VTI regendo a preposição 'de' ('lembrar-se de algo')."
        ),
        # Q44 (B)
        (
            "Em 'O leão feroz perseguiu a zebra veloz, mas não comeu ao caçador que se escondia na árvore', o termo 'ao caçador' funciona como:",
            [
                "Objeto indireto clássico exigido por um verbo transitivo indireto que relata atos de alimentação.",
                "Objeto direto preposicionado estilístico, empregado com verbo transitivo direto para evitar ambiguidade e preservar a clareza.",
                "Adjunto adverbial de companhia com quem o leão faminto dividiu a sua refeição na selva.",
                "Predicativo do sujeito que qualifica o caçador escondido entre as folhas da árvore alta.",
                "Sujeito paciente de uma oração passiva que não foi compreendida pelos zoólogos da reserva."
            ],
            "Alternativa (B).",
            "Reconhecer que o verbo 'comer' é transitivo direto (quem come, come algo/alguém).",
            "Identificar a preposição 'a' como recurso de estilo/clareza para evitar a ideia de que o caçador comera o leão (Objeto Direto Preposicionado)."
        ),
        # Q45 (C)
        (
            "Analise os termos em destaque:\n1. O lenhador feriu a perna **com o machado afiado**.\n2. A diretora não concordou **com o parecer da comissão**.\nQual análise sintática fundamenta a distinção entre os dois termos preposicionados?",
            [
                "Ambos os termos são objetos indiretos, pois ambos iniciam-se com a preposição gramatical 'com'.",
                "O termo 1 é um objeto direto preposicionado e o termo 2 é um adjunto adverbial de instrumento de trabalho.",
                "Em 1 temos um Adjunto Adverbial de Instrumento (acessório); em 2 temos um Objeto Indireto exigido pela regência de concordar (VTI).",
                "Ambos os termos são adjuntos adnominais que modificam os substantivos colocados no início da oração.",
                "Em 1 temos um vocativo de chamamento e em 2 temos um predicativo do sujeito de estado permanente."
            ],
            "Alternativa (C).",
            "Diferenciar circunstância instrumental ('com o machado' indica a ferramenta $\rightarrow$ Adjunto Adverbial) de complementação regida.",
            "Constatar que 'concordar' é VTI e requer a preposição 'com' para conectar-se ao seu Objeto Indireto ('com o parecer')."
        ),
        # Q46 (D)
        (
            "Observe os dois enunciados com o verbo 'aspirar':\nI. O enfermeiro aspirou a fumaça tóxica no laboratório.\nII. A jovem cientista aspirava a uma bolsa de estudos no exterior.\nQual é a análise correta da transitividade e do sentido?",
            [
                "Em I o verbo significa desejar e é VTI; em II o verbo significa cheirar e é VTD.",
                "Em ambos os casos o verbo é transitivo direto, sendo a preposição 'a' em II um recurso poético opcional.",
                "Em I temos um verbo intransitivo de respiração e em II temos um verbo de ligação de ambição profissional.",
                "Em I 'aspirar' significa inalar/respirar (VTD, sem preposição); em II significa almejar/pretender (VTI, regendo a preposição 'a').",
                "Nenhuma das duas frases atende às regras da gramática normativa da língua portuguesa contemporânea."
            ],
            "Alternativa (D).",
            "Avaliar a polissemia de regência do verbo aspirar: no sentido somático de inalar/sorver, é VTD ('aspirou a fumaça').",
            "Reconhecer que no sentido psíquico de almejar/pretender, atua estritamente como VTI regendo a preposição 'a' ('aspirava a uma bolsa')."
        ),
        # Q47 (E)
        (
            "Na oração 'O juiz comunicou a decisão aos advogados das partes', se substituirmos os complementos por pronomes oblíquos átonos, qual forma atende à norma-padrão culta?",
            [
                "O juiz comunicou-lhes a decisão a eles todos no tribunal.",
                "O juiz comunicou ela a eles na presença das testemunhas do processo.",
                "O juiz comunicou-os aos advogados antes de encerrar o expediente judiciário.",
                "O juiz lhes comunicou ela sem a presença de escrivães da vara cível.",
                "O juiz comunicou-lhes a decisão (ou comunicou-a aos advogados)."
            ],
            "Alternativa (E).",
            "Identificar que 'a decisão' (OD) pode ser substituída por 'a' ('comunicou-a aos advogados').",
            "Identificar que 'aos advogados' (OI) pode ser substituído por 'lhes' ('comunicou-lhes a decisão'), respeitando as regras pronominais cultas."
        ),
        # Q48 (A)
        (
            "Considere a manchete: 'População de bairro periférico clama por melhorias no transporte coletivo'. Por que o verbo 'clamar' classifica-se como Transitivo Indireto nesse contexto?",
            [
                "Porque o verbo exige o complemento regido pela preposição 'por', que atua como Objeto Indireto da reivindicação.",
                "Porque o termo 'no transporte coletivo' funciona como sujeito simples paciente da oração jornalística.",
                "Porque quem clama realiza uma ação física de gritar alto sem precisar de nenhum complemento oracional.",
                "Porque o verbo é acompanhado de termos que expressam apenas a cor dos ônibus da empresa concessionária.",
                "Porque manchetes de jornais não possuem verbos com predicação transitiva de acordo com a ABNT."
            ],
            "Alternativa (A).",
            "Identificar a relação sintático-semântica de complementação do verbo: clamar no sentido de suplicar/exigir.",
            "Constatar a exigência mandatória da preposição 'por' ('clama por melhorias'), caracterizando o VTI com seu Objeto Indireto."
        ),
        # Q49 (B)
        (
            "Analise a regência do verbo 'assistir' nos dois enunciados:\n1. O médico assistiu o paciente acidentado com extrema perícia.\n2. Todos os moradores assistiram ao debate entre os candidatos.\nQual justificativa explica a diferença sintática?",
            [
                "Na frase 1 o verbo é VTI com sentido de socorrer e na frase 2 é VTD com sentido de presenciar a discussão.",
                "Na frase 1 'assistir' tem sentido de prestar assistência/socorrer (VTD); na frase 2 tem sentido de ver/presenciar (VTI regendo 'a').",
                "Ambas as frases cometem desvios de concordância verbal que ferem a norma culta de língua portuguesa.",
                "O verbo 'assistir' é intransitivo nas duas frases e os complementos são adjuntos adverbiais de modo.",
                "Na frase 2 o uso da preposição 'a' é facultativo, podendo o autor eliminá-la sem qualquer alteração sintática."
            ],
            "Alternativa (B).",
            "Diferenciar os significados semânticos de regência: no sentido curativo de socorrer/prestar auxílio, é VTD ('assistiu o paciente').",
            "Identificar que na acepção contemplativa de presenciar/assistir a algo, opera compulsoriamente como VTI ('assistiram ao debate')."
        ),
        # Q50 (C)
        (
            "Tente converter para a voz passiva analítica a oração: 'Os alunos simpatizaram com a nova coordenadora pedagógica'. O que o estudante constatará e qual é a razão sintática?",
            [
                "A conversão é perfeitamente natural: 'A nova coordenadora pedagógica foi simpatizada pelos alunos dedicados'.",
                "A frase só aceita conversão para a voz passiva se todos os verbos forem trocados por substantivos abstratos.",
                "A conversão é impossível porque 'simpatizar' é VTI; a voz passiva exige um Objeto Direto para se tornar Sujeito Paciente.",
                "A voz passiva é impedida apenas porque o verbo possui mais de quatro sílabas poéticas na escansão métrica.",
                "A conversão geraria uma frase nominal com dois verbos de ligação no mesmo período oracional simples."
            ],
            "Alternativa (C).",
            "Tentar a transposição passiva e perceber a anomalia estrutural da língua ('foi simpatizada').",
            "Fundamentar a impossibilidade teórica: a transformação passiva baseia-se na promoção do Objeto Direto a Sujeito Paciente (privilégio de VTD e VTDI)."
        ),
        # Q51 (D)
        (
            "Considere a oração:\n'Naquela tarde fria de outono, o réu permaneceu sereno diante dos jurados da corte.'\nQual é a estrutura sintática completa do predicado?",
            [
                "Predicado Verbal puro formado pelo verbo transitivo direto 'permaneceu' e o objeto 'sereno'.",
                "Predicado Verbo-Nominal com dois núcleos de ação física dinâmica e ausência de adjuntos adverbiais.",
                "Predicado formado exclusivamente por advérbios de modo e lugar sem nenhum tipo de verbo copulativo.",
                "Predicado Nominal com verbo de ligação ('permaneceu'), Predicativo do Sujeito ('sereno') e Adjunto Adverbial ('diante dos jurados').",
                "Frase nominal sem verbo que expressa apenas a descrição visual do tribunal de justiça da comarca."
            ],
            "Alternativa (D).",
            "Identificar o verbo 'permanecer' atuando como ligador copulativo entre o sujeito 'o réu' e seu estado psicológico.",
            "Constatar que 'sereno' é o núcleo nominal (Predicativo do Sujeito) e 'diante dos jurados' expressa circunstância espacial (Adjunto Adverbial)."
        ),
        # Q52 (E)
        (
            "Observe as orações com o verbo 'chamar':\n1. O pai chamou o filho para o almoço em família.\n2. O povo chamava o líder comunitário de herói dos pobres.\nQual é a análise da predicação e dos termos em 1 e 2?",
            [
                "Em 1 temos um verbo de ligação e em 2 temos um verbo intransitivo de chamamento oral.",
                "Em 1 e 2 o verbo comporta-se como intransitivo acompanhado apenas de vocativos solenes.",
                "Em 1 o verbo é bitransitivo e em 2 o verbo é transitivo indireto com preposição obrigatória de.",
                "Em ambos os casos o verbo é transitivo indireto exigindo a preposição para em todas as frases.",
                "Em 1 'chamar' significa convocar (VTD com objeto 'o filho'); em 2 é transitivo com Predicativo do Objeto ('de herói dos pobres')."
            ],
            "Alternativa (E).",
            "Analisar o primeiro emprego: 'chamar' no sentido de convidar/convocar atua puramente como VTD ('chamou o filho').",
            "Analisar o segundo emprego: 'chamar' no sentido de qualificar/apelidar rege Objeto Direto ('o líder') e Predicativo do Objeto ('de herói')."
        ),
        # Q53 (A)
        (
            "Analise a oração: 'Os atletas da equipe escolar chegaram cansados do torneio regional'. Por que o predicado é classificado como Verbo-Nominal?",
            [
                "Porque possui dois núcleos: um núcleo verbal de ação (o verbo intransitivo 'chegaram') e um núcleo nominal de estado ('cansados').",
                "Porque a frase possui dois verbos conjugados na terceira pessoa do plural sem conjunção aditiva.",
                "Porque o sujeito é composto por atletas e professores que participaram das competições da semana.",
                "Porque o termo 'do torneio regional' funciona como objeto indireto com preposição gramatical regida.",
                "Porque frases sobre esportes coletivos exigem compulsoriamente a classificação de predicado verbo-nominal."
            ],
            "Alternativa (A).",
            "Identificar a fusão semântica de dois processos no mesmo predicado: a ação física de chegada e o estado físico dos agentes.",
            "Constatar a coexistência de núcleo verbal ('chegaram' $\rightarrow$ VI) e núcleo nominal ('cansados' $\rightarrow$ predicativo do sujeito)."
        ),
        # Q54 (B)
        (
            "Considere os enunciados:\nI. O jovem necessita de novos livros para o estudo.\nII. A leitura de novos livros enriquece a mente dos estudantes.\nQual é a diferença sintática entre o termo 'de novos livros' em I e em II?",
            [
                "Em I é um adjunto adverbial de instrumento e em II é um objeto direto com preposição poética de.",
                "Em I é Objeto Indireto (completa o VTI 'necessita'); em II é Complemento Nominal (completa o substantivo abstrato 'leitura').",
                "Ambos os termos são objetos indiretos que completam verbos transitivos indiretos colocados no início da frase.",
                "Em I temos um sujeito paciente e em II temos um aposto explicativo que define o que são livros didáticos.",
                "Em I é predicativo do sujeito e em II é adjunto adnominal de posse que indica quem comprou as obras."
            ],
            "Alternativa (B).",
            "Diferenciar a regência verbal da regência nominal: em I, o termo completa o verbo VTI 'necessita' $\rightarrow$ Objeto Indireto.",
            "Observar que em II o termo completa o substantivo abstrato derivado de verbo 'leitura' com sentido paciente $\rightarrow$ Complemento Nominal."
        ),
        # Q55 (C)
        (
            "Na linguagem coloquial diária, ouve-se com frequência: 'Eu assisti o jogo na televisão ontem'. Por que essa construção é autuada como desvio sintático na norma culta e qual é a correção?",
            [
                "Porque jogos de futebol não podem ser transmitidos por televisões em dias de semana normais.",
                "Porque o verbo 'assistir' é intransitivo e não aceita nenhum termo colocado após a sua pronúncia oral.",
                "Porque no sentido de presenciar o verbo é VTI e rege a preposição 'a', devendo ser corrigido para 'assisti ao jogo'.",
                "Porque a palavra 'televisão' deveria ter sido escrita com a primeira letra maiúscula por ser aparelho moderno.",
                "Porque o pronome 'Eu' deve ser compulsoriamente omitido em todas as frases de narrativas em prosa."
            ],
            "Alternativa (C).",
            "Identificar a divergência entre a gramática do uso oral informal e a gramática prescritiva tradicional da língua.",
            "Reconhecer que na norma culta formal o verbo 'assistir' (ver/presenciar) exige a regência prepositiva: 'assisti ao jogo'."
        ),
        # Q56 (D)
        (
            "Analise a oração do texto científico: 'As plantas absorvem água do solo e fornecem oxigênio para a atmosfera'. Quais são os tipos de transitividade dos verbos 'absorvem' e 'fornecem'?",
            [
                "Ambos são verbos intransitivos acompanhados apenas por adjuntos adverbiais de ecologia vegetal.",
                "O verbo 'absorvem' é de ligação e o verbo 'fornecem' é transitivo indireto com preposição em.",
                "O verbo 'absorvem' é bitransitivo e o verbo 'fornecem' é transitivo direto sem complementos adicionais.",
                "'Absorvem' é VTD (OD: 'água'); 'fornecem' é VTDI (OD: 'oxigênio'; OI: 'para a atmosfera').",
                "Ambos os verbos são transitivos indiretos que exigem preposições gramaticais idênticas no período."
            ],
            "Alternativa (D).",
            "Analisar o primeiro verbo: 'absorvem' liga-se diretamente ao paciente 'água' (VTD).",
            "Analisar o segundo verbo: 'fornecem' projeta duplo complemento, o que fornecem ('oxigênio' $\rightarrow$ OD) e para quem ('para a atmosfera' $\rightarrow$ OI), caracterizando o VTDI."
        ),
        # Q57 (E)
        (
            "Considere a frase: 'Aquela atitude impensada custou lágrimas amargas ao jovem estudante'. Como o verbo 'custou' se comporta sintaticamente nessa construção?",
            [
                "Como verbo intransitivo, pois chorar lágrimas é uma reação física que não precisa de complementação.",
                "Como verbo transitivo direto simples, sendo 'ao jovem estudante' um adjunto adverbial de companhia de estudo.",
                "Como verbo de ligação que une a atitude do aluno a um estado emocional permanente de tristeza profunda.",
                "Como verbo transitivo indireto que rege apenas a preposição 'a' sem aceitar nenhum outro termo na oração.",
                "Como Verbo Transitivo Direto e Indireto (VTDI): Objeto Direto 'lágrimas amargas' e Objeto Indireto 'ao jovem estudante'."
            ],
            "Alternativa (E).",
            "Superar a visão puramente financeira do verbo custar e analisar sua sintaxe no sentido de acarretar/causar prejuízo.",
            "Constatar a estrutura bitransitiva plena: custou o quê? ('lágrimas amargas' $\rightarrow$ OD) a quem? ('ao jovem estudante' $\rightarrow$ OI)."
        ),
        # Q58 (A)
        (
            "Em provérbios como 'Quem ama o feio, bonito lhe parece', qual análise sintática descreve o comportamento dos verbos?",
            [
                "'Ama' é Transitivo Direto (objeto direto: 'o feio') e 'parece' é Verbo de Ligação com 'bonito' como Predicativo.",
                "Ambos os verbos comportam-se como intransitivos que expressam sabedoria popular de gerações antigas.",
                "'Ama' é verbo de ligação e 'parece' é transitivo indireto acompanhado de adjunto adverbial de beleza.",
                "A frase apresenta um erro grave de regência que impede a identificação de qualquer sujeito gramatical.",
                "O pronome 'lhe' funciona como sujeito paciente de uma oração passiva truncada pela tradição oral."
            ],
            "Alternativa (A).",
            "Analisar a primeira oração: 'ama' é VTD cujo objeto direto substantivado é 'o feio'.",
            "Analisar a segunda oração: 'parece' é verbo de ligação que conecta o sujeito implícito ao atributo de estado 'bonito' (predicativo)."
        ),
        # Q59 (B)
        (
            "Considere o diálogo:\n- Você já leu o livro de aventuras que a professora indicou?\n- Sim, já li durante o fim de semana.\nNa resposta, o que aconteceu com o complemento do verbo 'li'?",
            [
                "O verbo transformou-se em verbo de ligação porque não há palavras escritas após a sua pronúncia.",
                "Ocorreu a elipse do objeto direto ('o livro'), perfeitamente recuperável pelo contexto discursivo prévio.",
                "Houve a criação de um sujeito indeterminado que não sabe qual foi a história narrada na obra literária.",
                "O verbo passou a ser transitivo indireto regido pela preposição 'durante' que indica companhia de leitura.",
                "A resposta cometeu um vício de linguagem que anula o sentido comunicativo na língua portuguesa culta."
            ],
            "Alternativa (B).",
            "Reconhecer o mecanismo coesivo da elipse na língua viva em uso: a omissão intencional de termo já expresso.",
            "Constatar que 'ler' permanece semanticamente transitivo direto, com seu Objeto Direto ('o livro') pressuposto e recuperado anafóricamente."
        ),
        # Q60 (C)
        (
            "Ao concluir o estudo de predicação e transitividade verbal no 7º ano, qual síntese teórica expressa a importância do verbo para a coesão textual?",
            [
                "O verbo serve apenas para indicar se a história acontece no tempo presente ou no tempo pretérito perfeito.",
                "O domínio da transitividade é útil apenas para memorizar regras mecânicas para testes de múltipla escolha.",
                "O verbo é o arquiteto sintático que projeta a malha da oração, articulando termos essenciais e integrantes com precisão de sentido.",
                "A classificação verbal substitui a necessidade de estudar regras de pontuação, ortografia e figuras de linguagem.",
                "A transitividade estabelece que todos os verbos em língua portuguesa devem possuir exatamente dois objetos preposicionados."
            ],
            "Alternativa (C).",
            "Sintetizar as habilidades EF07LP04 e EF07LP05 da BNCC: a centralidade do verbo na arquitetura sintática e semântica da oração.",
            "Reconhecer que dominar a predicação capacita o estudante a estruturar enunciados claros, evitar ambiguidades e redigir com rigor e expressividade."
        )
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data_basico, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_inter, 1):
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF07LP04 | dificuldade: {dif} | objeto: predicacao-transitividade-verbal -->\n"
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

- BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
- GARCIA, Othon M. **Comunicação em Prosa Moderna**. 27. ed. Rio de Janeiro: FGV, 2010.
- PERINI, Mário A. **Gramática Descritiva do Português**. São Paulo: Ática, 2001.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

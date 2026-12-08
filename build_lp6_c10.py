# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 10 de Língua Portuguesa - 6º Ano:
Objeto: Sintaxe II: Termos Essenciais da Oração — Tipologia do Sujeito, Introdução ao Predicado e Concordância Verbal
Habilidades: EF06LP06, EF06LP11
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-10-sintaxe-sujeito-predicado/ebooks/ef06lp06-ef06lp11-sujeito-predicado-exercicios.md"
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
série: "6º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Sintaxe"
objeto_de_conhecimento: "Sintaxe II: Termos Essenciais da Oração — Tipologia do Sujeito, Introdução ao Predicado e Concordância Verbal"
habilidades: "EF06LP06, EF06LP11"
ebook_fonte: "ef06lp06-ef06lp11-sujeito-predicado.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Tipologia do Sujeito, Predicado e Concordância Verbal

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "O que é o sujeito na estrutura sintática de uma oração?",
            [
                "O termo da oração com o qual o verbo estabelece concordância gramatical em número e pessoa.",
                "Uma palavra que indica apenas o tempo em que a história acontece no livro.",
                "O sinal de pontuação obrigatório colocado no final de cada parágrafo.",
                "O nome do autor que assina o poema no rodapé da página.",
                "Um adjetivo longo que expressa alegria nas frases afirmativas."
            ],
            "O sujeito é o termo sintático sobre o qual se projeta uma declaração e que concorda em número e pessoa com o verbo."
        ),
        # Q02 (B)
        (
            "Na oração 'A talentosa pintora expôs seus quadros na galeria', qual termo atua como sujeito?",
            [
                "expôs seus quadros",
                "A talentosa pintora",
                "na galeria de arte",
                "seus quadros coloridos",
                "pintora expôs"
            ],
            "O sujeito determinado simples é 'A talentosa pintora', termo sobre o qual se declara a ação verbal."
        ),
        # Q03 (C)
        (
            "Identifique o núcleo do sujeito na oração: 'Os alunos curiosos visitaram o museu de ciências'.",
            [
                "visitavam",
                "curiosos",
                "alunos",
                "museu",
                "ciências"
            ],
            "O núcleo do sujeito é o substantivo principal 'alunos', sem determinantes ou modificadores."
        ),
        # Q04 (D)
        (
            "Como se define um sujeito simples na gramática escolar?",
            [
                "Aquele que possui mais de cinco verbos coordenados no predicado.",
                "Aquele que nunca pode ser identificado pelo leitor do texto.",
                "Aquele composto por dois substantivos próprios ligados pela conjunção e.",
                "Aquele que é constituído por apenas um único núcleo substantivo ou pronominal.",
                "Aquele que aparece somente em poemas antigos rimados."
            ],
            "O sujeito simples apresenta um só núcleo significativo explícito na oração."
        ),
        # Q05 (E)
        (
            "Qual das seguintes frases exemplifica perfeitamente a presença de um sujeito composto?",
            [
                "O gato dormiu calmamente no tapete felpudo da sala.",
                "A árvore frutífera produziu muitas mangas saborosas.",
                "As crianças brincavam alegres no parquinho do bairro.",
                "O velho marinheiro contava histórias fantásticas do mar.",
                "O vento e a chuva derrubaram as folhas secas do jardim."
            ],
            "O sujeito 'O vento e a chuva' possui dois núcleos substantivos ('vento' e 'chuva'), sendo composto."
        ),
        # Q06 (B)
        (
            "No enunciado 'Comemos uma deliciosa torta de maçã no café', como se classifica o sujeito?",
            [
                "Sujeito composto por duas pessoas.",
                "Sujeito oculto (desinencial), identificado pela terminação verbal do pronome nós.",
                "Sujeito indeterminado sem nenhum agente conhecido.",
                "Oração sem sujeito porque trata de alimento.",
                "Sujeito paciente que sofre a ação de cozinhar."
            ],
            "A desinência verbal '-mos' em 'Comemos' identifica inequivocamente a 1ª pessoa do plural (nós)."
        ),
        # Q07 (C)
        (
            "O que caracteriza formalmente o predicado de uma oração?",
            [
                "Ser um termo que nunca pode conter formas verbais.",
                "Ser composto apenas por nomes próprios em ordem alfabética.",
                "Ser o segmento que contém o verbo e projeta a declaração sobre o sujeito.",
                "Ser uma palavra estrangeira sem tradução conhecida.",
                "Ser um pronome de tratamento posicionado no início da frase."
            ],
            "O predicado é a parte da oração que contém o verbo e traz a declaração informacional a respeito do sujeito."
        ),
        # Q08 (D)
        (
            "Na oração 'O mar revolto rugia durante a tempestade', qual é o predicado?",
            [
                "O mar revolto",
                "O mar durante a tempestade",
                "revolto rugia",
                "rugia durante a tempestade",
                "tempestade do mar"
            ],
            "Retirando o sujeito ('O mar revolto'), tudo o que resta compõe o predicado: 'rugia durante a tempestade'."
        ),
        # Q09 (E)
        (
            "Qual é o núcleo de um Predicado Verbal?",
            [
                "Um adjetivo qualificativo singular.",
                "Um pronome possessivo masculino.",
                "Uma conjunção adversativa de contraste.",
                "Um substantivo abstrato derivado de adjetivo.",
                "Um verbo significativo (nocional) que exprime ação ou acontecimento."
            ],
            "No predicado verbal, o núcleo é necessariamente um verbo com conteúdo semântico pleno de ação ou processo."
        ),
        # Q10 (A)
        (
            "Identifique a oração cujo predicado é exclusivamente verbal:",
            [
                "O jovem nadador atravessou a piscina em tempo recorde.",
                "A água da lagoa estava muito gelada pela manhã.",
                "O cientista parecia cansado após a longa pesquisa.",
                "Aquele casarão antigo permaneceu abandonado no bairro.",
                "O céu continuava nublado e escuro ao entardecer."
            ],
            "'atravessou a piscina' tem como núcleo o verbo de ação 'atravessou', configurando predicado verbal."
        ),
        # Q11 (C)
        (
            "O que é um verbo de ligação no estudo da sintaxe?",
            [
                "Um verbo de ação enérgica que dispensa complementos.",
                "Um verbo que expressa sons de animais no ambiente rural.",
                "Um verbo que serve como ponte entre o sujeito e uma qualidade ou estado temporário.",
                "Um verbo que só pode ser conjugado no tempo futuro do pretérito.",
                "Um verbo impessoal que descreve tempestades no inverno."
            ],
            "O verbo de ligação não indica ação, mas liga o sujeito ao seu predicativo (estado, qualidade ou condição)."
        ),
        # Q12 (D)
        (
            "Em 'A biblioteca municipal permanece silenciosa', qual palavra funciona como predicativo do sujeito?",
            [
                "A",
                "biblioteca",
                "municipal",
                "silenciosa",
                "permanece"
            ],
            "'silenciosa' é o predicativo do sujeito, atribuindo uma qualidade/estado à biblioteca municipal."
        ),
        # Q13 (E)
        (
            "Como se classifica o predicado na oração 'Os exploradores estavam exaustos após a caminhada'?",
            [
                "Predicado verbal de movimento rápido.",
                "Predicado composto por três ações consecutivas.",
                "Predicado sem núcleo expresso no texto.",
                "Predicado oracional com verbo impessoal meteorológico.",
                "Predicado nominal, formado por verbo de ligação e predicativo do sujeito."
            ],
            "A estrutura apresenta verbo de ligação ('estavam') + predicativo do sujeito ('exaustos'), logo é nominal."
        ),
        # Q14 (A)
        (
            "Assinale o exemplo que ilustra a ocorrência de oração sem sujeito (sujeito inexistente):",
            [
                "Choveu granizo durante toda a tarde no vale verdejante.",
                "O agricultor comemorou a chegada das chuvas na fazenda.",
                "As nuvens pesadas cobriram as montanhas da região.",
                "Nós ouvimos o barulho dos trovões na colina distante.",
                "Um raio brilhante cortou o céu estrelado do campo."
            ],
            "Verbos que exprimem fenômenos meteorológicos em sentido literal (como 'chover') formam oração sem sujeito."
        ),
        # Q15 (B)
        (
            "Em relação ao verbo 'haver' com sentido de 'existir', como deve ser feita a sua flexão na norma-padrão?",
            [
                "Deve ir para o plural sempre que o termo seguinte estiver no plural.",
                "Deve permanecer invariavelmente na 3ª pessoa do singular por ser impessoal.",
                "Deve concordar com o primeiro adjetivo da oração.",
                "Deve ser usado exclusivamente no pretérito imperfeito.",
                "Deve receber o pronome se para indicar sujeito plural."
            ],
            "O verbo 'haver' com significado de existir é impessoal e fica obrigatoriamente na 3ª pessoa do singular."
        ),
        # Q16 (D)
        (
            "Na oração 'Havia muitos livros raros na estante antiga', qual é a função sintática de 'muitos livros raros'?",
            [
                "Sujeito simples determinado no plural.",
                "Sujeito composto com três núcleos nominais.",
                "Predicativo do sujeito em posição invertida.",
                "Objeto direto do verbo impessoal haver.",
                "Vocativo que interpela o leitor do texto."
            ],
            "Sendo o verbo 'haver' impessoal (oração sem sujeito), o termo que o complementa atua como objeto direto."
        ),
        # Q17 (E)
        (
            "Assinale o enunciado em que o sujeito é indeterminado:",
            [
                "O engenheiro revisou os cálculos da ponte estaiada.",
                "Nós preparamos o laboratório para o novo experimento.",
                "A turma do 6º ano entregou a maquete no prazo.",
                "Eles viajaram cedo para participar da conferência.",
                "Bateram palmas no portão da casa durante a manhã."
            ],
            "O verbo na 3ª pessoa do plural sem sujeito expresso nem antecedente contextualmente conhecido indetermina o agente."
        ),
        # Q18 (A)
        (
            "Qual é a regra geral de concordância verbal entre o sujeito e o verbo?",
            [
                "O verbo concorda formalmente com o núcleo do sujeito em número e pessoa.",
                "O verbo deve concordar sempre com o último advérbio da frase.",
                "O verbo fica sempre no singular, independentemente do sujeito.",
                "O verbo só concorda com adjetivos que estejam no feminino.",
                "O verbo varia apenas quando o sujeito for um pronome de tratamento."
            ],
            "A regra geral da língua estabelece que o verbo concorda em número (singular/plural) e pessoa com o núcleo do sujeito."
        ),
        # Q19 (B)
        (
            "Na oração 'A multidão aplaudiu o discurso do professor', por que o verbo ficou no singular?",
            [
                "Porque o sujeito é composto por várias pessoas anônimas.",
                "Porque concorda com o núcleo coletivo singular 'multidão'.",
                "Porque verbos de aplauso são gramaticalmente impessoais.",
                "Porque o predicado é nominal e não exige concordância.",
                "Porque a palavra 'discurso' atraiu o verbo para o masculino."
            ],
            "Mesmo designando conjunto de seres, o núcleo substantivo 'multidão' está no singular, exigindo verbo singular."
        ),
        # Q20 (C)
        (
            "Aponte a frase que apresenta um desvio nas normas de concordância do verbo:",
            [
                "O aluno e a aluna leram o mesmo livro literário.",
                "Nós comparecemos pontualmente à reunião de pais.",
                "Fazem cinco anos que aquele museu foi reformado.",
                "Havia muitos visitantes na feira de artesanato local.",
                "O relógio da torre soou as doze badaladas da meia-noite."
            ],
            "O verbo 'fazer' indicando tempo decorrido é impessoal e deve ficar no singular: 'Faz cinco anos'."
        )
    ]

    q_data_int = [
        # Q21 (E)
        (
            "Considere a oração: 'O canto harmonioso dos pássaros encantava os visitantes'. Qual é o núcleo do sujeito?",
            [
                "harmonioso",
                "pássaros",
                "visitantes",
                "encantava",
                "canto"
            ],
            "O núcleo do sujeito é 'canto' (substantivo que comanda o verbo singular 'encantava'). 'dos pássaros' é adjunto preposicionado."
        ),
        # Q22 (A)
        (
            "Por que o termo 'dos pássaros' na oração anterior não pode ser considerado o núcleo do sujeito?",
            [
                "Porque o núcleo do sujeito nunca pode vir introduzido por preposição exigida pelo verbo.",
                "Porque palavras no plural nunca atuam como núcleo de nada na oração.",
                "Porque pássaros é um substantivo próprio da língua portuguesa.",
                "Porque a palavra pássaros funciona obrigatoriamente como advérbio.",
                "Porque os animais não podem ser agentes em orações narrativas."
            ],
            "Na sintaxe da língua portuguesa, o núcleo do sujeito não pode ser preposicionado."
        ),
        # Q23 (B)
        (
            "Na frase 'Viajaremos no início das férias escolares', que elemento sintático permite identificar o sujeito?",
            [
                "A palavra férias que indica o tempo de lazer.",
                "A desinência número-pessoal -mos na terminação do verbo.",
                "A preposição no que introduz o adjunto adverbial.",
                "A ausência de vírgulas entre os termos do período.",
                "O ponto-final posicionado no encerramento da frase."
            ],
            "A terminação verbal '-mos' marca a 1ª pessoa do plural (nós), caracterizando o sujeito oculto/desinencial."
        ),
        # Q24 (C)
        (
            "Em 'Os jogadores entraram no campo concentrados', como se classifica o predicado?",
            [
                "Predicado nominal com verbo de ligação oculto.",
                "Predicado verbal puro sem nenhum atributo adjetivo.",
                "Predicado verbo-nominal, pois reúne verbo nocional de ação e predicativo do sujeito.",
                "Predicado oracional impessoal que exprime estado físico.",
                "Predicado transitivo indireto com preposição obrigatória."
            ],
            "Possui dois núcleos: o verbo nocional 'entraram' (ação) e o adjetivo 'concentrados' (predicativo do sujeito)."
        ),
        # Q25 (D)
        (
            "Observe as orações: I. 'O rapaz andava depressa pela calçada' e II. 'O rapaz andava triste pelos cantos'. O verbo 'andar' tem a mesma função sintática?",
            [
                "Sim, em ambas o verbo é de ligação indicando estado passageiro.",
                "Sim, em ambas o verbo exprime a ação física de caminhar com rapidez.",
                "Não, na oração I é de ligação e na oração II é transitivo direto.",
                "Não, na oração I é verbo de ação (predicado verbal) e na oração II é verbo de ligação (predicado nominal).",
                "Não, na oração I é impessoal e na oração II tem sujeito indeterminado."
            ],
            "Em I, 'andar' expressa ação física (caminhar). Em II, funciona como verbo de ligação ligando o sujeito ao estado 'triste'."
        ),
        # Q26 (A)
        (
            "Em 'Precisa-se de colaboradores experientes na oficina', qual é a classificação do sujeito?",
            [
                "Sujeito indeterminado com o pronome 'se' como índice de indeterminação do sujeito.",
                "Sujeito simples representado pelo termo 'de colaboradores'.",
                "Sujeito composto formado por oficina e colaboradores.",
                "Sujeito oculto recuperado pelo contexto profissional da oficina.",
                "Oração sem sujeito porque o verbo expressa necessidade humana."
            ],
            "Com verbo transitivo indireto ('precisar de') + 'se', o pronome atua como índice de indeterminação do sujeito."
        ),
        # Q27 (B)
        (
            "Considere a frase: 'Chegaram o coordenador pedagógico e os professores da escola'. O que justifica o verbo no plural?",
            [
                "O verbo concorda apenas com a palavra escola colocada no final.",
                "O verbo concorda no plural com a totalidade do sujeito composto posposto.",
                "O verbo é impessoal e deve ficar sempre na 3ª pessoa do plural.",
                "O pronome coordenador atrai a flexão plural de modo compulsório.",
                "A presença de adjuntos adverbiais de lugar no predicado verbal."
            ],
            "Quando o sujeito composto está posposto, o verbo pode concordar no plural com a soma dos núcleos ('coordenador' e 'professores')."
        ),
        # Q28 (C)
        (
            "No caso da questão anterior, que outra forma de concordância seria aceita pela norma culta?",
            [
                "Chegamos o coordenador e os professores.",
                "Chegavam o coordenador e os professores.",
                "Chegou o coordenador pedagógico e os professores da escola.",
                "Havia chegado os professores da escola.",
                "Chegais o coordenador e a equipe de professores."
            ],
            "Com sujeito composto posposto, a norma admite concordar no plural com todos ou no singular com o núcleo mais próximo ('coordenador')."
        ),
        # Q29 (D)
        (
            "Analise a concordância em: 'Eu, minha prima e Lucas organizaremos a feira de livros'. Por que o verbo está na 1ª pessoa do plural?",
            [
                "Porque o nome Lucas atrai a 1ª pessoa do singular.",
                "Porque feira de livros é um substantivo que exige plural.",
                "Porque a conjunção aditiva e anula a presença da 3ª pessoa.",
                "Porque a 1ª pessoa (Eu) tem primazia na concordância sobre as demais pessoas gramaticais.",
                "Porque orações no futuro só aceitam verbos terminados em -emos."
            ],
            "Havendo pessoas gramaticais distintas no sujeito composto, a 1ª pessoa (Eu) prevalece sobre a 2ª e a 3ª (Eu + tu/ele = Nós)."
        ),
        # Q30 (E)
        (
            "Em 'Choveram felicitações e abraços calorosos pelo aniversário', qual é a classificação do sujeito?",
            [
                "Oração sem sujeito por se tratar do verbo meteorológico chover.",
                "Sujeito indeterminado com sentido de surpresa familiar.",
                "Sujeito oculto recuperado pelo termo aniversário.",
                "Sujeito simples cujo único núcleo é a palavra chuva.",
                "Sujeito composto em sentido figurado com os núcleos 'felicitações' e 'abraços'."
            ],
            "Em sentido conotativo/figurado, verbos de fenômenos da natureza adquirem sujeito pleno e concordam com ele ('felicitações e abraços')."
        ),
        # Q31 (B)
        (
            "Qual das frases abaixo atende com perfeição às normas cultas de concordância verbal com o verbo 'haver'?",
            [
                "Haviam muitas dúvidas entre os estudantes da sala.",
                "Houve vários incidentes imprevistos durante a excursão.",
                "Houveram excelentes oportunidades de emprego no setor.",
                "Devem haver muitas soluções criativas para o enigma.",
                "Vão haver comemorações especiais no final do campeonato."
            ],
            "O verbo 'haver' no sentido de ocorrer ou existir é impessoal e permanece estritamente na 3ª pessoa do singular ('Houve vários incidentes')."
        ),
        # Q32 (C)
        (
            "No enunciado 'O cardume nadava ligeiro pelas águas claras do recife', a palavra 'cardume' funciona como:",
            [
                "Predicativo do sujeito que indica a velocidade dos peixes.",
                "Núcleo do predicado verbal que exprime a movimentação.",
                "Núcleo do sujeito simples coletivo singular, justificando o verbo 'nadava'.",
                "Adjunto adverbial de modo que qualifica o nado marinho.",
                "Objeto direto do verbo intransitivo nadar."
            ],
            "'Cardume' é o núcleo do sujeito simples coletivo no singular; o verbo fica na 3ª pessoa do singular em concordância direta."
        ),
        # Q33 (D)
        (
            "Na oração 'A plateia de torcedores gritava entusiasmada', como se justifica a flexão verbal e adjetival?",
            [
                "O verbo e o adjetivo concordam no plural com a palavra torcedores.",
                "O verbo fica no neutro e o adjetivo concorda com a palavra estádio.",
                "O verbo é impessoal e o adjetivo funciona como sujeito simples.",
                "O verbo e o adjetivo concordam em gênero e número com o núcleo singular feminino plateia.",
                "Trata-se de uma anomalia sintática que viola a gramática normativa."
            ],
            "Tanto o verbo ('gritava') quanto o predicativo ('entusiasmada') concordam formalmente com o núcleo do sujeito 'plateia'."
        ),
        # Q34 (E)
        (
            "Qual das opções abaixo ilustra o emprego de sujeito indeterminado construído com verbo na 3ª pessoa do plural?",
            [
                "Os vizinhos consertaram a cerca de madeira do sítio.",
                "Meus primos chegaram pontualmente para o almoço festivo.",
                "Todos os funcionários assinaram o livro de ponto.",
                "Os pássaros construíram seus ninhos na primavera.",
                "Comentaram sobre a inauguração da nova pista de skate."
            ],
            "'Comentaram sobre...' tem verbo na 3ª pessoa do plural sem sujeito expresso e sem menção anterior a quem comentou."
        ),
        # Q35 (A)
        (
            "Em 'A notícia da vitória deixou os atletas eufóricos', a palavra 'eufóricos' desempenha qual função sintática?",
            [
                "Predicativo do objeto direto 'os atletas'.",
                "Predicativo do sujeito 'A notícia da vitória'.",
                "Núcleo do sujeito composto da oração.",
                "Adjunto adverbial de modo da vitória.",
                "Objeto indireto preposicionado da notícia."
            ],
            "'eufóricos' atribui um estado/qualidade transitória ao objeto direto 'os atletas', sendo predicativo do objeto."
        ),
        # Q36 (C)
        (
            "Identifique o enunciado estruturado por verbo 'fazer' impessoal indicando tempo decorrido:",
            [
                "O sapateiro fez um belo par de sapatos de couro.",
                "As crianças fizeram um castelo de areia na praia.",
                "Faz dois meses que não visitamos a casa dos avós.",
                "Ela fez todos os exercícios de matemática com capricho.",
                "Nós faremos uma festa surpresa para o professor de história."
            ],
            "O verbo 'fazer' indicando tempo cronológico decorrido é impessoal, constituindo oração sem sujeito."
        ),
        # Q37 (D)
        (
            "Observe o enunciado: 'Vendeu-se a antiga propriedade da família'. Qual é a função do termo 'a antiga propriedade da família'?",
            [
                "Objeto direto preposicionado do verbo vender.",
                "Adjunto adverbial de lugar da transação comercial.",
                "Complemento nominal de antiga propriedade.",
                "Sujeito paciente da oração em voz passiva sintética.",
                "Predicativo do sujeito em período composto."
            ],
            "Com verbo transitivo direto + 'se' apassivador, o termo paciente ('a antiga propriedade') é o sujeito da oração (que foi vendida)."
        ),
        # Q38 (E)
        (
            "Em qual das alternativas a flexão do verbo 'haver' contraria as regras gramaticais da língua culta?",
            [
                "O professor e a diretora conversaram com os responsáveis.",
                "Nós terminamos o projeto de ciências dentro do prazo estipulado.",
                "O arquiteto e o engenheiro aprovaram a nova planta da casa.",
                "Havia esperanças reais de medalhas nos jogos olímpicos.",
                "Haviam muitas pessoas esperando o ônibus na parada central."
            ],
            "O verbo 'haver' com sentido de existir não vai para o plural. A forma correta é 'Havia muitas pessoas esperando...'."
        ),
        # Q39 (A)
        (
            "Na oração 'Surgiram no horizonte montanhas cobertas de neve', qual é o sujeito do verbo 'surgiram'?",
            [
                "montanhas cobertas de neve",
                "no horizonte distante",
                "neve das montanhas",
                "horizonte coberto",
                "sujeito indeterminado"
            ],
            "A ordem da oração está invertida (Predicado + Sujeito). O que surgiu? 'montanhas cobertas de neve' (sujeito simples determinado)."
        ),
        # Q40 (B)
        (
            "Por que na oração da questão anterior o verbo 'surgiram' foi flexionado na 3ª pessoa do plural?",
            [
                "Porque o adjunto adverbial horizonte está no plural.",
                "Porque concorda com o núcleo do sujeito posposto 'montanhas'.",
                "Porque verbos de surgimento são gramaticalmente impessoais.",
                "Porque há um pronome relativo oculto antes de montanhas.",
                "Porque a neve exerce atração fonética sobre a consoante r."
            ],
            "O núcleo do sujeito é 'montanhas' (plural), exigindo a concordância do verbo no plural ('surgiram montanhas')."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise as orações:\n1. 'Anoiteceu repentinamente no vilarejo alpino.'\n2. 'O céu amanheceu cinzento e tempestuoso.'\nComo se classificam os sujeitos de 1 e 2?",
            [
                "Ambas são orações sem sujeito porque trazem verbos meteorológicos.",
                "Em 1 o sujeito é composto e em 2 o sujeito é indeterminado.",
                "Em 1 o sujeito é vilarejo e em 2 o sujeito é cinzento.",
                "Em 1 temos oração sem sujeito (fenômeno literal); em 2 temos sujeito simples ('O céu') com predicado verbo-nominal.",
                "Em ambas o sujeito é oculto e recuperável pela desinência da 3ª pessoa."
            ],
            "Alternativa (D).",
            "Identificar em 1 o uso do verbo 'anoitecer' em sentido literal, configurando oração sem sujeito por impessoalidade.",
            "Reconhecer em 2 que o substantivo 'O céu' funciona como sujeito simples determinado do verbo 'amanheceu', que atua com valor de estado associado ao predicativo 'cinzento'."
        ),
        # Q42 (E)
        (
            "Considere o texto: 'Os pesquisadores examinaram os fósseis da caverna. Encontraram vestígios de uma fogueira pré-histórica.' Qual é a classificação do sujeito de 'Encontraram'?",
            [
                "Sujeito indeterminado, pois o verbo está na 3ª pessoa do plural.",
                "Oração sem sujeito por se tratar de descoberta arqueológica antiga.",
                "Sujeito inexistente devido à distância no tempo pré-histórico.",
                "Sujeito composto pelos fósseis e pela fogueira da caverna.",
                "Sujeito oculto (elíptico), pois o termo antecedente 'Os pesquisadores' é recuperado pelo contexto narrativo."
            ],
            "Alternativa (E).",
            "Avaliar a regra discursiva: verbo na 3ª pessoa do plural só é indeterminado se não houver referência anterior ao agente.",
            "Constatar que o período anterior cita expressamente 'Os pesquisadores', tornando o sujeito da segunda oração determinado e elíptico (oculto)."
        ),
        # Q43 (A)
        (
            "Avalie a frase: 'Vende-se esta bicicleta de corrida'. O que ocorre sintaticamente com o termo 'esta bicicleta de corrida'?",
            [
                "É o sujeito paciente da oração, comandando o verbo no singular.",
                "É o objeto direto de um verbo com sujeito indeterminado.",
                "É o predicativo do sujeito em uma construção nominal pura.",
                "É um adjunto adverbial de instrumento esportivo.",
                "É o vocativo que interpela o comprador em anúncios."
            ],
            "Alternativa (A).",
            "Analisar a função da partícula 'se' associada a verbo transitivo direto ('vender'), atuando como partícula apassivadora.",
            "Concluir que na voz passiva sintética o termo paciente 'esta bicicleta' assume a função de sujeito gramatical, exigindo concordância no singular."
        ),
        # Q44 (B)
        (
            "Se a frase anterior fosse alterada para o plural ('estas bicicletas de corrida'), qual seria a flexão correta do verbo segundo a norma culta?",
            [
                "Vende-se estas bicicletas de corrida.",
                "Vendem-se estas bicicletas de corrida.",
                "Venderam-se estas bicicletas de corrida.",
                "Vai vender-se estas bicicletas de corrida.",
                "Tem vendido-se estas bicicletas de corrida."
            ],
            "Alternativa (B).",
            "Constatar que o sujeito paciente passa a ser plural ('estas bicicletas de corrida').",
            "Aplicar a regra de concordância da voz passiva sintética: o verbo transitivo direto deve flexionar-se na 3ª pessoa do plural ('Vendem-se')."
        ),
        # Q45 (C)
        (
            "Analise a concordância na locução verbal impessoal: 'Vai fazer dez dias que não chove na região'. Se substituirmos 'dez dias' por 'três meses', como fica a locução?",
            [
                "Vão fazer três meses que não chove na região.",
                "Vão fazerem três meses que não chove na região.",
                "Vai fazer três meses que não chove na região.",
                "Vão haver três meses que não chove na região.",
                "Farão três meses que não chove na região."
            ],
            "Alternativa (C).",
            "Reconhecer que o verbo principal 'fazer' é impessoal quando indica tempo decorrido.",
            "Aplicar a regra das locuções verbais: a impessoalidade do verbo principal transmite-se ao verbo auxiliar ('ir'), mantendo a locução no singular ('Vai fazer')."
        ),
        # Q46 (D)
        (
            "Considere o enunciado: 'Devem existir muitos caminhos alternativos para a montanha'. Por que o verbo auxiliar 'devem' foi flexionado no plural?",
            [
                "Porque o verbo dever é sempre impessoal na língua padrão.",
                "Porque existe um sujeito indeterminado que comanda a oração.",
                "Porque montanha é um substantivo que exige concordância plural.",
                "Porque o verbo principal 'existir' é pessoal e seu sujeito é o termo plural 'muitos caminhos alternativos'.",
                "Porque a preposição para atrai a concordância do auxiliar."
            ],
            "Alternativa (D).",
            "Distinguir a regência dos verbos: 'existir' é verbo pessoal pleno e admite sujeito com o qual concorda formalmente.",
            "Verificar que o sujeito plural 'muitos caminhos alternativos' comanda a concordância da locução verbal inteira, levando o auxiliar para o plural ('Devem existir')."
        ),
        # Q47 (E)
        (
            "Em relação à frase 'Deveria haver mais oportunidades para os jovens no mercado', por que o verbo auxiliar permanece no singular?",
            [
                "Porque a palavra oportunidades está no plural.",
                "Porque o termo jovens funciona como sujeito composto.",
                "Porque a preposição no anula a necessidade de concordância.",
                "Porque o mercado é uma instituição singular e abstrata.",
                "Porque o verbo principal 'haver' é impessoal no sentido de existir, transmitindo a impessoalidade ao verbo auxiliar."
            ],
            "Alternativa (E).",
            "Identificar que o verbo 'haver' no sentido de existir é desprovido de sujeito gramatical (impessoal).",
            "Aplicar o princípio de contágio da impessoalidade: o verbo auxiliar que antecede o impessoal 'haver' assume obrigatoriamente a 3ª pessoa do singular ('Deveria haver')."
        ),
        # Q48 (A)
        (
            "Considere as duas construções:\nI. 'O grupo de pesquisadores viajou para a Antártida.'\nII. 'O grupo de pesquisadores viajaram para a Antártida.'\nO que a norma culta prescreve sobre elas?",
            [
                "Ambas são admitidas: I segue a concordância lógica com o coletivo; II segue a concordância atrativa com o especificador plural.",
                "Apenas a construção II está correta, pois pesquisadores manda no verbo.",
                "Apenas a construção I está correta, sendo a II considerada erro grave.",
                "Ambas são consideradas incorretas pela ausência do pronome se.",
                "O verbo viajar é impessoal quando associado a expedições científicas."
            ],
            "Alternativa (A).",
            "Examinar a estrutura de sujeito coletivo singular ('O grupo') seguido de adjunto adnominal plural ('de pesquisadores').",
            "Confirmar que a tradição gramatical aceita a concordância lógica com o núcleo singular ('viajou') e tolera a concordância enfática/atrativa ('viajaram')."
        ),
        # Q49 (B)
        (
            "Analise a oração: 'Bateram três horas no relógio da matriz'. Qual é a explicação gramatical para a flexão no plural do verbo 'bater'?",
            [
                "O verbo bater é sempre impessoal quando marca tempo cronológico.",
                "O termo 'três horas' funciona como sujeito gramatical do verbo bater, determinando o plural.",
                "O sujeito é o relógio da matriz em posição invertida no predicado.",
                "O sujeito é indeterminado porque ninguém viu quem tocou o sino.",
                "Trata-se de uma licença poética que contraria as regras de concordância."
            ],
            "Alternativa (B).",
            "Verificar que os verbos dar, bater e soar, quando indicam horas, concordam em número com o número de horas marcado.",
            "Concluir que 'três horas' é o sujeito da oração, comandando legitimamente a flexão verbal plural ('Bateram três horas')."
        ),
        # Q50 (C)
        (
            "Em 'Deram dez badaladas no carrilhão da catedral', se substituirmos 'dez badaladas' por 'o carrilhão', como se estrutura a concordância?",
            [
                "Deram o carrilhão dez badaladas na catedral.",
                "Deu dez badaladas o carrilhão na catedral.",
                "O carrilhão da catedral deu dez badaladas.",
                "Deram-se dez badaladas pelo carrilhão.",
                "Fizeram dez badaladas no carrilhão da catedral."
            ],
            "Alternativa (C).",
            "Notar que ao transformar o relógio/carrilhão no sujeito expresso da oração, este passa a comandar o verbo.",
            "Aplicar a concordância com o novo sujeito singular ('O carrilhão'), resultando na forma verbal 'deu dez badaladas'."
        ),
        # Q51 (D)
        (
            "Examine a oração: 'Tratam-se de questões complexas sobre o meio ambiente'. Como a norma culta corrige esse enunciado?",
            [
                "Trata-se de questão complexa sobre o meio ambiente.",
                "Tratam-se de questões ambientais na conferência.",
                "Trata de questões complexas pelo meio ambiente.",
                "Trata-se de questões complexas sobre o meio ambiente.",
                "Foi tratado de questões complexas do ambiente."
            ],
            "Alternativa (D).",
            "Analisar a predicação do verbo 'tratar': acompanhado da preposição 'de', é transitivo indireto.",
            "Reconhecer que com verbo transitivo indireto o pronome 'se' é índice de indeterminação do sujeito, exigindo verbo estritamente no singular ('Trata-se de questões')."
        ),
        # Q52 (E)
        (
            "No período 'Durante a madrugada, foram ouvidos gemidos assustadores na mata', qual é a voz verbal e a função do termo 'gemidos assustadores'?",
            [
                "Voz ativa; objeto direto da madrugada.",
                "Voz reflexiva; adjunto adverbial de instrumento sonoro.",
                "Voz impessoal; objeto indireto sem sujeito.",
                "Voz nominal; predicativo do sujeito na mata.",
                "Voz passiva analítica; sujeito paciente do verbo composto 'foram ouvidos'."
            ],
            "Alternativa (E).",
            "Identificar a locução passiva formada por verbo auxiliar ('foram') + particípio ('ouvidos').",
            "Reconhecer que o termo paciente 'gemidos assustadores' comanda a flexão da locução no plural masculino, funcionando como sujeito da oração."
        ),
        # Q53 (A)
        (
            "Considere a sentença: 'Mais de um estudante gabaritou o exame nacional'. Por que o verbo permaneceu no singular?",
            [
                "Porque a locução 'mais de um' exige a concordância gramatical com o numeral 'um' no singular.",
                "Porque o substantivo estudante é um vocativo impessoal.",
                "Porque exame nacional atua como sujeito oculto da oração.",
                "Porque o verbo gabaritar não aceita flexão na 3ª pessoa do plural.",
                "Porque a preposição de impede o verbo de reconhecer o sujeito."
            ],
            "Alternativa (A).",
            "Consultar a regra especial: com a expressão 'mais de um', a concordância realiza-se formalmente com o numeral 'um'.",
            "Dessa forma, o verbo permanece obrigatoriamente no singular ('gabaritou'), exceto quando houver ideia de reciprocidade ou repetição da expressão."
        ),
        # Q54 (B)
        (
            "Em 'Mais de um colega se abraçaram calorosamente após o anúncio da vitória', por que o verbo foi para o plural?",
            [
                "Porque a palavra vitória atraiu o plural do predicado.",
                "Porque a ação de abraçar expressa reciprocidade mútua entre dois ou mais sujeitos.",
                "Porque ocorreu um erro gramatical que não pode ser admitido.",
                "Porque o pronome se transforma a frase em oração sem sujeito.",
                "Porque a conjunção após exige flexão plural dos verbos de ação."
            ],
            "Alternativa (B).",
            "Identificar que o pronome reflexivo 'se' com o verbo 'abraçar' denota ação mútua (um abraçou o outro).",
            "Aplicar a exceção normativa: quando 'mais de um' expressa ação recíproca, o verbo flexiona-se obrigatoriamente no plural."
        ),
        # Q55 (C)
        (
            "Analise a oração: 'Nenhum de nós aceitou a proposta apresentada'. Como se justifica o verbo no singular?",
            [
                "O verbo concorda no singular com a proposta da diretoria.",
                "O verbo é impessoal e não reconhece a 1ª pessoa do plural.",
                "O pronome indefinido singular 'Nenhum' funciona como núcleo do sujeito, determinando a concordância.",
                "O termo 'de nós' é o sujeito composto da oração.",
                "Trata-se de uma frase optativa que expressa recusa voluntária."
            ],
            "Alternativa (C).",
            "Identificar a estrutura 'pronome indefinido no singular + pronome pessoal plural preposicionado' (Nenhum de nós).",
            "Concluir que o núcleo do sujeito é 'Nenhum' (singular), exigindo a flexão do verbo na 3ª pessoa do singular ('aceitou')."
        ),
        # Q56 (D)
        (
            "Se a oração anterior fosse 'Alguns de nós aceitamos a proposta', qual princípio gramatical justificaria a flexão verbal?",
            [
                "Concordância atrativa com o adjetivo apresentada.",
                "Concordância exclusiva com o núcleo substantivo proposta.",
                "Indeterminação do sujeito pelo pronome indefinido.",
                "Concordância legítima com o pronome pessoal 'nós' da locução que compõe o sujeito plural.",
                "Erro de concordância inadmissível na redação formal."
            ],
            "Alternativa (D).",
            "Constatar que com pronome indefinido no plural ('Alguns'), a norma culta autoriza duas possibilidades legítimas.",
            "Verificar que a concordância pode dar-se na 3ª pessoa do plural ('Alguns aceitaram') ou na 1ª pessoa do plural com o pronome 'nós' ('Alguns de nós aceitamos')."
        ),
        # Q57 (E)
        (
            "Em 'Tanto o pai quanto o filho colaboraram no mutirão comunitário', qual regra orienta o uso do verbo no plural?",
            [
                "O sujeito é oracional e não admite nenhuma forma singular.",
                "O verbo colaborar é impessoal quando associado a mutirões.",
                "A palavra pai atua como sujeito e filho atua como vocativo.",
                "A conjunção subordinativa anula a necessidade de núcleos nominais.",
                "Os núcleos do sujeito composto estão articulados por locução correlativa aditiva ('tanto... quanto'), somando os termos."
            ],
            "Alternativa (E).",
            "Reconhecer que os conectivos 'tanto... quanto' (ou 'não só... mas também') estabelecem relação de adição.",
            "Concluir que a soma dos dois núcleos ('pai' + 'filho') configura sujeito composto anteposto, exigindo verbo na 3ª pessoa do plural."
        ),
        # Q58 (A)
        (
            "Observe o trecho: 'Seguiam vagarosos pela trilha os cansados viajantes'. Identifique os núcleos do sujeito e do predicado:",
            [
                "Núcleo do sujeito: viajantes; núcleos do predicado verbo-nominal: seguiam (verbo) e vagarosos (predicativo).",
                "Núcleo do sujeito: trilha; núcleo do predicado: cansados.",
                "Núcleo do sujeito: vagarosos; núcleo do predicado: viajantes.",
                "Núcleo do sujeito: os cansados; núcleo do predicado: pela trilha.",
                "Núcleo do sujeito: seguiam; núcleo do predicado: viajantes."
            ],
            "Alternativa (A).",
            "Identificar o sujeito simples determinado posposto: 'os cansados viajantes', cujo núcleo substantivo é 'viajantes'.",
            "Analisar o predicado verbo-nominal: possui o verbo nocional 'seguiam' e o predicativo do sujeito 'vagarosos'."
        ),
        # Q59 (B)
        (
            "No período 'Aconteceram fatos surpreendentes durante a assembleia', por que é incorreto escrever 'Aconteceu fatos surpreendentes'?",
            [
                "Porque a assembleia é uma instituição coletiva singular.",
                "Porque o verbo 'acontecer' é pessoal e deve concordar em número com o sujeito plural 'fatos surpreendentes'.",
                "Porque o advérbio durante exige que todos os verbos vão para o pretérito.",
                "Porque fatos surpreendentes é um aposto explicativo da reunião.",
                "Porque verbos de acontecimento são gramaticalmente reflexivos."
            ],
            "Alternativa (B).",
            "Diferenciar o verbo 'haver' (impessoal) de verbos sinônimos como 'acontecer', 'ocorrer' e 'existir' (pessoais).",
            "Concluir que 'fatos surpreendentes' é o sujeito de 'acontecer', exigindo rigorosamente o verbo no plural ('Aconteceram fatos')."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com precisão o impacto do domínio do sujeito, predicado e concordância verbal para a escrita do aluno de 6º ano?",
            [
                "Serve unicamente para identificar erros em exercícios mecânicos de gramática sem utilidade textual.",
                "Permite decorar termos difíceis para falar de forma artificial no dia a dia da escola.",
                "Permite ao estudante estruturar orações coesas, garantindo clareza sintática e precisão nas relações de sentido de suas redações.",
                "Substitui a necessidade de planejar argumentos e ideias nos gêneros jornalísticos e literários.",
                "Garante que todos os verbos da língua portuguesa devam ser utilizados apenas na 3ª pessoa do singular."
            ],
            "Alternativa (C).",
            "Avaliar o propósito central da sintaxe no ensino fundamental: não é a memorização de nomenclaturas, mas o domínio da estruturação oracional.",
            "Reconhecer que dominar o sujeito, o predicado e as leis de concordância possibilita produzir textos harmônicos, claros e adequados à norma-padrão."
        )
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data_basico, 1):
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP06 | dificuldade: {dif} | objeto: sintaxe-sujeito-predicado -->\n"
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
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
- PERINI, Mário A. **Gramática Descritiva do Português**. São Paulo: Ática, 2001.
- ROCHA LIMA, Carlos Henrique da. **Gramática Normativa da Língua Portuguesa**. 55. ed. Rio de Janeiro: José Olympio, 2018.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 12 de Língua Portuguesa - 6º Ano:
Objeto: Semântica e Coesão: Sinonímia, Antonímia, Homonímia, Paronímia, Polissemia, Ambiguidade e Coesão Sequencial
Habilidades: EF06LP03, EF06LP12
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-12-semantica-sinonimia-polissemia-ambiguidade/ebooks/ef06lp03-ef06lp12-semantica-ambiguidade-exercicios.md"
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
unidade_temática: "Análise Linguística / Semiótica e Semântica"
objeto_de_conhecimento: "Semântica e Coesão: Sinonímia, Antonímia, Homonímia, Paronímia, Polissemia, Ambiguidade e Coesão Sequencial"
habilidades: "EF06LP03, EF06LP12"
ebook_fonte: "ef06lp03-ef06lp12-semantica-ambiguidade.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Semântica, Relações de Sentido e Coesão

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "O que estuda a Semântica no campo dos estudos da linguagem humana?",
            [
                "O significado das palavras, das expressões e das frases nos contextos de comunicação.",
                "Apenas o número de letras que compõem as sílabas tônicas no vocabulário.",
                "A história dos alfabetos antigos usados pelos povos da antiguidade clássica.",
                "A forma correta de desenhar letras cursivas em cadernos de caligrafia.",
                "O som de instrumentos musicais utilizados em cantigas folclóricas."
            ],
            "A Semântica é a área da linguística que investiga o significado e as relações de sentido."
        ),
        # Q02 (B)
        (
            "Como se define a relação semântica de sinonímia entre duas palavras?",
            [
                "Relação entre palavras que possuem significados opostos e contrários.",
                "Relação entre termos que possuem significados equivalentes ou muito semelhantes.",
                "Relação de palavras que têm sons idênticos mas nenhuma letra em comum.",
                "Relação exclusiva entre nomes próprios de personagens de fábulas.",
                "Relação de palavras que só podem ser empregadas em frases negativas."
            ],
            "Sinonímia é a correspondência de significados próximos ou intercambiáveis entre vocábulos."
        ),
        # Q03 (C)
        (
            "Identifique o par de vocábulos que exemplifica uma relação de sinonímia:",
            [
                "subir e descer",
                "claro e escuro",
                "alegre e contente",
                "comprar e vender",
                "frio e quente"
            ],
            "'Alegre' e 'contente' compartilham sentidos equivalentes de felicidade e satisfação."
        ),
        # Q04 (D)
        (
            "O que caracteriza a antonímia no sistema lexical de uma língua?",
            [
                "A junção de palavras com origens etimológicas desconhecidas.",
                "A repetição de fonemas consonantais ao longo de um verso poético.",
                "O uso de verbos intransitivos que dispensam complementos na frase.",
                "A oposição ou contrariedade de significados entre dois vocábulos.",
                "O estudo da pontuação adequada para orações coordenadas longas."
            ],
            "A antonímia expressa relações de sentido contrárias, inversas ou contraditórias."
        ),
        # Q05 (E)
        (
            "Assinale o par de palavras que apresenta uma oposição antonímica perfeita:",
            [
                "rápido e veloz",
                "amplo e espaçoso",
                "belo e formoso",
                "paciente e calmo",
                "corajoso e medroso"
            ],
            "'Corajoso' e 'medroso' são antônimos, expressando qualidades de sentidos opostos."
        ),
        # Q06 (B)
        (
            "Como a gramática conceitua as palavras homófonas?",
            [
                "Palavras escritas da mesma forma, mas com significados idênticos em todas as línguas.",
                "Palavras que possuem a mesma pronúncia (som igual), mas grafias e significados diferentes.",
                "Palavras muito parecidas no som, mas que nunca aparecem no dicionário.",
                "Verbos que só existem no pretérito perfeito do modo subjuntivo.",
                "Substantivos que mudam de gênero quando colocados no aumentativo."
            ],
            "Palavras homófonas possuem idêntica realização fônica, diferindo na grafia e no sentido (ex.: cem / sem)."
        ),
        # Q07 (C)
        (
            "Considere as palavras 'cento' (quantidade de cem) e 'sento' (do verbo sentar). Como elas se classificam?",
            [
                "Antônimos graduais de valor numérico.",
                "Parônimos que possuem grafia idêntica.",
                "Homófonas heterográficas, pois têm o mesmo som e grafias diferentes.",
                "Sinônimos perfeitos aplicados ao mobiliário da casa.",
                "Palavras cognatas derivadas de um mesmo radical latino."
            ],
            "Possuem pronúncia idêntica (/sẽtu/), mas escrita distinta ('c' e 's') e sentidos diferentes."
        ),
        # Q08 (D)
        (
            "Qual é a definição precisa de vocábulos homógrafos?",
            [
                "Termos que apresentam significados rigorosamente contrários.",
                "Palavras que possuem a mesma quantidade de sílabas poéticas.",
                "Expressões estrangeiras traduzidas por computadores modernos.",
                "Palavras com a mesma grafia (escrita igual), mas que podem ter sons e significados diferentes.",
                "Conectivos que unem apenas orações coordenadas explicativas."
            ],
            "Palavras homógrafas compartilham a mesma forma gráfica, podendo variar na pronúncia e no significado."
        ),
        # Q09 (E)
        (
            "Em 'gosto' (substantivo /ô/) e 'gosto' (verbo gostar /ó/), temos um exemplo claro de:",
            [
                "Sinônimos absolutos do campo da alimentação.",
                "Antônimos complementares de sentido binário.",
                "Parônimos com pronúncias e grafias totalmente distintas.",
                "Expressões populares sem registro na norma culta.",
                "Homógrafas heterofônicas, com mesma escrita e alternância no timbre da vogal."
            ],
            "A grafia é a mesma ('gosto'), mas o timbre vocálico varia de fechado (substantivo) para aberto (verbo)."
        ),
        # Q10 (A)
        (
            "Qual das opções abaixo apresenta um exemplo legítimo de homônimos perfeitos (mesmo som e mesma grafia)?",
            [
                "manga (fruta deliciosa) e manga (parte da camisa que cobre o braço)",
                "comprimento (tamanho em metros) e cumprimento (saudação educada)",
                "tráfego (circulação de veículos) e tráfico (comércio ilegal)",
                "eminente (ilustre cidadão) e iminente (que está prestes a ocorrer)",
                "acender (atear fogo) e ascender (subir na carreira)"
            ],
            "'Manga' (fruta) e 'manga' (da roupa) coincidem na fala e na escrita, sendo homônimas perfeitas."
        ),
        # Q11 (C)
        (
            "Como se definem os parônimos no vocabulário da língua portuguesa?",
            [
                "Palavras que possuem exatamente o mesmo significado em poemas.",
                "Termos que só podem ser usados em títulos de matérias jornalísticas.",
                "Palavras muito semelhantes na pronúncia e na grafia, mas com significados diferentes.",
                "Nomes de objetos que não possuem tradução para o inglês.",
                "Verbos auxiliares que formam a voz passiva sintética."
            ],
            "Parônimos são termos parecidos (quase iguais) na escrita e no som, porém com sentidos distintos."
        ),
        # Q12 (D)
        (
            "Considere a distinção entre 'comprimento' e 'cumprimento'. Assinale o enunciado que utiliza 'comprimento' de forma correta:",
            [
                "O aluno fez um comprimento respeitoso ao diretor da escola.",
                "Ela recebeu um comprimento caloroso de aniversário dos amigos.",
                "O oficial militar respondeu com um comprimento marcial perfeito.",
                "O engenheiro mediu o comprimento total da ponte de concreto.",
                "Dar um aperto de mão é uma forma tradicional de comprimento."
            ],
            "'Comprimento' (com 'o') refere-se à medida, extensão física ou tamanho em metros."
        ),
        # Q13 (E)
        (
            "O que caracteriza formalmente o fenômeno da polissemia?",
            [
                "A criação de gírias passageiras nas redes sociais da internet.",
                "A perda do sentido original de uma palavra ao longo de séculos.",
                "O uso exclusivo de uma palavra em áreas de medicina e biologia.",
                "A existência de palavras que não rimam com nenhum outro termo.",
                "A capacidade de uma única e mesma palavra apresentar múltiplos significados associados."
            ],
            "Polissemia é a multiplicidade de sentidos que um único termo assume a partir de uma base comum."
        ),
        # Q14 (A)
        (
            "Considere as frases:\n1. 'Quebrei a cabeça do alfinete.'\n2. 'Ele é a cabeça da expedição.'\nO que esse exemplo ilustra?",
            [
                "A polissemia da palavra 'cabeça', que assume diferentes sentidos por extensão metafórica.",
                "Um erro grave de concordância nominal nas orações descritivas.",
                "O emprego de termos antônimos complementares em frases curtas.",
                "A presença de homófonos heterográficos sem parentesco de significado.",
                "Um caso de ambiguidade que impede a compreensão das mensagens."
            ],
            "O termo 'cabeça' projeta sentidos variados (parte superior do objeto / líder) a partir de uma raiz comum."
        ),
        # Q15 (B)
        (
            "O que é ambiguidade na construção de um enunciado?",
            [
                "A clareza absoluta de uma frase técnica de física teórica.",
                "A possibilidade de uma frase ou expressão produzir duplo sentido não intencional gerando dúvida.",
                "A substituição de adjetivos longos por pronomes demonstrativos.",
                "A presença de rimas perfeitas entre o sujeito e o predicado verbal.",
                "O encerramento harmonioso de uma narrativa com final feliz."
            ],
            "Ambiguidade (ou anfibologia) é a dubiedade de sentido que abre margem a mais de uma interpretação."
        ),
        # Q16 (D)
        (
            "Qual das orações a seguir apresenta ambiguidade por causa da má colocação do pronome possessivo?",
            [
                "O professor entregou as notas corrigidas aos estudantes da turma.",
                "A diretora do colégio reuniu os pais no auditório da escola.",
                "Nós terminamos o projeto de ciências antes do prazo estipulado.",
                "O médico conversou com o paciente em seu consultório particular.",
                "Os cientistas descobriram fósseis marinhos na encosta do morro."
            ],
            "Em 'em seu consultório', não se sabe se o consultório pertence ao médico ou ao paciente."
        ),
        # Q17 (E)
        (
            "Em tirinhas de humor e propagandas publicitárias, o duplo sentido é normalmente utilizado como:",
            [
                "Uma falha de revisão que deveria ser corrigida pelos editores.",
                "Um erro ortográfico derivado de desconhecimento gramatical.",
                "Uma tentativa de enganar os leitores com informações falsas.",
                "Um recurso ultrapassado que não tem efeito na comunicação moderna.",
                "Um procedimento estilístico intencional para gerar graça, ironia ou persuasão criativa."
            ],
            "O duplo sentido intencional é um recurso expressivo engenhoso para fins de humor, reflexão ou publicidade."
        ),
        # Q18 (A)
        (
            "Qual é o papel da Coesão Sequencial em um texto bem articulado?",
            [
                "Garantir a progressão das ideias e a ordem cronológica ou lógica por meio de conectivos adequados.",
                "Fazer com que todas as frases comecem com a mesma letra do alfabeto.",
                "Obrigar o autor a utilizar apenas frases nominais sem nenhum verbo.",
                "Eliminar o uso de parágrafos para tornar o texto mais veloz na leitura.",
                "Substituir os substantivos comuns por nomes de animais da floresta."
            ],
            "A coesão sequencial estrutura o avanço temporal e lógico do texto através de conjunções e operadores discursivos."
        ),
        # Q19 (B)
        (
            "Qual conectivo expressa ideia de causa ou justificativa em um período?",
            [
                "portanto",
                "porque",
                "mas",
                "porém",
                "contudo"
            ],
            "'Porque' é um conectivo causal/explicativo que introduz o motivo determinante de um fato."
        ),
        # Q20 (C)
        (
            "Identifique a conjunção que introduz uma conclusão lógica entre orações:",
            [
                "embora",
                "enquanto",
                "portanto",
                "caso",
                "conforme"
            ],
            "'Portanto' é uma conjunção conclusiva que arremata a dedução lógica decorrente de premissas anteriores."
        )
    ]

    q_data_int = [
        # Q21 (E)
        (
            "Por que os linguistas afirmam que não existem sinônimos 100% perfeitos na língua em uso?",
            [
                "Porque os dicionários escolares proíbem a criação de novas palavras.",
                "Porque todas as palavras da língua portuguesa foram criadas por matemáticos.",
                "Porque as pessoas esquecem o significado das palavras ao longo dos anos.",
                "Porque a gramática normativa exige que cada frase use um idioma diferente.",
                "Porque cada palavra carrega nuances afetivas, níveis de formalidade e contextos sociocomunicativos próprios."
            ],
            "Palavras como 'casa', 'lar' e 'residência' têm o mesmo referente material, mas valores expressivos distintos."
        ),
        # Q22 (A)
        (
            "Considere os antônimos 'presente / ausente' e 'frio / quente'. Qual é a diferença na relação lógica entre esses pares?",
            [
                "'Presente / ausente' é não gradual (binário); 'frio / quente' admite gradações intermediárias como morno e fresco.",
                "Ambos os pares são exatamente iguais e não admitem nenhuma diferença lógica.",
                "'Frio / quente' não admite nenhum meio-termo na escala de temperaturas físicas.",
                "'Presente / ausente' admite muitas situações intermediárias em salas de aula.",
                "Nenhuma dessas palavras pertence à classe gramatical dos adjetivos qualificativos."
            ],
            "Antônimos complementares (vivo/morto, presente/ausente) não admitem meio-termo; os graduais formam escalas."
        ),
        # Q23 (B)
        (
            "Sobre os parônimos 'tráfego' e 'tráfico', identifique a opção em que os dois termos aparecem corretamente aplicados:",
            [
                "O tráfego de mercadorias proibidas foi interrompido pelos fiscais da alfândega.",
                "O intenso tráfego de veículos atrasou a chegada dos turistas; a polícia combateu o tráfico ilegal de armas.",
                "O guarda de trânsito orientou o tráfico de automóveis durante o horário de pico.",
                "O aplicativo de mapas mostrava lentidão no tráfico da rodovia interestadual.",
                "Eles foram autuados por praticar tráfego ilícito de animais silvestres no aeroporto."
            ],
            "'Tráfego' é trânsito e circulação de transportes; 'tráfico' é comércio ilícito ou clandestino."
        ),
        # Q24 (C)
        (
            "Analise as palavras 'ratificar' e 'retificar'. Qual é o significado correto de cada verbo?",
            [
                "Ratificar significa corrigir um engano; retificar significa confirmar um acordo.",
                "Ambos os verbos significam transformar um texto em poema rimado.",
                "Ratificar significa confirmar e validar oficialmente; retificar significa corrigir e emendar um erro.",
                "Ratificar é usado apenas na culinária; retificar é usado exclusivamente na pintura.",
                "Nenhum desses verbos existe no vocabulário oficial da língua portuguesa."
            ],
            "Ratificar = validar/confirmar ('ratificou o contrato'); Retificar = retificar/corrigir ('retificou os dados errados')."
        ),
        # Q25 (D)
        (
            "Em 'O motorista foi preso em flagrante delito / As flores exalavam um fragrante aroma', como se explicam os termos destacados?",
            [
                "São palavras sinônimas que significam pressa na rodovia.",
                "São antônimos que expressam oposição entre o dia e a noite.",
                "São homônimos perfeitos pertencentes à mesma classe gramatical.",
                "São parônimos: flagrante significa evidente/no ato; fragrante significa aromático/cheiroso.",
                "São palavras homógrafas que possuem grafias idênticas no dicionário."
            ],
            "Flagrante (com l) = evidente, no ato da ação; Fragrante (com r) = perfumado, aromático."
        ),
        # Q26 (A)
        (
            "Considere as palavras homófonas 'sessão', 'seção' e 'cessão'. Qual opção preenche as lacunas com correção?\n'Assistimos a uma _____ de cinema; fomos à _____ de esportes da loja; ele fez a _____ de seus direitos autorais.'",
            [
                "sessão / seção / cessão",
                "seção / cessão / sessão",
                "cessão / sessão / seção",
                "sessão / cessão / seção",
                "seção / sessão / cessão"
            ],
            "Sessão = tempo de reunião/espetáculo; Seção (ou secção) = divisão/departamento; Cessão = ato de ceder."
        ),
        # Q27 (B)
        (
            "Observe o vocábulo 'banco' nas frases:\nI. 'Ele depositou as economias no banco.'\nII. 'Ela descansou no banco da praça florida.'\nTrata-se de homonímia perfeita ou de polissemia?",
            [
                "Trata-se de polissemia porque ambos os bancos servem para guardar coisas valiosas.",
                "Trata-se de homonímia perfeita, pois são palavras com origens históricas diferentes que convergiram na mesma forma gráfica e sonora.",
                "Trata-se de paronímia, já que o som e a escrita são ligeiramente parecidos.",
                "Trata-se de antonímia complementar sem nenhuma ligação com o dinheiro.",
                "Trata-se de metáfora poética sem registro no léxico da língua culta."
            ],
            "Banco (assento de origem germânica) e banco (instituição financeira de origem italiana) são homônimos perfeitos etimológicos."
        ),
        # Q28 (C)
        (
            "Como eliminar a ambiguidade na oração: 'O guarda prendeu o suspeito correndo pela avenida movimentada'?",
            [
                "O guarda prendeu o suspeito de bicicleta na avenida movimentada.",
                "O guarda prendeu correndo o suspeito na delegacia central do bairro.",
                "Correndo pela avenida, o guarda prendeu o suspeito (ou: O guarda prendeu o suspeito que corria pela avenida).",
                "O suspeito e o guarda correram juntos para escapar do calor do meio-dia.",
                "A avenida movimentada prendeu o guarda e o suspeito correndo sem parar."
            ],
            "Reestruturando a oração com oração adjetiva explicativa ou antepondo o gerúndio, define-se quem corria."
        ),
        # Q29 (D)
        (
            "Em relação ao conectivo 'todavia', qual é o seu valor semântico e a qual outro conectivo ele se equipara na frase?",
            [
                "Indica tempo futuro, equiparando-se a amanhã.",
                "Expressa causa explicativa, equiparando-se a porque.",
                "Indica finalidade prática, equiparando-se a para que.",
                "Expressa oposição ou contraste, equiparando-se a 'porém' ou 'mas'.",
                "Indica adição matemática, equiparando-se à conjunção e."
            ],
            "'Todavia' é uma conjunção coordenativa adversativa, equivalente a 'porém', 'contudo', 'no entanto' e 'mas'."
        ),
        # Q30 (E)
        (
            "Considere o período: 'A equipe treinou exaustivamente durante semanas; portanto, conquistou a sonhada medalha de ouro'. O conectivo 'portanto' expressa:",
            [
                "uma dúvida sobre o esforço dos atletas durante o campeonato",
                "uma oposição radical ao resultado esperado pela comissão técnica",
                "uma condição sem a qual o treino não poderia acontecer",
                "uma negação categórica da vitória da equipe esportiva",
                "uma conclusão lógica decorrente da preparação intensa e dedicada"
            ],
            "'Portanto' introduz a conclusão necessária resultante do fato apresentado na oração anterior."
        ),
        # Q31 (B)
        (
            "Qual das seguintes frases apresenta pontuação e sentido adequados com o conectivo temporal 'enquanto'?",
            [
                "Enquanto a chuva caía forte, os alunos brincavam no pátio descoberto sem proteção.",
                "Enquanto o professor explicava a matéria no quadro, os alunos anotavam as dúvidas com atenção.",
                "O pássaro voava ligeiro enquanto comemorava o aniversário do colégio.",
                "Nós terminamos o exame enquanto que o colégio já estava fechado.",
                "Enquanto isso choveu bastante no deserto do Saara sem nuvens no céu."
            ],
            "'Enquanto' articula duas ações que ocorrem simultaneamente no mesmo intervalo de tempo."
        ),
        # Q32 (C)
        (
            "Na oração 'O juiz julgou o réu inocente perante as evidências', como podemos classificar a relação entre 'réu' e 'inocente'?",
            [
                "Sinônimos perfeitos do meio jurídico.",
                "Antônimos complementares de valor numérico.",
                "Atribuição de um estado ou qualidade transitória ao objeto direto (predicativo do objeto).",
                "Homonímia heterográfica com alternância vocálica.",
                "Duplo sentido intencional para confundir o tribunal."
            ],
            "'Inocente' qualifica o estado transitório atribuído ao objeto 'o réu', configurando predicativo do objeto."
        ),
        # Q33 (D)
        (
            "Considere as palavras 'eminente' e 'iminente'. Em qual frase o vocábulo 'iminente' foi utilizado com máxima exatidão?",
            [
                "Aquele eminente cientista recebeu o prêmio por suas descobertas.",
                "O palestrante iminente era conhecido em todos os países da Europa.",
                "Ela era uma personalidade iminente da literatura nacional.",
                "Diante das nuvens carregadas e dos trovões, a tempestade era iminente.",
                "O professor elogiou a conduta iminente do líder comunitário."
            ],
            "'Iminente' (com i) significa aquilo que está prestes a acontecer ou ocorrer a qualquer momento."
        ),
        # Q34 (E)
        (
            "Qual das opções abaixo demonstra o uso de um conectivo de adição de ideias?",
            [
                "Ele não compareceu à reunião porque estava viajando a trabalho.",
                "Choveu muito ontem, mas nós fomos ao cinema assim mesmo.",
                "Ele estudou com afinco, logo obteve um excelente resultado final.",
                "Caso você precise de ajuda com as lições, avise-me com antecedência.",
                "A aluna revisou toda a matéria do teste e, além disso, auxiliou os colegas com dificuldades."
            ],
            "'Além disso' é um articulador de coesão sequencial aditiva, que soma novas informações ao texto."
        ),
        # Q35 (A)
        (
            "Observe o trecho: 'Primeiramente, analisaremos os dados coletados; em seguida, apresentaremos as conclusões'. Que tipo de coesão os termos destacados realizam?",
            [
                "Coesão sequencial temporal e tópica, ordenando o avanço das etapas da exposição.",
                "Coesão referencial por substituição pronominal anafórica.",
                "Coesão por antonímia que contrapõe os dados às conclusões.",
                "Coesão estritamente poética baseada em rimas ricas consoantes.",
                "Coesão impessoal que elimina o sujeito das duas orações."
            ],
            "'Primeiramente' e 'em seguida' são marcadores temporais e de ordenação que organizam a progressão do discurso."
        ),
        # Q36 (C)
        (
            "Em 'O menino viu o amigo com a luneta no observatório astronômico', qual é a fonte da ambiguidade sintática?",
            [
                "A ausência de pontuação no encerramento da frase.",
                "O uso de verbos intransitivos que dispensam complementos.",
                "A posição do adjunto 'com a luneta', que deixa em dúvida se a luneta era usada para ver ou se o amigo a segurava.",
                "O substantivo observatório que possui duplo sentido no dicionário.",
                "A concordância entre menino e amigo que está invertida."
            ],
            "Não fica claro se a luneta era o instrumento do menino para observar ou se era um objeto que o amigo portava."
        ),
        # Q37 (D)
        (
            "Como se reescreve a frase da questão anterior para deixar claro que o amigo era quem portava a luneta?",
            [
                "Com a luneta, o menino avistou o amigo no observatório.",
                "O menino, usando a luneta, avistou o amigo no observatório.",
                "O menino viu com a luneta o amigo no observatório astronômico.",
                "O menino avistou o amigo que estava segurando a luneta no observatório astronômico.",
                "A luneta foi vista pelo menino e pelo amigo no observatório."
            ],
            "Ao explicitar 'que estava segurando a luneta', desfaz-se com clareza a ambiguidade estrutural."
        ),
        # Q38 (E)
        (
            "Considere a propaganda de um refrigerante de laranja: 'Tenha um dia mais vivo! Beba suco natural'. Qual é o recurso semântico explorado?",
            [
                "Uma falha gramatical grave de concordância do imperativo.",
                "Um caso de homonímia heterofônica que altera o timbre vocálico.",
                "O uso de termos parônimos que confundem o consumidor no mercado.",
                "Uma oração sem sujeito que descreve tempestades no verão.",
                "O duplo sentido intencional da palavra 'vivo', referindo-se à energia e ao sabor autêntico da fruta."
            ],
            "O anúncio explora a polissemia e o duplo sentido da palavra 'vivo' (animado / natural e com vitalidade)."
        ),
        # Q39 (A)
        (
            "Aponte a oração em que o termo 'discrição' está empregado em perfeita conformidade com o seu significado:",
            [
                "O investigador agiu com discrição absoluta para não chamar a atenção dos presentes.",
                "O professor fez uma discrição detalhada do relevo brasileiro no quadro.",
                "O livro traz uma discrição minuciosa dos personagens da história.",
                "A discrição da paisagem natural encantou os leitores do romance.",
                "Ele redigiu a discrição da festa em seu diário pessoal com capricho."
            ],
            "'Discrição' (com i) significa atitude reservada, modéstia ou prudência; 'descrição' (com e) é o ato de descrever."
        ),
        # Q40 (B)
        (
            "Qual das alternativas a seguir expressa uma relação de oposição de ideias entre orações coordenadas?",
            [
                "Ele comprou o livro de ciências e estudou todos os capítulos recomendados.",
                "Eles queriam viajar para a praia no feriado, no entanto as estradas estavam bloqueadas pela chuva.",
                "Nós preparamos o almoço com muito carinho porque a família toda viria comemorar.",
                "O tempo estava frio na montanha, portanto nós acendemos a lareira da sala.",
                "Assim que o sinal tocou no colégio, todos os alunos entraram na sala de informática."
            ],
            "'No entanto' é uma locução conjuntiva adversativa que introduz ressalva e oposição de acontecimentos."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise os pares conceituais:\n1. 'Sessão / Seção / Cessão' (mesmo som, grafias diferentes)\n2. 'Manga (fruta) / Manga (roupa)' (mesmo som e mesma grafia)\n3. 'Tráfego / Tráfico' (sons e grafias semelhantes)\nComo eles se classificam formalmente?",
            [
                "1 são parônimos; 2 são antônimos; 3 são homônimos perfeitos.",
                "1 são sinônimos perfeitos; 2 são parônimos; 3 são homógrafos.",
                "1 são antônimos graduais; 2 são homófonos; 3 são polissêmicos.",
                "1 são homófonos heterográficos; 2 são homônimos perfeitos; 3 são parônimos.",
                "1 são homógrafos heterofônicos; 2 são sinônimos; 3 são ambíguos."
            ],
            "Alternativa (D).",
            "Identificar os critérios distintivos da homonímia (som idêntico), homografia (escrita idêntica) e paronímia (semelhança aproximada).",
            "Classificar cada grupo com exatidão: 1 = homófonos heterográficos, 2 = homônimos perfeitos, e 3 = parônimos."
        ),
        # Q42 (E)
        (
            "Considere o texto: 'O embaixador reuniu-se com o ministro para ratificar o acordo comercial. Em seguida, os diplomatas retificaram duas cláusulas que continham incorreções ortográficas.' O que esse uso demonstra?",
            [
                "Demonstra que o autor do texto cometeu repetições desnecessárias de palavras idênticas.",
                "Demonstra que os verbos ratificar e retificar têm o mesmo significado formal na diplomacia.",
                "Demonstra que acordos diplomáticos não aceitam verbos no modo indicativo.",
                "Demonstra que o texto apresenta ambiguidade grave e deve ser inteiramente reescrito.",
                "Demonstra o domínio refinado da paronímia: ratificar confirma o tratado na totalidade e retificar corrige os erros pontuais."
            ],
            "Alternativa (E).",
            "Examinar os dois contextos de aplicação dos parônimos 'ratificar' (confirmar/validar) e 'retificar' (corrigir/emendar).",
            "Concluir que o autor empregou ambos com máxima precisão semântica para expressar ações distintas e complementares."
        ),
        # Q43 (A)
        (
            "Avalie o enunciado publicitário de uma marca de tintas: 'Pinte um mundo novo com mais cor e vida'. Qual análise semântica explica o poder comunicativo desse slogan?",
            [
                "A exploração polissêmica da palavra 'pintar' (cobrir com tinta e imaginar/transformar) associada ao duplo sentido de 'cor'.",
                "O emprego de termos arcaicos que afastam os consumidores modernos das lojas.",
                "A presença de uma ambiguidade involuntária que dificulta a escolha das latas de tinta.",
                "A ausência de concordância verbal entre o sujeito oculto e o predicativo.",
                "A substituição de adjetivos por conectivos de conclusão matemática."
            ],
            "Alternativa (A).",
            "Analisar o valor expressivo e polissêmico de 'pintar' (ação física de aplicar tinta versus ação criativa de reinventar a realidade).",
            "Reconhecer que o slogan articula sentidos literais e conotativos de forma persuasiva e poética."
        ),
        # Q44 (B)
        (
            "Observe as frases:\nI. 'O rapaz almoçou na lanchonete.' (almoço = verbo)\nII. 'O almoço foi servido pontualmente.' (almoço = substantivo)\nQual fenômeno fonético e semântico ocorre na palavra 'almoço'?",
            [
                "Sinonímia perfeita com manutenção rígida do timbre sonoro.",
                "Homografia heterofônica: mesma escrita com alternância de timbre fechado /ô/ no substantivo e aberto /ó/ no verbo.",
                "Paronímia imperfeita com alteração ortográfica na primeira consoante.",
                "Ambiguidade discursiva que impede a identificação da classe gramatical.",
                "Homonímia heterográfica com pronúncia rigorosamente idêntica."
            ],
            "Alternativa (B).",
            "Identificar que a representação gráfica das duas palavras é estritamente a mesma ('almoço').",
            "Notar a variação no timbre da vogal tônica (fechado /ô/ no substantivo e aberto /ó/ na forma verbal do presente), configurando homografia heterofônica."
        ),
        # Q45 (C)
        (
            "Considere a ambiguidade na oração: 'A mãe encontrou a filha chorando no quarto'. Como se explica a dubiedade estrutural?",
            [
                "A palavra filha pode ser interpretada como um advérbio de tempo passado.",
                "O verbo encontrar não aceita complementos diretos no pretérito perfeito.",
                "A forma no gerúndio 'chorando' pode qualificar tanto a ação da mãe quanto o estado em que a filha se encontrava.",
                "O substantivo quarto possui múltiplos significados matemáticos na frase.",
                "A pontuação com ponto-final impede a identificação do sujeito simples."
            ],
            "Alternativa (C).",
            "Analisar a colocação do gerúndio 'chorando' em posição intermediária entre os dois referentes femininos da oração.",
            "Reconhecer que a sintaxe permite atribuir a ação de chorar tanto ao sujeito ('a mãe') quanto ao objeto ('a filha')."
        ),
        # Q46 (D)
        (
            "Para desfazer a ambiguidade do enunciado e esclarecer que a mãe chorava, qual proposta de reescrita deve ser adotada?",
            [
                "A mãe encontrou a filha no quarto aos prantos.",
                "A mãe viu a filha no quarto onde alguém chorava.",
                "No quarto, a filha foi encontrada pela mãe chorando.",
                "Chorando no quarto, a mãe encontrou a filha.",
                "A filha estava no quarto e a mãe a encontrou."
            ],
            "Alternativa (D).",
            "Aplicar o princípio sintático de deslocamento do termo modificador para a proximidade imediata do sujeito.",
            "Constatar que ao posicionar 'Chorando no quarto' antes de 'a mãe encontrou', vincula-se o estado exclusivamente à mãe."
        ),
        # Q47 (E)
        (
            "Analise a progressão textual:\n'O desmatamento avança nas florestas tropicais. _____, espécies raras de animais perdem seu habitat natural. _____, o equilíbrio climático global é severamente impactado.'\nQuais articuladores completam a coesão?",
            [
                "Todavia / Enquanto isso",
                "Portanto / Mas",
                "Contudo / Embora",
                "Embora / Por outro lado",
                "Em decorrência disso / Além do mais (ou Além disso)"
            ],
            "Alternativa (E).",
            "Avaliar a relação lógica: o primeiro espaço exige um articulador causal/consecutivo ('Em decorrência disso', 'Como consequência').",
            "Verificar que o segundo espaço requer um articulador de adição e progressão argumentativa ('Além do mais', 'Além disso')."
        ),
        # Q48 (A)
        (
            "Avalie o par de parônimos 'delatar' e 'dilatar'. Assinale a alternativa que demonstra o uso adequado de cada verbo nos enunciados:",
            [
                "O suspeito decidiu delatar seus cúmplices à polícia; o calor fez o trilho de ferro dilatar no verão.",
                "O médico precisou delatar a pupila do paciente; o réu prometeu dilatar as fraudes cometidas.",
                "O calor fez o metal delatar durante a tarde; o juiz mandou dilatar os crimes perante a corte.",
                "A empresa decidiu delatar o prazo de inscrições; o motorista tentou dilatar as faltas do colega.",
                "O sol forte delatou as pupilas dos banhistas; o homem foi preso por dilatar segredos de estado."
            ],
            "Alternativa (A).",
            "Diferenciar os significados dos parônimos: Delatar = denunciar/acusar; Dilatar = expandir/alargar/aumentar de tamanho ou prazo.",
            "Confirmar que apenas a opção A associa delatar à denúncia policial e dilatar à expansão térmica dos metais."
        ),
        # Q49 (B)
        (
            "Observe as orações:\nI. 'Ele agiu com discrição durante a reunião.'\nII. 'Ela fez uma descrição perfeita da paisagem.'\nO que esse par de frases comprova sobre o léxico?",
            [
                "Comprova que discrição e descrição são sinônimos com a mesma etimologia latina.",
                "Comprova que a troca de uma única vogal (i por e) altera radicalmente o significado de um parônimo no texto.",
                "Comprova que substantivos abstratos não possuem função sintática na frase.",
                "Comprova que orações afirmativas proíbem o emprego de parônimos na norma culta.",
                "Comprova que ambos os termos são antônimos complementares em escala contínua."
            ],
            "Alternativa (B).",
            "Examinar a sutil diferença gráfica entre 'discrição' (atitude reservada) e 'descrição' (exposição pormenorizada).",
            "Constatar como a precisão ortográfica e semântica é decisiva para a clareza e a propriedade vocabular da escrita."
        ),
        # Q50 (C)
        (
            "Considere a sentença ambígua: 'O pedestre viu o ciclista descendo a ladeira com um capacete amarelo'. Quem estava com o capacete amarelo?",
            [
                "O pedestre, pois ele é o sujeito que comanda todas as orações da frase.",
                "A ladeira, já que capacete amarelo é um adjetivo pátrio de lugar.",
                "A frase é ambígua, pois 'com um capacete amarelo' pode qualificar tanto o pedestre quanto o ciclista.",
                "Nenhum dos dois, pois capacetes não podem ser descritos em orações narrativas.",
                "O autor da frase que observava a cena de uma janela distante."
            ],
            "Alternativa (C).",
            "Analisar o adjunto preposicionado 'com um capacete amarelo' posicionado ao final de dois sintagmas humanos.",
            "Reconhecer a anfibologia estrutural que permite atribuir o acessório tanto ao observador quanto ao indivíduo observado."
        ),
        # Q51 (D)
        (
            "Identifique a reformulação sintática que afasta a anfibologia e garante que o ciclista portava o capacete:",
            [
                "Com um capacete amarelo, o pedestre viu o ciclista descendo a ladeira.",
                "O pedestre, usando um capacete amarelo, viu o ciclista que descia a ladeira.",
                "O pedestre viu a ladeira e o ciclista que usavam capacetes amarelos.",
                "O pedestre viu o ciclista que descia a ladeira usando um capacete amarelo.",
                "O capacete amarelo foi visto descendo a ladeira pelo ciclista e pelo pedestre."
            ],
            "Alternativa (D).",
            "Identificar a necessidade de subordinar o atributo diretamente ao termo 'o ciclista'.",
            "Constatar que a oração adjetiva restritiva ('o ciclista que descia a ladeira usando um capacete amarelo') elimina qualquer dúvida referencial."
        ),
        # Q52 (E)
        (
            "Analise as três ocorrências da palavra 'pena':\n1. 'O juiz aplicou uma pena branda ao infrator.'\n2. 'O pássaro perdeu uma pena colorida da asa.'\n3. 'Sinto uma profunda pena daquela família desabrigada.'\nComo explicar essa variação?",
            [
                "São três palavras homófonas heterográficas sem nenhum som coincidente.",
                "Trata-se de três antônimos graduais dispostos em ordem cronológica de sofrimento.",
                "São erros de concordância que transformaram um adjetivo em três substantivos.",
                "Trata-se de palavras parônimas que possuem grafias ligeiramente diferentes no vocabulário.",
                "Trata-se de polissemia e homonímia histórica: punição jurídica (1), pluma da ave (2) e sentimento de compaixão (3)."
            ],
            "Alternativa (E).",
            "Distinguir as vertentes semânticas do termo 'pena' em diferentes esferas: direito (sanção), zoologia (pluma) e emoção (compaixão).",
            "Reconhecer que os múltiplos significados desdobram-se em ramificações contextuais complexas da Língua Portuguesa."
        ),
        # Q53 (A)
        (
            "Considere o conectivo 'por conseguinte'. Qual é a sua função sintática e semântica na coesão sequencial de um parágrafo?",
            [
                "Atua como locução conjuntiva conclusiva, equivalendo semanticamente a 'portanto' ou 'por isso'.",
                "Atua como conjunção concessiva, equivalendo semanticamente a 'embora' ou 'ainda que'.",
                "Atua como advérbio de tempo pretérito, indicando que a ação já ocorreu no passado.",
                "Atua como elemento de negação categórica que anula o argumento principal do autor.",
                "Atua como conjunção condicional que formula uma hipótese improvável."
            ],
            "Alternativa (A).",
            "Analisar o valor lógico do conectivo 'por conseguinte' no repertório de articuladores da língua culta.",
            "Confirmar que ele estabelece vínculo de conclusão ou consequência lógica direta das afirmações precedentes."
        ),
        # Q54 (B)
        (
            "Examine as expressões 'no entanto' e 'porquanto'. Por que elas não podem ser utilizadas como sinônimas na escrita formal?",
            [
                "Porque ambas expressam tempo cronológico e dispensam o uso de vírgulas.",
                "Porque 'no entanto' expressa oposição (adversidade) e 'porquanto' expressa causa ou explicação (porque).",
                "Porque 'porquanto' é uma palavra proibida em qualquer gênero textual contemporâneo.",
                "Porque 'no entanto' só pode ser usada no início de frases interrogativas diretas.",
                "Porque ambas são pronomes demonstrativos que substituem nomes próprios de cidades."
            ],
            "Alternativa (B).",
            "Diferenciar a semântica dos articuladores: 'no entanto' é adversativo (oposição/contraste) e 'porquanto' é causal/explicativo (equivale a visto que / porque).",
            "Concluir que a troca indevida entre esses termos subverte completamente o raciocínio lógico-argumentativo do texto."
        ),
        # Q55 (C)
        (
            "Em uma crônica humorística, o narrador diz: 'Aquele senhor é um poço de sabedoria; quando abre a boca, só sai água turva'. Qual é o mecanismo de sentido mobilizado?",
            [
                "A criação de antônimos perfeitos entre poço e boca.",
                "A aplicação de regras de pontuação com travessões duplos de diálogo.",
                "A quebra da expectativa metafórica do leitor, contrapondo o sentido positivo de 'sabedoria' à realidade da 'água turva' (ignorância).",
                "Um caso clássico de homonímia heterofônica com vogal de timbre fechado.",
                "Uma falha na coesão referencial por omissão do sujeito simples."
            ],
            "Alternativa (C).",
            "Identificar a metáfora inicial consagrada ('poço de sabedoria' = pessoa muito sábia e profunda).",
            "Reconhecer o efeito irônico gerado pela desconstrução cômica da metáfora na oração seguinte ('água turva' = pensamentos confusos e tolos)."
        ),
        # Q56 (D)
        (
            "Considere o período: 'Embora estivesse cansado após a longa jornada de estudos, o jovem revisou todos os tópicos da matéria'. Qual é a função de 'Embora'?",
            [
                "Introduzir uma consequência previsível que confirma o cansaço do estudante.",
                "Adicionar uma nova tarefa à lista de afazeres escolares do jovem.",
                "Explicar a causa biológica que gerou a sonolência do aluno.",
                "Introduzir uma concessão, apresentando um obstáculo real que, contudo, não impediu a realização da ação principal.",
                "Encerrar a narrativa com uma conclusão matemática irrefutável."
            ],
            "Alternativa (D).",
            "Identificar a conjunção subordinativa concessiva 'Embora' no início do período composto.",
            "Compreender a dinâmica da concessão: reconhece uma dificuldade que seria suficiente para barrar a ação, mas a ação se cumpre mesmo assim."
        ),
        # Q57 (E)
        (
            "Observe as palavras 'infligir' e 'infringir'. Qual alternativa apresenta o emprego rigorosamente correto desses dois parônimos?",
            [
                "O juiz não pode infringir punições severas; os motoristas prometeram infligir as regras de trânsito.",
                "Infringir uma dor profunda é o mesmo que consertar um erro mecânico na fábrica.",
                "Quem inflige a lei merece ser elogiado; quem infringe a pena deve pagar multa diária.",
                "O atleta infligiu o regulamento do campeonato e por isso foi dispensado da competição.",
                "O tribunal decidiu infligir uma penalidade justa ao réu que ousou infringir as leis de proteção ambiental."
            ],
            "Alternativa (E).",
            "Diferenciar a semântica do par parônimo: Infligir = aplicar/impor uma pena ou castigo; Infringir = violar/desrespeitar uma norma ou lei.",
            "Constatar que apenas a alternativa E articula corretamente infligir penalidade e infringir leis ambientais."
        ),
        # Q58 (A)
        (
            "Considere a frase: 'O atleta quebrou o recorde mundial de velocidade; em contrapartida, sofreu uma leve distensão muscular'. O que expressa o articulador em destaque?",
            [
                "Uma ressalva ou contraponto entre o triunfo histórico e o custo físico imediato sofrido pelo atleta.",
                "Uma explicação biológica sobre a velocidade das contrações musculares nas pernas.",
                "A causa determinante que motivou o atleta a treinar durante os meses de inverno.",
                "A conclusão de que bater recordes é impossível para seres humanos comuns.",
                "Uma soma de duas vitórias idênticas conquistadas na mesma competição."
            ],
            "Alternativa (A).",
            "Examinar a locução conjuntiva 'em contrapartida' ligando os dois fatos paralelos.",
            "Reconhecer que ela estabelece um balanço de contraste (lado positivo da conquista versus lado negativo da lesão física)."
        ),
        # Q59 (B)
        (
            "Na oração 'Aquele político teve seu mandato cassado por corrupção / O juiz expediu um mandado de busca e apreensão', como se explicam os termos destacados?",
            [
                "São sinônimos intercambiáveis que podem ser usados um pelo outro em qualquer documento judicial.",
                "São parônimos: mandato é a procuração ou tempo de delegação de poder político; mandado é uma ordem formal emitida pela autoridade judicial.",
                "São palavras homófonas que têm exatamente a mesma escrita e o mesmo som fonético.",
                "São antônimos que se contradizem de forma mútua no código penal.",
                "São substantivos comuns que exigem flexão na 2ª pessoa do plural."
            ],
            "Alternativa (B).",
            "Diferenciar o par de parônimos jurídicos: Mandato (com t) = procuração/poder de representação eleitoral; Mandado (com d) = ordem judicial escrita.",
            "Constatar que a precisão entre mandato e mandado é indispensável para evitar equívocos conceituais graves."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima fidelidade a importância do domínio da semântica e da coesão para o estudante de 6º ano?",
            [
                "Serve apenas para acertar pegadinhas em provas de múltipla escolha sem conexão com o cotidiano.",
                "Consiste em memorizar listas imensas de palavras raras para impressionar amigos em redes sociais.",
                "Capacita o estudante a compreender nuances e intenções em textos diversos, evitar ambiguidades e articular ideias com clareza e elegância.",
                "Substitui a necessidade de pontuar frases e organizar parágrafos nas redações escolares.",
                "Garante que todos os textos produzidos devam ter rigorosamente o mesmo tamanho e vocabulário."
            ],
            "Alternativa (C).",
            "Avaliar o impacto formativo da semântica e da coesão textual no desenvolvimento das competências de leitura e produção escrita.",
            "Reconhecer que dominar relações de sentido e conectivos liberta o estudante para argumentar com consistência, fluidez e autonomia crítica."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP03 | dificuldade: {dif} | objeto: semantica-sinonimia-polissemia-ambiguidade -->\n"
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
- ILARI, Rodolfo. **Introdução à Semântica: Brincando com a Gramática**. 8. ed. São Paulo: Contexto, 2008.
- KOCH, Ingedore Grunfeld Villaça. **A Coesão Textual**. 22. ed. São Paulo: Contexto, 2010.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

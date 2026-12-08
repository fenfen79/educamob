# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 10
Objeto: Semântica e Construção Textual de Sentido: Denotação, Conotação, Polissemia e Relações Léxicas
Habilidades: EM13LP06, EM13LGG103
Destino: content/medio/volume-unico/lingua-portuguesa/cap-10-semantica-construcao-sentido/ebooks/em-lp-c10-obj1-denotacao-conotacao-polissemia-ambiguidade-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-10-semantica-construcao-sentido\ebooks\em-lp-c10-obj1-denotacao-conotacao-polissemia-ambiguidade-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c10.md"
habilidade = "EM13LP06"
slug_objeto = "semantica-construcao-sentido"
ebook_fonte = "em-lp-c10-obj1-denotacao-conotacao-polissemia-ambiguidade.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "Como a linguística conceitua o emprego de uma palavra em seu sentido denotativo primordial?",
        [
            "Uso literal, referencial, objetivo e compartilhado no dicionário padrão.",
            "Emprego figurado com base em associações poéticas subjetivas.",
            "Recurso de ironia construído para zombar do interlocutor no diálogo.",
            "Expressão restrita à linguagem informal e às gírias regionais.",
            "Conversão gramatical involuntária operada por erros ortográficos."
        ],
        "A",
        "A denotação consiste no emprego do vocábulo em seu sentido primário, literal, transparente e dicionarizado, voltado à informação objetiva."
    ),
    # q02 - B
    (
        "Em qual das seguintes frases a palavra 'coração' foi utilizada com sentido estritamente conotativo?",
        [
            "O transplante de coração foi realizado com sucesso pela equipe cirúrgica.",
            "Aquele juiz tem um coração de pedra e jamais perdoa pequenas faltas.",
            "O coração é um órgão vital que bombeia sangue para todo o organismo.",
            "Os exames cardiológicos demonstraram que o coração do atleta estava saudável.",
            "A válvula mitral do coração apresentava uma leve disfunção congênita."
        ],
        "B",
        "Em 'coração de pedra', o vocábulo é empregado conotativamente para metaforizar a frieza, a insensibilidade e a falta de empatia moral."
    ),
    # q03 - C
    (
        "Como se denominam os vocábulos que apresentam som idêntico, mas se diferenciam na grafia e no significado?",
        [
            "Homônimos perfeitos.",
            "Parônimos analógicos.",
            "Homófonos heterográficos.",
            "Homógrafos heterofônicos.",
            "Hiperônimos contextuais."
        ],
        "C",
        "Homófonos são vocábulos que compartilham rigorosamente a mesma pronúncia acústica, embora divirjam na forma gráfica e no conteúdo (ex: censo / senso)."
    ),
    # q04 - D
    (
        "Assinale a alternativa que preenche adequadamente a frase: 'O motorista foi multado por ______ as leis de trânsito':",
        [
            "Infligir.",
            "Dilatar.",
            "Ratificar.",
            "Infringir.",
            "Deferir."
        ],
        "D",
        "'Infringir' significa transgredir, violar ou desrespeitar (uma lei); 'infligir' significa aplicar pena ou castigo."
    ),
    # q05 - E
    (
        "Em relação à homonímia, qual opção apresenta o par que distingue 'sessão' de 'seção'?",
        [
            "Ambas as palavras possuem o mesmo significado e grafia equivalente.",
            "'Sessão' significa corte territorial; 'seção' indica espaço de tempo de uma peça.",
            "'Sessão' refere-se ao ato de ceder direitos; 'seção' designa reunião plenária.",
            "'Sessão' é erro ortográfico; 'seção' é a única forma reconhecida pelo vocabulário.",
            "'Sessão' designa o intervalo de tempo de uma reunião; 'seção' indica repartição ou corte."
        ],
        "E",
        "'Sessão' refere-se ao tempo de duração de uma assembleia, filme ou consulta; 'seção' (ou secção) indica divisão, departamento ou fração de um todo."
    ),
    # q06 - B
    (
        "Como a semântica define o fenômeno da 'polissemia' na língua portuguesa?",
        [
            "O uso de termos idênticos originados de raízes históricas totalmente divergentes.",
            "A propriedade de uma mesma palavra assumir múltiplos sentidos aparentados por extensão metafórica.",
            "A substituição compulsória de nomes próprios por numerais cardinais no período.",
            "A contradição lógica irremediável entre sujeito e predicado na oração passiva.",
            "A criação arbitrária de gírias nas plataformas digitais contemporâneas."
        ],
        "B",
        "Polissemia é a multiplicidade de sentidos que um único vocábulo adquire a partir de uma base conceitual comum (ex: perna da mesa, perna humana)."
    ),
    # q07 - C
    (
        "Na relação entre 'veículo' e 'automóvel', como a semântica classifica esses dois substantivos?",
        [
            "'Veículo' é hipônimo e 'automóvel' é hiperônimo.",
            "Ambos são parônimos homófonos de origem latina.",
            "'Veículo' é hiperônimo (termo genérico) e 'automóvel' é hipônimo (termo específico).",
            "Trata-se de sinônimos perfeitos intercambiáveis em qualquer contexto formal.",
            "São antônimos graduais que expressam velocidades de deslocamento opostas."
        ],
        "C",
        "Hiperônimo é a palavra de sentido amplo que engloba uma classe ('veículo'); hipônimo é o termo restrito e subordinado que nomeia um membro ('automóvel')."
    ),
    # q08 - D
    (
        "Identifique a frase em que o parônimo 'eminente' foi empregado com perfeita correção vocabular:",
        [
            "A chuva torrencial e o temporal violento estão em perigo eminente de desabar.",
            "O colapso da barragem de rejeitos minerais parecia eminente para a defesa civil.",
            "O prazo final para a entrega do imposto de renda está em data eminente.",
            "O professor homenageado é um jurista eminente e respeitado em todo o país.",
            "A batida entre os dois automóveis na rodovia foi um acidente eminente."
        ],
        "D",
        "'Eminente' significa ilustre, notável, elevado ou de destaque intelectual; 'iminente' significa algo que está a ponto de acontecer imediatamente."
    ),
    # q09 - E
    (
        "Qual alternativa expressa uma relação genuína de antonímia por escala gradual?",
        [
            "Vivo / morto.",
            "Par / ímpar.",
            "Presente / ausente.",
            "Casado / solteiro.",
            "Quente / frio."
        ],
        "E",
        "'Quente / frio' admite termos intermediários (morno, tépido, fresco), caracterizando antonímia gradual. As demais são antônimos binários excludentes."
    ),
    # q10 - A
    (
        "Na oração 'O diretor ratificou a portaria expedida no mês anterior', qual é o sentido do verbo 'ratificar'?",
        [
            "Confirmar, validar ou comprovar a vigência do ato.",
            "Corrigir pequenos equívocos de digitação no documento.",
            "Anular compulsoriamente os efeitos administrativos da regra.",
            "Adiar a publicação oficial para o próximo semestre letivo.",
            "Traduzir o texto para a língua inglesa em sessão plenária."
        ],
        "A",
        "'Ratificar' significa confirmar, validar ou reafirmar; 'retificar' é que significa corrigir, emendar ou alinhar."
    ),
    # q11 - C
    (
        "Considere as frases: I. 'Ele sentou-se no banco da praça'; II. 'Ele depositou a quantia no banco'. O vocábulo 'banco' exemplifica qual relação?",
        [
            "Paronímia estrutural.",
            "Sinonímia perfeita.",
            "Homonímia perfeita (mesma grafia e som, mas significados e origens distintas).",
            "Polissemia de sentido corporal.",
            "Hiperonímia institucional."
        ],
        "C",
        "'Banco' (assento) e 'banco' (instituição financeira) são homônimos perfeitos: possuem escrita e pronúncia idênticas, mas etimologias e sentidos totalmente diferentes."
    ),
    # q12 - D
    (
        "O que caracteriza a ambiguidade involuntária na redação de textos dissertativos e acadêmicos?",
        [
            "A criação deliberada de metáforas poéticas para embelezar o estilo da escrita.",
            "O emprego de termos eruditos aprovados pela Academia Brasileira de Letras.",
            "A presença de rimas sonoras entre o sujeito da oração e o predicativo.",
            "A formulação de um enunciado que possibilita mais de uma interpretação por má estruturação sintática.",
            "A utilização correta de operadores argumentativos na abertura de parágrafos."
        ],
        "D",
        "A ambiguidade viciosa ocorre quando a má disposição das palavras no período gera duplicidade de interpretação não intencional, prejudicando a clareza textual."
    ),
    # q13 - E
    (
        "Dentre os pares de palavras a seguir, qual exemplifica uma relação de homógrafos heterofônicos (mesma grafia, sons diferentes)?",
        [
            "Sessão e cessão.",
            "Canto (substantivo) e canto (verbo).",
            "Eminente e iminente.",
            "Manga (fruta) e manga (vestuário).",
            "O almoço (som fechado ô) e eu almoço (som aberto ó)."
        ],
        "E",
        "Homógrafos heterofônicos possuem a mesma representação gráfica, mas pronúncia diferente na vogal tônica ('o almoço' com /o/ fechado vs. 'eu almoço' com /ɔ/ aberto)."
    ),
    # q14 - A
    (
        "Na frase 'Aquele diplomata agiu com extrema discrição durante as negociações de paz', qual é o significado de 'discrição'?",
        [
            "Atitude de reserva, prudência e moderação no comportamento pessoal.",
            "Ato de descrever minuciosamente as características de um ambiente.",
            "Capacidade de discursar com voz imponente perante o plenário.",
            "Cobrança de valores financeiros abusivos em contratos comerciais.",
            "Assinatura de tratados sem a aprovação do poder legislativo."
        ],
        "A",
        "'Discrição' refere-se à qualidade de quem é discreto, reservado e prudente; 'descrição' é o ato de descrever, relatar ou pormenorizar algo."
    ),
    # q15 - B
    (
        "Qual recurso semântico explica a expressividade da manchete 'Rede de supermercados inaugura nova rede de distribuição sustentável'?",
        [
            "Paronímia sonora com efeito cacofônico involuntário.",
            "Polissemia da palavra 'rede', empregada com sentidos aparentados de malha empresarial e logística.",
            "Homonímia heterográfica com perda de vogais temáticas.",
            "Antonímia contraditória que desqualifica a estratégia comercial da loja.",
            "Hiperonímia absoluta sem correlação textual de sentido."
        ],
        "B",
        "O substantivo 'rede' é polissêmico: deriva do conceito de entrelaçamento de fios e expande-se metaforicamente para cadeias de lojas ('rede de supermercados') e sistemas de transporte ('rede de distribuição')."
    ),
    # q16 - D
    (
        "Assinale a alternativa que apresenta o termo adequado para o ato de denunciar um comparsa à autoridade policial:",
        [
            "Dilatar.",
            "Declamar.",
            "Diferir.",
            "Delatar.",
            "Deferir."
        ],
        "D",
        "'Delatar' significa denunciar, revelar crime ou apontar o autor de um delito; 'dilatar' significa expandir, estender no tempo ou alargar."
    ),
    # q17 - E
    (
        "Em 'A comissão deferiu o pedido de prorrogação apresentado pelo estudante', qual sentido o verbo 'deferir' assume?",
        [
            "Recusar terminantemente a solicitação protocolada.",
            "Adiar a decisão para o término do próximo ano acadêmico.",
            "Submeter o caso à apreciação de um tribunal criminal.",
            "Exigir o pagamento de taxa suplementar pelo requerimento.",
            "Acatar, conceder ou aprovar favoravelmente a demanda solicitada."
        ],
        "E",
        "'Deferir' significa atender, aprovar, concordar ou conceder o que foi pleiteado; 'diferir' significa adiar ou divergir/discordar."
    ),
    # q18 - A
    (
        "Considere o texto: 'O felino caçava com precisão. O leopardo observava a presa com atenção'. Qual papel 'felino' exerce na coesão textual?",
        [
            "Atua como hiperônimo, evitando a repetição léxica ao retomar o animal por sua classe mais ampla.",
            "Funciona como antônimo excludente que contrapõe duas espécies da savana.",
            "Opera como parônimo acidental que gera duplo sentido irônico no parágrafo.",
            "Desempenha a função de adjetivo qualificativo com valor conotativo poético.",
            "Converte a oração em uma oração coordenada sindética adversativa."
        ],
        "A",
        "'Felino' é hiperônimo de 'leopardo' (hipônimo): o emprego do hiperônimo garante a coesão referencial anafórica elegante, evitando a repetição viciosa do mesmo nome."
    ),
    # q19 - B
    (
        "No fragmento 'A polícia flagrou os criminosos envolvidos com o tráfico de mercadorias', qual distinção paronímica se faz presente?",
        [
            "O vocábulo tráfico deveria ser substituído por tráfego para indicar movimento rodoviário.",
            "'Tráfico' refere-se a comércio clandestino ou ilícito; 'tráfego' refere-se ao trânsito e circulação de veículos.",
            "Ambas as palavras são termos intercambiáveis sem qualquer diferenciação no código penal.",
            "'Tráfico' é verbo derivado de traficar e 'tráfego' é adjetivo qualificativo invariável.",
            "A forma tráfico é um arcaísmo que foi abolido dos tribunais de justiça brasileiros."
        ],
        "B",
        "'Tráfico' designa comércio clandestino ou ilegal (tráfico de drogas, tráfico de armas); 'tráfego' designa o fluxo, movimento e circulação de veículos ou aeronaves."
    ),
    # q20 - C
    (
        "Em qual das opções a mudança de contexto alterou a palavra de um sentido literal para um sentido figurado?",
        [
            "Ele comprou uma mesa de madeira. / Ele limpou a mesa da sala.",
            "O médico examinou o paciente ferido. / O enfermeiro tratou o paciente no leito.",
            "O rio transbordou após a tempestade. / Um rio de lágrimas banhou o rosto da mãe.",
            "A árvore perdeu as folhas secas no outono. / A árvore frutífera atraiu passarinhos.",
            "O trem partiu pontualmente às oito horas. / O trem veloz cruzou a fronteira estadual."
        ],
        "C",
        "Em 'Um rio de lágrimas', o substantivo 'rio' deixa de designar o curso de água físico (denotação) para indicar uma quantidade imensa e caudalosa de choro (conotação metafórica)."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Considere a propaganda de protetor solar: 'Nosso produto não brinca em serviço: protege sua pele contra o sol sem deixar vestígios'. Como a semântica textual analisa a expressão 'não brinca em serviço'?",
        [
            "Trata-se de um erro sintático que deveria ser corrigido pela equipe publicitária.",
            "O texto comete um pleonasmo vicioso ao misturar cosméticos com trabalho braçal.",
            "A expressão foi utilizada em sentido denotativo indicando que o creme cumpre horário de expediente.",
            "A frase é um exemplo de antonímia binária sem relação com a persuasão comercial.",
            "Trata-se de um emprego conotativo e idiomático que projeta confiabilidade e eficácia rigorosa no imaginário do consumidor."
        ],
        "E",
        "A locução 'não brincar em serviço' é uma expressão idiomática conotativa que, aplicada ao produto inanimado, personifica o protetor solar, transmitindo mensagem de seriedade, eficiência e alto desempenho."
    ),
    # q22 - A
    (
        "Analise a oração ambígua: 'O delegado prendeu o suspeito em sua casa'. Como essa estrutura pode ser reescrita para deixar cristalino que a casa pertencia ao suspeito?",
        [
            "'O delegado prendeu o suspeito na casa deste.'",
            "'O delegado prendeu o suspeito na própria residência dele delegado.'",
            "'O delegado prendeu em sua casa o suspeito procurado.'",
            "'O delegado, em sua casa, prendeu o suspeito procurado pela polícia.'",
            "'O delegado prendeu o suspeito cuja casa estava trancada por dentro.'"
        ],
        "A",
        "O pronome 'sua' cria ambiguidade sintática entre a casa do delegado e a do suspeito. A substituição pelo demonstrativo anafórico ('na casa deste') vincula sem dúvida a propriedade ao termo mais próximo ('o suspeito')."
    ),
    # q23 - B
    (
        "Observe o par de vocábulos 'vultoso' e 'vultuoso'. Qual frase emprega adequadamente o termo relativo a quantias expressivas de recursos?",
        [
            "O paciente apresentava um rosto vultoso após a grave crise alérgica alimentar.",
            "A instituição realizou um investimento vultoso na modernização dos laboratórios.",
            "Os manifestantes sofreram agressões vultuosas durante o protesto pacífico.",
            "O relatório continha uma quantia vultuosa de assinaturas de apoio popular.",
            "O atleta tinha traços vultosos que impressionavam a imprensa desportiva."
        ],
        "B",
        "'Vultoso' significa volumoso, de grande vulto, expressivo ou numeroso (investimento vultoso); 'vultuoso' refere-se ao rosto avermelhado ou inchado por congestão sanguínea."
    ),
    # q24 - C
    (
        "Em um conto fantástico, lê-se: 'O tempo voava enquanto os viajantes dormiam na carruagem'. Qual figura de base semântica opera no verbo 'voar' nesse período?",
        [
            "Metonímia por contiguidade territorial entre o céu e a estrada de terra.",
            "Sinestesia ao misturar a percepção acústica do relógio com a visão dos cavalos.",
            "Metáfora fundada na transferência conotativa da velocidade dos pássaros para a passagem célere das horas.",
            "Antítese que contrapõe o sono dos homens à vigília dos animais condutores.",
            "Catacrese decorrente da ausência de verbos de movimento na língua portuguesa."
        ],
        "C",
        "A expressão 'o tempo voava' ancora-se em uma metáfora poética e conotativa: o traço semântico da extrema rapidez do voo animal é transferido para a percepção subjetiva da passagem acelerada do tempo."
    ),
    # q25 - D
    (
        "Considere as frases: I. 'O juiz aplicou uma pena branda ao acusado'; II. 'A inflação do país registrou índice severo'. Qual relação semântica existe entre 'branda' e 'severo'?",
        [
            "Sinonímia contextual de intensidade monetária.",
            "Paronímia fonética que confunde os jurados e economistas.",
            "Homonímia heterográfica derivada do latim clássico arcaico.",
            "Antonímia, expressando noções opostas de moderação/suavidade versus rigor/dureza.",
            "Hiperonímia categorial que abrange todas as sentenças criminais."
        ],
        "D",
        "'Brando' (suave, moderado, clemente) e 'severo' (rigoroso, duro, áspero) constituem um par de antônimos que demarcam extremidades opostas na escala de rigor e intensidade."
    ),
    # q26 - A
    (
        "Na manchete jornalística 'Polícia desarticula ponto de venda de drogas no centro', como a semântica explica o sentido da palavra 'ponto'?",
        [
            "Trata-se de sentido polissêmico, estendendo a ideia de marcação gráfica para a de local específico de comércio ilícito.",
            "Trata-se de sentido denotativo de pontuação ortográfica utilizada em encerramento de períodos.",
            "Constitui um parônimo acidental que deveria ter sido grafado como posto rodoviário.",
            "Representa uma catacrese obrigatória por falta de substantivos na língua portuguesa.",
            "Expressa uma antonímia direta com a palavra centro na estrutura do sintagma nominal."
        ],
        "A",
        "O vocábulo 'ponto' é amplamente polissêmico: parte do sentido primordial de sinal geométrico diminuto e estende-se para local de encontro, parada de ônibus e endereço de comércio ('ponto comercial/de tráfico')."
    ),
    # q27 - B
    (
        "Em qual das opções a palavra 'censo' foi empregada em estrito acordo com seu significado demográfico?",
        [
            "Aquele jornalista demonstrou grande censo de justiça ao redigir o artigo.",
            "O IBGE divulgou os dados preliminares do censo demográfico da população brasileira.",
            "É preciso ter bom censo para resolver impasses de convivência comunitária.",
            "Ela não possui nenhum censo de direção e sempre se perde na metrópole.",
            "O censo estético daquele arquiteto moderno encantou os jurados do prêmio."
        ],
        "B",
        "'Censo' (com c) refere-se ao recenseamento estatístico e demográfico da população; 'senso' (com s) refere-se à faculdade de julgar, discernimento, juízo ou percepção (senso comum, bom senso)."
    ),
    # q28 - C
    (
        "Considere a afirmação: 'O parlamentar fez um discurso inflamado perante a assembleia lotada'. Que efeito conotativo o adjetivo 'inflamado' projeta sobre o substantivo?",
        [
            "Denota que o orador sofreu queimaduras corporais graves durante a sua fala.",
            "Indica que o microfone do plenário entrou em curto-circuito e pegou fogo físico.",
            "Conota paixão, veemência, exaltação emotiva e calor retórico na exposição dos argumentos.",
            "Sinaliza uma inadequação léxica que deve ser evitada em debates parlamentares formais.",
            "Expressa a temperatura média do auditório registrada pelos aparelhos de ar-condicionado."
        ],
        "C",
        "O adjetivo 'inflamado' é empregado em sentido figurado (conotação): a propriedade física da combustão do fogo é metaforicamente associada ao entusiasmo apaixonado, fervoroso e combativo do discurso."
    ),
    # q29 - D
    (
        "Observe o diálogo: '— O senhor pode me dar um prato de comida? — Posso, mas o senhor vai comer o prato?'. Qual recurso semântico sustenta a resposta irônica do interlocutor?",
        [
            "A oposição entre parônimos que possuem raízes gregas divergentes.",
            "A confusão intencional entre o hiperônimo refeição e o hipônimo prato.",
            "A eliminação das regras de concordância verbal da língua padrão culta.",
            "A exploração da metonímia (o continente pelo conteúdo: prato por comida) reduzida ao seu sentido puramente literal/denotativo.",
            "O emprego de termos homófonos que possuem o mesmo padrão de acentuação gráfica."
        ],
        "D",
        "A expressão cotidiana 'um prato de comida' vale-se da metonímia do recipiente pelo conteúdo. O interlocutor constrói a pilhéria ao ignorar a figura de linguagem e forçar a interpretação literal e denotativa da louça ('comer o prato')."
    ),
    # q30 - E
    (
        "No fragmento 'A empresa procedeu à cessão dos direitos autorais aos pesquisadores', o que significa o substantivo 'cessão' grafado com 'c' e dois 's'?",
        [
            "Reunião de diretoria para deliberar sobre investimentos futuros.",
            "Divisão departamental de uma fábrica de produtos químicos.",
            "Espaço de tempo dedicado à projeção de filmes cinematográficos.",
            "Conflito judicial litigioso instaurado perante a corte constitucional.",
            "Ato de ceder, transferir, alienar ou doar a titularidade de algo a outrem."
        ],
        "E",
        "'Cessão' (iniciada por 'c' e com 'ss') deriva do verbo 'ceder' e designa a transferência de posse, direito ou patrimônio a outrem. 'Sessão' é reunião e 'seção' é departamento."
    ),
    # q31 - B
    (
        "Em uma peça de publicidade automotiva, lê-se: 'O novo utilitário tem sede de estrada'. Qual transferência de sentido ocorre no vocábulo 'sede'?",
        [
            "O substantivo passa a designar o endereço comercial da fábrica montadora.",
            "A necessidade fisiológica de água é conotada como desejo ardente de percorrer quilômetros com velocidade e conforto.",
            "O termo é empregado como adjetivo relacional indicando procedência urbana do carro.",
            "Trata-se de um erro ortográfico em que o redator trocou a palavra cede pelo verbo ser.",
            "A frase expressa uma comparação analítica com o consumo excessivo de combustível fóssil."
        ],
        "B",
        "Em 'sede de estrada', a palavra 'sede' abandona o sentido biológico literal e assume valor conotativo/metafórico, denotando anseio intenso, vocação, voracidade e potência para longas viagens."
    ),
    # q32 - C
    (
        "Considere os enunciados: I. 'A testemunha delatou o esconderijo dos assaltantes'; II. 'O calor dilatou as barras de ferro da ferrovia'. Como se relacionam as palavras em destaque?",
        [
            "São homônimos perfeitos que possuem significados equivalentes.",
            "São antônimos que expressam abertura e fechamento de estruturas metálicas.",
            "São parônimos que possuem grafia e pronúncia semelhantes, mas sentidos totalmente distintos.",
            "São hipônimos de um mesmo verbo transitivo direto da terceira conjugação.",
            "Trata-se de formas de gírias populares consagradas pelo noticiário policial matutino."
        ],
        "C",
        "'Delatar' (denunciar comparsas) e 'dilatar' (aumentar de volume/tamanho ou postergar prazo) são vocábulos parônimos: diferenciam-se por uma única vogal, com conteúdos semânticos absolutamente diversos."
    ),
    # q33 - D
    (
        "Na frase 'Aquele cientista é um poço de sabedoria', qual processo semântico explica a caracterização do intelectual?",
        [
            "Catacrese inevitável por falta de termos técnicos na língua portuguesa.",
            "Eufemismo que busca suavizar a velhice do pesquisador sênior homenageado.",
            "Ironia ácida que questiona a qualidade dos artigos publicados pelo acadêmico.",
            "Metáfora conotativa que projeta a profundidade e a inesgotabilidade da água subterrânea sobre o conhecimento humano.",
            "Homonímia heterográfica associada a um pleonasmo vicioso redundante."
        ],
        "D",
        "A metáfora 'poço de sabedoria' ancora-se na analogia entre o poço (reservatório profundo de água límpida) e a mente culta (repositório vasto e profundo de saber), gerando uma conotação altamente elogiosa."
    ),
    # q34 - E
    (
        "Observe a oração com ambiguidade estrutural: 'Vi o professor com o telescópio'. Quais são as duas leituras legítimas que a sintaxe permite dessa frase?",
        [
            "O professor comprou o telescópio ou o vendeu para um instituto de astronomia.",
            "O telescópio estava quebrado ou necessitava de calibração mecânica imediata.",
            "A frase foi dita por um aluno do ensino fundamental ou por um pesquisador sênior.",
            "O verbo ver foi utilizado no presente do indicativo ou no pretérito imperfeito.",
            "Eu usei o telescópio para enxergar o professor, ou o professor estava segurando/portando o telescópio quando o vi."
        ],
        "E",
        "A ambiguidade decorre da posição da locução 'com o telescópio': ela pode funcionar como adjunto adverbial de instrumento do sujeito que vê ('eu vi por meio do aparelho') ou como adjunto adnominal do objeto ('o professor que portava o telescópio')."
    ),
    # q35 - A
    (
        "No fragmento 'A decisão ministerial deferiu os recursos protocolados pelos sindicatos', se o redator quisesse expressar que a decisão foi contrária, qual verbo deveria ter utilizado?",
        [
            "Indeferiu.",
            "Diferiu.",
            "Dilatou.",
            "Descreveu.",
            "Infligiu."
        ],
        "A",
        "O antônimo direto de 'deferir' (aprovar, conceder) é 'indeferir' (rejeitar, negar, desacolher). 'Diferir' significa adiar ou divergir, não sendo a forma jurídica antônima de aprovação."
    ),
    # q36 - C
    (
        "Considere a estrofe de Vinicius de Moraes: 'Que não seja imortal, posto que é chama / Mas que seja infinito enquanto dure'. Qual relação semântica de oposição o poeta estabelece entre os termos?",
        [
            "Oposição irreconciliável entre a vida dos homens e a eternidade dos anjos divinos.",
            "Sinonímia perfeita entre imortalidade cronológica e infinitude afetiva instantânea.",
            "Paradoxo lírico que contrapõe a finitude temporal do amor ('não seja imortal') à sua intensidade qualitativa absoluta no presente vivido ('infinito enquanto dure').",
            "Crítica irônica contra a hipocrisia dos relacionamentos matrimoniais burgueses.",
            "Antonímia restrita à temperatura do fogo que consome as cartas de amor."
        ],
        "C",
        "O poeta articula uma contradição de termos (paradoxo): o amor humano é finito no tempo do relógio ('chama' que se apaga), mas enquanto existe na consciência, possui densidade 'infinita', ressignificando a oposição entre mortal e eterno."
    ),
    # q37 - D
    (
        "Em qual das alternativas o verbo 'retificar' foi empregado com o significado adequado de correção e alinhamento?",
        [
            "O presidente retificou sua confiança irrestrita nos membros da diretoria.",
            "A assembleia retificou o tratado de fronteiras que já vigorava há cem anos.",
            "O tribunal retificou a sentença anterior mantendo todas as condenações do réu.",
            "O perito retificou as coordenadas no laudo após constatar um erro de medição.",
            "O médico retificou a receita original sem alterar nenhuma das dosagens prescritas."
        ],
        "D",
        "'Retificar' significa tornar reto, corrigir, emendar ou sanar falhas ('retificou as coordenadas após erro de medição'). As demais orações exigiam 'ratificar' (confirmar, validar)."
    ),
    # q38 - E
    (
        "Considere as expressões: 'pé da montanha', 'asa da xícara' e 'boca da garrafa'. Como a semântica estilística classifica esses casos específicos de polissemia?",
        [
            "Antíteses poéticas criadas pelos escritores românticos do século dezenove.",
            "Metonímias que expressam a troca obrigatória da matéria pelo instrumento.",
            "Eufemismos destinados a atenuar termos grosseiros da linguagem popular.",
            "Ambiguidade viciosa que prejudica a comunicação em contratos imobiliários.",
            "Catacreses, isto é, metáforas desgastadas e cristalizadas no uso comum para suprir a ausência de termos próprios no idioma."
        ],
        "E",
        "A catacrese é uma metáfora que se consagrou pelo uso cotidiano generalizado a ponto de perder seu caráter figurado original, preenchendo a carência de um termo técnico específico (pé da mesa, asa da xícara, boca da garrafa)."
    ),
    # q39 - A
    (
        "Na frase 'O réu alegou que o disparo foi acidental, mas as câmeras flagraram a ação premeditada', qual relação semântica une 'acidental' e 'premeditada'?",
        [
            "Antonímia, confrontando a ação fortuita/involuntária com a conduta planejada com cálculo prévio.",
            "Sinonímia, comprovando que ambas as condutas caracterizam crime culposo simples.",
            "Paronímia que confunde os peritos na análise das imagens de segurança da rua.",
            "Hiperonímia que subordina a premeditação ao conjunto dos eventos acidentais da vida.",
            "Homonímia homófona que não permite a distinção das condutas pelo tribunal do júri."
        ],
        "A",
        "'Acidental' (casual, fortuito, sem intenção) e 'premeditado' (antecipadamente planejado, calculado) são vocábulos antônimos cruciais para a dosimetria da pena no direito penal."
    ),
    # q40 - B
    (
        "Assinale o enunciado que apresenta o emprego correto do substantivo 'concerto' grafado com a letra 'c':",
        [
            "O eletricista realizou o concerto da fiação danificada pela forte tempestade.",
            "A orquestra sinfônica apresentou um concerto memorável no Theatro Municipal.",
            "Levei o calçado rasgado ao sapateiro para que ele fizesse o concerto adequado.",
            "O técnico de informática finalizou o concerto do computador em menos de uma hora.",
            "A prefeitura anunciou o concerto urgente da pavimentação asfáltica da avenida."
        ],
        "B",
        "'Concerto' (com 'c') refere-se à apresentação musical de orquestra ou harmonia sonora; 'conserto' (com 's') refere-se a reparo, restauração ou correção de objetos danificados."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Em um conto de Guimarães Rosa, lê-se: 'O sertão é do tamanho do mundo. O sertão não tem janelas nem portas. O sertão está dentro da gente'. Analise a progressão dos sentidos da palavra 'sertão' da primeira para a terceira proposição:",
        [
            "A palavra mantém-se rigorosamente em sentido denotativo de bioma árido da caatinga nordestina.",
            "O vocábulo comete erro semântico ao igualar uma região geográfica ao planeta Terra.",
            "Trata-se de uma homonímia imperfeita que utiliza três palavras de étimos arcaicos distintos.",
            "A palavra desloca-se de uma dimensão espacial hiperbólica para uma conotação existencial e psicológica profunda, transformando o espaço físico em paisagem da alma humana.",
            "O autor utilizou uma paronímia acidental que desqualifica a coerência do conto sertanejo."
        ],
        "D",
        "- **Etapa 1:** Na primeira proposição ('O sertão é do tamanho do mundo'), a palavra expande-se por hipérbole poética, descolando-se da geografia restrita.\n- **Etapa 2:** Na terceira frase ('O sertão está dentro da gente'), o termo atinge a máxima densidade conotativa: o sertão deixa de ser um lugar do mapa e converte-se no território infinito dos afetos, dos medos e dos dilemas metafísicos do ser humano."
    ),
    # q42 - E
    (
        "Considere o anúncio publicitário de um veículo de tração nas quatro rodas: 'Ele não anda na lama; ele desfila. Encare os caminhos mais duros com a maciez que só o nosso utilitário proporciona'. Analise a rede de relações semânticas articuladas pelo texto para convencer o consumidor:",
        [
            "O anúncio é contraditório e anula o interesse do comprador por associar lama a desfile de moda.",
            "O texto baseia-se unicamente em dados denotativos fornecidos pelos engenheiros mecânicos da montadora.",
            "As palavras foram empregadas sem qualquer relação de sinonímia ou antonímia com a realidade automotiva.",
            "A mensagem falha por utilizar termos parônimos que confundem os clientes nas concessionárias.",
            "O texto desconstrói o sentido denotativo de 'andar na lama' e instaura a conotação de 'desfilar', articulando a antítese entre 'caminhos duros' (aspereza) e 'maciez' (conforto supremo) como trunfo persuasivo."
        ],
        "E",
        "- **Etapa 1:** A substituição de 'andar' por 'desfilar' opera um salto conotativo: transforma o esforço de superar o barro em uma exibição de elegância e facilidade aristocrática.\n- **Etapa 2:** A articulação antitética entre a aspereza das trilhas ('caminhos mais duros') e o bem-estar do habitáculo ('maciez') resolve o dilema do comprador, prometendo potência e requinte em uma síntese altamente persuasiva."
    ),
    # q43 - A
    (
        "Em um relatório pericial sobre desastre aéreo, lê-se: 'O piloto infringiu o plano de voo homologado, o que culminou no acidente; a autoridade aeronáutica, por sua vez, infligiu-lhe a cassação do brevê'. Analise a precisão paronímica do redator técnico:",
        [
            "O redator foi exemplar: empregou 'infringiu' para violação de norma regulamentar e 'infligiu' para a aplicação compulsória de uma penalidade administrativa.",
            "O redator cometeu uma inversão de vocábulos que anula a validade jurídica de todo o laudo pericial.",
            "Ambas as palavras significam rigorosamente a mesma coisa e deveriam ter sido grafadas com 'r'.",
            "A forma infligiu foi abolida das resoluções da Agência Nacional de Aviação Civil.",
            "O texto deveria ter empregado diferiu e deferiu para garantir o paralelismo sintático."
        ],
        "A",
        "- **Etapa 1:** 'Infringir' (com 'r' após o 'f') significa violar, transgredir ou desobedecer uma lei, regra ou plano ('infringiu o plano de voo').\n- **Etapa 2:** 'Infligir' (com 'l' após o 'f') significa aplicar, impor ou cominar uma pena, castigo ou sanção ('infligiu a cassação do brevê'). O relatório pericial atingiu o padrão-ouro de exatidão técnica."
    ),
    # q44 - B
    (
        "Considere a estrofe de Carlos Drummond de Andrade no poema 'A flor e a náusea': 'Uma flor nasceu na rua! / Passem de longe, bondes, ônibus, rio de aço do tráfego. / Uma flor ainda desbotada / ilude a polícia, rompe o asfalto'. Analise a densidade semântica da expressão 'rio de aço do tráfego' e da imagem da 'flor':",
        [
            "O 'rio de aço' é denotativo por tratar-se de uma ponte de metal e a 'flor' representa um espécime botânico catalogado.",
            "O 'rio de aço' é uma metáfora conotativa da mecanização desumanizadora da metrópole moderna, enquanto a 'flor que rompe o asfalto' simboliza a teimosa resistência da vida e da poesia contra a opressão.",
            "Ambas as expressões constituem catacreses que demonstram a pobreza lexical da poesia moderna brasileira.",
            "A imagem do tráfego é uma hipérbole cômica criada para divertir os leitores dos jornais cariocas.",
            "Trata-se de uma homonímia perfeita que confunde o fluxo dos automóveis com o curso da água potável."
        ],
        "B",
        "- **Etapa 1:** A metáfora conotativa 'rio de aço do tráfego' sintetiza a selva urbana industrializada: a frieza do metal, a velocidade cega e a alienação dos veículos pesados.\n- **Etapa 2:** Em contraste antitético violento, a frágil 'flor' que brota na fresta do asfalto personifica a força subversiva da esperança, da arte e da humanidade, que sobrevivem mesmo nos terrenos mais hostis da história."
    ),
    # q45 - C
    (
        "Observe a formulação jurídica: 'O magistrado declarou-se incompetente para julgar a causa'. Como a semântica e a pragmática explicam o sentido da palavra 'incompetente' nesse contexto institucional?",
        [
            "O magistrado confessou publicamente sua ignorância e despreparo técnico para exercer a função judicante.",
            "O termo foi utilizado como insulto pessoal proferido pelo advogado de acusação nos autos.",
            "Trata-se do sentido técnico e denotativo do termo no direito processual, significando carência de jurisdição ou atribuição legal para atuar em determinado foro, sem qualquer juízo sobre sua capacidade profissional.",
            "A palavra assumiu uma conotação jocosa comum em julgamentos de crimes de menor potencial ofensivo.",
            "Constitui um parônimo defeituoso que deveria ser substituído pela expressão juiz impedido."
        ],
        "C",
        "- **Etapa 1:** No uso comum e popular (conotativo/pejorativo), 'incompetente' é quem carece de habilidade, inteligência ou eficácia no trabalho.\n- **Etapa 2:** No jargão processual do Direito (denotação estrita), 'competência' é a medida da jurisdição conferida pela lei; logo, declarar-se 'incompetente' significa unicamente que aquele tribunal não tem a atribuição legal para processar aquele tipo de matéria, preservando intacta a dignidade do juiz."
    ),
    # q46 - E
    (
        "Em um romance policial, o narrador escreve: 'O detetive encontrou o suspeito sentado no banco em frente ao banco'. Como a teoria da semântica classifica a repetição da palavra 'banco' e qual elemento desfaz o duplo sentido?",
        [
            "Trata-se de um erro de cacofonia que invalida a continuidade da narrativa literária.",
            "A palavra é um parônimo que exige a inclusão de pronomes reflexivos na segunda ocorrência.",
            "Ambas as ocorrências referem-se à mesma instituição financeira em virtude de uma catacrese comercial.",
            "Trata-se de uma sinonímia perfeita que utiliza o vocábulo com idêntica conotação de repouso.",
            "Trata-se de homônimos perfeitos (mesma grafia e som, mas étimos e significados distintos: assento público versus instituição bancária); o contexto sintático e pragmático desfaz imediatamente a ambiguidade."
        ],
        "E",
        "- **Etapa 1:** A primeira ocorrência ('sentado no banco') remonta ao substantivo germânico *bank* (assento de praça); a segunda ('em frente ao banco') remonta ao étimo italiano da banca de crédito financeiro. São homônimos perfeitos.\n- **Etapa 2:** O cérebro do leitor opera o desmonte da ambiguidade em frações de segundo por meio da ancoragem contextual (ninguém senta sobre uma agência bancária de tijolos; ninguém instala caixas eletrônicos em uma tábua de praça)."
    ),
    # q47 - A
    (
        "Considere a ambiguidade no enunciado jornalístico: 'O candidato conversou com a eleitora que foi vaiada no comício'. Analise as duas possibilidades sintático-semânticas que a oração relativa engendra:",
        [
            "A oração 'que foi vaiada' pode restringir o substantivo 'candidato' (o candidato foi o vaiado) ou a 'eleitora' (a mulher foi o alvo das vaias do público).",
            "A frase cometeu erro de concordância verbal com o verbo conversar no pretérito perfeito.",
            "O pronome relativo indica que o comício inteiro foi cancelado pelas autoridades policiais.",
            "A ambiguidade reside no fato de não sabermos se o candidato era homem ou mulher.",
            "A frase expressa uma metonímia em que o comício substitui o voto nas urnas eletrônicas."
        ],
        "A",
        "- **Etapa 1:** O pronome relativo 'que' pode ter como antecedente referencial tanto o núcleo do sujeito ('o candidato') quanto o núcleo do adjunto/complemento ('a eleitora').\n- **Etapa 2:** Embora a proximidade favoreça 'a eleitora', a ausência de vírgula ou a reestruturação da frase gera ambiguidade estrutural sobre quem sofreu a hostilidade da plateia, exigindo redação desambiguada ('O candidato, que foi vaiado, conversou...' ou 'O candidato conversou com a eleitora que havia sido vaiada')."
    ),
    # q48 - B
    (
        "Em um manifesto político, lê-se: 'Não lutamos apenas contra a corrupção visível, mas contra a podridão invisível das instituições'. Analise a operação semântica de 'podridão' nesse contexto discursivo:",
        [
            "O vocábulo foi utilizado em sentido denotativo de decomposição orgânica de carnes e alimentos.",
            "O termo atua em sentido conotativo e metafórico, transferindo a ideia de putrefação biológica para o plano moral e político da degradação ética do poder público.",
            "A frase cometeu uma catacrese involuntária que enfraquece a credibilidade da tese defendida.",
            "Trata-se de uma homofonia imperfeita que deveria ter sido substituída por fragrância institucional.",
            "A palavra atua como hipônimo de substância química corrosiva com base em carbono."
        ],
        "B",
        "- **Etapa 1:** O sentido denotativo primordial de 'podridão' restringe-se à degradação biológica de matéria orgânica putrefata.\n- **Etapa 2:** Ao ser acoplado a 'das instituições', opera-se uma metáfora conotativa de extraordinária força depreciativa: a degradação ética, o suborno e a desonestidade são representados como uma peste que corrompe e apodrece o tecido da vida republicana."
    ),
    # q49 - C
    (
        "Considere o texto: 'Os veículos pesados destruíram o asfalto da rodovia. Caminhões e carretas transitavam com carga acima do limite legal'. Qual mecanismo léxico-semântico comanda a progressão referencial entre as duas frases?",
        [
            "Antonímia contraditória que nega a passagem dos automóveis pela estrada de rodagem.",
            "Paronímia que explora a semelhança sonora entre veículos e carretas.",
            "Articulação entre hiperônimo ('veículos pesados') e hipônimos ('caminhões e carretas'), garantindo coesão anafórica e detalhamento da informação sem repetição léxica.",
            "Catacrese que substitui termos ausentes no dicionário de engenharia de tráfego.",
            "Ambiguidade deliberada criada para proteger os motoristas autuados pelas balanças."
        ],
        "C",
        "- **Etapa 1:** Na primeira sentença, 'veículos pesados' funciona como hiperônimo amplo que engloba a categoria genérica de transporte rodoviário de carga.\n- **Etapa 2:** Na segunda oração, a referência é desdobrada em seus hipônimos específicos ('caminhões e carretas'), assegurando progressão temática coesa, enriquecimento informativo e variedade lexical de alto padrão dissertativo."
    ),
    # q50 - D
    (
        "Observe a fala do personagem machadiano: 'A vida é uma loteria; uns tiram a sorte grande, outros saem de mãos vazias'. Qual recurso semântico sustenta a visão de mundo pessimista exposta?",
        [
            "A utilização do termo loteria em sentido denotativo de jogo de apostas da Caixa Econômica.",
            "O emprego de homófonos heterográficos que confundem o destino dos homens com bilhetes de papel.",
            "A criação de um neologismo literário que busca revolucionar a morfologia do idioma pátrio.",
            "A metáfora conotativa da vida como jogo de azar, contrapondo antiteticamente os contemplados com a fortuna e os deserdados pelo destino cego.",
            "A eliminação da ambiguidade por meio de operadores argumentativos de adição cumulativa."
        ],
        "D",
        "- **Etapa 1:** A oração estabelece uma metáfora conotativa nuclear: a existência humana não é fruto do mérito, da virtude ou da razão, mas de um sorteio caótico e desprovido de justiça natural ('uma loteria').\n- **Etapa 2:** A antítese entre os vencedores que colhem 'a sorte grande' e os miseráveis desprovidos ('mãos vazias') corporifica o ceticismo irônico machadiano sobre o absurdo e a gratuidade da condição social humana."
    ),
    # q51 - A
    (
        "Considere a distinção entre os parônimos 'discriminar' e 'descriminar'. Em qual das opções o emprego de ambas as palavras obedece estritamente ao código culto?",
        [
            "O estatuto busca descriminar a conduta das minorias para que a sociedade não as venha a discriminar.",
            "O juiz resolveu discriminar a conduta do acusado para que a lei pudesse descriminar o caso.",
            "É preciso descriminar todos os itens da nota fiscal antes de efetuar a entrega das compras.",
            "A comissão vai discriminar o porte de drogas e descriminar os orçamentos das secretarias.",
            "Ambas as palavras significam perdoar crimes e são perfeitamente sinônimas na legislação penal."
        ],
        "A",
        "- **Etapa 1:** 'Descriminar' (com 'e') significa retirar o caráter de crime, descriminalizar, despenalizar ou absolver uma conduta perante a lei penal.\n- **Etapa 2:** 'Discriminar' (com 'i') significa discernir, diferenciar, separar minuciosamente ou segregar/tratar com preconceito social. A alternativa A aplica com precisão cirúrgica ambas as noções no mesmo contexto ético-jurídico."
    ),
    # q52 - B
    (
        "Em um conto de Clarice Lispector, a narradora afirma: 'Olhei o cego mascando chicletes; aquele olhar sem olhos devorava o meu segredo'. Analise o paradoxo e a sinestesia presentes na expressão 'olhar sem olhos':",
        [
            "Trata-se de um erro biológico que a revisora da editora esqueceu de corrigir no original.",
            "A expressão articula um paradoxo conotativo (a visão que decorre da própria cegueira) somado a uma transferência sensorial (o olhar cego que 'devora' a alma), deflagrando a epifania da protagonista.",
            "A frase é uma metáfora denotativa restrita à oftalmologia clínica dos hospitais cariocas.",
            "Trata-se de uma antonímia perfeita entre o ato de mastigar e a faculdade da audição humana.",
            "O narrador utilizou um pleonasmo vicioso redundante que empobrece a literatura intimista."
        ],
        "B",
        "- **Etapa 1:** 'Olhar sem olhos' configura um paradoxo conotativo supremo: aquele que não enxerga a luz física exterior possui um olhar interior invasivo, desestabilizador e desconcertante.\n- **Etapa 2:** Ao associar a visão cega à ação sinestésica e agressiva de 'devorar' o segredo burguês da personagem Ana (do conto 'Amor'), Clarice opera a clássica epifania clariceana: a revelação do abismo da existência por meio de um fato cotidiano insignificante."
    ),
    # q53 - C
    (
        "Considere o anúncio imobiliário: 'Alugam-se excelentes salas para profissionais liberais recém-reformadas'. Qual é a falha semântica e como reescrevê-la sem ambiguidade?",
        [
            "O adjetivo liberais cometeu um erro de regência com a preposição para.",
            "A palavra salas deveria estar no singular por tratar-se de sujeito indeterminado.",
            "A posição do adjetivo 'recém-reformadas' gera ambiguidade estrutural (parece qualificar as profissionais e não os imóveis); correção: 'Alugam-se salas recém-reformadas para profissionais liberais'.",
            "O anúncio é perfeito e não admite nenhuma interpretação cômica ou ambígua.",
            "A preposição para deveria ser substituída por mediante para indicar o preço do aluguel."
        ],
        "C",
        "- **Etapa 1:** Pelo princípio da proximidade sintática, o particípio adjetivado 'recém-reformadas' conecta-se diretamente ao substantivo antecedente 'profissionais liberais', gerando a leitura absurda de que as pessoas passaram por reforma.\n- **Etapa 2:** O deslocamento imediato do modificador para junto do substantivo a que realmente se refere ('salas recém-reformadas') desfaz por completo a ambiguidade estrutural e garante a seriedade do anúncio."
    ),
    # q54 - D
    (
        "No fragmento 'A jovem médica herdou a clínica e a dedicação do pai', qual fenômeno semântico opera na coordenação dos substantivos 'clínica' e 'dedicação'?",
        [
            "Paronímia imperfeita que mistura vocábulos latinos com palavras de origem árabe.",
            "Pleonasmo redundante que repete duas noções médicas perfeitamente equivalentes.",
            "Ambiguidade viciosa que impede a apuração do imposto de herança pelo fisco.",
            "Zeugma/silepse semântica que acopla ao mesmo verbo transitivo um objeto concreto material ('clínica') e um objeto abstrato moral ('dedicação'), gerando concisão estilística expressiva.",
            "Antonímia contraditória que desqualifica a competência técnica da profissional de saúde."
        ],
        "D",
        "- **Etapa 1:** O verbo 'herdar' é empregado simultaneamente em sentido estrito/denotativo (receber um imóvel/empresa por herança legal) e em sentido figurado/conotativo (assimilar um valor moral ou traço de personalidade).\n- **Etapa 2:** Essa articulação estilística entre o polo concreto e o polo abstrato sob a égide do mesmo regente enriquece a frase, traduzindo em poucas palavras a continuidade tanto do patrimônio físico quanto do legado ético da família."
    ),
    # q55 - E
    (
        "Observe a afirmação: 'O projeto foi cancelado em virtude da falta de recursos financeiros'. Se o autor pretendesse imprimir uma nuance irônica ou crítica de que a justificativa foi mera desculpa formal, qual modificador semântico alcançaria esse efeito?",
        [
            "Substituir 'em virtude de' pela conjunção conformativa segundo o cronograma.",
            "Eliminar o substantivo projeto e manter apenas o pronome demonstrativo este.",
            "Colocar o verbo cancelar no pretérito imperfeito do subjuntivo simples.",
            "Trocar a locução adverbial por um numeral fracionário de valor aproximado.",
            "Inserir o adjetivo 'suposta' ou aspas em 'falta de recursos' ('em virtude da suposta falta de recursos'), instaurando uma atitude epistêmica de desconfiança e ironia crítica."
        ],
        "E",
        "- **Etapa 1:** No texto original, o enunciado apresenta a justificativa orçamentária como um dado factual e incontroverso da realidade.\n- **Etapa 2:** A inserção do modificador modalizador 'suposta' (ou o uso discursivo das aspas de distanciamento) introduz a dúvida epistêmica e a ironia pragmática, sinalizando ao leitor que a falta de verbas foi um pretexto burocrático para mascarar as verdadeiras razões políticas do cancelamento."
    ),
    # q56 - B
    (
        "Considere a oração: 'O caçador abateu a onça veloz na floresta tropical'. Se a oração for isolada de contexto, quais duas leituras a função sintático-semântica de 'veloz' engendra?",
        [
            "O adjetivo pode indicar o modelo da arma utilizada ou o nome científico do animal.",
            "Pode atuar como adjunto adnominal inerente (a onça que era rápida por natureza) ou como predicativo do objeto circunstancial (a onça que corria velozmente no instante em que foi abatida).",
            "Pode caracterizar o tempo decorrido desde o disparo até o recolhimento da carcaça.",
            "O adjetivo veloz transforma a frase em uma oração coordenada sindética explicativa.",
            "Trata-se de uma homonímia imperfeita que confunde felinos com aves de rapina."
        ],
        "B",
        "- **Etapa 1:** Como adjunto adnominal, 'veloz' é atributo permanente e caracterizador do animal ('a onça veloz').\n- **Etapa 2:** Como predicativo do objeto, 'veloz' descreve o estado momentâneo da fera no momento do tiro ('abateu a onça quando ela se encontrava veloz/em fuga'). Essa dupla possibilidade semântica exemplifica como a mobilidade funcional gera sutilezas interpretativas na língua."
    ),
    # q57 - C
    (
        "Em um manifesto sobre direitos dos animais, lê-se: 'Os animais não são coisas; são sujeitos de uma vida sensível'. Analise a desconstrução léxica operada pela negação do substantivo 'coisas':",
        [
            "A frase comete um erro de classificação zoológica ao retirar os animais do reino biológico.",
            "O autor utilizou uma paronímia acidental que confunde animais domésticos com objetos de decoração.",
            "O texto opera a superação do estatuto jurídico tradicional de 'res' (coisa/propriedade inanimada) e ressignifica semântica e eticamente os animais como seres sencientes dotados de valor próprio e dignidade.",
            "A negação elimina a possibilidade de os animais receberem alimentação e cuidados veterinários.",
            "Trata-se de uma metonímia que substitui a espécie humana pelos animais de tração rural."
        ],
        "C",
        "- **Etapa 1:** Historicamente e no direito civil arcaico, os animais eram semanticamente classificados na categoria de 'coisas' (bens semoventes suscetíveis de apropriação e descarte).\n- **Etapa 2:** Ao negar categoricamente o hiperônimo reificador ('não são coisas') e contrapor o conceito de 'sujeitos de uma vida sensível', o manifesto opera uma refundação semântica e ética contemporânea, elevando os animais ao estatuto de seres dotados de senciência, dignidade e proteção legal."
    ),
    # q58 - D
    (
        "Considere as frases: I. 'O diplomata ratificou o acordo de paz com o país vizinho'; II. 'O redator retificou a informação incorreta publicada no jornal'. Como a semântica avalia a precisão dos vocábulos destacados?",
        [
            "Ambas as frases estão erradas por confundirem parônimos que não existem na língua portuguesa.",
            "A frase I deveria empregar retificou e a frase II deveria empregar ratificou para manter a lógica.",
            "Ambas as frases poderiam utilizar indistintamente qualquer um dos termos sem alteração de sentido.",
            "Ambas estão perfeitamente corretas: 'ratificar' significa confirmar ou validar um pacto; 'retificar' significa corrigir ou consertar um dado inexato.",
            "A primeira frase é conotativa poética e a segunda é uma denotação médica hospitalar."
        ],
        "D",
        "- **Etapa 1:** Na frase I, 'ratificou' é a confirmação solene e a validação jurídica de um tratado diplomático bilateral (correto).\n- **Etapa 2:** Na frase II, 'retificou' é a correção pública de um erro factual cometido na edição anterior da publicação (correto). O par de parônimos foi manejado com absoluta maestria gramatical e semântica."
    ),
    # q59 - E
    (
        "Na famosa canção popular brasileira, afirma-se: 'O mar quando quebra na praia é bonito, é bonito'. Se examinarmos a palavra 'mar', qual é a diferença entre seu valor denotativo em um mapa geográfico e seu valor na canção poética?",
        [
            "No mapa o mar é fictício e na canção ele é uma substância química composta por cloro e sódio.",
            "Na canção o termo perde sua grafia original por imposição da métrica do samba baiano.",
            "O mar do mapa é um hiperônimo e o mar da canção é um hipônimo de lago artificial.",
            "Não existe nenhuma diferença teórica, pois a palavra mar sempre expressa exatamente o mesmo conceito.",
            "No mapa geográfico o vocábulo tem valor puramente denotativo e referencial (massa de água salgada); na canção, ganha densidade conotativa, simbolizando a força da natureza, a beleza estética, a ancestralidade e o sentimento humano."
        ],
        "E",
        "- **Etapa 1:** A cartografia e a hidrografia operam no plano denotativo estrito: o mar é uma bacia hídrica salgada delimitada por coordenadas geográficas precisas.\n- **Etapa 2:** Na esfera da lírica e da canção de Caymmi, o mar transcende o elemento mineral para tornar-se símbolo conotativo da imensidão, do mistério, da morada de divindades ancestrais e da identidade cultural do povo litorâneo, provando que a conotação expande infinitamente os horizontes do signo linguístico."
    ),
    # q60 - A
    (
        "Considere a afirmação em um debate sobre linguagem e sociedade: 'As palavras não são neutras; elas carregam consigo a memória social e as disputas de poder de seu tempo'. Como a semântica discursiva contemporânea fundamenta essa tese?",
        [
            "Demonstrando que todo vocábulo ultrapassa sua casca denotativa abstrata no dicionário, sendo preenchido por valorações ideológicas, conotações históricas e intenções discursivas construídas nas relações sociais reais.",
            "Afirmando que as palavras deveriam ser substituídas por números matemáticos para anular qualquer debate.",
            "Comprovando que os dicionários são obras inúteis que contêm apenas erros ortográficos acumulados.",
            "Exigindo que o poder legislativo crie leis proibindo o uso de metáforas em livros didáticos escolares.",
            "Defendendo que a língua portuguesa é um sistema perfeito que nunca sofreu alterações em sua história."
        ],
        "A",
        "- **Etapa 1:** A semântica tradicional tendia a encarar as palavras como unidades estáticas e puras do dicionário (denotação pura).\n- **Etapa 2:** A semântica discursiva e enunciativa moderna (Mikhail Bakhtin, Rodolfo Ilari, Oswald Ducrot) comprova que o sentido é indissociável de quem fala, para quem fala e em que época histórica fala: as palavras são arenas onde se confrontam visões de mundo, conotações culturais e forças ideológicas vivas."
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
print(f"Distribuição de Gabarito Cap 10: {contagem}")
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
linhas.append('objeto_de_conhecimento: "Semântica e Construção Textual de Sentido: Denotação, Conotação, Polissemia e Relações Léxicas"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Semântica e Construção Textual de Sentido: Denotação, Conotação, Polissemia e Relações Léxicas")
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
linhas.append("- ILARI, Rodolfo. *Introdução à Semântica: Brincando com a Gramática*. 8. ed. São Paulo: Contexto, 2011.")
linhas.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. *Ler e Compreender os Sentidos do Texto*. 3. ed. São Paulo: Contexto, 2015.")
linhas.append("- ULLMANN, Stephen. *Semântica: Uma Introdução à Ciência do Significado*. 5. ed. Lisboa: Fundação Calouste Gulbenkian, 1987.")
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
    print(f"\n🏆 SUCESSO: Capítulo 10 100% Validado e Salvo em {caminho_final}")
else:
    print(f"\n❌ ERRO: Falha na validação do Capítulo 10 (Exit Code {res.returncode})")
    sys.exit(1)

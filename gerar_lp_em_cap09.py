# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 09
Objeto: Palavras Invariáveis e Conectivos: Advérbio, Preposição, Conjunção e Operadores Lógicos
Habilidades: EM13LP02, EM13LP08
Destino: content/medio/volume-unico/lingua-portuguesa/cap-09-palavras-invariaveis-conectivos/ebooks/em-lp-c09-obj1-adverbio-preposicao-conjuncao-conectivos-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-09-palavras-invariaveis-conectivos\ebooks\em-lp-c09-obj1-adverbio-preposicao-conjuncao-conectivos-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c09.md"
habilidade = "EM13LP08"
slug_objeto = "palavras-invariaveis-conectivos"
ebook_fonte = "em-lp-c09-obj1-adverbio-preposicao-conjuncao-conectivos.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "Como a gramática descritiva define a função primordial da classe dos advérbios no enunciado?",
        [
            "Expressar circunstâncias modificando verbo, adjetivo, outro advérbio ou uma oração inteira.",
            "Substituir os substantivos próprios em funções de sujeito composto.",
            "Conectar orações coordenadas por meio de desinências flexionais.",
            "Indicar a quantidade matemática absoluta de entidades no discurso.",
            "Operar a flexão de gênero e número em sintagmas nominais complexos."
        ],
        "A",
        "O advérbio é palavra invariável que expressa circunstâncias (tempo, modo, lugar, causa etc.), modificando verbos, adjetivos, outros advérbios ou sentenças inteiras."
    ),
    # q02 - B
    (
        "Dentre os termos a seguir, qual constitui um exemplo legítimo de preposição essencial da língua portuguesa?",
        [
            "Mediante.",
            "Perante.",
            "Consoante.",
            "Durante.",
            "Segundo."
        ],
        "B",
        "'Perante' pertence ao rol das preposições essenciais (a, ante, após, até, com, contra, de, desde, em, entre, para, perante, por, sem, sob, sobre, trás). Mediante, consoante, durante e segundo são acidentais."
    ),
    # q03 - C
    (
        "Dentre as conjunções a seguir, aponte aquela que cumpre a função de quebrar a expectativa e introduzir uma adversidade na frase:",
        [
            "Portanto.",
            "Porquanto.",
            "Todavia.",
            "Conforme.",
            "Por conseguinte."
        ],
        "C",
        "'Todavia' é conjunção coordenativa adversativa, estabelecendo contraste ou quebra de expectativa entre as ideias conectadas."
    ),
    # q04 - D
    (
        "Na frase 'Choveu torrencialmente; logo, o trânsito da cidade ficou paralisado', qual valor semântico a conjunção 'logo' expressa?",
        [
            "Causa imediata da precipitação pluviométrica.",
            "Adição de eventos cronológicos sucessivos.",
            "Concessão diante de um obstáculo intransponível.",
            "Conclusão lógica decorrente do fato antecedente.",
            "Finalidade planejada pelos órgãos municipais."
        ],
        "D",
        "A conjunção 'logo' atua como conjunção coordenativa conclusiva, deduzindo o efeito necessário do enunciado anterior."
    ),
    # q05 - E
    (
        "Qual locução conjuntiva estabelece uma relação de proporção concomitante entre duas ações?",
        [
            "A fim de que.",
            "Visto que.",
            "Desde que.",
            "Ainda que.",
            "À medida que."
        ],
        "E",
        "'À medida que' é locução conjuntiva proporcional, indicando que o processo da oração subordinada avança em proporção direta com o da oração principal."
    ),
    # q06 - B
    (
        "Observe o emprego da palavra 'meio' em 'Ela estava meio apreensiva com o resultado do exame'. Por que o termo não flexiona?",
        [
            "Porque atua como adjetivo qualificativo uniforme de gênero.",
            "Porque atua como advérbio de intensidade, sendo classe estritamente invariável.",
            "Porque a palavra apreensiva exige concordância ideológica no masculino.",
            "Porque se trata de um numeral fracionário de valor fixo.",
            "Porque o verbo de ligação bloqueia a flexão de adjuntos."
        ],
        "B",
        "No sentido de 'um pouco' ou 'parcialmente', 'meio' modifica um adjetivo ('apreensiva'), funcionando como advérbio e permanecendo rigorosamente invariável."
    ),
    # q07 - C
    (
        "Dentre as orações abaixo, em qual a preposição 'de' expressa relação de matéria de que algo é feito?",
        [
            "Eles morreram de frio durante o rigoroso inverno alpino.",
            "O jovem escritor veio de Minas Gerais para a capital.",
            "Ela guardava uma elegante pulseira de ouro na gaveta.",
            "O professor falou de literatura moderna na conferência.",
            "A casa de meus avós foi restaurada pela prefeitura."
        ],
        "C",
        "Em 'pulseira de ouro', a preposição 'de' introduz o material constituinte do objeto (relação semântica de matéria)."
    ),
    # q08 - D
    (
        "Qual é a distinção semântica primordial entre as locuções 'ao invés de' e 'em vez de' segundo a norma culta?",
        [
            "São rigorosamente sinônimas e intercambiáveis em qualquer situação comunicativa.",
            "'Ao invés de' expressa causa lógica e 'em vez de' exprime finalidade pretendida.",
            "'Ao invés de' é exclusiva da linguagem oral e 'em vez de' pertence à norma escrita.",
            "'Ao invés de' aplica-se a ideias diametralmente opostas; 'em vez de' denota mera substituição.",
            "'Ao invés de' exige verbo no subjuntivo e 'em vez de' exige verbo no particípio."
        ],
        "D",
        "'Ao invés de' significa 'ao contrário de' (oposição estrita: subir ao invés de descer); 'em vez de' significa 'em lugar de' (mera troca ou escolha: bebeu água em vez de suco)."
    ),
    # q09 - E
    (
        "Em 'Como o alarme não tocou, os funcionários chegaram atrasados ao expediente', a conjunção 'Como' expressa qual circunstância?",
        [
            "Comparação entre o horário do alarme e o dos funcionários.",
            "Conformidade com as normas disciplinares da instituição.",
            "Modo pelo qual os trabalhadores se deslocaram pela cidade.",
            "Tempo decorrido entre o silêncio do sino e a chegada.",
            "Causa determinante do atraso verificado no trabalho."
        ],
        "E",
        "Posicionada no início do período, a conjunção subordinativa 'Como' introduz uma oração adverbial causal (= Já que o alarme não tocou)."
    ),
    # q10 - A
    (
        "Dentre as palavras destacadas a seguir, identifique aquela responsável por introduzir uma oração com valor substantivo:",
        [
            "Que (em 'Quero que você venha ao congresso').",
            "Porém (em 'Tentei avisar, porém não me ouviram').",
            "Portanto (em 'Estudei bastante, portanto serei aprovado').",
            "Ou (em 'Venha agora mesmo ou perderá a oportunidade').",
            "Conquanto (em 'Conquanto chovesse torrencialmente, fomos')."
        ],
        "A",
        "O conectivo 'que' introduz a oração subordinada substantiva objetiva direta, classificando-se como conjunção subordinativa integrante."
    ),
    # q11 - C
    (
        "Na frase 'Infelizmente, as metas orçamentárias não foram alcançadas no primeiro semestre', como se classifica o advérbio 'Infelizmente'?",
        [
            "Advérbio de modo restrito ao verbo alcançar.",
            "Advérbio de tempo que delimita a data da assembleia.",
            "Advérbio modalizador que expressa a atitude avaliativa do enunciador sobre toda a proposição.",
            "Advérbio de intensidade que amplia a negação da frase.",
            "Advérbio interrogativo de causa em oração indireta."
        ],
        "C",
        "Advérbios modalizadores de enunciação (como infelizmente, certamente, obviamente) avaliam o conjunto do enunciado, projetando a voz e o juízo do locutor."
    ),
    # q12 - D
    (
        "Qual conectivo completa com precisão a oração concessiva: '______ fizesse muito calor, os atletas completaram a maratona'?",
        [
            "Contanto que.",
            "Desde que.",
            "À medida que.",
            "Conquanto.",
            "Visto que."
        ],
        "D",
        "'Conquanto' é conjunção subordinativa concessiva equivalente a 'embora', exigindo verbo no modo subjuntivo ('Conquanto fizesse...')."
    ),
    # q13 - E
    (
        "Em relação ao uso de 'tampouco' e 'tão pouco', qual alternativa apresenta a forma correta para o sentido de 'também não'?",
        [
            "O jovem não participou da reunião tão pouco justificou a ausência.",
            "Eles comeram tampouco durante a viagem que sentiram fraqueza.",
            "Ela dispunha de tampouco tempo para os estudos preparatórios.",
            "O relatório continha tão pouco dados que foi sumariamente rejeitado.",
            "O jovem não compareceu ao encontro, tampouco apresentou justificativa."
        ],
        "E",
        "'Tampouco' é advérbio com valor de 'também não' ou 'nem'; 'tão pouco' é a junção do advérbio de intensidade 'tão' com o pronome/advérbio 'pouco'."
    ),
    # q14 - A
    (
        "Como se classifica a conjunção na oração: 'O candidato discursava com tanta eloquência que convenceu os indecisos'?",
        [
            "Conjunção subordinativa consecutiva.",
            "Conjunção coordenativa explicativa.",
            "Conjunção subordinativa proporcional.",
            "Conjunção coordenativa adversativa.",
            "Conjunção subordinativa final."
        ],
        "A",
        "A estrutura correlativa 'tanta... que' introduz uma oração subordinada adverbial consecutiva, expressando a consequência gerada pela intensidade anterior."
    ),
    # q15 - B
    (
        "No fragmento 'A equipe trabalhou dia e noite a fim de que o prazo fosse cumprido', qual é o papel da locução 'a fim de que'?",
        [
            "Introduzir uma relação de conformidade com o cronograma.",
            "Indicar a finalidade ou o objetivo visado pela ação verbal.",
            "Expressar a causa determinante do esforço dos trabalhadores.",
            "Demarcar uma oposição entre o dia e a noite na fábrica.",
            "Sinalizar a proporção do cansaço dos profissionais envolvidos."
        ],
        "B",
        "'A fim de que' é locução conjuntiva final, introduzindo oração subordinada adverbial final com verbo no subjuntivo para marcar o propósito almejado."
    ),
    # q16 - D
    (
        "Assinale o enunciado no qual a palavra 'segundo' atua como preposição acidental conformativa:",
        [
            "O atleta conquistou o segundo lugar na competição escolar.",
            "Aguarde apenas um segundo para receber o protocolo.",
            "Ele foi o segundo aluno a entregar a avaliação final.",
            "Segundo as diretrizes do ministério, as aulas começarão em março.",
            "Ela pretendia agir com cautela em seu segundo mandato político."
        ],
        "D",
        "Em 'Segundo as diretrizes', a palavra 'segundo' atua como preposição acidental equivalente a 'conforme' ou 'de acordo com'."
    ),
    # q17 - E
    (
        "Em qual das frases a seguir a palavra 'bastante' atua como advérbio e, portanto, permanece invariável?",
        [
            "O diretor reuniu bastantes provas contra o acusado.",
            "Compramos bastantes livros na feira cultural da escola.",
            "Havia bastantes motivos para comemorar aquela vitória.",
            "Os manifestantes apresentaram bastantes reivindicações ao governo.",
            "As enfermeiras estavam bastante exaustas após o plantão noturno."
        ],
        "E",
        "Em 'bastante exaustas', a palavra modifica o adjetivo 'exaustas', funcionando como advérbio de intensidade (invariável). Nas demais, determina substantivos (pronome indefinido flexionado)."
    ),
    # q18 - A
    (
        "Qual é o valor semântico da preposição 'com' na frase 'O carpinteiro entalhou a madeira com um formão antigo'?",
        [
            "Relação de instrumento.",
            "Relação de companhia humana.",
            "Relação de causa fisiológica.",
            "Relação de modo de locomoção.",
            "Relação de oposição bélica."
        ],
        "A",
        "Em 'entalhou com um formão', a preposição 'com' introduz o instrumento ou ferramenta utilizada para executar a ação."
    ),
    # q19 - B
    (
        "Na oração 'Ele não compareceu ao seminário, porque estava viajando a negócios', como se classifica a conjunção 'porque'?",
        [
            "Conjunção coordenativa alternativa.",
            "Conjunção subordinativa causal.",
            "Conjunção subordinativa consecutiva.",
            "Conjunção coordenativa aditiva.",
            "Conjunção subordinativa concessiva."
        ],
        "B",
        "'Porque' introduz a oração que expressa o motivo ou razão factual pela qual o evento principal não ocorreu, configurando conjunção subordinativa causal."
    ),
    # q20 - C
    (
        "No plano textual, qual função é desempenhada pelas preposições ao articularem palavras no sintagma?",
        [
            "Substantivar adjetivos por processo de conversão léxica.",
            "Eliminar todas as desinências número-pessoais dos predicados.",
            "Estabelecer vínculo de subordinação hierárquica entre um termo regente e um termo regido.",
            "Indicar a pessoa do discurso que enuncia a mensagem na fala.",
            "Transformar orações subordinadas em frases nominais puras."
        ],
        "C",
        "A preposição é o conectivo subordinativo intervocabular por excelência: liga dois elementos da frase, subordinando o segundo (regido) ao primeiro (regente)."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Considere as locuções: 'à medida que' e 'na medida em que'. Por qual fundamento a forma híbrida 'à medida em que' é repudiada pela norma culta?",
        [
            "Porque os gramáticos proíbem qualquer locução que contenha a palavra medida.",
            "Porque o acento indicativo de crase é vedado antes de substantivos abstratos.",
            "Porque a expressão decorre de uma tradução mecânica do vocabulário da física moderna.",
            "Porque a conjunção em que só pode ser empregada em orações adjetivas explicativas.",
            "Porque resulta do cruzamento indevido entre duas locuções autônomas com significados distintos: uma proporcional e outra causal."
        ],
        "E",
        "A norma culta admite 'à medida que' (proporção) e 'na medida em que' (causa/visto que). A forma *à medida em que é um cruzamento vicioso inexistente no padrão formal."
    ),
    # q22 - A
    (
        "Analise a oração: 'O projeto avançou muito pouco; o coordenador, pois, reuniu a equipe para replanejar as ações'. Qual é a classificação da conjunção 'pois' posposta ao verbo?",
        [
            "Conjunção coordenativa conclusiva.",
            "Conjunção subordinativa causal.",
            "Conjunção coordenativa explicativa.",
            "Conjunção subordinativa condicional.",
            "Conjunção coordenativa adversativa."
        ],
        "A",
        "Quando empregada entre vírgulas e posposta ao verbo da oração ('o coordenador, pois, reuniu'), a conjunção 'pois' é categoricamente conclusiva (= portanto)."
    ),
    # q23 - B
    (
        "Em qual das opções a conjunção 'e' foi utilizada com valor semântico predominantemente adversativo?",
        [
            "Os jovens estudaram com dedicação e foram aprovados com louvor.",
            "O pesquisador esforçou-se exaustivamente, e não obteve os dados necessários.",
            "Eles compraram os ingressos e entraram no teatro pontualmente.",
            "A mãe organizou os brinquedos e os filhos guardaram os materiais.",
            "O céu cobriu-se de nuvens densas e começou a chover torrencialmente."
        ],
        "B",
        "Em 'esforçou-se (...) e não obteve', a conjunção 'e' articula ideias contrárias e inesperadas, assumindo valor adversativo equivalente a 'mas' ou 'porém'."
    ),
    # q24 - C
    (
        "Considere a frase: 'Ele agiu com desdém perante as autoridades constituídas'. Qual nuance semântica a locução adverbial 'com desdém' imprime à ação verbal?",
        [
            "Indica o instrumento utilizado para enfrentar o tribunal civil.",
            "Denota a causa involuntária que provocou o desentendimento.",
            "Exprime o modo específico e a atitude psicológica com que o indivíduo se comportou.",
            "Representa a finalidade política planejada pela defesa do réu.",
            "Sinaliza o tempo preciso em que a sessão judicial foi encerrada."
        ],
        "C",
        "'Com desdém' atua como locução adverbial de modo, caracterizando a postura, a atitude e a maneira depreciativa pela qual a conduta foi exteriorizada."
    ),
    # q25 - D
    (
        "No fragmento 'A proposta foi rejeitada, não obstante a defesa eloquente apresentada pelo relator', qual função a locução 'não obstante' exerce?",
        [
            "Introduzir uma relação de consequência direta da defesa prévia.",
            "Indicar a finalidade da sustentação oral dos advogados presentes.",
            "Expressar uma condição indispensável para a validação da ata.",
            "Operar como conectivo concessivo, contrapondo um argumento que não impediu o desfecho negativo.",
            "Sinalizar a proporção do desgaste entre os parlamentares da comissão."
        ],
        "D",
        "'Não obstante' atua como conectivo de valor concessivo (equivalente a 'apesar de'), introduzindo uma ressalva que, embora relevante, não anulou a conclusão da oração principal."
    ),
    # q26 - A
    (
        "Considere os enunciados: I. 'Ele viajou a negócios'; II. 'Ela escreveu o texto à mão'. Qual é o papel das preposições nas locuções adverbiais destacadas?",
        [
            "Na primeira indica a finalidade da viagem e na segunda introduz o instrumento ou modo de escrita.",
            "Ambas indicam circunstância de tempo cronológico do passado histórico.",
            "A primeira expressa a causa do deslocamento e a segunda a companhia na redação.",
            "Ambas representam preposições gramaticais obrigatórias desprovidas de valor semântico.",
            "A primeira atua como objeto indireto e a segunda como predicativo do sujeito paciente."
        ],
        "A",
        "Em 'a negócios', a preposição expressa a finalidade/motivação da viagem; em 'à mão', a preposição com crase expressa o instrumento/modo de produção do texto."
    ),
    # q27 - B
    (
        "Sob uma análise funcional do contexto, identifique a oração na qual o termo 'se' assume valor semântico de causa (equivalente a 'já que'):",
        [
            "Se você vier amanhã, entregarei o pacote pessoalmente ao destinatário.",
            "Se você já sabe toda a matéria, por que não realizou a inscrição no exame?",
            "Não sei se eles comparecerão à cerimônia de formatura no auditório.",
            "Os manifestantes perguntaram se haveria reajuste salarial no próximo mês.",
            "Ele agia como se fosse o único proprietário de todo o patrimônio rural."
        ],
        "B",
        "Na frase B, a conjunção 'se' equivale a 'já que' ou 'visto que' (fato incontestável: 'Já que você sabe a matéria, por que não fez...?'), caracterizando a conjunção causal enfática."
    ),
    # q28 - C
    (
        "No texto de divulgação científica lê-se: 'A vacina é segura e altamente eficaz'. Como a teoria da argumentação de Oswald Ducrot analisa a conjunção 'e' articulando esses dois adjetivos?",
        [
            "Atua como operador que orienta o leitor para conclusões desfavoráveis à vacinação.",
            "Funciona como disjunção lógica exclusiva que obriga o leitor a escolher entre segurança e eficácia.",
            "Atua como operador argumentativo que soma argumentos em favor de uma mesma conclusão favorável.",
            "Introduz uma quebra de expectativa típica dos operadores contra-argumentativos.",
            "Elimina a densidade semântica da frase por constituir um pleonasmo vicioso."
        ],
        "C",
        "Na semântica argumentativa de Ducrot, a conjunção aditiva 'e' funciona como operador que encadeia argumentos na mesma escala de força em direção a uma mesma conclusão."
    ),
    # q29 - D
    (
        "Considere a frase: 'O réu mentiu durante o depoimento; foi, contudo, desmascarado pelas filmagens'. Qual elemento justifica o emprego de 'contudo' entre vírgulas após o verbo?",
        [
            "A obrigatoriedade de todas as conjunções coordenativas iniciarem o predicado nominal.",
            "O erro do redator, pois as conjunções adversativas nunca admitem deslocamento na frase.",
            "A necessidade de rimar com o particípio passado desmascarado na oração passiva.",
            "A mobilidade sintática das conjunções adversativas (exceto 'mas'), que aceitam posição deslocada na oração.",
            "A exigência de preposição acidental antes de formas verbais no modo indicativo."
        ],
        "D",
        "Com exceção de 'mas' (que deve vir sempre no início da oração coordenada), as demais conjunções adversativas (porém, contudo, todavia, no entanto) admitem mobilidade sintática e deslocamento."
    ),
    # q30 - E
    (
        "Em 'Desde que os protocolos sanitários sejam rigorosamente cumpridos, autorizaremos o evento', qual é o valor da locução 'Desde que'?",
        [
            "Temporal de passado contínuo.",
            "Proporcional de crescimento mútuo.",
            "Conformativo com as regras municipais.",
            "Finalidade planejada pelas secretarias.",
            "Condicional, equivalente a 'caso' ou 'contanto que'."
        ],
        "E",
        "Acompanhada de verbo no modo subjuntivo ('sejam cumpridos'), a locução conjuntiva 'Desde que' expressa condição necessária e indispensável (= contanto que)."
    ),
    # q31 - B
    (
        "Qual é o papel exercido pela conjunção 'que' na frase 'Venha depressa, que a chuva já vai começar'?",
        [
            "Introduzir oração subordinada adjetiva restritiva.",
            "Atuar como conjunção coordenativa explicativa justificando o pedido anterior.",
            "Funcionar como pronome relativo que retoma o advérbio depressa.",
            "Operar como conjunção consecutiva de intensidade climática.",
            "Introduzir oração subordinada substantiva subjetiva impessoal."
        ],
        "B",
        "Após uma oração no imperativo ('Venha depressa'), o conectivo 'que' atua como conjunção coordenativa explicativa, apresentando a razão ou justificativa da ordem (= pois, porque)."
    ),
    # q32 - C
    (
        "No fragmento 'A política fiscal foi debatida sob a ótica da sustentabilidade social', qual circunstância a preposição 'sob' introduz?",
        [
            "Localização física em nível inferior ao solo.",
            "Tempo decorrido durante a assembleia orçamentária.",
            "Perspectiva conceitual, ponto de vista ou regime orientador do debate.",
            "Instrumento financeiro utilizado para amortizar as dívidas públicas.",
            "Causa mecânica que gerou a discórdia entre os parlamentares."
        ],
        "C",
        "A preposição 'sob' é empregada metaforicamente para indicar o ponto de vista, a perspectiva analítica ou a tutela conceitual sob a qual um assunto é examinado."
    ),
    # q33 - D
    (
        "Considere a oração: 'Os preços dos combustíveis subiram vertiginosamente'. Se substituirmos o advérbio 'vertiginosamente' por uma locução adverbial correspondente, qual opção preserva o padrão culto?",
        [
            "Com grande vertiginosidade de modo.",
            "Em vertigem total e acelerada.",
            "A passos de vertigem climática.",
            "De forma vertiginosa (ou em ritmo acelerado).",
            "Para uma vertigem orçamentária expressiva."
        ],
        "D",
        "A locução adverbial de modo correspondente ao advérbio em '-mente' estrutura-se com 'de forma/maneira vertiginosa' ou 'em ritmo vertiginoso'."
    ),
    # q34 - E
    (
        "Em qual das opções a oração subordinada introduzida por 'porquanto' expressa uma relação de causalidade?",
        [
            "Porquanto estudasse muito, não conseguiu passar no teste prático.",
            "O projeto foi executado porquanto todos desejavam o melhor para a cidade.",
            "Nós faremos o acordo porquanto eles cumpram as metas estipuladas.",
            "A situação piorou porquanto as chuvas cessaram no interior do estado.",
            "O relatório foi aprovado pela diretoria, porquanto apresentava dados irrefutáveis."
        ],
        "E",
        "'Porquanto' é conjunção causal ou explicativa (= visto que, porque, já que), introduzindo a fundamentação factual pela qual a diretoria aprovou o relatório."
    ),
    # q35 - A
    (
        "Considere as frases: I. 'O atleta agiu segundo as orientações do treinador'; II. 'Conforme o regulamento previa, o jogo foi suspenso'. O que une semanticamente os conectivos destacados?",
        [
            "Ambos introduzem uma relação de conformidade e harmonia com um padrão normativo.",
            "Ambos expressam a causa determinante dos desentendimentos no campo de futebol.",
            "Ambos operam como conectivos de concessão diante de um obstáculo imprevisto.",
            "Ambos indicam o tempo exato em que a partida desportiva foi interrompida.",
            "Ambos expressam proporção matemática de rendimento atlético individual."
        ],
        "A",
        "'Segundo' e 'Conforme' são conectivos de conformidade, indicando adequação, consonância ou respeito a regras, preceitos ou orientações estabelecidas."
    ),
    # q36 - C
    (
        "No período 'Mal o sino tocou, os estudantes deixaram as salas de aula', qual circunstância a palavra 'Mal' expressa?",
        [
            "Modo inadequado como o sinal sonoro foi acionado.",
            "Negação enfática da saída dos alunos pelo corredor.",
            "Tempo com ideia de imediaticidade (logo que / assim que).",
            "Causa mecânica que provocou a paralisação das atividades.",
            "Condição prévia para que as avaliações fossem iniciadas."
        ],
        "C",
        "A conjunção subordinativa temporal 'Mal' expressa imediatidade temporal, correspondendo a 'assim que' ou 'logo que' o sino tocou."
    ),
    # q37 - D
    (
        "Assinale a alternativa em que a palavra 'onde' está gramaticalmente incorreta e deveria ser substituída por uma preposição acompanhada de pronome relativo:",
        [
            "A pequena vila colonial onde passei as férias é tranquila e acolhedora.",
            "O laboratório central onde foram realizados os ensaios possui certificação.",
            "A biblioteca comunitária onde os livros estão arquivados foi inaugurada.",
            "A reunião ministerial onde se discutiram as metas fiscais durou quatro horas.",
            "O estádio municipal onde os atletas treinaram atende às normas olímpicas."
        ],
        "D",
        "'Reunião' é um evento discursivo/temporal e não um espaço físico geográfico concreto; logo, o padrão culto exige 'em que' ou 'na qual' em vez de 'onde'."
    ),
    # q38 - E
    (
        "No fragmento 'A empresa investiu pesadamente em inovação, mas os lucros continuaram modestos', como o operador argumentativo 'mas' orienta o discurso?",
        [
            "Direciona a conclusão no sentido da eficácia incontestável da inovação tecnológica.",
            "Equipara a força dos dois argumentos de forma neutra sem privilegiar nenhum deles.",
            "Indica que a empresa encerrou as suas atividades industriais no mês seguinte.",
            "Transforma a primeira oração em uma hipótese dependente do modo subjuntivo.",
            "Faz prevalecer a segunda oração como o argumento decisivo na orientação discursiva do texto."
        ],
        "E",
        "O operador argumentativo contra-argumentativo 'mas' confere prevalência discursiva à oração que introduz, direcionando a conclusão final para a modéstia dos resultados."
    ),
    # q39 - A
    (
        "Considere a sentença: 'Ele não só redigiu o parecer técnico como também defendeu a tese perante o tribunal'. Qual relação lógica os conectivos estabelecem?",
        [
            "Adição enfática com gradação de argumentos que reforçam a dedicação do profissional.",
            "Alternância excludente que obriga a escolha entre uma das duas tarefas jurídicas.",
            "Concessão que diminui o valor da sustentação oral perante os magistrados.",
            "Causa e efeito temporal entre o trabalho de gabinete e a sessão judicial.",
            "Finalidade exclusiva pretendida pelos advogados constituídos no processo."
        ],
        "A",
        "A correlação 'não só... como também' opera uma adição cumulativa com ênfase argumentativa crescente, somando duas ações de peso favorável ao sujeito."
    ),
    # q40 - B
    (
        "Aponte a sentença em que o vocábulo 'que' introduz uma comparação entre dois termos de qualidades distintas:",
        [
            "Desejo que você obtenha sucesso na caminhada acadêmica.",
            "Aquele pesquisador é mais perspicaz que seus concorrentes diretos.",
            "Venha cá, que preciso conversar seriamente com a diretoria.",
            "O jovem estudou tanto que desmaiou de cansaço na biblioteca.",
            "É indispensável que os comprovantes sejam apresentados na secretaria."
        ],
        "B",
        "Articulado ao operador 'mais' ('mais perspicaz que...'), o conectivo 'que' introduz uma oração subordinada adverbial comparativa."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Em um manifesto sobre transição energética, lê-se: 'O investimento em usinas eólicas é fundamental, não apenas porque preserva o meio ambiente, mas também porque fomenta empregos verdes'. Analise a articulação dos operadores argumentativos e o efeito produzido na tese:",
        [
            "Apresenta uma contradição lógica insolúvel entre ecologia e desenvolvimento industrial.",
            "Subordina a preservação ecológica à geração de vagas de trabalho no mercado financeiro.",
            "Expressa uma hipótese contrafactual que desqualifica a energia renovável como alternativa.",
            "Constrói uma argumentação cumulativa ascensionada: articula duas causas convergentes que blindam a tese em favor dos investimentos verdes.",
            "Demonstra que as energias renováveis são economicamente inviáveis a curto prazo."
        ],
        "D",
        "- **Etapa 1:** A estrutura correlativa 'não apenas... mas também' soma dois argumentos de justificativa causal ('porque preserva...' + 'porque fomenta...').\n- **Etapa 2:** Essa coesão argumentativa opera um adensamento da tese: o autor combina a dimensão ambiental com a dimensão socioeconômica, tornando a argumentação robusta e persuasiva para múltiplos interlocutores."
    ),
    # q42 - E
    (
        "Considere o texto: 'O tribunal julgou o processo consoante as normas constitucionais vigentes, à medida que novos documentos eram juntados aos autos'. Qual análise gramatical e semântica discrimina adequadamente as duas locuções destacadas?",
        [
            "Ambas são locuções adverbiais de tempo cronológico com função de adjunto adverbial de modo.",
            "'Consoante' é conjunção proporcional e 'à medida que' é preposição essencial de lugar delimitado.",
            "Houve erro na segunda locução, que deveria ter sido redigida obrigatoriamente como na medida em que.",
            "Ambas são conjunções subordinativas integrantes que introduzem orações completivas nominais.",
            "'Consoante' atua como preposição acidental conformativa (em conformidade com); 'à medida que' atua como locução conjuntiva proporcional (proporção temporal concomitante)."
        ],
        "E",
        "- **Etapa 1:** 'Consoante' introduz o padrão regulatório seguido pelo tribunal, atuando como preposição acidental de valor conformativo (= de acordo com as normas).\n- **Etapa 2:** 'À medida que' articula a oração subordinada adverbial proporcional, indicando que o julgamento progredia em proporção direta com a inclusão de novas provas documentais aos autos."
    ),
    # q43 - A
    (
        "Na crônica de Machado de Assis, o narrador observa: 'O homem ia subindo a ladeira a passos lentos, como quem carrega nos ombros o peso do mundo inteiro'. Analise a morfossintaxe e o valor expressivo do conectivo 'como' nesse contexto:",
        [
            "Atua como conjunção subordinativa comparativa que projeta uma imagem metafórica poética, aproximando o esforço físico da gravidade existencial do personagem.",
            "Funciona como conjunção subordinativa causal que explica a lentidão pelo peso real de uma mochila.",
            "Classifica-se como pronome relativo que retoma o substantivo ladeira na oração principal.",
            "Desempenha o papel de preposição essencial com regência preposicionada no pretérito perfeito.",
            "Opera como partícula de realce expletiva que não altera a semântica nem a sintaxe do enunciado."
        ],
        "A",
        "- **Etapa 1:** Sintaticamente, 'como' introduz uma oração subordinada adverbial comparativa ('como quem carrega...').\n- **Etapa 2:** No plano estilístico, o conectivo sustenta uma metáfora poderosa: a lentidão da caminhada transcende o mero cansaço corporal e traduz visualmente a angústia e o fardo moral do ser humano na narrativa machadiana."
    ),
    # q44 - B
    (
        "Considere a frase em um relatório financeiro: 'A inflação recuou no trimestre; os juros básicos, contudo, permaneceram inalterados pelo comitê monetário'. Como a semântica discursiva explica a relação estabelecida por 'contudo' e a escolha de sua pontuação?",
        [
            "A conjunção é aditiva e as vírgulas foram utilizadas por mero capricho de paginação editorial.",
            "A conjunção é adversativa e estabelece uma oposição à expectativa lógica de que juros caiam quando a inflação cede; as vírgulas demarcam o seu deslocamento no interior da oração.",
            "O conectivo atua como operador conclusivo que deduz a necessidade de reajustar a taxa Selic.",
            "A presença de 'contudo' anula a veracidade factual do recuo inflacionário do trimestre.",
            "A frase contém erro de regência, devendo o conectivo vir compulsoriamente no início da oração."
        ],
        "B",
        "- **Etapa 1:** 'Contudo' é conjunção coordenativa adversativa: ela confronta o fato da oração anterior com um desfecho que quebra a expectativa natural do mercado (se a inflação cai, esperava-se queda de juros).\n- **Etapa 2:** Ao ser deslocada para depois do sujeito ('os juros básicos, contudo, permaneceram'), a norma culta prescreve o isolamento obrigatório por vírgulas, conferindo ênfase e elegância ao estilo dissertativo."
    ),
    # q45 - C
    (
        "Em um parecer técnico de engenharia civil, lê-se: 'A estrutura do viaduto ruiu não por falha dos materiais, mas porque as fundações foram assentadas em solo instável'. Analise a articulação dos conectivos 'não por...' e 'mas porque...':",
        [
            "Trata-se de uma contradição insolúvel que invalida o relatório perante a comissão pericial.",
            "O autor utilizou uma conjunção subordinativa proporcional associada a uma preposição acidental.",
            "A estrutura opera uma retificação argumentativa: descarta uma causa hipotética ('não por falha...') e introduz com ênfase a causa real e determinante do colapso ('mas porque...').",
            "Ambas as orações atuam como orações subordinadas adjetivas explicativas desprovidas de verbo.",
            "O conectivo 'mas' deveria ter sido substituído por portanto para indicar a conclusão da obra."
        ],
        "C",
        "- **Etapa 1:** A correlação 'não [por causa X], mas [por causa Y]' articula uma manobra retórico-argumentativa de refutação e substituição causal.\n- **Etapa 2:** O primeiro segmento rejeita expressamente a hipótese de má qualidade dos materiais (descartando uma explicação fácil), enquanto o segundo fixa a verdadeira causa pericial (falha geológica de assentamento), conferindo precisão técnica irrefutável ao parecer."
    ),
    # q46 - E
    (
        "Observe a construção em um artigo de opinião: 'O país precisa investir em educação básica, na medida em que o capital humano é o alicerce do desenvolvimento'. Qual justificativa valida o emprego de 'na medida em que' nesse período?",
        [
            "A locução é proporcional e indica que a educação cresce no mesmo ritmo do PIB industrial.",
            "A expressão é de tempo e demarca o momento cronológico em que as verbas foram liberadas.",
            "Trata-se de uma conjunção comparativa que confronta os sistemas de ensino de dois países.",
            "A frase cometeu um desvio da norma culta, devendo ter sido grafada como à medida em que.",
            "A locução conjuntiva 'na medida em que' é legitimamente causal e fundamenta a razão pela qual o investimento em educação é uma exigência essencial."
        ],
        "E",
        "- **Etapa 1:** A locução conjuntiva 'na medida em que' expressa causa, justificativa ou fundamentação, equivalendo a 'já que', 'visto que' ou 'dado que'.\n- **Etapa 2:** No contexto do artigo, ela introduz a premissa maior que sustenta a tese do autor (a educação precisa de investimentos PORQUE o capital humano alicerça o desenvolvimento da nação)."
    ),
    # q47 - A
    (
        "Considere a estrofe de Cecília Meireles no 'Romanceiro da Inconfidência': 'Liberdade — essa palavra / que o sonho humano alimenta: / que não há ninguém que explique, / e ninguém que não entenda!'. Analise o papel da conjunção 'e' no último verso:",
        [
            "Conecta duas orações com valor semântico de oposição paradoxal (adversidade), ressaltando a contradição sublime entre a inexplicabilidade racional e a compreensão intuitiva da liberdade.",
            "Atua como conectivo aditivo simples que apenas enumera propriedades químicas da palavra liberdade.",
            "Funciona como pronome relativo catafórico que anuncia o nome de Tiradentes no poema.",
            "Classifica-se como conjunção subordinativa causal que explica a origem dos sonhos poéticos.",
            "Opera como partícula de realce sem qualquer função na estruturação rítmica da estrofe."
        ],
        "A",
        "- **Etapa 1:** No verso 'que não há ninguém que explique, / E ninguém que não entenda', a conjunção 'e' une duas proposições antitéticas ('ninguém explica' versus 'todos entendem').\n- **Etapa 2:** O valor contextual é nitidamente adversativo (= contudo, ninguém há que não a entenda), construindo o sublime paradoxo da poesia meireleana: a liberdade não cabe em definições conceituais frias, mas é compreendida organicamente pela sensibilidade de todos os homens."
    ),
    # q48 - B
    (
        "Em um contrato comercial, estipula-se: 'A rescisão operará de pleno direito, contanto que a parte inocente notifique a infratora com trinta dias de antecedência'. Qual é a exigência modal imposta pela locução 'contanto que'?",
        [
            "Exige compulsoriamente o verbo no pretérito mais-que-perfeito do modo indicativo.",
            "Exige o verbo flexionado no modo subjuntivo ('notifique'), por tratar-se de uma condição indispensável no plano da hipótese.",
            "Permite o emprego facultativo do imperativo afirmativo direto sem preposição.",
            "Exige que o verbo permaneça no infinitivo impessoal terminado em consoante líquida.",
            "Impõe a conjugação na voz passiva sintética com pronome apassivador obrigatório."
        ],
        "B",
        "- **Etapa 1:** A locução conjuntiva 'contanto que' possui valor estritamente condicional (expressa o requisito indispensável para a rescisão).\n- **Etapa 2:** Locuções condicionais desse padrão exigem obrigatoriamente que a oração subordinada tenha o verbo no modo subjuntivo ('notifique'), expressando a contingência da condição estabelecida."
    ),
    # q49 - C
    (
        "Na análise de uma redação dissertativo-argumentativa do ENEM, o avaliador deparou-se com o período: 'Em vez de promover a integração social, a medida aprofundou a segregação urbana'. Por qual fundamento linguístico a locução 'Em vez de' foi empregada com louvor?",
        [
            "Porque deveria ter sido substituída por ao invés de para agradar à banca examinadora.",
            "Porque é uma locução proporcional que quantifica o número de pessoas excluídas da cidade.",
            "Porque expressa a substituição de um efeito esperado (integração) por outro ocorrido (segregação), além de 'em vez de' ser a forma ampla e universal aceita em qualquer relação de troca.",
            "Porque a preposição de atua como objeto direto da oração principal substantivada.",
            "Porque o conectivo eliminou a necessidade de apresentar proposta de intervenção social."
        ],
        "C",
        "- **Etapa 1:** 'Em vez de' significa 'em lugar de' e pode ser empregada tanto para substituições gerais quanto para termos em oposição.\n- **Etapa 2:** Ao apontar que ocorreu 'segregação' no lugar da esperada 'integração', o candidato utilizou o conectivo canônico da norma culta, assegurando coesão impecável e precisão lexical valorizada na Competência IV do ENEM."
    ),
    # q50 - D
    (
        "Considere a sentença: 'O pesquisador trabalhou incansavelmente a noite inteira, de modo que concluiu o relatório antes do prazo'. Qual é a função sintática e semântica da oração iniciada por 'de modo que'?",
        [
            "Oração subordinada adverbial final indicando a meta estabelecida pela chefia.",
            "Oração coordenada sindética adversativa que contrapõe o cansaço à entrega do texto.",
            "Oração subordinada adverbial proporcional que mede o esforço em relação às horas.",
            "Oração subordinada adverbial consecutiva que expressa a consequência efetiva decorrente do trabalho árduo prévio.",
            "Oração subordinada adjetiva restritiva que qualifica a pessoa do pesquisador."
        ],
        "D",
        "- **Etapa 1:** A locução conjuntiva 'de modo que' (acompanhada de verbo no modo indicativo: 'concluiu') traduz o efeito consumado gerado pela intensidade da oração principal.\n- **Etapa 2:** A oração classifica-se categoricamente como subordinada adverbial consecutiva: a conclusão antecipada do documento foi o resultado/consequência direta do trabalho noturno ininterrupto."
    ),
    # q51 - A
    (
        "Em um discurso de defesa dos direitos humanos, afirma-se: 'A dignidade humana é inviolável; portanto, nenhuma lei pode legitimar a tortura ou o tratamento degradante'. Analise a função argumentativa do conectivo 'portanto':",
        [
            "Funciona como operador argumentativo conclusivo que extrai uma consequência ética irrefutável a partir da premissa ética e moral primordial estabelecida na primeira proposição.",
            "Atua como conjunção subordinativa condicional que subordina a dignidade humana à aprovação de novas leis.",
            "Opera como mecanismo de refutação que nega a existência de tratados internacionais sobre tortura.",
            "Classifica-se como advérbio de dúvida que enfraquece a força impositiva da norma jurídica.",
            "Constitui uma conjunção integrante que introduz uma oração subordinada substantiva apositiva."
        ],
        "A",
        "- **Etapa 1:** 'Portanto' é conjunção coordenativa conclusiva por excelência.\n- **Etapa 2:** No circuito da argumentação formal, ela opera a dedução da tese necessária (proibição absoluta da tortura) a partir de uma premissa maior indiscutível (a inviolabilidade da dignidade da pessoa humana), selando o raciocínio dedutivo com máxima solidez persuasiva."
    ),
    # q52 - B
    (
        "Considere as seguintes frases: I. 'Ele falou tudo a par do regulamento'; II. 'Mantenha-me a par dos acontecimentos'; III. 'As moedas estavam ao par na bolsa'. Sob o rigor da norma culta, como se avalia o uso das locuções?",
        [
            "Todas as três frases apresentam graves desvios ortográficos segundo a reforma ortográfica.",
            "As frases II e III estão corretas ('a par' = informado/ciente; 'ao par' = equivalência de valor financeiro/cambial); a frase I é inadequada, pois deveria empregar 'a par de' apenas para informação ou 'conforme'.",
            "Apenas a frase I está correta, pois a par pode significar obediência estrita a ordens.",
            "A locução ao par foi abolida dos documentos comerciais e financeiros modernos.",
            "Em todas as frases a única forma legítima prescrita pela Academia Brasileira de Letras é ao par."
        ],
        "B",
        "- **Etapa 1:** 'Estar a par' significa estar informado, consciente ou ciente de um fato ('mantenha-me a par dos acontecimentos', frase II correta).\n- **Etapa 2:** 'Estar ao par' é termo técnico financeiro que significa equivalência exata de valor ou paridade cambial (frase III correta). Em I, empregou-se indevidamente para significar 'conforme o regulamento'."
    ),
    # q53 - C
    (
        "No conto 'O Alienista', de Machado de Assis, lê-se: 'Simão Bacamarte não desanimou; pelo contrário, redobrou de zelo na investigação'. Como a análise do discurso qualifica o operador 'pelo contrário'?",
        [
            "Operador de causalidade pura que demonstra o esgotamento psíquico do protagonista.",
            "Conjunção subordinativa final que planeja a internação de todos os cidadãos de Itaguaí.",
            "Operador contra-argumentativo de retificação que nega a hipótese de desistência e reforça enfaticamente a atitude oposta de obstinação científica.",
            "Advérbio modalizador de dúvida que sugere que o médico pretendia abandonar os estudos.",
            "Preposição acidental com valor restritivo que delimita as fronteiras da Casa Verde."
        ],
        "C",
        "- **Etapa 1:** 'Pelo contrário' atua como locução conectiva contra-argumentativa retificadora.\n- **Etapa 2:** Ao negar a possibilidade de esmorecimento diante do fracasso inicial ('não desanimou'), o operador introduz o comportamento antagônico com força redobrada ('redobrou de zelo'), desenhando com maestria a obsessão metódica e irônica de Simão Bacamarte."
    ),
    # q54 - D
    (
        "Considere o período: 'Ainda que as pesquisas indiquem avanços promissores, a cautela deve guiar os ensaios clínicos'. Qual substituição da locução 'Ainda que' preserva rigorosamente o tempo subjuntivo e o sentido concessivo?",
        [
            "Desde que as pesquisas indiquem.",
            "À medida que as pesquisas indiquem.",
            "Visto que as pesquisas indiquem.",
            "Conquanto as pesquisas indiquem.",
            "Porquanto as pesquisas indiquem."
        ],
        "D",
        "- **Etapa 1:** A locução 'Ainda que' introduz uma oração subordinada adverbial concessiva com verbo no subjuntivo ('indiquem').\n- **Etapa 2:** A conjunção clássica 'Conquanto' é estritamente concessiva e rege com absoluta harmonia o modo subjuntivo ('Conquanto as pesquisas indiquem...'), mantendo a equivalência sintática e semântica exata."
    ),
    # q55 - E
    (
        "Em um artigo sobre metodologia de pesquisa, afirma-se: 'Os pesquisadores procederam à coleta de dados mediante a autorização expressa dos participantes'. Qual é a classificação e a função da palavra 'mediante'?",
        [
            "Conjunção subordinativa causal com verbo no particípio flexionado.",
            "Advérbio de modo que indica a rapidez com que a pesquisa foi concluída.",
            "Pronome relativo indefinido que substitui os participantes da amostragem.",
            "Substantivo comum biforme que atua como núcleo do sujeito passivo.",
            "Preposição acidental que introduz uma condição indispensável ou meio pelo qual a ação foi viabilizada."
        ],
        "E",
        "- **Etapa 1:** 'Mediante' pertence à classe das preposições acidentais (vocábulos de outras origens que passaram a atuar como preposições).\n- **Etapa 2:** No contexto, 'mediante a autorização' introduz a condição necessária, meio ou instrumento formal sob o qual o procedimento científico foi legitimamente executado."
    ),
    # q56 - B
    (
        "Considere a correlação de intensidade na frase: 'A tempestade foi de tal ordem violenta que arrancou árvores centenárias pela raiz'. Qual é a classificação da oração introduzida por 'que'?",
        [
            "Oração subordinada adverbial comparativa de igualdade analítica.",
            "Oração subordinada adverbial consecutiva que expressa a consequência da intensidade do fenômeno.",
            "Oração subordinada adjetiva restritiva que qualifica a força do vento.",
            "Oração coordenada sindética explicativa que justifica a queda das árvores.",
            "Oração subordinada substantiva completiva nominal da palavra ordem."
        ],
        "B",
        "- **Etapa 1:** A locução 'de tal ordem' atua como intensificador correlativo antecedente na oração principal.\n- **Etapa 2:** A conjunção 'que' articulada a esse intensificador introduz uma oração subordinada adverbial consecutiva, registrando o efeito catastrófico direto provocado pela violência do temporal."
    ),
    # q57 - C
    (
        "No fragmento 'Ele não tinha formação jurídica e, não obstante, sustentou a causa com brilhantismo perante o júri', como a pontuação e o conectivo 'não obstante' operam no período?",
        [
            "O conectivo é explicativo e as vírgulas foram empregadas por erro de pontuação.",
            "A expressão é uma locução prepositiva que rege o verbo sustentar no infinitivo impessoal.",
            "O conectivo 'não obstante' atua como conjunção adversativa/concessiva deslocada entre vírgulas, ressaltando o contraste entre a ausência de diploma e a excelência da defesa.",
            "A frase deveria ser reescrita sem a conjunção aditiva e para manter o paralelismo sintático.",
            "A pontuação transforma a oração em um aposto enumerativo que anula a ação do advogado."
        ],
        "C",
        "- **Etapa 1:** 'Não obstante' é empregado aqui como conectivo contra-argumentativo de valor concessivo/adversativo.\n- **Etapa 2:** Isolado por vírgulas após a conjunção 'e', o termo ganha destaque enfático no ritmo do período, realçando o contraste elogiável entre o fato de não ter formação técnica e o surpreendente brilho da sustentação oral."
    ),
    # q58 - D
    (
        "Considere a afirmação: 'A tecnologia amplia o acesso à informação; contudo, ela não assegura, por si só, a elevação do senso crítico'. Qual papel o operador 'por si só' cumpre em relação ao conectivo 'contudo'?",
        [
            "Anula categoricamente a oposição introduzida pela conjunção adversativa contudo.",
            "Transforma a afirmação em um dogma religioso indiscutível para os leitores.",
            "Atua como conjunção subordinativa integrante que introduz oração substantiva.",
            "Opera como locução adverbial restritiva que modula e refina o argumento, evidenciando que a tecnologia é condição necessária, mas não suficiente para o pensamento crítico.",
            "Substitui as desinências número-pessoais dos verbos no modo indicativo."
        ],
        "D",
        "- **Etapa 1:** 'Contudo' introduz a quebra de expectativa entre o volume de informações disponíveis e a qualidade do julgamento reflexivo da sociedade.\n- **Etapa 2:** A locução adverbial restritiva 'por si só' impede uma condenação cega ou ingênua da tecnologia: ela delimita com precisão cirúrgica que o instrumento técnico é insuficiente isoladamente, exigindo a mediação da educação e da reflexão crítica."
    ),
    # q59 - E
    (
        "Em qual das opções a conjunção 'como' expressa relação de conformidade entre o que se afirma e uma fonte prévia?",
        [
            "Como o dia amanheceu chuvoso, o piquenique na praça foi cancelado.",
            "Aquele jovem discursa com segurança, como se fosse um orador veterano.",
            "O pesquisador era tão dedicado aos estudos como o próprio mestre orientador.",
            "Como encontrar uma saída pacífica diante de um impasse institucional tão grave?",
            "Como enfatizou o economista no congresso, o controle da inflação exige rigor fiscal."
        ],
        "E",
        "- **Etapa 1:** A conjunção 'como' pode assumir múltiplos valores: causa (opção A), condição hipotética (opção B), comparação (opção C) ou advérbio interrogativo (opção D).\n- **Etapa 2:** Na opção E, 'Como enfatizou o economista' equivale a 'Conforme enfatizou' ou 'Segundo enfatizou', expressando legitimamente a circunstância de conformidade com uma autoridade ou documento prévio."
    ),
    # q60 - A
    (
        "Considere a estrutura da argumentação jurídica e dissertativa: 'Se o Estado não assegura a dignidade básica aos vulneráveis, tão pouco pode exigir-lhes condutas cívicas exemplares'. Sob o prisma da norma culta, qual correção deve ser implementada no conectivo?",
        [
            "Substituir 'tão pouco' por 'tampouco', pois o sentido pretendido é de 'também não', e não de quantificação diminuta de intensidade.",
            "Manter 'tão pouco', pois está antecedido de oração condicional iniciada por se.",
            "Substituir a expressão pela conjunção integrante que acompanhada de crase.",
            "Eliminar o pronome oblíquo lhes e acrescentar a preposição acidental durante.",
            "Flexionar o conectivo no plural concordando com os substantivos vulneráveis e condutas."
        ],
        "A",
        "- **Etapa 1:** O período busca afirmar que, na ausência de garantias básicas, o Estado 'também não' possui autoridade moral para exigir deveres cívicos plenos.\n- **Etapa 2:** O vocábulo da língua padrão que significa 'também não' é o advérbio aglutinado 'tampouco'. A grafia separada 'tão pouco' significa intensidade diminuta ('comeu tão pouco'), constituindo erro crasso de grafia que compromete a nota da Competência I em vestibulares e ENEM."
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
print(f"Distribuição de Gabarito Cap 09: {contagem}")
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
linhas.append('objeto_de_conhecimento: "Palavras Invariáveis e Conectivos: Advérbio, Preposição, Conjunção e Operadores Lógicos"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Palavras Invariáveis e Conectivos: Advérbio, Preposição, Conjunção e Operadores Lógicos")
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
linhas.append("- DUCROT, Oswald. *O Dizer e o Dito*. Campinas: Pontes Editores, 1987.")
linhas.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. *Ler e Escrever: Estratégias de Produção Textual*. 2. ed. São Paulo: Contexto, 2011.")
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
    print(f"\n🏆 SUCESSO: Capítulo 09 100% Validado e Salvo em {caminho_final}")
else:
    print(f"\n❌ ERRO: Falha na validação do Capítulo 09 (Exit Code {res.returncode})")
    sys.exit(1)

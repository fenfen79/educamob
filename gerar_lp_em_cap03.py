# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 03
Objeto: Gramática Tradicional vs Gramáticas Descritivas Contemporâneas: A Norma-Padrão como Vetor de Cidadania
Habilidades: EM13LP09, EM13LP10
Destino: content/medio/volume-unico/lingua-portuguesa/cap-03-gramatica-normativa-vs-descritiva/ebooks/em-lp-c03-obj1-gramatica-norma-padrao-usos-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-03-gramatica-normativa-vs-descritiva\ebooks\em-lp-c03-obj1-gramatica-norma-padrao-usos-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c03.md"
habilidade = "EM13LP09"
slug_objeto = "gramatica-normativa-vs-descritiva"
ebook_fonte = "em-lp-c03-obj1-gramatica-norma-padrao-usos.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "Como a ciência da linguagem conceitua a chamada 'gramática internalizada' do falante nativo?",
        [
            "O conjunto de regras biológicas e intuitivas que a criança adquire espontaneamente na infância.",
            "O livro didático oficial aprovado pelo Ministério da Educação para o ensino fundamental.",
            "A lista de exceções ortográficas que os estudantes devem memorizar antes das provas de vestibular.",
            "O compêndio de leis romanas antigas que orientava a redação de contratos no império latino.",
            "Um conjunto de regras de etiqueta social utilizado exclusivamente em banquetes diplomáticos."
        ],
        "A",
        "A gramática internalizada é a competência linguística intuitiva e inata desenvolvida naturalmente pela convivência comunitária na infância."
    ),
    # q02 - B
    (
        "Qual é o objetivo primordial da Gramática Normativa (ou Prescritiva) tradicional?",
        [
            "Investigar e documentar todos os modos populares de falar sem julgar nenhum deles.",
            "Fixar regras e modelos ideais de escrita culta, definindo o que é considerado padrão prestigiado.",
            "Proibir o uso da língua portuguesa em conversas telefônicas informais e redes sociais.",
            "Explicar a evolução biológica do cérebro humano na articulação dos fonemas consonantais.",
            "Compor poemas épicos rimados em homenagem aos heróis da independência nacional."
        ],
        "B",
        "A gramática normativa atua prescrevendo normas e convenções que balizam a escrita formal e a variedade padrão prestigiada."
    ),
    # q03 - C
    (
        "Qual é a finalidade central da Gramática Descritiva (ou Científica) desenvolvida pelos linguistas?",
        [
            "Castigar os alunos que utilizam gírias e expressões regionais durante as aulas.",
            "Impor a pronúncia de Portugal como modelo obrigatório para os telejornais brasileiros.",
            "Observar, descrever e explicar o funcionamento real da língua falada e escrita sem juízos de valor.",
            "Eliminar todas as palavras de origem indígena do vocabulário oficial da república.",
            "Criar novas palavras difíceis para impedir que o povo compreenda as leis do país."
        ],
        "C",
        "A gramática descritiva analisa cientificamente a língua como ela de fato é utilizada pelos falantes reais, sem juízos morais de certo ou errado."
    ),
    # q04 - D
    (
        "Onde e com qual propósito histórico nasceu a tradição gramatical normativa no mundo ocidental?",
        [
            "Na Idade Média feudal, com o objetivo de ensinar latim aos camponeses analfabetos.",
            "No Renascimento italiano, para traduzir manuais de pintura e escultura clássica.",
            "Na América pré-colombiana, para registrar os tratados de paz entre maias e astecas.",
            "Na Grécia Antiga e Alexandria helenística, para analisar e preservar os textos poéticos de Homero.",
            "No Brasil colônia, para organizar o comércio de pedras preciosas no ciclo do ouro."
        ],
        "D",
        "A gramática nasceu no período helenístico com filólogos como Dionísio Trácio, voltada a preservar a língua literária homérica contra a mutação histórica."
    ),
    # q05 - E
    (
        "Por que a linguística crítica defende que a norma-padrão atua como um vetor fundamental de cidadania?",
        [
            "Porque permite que os cidadãos façam compras em lojas de luxo sem precisarem pagar impostos.",
            "Porque impede que o governo cobre taxas de energia elétrica de pessoas que leem livros.",
            "Porque garante que o indivíduo fale exatamente igual a um monarca do século dezenove.",
            "Porque elimina a necessidade de existir advogados e juízes nos tribunais trabalhistas.",
            "Porque seu domínio viabiliza a participação política, o ingresso na universidade e a defesa de direitos."
        ],
        "E",
        "A norma-padrão é ferramenta essencial de emancipação social: seu domínio assegura o acesso a exames, concursos, carreiras e peticionamento cívico."
    ),
    # q06 - B
    (
        "Na fala cotidiana dos brasileiros de todas as classes, qual colocação pronominal é natural no início de frases?",
        [
            "A mesóclise obrigatória em verbos conjugados no presente do indicativo.",
            "A próclise com pronome oblíquo no início absoluto da oração ('Me dá o livro').",
            "A ênclise sistemática com hífen duplo em todas as palavras da sentença.",
            "O banimento completo de qualquer pronome pessoal das conversas diárias.",
            "O uso de pronomes retos no lugar de advérbios de modo e de intensidade."
        ],
        "B",
        "No português brasileiro coloquial e oral, a próclise inicial ('Me empresta', 'Me dá') é a estrutura natural e amplamente partilhada por todas as classes."
    ),
    # q07 - C
    (
        "Pela norma-padrão tradicional, qual é a regência exigida para o verbo 'assistir' no sentido de ver ou presenciar?",
        [
            "Transitivo direto sem preposição ('assistir o espetáculo').",
            "Transitivo indireto com a preposição em ('assistir no jogo').",
            "Transitivo indireto com a preposição a ('assistir ao espetáculo').",
            "Intransitivo puro sem nenhum complemento posterior.",
            "Transitivo direto e indireto com preposição de ('assistir o filme de ação')."
        ],
        "C",
        "A tradição normativa prescreve 'assistir a algo' (transitivo indireto com preposição a) quando o verbo significa contemplar ou presenciar."
    ),
    # q08 - D
    (
        "Qual formulação expressa a concordância padrão prescritiva para frases com a partícula apassivadora 'se' e sujeito plural?",
        [
            "Aluga-se apartamentos reformados no centro.",
            "Vende-se casas térreas perto da rodovia.",
            "Procura-se ajudantes de cozinha experientes.",
            "Alugam-se apartamentos reformados no centro.",
            "Conserta-se calçados de couro na sapataria."
        ],
        "D",
        "Na voz passiva sintética com partícula apassivadora 'se', o verbo concorda com o sujeito paciente plural: 'Alugam-se apartamentos'."
    ),
    # q09 - E
    (
        "Na fala brasileira, qual verbo é corriqueiramente empregado no lugar do verbo impessoal 'haver' com valor existencial?",
        [
            "O verbo partir na primeira pessoa do plural.",
            "O verbo fazer acompanhado de pronome reflexivo.",
            "O verbo dever flexionado no modo subjuntivo.",
            "O verbo chegar precedido de preposição de lugar.",
            "O verbo ter no singular com sentido de existir ('tinha muitas pessoas')."
        ],
        "E",
        "O verbo 'ter' assumiu na fala e na escrita coloquial brasileira a função existencial impessoal ('tem pessoas lá' em vez de 'há pessoas lá')."
    ),
    # q10 - A
    (
        "Como a linguística moderna compara a norma-padrão para explicar sua natureza convencional sem misticismos?",
        [
            "Compara-a ao metro-padrão de platina: uma convenção útil para unificar a comunicação formal.",
            "Compara-a a uma lei imutável da gravidade que opera sem a intervenção dos homens.",
            "Compara-a a uma fórmula química perigosa que só pode ser manipulada por cientistas.",
            "Compara-a a uma canção antiga que ninguém mais consegue cantar afinado nas festas.",
            "Compara-a a uma pintura a óleo que deve ficar trancada no cofre de um museu internacional."
        ],
        "A",
        "A norma-padrão é uma convenção técnica e social regulada (como as unidades de medida) criada para garantir estabilidade documental e comunicativa."
    ),
    # q11 - C
    (
        "Qual é a atitude recomendada pela Gramática Reflexiva diante de um texto com marcas de linguagem coloquial?",
        [
            "Rasgar o texto imediatamente e expulsar o autor da sala de aula.",
            "Substituir todos os substantivos por palavras em inglês para modernizar o texto.",
            "Refletir sobre a intenção do autor, o gênero discursivo e a adequação ao contexto de circulação.",
            "Exigir que o texto seja traduzido para o tupi antigo antes de qualquer análise de conteúdo.",
            "Afirmar que autores que usam marcas coloquiais não sabem pensar com coerência e lógica."
        ],
        "C",
        "A gramática reflexiva propõe a análise contextualizada: compreender as escolhas do autor e os efeitos de sentido em função da situação discursiva."
    ),
    # q12 - D
    (
        "Por que uma criança de quatro anos falante nativa de português nunca diz frases como 'Menino o maçã a comeu'?",
        [
            "Porque ela já foi aprovada em exames difíceis de concurso público municipal.",
            "Porque os pais a obrigam a ler gramáticas normativas de madrugada todos os dias.",
            "Porque a polícia municipal fiscaliza a ordem das palavras pronunciadas nas creches.",
            "Porque ela possui uma gramática internalizada intuitiva que reconhece a ordem das palavras da língua.",
            "Porque a língua portuguesa proíbe a ingestão de frutas por crianças em idade pré-escolar."
        ],
        "D",
        "A ausência de frases com sintaxe agramatical caótica prova a existência da gramática internalizada que todo ser humano desenvolve naturalmente."
    ),
    # q13 - E
    (
        "Qual é a principal crítica da linguística contemporânea aos métodos tradicionais de ensino que focavam apenas em nomenclaturas?",
        [
            "A crítica de que os nomes das classes de palavras eram curtos demais para serem decorados.",
            "A alegação de que a gramática grega deveria ser ensinada no lugar da gramática da língua portuguesa.",
            "A exigência de que os alunos deveriam fazer provas de gramática deitados no chão do pátio.",
            "A tese de que a memorização de nomenclaturas transforma todos os alunos em diplomatas ricos.",
            "A constatação de que memorizar rótulos áridos não desenvolve a capacidade de ler e produzir textos reais."
        ],
        "E",
        "A crítica foca na ineficácia pedagógica: decorar termos gramaticais descontextualizados não forma leitores críticos nem redatores competentes."
    ),
    # q14 - A
    (
        "No poema 'Pronominais', Oswald de Andrade expõe o conflito entre 'Dê-me um cigarro' e 'Me dá um cigarro'. O que esse poema simboliza?",
        [
            "O distanciamento entre a prescrição gramatical lusitana artificial e a fala viva da nação brasileira.",
            "Uma campanha médica antitabagista financiada pelo governo federal no início do século vinte.",
            "A prova de que a literatura modernista brasileira proibia o uso de figuras de linguagem em poemas.",
            "A defesa de que todos os professores deveriam ser demitidos das escolas públicas estaduais.",
            "A exigência de que as pessoas só fumassem após consultarem dicionários de língua francesa."
        ],
        "A",
        "Oswald de Andrade sintetiza o abismo entre o modelo gramatical arcaico imposto pela escola e a identidade autêntica do português brasileiro."
    ),
    # q15 - B
    (
        "Pela norma-padrão formal, como se deve redigir a frase oral 'Cheguei no colégio às sete horas'?",
        [
            "Cheguei para o colégio às sete horas em ponto.",
            "Cheguei ao colégio às sete horas.",
            "Cheguei de colégio às sete horas da manhã.",
            "Cheguei pelo colégio às sete horas com pressa.",
            "Cheguei com o colégio às sete horas marcado."
        ],
        "B",
        "Verbos de movimento como 'chegar' e 'ir' regem tradicionalmente a preposição 'a' para indicar destino ('Cheguei ao colégio')."
    ),
    # q16 - D
    (
        "Em qual situação a obediência rigorosa às regras da norma-padrão tradicional é indispensável para o sucesso do estudante?",
        [
            "Durante um almoço descontraído com colegas de infância no final de semana.",
            "Em uma troca rápida de mensagens instantâneas para combinar um jogo de futebol.",
            "Ao cantarolar uma marchinha de carnaval com a família na praia durante o feriado.",
            "Na elaboração da redação dissertativa de vestibulares de ponta e em concursos públicos.",
            "Ao contar uma anedota engraçada para amigos no horário de intervalo da escola."
        ],
        "D",
        "Vestibulares concorridos e concursos oficiais avaliam a Competência 1 pelo cumprimento rigoroso da modalidade escrita formal padronizada."
    ),
    # q17 - E
    (
        "O que os linguistas chamam de 'exclusão silenciosa' na educação ao se discutir o ensino de língua materna?",
        [
            "A proibição de conversar em voz alta durante as aulas de química e biologia no laboratório.",
            "A recusa dos alunos em responderem às chamadas escolares no início do turno matutino.",
            "A punição aplicada a escolas que não possuem aparelhos de isolamento acústico nas janelas.",
            "A decisão dos estudantes de estudarem para o vestibular em silêncio absoluto nas bibliotecas.",
            "Deixar de ensinar a norma-padrão aos estudantes pobres, privando-os de ferramentas de ascensão social."
        ],
        "E",
        "A exclusão silenciosa ocorre quando, sob o pretexto de respeitar a cultura popular, a escola sonega das classes vulneráveis o domínio do padrão culto."
    ),
    # q18 - A
    (
        "Como a gramática tradicional define frequentemente o substantivo, misturando critérios de significado em sua classificação?",
        [
            "Define-o como a palavra que nomeia os seres visíveis ou imaginários da realidade.",
            "Define-o como o elemento invariável que antecede os verbos conjugados no passado.",
            "Define-o como a unidade sonora que possui mais de quatro consoantes consecutivas.",
            "Define-o como a classe que indica exclusivamente as ações realizadas por atletas profissionais.",
            "Define-o como o sinal gráfico que encerra as orações declarativas no final do parágrafo."
        ],
        "A",
        "A tradição adota critério semântico para o substantivo ('palavra que dá nome aos seres'), gerando imprecisões em termos abstratos ou relacionais."
    ),
    # q19 - B
    (
        "Na estrutura 'Esta é a lei por cujos princípios lutamos', o pronome relativo 'cujo' cumpre qual função essencial na norma culta?",
        [
            "Substituir o verbo de ação por um adjetivo qualificativo com valor de modo.",
            "Indicar posse entre dois termos, concordando em gênero e número com o substantivo seguinte.",
            "Marcar a transição de um parágrafo narrativo para uma descrição poética musical.",
            "Eliminar a necessidade de colocar preposições antes de nomes de leis e decretos federais.",
            "Transformar uma oração principal afirmativa em uma pergunta retórica de apelo cívico."
        ],
        "B",
        "O pronome 'cujo' estabelece relação de posse entre termos, flexionando com o consequente e absorvendo a preposição da regência ('lutar por')."
    ),
    # q20 - C
    (
        "Ao reconhecer que o português brasileiro tem características sintáticas próprias, qual conclusão linguística se firma?",
        [
            "Que o Brasil deve adotar a língua espanhola como idioma oficial da nação no próximo ano.",
            "Que todos os livros didáticos de história devem ser queimados por conterem desvios do latim.",
            "Que a variedade brasileira culta é autônoma, legítima e dotada de identidade gramatical consolidada.",
            "Que os escritores brasileiros do século vinte não sabiam ler e escrever com exatidão formal.",
            "Que a gramática de Portugal deve ser imposta à força em todos os meios de comunicação do país."
        ],
        "C",
        "O português brasileiro consolidou uma sintaxe própria (clíticos, ter existencial, regências), constituindo variedade autônoma e madura."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Um vestibulando escreve em sua dissertação: 'No Brasil de hoje, tem muitas leis que não funcionam na prática'. Qual ajuste de norma culta garante a pontuação máxima no critério gramatical?",
        [
            "Substituição de 'tem muitas leis' por 'existem muitas leis' conjugado no pretérito mais-que-perfeito.",
            "Troca do vocábulo 'leis' por um substantivo abstrato que não possua gênero gramatical definido.",
            "Eliminação do artigo indefinido e colocação do pronome oblíquo no início absoluto do período.",
            "Manutenção do verbo 'ter' acompanhado de um pronome apassivador e acento agudo na vogal tônica.",
            "Substituição do verbo 'ter' pelo verbo impessoal 'haver': 'No Brasil contemporâneo, há muitas leis...'."
        ],
        "E",
        "Na modalidade escrita formal, o verbo existencial 'haver' substitui o verbo 'ter', mantendo-se no singular por ser oração sem sujeito."
    ),
    # q22 - A
    (
        "Considere a manchete de jornal: 'Consertam-se instrumentos musicais com peças originais importadas'. Por que o verbo foi flexionado na terceira pessoa do plural pela norma padrão?",
        [
            "Porque 'instrumentos musicais' atua como sujeito paciente da oração apassivada sinteticamente pelo 'se'.",
            "Porque a palavra 'originais' é um adjetivo no plural que atrai obrigatoriamente todos os verbos.",
            "Porque a regra geral do jornalismo exige que todos os verbos de manchetes sejam escritos no plural.",
            "Porque o sujeito da oração é indeterminado, exigindo verbo na terceira pessoa do plural com a partícula.",
            "Porque o verbo consertar é um verbo intransitivo que não aceita conjugação no tempo presente singular."
        ],
        "A",
        "Com verbo transitivo direto e partícula apassivadora 'se', o termo paciente ('instrumentos musicais') é o sujeito gramatical, exigindo concordância no plural."
    ),
    # q23 - B
    (
        "Em um processo seletivo, o avaliador depara-se com duas frases: 'O relatório ao qual me referi' e 'O relatório que eu me referi a ele'. Qual é a análise técnica das duas opções?",
        [
            "Ambas são consideradas erros primários pela gramática tradicional e pela linguística descritiva.",
            "A primeira segue a prescrição culta formal com preposição anteposta; a segunda adota a estratégia popular do pronome lembrete.",
            "A segunda é uma tradução literal do alemão arcaico e não pode ser pronunciada por brasileiros.",
            "A primeira só pode ser utilizada por juízes em tribunais federais de terceira instância.",
            "Ambas representam construções idênticas que não apresentam nenhuma diferença estrutural ou estilística."
        ],
        "B",
        "A primeira obedece à norma culta escrita padrão ('referir-se a -> ao qual'); a segunda emprega o pronome lembrete ('a ele'), típico do registro oral informal."
    ),
    # q24 - C
    (
        "Analise a crítica do linguista Mário A. Perini sobre o ensino tradicional: 'Define-se o sujeito como aquele que pratica a ação, mas na frase 'O menino levou uma surra', o menino não praticou nada'. Que fragilidade essa crítica desmascara?",
        [
            "A comprovação de que a língua portuguesa proíbe frases que contenham violência contra crianças.",
            "A demonstração de que a palavra menino deve ser eliminada de todos os livros didáticos de gramática.",
            "O erro metodológico de misturar o conceito sintático de sujeito com a noção semântica de agente.",
            "A prova de que a palavra surra é um verbo defectivo que não possui transitividade direta ou indireta.",
            "A certeza de que as orações da língua portuguesa funcionam sem a presença de termos essenciais."
        ],
        "C",
        "A gramática tradicional frequentemente confunde a função sintática de sujeito (relação estrutural com o verbo) com o papel semântico de agente da ação."
    ),
    # q25 - D
    (
        "Por que linguistas críticos como Sírio Possenti afirmam que defender a exclusão do ensino da norma-padrão na escola é uma postura reacionária fantasiada de progressista?",
        [
            "Porque os linguistas recebem comissões financeiras sobre a venda de dicionários normativos antigos.",
            "Porque a constituição proíbe professores de elogiarem a cultura popular em salas de aula estaduais.",
            "Porque todos os cidadãos brasileiros sonham em falar como advogados do período imperial luso-brasileiro.",
            "Porque negar o código formal aos desfavorecidos preserva o monopólio do poder nas mãos das classes abastadas.",
            "Porque a língua falada na rua impede o desenvolvimento do comércio eletrônico nas grandes capitais."
        ],
        "D",
        "Sonegar o código de prestígio às classes populares impede sua mobilidade social e sua capacidade de enfrentar o poder dominante com as mesmas armas simbólicas."
    ),
    # q26 - A
    (
        "Considere o diálogo: 'Você foi na festa ontem? Não, fui no shopping comprar um casaco'. Sob a ótica descritiva e prescritiva, como avaliar o uso da preposição 'em'?",
        [
            "No uso descritivo brasileiro, 'ir em' é o padrão consagrado na fala; na norma prescritiva culta, exige-se 'ir a'.",
            "O uso de 'em' comprova que os dois falantes são analfabetos completos que desconhecem a língua materna.",
            "A preposição 'em' foi inventada por redes de televisão no ano passado para diminuir o tamanho dos textos.",
            "Na norma culta de Portugal, o verbo ir deve ser conjugado sem nenhuma preposição de acompanhamento.",
            "Trata-se de uma construção poética com rimas ricas que imita os versos épicos de Luís de Camões."
        ],
        "A",
        "O emprego de 'em' com verbos de movimento é a regra descritiva consolidada do português brasileiro real; a norma prescritiva preserva a preposição 'a'."
    ),
    # q27 - B
    (
        "Em um editorial de jornal, lê-se: 'É indispensável que os governantes assistam as populações atingidas pelas enchentes'. A frase está de acordo com a norma culta tradicional? Por quê?",
        [
            "Não, porque o verbo assistir no sentido de ajudar exige obrigatoriamente a preposição de instrumento.",
            "Sim, porque o verbo assistir no sentido de prestar auxílio e socorro é transitivo direto sem preposição a.",
            "Não, porque a palavra enchentes deveria vir acompanhada de um pronome possessivo de terceira pessoa.",
            "Sim, porque o jornalismo formal não precisa seguir nenhuma regra de regência fixada por gramáticas.",
            "Não, porque o verbo assistir só pode ser utilizado para pessoas que compram ingressos de teatro."
        ],
        "B",
        "Pela norma tradicional, no sentido de prestar assistência, socorrer ou ajudar, o verbo 'assistir' é transitivo direto ('assistir as populações')."
    ),
    # q28 - C
    (
        "Um estudante afirma: 'A gramática normativa é inútil porque ninguém fala assim na rua'. Qual é o equívoco fundamental desse raciocínio?",
        [
            "Achar que as pessoas na rua falam exatamente igual aos livros jurídicos do século dezessete.",
            "Desconhecer que os telejornais de televisão são proibidos de transmitirem notícias com som audível.",
            "Ignorar que a norma-padrão tem finalidade institucional, documental e pública, e não de conversa informal de rua.",
            "Supor que os exames de vestibular aprovam candidatos que utilizam apenas gírias e abreviações digitais.",
            "Imaginar que as línguas ocidentais foram criadas para serem utilizadas exclusivamente na modalidade oral."
        ],
        "C",
        "A norma-padrão não foi projetada para a fala informal do dia a dia, mas para assegurar a intercomunicação estável em documentos, leis e ciência."
    ),
    # q29 - D
    (
        "Analise a sentença: 'Haviam muitos problemas na gestão anterior'. Qual é a justificativa técnica para a condenação dessa concordância na norma padrão?",
        [
            "O verbo haver deve ser substituído pelo verbo ser na primeira pessoa do plural com hífen.",
            "A palavra problemas é um substantivo abstrato que não aceita acompanhamento de adjetivos qualificativos.",
            "A preposição na gestão anterior atua como sujeito oculto que exige verbo na segunda pessoa do singular.",
            "O verbo haver com sentido existencial é impessoal, não possuindo sujeito e devendo permanecer no singular ('Havia muitos problemas').",
            "A oração é um caso de voz passiva sintética na qual o pronome se foi omitido de forma voluntária pelo redator."
        ],
        "D",
        "Com sentido de existir ou ocorrer, o verbo 'haver' é impessoal: o termo seguinte ('muitos problemas') é objeto direto, mantendo o verbo no singular ('Havia')."
    ),
    # q30 - E
    (
        "Em um manifesto cívico em defesa da moradia digna, os líderes populares combinam termos da norma culta com expressões do cotidiano da comunidade. Que estratégia discursiva essa escolha representa?",
        [
            "Incapacidade dos líderes de decidirem qual língua estrangeira gostariam de adotar no protesto de rua.",
            "Tentativa de enganar os moradores com palavras difíceis que nenhum integrante do movimento compreende.",
            "Erro involuntário causado pela falta de revisão ortográfica do panfleto distribuído nas praças da cidade.",
            "Obrigação legal de cumprir decretos policiais que exigem versos rimados em manifestações públicas.",
            "Construção de uma ponte comunicativa que mobiliza a comunidade de base e dialoga com a autoridade institucional."
        ],
        "E",
        "A hibridização estratégica de registros une a legitimidade comunitária de base à força argumentativa institucional necessária perante o poder público."
    ),
    # q31 - B
    (
        "Qual é a diferença de postura pedagógica entre o ensino tradicional 'bancário' da gramática e o ensino por 'práticas de linguagem' previsto na BNCC?",
        [
            "O ensino tradicional ensinava os alunos a desenharem letras; a BNCC exige que todos falem em silêncio.",
            "O modelo tradicional focava na memorização passiva de nomenclaturas; a BNCC foca no uso reflexivo em textos reais.",
            "A BNCC proíbe a leitura de qualquer texto literário produzido antes da proclamação da república brasileira.",
            "O modelo tradicional exigia que os estudantes compusessem músicas populares com instrumentos de corda.",
            "A BNCC estabelece que a gramática normativa deve ser decorada durante os horários de recreio escolar."
        ],
        "B",
        "A BNCC supera o ensino mnemônico de gavetas gramaticais, integrando a análise linguística reflexiva às práticas de leitura, produção e oralidade contextualizadas."
    ),
    # q32 - C
    (
        "Analise a oração: 'Os alunos cujos os pais compareceram foram elogiados'. Qual é o desvio contra a norma culta tradicional presente no período?",
        [
            "A concordância do verbo comparecer na terceira pessoa do plural do pretérito perfeito do indicativo.",
            "A presença do adjetivo elogiados concordando em gênero e número com o sujeito plural os alunos.",
            "O emprego indevido de artigo definido imediatamente após o pronome relativo cujo ('cujos os pais' em vez de 'cujos pais').",
            "O uso da palavra foram como verbo auxiliar na formação da voz passiva analítica com particípio.",
            "A ausência de uma vírgula obrigatória separando a palavra alunos da palavra pais na mesma frase."
        ],
        "C",
        "A norma culta proíbe categoricamente o uso de artigo (o, a, os, as) logo após o pronome relativo 'cujo' ('cujos pais' e nunca 'cujos os pais')."
    ),
    # q33 - D
    (
        "Por que um texto dissertativo que emprega vocábulos excessivamente rebuscados e arcaicos (pedantismo) é penalizado na avaliação do ENEM?",
        [
            "Porque os avaliadores de redação são instruídos a atribuírem nota zero a candidatos que leem dicionários.",
            "Porque o regulamento do exame determina que as redações sejam escritas apenas com palavras de duas sílabas.",
            "Porque as palavras difíceis gastam mais tinta da caneta esferográfica preta exigida no dia do exame.",
            "Porque o pedantismo artificial compromete a clareza, a fluidez discursiva e a precisão comunicativa da argumentação.",
            "Porque o Ministério da Educação baniu o uso da norma culta em todas as provas de seleção do país."
        ],
        "D",
        "A matriz do ENEM valoriza a norma-padrão clara, fluida e precisa. O pedantismo vazio afeta a coerência textual e soa como artificialismo estéril."
    ),
    # q34 - E
    (
        "Observe a oração: 'Prefiro estudar do que trabalhar aos sábados'. Como a gramática tradicional normativa reescreve essa comparação?",
        [
            "Prefiro mais estudar do que trabalhar aos sábados sem descanso.",
            "Prefiro antes estudar do que trabalhar aos sábados com dedicação.",
            "Prefiro estudar do que trabalhar aos sábados com remuneração dobrada.",
            "Prefiro mil vezes estudar a trabalhar aos sábados de manhã cedo.",
            "Prefiro estudar a trabalhar aos sábados."
        ],
        "E",
        "Pela norma tradicional, o verbo 'preferir' rege a preposição 'a' e rejeita termos enfáticos comparativos ('do que', 'mais do que', 'mil vezes'): 'Prefiro X a Y'."
    ),
    # q35 - A
    (
        "Ao consultar a história do português brasileiro, descobre-se que até meados do século dezoito a língua mais falada em São Paulo e no litoral era a Língua Geral (Nheengatu). O que esse dado histórico nos ensina sobre a norma padrão?",
        [
            "Que a imposição do português como norma exclusiva foi uma decisão política de Estado com o Diretório dos Índios do Marquês de Pombal.",
            "Que a população colonial brasileira falava fluentemente o francês das cortes de Paris antes da chegada da corte.",
            "Que a língua portuguesa foi introduzida no Brasil no século vinte após a primeira guerra mundial europeia.",
            "Que as línguas indígenas não tinham nenhuma palavra para designar o ouro e os animais da floresta tropical.",
            "Que os governantes de Portugal permitiam a liberdade total de línguas sem nenhuma censura administrativa."
        ],
        "A",
        "A hegemonia do português decorreu de ato político e autoritário (o Diretório pombalino de 1757, que proibiu as Línguas Gerais para assegurar controle colonial)."
    ),
    # q36 - C
    (
        "Em uma audiência no Senado sobre meio ambiente, uma liderança indígena discursa utilizando a norma-padrão com extraordinária precisão técnica. Qual é o efeito político desse domínio linguístico?",
        [
            "Demonstra que o orador abandonou a cultura de seus antepassados para se tornar um homem ocidental comum.",
            "Prova que os povos indígenas não possuem mais nenhuma ligação com suas terras demarcadas na floresta.",
            "Desmonta estereótipos colonialistas preconceituosos e potencializa a força reivindicatória dos povos originários.",
            "Obriga os senadores presentes a renunciarem aos seus mandatos parlamentares imediatamente.",
            "Comprova que a língua portuguesa foi criada pelos povos originários antes da chegada dos portugueses."
        ],
        "C",
        "O domínio do código padrão pelas lideranças originárias desarticula a tentativa de silenciamento e eleva a luta decolonial com máxima eficácia política."
    ),
    # q37 - D
    (
        "Analise a oração: 'Fazem dez anos que não visito a minha cidade natal'. Qual é a correção exigida pela norma culta formal?",
        [
            "Fizeram dez anos que não visito a minha cidade natal de infância.",
            "Haveriam dez anos que não visito a minha cidade natal com saudades.",
            "Fazem-se dez anos que não visito a minha cidade natal com parentes.",
            "Faz dez anos que não visito a minha cidade natal.",
            "Farão dez anos que não visito a minha cidade natal nas férias."
        ],
        "D",
        "O verbo 'fazer' indicando tempo cronológico decorrido é impessoal, devendo permanecer invariavelmente na terceira pessoa do singular ('Faz dez anos')."
    ),
    # q38 - E
    (
        "Por que a gramática reflexiva defende que o aluno deve ser exposto a textos de diferentes épocas e gêneros em vez de fazer apenas exercícios de preencher lacunas?",
        [
            "Porque os exercícios de preencher lacunas gastam papel vegetal que a escola não pode comprar.",
            "Porque os alunos do ensino médio são proibidos por lei de segurarem canetas esferográficas azuis.",
            "Porque a leitura de textos antigos cura doenças respiratórias crônicas na adolescência escolar.",
            "Porque os livros didáticos contemporâneos foram proibidos de imprimirem frases curtas no final de capítulos.",
            "Porque a competência linguística madura desenvolve-se pelo contato vivo com a densidade real dos enunciados."
        ],
        "E",
        "A proficiência discursiva constrói-se na leitura crítica de textos autênticos em sua complexidade sócio-histórica, e não no preenchimento mecânico de lacunas artificiais."
    ),
    # q39 - A
    (
        "Considere a fala de um advogado diante do tribunal: 'Espero que vossas excelências tenham compreendido a verdade dos fatos'. Qual registro linguístico foi mobilizado pelo orador?",
        [
            "Registro culto formal e solene, adequado ao ambiente institucional judiciário da audiência.",
            "Gíria comunitária da periferia urbana voltada a divertir os jurados e o público da sessão.",
            "Registro arcaico medieval do século doze que nenhum dos juízes presentes conseguiu compreender.",
            "Linguagem poética infantil repleta de onomatopeias e rimas simples de canções de ninar.",
            "Linguagem técnica da engenharia civil sobre a resistência do concreto do fórum de justiça."
        ],
        "A",
        "O emprego do pronome de tratamento formal ('vossas excelências') e a concordância verbal culta constituem o registro formal monitorado adequado ao tribunal."
    ),
    # q40 - B
    (
        "Em síntese, como a oposição entre Gramática Tradicional e Gramáticas Descritivas deve ser resolvida na mente do estudante que se prepara para a vida adulta?",
        [
            "Escolhendo uma das duas como inimiga mortal e se recusando a ler qualquer texto da outra vertente.",
            "Articulando o respeito à verdade descritiva dos usos reais com o domínio consciente da norma-padrão de cidadania.",
            "Abandonando o estudo da língua materna para dedicar-se exclusivamente ao aprendizado de línguas mortas.",
            "Processando os autores de gramáticas normativas por violarem a liberdade individual de expressão humana.",
            "Exigindo que a Academia Brasileira de Letras feche suas portas e demita todos os seus acadêmicos eleitos."
        ],
        "B",
        "A maturidade intelectual reside em compreender a língua viva como fenômeno social descritível e dominar a norma-padrão como ferramenta indispensável de cidadania."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Analise a tensão entre a prescrição gramatical tradicional e a jurisprudência moderna sobre a linguagem clara no Poder Judiciário (Pacto Nacional do Judiciário pela Linguagem Simples). Como conciliar o rigor técnico exigido pelas sentenças com a acessibilidade cidadã para as partes leigas do processo?",
        [
            "Substituindo todas as decisões dos juízes por histórias em quadrinhos infantis com desenhos sem texto.",
            "Obrigando as partes de baixa instrução a contratarem tradutores de latim juramentados para irem às audiências.",
            "Proibindo os juízes de fundamentarem suas decisões nas leis federais e na constituição da república.",
            "Preservando a precisão conceitual dos termos jurídicos e eliminando o pedantismo arcaico em favor de frases diretas.",
            "Autorizando que as sentenças sejam redigidas com gírias passageiras e abreviações de aplicativos de bate-papo."
        ],
        "D",
        "- **Etapa 1:** Reconhecer que o jargão jurídico arcaico ('data venia', 'o parquet', 'o decisum') afasta a sociedade da justiça e gera opacidade decisória.\n- **Etapa 2:** Concluir que a diretriz moderna da Linguagem Simples preserva o rigor do direito civil, mas expurga o pedantismo estéril, garantindo que o cidadão compreenda o veredito."
    ),
    # q42 - E
    (
        "Considere a redação de um recurso administrativo formulado por um servidor público contra uma demissão arbitrária. O advogado do servidor opta por redigir a peça com obediência estrita às regras clássicas de regência e concordância. Qual fundamento sociolinguístico justifica essa decisão estratégica?",
        [
            "O advogado acredita que as leis do país foram escritas por matemáticos no início do século vinte.",
            "O servidor público tem vergonha de sua família e quer provar que sabe falar como um nobre europeu.",
            "A banca examinadora de recursos é obrigada por lei a demitir servidores que não sabem rimar versos.",
            "A gramática normativa é uma entidade biológica que pune os advogados que cometem erros com multas fiscais.",
            "O domínio da norma culta constrói autoridade argumentativa perante a comissão julgadora e blinda a peça contra desqualificações formais."
        ],
        "E",
        "- **Etapa 1:** Analisar o tribunal administrativo como esfera de poder institucional altamente vigilante perante o código formal.\n- **Etapa 2:** Compreender que o domínio seguro da norma-padrão funciona como capital simbólico de credibilidade, impedindo que o mérito da defesa seja enfraquecido por desvios de registro."
    ),
    # q43 - A
    (
        "Ao examinar a história da gramatização do português no Brasil, o filólogo Gladstone Chaves de Melo aponta que o apego cego aos padrões de Lisboa no século dezenove gerou uma 'esquizofrenia escolar': ensinava-se uma língua que ninguém falava. Como a teoria descritiva contemporânea superou essa fratura?",
        [
            "Mapeando cientificamente as regras reais do português brasileiro culto e consagrando sua legitimidade nos livros didáticos modernos.",
            "Declarando que o português do Brasil deveria ser substituído pela língua falada nas ilhas da Oceania após a independência.",
            "Queimando os compêndios de gramática em praças públicas para impedir que as novas gerações aprendessem a conjugar verbos.",
            "Obrigando todos os professores de língua materna a estudarem um ano obrigatório de dialetos arcaicos em Portugal.",
            "Demonstrando que a linguagem escrita literária brasileira não possui nenhuma relação com a comunicação entre cidadãos."
        ],
        "A",
        "- **Etapa 1:** Constatar o descompasso histórico entre o modelo lusitano arcaico imposto pela escola do século XIX e a realidade sociolinguística do Brasil independente.\n- **Etapa 2:** Reconhecer que a linguística descritiva (projetos NURC, Gramática do Português Falado) descreveu o padrão culto brasileiro autêntico, fundando um ensino conectado à identidade nacional."
    ),
    # q44 - B
    (
        "Analise a oração clássica: 'Disseram-me que o prazo expirou'. Se um estudante do ensino médio reescreve em sua dissertação 'Me disseram que o prazo acabou', qual julgamento pedagógico reflexivo deve ser emitido pelo professor?",
        [
            "O estudante demonstrou perda da capacidade mental e deve ser reprovado sem direito a recuperação final.",
            "A estrutura com próclise inicial é natural no uso brasileiro, mas na dissertação formal a norma culta cobra a ênclise.",
            "O período está errado em qualquer lugar do universo e deve ser investigado pelas autoridades policiais do município.",
            "O estudante deveria ter substituído a palavra prazo por um substantivo feminino derivado do latim medieval.",
            "O aluno agiu com perfeição e a banca examinadora do vestibular não pode retirar pontos de redações informais."
        ],
        "B",
        "- **Etapa 1:** Identificar que 'Me disseram' é o padrão categórico do português brasileiro oral e coloquial, perfeitamente compreensível e legítimo em seu contexto.\n- **Etapa 2:** Orientar o estudante de que o gênero dissertativo formal institucional exige o cumprimento da convenção clássica com ênclise ('Disseram-me') ou sujeito explícito anteposto."
    ),
    # q45 - C
    (
        "Considere a controvérsia sobre a expressão 'todos e todas' ou o uso da linguagem neutra/inclusiva em comunicações institucionais. Sob o ângulo da sociolinguística e da história das normas, como esses debates devem ser interpretados pelo estudante?",
        [
            "Como uma doença contagiosa que destrói a memória dos seres humanos que tentam ler jornais digitais.",
            "Como a prova de que a gramática normativa foi criada por computadores eletrônicos sem nenhuma intervenção social.",
            "Como disputas políticas e simbólicas sobre representatividade e visibilidade de grupos sociais dentro do sistema linguístico.",
            "Como um crime federal contra a integridade da moeda nacional previsto nos códigos de comércio internacional.",
            "Como uma brincadeira inventada por crianças do ensino fundamental para confundirem os professores em sala de aula."
        ],
        "C",
        "- **Etapa 1:** Observar que a língua não é um bloco neutro ou estático, refletindo tensões de poder, disputas ideológicas e demandas de grupos sociais marginalizados.\n- **Etapa 2:** Compreender que as propostas de linguagem inclusiva expressam a reivindicação de reconhecimento de gênero e diversidade, tensionando os limites das convenções morfológicas tradicionais."
    ),
    # q46 - E
    (
        "Em um romance de Machado de Assis, o narrador diz: 'Ia eu a entrar na carruagem quando ouvi chamar por mim'. Um leitor apressado do século vinte e um afirma que a frase está 'truncada e esquisita'. Qual reflexão diacrônica desmonta esse julgamento superficial?",
        [
            "Machado de Assis escrevia com pressa porque precisava entregar os capítulos dos folhetins antes do meio-dia.",
            "O escritor brasileiro desconhecia as regras de gramática porque não teve acesso a escolas particulares caras.",
            "A frase foi impressa com erros de paginação causados pelas prensas mecânicas da tipografia nacional da época.",
            "O português brasileiro do século dezenove era uma língua bárbara que foi civilizada pelos telejornais de televisão.",
            "A construção reflete o padrão estilístico culto de sua época histórica, com perífrase aspectual perfeitamente límpida."
        ],
        "E",
        "- **Etapa 1:** Identificar a perífrase temporal aspectual de iminência ('Ia eu a entrar' = estava prestes a entrar), típica da prosa elegante oitocentista.\n- **Etapa 2:** Evitar o anacronismo linguístico: o padrão culto do século XIX possuía cadência própria, que deve ser lida com respeito à sua densidade histórica e riqueza estilística."
    ),
    # q47 - A
    (
        "Analise a função das Academias de Letras no mundo moderno. Diferente dos órgãos legislativos do Estado, as Academias não possuem poder de polícia para prender quem desrespeita regras ortográficas. Qual é a real natureza de sua autoridade?",
        [
            "Uma autoridade simbólica de curadoria cultural e de pactuação técnica com a sociedade e com as editoras.",
            "O poder militar de invadir residências para recolher livros que contenham desvios de concordância nominal.",
            "O direito exclusivo de multar emissoras de rádio que tocam músicas populares compostas por jovens da periferia.",
            "A responsabilidade de imprimir todas as notas de dinheiro que circulam no território econômico nacional.",
            "O direito de escolher quem são os cidadãos autorizados a votarem nas eleições presidenciais da república."
        ],
        "A",
        "- **Etapa 1:** Compreender que instituições como a ABL (Academia Brasileira de Letras) atuam no campo do capital simbólico e do consenso normativo (como o Vocabulário Ortográfico da Língua Portuguesa - VOLP).\n- **Etapa 2:** Concluir que sua autoridade não é coercitiva ou penal, mas de referência institucional compartilhada para editoras, imprensa, órgãos públicos e sistema educacional."
    ),
    # q48 - B
    (
        "Em uma redação sobre democratização do acesso à cultura, o candidato utiliza operadores argumentativos sofisticados, mas tropeça na concordância passiva: 'Criou-se muitas bibliotecas públicas nos bairros afastados'. Qual é o impacto dessa falha na Competência 1 do ENEM?",
        [
            "O candidato tem a redação zerada imediatamente por desrespeito aos direitos humanos fundamentais.",
            "Há penalização na pontuação da convenção da norma escrita formal, pois o sujeito paciente plural exigia 'Criaram-se'.",
            "A banca examinadora parabeniza o aluno por utilizar a língua falada pelo povo sem nenhuma censura escolar.",
            "O candidato é obrigado a refazer a prova de matemática e ciências da natureza no domingo seguinte.",
            "A nota da redação é mantida em mil pontos porque o corretor do exame não lê as frases da proposta dissertativa."
        ],
        "B",
        "- **Etapa 1:** Identificar a estrutura de voz passiva sintética: 'muitas bibliotecas públicas' é o sujeito paciente plural que exige concordância do verbo ('Criaram-se').\n- **Etapa 2:** Lembrar que a Competência 1 do ENEM avalia especificamente a adesão à modalidade escrita formal padronizada, havendo desconto de pontos por desvios de concordância."
    ),
    # q49 - C
    (
        "Ao ler a frase 'Trata-se de problemas complexos que exigem reflexão', um estudante tenta colocar o verbo no plural ('Tratam-se de problemas'). Por que essa alteração é um erro à luz da norma culta tradicional?",
        [
            "Porque o verbo tratar é um verbo intransitivo puro que só pode ser conjugado no pretérito imperfeito.",
            "Porque a palavra problemas é um substantivo que não aceita ser precedido por preposições simples.",
            "Porque a presença da preposição 'de' indica objeto indireto; o 'se' é índice de indeterminação do sujeito, mantendo o verbo no singular.",
            "Porque a língua portuguesa proíbe o uso da letra m no final de verbos conjugados na terceira pessoa do plural.",
            "Porque a frase foi copiada de uma placa comercial de rua que não passou pela validação de gramáticos."
        ],
        "C",
        "- **Etapa 1:** Analisar a predicação do verbo 'tratar' na frase: quem trata, trata 'de algo' (transitivo indireto regido pela preposição 'de').\n- **Etapa 2:** Concluir que 'de problemas complexos' é objeto indireto preposicionado. O pronome 'se' atua como índice de indeterminação do sujeito, tornando o verbo obrigatoriamente singular ('Trata-se')."
    ),
    # q50 - D
    (
        "Considere a redação de um laudo pericial contábil que será submetido a uma vara de falências judiciais. Por que o perito deve evitar tanto a linguagem excessivamente coloquial quanto o juridiquês arcaico impenetrável?",
        [
            "Porque os peritos contábeis são proibidos por lei de utilizarem canetas esferográficas de tinta azul no trabalho.",
            "Porque o juiz da vara de falências não sabe ler textos que contenham tabelas com números e valores em reais.",
            "Porque o fórum de justiça deve ser tratado como um ambiente de recreação descontraída entre amigos de infância.",
            "Porque a eficácia do laudo exige precisão técnica objetiva e clareza informativa que subsidie a decisão judicial sem ambiguidades.",
            "Porque as empresas falidas contratam apenas peritos que sabem rimar todas as conclusões contábeis em sonetos."
        ],
        "D",
        "- **Etapa 1:** Avaliar a função institucional do laudo pericial: traduzir dados financeiros complexos em conclusões fáticas confiáveis para o juízo.\n- **Etapa 2:** Perceber que a coloquialidade tira a seriedade técnica necessária, enquanto o rebuscamento pedante gera opacidade e lentidão processual, sendo a norma-padrão clara e sóbria o padrão ideal."
    ),
    # q51 - A
    (
        "Um professor propõe um exercício de retextualização: pegar uma notícia de jornal formal e transformá-la em um roteiro de esquete teatral cômica entre adolescentes. Que habilidades de análise linguística essa atividade desenvolve?",
        [
            "A capacidade de transitar conscientemente entre diferentes registros, gêneros e condições de produção discursiva.",
            "A obrigação de decorar regras de concordância verbal para nunca mais cometer desvios na vida pessoal.",
            "A certeza de que as peças de teatro não possuem nenhuma utilidade para o desenvolvimento da juventude.",
            "A prova de que os jornais impressos deveriam fechar as portas para que todos assistissem apenas a esquetes cômicas.",
            "A habilidade mecânica de contar o número de consoantes e vogais presentes em cada parágrafo de texto lido."
        ],
        "A",
        "- **Etapa 1:** Analisar o processo de retextualização (passagem de um gênero/registro formal para outro informal e performático).\n- **Etapa 2:** Concluir que essa prática desenvolve o domínio consciente da variação diafásica, a adequação de vocabulário e a compreensão profunda das condições de produção de cada esfera."
    ),
    # q52 - B
    (
        "Analise a colocação pronominal na frase 'Nunca me disseram a verdade sobre aquele caso'. Pela norma culta tradicional, a próclise é obrigatória por qual razão sintática?",
        [
            "Porque a palavra verdade é um substantivo abstrato que atrai pronomes pessoais para o meio do período.",
            "Porque a palavra 'nunca' é um advérbio de sentido negativo, atuando como palavra atrativa que exige a próclise.",
            "Porque o verbo dizer é um verbo irregular que não aceita ênclise em nenhuma das suas formas conjugadas.",
            "Porque a língua portuguesa proíbe a colocação de pronomes oblíquos após verbos no pretérito perfeito.",
            "Porque a oração é uma pergunta retórica que não possui resposta comprovável pelos documentos históricos."
        ],
        "B",
        "- **Etapa 1:** Identificar o termo antecedente 'Nunca' (advérbio de negação).\n- **Etapa 2:** Recordar a regra prescritiva: palavras de sentido negativo (não, nunca, jamais, nada) são fatores atrativos que exigem categoricamente a próclise pronominal ('Nunca me disseram')."
    ),
    # q53 - C
    (
        "Considere o seguinte trecho de sermão religioso barroco do Padre Antônio Vieira: 'Para falar ao vento, bastam palavras; para falar ao coração, são necessárias obras'. Sob a ótica da estilística normativa, como se explica a força argumentativa do período?",
        [
            "Pelo uso de gírias populares que o pregador ouvia dos escravizados nos canaviais da Bahia colonial.",
            "Pela presença de erros de concordância nominal que aproximavam o padre da ignorância dos fiéis da igreja.",
            "Pela perfeita simetria antitética e paralelismo sintático construídos rigorosamente dentro da norma culta letrada.",
            "Pela transcrição literal de leis jurídicas romanas sobre a posse de propriedades rurais no império antigo.",
            "Pelo emprego de palavras obscuras em grego que impediam a congregação de compreender o sentido da missa."
        ],
        "C",
        "- **Etapa 1:** Observar a arquitetura formal do enunciado de Vieira: o paralelismo rigoroso ('Para falar a X, bastam Y / para falar a Z, são necessárias W').\n- **Etapa 2:** Concluir que a adesão à norma culta aliada à mestria das figuras de pensamento (antítese vento/coração, palavras/obras) produz extraordinária persuasão oratória."
    ),
    # q54 - D
    (
        "Em um projeto de lei sobre direitos digitais, o relator utiliza a forma 'onde' para se referir a uma época: 'Na época da pandemia, onde as escolas fecharam'. Pela norma-padrão formal, qual é a correção necessária?",
        [
            "Substituição de 'onde' pela palavra 'aonde', que indica movimento em direção ao passado recente.",
            "Manutenção da palavra 'onde', pois ela pode ser utilizada para qualquer referência de tempo e espaço.",
            "Eliminação da palavra 'época' para transformar a frase em um período simples sem adjunto adverbial.",
            "Substituição de 'onde' por conectivos temporais adequados como 'em que', 'na qual' ou 'quando'.",
            "Inclusão de uma preposição de instrumento para transformar a palavra pandemia em sujeito da oração."
        ],
        "D",
        "- **Etapa 1:** Recordar a restrição semântica e gramatical do pronome relativo 'onde': a norma culta limita seu uso exclusivamente a lugares físicos ou espaciais concretos.\n- **Etapa 2:** Como 'época da pandemia' é uma referência cronológica e temporal, a norma prescreve a substituição por 'em que', 'na qual' ou 'quando'."
    ),
    # q55 - E
    (
        "Analise o valor social de um projeto de extensão universitária no qual estudantes de Letras e Direito ensinam trabalhadores terceirizados da limpeza a redigirem requerimentos e currículos na norma-padrão. Qual conceito pedagógico sintetiza essa ação?",
        [
            "Adestramento ideológico burguês que impede os trabalhadores de manterem suas identidades populares.",
            "Exercício de passatempo escolar que não altera as condições materiais de vida da classe trabalhadora.",
            "Punição aplicada aos estudantes de graduação que tiraram notas baixas nos exames semestrais de curso.",
            "Violação das leis de direitos autorais que proíbem o compartilhamento de modelos de currículos na internet.",
            "Prática democrática emancipadora que compartilha ferramentas de cidadania e combate a exclusão discursiva."
        ],
        "E",
        "- **Etapa 1:** Avaliar o impacto prático do acesso ao domínio da escrita institucional para trabalhadores em situação de vulnerabilidade.\n- **Etapa 2:** Concluir que instrumentalizar o cidadão com o código padrão para defender seus direitos trabalhistas e disputar melhores vagas é a materialização da cidadania ativa e emancipatória."
    ),
    # q56 - B
    (
        "Considere a fala de um dirigente sindical em uma assembleia de fábrica: 'A proposta patronal não atende as nossas reivindicações mínimas'. Pela norma tradicional prescritiva, o verbo 'atender' no sentido de acolher um pedido admite qual regência?",
        [
            "Exige exclusivamente a preposição 'com' acompanhada de pronome oblíquo reflexivo.",
            "Admite dupla regência: transitivo direto ('atende as reivindicações') ou transitivo indireto com 'a' ('atende às reivindicações').",
            "É considerado um verbo intransitivo puro que não aceita nenhum tipo de complemento no predicado.",
            "Exige a presença do pronome apassivador 'se' para que a oração tenha sentido completo de passividade.",
            "Deve ser substituído pelo verbo 'assistir' flexionado na primeira pessoa do singular do presente."
        ],
        "B",
        "- **Etapa 1:** Consultar a regência normativa tradicional do verbo 'atender' referente a coisas, pedidos ou reivindicações.\n- **Etapa 2:** Constatar que a tradição culta abalizada consagra a dupla regência legítima: transitivo direto ou indireto com preposição 'a' ('atender as' ou 'atender às')."
    ),
    # q57 - C
    (
        "Em um romance memorialista moderno, uma avó imigrante conversa com o neto misturando palavras de seu dialeto de origem com o português do Brasil. O neto, estudante universitário, compreende o sentido com perfeição e carinho. Que dimensão da linguagem humana essa cena consagra?",
        [
            "A prova de que a comunicação familiar exige que todos os integrantes façam provas de gramática aos domingos.",
            "A demonstração de que os dialetos de imigrantes devem ser investigados pelas forças de segurança da fronteira.",
            "A comunhão afetiva e a força dialógica da interação viva, que transcende a rigidez burocrática dos compêndios formais.",
            "A certeza de que as famílias modernas perderam a capacidade de falarem línguas inteligíveis no ambiente doméstico.",
            "A obrigação de que os avós aprendam a programar computadores para poderem conversar com os jovens nas refeições."
        ],
        "C",
        "- **Etapa 1:** Reconhecer a esfera íntima familiar como espaço dialógico de afeto, acolhimento e memória identitária compartilhada.\n- **Etapa 2:** Concluir que a vida da linguagem não se esgota nas regras escolares formais; a eficácia comunicativa e o vínculo humano sobrepõem-se à padronização burocrática no ambiente doméstico."
    ),
    # q58 - D
    (
        "Analise a regência do verbo 'esquecer' nos seguintes enunciados: I. 'Ele esqueceu o compromisso'; II. 'Ele se esqueceu do compromisso'. Qual é a explicação normativa para a presença da preposição no enunciado II?",
        [
            "No enunciado II, o verbo é transitivo direto e a preposição atua como mero recurso sonoro de rima poética.",
            "No enunciado I, a frase cometeu um erro grave porque o verbo esquecer nunca pode ser utilizado sem preposição.",
            "Ambas as frases estão erradas perante a norma culta porque o verbo esquecer foi banido do vocabulário oficial.",
            "Quando conjugado como pronominal ('esquecer-se'), o verbo exige a preposição 'de'; sem o pronome, é transitivo direto.",
            "No enunciado II, a preposição 'de' foi inserida por engano do tipógrafo que imprimiu o livro de exercícios escolares."
        ],
        "D",
        "- **Etapa 1:** Confrontar as duas formas canônicas dos verbos esquecer e lembrar na tradição normativa.\n- **Etapa 2:** Constatar a regra: quando acompanhados de pronome oblíquo reflexivo ('esquecer-se de / lembrar-se de'), tornam-se transitivos indiretos com a preposição 'de'; sem pronome, são transitivos diretos ('esquecer algo / lembrar algo')."
    ),
    # q59 - E
    (
        "Ao redigir um ensaio acadêmico para concorrer a uma bolsa de iniciação científica, qual equilíbrio entre tradição e modernidade o estudante do ensino médio deve demonstrar?",
        [
            "Copiar trechos inteiros de sermões religiosos do século dezessete sem citar o nome dos autores clássicos.",
            "Utilizar apenas abreviações de redes sociais e gírias de rua para provar que é um jovem rebelde e autêntico.",
            "Escrever todo o texto em silêncio mental sem registrar nenhuma frase no documento que será enviado à banca.",
            "Exigir que a universidade avalie o trabalho científico por meio de uma partida de futebol entre os candidatos inscritos.",
            "Empregar a norma culta com precisão conceitual, clareza lógica, ordem direta e vocabulário sem pedantismo artificial."
        ],
        "E",
        "- **Etapa 1:** Avaliar as exigências da esfera acadêmica e científica: rigor conceitual, consistência metodológica e clareza informativa.\n- **Etapa 2:** Concluir que a redação acadêmica de excelência foge do desleixo coloquial e recusa o pedantismo arcaico inútil, alcançando elegância na ordem direta e na sobriedade terminológica."
    ),
    # q60 - A
    (
        "Qual é a síntese definitiva da relação entre a Gramática Tradicional, a Linguística Descritiva e a Formação Cidadã no Ensino Médio?",
        [
            "A formação cidadã valoriza a diversidade da língua viva e empodera o estudante com o domínio crítico da norma-padrão.",
            "A escola deve transformar os alunos em fiscais de erros alheios para que ridicularizem seus semelhantes nas ruas.",
            "O estudo da língua materna deve ser abolido do currículo para dar lugar a cursos de datilografia e caligrafia antiga.",
            "A única gramática que possui valor para a vida humana é aquela que proíbe as pessoas de expressarem suas emoções íntimas.",
            "Os falantes de variedades populares devem ser considerados cidadãos de segunda classe até decorarem todas as exceções latinas."
        ],
        "A",
        "- **Etapa 1:** Integrar as três dimensões curriculares da BNCC: a reflexão descritiva sobre o idioma, o respeito ético à pluralidade cultural e o empoderamento formal.\n- **Etapa 2:** Consolidar a visão de que a educação linguística plena une a consciência da riqueza da língua viva à conquista do código padrão como passaporte de cidadania e transformação social."
    )
]

# Construção do Documento Markdown
linhas = []
linhas.append("---")
linhas.append('série: "Ensino Médio"')
linhas.append('disciplina: "Língua Portuguesa"')
linhas.append('objeto_de_conhecimento: "Gramática Tradicional vs Gramáticas Descritivas Contemporâneas: A Norma-Padrão como Vetor de Cidadania"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Gramática Tradicional vs Gramáticas Descritivas Contemporâneas: A Norma-Padrão como Vetor de Cidadania")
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
linhas.append("- BECHARA, Evanildo. *Ensino da Gramática: Opressão? Liberdade?*. 11. ed. São Paulo: Ática, 2008.")
linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
linhas.append("- CASTILHO, Ataliba Teixeira de. *Nova Gramática do Português Brasileiro*. 1. ed. São Paulo: Contexto, 2010.")
linhas.append("- PERINI, Mário A. *Gramática Descritiva do Português*. 4. ed. São Paulo: Ática, 2001.")
linhas.append("- POSSENTI, Sírio. *Por que (Não) Ensinar Gramática na Escola*. 10. ed. Campinas: Mercado de Letras, 1996.")
linhas.append("- TRAVAGLIA, Luiz Carlos. *Gramática e Interação: Uma Proposta para o Ensino de Gramática*. 14. ed. São Paulo: Cortez, 2009.")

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
    print(f"🏆 SUCESSO: Capítulo 03 100% Validado e Salvo em {caminho_final}")
else:
    print(f"❌ ERRO: Falha na validação do Capítulo 03 (Exit Code {res.returncode})")
    sys.exit(res.returncode)

# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de História EM - Capítulo 45
Objeto de Conhecimento: Humanismo e Renascimento Cultural: Antropocentrismo, Perspectiva e a Ruptura Moderna
Total de questões: 60 (20 básicas, 20 intermediárias, 20 difíceis com 3 etapas)
Gabaritos balanceados: 12 A, 12 B, 12 C, 12 D, 12 E (ciclo A->B->C->D->E)
Zero cifrão, zero jargão pedante, conformidade estrita de mundo fechado.
"""

import sys
import re

def create_c45_script():
    output_path = "build_his_em_c45.py"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write('''# -*- coding: utf-8 -*-
"""
Script de geração dos 60 exercícios do Capítulo 45 de História EM.
"""

def generate_exercises():
    questions = []

    # ==========================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Ciclo: A, B, C, D, E
    # ==========================================

    # Q1 -> A
    questions.append({
        "num": 1,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "transicao-teocentrismo-antropocentrismo",
        "enunciado": "A transição cultural da Idade Média para a Idade Moderna na Europa ocidental caracterizou-se pela passagem de uma visão teocêntrica para uma postura antropocêntrica. Essa mudança de mentalidade traduziu-se em:",
        "opts": {
            "a": "Colocar o ser humano, sua razão crítica, sua capacidade criadora e sua experiência terrena no centro das reflexões filosóficas e artísticas, sem necessariamente negar a fé em Deus.",
            "b": "Rejeitar integralmente a existência de qualquer divindade e fechar todas as catedrais cristãs.",
            "c": "Proibir o estudo de línguas clássicas como o latim e o grego em colégios universitários.",
            "d": "Exigir o retorno compulsório de artesãos urbanos para as obrigações servis de feudos agrários.",
            "e": "Adotar o modelo político das satrapias persas em todas as capitais do Mediterrâneo."
        },
        "gabarito": "a",
        "resolucao": "O antropocentrismo humanista valorizou as potencialidades humanas e o livre-arbítrio; longe do ateísmo moderno, tratava o homem como a obra mais perfeita criada por Deus, dotada de inteligência para decifrar a natureza."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "redescoberta-dos-classicos-greco-romanos",
        "enunciado": "O movimento humanista dos séculos XIV e XV impulsionou a redescoberta dos clássicos da Antiguidade greco-romana. Esse processo foi acelerado principalmente pelo:",
        "opts": {
            "a": "Confisco de pergaminhos religiosos por tropas mercenárias da cavalaria prussiana.",
            "b": "Afluxo de sábios, filósofos e manuscritos bizantinos para a península Itálica após a queda de Constantinopla diante dos turcos otomanos em 1453.",
            "c": "Banimento definitivo de obras escritas por Platão e Aristóteles nos mosteiros beneditinos.",
            "d": "Fechamento de rotas marítimas comerciais no mar Adriático por piratas escandinavos.",
            "e": "Decreto imperial que determinava a queima de bibliotecas com textos em língua grega."
        },
        "gabarito": "b",
        "resolucao": "A fuga de intelectuais bizantinos para cidades como Florença e Veneza levou ao Ocidente cópias originais em grego de Platão, Aristóteles e poetas clássicos, alimentando o entusiasmo pelo estudo das 'humanidades'."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "petrarca-pai-do-humanismo",
        "enunciado": "Considerado um dos fundadores do Humanismo renascentista, o poeta e intelectual italiano Francesco Petrarca notabilizou-se por:",
        "opts": {
            "a": "Construir as primeiras embarcações caravelas utilizadas nas navegações atlânticas.",
            "b": "Comandar esquadras armadas venezianas em batalhas contra cidades portuárias do Egito.",
            "c": "Resgatar textos de Cícero e Virgílio, valorizar a literatura lírica em língua vernácula e defender a busca pelo autoconhecimento e pela virtude cívica terrena.",
            "d": "Exigir a cobrança de tributos feudais em dinheiro vivo de camponeses do interior.",
            "e": "Traduzir manuais de alquimia e metalurgia pesada da Ásia Menor para o dialeto florentino."
        },
        "gabarito": "c",
        "resolucao": "Petrarca uniu o apreço pelas letras clássicas romanas à introspecção lírica em 'Cancioneiro', estabelecendo o modelo do homem culto humanista dedicado à poesia, à erudição e à virtude moral."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "peninsula-italica-berco-renascimento",
        "enunciado": "A península Itálica tornou-se o berço do Renascimento Cultural no século XIV devido a fatores históricos específicos, entre os quais se destaca:",
        "opts": {
            "a": "A presença de uma monarquia absolutista fortemente centralizada com capital na cidade de Milão.",
            "b": "O isolamento territorial completo em relação ao comércio do mar Mediterrâneo.",
            "c": "A destruição total de todas as ruínas e monumentos arquitetônicos do antigo Império Romano.",
            "d": "A intensa prosperidade mercantil e financeira de cidades-Estado autônomas (como Florença e Veneza), aliada à herança material clássica e ao patrocínio de mecenas.",
            "e": "A proibição de atividades bancárias e de empréstimos comerciais pelas corporações de ofício."
        },
        "gabarito": "d",
        "resolucao": "O comércio mediterrâneo enriqu rescentou a burguesia das cidades italianas, criando o excedente de capital necessário para financiar palácios, telas e bibliotecas sob o estímulo das ruínas romanas circundantes."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "conceito-de-mecenato",
        "enunciado": "O mecenato constituiu uma das instituições fundamentais para o florescimento artístico e intelectual do Renascimento. Essa prática consistia no:",
        "opts": {
            "a": "Confisco estatal obrigatório de obras de pintura pertencentes a famílias camponesas.",
            "b": "Treinamento militar de artesãos para atuar em guerras territoriais entre repúblicas rivais.",
            "c": "Julgamento sumário de escritores que publicassem poemas satíricos contra príncipes mercadores.",
            "d": "Fechamento de oficinas de escultura para impedir o desperdício de mármore branco de Carrara.",
            "e": "Patrocínio, proteção financeira e contratação de artistas, arquitetos e humanistas por burgueses ricos, nobres e papas, com o objetivo de obter prestígio social, poder político e legitimação pública de sua riqueza."
        },
        "gabarito": "e",
        "resolucao": "Famílias abastadas como os Médici em Florença e papas como Júlio II financiavam gênios das artes para imortalizar seus nomes, embelezar suas cidades e demonstrar riqueza e sofisticação cultural."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS504",
        "dificuldade": "basico",
        "objeto": "perspectiva-geometrica-linear",
        "enunciado": "Uma das maiores inovações técnicas desenvolvidas pelos pintores e arquitetos renascentistas nas artes visuais foi a introdução da perspectiva linear com ponto de fuga, que permitiu:",
        "opts": {
            "a": "Representar a ilusão de profundidade tridimensional e espaço real sobre uma superfície pictórica plana e bidimensional por meio de regras matemáticas e geométricas.",
            "b": "Pintar figuras humanas sem o uso de pigmentos de cor mineral ou vegetal.",
            "c": "Eliminar o contraste de sombra e luz nos retratos de cortesãos palacianos.",
            "d": "Substituir telas de tecido de linho por mosaicos bizantinos folheados a ouro maciço.",
            "e": "Proibir que personagens de textos bíblicos fossem representados em murais de igrejas."
        },
        "gabarito": "a",
        "resolucao": "Sistematizada por Brunelleschi e Alberti, a perspectiva geométrica revolucionou a pintura ocidental: através do ponto de fuga para onde convergem as linhas ortogonais, o observador enxerga profundidade e volume realistas."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS504",
        "dificuldade": "basico",
        "objeto": "realismo-anatomico-disseccao",
        "enunciado": "Em contraste com a arte medieval (que estilizava e cobria os corpos para evitar o pecado carnal), mestres renascentistas como Leonardo da Vinci e Michelangelo dedicaram-se ao estudo empírico da anatomia através de:",
        "opts": {
            "a": "Leituras litúrgicas exclusivas de manuais de oração aprovados pela cúria de Roma.",
            "b": "Dissecações clandestinas de cadáveres humanos em necrotérios e hospitais, permitindo retratar com rigor músculos, tendões, veias e proporções corporais realistas.",
            "c": "Cálculos matemáticos para determinar a velocidade de propagação do calor em fornos a lenha.",
            "d": "Pintura de armaduras metálicas que escondiam completamente as articulações dos cavaleiros.",
            "e": "Desenho de monstros imaginários extraídos de bestiários medievais franceses."
        },
        "gabarito": "b",
        "resolucao": "Leonardo e Michelangelo estudavam cadáveres para compreender o funcionamento biomecânico do corpo, permitindo esculpir e pintar nus heroicos (como o Davi) e figuras expressivas com perfeição anatômica incomparável."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS504",
        "dificuldade": "basico",
        "objeto": "leonardo-da-vinci-homem-vitruviano",
        "enunciado": "O célebre desenho 'O Homem Vitruviano' (c. 1490), acompanhado de anotações de Leonardo da Vinci, sintetiza o ideário humanista renascentista ao demonstrar que:",
        "opts": {
            "a": "Os seres humanos são criaturas imperfeitas destinadas à punição perpétua no mundo terreno.",
            "b": "A astronomia geocêntrica ptolomaica é a única teoria compatível com os ritos eclesiásticos.",
            "c": "O corpo humano proporcional e simétrico pode ser harmoniosamente inscrito em um círculo e em um quadrado, simbolizando o homem como medida de todas as coisas e elo entre a Terra e o Cosmos.",
            "d": "A geometria deve ser abandonada em benefício de narrativas alegóricas orais.",
            "e": "As obras de arquitetura de palácios reais devem evitar qualquer tipo de simetria matemática."
        },
        "gabarito": "c",
        "resolucao": "Inspirando-se no arquiteto romano Vitrúvio, Leonardo colocou o homem no centro de formas geométricas perfeitas (círculo e quadrado), corporificando o antropocentrismo e a harmonia matemática clássica."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS504",
        "dificuldade": "basico",
        "objeto": "michelangelo-capela-sistina-davi",
        "enunciado": "Escultor e pintor de força dramática monumental, Michelangelo Buonarroti imortalizou seu nome na história da arte ocidental ao criar obras-primas como:",
        "opts": {
            "a": "A torre de ferro fundido instalada nos jardins imperiais da corte de Viena.",
            "b": "O conjunto de tapeçarias medievais ilustrando a caça ao unicórnio mágico.",
            "c": "A caravela armada de canhões utilizada por navegadores genoveses no estreito de Gibraltar.",
            "d": "A escultura de mármore 'Davi' em Florença e os afrescos monumentais do teto da Capela Sistina no Vaticano (incluindo a 'Criação de Adão').",
            "e": "Os mosaicos policromáticos da basílica de Santa Sofia na cidade de Istambul."
        },
        "gabarito": "d",
        "resolucao": "Michelangelo combinou vigor anatômico e drama espiritual: seu 'Davi' em mármore é o emblema da virtude e da força cívica republicana, enquanto a abóbada da Sistina retrata a gênese bíblica com grandiosidade incomparável."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS504",
        "dificuldade": "basico",
        "objeto": "rafael-sanzio-escola-de-atenas",
        "enunciado": "No afresco 'A Escola de Atenas' (1509–1511), pintado nas salas do Vaticano, Rafael Sanzio celebrou a conciliação entre a fé cristã e a sabedoria pagã clássica ao retratar no centro da composição:",
        "opts": {
            "a": "Guerreiros vikings e generais romanos travando combates com lanças de madeira.",
            "b": "Bispos católicos queimando manuscritos filosóficos em frente a uma sinagoga.",
            "c": "Navegadores portugueses apresentando especiarias orientais ao papa de Roma.",
            "d": "Faraós egípcios inspecionando a construção de pirâmides no deserto de Gizé.",
            "e": "Platão (apontando o dedo para o céu, representando o mundo das ideias) e Aristóteles (com a mão aberta voltada para o chão, representando a ciência empírica e a observação da terra)."
        },
        "gabarito": "e",
        "resolucao": "Rafael reuniu os maiores pensadores da Antiguidade sob uma imponente arquitetura clássica: no centro, Platão e Aristóteles debatem as duas grandes vertentes do pensamento humano (o idealismo e o empirismo)."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS504",
        "dificuldade": "basico",
        "objeto": "sandro-botticelli-nascimento-de-venus",
        "enunciado": "Na obra 'O Nascimento de Vênus' (c. 1485), Sandro Botticelli rompeu com o monopólio exclusivo de temas bíblicos na pintura ao trazer para o primeiro plano:",
        "opts": {
            "a": "A mitologia pagã clássica da Grécia e Roma antigas, retratando a deusa do amor e da beleza emergindo das espumas do mar sobre uma concha, influenciado pelo neoplatonismo florentino.",
            "b": "Batalhas sangrentas de cruzados medievais contra as tropas do sultão Saladino.",
            "c": "A coroação do imperador Carlos Magno na catedral de Aachen pelo papa Leão III.",
            "d": "A peste negra dizimando os bairros populares da cidade portuária de Marselha.",
            "e": "Operários das corporações têxteis exigindo a redução de impostos alfandegários."
        },
        "gabarito": "a",
        "resolucao": "Botticelli resgatou o mito pagão de Vênus como símbolo da beleza espiritual e da pureza divina, marcando a liberdade dos artistas renascentistas sob o mecenato da corte florentina dos Médici."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "erasmo-de-roterdam-elogio-da-loucura",
        "enunciado": "Um dos principais expoentes do chamado Humanismo do Norte europeu foi Erasmo de Roterdã. Em sua famosa obra satírica 'Elogio da Loucura' (1511), o autor realizou uma crítica mordaz:",
        "opts": {
            "a": "Aos estudos astronômicos que defendiam o heliocentrismo galáctico.",
            "b": "À hipocrisia, à ignorância e à corrupção moral do clero católico, dos teólogos escolásticos e da nobreza de sua época, defendendo uma religiosidade cristã interior, depurada e tolerante.",
            "c": "Ao uso da imprensa de tipos móveis para imprimir cópias de textos bíblicos.",
            "d": "Aos navegadores que realizavam viagens mercantis para além do oceano Atlântico.",
            "e": "À utilização de instrumentos musicais de corda em celebrações comunitárias."
        },
        "gabarito": "b",
        "resolucao": "Erasmo usou a ironia e a voz da 'Loucura' para ridicularizar as superstições vazias e a corrupção do clero, influenciando os debates humanistas pré-Reforma Protestante sem romper formalmente com a Igreja."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "thomas-more-utopia",
        "enunciado": "Em 'Utopia' (1516), o humanista e estadista inglês Thomas More concebeu uma sociedade imaginária em uma ilha distante com a intenção de:",
        "opts": {
            "a": "Justificar a legalidade do tráfico de escravizados no comércio ultramarino.",
            "b": "Exaltar o absolutismo monárquico como regime político perfeito e imutável.",
            "c": "Criticar as injustiças econômicas, o cercamento dos campos na Inglaterra e a miséria camponesa, propondo uma sociedade pacífica, comunitária e sem propriedade privada.",
            "d": "Defender a guerra preventiva contra principados protestantes da Europa central.",
            "e": "Proibir o ensino de literatura e filosofia clássica em escolas de jovens nobres."
        },
        "gabarito": "c",
        "resolucao": "More criou a palavra 'Utopia' (lugar que não existe) para contrastar a ganância, a fome e a opressão dos cercamentos na Inglaterra de Henrique VIII com uma ilha ideal regida pela cooperação, tolerância e sabedoria."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS504",
        "dificuldade": "basico",
        "objeto": "imprensa-de-gutenberg-invencao-tipos-moveis",
        "enunciado": "Desenvolvida por Johannes Gutenberg por volta de 1450 na cidade de Mogúncia (Alemanha), a imprensa de tipos móveis revolucionou a história da cultura ocidental porque:",
        "opts": {
            "a": "Permitiu a impressão de fotografias a cores em alta definição sobre chapas de alumínio.",
            "b": "Obrigou os leitores a utilizarem apenas pergaminhos feitos de couro bovino curtido.",
            "c": "Proibiu que textos fossem traduzidos para idiomas vulgares como o alemão e o francês.",
            "d": "Substituiu a lenta e caríssima cópia manual dos manuscritos por tipos metálicos reutilizáveis e prensa mecânica, barateando a produção e acelerando a circulação de livros em larga escala.",
            "e": "Restringiu a difusão de novas ideias científicas aos mosteiros e conventos de freiras."
        },
        "gabarito": "d",
        "resolucao": "A prensa de tipos móveis de chumbo de Gutenberg quebrou o monopólio eclesiástico dos monges copistas: um livro que levava meses para ser copiado podia ser impresso em centenas de cópias em poucos dias."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "biblia-de-gutenberg-impacto",
        "enunciado": "A primeira grande obra impressa por Gutenberg entre 1450 e 1455 foi a chamada 'Bíblia de 42 Linhas'. O sucesso desse projeto tipográfico inicial demonstrou que:",
        "opts": {
            "a": "A língua latina seria abandonada de imediato por todos os diplomatas europeus.",
            "b": "A madeira era o único material viável para a confecção de prensas industriais de grande porte.",
            "c": "Os clérigos deixariam de exercer qualquer tipo de autoridade pastoral nas cidades.",
            "d": "O papel de celulose importado da China não possuía durabilidade para suportar a tinta a óleo.",
            "e": "A técnica de impressão mecânica alcançava uma qualidade estética comparável ou superior aos melhores códices manuscritos da época, abrindo uma nova era de difusão de textos sagrados e laicos."
        },
        "gabarito": "e",
        "resolucao": "A Bíblia de Gutenberg impressionou pela perfeição tipográfica, clareza e alinhamento geométrico, provando que a nova tecnologia era esteticamente sublime e comercialmente viável para o mundo letrado."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS504",
        "dificuldade": "basico",
        "objeto": "sfumato-e-chiaroscuro-leonardo",
        "enunciado": "Na técnica pictórica de Leonardo da Vinci, perceptível de modo magistral no retrato de 'Mona Lisa' (La Gioconda), o uso do *sfumato* (esfumaçado) consiste em:",
        "opts": {
            "a": "Transições sutis e gradativas de luz e sombra sem linhas de contorno duras ou definidas, criando um efeito de vaporosidade e mistério na expressão facial e na paisagem ao fundo.",
            "b": "Traçar contornos grossos em tinta preta ao redor de todas as figuras representadas na tela.",
            "c": "Aplicar folhas de ouro martelado sobre o fundo do quadro para refletir a luz de velas.",
            "d": "Raspar a tinta a óleo fresca com espátulas de bronze para produzir ranhuras na madeira.",
            "e": "Pintar figuras exclusivamente em tonalidades de cinza para representar a morte do corpo."
        },
        "gabarito": "a",
        "resolucao": "O *sfumato* elimina os contornos nítidos ('como fumaça que se dissolve no ar'), fundindo os cantos dos olhos e da boca com a penumbra, o que confere a Mona Lisa seu célebre sorriso enigmático e vivo."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "familia-medici-florenca-mecenas",
        "enunciado": "Governantes de fato da República de Florença durante o Renascimento, membros da família Médici (como Cosme, o Velho, e Lourenço, o Magnífico) destacaram-se como mecenas por:",
        "opts": {
            "a": "Financiar a construção de muralhas de pedra para isolar os cidadãos de outros povoados toscanos.",
            "b": "Fundar a Academia Neoplatônica florentina, encomendar esculturas e telas a mestres como Botticelli e Michelangelo e reunir uma das mais ricas bibliotecas de manuscritos da Europa.",
            "c": "Proibir que estrangeiros circulassem pelas pontes sobre o rio Arno.",
            "d": "Substituir o uso de moedas de prata por escambos de sacos de trigo.",
            "e": "Ordenar o fechamento de todas as oficinas artesanais de tecelagem de seda."
        },
        "gabarito": "b",
        "resolucao": "Os Médici usaram seu poder bancário para transformar Florença na capital cultural do Renascimento, acolhendo filósofos neoplatônicos e mantendo artistas geniais sob sua proteção palaciana."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "giovanni-pico-della-mirandola-dignidade-homem",
        "enunciado": "Em seu famoso 'Discurso sobre a Dignidade do Homem' (1486), considerado o manifesto filosófico do Renascimento, Giovanni Pico della Mirandola sustentou a tese de que o ser humano é extraordinário porque:",
        "opts": {
            "a": "Nasce com um destino biológico fixo e imutável que deve ser aceito sem questionamentos.",
            "b": "Possui autorização divina para escravizar outros povos sem restrições legais.",
            "c": "Foi dotado pelo Criador de livre-arbítrio absoluto, não tendo lugar predeterminado no cosmos e podendo, por suas próprias escolhas, decair ao nível dos animais ou elevar-se ao nível dos anjos.",
            "d": "Deve renunciar à filosofia racional em proveito exclusivo de cerimônias monásticas medievais.",
            "e": "Tem a obrigação de destruir todas as esculturas e templos da época pagã."
        },
        "gabarito": "c",
        "resolucao": "Pico della Mirandola colocou a liberdade de escolha no ápice da condição humana: o homem é artífice de seu próprio destino, capaz de esculpir a si mesmo pela inteligência, virtude e conhecimento."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS504",
        "dificuldade": "basico",
        "objeto": "filippo-brunelleschi-cupula-florenca",
        "enunciado": "A construção da colossal cúpula da Catedral de Santa Maria del Fiore, em Florença, concluída na primeira metade do século XV pelo arquiteto Filippo Brunelleschi, tornou-se um triunfo da engenharia moderna por:",
        "opts": {
            "a": "Utilizar suportes de aço importados das oficinas siderúrgicas da Grã-Bretanha.",
            "b": "Copiar sem alterações o método construtivo de mesquitas do Império Otomano.",
            "c": "Ser erguida inteiramente com colunas de madeira esculpidas em florestas escandinavas.",
            "d": "Resolver o vão octogonal gigantesco sem usar cimbres ou andaimes de madeira apoiados no solo, criando uma engenhosa cúpula dupla autoportante com tijolos em espinha de peixe e guindastes inovadores.",
            "e": "Demolir os alicerces góticos para construir uma pirâmide funerária no centro da cidade."
        },
        "gabarito": "d",
        "resolucao": "Brunelleschi inventou máquinas elevatórias revolucionárias e uma estrutura autoportante de casca dupla que desafiou a gravidade, inaugurando a arquitetura renascentista baseada na matemática e na engenharia civil clássica."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "difusao-ideias-renascimento-e-reforma",
        "enunciado": "A expansão da imprensa tipográfica a partir de meados do século XV teve como desdobramento histórico decisivo para a Europa ocidental:",
        "opts": {
            "a": "O fortalecimento definitivo do monopólio dos copistas em todos os reinos feudais.",
            "b": "O desaparecimento da alfabetização nas camadas médias urbanas das cidades costeiras.",
            "c": "O encerramento de todas as feiras de negócios de livros em cidades da Alemanha e da Suíça.",
            "d": "A proibição de publicação de cartas de navegação e relatos de viagens marítimas.",
            "e": "A rápida difusão de críticas aos abusos da Igreja de Roma, permitindo a circulação veloz das teses humanistas e das ideias protestantes de Martinho Lutero nas décadas seguintes."
        },
        "gabarito": "e",
        "resolucao": "Sem a prensa de tipos móveis, as 95 Teses de Lutero e os textos humanistas teriam ficado restritos a debates acadêmicos locais; a imprensa permitiu que milhares de panfletos fossem lidos em toda a Europa em poucas semanas."
    })

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Ciclo: A, B, C, D, E
    # ==========================================

    # Q21 -> A
    questions.append({
        "num": 21,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "individualismo-e-renascimento-moral-burguesa",
        "enunciado": "O conceito de 'individualismo', que ganhou destaque durante o Renascimento Cultural nos centros urbanos europeus, manifestou-se na vida social e material através:",
        "opts": {
            "a": "Da valorização da autoria individual de obras de arte e invenções (com artistas assinando suas telas e esculturas), do orgulho pelos feitos biográficos e da legitimação do sucesso econômico conquistado pelo próprio talento.",
            "b": "Da renúncia obrigatória a bens materiais e da entrega compulsória de propriedades privadas a conventos.",
            "c": "Da proibição do uso de espelhos de vidro e de retratos familiares em residências de mercadores.",
            "d": "Do retorno irrestrito ao sistema coletivista aldeão dos primeiros séculos da Idade Média feudal.",
            "e": "Da imposição de vestimentas idênticas para todos os cidadãos das repúblicas da península Itálica."
        },
        "gabarito": "a",
        "resolucao": "Enquanto o artesão medieval permanecia anônimo sob o manto das corporações, o Renascimento celebrou o indivíduo genial: o artista passou a assinar suas criações, autorretratar-se e reivindicar glória secular terrena."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "boccaccio-decameron-peste-e-cotidiano",
        "enunciado": "Escrito durante a crise sanitária e moral da Peste Negra de 1348 em Florença, o livro 'Decameron', de Giovanni Boccaccio, representou um marco da narrativa humanista ao:",
        "opts": {
            "a": "Condenar qualquer tentativa de tratamento médico em benefício de procissões penitentes de flagelo corporal.",
            "b": "Reunir cem contos contados por dez jovens que se refugiam em uma vila campestre, retratando o amor terreno, a astúcia humana, a sensualidade e o humor em prosa cotidiana desvinculada de dogmas teológicos rígidos.",
            "c": "Propor a destruição das vinhas e olivais da Toscana para impedir a proliferação de roedores.",
            "d": "Exigir o confinamento perpétuo de mulheres em claustros monásticos sem contato com o mundo externo.",
            "e": "Defender que a peste havia sido causada por feitiços lançados por navegadores do mar Báltico."
        },
        "gabarito": "b",
        "resolucao": "Boccaccio celebrou a vida diante da morte: seus personagens usam a inteligência, a picardia e a sensualidade para escapar da dor da peste, retratando a comédia humana realista em substituição às tragédias teológicas medievais."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS504",
        "dificuldade": "intermediario",
        "objeto": "ultima-ceia-leonardo-perspectiva-geometria",
        "enunciado": "No mural 'A Última Ceia' (1495–1498), pintado no refeitório do convento de Santa Maria delle Grazie em Milão, Leonardo da Vinci aplicou com maestria as leis da perspectiva linear fazendo com que:",
        "opts": {
            "a": "Todos os apóstolos ficassem de costas para o público para ocultar suas reações emocionais.",
            "b": "O cenário de fundo fosse inteiramente coberto por folhas de ouro sem profundidade espacial.",
            "c": "Todas as linhas de fuga da arquitetura convergissem com rigor matemático diretamente para a cabeça de Jesus Cristo, combinando a centralidade simbólica espiritual com o foco geométrico da composição.",
            "d": "A mesa de refeição aparecesse suspensa no ar sem pontos de apoio no solo da sala.",
            "e": "A figura de Judas Iscariotes fosse retratada três vezes maior do que todas as demais personagens."
        },
        "gabarito": "c",
        "resolucao": "Leonardo fundiu matemática e teologia: ao colocar o ponto de fuga exatamente na fronte de Cristo, a própria arquitetura do salão guia o olhar do observador para o centro divino e dramático da cena."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "renascimento-cientifico-andreas-vesalius",
        "enunciado": "A revolução nas ciências biológicas durante o Renascimento teve como um de seus ápices a publicação da obra 'De Humani Corporis Fabrica' (1543), de Andreas Vesalius. O impacto inovador desse estudo anatômico residiu em:",
        "opts": {
            "a": "Copiar sem alterações os ensinamentos da medicina tradicional egípcia dos tempos dos faraós.",
            "b": "Reafirmar que a circulação sanguínea dependia da influência direta das constelações astrológicas.",
            "c": "Proibir que médicos utilizassem ilustrações visuais em livros didáticos de universidades.",
            "d": "Corrigir os erros milenares dos tratados de Galeno (que dissecava apenas macacos e porcos), baseando suas conclusões em observações empíricas e dissecações minuciosas de corpos humanos.",
            "e": "Determinar que o tratamento de febres fosse realizado unicamente por meio de sangrias com sanguessugas."
        },
        "gabarito": "d",
        "resolucao": "Vesalius inaugurou a moderna anatomia científica ao romper com a autoridade cega da escolástica e de Galeno, mostrando que o conhecimento do corpo humano devia derivar da observação ocular empírica direta."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS504",
        "dificuldade": "intermediario",
        "objeto": "michelangelo-pieta-beleza-e-harmonia",
        "enunciado": "Na célebre escultura 'Pietà' (1499), esculpida em mármore de Carrara quando o artista tinha apenas 24 anos, Michelangelo Buonarroti surpreendeu a corte papal ao retratar a Virgem Maria com um rosto jovem e sereno amparando o corpo de Jesus morto. Essa escolha estética expressava:",
        "opts": {
            "a": "A adesão ingênua ao estilo gótico medieval de representação de figuras humanas.",
            "b": "A recusa em utilizar ferramentas de ferro e cinzéis no corte de blocos de mármore.",
            "c": "A vontade de afastar os fiéis das igrejas através de representações de feiura e dor desmedida.",
            "d": "A exigência de que todas as esculturas sacras fossem cobertas com tecidos de lã grossa.",
            "e": "O ideal neoplatônico de que a pureza moral e a divindade interna se manifestam visivelmente na harmonia física, na juventude atemporal e na beleza sublime da forma artística."
        },
        "gabarito": "e",
        "resolucao": "Questionado sobre a juventude da Virgem, Michelangelo respondeu que pessoas puras conservam a juventude; a obra traduz o neoplatonismo renascentista, onde a beleza física é o reflexo terreno da perfeição divina."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "nicolau-maquiavel-o-principe-realismo-politico",
        "enunciado": "Em 'O Príncipe' (escrito em 1513 e publicado postumamente em 1532), o florentino Nicolau Maquiavel fundou a moderna Ciência Política ao promover uma ruptura com a moral medieval cristã, sustentando que:",
        "opts": {
            "a": "A política possui autonomia em relação à moral e à religião, devendo o governante guiar-se pela *verità effettuale* (a realidade das coisas como elas são e não como deveriam ser) para conquistar e manter o poder e a segurança do Estado.",
            "b": "O príncipe deve sempre subordinar suas ações às decisões de concílios eclesiásticos de bispos.",
            "c": "A virtude do governante consiste em doar todas as rendas públicas aos pobres sem cobrar impostos.",
            "d": "As repúblicas antigas eram modelos primitivos que não mereciam ser estudados pelos diplomatas modernos.",
            "e": "A força militar é dispensável para a soberania caso o governante componha poemas amorosos."
        },
        "gabarito": "a",
        "resolucao": "Maquiavel dessacralizou o poder: separou a ética privada da razão de Estado, ensinando que a política é um jogo de forças no qual o príncipe precisa articular *virtù* (capacidade e destreza) e *fortuna* (circunstância)."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS504",
        "dificuldade": "intermediario",
        "objeto": "escola-flamenga-jan-van-eyck-tinta-a-oleo",
        "enunciado": "No norte da Europa, o Renascimento flamengo (em cidades prósperas como Bruges e Gante) distinguiu-se do renascimento italiano pelo aperfeiçoamento da pintura a óleo. O mestre Jan van Eyck (como em 'O Casal Arnolfini', 1434) notabilizou-se por:",
        "opts": {
            "a": "Pintar figuras colossais desprovidas de qualquer detalhe de vestimenta ou mobília.",
            "b": "Utilizar camadas sobrepostas de óleo translúcido (veladuras) para captar minuciosamente texturas de tecidos, reflexos de luz em metais e espelhos e o detalhamento do interior doméstico burguês.",
            "c": "Proibir que comerciantes de lã contratassem retratos de casamento em suas residências.",
            "d": "Recusar a perspectiva linear e adotar exclusivamente o fundo dourado da tradição medieval.",
            "e": "Pintar apenas paisagens marinhas sem a presença de personagens humanas vivas."
        },
        "gabarito": "b",
        "resolucao": "A técnica flamenga a óleo permitia secagem lenta e detalhes microscópicos: no espelho convexo do fundo do retrato de Arnolfini, Van Eyck pintou o reflexo diminuto das testemunhas e de si mesmo, com minúcia assombrosa."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "heliocentrismo-copernico-revolucao-astronomica",
        "enunciado": "Publicado em 1543, o tratado 'De Revolutionibus Orbium Coelestium', do astrônomo polonês Nicolau Copérnico, iniciou a Revolução Científica moderna ao propor o modelo heliocêntrico, que desafiava a cosmologia medieval geocêntrica afirmando que:",
        "opts": {
            "a": "A Terra é um disco plano sustentado por colunas de basalto sob o oceano primordial.",
            "b": "O planeta Marte realiza órbitas em formato de espirais quadradas ao redor da Lua.",
            "c": "O Sol ocupa o centro do sistema e a Terra é apenas mais um planeta que gira em torno dele e em torno de seu próprio eixo, rompendo com o geocentrismo de Aristóteles e Ptolomeu defendido pela Igreja.",
            "d": "O universo possui fronteiras materiais fechadas por esferas de cristal impenetráveis.",
            "e": "As marés oceânicas são provocadas por ventos subterrâneos emanados de vulcões inativos."
        },
        "gabarito": "c",
        "resolucao": "Copérnico desferiu um abalo cósmico: tirou a Terra do centro do Universo físico, inaugurando a cosmologia moderna desenvolvida posteriormente por Galileu, Kepler e Newton."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS504",
        "dificuldade": "intermediario",
        "objeto": "albrecht-durer-gravuras-e-humanismo-alemao",
        "enunciado": "Considerado o maior artista do Renascimento alemão, Albrecht Dürer aliou o rigor técnico das gravuras em madeira (xilogravura) e metal (calcografia) às teorias italianas de perspectiva e proporção, destacando-se por:",
        "opts": {
            "a": "Proibir que suas ilustrações fossem reproduzidas em oficinas de tipografia de Nuremberg.",
            "b": "Queimar seus próprios autorretratos por considerá-los atos de pecado e heresia moral.",
            "c": "Dedicar-se exclusivamente ao fabrico de tapeçarias de caça encomendadas por bispos católicos.",
            "d": "Criar obras magistrais como 'Melancolia I' e o 'Cavaleiro, a Morte e o Diabo', popularizando a arte renascentista por meio da impressão de gravuras acessíveis a um público amplo em toda a Europa.",
            "e": "Recusar o estudo de plantas e animais para desenhar apenas instrumentos militares de cerco."
        },
        "gabarito": "d",
        "resolucao": "Dürer foi um mestre da gravura: como as estampas podiam ser impressas em grande tiragem e circular facilmente pelas rotas mercantis, ele levou o espírito renascentista para toda a Europa central e do norte."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "francois-rabelais-gargantua-pantagruel-humanismo",
        "enunciado": "Nas obras 'Gargântua' e 'Pantagruel' (século XVI), o escritor e médico humanista francês François Rabelais utiliza o riso carnavalesco, a paródia satírica e o apetite voraz de gigantes para criticar:",
        "opts": {
            "a": "As viagens de exploração marítima realizadas por caravelas na costa ocidental africana.",
            "b": "O uso de instrumentos astronômicos para a medição da longitude marítima.",
            "c": "A fundação de companhias comerciais privadas para o comércio de grãos na Ásia.",
            "d": "A introdução de novos métodos agrícolas de drenagem de pântanos na bacia do rio Sena.",
            "e": "A escolástica medieval pedante, o ascetismo hipócrita dos monges e a repressão do corpo, propondo na célebre Abadia de Thélème a máxima humanista: 'Faze o que tu queres'."
        },
        "gabarito": "e",
        "resolucao": "Rabelais usou o riso popular e o grotesco para explodir a rigidez medieval: na Abadia de Thélème, homens e mulheres livres guiam-se pela razão, pelo prazer e pela virtude, sem proibições ascéticas."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "mulheres-no-renascimento-artemisia-gentileschi-precursores",
        "enunciado": "Embora o Renascimento tenha sido um movimento amplamente dominado por homens nos espaços públicos e acadêmicos, estudos historiográficos recentes resgatam a presença de mulheres que superaram as barreiras de gênero, tais como:",
        "opts": {
            "a": "Pintoras como Sofonisba Anguissola e Artemisia Gentileschi e humanistas como Laura Cereta, que reivindicaram a instrução intelectual feminina e demonstraram altíssimo talento artístico em cortes e ateliês europeus.",
            "b": "Comandantes militares que lideraram batalhões armados de infantaria na Batalha de Lepanto.",
            "c": "Navegadoras profissionais que capitanearam frotas navais na travessia do Cabo das Tormentas.",
            "d": "Cardeais que votaram no conclave papal para a eleição dos pontífices da corte de Roma.",
            "e": "Engenheiras que projetaram a cúpula da Basílica de São Pedro sem a participação de homens."
        },
        "gabarito": "a",
        "resolucao": "Artistas como Sofonisba e Artemisia desafiaram as convenções patriarcais da época: pintaram obras extraordinárias e provaram que a capacidade criadora e intelectual não dependia do sexo."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS504",
        "dificuldade": "intermediario",
        "objeto": "renascimento-teatro-elizabethano-shakespeare",
        "enunciado": "Na Inglaterra renascentista do final do século XVI e início do XVII (a era elizabethana), o teatro popular atingiu seu ápice com a dramaturgia de William Shakespeare, que se caracterizou por:",
        "opts": {
            "a": "Reproduzir mecanicamente as tragédias gregas antigas sem alterar versos ou enredos.",
            "b": "Mergulhar nas contradições psicológicas universais da alma humana (ambição em Macbeth, ciúme em Otelo, dúvida existencial em Hamlet e tirania do poder em Ricardo III), dialogando tanto com a corte quanto com o povo comum no The Globe.",
            "c": "Proibir que atores encenassem papéis dramáticos sem autorização prévia da rainha da Escócia.",
            "d": "Excluir personagens cômicos e plebeus de peças voltadas para o público londrino.",
            "e": "Encenar exclusivamente autos sacramentais de exaltação a santos da Igreja de Roma."
        },
        "gabarito": "b",
        "resolucao": "Shakespeare é o ápice do humanismo trágico: seus dramas não são controlados pelo destino cego ou pela vontade divina medieval, mas pelas paixões, fraquezas, dilemas morais e ambições do próprio ser humano."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "michel-de-montaigne-ensaios-cetisismo",
        "enunciado": "O filósofo e escritor francês Michel de Montaigne (1533–1592) criou um novo gênero literário e filosófico com seus 'Ensaios'. A atitude humanista de Montaigne distinguia-se pelo:",
        "opts": {
            "a": "Fanatismo dogmático e pela defesa intransigente de guerras de religião entre católicos e protestantes.",
            "b": "Apoio irrestrito à censura estatal sobre quaisquer publicações poéticas em Paris.",
            "c": "Ceticismo tolerante e pela célebre interrogação 'Que sais-je?' (O que sei eu?), desconfiando de verdades absolutas e criticando o etnocentrismo europeu em relação aos povos indígenas das Américas no ensaio 'Dos Canibais'.",
            "d": "Elogio entusiástico à caça às bruxas promovida por tribunais civis em aldeias rurais.",
            "e": "Defesa da expulsão compulsória de comerciantes estrangeiros dos mercados do interior da França."
        },
        "gabarito": "c",
        "resolucao": "Em 'Dos Canibais', Montaigne comparou a antropofagia ritual indígena com as torturas bárbaras cometidas pelos europeus nas guerras religiosas, concluindo que bárbaro era o preconceito dos que julgavam os outros inferiores."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS504",
        "dificuldade": "intermediario",
        "objeto": "cidade-ideal-urbanismo-renascentista",
        "enunciado": "Os arquitetos e teóricos do Renascimento (como Leon Battista Alberti e Filarete com a cidade ideal de 'Sforzinda') projetaram planos urbanísticos que refletiam a nova mentalidade moderna através de:",
        "opts": {
            "a": "Ruas estreitas, tortuosas e escuras sem calçamento para dificultar a circulação de pedestres.",
            "b": "Muros fortificados circundando exclusivamente mosteiros fechados à visitação pública.",
            "c": "Construção de fossos com água estagnada ao redor de bairros onde residiam artesãos.",
            "d": "Cidades planejadas com base em traçados geométricos regulares, praças abertas harmoniosas, simetria radial, ventilação e racionalidade funcional inspirada nas proporções clássicas.",
            "e": "Proibição da instalação de chafarizes ou fontes de água potável em espaços cívicos."
        },
        "gabarito": "d",
        "resolucao": "O urbanismo renascentista substituiu o labirinto caótico medieval pela ordem geométrica: a cidade ideal devia ser bela, arejada, simétrica e funcional, expressando no espaço público a racionalidade humana."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "luis-de-camoes-os-lusiadas-renascimento-portugues",
        "enunciado": "No contexto da expansão ultramarina ibérica, a epopeia 'Os Lusíadas' (1572), de Luís Vaz de Camões, constitui a obra máxima do Renascimento português ao:",
        "opts": {
            "a": "Condenar as navegações atlânticas como atos de pecado mortal contra as leis de Deus.",
            "b": "Narrar a história militar da Inglaterra em versos de tragédia grega antiga.",
            "c": "Propor o retorno pacífico de marinheiros europeus para trabalhos camponeses nas serras.",
            "d": "Criticar o uso de astrolábios e bússolas nas rotas do oceano Índico.",
            "e": "Celebrar em oitava rima clássica a façanha náutica da viagem de Vasco da Gama às Índias, combinando elementos da mitologia greco-romana pagã à fé cristã e exaltando o heroísmo e a audácia do homem moderno."
        },
        "gabarito": "e",
        "resolucao": "Camões fundiu a métrica clássica renascentista à epopeia real das navegações: os navegadores portugueses enfrentam deuses do Olimpo e tempestades oceânicas, superando os heróis da Ilíada e da Odisseia."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "crise-do-renascimento-italiano-invasoes",
        "enunciado": "O declínio político e econômico do Renascimento Cultural nas cidades da península Itálica a partir de meados do século XVI decorreu principalmente de:",
        "opts": {
            "a": "As invasões armadas de potências estrangeiras (Guerras Italianas entre França e Espanha), o Saque de Roma por tropas imperiais em 1527 e o deslocamento das rotas comerciais do Mediterrâneo para o Atlântico com a expansão marítima.",
            "b": "A recusa de pintores e escultores em aceitar pagamentos em moedas de ouro nos ateliês.",
            "c": "A proibição do mecenato por parte de comerciantes de lã da cidade de Florença.",
            "d": "A conversão compulsória de todas as cidades italianas ao calvinismo suíço.",
            "e": "O congelamento das águas dos canais de Veneza provocado por invernos polares."
        },
        "gabarito": "a",
        "resolucao": "A descoberta do caminho marítimo para as Índias e a colonização das Américas deslocaram o eixo econômico mundial para o Atlântico (Lisboa, Sevilha, Antuérpia), esvaziando o comércio italiano, enquanto guerras sangrentas devastavam a península."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS504",
        "dificuldade": "intermediario",
        "objeto": "manierismo-transicao-crise-renascentista",
        "enunciado": "Na segunda metade do século XVI, a harmonia e o equilíbrio matematicamente perfeitos do Alto Renascimento deram lugar a um novo estilo artístico conhecido como 'Manierismo', caracterizado por:",
        "opts": {
            "a": "Retornar estritamente aos mosaicos planos e dourados da Idade Média oriental.",
            "b": "Figuras com corpos alongados em poses contorcidas e serpentinadas, perspectivas instáveis, iluminação dramática e tensão emocional, expressando a crise de certezas da época.",
            "c": "Pintura de armas de fogo e canhões navais em todas as telas de igrejas paroquiais.",
            "d": "Exclusão total de temas religiosos em proveito exclusivo de retratos de camponeses.",
            "e": "Construção de edifícios sem janelas ou portas na cidade de Roma."
        },
        "gabarito": "b",
        "resolucao": "Mestres como Tintoretto, El Greco e Parmigianino expressaram a angústia da quebra da unidade cristã: romperam com a harmonia de Rafael, distorcendo proporções e perspectivas em composições dramáticas que antecederam o Barroco."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "index-librorum-prohibitorum-e-censura",
        "enunciado": "Como parte da reação da Igreja Católica no contexto da Contrarreforma e do Concílio de Trento (1545–1563), a instituição do *Index Librorum Prohibitorum* (Índice de Livros Proibidos) visava conter o avanço do Renascimento e do Humanismo ao:",
        "opts": {
            "a": "Obrigar que todos os livros didáticos fossem impressos na cidade de Veneza.",
            "b": "Proibir que manuscritos clássicos fossem traduzidos para a língua hebraica.",
            "c": "Censurar, apreender e queimar obras consideradas heréticas ou perigosas para a doutrina da fé, incluindo escritos de Copérnico, Maquiavel, Erasmo de Roterdã e teólogos protestantes.",
            "d": "Exigir que tipógrafos fossem nomeados exclusivamente por conselhos de nobres alemães.",
            "e": "Impedir a impressão de mapas marítimos utilizados por pilotos da armada espanhola."
        },
        "gabarito": "c",
        "resolucao": "O Santo Ofício e o *Index* criaram uma muralha de censura sobre a circulação do pensamento moderno nos países católicos, perseguindo cientistas e humanistas que desafiassem os dogmas tradicionais."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "miguel-de-cervantes-dom-quixote-satira-cavalaria",
        "enunciado": "No romance 'Dom Quixote de la Mancha' (1605–1615), o escritor espanhol Miguel de Cervantes utiliza a trajetória cômica e comovente do fidalgo enlouquecido pelas novelas de cavalaria medieval para:",
        "opts": {
            "a": "Defender a invasão imediata de portos da costa francesa por tropas de cavaleiros armados.",
            "b": "Celebrar a Inquisição espanhola como a instituição mais justa da monarquia dos Habsburgos.",
            "c": "Propor o fechamento de todas as universidades e colégios de ensino secundário da Andaluzia.",
            "d": "Ironizar o anacronismo e a ilusão das glórias feudais e cavalheirescas em um mundo já dominado pela modernidade mercantil, confrontando o idealismo de Quixote com o pragmatismo realista de Sancho Pança.",
            "e": "Exigir que todos os moinhos de vento fossem convertidos em fortificações militares de fronteira."
        },
        "gabarito": "d",
        "resolucao": "Cervantes inventou o romance moderno ao confrontar o delírio medieval de Quixote com a realidade prosaica do capitalismo emergente: lutar contra moinhos de vento personifica o herói fora de seu tempo histórico."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "dimensao-de-classe-do-renascimento",
        "enunciado": "Ao analisar a difusão social do Renascimento Cultural, historiadores contemporâneos (como Peter Burke e Jean Delumeau) ressaltam que o movimento:",
        "opts": {
            "a": "Atingiu de imediato todas as camadas pobres de camponeses da Europa ocidental.",
            "b": "Extinguiu a miséria e a fome em todas as províncias rurais da península Itálica.",
            "c": "Foi financiado exclusivamente com doações arrecadadas entre operários fabris.",
            "d": "Promoveu a igualdade salarial entre servos da gleba e banqueiros de grandes capitais.",
            "e": "Foi um fenômeno predominantemente urbano e elitista, restrito a uma minoria culta de humanistas, aristocratas, ricos mecenas burgueses e altos clérigos, enquanto a imensa maioria camponesa continuou analfabeta e imersa na cultura tradicional oral."
        },
        "gabarito": "e",
        "resolucao": "O Renascimento não foi democrático: suas ideias circulavam em palácios, academias e ateliês de luxo; para mais de 80% da população europeia (camponeses analfabetos), o cotidiano continuou regido por ciclos agrários e superstições."
    })

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Ciclo: A, B, C, D, E
    # Com 3 Etapas (- **Etapa 1:**, - **Etapa 2:**, - **Etapa 3:**)
    # ==========================================

    # Q41 -> A
    questions.append({
        "num": 41,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "analise-filosofica-pico-della-mirandola-livre-arbitrio",
        "enunciado": "Considere o seguinte trecho do 'Discurso sobre a Dignidade do Homem' (1486), de Pico della Mirandola:\\n\\n'Deus disse ao Homem: 'Não te dei, ó Adão, nem um lugar determinado, nem um aspecto próprio, nem um dom particular, para que o lugar, o aspecto e os dons que tu desejares, tu os tenhas e possuas segundo a tua própria vontade e o teu próprio juízo. A natureza dos outros seres é circunscrita por leis prescritas por Mim; tu, porém, sem ser limitado por nenhuma barreira, de acordo com o teu livre-arbítrio, determinarás a tua própria natureza.''\\n\\nA análise histórica desse documento revela que o humanismo renascentista:",
        "opts": {
            "a": "Promoveu uma ruptura radical com a cosmologia e a moralidade feudais que concebiam a ordem social como estática e predestinada, afirmando a dignidade humana como capacidade autônoma de autodeterminação, autoconstrução moral e conhecimento livre da natureza.",
            "b": "Defendeu a subordinação cega da inteligência humana aos dogmas da escolástica medieval tradicional.",
            "c": "Pregou a eliminação física de todas as autoridades clericais para fundar uma república laica na península Itálica.",
            "d": "Considerou o ser humano a mais frágil e desprezível das criaturas divinas, incapaz de qualquer progresso intelectual.",
            "e": "Sustentou que a posição social de cada indivíduo era biologicamente predeterminada no momento do nascimento."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar o núcleo da tese de Pico della Mirandola: ao contrário dos animais e dos anjos (que têm naturezas fixas prescritas por Deus), o ser humano foi criado 'aberto e maleável', dotado da faculdade sublime do livre-arbítrio.",
            "Contextualizar a ruptura com a Idade Média: na ordem feudal, a posição do nobre, do servo e do clérigo era considerada sagrada e imutável; Pico desloca o homem para o papel de artesão e autor de si mesmo.",
            "Concluir que o texto é o manifesto fundador da dignidade e da liberdade humana que alimentou a modernidade ocidental, validando a alternativa A."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "maquiavel-moral-e-politica-razao-de-estado",
        "enunciado": "Em 'O Príncipe' (1513), Nicolau Maquiavel afirma:\\n\\n'Muitos imaginaram repúblicas e principados que nunca foram vistos nem conhecidos na realidade. Há tanta distância entre como se vive e como se deveria viver que aquele que abandona o que se faz pelo que deveria ser feito caminha para a própria ruína. O príncipe prudente deve saber usar tanto a lei, que é própria dos homens, quanto a força, que é própria dos animais: deve ser tanto leão quanto raposa.'\\n\\nDo ponto de vista da teoria política moderna, a grande novidade conceitual maquiaveliana residiu em:",
        "opts": {
            "a": "Defender que o poder do soberano emana diretamente da sagração papal realizada em basílicas romanas.",
            "b": "Fundar o realismo político, dissociando a análise do poder das prescrições morais ou teológicas abstratas e compreendendo a política como uma esfera autônoma regida pela correlação concreta de forças e pela eficácia da ação estatal (*verità effettuale*).",
            "c": "Propor o retorno à democracia ateniense pura com o banimento de exércitos permanentes de infantaria.",
            "d": "Exigir que todos os conselheiros do governante sejam monges juramentados por ordens mendicantes.",
            "e": "Afirmar que a mentira e a dissimulação enfraquecem fatalmente qualquer administração de bens públicos."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Examinar a tradição política medieval anterior (os manuais 'Espelhos de Príncipes'): eles ensinavam que o rei devia ser piedoso, caridoso e justo para alcançar o céu e ser amado por Deus.",
            "Compreender a virada realista de Maquiavel: ele rejeita utopias morais; na política real, quem finge bondade cercado de homens cruéis é destruído; por isso, o príncipe precisa ter a esperteza da raposa e a força do leão.",
            "Concluir que Maquiavel inaugurou a ciência política moderna como estudo objetivo das dinâmicas do poder de Estado, confirmando a alternativa B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS504",
        "dificuldade": "dificil",
        "objeto": "perspectiva-brunelleschi-alberti-geometria-espacial",
        "enunciado": "A descoberta da perspectiva linear geométrica por Filippo Brunelleschi e sua formalização matemática por Leon Battista Alberti no tratado 'De Pictura' (1435) representaram mais do que um avanço técnico de ateliê. Essa conquista implicou uma revolução epistemológica na cultura ocidental porque:",
        "opts": {
            "a": "Proibiu que pintores retratassem horizontes abertos ou paisagens marinhas em afrescos murais.",
            "b": "Determinou que a beleza artística deveria subordinar-se unicamente ao tamanho das folhas de pergaminho.",
            "c": "Submeteu o espaço físico e a visão humana a uma ordem matemática racional, secularizando a representação do mundo e colocando o olho do observador humano no vértice ordenador de toda a realidade visível.",
            "d": "Exigiu a demolição de catedrais góticas que não possuíssem formato cúbico perfeito em seus alicerces.",
            "e": "Restringiu o uso de cores brilhantes a retratos encomendados por imperadores estrangeiros."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar o espaço na arte medieval: os personagens eram pintados com tamanhos proporcionais à sua santidade religiosa (perspectiva hierárquica; Jesus gigante, santos médios, devotos minúsculos), sem profundidade realista.",
            "Compreender a perspectiva albertiana: as regras da geometria projetiva colocam o ponto de fuga na linha do horizonte, transformando a pintura em uma 'janela aberta para o mundo' racionalmente mensurável pelo olho humano.",
            "Concluir que a perspectiva expressa visualmente o racionalismo e o antropocentrismo renascentistas, atestando a alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS504",
        "dificuldade": "dificil",
        "objeto": "leonardo-da-vinci-polimatismo-metodo-empirico",
        "enunciado": "Leonardo da Vinci (1452–1519) personificou de forma incomparável o ideal do 'Homem Universal' (polímata) do Renascimento. Em seus extensos cadernos de anotações (códices), Leonardo defendia um método de conhecimento que se caracterizava por:",
        "opts": {
            "a": "Aceitar de forma dogmática e inquestionável todas as sentenças dos teólogos escolásticos da Universidade de Paris.",
            "b": "Dedicar-se exclusivamente a especulações místicas sobre a influência das pedras preciosas no destino humano.",
            "c": "Recusar a observação da natureza para basear seus inventos apenas em tradições orais medievais.",
            "d": "Aliar a observação empírica direta e minuciosa dos fenômenos naturais (água, aves, anatomia, plantas) ao desenho analítico e à experimentação prática, antecipando o método científico indutivo moderno.",
            "e": "Proibir que seus alunos construíssem protótipos de máquinas voadoras ou bombas d'água."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Examinar a postura intelectual de Leonardo: chamava a si mesmo de 'discípulo da experiência' (*omo sanza lettere*), pois não dominava o latim erudito dos clérigos e zombava de quem citava livros em vez de consultar a natureza.",
            "Analisar a fusão entre arte e ciência em sua obra: para desenhar rostos, músculos ou a água turbulenta, dissecava cadáveres, estudava a mecânica dos fluidos e construía modelos práticos de engenharia.",
            "Concluir que Leonardo antecipou o espírito experimental e a investigação indutiva da ciência moderna, confirmando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "imprensa-gutenberg-revolucao-do-saber-eisenstein",
        "enunciado": "Em seu estudo clássico 'A Revolução da Imprensa na Idade Moderna', a historiadora Elizabeth Eisenstein demonstra que o impacto da tipografia de tipos móveis foi muito além da rapidez quantitativa de cópias, provocando uma mutação qualitativa no saber ocidental ao:",
        "opts": {
            "a": "Eliminar de forma permanente todos os conflitos armados entre monarquias da Europa central.",
            "b": "Provocar o esquecimento de todas as teorias científicas formuladas na Antiguidade clássica.",
            "c": "Concentrar a propriedade de oficinas gráficas sob o controle exclusivo de mosteiros beneditinos.",
            "d": "Restringir o acesso a romances de cavalaria a funcionários togados de tribunais reais.",
            "e": "Permitir a padronização textual de edições, a preservação cumulativa do conhecimento contra perdas acidentais de manuscritos, a comparação crítica simultânea de diferentes fontes e o nascimento da opinião pública e da ciência cumulativa moderna."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Analisar a fragilidade do manuscrito medieval: cada cópia manual acumulava novos erros de copistas, livros únicos desapareciam em incêndios e era quase impossível comparar edições distintas.",
            "Compreender os efeitos da tipografia mapeados por Eisenstein: a padronização exata de tabelas astronômicas, diagramas anatômicos e textos legais permitiu a cientistas de países distantes revisar e acumular descobertas de forma coletiva.",
            "Deduzir que a imprensa criou a infraestrutura material que tornou viáveis a Revolução Científica e a esfera pública democrática moderna, atestando a alternativa E."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "neoplatonismo-ficino-poliziano-medici",
        "enunciado": "A fundação da Academia Platônica de Florença, patrocinada por Cosme de Médici e dirigida pelo filósofo Marsilio Ficino na segunda metade do século XV, foi fundamental para o ideário renascentista porque promoveu:",
        "opts": {
            "a": "A síntese neoplatônica entre a filosofia pagã de Platão e a teologia cristã, concebendo o amor, a beleza física e a contemplação estética das artes como caminhos divinos de elevação da alma humana em direção a Deus.",
            "b": "O banimento sumário de todas as obras de poesia que utilizassem rimas em língua vernácula.",
            "c": "A destruição de todas as cópias da Bíblia sagrada que contivessem ilustrações de santos.",
            "d": "A exigência de que todos os filósofos se alistassem na cavalaria militar dos duques de Milão.",
            "e": "A submissão obrigatória de teses humanistas a tribunais de inquisidores dominicanos da Espanha."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a operação filosófica de Ficino e da Academia de Careggi: traduzir todos os diálogos de Platão para o latim e harmonizar o platonismo com o cristianismo.",
            "Identificar o impacto nas artes florentinas: a beleza do corpo e da arte deixou de ser considerada tentação diabólica e passou a ser vista como degrau de amor e elevação mística da alma ao Criador.",
            "Concluir que o neoplatonismo forneceu a base conceitual que inspirou as pinturas de Botticelli e as esculturas de Michelangelo, validando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "comparacao-humanismo-italiano-vs-humanismo-norte",
        "enunciado": "Ao comparar o Renascimento Humanista ocorrido nas cidades da península Itálica com o Renascimento desenvolvido nos países do norte da Europa (Alemanha, Flandres, Inglaterra e França), a historiografia cultural estabelece como distinção relevante o fato de que:",
        "opts": {
            "a": "No norte da Europa, os artistas recusavam o uso da imprensa de Gutenberg e utilizavam apenas a transmissão oral.",
            "b": "Enquanto o humanismo italiano caracterizou-se fortemente pela recuperação formal das artes visuais, da mitologia pagã e da estética clássica palaciana, o humanismo do Norte concentrou-se mais intensamente na crítica moral e religiosa, no estudo filológico do hebraico e do grego bíblicos e na reforma dos costumes civis e eclesiásticos.",
            "c": "As repúblicas italianas proibiam a circulação de dinheiro em suas transações comerciais cotidianas.",
            "d": "O humanismo do Norte defendia a manutenção integral da servidão feudal nas cidades portuárias.",
            "e": "A península Itálica foi o único território onde ocorreu a difusão de romances satíricos em língua vulgar."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar o perfil do Humanismo Italiano: floresceu sob o mecenato da burguesia e papas ricos, com ênfase na estética, no desenho anatômico, na mitologia pagã e no esplendor das artes visuais.",
            "Analisar o perfil do Humanismo do Norte (Erasmo, Thomas More, Melanchthon): foco no texto bíblico original ('retorno às fontes puras'), crítica à corrupção eclesiástica e moralização da sociedade.",
            "Concluir que essa ênfase filológica e ética do Norte preparou o terreno imediato para a eclosão das Reformas Religiosas, confirmando a alternativa B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS504",
        "dificuldade": "dificil",
        "objeto": "michelangelo-juizo-final-ruptura-harmonia",
        "enunciado": "Pintado por Michelangelo entre 1536 e 1541 na parede do altar da Capela Sistina, o monumental afresco do 'Juízo Final' expressa visualmente a transição do Alto Renascimento para o Manierismo. Em contraste com a serenidade harmoniosa de suas obras juvenis, o 'Juízo Final' revela:",
        "opts": {
            "a": "A ausência deliberada de personagens humanas em benefício de formas geométricas abstratas.",
            "b": "Uma celebração triunfal do luxo mundano e do comércio bancário florentino.",
            "c": "Um turbilhão dramático de corpos nus, desespero, torção anatômica e angústia existencial, refletindo o trauma espiritual provocado pelo Saque de Roma (1527) e pela fratura da cristandade ocidental com a Reforma Protestante.",
            "d": "A vitória pacífica de cortesãos desarmados sobre a fúria de demônios alados.",
            "e": "O alinhamento estrito com as regras de simetria geométrica de Rafael Sanzio."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Contextualizar a conjuntura histórica em que a obra foi pintada: Roma havia sido barbaramente saqueada por tropas de Carlos V em 1527 e a Igreja Católica via metade da Europa abraçar o protestantismo.",
            "Analisar a forma estética da obra: um Cristo jovem e terrível separa os salvos dos condenados em um redemoinho assustador; corpos torturados e anjos apavorados substituem a serenidade clássica anterior.",
            "Deduzir que Michelangelo materializou na parede da capela a crise terminal da harmonia renascentista e o início do drama moderno, atestando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "ceticismo-montaigne-relativismo-cultural",
        "enunciado": "No célebre ensaio 'Dos Canibais' (1580), Michel de Montaigne reflete sobre o relato do encontro com indígenas brasileiros tupinambás levados à França. A importância filosófica desse texto reside em:",
        "opts": {
            "a": "Justificar a superioridade militar e moral das cortes europeias sobre os povos nativos das Américas.",
            "b": "Exigir a expulsão imediata de navegadores e comerciantes que realizassem viagens ultramarinas.",
            "c": "Propor o abandono das leis civis francesas em prol do código consuetudinário normando.",
            "d": "Pioneiramente desconstruir o etnocentrismo europeu, argumentando que cada homem chama de 'barbárie' aquilo a que não está acostumado e demonstrando que a violência cruel das guerras de religião na Europa era moralmente mais bárbara do que os rituais antropofágicos indígenas.",
            "e": "Defender que os povos originários eram seres desprovidos de alma humana e linguagem articulada."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Examinar a tese de Montaigne: ele lembra que os europeus torturavam e queimavam vivos seus compatriotas em praça pública por divergências religiosas menores.",
            "Comparar com a antropofagia ritual dos Tupinambá: os indígenas comiam os guerreiros inimigos após sua morte em batalha para absorver sua bravura, não por maldade selvagem.",
            "Concluir que Montaigne fundou o relativismo cultural moderno, questionando a pretensão europeia de ser o único padrão de civilização do mundo, validando a alternativa D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "fechamento-capitulo-renascimento-modernidade",
        "enunciado": "Considere o conjunto das transformações culturais, artísticas e técnicas ocorridas durante o Renascimento e o Humanismo na Europa ocidental:\\n\\nI. A redescoberta dos clássicos greco-romanos e o surgimento do antropocentrismo deslocaram o eixo cultural da teologia medieval para a razão crítica, valorizando o livre-arbítrio, a autonomia moral e o protagonismo terreno do ser humano.\\nII. O desenvolvimento da perspectiva linear, do realismo anatômico e de novas técnicas pictóricas submeteu o espaço visual a regras geométricas matemáticas, secularizando a representação artística sob o financiamento do mecenato burguês e eclesiástico.\\nIII. A invenção da imprensa de tipos móveis por Gutenberg democratizou e barateou a circulação das ideias, rompendo com o monopólio eclesiástico dos manuscritos e acelerando a difusão da ciência moderna e das Reformas Religiosas.\\nIV. A despeito de suas inovações extraordinárias, o Renascimento foi um fenômeno majoritariamente urbano e elitista, restrito a uma minoria culta, enquanto a maior parte da população camponesa permaneceu à margem da nova cultura letrada.\\n\\nEstão corretas as afirmativas:",
        "opts": {
            "a": "I e II, apenas.",
            "b": "III e IV, apenas.",
            "c": "I, II e III, apenas.",
            "d": "II, III e IV, apenas.",
            "e": "I, II, III e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar os itens I e II: o item I resume com perfeição a transição epistemológica humanista e a dignidade antropocêntrica; o item II sintetiza fielmente as inovações técnicas das artes visuais e a dinâmica do mecenato.",
            "Avaliar os itens III e IV: o item III consolida o papel transformador e cumulativo da imprensa de Gutenberg; o item IV traduz com rigor sociológico os limites sociais e de classe do movimento renascentista.",
            "Constatar que todas as afirmativas são historicamente precisas, conceitualmente alinhadas e pedagogicamente impecáveis, confirmando a alternativa E como gabarito exato."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS504",
        "dificuldade": "dificil",
        "objeto": "leonardo-estudo-das-proporcoes-vitruvio",
        "enunciado": "No desenho do 'Homem Vitruviano', Leonardo da Vinci realizou uma rigorosa investigação geométrica baseada nas prescrições do arquiteto romano Vitrúvio. A relação geométrica que torna o desenho um monumento da harmonia renascentista consiste no fato de que:",
        "opts": {
            "a": "O umbigo do corpo humano coincide exatamente com o centro geométrico do círculo traçado pelos braços e pernas abertos, enquanto a distância da cabeça aos pés é rigorosamente igual à envergadura máxima dos braços abertos, formando um quadrado perfeito.",
            "b": "O diâmetro do crânio é idêntico ao comprimento da bacia pélvica em todas as idades.",
            "c": "A altura do joelho é três vezes superior à largura do peitoral masculino.",
            "d": "A distância entre os olhos deve medir o dobro do comprimento do antebraço direito.",
            "e": "O centro do coração humano coincide com o ponto de fuga de um triângulo escaleno invertido."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar as medidas do Homem Vitruviano desenhadas por Leonardo: quando o homem abre as pernas e eleva os braços, o umbigo é o centro da circunferência perfeita.",
            "Examinar a postura com pernas unidas e braços estendidos horizontalmente: a envergadura dos braços abertos equivale exatamente à altura total do corpo, definindo os lados de um quadrado perfeito.",
            "Concluir que essa equivalência geométrica resolveu o clássico dilema da quadratura do círculo aplicada ao corpo humano, validando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "erudicao-filologica-lorenzo-valla-doacao-constantino",
        "enunciado": "Em 1440, o humanista e filólogo italiano Lorenzo Valla produziu um dos mais célebres exemplos do espírito crítico moderno ao analisar o documento 'Doação de Constantino' (que a Igreja usava para fundamentar seu poder temporal sobre a Europa). Valla demonstrou que o documento era falso através de:",
        "opts": {
            "a": "Testes químicos laboratoriais de datação por carbono 14 das fibras do pergaminho.",
            "b": "Uma rigorosa análise filológica e histórica da linguagem, comprovando que o texto continha termos em latim bárbaro e alusões a costumes do século VIII que não existiam na época do imperador Constantino no século IV.",
            "c": "Depoimentos orais colhidos com marinheiros venezianos em viagens pelo Adriático.",
            "d": "Sentenças proferidas por tribunais da corte real de Westminster em Londres.",
            "e": "Apresentação de cópias gravadas em placas de chumbo com caracteres cirílicos."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Compreender a filologia humanista: os eruditos renascentistas aprenderam a estudar a evolução histórica das línguas e dos significados das palavras através do tempo.",
            "Examinar a prova de Valla: o latim do documento continha anacronismos gritantes (palavras inexistentes no século IV), desmascarando a 'Doação' como uma fraude forjada séculos depois por clérigos medievais.",
            "Concluir que Lorenzo Valla fundou a moderna crítica documental histórica e textual, confirmando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS504",
        "dificuldade": "dificil",
        "objeto": "escola-veneziana-tiziano-cor-e-luz",
        "enunciado": "Em oposição à tradição florentina (que privilegiava o desenho preciso, a linha geométrica e a clareza intelectual do contorno - o *disegno*), a Escola Veneziana de pintura renascentista (com mestres como Ticiano, Giorgione e Veronese) notabilizou-se por:",
        "opts": {
            "a": "Pintar figuras monocromáticas inspiradas em esculturas funerárias etruscas.",
            "b": "Subordinar todas as suas composições a mandados de prisão emitidos por juízes mercantis.",
            "c": "Privilegiar o primado da cor, da luz atmosférica e da sensualidade material (o *colorito*), utilizando camadas ricas de empastamento a óleo para captar os reflexos aquáticos da laguna e o calor da carne viva.",
            "d": "Excluir temas mitológicos e bíblicos para retratar exclusivamente ferramentas de alfaiataria.",
            "e": "Proibir o uso de tecidos de veludo e brocado no figurino de nobres e doges retratados."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar o debate estético renascentista entre Florença e Veneza: os florentinos viam o desenho (*disegno*) como o fundamento intelectual supremo da pintura; os venezianos colocavam a cor (*colorito*) e a atmosfera em primeiro lugar.",
            "Compreender o estilo de Ticiano: o mestre de Veneza pintava diretamente com a cor e o pincel livre, capturando a textura luminosa da pele e o brilho dos tecidos, influenciando o futuro Barroco europeu.",
            "Deduzir que Veneza acrescentou sensualidade cromática e calor humano ao Renascimento italiano, validando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "baldasar-castiglione-o-cortesao-etiqueta",
        "enunciado": "No tratado 'O Cortesão' (1528), Baldassarre Castiglione traça o manual ideal de conduta para o nobre renascentista palaciano. A virtude central exigida do cavalheiro culto era a *sprezzatura*, que se definia como:",
        "opts": {
            "a": "A habilidade de cavalgar sem estribos durante batalhas campais de infantaria pesada.",
            "b": "O dever de doar todos os salários recebidos da coroa para hospitais de mendigos.",
            "c": "A obrigação de falar exclusivamente em dialetos regionais do interior toscano.",
            "d": "A arte de demonstrar desenvoltura, elegância e graça refinada em todas as ações (dança, esgrima, poesia e conversa), fazendo com que as habilidades mais difíceis pareçam fáceis e naturais, sem esforço visível ou afetação pedante.",
            "e": "A submissão voluntária de cartas privadas à leitura pública de clérigos paroquiais."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Conceituar a *sprezzatura*: termo criado por Castiglione para designar a suprema elegância da corte renascentista; é o oposto da afetação pedante.",
            "Analisar o comportamento do cortesão: ele deve cantar, manejar a espada, compor versos e aconselhar príncipes com tanta naturalidade que o público acredite que nasceu sabendo, disfarçando o imenso estudo e treino por trás.",
            "Concluir que a *sprezzatura* moldou o ideal de civilidade e etiqueta da aristocracia moderna europeia, confirmando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "giordano-bruno-universo-infinito-fogueira",
        "enunciado": "O filósofo italiano Giordano Bruno levou as premissas copernicanas às suas últimas consequências cosmológicas e filosóficas no final do século XVI ao sustentar que:",
        "opts": {
            "a": "A Lua é o único astro celeste habitado por criaturas dotadas de inteligência racional.",
            "b": "O planeta Terra foi esculpido em uma única placa de mármore por anjos carpinteiros.",
            "c": "As órbitas planetárias deveriam ser suspensas por cordas de seda ligadas ao trono papal.",
            "d": "O sol do nosso sistema é uma fogueira mágica alimentada pela queima de carvão mineral.",
            "e": "O universo é infinito e povoado por uma infinidade de outros sóis e mundos habitados, não tendo a Terra ou o Sol qualquer posição privilegiada no cosmos, tese que lhe custou a condenação e morte na fogueira pela Inquisição em Roma no ano de 1600."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Compreender a audácia da cosmologia de Giordano Bruno: Copérnico havia mantido o universo finito com o Sol no centro; Bruno afirmou que o universo não tem bordas nem centro único, sendo uma infinitude de estrelas com mundos habitados.",
            "Analisar a reação da Inquisição: a tese de múltiplos mundos e a recusa de Bruno em se retratar foram consideradas heresias perigosas contra a Criação bíblica e o dogma da encarnação.",
            "Concluir que a morte de Giordano Bruno no Campo de' Fiori marcou a violência repressiva da Contrarreforma contra a vanguarda do pensamento filosófico e astronômico livre, atestando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS504",
        "dificuldade": "dificil",
        "objeto": "botticelli-primavera-alegoria-neoplatonica",
        "enunciado": "Na grande tela 'A Primavera' (c. 1482), Sandro Botticelli reúne divindades pagãs (Zéfiro, Clóris, Flora, Vênus, Cupido, as Três Graças e Mercúrio) em um jardim idílico repleto de flores meticulosamente detalhadas. A interpretação iconográfica humanista da obra reconhece no conjunto:",
        "opts": {
            "a": "Uma sofisticada alegoria neoplatônica sobre a regeneração moral e espiritual da alma humana através do amor virtuoso, da concórdia cívica e da fecundidade da natureza, personificada sob a égide dos ideais humanistas da corte dos Médici.",
            "b": "Uma denúncia da falta de saneamento básico nos bairros periféricos da cidade de Florença.",
            "c": "Um treinamento obrigatório para comerciantes de seda sobre técnicas de tecelagem manual.",
            "d": "A comemoração militar da vitória naval de Veneza sobre esquadras do Império Otomano.",
            "e": "A representação literal do martírio de santos católicos nas perseguições do Império Romano."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar o contexto de encomenda da tela: pintada para a residência dos Médici sob a influência intelectual da Academia Platônica de Marsilio Ficino.",
            "Examinar a narrativa visual da esquerda para a direita: a paixão carnal cega de Zéfiro transforma-se na beleza fecunda de Flora e eleva-se sob o olhar sereno de Vênus humanista, culminando na dança harmoniosa das Graças e em Mercúrio que afasta as nuvens com o caduceu da razão.",
            "Concluir que a tela é um manifesto estético da filosofia neoplatônica da concórdia e do amor espiritual como força civilizadora, validando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "hermetismo-e-magia-natural-renascimento",
        "enunciado": "Estudos contemporâneos de historiadores da ciência (como Frances Yates e Paolo Rossi) demonstraram que a transição para a modernidade renascentista não foi puramente laica e racionalista, mas profundamente entrelaçada com:",
        "opts": {
            "a": "A destruição sistemática de todas as universidades públicas fundadas na península Ibérica.",
            "b": "A redescoberta de textos herméticos atribuídos a Hermes Trismegisto, a cabala cristã e práticas de 'magia natural' e alquimia, nas quais a busca pelo domínio dos segredos e forças ocultas da natureza alimentou a ambição experimental que desembocou na ciência moderna.",
            "c": "A proibição do uso de instrumentos matemáticos em navegações mercantis oceânicas.",
            "d": "A subordinação irrestrita da física moderna às sentenças dos padres conciliares medievais.",
            "e": "O isolamento completo de astrônomos europeus em relação a observatórios da Ásia Menor."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Desmistificar o positivismo que via o Renascimento apenas como razão fria: humanistas como Ficino, Bruno e Newton estudavam textos herméticos e acreditavam que a natureza era viva e cheia de forças sutis.",
            "Compreender a conexão entre o mago natural e o cientista experimental: ambos compartilhavam o mesmo objetivo prático revolucionário: não apenas contemplar a Criação passivamente, mas decifrar suas leis e dominar a matéria para transformá-la.",
            "Deduzir que a magia natural e o hermetismo foram os andaimes históricos que abriram caminho para a física e a química modernas, confirmando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS504",
        "dificuldade": "dificil",
        "objeto": "leon-battista-alberti-arquiteto-universal",
        "enunciado": "Em seu tratado 'De Re Aedificatoria' (1452), Leon Battista Alberti definiu a beleza na arquitetura renascentista a partir do conceito clássico de *concinnitas*, que se expressa como:",
        "opts": {
            "a": "A desordem assimétrica de fachadas projetada para simular o caos de desfiladeiros montanhosos.",
            "b": "A aplicação compulsória de ornamentos em ouro maciço sobre todas as portas de edifícios cívicos.",
            "c": "A harmonia e congruência exata de todas as partes de um edifício entre si e em relação ao todo, de modo que nada possa ser acrescentado, retirado ou modificado sem comprometer a perfeição da obra.",
            "d": "A construção de torres góticas com agulhas pontiagudas voltadas exclusivamente para o céu.",
            "e": "O uso prioritário de paredes curvas e instáveis para demonstrar a fragilidade da matéria humana."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender a definição de *concinnitas* em Alberti: inspirando-se em Cícero e Vitrúvio, ele concebeu a beleza arquitetônica como uma harmonia matemática rigorosa.",
            "Examinar a fórmula albertiana: as proporções de largura, altura e profundidade de colunas, portas e janelas devem obedecer a relações musicais e matemáticas perfeitas, onde nenhuma peça pode estar fora de lugar.",
            "Concluir que essa harmonia espacial encarnou a busca renascentista pela perfeição formal da razão humana, validando a alternativa C."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "thomas-more-cercamentos-carneiros-devoradores",
        "enunciado": "No Livro I de 'Utopia' (1516), Thomas More formula uma das mais célebres metáforas da história do pensamento econômico ao denunciar o processo de cercamento dos campos (*enclosures*) na Inglaterra rural:\\n\\n'Os vossos carneiros, que costumavam ser tão mansos e dóceis, tornaram-se agora tão vorazes e ferozes que devoram os próprios homens, desolam e despovoam os campos, as casas e as aldeias.'\\n\\nO sentido histórico da denúncia de More aponta para:",
        "opts": {
            "a": "Uma mutação biológica de animais domésticos provocada pelo consumo de pastagens contaminadas.",
            "b": "A necessidade de importar animais reprodutores das pradarias do continente norte-americano.",
            "c": "O fracasso das exportações de tecidos de algodão para os portos comerciais da Índia.",
            "d": "A tragédia social da transição para o capitalismo agrário moderno, na qual os senhores de terras expulsavam milhares de famílias camponesas de suas terras comunitárias ancestrais para transformá-las em pastagens lucrativas de ovelhas para a indústria de lã, gerando miséria em massa e criminalizando os despossuídos.",
            "e": "A proibição do consumo de carne de animais em feiras municipais durante a quaresma cristã."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar a metáfora de More: os carneiros dóceis 'devoram homens' porque a ganância dos latifundiários substituiu a agricultura familiar camponesa de subsistência pela criação especulativa de ovelhas para a indústria têxtil de lã.",
            "Compreender as consequências estruturais: camponeses expulsos da terra sem emprego viravam mendigos nas estradas inglesas e eram severamente punidos pelas leis de vadiagem.",
            "Concluir que Thomas More antecipou com genialidade humanista a crítica à acumulação primitiva do capital e às dores da modernização agrária, atestando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "sintese-analitica-humanismo-renascimento-modernidade",
        "enunciado": "Considere o conjunto das reflexões históricas sobre o Humanismo e o Renascimento Cultural:\\n\\nI. O Renascimento não constituiu um rompimento absoluto com a Idade Média nem uma restauração idêntica da Antiguidade clássica, mas uma síntese original, dinâmica e contraditória que forjou a mentalidade moderna a partir da herança clássica, da fé cristã reformulada e de novas técnicas empíricas.\\nII. A redescoberta da perspectiva linear e da anatomia humana corporificou uma revolução na sensibilidade visual que colocou o olhar e a racionalidade humana como eixos ordenadores da representação da natureza e do espaço terreno.\\nIII. A difusão da imprensa de Gutenberg desfez o monopólio eclesiástico sobre a reprodução do saber escrito, estabelecendo a base material para o florescimento do espírito crítico, da ciência cumulativa e do debate público moderno.\\nIV. Ao mesmo tempo em que exaltava a dignidade antropocêntrica e a virtude do livre-arbítrio, o Renascimento conviveu com o elitismo social excludente, com a eclosão de crises bélicas e com a emergência de Estados centralizados e da expansão colonial ultramarina.\\n\\nEstão corretas as afirmativas:",
        "opts": {
            "a": "I e II, apenas.",
            "b": "III e IV, apenas.",
            "c": "I, II e III, apenas.",
            "d": "II, III e IV, apenas.",
            "e": "I, II, III e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar os itens I e II: o item I desfaz a tese simplista de ruptura total ou mera cópia, ressaltando o Renascimento como criação histórica original; o item II traduz com precisão técnica a virada epistemológica da perspectiva e da anatomia.",
            "Avaliar os itens III e IV: o item III consolida o papel estruturante e permanente da imprensa tipográfica; o item IV sintetiza com rigor dialético as contradições sociais, políticas e de classe que acompanharam a modernidade renascentista.",
            "Constatar que todas as afirmativas são irretocáveis, profundamente articuladas e pedagogicamente perfeitas para o fechamento do capítulo, confirmando a alternativa E como gabarito exato."
        ]
    })

    # ==========================================
    # VALIDAÇÃO DOS GABARITOS
    # ==========================================
    gab_counts = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0}
    for q in questions:
        gab_counts[q["gabarito"]] += 1
    
    print("Contagem de gabaritos:", gab_counts)
    assert len(questions) == 60, f"Esperado 60 questoes, obtido {len(questions)}"
    for k, v in gab_counts.items():
        assert v == 12, f"Gabarito {k} tem {v} ocorrencias, esperado 12"

    # ==========================================
    # MONTAGEM DO ARQUIVO MARKDOWN
    # ==========================================
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Transição Cultural para a Modernidade Europeia: O Declínio do Teocentrismo Medieval e a Emergência do Humanismo; A Redescoberta dos Clássicos Greco-Romanos; O Racionalismo, O Antropocentrismo e o Individualismo; As Transformações nas Artes Visuais: A Descoberta da Perspectiva Geométrica, O Realismo Anatômico e o Mecenato nas Cidades Italianas (Florença, Roma e Veneza); Os Mestres Renascentistas (Leonardo da Vinci, Michelangelo, Rafael Sanzio e Sandro Botticelli); O Impacto Revolucionário da Imprensa de Tipos Móveis de Gutenberg na Circulação do Saber."
ebook_fonte: "em-his-c45-humanismo-renascimento-cultural-antropocentrismo-ruptura-moderna.md"
habilidades: "EM13CHS101, EM13CHS104, EM13CHS501, EM13CHS504"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Lista de Exercícios: Humanismo e Renascimento Cultural: Antropocentrismo, Perspectiva e a Ruptura Moderna

## Nível Básico (Questões 1-20)
"""

    md_lines = [header]

    for q in questions:
        num = q["num"]
        hab = q["habilidade"]
        dif = q["dificuldade"]
        obj = q["objeto"]
        enun = q["enunciado"]
        opts = q["opts"]
        gab = q["gabarito"].upper()

        if num == 21:
            md_lines.append("\\n## Nível Intermediário (Questões 21-40)\\n")
        elif num == 41:
            md_lines.append("\\n## Nível Difícil (Questões 41-60)\\n")

        tag = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: {obj} -->"
        md_lines.append(tag)
        md_lines.append(f"**Questão {num}**\\n{enun}\\n")
        md_lines.append(f"a) {opts['a']}")
        md_lines.append(f"b) {opts['b']}")
        md_lines.append(f"c) {opts['c']}")
        md_lines.append(f"d) {opts['d']}")
        md_lines.append(f"e) {opts['e']}\\n")
        md_lines.append(f"**Gabarito:** {gab}\\n")

        if dif in ["basico", "intermediario"]:
            res = q["resolucao"]
            md_lines.append(f"**Resolução:**\\n{res}\\n")
        else:
            etapas = q["resolucao_etapas"]
            md_lines.append("**Resolução Detalhada:**")
            for idx, etapa in enumerate(etapas, start=1):
                md_lines.append(f"- **Etapa {idx}:** {etapa}")
            md_lines.append("")

    references = """## Referências

- ALBERTI, Leon Battista. *Da Pintura*. Tradução de Antonio da Silveira Mendonça. Campinas: Editora da Unicamp, 1999.
- BURCKHARDT, Jacob. *A Cultura do Renascimento na Itália*. São Paulo: Companhia das Letras, 2009.
- BURKE, Peter. *O Renascimento Italiano: Cultura e Sociedade na Itália*. São Paulo: Nova Alexandria, 1999.
- DA VINCI, Leonardo. *Tratado da Pintura*. Tradução e notas de Manuel de Faria. Lisboa: Editorial Presença, 1993.
- DELUMEAU, Jean. *A Civilização do Renascimento*. Lisboa: Editorial Estampa, 1994.
- EISENSTEIN, Elizabeth L. *A Revolução da Imprensa na Idade Moderna*. Tradução de Osvaldo Biato. São Paulo: Ática, 1998.
- MAQUIAVEL, Nicolau. *O Príncipe*. Tradução de Maurício Santana Dias. São Paulo: Penguin Classics / Companhia das Letras, 2010.
- PICO DELLA MIRANDOLA, Giovanni. *A Dignidade do Homem*. Tradução de Luís de Santana. Lisboa: Guimarães Editores, 1989.
- VASARI, Giorgio. *Vidas dos Artistas*. Tradução de Ivone Castilho Benedetti. São Paulo: Martins Fontes, 2011.
"""
    md_lines.append(references)

    content = "\\n".join(md_lines)

    draft_path = "temp_draft_c45.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Rascunho {draft_path} gerado com sucesso!")

if __name__ == "__main__":
    generate_exercises()
''')

if __name__ == "__main__":
    create_c45_script()
    print("Script build_his_em_c45.py criado com sucesso!")

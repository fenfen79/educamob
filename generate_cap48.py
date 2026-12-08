# -*- coding: utf-8 -*-
"""
Gerador de Exercícios de História EM - Capítulo 48
Objeto de Conhecimento: A Ciência do Século XIX: Positivismo, Higienismo, Darwinismo Social e Eugênia
Gera 60 exercícios perfeitamente alinhados, com gabarito cíclico (12 de cada letra),
sem vocabulário pedante e estritamente aderente ao e-book fonte.
"""

import sys
from collections import Counter

def generate_c48():
    cycle = ["A", "B", "C", "D", "E"]
    
    # 20 Básicas (1 a 20)
    raw_basico = [
        # Q1 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "A corrente filosófica formulada por Auguste Comte no século XIX que defendia a aplicação dos métodos empíricos e matemáticos das ciências naturais ao estudo da sociedade é denominada:",
            "correta": "Positivismo.",
            "distratores": [
                "Romantismo Literário.",
                "Existencialismo Cristão.",
                "Escolástica Tomista.",
                "Anarquismo Libertário."
            ],
            "resolucao": "O Positivismo fundou as bases da sociologia comteana, postulando que as leis dos fatos sociais devem ser deduzidas da observação empírica."
        },
        # Q2 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "Na teoria da Lei dos Três Estados de Auguste Comte, a humanidade atinge seu estágio supremo e definitivo no:",
            "correta": "Estado Positivo ou Científico, no qual o homem investiga as leis gerais que regem os fatos observáveis.",
            "distratores": [
                "Estado Teológico, em que forças míticas e sobrenaturais governam todas as decisões públicas.",
                "Estado Metafísico, em que abstrações filosóficas e noções de direitos naturais comandam o Estado.",
                "Estado Tribal Primitivo, onde a ausência de leis escritas garante a igualdade de todos.",
                "Estado Feudal Agrário, baseado na lealdade militar de vassalos perante seus senhores de castelos."
            ],
            "resolucao": "No estado positivo, a humanidade renuncia a especulações sobre causas primeiras ou finais e se dedica à observação científica das leis da natureza e da sociedade."
        },
        # Q3 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "O lema 'Ordem e Progresso' inscrito na bandeira da República brasileira a partir de 1889 constitui uma apropriação direta:",
            "correta": "da filosofia positivista de Auguste Comte, na qual a ordem social estável é a base necessária para o avanço material cumulativo.",
            "distratores": [
                "das pregações religiosas jesuíticas sobre o despojamento dos bens materiais.",
                "das reivindicações operárias socialistas da Comuna de Paris em defesa de greves.",
                "do ideário absolutista monárquico de fidelidade perpétua à família real dos Bragança.",
                "do programa anabatista de eliminação de qualquer autoridade policial no país."
            ],
            "resolucao": "O dístico republicano derivou da máxima comtiana: 'O Amor por princípio, a Ordem por base e o Progresso por fim', defendida pelos militares positivistas da Praia Vermelha."
        },
        # Q4 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "No contexto da transição do século XIX para o XX, a reforma urbana liderada pelo prefeito Pereira Passos no Rio de Janeiro ficou popularmente conhecida como:",
            "correta": "o 'Bota-Abaixo', caracterizado pela demolição autoritária de casarões antigos e cortiços populares no centro.",
            "distratores": [
                "o 'Cinturão Verde', voltado ao plantio de trigo comunitário ao redor dos morros cariocas.",
                "a 'Campanha do Quilo', que distribuía alimentos gratuitamente aos pescadores artesanais.",
                "o 'Pacto de Haussmann', que transformou o porto carioca em área exclusiva de pesca da baleia.",
                "a 'Revolta da Armada', que destruiu as fortalezas navais com navios couraçados rebeldes."
            ],
            "resolucao": "O Bota-Abaixo derrubou centenas de habitações populares no centro histórico do Rio de Janeiro para abrir largas avenidas inspiradas nas reformas de Paris."
        },
        # Q5 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "A Revolta da Vacina, ocorrida na cidade do Rio de Janeiro em novembro de 1904, teve como estopim imediato:",
            "correta": "a imposição autoritária da vacinação obrigatória contra a varíola e a truculência dos agentes sanitários na invasão dos lares populares.",
            "distratores": [
                "a assinatura de um tratado militar que entregava a baía de Guanabara para a marinha britânica.",
                "a recusa dos oficiais do Exército em aceitar o lema positivista na bandeira nacional.",
                "a proibição da circulação de bondes elétricos nas praças de comércio das zonas rurais.",
                "a aprovação de uma lei que proibia a celebração de cultos religiosos dominicais em igrejas."
            ],
            "resolucao": "A insurreição explodiu contra a obrigatoriedade da vacina conduzida por Oswaldo Cruz, que somou-se à insatisfação acumulada pelas expulsões do Bota-Abaixo."
        },
        # Q6 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "O filósofo britânico Herbert Spencer formulou o Darwinismo Social ao realizar:",
            "correta": "a distorção e transposição indevida do conceito de seleção natural e da 'sobrevivência do mais apto' para as classes sociais e as nações.",
            "distratores": [
                "uma rigorosa defesa da igualdade econômica entre todos os seres humanos por meio da partilha de bens.",
                "a comprovação laboratorial de que os trabalhadores fabris tinham capacidades intelectuais superiores às dos nobres.",
                "a criação de cooperativas agrícolas destinadas a proteger espécies de pássaros ameaçadas no oceano Pacífico.",
                "uma crítica demolidora ao avanço das indústrias para incentivar o retorno ao pastoreio tribal."
            ],
            "resolucao": "Spencer extrapolou a teoria biológica de Darwin para o mundo social, afirmando erradamente que ricos eram biologicamente superiores e que a pobreza era incompetência natural."
        },
        # Q7 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "O termo e o conceito de 'Eugênia' foram criados em 1883 pelo matemático e antropólogo britânico:",
            "correta": "Francis Galton.",
            "distratores": [
                "Auguste Comte.",
                "Louis Pasteur.",
                "Georges-Eugène Haussmann.",
                "Rodrigues Alves."
            ],
            "resolucao": "Francis Galton, primo de Darwin, criou a eugênia para propor o aprimoramento genético artificial da espécie humana por intervenção do Estado."
        },
        # Q8 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "No contexto da ideologia imperialista do século XIX, a expressão 'O Fardo do Homem Branco' serviu para:",
            "correta": "justificar a dominação colonial europeia na África e na Ásia sob o pretexto pseudocientífico de uma 'missão civilizadora'.",
            "distratores": [
                "denunciar o trabalho forçado praticado pelos comerciantes de especiarias no mar Mediterrâneo.",
                "exigir que os países europeus pagassem indenizações financeiras perpétuas aos reinos africanos.",
                "proibir a circulação de caravelas comerciais nas bacias fluviais dos rios Nilo e Congo.",
                "estimular os povos colonizados a organizarem revoluções armadas contra as metrópoles brancas."
            ],
            "resolucao": "A expressão cunhada por Kipling expressava o paternalismo racista do imperialismo: os brancos europeus afirmavam ter o 'dever' de civilizar os povos supostamente inferiores."
        },
        # Q9 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "A reforma urbana executada em Paris pelo barão Haussmann (1853-1870), durante o governo de Napoleão III, teve entre seus objetivos de segurança pública:",
            "correta": "abrir largas avenidas lineares que impedissem a montagem de barricadas populares e facilitassem o deslocamento da cavalaria e da tropa.",
            "distratores": [
                "construir muralhas medievais de pedra ao redor de todos os ateliês de artistas impressionistas.",
                "fechar as galerias de esgoto para evitar que os animais domésticos bebessem água limpa.",
                "entregar os palácios nobres para o cultivo de hortaliças pelas associações de sapateiros.",
                "destruir as estações de trens da capital francesa para incentivar o transporte em carruagens lentas."
            ],
            "resolucao": "Além de metas sanitárias, os bulevares de Haussmann tinham função militar estratégica: impedir a formação de barricadas operárias como as de 1848 e permitir a repressão rápida."
        },
        # Q10 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "Entre as consequências espaciais e sociais imediatas da reforma Pereira Passos no Rio de Janeiro, destaca-se:",
            "correta": "a expulsão compulsória das populações pobres dos cortiços centrais e o avanço da favelização nos morros da cidade.",
            "distratores": [
                "a doação de apartamentos luxuosos aos operários nas margens da Avenida Central recém-aberta.",
                "o fim total e definitivo de qualquer surto epidêmico de febre amarela ou tuberculose no país.",
                "a proibição de que navios estrangeiros atracassem nas docas do porto carioca para vender mercadorias.",
                "a distribuição de terras agrícolas gratuitas aos ex-escravizados nas planícies do vale do Paraíba."
            ],
            "resolucao": "Ao destruir cortiços sem fornecer alternativa habitacional, o Bota-Abaixo forçou os trabalhadores a subirem morros como o Morro da Providência, ampliando as favelas cariocas."
        },
        # Q11 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "A respeito da teoria da evolução biológica de Charles Darwin, é fundamental assinalar que o naturalista britânico:",
            "correta": "circunscreveu sua tese estritamente ao reino da biologia dos seres vivos e alertou contra extrapolações para a sociedade humana.",
            "distratores": [
                "defendeu com entusiasmo que as famílias ricas eram biologicamente superiores aos operários das fábricas.",
                "criou partidos políticos racistas na Inglaterra para defender a esterilização forçada de camponeses.",
                "negou a existência de seleção natural nas florestas tropicais da América do Sul e da Oceania.",
                "foi o autor das leis de segregação racial adotadas pelos estados do sul dos Estados Unidos."
            ],
            "resolucao": "Darwin era abolicionista e centrou suas pesquisas na evolução dos animais e plantas, repudiando a aplicação racista ou cruel de seus conceitos para hierarquizar grupos humanos."
        },
        # Q12 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "A distinção entre eugênia positiva e eugênia negativa formulada no pensamento eugenista consistia em:",
            "correta": "a eugênia positiva incentivava casamentos de indivíduos tidos como aptos, enquanto a negativa impunha coerção e esterilização aos 'inaptos'.",
            "distratores": [
                "a eugênia positiva aplicava-se exclusivamente à agricultura, e a negativa cuidava de animais de tração.",
                "a eugênia positiva promovia a vacinação infantil, e a negativa combatia o uso de sabão nos hospitais.",
                "ambas defendiam a miscigenação universal e a igualdade total entre todos os grupos étnicos da Terra.",
                "a eugênia positiva exigia o vegetarianismo, e a negativa proibia a pesca de peixes nos oceanos."
            ],
            "resolucao": "A eugênia positiva operava por estímulos cívicos e fiscais às classes abastadas; a negativa envolvia medidas violentas como castração, confinamento e esterilização forçada."
        },
        # Q13 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "O médico sanitarista Oswaldo Cruz notabilizou-se na história da saúde pública brasileira por liderar com êxito técnico o combate a epidemias de:",
            "correta": "febre amarela, peste bubônica e varíola na capital da República.",
            "distratores": [
                "cólera, lepra e malária exclusivamente nas selvas do interior amazônico.",
                "tifo, poliomielite e sarampo na bacia de mineração de carvão de Santa Catarina.",
                "escorbuto e peste negra nas frotas marítimas que navegavam pelo oceano Índico.",
                "doença de Chagas e leishmaniose nos seringais do vale do rio Acre."
            ],
            "resolucao": "Oswaldo Cruz saneou o Rio de Janeiro combatendo os vetores da febre amarela (mosquitos), da peste bubônica (ratos) e vacinando a população contra a varíola."
        },
        # Q14 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "O caso judicial emblemático 'Buck v. Bell' (1927), julgado pela Suprema Corte dos Estados Unidos, autorizou formalmente:",
            "correta": "a esterilização compulsória de indivíduos considerados geneticamente deficientes sob o lema 'três gerações de imbecis são suficientes'.",
            "distratores": [
                "a proibição de que pessoas negras estudassem em escolas primárias públicas do norte do país.",
                "a deportação imediata de todos os operários industriais que organizassem sindicatos fabris.",
                "a queima compulsória de livros que contivessem ilustrações anatômicas do corpo humano.",
                "a distribuição gratuita de medicamentos biológicos importados de laboratórios alemães."
            ],
            "resolucao": "A decisão da Suprema Corte dos EUA no caso Buck v. Bell chancelou leis estaduais de esterilização forçada, vitimando mais de sessenta mil pessoas no país."
        },
        # Q15 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "No Brasil do início do século XX, intelectuais eugenistas como o médico Renato Kehl defenderam teses que articulavam a eugênia ao:",
            "correta": "projeto de branqueamento da população e à seleção restritiva de imigrantes europeus considerados superiores.",
            "distratores": [
                "estímulo irrestrito à entrada de trabalhadores asiáticos e africanos nas lavouras de café.",
                "fechamento de todas as faculdades de medicina para priorizar o ensino religioso jesuítico.",
                "apoio militar à fundação de quilombos armados no interior das florestas tropicais de Goiás.",
                "reconhecimento da cultura indígena e afro-brasileira como os modelos biológicos perfeitos da nação."
            ],
            "resolucao": "Renato Kehl e outros líderes da Sociedade Eugênica de São Paulo viam na eugênia uma forma de clarear a população brasileira e controlar os fluxos migratórios contra negros e mestiços."
        },
        # Q16 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "O positivismo exerceu forte atração sobre os oficiais do Exército brasileiro da Academia Militar da Praia Vermelha (como Benjamin Constant) porque:",
            "correta": "oferecia uma visão de modernização técnica, ordem cívica e progresso industrial sem o risco de revoluções populares.",
            "distratores": [
                "exigia que todos os militares abandonassem seus soldos e vivessem da caridade de paróquias rurais.",
                "propunha a restauração do absolutismo feudal com a subordinação das tropas ao imperador d. Pedro II.",
                "pregava o pacifismo absoluto e a abolição imediata de todos os exércitos e armamentos no mundo.",
                "defendia que o Brasil deveria ser recolonizado por companhias mercantis de banqueiros holandeses."
            ],
            "resolucao": "Os militares viram no positivismo um projeto de República tecnocrática e ordenada, capaz de acelerar a ciência e a infraestrutura com autoridade e sem anarquia."
        },
        # Q17 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "A ideologia do Darwinismo Social condenava vigorosamente a concessão de auxílios sociais estatais e caridades aos pobres sob o argumento de que:",
            "correta": "tais medidas interferiam negativamente na seleção natural, permitindo a sobrevivência de indivíduos 'inaptos' que degradariam a espécie.",
            "distratores": [
                "o orçamento público deveria ser utilizado exclusivamente para a compra de bíblias protestantes.",
                "a ajuda aos necessitados geraria inflação monetária e destruiria o valor do ouro nos bancos de Londres.",
                "os pobres utilizariam o dinheiro recebido para financiar frotas de piratas no oceano Atlântico.",
                "a doação de recursos aos doentes feria os dogmas religiosos do catolicismo tradicional romano."
            ],
            "resolucao": "Para Spencer e os darwinistas sociais, proteger os fracos e doentes era um erro contra a natureza, pois manteria vivas linhagens que a seleção natural deveria eliminar."
        },
        # Q18 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "O urbanismo higienista concebia as grandes cidades industriais do século XIX por meio de uma metáfora biológica, enxergando-as como:",
            "correta": "um organismo vivo cujas artérias (ruas) precisavam ser desobstruídas e higienizadas para conter infecções sociais e biológicas.",
            "distratores": [
                "uma fortaleza sagrada que deveria ser fechada para qualquer pessoa que não tivesse título de nobreza.",
                "uma fazenda coletiva na qual todos os habitantes deveriam plantar trigo e criar ovelhas nas calçadas.",
                "um acampamento militar provisório destinado a ser abandonado a cada mudança de estação do ano.",
                "uma navegação marítima isolada que dependia exclusivamente do vento para movimentar fábricas."
            ],
            "resolucao": "Os médicos higienistas usavam linguagem médica para descrever a cidade: 'artérias entupidas', 'pulmões da cidade' (parques) e 'focos de infecção' (cortiços de operários)."
        },
        # Q19 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "Os testes de Coeficiente de Inteligência (QI), desenvolvidos inicialmente na França por Alfred Binet e adaptados nos EUA na década de 1910, foram utilizados por psicólogos eugenistas para:",
            "correta": "rotular imigrantes do sul e leste europeu e pessoas negras como 'degenerados natos', confundindo falta de instrução com deficiência genética.",
            "distratores": [
                "premiar os operários que apresentassem melhores resultados com cargos de diretores nas indústrias.",
                "comprovar que todas as raças humanas possuíam rigorosamente a mesma distribuição de talentos musicais.",
                "estimular o aprendizado de línguas estrangeiras entre os soldados recrutados para a marinha militar.",
                "eliminar as taxas universitárias e garantir acesso gratuito aos estudantes pobres nas grandes faculdades."
            ],
            "resolucao": "Os testes continham forte viés cultural e linguístico, servindo para legitimar preconceitos e rotular populações vulneráveis como inferiores para fins eugênicos."
        },
        # Q20 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "A política de deportação de rebeldes da Revolta da Vacina de 1904 para o então território federal do Acre evidenciou:",
            "correta": "o caráter autoritário do governo republicano oligárquico, que tratava a questão social e as manifestações populares como caso de polícia e banimento.",
            "distratores": [
                "o compromisso do presidente Rodrigues Alves em dividir as riquezas das florestas de borracha com a plebe carioca.",
                "o atendimento a um pedido formal feito pelos próprios amotinados para fundarem colônias agrícolas livres no norte.",
                "a vitória total dos princípios constitucionais de respeito à liberdade individual e à imunidade domiciliar dos cidadãos.",
                "a decisão pacífica de integrar os operários do Rio de Janeiro no conselho presidencial de saúde pública da nação."
            ],
            "resolucao": "O desfecho da revolta revelou o autoritarismo da República da espada e das oligarquias: insurgentes foram embarcados à força para os seringais inóspitos do Acre."
        }
    ]
    
    # 20 Intermediárias (21 a 40)
    raw_inter = [
        # Q21 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "Analise a relação entre a Segunda Revolução Industrial e a difusão da fé no progresso científico no século XIX:\\n\\nI. Invenções como a eletricidade, o motor a combustão e os antibióticos reforçaram a ilusão de que a ciência resolveria todos os males da humanidade.\\nII. A burguesia industrial utilizou o prestígio da ciência natural para naturalizar as desigualdades sociais do capitalismo fabril.\\nIII. O positivismo pregava que os operários deveriam organizar greves insurrecionais para destruir todas as máquinas fabris.\\n\\nEstá correto o que se afirma em:",
            "correta": "I e II, apenas.",
            "distratores": [
                "III, apenas.",
                "I e III, apenas.",
                "II e III, apenas.",
                "I, II e III."
            ],
            "resolucao": "As afirmativas I e II são verdadeiras. A afirmativa III é falsa, pois o positivismo comteano repudiava rebeliões e greves operárias em nome da Ordem estática."
        },
        # Q22 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "A condenação da caridade e da assistência pública pelos teóricos do Darwinismo Social (como Herbert Spencer) decorria de qual raciocínio ideológico?",
            "correta": "A assistência ao trabalhador pobre impedia a ação salutar da seleção natural, permitindo a sobrevivência e procriação de indivíduos 'biologicamente inferiores'.",
            "distratores": [
                "A caridade deveria ser administrada unicamente por sindicatos operários armados de metralhadoras leves.",
                "Os gastos públicos com hospitais provocariam a queda do preço das ferrovias construídas no território dos EUA.",
                "As doações de comida aumentariam o número de monges nos conventos católicos da península Itálica.",
                "Os industriais ingleses necessitavam de trabalhadores doentes para operar maquinários perigosos nas minas de ferro."
            ],
            "resolucao": "Spencer enxergava a pobreza como incapacidade biológica natural; para ele, leis trabalhistas ou esmolas freavam a evolução ao manter vivos os 'inaptos'."
        },
        # Q23 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "A 'Lei dos Três Estados' formulada por Auguste Comte reflete uma concepção historiográfica de natureza:",
            "correta": "linear, eurocêntrica e positivista, postulando que todas as culturas humanas caminham rumo ao ápice da ciência racional moderna.",
            "distratores": [
                "cíclica e fatalista, afirmando que todas as civilizações retornam inevitavelmente à barbárie pré-histórica.",
                "marxista revolucionária, segundo a qual o comunismo sem classes é o motor final das relações de trabalho.",
                "teológica providencialista, sustentando que os anjos conduzem os reis em batalhas santas contra infiéis.",
                "anarquista ecológica, que prescreve a dissolução das cidades industriais em pequenas aldeias florestais."
            ],
            "resolucao": "Comte propôs uma teleologia otimista e eurocêntrica: a humanidade progride de forma linear do mito (teológico) e da filosofia abstrata (metafísico) para o saber positivo científico."
        },
        # Q24 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "A reforma urbana de Haussmann em Paris inspirou reformas congêneres em diversas cidades do mundo ocidental. Sob a ótica do planejamento do espaço urbano, o modelo haussmanniano caracterizou-se por:",
            "correta": "demolição do tecido urbano medieval, expulsão das classes trabalhadoras para periferias e criação de bulevares monumentais para o comércio de luxo e controle militar.",
            "distratores": [
                "construção de vilas populares gratuitas no centro da cidade para acomodar famílias de tecelões humildes.",
                "abolição de qualquer rede de iluminação a gás para preservar o céu estrelado visível à noite.",
                "proibição da circulação de veículos de tração animal nas avenidas próximas aos portos do rio Sena.",
                "transferência de todas as repartições públicas para os bosques da zona rural isolada de Versalhes."
            ],
            "resolucao": "O haussmannismo promoveu uma reconfiguração de classe do espaço urbano: higienização, embelezamento aristocrático/burguês, segregação dos pobres e facilidade de repressão armada."
        },
        # Q25 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "A resistência popular durante a Revolta da Vacina no Rio de Janeiro (1904) expressou uma indignação que ia além do medo da imunização, pois corporificava:",
            "correta": "a revolta contra o acúmulo de violências estatais: a perda das casas no Bota-Abaixo, a alta do custo de vida e a humilhação do desrespeito à intimidade domiciliar.",
            "distratores": [
                "uma tentativa liderada por monarquistas de restabelecer o trono imperial de d. Pedro II com apoio de tropas espanholas.",
                "um plano articulado por médicos sanitaristas concorrentes para comercializarem vacinas falsas em feiras livres.",
                "a recusa dos marinheiros em realizarem o transporte de sacas de café para o porto de Santos.",
                "uma greve de estudantes universitários em protesto contra a inclusão da física newtoniana nos exames escolares."
            ],
            "resolucao": "Como demonstrou o historiador José Murilo de Carvalho, a revolta foi o estopim de uma cidadania ferida pela desapropriação autoritária, pelo desemprego e pela invasão policial de suas casas."
        },
        # Q26 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "Ao comparar a teoria da evolução de Charles Darwin com o Darwinismo Social de Herbert Spencer, constata-se uma diferença científica fundamental:",
            "correta": "Darwin estudou a adaptação biológica das espécies ao meio físico natural, enquanto Spencer fez uma extrapolação moral e ideológica para legitimar a dominação de classe e de raça.",
            "distratores": [
                "Darwin rejeitava a existência de fósseis antigos, enquanto Spencer utilizava apenas a matemática pura em seus tratados.",
                "ambos concordavam que as fábricas deveriam ser confiscadas pelo governo e distribuídas aos operários mais pobres.",
                "Spencer fundamentava suas teses em experimentos com pássaros nas ilhas Galápagos, ao passo que Darwin pesquisava apenas cidades.",
                "Darwin afirmava que a sobrevivência pertencia aos animais mais fortes fisicamente, sem considerar a adaptação ao ambiente."
            ],
            "resolucao": "Darwin formulou a seleção natural biológica (adaptação ao meio físico reprodutivo); Spencer adulterou o conceito para convertê-lo em justificativa ideológica da desigualdade social e imperialista."
        },
        # Q27 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "O programa de eutanásia nazista conhecido como 'Aktion T4', executado na Alemanha entre 1939 e 1941, constituiu a aplicação radical extrema da:",
            "correta": "eugênia negativa, resultando no assassinato sistemático em câmaras de gás de mais de duzentas mil pessoas com deficiências físicas e cognitivas tidas como 'vidas indignas de viver'.",
            "distratores": [
                "filosofia positivista de Auguste Comte em prol da educação laica obrigatória nas aldeias camponesas.",
                "teoria lockeana dos direitos naturais inalienáveis à vida, à liberdade e à propriedade privada de todos.",
                "doutrina fisiocrata da livre concorrência de grãos e produtos agrícolas no comércio internacional.",
                "reforma sanitarista de Haussmann voltada ao alargamento de ruas nas cidades industriais do Reno."
            ],
            "resolucao": "O programa Aktion T4 levou a eugênia negativa ao ápice criminoso do genocídio, assassinando cidadãos deficientes sob o argumento pseudocientífico de purificação da raça."
        },
        # Q28 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "No Brasil republicano, a ideologia do 'branqueamento' articulou noções do racismo científico do século XIX à convicção de que:",
            "correta": "a vinda massiva de imigrantes europeus brancos diluiria geneticamente a população negra e indígena ao longo das gerações, 'civilizando' o país.",
            "distratores": [
                "as culturas afro-brasileiras deveriam ser preservadas em sua pureza original sem nenhuma influência estrangeira.",
                "a língua portuguesa deveria ser abolida em favor da adoção de idiomas falados pelas nações nativas amazônicas.",
                "as terras agricultáveis de São Paulo deveriam ser entregues com exclusividade a trabalhadores forros da Bahia.",
                "o governo brasileiro deveria pagar tributos anuais aos reis da África para reparar a escravidão do passado colonial."
            ],
            "resolucao": "O projeto de branqueamento acreditava na 'superioridade' da raça branca caucasiana e subsidiava a imigração europeia para 'clarear' a população e acelerar o progresso."
        },
        # Q29 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "A atuação do médico sanitarista Oswaldo Cruz à frente da Diretoria Geral de Saúde Pública no Rio de Janeiro pautou-se por um modelo de intervenção estatal caracterizado por:",
            "correta": "autoritarismo profilático e tecnicismo científico, que desconsiderava o diálogo pedagógico e os direitos civis das famílias submetidas às medidas sanitárias.",
            "distratores": [
                "negociações permanentes com sindicatos operários e consulta prévia aos moradores sobre cada medida profilática.",
                "abandono total das pesquisas em microbiologia médica para privilegiar o tratamento por benzeduras e ervas medicinais.",
                "completa subordinação das decisões hospitalares aos mandados expedidos pelos padres das dioceses católicas.",
                "distribuição de armas de fogo aos moradores de cortiços para que eles mesmos caçassem ratos nas ruas centrais."
            ],
            "resolucao": "O modelo de Oswaldo Cruz era técnica e cientificamente impecável na eficácia contra germes e vetores, mas autoritário e inflexível na relação cívica com a população vulnerável."
        },
        # Q30 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "O sociólogo e historiador José Murilo de Carvalho, em sua obra clássica 'Os Bestializados', interpreta a atitude da população do Rio de Janeiro diante da Proclamação da República e das reformas higienistas como:",
            "correta": "um distanciamento cívico decorrente da exclusão política, no qual o povo assistia a tudo 'bestializado', mas reagia com fúria explosiva quando seus lares e dignidade eram invadidos.",
            "distratores": [
                "uma adesão entusiasmada e constante a todas as decisões dos generais e médicos da corte presidencial.",
                "um apoio pacífico e submisso às demolições do Bota-Abaixo, aceitando de bom grado a moradia em favelas distantes.",
                "uma recusa em utilizar qualquer moeda metálica em compras comerciais nas feiras livres e mercados da cidade.",
                "uma decisão coletiva de imigrar para os países vizinhos da América do Sul para fugir do clima litorâneo."
            ],
            "resolucao": "A expressão 'bestializados' ilustra como a população não se sentia partícipe da República positivista/oligárquica, mas rebelava-se quando o autoritarismo violava sua intimidade e sobrevivência."
        },
        # Q31 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "A fundação da Igreja Positivista do Brasil em 1881 por Raimundo Teixeira Mendes e Miguel Lemos representou a tentativa de consolidar:",
            "correta": "a Religião da Humanidade criada por Auguste Comte em sua fase madura, com sacerdotes, templos e culto cívico a grandes cientistas e benfeitores da história.",
            "distratores": [
                "uma nova ordem monástica católica dedicada a rezar missas em latim clássico em homenagem ao papa Leão XIII.",
                "um partido guerrilheiro anarquista clandestino destinado a queimar tribunais e quartéis militares no Rio de Janeiro.",
                "uma sociedade mercantil privada que monopolizava a navegação a vapor no leito do rio São Francisco.",
                "um grêmio de tecelões fabris voltado a defender a entrega das fábricas de tecidos para governadores ingleses."
            ],
            "resolucao": "Em sua segunda fase, Comte fundou a Religião da Humanidade, que no Brasil ganhou o Templo da Humanidade no Rio de Janeiro, com liturgia cívica e culto aos sábios."
        },
        # Q32 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "A respeito do impacto do Darwinismo Social na partilha neocolonial da África na Conferência de Berlim (1884-1885), é correto afirmar que:",
            "correta": "as potências europeias utilizaram a tese da 'inferioridade biológica' dos povos nativos para justificar o retalhamento e a expropriação violenta de seus territórios.",
            "distratores": [
                "os reinos europeus decidiram transferir o governo de suas metrópoles para as capitais dos impérios africanos.",
                "os delegados internacionais assinaram um tratado de proibição de qualquer atividade comercial ou extrativa na África.",
                "os cientistas africanos foram contratados como assessores chefes para demarcarem as fronteiras de nações europeias.",
                "a partilha territorial foi cancelada devido aos protestos das empresas mineradoras de diamantes de Londres."
            ],
            "resolucao": "A pseudociência do Darwinismo Social foi o principal escudo ético que tranquilizou as consciências europeias durante a brutal espoliação colonial do continente africano."
        },
        # Q33 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "O conceito de 'degeneração da raça', amplamente difundido pela medicina e antropologia física do final do século XIX, associava erroneamente:",
            "correta": "a miscigenação étnica e a pobreza material a patologias hereditárias, criminalidade inata e declínio da inteligência nacional.",
            "distratores": [
                "o consumo diário de café com leite ao aumento do rendimento escolar de crianças das cidades industriais.",
                "a construção de hospitais com ventilação arejada à proliferação de bactérias patogênicas nos bairros.",
                "a leitura de tratados de geometria e cálculo matemático ao surgimento de revoltas no campo.",
                "o trabalho regular dos operários em oficinas de marcenaria à perda da visão de longo alcance."
            ],
            "resolucao": "As teorias do racismo científico viam a miscigenação como causa de fraqueza moral e biológica, estigmatizando negros, mestiços e populações pobres como doentes natos."
        },
        # Q34 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "A implosão e destruição do lendário cortiço 'Cabeça de Porco' no Rio de Janeiro em 1893 (antecedente direto das reformas de Pereira Passos) simbolizou:",
            "correta": "a ofensiva do poder público higienista e das elites imobiliárias contra as formas populares de habitação coletiva no centro da capital.",
            "distratores": [
                "um acidente sanitário causado por uma explosão involuntária em depósitos de querosene de iluminação.",
                "uma reivindicação dos próprios moradores que exigiam a demolição do imóvel para construírem uma praça de touros.",
                "a vitória definitiva dos trabalhadores rurais na ocupação pacífica de prédios abandonados pelas autoridades.",
                "o encerramento de todas as atividades industriais da cidade para priorizar o comércio de frutas tropicais."
            ],
            "resolucao": "A destruição do Cabeça de Porco pelo prefeito Barata Ribeiro foi o marco inicial da expulsão higienista dos cortiços, forçando a população a ocupar o vizinho Morro da Providência."
        },
        # Q35 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "No campo da criminologia positivista do século XIX, a teoria do 'criminoso nato' desenvolvida pelo médico italiano Cesare Lombroso sustentava que:",
            "correta": "a propensão ao crime podia ser diagnosticada previamente por meio de estigmas e medições anatômicas cranianas e faciais atávicas.",
            "distratores": [
                "qualquer pessoa torna-se criminosa unicamente se for privada de alimentação adequada nos primeiros anos de vida.",
                "os delitos decorrem exclusivamente das péssimas condições de trabalho nas minas e fábricas da Inglaterra.",
                "o crime é uma invenção de juízes corruptos que pretendem cobrar tributos em dinheiro das famílias nobres.",
                "a prática criminosa é eliminada espontaneamente quando todos os habitantes aprendem a ler em língua latina."
            ],
            "resolucao": "Lombroso defendia o atavismo biológico: criminosos teriam anomalias físicas visíveis (tamanho da mandíbula, formato do crânio), justificando a segregação preventiva de indivíduos 'inaptos'."
        },
        # Q36 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "A divinização da Razão e da Técnica durante o período da 'Belle Époque' europeia (final do século XIX até 1914) ruiu dramaticamente com:",
            "correta": "a eclosão da Primeira Guerra Mundial (1914-1918), quando a ciência e o maquinário industrial foram utilizados para a matança em escala industrial nas trincheiras.",
            "distratores": [
                "a abolição das leis trabalhistas em todas as capitais europeias sob ordens diretas de cardeais do Vaticano.",
                "o fechamento voluntário de todas as fábricas têxteis da Inglaterra para priorizar o pastoreio tradicional de gado.",
                "a queda de um meteoro gigante que destruiu as principais academias de ciências da cidade de Londres.",
                "a conversão compulsória de todas as universidades francesas aos dogmas teológicos medievais escolásticos."
            ],
            "resolucao": "A Primeira Guerra Mundial destroçou o mito do progresso linear ininterrupto: as armas químicas, metralhadoras e tanques provaram que a razão científica sem ética podia gerar barbárie maciça."
        },
        # Q37 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "A respeito do movimento eugênico nos Estados Unidos na década de 1920, a aprovação de leis federais de restrição à imigração nos Estados Unidos nos anos 1920 esteve alicerçada em:",
            "correta": "pressupostos eugenistas e quotas restritivas que visavam frear a entrada de imigrantes do sul e leste da Europa e barrar povos asiáticos para preservar a 'pureza nórdica'.",
            "distratores": [
                "um tratado diplomático de livre circulação de pessoas assinado com o governo republicano da China.",
                "uma exigência dos donos de ferrovias para que apenas trabalhadores católicos italianos operassem locomotivas.",
                "um plano estatal de acolhimento irrestrito de refugiados de guerras que não soubessem falar a língua inglesa.",
                "uma decisão judicial que multava as empresas que não contratassem pessoas negras em cargos de chefia."
            ],
            "resolucao": "A Lei de Imigração de 1924 foi moldada por dados enviesados de cientistas eugenistas para barrar judeus, italianos, gregos e eslavos, considerados 'biologicamente inferiores' aos anglo-saxões."
        },
        # Q38 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "A expressão 'física social', inicialmente empregada por Auguste Comte antes de consolidar o termo 'sociologia', revela seu intuito de:",
            "correta": "submeter o estudo da sociedade humana às mesmas leis de estática (ordem) e dinâmica (progresso) que regem a física dos corpos materiais.",
            "distratores": [
                "medir a massa muscular dos soldados que compunham os regimentos de artilharia da corte de Napoleão.",
                "calcular o peso dos monumentos de mármore construídos nas praças públicas da cidade de Paris.",
                "pesquisar a composição química das tintas utilizadas pelos monges medievais nas iluminuras sacras.",
                "ensinar os trabalhadores das indústrias a consertarem caldeiras a vapor sem usar ferramentas de metal."
            ],
            "resolucao": "Comte queria conferir ao estudo da sociedade o mesmo estatuto de certeza empírica e previsibilidade matemática desfrutado pelas ciências exatas como a física e a astronomia."
        },
        # Q39 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "A respeito da Revolta da Vacina, o manifesto da 'Liga contra a Vacinação Obrigatória' liderado por políticos de oposição e positivistas ortodoxos atacava a lei sanitarista argumentando que:",
            "correta": "a vacinação forçada violava a soberania da consciência individual, a liberdade civil e o direito sagrado à inviolabilidade do lar e do corpo humano.",
            "distratores": [
                "a vacina contra a varíola deveria ser ministrada exclusivamente a crianças nascidas de famílias nobres.",
                "o governo federal deveria distribuir gratuitamente moedas de ouro maciço para quem concordasse em vacinar-se.",
                "todos os médicos sanitaristas deveriam ser enforcados em praça pública por não usarem uniformes militares.",
                "a varíola não era uma doença perigosa e suas bolhas na pele deveriam ser cultivadas como bênçãos espirituais."
            ],
            "resolucao": "A Liga articulou argumentos jurídicos e morais contra a intrusão estatal: o governo não podia transformar o corpo do cidadão em cobaia forçada nem invadir sua casa sem mandado."
        },
        # Q40 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "No ensaio 'A Falsa Medida do Homem' (1981), o paleontólogo Stephen Jay Gould desmonta as premissas da craniometria e da psicometria do século XIX demonstrando que:",
            "correta": "os cientistas do século XIX manipulavam dados, enviesavam amostras e operavam a partir de preconceitos sociais a priori para 'provar' a suposta inferioridade de negros, mulheres e pobres.",
            "distratores": [
                "as teorias de Francis Galton estavam totalmente corretas e comprovaram que a inteligência humana depende do tamanho do nariz.",
                "os testes de QI medem com precisão matemática indiscutível a quantidade de neurônios que cada indivíduo herda dos pais.",
                "a medição do volume craniano é o único método científico seguro para determinar se uma pessoa se tornará criminosa.",
                "todos os experimentos do racismo científico foram realizados com perfeita isenção e pureza laboratorial desinteressada."
            ],
            "resolucao": "Gould provou que o racismo científico utilizava a aura de autoridade da ciência para disfarçar juízos de valor ideológicos e preconceitos de classe e de raça."
        }
    ]
    
    # 20 Difíceis (41 a 60)
    raw_dificil = [
        # Q41 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "Considere o texto a seguir de Auguste Comte em seu 'Curso de Filosofia Positiva' (1830):\\n\\n'Todas as nossas especulações estão inevitavelmente sujeitas, seja no indivíduo, seja na espécie, a passar sucessivamente por três estados teóricos distintos: o estado teológico ou fictício; o estado metafísico ou abstrato; e o estado positivo ou científico.'\\n\\nCom base na filosofia positiva, examine como essa lei teórica influenciou o projeto de República pretendido pelos militares brasileiros em 1889.",
            "correta": "Os militares positivistas encaravam a monarquia imperial e as lideranças civis tradicionais como resquícios dos estados teológico e metafísico, propondo uma República ditatorial guiada pela ciência, pela técnica e pela autoridade para assegurar a ordem e acelerar o progresso material.",
            "distratores": [
                "O pensamento comteano estimulou os oficiais a exigirem a restauração da Inquisição e o retorno ao estágio teológico subordinado ao papa de Roma.",
                "Os líderes militares utilizaram o positivismo para propor a abolição das forças armadas e a entrega do poder cívico a cooperativas camponesas.",
                "A doutrina comtiana foi rejeitada pelos professores da Academia Militar da Praia Vermelha por julgá-la favorável demais aos dogmas monárquicos.",
                "Os positivistas brasileiros propuseram a fragmentação territorial do Brasil em pequenas repúblicas autônomas chefiadas por operários fabris."
            ],
            "resolucao_etapas": [
                "Compreender a Lei dos Três Estados de Comte: o avanço necessário do pensamento humano do obscurantismo religioso para o ápice do rigor científico positivo.",
                "Analisar o diagnóstico dos militares da Praia Vermelha (liderados por Benjamin Constant): a monarquia era arcaica e a política liberal de partidos civis era caos metafísico estéril.",
                "Concluir que os positivistas projetaram a República como um governo tecnocrático forte capaz de conduzir o país à modernização industrial com ordem inegociável."
            ]
        },
        # Q42 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "Em 'O Homem Contra o Estado' (1884), o filósofo Herbert Spencer combateu veementemente as leis de amparo aos trabalhadores e à saúde pública aprovadas pelo Parlamento britânico. Avalie a articulação conceitual entre o Darwinismo Social spenceriano e a defesa intransigente do liberalismo econômico do 'laissez-faire'.",
            "correta": "Spencer sustentava que a concorrência econômica sem travas obedecia às leis universais da seleção natural; proteger os pobres e inaptos pela intervenção estatal seria uma artificialidade desastrosa que frearia o aprimoramento evolutivo da humanidade.",
            "distratores": [
                "O pensador propunha a confiscação das riquezas burguesas para criar uma previdência social compulsória financiada pelas indústrias de carvão.",
                "O Darwinismo Social defendia que o Estado deveria financiar hospitais públicos para transformar todos os doentes em soldados das forças navais.",
                "Spencer argumentava que a caridade privada dos mosteiros católicos era a única força capaz de acelerar a evolução das espécies biológicas.",
                "O autor considerava que a concorrência capitalista gerava preguiça e que o melhor caminho para a espécie humana era o retorno ao pastoreio comunitário."
            ],
            "resolucao_etapas": [
                "Compreender o axioma de Spencer: a sociedade humana é um superorganismo regido pelas mesmas leis naturais da sobrevivência do mais apto.",
                "Perceber que, sob essa ótica perversa, o sucesso financeiro era visto como índice de superioridade biológica e a miséria operária como incompetência genética natural.",
                "Concluir que qualquer lei trabalhista ou auxílio público era execrado como interferência anti-natural que preservava os 'degenerados' às custas do progresso dos 'aptos'."
            ]
        },
        # Q43 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "Ao analisar a gênese da Eugênia na Inglaterra vitoriana, o historiador Stephen Jay Gould observa que Francis Galton 'inventou a palavra eugênia em 1883 a partir do grego bem-nascido, movido pela obsessão estatística de quantificar a herança da genialidade e da eminência social'. De que maneira a eugênia de Galton subordinou a reprodução humana aos objetivos de controle do Estado?",
            "correta": "Galton propôs que a sociedade não deveria confiar na seleção natural cega, cabendo ao Estado intervir administrativamente para incentivar a procriação dos melhores espécimes humanos e esterilizar ou impedir o casamento dos indivíduos catalogados como degenerados.",
            "distratores": [
                "O projeto galtoniano defendia a extinção de qualquer controle médico sobre a população para incentivar o livre nascimento sem registros civis.",
                "A eugênia propunha que todas as crianças fossem educadas exclusivamente em mosteiros rurais isolados de qualquer teste de matemática.",
                "Galton utilizava a estatística para provar que a nobreza agrária era biologicamente inferior aos povos colonizados da África e da Ásia.",
                "A disciplina eugênica limitava-se unicamente ao cruzamento genético de cavalos e bois de corte, sem qualquer aplicação a seres humanos."
            ],
            "resolucao_etapas": [
                "Identificar o pressuposto galtoniano: a inteligência e o caráter moral são traços hereditários mensuráveis pela estatística (curva de Gauss).",
                "Compreender o projeto de engenharia social: a seleção artificial feita por criadores de animais deveria ser aplicada aos seres humanos pelo Estado.",
                "Concluir que a bifurcação entre eugênia positiva (reprodução seletiva de elites) e eugênia negativa (esterilização e segregação dos vulneráveis) abriu caminho para atrocidades estatais do século XX."
            ]
        },
        # Q44 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "No livro 'Pereira Passos: Um Haussmann Tropical', o historiador Jaime Larry Benchimol analisa as contradições da reforma urbana da capital federal no início do século XX. O projeto de transformar o Rio de Janeiro em uma 'Paris dos trópicos' revelou uma tensão estrutural porque:",
            "correta": "adotou uma concepção cosmética e elitista de modernização inspirada na Europa, expulsando autoritariamente a população trabalhadora do centro urbano sem qualquer plano habitacional e aprofundando o fosso social e geográfico da cidade.",
            "distratores": [
                "o governo republicano financiou a construção de palácios suntuosos para abrigar todos os operários e negros forros que trabalhavam nas docas.",
                "a reforma foi executada mediante um amplo plebiscito democrático no qual os moradores dos cortiços votaram a favor de suas próprias demolições.",
                "o prefeito Pereira Passos recusou qualquer modelo urbanístico estrangeiro e manteve as ruelas medievais coloniais intocadas para atrair turistas.",
                "as medidas sanitárias de Oswaldo Cruz fracassaram totalmente, provocando o aumento das taxas de contágio de varíola e febre amarela na capital."
            ],
            "resolucao_etapas": [
                "Contextualizar a reforma Pereira Passos (1902-1904): o Rio de Janeiro precisava ser modernizado para atrair capitais e investimentos estrangeiros e afastar a pecha de 'porto da peste'.",
                "Identificar o viés autoritário e segregacionista: a civilidade foi imposta pela picareta do Bota-Abaixo, destruindo habitações populares e abrindo bulevares para o desfile burguês.",
                "Concluir que essa modernização conservadora expulsou os pobres para as periferias e morros, lançando as raízes espaciais duradouras da favelização e da segregação socioespacial carioca."
            ]
        },
        # Q45 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "Considere o seguinte trecho da obra 'Os Bestializados' do historiador José Murilo de Carvalho:\\n\\n'A Revolta da Vacina não foi um ato de ignorância cega diante do progresso, mas uma rebelião em defesa da honra e da cidadania ferida de uma população que teve suas casas demolidas, sua subsistência precarizada e a intimidade de suas famílias invadida pelo poder policial de um Estado autoritário.'\\n\\nCom base na análise historiográfica, como esse evento complexifica a visão positivista tradicional que rotulava os insurgentes como 'bárbaros e atrasados'?",
            "correta": "O autor demonstra que a revolta popular mobilizou uma ética de dignidade e sobrevivência contra o autoritarismo sanitarista oligárquico, desmistificando o relato oficial que desqualificava as massas como ignorantes manipuladas por agitadores políticos.",
            "distratores": [
                "O texto confirma que a população amotinada pretendia apenas derrubar a República para entregar o Brasil ao controle da marinha imperial britânica.",
                "A passagem atesta que os insurgentes cariocas eram chefiados por médicos conspiradores que pretendiam vender vacinas falsificadas nos portos.",
                "O historiador comprova que os revoltosos recusavam qualquer remédio químico e exigiam que a cidade fosse governada por monges franciscanos.",
                "O trecho indica que a vacinação foi rejeitada unicamente porque as pessoas preferiam morrer de varíola a pagar impostos sobre o café exportado."
            ],
            "resolucao_etapas": [
                "Desconstruir a narrativa tradicional das elites da época, que tratavam a revolta como mero motim de plebeus ignorantes que 'tinham medo de agulha'.",
                "Resgatar as motivações materiais e morais reais: o ressentimento contra as remoções do Bota-Abaixo, o arrocho salarial e a invasão violenta de lares por agentes sanitários armados.",
                "Concluir que a revolta foi uma legítima manifestação de desespero cívico contra um projeto de modernização republicana excludente que não respeitava os direitos populares."
            ]
        },
        # Q46 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "A célebre divisa positivista de Auguste Comte formulada em sua plenitude era: 'O Amor por princípio, a Ordem por base e o Progresso por fim'. A mutilação dessa frase pelos líderes da República brasileira em 1889 (que suprimiram a referência ao 'Amor') expressou institucionalmente:",
            "correta": "a opção dos militares e positivistas brasileiros por um modelo político centrado na disciplina hierárquica, no controle social e no autoritarismo tecnocrático, esvaziando a dimensão humanista e fraterna da doutrina original.",
            "distratores": [
                "o compromisso da liderança republicana em entregar o governo civil para os trabalhadores da bacia leiteira mineira.",
                "a recusa dos oficiais em utilizarem armas de fogo nas fronteiras territoriais com os países vizinhos do Prata.",
                "a decisão dos fundadores da Igreja Positivista de adotarem o celibato compulsório para todos os cidadãos da nova República.",
                "a subordinação expressa das leis brasileiras aos dogmas das encíclicas do papa Leão XIII em Roma."
            ],
            "resolucao_etapas": [
                "Examinar o dístico comteano original: tríade que integrava Amor (sentimento), Ordem (estática social) e Progresso (dinâmica social).",
                "Analisar o corte promovido por Teixeira Mendes e pelos generais republicanos em 1889: a supressão do Amor revelou a primazia conferida à estabilidade e à coerção militar.",
                "Concluir que essa amputação simbolizou a natureza da República da espada e das oligarquias: um regime autoritário de ordem coercitiva e modernização pelo alto."
            ]
        },
        # Q47 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "Na obra 'O Espetáculo das Raças', a historiadora Lilia Moritz Schwarcz examina como as teorias raciais e eugênicas do século XIX foram recebidas pelas instituições científicas brasileiras (como as Faculdades de Medicina da Bahia e do Rio de Janeiro e os Institutos Históricos). A particularidade dessa recepção no Brasil residiu em:",
            "correta": "adaptar as teorias raciais europeias que condenavam a miscigenação, construindo a farsa teórica do branqueamento gradual que previa o desaparecimento dos traços negros no futuro do país.",
            "distratores": [
                "recusar categoricamente qualquer menção ao conceito de raça e defender a igualdade biológica universal e a demarcação de terras indígenas.",
                "exigir que todos os imigrantes brancos fossem esterilizados nos portos para proteger a hegemonia da cultura tupi-guarani nativa.",
                "proibir que médicos e cientistas lessem obras escritas por naturalistas europeus ou utilizassem microscópios nos laboratórios.",
                "adotar o modelo segregacionista de castas hindu, proibindo o comércio entre habitantes de cidades litorâneas e sertanejas."
            ],
            "resolucao_etapas": [
                "Mapear a contradição vivida pela intelectualidade brasileira: aplicar teorias europeias racistas (como as de Gobineau e Agassiz) que diziam que nações mestiças eram inviáveis.",
                "Identificar a solução de compromisso ideológica criada pelas elites nacionais: a teoria do 'branqueamento', segundo a qual a imigração europeia tornaria o Brasil branco em um século.",
                "Concluir que essa adaptação serviu para justificar o racismo institucional e marginalizar negros e indígenas sem inviabilizar o projeto de nação das classes dominantes."
            ]
        },
        # Q48 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "O conceito de 'Razão Instrumental' formulado posteriormente pela teoria crítica da Escola de Frankfurt (como nas análises de Theodor Adorno e Max Horkheimer) articula-se criticamente ao cientificismo triunfante do século XIX porque denuncia que:",
            "correta": "a razão técnica e científica, ao se dissociar de fins éticos e emancipatórios, converteu-se em um mecanismo frio de cálculo, eficiência burocrática e dominação do homem pela técnica.",
            "distratores": [
                "a ciência moderna deveria ser extinta e substituída pelas profecias dos adivinhos cortesãos da Antiguidade.",
                "os maquinários industriais foram criados exclusivamente para enriquecer as ordens monásticas contemplativas da Suíça.",
                "a matemática empírica é incapaz de prever fenômenos astronômicos simples como o eclipse solar periódico.",
                "os cientistas deveriam renunciar ao uso de telescópios e laboratórios para viverem como nômades caçadores no deserto."
            ],
            "resolucao_etapas": [
                "Compreender a crítica de Frankfurt à ilusão iluminista/positivista de que a técnica geraria automaticamente progresso moral e emancipação.",
                "Analisar o conceito de razão instrumental: a ciência rebaixada a instrumento de controle social, dominação imperialista e barbárie industrializada.",
                "Conectar essa reflexão aos horrores do século XX (Eugênia, Holocausto e bombas atômicas), que foram gestados pela cientifização desprovida de limites éticos."
            ]
        },
        # Q49 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "A respeito da relação entre o Higienismo e as políticas de controle da moralidade pública no século XIX e início do XX, os manuais médicos da época costumavam estigmatizar certos comportamentos sob a alegação de:",
            "correta": "que a libertinagem sexual, a vida noturna em bares populares e o desregramento da classe trabalhadora geravam degeneração biológica hereditária e enfraqueciam a força de trabalho da nação.",
            "distratores": [
                "que a prática de exercícios físicos em academias desportivas provocava o retorno à barbárie dos povos nômades pré-históricos.",
                "que os cidadãos devotos que frequentavam missas dominicais católicas transmitiam germes patogênicos pelas vestimentas escuras.",
                "que o aprendizado de física experimental nas escolas paroquiais causava cegueira irreversível nos jovens nobres.",
                "que o consumo de pão de trigo pelas classes populares encarecia o preço do minério de ferro exportado pela marinha."
            ],
            "resolucao_etapas": [
                "Perceber como a medicina higienista do século XIX fundiu categorias biológicas com preceitos morais e burgueses de disciplina e produtividade.",
                "Observar a criminalização do lazer e da boêmia popular: vícios, prostituição e alcoolismo eram tratados como sintomas de 'degeneração da raça'.",
                "Concluir que o discurso sanitário foi instrumentalizado como poderoso dispositivo de normatização comportamental da classe operária emergente."
            ]
        },
        # Q50 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "A historiadora Nancy Leys Stepan, em 'A Hora da Eugenia: Raça, Gênero e Nação na América Latina', destaca que o movimento eugênico latino-americano diferenciou-se do modelo anglo-saxão de Galton porque:",
            "correta": "adotou predominantemente uma linhagem de inspiração lamarckista e preventiva, enfatizando que melhorias na higiene social, na puericultura e no saneamento poderiam aprimorar hereditariamente as futuras gerações da nação.",
            "distratores": [
                "rejeitou qualquer cooperação com médicos sanitaristas e dedicou-se unicamente à importação de armas de fogo dos Estados Unidos.",
                "conseguiu aprovar leis de esterilização forçada em massa que castraram quimicamente toda a população masculina das capitais.",
                "defendeu a entrega da administração das faculdades de medicina para corporações de curandeiros indígenas do vale do rio Xingu.",
                "proibiu a vacinação obrigatória e fechou todas as enfermarias de isolamento contra a febre amarela e a peste."
            ],
            "resolucao_etapas": [
                "Identificar a especificidade da eugênia latina (França, Brasil, Argentina): a influência do neo-lamarckismo (herança de caracteres adquiridos pelo meio).",
                "Compreender a articulação entre sanitarismo e eugênia preventiva: como as elites não podiam exterminar a maioria mestiça, apostaram no saneamento e na educação profilática como forma de aprimoramento racial.",
                "Contrastar com o modelo mendeliano duro e segregacionista dos EUA e Alemanha (que priorizava esterilizações compulsórias cirúrgicas e segregação racial inflexível)."
            ]
        },
        # Q51 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "No manifesto comtiano 'Discurso sobre o Espírito Positivo' (1844), Auguste Comte sintetiza a finalidade social e política da ciência positiva na célebre fórmula: 'Saber para prever, a fim de prover'. No campo da governança política, essa máxima traduziu-se na convicção de que:",
            "correta": "a sociedade moderna deve ser gerida racionalmente por tecnocratas e cientistas com base em leis empíricas comprovadas, eliminando a dependência de debates parlamentares caóticos e da soberania popular das urnas.",
            "distratores": [
                "as leis do Estado devem ser reveladas por meio de transes místicos em sessões de astrologia nos tribunais de justiça.",
                "a população analfabeta deve assumir a totalidade dos ministérios federais para garantir a paridade de armas cívica.",
                "os recursos monetários do tesouro público devem ser doados integralmente às congregações de frades mendicantes.",
                "o comércio exterior marítimo deve ser extinto para impedir a circulação de tecidos de algodão entre as nações."
            ],
            "resolucao_etapas": [
                "Analisar a epistemologia comteana da ação: a ciência desvenda leis invariáveis, permitindo antecipar os fatos e intervir eficazmente sobre eles.",
                "Transpor a fórmula para a teoria política do positivismo: o governo não é matéria de opinião retórica ou disputa partidária de deputados, mas de gestão científica por especialistas.",
                "Concluir que essa postura fundamentou o autoritarismo tecnocrático e a desconfiança em relação aos mecanismos da democracia representativa."
            ]
        },
        # Q52 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "A respeito do poema 'O Fardo do Homem Branco' (1899), escrito pelo britânico Rudyard Kipling durante a guerra imperialista dos EUA nas Filipinas, examine a seguinte estrofe:\\n\\n'Tomai o fardo do homem branco, / Enviai vossos melhores filhos, / Condenai vossos rebentos ao exílio, / Para servir às necessidades dos vossos cativos.'\\n\\nA análise histórica dessa fonte literária demonstra que ela operava como:",
            "correta": "uma justificativa ideológica revestida de abnegação moral cristã e científica, apresentando a pilhagem colonial e a violência bélica como um sacrifício civilizatório generoso suportado pelas nações brancas.",
            "distratores": [
                "uma denúncia humanista dos massacres praticados pelas tropas de infantaria naval americana no Pacífico oriental.",
                "um apelo desesperado para que os povos colonizados invadissem a Europa e queimassem as fábricas industriais de Londres.",
                "um tratado diplomático de paz assinado entre generais filipinos e armadores navais das empresas açucareiras de Havana.",
                "uma sátira comediante destinada a zombar dos generais britânicos que recusavam utilizar armas de fogo em campanhas."
            ],
            "resolucao_etapas": [
                "Contextualizar a produção de Kipling: a apologia ao imperialismo no apogeu da expansão neocolonial no Sudeste Asiático e na África.",
                "Desconstruir a inversão de papéis no poema: o colonizador agressor apresenta-se como 'vítima de um dever penoso' que carrega o 'fardo' de civilizar cativos ingratos.",
                "Concluir que o poema sintetiza a aliança entre o racismo pseudocientífico do século XIX e a retórica moral imperialista que encobria a exploração econômica e o massacre de populações nativas."
            ]
        },
        # Q53 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "Ao analisar a gênese da 'Psicometria' e a aplicação dos testes de QI nos recrutas do exército dos Estados Unidos durante a Primeira Guerra Mundial (os testes Exército Alfa e Beta), a historiografia contemporânea aponta que o resultado que classificou metade dos soldados brancos e a quase totalidade dos soldados negros como 'débeis mentais' decorreu de:",
            "correta": "uma confusão metodológica deliberada entre inteligência inata biológica e familiaridade cultural com a língua inglesa e a vida urbana de classe média americana.",
            "distratores": [
                "um erro tipográfico que inverteu os gabaritos das provas durante a impressão das matrizes gráficas em Washington.",
                "uma sabotagem promovida por espiões alemães que alteraram os cartões de resposta antes do envio aos quartéis.",
                "uma epidemia repentina de meningite bacteriana que afetou a visão de todos os recrutas convocados para a guerra.",
                "a recusa consciente de todos os soldados americanos em participarem dos combates armados na Europa ocidental."
            ],
            "resolucao_etapas": [
                "Examinar o conteúdo dos primeiros testes em massa de QI: perguntas culturalmente enviesadas sobre marcas de produtos, esportes locais e vocabulário erudito anglo-saxão.",
                "Observar que imigrantes não falantes de inglês e negros espoliados pela segregação Jim Crow pontuavam mal devido à falta de instrução formal e exclusão social.",
                "Concluir que psicólogos eugenistas (como Robert Yerkes) utilizaram esses resultados fraudulentos para legitimar o preconceito racial e as leis anti-imigração nos EUA."
            ]
        },
        # Q54 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "No contexto da modernização da capital brasileira no início da República Velha, a associação promovida pelos médicos higienistas entre 'doença física' e 'desordem moral' teve como impacto social direto sobre os cortiços:",
            "correta": "a estigmatização da habitação operária como antro de criminalidade, contágio epidêmico e conspiração política, legitimando o uso da força policial para expulsar famílias e abrir espaço para o capital imobiliário.",
            "distratores": [
                "a concessão de subsídios estatais para que os inquilinos comprassem os prédios onde moravam e fundassem sindicatos.",
                "a obrigatoriedade de que os proprietários de cortiços contratassem médicos particulares para atenderem os moradores em domicílio.",
                "a aprovação de uma lei que proibia qualquer cobrança de aluguel residencial em toda a zona urbana do Rio de Janeiro.",
                "a proteção dos cortiços históricos como patrimônio arquitetônico nacional inviolável pelas tropas do exército."
            ],
            "resolucao_etapas": [
                "Analisar o discurso médico-sanitário da época: o cortiço era descrito com metáforas pejorativas ('chagas', 'tumores', 'viveiros de miasmas e vícios').",
                "Perceber como a patologização da pobreza serviu de justificativa técnica asséptica para a limpeza social de áreas urbanas valorizadas.",
                "Concluir que essa retórica viabilizou a destruição violenta do Bota-Abaixo, transferindo o solo central da cidade para as elites comerciais e financeiras."
            ]
        },
        # Q55 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "A respeito do caso judicial 'Buck v. Bell' (1927) da Suprema Corte dos EUA, a juíza e historiadora contemporânea de bioética assinala que a condenação de Carrie Buck à esterilização forçada foi sustentada pela tese de que o Estado tem o direito de 'prevenir que sejamos inundados de incompetência'. O paradoxo ético e histórico dessa sentença consistiu no fato de que:",
            "correta": "uma das democracias constitucionais mais avançadas do mundo ocidental utilizou seu mais alto tribunal para anular os direitos fundamentais do corpo de seus cidadãos mais vulneráveis, servindo de modelo admirado e copiado anos depois pela legislação eugênica nazista na Alemanha.",
            "distratores": [
                "o tribunal americano exigiu que todas as despesas médicas da cirurgia fossem pagas por sindicatos industriais de ferrovias.",
                "a Suprema Corte dos EUA determinou a reintrodução da escravidão de cidadãos nobres falidos nas lavouras do sul.",
                "a sentença foi anulada na semana seguinte após um pedido formal de desculpas assinado pelo presidente em exercício.",
                "a decisão judicial proibia a vacinação contra varíola em todas as cidades com mais de cem mil habitantes."
            ],
            "resolucao_etapas": [
                "Compreender o caso Buck v. Bell: a jovem Carrie Buck foi julgada 'débil mental e promíscua' (quando na verdade havia sido vítima de estupro) e condenada à esterilização forçada.",
                "Apreender o alcance da jurisprudência: o voto do célebre juiz Oliver Wendell Holmes Jr. legalizou a intervenção coercitiva do Estado sobre os corpos em nome do 'bem-estar genético'.",
                "Conectar com o cenário internacional: advogados de médicos nazistas no Tribunal de Nuremberg em 1946 utilizaram exatamente a jurisprudência americana de Buck v. Bell para justificar suas leis de higiene racial."
            ]
        },
        # Q56 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "A teoria positivista comtiana estabelece uma divisão rigorosa entre 'Estática Social' e 'Dinâmica Social'. A Estática Social estuda as condições fundamentais da existência coletiva (a família, a hierarquia, a religião, a propriedade e a submissão), postulando que:",
            "correta": "a sociedade humana necessita de uma ordem estrutural e de estabilidade permanente para que qualquer progresso cumulativo sustentável possa ocorrer sem degenerar em anarquia.",
            "distratores": [
                "as revoluções operárias armadas devem ocorrer semestralmente para purificar os tribunais da corrupção e da burocracia.",
                "as instituições estatais devem ser abolidas espontaneamente para que o ser humano viva em pequenos clãs sem regras cívicas.",
                "a família tradicional e a propriedade privada são vícios medievais que a ciência deve erradicar imediatamente das capitais.",
                "as ordens clericais da Igreja de Roma devem assumir o comando de todos os parlamentos e academias científicas do país."
            ],
            "resolucao_etapas": [
                "Definir a Estática Social comteana: a teoria da ordem, da coesão social e da subordinação aos órgãos estruturais da sociedade.",
                "Articular com a Dinâmica Social: a teoria do progresso, do desenvolvimento científico e do aprimoramento material contínuo.",
                "Concluir que na arquitetura positivista o progresso é apenas o desenvolvimento necessário da ordem; por isso qualquer rebelião que ameace a estabilidade estática é combatida como patológica."
            ]
        },
        # Q57 -> B
        {
            "hab": "EM13CHS105",
            "enunciado": "A expedição punitiva europeia contra a rebelião dos Boxers na China (1900-1901), na qual oito potências imperialistas uniram-se para saquear Pequim e esmagar a resistência nacionalista chinesa, foi justificada ideologicamente pelo imperador alemão Guilherme II em seu infame discurso 'dos Hunos'. Esse episódio corporificou o ápice do:",
            "correta": "racismo imperialista e da histeria do 'Perigo Amarelo', na qual os povos asiáticos que resistiam à dominação neocolonial eram desumanizados pela propaganda pseudocientífica como selvagens a serem esmagados sem piedade.",
            "distratores": [
                "pacifismo anabatista internacional que exigia a destruição de todos os canhões de artilharia dos reinos ocidentais.",
                "movimento higienista que pretendia vacinar gratuitamente toda a população de camponeses da bacia do rio Amarelo.",
                "projeto iluminista de Montesquieu voltado a fundar uma república constitucional com tripartição de poderes na Ásia.",
                "esforço das academias de medicina europeias para aprenderem técnicas de acupuntura tradicional chinesa com monges."
            ],
            "resolucao_etapas": [
                "Contextualizar a Revolta dos Boxers: insurgência patriótica chinesa contra a pilhagem econômica e a humilhação imposta pelas potências colonialistas ocidentais.",
                "Analisar o discurso de Guilherme II: exortava suas tropas a agirem como os guerreiros hunos de Átila, não fazendo prisioneiros e incutindo terror por mil anos.",
                "Concluir que o Darwinismo Social e a ideologia da supremacia branca serviram como aval retórico para massacres brutais e pilhagens de tesouros nacionais em solo asiático."
            ]
        },
        # Q58 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "No romance naturalista 'O Cortiço' (1890), de Aluísio Azevedo, o autor constrói personagens cujos destinos morais são moldados rigidamente pela tese determinista do meio ambiente e da hereditariedade (como o português Jerônimo, que se 'degenera' e se afeiçoa à cachaça e ao violão após mudar-se para o cortiço). Esse romance ilustra como:",
            "correta": "a literatura naturalista brasileira transpunha diretamente os postulados deterministas do positivismo e do cientificismo racial para a ficção, representando o ambiente popular e a miscigenação como forças atávicas de degradação do caráter.",
            "distratores": [
                "os escritores do final do século XIX apoiavam as revoltas operárias armadas contra as reformas urbanas de Paris e do Rio.",
                "os autores românticos celebravam a superioridade moral dos escravizados africanos frente à corrupção da burguesia de Londres.",
                "a literatura brasileira do período mantinha-se totalmente isolada das teorias científicas e biológicas em voga na Europa.",
                "os romances naturalistas recusavam qualquer menção ao meio físico para focar unicamente em orações de monges contemplativos."
            ],
            "resolucao_etapas": [
                "Identificar a influência do determinismo hipolitiano (Hippolyte Taine: raça, meio e momento) na estética naturalista do final do século XIX.",
                "Observar a animalização dos personagens no romance de Aluísio Azevedo: o cortiço funciona como um organismo vivo contagioso que transforma e degrada os corpos.",
                "Concluir que a literatura naturalista operou como caixa de ressonância dos preconceitos científicos da época, reforçando o pavor das elites urbanas perante a convivência nos cortiços populares."
            ]
        },
        # Q59 -> D
        {
            "hab": "EM13CHS503",
            "enunciado": "A respeito do papel desempenhado pela bacteriologia (desenvolvida por Louis Pasteur e Robert Koch) nas reformas sanitaristas da virada do século XIX para o XX, a historiografia da medicina assinala que a descoberta dos microrganismos patogênicos provocou uma importante mudança de paradigma:",
            "correta": "superou a antiga teoria miasmática (que atribuía as doenças aos maus odores do ar), permitindo identificar agentes infecciosos específicos e vetores transmissores, mas foi muitas vezes associada de forma autoritária à perseguição de classes marginalizadas como portadoras do contágio.",
            "distratores": [
                "provocou o abandono imediato de qualquer pesquisa médica laboratorial em favor de tratamentos exclusivamente baseados em sangrias medievais.",
                "levou os governantes europeus a ordenarem a destruição de todos os microscópios ópticos por considerá-los ferramentas heréticas.",
                "demonstrou que todas as infecções do corpo humano eram provocadas pela ingestão excessiva de água tratada nos encanamentos públicos.",
                "fez com que os tribunais de inquisição voltassem a queimar médicos acusados de inventarem monstros invisíveis a olho nu."
            ],
            "resolucao_etapas": [
                "Compreender a transição teórica na medicina: do paradigma miasmático (doenças causadas por emanações podres de pântanos e lixo) para a teoria microbiana de Pasteur e Koch.",
                "Identificar a nova precisão sanitária: isolamento de vírus e bactérias e combate a vetores (mosquitos da febre amarela, pulgas dos ratos na peste).",
                "Observar a distorção social: as classes populares continuaram sendo tratadas pelo higienismo autoritário como se fossem o próprio microrganismo contagioso a ser erradicado do centro das cidades."
            ]
        },
        # Q60 -> E
        {
            "hab": "EM13CHS504",
            "enunciado": "Ao examinar em perspectiva de longa duração o legado perverso do Darwinismo Social e da Eugênia sobre a história humana no século XX, cientistas sociais e bioeticistas concluem que a maior lição civilizatória desse período consiste em:",
            "correta": "compreender que a ciência não é uma atividade pura e isenta de ideologias, devendo suas investigações e aplicações tecnológicas estarem subordinadas a rígidos limites éticos e ao respeito inegociável aos Direitos Humanos Fundamentais e à dignidade de todo ser humano.",
            "distratores": [
                "restringir as pesquisas em genética humana apenas às famílias que possuam títulos de barões e condes do império austríaco.",
                "proibir que médicos e biólogos realizem experimentos laboratoriais sobre a cura de patologias hereditárias graves.",
                "autorizar os parlamentos nacionais a restabelecerem a esterilização compulsória de quem discordar das decisões de governo.",
                "entregar a gestão da saúde pública mundial para comissões militares que realizem o confisco de remédios nas farmácias populares."
            ],
            "resolucao_etapas": [
                "Sintetizar o percurso histórico do cientificismo do século XIX: como a divinização da razão instrumental e o racismo biológico culminaram nos horrores do imperialismo e do nazismo.",
                "Reconhecer a invenção da moderna Bioética (a partir do Código de Nuremberg de 1947 e da Declaração Universal de 1948) como resposta jurídica contra o abuso de pesquisas sobre corpos humanos sem consentimento.",
                "Concluir que o imperativo da civilidade moderna é garantir que o avanço biotecnológico sirva à proteção da vida e à justiça social, jamais à segregação e à desumanização de classes e grupos étnicos."
            ]
        }
    ]
    
    all_raw = raw_basico + raw_inter + raw_dificil
    
    processed_questions = []
    
    for i, data in enumerate(all_raw, start=1):
        target_gab = cycle[(i - 1) % 5]
        nivel = "basico" if i <= 20 else ("intermediario" if i <= 40 else "dificil")
        
        opts = {}
        distratores_list = list(data["distratores"])
        
        for letter in ["A", "B", "C", "D", "E"]:
            if letter == target_gab:
                opts[letter.lower()] = data["correta"]
            else:
                opts[letter.lower()] = distratores_list.pop(0)
                
        q_obj = {
            "num": i,
            "nivel": nivel,
            "hab": data["hab"],
            "enunciado": data["enunciado"],
            "opts": opts,
            "gabarito": target_gab,
        }
        if nivel in ["basico", "intermediario"]:
            q_obj["resolucao"] = data["resolucao"]
        else:
            q_obj["resolucao_etapas"] = data["resolucao_etapas"]
            
        processed_questions.append(q_obj)
        
    lines = []
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Cientifização das Relações Sociais e a Fé Cega no Progresso: O Positivismo de Auguste Comte (A Lei dos Três Estados e a Filosofia da Ordem e Progresso) e sua Influência nos Militares da Proclamação da República Brasileira; As Reformas Urbanas Higienistas (Haussmann em Paris e Pereira Passos no Rio de Janeiro); A Distorção Ideológica da Teoria da Evolução de Charles Darwin: O Darwinismo Social de Herbert Spencer e Francis Galton (A Criação da Eugênia); O Uso da Ciência para Justificar o Imperialismo, A Desigualdade de Classes e o Racismo Institucional."
ebook_fonte: "em-his-c48-ciencia-seculo-xix-positivismo-higienismo-darwinismo-social.md"
habilidades: "EM13CHS102, EM13CHS105, EM13CHS502, EM13CHS503, EM13CHS504"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# A Cientifização das Relações Sociais e a Fé Cega no Progresso: O Positivismo de Auguste Comte (A Lei dos Três Estados e a Filosofia da Ordem e Progresso) e sua Influência nos Militares da Proclamação da República Brasileira; As Reformas Urbanas Higienistas (Haussmann em Paris e Pereira Passos no Rio de Janeiro); A Distorção Ideológica da Teoria da Evolução de Charles Darwin: O Darwinismo Social de Herbert Spencer e Francis Galton (A Criação da Eugênia); O Uso da Ciência para Justificar o Imperialismo, A Desigualdade de Classes e o Racismo Institucional.

"""
    lines.append(header)
    lines.append("## Nível Básico (Questões 1-20)\n")
    for q in processed_questions:
        if q["num"] == 21:
            lines.append("## Nível Intermediário (Questões 21-40)\n")
        elif q["num"] == 41:
            lines.append("## Nível Difícil (Questões 41-60)\n")
            
        lines.append(f"<!-- id: q{q['num']:02d} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['nivel']} | objeto: a-cientifizacao-das-relacoes-sociais -->")
        lines.append(f"### Questão {q['num']:02d}\n")
        lines.append(f"{q['enunciado']}\n")
        for let in ["a", "b", "c", "d", "e"]:
            lines.append(f"{let}) {q['opts'][let]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito']}\n")
        
        if q["nivel"] in ["basico", "intermediario"]:
            lines.append(f"**Resolução:**\n{q['resolucao']}\n")
        else:
            lines.append("**Resolução Detalhada:**")
            for e_idx, etapa in enumerate(q["resolucao_etapas"], start=1):
                lines.append(f"- **Etapa {e_idx}:** {etapa}")
            lines.append("")
            
    referencias = """## Referências

- BENCHIMOL, Jaime Larry. *Pereira Passos: Um Haussmann Tropical*. Rio de Janeiro: Secretaria Municipal de Cultura, 1992.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- CARVALHO, José Murilo de. *A Formação das Almas: O Imaginário da República no Brasil*. São Paulo: Companhia das Letras, 1990.
- CARVALHO, José Murilo de. *Os Bestializados: O Rio de Janeiro e a República que não Foi*. São Paulo: Companhia das Letras, 1987.
- COMTE, Auguste. *Curso de Filosofia Positiva / Discurso sobre o Espírito Positivo*. Coleção Os Pensadores. São Paulo: Abril Cultural, 1978.
- DARWIN, Charles. *A Origem das Espécies*. Tradução de John Green. São Paulo: Martin Claret, 2014.
- GOULD, Stephen Jay. *A Falsa Medida do Homem*. São Paulo: Martins Fontes, 2014.
- HABERMAS, Jürgen. *A Ideologia da Sociedade Científica*. Lisboa: Edições 70, 1987.
- SCHWARCZ, Lilia Moritz. *O Espetáculo das Raças: Cientistas, Instituições e Questão Racial no Brasil (1870-1930)*. São Paulo: Companhia das Letras, 1993.
- STEPAN, Nancy Leys. *A Hora da Eugenia: Raça, Gênero e Nação na América Latina*. Rio de Janeiro: Editora Fiocruz, 2005.
"""
    lines.append(referencias)
    
    conteudo = "\n".join(lines)
    with open("temp_draft_c48.md", "w", encoding="utf-8") as f_out:
        f_out.write(conteudo)
    print("temp_draft_c48.md gerado com sucesso!")

    gabs = [q["gabarito"] for q in processed_questions]
    print("Contagem de gabaritos:", Counter(gabs))

if __name__ == "__main__":
    generate_c48()

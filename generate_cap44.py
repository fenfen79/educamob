# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de História EM - Capítulo 44
Objeto de Conhecimento: A Luta Indígena Contemporânea: Demarcação Territorial, Marco Temporal e Vozes Originárias
Total de questões: 60 (20 básicas, 20 intermediárias, 20 difíceis com 3 etapas)
Gabaritos balanceados: 12 A, 12 B, 12 C, 12 D, 12 E (ciclo A->B->C->D->E)
Zero cifrão, zero jargão pedante, conformidade estrita de mundo fechado.
"""

import sys
import re

def create_c44_script():
    output_path = "build_his_em_c44.py"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write('''# -*- coding: utf-8 -*-
"""
Script de geração dos 60 exercícios do Capítulo 44 de História EM.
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
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "criacao-do-spi-marechal-rondon",
        "enunciado": "Criado em 1910 durante o governo do presidente Nilo Peçanha e chefiado pelo marechal Cândido Rondon, o Serviço de Proteção aos Índios (SPI) orientava-se pelo lema humanista 'morrer se preciso for, matar nunca'. Contudo, do ponto de vista sociopolítico, a doutrina estatal do órgão caracterizava-se por:",
        "opts": {
            "a": "Uma tutela paternalista e positivista que tratava os indígenas como sujeitos relativamente incapazes, cujo destino inevitável seria a aculturação e a integração gradual à comunhão nacional.",
            "b": "Reconhecer a plena autonomia jurídica dos povos originários para formarem repúblicas soberanas independentes do Brasil.",
            "c": "Proibir o contato de engenheiros militares com quaisquer comunidades indígenas da bacia amazônica.",
            "d": "Exigir a conversão forçada de todos os povos nativos ao culto calvinista holandês.",
            "e": "Determinar a privatização imediata de todas as florestas públicas para exploração por mineradoras estrangeiras."
        },
        "gabarito": "a",
        "resolucao": "O SPI rompeu com o extermínio armado direto, mas operava sob a ideologia da tutela: considerava os indígenas 'selvagens' em transição para a civilização, visando integrá-los como trabalhadores rurais aculturados."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "relatorio-figueiredo-1967-extincao-spi",
        "enunciado": "Elaborado em 1967 pelo procurador Jader de Figueiredo Correia a pedido do Ministério do Interior, o estarrecedor documento conhecido como 'Relatório Figueiredo' revelou:",
        "opts": {
            "a": "A descoberta de cidades arqueológicas construídas em pedra polida no interior do Amapá.",
            "b": "Práticas generalizadas de corrupção, tortura, trabalho escravo, grilagem de terras e massacres de populações indígenas praticados por funcionários do próprio SPI, levando à extinção do órgão e à criação da Funai.",
            "c": "O apoio militar de tribos amazônicas a forças guerrilheiras que atuavam na fronteira com o Peru.",
            "d": "A redução a zero de todos os casos de malária e sarampo nas aldeias ribeirinhas.",
            "e": "A celebração de um tratado de livre comércio entre chefes indígenas e indústrias farmacêuticas da Europa."
        },
        "gabarito": "b",
        "resolucao": "O Relatório Figueiredo denunciou atrocidades sistemáticas (incluindo introdução deliberada de varíola e bombardeios de aldeias com dinamite), provocando escândalo internacional que levou o regime militar a extinguir o SPI e fundar a Funai em 1967."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS204",
        "dificuldade": "basico",
        "objeto": "ditadura-militar-grandes-obras-amazonia",
        "enunciado": "Durante a ditadura civil-militar (1964–1985), o projeto geopolítico de ocupação da Amazônia sob o lema 'Integrar para não entregar' resultou em:",
        "opts": {
            "a": "Demarcação imediata e integral de todas as terras tradicionais ocupadas por povos originários.",
            "b": "Suspensão de incentivos fiscais concedidos a fazendeiros criadores de gado no vale do Araguaia.",
            "c": "Abertura de gigantescas rodovias de penetração (como a Transamazônica e a Perimetral Norte) e construção de hidrelétricas que cortaram territórios ancestrais, dizimando aldeias inteiras por conflitos e epidemias.",
            "d": "Fechamento de garimpos de ouro e bauxita em reservas ambientais demarcadas da bacia do rio Negro.",
            "e": "Proibição da entrada de madeireiras e mineradoras nos vales dos rios Xingu e Tapajós."
        },
        "gabarito": "c",
        "resolucao": "A doutrina militar tratava a floresta como 'vazio demográfico'; grandes obras de infraestrutura como a Transamazônica (BR-230) rasgaram terras tradicionais sem consulta prévia, provocando mortes em massa de povos isolados."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS204",
        "dificuldade": "basico",
        "objeto": "etnocidio-waimiri-atroari-balbina",
        "enunciado": "O relatório final da Comissão Nacional da Verdade (CNV), publicado em 2014, documentou o massacre e a morte de mais de dois mil indígenas do povo Waimiri-Atroari no norte do país durante o regime militar, causados principalmente pela:",
        "opts": {
            "a": "Seca prolongada que atingiu as cabeceiras dos afluentes do rio São Francisco.",
            "b": "Guerra armada travada entre clãs rivais pelo controle do comércio de castanhas.",
            "c": "Erupção de vulcões submarinos na costa litorânea da bacia de Santos.",
            "d": "Construção da rodovia BR-174 e o alagamento forçado de centenas de milhares de hectares de suas terras ancestrais para a formação do reservatório da Usina Hidrelétrica de Balbina.",
            "e": "Migração voluntária de todas as famílias para bairros industriais da cidade de Manaus."
        },
        "gabarito": "d",
        "resolucao": "O povo Waimiri-Atroari sofreu ataques aéreos, incursões armadas do Exército na abertura da rodovia BR-174 e teve suas aldeias submersas pela desastrosa hidrelétrica de Balbina, reduzindo sua população drasticamente."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "artigo-231-constituicao-1988-direitos-originarios",
        "enunciado": "O Artigo 231 da Constituição Cidadã de 1988 representou uma das maiores conquistas históricas do movimento indígena ao consagrar que:",
        "opts": {
            "a": "Os povos indígenas devem ser assimilados à cultura urbana no prazo de dez anos.",
            "b": "As terras indígenas devem ser loteadas e vendidas no mercado imobiliário privado.",
            "c": "A Funai possui autorização judicial para arrendar reservas a companhias de celulose.",
            "d": "Os dialetos originários ficam proibidos em escolas e postos de atendimento de saúde.",
            "e": "São reconhecidos aos indígenas sua organização social, costumes, línguas, crenças e tradições, e os direitos originários sobre as terras que tradicionalmente ocupam, competindo à União demarcá-las e protegê-las."
        },
        "gabarito": "e",
        "resolucao": "O Artigo 231 encerrou formalmente o século da tutela integracionista, reconhecendo a legitimidade perene das identidades originárias e o direito originário (congênito e inalienável) à posse de suas terras tradicionais."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "artigo-232-capacidade-processual-indigena",
        "enunciado": "Complementando a ruptura com o antigo Estatuto do Índio de 1973, o Artigo 232 da Constituição Federal de 1988 garantiu aos indígenas, suas comunidades e organizações:",
        "opts": {
            "a": "Capacidade jurídica e processual plena para ingressar em juízo em defesa de seus direitos e interesses, intervindo o Ministério Público em todos os atos do processo.",
            "b": "Obrigação de obter autorização prévia de delegados da polícia civil para realizar assembleias de aldeia.",
            "c": "Proibição expressa de contratar advogados particulares para representá-los perante tribunais federais.",
            "d": "Tutela compulsória vitalícia exercida por oficiais de infantaria das Forças Armadas.",
            "e": "Subordinação hierárquica irrestrita a ordens de juízes de varas de família municipais."
        },
        "gabarito": "a",
        "resolucao": "O Art. 232 superou a condição de 'relativamente incapazes': os indígenas deixaram de ser representados obrigatoriamente pelo órgão tutor e passaram a poder processar o Estado e invasores diretamente nos tribunais."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS302",
        "dificuldade": "basico",
        "objeto": "definicao-marco-temporal-tese-juridica",
        "enunciado": "A controversa tese jurídica do 'Marco Temporal', defendida por setores ruralistas e do agronegócio no Brasil, sustenta a premissa de que:",
        "opts": {
            "a": "Os povos originários devem pagar tributos alfandegários retroativos pela utilização de rios navegáveis.",
            "b": "Os povos indígenas só teriam direito à demarcação de suas terras tradicionais se estivessem fisicamente sob sua posse em 5 de outubro de 1988 (data da promulgação da Constituição) ou se comprovassem conflito judicial possessório contínuo naquela data exata.",
            "c": "Todas as reservas florestais da Amazônia legal devem ser desativadas até o ano de 2050.",
            "d": "A exploração mineral de bauxita em terras protegidas é permitida sem necessidade de estudo de impacto ambiental.",
            "e": "Apenas etnias que utilizem vestimentas de algodão branco possuem direito à posse da terra."
        },
        "gabarito": "b",
        "resolucao": "O Marco Temporal condiciona o direito territorial à presença física no dia 5 de outubro de 1988, ignorando que dezenas de etnias foram violentamente expulsas, assassinadas ou forçadas a fugir de suas terras antes daquela data."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS302",
        "dificuldade": "basico",
        "objeto": "stf-rejeicao-marco-temporal-setembro-2023",
        "enunciado": "Em 21 de setembro de 2023, o plenário do Supremo Tribunal Federal (STF) concluiu o histórico julgamento do Recurso Extraordinário (RE) 1.017.365 (caso do povo Xokleng em Santa Catarina), decidindo por maioria de nove votos contra dois que:",
        "opts": {
            "a": "O marco temporal deve ser estendido a todas as propriedades rurais privadas da região Sul.",
            "b": "As terras indígenas devem ser administradas por cooperativas de mineradores de carvão mineral.",
            "c": "A tese do Marco Temporal é inconstitucional, uma vez que o direito dos povos originários à terra tradicional é originário e congênito, não dependendo de uma data arbitrária de ocupação em 1988.",
            "d": "A Funai deve suspender imediatamente todos os estudos técnicos de identificação territorial.",
            "e": "Os processos demarcatórios devem ser submetidos à homologação de embaixadas estrangeiras."
        },
        "gabarito": "c",
        "resolucao": "O STF rejeitou o marco temporal, reafirmando a teoria do indigenato: o direito à posse tradicional é anterior à formação do próprio Estado brasileiro e a expulsão violenta pelo esbulho não extingue a posse imemorial."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS605",
        "dificuldade": "basico",
        "objeto": "acampamento-terra-livre-atl-brasilia",
        "enunciado": "Realizado anualmente em Brasília desde 2004, o Acampamento Terra Livre (ATL) consolidou-se como a maior mobilização política indígena do Brasil, reunindo milhares de lideranças para:",
        "opts": {
            "a": "Apoiar a redução orçamentária do Ministério da Saúde em hospitais da capital.",
            "b": "Defender a construção de pistas de pouso para jatos executivos na Esplanada dos Ministérios.",
            "c": "Proibir o uso de microfones e caixas de som em reuniões sindicais de operários da construção civil.",
            "d": "Pautar a demarcação imediata das terras indígenas, denunciar invasões e ameaças de grileiros e garimpeiros e articular a resistência política e jurídica dos povos originários perante os Três Poderes da República.",
            "e": "Exigir a conversão forçada de áreas de preservação permanente em fazendas monocultoras de soja."
        },
        "gabarito": "d",
        "resolucao": "O ATL reúne mais de cem povos indígenas na capital federal, convertendo a Esplanada em espaço de assembleia, cânticos, debates legislativos e manifestações contra projetos de retrocesso territorial."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS605",
        "dificuldade": "basico",
        "objeto": "apib-articulacao-povos-indigenas-brasil",
        "enunciado": "Fundada em 2009 durante o Acampamento Terra Livre, a Articulação dos Povos Indígenas do Brasil (APIB) desempenha um papel de vanguarda na governança originária ao:",
        "opts": {
            "a": "Subordinar todas as decisões de caciques comunitários a ordens emanadas do Ministério da Defesa.",
            "b": "Limitar sua atuação à comercialização de artesanato de palha em aeroportos internacionais.",
            "c": "Proibir a participação de mulheres jovens em conferências ambientais globais da ONU.",
            "d": "Defender a anulação de todos os processos judiciais que investigam invasões ilegais de madeireiros.",
            "e": "Unificar regionalmente os movimentos indígenas de todo o país (Amazônia, Nordeste, Sul, Sudeste e Centro-Oeste) em uma representação política nacional e internacional unificada e combativa."
        },
        "gabarito": "e",
        "resolucao": "A APIB articulou entidades de base de todo o Brasil (como COIAB, APOINME, ARPIN), levando denúncias contra o genocídio indígena ao Tribunal Penal Internacional em Haia e à cúpula dos Três Poderes em Brasília."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS605",
        "dificuldade": "basico",
        "objeto": "ministerio-dos-povos-indigenas-2023",
        "enunciado": "Criado em janeiro de 2023 pelo governo federal, o inédito Ministério dos Povos Indígenas (MPI), chefiado pela líder indígena Sônia Guajajara, representou um marco histórico na política brasileira ao:",
        "opts": {
            "a": "Garantir aos povos originários a gestão direta das políticas de Estado sobre demarcação de terras, direitos originários e proteção territorial a partir de seus próprios protagonistas históricos.",
            "b": "Extinguir a Funai e transferir todos os servidores públicos federais para o Ministério da Agricultura.",
            "c": "Proibir manifestações populares pacíficas no entorno do Supremo Tribunal Federal.",
            "d": "Determinar que as decisões sobre áreas protegidas fossem tomadas unicamente por representantes do setor financeiro.",
            "e": "Revogar as atribuições de fiscalização do Instituto Brasileiro do Meio Ambiente (Ibama)."
        },
        "gabarito": "a",
        "resolucao": "A criação do MPI simbolizou o lema 'Nunca mais um Brasil sem nós': pela primeira vez na história, uma mulher indígena assumiu o status de ministra de Estado para coordenar a política indigenista nacional."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "joenia-wapichana-pioneirismo-institucional",
        "enunciado": "A advogada e líder originária Joênia Wapichana protagonizou momentos históricos pioneiros para a cidadania indígena no Brasil ao tornar-se:",
        "opts": {
            "a": "Comandante da frota de navios mercantes do porto de Santos na década de 1980.",
            "b": "A primeira mulher indígena a sustentar uma ação perante o plenário do STF (caso Raposa Serra do Sol em 2008), a primeira deputada federal indígena eleita (2018) e a primeira presidente indígena da história da Funai (2023).",
            "c": "Diretora do Banco Central encarregada da cunhagem de moedas de prata comemorativas.",
            "d": "Ministra da Fazenda responsável pela política cambial de exportação de soja em grãos.",
            "e": "Prefeita da capital do estado de São Paulo eleita em pleito suplementar."
        },
        "gabarito": "b",
        "resolucao": "Joênia Wapichana abriu caminho na história institucional: formou-se em Direito, defendeu seu povo em Haia e no STF, venceu as eleições para o Congresso Nacional e assumiu a presidência da Funai em 2023."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS605",
        "dificuldade": "basico",
        "objeto": "filosofia-bem-viver-sumak-kawsay",
        "enunciado": "A filosofia do 'Bem-Viver' (expressa no conceito quéchua *Sumak Kawsay* e no guarani *Teko Porã*), amplamente mobilizada pelo movimento indígena contemporâneo, propõe:",
        "opts": {
            "a": "A aceleração do consumo de aparelhos eletrônicos descartáveis em centros urbanos periféricos.",
            "b": "O incentivo à monocultura intensiva de eucalipto para suprir indústrias de celulose.",
            "c": "Um modelo civilizatório ecocêntrico e comunitário baseado na harmonia mútua entre seres humanos e a Mãe Terra, contrapondo-se à lógica capitalista predatória de acumulação infinita de capital e destruição ambiental.",
            "d": "A substituição compulsória da agricultura tradicional de subsistência por fazendas pecuárias de confinamento.",
            "e": "A privatização dos recursos hídricos municipais para reduzir despesas de abastecimento."
        },
        "gabarito": "c",
        "resolucao": "O Bem-Viver desmonta o mito do desenvolvimento linear ocidental: não prega o 'viver melhor' à custa da exploração de outros, mas o 'viver bem' em comunidade, respeito aos limites da biosfera e solidariedade ecocêntrica."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS204",
        "dificuldade": "basico",
        "objeto": "crise-humanitaria-yanomami-2023",
        "enunciado": "Em janeiro de 2023, o Ministério da Saúde decretou estado de Emergência em Saúde Pública de Importância Nacional no Território Yanomami (Roraima e Amazonas) em razão de uma gravíssima crise humanitária provocada por:",
        "opts": {
            "a": "Uma tempestade de neve atípica que paralisou as atividades pesqueiras nos igarapés.",
            "b": "A recusa dos agentes de saúde comunitários em administrar analgésicos para febres passageiras.",
            "c": "O fechamento temporário de pistas de decolagem de companhias aéreas comerciais privadas.",
            "d": "A invasão descontrolada de mais de vinte mil garimpeiros ilegais, resultando em poluição hídrica maciça por mercúrio, destruição de roças, desnutrição infantil severa e proliferação descontrolada de malária.",
            "e": "A queda de fragmentos rochosos vindos do espaço sobre as malocas da floresta densa."
        },
        "gabarito": "d",
        "resolucao": "O garimpo predatório do ouro e da cassiterita espalhou terror, estupros e mercúrio tóxico nas águas do rio Uraricoera, matando centenas de crianças Yanomami por desnutrição e malária provocada por poças de garimpo."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "convencao-169-oit-consulta-previa",
        "enunciado": "Ratificada pelo Estado brasileiro, a Convenção nº 169 da Organização Internacional do Trabalho (OIT) sobre Povos Indígenas e Tribais estabelece como princípio jurídico mandatório o direito à:",
        "opts": {
            "a": "Doação compulsória de metade dos rendimentos de artesanato a cooperativas industriais.",
            "b": "Cobrança de pedágios pecuniários sobre a passagem de pedestres em pontes municipais.",
            "c": "Transferência imediata de famílias de aldeias para bairros periféricos de capitais vizinhas.",
            "d": "Isenção total do cumprimento de leis sanitárias em situações de epidemias virais.",
            "e": "Consulta prévia, livre, informada e de boa-fé sempre que medidas legislativas ou administrativas (como concessões de mineradoras, barragens ou estradas) forem suscetíveis de afetar diretamente seus territórios e modos de vida."
        },
        "gabarito": "e",
        "resolucao": "A Convenção 169 da OIT proíbe que o Estado decida sobre territórios ancestrais de forma autoritária: é obrigatória a realização de consulta prévia, informada e respeitando os protocolos autônomos de cada povo."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS302",
        "dificuldade": "basico",
        "objeto": "lei-14701-2023-reacao-congresso",
        "enunciado": "Logo após o STF declarar a inconstitucionalidade do Marco Temporal em setembro de 2023, o Congresso Nacional brasileiro aprovou a Lei nº 14.701/2023 restabelecendo a mesma tese temporal. Esse conflito institucional entre o Judiciário e o Legislativo evidencia:",
        "opts": {
            "a": "A profunda disputa de poder político e econômico travada entre o modelo constitucional indigenista e os fortes interesses da bancada ruralista e do agronegócio exportador sobre a posse e expansão da fronteira da terra.",
            "b": "A união harmoniosa de todas as agremiações partidárias federais em defesa dos direitos territoriais indígenas.",
            "c": "O desinteresse dos proprietários de terras do Centro-Oeste pela expansão de pastagens de gado bovino.",
            "d": "A extinção definitiva das atribuições constitucionais do Ministério Público Federal na área ambiental.",
            "e": "A decisão consensual do Supremo Tribunal Federal de acatar sem ressalvas a nova legislação ordinária."
        },
        "gabarito": "a",
        "resolucao": "O confronto escancara a queda de braço republicana: enquanto a Suprema Corte protegeu os direitos humanos fundamentais da Carta de 1988, a bancada ruralista usou sua maioria parlamentar para tentar revalidar o marco temporal."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS204",
        "dificuldade": "basico",
        "objeto": "contaminacao-por-mercurio-consequencias-saude",
        "enunciado": "Pesquisas toxicológicas realizadas pela Fundação Oswaldo Cruz (Fiocruz) em terras indígenas impactadas pelo garimpo ilegal de ouro constataram níveis alarmantes de mercúrio nos organismos de moradores. Essa contaminação química provoca:",
        "opts": {
            "a": "Aumento temporário da densidade óssea e melhora no ritmo de cicatrização de fraturas musculares.",
            "b": "Danos neurológicos irreversíveis, tremores, cegueira, atraso no desenvolvimento neuropsicomotor infantil e má-formação congênita em fetos e recém-nascidos.",
            "c": "Imunidade natural contra picadas de mosquitos vetores de febre amarela silvestre.",
            "d": "Aceleração do metabolismo celular com aumento da capacidade respiratória em mergulhos rasos.",
            "e": "Estabilização definitiva dos índices de colesterol e glicemia em pacientes idosos."
        },
        "gabarito": "b",
        "resolucao": "O mercúrio metálico despejado pelos garimpos transforma-se em metilmercúrio nos rios, bioacumula-se nos peixes e atinge o cérebro humano, gerando sequelas neurológicas gravíssimas e permanentes, especialmente em crianças."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS605",
        "dificuldade": "basico",
        "objeto": "bancada-do-cocar-congresso-2022",
        "enunciado": "Nas eleições gerais de 2022, a mobilização da chamada 'Bancada do Cocar' obteve vitórias expressivas na representação política federal ao eleger para a Câmara dos Deputados lideranças de destaque como:",
        "opts": {
            "a": "Executivos de grandes companhias exportadoras de madeira de mogno do sul do Pará.",
            "b": "Oficiais reformados da marinha mercante de nacionalidade portuguesa.",
            "c": "Sônia Guajajara (São Paulo) e Célia Xakriabá (Minas Gerais), que passaram a atuar de forma combativa na defesa da legislação ambiental e dos direitos dos povos originários.",
            "d": "Delegados civis aposentados de cartórios de registros de imóveis provinciais.",
            "e": "Advogados corporativos defensores de grandes empreiteiras de pavimentação asfáltica."
        },
        "gabarito": "c",
        "resolucao": "A eleição histórica de Sônia Guajajara e Célia Xakriabá em 2022 consolidou a ocupação direta dos espaços de poder legislativo pelos próprios povos indígenas para combater retrocessos ambientais no parlamento."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "terras-indigenas-servico-climatico-ecologico",
        "enunciado": "Relatórios científicos internacionais do Painel Intergovernamental sobre Mudanças Climáticas (IPCC) e do MapBiomas comprovam que as Terras Indígenas demarcadas funcionam no Brasil como as mais eficientes barreiras contra:",
        "opts": {
            "a": "A navegação de barcos a vela nos rios afluentes da margem direita do rio Solimões.",
            "b": "A proliferação de algas marinhas em recifes de coral da costa sul-atlântica.",
            "c": "O desenvolvimento de pesquisas de astronomia ótica conduzidas por observatórios civis.",
            "d": "O desmatamento ilegal, a perda de biodiversidade e o aquecimento global, conservando taxas de vegetação nativa muito superiores às de propriedades privadas circunvizinhas.",
            "e": "O aumento da umidade atmosférica nos períodos de estiagem prolongada do inverno."
        },
        "gabarito": "d",
        "resolucao": "Dados de satélite comprovam que as terras indígenas são verdadeiros escudos ecológicos: o desmatamento dentro de áreas demarcadas é até 20 vezes menor do que nas fazendas vizinhas, prestando serviço climático vital para o planeta."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "lei-11645-2008-obrigatoriedade-cultura-indigena",
        "enunciado": "Sancionada em 2008, a Lei Federal nº 11.645 modificou a Lei de Diretrizes e Bases da Educação Nacional (LDB) ao tornar obrigatório nos currículos escolares o estudo de:",
        "opts": {
            "a": "Técnicas agrícolas de adubação química para pastagens de gado leiteiro.",
            "b": "Práticas de arbitragem financeira em operações mercantis do comércio exterior.",
            "c": "Códigos de conduta militar de batalhões de fuzileiros navais estrangeiros.",
            "d": "Línguas clássicas europeias para candidatos a concursos de cartórios notariais.",
            "e": "História e cultura afro-brasileira e indígena, promovendo a superação de preconceitos e o reconhecimento da diversidade sociocultural dos povos originários na formação do Brasil."
        },
        "gabarito": "e",
        "resolucao": "A Lei 11.645/2008 corrigiu a omissão da lei anterior e inseriu obrigatoriamente a história e a matriz cultural dos povos indígenas no currículo escolar, combatendo visões preconceituosas na formação dos estudantes."
    })

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Ciclo: A, B, C, D, E
    # ==========================================

    # Q21 -> A
    questions.append({
        "num": 21,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "spi-positivismo-e-integracionismo-critica",
        "enunciado": "Apesar do humanismo pessoal do marechal Cândido Rondon, a atuação histórica do SPI entre 1910 e meados da década de 1960 assentava-se em pressupostos positivistas e evolucionistas que resultaram em práticas tais como:",
        "opts": {
            "a": "A proibição do uso de línguas nativas em postos do órgão, o estímulo ao casamento interétnico forçado e a conversão de lideranças em trabalhadores agrícolas disciplinados para atender às demandas de expansão territorial da nação.",
            "b": "O confisco obrigatório de todos os rebanhos de cavalos criados em aldeias do planalto meridional.",
            "c": "A destruição sistemática de pontes de madeira construídas por tropas de engenheiros federais.",
            "d": "A expulsão imediata de todos os missionários católicos de cidades fundadas na costa litorânea.",
            "e": "A concessão de títulos de nobreza imperial a chefes de aldeias do alto rio Xingu."
        },
        "gabarito": "a",
        "resolucao": "O positivismo do SPI considerava o indígena como 'criança da humanidade' que precisava ser educada para virar camponês produtivo; os postos proibiam rituais ancestrais e vestimentas tradicionais em nome da 'evolução'."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS204",
        "dificuldade": "intermediario",
        "objeto": "transamazonica-impacto-socioambiental-indigenas",
        "enunciado": "A construção da Rodovia Transamazônica (BR-230), iniciada em 1970 sob o governo do general Emílio Médici, provocou um dos episódios mais drásticos de etnocídio na história brasileira ao:",
        "opts": {
            "a": "Determinar o congelamento de preços de produtos agrícolas vendidos em feiras livres de Belém.",
            "b": "Cortar sem qualquer consulta prévia as terras tradicionais de dezenas de etnias (como os Arara, Parakanã e Tenharim), introduzindo frentes de colonização, grileiros e doenças respiratórias para as quais os indígenas não possuíam imunidade biológica.",
            "c": "Obrigar o replantio imediato de todas as castanheiras derrubadas por tratores esteira.",
            "d": "Proibir a entrada de imigrantes de outros estados nas colônias agrícolas do Instituto Nacional de Colonização e Reforma Agrária (Incra).",
            "e": "Submeter a administração da rodovia ao comando da Guarda Nacional republicana."
        },
        "gabarito": "b",
        "resolucao": "A Transamazônica abriu caminho para epidemias letais (gripe, sarampo, tuberculose) e invasões violentas de terras demarcadas; populações indígenas inteiras perderam mais de 70% de seus membros no primeiro ano de contato."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "artigo-231-terras-tradicionalmente-ocupadas-requisitos",
        "enunciado": "De acordo com o parágrafo 1º do Artigo 231 da Constituição de 1988, as terras tradicionalmente ocupadas pelos povos indígenas não se reduzem ao espaço físico de suas moradias, compreendendo também:",
        "opts": {
            "a": "Apenas as áreas urbanizadas dotadas de asfalto, energia elétrica e redes bancárias públicas.",
            "b": "Os territórios onde existam jazidas comprovadas de minérios nobres de alta cotação internacional.",
            "c": "As terras habitadas em caráter permanente, as utilizadas para suas atividades produtivas, as essenciais à preservação dos recursos ambientais necessários a seu bem-estar e as necessárias a sua reprodução física e cultural, segundo seus usos, costumes e tradições.",
            "d": "As parcelas de florestas que forem expressamente autorizadas por associações de pecuaristas do Centro-Oeste.",
            "e": "Os lotes rurais que possuam títulos de propriedade privada outorgados por cartórios provinciais."
        },
        "gabarito": "c",
        "resolucao": "A Carta de 1988 consagrou um conceito antropológico amplo de terra: abrange não apenas a aldeia, mas as áreas de caça, pesca, coleta, rituais sagrados e equilíbrio ambiental indispensáveis à vida digna da etnia."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "artigo-231-caracteristicas-juridicas-terras-indigenas",
        "enunciado": "Em relação à natureza jurídica das Terras Indígenas no Brasil, o texto constitucional de 1988 determinou categoricamente que tais territórios:",
        "opts": {
            "a": "Pertencem privativamente às prefeituras dos municípios em cujos limites geográficos se localizem.",
            "b": "Podem ser penhorados por bancos estatais em caso de inadimplência de créditos rurais.",
            "c": "Podem ser vendidos livremente a fundos de investimento imobiliário estrangeiros.",
            "d": "São bens públicos de domínio da União, sendo nulos e extintos quaisquer títulos privados incidentes sobre eles, constituindo a posse indígena um direito permanente, inalienável, indisponível e imprescritível.",
            "e": "Ficam sujeitos a arrendamento comercial compulsório mediante autorização do Ministério da Fazenda."
        },
        "gabarito": "d",
        "resolucao": "A terra é da União, mas a posse e o usufruto exclusivo cabem aos indígenas: são bens inalienáveis (não podem ser vendidos), indisponíveis (não podem ser cedidos) e imprescritíveis (o tempo não anula o direito)."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS302",
        "dificuldade": "intermediario",
        "objeto": "origem-marco-temporal-raposa-serra-do-sol",
        "enunciado": "A tese jurídica do 'Marco Temporal' teve sua gênese jurisprudencial a partir do julgamento da demarcação da Terra Indígena Raposa Serra do Sol (Roraima) pelo STF em 2009. Naquela oportunidade, o tribunal:",
        "opts": {
            "a": "Determinou a extinção de todas as reservas indígenas existentes no estado de Roraima.",
            "b": "Autorizou a continuidade da lavoura de arroz irrigado cultivada por rizicultores invasores dentro da reserva.",
            "c": "Proibiu que a Polícia Federal e as Forças Armadas realizassem operações de fiscalização na fronteira com a Venezuela.",
            "d": "Concedeu indenização financeira compulsória paga pelo Tesouro Nacional a diplomatas estrangeiros.",
            "e": "Confirmou a demarcação contínua da reserva e expulsou os rizicultores invasores, mas o relator ministro Carlos Ayres Britto formulou dezenove 'salvaguardas' (condicionantes) que passaram a ser indevidamente extrapoladas para outros processos como se fossem regra geral."
        },
        "gabarito": "e",
        "resolucao": "Na Petição 3.388 (Raposa Serra do Sol), o STF aprovou as 19 salvaguardas apenas para aquele caso concreto; contudo, o setor ruralista generalizou abusivamente uma menção a 1988 para travar todas as demais demarcações do país."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS302",
        "dificuldade": "intermediario",
        "objeto": "tese-do-indigenato-joao-mendes-junior",
        "enunciado": "Em oposição à tese do Marco Temporal, juristas e ministros do STF fundamentam a proteção das terras tradicionais na secular 'Teoria do Indigenato', formulada pelo jurista João Mendes Júnior em 1912. Essa teoria sustenta que:",
        "opts": {
            "a": "O direito dos povos originários à terra tradicional é originário, congênito e anterior à formação de qualquer ordem jurídica ou estatal, não dependendo de titulação cartorial outorgada pelo Estado brasileiro.",
            "b": "Os títulos de propriedade concedidos por governadores imperiais no século XIX possuem primazia jurídica sobre as aldeias.",
            "c": "A demarcação de terras protegidas deve ser revista a cada cinco anos por comitês de produtores rurais.",
            "d": "As comunidades indígenas devem pagar taxas anuais de ocupação ao Ministério da Fazenda.",
            "e": "O direito de posse territorial extingue-se automaticamente caso a tribo faça uso de aparelhos de telefonia celular."
        },
        "gabarito": "a",
        "resolucao": "O indigenato reconhece que os povos originários são os donos primordiais da terra: seu direito é anterior à chegada dos portugueses e ao próprio Estado republicano, sendo uma garantia fundamental incondicionada."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS302",
        "dificuldade": "intermediario",
        "objeto": "renitente-esbulho-excecao-marco-temporal",
        "enunciado": "Mesmo os defensores originais do Marco Temporal no âmbito jurídico admitiam uma exceção à exigência da posse em 5 de outubro de 1988: a figura do 'renitente esbulho'. Essa exceção legal aplicava-se aos casos em que:",
        "opts": {
            "a": "A comunidade indígena havia concordado voluntariamente em trocar suas terras por ferramentas agrícolas mecânicas.",
            "b": "Os indígenas não estavam fisicamente na terra em 1988 porque haviam sido expulsos à força pela violência armada ou pelo Estado, desde que houvesse comprovação de resistência física continuada ou disputa possessória judicial formal naquela data.",
            "c": "As florestas houvessem sido convertidas em pastagens com autorização formal do Ministério da Agricultura.",
            "d": "A população originária houvesse migrado espontaneamente para países vizinhos durante a estiagem.",
            "e": "Os laudos antropológicos atestassem a ausência completa de vestígios cerâmicos no subsolo."
        },
        "gabarito": "b",
        "resolucao": "O renitente esbulho seria a resistência ininterrupta; porém, como o STF constatou em 2023, exigir que indígenas sob a ditadura militar processassem judicialmente fazendeiros armados enquanto eram tutelados pelo Estado é uma crueldade jurídica inaceitável."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS605",
        "dificuldade": "intermediario",
        "objeto": "coiab-e-lutas-pan-amazonicas",
        "enunciado": "Criada em 1989 em Manaus, a Coordenação das Organizações Indígenas da Amazônia Brasileira (COIAB) consolidou-se como a maior organização regional indígena do país ao articular:",
        "opts": {
            "a": "A privatização de portos e hidrovias no vale do rio Madeira com recursos internacionais.",
            "b": "A contratação compulsória de seguranças privados armados para escoltar caminhões de madeira.",
            "c": "Dezenas de povos de nove estados da Amazônia Legal na defesa territorial autônoma, no monitoramento de invasões ilegais, na proteção de povos isolados e no combate às mudanças climáticas.",
            "d": "A conversão forçada de aldeias ancestrais em entrepostos de carga de soja para exportação.",
            "e": "A subordinação de lideranças tradicionais a decisões de comitês executivos de mineradoras de estanho."
        },
        "gabarito": "c",
        "resolucao": "A COIAB representa mais de 160 povos amazônicos, treinando brigadas indígenas de proteção ambiental e atuando internacionalmente nas Conferências do Clima da ONU (COPs) em defesa da floresta viva."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS204",
        "dificuldade": "intermediario",
        "objeto": "povos-indigenas-isolados-e-politica-do-nao-contato",
        "enunciado": "A política oficial do Estado brasileiro em relação aos povos indígenas isolados e de recente contato sofreu uma guinada histórica a partir do final dos anos 1980, passando da antiga diretriz de 'atração compulsória' para a diretriz do:",
        "opts": {
            "a": "Confinamento em postos de triagem sanitária militarizada na fronteira com a Bolívia.",
            "b": "Treinamento obrigatório de jovens em escolas profissionais de marcenaria e carpintaria naval.",
            "c": "Envio contínuo de missões religiosas catequizadoras para batismo em rios navegáveis.",
            "d": "Não contato e respeito à sua autodeterminação e isolamento voluntário, cabendo ao Estado proteger e interditar seus territórios contra a aproximação e invasão de forasteiros.",
            "e": "Uso de helicópteros e alto-falantes para convencer as aldeias a se mudarem para a cidade."
        },
        "gabarito": "d",
        "resolucao": "Liderada pelo sertanista Sydney Possuelo na Funai, a política do não contato reconhece o direito dos povos isolados de viverem livres sem serem perturbados, protegendo suas terras e sua imunidade biológica frágil."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS605",
        "dificuldade": "intermediario",
        "objeto": "protocolos-autonomos-de-consulta",
        "enunciado": "Diante das constantes tentativas estatais de realizar consultas meramente formais e apressadas sobre obras de infraestrutura, diversos povos indígenas no Brasil passaram a redigir seus próprios 'Protocolos Autônomos de Consulta', que estabelecem:",
        "opts": {
            "a": "A exigência de pagamentos de propinas a caciques para a aprovação de ferrovias.",
            "b": "O cancelamento de todas as eleições municipais nas cidades vizinhas às suas aldeias.",
            "c": "A proibição da presença de médicos e enfermeiros do Sistema Único de Saúde em seus territórios.",
            "d": "A permissão irrestrita para a entrada de madeireiras e garimpeiros mediante o pagamento de aluguéis.",
            "e": "As regras, prazos, formas de deliberação comunitária, idiomas e tempos próprios segundo os quais o povo deve ser consultado pelo Estado, garantindo o respeito à Convenção 169 da OIT de acordo com seus usos e costumes."
        },
        "gabarito": "e",
        "resolucao": "Os protocolos autônomos de consulta (como os dos Munduruku, Wajãpi e Yanomami) são ferramentas jurídicas de autodeterminação: ensinam ao governo 'como, quando e em que língua falar conosco' antes de qualquer obra."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS302",
        "dificuldade": "intermediario",
        "objeto": "caso-xokleng-re-1017365-historico",
        "enunciado": "O processo que serviu de 'caso piloto' para o julgamento do Marco Temporal no STF em 2023 envolveu o povo Xokleng da Terra Indígena Ibirama-Laklãnõ, em Santa Catarina. Historicamente, os Xokleng não ocupavam fisicamente a totalidade de sua terra em 1988 porque:",
        "opts": {
            "a": "Foram vítimas de caçadas humanas sistemáticas patrocinadas por companhias de colonização no século XIX e XX (os chamados 'bugreiros') e tiveram suas terras expropriadas e alagadas pela construção da Barragem Norte do rio Itajaí.",
            "b": "Decidiram migrar voluntariamente para a Europa após assinarem contratos de exportação de madeira nobre.",
            "c": "Receberam títulos de propriedade urbana no centro da cidade de Florianópolis em troca de suas florestas.",
            "d": "Recusavam-se a praticar a agricultura de subsistência por motivos religiosos espirituais.",
            "e": "Foram derrotados em um conflito armado travado contra marinheiros da marinha de guerra imperial."
        },
        "gabarito": "a",
        "resolucao": "O caso Xokleng desnudou a perversidade do marco temporal: caçados por milícias de 'bugreiros' contratadas para limpar a terra para colonos alemães e italianos, aplicar o marco temporal aos Xokleng equivalia a premiar os assassinos de seus ancestrais."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS204",
        "dificuldade": "intermediario",
        "objeto": "usina-belo-monte-xingu-impactos",
        "enunciado": "A construção e operação da Usina Hidrelétrica de Belo Monte no rio Xingu (Pará), licenciada no início do século XXI, gerou severos impactos socioambientais sobre povos indígenas e ribeirinhos (como os Juruna e os Arara da Volta Grande do Xingu), decorrentes:",
        "opts": {
            "a": "Do congelamento das águas dos igarapés provocado por invernos rigorosos na planície amazônica.",
            "b": "Do desvio de mais de oitenta por cento da vazão do rio Xingu para os canais de geração de energia, secando a Volta Grande, destruindo a reprodução de peixes, inviabilizando a navegação e ameaçando a segurança alimentar das aldeias.",
            "c": "Da contaminação radioativa provocada pelo uso de combustível nuclear nos geradores auxiliares.",
            "d": "Da proibição compulsória de que estudantes de escolas indígenas utilizassem barcos a motor.",
            "e": "Do confisco de ferramentas artesanais de cerâmica pelo Instituto do Patrimônio Histórico e Artístico Nacional."
        },
        "gabarito": "b",
        "resolucao": "Belo Monte alterou drasticamente a hidrologia do Xingu: a redução brutal da água na Volta Grande dizimou os peixes que alimentavam as famílias e secou os igarapés, constituindo um dos maiores desastres socioecológicos recentes."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS605",
        "dificuldade": "intermediario",
        "objeto": "mulheres-indigenas-marcha-nacional",
        "enunciado": "A realização das Marchas Nacionais das Mulheres Indígenas em Brasília (iniciadas em 2019 sob o lema 'Território: nosso corpo, nosso espírito') evidencia a emergência de um protagonismo político de vanguarda caracterizado por:",
        "opts": {
            "a": "Apoiar a concessão de licenças de mineração a céu aberto dentro de reservas de conservação ambiental.",
            "b": "Defender a privatização de nascentes de rios navegáveis para abastecer engarrafadoras multinacionais.",
            "c": "Articular a defesa intransigente dos territórios demarcados e da saúde ancestral ao combate à violência de gênero e ao machismo, ressaltando o papel vital das mulheres na preservação das sementes nativas e das línguas originárias.",
            "d": "Proibir que lideranças jovens tenham acesso à internet ou cursem faculdades públicas federais.",
            "e": "Exigir a substituição de rituais tradicionais por treinamentos militares em quartéis do Exército."
        },
        "gabarito": "c",
        "resolucao": "As mulheres indígenas ocuparam a linha de frente da mobilização nacional: como guardiãs da biodiversidade, do parto tradicional e da língua materna, uniram a proteção da Mãe Terra à defesa de seus próprios corpos contra a violência patriarcal."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "mapbiomas-preservacao-terras-indigenas",
        "enunciado": "O levantamento histórico do Projeto MapBiomas (1985–2020) constatou que as terras privadas no Brasil perderam mais de vinte por cento de sua vegetação nativa nas últimas três décadas, enquanto as Terras Indígenas perderam apenas cerca de um por cento. Essa disparidade empírica comprova cientificamente que:",
        "opts": {
            "a": "Os povos originários utilizam técnicas de adubação química superiores às dos produtores do agronegócio.",
            "b": "O solo das terras indígenas é estéril e inadequado para o crescimento de espécies arbóreas nativas.",
            "c": "A vegetação tropical sobrevive melhor em regiões onde não existam cursos d'água navegáveis.",
            "d": "O manejo tradicional indígena e sua relação cosmológica com a floresta constituem o modelo de preservação ambiental mais eficaz e sustentável do território brasileiro, refutando a tese de que a demarcação 'trava o desenvolvimento'.",
            "e": "A pecuária extensiva de gado bovino é a única atividade econômica capaz de conter o aquecimento global."
        },
        "gabarito": "d",
        "resolucao": "Os dados científicos desmontam o discurso ruralista: as terras indígenas não são 'terra improdutiva', mas o mais poderoso cinturão de proteção ecológica contra o colapso climático, preservando 99% de sua cobertura florestal original."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS605",
        "dificuldade": "intermediario",
        "objeto": "retomadas-territoriais-povos-guarani-kaiowa",
        "enunciado": "No estado de Mato Grosso do Sul, o povo Guarani Kaiowá enfrenta um dos cenários de maior tensão fundiária e violência armada no Brasil, caracterizado pelas chamadas 'retomadas de tekoha'. Essas ações consistem em:",
        "opts": {
            "a": "Investimentos financeiros no mercado imobiliário para aquisição de apartamentos na capital.",
            "b": "Invasões armadas de sedes de prefeituras municipais para exigir o pagamento de seguros agrícolas.",
            "c": "Contratação de consultorias internacionais para viabilizar a exportação de grãos transgênicos.",
            "d": "Desocupação voluntária de aldeias ancestrais para permitir a passagem de linhas de trem de carga.",
            "e": "Ações comunitárias de reocupação física de suas terras sagradas e ancestrais (tekoha), de onde foram expulsos no século XX para a formação de fazendas de soja e cana, enfrentando o ataque violento de milícias armadas privadas de pistoleiros."
        },
        "gabarito": "e",
        "resolucao": "Tekoha é o lugar onde se vive o modo de ser guarani; confinados em reservas minúsculas e beiras de rodovia, os Kaiowá praticam as retomadas pacíficas para voltar às terras de seus antepassados, sendo alvos constantes de ataques de pistoleiros rurais."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "indigenas-na-politica-institucional-virada",
        "enunciado": "O slogan 'Aldear a Política', cunhado pelos movimentos indígenas a partir de 2018, expressa uma virada estratégica decisiva em relação às décadas anteriores ao propor:",
        "opts": {
            "a": "A ocupação consciente e massiva do sistema político eleitoral representativo (candidaturas a deputados federais, senadores, governadores e conselhos tutelares) para disputar o orçamento e as leis a partir de dentro do Estado brasileiro.",
            "b": "O fechamento compulsório de todas as agremiações partidárias legalmente registradas no país.",
            "c": "A transferência de todas as urnas eletrônicas para postos de fronteira da floresta amazônica.",
            "d": "A proibição de que cidadãos indígenas votem em eleições municipais do interior.",
            "e": "A subordinação irrestrita das decisões das aldeias a diretrizes expedidas pelo Ministério da Defesa."
        },
        "gabarito": "a",
        "resolucao": "'Aldear a política' significa levar os valores, a espiritualidade e a defesa da Mãe Terra para dentro do Congresso, dos ministérios e das assembleias legislativas, rompendo com o isolamento institucional do passado."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS204",
        "dificuldade": "intermediario",
        "objeto": "impactos-garimpo-mercurio-cadeia-alimentar",
        "enunciado": "A cadeia de contaminação por mercúrio nos ecossistemas fluviais amazônicos impactados pelo garimpo ilegal opera através do fenômeno biológico da biomagnificação, o que significa que:",
        "opts": {
            "a": "O mercúrio metálico se evapora completamente na atmosfera sem deixar resíduos nos cursos de água doce.",
            "b": "A concentração do metal tóxico aumenta progressivamente a cada nível trófico da cadeia alimentar aquática, fazendo com que peixes carnívoros e seres humanos do topo da cadeia acumulem cargas letais da substância.",
            "c": "Os organismos aquáticos desenvolvem anticorpos que neutralizam totalmente a toxina em poucas semanas.",
            "d": "O mercúrio atua como fertilizante natural acelerando o crescimento de algas benéficas aos cardumes.",
            "e": "As pedras do leito dos rios absorvem e solidificam o veneno, impedindo seu contato com peixes e crustáceos."
        },
        "gabarito": "b",
        "resolucao": "Pequenos organismos absorvem o metilmercúrio; peixes menores são comidos por peixes carnívoros maiores (como tucunarés e piranhas); ao consumirem esses peixes, os indígenas ingerem doses concentradas que provocam severas doenças neurológicas."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS605",
        "dificuldade": "intermediario",
        "objeto": "acordo-europeia-mercosul-e-clausula-indigena",
        "enunciado": "Nas negociações diplomáticas internacionais contemporâneas (como o Acordo de Associação entre União Europeia e Mercosul), a situação dos direitos territoriais dos povos indígenas e o desmatamento na Amazônia tornaram-se fatores determinantes porque:",
        "opts": {
            "a": "Os governos europeus pretendem transferir o cultivo de trigo para o leito do rio Solimões.",
            "b": "O tratado prevê a contratação de milícias armadas privadas para patrulhar as fronteiras marítimas.",
            "c": "Parlamentos e consumidores europeus recusam a importação de produtos agropecuários oriundos de áreas desmatadas ou de terras indígenas invadidas, transformando o respeito socioambiental em exigência comercial inegociável.",
            "d": "A União Europeia exige a conversão compulsória de todas as fazendas do Centro-Oeste em áreas industriais.",
            "e": "O tratado autoriza a circulação de caravelas coloniais com isenção total de tarifas alfandegárias."
        },
        "gabarito": "c",
        "resolucao": "A preservação dos direitos indígenas tornou-se matéria geopolítica e comercial de primeira grandeza: a invasão de terras demarcadas ou o retrocesso no Marco Temporal bloqueiam investimentos externos e fecham mercados internacionais para o agronegócio."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "indigenas-em-contexto-urbano-direitos",
        "enunciado": "De acordo com os dados do Censo Demográfico do IBGE de 2022, mais de trinta por cento da população autodeclarada indígena no Brasil reside em áreas urbanas ou periféricas de cidades. O reconhecimento dessa realidade exige das políticas públicas:",
        "opts": {
            "a": "A revogação automática do registro de nascimento indígena daqueles que residem nas cidades.",
            "b": "A expulsão compulsória de famílias indígenas de bairros urbanos para aldeias do interior da floresta.",
            "c": "A proibição de matrícula de estudantes originários em escolas técnicas e universidades públicas.",
            "d": "A garantia de acesso à saúde intercultural diferenciada, educação bilíngue e proteção contra o preconceito urbano, superando a visão restritiva de que o indígena que migra para a cidade perde sua etnicidade.",
            "e": "A cobrança de taxas extraordinárias sobre o uso de transportes públicos por cidadãos não brancos."
        },
        "gabarito": "d",
        "resolucao": "Residir na cidade não apaga a identidade étnica de ninguém: os indígenas urbanos mantêm laços comunitários e têm direito constitucional a serviços públicos de saúde e educação que respeitem sua alteridade cultural."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS605",
        "dificuldade": "intermediario",
        "objeto": "guarda-parques-e-auto-demarcacao-indigena",
        "enunciado": "Diante da lentidão ou omissão dos órgãos estatais em concluir processos demarcatórios e fiscalizar invasões, diversos povos (como os Munduruku no Pará e os Guajajara no Maranhão com os 'Guardiões da Floresta') adotaram a prática da:",
        "opts": {
            "a": "Contratação de corporações de mineração para explorar jazidas em parceria comercial privada.",
            "b": "Entrega voluntária de armas ancestrais a postos da Polícia Rodoviária Federal.",
            "c": "Construção de pistas de corrida de automóveis em clareiras de matas ciliares protegidas.",
            "d": "Transferência de suas malocas para sedes diplomáticas de nações vizinhas.",
            "e": "Autodemarcação e vigilância territorial autônoma, mapeando com GPS suas terras ancestrais, expulsando madeireiros ilegais e construindo picadas de proteção com seus próprios guerreiros e lideranças."
        },
        "gabarito": "e",
        "resolucao": "Os Guardiões da Floresta e as expedições de autodemarcação expressam a autodefesa dos povos: arriscando a própria vida contra o crime organizado, eles patrulham as fronteiras de suas terras para impedir a destruição da floresta."
    })

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Ciclo: A, B, C, D, E
    # Com 3 Etapas (- **Etapa 1:**, - **Etapa 2:**, - **Etapa 3:**)
    # ==========================================

    # Q41 -> A
    questions.append({
        "num": 41,
        "habilidade": "EM13CHS302",
        "dificuldade": "dificil",
        "objeto": "analise-comparativa-indigenato-vs-marco-temporal",
        "enunciado": "Considere o voto do ministro Edson Fachin no julgamento do Recurso Extraordinário 1.017.365 no STF:\\n\\n'A Constituição de 1988 não criou o direito dos índios sobre suas terras tradicionais; ela reconheceu um direito preexistente, originário e congênito. A posse tradicional indígena não se confunde com a posse civil do direito privado, pois é uma relação anímica, cosmológica e imemorial. Fixar um marco temporal estrito em 1988 equivale a consagrar a injustiça da expulsão violenta do esbulho passado.'\\n\\nA fundamentação do ministro Fachin expressa a vitória conceitual e jurídica da:",
        "opts": {
            "a": "Teoria do Indigenato, que reconhece a anterioridade do direito territorial originário dos povos indígenas sobre a própria criação do Estado brasileiro, superando a teoria do fato indígena que pretendia transformar a violência colonial da expulsão em perda de direitos constitucionais.",
            "b": "Doutrina do Destino Manifesto, segundo a qual o progresso industrial autoriza a desapropriação sumária de quaisquer florestas públicas.",
            "c": "Tese da soberania absoluta do mercado financeiro sobre a definição de áreas de preservação permanente no Centro-Oeste.",
            "d": "Política de tutela militar positivista do início do século XX, que considerava o indígena sujeito relativamente incapaz.",
            "e": "Teoria do esbulho mercantilista, que obriga os povos originários a indenizarem fazendeiros pela utilização de nascentes de rios."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a diferença entre a 'Teoria do Indigenato' e a 'Teoria do Fato Indígena' (marco temporal): a primeira sustenta que o direito indígena nasce antes do Estado e não caduca; a segunda pretendia que o direito dependesse da posse física contingente em 5 de outubro de 1988.",
            "Analisar o argumento central do STF: aceitar o marco temporal significaria validar a pistolagem e o esbulho armado do século XX, punindo duplamente os povos originários que foram expulsos ou dizimados pela ditadura.",
            "Concluir que o voto consagra o primado dos direitos originários inalienáveis reconhecidos pelo poder constituinte originário de 1988, atestando com precisão a alternativa A."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS204",
        "dificuldade": "dificil",
        "objeto": "ditadura-militar-violacoes-cnv-analise-critica",
        "enunciado": "O capítulo dedicado às violações de direitos dos povos indígenas no relatório da Comissão Nacional da Verdade (CNV, 2014) revelou que pelo menos 8.350 indígenas foram mortos entre 1964 e 1985 em decorrência direta de ações e omissões do Estado brasileiro. A análise histórica desse documento comprova que a política indigenista do regime militar caracterizou-se por:",
        "opts": {
            "a": "Uma adesão rigorosa aos tratados de preservação ambiental formulados na Conferência de Estocolmo.",
            "b": "Um etnocídio sistemático planejado, no qual a Doutrina de Segurança Nacional tratava a floresta como espaço vazio a ser colonizado e os povos originários como entraves ao desenvolvimento que deveriam ser compulsoriamente integrados ou removidos para abrir passagem a estradas, hidrelétricas e agropecuária.",
            "c": "O fornecimento prioritário de serviços médicos especializados para conter epidemias virais nas cabeceiras dos afluentes do Amazonas.",
            "d": "A punição severa de generais e empresários que ocupassem ilegalmente terras demarcadas pela Funai.",
            "e": "A concessão de títulos de posse comunitária inalienável a todas as tribos contactadas na rodovia Cuiabá-Santarém."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar as conclusões da CNV: o regime militar não cometeu erros acidentais, mas operou uma política consciente e deliberada de desenvolvimento a qualquer custo sob a Doutrina de Segurança Nacional.",
            "Examinar a correlação com as grandes obras da Amazônia: a rodovia Transamazônica, a BR-174 e as barragens de Balbina e Tucuruí foram executadas com o sacrifício de milhares de vidas indígenas por contágio forçado e violência armada.",
            "Deduzir que o relatório documentou o crime de etnocídio de Estado contra populações originárias desarmadas, confirmando a alternativa B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "artigo-231-vs-propriedade-privada-civil",
        "enunciado": "No debate jurídico e constitucional brasileiro, a posse indígena tradicional protegida pelo Artigo 231 distingue-se profundamente do conceito civilista clássico de propriedade privada regulado pelo Código Civil. Essa distinção reside no fato de que a posse tradicional indígena:",
        "opts": {
            "a": "Pode ser transferida por herança a corporações industriais mediante pagamento em moeda estrangeira.",
            "b": "Depende da apresentação periódica de laudos de produtividade agrícola chancelados por cartórios de registro de imóveis.",
            "c": "É de natureza coletiva, inalienável e imemorial, voltada à preservação da identidade cultural e da reprodução comunitária de gerações futuras, sendo a titularidade do domínio público da União, sem possibilidade de compra, venda ou usucapião.",
            "d": "Fica condicionada à autorização anual expedida pelo Ministério da Agricultura e Pecuária.",
            "e": "Extingue-se compulsoriamente caso os moradores façam uso de sementes transgênicas fornecidas pelo mercado internacional."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Comparar as naturezas jurídicas: a propriedade civil clássica é individual, comercializável, alienável e visa ao lucro financeiro; a terra indígena é bem da União gravado com posse coletiva inalienável.",
            "Analisar a função sociocultural da terra indígena: ela não é mercadoria passível de penhora ou venda, mas território sagrado e biocultural indispensável à sobrevivência física e espiritual do povo.",
            "Concluir que a posse indígena não se sujeita às regras de usucapião ou compra e venda do direito civil burguês, atestando a alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "interseccionalidade-luta-indigena-crise-climatica",
        "enunciado": "Considere o discurso de Sônia Guajajara na Conferência das Nações Unidas sobre Mudanças Climáticas (COP):\\n\\n'Nós, povos indígenas, somos apenas 5% da população mundial, mas os nossos territórios preservam mais de 80% de toda a biodiversidade restante do planeta Terra. Demarcar terras indígenas não é um benefício exclusivo para nós; é a medida climática mais barata, urgente e eficaz para salvar a humanidade do aquecimento global.'\\n\\nA articulação formulada pela líder e ministra indígena propõe uma redefinição geopolítica em que a luta originária passa a ser compreendida como:",
        "opts": {
            "a": "Um entrave insuperável para a industrialização equilibrada dos países do hemisfério ocidental.",
            "b": "Uma reivindicação corporativa restrita unicamente a populações que residem em bacias fluviais isoladas.",
            "c": "Um plano regional de substituição de turbinas eólicas por geradores térmicos a carvão mineral.",
            "d": "Uma causa de interesse planetário e existencial comum a toda a humanidade, na qual a garantia dos direitos territoriais originários é a principal salvaguarda para a estabilidade ecológica e a sobrevivência da biosfera global.",
            "e": "Uma campanha de relações públicas financiada por companhias aéreas para neutralizar taxas aduaneiras."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar o argumento da liderança indígena: ela desloca a questão indígena do lugar de 'problema assistencial provinciano' para o centro da agenda geopolítica climática internacional.",
            "Examinar a evidência empírica: a ciência ecológica global comprova que onde os povos indígenas têm segurança jurídica sobre suas terras, as florestas permanecem de pé e capturam gigatoneladas de carbono.",
            "Concluir que proteger os territórios indígenas é condição sine qua non para frear a catástrofe climática global, validando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS302",
        "dificuldade": "dificil",
        "objeto": "bancada-ruralista-conflito-legislativo-judiciario",
        "enunciado": "A célere aprovação da Lei nº 14.701/2023 pelo Congresso Nacional, restabelecendo a tese do Marco Temporal apenas semanas após o STF tê-la julgado inconstitucional, ilustra uma dinâmica de atrito institucional na democracia brasileira que os cientistas políticos denominam de:",
        "opts": {
            "a": "Consenso federativo multipartidário unificado.",
            "b": "Intervenção militar constitucional corretiva.",
            "c": "Federalismo simétrico de cooperação orçamentária.",
            "d": "Reforma administrativa de centralização fazendária.",
            "e": "Reação legislativa contrária (backlash parlamentar), onde maiorias legislativas controladas por setores econômicos poderosos reeditam normas inconstitucionais para desafiar decisões de cortes supremas e proteger interesses de sua base eleitoral."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Compreender o conceito de backlash parlamentar na ciência política e no direito constitucional: ocorre quando o parlamento aprova uma lei com o conteúdo exato de uma decisão que a Suprema Corte acabou de derrubar.",
            "Analisar as forças sociais em jogo: a bancada do agronegócio (Frente Parlamentar da Agropecuária) exerceu seu peso eleitoral para reafirmar a posse de terras ocupadas por fazendeiros, gerando insegurança jurídica e reabrindo a disputa no STF.",
            "Deduzir que o episódio escancara as tensões entre a guarda dos direitos fundamentais pelo Judiciário e os interesses corporativos do Legislativo, confirmando a alternativa E."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS204",
        "dificuldade": "dificil",
        "objeto": "crise-yanomami-responsabilizacao-internacional",
        "enunciado": "A crise sanitária e humanitária vivida pelo povo Yanomami em 2023 motivou pedidos formais de investigação perante o Tribunal Penal Internacional (TPI), em Haia, e a Comissão Interamericana de Direitos Humanos (CIDH). A tipificação das ações e omissões estatais sob a ótica dos direitos humanos fundamentou-se na suspeita de:",
        "opts": {
            "a": "Crime de genocídio por omissão deliberada, decorrente do desmonte sistemático de órgãos de fiscalização ambiental e de postos de saúde, facilitando a invasão predatória do garimpo ilegal que causou mortes em massa por desnutrição e malária.",
            "b": "Violação de regras tarifárias de exportação de café verde para países da Comunidade Europeia.",
            "c": "Inadimplência financeira de empréstimos concedidos pelo Banco Interamericano de Desenvolvimento.",
            "d": "Desobediência a tratados de padronização de frequências de radiodifusão marítima.",
            "e": "Falta de cumprimento de quotas de transporte aéreo de turistas em aeroportos do Norte."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Examinar a definição de genocídio no direito internacional (Convenção de 1948): inclui atos cometidos com a intenção de destruir, total ou parcialmente, um grupo étnico, inclusive impondo deliberadamente condições que acarretem sua destruição física.",
            "Analisar as denúncias sobre a gestão no Território Yanomami: o governo federal anterior desativou bases de proteção, ignorou 21 alertas judiciais do Ministério Público e bloqueou socorro médico emergencial enquanto o garimpo avançava.",
            "Concluir que as Cortes internacionais foram acionadas para apurar a omissão criminosa e a negligência dolosa do Estado brasileiro, validando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "convencao-169-oit-validade-juridica-brasil",
        "enunciado": "No ordenamento jurídico brasileiro, a Convenção nº 169 da Organização Internacional do Trabalho (OIT) sobre Povos Indígenas e Tribais possui status de norma supralegal (hierarquicamente superior às leis ordinárias e subordinada apenas à Constituição), conforme jurisprudência pacificada pelo STF. Isso significa que:",
        "opts": {
            "a": "Qualquer lei municipal tem autorização para suspender o direito à demarcação de terras tradicionais.",
            "b": "Nenhuma lei ordinária nacional (como projetos de mineração ou marco temporal) pode contrariar os direitos fundamentais e o direito à consulta prévia assegurados pela Convenção, sob pena de invalidade jurídica.",
            "c": "As decisões do plenário da OIT substituem todas as sentenças proferidas por juízes de varas cíveis locais.",
            "d": "As comunidades indígenas ficam proibidas de recorrer aos tribunais nacionais para resolver disputas de terras.",
            "e": "Os tratados internacionais sobre trabalho perdem a validade após o transcurso de dez anos de sua promulgação."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Compreender a hierarquia das normas no Brasil após o julgamento do RE 466.343 pelo STF: tratados internacionais de direitos humanos ratificados têm natureza supralegal.",
            "Aplicar à Convenção 169 da OIT: ela está acima de todas as leis ordinárias, códigos e decretos do país; portanto, qualquer projeto de lei do Congresso que viole a consulta prévia ou restrinja direitos territoriais é materialmente inválido.",
            "Deduzir que o marco supralegal blinda as garantias originárias contra maiorias parlamentares conjunturais, confirmando a alternativa B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "bem-viver-e-descolonizacao-do-desenvolvimento",
        "enunciado": "Em ensaios acadêmicos e manifestos políticos, intelectuais indígenas (como Ailton Krenak e Alberto Acosta) contrapõem o 'Bem-Viver' ao conceito ocidental de 'Desenvolvimento Sustentável'. Essa crítica fundamenta-se no fato de que o desenvolvimento sustentável frequentemente:",
        "opts": {
            "a": "Exige a imediata coletivização forçada de fazendas familiares em países do hemisfério norte.",
            "b": "Proíbe a publicação de obras didáticas em universidades públicas de ciências biológicas.",
            "c": "Limita-se a propor ajustes cosméticos e tecnológicos no capitalismo ('maquiagem verde'), mantendo intacta a lógica da mercantilização infinita da natureza, enquanto o Bem-Viver exige uma ruptura civilizatória radical com a ilusão do crescimento contínuo e a reintegração ecocêntrica à Terra.",
            "d": "Recusa o uso de fontes de energia renovável solar e eólica em comunidades ribeirinhas.",
            "e": "Determina o fechamento compulsório de tribunais que julgam conflitos de direito agrário."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar os limites do 'desenvolvimento sustentável' na ótica descolonial: ele ainda pressupõe que a economia capitalista deve continuar crescendo indefinidamente, criando mercados de créditos de carbono que transformam a floresta em ativo financeiro de especulação.",
            "Compreender a profundidade do Bem-Viver: propõe uma descolonização do pensamento; a Terra não é recurso a ser gerido de forma sustentável para o consumo humano, mas a Mãe Sagrada da qual somos apenas uma parte interdependente.",
            "Concluir que o Bem-Viver propõe outra filosofia e outra economia baseadas na suficiência e na convivência e não no lucro, validando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "genocidio-indigena-brasil-historia-e-conceito",
        "enunciado": "Historicamente, o conceito jurídico de 'genocídio' (definido pela Lei Federal nº 2.889/1956 e pela Convenção da ONU de 1948) foi aplicado formalmente pela primeira vez no Poder Judiciário brasileiro no célebre julgamento do:",
        "opts": {
            "a": "Levante dos Marinheiros da Armada na Baía de Guanabara em 1910.",
            "b": "Confronto da Coluna Prestes nas matas do interior de Goiás em 1926.",
            "c": "Cerco do Forte de Copacabana durante o levante tenentista de 1922.",
            "d": "Massacre de Haximu (ocorrido em 1993, em Roraima), no qual garimpeiros ilegais armados atacaram e assassinaram dezesseis indígenas Yanomami, incluindo mulheres e crianças, com o objetivo deliberado de destruir aquele grupo comunitário.",
            "e": "Conflito da Cabanagem nas margens do rio Pará em meados do século XIX."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Recuperar o caso do Massacre de Haximu (1993): garimpeiros brasileiros armados com espingardas e facões invadiram a aldeia Yanomami de Haximu e massacraram crianças e idosos de forma premeditada e covarde.",
            "Analisar o desfecho no STF e no STJ: os tribunais superiores brasileiros confirmaram a condenação dos criminosos pelo crime de genocídio, reconhecendo formalmente que o ataque visava destruir um grupo étnico minoritário.",
            "Concluir que o julgamento de Haximu constitui precedente histórico de responsabilização penal por genocídio indígena no Brasil, confirmando a alternativa D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "sintese-analitica-resistencia-originaria-brasil",
        "enunciado": "Considere o percurso histórico e contemporâneo da luta dos povos indígenas no Brasil estudado no capítulo:\\n\\nI. No século XX, o Estado republicano operou sob a doutrina da tutela paternalista e integracionista (do SPI à Funai), enquanto as grandes obras de infraestrutura da ditadura militar na Amazônia provocaram etnocídios em massa documentados pela Comissão Nacional da Verdade.\\nII. A Constituição Federal de 1988 operou uma revolução jurídica ao abolir o paradigma tutelar, reconhecendo no Artigo 231 os direitos originários, congênitos e imprescritíveis sobre as terras tradicionalmente ocupadas e assegurando no Artigo 232 plena capacidade processual aos povos.\\nIII. A tese do Marco Temporal, formulada por setores ruralistas a partir de condicionantes extrapoladas da TI Raposa Serra do Sol, foi declarada inconstitucional pelo STF em 2023 em nome da Teoria do Indigenato, gerando um conflito institucional de reação legislativa no Congresso Nacional.\\nIV. No século XXI, o protagonismo de organizações de base (como a APIB, a COIAB e as Marchas das Mulheres Indígenas), a ocupação de espaços nos Três Poderes (Bancada do Cocar, liderança na Funai e o Ministério dos Povos Indígenas) e a difusão da filosofia do Bem-Viver consolidaram a luta indígena como salvaguarda vital do equilíbrio bioclimático do planeta Terra.\\n\\nEstão corretas as afirmativas:",
        "opts": {
            "a": "I e II, apenas.",
            "b": "III e IV, apenas.",
            "c": "I, II e III, apenas.",
            "d": "II, III e IV, apenas.",
            "e": "I, II, III e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar os itens I e II: o item I descreve com rigor a evolução histórica da tutela positivista e o custo humano terrível das obras da ditadura; o item II traduz com precisão técnica a virada constitucional libertária dos Artigos 231 e 232 da CF/88.",
            "Avaliar os itens III e IV: o item III consolida o embate entre indigenato e marco temporal e o julgamento histórico de 2023 no STF; o item IV sintetiza com excelência o protagonismo contemporâneo das mulheres, da APIB, do MPI e da sabedoria do Bem-Viver.",
            "Constatar que todas as afirmativas são historicamente exatas, juridicamente rigorosas e pedagogicamente alinhadas com as diretrizes do Ensino Médio, confirmando a alternativa E como gabarito correto."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS302",
        "dificuldade": "dificil",
        "objeto": "indenizacao-benfeitorias-stf-marco-temporal",
        "enunciado": "No julgamento que rejeitou o Marco Temporal em 2023, o STF discutiu a questão das indenizações a ocupantes de boa-fé em terras indígenas demarcadas. A decisão da Suprema Corte estabeleceu que:",
        "opts": {
            "a": "Os ocupantes não indígenas de boa-fé que possuam títulos concedidos pelo poder público têm direito à indenização prévia pelas benfeitorias úteis e necessárias e pelo valor da própria terra nua, mas a demarcação e a posse dos indígenas não podem ser paralisadas ou condicionadas ao pagamento prévio dessas indenizações.",
            "b": "O Estado brasileiro está desobrigado de pagar quaisquer compensações financeiras mesmo a pequenos posseiros de boa-fé.",
            "c": "As comunidades indígenas devem contrair empréstimos bancários particulares para indenizar fazendeiros invasores.",
            "d": "A indenização sobre a terra nua deve ser paga exclusivamente por meio de quotas de exportação de soja e milho.",
            "e": "O direito de posse originária dos povos indígenas é revogado caso o poder público municipal conteste o valor do laudo pericial."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar o ponto de tensão sobre indenizações: o Art. 231, § 6º da CF/88 declara nulos os títulos sobre terra indígena, prevendo indenização unicamente para benfeitorias derivadas da ocupação de boa-fé.",
            "Compreender a modulação aprovada pelo STF em 2023: para evitar conflitos violentos no campo, a Corte permitiu que ocupantes de boa-fé com títulos estatais sejam indenizados pela terra nua pela União, mas garantiu que isso jamais pode servir de pretexto para travar a demarcação ou a posse imediata dos indígenas.",
            "Deduzir que a decisão equilibrou justiça social e reparação histórica sem vulnerar os direitos originários, validando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS204",
        "dificuldade": "dificil",
        "objeto": "balbina-inundacao-ecocidio-amazonia",
        "enunciado": "Construída na década de 1980 no rio Uatumã (Amazonas), a Usina Hidrelétrica de Balbina é classificada por especialistas em energia e ecologia como um dos maiores desastres de engenharia e ecocídio da história do Brasil porque:",
        "opts": {
            "a": "Deixou de gerar eletricidade em virtude do congelamento de suas turbinas de aço no inverno.",
            "b": "Alagou uma área colossal de floresta primária (mais de 2.300 quilômetros quadrados) para gerar uma quantidade insignificante de energia elétrica, provocando a decomposição anaeróbica de milhões de árvores com emissão maciça de metano e a destruição forçada de aldeias ancestrais do povo Waimiri-Atroari.",
            "c": "Provocou a proliferação descontrolada de recifes de coral que paralisaram o curso dos rios vizinhos.",
            "d": "Foi construída inteiramente com madeiras de lei que apodreceram antes da inauguração do reservatório.",
            "e": "Teve seus canais de água desviados para irrigar lavouras de trigo no interior do estado do Pará."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Examinar os dados técnicos de Balbina: seu lago é quase do tamanho do da usina de Tucuruí, mas gera menos de 10% de sua eletricidade, possuindo uma das piores relações entre área inundada e potência instalada do mundo.",
            "Analisar as consequências humanas e ecológicas: o apodrecimento da vegetação submersa poluiu as águas e liberou gases do efeito estufa em grande escala, além de expulsar e dizimar famílias do povo Waimiri-Atroari que habitavam as margens do Uatumã.",
            "Concluir que Balbina exemplifica a violência ambiental e humana dos grandes projetos autoritários da ditadura na Amazônia, confirmando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "linguistica-indigena-linguas-cooficiais",
        "enunciado": "No início do século XXI, municípios brasileiros com expressiva população originária (como São Gabriel da Cachoeira, no Amazonas, e Tacuru, no Mato Grosso do Sul) aprovaram leis municipais históricas instituindo:",
        "opts": {
            "a": "A cobrança compulsória de tributos sobre a comercialização de redes de dormir artesanais.",
            "b": "A obrigatoriedade de que todos os processos judiciais locais fossem redigidos exclusivamente em língua alemã.",
            "c": "A cooficialização de línguas indígenas (como o Nheengatu, Tukano, Baniwa e Guarani) ao lado da língua portuguesa, garantindo o direito de atendimento público, placas bilíngues e ensino formal no idioma materno originário.",
            "d": "A proibição do uso de instrumentos musicais tradicionais durante as festividades cívicas municipais.",
            "e": "A transferência de arquivos documentais históricos para centros cartorários do estado de São Paulo."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender a inovação da cooficialização linguística: o Brasil foi historicamente apresentado como um país monolíngue, silenciando mais de 274 línguas indígenas vivas.",
            "Analisar o exemplo pioneiro de São Gabriel da Cachoeira (2002): o município aprovou o Nheengatu, o Baniwa e o Tukano como línguas oficiais ao lado do português, garantindo cidadania linguística à sua população majoritariamente originária.",
            "Concluir que a cooficialização descoloniza a administração pública e fortalece a sobrevivência das línguas ancestrais, atestando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS302",
        "dificuldade": "dificil",
        "objeto": "marco-temporal-e-seguranca-juridica-critica",
        "enunciado": "Os setores econômicos favoráveis ao Marco Temporal costumam argumentar que a tese é necessária para garantir a 'segurança jurídica' dos proprietários rurais e evitar que propriedades produtivas sejam reivindicadas por indígenas no futuro. A crítica sociológica e jurídica desconstrói esse argumento demonstrando que:",
        "opts": {
            "a": "As propriedades privadas rurais no Brasil não geram empregos ou alimentos para a população urbana.",
            "b": "As terras agricultáveis devem ser compulsoriamente nacionalizadas pelo governo federal no próximo decênio.",
            "c": "O agronegócio exportador de grãos depende exclusivamente da importação de defensivos fabricados na Europa.",
            "d": "A verdadeira 'segurança jurídica' exige o cumprimento da Constituição cidadã, e a tentativa de fixar o marco temporal gera na verdade profunda instabilidade jurídica e conflagração no campo, premiando a grilagem e a violência histórica de quem expulsou comunidades nativas à mão armada.",
            "e": "Os processos judiciais de demarcação de terras indígenas não dependem de estudos antropológicos ou ambientais."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar a retórica da 'segurança jurídica': ela foi usada pelas oligarquias para legitimar títulos paroquiais nulos ou fraudados (grilagem) obtidos mediante violência sobre terras tradicionalmente indígenas.",
            "Compreender o real efeito do marco temporal: ele acirra os conflitos sangrentos no campo, pois incentiva invasores a ameaçar comunidades para provar que elas 'não estavam lá em 1988', fragilizando o Estado de Direito democrático.",
            "Deduzir que a segurança jurídica autêntica reside na demarcação célere e na paz social baseada na justiça constitucional, confirmando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "etnodesenvolvimento-e-sustentabilidade-aldeias",
        "enunciado": "O conceito de 'Etnodesenvolvimento', amplamente debatido na antropologia e incorporado às práticas contemporâneas de associações indígenas brasileiras, define-se como:",
        "opts": {
            "a": "A imposição compulsória de métodos industriais de pasteurização de leite em comunidades ribeirinhas.",
            "b": "A cessão temporária de florestas protegidas para a realização de exercícios bélicos de artilharia naval.",
            "c": "O cancelamento de projetos de microcrédito concedidos a artesãos de cooperativas agrícolas locais.",
            "d": "A substituição total de línguas e dialetos ancestrais por programas de treinamento digital na nuvem.",
            "e": "A capacidade dos próprios povos originários de planejar e gerir projetos de produção econômica, manejo ecológico e bem-estar coletivo (como a castanha, o açaí e o turismo comunitário) de acordo com seus valores culturais, saberes tradicionais e prioridades autônomas."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Conceituar etnodesenvolvimento: contrapõe-se ao 'desenvolvimento imposto de fora para dentro' pelo Estado ou por multinacionais.",
            "Examinar a práxis indígena contemporânea: cooperativas comunitárias (como a de povos indígenas com a castanha ou o café sombreado) geram renda sustentável para a aldeia sem destruir a floresta ou abandonar seus costumes.",
            "Concluir que o etnodesenvolvimento prova que sustentabilidade ecológica e autonomia originária caminham de mãos dadas, confirmando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS204",
        "dificuldade": "dificil",
        "objeto": "garimpo-crime-organizado-amazonia-conexoes",
        "enunciado": "Investigações conduzidas pela Polícia Federal e pelo Ministério Público Federal na última década revelaram uma transformação perigosa na dinâmica do garimpo ilegal em Terras Indígenas (como Yanomami e Munduruku): a atividade deixou de ser uma ação rudimentar de garimpeiros isolados e passou a se articular diretamente com:",
        "opts": {
            "a": "O crime organizado transnacional, facções do narcotráfico, esquemas sofisticados de lavagem de dinheiro no sistema financeiro internacional e contrabando de armas de guerra pesadas.",
            "b": "Cooperativas de pequenos camponeses que praticam a horticultura orgânica de subsistência.",
            "c": "Missões científicas universitárias voltadas exclusivamente para a catalogação de orquídeas raras.",
            "d": "Consórcios estatais de transporte ferroviário de passageiros no interior do planalto paulista.",
            "e": "Entidades diplomáticas da Cruz Vermelha Internacional atuantes em missões humanitárias de paz."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a mutação do garimpo ilegal na Amazônia: a atividade foi industrializada e cooptada pelo crime organizado ('narcogarimpo').",
            "Identificar o modus operandi: dragas milionárias, pistas clandestinas de aviões, uso de fuzis e lavagem do ouro ilegal por meio de Distribuidoras de Títulos e Valores Mobiliários (DTVMs) sob a farsa da 'boa-fé'.",
            "Concluir que o combate ao garimpo exige enfrentar as redes financeiras e criminosas do topo da pirâmide e não apenas os operadores na mata, validando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "biodiversidade-e-conhecimento-tradicional-biopirataria",
        "enunciado": "A proteção jurídica dos saberes e conhecimentos tradicionais associados à biodiversidade (regulada pela Convenção sobre Diversidade Biológica e pela legislação nacional) visa coibir a 'biopirataria', que consiste em:",
        "opts": {
            "a": "A pesca artesanal de camarões realizada por comunidades caiçaras em praias do litoral sudeste.",
            "b": "A apropriação indevida e o patenteamento comercial privado por indústrias farmacêuticas e cosméticas estrangeiras de princípios ativos de plantas medicinais desenvolvidos milenarmente por povos indígenas sem seu consentimento prévio e sem repartição justa de benefícios.",
            "c": "O cultivo rotativo de milho crioulo em clareiras comunitárias sem o uso de adubos fosfatados.",
            "d": "A circulação de sementes nativas entre aldeias vizinhas durante festividades tradicionais de colheita.",
            "e": "O registro em cartórios municipais de cantos sagrados dedicados aos espíritos protetores da mata."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Conceituar biopirataria: empresas e laboratórios multinacionais patenteiam remédios e cosméticos baseados no saber empírico de xamãs e pajés sem pagar nada às comunidades originárias.",
            "Examinar a legislação de proteção: a repartição justa de benefícios e a proteção ao patrimônio genético exigem que qualquer patente derive de consentimento informado e pagamento de royalties aos guardiões da floresta.",
            "Deduzir que o saber originário é patrimônio biocultural intangível que não pode ser saqueado pelo capital financeiro, confirmando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "convenientes-educacao-escolar-indigena-diferenciada",
        "enunciado": "A Educação Escolar Indígena Diferenciada, instituída a partir da Constituição de 1988 e de diretrizes do Conselho Nacional de Educação, rompeu com as práticas integracionistas do passado ao assegurar às escolas nas aldeias:",
        "opts": {
            "a": "A adoção compulsória de manuais didáticos franceses traduzidos literalmente para o português.",
            "b": "A obrigatoriedade de que todos os professores sejam militares reformados do Ministério da Defesa.",
            "c": "Um modelo bilíngue ou multilíngue, específico e intercultural, com professores preferencialmente indígenas de sua própria comunidade, materiais didáticos próprios e calendários escolares integrados aos ciclos da natureza e rituais tradicionais.",
            "d": "O cancelamento de aulas de geografia e história em favor de treinamentos diários de ginástica olímpica.",
            "e": "A exclusão do ensino de ciências exatas para focar unicamente na memorização de fábulas coloniais."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Examinar a ruptura pedagógica da CF/88: antes, a escola na aldeia visava 'civilizar' e apagar a língua materna; hoje, a escola indígena é polo de fortalecimento da identidade, da língua e do território.",
            "Identificar os pilares da escola indígena diferenciada: autonomia curricular, formação de professores da própria etnia, material didático na língua do povo e respeito ao tempo ecológico das cheias e colheitas.",
            "Concluir que a educação diferenciada atua como instrumento de descolonização e preservação cultural, validando a alternativa C."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "emergencia-climatica-e-rios-voadores-amazonia",
        "enunciado": "Estudos climatológicos fundamentais de pesquisadores como Antonio Donato Nobre e Carlos Nobre comprovam o papel vital da floresta amazônica na produção dos 'rios voadores' (massas gigantescas de vapor d'água bombeadas pelas árvores que irrigam o Centro-Oeste, Sudeste e Sul do Brasil). A conexão dessa descoberta científica com a luta dos povos indígenas revela que:",
        "opts": {
            "a": "A navegação a vapor no rio da Prata independe das condições climáticas do continente sul-americano.",
            "b": "O agronegócio paulista e mato-grossense sobreviveria normalmente sem a ocorrência de chuvas no verão.",
            "c": "As reservas de minério de ferro em Minas Gerais aumentam de volume com o avanço do desmatamento.",
            "d": "Ao defenderem suas terras contra a destruição da floresta, os povos indígenas protegem diretamente o regime de chuvas que abastece as hidrelétricas, as cidades e as lavouras do agronegócio brasileiro, evidenciando que destruir as terras originárias equivale a condenar a economia do país ao colapso por seca severa.",
            "e": "O aumento da queima de florestas tropicais atua como mecanismo de resfriamento térmico dos oceanos."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender a física dos rios voadores: uma árvore amazônica de grande porte bombeia até mil litros de água por dia para a atmosfera; esses vapores viajam até o Sul e Sudeste, garantindo a chuva indispensável para a agricultura e os reservatórios de água urbana.",
            "Articular com a geopolítica indígena: ao proteger a floresta densa contra o fogo e o desmatamento, os povos indígenas sustentam gratuitamente a economia agrícola do próprio agronegócio que tenta invadir suas terras.",
            "Concluir que atacar as terras indígenas é um ato de autofagia suicida da economia nacional, confirmando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "fechamento-eixo-iv-memoria-identidade-diversidade",
        "enunciado": "Considere o conjunto das temáticas analisadas ao longo do Eixo IV (Memória, Identidades e Diversidade Cultural: Epistemologias Históricas, Civilizações Ameríndias, Áfricas pré-coloniais, Diáspora Atlântica, Quilombos e Resistência Anticolonial, Ideologias de Branqueamento, Protagonismo Negro e Indígena, Movimento Negro Contemporâneo e a Luta Indígena Atual):\\n\\nI. A reconstrução historiográfica contemporânea superou a visão eurocêntrica tradicional, reconhecendo os povos indígenas e as civilizações africanas como sujeitos históricos complexos, produtores de conhecimento, filosofia e tecnologia antes da invasão colonial.\\nII. As resistências anticoloniais (de Palmares e da Revolta dos Malês aos protestos de rua e lutas sindicais) comprovam que negros e originários nunca aceitaram passivamente a escravidão ou o esbulho, forjando na luta suas identidades e territórios de liberdade.\\nIII. As ideologias do racismo científico do século XIX e o mito da democracia racial operaram como engrenagens de apagamento e dominação, sendo progressivamente desconstruídas pela sociologia crítica e pelo protagonismo das vanguardas negras e originárias.\\nIV. No Brasil do século XXI, a consolidação de políticas de ação afirmativa, o cumprimento das Leis 10.639/03 e 11.645/08, a rejeição do Marco Temporal e a defesa irrestrita dos territórios quilombolas e indígenas constituem imperativos inegociáveis para a justiça de reparação histórica e a sobrevivência ecológica do planeta.\\n\\nEstão corretas as afirmativas:",
        "opts": {
            "a": "I e II, apenas.",
            "b": "III e IV, apenas.",
            "c": "I, II e III, apenas.",
            "d": "II, III e IV, apenas.",
            "e": "I, II, III e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar os itens I e II: o item I sintetiza com perfeição a virada conceitual descolonial sobre a África e a América originária; o item II traduz a tese historiográfica central da agência combativa de negros e indígenas contra a violência colonial.",
            "Avaliar os itens III e IV: o item III consolida o papel das ideologias de dominação e sua desmistificação pelas vozes de intelectuais e movimentos sociais; o item IV sintetiza os grandes desafios contemporâneos de reparação, direitos territoriais e equilíbrio planetário do Eixo IV.",
            "Constatar que todas as afirmativas são irretocáveis, historicamente coordenadas e consagram o fechamento triunfal de 100% do Eixo IV do Ensino Médio de História, confirmando a alternativa E como gabarito exato."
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
objeto_de_conhecimento: "A Condição dos Povos Indígenas no Brasil Contemporâneo: A Tutela do SPI (Serviço de Proteção aos Índios) e a Criação da Funai; O Etnocídio e os Impactos Devastadores das Obras da Ditadura Militar na Amazônia (Transamazônica, Usina de Balbina e Território Yanomami); O Artigo 231 da Constituição de 1988: O Reconhecimento dos Direitos Originários sobre as Terras Tradicionalmente Ocupadas; A Disputa Política e Jurídica em Torno da Tese do 'Marco Temporal'; O Protagonismo da APIB (Articulação dos Povos Indígenas do Brasil) e as Lideranças no Congresso e Ministério dos Povos Indígenas."
ebook_fonte: "em-his-c44-luta-indigena-contemporanea-demarcacao-marco-temporal-povos-originarios.md"
habilidades: "EM13CHS102, EM13CHS204, EM13CHS302, EM13CHS601, EM13CHS605"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Lista de Exercícios: A Luta Indígena Contemporânea: Demarcação Territorial, Marco Temporal e Vozes Originárias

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

- ACOSTA, Alberto. *O Bem Viver: Uma Oportunidade para Imaginar Outros Mundos*. São Paulo: Autonomia Literária / Elefante, 2016.
- BRASIL. *Constituição da República Federativa do Brasil de 1988*. Brasília: Presidência da República, 1988.
- COMISSÃO NACIONAL DA VERDADE (CNV). *Relatório Final: Violações de Direitos Humanos dos Povos Indígenas (Volume II - Texto 5)*. Brasília: CNV, 2014.
- KRENAK, Ailton. *Ideias para Adiar o Fim do Mundo*. São Paulo: Companhia das Letras, 2019.
- MENDES JÚNIOR, João. *Os Indígenas do Brazil: Seus Direitos Individuaes e Polyticos*. São Paulo: Typographia Hennies Irmãos, 1912.
- NOBRE, Antonio Donato. *O Futuro Climático da Amazônia: Relatório de Avaliação Científica*. São José dos Campos: ARA, CCST-INPE, INPA, 2014.
- OLIVEIRA, João Pacheco de. *O Nascimento do Brasil e Outros Ensaios: 'Pacificação', Regime Tutelar e Cidadania Indígena*. Rio de Janeiro: Contra Capa, 2016.
- SUPREMO TRIBUNAL FEDERAL (STF). *Recurso Extraordinário 1.017.365 (Repercussão Geral - Tema 1.031: Marco Temporal de Terras Indígenas)*. Relator: Min. Edson Fachin. Julgado em 21/09/2023.
"""
    md_lines.append(references)

    content = "\\n".join(md_lines)

    draft_path = "temp_draft_c44.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Rascunho {draft_path} gerado com sucesso!")

if __name__ == "__main__":
    generate_exercises()
''')

if __name__ == "__main__":
    create_c44_script()
    print("Script build_his_em_c44.py criado com sucesso!")

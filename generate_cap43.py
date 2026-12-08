# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de História EM - Capítulo 43
Objeto de Conhecimento: O Movimento Negro Contemporâneo: Direitos Civis, MNU e Vidas Negras Importam
Total de questões: 60 (20 básicas, 20 intermediárias, 20 difíceis com 3 etapas)
Gabaritos balanceados: 12 A, 12 B, 12 C, 12 D, 12 E (ciclo A->B->C->D->E)
Zero cifrão, zero jargão pedante, conformidade estrita de mundo fechado.
"""

import sys
import re

def create_c43_script():
    output_path = "build_his_em_c43.py"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write('''# -*- coding: utf-8 -*-
"""
Script de geração dos 60 exercícios do Capítulo 43 de História EM.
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
        "objeto": "movimento-direitos-civis-eua-jim-crow",
        "enunciado": "Nos Estados Unidos, as chamadas leis Jim Crow, vigorantes entre o final do século XIX e meados da década de 1960, caracterizavam-se por:",
        "opts": {
            "a": "Instituir a segregação racial legal obrigatória no Sul do país, separando negros e brancos em escolas, transportes, bebedouros e banheiros públicos sob a farsa de 'iguais, mas separados'.",
            "b": "Determinar a distribuição equitativa de terras agrícolas a ex-escravizados do vale do rio Mississippi.",
            "c": "Garantir o direito de voto automático e isento de taxas a todas as famílias afro-americanas.",
            "d": "Proibir o funcionamento de indústrias armamentistas no estado da Califórnia.",
            "e": "Obrigar os bancos nova-iorquinos a concederem empréstimos subsidiados para operários têxteis."
        },
        "gabarito": "a",
        "resolucao": "O regime Jim Crow oficializou o racismo de Estado no sul dos EUA, impondo a humilhante segregação espacial e despojando a população negra de direitos civis básicos até as conquistas dos anos 1960."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "rosa-parks-boicote-onibus-montgomery",
        "enunciado": "Em 1955, na cidade de Montgomery (Alabama), a costureira negra Rosa Parks desencadeou um dos marcos fundadores do Movimento pelos Direitos Civis ao:",
        "opts": {
            "a": "Publicar um manifesto exigindo a dissolução imediata do Congresso dos Estados Unidos.",
            "b": "Recusar-se a ceder seu assento no ônibus coletivo a um passageiro branco, dando início a um boicote de mais de um ano liderado pelo pastor Martin Luther King Jr.",
            "c": "Liderar uma greve de mineradores de carvão mineral no estado de Ohio.",
            "d": "Pintar murais artísticos revolucionários nos muros da Casa Branca em Washington.",
            "e": "Distribuir panfletos de apoio à Revolução Cubana nos portos da Flórida."
        },
        "gabarito": "b",
        "resolucao": "O ato de desobediência corajosa de Rosa Parks iniciou o boicote de 381 dias aos ônibus de Montgomery, forçando a Suprema Corte dos EUA a declarar inconstitucional a segregação nos transportes públicos."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "martin-luther-king-desobediencia-civil",
        "enunciado": "A estratégia de ação política adotada pelo pastor batista Martin Luther King Jr. na luta pelos direitos civis apoiava-se fundamentalmente no princípio da:",
        "opts": {
            "a": "Luta armada de guerrilha urbana em bairros fabris do norte do país.",
            "b": "Submissão voluntária e passiva a todas as ordens de prisão decretadas por delegados sulistas.",
            "c": "Não violência ativa e desobediência civil inspirada na resistência pacífica de Mahatma Gandhi, combinando marchas, protestos e boicotes pacíficos.",
            "d": "Defesa do retorno compulsório de todos os afro-americanos ao continente africano.",
            "e": "Aliança partidária com governadores segregacionistas em troca de doações eleitorais."
        },
        "gabarito": "c",
        "resolucao": "Martin Luther King Jr. adotou a não violência ativa, demonstrando a força moral e cívica da resistência desarmada para expor a brutalidade policial e conquistar a simpatia da opinião pública mundial."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "malcolm-x-nacionalismo-negro",
        "enunciado": "Diferenciando-se da abordagem integracionista e não violenta de Martin Luther King Jr., o líder Malcolm X notabilizou-se por:",
        "opts": {
            "a": "Propor o fechamento de todas as mesquitas islâmicas existentes em território norte-americano.",
            "b": "Apoiar a política externa de invasão militar dos Estados Unidos na Guerra do Vietnã.",
            "c": "Defender a concessão de subsídios fiscais para grandes produtores rurais de trigo.",
            "d": "Sustentar o nacionalismo negro, o orgulho de raça, a autonomia comunitária e o direito irrestrito de legítima defesa e autodefesa armada 'por qualquer meio necessário'.",
            "e": "Reivindicar a manutenção de escolas públicas exclusivas para imigrantes britânicos."
        },
        "gabarito": "d",
        "resolucao": "Malcolm X desafiou a retórica pacífica, afirmando que a comunidade negra tinha o dever de revidar a violência racista com autodefesa e construir seu próprio poder econômico e político independente."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "panteras-negras-programas-sociais",
        "enunciado": "Fundado em 1966 por Huey Newton e Bobby Seale em Oakland (Califórnia), o Partido dos Panteras Negras (Black Panther Party) combinou o patrulhamento armado contra a violência policial com:",
        "opts": {
            "a": "A promoção de touradas espanholas nas periferias de grandes cidades do Oeste.",
            "b": "O treinamento militar de diplomatas embaixadores em viagens pela Europa.",
            "c": "A destruição sistemática de centros de saúde materno-infantil em bairros operários.",
            "d": "O apoio explícito a leis que restringiam a sindicalização de mineiros de cobre.",
            "e": "Programas sociais comunitários revolucionários de base, como café da manhã gratuito para crianças pobres, ambulatórios médicos e cursos de alfabetização popular."
        },
        "gabarito": "e",
        "resolucao": "Além de empunharem armas para monitorar abordagens policiais, os Panteras Negras criaram o famoso programa comunitário de café da manhã que alimentava milhares de crianças vulneráveis diariamente."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "apartheid-africa-do-sul-segregacao",
        "enunciado": "O regime do Apartheid, implementado na África do Sul a partir de 1948 pelo Partido Nacional dos africâneres, consistiu em:",
        "opts": {
            "a": "Um sistema institucionalizado de segregação racial e opressão estatal, no qual a minoria branca monopolizava o poder político e econômico enquanto a maioria negra era privada da cidadania e confinada em bantustões.",
            "b": "Um plano de reforma agrária socialista que transferiu minas de diamantes para sindicatos de operários negros.",
            "c": "Uma federação democrática multipartidária que concedeu autonomia igualitária a todas as províncias.",
            "d": "Um acordo de cooperação militar assinado entre o governo de Pretória e as nações do bloco soviético.",
            "e": "Um modelo ecológico de desenvolvimento sustentável que proibia a caça de animais na savana."
        },
        "gabarito": "a",
        "resolucao": "O Apartheid institucionalizou o racismo em leis que proibiam casamentos inter-raciais, retiravam direitos políticos dos negros e os forçavam a viver em reservas territoriais desérticas (bantustões)."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "nelson-mandela-congresso-nacional-africano",
        "enunciado": "Líder histórico do Congresso Nacional Africano (CNA), Nelson Mandela passou vinte e sete anos preso (grande parte na prisão de Robben Island) por:",
        "opts": {
            "a": "Desviar verbas públicas destinadas à construção de ferrovias na província do Cabo.",
            "b": "Liderar a resistência contra o regime segregacionista do Apartheid e comandar a ala armada do CNA (a Lança da Nação) após o massacre de Sharpeville.",
            "c": "Recusar-se a assinar tratados de paz com as forças de ocupação naval britânicas.",
            "d": "Defender a privatização em massa de minas de ouro em favor de companhias norte-americanas.",
            "e": "Comandar esquadrilhas de aviação militar em incursões armadas na bacia do rio Congo."
        },
        "gabarito": "b",
        "resolucao": "Após o banimento do CNA e a carnificina estatal em Sharpeville (1960), Mandela fundou o Umkhonto we Sizwe (A Lança da Nação) para atos de sabotagem econômica contra o regime racista, sendo condenado à prisão perpétua em 1964."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "steve-biko-movimento-consciencia-negra",
        "enunciado": "Na África do Sul dos anos 1970, o líder estudantil Steve Biko impulsionou o Movimento de Consciência Negra, que sustentava como tese central:",
        "opts": {
            "a": "A cooperação submissa com o governo segregacionista para receber cargos administrativos menores.",
            "b": "A adoção da língua alemã como idioma de instrução obrigatório em todas as escolas de Soweto.",
            "c": "A libertação psicológica dos negros da opressão introjetada, ensinando que a mente dos oprimidos era a arma mais potente do opressor e que o negro devia ter orgulho de sua identidade.",
            "d": "O fechamento imediato de todas as universidades públicas de formação médica.",
            "e": "O apoio à exportação de diamantes brutos sem a cobrança de tributos aduaneiros."
        },
        "gabarito": "c",
        "resolucao": "Steve Biko ensinou que 'a arma mais poderosa nas mãos do opressor é a mente do oprimido', inspirando o Levante de Soweto de 1976 antes de ser assassinado sob tortura pela polícia sul-africana em 1977."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "frente-negra-brasileira-contexto-1930",
        "enunciado": "A Frente Negra Brasileira (FNB), fundada em 1931 em São Paulo, representou uma experiência pioneira de mobilização de massas da população negra no pós-abolição porque:",
        "opts": {
            "a": "Organizou tropas rebeldes para invadir quartéis da marinha de guerra em Santos.",
            "b": "Defendeu a restauração da coroa imperial dos Bragança em plebiscito nacional.",
            "c": "Proibiu a filiação de operários e empregadas domésticas em seus quadros de associados.",
            "d": "Reuniu dezenas de milhares de filiados, promoveu cursos de alfabetização, editou o jornal 'A Voz da Raça', combateu a discriminação em clubes e constituiu-se em partido político registrado.",
            "e": "Monopolizou a exportação de sacas de café para o mercado dos Estados Unidos."
        },
        "gabarito": "d",
        "resolucao": "A FNB atuou fortemente na educação e na elevação da autoestima do povo negro, tornando-se o primeiro partido político negro do Brasil em 1936 até ser fechada pelo golpe do Estado Novo de Vargas em 1937."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "mnu-fundacao-teatro-municipal-1978",
        "enunciado": "Em 7 de julho de 1978, em plena ditadura militar brasileira, cerca de duas mil pessoas reuniram-se nas escadarias do Teatro Municipal de São Paulo para fundar o Movimento Negro Unificado (MNU). Esse ato histórico foi motivado pela:",
        "opts": {
            "a": "Proibição da venda de café nos mercados municipais da zona sul paulistana.",
            "b": "Exigência de aumento de salários para generais de divisão do Ministério do Exército.",
            "c": "Decisão do governo federal de transferir a capital de Brasília para Porto Alegre.",
            "d": "Comemoração oficial do centenário do desembarque da esquadra de caravelas portuguesas.",
            "e": "Denúncia pública da tortura e assassinato do jovem feirante negro Robson Silveira da Luz na delegacia e da expulsão de quatro jovens negros do Clube de Regatas Tietê."
        },
        "gabarito": "e",
        "resolucao": "O assassinato do trabalhador Robson por policiais e o caso de racismo explícito no Clube Tietê detonaram o ato de 1978 no Teatro Municipal, marco histórico de refundação combativa do movimento negro no Brasil."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "mnu-20-novembro-vs-13-maio",
        "enunciado": "Uma das mais importantes rupturas conceituais propostas pelo Movimento Negro Unificado (MNU) no final dos anos 1970 em relação à memória nacional consistiu em:",
        "opts": {
            "a": "Rejeitar a celebração paternalista do 13 de Maio (dia da assinatura da Lei Áurea pela princesa Isabel) e instituir o 20 de Novembro (data da morte de Zumbi dos Palmares) como o verdadeiro Dia Nacional da Consciência Negra.",
            "b": "Exigir a conversão compulsória de feriados cívicos em dias de trabalho não remunerado nas fábricas.",
            "c": "Reivindicar a inclusão da bandeira monárquica do Império nos prédios de prefeituras municipais.",
            "d": "Substituir o hino nacional brasileiro por canções de marcha militar prussiana.",
            "e": "Proibir manifestações populares nas ruas durante os jogos da Copa do Mundo de futebol."
        },
        "gabarito": "a",
        "resolucao": "O MNU recusou a narrativa oficial do 'escravo passivo libertado pela generosidade da princesa branca' e resgatou Zumbi e a resistência quilombola, consagrando o 20 de Novembro como símbolo de luta e protagonismo negro."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "conferencia-durban-2001-acoes-afirmativas",
        "enunciado": "A III Conferência Mundial contra o Racismo, Discriminação Racial, Xenofobia e Intolerância Correlata, realizada em Durban (África do Sul) em 2001, teve impacto decisivo nas políticas públicas brasileiras porque:",
        "opts": {
            "a": "Proibiu o comércio exterior de grãos entre os países do hemisfério sul e do norte.",
            "b": "Levou o Estado brasileiro a reconhecer publicamente perante a comunidade internacional a persistência do racismo estrutural no país e a necessidade de implementar ações afirmativas de reparação histórica.",
            "c": "Determinou a extinção de todas as universidades públicas federais na América Latina.",
            "d": "Exigiu a repatriação imediata de diplomatas da Organização das Nações Unidas.",
            "e": "Autorizou a privatização integral de reservas florestais demarcadas na África austral."
        },
        "gabarito": "b",
        "resolucao": "Em Durban, a delegação brasileira (com protagonismo de ativistas negros) obteve o compromisso formal do Estado com políticas de equidade racial, abrindo caminho direto para a instituição das cotas universitárias e leis afirmativas."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "lei-12711-2012-lei-de-cotas",
        "enunciado": "Sancionada em 2012, a Lei Federal nº 12.711 (conhecida como Lei de Cotas) representou uma transformação profunda no ensino superior público brasileiro ao estabelecer que:",
        "opts": {
            "a": "Apenas estudantes de escolas particulares bilíngues teriam acesso a vagas em cursos de medicina.",
            "b": "Todas as universidades federais seriam transferidas para áreas rurais de difícil acesso.",
            "c": "Cinquenta por cento das vagas em universidades e institutos federais devem ser reservadas para estudantes oriundos de escolas públicas, com subcotas étnico-raciais para pretos, pardos e indígenas e critérios de renda.",
            "d": "Os diplomas universitários perderiam a validade jurídica após dez anos de formatura.",
            "e": "O ensino superior gratuito seria restrito a filhos de funcionários públicos de tribunais estaduais."
        },
        "gabarito": "c",
        "resolucao": "A Lei de Cotas articulou classe social (escola pública e renda) e raça (pretos, pardos e indígenas), multiplicando a presença de jovens negros e periféricos no ensino superior público federal."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "artigo-68-adct-quilombolas-direitos",
        "enunciado": "O Artigo 68 do Ato das Disposições Constitucionais Transitórias (ADCT) da Constituição Federal de 1988 estabeleceu um direito histórico fundamental para as comunidades remanescentes de quilombos ao determinar que:",
        "opts": {
            "a": "Suas moradias deveriam ser desocupadas para a implantação de pastagens de gado bovino.",
            "b": "Os moradores deveriam pagar tributos anuais em dinheiro aos antigos senhores de terras.",
            "c": "As áreas quilombolas seriam convertidas em campos de instrução militar das Forças Armadas.",
            "d": "Aos remanescentes das comunidades dos quilombos que estejam ocupando suas terras é reconhecida a propriedade definitiva, devendo o Estado emitir-lhes os respectivos títulos coletivos.",
            "e": "Os quilombolas ficavam proibidos de comercializar seus produtos agrícolas em feiras municipais."
        },
        "gabarito": "d",
        "resolucao": "O Art. 68 do ADCT reconheceu a posse imemorial e garantiu a titulação coletiva e inalienável das terras quilombolas, transformando o quilombo histórico de crime colonial em direito constitucional de reparação."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "black-lives-matter-origem-2013",
        "enunciado": "O movimento 'Black Lives Matter' (Vidas Negras Importam) surgiu nos Estados Unidos em 2013 como uma reação popular e ativista nas redes sociais e nas ruas motivada pela:",
        "opts": {
            "a": "Proibição da exibição de filmes de basquete em emissoras de televisão por assinatura.",
            "b": "Eleição de ministros de tribunais do trabalho com mandato vitalício na Europa.",
            "c": "Queda das taxas de juros cobradas por companhias imobiliárias em bairros suburbanos.",
            "d": "Greve de maquinistas de linhas férreas metropolitanas na cidade de Chicago.",
            "e": "Absolvição do vigia George Zimmerman após o assassinato a tiros do adolescente negro desarmado Trayvon Martin, em Sanford (Flórida)."
        },
        "gabarito": "e",
        "resolucao": "Fundado pelas ativistas Alicia Garza, Patrisse Cullors e Opal Tometi sob a hashtag #BlackLivesMatter, o movimento explodiu em protestos diante da impunidade da morte do jovem Trayvon Martin em 2012."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS501",
        "dificuldade": "basico",
        "objeto": "george-floyd-protestos-globais-2020",
        "enunciado": "Em maio de 2020, o assassinato de George Floyd por um policial branco em Mineápolis (asfixiado durante mais de nove minutos sob a alegação de uso de uma nota falsa de vinte dólares) provocou:",
        "opts": {
            "a": "A maior onda global de manifestações antirracistas do século XXI, mobilizando milhões de pessoas nos Estados Unidos, no Brasil e no mundo contra a brutalidade policial e o racismo estrutural.",
            "b": "A imediata supressão de todos os departamentos de segurança pública nas capitais norte-americanas.",
            "c": "O cancelamento de todas as eleições presidenciais agendadas para o final do ano nos EUA.",
            "d": "A obrigatoriedade de importação de viaturas policiais fabricadas exclusivamente no Canadá.",
            "e": "O confisco de bens de corporações bancárias pelo governo federal na cidade de Washington."
        },
        "gabarito": "a",
        "resolucao": "A agonia filmada de Floyd ('Eu não consigo respirar') transformou o Black Lives Matter no maior levante civil em décadas, ecoando nas periferias do Brasil contra a letalidade policial que atinge jovens negros."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "estatuto-igualdade-racial-lei-12288",
        "enunciado": "Promulgado no Brasil em 2010, o Estatuto da Igualdade Racial (Lei nº 12.288/2010) é um instrumento legislativo que estabelece diretrizes para:",
        "opts": {
            "a": "Restringir o acesso de estudantes negros a cursos técnicos profissionalizantes.",
            "b": "Promover a igualdade de oportunidades, combater o racismo institucional e defender os direitos étnico-raciais individuais, coletivos e difusos da população negra.",
            "c": "Financiar a exportação de soja transgênica com isenção total de impostos estaduais.",
            "d": "Determinar o encerramento compulsório de atividades em terreiros tradicionais de candomblé.",
            "e": "Substituir as aulas de história geral por treinamento diário em esportes aquáticos."
        },
        "gabarito": "b",
        "resolucao": "O Estatuto consolidou direitos fundamentais da população negra nas áreas de saúde, educação, trabalho, moradia, cultura e liberdade religiosa, tornando mandatórias políticas públicas de combate à discriminação."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS605",
        "dificuldade": "basico",
        "objeto": "marcha-mulheres-negras-2015-brasilia",
        "enunciado": "Realizada em novembro de 2015 na Esplanada dos Ministérios em Brasília, a 'Marcha das Mulheres Negras contra o Racismo, a Violência e pelo Bem Viver' reuniu mais de cinquenta mil ativistas para exigir:",
        "opts": {
            "a": "A desregulamentação de leis trabalhistas em fábricas do setor automobilístico.",
            "b": "O aumento dos juros cobrados pelo Banco Central em compras feitas com cartão de crédito.",
            "c": "O fim do feminicídio e do genocídio da juventude negra, a titulação de terras quilombolas e a implementação do conceito ancestral de Bem Viver como alternativa de sociedade justa.",
            "d": "A extinção compulsória de postos de saúde de atenção básica na periferia das metrópoles.",
            "e": "O pagamento de passagens aéreas gratuitas para viagens diplomáticas de luxo ao exterior."
        },
        "gabarito": "c",
        "resolucao": "A Marcha histórica de 2015 deu visibilidade à força do feminismo negro brasileiro, pautando o Bem Viver, a proteção contra a violência de Estado e a justiça reprodutiva e territorial para as mulheres negras."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "massacre-sharpeville-1960",
        "enunciado": "Em 21 de março de 1960, na África do Sul, a polícia abriu fogo contra uma multidão desarmada que protestava pacificamente contra a obrigatoriedade da 'lei do passe', matando sessenta e nove pessoas. Esse episódio ficou conhecido como Massacre de Sharpeville e levou a ONU a instituir a data como o:",
        "opts": {
            "a": "Dia Mundial do Meio Ambiente e dos Oceanos Limpos.",
            "b": "Dia Internacional da Literatura Medieval e do Teatro Clássico.",
            "c": "Dia da Aviação Civil e das Rotas de Carga Transatlântica.",
            "d": "Dia Internacional para a Eliminação da Discriminação Racial.",
            "e": "Dia do Comércio Justo e das Taxas Alfandegárias Reduzidas."
        },
        "gabarito": "d",
        "resolucao": "Em homenagem às vítimas do massacre de Sharpeville assassinadas pela polícia racista sul-africana, a ONU consagrou o dia 21 de março como o Dia Internacional para a Eliminação da Discriminação Racial."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "letramento-racial-e-acoes-afirmativas",
        "enunciado": "No debate educacional contemporâneo no Brasil, o conceito de 'letramento racial' refere-se:",
        "opts": {
            "a": "Ao aprendizado de métodos de cálculo matemático para investimento na bolsa de valores.",
            "b": "À memorização de versos poéticos parnasianos para exames de certificação de diplomatas.",
            "c": "À padronização de fontes tipográficas utilizadas em jornais de circulação matutina.",
            "d": "Ao treino militar de segurança privada oferecido a seguranças de lojas de shopping center.",
            "e": "Ao processo pedagógico e reflexivo de conscientização crítica que capacita os indivíduos a reconhecer o racismo estrutural nas palavras, instituições e condutas, desconstruindo preconceitos e promovendo a equidade."
        },
        "gabarito": "e",
        "resolucao": "O letramento racial desenvolve a competência crítica para desmistificar práticas racistas naturalizadas, entender privilégios e adotar uma postura ativamente antirracista na educação e no trabalho."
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
        "objeto": "marcha-washington-1963-impacto-legislativo",
        "enunciado": "A Marcha sobre Washington por Emprego e Liberdade, realizada em agosto de 1963 diante de mais de duzentas e cinquenta mil pessoas, reuniu lideranças religiosas e sindicais. O impacto político desse megaevento manifestou-se de forma concreta na:",
        "opts": {
            "a": "Aprovação, pelo Congresso norte-americano, da histórica Lei dos Direitos Civis de 1964 (que baniu a segregação em locais públicos) e da Lei do Direito ao Voto de 1965.",
            "b": "Proibição compulsória de protestos pacíficos nas proximidades de monumentos nacionais em Washington.",
            "c": "Criação de zonas francas industriais com isenção fiscal em áreas desérticas do estado do Texas.",
            "d": "Nomeação de oficiais do Exército para administrar as linhas férreas do interior do país.",
            "e": "Revogação da Constituição norte-americana de 1787 em favor de um regime parlamentarista."
        },
        "gabarito": "a",
        "resolucao": "A comoção provocada pelo discurso 'I Have a Dream' de King e a pressão de massas forçaram a aprovação da Civil Rights Act de 1964 e da Voting Rights Act de 1965, desmantelando a base jurídica do regime Jim Crow."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "cointelpro-repressao-aos-panteras-negras",
        "enunciado": "Documentos oficiais desclassificados pelo governo dos Estados Unidos comprovaram que o Partido dos Panteras Negras foi alvo de um violento programa secreto de espionagem e contra-inteligência do FBI (o COINTELPRO), liderado por J. Edgar Hoover. O objetivo explícito desse programa estatal era:",
        "opts": {
            "a": "Financiar a publicação de livros didáticos em línguas africanas tradicionais.",
            "b": "Infiltrar agentes, provocar disputas internas, incriminar forjadamente ativistas e assassinar lideranças negras proeminentes (como Fred Hampton) para impedir a ascensão de um 'messias negro' que unisse o movimento.",
            "c": "Proteger os voluntários do programa de café da manhã de represálias de supremacistas brancos.",
            "d": "Construir postos médicos comunitários em bairros de imigrantes porto-riquenhos.",
            "e": "Incentivar a participação de jovens negros nas eleições primárias do Partido Democrata."
        },
        "gabarito": "b",
        "resolucao": "O COINTELPRO tratava os Panteras como 'a maior ameaça à segurança interna dos EUA', executando assassinatos sumários (como o de Fred Hampton enquanto dormia em Chicago) e sabotando lideranças negras."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "pressao-internacional-boicote-apartheid",
        "enunciado": "A queda do regime racista do Apartheid na África do Sul nos anos 1990 resultou da combinação entre a insurreição popular interna de massas e uma intensa pressão geopolítica global, expressa por:",
        "opts": {
            "a": "Invasões navais das Forças de Paz da ONU que desembarcaram tanques na Cidade do Cabo.",
            "b": "Tratados comerciais secretos assinados entre Pretória e países exportadores de petróleo do Golfo Pérsico.",
            "c": "Sanções econômicas abrangentes, desinvestimentos corporativos internacionais, embargo de armamentos e expulsão da África do Sul de organismos multilaterais e competições esportivas globais (como as Olimpíadas).",
            "d": "Apoio militar incondicional oferecido pelo governo britânico aos batalhões de polícia sul-africanos.",
            "e": "Concessão de subsídios industriais aos exportadores de carvão mineral de Joanesburgo."
        },
        "gabarito": "c",
        "resolucao": "O isolamento moral e econômico tornou o Apartheid insustentável: sem poder exportar e banido de Jogos Olímpicos e competições mundiais, o governo de Pretória foi forçado a negociar o fim do regime com Mandela."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "imprensa-negra-paulista-anos-1920",
        "enunciado": "Nas primeiras décadas da República brasileira, a chamada 'Imprensa Negra Paulista' (com periódicos combativos como 'O Menelick' e 'O Clarim da Alvorada') desempenhou um papel sociopolítico fundamental ao:",
        "opts": {
            "a": "Defender a censura estatal obrigatória a manifestações artísticas populares de rua.",
            "b": "Exigir a cobrança de mensalidades em escolas primárias comunitárias de imigrantes.",
            "c": "Apoiar a expulsão de operários fabris das vilas industriais do bairro da Mooca.",
            "d": "Criar um espaço autônomo de circulação de notícias, denúncias contra o preconceito de cor, debate cívico e valorização cultural que a grande imprensa burguesa silenciava sistematicamente.",
            "e": "Proibir que trabalhadores negros frequentassem cursos técnicos noturnos da Faculdade de Direito."
        },
        "gabarito": "d",
        "resolucao": "A Imprensa Negra desmentiu a cordialidade republicana: seus jornais noticiavam a discriminação cotidiana, articulavam a solidariedade e formaram a geração de militantes que fundaria a Frente Negra Brasileira em 1931."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "ditadura-militar-e-censura-ao-debate-racial",
        "enunciado": "Durante a ditadura civil-militar brasileira (1964–1985), o debate público sobre relações raciais sofreu forte perseguição ideológica por parte dos órgãos de segurança do regime, que sustentavam a tese de que:",
        "opts": {
            "a": "O Brasil deveria adotar imediatamente a legislação de segregação territorial do modelo sul-africano.",
            "b": "As escolas de samba cariocas precisavam ser substituídas por corais folclóricos de imigrantes bávaros.",
            "c": "A língua portuguesa deveria ser abolida em repartições públicas federais em favor de línguas indígenas.",
            "d": "A imigração de agricultores japoneses representava a única ameaça à segurança interna do país.",
            "e": "No Brasil imperava uma harmônica 'democracia racial'; logo, qualquer denúncia de preconceito de cor ou organização do movimento negro era classificada como 'subversão' orquestrada para dividir a nação."
        },
        "gabarito": "e",
        "resolucao": "A ditadura militar elevou o mito da democracia racial a dogma de segurança nacional: quem denunciasse o racismo era enquadrado na Lei de Segurança Nacional como subversivo causador de divisão social."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "manifesto-mnu-1978-bandeiras-centrais",
        "enunciado": "Aprovado na histórica assembleia popular de 7 de julho de 1978 nas escadarias do Teatro Municipal de São Paulo, o Manifesto do Movimento Negro Unificado Contra a Discriminação Racial proclamava entre suas diretrizes centrais:",
        "opts": {
            "a": "A denúncia intransigente da violência policial contra os trabalhadores negros, a exigência de punição aos racistas, a libertação de presos políticos negros e a organização autônoma da comunidade nos locais de trabalho e moradia.",
            "b": "O apoio irrestrito ao plano de expansão de indústrias nucleares na costa litorânea fluminense.",
            "c": "A expulsão de operários não alfabetizados dos sindicatos de metalúrgicos do ABC paulista.",
            "d": "A criação de fundos bancários privados com recursos vindos de mineradoras da África do Sul.",
            "e": "A submissão das diretrizes comunitárias aos órgãos de censura prévia do Ministério da Justiça."
        },
        "gabarito": "a",
        "resolucao": "O manifesto do MNU uniu combate ao racismo e luta contra a ditadura: exigiu o fim da violência policial seletiva, a revogação de leis repressivas e a auto-organização política da comunidade negra em todo o Brasil."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "constituinte-1988-bancada-negra-conquistas",
        "enunciado": "Durante os debates da Assembleia Nacional Constituinte de 1987–1988, a chamada 'Bancada Negra' (composta por parlamentares como Benedita da Silva, Carlos Alberto Caó e Paulo Paim, articulados aos movimentos sociais) foi responsável por inserir no texto constitucional:",
        "opts": {
            "a": "O monopólio estatal sobre o refino de derivados de petróleo na bacia de Campos.",
            "b": "A tipificação do racismo como crime inafiançável e imprescritível (Art. 5º, XLII), o reconhecimento do direito à posse definitiva das terras quilombolas (Art. 68 do ADCT) e a proteção das manifestações afro-brasileiras.",
            "c": "A obrigatoriedade de alistamento militar feminino na infantaria das Forças Armadas.",
            "d": "A proibição de cultos e rituais de religiões espíritas em todo o território nacional.",
            "e": "O cancelamento de direitos trabalhistas de férias remuneradas para trabalhadores domésticos."
        },
        "gabarito": "b",
        "resolucao": "A atuação corajosa da bancada negra na Constituinte garantiu conquistas históricas decisivas: o racismo tornou-se crime inafiançável e imprescritível e os quilombos ganharam amparo constitucional inédito."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "stf-adpf-186-igualdade-material-cotas",
        "enunciado": "Ao julgar a ADPF 186 em 2012, o ministro relator Ricardo Lewandowski e o plenário do STF firmaram o entendimento de que as cotas étnico-raciais nas universidades públicas não ferem a Constituição porque:",
        "opts": {
            "a": "As universidades públicas não possuem autonomia para definir seus próprios métodos pedagógicos.",
            "b": "Os concursos vestibulares deveriam ser substituídos por sorteios lotéricos em agências da Caixa Econômica.",
            "c": "A igualdade meramente formal perante a lei é insuficiente para corrigir injustiças históricas acumuladas, legitimando a adoção da igualdade material através de políticas afirmativas reparatórias e de integração social.",
            "d": "O orçamento da União possuía superávit financeiro suficiente para bancar passagens de estudantes ao exterior.",
            "e": "O ensino superior federal deveria limitar-se à formação de técnicos agrícolas para lavouras de exportação."
        },
        "gabarito": "c",
        "resolucao": "O STF consagrou que a igualdade substancial exige medidas afirmativas para nivelar as oportunidades de grupos discriminados pelo racismo secular, validando a legitimidade democrática das cotas étnico-raciais."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "comissao-nacional-da-verdade-e-o-racismo",
        "enunciado": "O relatório final da Comissão Nacional da Verdade (CNV), divulgado em 2014, apontou que durante o período da ditadura militar brasileira as populações negras:",
        "opts": {
            "a": "Não sofreram qualquer tipo de constrangimento policial em virtude da ausência de leis punitivas.",
            "b": "Foram beneficiadas por subsídios financeiros prioritários para a aquisição de residências urbanas.",
            "c": "Ocupavam os postos de maior prestígio na hierarquia dos comandos das três Forças Armadas.",
            "d": "Foram duplamente vitimizadas: sofreram a repressão política do aparato de segurança estatal e continuaram a ser alvo preferencial da violência cotidiana, das execuções sumárias por esquadrões da morte e da tortura policial nas periferias.",
            "e": "Desfrutavam de isenção total de impostos alfandegários na compra de automóveis de passeio."
        },
        "gabarito": "d",
        "resolucao": "A CNV evidenciou que a violência da ditadura não atingiu apenas militantes de classe média, mas exerceu uma repressão contínua, violenta e invisibilizada sobre as comunidades negras e periféricas."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "black-lives-matter-descentralizacao-redes",
        "enunciado": "Uma das características organizacionais mais marcantes do movimento 'Black Lives Matter' no século XXI, que o diferencia das estruturas hierárquicas dos anos 1960, é:",
        "opts": {
            "a": "A obediência estrita a ordens emitidas por um comando central militar com sede em Nova York.",
            "b": "A exigência de filiação compulsória prévia a partidos políticos registrados na justiça eleitoral.",
            "c": "A proibição de protestos de rua e de postagens em plataformas e redes de comunicação digital.",
            "d": "A dependência exclusiva de doações orçamentárias concedidas por ministérios governamentais.",
            "e": "Uma estrutura horizontal e descentralizada, liderada principalmente por mulheres negras e ativistas LGBTQIA+, que combina o ativismo digital veloz com protestos diretos de ocupação das ruas."
        },
        "gabarito": "e",
        "resolucao": "O BLM atua em rede descentralizada (leader-full movement), sem um único líder supremo, potencializando a mobilização rápida via internet e dando protagonismo central a mulheres negras e identidades diversas."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS605",
        "dificuldade": "intermediario",
        "objeto": "racismo-ambiental-comunidades-vulneraveis",
        "enunciado": "O conceito de 'Racismo Ambiental', formulado originalmente pelo sociólogo Robert Bullard nos EUA e amplamente mobilizado pelo movimento negro brasileiro, refere-se:",
        "opts": {
            "a": "À imposição desproporcional dos danos da degradação ambiental (lixões, aterros tóxicos, poluição de bacias, rompimentos de barragens e falta de saneamento) sobre populações negras, indígenas e empobrecidas.",
            "b": "À preferência de animais silvestres por construir ninhos em florestas de áreas preservadas.",
            "c": "Ao plantio de espécies arbóreas exóticas em jardins botânicos mantidos por universidades privadas.",
            "d": "À construção de usinas eólicas em regiões desabitadas do semiárido sertanejo.",
            "e": "À proibição da navegação de embarcações cargueiras em rios durante a época de desova de peixes."
        },
        "gabarito": "a",
        "resolucao": "O racismo ambiental desvela que a distribuição de riscos ecológicos não é neutra: rejeitos tóxicos, desastres e falta de água potável recaem deliberadamente sobre territórios periféricos e quilombolas."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "titulacao-quilombola-decreto-4887",
        "enunciado": "O Decreto Federal nº 4.887, de 20 de novembro de 2003, regulamentou o processo administrativo de identificação, delimitação e titulação das terras quilombolas no Brasil, consagrando o critério da:",
        "opts": {
            "a": "Apresentação compulsória de certidões de compra e venda registradas em cartórios provinciais no século XVIII.",
            "b": "Autoatribuição e autoidentificação da própria comunidade quilombola, aliada ao laudo antropológico histórico que atesta a ancestralidade e a relação comunitária com o território tradicional.",
            "c": "Submissão prévia da ata de reunião comunitária ao comando militar do Exército no estado.",
            "d": "Exigência de teste genético laboratorial de DNA para todos os moradores da localidade.",
            "e": "Comprovação de rendimento bancário mensal mínimo por parte das famílias agricultoras."
        },
        "gabarito": "b",
        "resolucao": "Em sintonia com a Convenção 169 da OIT, o Decreto 4.887/2003 estabeleceu que o critério legítimo de definição do grupo quilombola é a sua autoatribuição (como se reconhecem), validada por perícia antropológica."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "comissao-da-verdade-e-reconciliacao-africa-sul",
        "enunciado": "Após a vitória de Nelson Mandela e do CNA nas eleições democráticas de 1994, a África do Sul pós-Apartheid instituiu a Comissão da Verdade e Reconciliação (CVR), presidida pelo arcebispo Desmond Tutu. O modelo de justiça adotado pela CVR caracterizou-se pela:",
        "opts": {
            "a": "Execução sumária de todos os ex-ministros de segurança do Partido Nacional em estádios públicos.",
            "b": "Proibição definitiva do uso de dialetos zulu e xhosa em cerimônias de transmissão de posse presidencial.",
            "c": "Justiça restaurativa, na qual agentes de segurança e perpetradores de crimes do Estado podiam obter anistia individual desde que confessassem publicamente e integralmente suas atrocidades perante as vítimas e suas famílias.",
            "d": "Exigência de indenizações pecuniárias bilionárias pagas pelo Fundo Monetário Internacional.",
            "e": "Transferência de todos os arquivos judiciais da África do Sul para tribunais militares de Haia."
        },
        "gabarito": "c",
        "resolucao": "A CVR sul-africana apostou na verdade como via de cura nacional (Ubuntu): a revelação pública dos crimes cometidos pelo Estado racista permitiu dignificar o luto das famílias sem mergulhar o país em uma guerra civil."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "marcha-salma-montgomery-bloody-sunday",
        "enunciado": "Em março de 1965, a marcha pacífica pelo direito de voto que partiu de Selma em direção a Montgomery (Alabama) foi brutalmente reprimida por policiais a cavalo que espancaram os manifestantes com cassetetes e gás lacrimogêneo na ponte Edmund Pettus. O episódio, que comoveu a nação, ficou mundialmente conhecido como:",
        "opts": {
            "a": "O Cerco de Yorktown.",
            "b": "A Noite dos Cristais de Praga.",
            "c": "O Motim do Chá de Boston.",
            "d": "O Domingo Sangrento (Bloody Sunday).",
            "e": "A Queda da Bastilha do Sul."
        },
        "gabarito": "d",
        "resolucao": "As imagens estarrecedoras da repressão policial no 'Domingo Sangrento' transmitidas pela televisão geraram indignação nacional, forçando o presidente Lyndon B. Johnson a promulgar a Lei do Direito ao Voto de 1965."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS605",
        "dificuldade": "intermediario",
        "objeto": "genocidio-da-juventude-negra-dados-atuais",
        "enunciado": "Dados consolidados pelo Atlas da Violência (IPEA/FBSP) nas últimas duas décadas revelam que no Brasil contemporâneo:",
        "opts": {
            "a": "Os jovens de famílias abastadas concentram mais de noventa por cento dos homicídios dolosos por armas de fogo.",
            "b": "A letalidade violenta atinge de modo rigorosamente equitativo indivíduos de todas as etnias e faixas de renda.",
            "c": "A mortalidade violenta de pessoas brancas aumentou enquanto a de pessoas negras despencou continuamente.",
            "d": "As ocorrências policiais fatais ocorrem com maior frequência em bairros residenciais nobres com portarias fechadas.",
            "e": "Mais de setenta e cinco por cento das vítimas de homicídio no país são pessoas negras, evidenciando que a violência letal seletiva atinge de forma desproporcional a juventude negra e periférica."
        },
        "gabarito": "e",
        "resolucao": "As estatísticas oficiais comprovam o racismo estrutural da segurança pública: um jovem negro tem chance quase três vezes maior de ser assassinado no Brasil do que um jovem branco, base da denúncia do 'genocídio da juventude negra'."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "ten-e-teatro-municipal-sao-paulo-ponte",
        "enunciado": "Historicamente, o Teatro Experimental do Negro (criado em 1944 por Abdias do Nascimento) e o Movimento Negro Unificado (fundado em 1978) conectam-se por uma linha de continuidade na luta antirracista ao:",
        "opts": {
            "a": "Unir a afirmação da identidade e da estética afro-brasileira à ação política direta contra o racismo de Estado e pela emancipação cidadã da população negra em conjunturas autoritárias.",
            "b": "Exigir a proibição definitiva da exibição de telenovelas comerciais em emissoras abertas.",
            "c": "Propor o fechamento de cursos universitários de história moderna e contemporânea.",
            "d": "Defender a concessão de títulos nobiliárquicos a diplomatas de carreira do Ministério das Relações Exteriores.",
            "e": "Restringir suas atividades à arrecadação de fundos bancários privados para obras de caridade na Europa."
        },
        "gabarito": "a",
        "resolucao": "Tanto o TEN quanto o MNU compreenderam a cultura como trincheira de resistência política: o TEN abriu espaço para o protagonismo nos palcos e o MNU tomou as escadarias públicas para desafiar a ditadura."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "bantustoes-desnacionalizacao-apartheid",
        "enunciado": "A política de criação dos chamados 'bantustões' (homelands) pelo governo do Apartheid na África do Sul tinha como finalidade geopolítica perversa:",
        "opts": {
            "a": "Conceder terras férteis e minas de ouro para que os negros sul-africanos construíssem um Estado industrial moderno.",
            "b": "Desnacionalizar a população negra, transformando os trabalhadores africanos em 'estrangeiros' em seu próprio país para justificar a negação de seus direitos políticos e trabalhistas nas cidades brancas.",
            "c": "Facilitar a imigração voluntária de técnicos de petróleo vindos de países do norte da África.",
            "d": "Instituir uma aliança militar defensiva contra a invasão de esquadras navais britânicas.",
            "e": "Proteger os recifes de coral da baía de Algoa contra vazamentos de óleo combustível."
        },
        "gabarito": "b",
        "resolucao": "Ao confinar a cidadania dos negros a 'pátrias independentes' fictícias (bantustões), o governo branco sul-africano tratava os operários que construíam Joanesburgo como migrantes temporários sem direito a voto ou salário justo."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS501",
        "dificuldade": "intermediario",
        "objeto": "panteras-negras-10-pontos-programa",
        "enunciado": "O Programa de 10 Pontos elaborado pelos Panteras Negras em 1966 sintetizava as reivindicações do movimento. Entre os pontos centrais do documento constavam:",
        "opts": {
            "a": "A exigência da redução das verbas de saúde pública em benefício de quartéis de infantaria do Exército.",
            "b": "O apoio à intervenção militar dos Estados Unidos na Ásia e no Oriente Médio.",
            "c": "A demanda por emprego pleno, moradia digna, educação que ensinasse a verdadeira história dos povos negros, isenção de serviço militar para negros e o fim imediato da brutalidade policial e dos assassinatos de pessoas negras.",
            "d": "A proibição de manifestações sindicais em fábricas automobilísticas da cidade de Detroit.",
            "e": "A entrega gratuita de terras agricultáveis para corporações ferroviárias da Costa Oeste."
        },
        "gabarito": "c",
        "resolucao": "O Programa dos 10 Pontos ('O que queremos e em que acreditamos') articulava direitos econômicos, sociais e civis básicos: terra, pão, habitação, educação libertadora, justiça nos tribunais e o fim da violência policial."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "cotas-concursos-publicos-lei-12990",
        "enunciado": "Em continuidade às políticas de ação afirmativa iniciadas no ensino superior, foi sancionada no Brasil a Lei nº 12.990/2014, que determinou:",
        "opts": {
            "a": "A supressão de provas escritas em processos seletivos do Poder Judiciário da União.",
            "b": "O confisco de bens de cidadãos que não comparecessem às urnas eleitorais.",
            "c": "A concessão de aposentadorias precoces a funcionários públicos do setor de fiscalização fazendária.",
            "d": "A reserva de vinte por cento das vagas oferecidas nos concursos públicos para provimento de cargos efetivos e empregos públicos no âmbito da administração pública federal para candidatos negros.",
            "e": "A isenção do pagamento de água encanada em prédios que abrigassem consulados estrangeiros."
        },
        "gabarito": "d",
        "resolucao": "A Lei 12.990/2014 buscou enfrentar a sub-representação de negros na burocracia pública federal e nas carreiras de Estado (como magistratura e diplomacia), estabelecendo a cota de 20% nos concursos federais."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS605",
        "dificuldade": "intermediario",
        "objeto": "cultura-hip-hop-resistencia-urbana",
        "enunciado": "A emergência do movimento cultural hip-hop no Brasil a partir dos anos 1980 (com os quatro elementos: rap, break, grafite e DJ), personificado em grupos como os Racionais MC's, atuou como:",
        "opts": {
            "a": "Uma campanha de propaganda patrocinada por corporações bancárias para estimular o crédito ao consumo.",
            "b": "Uma escola de formação circense destinada a turistas estrangeiros em capitais litorâneas.",
            "c": "Um departamento de recreação esportiva vinculado diretamente a ministérios de estado.",
            "d": "Um esforço de silenciamento dos confrontos sociais das periferias em prol da harmonia comercial.",
            "e": "Uma poderosa ferramenta de denúncia da violência policial, do genocídio da juventude negra e da exclusão social, funcionando como cronista da vida na periferia e catalisador de autoestima e consciência política."
        },
        "gabarito": "e",
        "resolucao": "Com letras densas e poética contundente (como no clássico álbum 'Sobrevivendo no Inferno'), o rap brasileiro deu voz às periferias, educou politicamente milhões de jovens e desnudou o racismo da sociedade brasileira."
    })

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Ciclo: A, B, C, D, E
    # Com 3 Etapas (- **Etapa 1:**, - **Etapa 2:**, - **Etapa 3:**)
    # ==========================================

    # Q41 -> A
    questions.append({
        "num": 41,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "comparacao-estrategica-king-malcolm-panteras",
        "enunciado": "Considere o texto a seguir sobre o Movimento pelos Direitos Civis nos Estados Unidos:\\n\\n'A década de 1960 nos EUA não presenciou um movimento unificado, mas uma intensa disputa pedagógica e estratégica sobre como combater a supremacia branca: de um lado, a aposta na desobediência civil e na integração cívico-constitucional via cortes de justiça; de outro, a afirmação do nacionalismo negro, da autodefesa armada e da ruptura revolucionária com a ordem capitalista.'\\n\\nA partir do excerto e do contexto das décadas de 1950 e 1960, a correlação entre as estratégias de Martin Luther King Jr., Malcolm X e os Panteras Negras revela que:",
        "opts": {
            "a": "Essas vertentes, longe de serem puramente excludentes, funcionaram em uma dialética complexa: a pressão contundente e a ameaça de insurreição radical armada encabeçadas por Malcolm X e pelos Panteras forçaram as elites e o governo norte-americano a negociar concessões e aprovar as reformas civis defendidas por King.",
            "b": "A recusa de Martin Luther King Jr. em dialogar com lideranças religiosas inviabilizou a aprovação da Lei dos Direitos Civis de 1964.",
            "c": "Os Panteras Negras recusavam qualquer atuação de apoio comunitário nas periferias, restringindo suas atividades à redação de teses acadêmicas de economia.",
            "d": "Malcolm X defendeu a unificação partidária imediata de afro-americanos sob a legenda dos supremacistas do Partido Democrata sulista.",
            "e": "O governo federal dos EUA permaneceu totalmente neutro diante do movimento, concedendo o direito de voto aos negros sem qualquer protesto de rua."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar as propostas de cada vertente: Martin Luther King Jr. liderava a linha integracionista e da desobediência civil desarmada; Malcolm X e os Panteras Negras encarnavam o nacionalismo negro revolucionário, a autodefesa armada e a desconfiança em relação às reformas mornas do Estado.",
            "Compreender a dinâmica dialética entre reforma e revolução: para o governo norte-americano e as elites brancas, a alternativa a dialogar com King e ceder direitos civis constitucionais era enfrentar a radicalização armada e a convulsão social nas grandes cidades industriais.",
            "Concluir que as vitórias institucionais dos anos 1960 resultaram da articulação tensa entre a força moral de King e a contundência ameaçadora do Black Power, validando com exatidão a alternativa A."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "transicao-democratica-africa-do-sul-concessoes",
        "enunciado": "A transição do regime do Apartheid para a democracia multirracial na África do Sul em 1994, com a eleição de Nelson Mandela à presidência, foi aclamada como um 'milagre pacífico'. No entanto, a análise sociopolítica crítica contemporânea destaca que o acordo de transição negociado com as elites africâneres gerou como contradição histórica:",
        "opts": {
            "a": "A expulsão imediata de todos os cidadãos de origem europeia do território sul-africano.",
            "b": "A conquista plena dos direitos políticos e civis pela maioria negra sem que houvesse uma redistribuição estrutural da terra, da riqueza mineral e do poder econômico, mantendo intactas as brutais desigualdades socioeconômicas herdadas do regime segregacionista.",
            "c": "O fechamento compulsório de todas as ferrovias e portos de carga do litoral do Oceano Índico.",
            "d": "A perda da autonomia jurídica de tribunais civis em favor de tribunais navais britânicos.",
            "e": "A proibição do funcionamento de sindicatos operários de mineradores nas jazidas de carvão."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Examinar a natureza do pacto negociado entre Nelson Mandela (CNA) e Frederik de Klerk (Partido Nacional): o regime branco concordou com eleições livres com sufrágio universal ('um homem, um voto') para evitar uma guerra civil catastrófica.",
            "Identificar as concessões feitas pelo CNA no campo econômico: para evitar a fuga em massa de capitais e represálias das potências ocidentais, não se procedeu à nacionalização de minas ou à expropriação em larga escala de latifúndios rurais da minoria branca.",
            "Concluir que a África do Sul pós-Apartheid conquistou a igualdade jurídica formal, mas permaneceu um dos países mais desiguais do planeta no plano da distribuição da renda e da terra, confirmando a alternativa B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "mnu-ruptura-conceitual-mito-democracia-racial",
        "enunciado": "Ao lançar sua Carta de Princípios em 1978, o Movimento Negro Unificado (MNU) operou uma guinada radical na interpretação sociológica da sociedade brasileira ao romper com a tradição conciliatória anterior. Essa ruptura teórica e política traduziu-se em:",
        "opts": {
            "a": "Defender que a pobreza no Brasil derivava exclusivamente de flutuações nas taxas de câmbio de moedas internacionais.",
            "b": "Propor o abandono das reivindicações antirracistas para apoiar exclusivamente greves de operários fabris imigrantes.",
            "c": "Desmascarar frontalmente o mito da democracia racial como uma cortina ideológica de dominação da classe dominante branca, assumindo publicamente o conceito de 'raça' e a identidade negra como motores centrais de mobilização política e luta de classes.",
            "d": "Exigir a submissão de todas as entidades negras aos conselhos tutelares da Igreja Católica romana.",
            "e": "Rejeitar a realização de eleições sindicais livres em fábricas metalúrgicas da região metropolitana."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar o contexto ideológico de 1978: a ditadura militar e a sociedade civil conservadora sustentavam que o Brasil vivia uma harmonia racial sem precedentes e que falar de racismo era um crime de 'subversão' importado dos EUA.",
            "Compreender a postura corajosa do MNU: os fundadores romperam com a cordialidade defensiva da geração anterior; eles afirmaram com altivez 'nós somos negros', denunciaram a farsa da harmonia racial e colocaram o racismo no centro da luta contra a ditadura e a opressão de classes.",
            "Deduzir que o ato do Teatro Municipal representou o nascimento da consciência negra militante moderna no Brasil, atestando a alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "acao-afirmativa-meritocracia-critica-sociologica",
        "enunciado": "Considere o debate teórico sobre as políticas de cotas étnico-raciais:\\n\\n'Os opositores das ações afirmativas sustentam que o mérito individual abstrato deve ser o critério exclusivo de ingresso no ensino superior e nos cargos públicos, alegando que as cotas ferem a isonomia constitucional.'\\n\\nA sociologia contemporânea desconstrói esse argumento meritocrático demonstrando que:",
        "opts": {
            "a": "O desempenho acadêmico independe integralmente das condições materiais de moradia e transporte dos alunos.",
            "b": "As escolas públicas estaduais e os colégios particulares de elite oferecem idêntico nível de preparo pedagógico aos jovens.",
            "c": "O mercado de trabalho brasileiro nunca exerceu qualquer preferência por critérios estéticos ou fenotípicos em contratações.",
            "d": "A noção de meritocracia é ilusória em sociedades marcadas por profundas desigualdades estruturais, pois tratar indivíduos desiguais sob uma régua puramente formal de igualdade apenas reproduz e consagra os privilégios históricos das classes dominantes.",
            "e": "O diploma universitário deixou de ter relevância para a obtenção de renda e mobilidade socioeconômica no século XXI."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Desconstruir o conceito abstrato de meritocracia: em uma sociedade que não garante condições iguais de partida (alimentação, saneamento, instrução de qualidade, ausência de preconceito), comparar desempenhos em um teste padronizado não mede mérito, mas privilégio de berço.",
            "Compreender a função corretiva das ações afirmativas: as cotas não anulam o mérito, mas compensam a desvantagem histórica imposta pelo racismo e pela pobreza, democratizando o acesso a espaços de poder e produção de saber.",
            "Concluir que a igualdade material é requisito fundamental para que a justiça substantiva se concretize, validando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "necropolitica-e-seguranca-publica-periferias",
        "enunciado": "Ao aplicar o conceito de 'Necropolítica' (Achille Mbembe) às operações policiais rotineiras nas favelas e periferias urbanas brasileiras, cientistas sociais destacam que a produção seletiva da morte de jovens negros apoia-se em:",
        "opts": {
            "a": "Uma política de distribuição de livros didáticos em formato digital para alunos do ensino médio.",
            "b": "Determinações judiciais que proíbem o uso de armamento letal por patrulhas de policiamento comunitário.",
            "c": "Tratados internacionais de desarmamento naval celebrados na sede da Organização das Nações Unidas.",
            "d": "Investimentos prioritários do poder público em hospitais universitários de alta complexidade médica.",
            "e": "Uma narrativa estatal e midiática que desumaniza os territórios periféricos e criminaliza preventivamente o corpo negro, transformando bairros inteiros em zonas de exceção onde a suspensão de garantias constitucionais e o extermínio são naturalizados."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Articular o conceito de necropolítica com a segurança pública no Brasil: o Estado opera decidindo quem é descartável sob a justificativa bélica da 'guerra às drogas'.",
            "Analisar a construção social do 'inimigo interno': a imagem do jovem negro favelado é construída pelo racismo institucional como ameaça constante à ordem burguesa, legitimando incursões violentas com helicópteros atirando sobre escolas e residências.",
            "Deduzir que a necropolítica nas periferias converte direitos constitucionais invioláveis em ficção jurídica para os corpos racializados, confirmando a alternativa E."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "black-lives-matter-impacto-iconoclastia",
        "enunciado": "Durante as manifestações globais deflagradas pelo assassinato de George Floyd em 2020, ativistas nos Estados Unidos, no Reino Unido e em diversos países protagonizaram atos de 'iconoclastia política', derrubando, pichando ou jogando em rios estátuas de traficantes de escravizados e generais confederados (como Edward Colston em Bristol e monumentos da Guerra Civil norte-americana). Do ponto de vista da memória histórica, esses atos expressavam:",
        "opts": {
            "a": "A recusa das novas gerações em aceitar a glorificação pública no espaço urbano de figuras históricas que cometeram crimes contra a humanidade e enriqueceram com a desumanização e o tráfico de seres humanos.",
            "b": "Uma conspiração anarquista voltada para a substituição de monumentos históricos por antenas de telefonia celular.",
            "c": "A vontade de apagar todos os registros documentais arquivados em bibliotecas públicas municipais.",
            "d": "A exigência de reconstrução de castelos medievais com recursos subsidiados pelo setor financeiro.",
            "e": "Um protesto organizado exclusivamente por comerciantes contra a cobrança de impostos prediais urbanos."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a função dos monumentos públicos: praças e estátuas não são registros neutros do passado, mas instrumentos de consagração e legitimação da memória oficial de uma sociedade.",
            "Analisar o significado da derrubada de estátuas de escravagistas: longe de ser 'vandalismo cego', trata-se de um ato de desobediência memorialística que contesta a permanência simbólica do racismo e exige que o espaço público não homenageie criminosos do cativeiro.",
            "Concluir que a disputa pelos monumentos traduz a luta pela descolonização da memória e pelo direito a um espaço cívico democrático e antirracista, validando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "quilombos-contemporaneos-territorio-ancestralidade",
        "enunciado": "A antropologia contemporânea (especialmente a partir dos estudos de pesquisadores como Eliane O'Dwyer e Alfredo Wagner Berno de Almeida) transformou a compreensão jurídica e social das comunidades remanescentes de quilombos ao superar a visão arqueológica do século XIX. Hoje, os quilombos são compreendidos como:",
        "opts": {
            "a": "Pequenas fortificações militares abandonadas que devem ser exploradas unicamente como sítios turísticos.",
            "b": "Grupos dotados de identidade étnica própria e trajetória histórica específica, cuja territorialidade ancestral compartilhada é indispensável para sua reprodução física, cultural, social e econômica no presente.",
            "c": "Fazendas agrícolas comerciais obrigadas a fornecer grãos exclusivamente para armazéns estatais.",
            "d": "Acampamentos provisórios de migrantes que aguardam reassentamento em projetos habitacionais urbanos.",
            "e": "Reservas ambientais fechadas onde qualquer atividade de plantio ou extrativismo é proibida por lei."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Superar a visão arcaica: antes, o direito e o senso comum pensavam no quilombo apenas como esconderijo colonial de escravizados fugidos do tempo de Palmares, exigindo documentos comprobatórios impossíveis.",
            "Compreender a nova conceituação antropológica: o quilombo é uma categoria contemporânea de autoatribuição; são grupos negros que resistiram secularmente na terra, com modos próprios de vida, cultivo comunitário e memória compartilhada.",
            "Deduzir que a titulação da terra é garantia de sobrevivência sociocultural de uma comunidade viva e não de preservação de ruínas mortas, confirmando a alternativa B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "consequencias-sociais-da-lei-de-cotas-10-anos",
        "enunciado": "Ao completar uma década de vigência em 2022, o balanço empírico da Lei de Cotas (Lei nº 12.711/2012) realizado por institutos de pesquisa universitária revelou que a política de ações afirmativas:",
        "opts": {
            "a": "Provocou a queda dos índices de aprovação de estudantes nos exames nacionais de avaliação do ensino superior.",
            "b": "Incentivou a evasão em massa de professores doutores das instituições federais de ensino.",
            "c": "Democratizou o perfil das universidades públicas (onde mais de 50% dos matriculados passaram a ser pretos, pardos e de baixa renda), sem qualquer prejuízo à excelência acadêmica, aumentando a diversidade social e cultural da produção científica.",
            "d": "Resultou na privatização de todos os laboratórios de pesquisa biotecnológica do país.",
            "e": "Limitou o acesso de estudantes cotistas aos cursos de ciências exatas e engenharias de ponta."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar as profecias apocalípticas dos críticos antes da lei: afirmava-se que as cotas iriam 'destruir a qualidade acadêmica' e provocar 'conflito racial violento nas salas de aula'.",
            "Examinar os dados estatísticos reais de dez anos de cotas: os estudantes cotistas apresentaram rendimento acadêmico rigorosamente igual ou superior aos não cotistas, com taxas de evasão semelhantes ou menores.",
            "Concluir que as cotas revolucionaram as universidades federais, pintando o ensino superior de povo e abrindo espaço para novas pesquisas sobre relações étnico-raciais e justiça social, validando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "movimento-direitos-civis-e-guerra-fria-geopolitica",
        "enunciado": "A historiografia geopolítica contemporânea analisa que o sucesso das reivindicações do Movimento pelos Direitos Civis nos Estados Unidos nas décadas de 1950 e 1960 foi facilitado pelo contexto da Guerra Fria porque:",
        "opts": {
            "a": "A União Soviética enviava armas leves diretamente para igrejas batistas em cidades do Alabama.",
            "b": "Os países europeus aliados exigiam a saída dos EUA da OTAN caso os ônibus não fossem dessegregados.",
            "c": "O governo chinês ameaçou invadir bases navais no Pacífico se o direito de voto não fosse aprovado.",
            "d": "A persistência da segregação Jim Crow e a violência policial brutal contra negros transmitidas pela imprensa mundial minavam a autoridade moral dos EUA na disputa ideológica global por influência sobre as nações recém-independentes da África e da Ásia.",
            "e": "Os presidentes norte-americanos pretendiam unificar as leis penais estaduais sob o comando do Conselho de Segurança da ONU."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender a batalha ideológica da Guerra Fria: os Estados Unidos apresentavam-se ao mundo como o farol da 'liberdade, democracia e direitos humanos' em contraposição ao totalitarismo soviético.",
            "Identificar a contradição exposta internacionalmente: a propaganda soviética explorava com enorme sucesso as fotos de policiais sulistas atacando crianças negras desarmadas com cães e jatos d'água, provando a hipocrisia norte-americana.",
            "Deduzir que presidentes como Kennedy e Johnson foram forçados a aprovar leis federais antidiscriminação para proteger a imagem e a hegemonia externa dos EUA no Terceiro Mundo em descolonização, confirmando a alternativa D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "bancadas-conservadoras-reacao-antirracista",
        "enunciado": "No início do século XXI, o avanço das políticas de ação afirmativa e do debate antirracista no Brasil gerou fortes reações conservadoras no campo legislativo e cultural, manifestadas em tentativas de:",
        "opts": {
            "a": "Aumentar os recursos orçamentários do Fundo Nacional de Desenvolvimento da Educação Básica.",
            "b": "Obrigar os canais de televisão aberta a transmitirem aulas diárias de idiomas africanos ancestrais.",
            "c": "Transformar todas as terras agrícolas do Sudeste em reservas de proteção integral da biosfera.",
            "d": "Instituir cotas de gênero para a ocupação de postos de generais no Ministério da Defesa.",
            "e": "Revogar a Lei de Cotas, restringir o ensino da história afro-brasileira nas escolas sob acusação de 'doutrinação ideológica' e impor marcos temporais restritivos para inviabilizar a demarcação de terras quilombolas e indígenas."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Analisar o movimento de reação conservadora (backlash): o avanço de conquistas históricas dos movimentos negros e indígenas colocou em xeque privilégios seculares da elite branca e latifundiária.",
            "Identificar as ofensivas no Congresso e nas redes sociais: projetos de lei para barrar cotas, discursos contrários à Lei 10.639 sob a pecha de 'ideologia' e pressões da bancada ruralista para dificultar a titulação de quilombos e aldeias.",
            "Concluir que a luta antirracista é contínua e dinâmica, exigindo constante vigilância cidadã para defender e expandir os direitos conquistados, atestando a alternativa E."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "comparacao-apartheid-e-jim-crow",
        "enunciado": "Ao comparar o regime do Apartheid na África do Sul (1948–1994) com o regime Jim Crow no sul dos Estados Unidos (1877–1965), o historiador George Fredrickson identifica semelhanças e diferenças essenciais:\\n\\nEntre as diferenças cruciais entre os dois sistemas segregacionistas, destaca-se o fato de que:",
        "opts": {
            "a": "No sul dos Estados Unidos, os afro-americanos eram minoria demográfica frente à maioria branca, enquanto na África do Sul a população negra constituía a esmagadora maioria numérica (mais de 75% da população), submetida ao domínio autoritário de uma minoria branca que representava menos de 15%.",
            "b": "O regime norte-americano baniu o uso de ferrovias e transportes automotores em todas as capitais sulistas.",
            "c": "O Apartheid permitia a participação irrestrita de cidadãos negros nos ministérios de finanças do governo de Pretória.",
            "d": "A legislação Jim Crow garantia o porte de armas de fogo e patrulhas policiais autônomas para comunidades negras.",
            "e": "A África do Sul concedeu a independência imediata a todas as reservas territoriais sem qualquer controle militar."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Comparar a demografia dos dois regimes: nos EUA do pós-Guerra Civil, os negros eram minoria populacional concentrada no Sul; na África do Sul, os povos originários africanos eram a esmagadora maioria demográfica.",
            "Compreender as implicações políticas da diferença: para a minoria branca sul-africana, conceder a democracia eleitoral significaria a perda imediata do poder; por isso, o Apartheid teve de ser um regime totalitário de segurança máxima, com bantustões e controle militar absoluto.",
            "Concluir que a correlação demográfica moldou as táticas de luta e a violência dos regimes segregacionistas, confirmando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "lideranca-feminina-negra-trajetoria-brasil",
        "enunciado": "A atuação de lideranças femininas negras como Lélia Gonzalez, Luiza Bairros, Beatriz Nascimento e Sueli Carneiro entre os anos 1970 e 2000 foi decisiva para a maturação do movimento negro contemporâneo no Brasil ao demonstrar que:",
        "opts": {
            "a": "As desigualdades salariais entre homens e mulheres resultam de escolhas voluntárias de carreira profissional.",
            "b": "A luta antirracista precisava incorporar indissociavelmente a perspectiva de gênero, denunciando o sexismo dentro do movimento negro e o racismo dentro do movimento feminista tradicional branco, consolidando a matriz teórica do feminismo negro brasileiro.",
            "c": "A literatura de cordel era a única forma de manifestação cultural aceitável em reuniões sindicais.",
            "d": "O conceito de classe social formulado no século XIX havia perdido qualquer utilidade para as ciências humanas.",
            "e": "A filiação compulsória a ordens religiosas monásticas constituía a única garantia de ascensão social para mulheres periféricas."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar o duplo desafio enfrentado pelas mulheres negras na redemocratização: de um lado, militavam em movimentos negros que muitas vezes reproduziam posturas machistas; de outro, participavam de movimentos feministas de classe média que ignoravam a opressão de raça.",
            "Compreender a formulação do feminismo negro autônomo: pioneiras como Lélia Gonzalez e Sueli Carneiro cunharam conceitos como a Améfrica Ladina e o 'enegrecer o feminismo', mostrando que mulher negra acumula o impacto simultâneo de raça, gênero e classe.",
            "Concluir que essas pensadoras revolucionaram as ciências sociais e as políticas públicas brasileiras, confirmando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "lei-10639-desafios-aplicacao-pratica",
        "enunciado": "Vinte anos após a promulgação da Lei nº 10.639/2003, diagnósticos elaborados por entidades educacionais revelam que a efetivação do ensino de história e cultura afro-brasileira nas redes escolares ainda enfrenta barreiras estruturais significativas, tais como:",
        "opts": {
            "a": "A ausência absoluta de livros didáticos e materiais pedagógicos disponíveis no mercado editorial nacional.",
            "b": "A proibição do tema por decretos presidenciais de emergência sanitária nas capitais do Nordeste.",
            "c": "A resistência de setores conservadores e fundamentalistas religiosos que associam o estudo das matrizes africanas ao 'demônio', a carência de formação continuada para os professores e a permanência do eurocentrismo curricular.",
            "d": "A falta de interesse dos estudantes secundaristas em conhecer as manifestações culturais de seu país.",
            "e": "O cancelamento de todas as aulas de ciências humanas nas redes estaduais de educação integral."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Avaliar o impacto e os limites da aplicação da Lei 10.639/2003: embora tenha provocado avanços editoriais extraordinários e aberto espaço para autores negros, sua implementação ainda depende da boa vontade de professores isolados.",
            "Identificar os entraves objetivos: a intolerância religiosa contra tradições de matriz africana (candomblé e umbanda), a falta de disciplinas obrigatórias de história da África nos cursos de licenciatura e a herança curricular colonialista.",
            "Concluir que a descolonização do currículo exige políticas contínuas de formação docente e combate ao fundamentalismo religioso nas escolas, atestando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "black-lives-matter-desfinanciamento-policia-debate",
        "enunciado": "Durante os protestos do movimento Black Lives Matter em 2020, o lema 'Defund the Police' (Desfinanciar a Polícia) gerou intensos debates na sociedade norte-americana e internacional. Essa proposta consistia em:",
        "opts": {
            "a": "Armar milícias particulares pagas por associações comerciais para policiar bairros centrais.",
            "b": "Extinguir imediatamente todos os tribunais de júri e promotorias de justiça estaduais.",
            "c": "Transferir os arsenais militares da guarda nacional para forças de segurança de países vizinhos.",
            "d": "Redirecionar orçamentos bilionários historicamente concentrados na militarização e no encarceramento policial em favor de investimentos sociais prioritários em saúde mental, moradia digna, escolas públicas e mediação comunitária de conflitos.",
            "e": "Privatizar as rodovias interestaduais para financiar viaturas policiais blindadas de combate."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Esclarecer o significado de 'Defund the Police': o slogan não propunha o caos desarmado, mas questionava por que cidades norte-americanas gastavam até 40% de seus orçamentos em tanques, armas de guerra e polícia militarizada enquanto cortavam verbas de escolas e saúde mental.",
            "Compreender a alternativa preventiva: o movimento argumentava que investir em assistência social, empregos juvenis e tratamento de dependência química reduz a criminalidade de modo muito mais eficaz do que a violência repressiva armada.",
            "Deduzir que a proposta pautou uma mudança de paradigma na segurança pública cidadã, confirmando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "ancestralidade-e-quilombismo-reconstrucao",
        "enunciado": "No campo do pensamento político afro-brasileiro, a conexão entre o quilombismo histórico, a fundação do MNU em 1978 e as lutas contemporâneas por ações afirmativas expressa:",
        "opts": {
            "a": "A adesão ingênua ao projeto de industrialização de capitais multinacionais de exploração de minérios.",
            "b": "O desinteresse das populações negras por disputas relativas ao orçamento público e a direitos trabalhistas.",
            "c": "A defesa intransigente da restauração de títulos de sesmarias coloniais para a nobreza agrária.",
            "d": "A renúncia à participação no sistema eleitoral representativo em prol de comunidades eremitas fechadas.",
            "e": "A permanência de uma matriz civilizatória de resistência ancestral, na qual a conquista da liberdade não é entendida como favor concedido pelo Estado, mas como fruto da luta coletiva contínua pela dignidade humana e pela emancipação do povo negro."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Traçar a linha de continuidade histórica: de Palmares à Revolta dos Malês, da Frente Negra ao TEN de Abdias, do MNU de 1978 à conquista das cotas e do 20 de Novembro feriado nacional.",
            "Compreender a filosofia do Quilombismo: o quilombo não foi apenas um refúgio do passado, mas é um projeto vivo e permanente de solidariedade comunitária, liberdade irrestrita e descolonização da vida política.",
            "Concluir que as vitórias contemporâneas são a colheita de séculos de semeadura heroica de ancestrais que nunca se curvaram ao cativeiro ou à farsa da cordialidade racial, confirmando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "conselho-seguranca-onu-sancoes-apartheid",
        "enunciado": "A Resolução 418 do Conselho de Segurança da ONU, adotada por unanimidade em 1977, constituiu um ponto de inflexão na diplomacia internacional contra o Apartheid sul-africano ao determinar:",
        "opts": {
            "a": "Um embargo obrigatório e vinculante sobre a venda de armas e materiais bélicos ao governo da África do Sul, marcando a primeira vez em que sanções mandatórias foram impostas pelo órgão sob o Capítulo VII da Carta da ONU.",
            "b": "A transferência de diplomatas sul-africanos para bases navais permanentes na Antártida.",
            "c": "A proibição de importação de vinhos e maçãs por companhias aéreas comerciais europeias.",
            "d": "O fechamento compulsório de consulados norte-americanos na costa oeste do continente africano.",
            "e": "A concessão de armamentos atômicos a países vizinhos pertencentes à Comunidade Britânica."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar o impacto do massacre do Levante de Soweto (1976) e do assassinato de Steve Biko (1977): a brutalidade do regime racista chocou a comunidade internacional a ponto de vencer o veto habitual de potências ocidentais.",
            "Examinar a Resolução 418: declarou que o regime racista sul-africano constituía grave ameaça à paz mundial, impondo embargo militar compulsório sob o Capítulo VII da Carta da ONU.",
            "Concluir que essa decisão isolou militarmente o regime de Pretória e fortaleceu a pressão pela dessegregação, validando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "quilombos-titulacao-conflito-fundiario-stf",
        "enunciado": "Em 2018, no julgamento da Ação Direta de Inconstitucionalidade (ADI) 3.239 ajuizada pelo Partido Democratas (DEM), o Supremo Tribunal Federal declarou, por maioria esmagadora de votos, a plena constitucionalidade do Decreto nº 4.887/2003. A decisão do tribunal foi fundamental porque:",
        "opts": {
            "a": "Determinou que as terras quilombolas deveriam ser privatizadas e leiloadas na bolsa de valores.",
            "b": "Blindou o direito constitucional de titulação das comunidades remanescentes de quilombos e validou a legitimidade do critério antropológico de autoatribuição, derrotando a tentativa de anular a reforma agrária quilombola no país.",
            "c": "Proibiu que pesquisadores universitários realizassem laudos antropológicos em comunidades rurais.",
            "d": "Exigiu a demolição de residências históricas em comunidades tradicionais do Recôncavo Baiano.",
            "e": "Autorizou a cobrança de aluguéis retroativos por fazendeiros que ocupavam terras públicas da União."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar o objetivo da ADI 3.239: partidos conservadores e entidades ruralistas pretendiam anular o decreto de 2003, alegando que o Poder Executivo não podia regulamentar a titulação quilombola nem adotar a autoidentificação comunitária.",
            "Compreender a decisão do plenário do STF: os ministros reconheceram que a titulação é uma determinação constitucional de justiça reparatória que não pode ser paralisada por tecnicismos, legitimando o trabalho do Incra e da Fundação Cultural Palmares.",
            "Concluir que o STF assegurou a sobrevivência jurídica das terras quilombolas contra a ofensiva do agronegócio predatório, confirmando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "comissao-de-heteroidentificacao-fraudes-cotas",
        "enunciado": "Para assegurar a eficácia das cotas étnico-raciais e combater fraudes de candidatos brancos que se autodeclaravam pardos ou pretos para obter vagas reservadas, as universidades e concursos públicos brasileiros instituíram a partir de 2016 as 'comissões de heteroidentificação'. Do ponto de vista jurídico e sociológico, a atuação dessas comissões orienta-se:",
        "opts": {
            "a": "Pela realização obrigatória de testes laboratoriais de mapeamento genético de ancestralidade biológica.",
            "b": "Pela exigência de apresentação de certidões de batismo emitidas por igrejas coloniais do século XIX.",
            "c": "Pelo critério estritamente fenotípico (a aparência física, cor da pele, traços labiais e capilares visíveis do candidato no presente), em consonância com o fato de que no Brasil o racismo opera pela marca física exterior e não pela árvore genealógica.",
            "d": "Pela entrevista sigilosa com parentes de terceiro grau em repartições cartorárias municipais.",
            "e": "Pela medição antropométrica de diâmetros cranianos utilizando compassos metálicos de precisão."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender a origem das fraudes nas cotas: candidatos brancos com algum tataravô negro utilizavam a autodeclaração para ocupar vagas que visavam reparar quem realmente sofre a discriminação nas ruas.",
            "Fundamentar a heteroidentificação na teoria de Oracy Nogueira: no Brasil vigora o 'preconceito de marca' (baseado no fenótipo); a polícia ou o mercado de trabalho não discriminam pelo DNA invisível, mas pela cor da pele e traços negros exteriores.",
            "Concluir que as bancas avaliam o fenótipo visível do candidato (e não a genética), garantindo que as cotas beneficiem os reais alvos do racismo estrutural, validando a alternativa C."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS501",
        "dificuldade": "dificil",
        "objeto": "interseccionalidade-blm-mnu-mulheres-negras",
        "enunciado": "Ao comparar a dinâmica contemporânea do Black Lives Matter nos Estados Unidos com o Movimento Negro Unificado no Brasil do século XXI, a ciência política destaca que ambos os movimentos compartilham como eixo estruturante:",
        "opts": {
            "a": "A recusa em dialogar com entidades sindicais e com associações de moradores de periferias urbanas.",
            "b": "A dependência exclusiva de subsídios financeiros concedidos por corporações multinacionais de tecnologia.",
            "c": "A exigência de que todas as lideranças partidárias sejam compostas unicamente por homens de meia-idade.",
            "d": "A centralidade da perspectiva interseccional, que articula indissociavelmente o combate ao racismo estrutural às lutas contra o machismo, a LGBTfobia, a precarização do trabalho e o desmonte dos serviços públicos essenciais de saúde e educação.",
            "e": "A defesa da privatização de hospitais públicos metropolitanos para custear armamento policial."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender o conceito de interseccionalidade formulado por Kimberlé Crenshaw e Lélia Gonzalez: as formas de subordinação (raça, gênero, classe, sexualidade) não agem isoladas, mas sobrepostas e potencializadas.",
            "Examinar a atuação prática do BLM e do MNU atual: mulheres negras, ativistas trans e periféricos lideram as marchas, demonstrando que a libertação negra exige derrotar a violência de gênero, a exploração capitalista e o racismo de Estado simultaneamente.",
            "Deduzir que a radicalidade emancipatória contemporânea advém da síntese interseccional dessas lutas universais de libertação humana, atestando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS605",
        "dificuldade": "dificil",
        "objeto": "sintese-analitica-lutas-antirracistas-globais",
        "enunciado": "Considere o conjunto histórico das lutas antirracistas no Brasil e no mundo ao longo dos séculos XX e XXI:\\n\\nI. Nos Estados Unidos, o Movimento pelos Direitos Civis dos anos 1950 e 1960 desmantelou o regime segregacionista Jim Crow através da combinação dialética entre a desobediência civil não violenta de King e a radicalidade combativa de Malcolm X e dos Panteras Negras.\\nII. Na África do Sul, a resistência heroica do CNA de Nelson Mandela e do Movimento de Consciência Negra de Steve Biko, somada às sanções globais da ONU, derrotou o Apartheid em 1994, embora as disparidades econômicas herdadas continuem a desafiar o país.\\nIII. No Brasil, do ativismo pioneiro da Frente Negra nos anos 1930 e do TEN de Abdias do Nascimento à fundação combativa do MNU em 1978, a população negra desmascarou o mito da democracia racial e conquistou na Constituição de 1988 o direito às terras quilombolas e a criminalização inafiançável do racismo.\\nIV. No século XXI, as políticas de cotas universitárias, a Marcha das Mulheres Negras e o movimento global Vidas Negras Importam consolidaram as ações afirmativas como ferramentas legítimas de reparação histórica e justiça distributiva em direção a uma sociedade efetivamente equitativa.\\n\\nEstão corretas as afirmativas:",
        "opts": {
            "a": "I e II, apenas.",
            "b": "II e IV, apenas.",
            "c": "I, II e III, apenas.",
            "d": "II, III e IV, apenas.",
            "e": "I, II, III e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar os itens I e II: o item I resume com perfeição as duas correntes dialéticas do movimento civil norte-americano; o item II sintetiza fielmente a queda histórica do Apartheid e os limites socioeconômicos da África do Sul contemporânea.",
            "Avaliar os itens III e IV: o item III consolida a trajetória de lutas da FNB, do TEN e do MNU até a Carta Cidadã de 1988; o item IV traduz com rigor as conquistas afirmativas e a expansão global dos movimentos contemporâneos pelo Bem Viver e pelo fim da violência policial seletiva.",
            "Constatar que todas as afirmativas são historicamente precisas, conceitualmente alinhadas à BNCC e fundamentais para a formação cidadã no Ensino Médio, confirmando a alternativa E como gabarito exato."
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
objeto_de_conhecimento: "A Luta Antirracista Global no Século XX e XXI: O Movimento pelos Direitos Civis nos Estados Unidos (Martin Luther King Jr. e a Desobediência Civil vs. Malcolm X e os Panteras Negras); A Luta contra o Regime de Segregação do Apartheid na África do Sul (Nelson Mandela e o CNA); O Movimento Negro no Brasil: A Frente Negra Brasileira (FNB) nos Anos 1930, O Teatro Experimental do Negro (TEN) de Abdias do Nascimento; A Fundação do Movimento Negro Unificado (MNU) em 1978 nas Escadarias do Teatro Municipal de SP; As Políticas de Ações Afirmativas: Cotas Raciais nas Universidades Públicas, Titulação de Terras Quilombolas e o Movimento Black Lives Matter."
ebook_fonte: "em-his-c43-movimento-negro-contemporaneo-direitos-civis-mnu-vidas-negras.md"
habilidades: "EM13CHS102, EM13CHS501, EM13CHS502, EM13CHS601, EM13CHS605"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Lista de Exercícios: O Movimento Negro Contemporâneo: Direitos Civis, MNU e Vidas Negras Importam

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

- ALMEIDA, Silvio. *Racismo Estrutural*. São Paulo: Pólen Livros, 2019.
- CARNEIRO, Sueli. *Escritos de uma Vida*. São Paulo: Pólen Livros, 2018.
- FREDRICKSON, George M. *White Supremacy: A Comparative Study in American and South African History*. Oxford: Oxford University Press, 1981.
- GONZALEZ, Lélia. *Por um Feminismo afro-latino-americano*. Rio de Janeiro: Zahar, 2020.
- KING JR., Martin Luther. *A Autobiografia de Martin Luther King*. Organizada por Clayborne Carson. Rio de Janeiro: Zahar, 2014.
- MALCOLM X; HALEY, Alex. *A Autobiografia de Malcolm X*. São Paulo: Record, 2001.
- MANDELA, Nelson. *Longa Caminhada até a Liberdade: A autobiografia de Nelson Mandela*. Rio de Janeiro: Record, 1995.
- MBEMBE, Achille. *Necropolítica*. São Paulo: n-1 edições, 2018.
- NASCIMENTO, Abdias do. *O Quilombismo: Documentos de uma militância pan-africanista*. Petrópolis: Vozes, 1980.
- PEREIRA, Amauri Mendes; ALBERTI, Verena (Orgs.). *Histórias do Movimento Negro no Brasil*. Rio de Janeiro: Pallas / CPDOC-FGV, 2007.
"""
    md_lines.append(references)

    content = "\\n".join(md_lines)

    draft_path = "temp_draft_c43.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Rascunho {draft_path} gerado com sucesso!")

if __name__ == "__main__":
    generate_exercises()
''')

if __name__ == "__main__":
    create_c43_script()
    print("Script build_his_em_c43.py criado com sucesso!")

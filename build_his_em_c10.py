# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 10
Objeto: Autoritarismo e Terror de Estado: As Ditaduras Civis-Militares no Brasil e no Cone Sul
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-10-autoritarismo-ditaduras-civis-militares-cone-sul/ebooks/em-his-c10-autoritarismo-ditaduras-civis-militares-cone-sul-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-10-autoritarismo-ditaduras-civis-militares-cone-sul\ebooks\em-his-c10-autoritarismo-ditaduras-civis-militares-cone-sul-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c10.md")

slug_objeto = "autoritarismo-e-terror-de-estado-ditaduras-civis-militares"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS603",
        "Qual formulação ideológica desenvolvida na Escola Superior de Guerra (ESG) orientou a ação das Forças Armadas a partir de 1964?",
        [
            "O Destino Manifesto, defendendo a anexação territorial de províncias situadas no norte da Argentina.",
            "O pacto aduaneiro multilateral, preconizando a união alfandegária pacífica de todos os países do continente sul-americano.",
            "A Teologia da Libertação, que propunha a revolução camponesa comunista apoiada por bispos católicos.",
            "O Positivismo Ortodoxo, proibindo terminantemente a participação de generais em qualquer cargo da administração.",
            "A Doutrina de Segurança Nacional, que redefiniu a missão militar focando no combate ao 'inimigo interno' comunista."
        ],
        "E",
        "A Doutrina de Segurança Nacional deslocou o foco militar da defesa de fronteiras para a vigilância e repressão a cidadãos dissidentes internos."
    ),
    # q02 - Gab A
    (
        "EM13CHS603",
        "O Ato Institucional nº 2 (AI-2), baixado pela ditadura militar brasileira em outubro de 1965, provocou no sistema partidário:",
        [
            "A extinção de todos os partidos políticos existentes e a imposição do bipartidarismo forçado entre ARENA e MDB.",
            "A legalização irrestrita do Partido Comunista do Brasil com direito a emissoras de rádio estatais próprias.",
            "A obrigatoriedade de que todos os deputados federais fossem filiados a agremiações de trabalhadores fabris.",
            "A proibição definitiva de que generais do Exército votassem nas eleições convocadas para o Senado da República.",
            "A entrega da apuração das cédulas eleitorais a comissões diplomáticas neutras enviadas pela Liga das Nações."
        ],
        "A",
        "O AI-2 baniu os partidos tradicionais e criou o bipartidarismo artificial entre a governista ARENA e o MDB de oposição consentida."
    ),
    # q03 - Gab B
    (
        "EM13CHS603",
        "Qual medida draconiana consagrou o Ato Institucional nº 5 (AI-5), promulgado pelo presidente Costa e Silva em dezembro de 1968?",
        [
            "A libertação imediata de todos os presos políticos detidos em quartéis e a realização de eleições diretas na capital.",
            "O fechamento do Congresso, a censura prévia universal e a suspensão do direito de habeas corpus para crimes políticos.",
            "A dissolução das Forças Armadas e a transferência da segurança nacional para brigadas de choque da polícia civil.",
            "A devolução das terras confiscadas a usineiros de cana-de-açúcar para cooperativas de ex-cativos nordestinos.",
            "A imposição do regime parlamentarista com a escolha de ministros civis votados em praça pública no Rio de Janeiro."
        ],
        "B",
        "O AI-5 inaugurou o período mais sombrio da ditadura, fechando o parlamento, censurando a imprensa e autorizando a tortura sem controle judicial."
    ),
    # q04 - Gab C
    (
        "EM13CHS501",
        "Qual órgão de segurança militarizado do Exército brasileiro tornou-se o principal centro clandestino de tortura e assassinatos políticos?",
        [
            "O Departamento Administrativo do Serviço Público (DASP), encarregado de realizar concursos para escriturários.",
            "A Superintendência do Desenvolvimento do Nordeste (SUDENE), responsável por perfurar poços artesianos no sertão.",
            "O Destacamento de Operações de Informações - Centro de Operações de Defesa Interna (DOI-CODI).",
            "A Companhia Siderúrgica Nacional (CSN), encarregada de fabricar trilhos de ferro para o transporte de cargas.",
            "A Comissão Nacional de Energia Nuclear (CNEN), voltada a fiscalizar usinas atômicas no litoral fluminense."
        ],
        "C",
        "O DOI-CODI funcionava como centro clandestino de sequestro, interrogatório sob torturas brutais e execução de militantes e opositores."
    ),
    # q05 - Gab D
    (
        "EM13CHS501",
        "O assassinato do jornalista Vladimir Herzog nas dependências do DOI-CODI de São Paulo em outubro de 1975 foi encoberto pela farsa de:",
        [
            "Uma fuga cinematográfica através dos túneis de esgoto que ligavam o quartel à margem do rio Tietê.",
            "Um ataque armado de guerrilheiros que teriam invadido as instalações policiais para matar o jornalista.",
            "Uma morte natural provocada por parada cardíaca repentina decorrente de excesso de trabalho burocrático.",
            "Um falso suicídio por enforcamento, forjado com uma fotografia fraudulenta divulgada pela ditadura à imprensa.",
            "Uma transferência voluntária do prisioneiro para uma colônia agrícola de refugiados na fronteira com a Bolívia."
        ],
        "D",
        "A farsa do suicídio de Herzog chocou a sociedade, desencadeando um ato ecumênico na Catedral da Sé que marcou o início da resistência cívica."
    ),
    # q06 - Gab E
    (
        "EM13CHS603",
        "O golpe militar ocorrido no Chile em 11 de setembro de 1973, comandado pelo general Augusto Pinochet, resultou em:",
        [
            "A entrega voluntária do palácio presidencial a sindicatos de mineiros de cobre liderados pelo cardeal de Santiago.",
            "A realização de um plebiscito no qual a população chilena votou pela união territorial soberana com a Bolívia.",
            "A vitória eleitoral incontestada de partidos comunistas que proclamaram a república dos conselhos operários.",
            "A retirada de todos os investimentos de empresas multinacionais privadas para implantar fazendas coletivas estatais.",
            "A derrubada violenta do governo de Salvador Allende, bombardeio do Palácio de La Moneda e instauração de ditadura sangrenta."
        ],
        "E",
        "Allende, primeiro presidente socialista eleito democraticamente na América Latina, foi deposto pelo exército apoiado pela CIA norte-americana."
    ),
    # q07 - Gab A
    (
        "EM13CHS501",
        "Qual associação cívica argentina tornou-se símbolo mundial de resistência ao marchar semanalmente exigindo notícias de filhos desaparecidos?",
        [
            "As Mães e Avós da Praça de Maio (Madres de Plaza de Mayo), marchando em torno da praça central de Buenos Aires.",
            "A Liga das Damas Católicas de Córdoba, que apoiava as decisões judiciais emitidas pela marinha de guerra platina.",
            "A Sociedade dos Amigos do Pampa, encarregada de fiscalizar a vacinação de rebanhos de gado na fronteira sul.",
            "A Associação dos Marinheiros Conscritos do Prata, que combatia motins de operários nos galpões de Rosário.",
            "A União dos Proprietários de Estâncias Rurais, que financiava a compra de canhões pesados para o governo militar."
        ],
        "A",
        "As Mães da Praça de Maio enfrentaram o terrorismo de Estado argentino, denunciando o sumiço de 30 mil pessoas e o sequestro sistemático de bebês."
    ),
    # q08 - Gab B
    (
        "EM13CHS603",
        "O que foi a Operação Condor, articulada secretamente pelas ditaduras militares do Cone Sul durante a década de 1970?",
        [
            "Um plano de socorro financeiro conjunto para financiar a construção de rodovias ligando o oceano Atlântico ao Pacífico.",
            "Uma rede clandestina transnacional de cooperação entre serviços de inteligência para sequestrar e assassinar opositores além-fronteiras.",
            "Uma campanha de preservação ecológica de aves de rapina ameaçadas de extinção na cordilheira dos Andes.",
            "Um acordo comercial multilateral que extinguiu todas as tarifas alfandegárias sobre a carne bovina e o café exportados.",
            "Um torneio desportivo anual que reunia cadetes das academias militares de Santiago, Buenos Aires e Brasília."
        ],
        "B",
        "A Operação Condor uniu Brasil, Argentina, Chile, Uruguai, Paraguai e Bolívia na perseguição implacável e eliminação física de dissidentes."
    ),
    # q09 - Gab C
    (
        "EM13CHS102",
        "O período do chamado 'Milagre Econômico' brasileiro (1968–1973), durante o governo Médici, caracterizou-se economicamente por:",
        [
            "A redução imediata da dívida externa brasileira para zero e a distribuição equitativa de renda em todas as capitais.",
            "A extinção do trabalho assalariado nas fazendas do Centro-Oeste para favorecer o extrativismo florestal de castanhas.",
            "Altas taxas de crescimento do PIB com base em endividamento externo, obras faraônicas e forte arrocho salarial sobre os trabalhadores.",
            "O congelamento absoluto dos preços de todos os bens de consumo e a entrega da direção das fábricas a sindicatos operários.",
            "A recusa sistemática do governo militar em permitir a entrada de montadoras automobilísticas estrangeiras no território nacional."
        ],
        "C",
        "O 'milagre' gerou expansão industrial às custas de empréstimos internacionais impagáveis e da queda brutal do poder de compra dos salários."
    ),
    # q10 - Gab D
    (
        "EM13CHS602",
        "Qual slogan de propaganda patriótica oficial foi amplamente difundido pela ditadura Médici para criminalizar quem se opusesse ao regime?",
        [
            "'Pão, Terra e Liberdade para todos os brasileiros', estampado em panfletos distribuídos nas portas de escolas primárias.",
            "'Cinqüenta anos de progresso em cinco de governo', veiculado em transmissões de rádio para estimular a migração para Brasília.",
            "'Nenhum operário sem carteira assinada no país', utilizado pelo Ministério do Trabalho para fiscalizar galpões industriais.",
            "'Brasil, ame-o ou deixe-o', intimando os cidadãos a aceitarem a ordem autoritária ou abandonarem a nação pelo exílio.",
            "'Todo o poder aos conselhos comunitários do campo', incentivando a criação de cooperativas agrícolas no sertão nordestino."
        ],
        "D",
        "O ufanismo governamental utilizava a vitória na Copa de 1970 e slogans coercitivos para silenciar críticas e rotular opositores de traidores."
    ),
    # q11 - Gab E
    (
        "EM13CHS501",
        "A prática criminosa conhecida como 'voos da morte', executada pela ditadura militar argentina durante o governo Videla, consistia em:",
        [
            "Transportar prisioneiros políticos em aviões de passageiros para o exílio pacífico em capitais da Europa Ocidental.",
            "Levar oficiais generais aposentados para participar de comemorações cívicas nas bases aéreas da Patagônia.",
            "Lançar mantimentos agrícolas e medicamentos em paraquedas sobre aldeias camponesas isoladas pelas nevascas da serra.",
            "Treinar paraquedistas voluntários do exército para resgatar tripulações de submarinos naufragados no mar Báltico.",
            "Drogar prisioneiros clandestinos em centros de tortura e atirá-los vivos no mar ou no rio da Prata para ocultar cadáveres."
        ],
        "E",
        "Os 'voos da morte' foram um dos métodos mais atrozes de desaparecimento forçado de pessoas adotados pelo terror de Estado argentino."
    ),
    # q12 - Gab A
    (
        "EM13CHS603",
        "O projeto de transição política conduzido pelos generais Ernesto Geisel e Golbery do Couto e Silva a partir de 1974 foi anunciado como:",
        [
            "Uma abertura política 'lenta, gradual e segura', controlada pelo alto comando militar para evitar rupturas revolucionárias.",
            "Uma revolução democrática imediata com a entrega do palácio presidencial aos líderes sindicais da oposição operária.",
            "A convocação de um plebiscito nacional aberto para votar o retorno imediato da monarquia constitucional de Bragança.",
            "O fechamento perpétuo de todos os tribunais de justiça do país e a imposição da censura militar em todas as universidades.",
            "A privatização completa de empresas estatais de petróleo para entregar o controle financeiro a bancos estrangeiros da Suíça."
        ],
        "A",
        "Geisel propôs a abertura pelo alto, negociando com setores moderados da oposição e preservando a imunidade dos militares sobre abusos cometidos."
    ),
    # q13 - Gab B
    (
        "EM13CHS603",
        "O atentado a bomba do Riocentro, ocorrido no Rio de Janeiro em 30 de abril de 1981 durante um show comemorativo do Dia do Trabalho, foi:",
        [
            "Uma sabotagem executada por guerrilheiros camponeses que pretendiam assassinar os ministros do Superior Tribunal Militar.",
            "Um ataque terrorista frustrado planejado pela 'linha-dura' militar para culpar a esquerda e tentar paralisar a abertura política.",
            "Uma manifestação pacifista de estudantes secundaristas que soltaram fogos de artifício nas arquibancadas do pavilhão.",
            "Um conflito entre seguranças particulares de empresários industriais de tecidos e marinheiros de folga na capital.",
            "Um plano conspiratório ordenado por governadores civis udenistas para fechar a Assembleia Legislativa da Guanabara."
        ],
        "B",
        "A bomba explodiu no colo de um militar dentro do próprio carro no estacionamento do Riocentro, desmascarando o terrorismo da linha-dura."
    ),
    # q14 - Gab C
    (
        "EM13CHS605",
        "A Lei da Anistia (Lei nº 6.683), sancionada pelo presidente João Baptista Figueiredo em agosto de 1979, caracterizou-se historicamente por:",
        [
            "Conceder perdão apenas aos generais do exército, mantendo todos os presos políticos civis detidos em penitenciárias de segurança máxima.",
            "Permitir que apenas mulheres militantes pudessem retornar ao país, barrando a entrada de operários e estudantes exilados na Europa.",
            "Uma formulação que possibilitou a volta de exilados e libertação de presos, mas foi interpretada para autoanistiar agentes da repressão e torturadores.",
            "Abolir todas as garantias individuais da constituição e determinar o fechamento definitivo das emissoras de televisão da oposição.",
            "Obrigar todos os cidadãos anistiados a pagarem indenizações em dinheiro para custear obras de rodovias estaduais no Centro-Oeste."
        ],
        "C",
        "A Lei de Anistia foi uma vitória da sociedade civil, mas consagrou a impunidade dos agentes do Estado que cometeram crimes de tortura."
    ),
    # q15 - Gab D
    (
        "EM13CHS503",
        "Qual estratégia artística de vanguarda foi adotada por compositores como Chico Buarque e Gilberto Gil para driblar a censura do regime militar?",
        [
            "Gravar discos exclusivamente com canções em língua alemã arcaica sem qualquer tradução nos encartes impressos.",
            "Cantar marchas fúnebres medievais em latim clássico em celebrações promovidas nos quartéis de infantaria do Exército.",
            "Contratar oficiais generais da reserva para atuarem como solistas de violino em concertos públicos nos teatros municipais.",
            "O uso de metáforas sofisticadas, duplos sentidos e jogos poéticos de palavras para denunciar a opressão sem acionar a censura direta.",
            "Recusar a difusão de músicas em emissoras de rádio comerciais para tocar instrumentos musicais unicamente em praças desertas."
        ],
        "D",
        "Canções como 'Cálice' (alusão a 'cale-se') e 'Apesar de Você' criticavam o autoritarismo utilizando metáforas poéticas que enganavam os censores."
    ),
    # q16 - Gab E
    (
        "EM13CHS603",
        "A Guerra das Malvinas (1982), travada entre a Argentina e o Reino Unido, representou para a ditadura militar do general Leopoldo Galtieri:",
        [
            "A vitória militar definitiva que garantiu a permanência da junta militar no poder da nação até o final do século XX.",
            "A união geopolítica soberana de todos os países sul-americanos sob o comando militar supremo de almirantes argentinos.",
            "A dissolução pacífica da marinha de guerra mercante inglesa e a entrega voluntária das ilhas aos pecuaristas da Patagônia.",
            "A assinatura de um tratado diplomático secreto com os Estados Unidos para implantar bases nucleares nas margens do rio da Prata.",
            "Uma desastrosa tentativa militar de desviar a atenção da crise econômica interna que, com a derrota humilhante, acelerou a queda da ditadura."
        ],
        "E",
        "A capitulação militar argentina diante das tropas de Margaret Thatcher desmoralizou a ditadura de Buenos Aires, abrindo caminho para a redemocratização em 1983."
    ),
    # q17 - Gab A
    (
        "EM13CHS501",
        "O relatório final da Comissão Nacional da Verdade (CNV), publicado no Brasil em dezembro de 2014, comprovou formalmente que:",
        [
            "As graves violações de direitos humanos (torturas, mortes e desaparecimentos) foram resultado de uma política de Estado sistemática das Forças Armadas.",
            "Os centros de detenção funcionavam sem o conhecimento dos generais presidentes, tratando-se apenas de desvios pontuais de soldados rasos.",
            "Todas as mortes ocorridas em dependências militares decorreram de confrontos armados espontâneos iniciados por guerrilheiros camponeses.",
            "A ditadura militar não utilizou fundos públicos para custear interrogatórios policiais ou manter arquivos de inteligência na capital.",
            "As Forças Armadas brasileiras sempre cumpriram rigorosamente os preceitos da Declaração Universal dos Direitos Humanos da ONU."
        ],
        "A",
        "A CNV desfez o mito dos 'excessos isolados', demonstrando documentalmente que a tortura e a eliminação de corpos eram diretrizes superiores de governo."
    ),
    # q18 - Gab B
    (
        "EM13CHS603",
        "Qual modelo econômico pioneiro foi implantado no Chile pela ditadura de Pinochet com a assessoria dos economistas 'Chicago Boys'?",
        [
            "O socialismo operário autogestionário com estatização integral de fábricas e cooperativas de consumo comunitárias.",
            "O neoliberalismo radical, caracterizado por privatizações maciças, desregulamentação financeira e privatização da previdência social.",
            "O mercantilismo colonial ibérico com o monopólio estatal absoluto de todas as minas de prata e de carvão do norte do país.",
            "O anarquismo cooperativo camponês que dividiu as plantações de uva entre famílias de pescadores do litoral sul.",
            "A economia planificada stalinista com metas quadrienais obrigatórias estipuladas por um conselho militar de engenheiros."
        ],
        "B",
        "O Chile de Pinochet serviu de laboratório mundial do neoliberalismo de Milton Friedman, extinguindo direitos sociais e privatizando serviços públicos."
    ),
    # q19 - Gab C
    (
        "EM13CHS602",
        "O assassinato do ex-chanceler chileno Orlando Letelier em Washington em 1976, mediante a explosão de um carro-bomba, constituiu a prova máxima de que:",
        [
            "Os diplomatas sul-americanos gozavam de imunidade territorial irrestrita garantida pelos tribunais de Haia.",
            "O governo dos Estados Unidos desconhecia a existência de qualquer tipo de conflito político na América Latina.",
            "A Operação Condor possuía capacidade de ação terrorista clandestina no coração de potências mundiais estrangeiras.",
            "A marinha chilena financiava sindicatos de pescadores para sabotar navios mercantes alemães no oceano Atlântico.",
            "Os generais do exército boliviano controlavam o sistema de comunicação postal de todas as embaixadas europeias."
        ],
        "C",
        "O atentado a bomba executado pela DINA chilena em plena capital dos Estados Unidos comprovou a audácia e o alcance global do terror de Estado da Operação Condor."
    ),
    # q20 - Gab D
    (
        "EM13CHS603",
        "A Guerrilha do Araguaia (1972–1975), organizada pelo Partido Comunista do Brasil (PCdoB) na divisa entre Pará, Maranhão e Goiás, resultou em:",
        [
            "A tomada permanente das capitais da região Norte por combatentes camponeses que proclamaram a República Socialista Amazônica.",
            "A assinatura de um armistício militar pacífico que concedeu terras férteis a todos os guerrilheiros desmobilizados na selva.",
            "A adesão dos generais da Amazônia ao marxismo-leninismo com a entrega de armas pesadas aos sindicatos de seringueiros.",
            "Um massacre militar brutal conduzido pelo Exército que executou prisioneiros sumariamente e ocultou os corpos das vítimas.",
            "A expulsão de companhias mineradoras estrangeiras que pretendiam explorar jazidas de ferro na serra dos Carajás."
        ],
        "D",
        "A repressão militar ao foco guerrilheiro do Araguaia foi caracterizada pela barbárie, execuções sumárias na mata e pelo desaparecimento forçado de dezenas de corpos."
    ),
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS501",
        "O filósofo italiano Giorgio Agamben formula o conceito de 'Estado de Exceção' para explicar que em regimes autoritários modernos ocorre:",
        [
            "A garantia permanente de todas as liberdades constitucionais através de assembleias de cidadãos convocadas por prefeitos eleitos.",
            "O fechamento voluntário de todas as repartições públicas para permitir que os habitantes descansem aos domingos.",
            "A doação compulsória de armamentos pesados para que famílias de agricultores defendam suas fronteiras de fazendas.",
            "A proibição expressa de que generais das Forças Armadas ocupem ministérios ou administrem finanças estatais.",
            "A suspensão temporária ou definitiva do ordenamento jurídico pela própria autoridade soberana, reduzindo o cidadão à 'vida nua'."
        ],
        "E",
        "Agamben demonstra que no Estado de Exceção a lei é suspensa em nome da preservação da ordem, deixando o ser humano desprotegido de direitos perante o arbítrio estatal."
    ),
    # q22 - Gab A
    (
        "EM13CHS603",
        "A deposição de João Goulart em 1964 caracterizou-se pela conivência de amplos setores civis da sociedade, demonstrada por:",
        [
            "O apoio editorial entusiasmado de grandes jornais, a articulação de governadores de grandes Estados e o financiamento empresarial (IPES/IBAD).",
            "A adesão dos sindicatos de trabalhadores rurais que marcharam armados exigindo a entrega imediata de fazendas aos generais.",
            "A declaração de greve geral dos professores de universidades públicas em apoio ao fechamento do Congresso Nacional.",
            "A mobilização de lideranças indígenas do interior que doaram suas reservas ancestrais para a construção de bases aéreas.",
            "O envio voluntário de economias monetárias por famílias operárias do ABC paulista para custear o combustível dos tanques de guerra."
        ],
        "A",
        "A historiografia adota o conceito de golpe 'civil-militar' para evidenciar que as Forças Armadas agiram com apoio militante de frações da burguesia e da mídia."
    ),
    # q23 - Gab B
    (
        "EM13CHS501",
        "No plano da psicologia social e da psicanálise, a tortura institucionalizada praticada nos centros clandestinos da ditadura tinha como objetivo principal:",
        [
            "Convencer o militante dissidente a aprender técnicas de datilografia e redação para atuar em cartórios judiciais civis.",
            "Destruir a integridade moral, a identidade psíquica e a dignidade do prisioneiro, anulando sua humanidade pelo sofrimento extremo.",
            "Obter informações cartográficas sobre as rotas de frotas pesqueiras mercantes que navegavam na bacia do mar do Caribe.",
            "Ensinar noções de disciplina cívica e respeito aos tratados de amizade comercial firmados com governantes da Europa Central.",
            "Permitir que os prisioneiros políticos descansassem em celas individuais climatizadas para tratamento de saúde mental."
        ],
        "B",
        "A tortura transcendia a obtenção pontual de confissões: visava aniquilar a personalidade moral e a autoestima do indivíduo através da dor desumana."
    ),
    # q24 - Gab C
    (
        "EM13CHS602",
        "O Decreto-Lei nº 477, baixado pela ditadura militar brasileira em fevereiro de 1969 logo após o AI-5, teve como alvo específico:",
        [
            "Os proprietários de fazendas cafeeiras que se recusassem a modernizar seus maquinários de arados agrícolas no interior.",
            "Os oficiais generais da Marinha de Guerra que apoiassem a compra de submarinos construídos em estaleiros da Inglaterra.",
            "A comunidade universitária, punindo com expulsão sumária de três a cinco anos estudantes e professores que realizassem oposição política.",
            "Os diplomatas de carreira que defendessem a assinatura de acordos comerciais com países produtores de borracha na Ásia.",
            "Os comerciantes que vendessem produtos alimentícios importados em feiras livres sem a fiscalização do Ministério da Saúde."
        ],
        "C",
        "Apelidado de 'AI-5 das universidades', o Decreto-Lei 477 expurgou centenas de docentes e líderes estudantis dos campi universitários brasileiros."
    ),
    # q25 - Gab D
    (
        "EM13CHS603",
        "A 'guerra suja' promovida pela ditadura argentina do general Jorge Rafael Videla (1976–1983) destacou-se pela singular atrocidade de:",
        [
            "Obrigar todos os trabalhadores das oficinas mecânicas de Buenos Aires a residirem permanentemente nas margens do rio Paraná.",
            "Proibir a realização de partidas de futebol nos estádios municipais para economizar energia elétrica durante o inverno.",
            "Confiscar os instrumentos musicais de compositores clássicos para entregá-los aos marinheiros da esquadra de guerra do Prata.",
            "A apropriação e o sequestro sistemático de bebês nascidos de presas políticas em cativeiro, entregues ilegalmente a famílias militares.",
            "Exigir que todos os estudantes secundaristas aprendessem o idioma hebraico em escolas públicas mantidas pelas dioceses católicas."
        ],
        "D",
        "Centenas de recém-nascidos foram arrancados dos braços de mães executadas e criados sob falsas identidades por militares e policiais cúmplices do regime."
    ),
    # q26 - Gab E
    (
        "EM13CHS102",
        "A crise terminal da economia sob a gestão militar brasileira, nos primeiros anos da década de 1980, caracterizou-se por:",
        [
            "Superávit primário gigantesco que permitiu a quitação integral de todas as obrigações da dívida pública interna e externa.",
            "Queda acentuada da criminalidade urbana e redução imediata das favelas em virtude da doação gratuita de apartamentos populares.",
            "Expulsão voluntária de todas as empresas automobilísticas multinacionais para incentivar oficinas de fabricação de charretes.",
            "Concessão de aumentos salariais mensais de duzentos por cento para toda a classe trabalhadora dos galpões do ABC paulista.",
            "Hiperinflação descontrolada, explosão da dívida externa, recessão profunda e queda abrupta do poder aquisitivo da população."
        ],
        "E",
        "A crise do petróleo e a alta dos juros internacionais arruinaram a economia montada pelos militares, coroando a 'década perdida' dos anos 1980."
    ),
    # q27 - Gab A
    (
        "EM13CHS602",
        "O fenômeno do 'novo sindicalismo', surgido nas fábricas metalúrgicas do ABC paulista no final da década de 1970 sob liderança de Lula, caracterizou-se por:",
        [
            "Rompimento com a tutela peleguista do Ministério do Trabalho, deflagração de greves de massas e busca de autonomia sindical autêntica.",
            "Apoio incondicional às diretrizes econômicas de arrocho salarial formuladas pelo ministro da Fazenda Mário Henrique Simonsen.",
            "Recusa sistemática de qualquer negociação direta com as empresas montadoras multinacionais de automóveis de São Bernardo.",
            "Exigência de que todos os operários metalúrgicos se alistassem como voluntários na infantaria de marinha nas bases de Santos.",
            "Defesa da monarquia imperial hereditária com a entrega de diretorias de fábricas a príncipes da corte de Dom Pedro II."
        ],
        "A",
        "As históricas greves operárias do ABC (1978–1980) desafiaram a legislação de segurança nacional, revitalizando a sociedade civil contra a ditadura."
    ),
    # q28 - Gab B
    (
        "EM13CHS603",
        "A 'Doutrina da Ação Psicológica', incorporada pelo aparato repressivo brasileiro durante a ditadura, utilizava táticas voltadas a:",
        [
            "Convencer a população urbana a consumir apenas alimentos de cultivo orgânico colhidos por cooperativas camponesas do interior.",
            "Disseminar o medo generalizado, a desconfiança mútua entre vizinhos e a sensação de vigilância onipresente do Estado policial.",
            "Estimular a solidariedade fraternal entre os trabalhadores das fábricas de armamentos e os guerrilheiros das matas do Pará.",
            "Garantir a total transparência das sessões de julgamento militar através de transmissões de rádio em horários de pico.",
            "Incentivar o aprendizado de técnicas de meditação oriental em colégios públicos para reduzir as disputas esportivas locais."
        ],
        "B",
        "A ditadura mobilizava o terror psicológico e a paranoia social para inibir a solidariedade e desestimular qualquer tentativa de resistência cívica."
    ),
    # q29 - Gab C
    (
        "EM13CHS503",
        "A peça teatral 'Roda Viva' (1968), de Chico Buarque, e a atuação de grupos artísticos foram alvos de ataques violentos executados por:",
        [
            "Marinheiros mercantes estrangeiros que atracavam navios couraçados ingleses nas docas da Baía de Guanabara.",
            "Comissões de juristas do Supremo Tribunal que discordavam da utilização de figurinos modernos nas apresentações de dança.",
            "Comandos paramilitares de extrema-direita tolerados pela ditadura, como o Comando de Caça aos Comunistas (CCC).",
            "Associações de pais e mestres de colégios paroquiais que exigiam o ensino exclusivo da oratória clássica romana.",
            "Líderes sindicais operários que pretendiam proibir o funcionamento de teatros para economizar recursos de eletricidade."
        ],
        "C",
        "O CCC invadia salas de espetáculo, espancava atores e destruía cenários com a cumplicidade velada dos órgãos de segurança do regime."
    ),
    # q30 - Gab D
    (
        "EM13CHS602",
        "O chamado 'Pacote de Abril' de 1977, imposto pelo general Ernesto Geisel ao fechar temporariamente o Congresso, visou:",
        [
            "Permitir o voto imediato dos cidadãos analfabetos nas eleições para prefeitos de todas as cidades do interior do Nordeste.",
            "Garantir a legalização do Partido dos Trabalhadores e a imediata realização de eleições presidenciais diretas no país.",
            "Abolir o Senado Federal e criar uma assembleia nacional de trabalhadores fabris convocada na capital do território.",
            "Alterar as regras eleitorais para assegurar a maioria governista, criando a figura dos 'senadores biônicos' eleitos indiretamente.",
            "Transferir a administração das usinas hidrelétricas para conselhos de bispos católicos devotos da Teologia da Libertação."
        ],
        "D",
        "Diante do avanço eleitoral do MDB em 1974, Geisel manipulou a constituição, criando um terço de senadores biônicos para garantir a maioria da ARENA."
    ),
    # q31 - Gab E
    (
        "EM13CHS603",
        "A crise do regime militar uruguaio (1973–1985) foi precipitada no plano político interno quando a sociedade civil:",
        [
            "Decidiu voluntariamente fechar as fronteiras fluviais com a Argentina para impedir o comércio de carnes bovinas frescas.",
            "Aprovou por aclamação a coroação de nobres da corte espanhola em assembleia de estancieiros reunida na capital.",
            "Aceitou a entrega de todas as escolas públicas primárias a instrutores mercenários contratados na Europa Ocidental.",
            "Elegeu generais das Forças Armadas para ocupar todas as prefeituras e câmaras de vereadores do território nacional.",
            "Derrotou o projeto constitucional autoritário proposto pelos generais no histórico plebiscito popular de novembro de 1980."
        ],
        "E",
        "Apesar da repressão dura, o povo uruguaio votou 'NÃO' ao projeto de constituição tutelada dos militares em 1980, iniciando a derrocada da ditadura."
    ),
    # q32 - Gab A
    (
        "EM13CHS102",
        "O projeto desenvolvimentista autoritário da ditadura militar brasileira para a Bacia Amazônica caracterizou-se pela lógica de:",
        [
            "'Integrar para não entregar', promovendo obras faraônicas (Transamazônica), colonização caótica e devastação de terras indígenas.",
            "Preservar integralmente as florestas nativas e demarcar reservas ecológicas invioláveis sob fiscalização de cientistas da ONU.",
            "Entregar a posse exclusiva de todas as seringueiras e castanhais a comunidades ribeirinhas desprovidas de títulos de cartório.",
            "Proibir a extração mineral de ouro e ferro para impedir a poluição de rios navegáveis nas províncias do extremo norte.",
            "Incentivar o cultivo comunitário de arroz e mandioca através de doações de sementes sem qualquer investimento em estradas."
        ],
        "A",
        "A ditadura tratou a Amazônia sob a ótica da geopolítica militar, atraindo grandes mineradoras e fazendas agropecuárias à custa de genocídios indígenas."
    ),
    # q33 - Gab B
    (
        "EM13CHS603",
        "O retorno do pluripartidarismo no Brasil em 1979 fez parte da estratégia de abertura política do governo Figueiredo voltada a:",
        [
            "Permitir que os partidos de esquerda armassem milícias urbanas para policiar os bairros industriais da capital federal.",
            "Dividir a oposição que se aglutinava no MDB, enfraquecendo sua força eleitoral em benefício da agremiação governista (PDS).",
            "Obrigar todos os senadores biônicos a se filiarem a cooperativas de pescadores artesanais sediadas no litoral sul.",
            "Extinguir todas as legendas políticas conservadoras para entregar o comando dos ministérios aos dirigentes sindicais do ABC.",
            "Impedir a candidatura de líderes civis que tivessem apoiado o projeto de construção de usinas siderúrgicas de base."
        ],
        "B",
        "A extinção do bipartidarismo fragmentou o bloco oposicionista em diversas siglas (PMDB, PT, PDT, PTB), enquanto os governistas uniram-se no PDS."
    ),
    # q34 - Gab C
    (
        "EM13CHS501",
        "A Comissão Interamericana de Direitos Humanos da OEA, ao julgar os crimes cometidos na Guerrilha do Araguaia (Caso Gomes Lund, 2010), sentenciou que:",
        [
            "A Lei de Anistia brasileira de 1979 não possui validade jurídica para extinguir crimes contra a humanidade e desaparecimentos forçados.",
            "Os generais do Exército brasileiro agiram em perfeita consonância com os tratados internacionais de segurança marítima de Genebra.",
            "As famílias das vítimas não tinham direito a receber informações ou certidões de óbito sobre seus parentes assassinados na selva.",
            "O Estado brasileiro deve indenizar financeiramente as companhias mineradoras que perderam maquinários pesados durante as batalhas.",
            "Os combatentes camponeses eram os únicos responsáveis pelas mortes ocorridas em razão de terem iniciado o conflito territorial."
        ],
        "C",
        "A Corte Interamericana condenou o Brasil por violação de direitos humanos, determinando que leis de autoanistia não podem blindar crimes de lesa-humanidade."
    ),
    # q35 - Gab D
    (
        "EM13CHS602",
        "A atuação do cardeal Dom Paulo Evaristo Arns e do rabino Henry Sobel durante a ditadura militar destacou-se pela firmeza moral em:",
        [
            "Defender a censura eclesiástica imediata contra jornais diários que publicassem contos carnavalescos e poesias de protesto.",
            "Apoiar o fechamento de hospitais públicos para forçar a população pobre a buscar tratamento em capelas do interior sertanejo.",
            "Financiar a compra de canhões de artilharia pesada para os batalhões de segurança da polícia militar do Rio de Janeiro.",
            "Denunciar a tortura, acolher perseguidos políticos e celebrar o histórico culto inter-religioso em homenagem a Vladimir Herzog na Sé.",
            "Exigir que todos os estudantes universitários fizessem votos solenes de obediência às ordens do ministro da Educação e Cultura."
        ],
        "D",
        "Lideranças religiosas corajosas enfrentaram as ameaças do regime militar, transformando templos religiosos em trincheiras de defesa dos direitos humanos."
    ),
    # q36 - Gab E
    (
        "EM13CHS603",
        "O extermínio de líderes opositores promovido pela Operação Condor envolveu cooperação de inteligência comprovada pelo famoso episódio dos:",
        [
            "Arquivos de Varsóvia, descobertos na Polônia contendo cartas secretas assinadas por generais da marinha mercante russa.",
            "Manuscritos do Mar Morto, recuperados por arqueólogos suíços em cavernas desérticas situadas no Oriente Médio.",
            "Papiros de Alexandria, preservados em bibliotecas públicas francesas após as campanhas das tropas de Napoleão Bonaparte.",
            "Registros do Tratado de Tordesilhas, que demarcavam as posses marítimas de reis portugueses no litoral atlântico.",
            "'Arquivos do Terror', descobertos no Paraguai em 1992, detalhando o monitoramento, sequestro e execução de milhares de cidadãos."
        ],
        "E",
        "Os 'Arquivos do Terror' de Assunção revelaram de forma irrefutável as minutas, ordens de captura e comunicações secretas da Operação Condor."
    ),
    # q37 - Gab A
    (
        "EM13CHS503",
        "O livro 'Brasil: Nunca Mais', coordenado clandestinamente por Dom Paulo Evaristo Arns e pelo pastor Jaime Wright nos anos 1980, baseou-se em:",
        [
            "Processos judiciais do próprio Superior Tribunal Militar (STM), comprovando a prática sistemática da tortura com documentos oficiais.",
            "Entrevistas anônimas publicadas em folhetins de poesia popular vendidos em feiras livres do sertão nordestino.",
            "Relatórios confidenciais enviados por companhias cinematográficas norte-americanas que filmavam peças teatrais no Rio.",
            "Artigos jornalísticos de jornais de oposição clandestina que operavam em galpões fabris do ABC paulista.",
            "Confissões de soldados conscritos desertores que pediram asilo político na embaixada do governo da Romênia."
        ],
        "A",
        "O projeto fotocopiou mais de um milhão de páginas dos arquivos da Justiça Militar, desmascarando a tortura a partir dos próprios registros da ditadura."
    ),
    # q38 - Gab B
    (
        "EM13CHS602",
        "A reforma universitária de 1968, implementada pelo regime militar no Brasil (Acordo MEC-USAID), visou reestruturar o ensino superior sob:",
        [
            "Uma diretriz socialista comunista voltada a entregar a direção das reitorias a sindicatos de trabalhadores rurais de mandioca.",
            "Uma lógica tecnocrática e profissionalizante de modernização autoritária, fragmentando o movimento estudantil e depurando docentes.",
            "A abolição total de vestibulares para permitir o ingresso livre e irrestrito de qualquer cidadão alfabetizado do país.",
            "O retorno às práticas escolásticas medievais com ensino obrigatório do latim eclesiástico em todas as faculdades de engenharia.",
            "A transformação dos laboratórios de química em granjas de subsistência comunitária para abastecer os quartéis de infantaria."
        ],
        "B",
        "A reforma combinou modernização burocrática dos campi universitários (departamentos e créditos) com vigilância policial contra o pensamento crítico."
    ),
    # q39 - Gab C
    (
        "EM13CHS102",
        "O impacto social e distributivo do modelo econômico da ditadura militar brasileira expressou-se na célebre metáfora do ministro Delfim Netto de:",
        [
            "'Semear as sementes da justiça no outono para colher a igualdade social perfeita nos meses de primavera europeia.'",
            "'Dividir o pão imediatamente em fatias idênticas para garantir que nenhum cidadão da federação passe necessidade básica.'",
            "'Fazer o bolo crescer para depois dividi-lo', que na realidade serviu para concentrar a renda no topo e arrochar os salários da base.",
            "'Transformar a terra em mercadoria sagrada entregando os canaviais nordestinos para cooperativas de ex-cativos alforriados.'",
            "'Construir palácios de cristal na floresta para abrigar os diplomatas da Santa Aliança que visitam as capitais do Prata.'"
        ],
        "C",
        "A tese de Delfim Netto justificava a extrema desigualdade com a promessa de fartura futura que nunca chegou para as classes trabalhadoras."
    ),
    # q40 - Gab D
    (
        "EM13CHS603",
        "A Campanha das Diretas Já (1983–1984), que reuniu milhões de pessoas em comícios históricos nas principais capitais do país, exigia:",
        [
            "A renúncia imediata do parlamento britânico e a entrega das ilhas Malvinas para as forças da marinha do Uruguai.",
            "A estatização completa de todas as indústrias farmacêuticas multinacionais e a proibição da venda de remédios alopáticos.",
            "A volta da constituição imperial outorgada de 1824 com a escolha do presidente por votação de bispos católicos romanos.",
            "A aprovação da Emenda Constitucional Dante de Oliveira para restabelecer eleições presidenciais diretas no Brasil.",
            "O fechamento das estradas de ferro interestaduais para impedir a circulação de carretas de café colhido no interior de Minas."
        ],
        "D",
        "As Diretas Já uniram sindicatos, partidos, artistas e o povo brasileiro pelo direito de votar para presidente, consagrando o fim iminente da ditadura."
    ),
]

# 20 Difíceis (q41-q60)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS501",
        "Ao examinar a aplicação da categoria sociológica de 'Estado de Exceção' (Giorgio Agamben) à ditadura militar brasileira, conclui-se que o AI-5 operou ao:",
        [
            "Instituir conselhos populares de fábrica encarregados de deliberar sobre todas as medidas tributárias com autonomia operária.",
            "Abolir a autoridade das Forças Armadas e entregar a guarda de fronteiras a diplomatas da Liga das Nações de Genebra.",
            "Subordinar as decisões presidenciais à aprovação prévia em plebiscitos anuais realizados em praça pública no Rio.",
            "Conceder títulos nobiliárquicos honoríficos a magistrados que julgassem processos de acordo com a tradição jurídica inglesa.",
            "Instaurar um vazio jurídico no qual o poder executivo agia dentro da lei para suspender a própria lei, criando zonas de não direito."
        ],
        "E",
        "- **Etapa 1:** Compreender o conceito agambeniano de Estado de Exceção como dispositivo soberano de suspensão legal.\n- **Etapa 2:** Analisar o artigo 10 do AI-5, que retirou a apreciação judicial de qualquer ato praticado sob sua égide.\n- **Etapa 3:** Concluir que a ordem jurídica foi instrumentalizada para legalizar a barbárie estatal, desnudando o cidadão perante o arbítrio policial."
    ),
    # q42 - Gab A
    (
        "EM13CHS603",
        "A tese de René Armand Dreifuss em '1964: A Conquista do Estado' desconstrói a narrativa de um golpe exclusivamente militar ao demonstrar que:",
        [
            "O golpe foi uma ação articulada de classe, planejada por uma elite empresarial-militar (IPES/IBAD) para reordenar o capitalismo brasileiro.",
            "O levante de 1964 foi conduzido unicamente por camponeses analfabetos que pretendiam fechar todas as indústrias automobilísticas de São Paulo.",
            "A tomada de poder resultou de uma invasão armada de tropas da marinha mercante da Inglaterra desprovida de qualquer apoio de generais nacionais.",
            "A ruptura institucional foi consequência direta da recusa de empresários em vender sacas de café para o mercado consumidor europeu.",
            "As Forças Armadas agiram como mercenárias assalariadas contratadas por bancos da Suíça sem a participação de civis brasileiros."
        ],
        "A",
        "- **Etapa 1:** Analisar a extensa pesquisa documental de Dreifuss sobre as conexões entre o complexo IPES/IBAD e as Forças Armadas.\n- **Etapa 2:** Identificar a aliança entre capital multinacional, burguesia associada e tecnocracia militar modernizadora.\n- **Etapa 3:** Reconhecer que 1964 constituiu um golpe de classe que remodelou o Estado para atender à dinâmica do capitalismo transnacional."
    ),
    # q43 - Gab B
    (
        "EM13CHS501",
        "A comparação entre os métodos de repressão da ditadura brasileira e da ditadura argentina revela que, no plano da ocultação cadavérica:",
        [
            "O Brasil realizou execuções em praças públicas televisionadas, enquanto a Argentina deportou todos os seus opositores para a Europa.",
            "A Argentina institucionalizou os desaparecimentos forçados em massa (30 mil vítimas) como método primordial, enquanto o Brasil mesclou prisões oficiais com assassinatos clandestinos seletivos.",
            "Ambos os regimes rejeitaram o uso da violência física, operando unicamente através de censura à imprensa e multas fiscais.",
            "O regime argentino entregou os corpos de todos os executados a cemitérios paroquiais com atestados emitidos pela Cruz Vermelha.",
            "A ditadura militar brasileira adotou os voos da morte no oceano Atlântico como sua principal ferramenta logística de extermínio."
        ],
        "B",
        "- **Etapa 1:** Confrontar as escalas quantitativas e procedimentais do terrorismo de Estado nos dois países do Cone Sul.\n- **Etapa 2:** Analisar a especificidade argentina: campos clandestinos como a ESMA, voos da morte e desaparecimento generalizado de corpos.\n- **Etapa 3:** Observar o caso brasileiro: preservação da fachada legalista (processos na Justiça Militar) convivendo com o submundo da tortura no DOI-CODI."
    ),
    # q44 - Gab C
    (
        "EM13CHS602",
        "A montagem do aparato de inteligência do regime militar brasileiro sob o comando do general Golbery do Couto e Silva apoiou-se no SNI para:",
        [
            "Distribuir livros didáticos pacifistas em aldeias indígenas para ensinar idiomas clássicos às crianças sertanejas.",
            "Garantir a contagem transparente das cédulas eleitorais nos municípios agrícolas sob supervisão de diplomatas estrangeiros.",
            "Centralizar informações e montar dossiês secretos sobre a vida de cidadãos, infiltrando espiões em universidades, estatais e sindicatos.",
            "Fiscalizar o cumprimento de acordos trabalhistas internacionais firmados entre montadoras automobilísticas e operários fabris.",
            "Subordinar a Marinha de Guerra brasileira às ordens dos comandantes de bases aéreas militares situadas no norte do Chile."
        ],
        "C",
        "- **Etapa 1:** Compreender a engenharia do Serviço Nacional de Informações (SNI) fundado logo após o golpe de 1964.\n- **Etapa 2:** Analisar a capilaridade da espionagem estatal: as Divisões de Segurança e Informações (DSI) operavam em todos os ministérios e órgãos públicos.\n- **Etapa 3:** Concluir que o controle de informações consolidou a tutela militar sobre a administração e cerceou o direito fundamental à privacidade."
    ),
    # q45 - Gab D
    (
        "EM13CHS102",
        "A política econômica de endividamento externo adotada pela ditadura brasileira no Segundo Plano Nacional de Desenvolvimento (II PND - Geisel) provocou:",
        [
            "A extinção do parque industrial nacional e a volta do país à condição exclusiva de colônia extrativista de castanhas e borracha.",
            "A redução imediata da dívida financeira com a entrega voluntária de refinarias estatais a companhias privadas britânicas.",
            "A distribuição de ações de mineradoras estatais a trabalhadores assalariados para garantir aposentadorias precoces na velhice.",
            "A consolidação da infraestrutura pesada nacional ao custo de uma vulnerabilidade financeira externa que explodiu com o choque dos juros em 1979.",
            "A proibição definitiva do transporte rodoviário em favor da navegação exclusiva por barcos a vapor na bacia do rio São Francisco."
        ],
        "D",
        "- **Etapa 1:** Analisar o projeto desenvolvimentista do governo Geisel (1974–1979) diante da primeira crise global do petróleo de 1973.\n- **Etapa 2:** Identificar a aposta na substituição de insumos básicos e bens de capital (Itaipu, polos petroquímicos, usinas nucleares) via crédito externo.\n- **Etapa 3:** Reconhecer que a elevação brutal da taxa de juros pelo Federal Reserve norte-americano estrangulou as finanças nacionais, gerando a crise dos anos 1980."
    ),
    # q46 - Gab E
    (
        "EM13CHS603",
        "A crise do governo Salvador Allende no Chile (1970–1973) foi agravada por uma estratégia de asfixia econômica e desestabilização que envolveu:",
        [
            "A invasão pacífica de diplomatas da Liga das Nações que fecharam todas as agências bancárias da capital Santiago.",
            "A quebra voluntária de acordos de paz por tribos indígenas que exigiram a entrega de terras comunais a barões do gado.",
            "A recusa dos operários mineiros de cobre em aceitar os aumentos salariais concedidos pelo Ministério da Fazenda.",
            "A interrupção de transportes fluviais decidida por marinheiros mercantes ingleses que navegavam no estreito de Magalhães.",
            "O boicote financeiro norte-americano ('fazer a economia gritar'), greves patronais de caminhoneiros e campanha midiática golpista."
        ],
        "E",
        "- **Etapa 1:** Contextualizar o projeto da 'Via Chilena ao Socialismo' de Allende: transição democrática e soberania sobre os recursos minerais de cobre.\n- **Etapa 2:** Analisar as diretrizes do governo Nixon e de Henry Kissinger: bloqueio de créditos internacionais e suporte secreto à conspiração militar.\n- **Etapa 3:** Concluir que a sabotagem econômica orquestrada combinou-se com a mobilização de setores médios conservadores para abrir caminho ao terror pinochetista."
    ),
    # q47 - Gab A
    (
        "EM13CHS605",
        "O debate historiográfico sobre a Lei de Anistia brasileira de 1979 contrasta a interpretação das Forças Armadas com a dos movimentos de direitos humanos porque:",
        [
            "Os militares defendem que a lei foi um pacto bilateral de esquecimento que anistiou seus agentes, enquanto juristas e familiares denunciam que a tortura é crime inafiançável e imprescritível.",
            "Os militares exigiam a extradição perpétua de todos os exilados, enquanto a oposição defendia o fechamento dos tribunais civis em todas as capitais estaduais.",
            "As entidades civis pediam a condenação à morte de generais aposentados, enquanto as Forças Armadas exigiam a realização de plebiscitos anuais.",
            "Os movimentos sociais consideravam que a anistia havia sido ampla demais ao permitir a criação de novos partidos políticos conservadores.",
            "Ambos os lados concordavam que o Estado não precisava indenizar famílias de camponeses executados durante a guerrilha do Araguaia."
        ],
        "A",
        "- **Etapa 1:** Analisar a redação do artigo 1º da Lei 6.683/1979 e a menção controversa aos crimes 'conexos'.\n- **Etapa 2:** Confrontar as narrativas: a tese militar da 'anistia recíproca' (pacificação pela via do esquecimento) versus o Direito Internacional Humanitário.\n- **Etapa 3:** Constatar que a ausência de responsabilização jurídica dos torturadores deixou sequelas autoritárias profundas na democracia brasileira."
    ),
    # q48 - Gab B
    (
        "EM13CHS501",
        "A doutrina militar do 'inimigo interno' na América Latina modificou estruturalmente o conceito tradicional de soberania nacional ao determinar que:",
        [
            "As Forças Armadas deveriam defender unicamente as fronteiras marítimas contra marinhas mercantes de potências estrangeiras.",
            "A ameaça principal não residia mais em exércitos de outros países, mas em parcelas da própria população civil consideradas subversivas.",
            "O exército regular deveria ser dissolvido para que a segurança fosse transferida a cooperativas de operários e estivadores.",
            "As decisões de defesa estratégica passariam a ser tomadas por magistrados civis sorteados nas comarcas do interior.",
            "Os tratados internacionais de direitos humanos deveriam prevalecer soberanamente sobre todas as constituições locais."
        ],
        "B",
        "- **Etapa 1:** Analisar as teses de segurança hemisférica formuladas na Escola das Américas (EUA) e na ESG brasileira.\n- **Etapa 2:** Observar a inversão do papel militar: a guerra passou a ser travada contra cidadãos do próprio território (estudantes, camponeses, sindicalistas).\n- **Etapa 3:** Concluir que a criminalização da dissidência transformou o Estado em uma máquina de vigilância e repressão contra o próprio povo."
    ),
    # q49 - Gab C
    (
        "EM13CHS603",
        "A derrota da Emenda Dante de Oliveira na Câmara dos Deputados em abril de 1984 expressou o funcionamento dos mecanismos de tutela do regime ao demonstrar:",
        [
            "O desinteresse completo da população brasileira em comparecer às urnas para votar nas eleições municipais convocadas na mesma data.",
            "A renúncia voluntária de todos os líderes de partidos de oposição que apoiaram a realização de plebiscitos na América Latina.",
            "A pressão coercitiva do governo militar sobre a bancada governista (PDS), que esvaziou a votação para impedir a realização de eleições diretas.",
            "A aprovação por unanimidade da convocação de generais aposentados para comandar os ministérios civis da capital federal.",
            "A exigência de que todos os deputados votassem secretamente contra a constituição sob fiscalização de embaixadores britânicos."
        ],
        "C",
        "- **Etapa 1:** Analisar o contexto histórico da votação da emenda das 'Diretas Já' sob estado de emergência militar em Brasília.\n- **Etapa 2:** Observar o cálculo político do regime Figueiredo: deputados do PDS ausentaram-se da sessão para que a proposta não atingisse os dois terços necessários.\n- **Etapa 3:** Reconhecer que a derrota das diretas empurrou a transição para o Colégio Eleitoral indireto de janeiro de 1985, consagrando a vitória de Tancredo Neves."
    ),
    # q50 - Gab D
    (
        "EM13CHS503",
        "A importância histórica das canções de protesto durante os anos de chumbo da ditadura militar brasileira residiu em sua capacidade de:",
        [
            "Exaltar os tratados de aliança militar assinados com as Forças Armadas norte-americanas durante a Segunda Guerra Mundial.",
            "Incentivar os jovens conscritos a prestarem juramento público de lealdade cega aos comandantes das bases navais do Prata.",
            "Defender o fechamento das livrarias públicas municipais para economizar recursos fiscais durante o milagre econômico.",
            "Constituir espaços de resistência simbólica e coesão cívica, mantendo viva a crítica social em meio à censura generalizada.",
            "Apoiar as diretrizes educacionais tecnocráticas formuladas por comissões de generais nomeadas pelo Ministério da Guerra."
        ],
        "D",
        "- **Etapa 1:** Compreender a dimensão política da cultura durante o regime autoritário de 1964 a 1985.\n- **Etapa 2:** Analisar a MPB e os festivais da canção como espaços substitutivos de manifestação democrática proibida nas ruas e parlamentos.\n- **Etapa 3:** Concluir que a arte serviu de trincheira contra o silenciamento cívico, preservando a esperança democrática para as gerações futuras."
    ),
    # q51 - Gab E
    (
        "EM13CHS602",
        "O processo de abertura política negociada no Cone Sul evidenciou que a transição democrática brasileira distinguiu-se da argentina porque:",
        [
            "No Brasil todos os torturadores foram imediatamente julgados e fuzilados, enquanto a Argentina concedeu medalhas de ouro aos militares.",
            "A Argentina fechou suas faculdades de direito, enquanto o Brasil adotou o parlamentarismo com a aprovação de constituições comunistas.",
            "O Brasil manteve a soberania de suas fronteiras fluviais, enquanto a Argentina dividiu o território do pampa com diplomatas da Suíça.",
            "Na Argentina a transição foi conduzida pacificamente por generais no poder, enquanto no Brasil uma revolução armada camponesa tomou Brasília.",
            "Na Argentina a derrota nas Malvinas forçou o julgamento histórico dos comandantes da junta, enquanto no Brasil a transição foi tutelada pelo alto comando sem julgamentos."
        ],
        "E",
        "- **Etapa 1:** Comparar os desfechos das ditaduras vizinhas na década de 1980.\n- **Etapa 2:** Analisar a Argentina: desmoralização militar, Julgamento das Juntas (1985) e condenação de Videla e generais.\n- **Etapa 3:** Observar o Brasil: transição conciliada pelo alto, preservação da Lei de Anistia e ausência de reformas estruturais nas forças de segurança."
    ),
    # q52 - Gab A
    (
        "EM13CHS501",
        "A atuação dos grupos guerrilheiros armados urbanos e rurais no Brasil durante a ditadura militar (1968–1974) é interpretada pela historiografia crítica como:",
        [
            "Uma resposta armada radicalizada perante o fechamento total dos canais democráticos com o AI-5, embora desprovida de apoio de massas populares.",
            "Um plano conspiratório planejado por diplomatas do governo norte-americano para forçar o Brasil a comprar armas da marinha de guerra inglesa.",
            "Um motim militar organizado por oficiais generais da Aeronáutica para impedir a posse de ministros civis no Palácio do Catete.",
            "Uma manifestação pacífica de estudantes secundaristas que pretendiam apenas realizar apresentações de teatro em praças centrais.",
            "Uma aliança política formal com os barões do café paulistas voltada a restaurar o regime eleitoral da Primeira República."
        ],
        "A",
        "- **Etapa 1:** Contextualizar a opção pela luta armada após o esgotamento das vias pacíficas imposto pela decretação do AI-5 em dezembro de 1968.\n- **Etapa 2:** Analisar o isolamento estratégico: guerrilhas como ALN, VPR e MR-8 enfrentaram o gigantesco aparato repressivo sem base social proletária ampla.\n- **Etapa 3:** Concluir que a repressão desarticulou militarmente as organizações clandestinas através do terrorismo de Estado e da tortura sistemática."
    ),
    # q53 - Gab B
    (
        "EM13CHS603",
        "A Doutrina de Segurança Nacional legitimou o controle burocrático e a intervenção do Estado sobre a sociedade civil ao consagrar o binômio:",
        [
            "'Justiça e Liberdade', priorizando a ampla autonomia dos movimentos operários e a igualdade econômica perfeita.",
            "'Segurança e Desenvolvimento', subordinando o crescimento econômico e as liberdades individuais à razão de segurança do Estado.",
            "'Religião e Monarquia', restabelecendo os privilégios nobiliárquicos das ordens católicas e o padroado imperial régio.",
            "'Comércio Livre e Desarmamento', exigindo a extinção de todas as polícias estaduais e a anulação de tarifas de portos.",
            "'Cidadania e Soberania Comunal', transferindo o comando dos municípios para conselhos de trabalhadores do campo."
        ],
        "B",
        "- **Etapa 1:** Analisar os fundamentos conceituais desenvolvidos pelo general Golbery do Couto e Silva em 'Geopolítica do Brasil'.\n- **Etapa 2:** Compreender a articulação: o 'desenvolvimento' capitalista acelerado era visto como meio indispensável para prover a 'segurança' militar contra a subversão.\n- **Etapa 3:** Concluir que esse paradigma subordinou os direitos civis e políticos à lógica tecnocrática e militar de preservação da ordem autoritária."
    ),
    # q54 - Gab C
    (
        "EM13CHS501",
        "A destruição física de opositores durante a ditadura militar argentina caracterizou-se pelo funcionamento de centros clandestinos de detenção (CCDs), entre os quais a ESMA, definidos como:",
        [
            "Hospitais de campanha militares construídos para acolher voluntários que serviam nas frotas marítimas mercantes.",
            "Escolas técnicas de carpintaria e marcenaria abertas a todos os jovens operários que desejassem trabalhar nas ferrovias.",
            "Espaços concentracionários clandestinos onde cidadãos sequestrados eram torturados, desumanizados e executados fora de qualquer registro legal.",
            "Embaixadas diplomáticas neutras coordenadas pela Cruz Vermelha Internacional de Genebra para expedir passaportes de asilo.",
            "Academias de oficiais da Marinha de Guerra que mantinham bibliotecas públicas abertas para consulta de obras clássicas."
        ],
        "C",
        "- **Etapa 1:** Mapear a rede de centros clandestinos instalados pela junta militar argentina durante a repressão.\n- **Etapa 2:** Analisar o funcionamento da ESMA (Escola de Mecânica da Armada): por onde passaram mais de cinco mil pessoas, a maioria exterminada nos voos da morte.\n- **Etapa 3:** Reconhecer que esses centros operavam como vórtices do terrorismo de Estado, estruturados para apagar vestígios de crimes contra a humanidade."
    ),
    # q55 - Gab D
    (
        "EM13CHS603",
        "O sequestro do embaixador norte-americano Charles Elbrick em setembro de 1969, executado conjuntamente pela ALN e pelo MR-8, teve como impacto imediato:",
        [
            "A renúncia sumária da Junta Militar e o restabelecimento imediato de eleições parlamentares democráticas no país.",
            "A declaração de guerra dos Estados Unidos contra o Brasil com o desembarque de tropas de fuzileiros navais em Santos.",
            "A libertação de quinze presos políticos trocados pelo diplomata e o consequente endurecimento do aparato repressivo com a decretação da pena de morte.",
            "A dissolução do Exército nacional regular para entregar a guarda de fronteiras a sindicatos operários metalúrgicos.",
            "O confisco de todas as empresas automobilísticas alemãs para transferi-las aos seringais extrativistas da Amazônia."
        ],
        "D",
        "- **Etapa 1:** Analisar a ação de guerrilha urbana mais espetacular do período da ditadura militar brasileira.\n- **Etapa 2:** Observar o desfecho: a Junta Militar cedeu às exigências, divulgou o manifesto guerrilheiro no rádio e libertou os prisioneiros políticos banidos para o México.\n- **Etapa 3:** Concluir que a vitória pontual da guerrilha desencadeou uma reação repressiva avassaladora, institucionalizando o banimento e a pena de morte no Código Penal Militar."
    ),
    # q56 - Gab E
    (
        "EM13CHS102",
        "A política indigenista do regime militar brasileiro para a Amazônia, sintetizada na atuação da FUNAI e na expansão rodoviária, provocou:",
        [
            "A demarcação pacífica e imediata de cem por cento de todas as terras ancestrais indígenas com títulos emitidos pela corte.",
            "A entrega da chefia do Ministério da Justiça a lideranças tribais eleitas por aclamação em assembleias de floresta.",
            "O cancelamento definitivo de todas as concessões de mineração concedidas a conglomerados financeiros internacionais.",
            "A proibição do tráfego de carretas e tratores em estradas estaduais situadas ao longo da bacia do rio Madeira.",
            "O genocídio sistemático de etnias inteiras de povos originários da floresta, desterritorialização forçada e contaminação em massa por epidemias."
        ],
        "E",
        "- **Etapa 1:** Examinar o relatório da Comissão Nacional da Verdade sobre as violações aos povos indígenas (mais de 8 mil indígenas mortos sob a ditadura).\n- **Etapa 2:** Analisar as frentes de atração forçada: a construção da Transamazônica e da Perimetral Norte atropelou territórios sagrados com massacres e doenças.\n- **Etapa 3:** Reconhecer que a lógica militar de colonização e integração geopolítica considerava os povos originários como meros 'obstáculos' ao progresso nacional."
    ),
    # q57 - Gab A
    (
        "EM13CHS605",
        "Nos anos mais duros do regime autoritário brasileiro, a mobilização das Comissões de Justiça e Paz vinculadas à Igreja Católica destacou-se por:",
        [
            "Documentar prisões ilegais, prestar assistência jurídica a perseguidos políticos e denunciar abusos aos organismos internacionais.",
            "Apoiar o fechamento de jornais sindicais operários para incentivar os trabalhadores a frequentarem sermões litúrgicos em templos.",
            "Financiar a compra de canhões pesados para os batalhões de artilharia do exército em retribuição a doações financeiras governamentais.",
            "Exigir que todos os estudantes secundaristas realizassem trabalhos voluntários na lavoura cafeeira do interior paulista.",
            "Recomendar aos operários industriais que não participassem de greves ou manifestações para preservar a paz cívica das fábricas."
        ],
        "A",
        "- **Etapa 1:** Compreender a atuação da Igreja progressista inspirada pelo Concílio Vaticano II e pelas conferências episcopais de Medellín e Puebla.\n- **Etapa 2:** Analisar a liderança de juristas e clérigos na Comissão de Justiça e Paz de São Paulo (coordenada pelo cardeal Dom Paulo Evaristo Arns).\n- **Etapa 3:** Concluir que a documentação meticulosa dos crimes cometidos nos calabouços da ditadura permitiu o resgate da memória e o combate jurídico à impunidade."
    ),
    # q58 - Gab B
    (
        "EM13CHS603",
        "Ao examinar a atuação da imprensa na transição democrática brasileira dos anos 1980, constata-se que a adesão dos grandes jornais à campanha das Diretas Já ocorreu porque:",
        [
            "O comando militar da Aeronáutica ameaçou fechar as redações caso os periódicos não apoiassem a emenda Dante de Oliveira.",
            "A pressão irresistível das massas populares nas ruas e a falência do modelo econômico militar forçaram a mídia a se alinhar ao anseio democrático.",
            "Os proprietários dos veículos de comunicação haviam assinado tratados secretos com o governo comunista da União Soviética.",
            "As companhias de televisão foram compradas por sindicatos operários do ABC paulista com recursos de fundos de greve.",
            "A Constituição de 1967 exigia a cobertura obrigatória e favorável de todos os comícios convocados por parlamentares oposicionistas."
        ],
        "B",
        "- **Etapa 1:** Analisar o comportamento inicial da grande mídia brasileira (como a TV Globo), que no início ignorou o comício da Praça da Sé tratando-o como 'festa cívica'.\n- **Etapa 2:** Observar a virada conjuntural: a dimensão colossal da mobilização social e a dissidência de frações empresariais tornaram insustentável o boicote midiático.\n- **Etapa 3:** Reconhecer que a cobertura tardia das Diretas Já refletiu o pragmatismo das empresas jornalísticas para preservar sua legitimidade pública na nova ordem."
    ),
    # q59 - Gab C
    (
        "EM13CHS501",
        "Em síntese, o fenômeno do terrorismo de Estado praticado pelas ditaduras do Cone Sul diferenciou-se da violência estatal comum porque:",
        [
            "Limitou-se exclusivamente à aplicação de multas pecuniárias aos pequenos agricultores que não cultivassem arroz e trigo.",
            "Foi fiscalizado integralmente por uma comissão internacional de magistrados eleita democraticamente na Sociedade das Nações.",
            "Transformou a violência clandestina, a tortura, a execução sumária e a ocultação de cadáveres em políticas deliberadas de Estado.",
            "Ocorreu sem a participação de generais das Forças Armadas, sendo planejado unicamente por diplomatas ingleses e franceses.",
            "Desapareceu voluntariamente após a assinatura de tratados de cooperação agrícola entre criadores de gado do pampa."
        ],
        "C",
        "- **Etapa 1:** Sintetizar o conceito de terrorismo de Estado na teoria política e historiográfica contemporânea.\n- **Etapa 2:** Analisar a perversão institucional: o Estado, detentor do monopólio legítimo da força para proteger a cidadania, utilizou a máquina pública para sequestrar, torturar e assassinar cidadãos desarmados.\n- **Etapa 3:** Concluir que a desarticulação do Estado de Direito e a barbárie sistêmica deixaram marcas históricas que exigem políticas ativas de memória, verdade e justiça."
    ),
    # q60 - Gab D
    (
        "EM13CHS603",
        "O legado autoritário da ditadura militar brasileira na segurança pública contemporânea manifesta-se prioritariamente em:",
        [
            "A extinção total das forças policiais militares em favor de guardas municipais desarmadas eleitas por voto comunitário.",
            "A proibição definitiva da utilização de algemas e viaturas policiais no patrulhamento rotineiro das capitais do país.",
            "A concordância pacífica de juízes e promotores em entregar a custódia das prisões estaduais a cooperativas de ex-detentos.",
            "A permanência da militarização da polícia, da cultura da violência estatal contra populações periféricas e da dificuldade de responsabilização de agentes públicos.",
            "A outorga do controle das fronteiras terrestres nacionais a diplomatas de carreira vinculados à corte soberana de Haia."
        ],
        "D",
        "- **Etapa 1:** Analisar a transição tutelada brasileira: a Constituição de 1988 manteve as Polícias Militares como forças auxiliares do Exército (artigo 144).\n- **Etapa 2:** Identificar a persistência da Doutrina de Segurança Nacional: a lógica do 'inimigo interno' foi transposta para as periferias urbanas contra as populações negras e pobres.\n- **Etapa 3:** Concluir que a sobrevivência do entulho autoritário nas polícias contemporâneas evidencia o caráter incompleto da desmilitarização do Estado brasileiro."
    ),
]

def validar_e_gerar():
    todas = basicas + intermediarias + dificeis
    print(f"Total de questões: {len(todas)}")
    assert len(todas) == 60, f"Esperado 60 questões, obtido {len(todas)}"
    
    gabs = [q[3] for q in todas]
    contagem = Counter(gabs)
    print(f"Contagem de gabaritos: {contagem}")
    assert contagem == {'E': 12, 'A': 12, 'B': 12, 'C': 12, 'D': 12}, f"Distribuição incorreta: {contagem}"
    
    max_streak = 1
    curr = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            curr += 1
            if curr > max_streak:
                max_streak = curr
        else:
            curr = 1
    print(f"Maior repetição consecutiva: {max_streak}")
    assert max_streak <= 3, f"Streak excessivo: {max_streak}"
    
    # Palavras proibidas
    pedantes = [
        r"\bprerrogativa\w*\b", r"\bintrínsec[oa]s?\b", r"\bprescind\w*\b",
        r"\bsubjacente\w*\b", r"\befêmer[oa]s?\b", r"\bsupracitad[oa]s?\b",
        r"\bdestarte\b", r"\bprecípu[oa]s?\b", r"\bconsubstancia\w*\b",
        r"\bdepreende-se\b", r"\bassertiva\b", r"\bmormente\b",
        r"\bno\s+tocante\s+a\b", r"\bdirimir\b", r"\benseja\w*\b",
        r"\bauferir\b", r"\bhegemônic\w*\b", r"\bmitigar\b",
        r"\bfomentar\b", r"\bepistemológic\w*\b"
    ]
    
    for idx, q in enumerate(todas, 1):
        texto_q = q[1] + " " + " ".join(q[2]) + " " + q[4]
        for p in pedantes:
            m = re.search(p, texto_q, re.IGNORECASE)
            if m:
                print(f"ERRO: Palavra pedante detectada na Questão {idx}: '{m.group(0)}'")
                sys.exit(1)
        if "$" in texto_q or "R$" in texto_q:
            print(f"ERRO: Cifrão detectado na Questão {idx}!")
            sys.exit(1)

    # Montar Markdown
    linhas = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "A Doutrina de Segurança Nacional e o Contexto da Guerra Fria na América Latina; O Golpe Civil-Militar de 1964 no Brasil: Atos Institucionais, Fechamento Político e o AI-5 (1968); O Terrorismo de Estado: Censura Prévia, Prisões Clandestinas, Tortura Sistemática e Assassinatos Políticos (DOI-CODI); As Ditaduras Militares no Cone Sul: O Golpe Sangrento contra Allende no Chile (Pinochet, 1973), A Ditadura Argentina (Videla, 30 Mil Desaparecidos e as Mães da Praça de Maio) e a Ditadura Uruguaia; A Operação Condor: Ação Clandestina Coordenada de Repressão Internacional."',
        'ebook_fonte: "em-his-c10-autoritarismo-ditaduras-civis-militares-cone-sul.md"',
        'habilidades: "EM13CHS102, EM13CHS501, EM13CHS503, EM13CHS602, EM13CHS603, EM13CHS605"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — Autoritarismo e Terror de Estado: As Ditaduras Civis-Militares no Brasil e no Cone Sul",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    letras = ["a", "b", "c", "d", "e"]
    
    for i in range(20):
        hab, enunc, alts, gab, resol = basicas[i]
        q_num = i + 1
        linhas.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->")
        linhas.append(f"### Questão {q_num}")
        linhas.append(enunc)
        linhas.append("")
        for j, alt in enumerate(alts):
            linhas.append(f"{letras[j]}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab}")
        linhas.append(f"**Resolução:** {resol}")
        linhas.append("")

    linhas.append("## Nível Intermediário (Questões 21-40)")
    linhas.append("")
    for i in range(20):
        hab, enunc, alts, gab, resol = intermediarias[i]
        q_num = i + 21
        linhas.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->")
        linhas.append(f"### Questão {q_num}")
        linhas.append(enunc)
        linhas.append("")
        for j, alt in enumerate(alts):
            linhas.append(f"{letras[j]}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab}")
        linhas.append(f"**Resolução:** {resol}")
        linhas.append("")

    linhas.append("## Nível Difícil (Questões 41-60)")
    linhas.append("")
    for i in range(20):
        hab, enunc, alts, gab, resol = dificeis[i]
        q_num = i + 41
        linhas.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->")
        linhas.append(f"### Questão {q_num}")
        linhas.append(enunc)
        linhas.append("")
        for j, alt in enumerate(alts):
            linhas.append(f"{letras[j]}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab}")
        linhas.append(f"**Resolução Detalhada:**")
        linhas.append(resol)
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("- AARÃO REIS FILHO, Daniel. **Ditadura e Democracia no Brasil: do golpe de 1964 à Constituição de 1988**. Rio de Janeiro: Zahar, 2014.")
    linhas.append("- AGAMBEN, Giorgio. **Estado de Exceção**. Tradução de Iraci D. Poleti. São Paulo: Boitempo, 2004.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- BRASIL. Presidência da República. **Relatório da Comissão Nacional da Verdade**. Brasília: CNV, 2014. 3 v.")
    linhas.append("- DREIFUSS, René Armand. **1964: A Conquista do Estado - ação política, poder e golpe de classe**. Petrópolis: Vozes, 1981.")
    linhas.append("- FICO, Carlos. **O Golpe de 1964: momentos decisivos**. Rio de Janeiro: Editora FGV, 2014.")
    linhas.append("- GASPARI, Elio. **A Ditadura Envergonhada**. São Paulo: Companhia das Letras, 2002.")
    linhas.append("- GASPARI, Elio. **A Ditadura Escancarada**. São Paulo: Companhia das Letras, 2002.")
    linhas.append("- SKIDMORE, Thomas. **Brasil: de Castelo a Tancredo (1964–1985)**. 7. ed. Rio de Janeiro: Paz e Terra, 1988.")
    linhas.append("")

    conteudo_md = "\n".join(linhas)
    
    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"Rascunho gravado em: {arquivo_temporario}")
    
    # Executar o validador oficial
    print("Executando validador oficial...")
    cmd = [sys.executable, os.path.join(dir_base, "validador_educamob.py"), arquivo_temporario, caminho_final]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
        
    if res.returncode == 0:
        print("Sucesso absoluto! Capítulo 10 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

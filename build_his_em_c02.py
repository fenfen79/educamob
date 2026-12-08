# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 02
Objeto: A Sacralização do Poder Político ao Longo da História: Do Antigo Oriente Próximo ao Direito Divino Feudal
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-02-poder-teocratico-sagrado-oriente-medievo/ebooks/em-his-c02-poder-teocratico-sagrado-oriente-medievo-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-02-poder-teocratico-sagrado-oriente-medievo\ebooks\em-his-c02-poder-teocratico-sagrado-oriente-medievo-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c02.md")

slug_objeto = "a-sacralizacao-do-poder-politico-ao-longo-da-historia"

# 20 Básicas (q01-q20)
# Gabaritos: B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A
basicas = [
    # q01 - Gab B
    (
        "EM13CHS102",
        "Por qual razão as primeiras civilizações fluviais do Nilo e da Mesopotâmia são associadas ao Modo de Produção Asiático?",
        [
            "Pela distribuição de terras exclusivamente para empresas privadas estrangeiras do comércio marítimo.",
            "Pela necessidade de coordenar obras hidráulicas por um Estado que cobrava tributos e trabalho compulsório.",
            "Pelo cultivo cooperativo de trigo conduzido por sindicatos rurais autônomos e sem intervenção governamental.",
            "Pelo abandono precoce da agricultura em favor da criação nômade de rebanhos nas estepes do deserto.",
            "Pela ausência de qualquer forma de cobrança fiscal ou controle centralizado de estoques de grãos."
        ],
        "B",
        "A construção de diques e canais exigia coordenação centralizada, gerando tributação e corveia estatal sobre aldeias."
    ),
    # q02 - Gab C
    (
        "EM13CHS104",
        "No Antigo Egito, como a sociedade concebia a figura política e religiosa do faraó?",
        [
            "Como um chefe militar eleito temporariamente pelos camponeses para negociar os preços das colheitas.",
            "Como um juiz leigo subordinado aos decretos de uma assembleia popular eleita por sorteio anual.",
            "Como uma divindade viva na Terra, encarnação de Hórus, encarregado de preservar o equilíbrio do cosmos.",
            "Como um comerciante estrangeiro encarregado de recolher taxas portuárias em nome dos templos gregos.",
            "Como um sacerdote mortal sem autoridade sobre os exércitos ou sobre as obras públicas do Nilo."
        ],
        "C",
        "O faraó era venerado como deus vivo encarnado (Hórus em vida e Osíris após a morte), mantenedor da ordem cósmica."
    ),
    # q03 - Gab D
    (
        "EM13CHS603",
        "Qual era o significado do princípio ético e cosmológico de Ma'at no sistema político do Antigo Egito?",
        [
            "A obrigatoriedade de que todos os cidadãos prestassem juramento de vassalagem a príncipes estrangeiros.",
            "A criação de um parlamento representativo formado por artesãos especializados na tecelagem do linho.",
            "O pagamento anual de moedas de prata aos soldados que vigiassem as fronteiras da Núbia profunda.",
            "A manutenção da ordem cósmica, da justiça, da verdade e da regularidade das cheias benfazejas do Nilo.",
            "A partilha idêntica dos palácios governamentais entre as famílias dos escribas do Baixo Egito."
        ],
        "D",
        "Ma'at designava o princípio de harmonia cósmica e justiça que o faraó tinha o dever sagrado de manter contra o caos."
    ),
    # q04 - Gab E
    (
        "EM13CHS102",
        "Como os soberanos kushitas da XXV Dinastia (conhecidos como Faraós Negros) legitimaram seu governo no Egito?",
        [
            "Destruíram as pirâmides e proibiram o culto tradicional ao deus Amon em todo o vale nilótico.",
            "Imposeram a religião cristã copta e fecharam as escolas de escribas em Tebas e Mênfis.",
            "Subordinaram o vale do Nilo às leis consuetudinárias dos povos caçadores das florestas equatoriais.",
            "Transferiram a capital governamental para Cartago e venderam os templos para comerciantes fenícios.",
            "Apresentaram-se como restauradores devotos dos cultos tradicionais egípcios e da ordem sagrada de Ma'at."
        ],
        "E",
        "Os reis de Kush governaram o Egito reafirmando a devoção a Amon e restaurando templos sob a tradição sagrada nilótica."
    ),
    # q05 - Gab A
    (
        "EM13CHS104",
        "Diferentemente do faraó egípcio, qual era o papel atribuído ao soberano nas cidades-Estados da Mesopotâmia?",
        [
            "Atuava como vigário e servidor terreno das divindades protetoras, sem ser considerado um deus encarnado.",
            "Governava como monarca constitucional obrigado a seguir os pareceres de um parlamento operário.",
            "Exercia mandatos de seis meses renováveis caso as cheias do Eufrates fossem aprovadas pelo povo.",
            "Vivia confinado em santuários oraculares sem poder interferir na condução de guerras territoriais.",
            "Tinha autoridade limitada à presidência dos jogos esportivos realizados nos anfiteatros da Babilônia."
        ],
        "A",
        "Na Mesopotâmia, o monarca era o patesi ou vigário dos deuses, governando em nome das divindades, mas de natureza mortal."
    ),
    # q06 - Gab B
    (
        "EM13CHS603",
        "Qual simbolismo político-religioso está representado no topo da estela de diorito do Código de Hamurabi?",
        [
            "A coroação de escribas leigos por uma comissão de camponeses livres reunidos na praça da cidade.",
            "O rei Hamurabi recebendo pessoalmente as leis das mãos do deus Shamash, divindade solar da justiça.",
            "O julgamento militar de chefes assírios capturados pelas tropas da cavalaria do império babilônico.",
            "A assinatura de um tratado comercial internacional entre mercadores persas e sacerdotes do templo.",
            "A destruição de ferramentas agrícolas que não atendessem aos padrões estatais de irrigação."
        ],
        "B",
        "A imagem de Hamurabi diante de Shamash confere origem divina à lei, sacralizando a obediência às ordens do código."
    ),
    # q07 - Gab C
    (
        "EM13CHS102",
        "Como a obra A Cidade de Deus, escrita por Santo Agostinho, concebia a origem do Estado político terreno?",
        [
            "Como uma invenção perfeita da razão humana orientada à partilha voluntária dos bens da natureza.",
            "Como a realização suprema e definitiva do Reino Celestial na história visível das nações pagãs.",
            "Como uma necessidade temporal decorrente do pecado original para conter a violência dos homens.",
            "Como um pacto comercial celebrado entre imperadores romanos e generais bárbaros para dividir impostos.",
            "Como um modelo parlamentar inspirado nas instituições republicanas e democráticas de Atenas."
        ],
        "C",
        "Para Santo Agostinho, o Estado terreno é consequência da queda humana, instituído por Deus para impor a paz temporal."
    ),
    # q08 - Gab D
    (
        "EM13CHS603",
        "O que sustentava a corrente do Agostinianismo Político difundida pela Igreja durante a Idade Média?",
        [
            "A total independência das monarquias em relação a qualquer orientação moral ou dogmática do papado.",
            "A obrigação de que os governantes laicos confiscassem as terras dos mosteiros para pagar soldados.",
            "A extinção definitiva dos tribunais eclesiásticos e a nomeação de juízes populares nas cidades feudais.",
            "A subordinação do poder temporal dos reis à autoridade espiritual superior da Igreja e do pontífice.",
            "A proibição do batismo cristão para nobres que participassem de guerras contra invasores vikings."
        ],
        "D",
        "O Agostinianismo Político afirmava que o poder régio secular deve submeter-se à orientação espiritual do Papa."
    ),
    # q09 - Gab E
    (
        "EM13CHS104",
        "Qual inovação teórica São Tomás de Aquino introduziu no debate sobre a autoridade política no século XIII?",
        [
            "Defendeu que qualquer rebelde armado tinha autorização divina para assassinar governantes injustos.",
            "Afirmou que os camponeses deveriam escolher os bispos por votação direta nos adros das catedrais.",
            "Eliminou a necessidade de leis escritas ao delegar todas as sentenças civis à intuição dos juízes.",
            "Restringiu a fundação das cidades aos cavaleiros que comprovassem descendência dos imperadores romanos.",
            "Revalorizou a política como atividade natural voltada ao bem comum, baseada na razão e na lei divina."
        ],
        "E",
        "Inspirado em Aristóteles, Tomás de Aquino viu na sociedade e no Estado exigências da natureza humana orientadas ao bem comum."
    ),
    # q10 - Gab A
    (
        "EM13CHS603",
        "Em seu estudo Os Reis Taumaturgos, qual crença régia medieval foi investigada pelo historiador Marc Bloch?",
        [
            "A crença de que reis franceses e ingleses ungidos com óleo santo podiam curar doentes pelo toque das mãos.",
            "A tese de que monarcas medievais deviam trabalhar na agricultura durante a colheita anual do trigo.",
            "A convicção popular de que imperadores do Sacro Império eram imortais e não precisavam de sepultura.",
            "A suposição de que os nobres podiam prever eclipses solares mediante a leitura das entranhas de aves.",
            "O dogma de que os cavaleiros feudais não sofriam ferimentos em batalhas travadas contra hereges."
        ],
        "A",
        "Marc Bloch analisou o toque régio de cura da escrófula, ritual que consagrava a sacralidade quase sacerdotal do rei."
    ),
    # q11 - Gab B
    (
        "EM13CHS102",
        "Na formulação ideológica da sociedade feudal tripartida, qual grupo era designado como oratores?",
        [
            "Os camponeses servos obrigados a cultivar as terras senhoriais e pagar o tributo da talha.",
            "O clero regular e secular encarregado de orar pela salvação e interceder a Deus por toda a sociedade.",
            "Os artesãos urbanos dedicados à produção de armaduras e ferraduras para as tropas de cavalaria.",
            "Os mercadores ambulantes que compravam especiarias e tecidos de seda no mar Mediterrâneo.",
            "Os nobres guerreiros que patrulhavam as fronteiras do feudo armados com lanças e espadas."
        ],
        "B",
        "Os oratores constituíam a ordem sacerdotal e clerical encarregada das orações e da condução espiritual da cristandade."
    ),
    # q12 - Gab C
    (
        "EM13CHS104",
        "Qual função social e sagrada era atribuída aos bellatores no esquema das três ordens do feudalismo?",
        [
            "Administrar o comércio de grãos e construir embarcações para a exploração de rios navegáveis.",
            "Realizar a cobrança dos dízimos e presidir as cerimônias de consagração dos novos bispos.",
            "Garantir a defesa armada da comunidade cristã e a proteção dos templos e dos lavradores.",
            "Copiar manuscritos antigos em latim nas salas dos mosteiros da ordem beneditina rural.",
            "Organizar greves de fome para reivindicar a redução das obrigações servis pagas aos castelos."
        ],
        "C",
        "Os bellatores (a nobreza guerreira) deviam proteger com as armas as ordens eclesiástica e camponesa."
    ),
    # q13 - Gab D
    (
        "EM13CHS102",
        "Qual papel recaía sobre a imensa maioria dos laboratores na estrutura da cristandade feudal medieval?",
        [
            "Comandar as forças de infantaria em campanhas marítimas nos portos do mar Báltico.",
            "Elaborar os tratados de teologia ensinados nas faculdades de Direito e Filosofia de Paris.",
            "Eleger os abades dos grandes conventos mediante voto secreto depositado no altar-mor.",
            "Produzir o sustento material da sociedade através do trabalho servil na terra senhorial.",
            "Viajar como embaixadores plenipotenciários para negociar alianças com governantes do Oriente."
        ],
        "D",
        "Os laboratores (servos e camponeses) sustentavam materialmente com seu labor as duas ordens privilegiadas superiores."
    ),
    # q14 - Gab E
    (
        "EM13CHS603",
        "Em que consistia o conflito histórico conhecido como a Querela das Investiduras no século XI?",
        [
            "Na disputa entre tecelões e padeiros pelo controle das corporações de ofício na cidade de Flandres.",
            "No embate naval entre navios venezianos e piratas sarracenos pelo comércio de vinhos no mar Adriático.",
            "Na luta de camponeses alemães contra o pagamento obrigatório da taxa de corveia nas pontes de pedra.",
            "Na divergência entre franciscanos e dominicanos sobre a tradução dos textos bíblicos para línguas locais.",
            "No conflito entre o Papa e o Sacro Imperador pelo direito de nomear e consagrar bispos com terras."
        ],
        "E",
        "A Querela das Investiduras envolveu o direito secular do imperador de investir bispos versus a primazia papal autônoma."
    ),
    # q15 - Gab A
    (
        "EM13CHS102",
        "Por qual razão a prática da investidura leiga de bispos pelo imperador germânico era condenada pela Igreja?",
        [
            "Porque era considerada simonia, submetendo o ofício religioso sagrado a interesses territoriais laicos.",
            "Porque reduzia a arrecadação de moedas de prata destinadas à conservação dos muros da cidade de Roma.",
            "Porque impedia que nobres alemães servissem como soldados de cavalaria nas expedições militares.",
            "Porque obrigava todos os párocos da Europa Central a abandonarem suas famílias e residências rurais.",
            "Porque proibia a realização de missas em língua latina nas capelas pertencentes a condes e duques."
        ],
        "A",
        "A reforma de Gregório VII considerava a investidura feita por leigos um pecado de simonia e ingerência mundana."
    ),
    # q16 - Gab B
    (
        "EM13CHS603",
        "Qual tese revolucionária foi proclamada pelo papa Gregório VII no documento Dictatus Papae de 1075?",
        [
            "Que o bispo de Roma devia obedecer prontamente aos decretos editados pelos conselhos de reis bárbaros.",
            "Que o pontífice romano detinha autoridade universal, podendo inclusive depor imperadores seculares.",
            "Que todos os bens das paróquias deveriam ser leiloados para pagar as dívidas das famílias nobres.",
            "Que os governantes germânicos tinham permissão divina para criar novas dioceses sem autorização papal.",
            "Que o casamento de padres e a venda de relíquias religiosas constituíam virtudes cívicas louváveis."
        ],
        "B",
        "O Dictatus Papae afirmou a supremacia papal, incluindo o direito de depor soberanos iníquos e desobrigar vassalos."
    ),
    # q17 - Gab C
    (
        "EM13CHS104",
        "O que significou historicamente o episódio da Penitência de Canossa vivenciado por Henrique IV em 1077?",
        [
            "A vitória militar definitiva do imperador, que forçou o papa a coroá-lo rei de toda a península Itálica.",
            "A abdicação voluntária do trono imperial e a entrada do monarca como noviço em um mosteiro franciscano.",
            "A humilhação pública do governante laico para obter o perdão papal e revogar sua excomunhão política.",
            "A assinatura de uma constituição democrática que aboliu a servidão dos camponeses da Renânia.",
            "O rompimento definitivo da Alemanha com o cristianismo e o retorno ao culto das divindades pagãs."
        ],
        "C",
        "Henrique IV teve de humilhar-se descalço na neve de Canossa para suspender a excomunhão e manter sua coroa."
    ),
    # q18 - Gab D
    (
        "EM13CHS603",
        "Qual solução jurídica e institucional foi estabelecida pela Concordata de Worms celebrada em 1122?",
        [
            "A transferência da sede do papado romano para a cidade de Berlim sob a proteção do exército imperial.",
            "A extinção do Sacro Império Romano-Germânico e sua divisão imediata em pequenas repúblicas comunais.",
            "A entrega de todo o poder executivo europeu a um colégio de bispos eleitos anualmente por mercadores.",
            "A separação entre investidura espiritual (conduzida pelo clero) e investidura temporal (feita pelo imperador).",
            "A proibição de que membros da nobreza feudal ocupassem cargos de abades em qualquer mosteiro cristão."
        ],
        "D",
        "A Concordata de Worms distinguiu os símbolos sagrados (anel e báculo) da concessão dos feudos materiais (cetro)."
    ),
    # q19 - Gab E
    (
        "EM13CHS102",
        "De acordo com a historiografia de Georges Duby, qual era a função ideológica central da teoria das Três Ordens?",
        [
            "Incentivar os servos a ingressarem nas universidades para aprenderem Direito Canônico e Teologia Escolástica.",
            "Promover a igualdade salarial entre trabalhadores do campo e nobres dedicados às competições de torneio.",
            "Substituir os exércitos de cavaleiros por milícias voluntárias formadas por camponeses e mendigos urbanos.",
            "Garantir a divisão equitativa das terras de cultivo entre todas as famílias que morassem no domínio senhorial.",
            "Justificar a desigualdade e a exploração feudal como expressão de uma ordem divina harmônica e imutável."
        ],
        "E",
        "A teoria das três ordens naturalizava a hierarquia social, apresentando a servidão como parte da harmonia divina."
    ),
    # q20 - Gab A
    (
        "EM13CHS104",
        "Como a distinção entre espiritual e temporal inaugurada em Worms impactou a evolução do Estado no Ocidente?",
        [
            "Abriu caminho para a futura autonomia secular da política, delimitando os âmbitos da fé e do poder estatal.",
            "Provocou a unificação imediata de todos os reinos europeus em um único império teocrático permanente.",
            "Eliminou a influência cultural da Igreja Católica em assuntos de moralidade e família na Idade Moderna.",
            "Impediu que reis e príncipes cobrassem quaisquer taxas sobre o transporte de produtos em seus territórios.",
            "Determinou que o papa exerceria o comando militar direto sobre as tropas de todas as nações ocidentais."
        ],
        "A",
        "Ao separar spiritualia de temporalia, Worms lançou as bases institucionais para a laicização gradual da soberania."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B
intermediarias = [
    # q21 - Gab C
    (
        "EM13CHS102",
        "Ao contrastar o Modo de Produção Asiático com o feudalismo medieval, qual distinção na posse da terra se destaca?",
        [
            "Na Ásia a terra era dividida em pequenas chácaras privadas, enquanto no feudalismo pertencia a bancos comerciais.",
            "No feudalismo o Estado centralizava todos os canais de irrigação, ao passo que no Nilo inexistiam obras públicas.",
            "No Oriente Próximo a terra pertencia ao Estado teocrático, enquanto no feudalismo o domínio era privatizado nos feudos.",
            "Em ambos os sistemas a propriedade absoluta era controlada por cooperativas operárias sem senhores de terras.",
            "No vale do Nilo os camponeses eram comprados como escravos individuais em leilões realizados em portos gregos."
        ],
        "C",
        "No Modo de Produção Asiático a eminência da terra era do Estado palaciano; no feudalismo, fragmentou-se em feudos senhoriais."
    ),
    # q22 - Gab D
    (
        "EM13CHS104",
        "Como a teologia política do Antigo Egito relacionava a estabilidade da natureza com a legitimidade do governante?",
        [
            "Afirmava que as secas decorriam de invasões marítimas organizadas por cidades gregas do mar Egeu.",
            "Sustentava que o faraó governava apenas os assuntos humanos, sem qualquer influência sobre o ciclo solar.",
            "Proibia cerimônias religiosas nas margens do rio para evitar que o Nilo sofresse poluição com oferendas.",
            "Considerava que o ritual cívico do faraó sustentava a ordem cósmica, garantindo as cheias anuais do Nilo.",
            "Delegava o controle dos calendários agrícolas a comerciantes estrangeiros que compravam grãos no delta."
        ],
        "D",
        "A realeza divina do faraó mantinha Ma'at: sem sua intervenção ritual, acreditava-se que o Nilo não fertilizaria os campos."
    ),
    # q23 - Gab E
    (
        "EM13CHS603",
        "Ao analisar o Código de Hamurabi, que contradição se evidencia entre seu prólogo benevolente e os artigos penais?",
        [
            "O prólogo defende a ditadura militar perpétua, enquanto os artigos proíbem qualquer punição corporal aos réus.",
            "O documento previa a liberdade de culto a religiões monoteístas, mas ordenava a destruição de estátuas na Babilônia.",
            "O texto ordenava a divisão de latifúndios com os escravizados, mas impedia que nobres comprassem ferramentas de cobre.",
            "As leis protegiam exclusivamente os prisioneiros de guerra estrangeiros em detrimento dos sacerdotes mesopotâmicos.",
            "O prólogo afirma proteger o fraco contra o forte, mas as penas aplicadas variavam conforme o estamento social da vítima."
        ],
        "E",
        "O código consagrava a desigualdade estamental: as penalidades para lesões a nobres eram muito mais brandas quando o réu era de elite."
    ),
    # q24 - Gab A
    (
        "EM13CHS102",
        "Qual elemento estrutural unia a XXV Dinastia egípcia e o Reino de Kush em torno da mesma tradição sagrada?",
        [
            "O domínio compartilhado dos hieróglifos, o culto comum a Amon e a defesa da harmonia de Ma'at no Vale do Nilo.",
            "A conversão mútua ao monoteísmo hebreu e a proibição da construção de monumentos funerários de pedra.",
            "O fechamento das rotas comerciais terrestres em favor da exclusividade de navegação no oceano Atlântico.",
            "A criação de um conselho democrático de remadores que votava a escolha dos sacerdotes dos dois territórios.",
            "A submissão voluntária de kushitas e egípcios ao comando dos imperadores militares da Babilônia."
        ],
        "A",
        "Egito e Kush partilhavam um universo cultural nilótico integrado, evidenciado na devoção a Amon e na arquitetura funerária."
    ),
    # q25 - Gab B
    (
        "EM13CHS104",
        "Como a concepção tomista de bem comum modificou o olhar da cristandade medieval sobre a legitimidade da política?",
        [
            "Transformou a rebelião individual em mandamento sagrado para quem discordasse de sentenças judiciais de mosteiros.",
            "Afirmou que o poder temporal tem fundamento natural na convivência humana e deve visar à justiça coletiva.",
            "Proibiu que reis cristãos mantivessem exércitos regulares para defesa de fronteiras contra incursões externas.",
            "Subordinou a economia agrária dos feudos à supervisão direta de filósofos contratados nas academias bizantinas.",
            "Declarou que o comércio urbano era uma heresia punível com perda de cidadania em todas as vilas francas."
        ],
        "B",
        "Tomás de Aquino superou o pessimismo agostiniano radical, demonstrando que a ordem política é natural e vocacionada ao bem comum."
    ),
    # q26 - Gab C
    (
        "EM13CHS603",
        "De que maneira o rito da sagração régia com óleo santo fortalecia os monarcas perante seus nobres rivais?",
        [
            "Garantia que o monarca recebesse soldos anuais pagos pelas corporações de ofício da capital.",
            "Permitia que o governante transferisse seu trono para cavaleiros estrangeiros sem consultar o clero.",
            "Conferia-lhe um caráter sagrado quase sacerdotal, elevando sua autoridade moral acima dos outros senhores feudais.",
            "Eliminava as obrigações tributárias dos camponeses que habitassem as propriedades particulares do rei.",
            "Assegurava imunidade contra condenações criminais proferidas pelos tribunais de inquisição eclesiástica."
        ],
        "C",
        "A unção litúrgica distinguia o soberano como um ungido do Senhor, dotando a dinastia de aura sobrenatural superior à nobreza comum."
    ),
    # q27 - Gab D
    (
        "EM13CHS102",
        "Por qual razão o esquema das três ordens feudais ignorava o crescimento demográfico dos mercadores urbanos?",
        [
            "Porque os comerciantes moravam em castelos fortificados e não mantinham contato com bispos ou condes.",
            "Porque as cidades medievais foram completamente destruídas e abandonadas após as invasões germânicas.",
            "Porque as corporações de ofício já possuíam poderes para nomear os imperadores do Sacro Império.",
            "Porque o modelo clerical visava perpetuar a ordem estamental agrária tradicional, hostil à riqueza móvel burguesa.",
            "Porque os artesãos eram dispensados de pagar quaisquer dízimos religiosos ou taxas senhoriais de passagem."
        ],
        "D",
        "O modelo das três ordens era ideologicamente conservador e agrário, desconsiderando as novas classes urbanas e burguesas."
    ),
    # q28 - Gab E
    (
        "EM13CHS603",
        "No confronto entre Gregório VII e Henrique IV, qual arma espiritual do Papa abalava a autoridade do Imperador?",
        [
            "A realização de procissões públicas com imagens de santos padroeiros das corporações de tecelagem.",
            "A ordem para que os monges copistas queimassem todos os tratados jurídicos do Direito Romano clássico.",
            "A proibição do consumo de carnes e vinhos durante as celebrações da Páscoa nas cidades alemãs.",
            "A imposição de tributos extraordinários sobre a venda de cavalos e ferraduras na fronteira alpina.",
            "A sentença de excomunhão, que desobrigava os príncipes e vassalos cristãos de juramentos de lealdade feudal."
        ],
        "E",
        "A excomunhão papal desfazia o laço sagrado de fidelidade vassálica, legitimando rebeliões dos príncipes alemães contra Henrique IV."
    ),
    # q29 - Gab A
    (
        "EM13CHS104",
        "Como a Concordata de Worms (1122) resolveu o impasse institucional entre as investiduras sagradas e terrenas?",
        [
            "A Igreja conferia anel e báculo pela autoridade pastoral, e o imperador entregava o cetro pelos bens territoriais.",
            "O imperador assumiu o direito perpétuo de redigir encíclicas doutrinárias para todos os fiéis da Europa.",
            "O Papa passou a comandar as tropas da infantaria germânica nas guerras de expansão territorial no leste.",
            "Todos os feudos pertencentes a bispados foram confiscados e redistribuídos para camponeses servos.",
            "Os príncipes alemães foram proibidos de participar de celebrações litúrgicas em catedrais do império."
        ],
        "A",
        "Worms consagrou a dualidade: anel e báculo (spiritualia) pertenciam à Igreja; o cetro feudal temporal (temporalia) ao imperador."
    ),
    # q30 - Gab B
    (
        "EM13CHS102",
        "Qual distinção essencial separa a monarquia sagrada medieval da realeza absoluta moderna de direito divino?",
        [
            "Na Idade Média os reis podiam legislar sem prestar satisfações a Deus, ao contrário dos monarcas modernos.",
            "No período medieval a soberania régia era limitada pelo poder moral do papado, superado no absolutismo moderno.",
            "Os reis absolutistas modernos eram eleitos por plebiscitos populares, ao passo que os medievais eram todos impostos por generais.",
            "A monarquia medieval aboliu a religião cristã nas cortes para agradar comerciantes e artesãos urbanos.",
            "Os governantes absolutistas não podiam cobrar impostos sobre propriedades de terra pertencentes à nobreza."
        ],
        "B",
        "Na Idade Média o rei dependia da mediação da Igreja (sujeito à excomunhão); no absolutismo, alegou autoridade direta de Deus sem tutela papal."
    ),
    # q31 - Gab C
    (
        "EM13CHS104",
        "Por que as calamidades naturais e derrotas militares podiam ameaçar o poder de um rei mesopotâmico?",
        [
            "Porque os artesãos urbanos paralisavam as oficinas e declaravam a independência das colônias persas.",
            "Porque os sacerdotes fechavam os celeiros públicos e vendiam os grãos estocados para navegadores fenícios.",
            "Porque eram interpretadas como perda da proteção dos deuses sobre o governante que atuava como seu vigário.",
            "Porque os vizires egípcios tinham autorização para invadir as cidades babilônicas sem declaração de guerra.",
            "Porque as leis escritas de Hamurabi determinavam o fuzilamento de comandantes de tropas derrotadas."
        ],
        "C",
        "Como vigário dos deuses, o monarca mesopotâmico devia manifestar o favor divino; crises extremas eram vistas como ira dos deuses."
    ),
    # q32 - Gab D
    (
        "EM13CHS603",
        "Como a doutrina das duas espadas (espiritual e temporal) fundamentava a supremacia política reivindicada por Roma?",
        [
            "Afirmava que ambas as espadas deveriam ser entregues a líderes de guildas de artesãos nas cidades francas.",
            "Defendia que a espada material não possuía qualquer utilidade na proteção militar dos templos e fiéis.",
            "Sustentava que o imperador deveria usar as duas espadas para expulsar ordens mendicantes de seus territórios.",
            "Alegava que ambas as espadas pertenciam à Igreja: a espiritual usada por ela e a temporal confiada aos reis para servi-la.",
            "Proibia que cavaleiros laicos empunhassem armas de aço durante conflitos armados entre principados vizinhos."
        ],
        "D",
        "Na interpretação da teocracia papal (São Bernardo e Gregório VII), a Igreja detinha as duas espadas, cedendo a temporal aos reis sob sua tutela."
    ),
    # q33 - Gab E
    (
        "EM13CHS102",
        "Ao investigar a relação entre sociedade e geografia no vale do Nilo, a historiografia destaca que a teocracia faraônica:",
        [
            "Foi inviabilizada pelas enchentes torrenciais imprevisíveis que destruíam anualmente todos os arquivos de escrita.",
            "Estimulou a formação de dezenas de repúblicas marítimas concorrentes e sem coordenação governamental central.",
            "Dependia da importação exclusiva de grãos cultivados nas montanhas nevadas da península Ibérica.",
            "Proibiu o uso de canais de irrigação para não perturbar os espíritos dos animais sagrados do deserto.",
            "Apoiou-se na regularidade das cheias fluviais para construir um Estado unificado e burocrático de longa duração."
        ],
        "E",
        "A previsibilidade do ciclo de cheias do Nilo facilitou a gestão agronômica, o cálculo fiscal dos escribas e a estabilidade dinástica teocrática."
    ),
    # q34 - Gab A
    (
        "EM13CHS104",
        "Qual papel os escribas exerciam na engrenagem administrativa do Estado teocrático do Antigo Egito?",
        [
            "Registravam os estoques de grãos, contabilizavam impostos e organizavam a mobilização de trabalhadores camponeses.",
            "Conduziam carruagens nas primeiras fileiras das tropas em combate direto contra invasores do mar.",
            "Fabricavam as ferramentas de pedra polida utilizadas no calçamento das ruas do Baixo Egito.",
            "Escolhiam por sorteio anual os nomes das sacerdotisas encarregadas dos ritos fúnebres de Mênfis.",
            "Substituíam o faraó nas sessões de oração quando os templos sofriam com epidemias de peste bubônica."
        ],
        "A",
        "O domínio da escrita hieroglífica e hierática dava aos escribas poder técnico essencial na cobrança de tributos e controle de estoques."
    ),
    # q35 - Gab B
    (
        "EM13CHS603",
        "Como a metáfora do corpo humano era empregada na Idade Média para naturalizar a desigualdade social feudal?",
        [
            "Comparava o clero às mãos escravas e os camponeses à cabeça racional que conduzia as leis do império.",
            "Apresentava cada ordem como um membro indispensável (clero como olhos, nobreza como braços e servos como pés).",
            "Defendia que todos os órgãos corporais tinham a mesma função de orar e que as armas eram desnecessárias.",
            "Afirmava que o corpo social devia ser amputado periodicamente por meio de revoltas armadas de camponeses.",
            "Identificava os comerciantes com o coração sagrado da sociedade por abastecerem as cortes de sedas e especiarias."
        ],
        "B",
        "A concepção organicista justificava as funções fixas: os oratores enxergam e rezam, os guerreiros lutam, e os servos sustentam o corpo."
    ),
    # q36 - Gab C
    (
        "EM13CHS102",
        "De que modo a sacralização da lei escrita no Código de Hamurabi impactava o comportamento dos súditos babilônicos?",
        [
            "Permitia que as famílias plebeias alterassem o valor das multas mediante reuniões semanais na praça.",
            "Estimulava o questionamento filosófico sobre a existência dos deuses solares nos centros urbanos.",
            "Transformava a transgressão de normas contratuais e penais em sacrilégio religioso contra a vontade divina.",
            "Concedia aos escravizados domésticos o direito de anular vendas em caso de insatisfação com o feitor.",
            "Obrigava todos os lavradores a decorarem os duzentos artigos para poderem celebrar casamentos legais."
        ],
        "C",
        "Ao apresentar o código como mandamento de Shamash, descumprir as regras jurídicas equivalia a desrespeitar os deuses soberanos."
    ),
    # q37 - Gab D
    (
        "EM13CHS104",
        "Por qual motivo os monarcas da XXV Dinastia egípcia escolheram Tebas como principal centro de culto e afirmação régia?",
        [
            "Porque era a única cidade onde a língua grega e a moeda de prata eram aceitas pelos comerciantes locais.",
            "Porque pretendiam queimar os monumentos construídos por dinastias anteriores e criar um Estado pagão.",
            "Porque os sacerdotes de Tebas já haviam proclamado a separação absoluta entre religião e finanças reais.",
            "Porque Tebas era o coração do culto a Amon, divindade compartilhada e venerada tanto por egípcios quanto por núbias.",
            "Porque os príncipes do Delta haviam transferido todas as reservas de ouro para fortalezas no mar Vermelho."
        ],
        "D",
        "Tebas abrigava o grande templo de Karnak dedicado a Amon, divindade suprema cultuada e restaurada pelos faraós kushitas de Napata."
    ),
    # q38 - Gab E
    (
        "EM13CHS603",
        "No pensamento político medieval, qual critério ético definia se um rei legítimo havia se corrompido em tirano?",
        [
            "A recusa em construir catedrais góticas monumentais com pedras trazidas de jazidas marítimas.",
            "O não comparecimento do soberano a torneios de cavalaria promovidos pelas ligas de nobres amigos.",
            "A cobrança de tarifas aduaneiras sobre navios mercantes vindos das cidades de Gênova e Veneza.",
            "A assinatura de pactos de assistência militar com comunidades judaicas instaladas nas feiras da Champagne.",
            "A violação frontal da lei divina e da justiça natural, governando para benefício próprio contra o bem comum."
        ],
        "E",
        "Em Tomás de Aquino e teólogos escolásticos, o tirano é quem governa contra o bem comum e contra a lei de Deus, perdendo a autoridade moral."
    ),
    # q39 - Gab A
    (
        "EM13CHS102",
        "Como a servidão coletiva do Modo de Produção Asiático diferia da escravidão por dívidas praticada em Roma?",
        [
            "Na servidão coletiva a comunidade mantinha a posse da terra e devia tributos ao Estado, sem perder a liberdade individual.",
            "Em Roma o cidadão devedor mantinha todos os direitos de voto nas assembleias mesmo após ser aprisionado.",
            "Na Ásia os trabalhadores eram todos vendidos em feiras estrangeiras para remarem em galés do mar Tirreno.",
            "No vale do Nilo o camponês podia negociar a propriedade do solo com investidores privados da península Itálica.",
            "Em ambos os casos o trabalhador perdia sua família e seus costumes culturais para adotar as crenças dos capatazes."
        ],
        "A",
        "No Modo de Produção Asiático as aldeias mantinham seus laços comunitários e cultivo coletivo, entregando tributos ao Estado."
    ),
    # q40 - Gab B
    (
        "EM13CHS104",
        "Qual efeito duradouro a Querela das Investiduras produziu na geopolítica da Europa Central nos séculos seguintes?",
        [
            "A rápida centralização da Alemanha em uma monarquia absolutista nos mesmos moldes da França e da Espanha.",
            "A fragmentação do poder no Sacro Império, onde príncipes locais e bispos ganharam crescente autonomia política.",
            "A abolição de todos os laços vassálicos entre senhores alemães e a entrega das vilas a comissões populares.",
            "A extinção definitiva de mosteiros beneditinos e a criação de universidades geridas exclusivamente por cavaleiros.",
            "O fechamento das fronteiras germânicas para o comércio com as cidades do mar do Norte e da Renânia."
        ],
        "B",
        "O enfraquecimento do imperador diante do papado fortaleceu os príncipes locais alemães, perpetuando a fragmentação política da região."
    )
]

# 20 Difíceis (q41-q60)
# Gabaritos: D, B, A, C, E, D, B, A, C, E, D, B, A, C, E, D, B, A, C, E
dificeis = [
    # q41 - Gab D
    (
        "EM13CHS102",
        "O historiador Ciro Flamarion Cardoso observa que nas monarquias do Antigo Oriente Próximo a autoridade do governante fundia economia, religião e coerção armada. Essa confluência de fatores explica por que, nessas formações estatais:",
        [
            "A propriedade privada burguesa superou o controle régio e extinguiu a cobrança de impostos sobre produtos rurais.",
            "Os camponeses podiam negociar livremente os tributos pagos aos templos mediante contratos civis firmados em cartórios.",
            "A rebelião camponesa era considerada um crime militar sem qualquer relação com noções religiosas ou sagradas.",
            "A recusa em prestar trabalho compulsório equivalia a uma afronta à ordem cósmica estabelecida pelas próprias divindades.",
            "Os sacerdotes governavam como magistrados civis neutros e sem poderes sobre a administração das colheitas de grãos."
        ],
        "D",
        "- **Etapa 1:** Analisar a fusão teocrática entre o comando político-militar e a cosmovisão religiosa no Antigo Oriente Próximo.\n- **Etapa 2:** Perceber que a extração do excedente (corveia e tributo) era justificada como manutenção da ordem sagrada.\n- **Etapa 3:** Concluir que a desobediência material era interpretada como sacrilégio direto contra os deuses."
    ),
    # q42 - Gab B
    (
        "EM13CHS104",
        "Considere o texto do prólogo do Código de Hamurabi: 'Pronunciaram meu nome, Hamurabi, para fazer brilhar a justiça na terra, para destruir o perverso, para que o forte não oprima o fraco'. A análise historiográfica das leis inscritas revela que:",
        [
            "O código aboliu as distinções de casta e concedeu plena igualdade jurídica aos escravizados da Babilônia.",
            "A retórica de amparo aos vulneráveis mascarava um sistema penal que punia os crimes com base no estamento social.",
            "O texto babilônico antecipou a Declaração Universal dos Direitos Humanos ao extinguir penalidades físicas severas.",
            "A aplicação da justiça era confiada a júris populares sorteados entre os artesãos que trabalhassem na tecelagem.",
            "O documento subordinou as decisões do rei ao veto supremo de embaixadores vindos das cidades gregas da Ásia."
        ],
        "B",
        "- **Etapa 1:** Identificar o tom paternalista e universalista do prólogo que promete proteger o fraco.\n- **Etapa 2:** Confrontar essa afirmação com os artigos do código que consagravam penas distintas para awilum, mushkenum e escravos.\n- **Etapa 3:** Concluir que a sacralização da justiça legitimava desigualdades jurídicas estamentais rígidas."
    ),
    # q43 - Gab A
    (
        "EM13CHS102",
        "A análise da Estela da Vitória do rei kushita Piye (XXV Dinastia) demonstra que a expansão de Kush sobre o Egito caracterizou-se por:",
        [
            "Reafirmar a piedade religiosa perante os deuses locais, assumindo o papel de restaurador da tradição e de Ma'at.",
            "Extinguir a escrita em hieróglifos e proibir a coroação de faraós que apresentassem traços físicos africanos.",
            "Destruir os complexos religiosos de Tebas e obrigar a população nilótica a adotar o culto solar da Mesopotâmia.",
            "Subordinar o comércio agrícola do Nilo aos navegadores fenícios que controlavam as rotas do mar Mediterrâneo.",
            "Abolir a autoridade monárquica e instituir uma assembleia popular nos mesmos moldes da democracia ateniense."
        ],
        "A",
        "- **Etapa 1:** Compreender a relação histórica entre o Egito e o Reino de Kush (Núbia) no primeiro milênio a.C.\n- **Etapa 2:** Analisar a atuação de Piye ao conquistar o norte: purificação de santuários e sacrifícios devotos a Amon.\n- **Etapa 3:** Reconhecer a continuidade cultural nilótica e a legitimação kushita via restauração sagrada de Ma'at."
    ),
    # q44 - Gab C
    (
        "EM13CHS603",
        "Ao investigar o ritual do toque das escrófulas pelos reis taumaturgos na Idade Média, Marc Bloch constatou que sua eficácia simbólica decorria da:",
        [
            "Comprovação científica de que a saliva e as mãos da nobreza continham propriedades antibacterianas ativas.",
            "Distribuição obrigatória de moedas de ouro para todas as famílias doentes que comparecessem aos palácios régios.",
            "Articulação entre a unção clerical sagrada e a fé coletiva na intervenção sobrenatural mediada pelo governante.",
            "Ameaça militar de que camponeses que recusassem comparecer ao toque seriam executados pelas tropas reais.",
            "Aprovação de editos que proibiam o trabalho de médicos laicos diplomados em faculdades de medicina italianas."
        ],
        "C",
        "- **Etapa 1:** Analisar a pesquisa histórica de Marc Bloch sobre o poder miraculoso atribuído aos reis da França e Inglaterra.\n- **Etapa 2:** Verificar os pilares do fenômeno: a sagração com o óleo crisma e a estrutura mental da sociedade feudal crente em milagres.\n- **Etapa 3:** Concluir que a legitimidade monárquica assentava-se na crença coletiva do monarca como instrumento sagrado de cura."
    ),
    # q45 - Gab E
    (
        "EM13CHS104",
        "No debate sobre o agostinianismo político e a escolástica tomista, a transição entre Agostinho e Tomás de Aquino marcou uma mudança teórica ao:",
        [
            "Subordinar a moral cristã às decisões orçamentárias tomadas pelas corporações de banqueiros italianos.",
            "Abolir a autoridade de bispos e papas em favor de uma teocracia laica gerida exclusivamente pelos soldados.",
            "Defender que a servidão camponesa representava um crime contra a natureza que deveria ser extinto de imediato.",
            "Eliminar o conceito de direito divino dos reis e instituir o sufrágio universal secreto em todos os condados.",
            "Superar a visão do Estado como mero castigo do pecado, afirmando sua vocação natural para promover o bem comum."
        ],
        "E",
        "- **Etapa 1:** Relembrar a tese de Santo Agostinho (o Estado político como remédio coercitivo pós-queda e pecado original).\n- **Etapa 2:** Relembrar a assimilação de Aristóteles por Tomás de Aquino (o ser humano como ser social por natureza).\n- **Etapa 3:** Identificar a virada teórica tomista que reabilita a dignidade ética da comunidade política voltada ao bem comum."
    ),
    # q46 - Gab D
    (
        "EM13CHS603",
        "As teses do Dictatus Papae (1075) de Gregório VII expressaram uma ruptura institucional profunda com o feudalismo germânico porque:",
        [
            "Autorizavam os príncipes imperiais a confiscarem as terras eclesiásticas em períodos de invasão inimiga.",
            "Proibiam os membros do clero de exercerem a cobrança do dízimo sobre as produções camponesas de cereais.",
            "Obrigavam o Papa a submeter suas encíclicas teológicas à revisão prévia de professores das universidades laicas.",
            "Afirmavam a supremacia jurisdicional da Santa Sé sobre os soberanos temporais, quebrando o controle leigo.",
            "Determinavam a escolha dos bispos por sorteio cívico realizado nos mercados municipais da Europa Central."
        ],
        "D",
        "- **Etapa 1:** Analisar o contexto do Dictatus Papae diante do controle tradicional dos imperadores sobre a investidura de bispos.\n- **Etapa 2:** Notar os poderes reivindicados por Gregório VII (depor imperadores, desatar juramentos de lealdade, monopólio de nomeações).\n- **Etapa 3:** Concluir que o documento estabeleceu o primado eclesiástico autônomo contra a tutela secular."
    ),
    # q47 - Gab B
    (
        "EM13CHS102",
        "A Concordata de Worms (1122) encerrou formalmente a Querela das Investiduras. A relevância desse tratado para a história do pensamento político consistiu em:",
        [
            "Instituir a unificação imediata do poder civil e espiritual na pessoa do monarca absolutista europeu.",
            "Estabelecer a distinção jurídica pioneira entre as esferas do ofício sagrado e das responsabilidades seculares.",
            "Proibir a intervenção da Igreja em questões éticas e de família em todos os territórios do Sacro Império.",
            "Conceder aos servos da gleba o direito de recorrerem a tribunais internacionais em litígios contra seus senhores.",
            "Subordinar a ordenação de sacerdotes ao pagamento prévio de taxas militares destinadas às forças navais."
        ],
        "B",
        "- **Etapa 1:** Examinar a fórmula de compromisso celebrada em Worms entre Calisto II e Henrique V.\n- **Etapa 2:** Identificar a divisão funcional: espiritualia (anel e báculo outorgados pela Igreja) e temporalia (cetro feudal entregue pelo imperador).\n- **Etapa 3:** Reconhecer nessa distinção o primeiro passo institucional de demarcação entre a autoridade religiosa e a estatal."
    ),
    # q48 - Gab A
    (
        "EM13CHS104",
        "Na análise de Georges Duby, o esquema ideológico das três ordens feudais (oratores, bellatores e laboratores) atuou historicamente para:",
        [
            "Converter contradições e conflitos materiais de classe em uma harmonia metafísica sagrada e indiscutível.",
            "Estimular a concorrência econômica entre os feudos para acelerar a transição ao capitalismo industrial moderno.",
            "Facilitar o acesso dos filhos de camponeses aos altos postos da hierarquia eclesiástica de bispos e cardeais.",
            "Proibir o uso da força militar pelos nobres em disputas territoriais travadas contra cavaleiros vizinhos.",
            "Obrigar todos os homens adultos a realizarem trabalhos manuais de cultivo de trigo durante a primavera."
        ],
        "A",
        "- **Etapa 1:** Analisar a formulação das três ordens formulada por Adalberão de Laon e Geraldo de Cambrai.\n- **Etapa 2:** Notar a função de classe: legitimar a apropriação do excedente servil pela nobreza e clero sob a alegação de ordem divina imutável.\n- **Etapa 3:** Concluir que o modelo mascarava a exploração sob o mito da harmonia funcional trinitária."
    ),
    # q49 - Gab C
    (
        "EM13CHS102",
        "A comparação entre o Modo de Produção Asiático e o modo de produção escravista greco-romano permite concluir que, no modelo asiático:",
        [
            "A mão de obra predominante era comprada no comércio marítimo como propriedade individual descartável.",
            "A inexistência de um poder estatal centralizado favorecia a formação de pequenas repúblicas comerciais urbanas.",
            "O excedente agrícola era extraído de camponeses livres vinculados a comunidades aldeãs por meio de tributos e corveias.",
            "A posse da terra era monopolizada por companhias mercantis com ações negociadas nas bolsas de valores portuárias.",
            "A igualdade econômica entre artesãos e nobres dispensava a existência de palácios governamentais e templos."
        ],
        "C",
        "- **Etapa 1:** Contrastar os modelos clássicos de produção pré-capitalistas formulados pela historiografia econômica.\n- **Etapa 2:** Lembrar que em Atenas e Roma a força motriz era o escravo-mercadoria privado, alienável individualmente.\n- **Etapa 3:** Identificar que no Modo de Produção Asiático o polo produtivo era o camponês aldeão submetido ao tributo e corveia estatal."
    ),
    # q50 - Gab E
    (
        "EM13CHS603",
        "A resistência dos nobres germânicos e do imperador Henrique IV às diretrizes da Reforma Gregoriana derivava do fato de que:",
        [
            "O imperador pretendia proclamar o ateísmo como política oficial e fechar todas as paróquias católicas da Renânia.",
            "Os bispos alemães se recusavam a usar vestimentas de linho e exigiam participar diretamente das guerras na Itália.",
            "A nobreza germânica havia abandonado a fé cristã para aliar-se com imperadores muçulmanos do norte da África.",
            "O papa exigia que todos os castelos feudais fossem doados para corporações de sapateiros das cidades francas.",
            "Os bispados operavam como peças territoriais estratégicas indispensáveis ao governo e à arrecadação do imperador."
        ],
        "E",
        "- **Etapa 1:** Compreender a organização do Sacro Império, onde príncipes-bispos governavam extensos feudos estratégicos.\n- **Etapa 2:** Perceber que a perda da investidura leiga privava o imperador do controle militar e fiscal sobre tais territórios.\n- **Etapa 3:** Concluir que a disputa envolvia a própria base material de sustentação do poder imperial germânico."
    ),
    # q51 - Gab D
    (
        "EM13CHS104",
        "Ao examinar a teologia política do Egito faraônico, o egiptólogo Ciro Flamarion Cardoso esclarece que a centralização do poder no Nilo vinculou-se à:",
        [
            "Adoção de assembleias legislativas compostas por representantes eleitos nas aldeias de pescadores do litoral.",
            "Fragmentação duradoura de centenas de principados que recusavam a autoridade de um monarca unificador.",
            "Substituição do cultivo de cereais pela exploração exclusiva de minas de ouro na região do deserto ocidental.",
            "Necessidade coletiva de dominar o regime hidrográfico e estocar excedentes agrícolas contra períodos de escassez.",
            "Proibição do uso da escrita por funcionários públicos para evitar fraudes contábeis nos celeiros reais."
        ],
        "D",
        "- **Etapa 1:** Analisar a geografia ambiental do vale do Nilo (faixa fértil estreita cercada por desertos áridos).\n- **Etapa 2:** Notar a importância da gestão unificada dos silos públicos e canais de cheia para prevenir crises alimentares.\n- **Etapa 3:** Associar essas condições materiais à emergência de uma burocracia teocrática centralizada sob o faraó."
    ),
    # q52 - Gab B
    (
        "EM13CHS102",
        "A narrativa bíblica e os registros mesopotâmicos do Código de Hamurabi partilham um traço político comum no tocante à fundamentação do Direito: em ambos os casos, a lei:",
        [
            "É apresentada como fruto exclusivo do consenso eleitoral debatido em reuniões de cidadãos livres na praça.",
            "É legitimada como mandamento sagrado revelado diretamente pela divindade a um líder escolhido para transmiti-la.",
            "Pode ser revogada a qualquer instante caso cause prejuízos financeiros aos comerciantes de ferramentas de ferro.",
            "Rejeita qualquer penalidade física severa, priorizando a reconciliação moral por meio de serviços comunitários.",
            "Subordina os sacerdotes aos decretos emitidos por tribunais populares independentes e laicos."
        ],
        "B",
        "- **Etapa 1:** Comparar a revelação do Decálogo a Moisés com a entrega das leis a Hamurabi pelo deus Shamash.\n- **Etapa 2:** Notar a sacralização da fonte normativa: a lei não decorre da deliberação humana, mas de revelação divina direta.\n- **Etapa 3:** Identificar na origem sagrada o mecanismo de reforço da obediência incondicional às normas do Estado."
    ),
    # q53 - Gab A
    (
        "EM13CHS603",
        "A promulgação do Dictatus Papae gerou uma crise de legitimidade no Sacro Império porque questionou diretamente o princípio de que:",
        [
            "O imperador fora sagrado diretamente por Deus para governar o mundo cristão sem tutela subordinada ao pontífice.",
            "Os camponeses servos tinham o dever de pagar impostos em moedas de ouro às corporações artesanais urbanas.",
            "Os mosteiros beneditinos deveriam permanecer desarmados em momentos de incursões vikings e magiares.",
            "O colégio dos cardeais de Roma deveria ser nomeado pelos chanceleres das universidades da Renânia.",
            "Todas as disputas comerciais entre comerciantes alemães e genoveses deveriam ser arbitradas pelo imperador persa."
        ],
        "A",
        "- **Etapa 1:** Compreender a tradição carolíngia e otoniana que via no imperador o vigário temporal de Deus na Terra.\n- **Etapa 2:** Analisar a contestação gregoriana que retirava do imperador qualquer dignidade sacerdotal.\n- **Etapa 3:** Concluir que o documento colocou em xeque a soberania direta do imperador perante Deus sem a mediação papal."
    ),
    # q54 - Gab C
    (
        "EM13CHS104",
        "Ao examinar a história do Reino de Kush, o historiador Alberto da Costa e Silva sublinha que a XXV Dinastia egípcia desmente o mito eurocêntrico de que:",
        [
            "O Antigo Egito utilizava ferramentas de bronze em suas construções monumentais de pirâmides e templos.",
            "As mulheres kushitas ocupavam posições de comando político e militar conhecidas como candaces.",
            "O continente africano ao sul do Saara permaneceu isolado, passivo e sem protagonismo civilizatório no Nilo.",
            "Os cultos solares a Rá e Amon desapareceram completamente durante os períodos de turbulência militar.",
            "As cheias do rio Nilo dependiam do degelo das neves acumuladas nos picos montanhosos da Europa."
        ],
        "C",
        "- **Etapa 1:** Analisar o preconceito historiográfico colonial do século XIX que separava o Egito do restante da África negra.\n- **Etapa 2:** Examinar as evidências históricas e arqueológicas da dinastia kushita dos Faraós Negros dominando o Nilo.\n- **Etapa 3:** Concluir que a experiência de Kush reafirma o protagonismo civilizatório do interior africano no mundo antigo."
    ),
    # q55 - Gab E
    (
        "EM13CHS603",
        "A humilhação do imperador Henrique IV em Canossa diante de Gregório VII revelou que, no apogeu da cristandade feudal:",
        [
            "O exército imperial havia sido completamente derrotado por uma esquadra naval enviada pelos governantes da Pérsia.",
            "As cidades mercantis do norte da Itália haviam abolido a propriedade privada e os impostos senhoriais de trânsito.",
            "A população alemã havia abandonado as catedrais de pedra e passado a cultuar os deuses dos antigos celtas.",
            "Os mosteiros da ordem de Cister tinham assumido o monopólio das oficinas metalúrgicas de toda a Europa Central.",
            "A excomunhão papal desestruturava a fidelidade dos vassalos feudais, tornando insustentável o governo do soberano.",
            "Os bispos e príncipes exigiam a extinção imediata do cargo de imperador em favor de um conselho comunal."
        ][:5],
        "E",
        "- **Etapa 1:** Avaliar o isolamento político enfrentado por Henrique IV após sua deposição por Gregório VII.\n- **Etapa 2:** Notar que os duques e príncipes germânicos ameaçavam eleger outro imperador caso a excomunhão não fosse suspensa.\n- **Etapa 3:** Concluir que a coesão do império dependia da bênção sagrada, conferindo ao Papa um poder fático formidável."
    ),
    # q56 - Gab D
    (
        "EM13CHS102",
        "No plano metodológico da História Social, a leitura crítica da divisão feudal em Três Ordens exige do estudante compreender que:",
        [
            "Todos os servos da gleba tinham oportunidade de ascender à cavalaria caso se destacassem em torneios militares.",
            "A Igreja Católica era uma instituição desprovida de patrimônio imobiliário e dependia de esmolas voluntárias.",
            "Os conflitos entre nobres armados e camponeses nunca existiram em razão da obediência religiosa unânime.",
            "A teoria eclesiástica constituía uma formulação ideológica destinada a apaziguar tensões e legitimar o tributo.",
            "A divisão trifuncional foi criada por comerciantes urbanos para diminuir o preço do pão nas feiras flamengas."
        ],
        "D",
        "- **Etapa 1:** Aplicar a crítica documental historiográfica (Duby, Le Goff) sobre discursos eclesiásticos medievais.\n- **Etapa 2:** Constatar que o discurso das três ordens visava justificar a cobrança da corveia, talha e dízimos sobre os servos.\n- **Etapa 3:** Concluir que a representação trifuncional operava como ferramenta ideológica de controle e contenção de revoltas."
    ),
    # q57 - Gab B
    (
        "EM13CHS104",
        "A realeza sagrada no Antigo Egito e na Mesopotâmia estruturou regimes jurídicos distintos no que tange à fonte das leis. Enquanto no Egito o faraó era:",
        [
            "Um intérprete submisso aos éditos lavrados pelos tribunais aldeãos, na Mesopotâmia o rei governava sem leis escritas.",
            "A própria encarnação da lei viva emanada de sua divindade, na Mesopotâmia o rei recebia a lei concedida pelos deuses.",
            "Um comandante temporário fiscalizado pelo vizir, na Babilônia o imperador era adorado como criador de todo o universo.",
            "Obrigado a consultar o oráculo grego de Delfos, na Mesopotâmia o soberano legislava em benefício de mercadores fenícios.",
            "Eleito anualmente pelos escribas, na Mesopotâmia os reis eram nomeados pelos generais das tropas de arqueiros."
        ],
        "B",
        "- **Etapa 1:** Contrastar os modelos teocráticos: no Egito o faraó é a fonte sagrada viva da verdade (Ma'at).\n- **Etapa 2:** Observar a estela de Hamurabi na Mesopotâmia: o rei recebe o código gravado das mãos do deus Shamash.\n- **Etapa 3:** Identificar a distinção entre a lei como emanação do rei-deus versus a lei como mandato entregue ao rei-vigário."
    ),
    # q58 - Gab A
    (
        "EM13CHS603",
        "Ao assinar a Concordata de Worms em 1122, o Sacro Imperador Henrique V aceitou que a investidura pastoral com anel e báculo fosse exclusividade da Igreja porque:",
        [
            "O acordo preservou o direito imperial de conceder a investidura temporal dos feudos vinculados aos bispados.",
            "A cavalaria germânica já havia sido dispersada e o exército fora substituído por arqueiros mercenários ingleses.",
            "O imperador desejava converter todo o território alemão em uma colônia submissa aos reis da França.",
            "O papado concordou em pagar pensões anuais de ouro a todos os príncipes que renunciassem a feudos rurais.",
            "As catedrais góticas alemãs haviam sido desapropriadas por corporações de sapateiros das cidades livres."
        ],
        "A",
        "- **Etapa 1:** Analisar os ganhos e concessões do imperador Henrique V na Concordata de Worms.\n- **Etapa 2:** Constatar que, embora perdesse os símbolos espirituais (anel e báculo), manteve a investidura do cetro temporal e a homenagem vassálica.\n- **Etapa 3:** Concluir que essa divisão preservou a influência material do monarca sobre as terras episcopais."
    ),
    # q59 - Gab C
    (
        "EM13CHS102",
        "A sacralização do poder político nas sociedades hidráulicas orientais cumpria um papel socioeconômico fundamental porque:",
        [
            "Permitia que as famílias camponesas vendessem seus lotes de cultivo a investidores estrangeiros de Roma.",
            "Incentivava o ateísmo entre os guerreiros da infantaria para torná-los mais destemidos nas batalhas fluviais.",
            "Legitimava a mobilização compulsória de milhares de trabalhadores aldeãos para a manutenção dos canais e diques.",
            "Proibia o armazenamento de grãos nos celeiros reais para evitar ataques de pragas e incêndios acidentais.",
            "Subordinava os reis e sacerdotes à vontade dos artesãos que esculpiam vasos de cerâmica nos portos."
        ],
        "C",
        "- **Etapa 1:** Relacionar a base técnica material (grandes obras públicas de regadio) com a superestrutura ideológica teocrática.\n- **Etapa 2:** Perceber que mobilizar multidões para erguer canais e diques requeria um fundamento sagrado indiscutível.\n- **Etapa 3:** Concluir que a divinização da realeza conferia legitimidade à extração regular do trabalho compulsório."
    ),
    # q60 - Gab E
    (
        "EM13CHS603",
        "Ao examinar a evolução histórica da soberania política, a separação entre poder sagrado e poder estatal evidencia que:",
        [
            "As sociedades antigas e medievais funcionavam como democracias parlamentares idênticas às contemporâneas.",
            "A religião sempre se colocou em oposição frontal à cobrança de tributos e à autoridade de reis e generais.",
            "Os direitos civis dos cidadãos atuais descendem diretamente da servidão camponesa das aldeias do Nilo.",
            "A laicidade estatal moderna foi implantada sem quaisquer conflitos institucionais na história do Ocidente.",
            "A distinção entre religião e política é uma construção histórica recente, fruto de longas lutas e disputas de poder."
        ],
        "E",
        "- **Etapa 1:** Tomar uma perspectiva historiográfica de longa duração sobre a relação entre Estado e Religião.\n- **Etapa 2:** Analisar os séculos de disputas (como a Querela das Investiduras e as quebras doutrinárias da modernidade).\n- **Etapa 3:** Concluir que a laicidade do Estado contemporâneo constitui uma conquista histórica decorrente de embates institucionais contínuos."
    )
]

def montar_documento():
    cabecalho = f"""---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Sacralização do Poder Político ao Longo da História: O Modo de Produção Asiático e as Monarquias Teocráticas no Antigo Egito (O Faraó como Divindade Viva e a Ordem Cósmica de Ma'at, incluindo conexões núbias/kushitas) e na Mesopotâmia (O Rei como Vigário dos Deuses e o Código de Hamurabi); O Princípio da Soberania Divina no Mundo Medieval Europeu: As Teorias de Santo Agostinho (A Cidade de Deus e o Agostinianismo Político) e São Tomás de Aquino; A Sociedade Feudal Tripartida (Oratores, Bellatores, Laboratores) e a Legitimidade Ideológica da Igreja Católica Romana; A Disputa entre o Papado e o Sacro Império Romano-Germânico (A Querela das Investiduras, Gregório VII vs. Henrique IV e a Concordata de Worms)."
ebook_fonte: "em-his-c02-poder-teocratico-sagrado-oriente-medievo.md"
habilidades: "EM13CHS102, EM13CHS104, EM13CHS603, H1, H2, H11, H21"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios — O Poder Sagrado e as Teocracias: Do Antigo Oriente Próximo ao Direito Divino Feudal

## Nível Básico (Questões 1-20)
"""
    corpo = [cabecalho]
    
    # 1 a 20
    for idx, (hab, enun, alts, gab, res) in enumerate(basicas, 1):
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->"
        letras = ["a)", "b)", "c)", "d)", "e)"]
        alts_fmt = "\n".join([f"{l} {txt}" for l, txt in zip(letras, alts)])
        bloco = f"{tag}\n### Questão {idx}\n{enun}\n\n{alts_fmt}\n\n**Gabarito:** {gab}\n**Resolução:** {res}\n"
        corpo.append(bloco)
        
    corpo.append("## Nível Intermediário (Questões 21-40)\n")
    
    # 21 a 40
    for idx, (hab, enun, alts, gab, res) in enumerate(intermediarias, 21):
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->"
        letras = ["a)", "b)", "c)", "d)", "e)"]
        alts_fmt = "\n".join([f"{l} {txt}" for l, txt in zip(letras, alts)])
        bloco = f"{tag}\n### Questão {idx}\n{enun}\n\n{alts_fmt}\n\n**Gabarito:** {gab}\n**Resolução:** {res}\n"
        corpo.append(bloco)
        
    corpo.append("## Nível Difícil (Questões 41-60)\n")
    
    # 41 a 60
    for idx, (hab, enun, alts, gab, res) in enumerate(dificeis, 41):
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->"
        letras = ["a)", "b)", "c)", "d)", "e)"]
        alts_fmt = "\n".join([f"{l} {txt}" for l, txt in zip(letras, alts)])
        bloco = f"{tag}\n### Questão {idx}\n{enun}\n\n{alts_fmt}\n\n**Gabarito:** {gab}\n**Resolução Detalhada:**\n{res}\n"
        corpo.append(bloco)
        
    corpo.append("""## Referências

- BLOCH, Marc. *A Sociedade Feudal*. São Paulo: Edipro, 2016.
- BLOCH, Marc. *Os Reis Taumaturgos: O Caráter Sobrenatural do Poder Régio, França e Inglaterra*. Tradução de Júlia Mainardi. São Paulo: Companhia das Letras, 1993.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.
- CARDOSO, Ciro Flamarion. *Sociedades do Antigo Oriente Próximo*. 5. ed. São Paulo: Ática, 1996.
- DUBY, Georges. *As Três Ordens ou o Imaginário do Feudalismo*. Tradução de Maria Helena Costa Dias. 2. ed. Lisboa: Editorial Estampa, 1994.
- FRANCO JÚNIOR, Hilário. *A Idade Média: Nascimento do Ocidente*. 2. ed. rev. e ampl. São Paulo: Brasiliense, 2006.
- LE GOFF, Jacques. *A Civilização do Ocidente Medieval*. Tradução de José Rivair de Macedo. Bauru: EDUSC, 2005.
- SILVA, Alberto da Costa e. *A Enxada e a Lança: A África Antes dos Portugueses*. 5. ed. Rio de Janeiro: Nova Fronteira, 2011.
""")
    
    return "\n".join(corpo)

def testar_e_validar():
    conteudo = montar_documento()
    
    # 1. Checagem R$
    assert "R$" not in conteudo, "Símbolo R$ encontrado!"
    
    # 2. Gabaritos
    gabs = re.findall(r'\*\*Gabarito:\*\*\s*([A-E])', conteudo)
    print(f"Total de gabaritos encontrados: {len(gabs)}")
    assert len(gabs) == 60, f"Esperado 60, obtido {len(gabs)}"
    
    contagem = Counter(gabs)
    print(f"Contagem de gabaritos: {contagem}")
    for letra in ['A', 'B', 'C', 'D', 'E']:
        assert 8 <= contagem[letra] <= 16, f"Desbalanceamento na letra {letra}: {contagem[letra]}"
        
    streak = 1
    max_streak = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 1
    print(f"Maior repetição consecutiva: {max_streak}")
    assert max_streak <= 3, f"Streak excedeu 3: {max_streak}"
    
    # 3. Pedantismo / Concursês
    padroes_pedantes_universais = [
        r"\bsupracitad[oa]s?\b", r"\boutrossim\b", r"\bdestarte\b", r"\bprecípu[oa]s?\b",
        r"\bconsubstancia\w*\b", r"\bdepreende-se\b", r"\binfere-se\s+que\s+a\s+assertiva\b",
        r"\bassertiva\b", r"\bmormente\b", r"\bno\s+tocante\s+a\b", r"\batinente\w*\b",
        r"\bconcernente\w*\b", r"\bdirimir\b", r"\benseja\w*\b", r"\bauferir\b",
        r"\bprescind\w*\b", r"\bimprescind\w*\b", r"\binexor\w*\b", r"\bidiossincra\w*\b",
        r"\banátema\b", r"\bprerrogativa\w*\b", r"\bcorrobor\w*\b", r"\bintrínsec[oa]s?\b",
        r"\bextrínsec[oa]s?\b", r"\bdicotomi\w*\b", r"\bsubjacente\w*\b", r"\befêmer[oa]s?\b",
        r"\bmitigar\b", r"\bfomentar\b", r"\bhegemônic\w*\b", r"\bepistemológic\w*\b",
        r"\bontológic\w*\b", r"\baxiológic\w*\b", r"\bteleológic\w*\b", r"\bhermenêutic\w*\b",
        r"\bpropedêutic\w*\b", r"\bvernáculo\b", r"\bqui-la\b", r"\bfi-lo\b", r"\bfizerdes\b",
        r"\baqueloutro\w*\b"
    ]
    corpo_lower = conteudo.lower()
    for pat in padroes_pedantes_universais:
        m_ped = re.search(pat, corpo_lower)
        if m_ped:
            raise SystemExit(f"ERRO: Palavra pedante detectada: '{m_ped.group(0)}'")
            
    # 4. Grava rascunho temporário
    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho gravado em: {arquivo_temporario}")
    
    # 5. Executa validador_educamob.py
    cmd = ["python", os.path.join(dir_base, "validador_educamob.py"), arquivo_temporario, caminho_final]
    print(f"Executando validador oficial...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=dir_base)
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
        
    if res.returncode != 0:
        raise SystemExit(f"Erro na validação oficial: Exit Code {res.returncode}")
        
    print(f"Sucesso absoluto! Capítulo 02 validado e salvo com Exit Code 0.")

if __name__ == "__main__":
    testar_e_validar()

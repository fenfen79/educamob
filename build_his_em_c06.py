# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 06
Objeto: A Construção do Estado Nacional Brasileiro: Monarquia, Poder Moderador e Exclusão Política
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-06-construcao-estado-nacional-brasileiro-imperio/ebooks/em-his-c06-construcao-estado-nacional-brasileiro-imperio-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-06-construcao-estado-nacional-brasileiro-imperio\ebooks\em-his-c06-construcao-estado-nacional-brasileiro-imperio-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c06.md")

slug_objeto = "a-construcao-do-estado-nacional-brasileiro-imperio"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS102",
        "Qual fator diferenciou o processo de independência do Brasil em relação aos vizinhos da América Espanhola?",
        [
            "A criação imediata de uma federação republicana descentralizada sem governante supremo nacional.",
            "A abolição total do cativeiro negro logo nos primeiros meses seguintes à declaração de 1822.",
            "A divisão do território em dezenas de repúblicas autônomas administradas por chefes militares locais.",
            "A destruição completa das grandes propriedades rurais para distribuição de lotes com lavradores pobres.",
            "A preservação da forma de governo monárquica, da unidade territorial e da dinastia portuguesa de Bragança."
        ],
        "E",
        "A emancipação brasileira garantiu a continuidade monárquica e a manutenção da integridade territorial sob a casa de Bragança."
    ),
    # q02 - Gab A
    (
        "EM13CHS601",
        "Por qual motivo o projeto constitucional brasileiro de 1823 ficou conhecido pelo apelido de Constituição da Mandioca?",
        [
            "Fixava a renda mínima de votantes e candidatos na quantidade de alqueires de farinha de mandioca produzidos.",
            "Determinava que a farinha de mandioca seria a moeda exclusiva nas transações comerciais entre as províncias.",
            "Obrigava todo cidadão eleitor a plantar mandioca em hortas comunitárias mantidas pelas câmaras municipais.",
            "Proibia o consumo de trigo europeu para proteger as lavouras agrícolas de pequenos posseiros rurais.",
            "Concedia títulos de nobreza honoríficos aos maiores produtores de alimentos do interior nordestino."
        ],
        "A",
        "O projeto de 1823 adotou o alqueire de farinha de mandioca como índice censitário para restringir o voto aos grandes fazendeiros."
    ),
    # q03 - Gab B
    (
        "EM13CHS603",
        "Qual episódio marcou a dissolução militar da Assembleia Constituinte por Dom Pedro I em novembro de 1823?",
        [
            "A Revolta dos Alfaiates, quando soldados rebeldes ocuparam os fortes da Baía de Todos os Santos.",
            "A Noite da Agonia, quando tropas imperiais cercaram o prédio legislativo e prenderam deputados constituintes.",
            "O Golpe da Maioridade, antecipando a subida ao trono do jovem herdeiro Pedro de Alcântara.",
            "A Noite das Garrafadas, em que comerciantes lusitanos e liberais brasileiros lutaram nas ruas da capital.",
            "A Revolução Praieira, exigindo a renúncia imediata de todos os ministros conservadores do Conselho."
        ],
        "B",
        "A dissolução violenta da Constituinte por tropas imperiais em 12 de novembro de 1823 entrou para a história como a Noite da Agonia."
    ),
    # q04 - Gab C
    (
        "EM13CHS603",
        "Além dos poderes Executivo, Legislativo e Judiciário, qual quarto poder foi criado pela Constituição de 1824?",
        [
            "O Poder Tribunício, exercido diretamente pelas associações de artesãos e marinheiros livres da capital.",
            "O Poder Comunal, voltado a garantir autonomia tributária aos prefeitos das vilas sertanejas.",
            "O Poder Moderador, conferido privativamente ao Imperador para atuar como chave da organização política.",
            "O Poder Censitário, destinado a controlar a arrecadação dos dízimos alfandegários nas províncias do norte.",
            "O Poder Eclesiástico, chefiado pelo bispo do Rio de Janeiro com controle absoluto sobre a polícia militar."
        ],
        "C",
        "A Constituição de 1824 instituiu o Poder Moderador, privativo do Imperador, permitindo-lhe dissolver a Câmara e nomear ministros."
    ),
    # q05 - Gab D
    (
        "EM13CHS601",
        "Como funcionava a comprovação para ter direito ao voto de primeiro grau (votante de paróquia) segundo a Carta de 1824?",
        [
            "Comprovar saber ler e escrever textos jurídicos em latim e português diante do juiz de comarca.",
            "Apresentar diploma de formação universitária obtido na Faculdade de Direito de Coimbra ou de Olinda.",
            "Ter prestado serviço militar obrigatório nas tropas da linha de frente da Guerra da Cisplatina.",
            "Apresentar renda líquida anual mínima de 100 mil-réis obtida por bens, empregos ou lavouras comerciais.",
            "Comprovar posse de pelo menos cinquenta trabalhadores escravizados registrados nos livros paroquiais."
        ],
        "D",
        "A Carta de 1824 fixou o critério censitário de 100 mil-réis para os votantes de paróquia, excluindo mulheres e assalariados pobres."
    ),
    # q06 - Gab E
    (
        "EM13CHS603",
        "Qual era a principal crítica dos líderes da Confederação do Equador (1824) contra o governo de Dom Pedro I?",
        [
            "A recusa do monarca em assinar acordos de livre comércio de trigo com os governantes da França.",
            "A expulsão imediata de todos os proprietários de engenho de açúcar que apoiassem a Igreja Católica.",
            "A criação de um banco nacional encarregado de financiar pequenas oficinas têxteis na cidade de Olinda.",
            "O fechamento das estradas de ferro provinciais para impedir a fuga de escravizados rumo aos quilombos.",
            "A imposição autoritária de uma constituição outorgada e o arbítrio centralizador do Poder Moderador."
        ],
        "E",
        "A Confederação do Equador denunciou a outorga da Constituição de 1824 e a tirania do Poder Moderador imperial."
    ),
    # q07 - Gab A
    (
        "EM13CHS102",
        "Qual líder religioso e jornalista pernambucano destacou-se na Confederação do Equador e acabou executado em 1825?",
        [
            "Frei Caneca, redator do jornal Typhis Pernambucano e firme defensor do republicanismo e federalismo.",
            "Padre Antônio Vieira, famoso orador sacro barroco que defendia os povos indígenas na Amazônia colonial.",
            "Diogo Antônio Feijó, padre paulista que exerceu o cargo de regente uno do Império na década seguinte.",
            "Tiradentes, alferes mineiro enforcado no Rio de Janeiro após participar do levante da Inconfidência.",
            "Bispo Dom Vital, autoridade eclesiástica que liderou a disputa com maçons durante a Questão Religiosa."
        ],
        "A",
        "Frei Caneca foi a principal voz intelectual da Confederação do Equador, fuzilado após a repressão imperial do movimento."
    ),
    # q08 - Gab B
    (
        "EM13CHS601",
        "O que estabelecia o regime do padroado régio previsto no ordenamento jurídico do Império brasileiro?",
        [
            "A proibição definitiva da realização de missas ou cultos católicos em todo o território nacional.",
            "A subordinação administrativa da Igreja ao Estado, cabendo ao Imperador nomear bispos e remunerar padres.",
            "A entrega da receita dos portos atlânticos ao tesouro papal sediado na cidade de Roma.",
            "A separação total entre religião e Estado, com liberdade irrestrita para todas as crenças protestantes.",
            "A transferência do comando supremo da Marinha de Guerra imperial para os cardeais da cúria romana."
        ],
        "B",
        "Pelo padroado régio, a Igreja Católica funcionava atrelada ao Estado imperial, sendo os clérigos considerados funcionários da Coroa."
    ),
    # q09 - Gab C
    (
        "EM13CHS603",
        "Qual elemento econômico e militar acelerou o desgaste político de Dom Pedro I até sua abdicação em 1831?",
        [
            "O declínio do ciclo do café no Vale do Paraíba e a invasão naval britânica na Baía de Guanabara.",
            "A vitória militar brasileira sobre os Estados Unidos na disputa pela soberania das ilhas caribenhas.",
            "A derrota na Guerra da Cisplatina, a inflação provocada pela emissão monetária e o déficit financeiro.",
            "A aprovação de leis abolicionistas radicais que confiscaram os cafezais dos fazendeiros paulistas.",
            "O congelamento de todos os depósitos bancários de comerciantes ingleses por ordem ministerial régia."
        ],
        "C",
        "A perda da Província Cisplatina (atual Uruguai), os custos bélicos e a crise financeira geraram imensa rejeição popular a Pedro I."
    ),
    # q10 - Gab D
    (
        "EM13CHS602",
        "Qual corporação militar foi criada pelo ministro Diogo Antônio Feijó em 1831 para manter a ordem provincial?",
        [
            "Os Dragões da Independência, compostos exclusivamente por príncipes e nobres europeus.",
            "A Legião Estrangeira Imperial, recrutada entre soldados mercenários vindos do norte da Alemanha.",
            "Os Voluntários da Pátria, organizados para atuar na guerra externa contra as tropas paraguaias.",
            "A Guarda Nacional, força miliciana cidadã comandada por grandes proprietários de terras rurais.",
            "Os Lanceiros Negros, batalhão formado por escravizados rebeldes nos pampas do Rio Grande do Sul."
        ],
        "D",
        "A Guarda Nacional colocou instrumentos militares nas mãos de fazendeiros locais, que receberam a patente de coronéis."
    ),
    # q11 - Gab E
    (
        "EM13CHS602",
        "O Ato Adicional de 1834 modificou a estrutura política imperial ao introduzir qual mecanismo de descentralização?",
        [
            "A proclamação da autonomia internacional de cada província com embaixadas diplomáticas em Londres.",
            "A extinção do exército permanente e a transferência da defesa das fronteiras para tribos do interior.",
            "A eleição popular e direta de todos os senadores vitalícios por meio do voto secreto universal masculino.",
            "A proibição de que os governadores provinciais cobrassem tributos alfandegários sobre escravizados importados.",
            "A criação das Assembleias Legislativas Provinciais e a substituição da Regência Trina pela Regência Una."
        ],
        "E",
        "O Ato Adicional de 1834 fortaleceu a autonomia local ao criar as Assembleias Provinciais e instituir a Regência Una."
    ),
    # q12 - Gab A
    (
        "EM13CHS603",
        "A Revolta dos Malês, ocorrida na cidade de Salvador em 1835, caracterizou-se principalmente por:",
        [
            "Um levante de escravizados e libertos de origem islâmica, alfabetizados em árabe, lutando por liberdade.",
            "Um levante de oficiais do exército leais a Portugal que exigiam o retorno imediato do rei Dom João VI.",
            "Uma rebelião de barões do café que pretendiam fundar uma monarquia paralela no interior do recôncavo.",
            "Uma manifestação pacifista de poetas românticos que pediam a reforma do Código de Processo Criminal.",
            "Um conflito entre comerciantes alemães e manufatureiros italianos pelo monopólio do sabão na Bahia."
        ],
        "A",
        "A Revolta dos Malês reuniu africanos muçulmanos letrados que se organizaram em Salvador contra a escravidão e a opressão senhorial."
    ),
    # q13 - Gab B
    (
        "EM13CHS602",
        "Qual movimento rebelde no Pará (1835–1840) reuniu populações ribeirinhas e indígenas que chegaram a tomar o poder?",
        [
            "A Sabinada, liderada por médicos e jornalistas brancos que proclamaram a república temporária baiana.",
            "A Cabanagem, marcada pela intensa participação de moradores de cabanas pobres contra as elites oligárquicas.",
            "A Farroupilha, conduzida por estancieiros criadores de gado contrários aos impostos sobre o charque gaúcho.",
            "A Balaiada, revolta de vaqueiros e sertanejos maranhenses que contestava a violência dos prefeitos locais.",
            "A Revolta dos Mercenários, conflito envolvendo marinheiros irlandeses aquartelados na corte imperial."
        ],
        "B",
        "A Cabanagem foi um dos movimentos regenciais mais sangrentos e de maior participação popular, liderado pelos cabanos no Pará."
    ),
    # q14 - Gab C
    (
        "EM13CHS603",
        "Qual manobra política articulada pelos liberais em 1840 antecipou a coroação de Dom Pedro II aos quatorze anos?",
        [
            "O Manifesto Republicano de Itu, que dissolveu o Conselho de Estado e aprovou eleições diretas.",
            "A Noite da Agonia, quando tropas fiéis ao imperador fecharam os jornais da oposição na capital.",
            "O Golpe da Maioridade, planejado para restaurar a estabilidade do poder central e conter as revoltas.",
            "O Pacto de Pedras Altas, que garantiu anistia geral aos comandantes rebeldes do extremo sul.",
            "A Revolução Federalista, que estabeleceu o parlamentarismo republicano nas províncias cafeeiras."
        ],
        "C",
        "O Golpe da Maioridade declarou Pedro II apto a governar aos 14 anos, servindo como solução de consenso das elites para restaurar a ordem."
    ),
    # q15 - Gab D
    (
        "EM13CHS601",
        "A frase de Holanda Cavalcanti 'nada mais parecido com um saquarema do que um luzia no poder' expressava:",
        [
            "A guerra irreconciliável entre partidos que defendiam o comunismo agrário e monarquistas devotos.",
            "A divergência absoluta entre paulistas que queriam a república e pernambucanos que queriam a monarquia.",
            "A separação nítida entre um partido de escravizados libertos e uma agremiação formada por banqueiros ingleses.",
            "O consenso básico das elites proprietárias e escravistas que controlavam os Partidos Liberal e Conservador.",
            "A união ideológica entre diplomatas norte-americanos e generais do exército imperial brasileiro."
        ],
        "D",
        "Liberais (luzias) e Conservadores (saquaremas) partilhavam a mesma origem social aristocrática e a defesa do latifúndio escravocrata."
    ),
    # q16 - Gab E
    (
        "EM13CHS603",
        "Por que o sistema político adotado no Segundo Reinado ficou conhecido como 'parlamentarismo às avessas'?",
        [
            "O povo elegia diretamente o Primeiro-Ministro sem que o parlamento ou o monarca pudessem vetar sua posse.",
            "O gabinete de ministros era subordinado às ordens emitidas pelos embaixadores diplomáticos da Grã-Bretanha.",
            "Os deputados tinham mandato vitalício, enquanto os senadores eram trocados a cada dois anos por sorteio.",
            "As leis orçamentárias só entravam em vigor caso fossem validadas por aclamação nas praças públicas provinciais.",
            "O Imperador escolhia o Presidente do Conselho antes das eleições, presidindo fraudes para formar maioria parlamentar."
        ],
        "E",
        "Diferente do modelo britânico, no Brasil o monarca nomeava o chefe de governo com o Poder Moderador, e este fabricava a maioria na Câmara."
    ),
    # q17 - Gab A
    (
        "EM13CHS102",
        "Qual objetivo central orientou a promulgação da Lei de Terras (Lei nº 601) pelo parlamento brasileiro em 1850?",
        [
            "Determinar que terras públicas só poderiam ser adquiridas por compra em dinheiro, barrando a posse tradicional.",
            "Distribuir parcelas de solo fértil a todos os ex-escravizados que completassem vinte anos de trabalho no campo.",
            "Conceder títulos de propriedade rural gratuitos a cada família de imigrantes que desembarcasse em Santos.",
            "Estatizar as fazendas de cana-de-açúcar falidas do Nordeste para transformá-las em granjas estatais.",
            "Proibir terminantemente a venda de lotes agrícolas para companhias de colonização estrangeiras."
        ],
        "A",
        "A Lei de Terras de 1850 extinguiu o apossamento livre, garantindo que o solo virasse mercadoria e privando imigrantes pobres de posses."
    ),
    # q18 - Gab B
    (
        "EM13CHS102",
        "Como a aprovação da Lei Eusébio de Queirós em 1850 relacionou-se diretamente com a Lei de Terras do mesmo ano?",
        [
            "A libertação imediata dos cativos transferiu toda a força de trabalho para a exploração mineral de ferro.",
            "O fim do tráfico negreiro impôs a necessidade de garantir que trabalhadores livres não tivessem acesso livre à terra.",
            "Os fazendeiros abandonaram a lavoura cafeeira para investir na compra de frotas mercantis a vapor.",
            "A Coroa utilizou os recursos economizados no tráfico para construir hospitais públicos em todas as vilas.",
            "A Marinha imperial britânica passou a patrulhar os rios internos brasileiros para proteger os colonos alemães."
        ],
        "B",
        "Sem o tráfico negreiro, os senhores temiam que trabalhadores livres se tornassem sitiantes autônomos se tivessem terra acessível."
    ),
    # q19 - Gab C
    (
        "EM13CHS603",
        "Qual foi o impacto da Guerra do Paraguai (1864–1870) sobre a posição política e institucional do Exército brasileiro?",
        [
            "A dissolução dos quartéis de artilharia e a substituição das forças armadas regulares pela Guarda Nacional.",
            "O fechamento das academias militares e o envio dos oficiais generais para estudos religiosos em Roma.",
            "O fortalecimento da oficialidade militar como grupo social coeso, crítico da monarquia e adepto do positivismo.",
            "A subordinação definitiva das patentes do exército às ordens diretas dos coronéis fazendeiros do café.",
            "O desarmamento integral das tropas de terra para priorizar investimentos exclusivos na esquadra da Marinha."
        ],
        "C",
        "A Guerra da Tríplice Aliança profissionalizou o Exército, que passou a ver o regime monárquico escravocrata como retrógrado."
    ),
    # q20 - Gab D
    (
        "EM13CHS603",
        "Qual evento desencadeou a ruptura definitiva dos cafeicultores escravistas do Vale do Paraíba com o trono imperial em 1888?",
        [
            "A criação do imposto sobre a exportação de açúcar refinado votada pela bancada parlamentar gaúcha.",
            "A nomeação de generais positivistas para governar as províncias do Rio de Janeiro e de Minas Gerais.",
            "A assinatura de tratado de paz que perdoava as dívidas fiscais contraídas pelo governo do Paraguai.",
            "A promulgação da Lei Áurea pela Princesa Isabel sem o pagamento de qualquer indenização aos proprietários.",
            "O confisco de armas de fogo e a prisão preventiva de todos os oficiais da Guarda Nacional fluminense."
        ],
        "D",
        "Sentindo-se traídos pela Coroa ao perderem a posse de seus cativos sem indenização, os fazendeiros aderiram à república por vingança."
    ),
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS601",
        "Ao examinar a tese de José Murilo de Carvalho em 'Cidadania no Brasil', o conceito de 'estadania' designa:",
        [
            "O exercício espontâneo de protestos operários contra o poder despótico de governantes provinciais.",
            "A participação intensa e direta de toda a população rural na escolha dos magistrados do Supremo Tribunal.",
            "A recusa dos cidadãos pobres em pagar impostos criados sem consulta prévia aos sindicatos profissionais.",
            "O primado absoluto dos direitos políticos sobre os direitos civis e sociais em regimes de matriz republicana.",
            "A preponderância dos direitos sociais outorgados pelo Estado em prejuízo do desenvolvimento dos direitos políticos."
        ],
        "E",
        "O historiador demonstra que o Estado imperial e republicano concedeu favores e direitos sociais antes de consolidar a cidadania política."
    ),
    # q22 - Gab A
    (
        "EM13CHS603",
        "Por qual mecanismo a Constituição outorgada de 1824 subordinou a magistratura e o Poder Legislativo à Coroa?",
        [
            "Permitia ao Imperador dissolver a Câmara dos Deputados, nomear senadores vitalícios e suspender magistrados.",
            "Obrigava todos os juízes de comarca a consultarem o comandante militar da guarnição antes de emitirem sentenças.",
            "Transferia para a Mesa da Santa Sé a aprovação final dos textos legislativos aprovados pela bancada liberal.",
            "Proibia os deputados provinciais de proporem emendas fiscais sem a permissão formal da Marinha de Guerra.",
            "Determinava que sentenças condenatórias só valessem após juramento solene de fidelidade ao príncipe regente."
        ],
        "A",
        "Através do Poder Moderador, o monarca tinha a faculdade de dissolver a Câmara, escolher senadores vitalícios e nomear juízes."
    ),
    # q23 - Gab B
    (
        "EM13CHS102",
        "Na obra 'O Tempo Saquarema', o historiador Ilmar Rohloff de Mattos caracteriza a elite dirigente conservadora como:",
        [
            "Um grupo de comerciantes urbanos radicais que defendia o fim das plantações de café e o cooperativismo.",
            "Uma classe senhorial associada à alta burocracia do Estado empenhada em manter a ordem imperial e escravocrata.",
            "Um comitê de coronéis sertanejos desprovidos de instrução formal que rejeitavam as leis escritas do Império.",
            "Uma associação secreta de juristas que lutava pela união republicana do Brasil com a Confederação Argentina.",
            "Uma vanguarda militar nacionalista contrária ao investimento de capitais britânicos em portos e ferrovias."
        ],
        "B",
        "O autor mostra que o grupo saquarema consolidou o Estado imperial como instrumento de preservação da grande propriedade escravista."
    ),
    # q24 - Gab C
    (
        "EM13CHS601",
        "Como a prática das 'eleições do bico de pena' no Império brasileiro viabilizava a manutenção do poder pelas elites?",
        [
            "Os cidadãos votavam utilizando pequenas esferas de madeira que eram conferidas por embaixadores diplomáticos.",
            "Os eleitores escravizados votavam no lugar de seus senhores com base em procurações registradas em cartório.",
            "As mesas eleitorais falsificavam atas, inventavam nomes de mortos e excluíam opositores através da coerção.",
            "O voto secreto era apurado em urnas lacradas diante de delegações enviadas pela Câmara dos Comuns de Londres.",
            "Os resultados eram decididos por meio de sorteio oracular presidido pelo bispo metropolitano da diocese."
        ],
        "C",
        "As fraudes generalizadas, apelidadas de eleições do bico de pena, garantiam que o partido que estivesse chefiando o gabinete vencesse."
    ),
    # q25 - Gab D
    (
        "EM13CHS602",
        "Qual impacto a criação do Código de Processo Criminal de 1832 produziu nas relações de poder locais do Brasil?",
        [
            "Centralizou todos os julgamentos de homicídio na Corte do Rio de Janeiro sob comando de ministros togados.",
            "Subordinou os chefes de família rurais aos delegados sindicais indicados pelas cooperativas artesanais.",
            "Extinguiu a propriedade privada das sesmarias ocupadas sem cultivo e dividiu os lotes entre posseiros.",
            "Ampliou o poder dos juízes de paz eleitos localmente, fortalecendo o mando político dos potentados agrários.",
            "Transferiu o comando das forças policiais do interior para capitães da Guarda Imperial do Palácio de São Cristóvão."
        ],
        "D",
        "O Código de 1832 outorgou amplas funções judiciais e policiais aos juízes de paz, convertendo o cargo em arma política das oligarquias locais."
    ),
    # q26 - Gab E
    (
        "EM13CHS603",
        "Por qual razão a Lei de Interpretação do Ato Adicional (1840) marcou a consolidação do chamado Regresso Conservador?",
        [
            "Extinguiu a monarquia constitucional e proclamou a República Federativa sob a presidência do padre Feijó.",
            "Permitiu que cada província decretasse a emancipação irrestrita de suas populações escravizadas sem autorização.",
            "Proibiu a exportação de café para o mercado norte-americano para forçar o consumo de alimentos no território.",
            "Restabeleceu o recrutamento forçado de sertanejos pobres para as guerras civis travadas no interior da Bolívia.",
            "Retirou competências judiciais das províncias e devolveu o controle da polícia e da justiça ao governo central."
        ],
        "E",
        "A Lei de Interpretação de 1840 neutralizou a descentralização do Ato Adicional, recentralizando as forças policiais na capital."
    ),
    # q27 - Gab A
    (
        "EM13CHS102",
        "De acordo com a análise sociológica de José de Souza Martins, a Lei de Terras de 1850 inaugurou no Brasil:",
        [
            "O cativeiro da terra, que substituiu o cativeiro do homem para garantir que o trabalhador continuasse dependente.",
            "A reforma agrária comunal, assegurando que todo lavrador pobre recebesse uma sesmaria cultivável no sertão.",
            "A abolição antecipada da escravidão por meio da compra forçada da alforria com recursos de impostos rurais.",
            "O colapso da lavoura exportadora em virtude da fuga generalizada de imigrantes europeus para o interior.",
            "A nacionalização das matas virgens para convertê-las em reservas ecológicas de proteção ambiental contínua."
        ],
        "A",
        "Martins destaca que, diante da futura abolição da escravidão, a classe dominante fechou o acesso à terra para subjugar o trabalho livre."
    ),
    # q28 - Gab B
    (
        "EM13CHS603",
        "O conflito político conhecido como Questão Religiosa na década de 1870 envolveu diretamente a tensão entre:",
        [
            "Missionários protestantes ingleses e sacerdotes jesuítas pelo controle dos colégios da ordem franciscana.",
            "A encíclica ultramontana papal contrária à maçonaria e a recusa do Império em reconhecê-la via beneplácito régio.",
            "Comunidades de terreiro de candomblé e a cúpula da Guarda Nacional pelo direito a rituais funerários públicos.",
            "Bispos católicos e generais do exército pela posse de terras férteis confiscadas aos soldados paraguaios.",
            "Padres do sertão nordestino e governadores provinciais pela arrecadação de tributos cobrados em feiras livres."
        ],
        "B",
        "A prisão dos bispos de Olinda e Belém por punirem maçons sem o beneplácito imperial gerou forte ruptura entre a Igreja e Pedro II."
    ),
    # q29 - Gab C
    (
        "EM13CHS603",
        "Qual princípio teórico do positivismo comtiano exerceu forte influência na oficialidade militar brasileira após 1870?",
        [
            "A necessidade de revoluções camponesas armadas para destruir as fábricas modernas e restaurar o pastoreio.",
            "A subordinação irrestrita de todas as leis da ciência experimental aos dogmas milenares da teologia cristã.",
            "A ideia de que o progresso material e a ordem política deveriam ser conduzidos por elites técnicas e científicas.",
            "A defesa da anarquia individualista com extinção de tribunais, parlamentos e forças policiais permanentes.",
            "A proposta de confederar o Brasil aos reinos absolutistas do oriente para banir o constitucionalismo liberal."
        ],
        "C",
        "Militares como Benjamin Constant viam no positivismo a justificativa para um Estado forte e modernizador, imune à politicagem imperial."
    ),
    # q30 - Gab D
    (
        "EM13CHS601",
        "Por que o Partido Republicano Paulista (PRP), fundado na Convenção de Itu em 1873, diferia dos republicanos radicais do Rio de Janeiro?",
        [
            "Defendia a abolição imediata da escravidão sem compensação financeira e a tomada armada do Palácio da Boa Vista.",
            "Exigia o fechamento das ferrovias inglesas e a entrega das lavouras cafeeiras aos colonos assalariados alemães.",
            "Propunha a eleição de uma assembleia operária soberana com exclusão dos proprietários rurais do colégio de votantes.",
            "Representava cafeicultores do Oeste Paulista interessados em federalismo fiscal, mantendo cautela quanto à escravidão.",
            "Pretendia transformar o território de São Paulo em um principado autônomo governado por nobres austríacos."
        ],
        "D",
        "O republicanismo paulista ligava-se aos interesses dos barões do café do Oeste Paulista, priorizando autonomia provincial e lucro."
    ),
    # q31 - Gab E
    (
        "EM13CHS603",
        "Qual episódio marcou a chamada Questão Militar na década de 1880, abalando a lealdade das tropas à monarquia?",
        [
            "A deserção em massa de marinheiros da Armada imperial para fundar quilombos rurais no sertão de Goiás.",
            "O confisco de espadas e fardas de oficiais que se recusavam a frequentar bailes no Paço da Princesa Isabel.",
            "A proibição papal de que militares usassem condecorações em templos católicos sem autorização eclesiástica.",
            "A ordem de prisão emitida pelo Congresso contra o Marechal Deodoro por importar cavalos de montaria argentinos.",
            "A punição disciplinar imposta pelo gabinete civil a oficiais que debatiam temas políticos na imprensa pública."
        ],
        "E",
        "O atrito entre o Ministério da Guerra e oficiais como Sena Madureira e Deodoro por manifestações públicas acelerou o levante republicano."
    ),
    # q32 - Gab A
    (
        "EM13CHS102",
        "Em 'A Construção da Ordem', José Murilo de Carvalho demonstra que a elite política que unificou o Império brasileiro era formada por:",
        [
            "Bacharéis em Direito formados principalmente na Universidade de Coimbra, portadores de uma cultura jurídica comum.",
            "Comerciantes mascates sem curso superior que compravam cartas de nobreza emitidas pela embaixada lusitana.",
            "Capitães do exército colonial que enriqueceram com o saque de minas de prata durante a invasão do Prata.",
            "Engenheiros politécnicos britânicos encarregados de construir portos e administrar ferrovias provinciais.",
            "Mestres de embarcações que controlavam os navios do tráfico negreiro entre Luanda e o porto de Salvador."
        ],
        "A",
        "A homogeneidade da elite imperial devia-se à formação jurídica comum em Coimbra, que consolidou um projeto burocrático unificado."
    ),
    # q33 - Gab B
    (
        "EM13CHS603",
        "A crise do Gabinete Zacarias em 1868 revelou a mecânica do Poder Moderador ao provocar:",
        [
            "A dissolução voluntária da Câmara dos Lordes por decreto assinado pelo parlamento da Grã-Bretanha.",
            "A derrubada de um gabinete liberal com maioria parlamentar e a nomeação de um ministério conservador pelo Imperador.",
            "A proclamação imediata da república federalista pelos deputados liberais rebelados na província da Bahia.",
            "A entrega da esquadra de guerra do Rio de Janeiro ao comando de almirantes mercenários norte-americanos.",
            "O julgamento militar do Imperador por traição patriótica perante os jurados do Supremo Tribunal de Justiça."
        ],
        "B",
        "Pedro II destituiu o gabinete de Zacarias mesmo este contando com maioria na Câmara, provocando o surgimento do Manifesto Republicano de 1870."
    ),
    # q34 - Gab C
    (
        "EM13CHS601",
        "Qual distinção social e política a Constituição de 1824 estabeleceu entre os cidadãos chamados 'votantes' e 'eleitores'?",
        [
            "Votantes escolhiam o Imperador diretamente, enquanto eleitores escolhiam apenas os juízes de paz de cada bairro.",
            "Votantes precisavam ser alfabetizados em francês, enquanto eleitores precisavam comprovar casamento religioso católico.",
            "Votantes votavam na primeira fase paroquial (100 mil-réis) e eleitores participavam da segunda fase provincial (200 mil-réis).",
            "Votantes eram recrutados exclusivamente entre escravizados alforriados, enquanto eleitores eram nobres titulados.",
            "Votantes eram donos de fábricas urbanas, enquanto eleitores eram padres seculares mantidos pela folha da Coroa."
        ],
        "C",
        "O sistema eleitoral imperial funcionava em dois graus: votantes (100 mil-réis) elegiam o colégio de eleitores de província (200 mil-réis)."
    ),
    # q35 - Gab D
    (
        "EM13CHS602",
        "Durante a Regência Una do padre Diogo Antônio Feijó (1835–1837), as tensões políticas acentuaram-se em virtude de:",
        [
            "Sua tentativa de confiscar as propriedades rurais da Igreja Católica para entregá-las a sindicatos operários.",
            "Sua renúncia formal à soberania nacional sobre as províncias do norte em favor do reino da Espanha.",
            "Seu projeto de armar regimentos infantis para combater as frotas de corsários franceses em Cabo Frio.",
            "Sua oposição aos regressistas conservadores e sua incapacidade de sufocar a Cabanagem e a Farroupilha.",
            "Seu decreto restabelecendo a cobrança de dízimos feudais medievais sobre o transporte fluvial no rio Tietê."
        ],
        "D",
        "Isolado no Congresso e enfrentando a eclosão simultânea de violentas revoltas provinciais, Feijó não resistiu às pressões e renunciou."
    ),
    # q36 - Gab E
    (
        "EM13CHS102",
        "Em 'O Cativeiro da Terra', José de Souza Martins aponta que a concessão de terras públicas pelo Estado imperial brasileiro visava:",
        [
            "Garantir a autonomia alimentar de lavradores nacionais que recusavam o trabalho assalariado na cana.",
            "Criar uma classe média rural de ex-cativos dotada de títulos de propriedade legalmente invioláveis.",
            "Distribuir o solo fértil de forma equilibrada entre cooperativas formadas por artesãos e operários urbanos.",
            "Subsidiar pequenas comunidades camponesas indígenas para que pudessem competir com os cafeicultores.",
            "Valorizar o patrimônio das oligarquias senhoriais, impedindo que o imigrante europeu adquirisse terra sem capital vultoso."
        ],
        "E",
        "Ao estabelecer preços elevados e pagamento à vista em dinheiro, a lei forçou os imigrantes a se submeterem ao colonato nas fazendas de café."
    ),
    # q37 - Gab A
    (
        "EM13CHS603",
        "Como a imprensa da época e a literatura de Machado de Assis retrataram a relação entre o Estado imperial e os cidadãos?",
        [
            "Evidenciando o clientelismo, o favoritismo cortesão e a superficialidade dos princípios liberais na sociedade escravocrata.",
            "Exaltando a pureza moral das eleições parlamentares e a ausência absoluta de corrupção nos ministérios.",
            "Defendendo a censura militar imediata contra todos os jornais diários que publicassem contos em folhetins.",
            "Demonstrando que os cativos exerciam controle sobre a política imperial através de votos secretos na capital.",
            "Denunciando a conspiração de embaixadores franceses para impor o teatro de ópera italiana nas senzalas."
        ],
        "A",
        "Machado de Assis desmascarou em suas obras a retórica vazia da elite imperial, que adotava fachada liberal convivendo com o cativeiro."
    ),
    # q38 - Gab B
    (
        "EM13CHS602",
        "A Balaiada, eclodida na província do Maranhão entre 1838 e 1841, distinguiu-se de outras revoltas regenciais por reunir:",
        [
            "Grandes latifundiários e comerciantes portugueses que pretendiam restabelecer o domínio colonial de Lisboa.",
            "Sertanejos empobrecidos, vaqueiros e milhares de escravizados quilombolas sob a liderança de Preto Cosme.",
            "Oficiais generais da Marinha de Guerra inconformados com os baixos soldos pagos aos comandantes da capital.",
            "Empresários industriais têxteis que exigiam a expulsão imediata de investidores bancários britânicos.",
            "Bacharéis em Direito e diplomatas que propunham a anexação do Maranhão à Confederação Peruana."
        ],
        "B",
        "A Balaiada uniu setores populares marginalizados, artesãos e escravizados rebelados do quilombo liderado por Preto Cosme contra os desmandos oligárquicos."
    ),
    # q39 - Gab C
    (
        "EM13CHS602",
        "A revolta dos Farrapos no Rio Grande do Sul (1835–1845) expressou descontentamentos econômicos regionais vinculados a:",
        [
            "Altos impostos alfandegários sobre o café exportado para a Europa através do porto fluvial de Rio Grande.",
            "Proibição do uso de cavalos em propriedades rurais emitidas pelo Ministério da Justiça do Rio de Janeiro.",
            "Tarifas alfandegárias nacionais que taxavam o charque gaúcho mais pesadamente do que o charque platino importado.",
            "Cobrança obrigatória de tributos em barras de ouro sobre o comércio de algodão com tecelagens inglesas.",
            "Tentativa do governo regencial de desapropriar as estâncias de gado para entregá-las a soldados libertos."
        ],
        "C",
        "Os estancieiros sulistas protestavam contra a desvantagem comercial do charque gaúcho diante da concorrência do Uruguai e Argentina."
    ),
    # q40 - Gab D
    (
        "EM13CHS603",
        "Por qual razão a proclamação da República em 15 de novembro de 1889 é caracterizada pela historiografia como um golpe militar sem participação popular?",
        [
            "Milhares de cidadãos participaram de barricadas armadas defendendo a monarquia até a expulsão dos generais.",
            "A decisão de dissolver o império foi tomada por votação em plebiscito secreto convocado em todas as comarcas.",
            "As associações operárias exigiram a coroação da Princesa Isabel, mas foram reprimidas pela frota da Marinha britânica.",
            "A marcha militar liderada por Deodoro afastou o ministério imperial sem mobilização cívica, assistida 'bestializada' pelo povo.",
            "Os governadores provinciais proclamaram repúblicas independentes locais, recusando a liderança da capital federal."
        ],
        "D",
        "Aristides Lobo registrou que o povo assistiu ao episódio 'bestializado', supondo que a movimentação de tropas se tratava de um desfile militar."
    ),
]

# 20 Difíceis (q41-q60)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS603",
        "Ao examinar a arquitetura constitucional de 1824, como o Poder Moderador formulado a partir das ideias de Benjamin Constant foi transfigurado na prática política de Dom Pedro I?",
        [
            "Transformou-se em uma corte arbitral independente eleita pelo voto secreto de todos os cidadãos das províncias.",
            "Passou a atuar como um conselho de sábios eclesiásticos subordinado aos tratados diplomáticos assinados com Roma.",
            "Converteu-se em uma agência fiscal encarregada de confiscar os patrimônios de comerciantes lusitanos devedores.",
            "Tornou-se um poder representativo descentralizado, cedendo o controle das províncias aos comandantes da Guarda Nacional.",
            "Deixou de ser um 'poder neutro' equilibrador e converteu-se em instrumento imperial de intervenção e tutela soberana."
        ],
        "E",
        "- **Etapa 1:** Compreender a teoria original de Benjamin Constant sobre o 'poder neutro' como amortecedor de conflitos entre os poderes.\n- **Etapa 2:** Analisar a redação do artigo 98 da Carta de 1824 e o exercício prático por Pedro I e Pedro II.\n- **Etapa 3:** Concluir que a concentração de faculdades (dissolução, vetos e nomeações) garantiu a supremacia do Executivo sobre o Legislativo."
    ),
    # q42 - Gab A
    (
        "EM13CHS601",
        "A tese de Miriam Dolhnikoff em 'O Pacto Imperial' contesta a visão tradicional de centralismo absoluto do Segundo Reinado ao argumentar que:",
        [
            "O Império construiu um arranjo federativo pragmático, conferindo às elites provinciais autonomia legislativa e fiscal.",
            "O poder imperial foi dissolvido em 1850 com a transferência do governo do país para a província de São Paulo.",
            "As oligarquias provinciais nunca aceitaram as decisões tomadas pela Câmara dos Deputados sediada na Corte.",
            "O café do Vale do Paraíba perdeu totalmente o peso econômico após a criação das Assembleias Provinciais em 1834.",
            "O governo central proibiu que as províncias do sul cobrassem qualquer espécie de imposto sobre gado e charque."
        ],
        "A",
        "- **Etapa 1:** Analisar a tese de Dolhnikoff sobre as relações entre centro e províncias no Império.\n- **Etapa 2:** Identificar a manutenção das Assembleias Provinciais após as reformas regenciais de 1834 e 1840.\n- **Etapa 3:** Reconhecer que o sucesso do Estado imperial residiu em acomodar os interesses das elites locais, pactuando a governabilidade."
    ),
    # q43 - Gab B
    (
        "EM13CHS102",
        "A correlação entre a Lei Eusébio de Queirós e a Lei de Terras, ambas de 1850, demonstra que a transição para o trabalho livre no Brasil estruturou-se para:",
        [
            "Garantir a divisão de sesmarias abandonadas com colonos estrangeiros e cativos libertos mediante posse direta.",
            "Substituir a compra de braços cativos pela compra da terra, impedindo que trabalhadores livres virassem posseiros autônomos.",
            "Incentivar o êxodo rural imediato das famílias de imigrantes para as indústrias automobilísticas da capital.",
            "Reduzir o poder político dos fazendeiros cafeeiros do Oeste Paulista em benefício dos pecuaristas do sertão.",
            "Transferir o patrimônio das ordens religiosas católicas para companhias ferroviárias administradas pela corte inglesa."
        ],
        "B",
        "- **Etapa 1:** Observar a simultaneidade temporal das duas leis promulgadas no mesmo mês de setembro de 1850.\n- **Etapa 2:** Entender que o fim do tráfico negreiro direcionou capitais mercantis para a posse fundiária monopolizada.\n- **Etapa 3:** Concluir que a terra precificada reteve os imigrantes nas lavouras sob regime de colonato pela impossibilidade de comprar lotes."
    ),
    # q44 - Gab C
    (
        "EM13CHS602",
        "As rebeliões do Período Regencial (1831–1840) apresentaram diferentes horizontes sociais. A comparação entre a Farroupilha e a Cabanagem evidencia que:",
        [
            "Ambas foram lideradas por escravizados rebeldes que exigiam a expulsão de todos os proprietários brancos do país.",
            "A Farroupilha pretendia a coroação imediata de um imperador absolutista, enquanto a Cabanagem apoiava a corte portuguesa.",
            "A Farroupilha foi conduzida por estancieiros com reivindicações fiscais, enquanto a Cabanagem foi uma insurgência popular sangrenta.",
            "Os dois movimentos recusavam o regime republicano e lutavam pelo restabelecimento da dinastia de Bragança no trono.",
            "Os comandantes da Cabanagem receberam anistia e altos cargos militares, enquanto os líderes farroupilhas foram todos executados."
        ],
        "C",
        "- **Etapa 1:** Identificar o perfil de classe dos protagonistas: estancieiros no RS versus indígenas, mestiços e ribeirinhos no Pará.\n- **Etapa 2:** Analisar o tratamento estatal dispensado a cada um: negociação e anistia para os farroupilhas e extermínio militar para os cabanos.\n- **Etapa 3:** Constatar que o pacto de classe do Império preservava as elites regionais, mas reprimia duramente os movimentos das camadas populares."
    ),
    # q45 - Gab D
    (
        "EM13CHS603",
        "Ao examinar a transição do trabalho cativo para o trabalho livre na cafeicultura do Oeste Paulista, verifica-se que o sistema de colonato superou o sistema de parceria porque:",
        [
            "Os proprietários concordaram em doar metade das fazendas de café aos imigrantes suíços logo no desembarque.",
            "Os trabalhadores italianos aceitaram prestar trabalho escravo perpétuo em troca de alimentação nas senzalas.",
            "A Coroa imperial assumiu o pagamento de aposentadorias precoces para todos os operários das estradas de ferro.",
            "O colonato combinava um salário fixo pelo trato dos cafezais com remuneração por colheita e permissão para plantio de subsistência.",
            "O governo italiano enviou regimentos militares para policiar o cumprimento rigoroso dos contratos senhoriais."
        ],
        "D",
        "- **Etapa 1:** Analisar o fracasso do sistema pioneiro de parceria do Senador Vergueiro devido ao endividamento escorchante dos colonos.\n- **Etapa 2:** Compreender a dinâmica do colonato: subsídio público de transporte, salário misto e lavoura entre as fileiras de café.\n- **Etapa 3:** Reconhecer que o colonato estabilizou a oferta de força de trabalho para os cafeicultores paulistas em expansão."
    ),
    # q46 - Gab E
    (
        "EM13CHS601",
        "Em 'Os Donos do Poder', Raymundo Faoro analisa a formação do Estado imperial brasileiro sob a categoria sociológica do estamento burocrático e do patrimonialismo, caracterizados por:",
        [
            "Um modelo democrático de base comunal onde todas as leis provinciais nasciam de assembleias deliberativas sindicais.",
            "A ausência completa de corpo funcional público, sendo os impostos arrecadados por voluntários sorteados anualmente.",
            "A subordinação do Estado a uma ditadura de banqueiros estrangeiros que ditavam as tarifas alfandegárias de Santos.",
            "Uma federação descentralizada na qual cada município mantinha sua própria moeda de prata e seu tribunal militar.",
            "Uma camada dirigente que se apropria do aparelho estatal para governar a sociedade de cima para baixo em benefício próprio."
        ],
        "E",
        "- **Etapa 1:** Compreender os conceitos weberianos de patrimonialismo e estamento mobilizados por Raymundo Faoro.\n- **Etapa 2:** Analisar a simbiose entre Coroa, bacharéis e cartórios que operava como corpo dirigente coeso.\n- **Etapa 3:** Concluir que a estrutura estatal sobrepunha-se à sociedade civil, tutelando o mercado e preservando hierarquias de privilégio."
    ),
    # q47 - Gab A
    (
        "EM13CHS603",
        "A participação de ex-escravizados e escravizados na Guerra do Paraguai como 'Voluntários da Pátria' impactou o debate sobre a abolição ao demonstrar:",
        [
            "A contradição insustentável de exigir que homens servis dessem a vida pela pátria enquanto permaneciam juridicamente cativos.",
            "A eficácia da monarquia em armar milícias negras para combater os liberais nas cidades portuárias do Nordeste.",
            "O desinteresse absoluto dos negros em obter a liberdade jurídica, preferindo a permanência nos quartéis do Prata.",
            "A concordância de todos os senhores de engenho em libertar suas forças produtivas em agradecimento aos tratados de paz.",
            "A recusa do comando do exército brasileiro em admitir soldados negros em suas linhas de infantaria e cavalaria."
        ],
        "A",
        "- **Etapa 1:** Analisar o recrutamento massivo de cativos enviados pelos senhores em troca de títulos e promessas de alforria pós-guerra.\n- **Etapa 2:** Perceber a convivência nos acampamentos entre oficiais do exército e combatentes negros em condições heroicas.\n- **Etapa 3:** Identificar a tomada de consciência da corporação militar contra a vergonha nacional representada pela instituição servil."
    ),
    # q48 - Gab B
    (
        "EM13CHS601",
        "A Lei Saraiva de 1881 introduziu a eleição direta no Império, mas provocou um recuo dramático no corpo de votantes porque:",
        [
            "Determinou que apenas cidadãos pertencentes ao alto clero da Igreja Católica poderiam votar nas capitais.",
            "Proibiu o voto dos analfabetos, reduzindo o eleitorado nacional de mais de dez por cento para menos de um por cento.",
            "Exigiu que todos os eleitores apresentassem comprovante de compra de títulos da dívida pública inglesa.",
            "Permitiu apenas a participação de proprietários rurais que comprovassem possuir ferrovias particulares.",
            "Concedeu o voto apenas a mulheres casadas que trabalhassem na administração pública central."
        ],
        "B",
        "- **Etapa 1:** Compreender a transição do sistema de dois graus para a eleição direta promovida pela Lei Saraiva.\n- **Etapa 2:** Analisar a cláusula de exclusão dos analfabetos em um país onde a esmagadora maioria da população não sabia ler.\n- **Etapa 3:** Concluir que a modernização formal das regras eleitorais aprofundou a exclusão política das camadas pobres."
    ),
    # q49 - Gab C
    (
        "EM13CHS603",
        "A crise do Segundo Reinado na década de 1880 resultou da perda simultânea de sustentação do trono nos três pilares fundamentais do Império, que eram:",
        [
            "Os sindicatos fabris urbanos, a imprensa socialista revolucionária e a nobreza de corte francesa.",
            "As companhias de navegação alemãs, os bancos de investimento da Bélgica e as universidades do interior.",
            "A Igreja Católica (Questão Religiosa), o Exército (Questão Militar) e a oligarquia escravocrata (Abolição de 1888).",
            "A Marinha de Guerra mercante, as nações indígenas do Centro-Oeste e as guildas de artesãos paulistas.",
            "Os bispos protestantes da Inglaterra, os embaixadores da Confederação Americana e os imigrantes suíços."
        ],
        "C",
        "- **Etapa 1:** Analisar os pilares tradicionais que sustentavam a ordem imperial desde 1840: Igreja, Exército e classe senhorial.\n- **Etapa 2:** Mapear os conflitos sucessivos: o choque com o clero (1872-1875), o atrito com os oficiais militares e a quebra do pacto com os fazendeiros.\n- **Etapa 3:** Concluir que o trono ficou completamente isolado em novembro de 1889, tornando o golpe uma formalidade sem defensores."
    ),
    # q50 - Gab D
    (
        "EM13CHS102",
        "O Manifesto Republicano de 1870 continha a célebre frase: 'Somos da América e queremos ser americanos'. Essa proclamação sintetizava a rejeição ao:",
        [
            "Comércio internacional de manufaturas têxteis realizado pelas frotas marítimas com os Estados Unidos.",
            "Modelo de produção agrícola baseado na introdução de tratores e arados mecânicos nos canaviais nordestinos.",
            "Uso da língua portuguesa falada no cotidiano em favor do aprendizado obrigatório do francês nas escolas.",
            "Excepcionalismo monárquico brasileiro, considerado uma anomalia anacrônica cercada por repúblicas nas Américas.",
            "Investimento de capitais bancários vindos de investidores de Londres para modernizar os portos atlânticos."
        ],
        "D",
        "- **Etapa 1:** Contextualizar o documento de 1870 redigido por liberais radicais dissidentes após a crise do Gabinete Zacarias.\n- **Etapa 2:** Analisar a autodefinição geopolítica: denunciar a monarquia e o Poder Moderador como resíduos absolutistas europeus.\n- **Etapa 3:** Reconhecer a reivindicação do federalismo republicano nos moldes dos Estados Unidos e das repúblicas vizinhas."
    ),
    # q51 - Gab E
    (
        "EM13CHS603",
        "A contradição entre a adoção formal do ideário liberal e a manutenção estrutural da escravidão no Império brasileiro é explicada pela historiografia como:",
        [
            "Um erro grosseiro dos deputados que desconheciam as obras de pensadores iluministas europeus.",
            "Uma recusa sistemática de cumprir as ordens militares emitidas pela rainha Vitória da Grã-Bretanha.",
            "Uma imposição das ordens monásticas católicas que exigiam o cativeiro para a catequese dos povos africanos.",
            "Um plano conspiratório de mercadores lusitanos para impedir a chegada de fábricas industriais em Minas Gerais.",
            "A adoção de 'ideias fora do lugar', nas quais o vocabulário liberal servia para legitimar a dominação de uma oligarquia escravocrata."
        ],
        "E",
        "- **Etapa 1:** Analisar o célebre ensaio de Roberto Schwarz sobre as 'ideias fora do lugar' no Brasil oitocentista.\n- **Etapa 2:** Identificar a coexistência entre o discurso de direitos individuais e a prática da exploração do trabalho cativo.\n- **Etapa 3:** Concluir que o liberalismo brasileiro foi moldado para defender a propriedade privada (inclusive de pessoas) contra o Estado."
    ),
    # q52 - Gab A
    (
        "EM13CHS601",
        "A abolição gradual da escravidão por meio de leis parciais (Ventre Livre em 1871 e Sexagenários em 1885) expressou uma estratégia das elites agrárias para:",
        [
            "Adiar ao máximo o fim do cativeiro, controlando a transição de forma lenta e sem abalar as bases do latifúndio.",
            "Confiscar imediatamente os cafezais falidos do Vale do Paraíba para assentamento de ex-combatentes do Paraguai.",
            "Acelerar a revolução socialista no campo mediante a transferência dos canaviais para cooperativas de ex-cativos.",
            "Entregar o governo de províncias agrícolas a embaixadores diplomáticos indicados pelo parlamento britânico.",
            "Substituir os cultivos de exportação por florestas nativas destinadas ao extrativismo vegetal da borracha."
        ],
        "A",
        "- **Etapa 1:** Compreender a resistência parlamentar senhorial às pressões abolicionistas populares e britânicas.\n- **Etapa 2:** Analisar o conteúdo protelatório das leis de 1871 e 1885, que previam indenizações e prestação de serviços continuados.\n- **Etapa 3:** Constatar que o reformismo pelo alto buscava evitar a ruptura revolucionária e a desvalorização repentina dos patrimônios."
    ),
    # q53 - Gab B
    (
        "EM13CHS602",
        "O fenômeno do 'coronelismo', cujas raízes aprofundaram-se no Império com a Guarda Nacional, apoiava-se estruturalmente na:",
        [
            "Autonomia sindical dos trabalhadores rurais que escolhiam seus prefeitos por sufrágio universal direto.",
            "Relação de dependência pessoal e clientelismo entre o grande proprietário da terra e a população despossuída.",
            "Criação de indústrias bélicas estatais mantidas nos municípios sob fiscalização do Ministério da Fazenda.",
            "Proibição do porte de armas de fogo por capatazes e jagunços contratados por estancieiros do interior.",
            "Distribuição paritária de recursos fiscais arrecadados nos portos diretamente para as escolas primárias sertanejas."
        ],
        "B",
        "- **Etapa 1:** Rastrear a origem institucional da patente de coronel concedida a grandes latifundiários a partir de 1831.\n- **Etapa 2:** Analisar a ausência do Estado institucionalizado no interior, suprida pela força privada dos potentados rurais.\n- **Etapa 3:** Concluir que o coronelismo articulou monopólio da terra, violência privada e controle dos votos paroquiais."
    ),
    # q54 - Gab C
    (
        "EM13CHS603",
        "A Revolução Praieira de 1848 em Pernambuco destacou-se no cenário imperial por apresentar demandas avançadas contidas no 'Manifesto ao Mundo', entre as quais:",
        [
            "A restauração da união política com o Reino de Portugal e a entrega dos portos do Nordeste à corte de Lisboa.",
            "A extinção do catolicismo como religião permitida e a obrigação do ateísmo científico para todos os magistrados.",
            "O voto livre e universal do povo brasileiro, a plena liberdade de imprensa e a nacionalização do comércio varejista.",
            "A dissolução do exército regular em benefício de mercenários suíços contratados pelas usinas açucareiras.",
            "A transformação do território de Pernambuco em um protetorado militar governado pela marinha dos Países Baixos."
        ],
        "C",
        "- **Etapa 1:** Contextualizar a Revolução Praieira no bojo da 'Primavera dos Povos' europeia de 1848.\n- **Etapa 2:** Analisar as reivindicações do Manifesto ao Mundo: fim do Poder Moderador, comércio aos nacionais e voto amplo.\n- **Etapa 3:** Reconhecer o caráter radical do liberalismo praieiro em confronto com o monopólio mercantil lusitano e a centralização imperial."
    ),
    # q55 - Gab D
    (
        "EM13CHS601",
        "A política de Conciliação articulada pelo Marquês de Paraná durante o Segundo Reinado (1853–1857) teve como principal objetivo prático:",
        [
            "Declarar a guerra imediata contra a Confederação Argentina para anexar as províncias do norte platino.",
            "Abolir a Câmara dos Deputados e instituir uma ditadura militar permanente chefiada pelo Duque de Caxias.",
            "Aprovar a emancipação irrestrita de todos os cativos nascidos no território das províncias cafeeiras do Sul.",
            "Unir liberais e conservadores moderados em um mesmo ministério para neutralizar disputas partidárias e garantir a governabilidade.",
            "Transferir a capital do Império para a cidade de Salvador para agradar os barões do tabaco e do açúcar."
        ],
        "D",
        "- **Etapa 1:** Compreender o cenário de relativa estabilidade econômica propiciado pela expansão do café no Vale do Paraíba.\n- **Etapa 2:** Analisar a proposta ministerial do Marquês de Paraná de superar rivalidades estéreis entre luzias e saquaremas.\n- **Etapa 3:** Identificar que a conciliação consolidou o pacto oligárquico de cúpula sob a supervisão arbitral de Dom Pedro II."
    ),
    # q56 - Gab E
    (
        "EM13CHS102",
        "Em 'Da Monarquia à República', a historiadora Emília Viotti da Costa argumenta que a queda do Império em 1889 representou:",
        [
            "Uma revolução democrática de massas que transformou os camponeses sem-terra nos verdadeiros donos do país.",
            "A vitória dos escravizados libertos que se organizaram em conselhos populares para comandar a economia federal.",
            "O colapso da produção cafeeira nacional e a imediata reorientação do comércio externo para bens manufaturados.",
            "A restauração dos privilégios hereditários dos nobres portugueses expulsos pelas revoluções do início do século.",
            "Uma reacomodação das elites dominantes, na qual a oligarquia cafeeira paulista assumiu a hegemonia política republicana."
        ],
        "E",
        "- **Etapa 1:** Analisar a tese de Viotti da Costa sobre a transição conservadora de regimes políticos no Brasil.\n- **Etapa 2:** Observar a marginalização do campesinato pobre e dos libertos nas novas estruturas da República Velha.\n- **Etapa 3:** Concluir que a proclamação foi uma modernização conservadora que transferiu o centro decisório para os barões paulistas."
    ),
    # q57 - Gab A
    (
        "EM13CHS603",
        "Ao avaliar o papel do Exército na derrocada da monarquia, a historiografia aponta que a corporação se percebia como:",
        [
            "O verdadeiro poder moral e modernizador da nação, encarregado de salvar o país da decadência dos políticos civis corruptos.",
            "Um mero instrumento armado a serviço da defesa das ordens eclesiásticas e dos interesses patrimoniais da nobreza de corte.",
            "Um contingente subordinado às câmaras municipais do interior para perseguir colonos imigrantes em greve.",
            "Uma força leal aos tratados de amizade com a Inglaterra, disposta a manter o imperador a qualquer custo.",
            "Uma assembleia de soldados operários que defendia a divisão imediata de todos os latifúndios cafeeiros do país."
        ],
        "A",
        "- **Etapa 1:** Analisar a formação ideológica dos cadetes da Escola Militar da Praia Vermelha sob a cátedra de Benjamin Constant.\n- **Etapa 2:** Identificar a difusão do ideal republicano-positivista de 'soldado-cidadão' investido de missão cívica regeneradora.\n- **Etapa 3:** Reconhecer que a oficialidade rejeitava a subordinação a gabinetes civis do Império, vendo-se como vanguarda patriótica."
    ),
    # q58 - Gab B
    (
        "EM13CHS601",
        "A persistência do voto aberto (não secreto) durante todo o Império brasileiro constituiu elemento decisivo para:",
        [
            "Garantir a total transparência dos escrutínios sem que chefes políticos locais pudessem exercer qualquer tipo de influência.",
            "Viabilizar o controle coercitivo e a intimidação das vontades eleitorais pelas redes de clientela dos potentados agrários.",
            "Permitir que escravizados domésticos votassem livremente contra as recomendações públicas emitidas por seus senhores.",
            "Impedir que juízes togados participassem da conferência das urnas nas capitais provinciais do Centro-Sul.",
            "Submeter a contagem das cédulas à fiscalização de embaixadores diplomáticos estrangeiros residentes na corte."
        ],
        "B",
        "- **Etapa 1:** Compreender o funcionamento do voto aberto e público diante das mesas eleitorais paroquiais.\n- **Etapa 2:** Analisar a vulnerabilidade social dos cidadãos comuns frente aos grandes proprietários de terras e comandantes da Guarda Nacional.\n- **Etapa 3:** Concluir que a publicidade do voto era engrenagem essencial para a reprodução da dominação senhorial e do cabresto."
    ),
    # q59 - Gab C
    (
        "EM13CHS602",
        "A Guerra dos Farrapos terminou em 1845 com a assinatura do Tratado de Ponche Verde, cujas condições comprovaram que o poder central imperial:",
        [
            "Determinou o fuzilamento sumário de todos os estancieiros rebeldes e o confisco imediato de seus rebanhos de gado.",
            "Concedeu a independência internacional irrevogável à República Rio-Grandense com fronteiras no rio da Prata.",
            "Adotou uma postura de conciliação com as elites do sul, incorporando oficiais rebeldes ao exército imperial e taxando o charque platino.",
            "Proibiu o cultivo de trigo e arroz nos pampas gaúchos para favorecer importações vindas de colônias britânicas.",
            "Entregou o comando militar da província do Rio Grande do Sul a generais mercenários contratados na Alemanha."
        ],
        "C",
        "- **Etapa 1:** Analisar a diplomacia do Barão de Caxias na pacificação do extremo sul brasileiro.\n- **Etapa 2:** Identificar as cláusulas do acordo: anistia, absorção de patentes farroupilhas e proteção alfandegária ao charque nacional.\n- **Etapa 3:** Constatar a prioridade do Império em assegurar a lealdade da fronteira sul contra as ameaças de caudilhos platinos."
    ),
    # q60 - Gab D
    (
        "EM13CHS603",
        "Em síntese, o Estado Nacional imperial brasileiro (1822–1889) construiu sua estabilidade política sustentando-se na mútua dependência entre:",
        [
            "As cooperativas camponesas do interior e as corporações industriais têxteis da capital federal.",
            "A marinha mercante de bandeira norte-americana e as ordens sacerdotais protestantes dos imigrantes alemães.",
            "Os batalhões de marinheiros negros rebelados e os juristas democratas das faculdades provinciais de Recife e São Paulo.",
            "A Coroa centralizadora (garantidora da integridade territorial e da ordem) e a classe proprietária latifundiária escravocrata.",
            "Os embaixadores diplomáticos da Espanha absolutista e as tribos guerreiras confederadas da Bacia Amazônica."
        ],
        "D",
        "- **Etapa 1:** Sintetizar a espinha dorsal da formação social do Brasil Império.\n- **Etapa 2:** Analisar a troca mútua: o monarca fornecia segurança jurídica, coerção e unidade territorial; os fazendeiros forneciam sustentação política e bases tributárias.\n- **Etapa 3:** Concluir que a queda da monarquia sobreveio quando essa aliança histórica foi desfeita com a abolição e a dissidência cafeeira."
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
        'objeto_de_conhecimento: "A Singularidade da Emancipação Política do Brasil: Continuidade Dinástica, Manutenção da Ordem Latifundiária e Escravocrata; A Assembleia Constituinte de 1823 e a Dissolução Autoritária na \'Noite da Agonia\'; A Constituição Outorgada de 1824: O Poder Moderador Privilegiado do Imperador, O Senado Vitalício e o Voto Censitário Baseado na Renda; A Instabilidade das Regências (1831-1840) e as Revoltas Provinciais; A Consolidação do Segundo Reinado: O \'Parlamentarismo às Avessas\', A Alternância Elitista entre Liberais e Conservadores e a Crise Monárquica de 1889."',
        'ebook_fonte: "em-his-c06-construcao-estado-nacional-brasileiro-imperio.md"',
        'habilidades: "EM13CHS102, EM13CHS601, EM13CHS602, EM13CHS603"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — A Construção do Estado Nacional Brasileiro: Monarquia, Poder Moderador e Exclusão Política",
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

    linhas.append("## Nível Intermediário (Questões 21 a 40)")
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

    linhas.append("## Nível Difícil (Questões 41 a 60)")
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
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CARVALHO, José Murilo de. **A Construção da Ordem: a elite política imperial; Teatro de Sombras: a política imperial**. 4. ed. Rio de Janeiro: Civilização Brasileira, 2003.")
    linhas.append("- CARVALHO, José Murilo de. **Cidadania no Brasil: o longo caminho**. 3. ed. Rio de Janeiro: Civilização Brasileira, 2001.")
    linhas.append("- COSTA, Emília Viotti da. **Da Monarquia à República: momentos decisivos**. 8. ed. São Paulo: Editora UNESP, 2007.")
    linhas.append("- DOLHNIKOFF, Miriam. **O Pacto Imperial: origens do federalismo no Brasil**. São Paulo: Globo, 2005.")
    linhas.append("- FAORO, Raymundo. **Os Donos do Poder: formação do patronato político brasileiro**. 3. ed. São Paulo: Globo, 2001.")
    linhas.append("- MATTOS, Ilmar Rohloff de. **O Tempo Saquarema: a formação do Estado imperial**. 5. ed. São Paulo: Hucitec, 2004.")
    linhas.append("- MARTINS, José de Souza. **O Cativeiro da Terra**. 9. ed. São Paulo: Contexto, 2010.")
    linhas.append("- PRADO JÚNIOR, Caio. **Evolução Política do Brasil e Outros Estudos**. São Paulo: Companhia das Letras, 2012.")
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
        print("Sucesso absoluto! Capítulo 06 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

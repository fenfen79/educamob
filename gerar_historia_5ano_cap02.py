# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de História - 5º Ano - Capítulo 02
Habilidade: EF05HI02
Objeto: As formas de organização social e política: a noção de Estado
Destino: content/fundamental-1/5-ano/historia/cap-02-organizacao-social-politica-nocao-estado/ebooks/ef05hi02-exercicios.md
"""

import os
import sys
import subprocess
import re
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"content/fundamental-1/5-ano/historia/cap-02-organizacao-social-politica-nocao-estado/ebooks/ef05hi02-exercicios.md"
arquivo_temporario = r"temp_draft_ef05hi02.md"
habilidade = "EF05HI02"
slug_objeto = "as-formas-de-organizacao-social-e-politica-a-nocao-de-estado"

# 20 Questões Básicas (q01-q20) - 1 passo cognitivo direto
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - Gab A
    (
        "Em História, o que define a dimensão da política na vida comunitária?",
        [
            "A capacidade de organizar regras de convivência e tomar decisões para o bem comum.",
            "A compra obrigatória de brinquedos importados para todas as crianças.",
            "O hábito de viajar sozinho para florestas sem falar com nenhum vizinho.",
            "A prática de desenhar mapas estelares usando apenas tintas amarelas.",
            "A obrigação de comer o mesmo tipo de fruta em todos os dias do ano."
        ],
        "A",
        "A política refere-se à esfera organizativa da sociedade, onde se criam regras de convivência e se tomam decisões coletivas."
    ),
    # q02 - Gab B
    (
        "Como os primeiros clãs e tribos organizavam suas decisões antes do surgimento do Estado?",
        [
            "Por meio de computadores que calculavam leis matemáticas automáticas.",
            "Por conselhos comunitários de anciãos e laços de parentesco e linhagem.",
            "Através de decretos escritos enviados por correios reais velozes.",
            "Por ordens de generais que governavam usando grandes tanques de guerra.",
            "Pela votação diária de leis em grandes prédios com juízes uniformizados."
        ],
        "B",
        "Nas sociedades tradicionais de linhagem, as decisões comunitárias baseavam-se no parentesco e na sabedoria dos conselhos de anciãos."
    ),
    # q03 - Gab C
    (
        "O que é o Estado no sentido histórico e institucional?",
        [
            "Um grupo de viajantes que passa apenas uma noite em um acampamento móvel.",
            "Uma feira livre semanal onde as pessoas trocam roupas e calçados velhos.",
            "Uma instituição política centralizada com leis, autoridades e território delimitado.",
            "Um clube esportivo onde apenas guerreiros treinam corridas de cavalo.",
            "Uma escola onde os alunos aprendem apenas a pintar vasos de cerâmica."
        ],
        "C",
        "O Estado é a instituição política permanente dotada de autoridade soberana sobre um povo e um território delimitado."
    ),
    # q04 - Gab D
    (
        "Qual necessidade prática acelerou a criação dos primeiros Estados na Mesopotâmia e no Egito?",
        [
            "A proibição total do plantio de trigo e cevada nas margens fluviais.",
            "A obrigação de construir navios espaciais para explorar outros mundos.",
            "A falta de pedras duras para fazer ferramentas de corte no Paleolítico.",
            "A coordenação de grandes canais de irrigação e a gestão de excedentes agrícolas.",
            "A necessidade de ensinar todas as crianças da aldeia a tocar flauta."
        ],
        "D",
        "A gestão das grandes obras de irrigação e o controle dos estoques de grãos exigiram autoridade centralizada e organizada."
    ),
    # q05 - Gab E
    (
        "O que significa dizer que o Estado detém o monopólio do uso legítimo da força?",
        [
            "Que qualquer cidadão pode criar um exército e punir vizinhos por conta própria.",
            "Que as pessoas são obrigadas a praticar lutas corporais todos os domingos.",
            "Que os juízes usam apenas varas de bambu para limpar as calçadas das vilas.",
            "Que os guerreiros podem pegar todas as colheitas dos camponeses sem avisar.",
            "Que apenas as autoridades oficiais autorizadas pela lei podem aplicar punições e força."
        ],
        "E",
        "O Estado proíbe a vingança privada; apenas seus corpos oficiais (juízes, soldados) têm permissão legal para aplicar a força."
    ),
    # q06 - Gab B
    (
        "Qual era a principal função dos escribas na máquina administrativa dos Estados antigos?",
        [
            "Cozinhar as refeições consumidas pelos soldados nos acampamentos militares.",
            "Registrar a contabilidade de grãos, impostos arrecadados e documentos oficiais.",
            "Cuidar do plantio direto de linho e cevada nas margens do Rio Nilo.",
            "Fabricar armas pesadas de bronze nas forjas instaladas no palácio.",
            "Cantar hinos religiosos durante as noites de tempestade nas montanhas."
        ],
        "B",
        "Os escribas eram os funcionários burocráticos encarregados do registro escrito de tributos, censos e leis nas civilizações antigas."
    ),
    # q07 - Gab C
    (
        "Como os tributos ou impostos eram cobrados na Antiguidade, antes da moeda metálica generalizada?",
        [
            "Por meio de transferências digitais enviadas por aparelhos celulares.",
            "Exclusivamente com barras de ouro maciço doadas por países vizinhos.",
            "Em produtos agrícolas (grãos, tecidos, animais) ou em trabalho na corveia real.",
            "Apenas com conchas marinhas coloridas apanhadas nas praias oceânicas.",
            "Com pedaços de madeira pintados com desenhos de animais selvagens."
        ],
        "C",
        "Os tributos eram pagos com partes da colheita agrícola, gado, tecidos ou pela prestação obrigatória de serviços nas obras do governo (corveia)."
    ),
    # q08 - Gab D
    (
        "O que é o Código de Hamurabi, criado no século XVIII a.C. na Mesopotâmia?",
        [
            "Um manual de culinária para preparar ensopados de carne de cabra.",
            "Um livro de cantigas infantis que ensinava a contar até cem com conchas.",
            "Um mapa geográfico desenhado em pergaminho mostrando todas as florestas.",
            "Um dos primeiros conjuntos de leis escritas gravado em uma pedra de diorito.",
            "Um tratado de paz que proibia qualquer tipo de guerra na Ásia Antiga."
        ],
        "D",
        "O Código de Hamurabi, gravado em uma estela de diorito, foi um célebre corpo de leis escritas da Babilônia que unificou normas jurídicas."
    ),
    # q09 - Gab E
    (
        "Qual princípio jurídico resume a famosa Lei de Talião presente no Código de Hamurabi?",
        [
            "Todos os cidadãos devem receber o mesmo salário no fim de cada mês.",
            "Quem cometer um erro deve plantar cem árvores frutíferas na praça.",
            "O agressor deve pedir desculpas em público e dar um abraço na vítima.",
            "Ninguém pode ser punido por nenhum crime praticado dentro da cidade.",
            "Olho por olho, dente por dente, aplicando um castigo semelhante ao dano."
        ],
        "E",
        "A Lei de Talião estabelecia uma reciprocidade rigorosa de punição física proporcional ao dano causado pelo infrator."
    ),
    # q10 - Gab A
    (
        "O que caracterizava uma Teocracia no mundo antigo?",
        [
            "O governo em que a autoridade política era considerada sagrada e divina.",
            "Um governo em que os cientistas decidiam todas as leis por meio da física.",
            "Um sistema onde apenas os marinheiros mais velhos podiam ser reis.",
            "Uma sociedade onde todos os moradores eram obrigados a ser atletas.",
            "Um modelo onde as crianças governavam as cidades durante os meses de verão."
        ],
        "A",
        "Teocracia é a forma de governo em que o poder político é exercido em nome dos deuses ou pelo governante visto como divindade viva."
    ),
    # q11 - Gab C
    (
        "Como os antigos egípcios enxergavam a figura do Faraó?",
        [
            "Como um estrangeiro sem nenhum poder sobre as águas do Rio Nilo.",
            "Apenas como um líder militar comum que podia ser destituído a qualquer dia.",
            "Como a encarnação viva do deus Hórus e o garantidor da ordem cósmica.",
            "Como um servo dos camponeses encarregado de arar a terra das plantações.",
            "Como um juiz temporário que atendia a população apenas uma vez ao ano."
        ],
        "C",
        "O Faraó era venerado como um deus vivo na Terra (Hórus em vida), responsável pela Maat (a justiça, a verdade e a ordem cósmica)."
    ),
    # q12 - Gab D
    (
        "Qual era a função dos Zigurates erguidos nas cidades-estados da Mesopotâmia?",
        [
            "Servir unicamente como pista de corrida de cavalos para os reis.",
            "Funcionar como escolas de natação para as famílias de pescadores.",
            "Ser fábricas onde se fundia alumínio com grandes motores a vapor.",
            "Atuar como templo sagrado, centro administrativo e celeiro de grãos.",
            "Ser hospitais modernos com salas de cirurgia e leitos eletrônicos."
        ],
        "D",
        "O Zigurate mesopotâmico era uma torre em degraus que funcionava como templo, sede do poder religioso e administrativo e armazém estatal."
    ),
    # q13 - Gab E
    (
        "O que são sociedades sem Estado, conforme estudado na História e na Antropologia?",
        [
            "Comunidades que vivem em caos permanente porque ninguém segue regras.",
            "Grupos de pessoas que foram expulsos de todos os países do mundo.",
            "Povos que não sabem conversar e brigam todos os dias pela comida.",
            "Cidades modernas que decidiram derrubar suas prefeituras ontem.",
            "Culturas que organizam a vida coletiva pelo parentesco e pelo consenso."
        ],
        "E",
        "Sociedades sem Estado são aquelas que mantêm ordem, cultura e coesão social sem aparelhos burocráticos coercitivos ou governantes fixos."
    ),
    # q14 - Gab A
    (
        "Como os líderes indígenas das terras brasileiras exerciam sua autoridade nas aldeias tradicionais?",
        [
            "Por meio de respeito moral, sabedoria e oratória, sem guardas armados para coagir.",
            "Pelo envio de cartas ameaçadoras cobrando impostos em barras de ouro puro.",
            "Através de tribunais com prisões subterrâneas construídas de pedra sólida.",
            "Pelo poder absoluto de condenar qualquer pessoa à morte sem consultar ninguém.",
            "Comandando exércitos profissionais equipados com canhões de ferro fundido."
        ],
        "A",
        "Nas aldeias indígenas tradicionais, a autoridade do cacique fundamentava-se no prestígio, no consenso e na palavra persuasiva, sem força coercitiva."
    ),
    # q15 - Gab B
    (
        "O que é a corveia real, comum em Estados agrários do mundo antigo?",
        [
            "Um campeonato esportivo entre as cidades vizinhas durante a primavera.",
            "O trabalho obrigatório gratuito dos camponeses em canais, templos e muralhas.",
            "Uma doação voluntária de cavalos selvagens feita pelas famílias nobres.",
            "A festa de colheita onde o rei distribuía doces para todas as crianças.",
            "Uma escola onde os sacerdotes aprendiam a desenhar mapas fluviais."
        ],
        "B",
        "A corveia real era a obrigação compulsória dos camponeses de prestar trabalho braçal temporário nas obras públicas monumentais do Estado."
    ),
    # q16 - Gab D
    (
        "Qual é a diferença conceitual correta entre Estado e Governo?",
        [
            "O Estado é a escola da cidade e o Governo é a casa onde moram os reis.",
            "O Estado muda todas as semanas e o Governo dura para sempre sem alterações.",
            "O Estado é o grupo de soldados e o Governo é o conjunto de comerciantes livres.",
            "O Estado é a estrutura permanente (leis, território) e o Governo é transitório.",
            "Não existe nenhuma diferença, pois as duas palavras significam a mesma coisa."
        ],
        "D",
        "O Estado constitui a estrutura institucional permanente de poder e território, enquanto o governo é a gestão política transitória que o administra."
    ),
    # q17 - Gab E
    (
        "Por que as leis escritas foram fundamentais para a consolidação dos primeiros reinos?",
        [
            "Porque permitiam que as crianças usassem as tábuas de pedra como brinquedos.",
            "Porque impediam qualquer pessoa de falar em público durante o dia inteiro.",
            "Porque faziam com que as chuvas caíssem exatamente no horário marcado pelo rei.",
            "Porque substituíram todos os juízes por robôs automáticos de bronze polido.",
            "Porque tornaram as regras públicas e fixas para todos os habitantes do território."
        ],
        "E",
        "As leis escritas fixaram normas públicas e universais no território, reduzindo a arbitrariedade dos costumes orais locais."
    ),
    # q18 - Gab A
    (
        "Nas aldeias do povo Tupinambá no século XVI, onde eram tomadas as grandes decisões coletivas?",
        [
            "No pátio central da aldeia (ocara), reunidos em círculo ao redor da fogueira.",
            "Dentro de um palácio de mármore com portas de ouro e guardas armados.",
            "Em um tribunal com juízes que usavam perucas brancas e togas de veludo.",
            "Em uma sala fechada onde apenas uma família podia entrar e falar.",
            "No alto de torres de ferro construídas nas montanhas mais distantes da mata."
        ],
        "A",
        "As decisões eram tomadas coletivamente na ocara, onde guerreiros e anciãos debatiam em círculo até construir uma decisão compartilhada."
    ),
    # q19 - Gab B
    (
        "Qual documento administrativo antigo ajudava os governantes a saber quantos homens podiam lutar nas guerras?",
        [
            "Os cadernos de poesias românticas escritos pelos artesãos nos mercados.",
            "Os censos populacionais e registros de tributos mantidos pelos escribas.",
            "As cartas de navegação marítima que mostravam monstros nos oceanos.",
            "As certidões de nascimento emitidas por máquinas de tecer linho.",
            "Os cartazes coloridos pregados nas árvores dos bosques pelas crianças."
        ],
        "B",
        "Os registros burocráticos de recenseamento e arrecadação fiscal permitiam quantificar a força de trabalho e os homens aptos ao exército."
    ),
    # q20 - Gab C
    (
        "Quem eram os juízes que aplicavam as leis do Código de Hamurabi na Babilônia?",
        [
            "Pessoas sorteadas no mercado da cidade a cada dez minutos de feira.",
            "Prisioneiros de guerra que não tinham permissão para sair das masmorras.",
            "Funcionários nomeados pelo rei que julgavam nos portões do palácio e templos.",
            "Crianças escolhidas para decidir quais brinquedos podiam ser vendidos.",
            "Comerciantes estrangeiros que não sabiam falar a língua dos babilônios."
        ],
        "C",
        "Os juízes eram funcionários públicos nomeados pelo governante para aplicar as leis do Estado nos tribunais palacianos e templos."
    ),
]

# 20 Questões Intermediárias (q21-q40) - 2 passos cognitivos (comparação, causa e efeito, cenários)
# Seq: A, C, B, E, D, B, D, A, C, E, C, A, E, B, D, D, B, E, C, A
q_intermediarias = [
    # q21 - Gab A
    (
        "Compare a autoridade de um chefe de bando paleolítico com a autoridade de um rei mesopotâmico. O que mudou?",
        [
            "O chefe paleolítico liderava pelo exemplo moral, enquanto o rei comandava por leis e exército.",
            "O chefe paleolítico tinha um palácio de mármore e o rei mesopotâmico dormia no chão frio.",
            "O chefe paleolítico cobrava impostos em moedas e o rei mesopotâmico não aceitava riquezas.",
            "Tanto o chefe paleolítico quanto o rei antigo tinham rigorosamente o mesmo poder formal.",
            "O rei mesopotâmico não podia dar ordens porque os cidadãos votavam todas as leis na praça."
        ],
        "A",
        "A liderança pré-estatal era horizontal e baseada na persuasão, enquanto a autoridade monárquica estatal apoiava-se em leis coercitivas e forças militares."
    ),
    # q22 - Gab C
    (
        "Em uma disputa de limites entre dois agricultores do Egito Antigo, por que a intervenção de um juiz do Faraó era decisiva?",
        [
            "Porque os camponeses não sabiam falar e precisavam de gestos mágicos para se entender.",
            "Porque o juiz distribuía moedas de ouro para que os dois comprassem doces no mercado.",
            "Porque o juiz representava o Estado, consultava agrimensores e impunha a sentença da lei.",
            "Porque os dois agricultores eram proibidos de plantar qualquer tipo de alimento na terra.",
            "Porque a sentença era decidida por um jogo de dados jogado pelos soldados da fronteira."
        ],
        "C",
        "O juiz agia em nome do soberano estatal, utilizando agrimensura técnica para medir o solo e aplicando normas legais com poder de execução forçada."
    ),
    # q23 - Gab B
    (
        "Por que as primeiras civilizações teocráticas construíam templos e pirâmides tão monumentais?",
        [
            "Para que os animais da floresta pudessem subir os degraus e fugir das chuvas de verão.",
            "Para demonstrar visualmente o poder sagrado do governante e inspirar respeito ao povo.",
            "Para guardar o excesso de pedras soltas que atrapalhavam o plantio das hortas comunais.",
            "Para fazer com que os inimigos rissem do tamanho dos prédios e fossem embora para casa.",
            "Para abrigar todas as famílias da cidade dentro de uma única sala escura no inverno."
        ],
        "B",
        "A arquitetura monumental sacralizava a autoridade do governante, materializando na paisagem a grandiosidade e a legitimidade cósmica do Estado."
    ),
    # q24 - Gab E
    (
        "No Código de Hamurabi, um nobre que cegasse o olho de outro nobre recebia a mesma pena, mas se cegasse um escravizado, pagava uma quantia em prata. O que isso comprova?",
        [
            "Que todas as pessoas eram rigorosamente iguais perante os tribunais da Babilônia.",
            "Que os escravizados eram mais respeitados pelos juízes do que os nobres ricos da cidade.",
            "Que o Código de Hamurabi proibia qualquer tipo de punição física para quem ferisse vizinhos.",
            "Que os juízes babilônicos não sabiam distinguir homens livres de prisioneiros de guerra.",
            "Que a lei antiga tratava as pessoas de forma desigual, segundo a classe social de cada um."
        ],
        "E",
        "O Código de Hamurabi refletia a estratificação social da Babilônia: a pena variava drasticamente conforme a condição social da vítima e do agressor."
    ),
    # q25 - Gab D
    (
        "Se em uma aldeia indígena sem Estado uma família acumulasse muito mais milho do que todas as outras, o que o costume comunitário exigiria?",
        [
            "A prisão imediata de todos os parentes daquela família em celas de pedra escura.",
            "A nomeação daquela família como reis absolutos com o direito de escravizar a tribo.",
            "A destruição de todas as plantações para que ninguém mais pudesse colher alimentos.",
            "A realização de festas e banquetes onde o excedente seria repartido com toda a aldeia.",
            "A venda de todo o milho em troca de moedas cunhadas pelo chefe da floresta."
        ],
        "D",
        "Mecanismos culturais de redistribuição comunitária (banquetes e partilhas rituais) impediam a concentração econômica excessiva e a desigualdade permanente."
    ),
    # q26 - Gab B
    (
        "Qual foi o impacto da criação dos primeiros exércitos permanentes na vida das cidades antigas?",
        [
            "Os soldados passaram a cultivar todas as hortas e ninguém mais precisou ser camponês.",
            "Garantiram a defesa contra invasores e fortaleceram o poder dos reis sobre a população.",
            "Eliminaram completamente as guerras e fizeram com que as armas de bronze fossem destruídas.",
            "Fizeram com que as pessoas abandonassem as cidades muradas e voltassem a ser nômades.",
            "Permitiram que as crianças governassem as cidades durante os meses de colheita do trigo."
        ],
        "B",
        "O exército permanente profissional protegia os centros urbanos e diques agrícolas, além de garantir a obediência interna às ordens do governante."
    ),
    # q27 - Gab D
    (
        "Por que o trabalho dos agrimensores no Egito Antigo era indispensável para a arrecadação de tributos do Estado?",
        [
            "Porque eles viajavam pelo deserto procurando poços de petróleo para as indústrias.",
            "Porque eles pintavam as pirâmides de dourado para que brilhassem sob a luz solar.",
            "Porque eles cuidavam das cozinhas palacianas onde se preparavam os banquetes reais.",
            "Porque remarcavam os limites das terras após as cheias do Nilo para calcular os impostos.",
            "Porque eles impediam os pássaros de voarem sobre as lavouras de trigo e cevada."
        ],
        "D",
        "As cheias do Nilo apagavam os marcos de demarcação; os agrimensores mediam novamente os lotes, permitindo ao Estado cobrar tributos proporcionais à área plantada."
    ),
    # q28 - Gab A
    (
        "Um livro de História afirma: 'As sociedades sem Estado não são atrasadas, mas possuem outra lógica de poder'. O que justifica essa afirmação?",
        [
            "Elas mantêm ordem e cooperação através de acordos morais e diálogo coletivo sem violência estatal.",
            "Elas usavam computadores quânticos para administrar suas florestas e aldeias de caça.",
            "Elas construíram muralhas de ferro que ninguém conseguia enxergar a olho nu.",
            "Elas tinham exércitos invisíveis que patrulhavam as matas durante as noites escuras.",
            "Elas proibiam qualquer tipo de conversa entre os vizinhos para evitar desentendimentos."
        ],
        "A",
        "A ausência de Estado não significa desordem; sociedades tradicionais organizam sua convivência com base em parentesco, regras morais e consenso mútuo."
    ),
    # q29 - Gab C
    (
        "Como a crença religiosa de que o rei era escolhido pelos deuses ajudava a manter a paz interna nas cidades antigas?",
        [
            "Fazia com que as pessoas nunca precisassem de comida para sobreviver aos invernos.",
            "Obrigava todos os moradores a dormirem nos templos durante todos os dias da semana.",
            "Faz com que desobedecer às leis do rei fosse visto como uma ofensa gravíssima aos deuses.",
            "Permitia que qualquer agricultor se tornasse rei simplesmente pulando as muralhas.",
            "Eliminava a necessidade de ter juízes e leis escritas em tábuas de argila ou pedra."
        ],
        "C",
        "A sacralização do governante conferia legitimidade sagrada às suas ordens; desafiar o poder político equivalia a atrair a ira dos deuses protetores."
    ),
    # q30 - Gab E
    (
        "O que acontecia se um camponês egípcio se recusasse a prestar o serviço obrigatório na corveia real?",
        [
            "Ele era presenteado com uma pirâmide inteira de calcário branco e ouro maciço.",
            "Ele era convidado para governar o império ao lado do Faraó no palácio de Tebas.",
            "Todos os vizinhos aplaudiam sua atitude e paravam de regar as lavouras de trigo.",
            "Nada acontecia, pois o Faraó não tinha funcionários nem soldados sob suas ordens.",
            "Sofria punições corporais, multas em sacas de grãos ou prisão por desobediência à lei."
        ],
        "E",
        "O descumprimento da corveia era punido pelo aparato estatal com castigos físicos, cobrança coercitiva de bens ou trabalhos forçados."
    ),
    # q31 - Gab C
    (
        "Ao comparar a vida em uma cidade-estado da Mesopotâmia com a vida em um bando nômade, que nova obrigação surgiu para o habitante urbano?",
        [
            "A obrigação de caçar mamutes gigantes no alto das montanhas nevadas todos os dias.",
            "A obrigação de viajar todas as semanas para uma região desconhecida sem rumo fixo.",
            "O dever de pagar tributos regulares ao Estado e cumprir leis fixadas por juízes oficiais.",
            "A obrigação de queimar todas as suas ferramentas de pedra polida e de metal no fogo.",
            "O dever de nunca mais falar a mesma língua de seus pais e avós dentro de casa."
        ],
        "C",
        "A vida sob a estrutura do Estado impôs deveres formais inéditos: pagamento compulsório de impostos, sujeição a leis escritas e obediência a funcionários públicos."
    ),
    # q32 - Gab A
    (
        "Por que as leis do Código de Hamurabi foram gravadas em grandes pedras de diorito expostas nas praças públicas?",
        [
            "Para que todos pudessem ver as leis e ninguém pudesse alegar que não as conhecia.",
            "Para que as crianças pudessem usar as pedras para afiar suas facas de bronze.",
            "Para bloquear a passagem do vento forte que vinha das dunas do deserto vizinho.",
            "Para enfeitar a entrada dos zoológicos reais da cidade da Babilônia antiga.",
            "Para substituir as pontes de madeira que cruzavam as águas do Rio Eufrates."
        ],
        "A",
        "A exposição pública do monumento legal gravado em pedra simbolizava a universalidade, publicidade e permanência das normas em todo o reino."
    ),
    # q33 - Gab E
    (
        "Se dois membros de uma aldeia Tupinambá discordassem gravemente sobre onde pescar, como a comunidade lidava com o problema?",
        [
            "Um juiz com capa dourada ordenava que os dois fossem executados no mesmo dia.",
            "O chefe da aldeia contratava advogados estrangeiros para redigir um processo longo.",
            "Os soldados reais prendiam as duas famílias em masmorras de pedra sem comida.",
            "Todos os moradores se mudavam para a Europa em grandes navios a vapor rápidos.",
            "A questão era mediada por anciãos ou o grupo discordante podia mudar para outro local da mata."
        ],
        "E",
        "Em sociedades sem Estado, disputas eram resolvidas pelo conselho comunitário ou pela fissão pacífica do grupo, sem punições carcerárias estatais."
    ),
    # q34 - Gab B
    (
        "Qual o papel desempenhado pelos templos mesopotâmicos como o Zigurate na economia local?",
        [
            "Eles eram locais onde apenas se queimava lenha para espantar os mosquitos dos canais.",
            "Arrecadavam tributos, estocavam grãos, emprestavam sementes e sustentavam artesãos.",
            "Funcionavam como praias artificiais onde os governantes passavam as férias de verão.",
            "Eram usados para guardar os animais selvagens capturados pelos caçadores nas matas.",
            "Serviam apenas como escolas onde os sacerdotes ensinavam cantos em segredo total."
        ],
        "B",
        "O templo mesopotâmico era uma instituição econômica central: recolhia tributos, guardava excedentes, coordenava a irrigação e financiava oficinas artesanais."
    ),
    # q35 - Gab D
    (
        "Por que a invenção da escrita cuneiforme na Suméria esteve ligada à contabilidade do Estado?",
        [
            "Porque os reis queriam escrever romances de poesia para declamar nas montanhas.",
            "Porque os camponeses queriam mandar cartas de amor para aldeias vizinhas no verão.",
            "Porque os sacerdotes queriam anotar os nomes de todas as estrelas do universo inteiro.",
            "Porque a administração estatal precisava registrar safras, rebanhos, tributos e estoques.",
            "Porque as crianças precisavam de cadernos escolares para aprender a desenhar flores."
        ],
        "D",
        "A escrita cuneiforme originou-se de necessidades fiscais e contábeis: registrar a arrecadação de tributos, a quantidade de grãos nos armazéns e a mão de obra."
    ),
    # q36 - Gab D
    (
        "Como a centralização política do Estado transformou a divisão social do trabalho?",
        [
            "Fez com que todas as pessoas trabalhassem exatamente nas mesmas tarefas na roça.",
            "Obrigou todos os moradores a abandonarem as cidades e viverem como caçadores.",
            "Eliminou completamente as profissões de ferreiro, tecelão e oleiro nas vilas.",
            "Consolidou uma classe dirigente que governava, separada dos camponeses que produziam alimentos.",
            "Permitiu que os escravizados fossem nomeados como ministros do tesouro real."
        ],
        "D",
        "O Estado consolidou a hierarquização social, dividindo a sociedade entre governantes/administradores (que exerciam o poder) e produtores diretos de alimentos."
    ),
    # q37 - Gab B
    (
        "Em que sentido o conceito de território é essencial para compreender o surgimento do Estado?",
        [
            "Porque o Estado só existia se o povo morasse em barcos navegando pelos oceanos.",
            "Porque a autoridade do governante passou a valer sobre todo o espaço demarcado por fronteiras.",
            "Porque as leis escritas só valiam para quem viajasse mais de mil quilômetros por dia.",
            "Porque os reis só governavam quem pertencesse à sua família biológica consanguínea.",
            "Porque os impostos eram cobrados apenas de quem não possuísse terra para plantar grãos."
        ],
        "B",
        "Diferente da autoridade tribal que se apoiava em laços biológicos, a autoridade estatal é territorial: aplica-se a todos que habitam o espaço soberano sob seu domínio."
    ),
    # q38 - Gab E
    (
        "Por que o estudo das sociedades indígenas sem Estado ajuda a combater o preconceito etnocêntrico?",
        [
            "Porque mostra que os europeus eram os únicos seres humanos inteligentes da Terra.",
            "Porque prova que qualquer sociedade sem reis vive em guerra contínua até ser extinta.",
            "Porque demonstra que as leis escritas sempre existiram desde a criação do planeta.",
            "Porque ensina que as pessoas só conseguem ser felizes se pagarem altos impostos ao rei.",
            "Porque evidencia que povos sem Estado criaram sistemas sociais justos, coesos e sofisticados."
        ],
        "E",
        "O estudo dessas culturas desconstrói a ideia preconceituosa de que o Estado centralizado é a única forma válida de ordem, destacando a riqueza de outros modelos."
    ),
    # q39 - Gab C
    (
        "Um pesquisador encontrou tábuas de argila sumérias com listas de trabalhadores que receberam rações diárias de cerveja e pão. O que esse achado comprova?",
        [
            "Que as pessoas trabalhavam de graça sem nenhuma preocupação com a sobrevivência.",
            "Que o Estado sumério não controlava a distribuição de alimentos nos depósitos da cidade.",
            "Que a burocracia estatal coordenava o trabalho público e pagava operários com alimentos.",
            "Que a escrita suméria era usada exclusivamente para brincadeiras infantis nas ruas.",
            "Que os governantes sumérios não tinham celeiros nem canais fluviais de irrigação."
        ],
        "C",
        "As tábuas comprovam a existência de uma burocracia estatal organizada que registrava, coordenava e remunerava a força de trabalho das obras públicas com rações."
    ),
    # q40 - Gab A
    (
        "Qual foi o principal ganho de estabilidade que uma comunidade antiga obteve ao construir muralhas sob o comando do Estado?",
        [
            "Proteção física contra invasões de povos nômades e segurança para os depósitos de grãos.",
            "Aumento da temperatura interna das casas para que ninguém sentisse frio no inverno.",
            "Eliminação definitiva de qualquer obrigação de pagar impostos aos sacerdotes locais.",
            "Crescimento automático de árvores frutíferas no alto dos muros de tijolos cozidos.",
            "Garantia de que as chuvas nunca mais causariam enchentes nas plantações ribeirinhas."
        ],
        "A",
        "As muralhas construídas sob comando estatal asseguravam a defesa física do núcleo urbano e a salvaguarda dos celeiros contra saques de povos externos."
    ),
]

# 20 Questões Difíceis (q41-q60) - Situações-problema investigativas em 2 etapas lógicas
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, D, C, E, B, C, E, D, A, C, D, A, E, B, D, A, E, B, C
q_dificeis = [
    # q41 - Gab A
    (
        "Em uma escavação na Babilônia, arqueólogos acharam uma estela com leis escritas, listas de impostos em grãos e registros de sentenças de juízes reais. Que instituição histórica estava plenamente organizada nesse local?",
        [
            "O Estado centralizado com seus poderes jurídicos e burocráticos.",
            "Um acampamento temporário de caçadores nômades do Paleolítico.",
            "Uma federação moderna de clubes esportivos de corrida a cavalo.",
            "Uma feira livre sem nenhuma regra administrada por viajantes.",
            "Uma escola de música que ensinava canções sagradas para as crianças."
        ],
        "A",
        "**Etapa 1:** A conjugação de leis escritas públicas, tribunais de juízes nomeados e arrecadação fiscal sistemática de excedentes atesta uma administração institucional.\n- **Etapa 2:** Esses elementos correspondem aos pilares clássicos que definem a existência do Estado na Antiguidade."
    ),
    # q42 - Gab B
    (
        "Um agricultor do Egito Antigo teve sua lavoura de cevada inundada porque o dono do terreno superior não fechou a comporta do canal a tempo. A quem ele devia recorrer para obter reparação?",
        [
            "Aos seus parentes para atacarem a casa do vizinho com lanças durante a noite.",
            "Aos juízes e funcionários do Faraó responsáveis pela fiscalização das águas fluviais.",
            "Aos mercadores estrangeiros que vendiam camelos nas feiras da fronteira do reino.",
            "Aos seus filhos pequenos para que quebrassem todos os potes de cerâmica do vizinho.",
            "A nenhum órgão, pois cada pessoa devia aceitar as enchentes sem reclamar com ninguém."
        ],
        "B",
        "**Etapa 1:** Em um Estado constituído, a vingança privada é proibida, cabendo ao poder público a mediação de litígios e o controle da infraestrutura de irrigação.\n- **Etapa 2:** O camponês devia recorrer aos juízes reais e fiscais das águas subordinados ao Faraó para arbitrar o prejuízo e exigir indenização com base nas normas estatais."
    ),
    # q43 - Gab D
    (
        "Em um povoado neolítico de 300 pessoas, todos eram parentes e decidiam tudo em conselhos. Após 800 anos, o local virou uma cidade de 15.000 habitantes cercada por muros, com soldados e cobradores de impostos. O que causou essa transformação?",
        [
            "O retorno voluntário de todas as famílias ao modo de vida nômade nas montanhas.",
            "A perda total da capacidade de produzir alimentos e o fechamento dos celeiros urbanos.",
            "A decisão unânime de proibir qualquer pessoa de falar durante as reuniões da vila.",
            "O crescimento demográfico e a complexidade social exigiram a centralização do poder no Estado.",
            "A invenção de barcos a motor que levaram todos os antigos anciãos para outros países."
        ],
        "D",
        "**Etapa 1:** O salto demográfico de 300 para 15.000 habitantes rompeu a possibilidade de governança baseada unicamente em laços biológicos e assembleias diretas.\n- **Etapa 2:** A complexidade urbana, a gestão de excedentes e a defesa territorial impulsionaram a criação de aparelhos permanentes de poder, consolidando o Estado."
    ),
    # q44 - Gab C
    (
        "Dois homens cometeram o mesmo furto de trigo na Babilônia: um era homem livre nobre (*awilum*) e o outro era escravizado (*wardum*). Segundo o Código de Hamurabi, o castigo seria idêntico?",
        [
            "Sim, pois todas as leis da Antiguidade defendiam a igualdade absoluta de direitos.",
            "Sim, pois os deuses babilônicos proibiam qualquer diferenciação entre os seres humanos.",
            "Não, pois a legislação antiga estipulava punições diferenciadas segundo a posição social.",
            "Sim, pois os dois eram condenados a viajar como nômades pelo deserto durante um mês.",
            "Não, pois o nobre recebia a propriedade da terra e o escravizado era perdoado pelo rei."
        ],
        "C",
        "**Etapa 1:** O Código de Hamurabi não adotava o princípio moderno de isonomia universal; a sociedade babilônica era rigidamente estratificada em camadas desiguais.\n- **Etapa 2:** As sanções previstas na lei variavam drasticamente: cidadãos nobres e indivíduos escravizados recebiam sentenças diferentes pelo mesmo delito praticado."
    ),
    # q45 - Gab E
    (
        "Em uma comunidade indígena tradicional no Brasil colonial, um jovem tentou proclamar-se rei e exigir que as famílias lhe entregassem metade da colheita de mandioca. Como a aldeia reagiu a essa tentativa?",
        [
            "As famílias construíram imediatamente um trono de ouro e o aclamaram imperador absoluto.",
            "O conselho da aldeia criou um exército de soldados profissionais para prender quem desobedecesse.",
            "Todos os guerreiros entregaram suas armas e passaram a trabalhar como escravizados na roça.",
            "A aldeia aceitou pagar os impostos exigidos em troca de medalhas brilhantes de cobre fundido.",
            "A comunidade recusou a pretensão autoritária, pois a liderança tradicional não permitia coerção nem tributos."
        ],
        "E",
        "**Etapa 1:** As sociedades indígenas tradicionais funcionavam com base no parentesco, autonomia comunitária e liderança moral persuasiva, sem mecanismos de servidão interna.\n- **Etapa 2:** Sem apoio militar coercitivo ou legitimidade cultural, a pretensão autoritária era neutralizada pelo conselho coletivo ou pela exclusão social do infrator."
    ),
    # q46 - Gab B
    (
        "Um escriba egípcio anotou que a província de Mênfis devia entregar 400 sacas de trigo ao celeiro real e enviar 60 homens para a reforma do dique norte. Que mecanismo estatal essas anotações revelam?",
        [
            "A prática de caridade espontânea onde o povo doava alimentos sem nenhuma obrigação.",
            "O funcionamento do sistema tributário regular e o recrutamento para a corveia real.",
            "A venda de mercadorias importadas em um supermercado comercial da cidade de Mênfis.",
            "A distribuição de prêmios em dinheiro vivo para os melhores atletas da província egípcia.",
            "O abandono total do plantio de grãos em todas as margens férteis do Rio Nilo."
        ],
        "B",
        "**Etapa 1:** A cobrança compulsória de frações da colheita constitui a arrecadação tributária em bens materiais típica de Estados agrários antigos.\n- **Etapa 2:** A mobilização forçada de mão de obra para obras públicas essenciais caracteriza a corveia real, administrada pela burocracia dos escribas."
    ),
    # q47 - Gab C
    (
        "Em uma cidade-estado suméria, o rei alegou que o deus protetor da cidade ordenou a construção de um novo canal e exigiu mais impostos. Por que os cidadãos aceitaram cumprir essa ordem pesada?",
        [
            "Porque os cidadãos não acreditavam em nenhum deus e faziam o canal por pura diversão diária.",
            "Porque o rei prometeu que quem trabalhasse no canal ganharia uma carruagem de ouro maciço.",
            "Pela crença teocrática de que obedecer ao rei-sacerdote garantia a proteção dos deuses e a fertilidade.",
            "Porque o canal seria construído de borracha macia e não exigiria nenhum esforço braçal.",
            "Porque uma lei moderna foi aprovada pela internet por todos os moradores da cidade de Ur."
        ],
        "C",
        "**Etapa 1:** Na teocracia mesopotâmica, o soberano (Patesi/Lugal) era considerado o administrador delegado e sacerdote dos deuses patronos urbanos.\n- **Etapa 2:** Os habitantes cumpriam as ordens por devoção religiosa e convicção de que o trabalho no canal preservava o favor divino e a sobrevivência coletiva."
    ),
    # q48 - Gab E
    (
        "Durante a seca na Babilônia, um comerciante escondeu grãos para vendê-los pelo triplo do preço. Soldados do rei apreenderam o estoque e aplicaram a punição da lei. O que impediu a vingança privada do comerciante?",
        [
            "O comerciante estava dormindo no momento da apreensão e não percebeu que perdeu os grãos.",
            "Os vizinhos pagaram uma fortuna em prata para que o comerciante comprasse outro estoque.",
            "O comerciante viajou para outro planeta em um navio a vapor e nunca mais voltou à Babilônia.",
            "Os soldados convidaram o comerciante para ser o novo governante da cidade e ele aceitou o cargo.",
            "O monopólio do uso legal da força pelo Estado, que subordinava os interesses privados às leis reais."
        ],
        "E",
        "**Etapa 1:** O Estado institucionaliza a autoridade soberana e estabelece corpos armados oficiais para aplicar as decisões judiciais e proteger o bem público.\n- **Etapa 2:** Diante da supremacia coercitiva estatal, o comerciante é impedido de usar a força privada contra a autoridade constituída da lei."
    ),
    # q49 - Gab D
    (
        "Um estudante afirmou que 'sociedades indígenas que não criaram reis nem palácios eram inferiores às civilizações do Nilo'. Por que essa conclusão é pedagogicamente errada e preconceituosa?",
        [
            "Porque os povos indígenas também tinham palácios de ferro e reis coroados com ouro puro.",
            "Porque os egípcios não sabiam como plantar trigo e compravam alimentos das tribos do Brasil.",
            "Porque as duas civilizações usavam computadores eletrônicos para tomar decisões em praça pública.",
            "Porque mede o desenvolvimento por um único modelo e desvaloriza culturas sem Estado sofisticadas.",
            "Porque o Faraó egípcio era na verdade um cacique que governava aldeias na floresta amazônica."
        ],
        "D",
        "**Etapa 1:** A avaliação etnocêntrica utiliza os padrões de uma cultura (edificações monumentais, realeza) para desqualificar povos com estruturas sociais distintas.\n- **Etapa 2:** Culturas sem Estado desenvolveram saberes ecológicos, expressões artísticas e sistemas igualitários de convivência de altíssima complexidade e valor humano."
    ),
    # q50 - Gab A
    (
        "Dois chefes de aldeias do Crescente Fértil queriam unir seus povos para construir uma grande barragem no Rio Tigre. Que mecanismo institucional foi necessário para viabilizar essa cooperação permanente?",
        [
            "A criação de uma autoridade política unificada com regras comuns e fiscais de obras.",
            "A destruição de todas as ferramentas de bronze para que usassem apenas as mãos na lama.",
            "A ordem de que todos os habitantes deviam passar a viver como nômades caçadores na mata.",
            "A proibição do uso de sementes de cevada em todos os campos das duas comunidades vizinhas.",
            "O abandono da barragem para que a água do rio inundasse todas as casas das duas aldeias."
        ],
        "A",
        "**Etapa 1:** Obras fluviais que conectavam territórios heterogêneos exigiam planejamento padronizado, repartição de tarefas e submissão a um comando coordenador.\n- **Etapa 2:** A unificação política sob uma estrutura de autoridade comum (o embrião do Estado) forneceu a governança indispensável para a obra coletiva."
    ),
    # q51 - Gab C
    (
        "Em uma disputa sobre a posse de uma ovelha no Egito, o pastor pobre apresentou uma testemunha e o nobre rico não apresentou nenhuma prova. O juiz declarou o pastor vencedor. O que esse fato demonstra?",
        [
            "Que no Egito Antigo os juízes faziam sorteios jogando conchas na areia do deserto seco.",
            "Que os nobres eram proibidos de ter animais e deviam doar tudo para os pescadores do Nilo.",
            "Que a burocracia judicial operava com base em procedimentos formais de investigação e provas.",
            "Que o pastor pobre era na verdade o próprio Faraó disfarçado com roupas velhas de camponês.",
            "Que as leis egípcias eram votadas todos os dias na praça pública pelas crianças da aldeia."
        ],
        "C",
        "**Etapa 1:** A administração da justiça nos Estados antigos contava com tribunais formais nos quais escribas e juízes registravam depoimentos e provas testemunhais.\n- **Etapa 2:** A exigência de provas materiais e ritos probatórios evidencia a institucionalização do direito estatal, superando o arbítrio puramente violento."
    ),
    # q52 - Gab D
    (
        "Analise a seguinte situação: Uma cidade antiga perdeu sua colheita por pragas, mas seus celeiros reais continham grãos de três safras passadas. Que decisão o rei pôde tomar graças à gestão do Estado?",
        [
            "Mandar atear fogo nos celeiros para que as cinzas adubassem as ruas de pedra da cidade.",
            "Expulsar toda a população para que ninguém comesse o trigo estocado nos depósitos reais.",
            "Fechar os portões e permitir que apenas os cavalos do exército se alimentassem de cereais.",
            "Distribuir rações de grãos aos camponeses para garantir a subsistência até a próxima safra.",
            "Proibir qualquer pessoa de beber água dos rios durante todo o período de inverno seco."
        ],
        "D",
        "**Etapa 1:** A centralização do excedente pelo Estado desempenha uma função de regulação e estabilização econômica diante de desastres climáticos ou biológicos.\n- **Etapa 2:** O governante pôde abrir os silos públicos e redistribuir grãos acumulados, prevenindo a inanição em massa e a dissolução social da comunidade urbana."
    ),
    # q53 - Gab A
    (
        "Por que as leis de sociedades sem Estado, baseadas em costumes orais, costumam enfatizar a reparação comunitária em vez de prisões estatais?",
        [
            "Porque o objetivo central é recompor a harmonia coletiva e os laços de convivência entre as famílias.",
            "Porque essas comunidades não sabiam como amarrar cordas de fibra vegetal para prender pessoas.",
            "Porque os chefes proibiam as pessoas de sentarem perto da fogueira para conversar sobre brigas.",
            "Porque os costumes mandavam que todos os membros da aldeia esquecessem qualquer ofensa na hora.",
            "Porque as aldeias indígenas tinham bancos modernos que pagavam indenizações em moedas de ouro."
        ],
        "A",
        "**Etapa 1:** Sem aparatos prisionais permanentes mantidos pelo erário público, o controle social fundamenta-se na pressão moral e na coesão do parentesco.\n- **Etapa 2:** A justiça consuetudinária busca restaurar o equilíbrio do grupo e reparar os danos causados, reintegrando os indivíduos à comunidade."
    ),
    # q54 - Gab E
    (
        "Um rei da Mesopotâmia mandou construir uma muralha de 12 metros de altura em volta de sua cidade. Que duas forças sociais ele precisou mobilizar para concluir a obra?",
        [
            "Apenas turistas estrangeiros que visitavam as margens do rio e pilotos de barcos a vapor.",
            "Crianças que brincavam nas praças e prisioneiros de guerra que não sabiam carregar tijolos.",
            "Apenas cientistas que faziam pesquisas na floresta e caçadores solitários das montanhas.",
            "Robôs automáticos movidos a energia elétrica e cavalos selvagens domesticados nas dunas.",
            "A autoridade militar/burocrática para coordenar e a mão de obra camponesa convocada para o trabalho."
        ],
        "E",
        "**Etapa 1:** A concepção, logística e supervisão de grandes muralhas exigiam engenheiros, agrimensores e oficiais militares subordinados ao rei.\n- **Etapa 2:** A execução material demandava o recrutamento maciço de camponeses submetidos ao trabalho compulsório da corveia pública."
    ),
    # q55 - Gab B
    (
        "Se um camponês sumério tivesse seu campo invadido por gado de um nobre, por que ele podia esperar uma decisão favorável no tribunal do Zigurate?",
        [
            "Porque os nobres eram proibidos de entrar nas cidades muradas durante o ano inteiro.",
            "Porque as leis protegiam a produção de alimentos da aldeia, punindo negligência com cercas.",
            "Porque o camponês tinha o poder de prender o rei se a sentença demorasse mais de um dia.",
            "Porque os sacerdotes davam todo o ouro do templo para quem perdesse uma ovelha no campo.",
            "Porque os animais eram julgados pelos juízes e tinham que pedir perdão em público na praça."
        ],
        "B",
        "**Etapa 1:** O Estado mesopotâmico dependia diretamente da produção agrícola para arrecadar tributos e manter a estabilidade social urbana.\n- **Etapa 2:** As leis escritas previam sanções explícitas contra proprietários de animais negligentes que danificassem lavouras alheias, assegurando a colheita."
    ),
    # q56 - Gab D
    (
        "Por que o surgimento da moeda cunhada em metal (que ocorreu muito tempo após o surgimento do Estado) facilitou a administração tributária?",
        [
            "Porque as moedas podiam ser comidas pelos camponeses nos períodos de grande seca nos rios.",
            "Porque o metal impedia que os soldados dormissem durante as noites de guarda nas muralhas.",
            "Porque as moedas eram muito pesadas e ninguém conseguia carregá-las para fora das cidades.",
            "Porque substituiu sacas perecíveis de grãos por um padrão de valor durável e fácil de transportar.",
            "Porque eliminou a necessidade de ter fiscais de impostos e juízes nos tribunais dos palácios."
        ],
        "D",
        "**Etapa 1:** A arrecadação em cereais e animais exigia armazéns gigantescos e sofria com apodrecimento, ataque de pragas e dificuldades logísticas de transporte.\n- **Etapa 2:** A moeda metálica unificou o padrão de valor econômico e proporcionou durabilidade, facilitando o cálculo e a guarda do tesouro estatal."
    ),
    # q57 - Gab A
    (
        "Como a crença egípcia na deusa Maat (a justiça e a ordem cósmica) reforçava a obediência ao governo do Faraó?",
        [
            "O povo acreditava que obedecer ao Faraó mantinha o equilíbrio do mundo e garantia o Nilo fértil.",
            "Os camponeses achavam que a deusa Maat descia todos os dias para arar as terras das margens.",
            "A deusa Maat proibia a construção de pirâmides e mandava todos os moradores descansarem.",
            "O Faraó era visto como inimigo da deusa Maat e governava apenas com armas de bronze polido.",
            "A religião egípcia não tinha nenhuma ligação com as leis ou com o poder dos governantes reais."
        ],
        "A",
        "**Etapa 1:** No imaginário teocrático egípcio, Maat representava a harmonia cósmica, a verdade moral e a regularidade das forças naturais da vida.\n- **Etapa 2:** O Faraó era considerado o guardião primordial de Maat; segui-lo significava garantir a continuidade das cheias do Nilo e a proteção contra o caos."
    ),
    # q58 - Gab E
    (
        "Uma aldeia tradicional que vivia há séculos sem governantes centrais foi conquistada por um reino vizinho. Qual foi a mudança mais drástica imposta aos vencidos?",
        [
            "Passaram a viver em florestas sem nenhum contato com outros seres humanos da região.",
            "Foram obrigados a esquecer todas as técnicas de pesca e caça de animais silvestres.",
            "Pararam de falar qualquer palavra e passaram a se comunicar apenas com tambores de madeira.",
            "Receberam terras férteis de presente sem nenhuma obrigação de prestar serviço militar.",
            "Subordinação a leis impostas por terceiros, perda de autonomia e pagamento obrigatório de tributos."
        ],
        "E",
        "**Etapa 1:** A conquista militar por um Estado expande as fronteiras de sua soberania territorial sobre populações outrora autônomas.\n- **Etapa 2:** Os povos submetidos perderam suas tomadas de decisão por consenso e foram enquadrados no aparato tributário e jurídico do conquistador."
    ),
    # q59 - Gab B
    (
        "Ao investigar túmulos de 4.500 anos no cemitério real de Ur (Mesopotâmia), arqueólogos acharam estandartes mostrando o rei em banquetes e soldados marchando com elmos e lanças. O que essas imagens ilustram?",
        [
            "Que a sociedade de Ur não tinha nenhuma hierarquia e todos faziam banquetes todos os dias.",
            "A celebração da hierarquia do poder estatal: a nobreza dirigente sustentada pela força do exército.",
            "Que os soldados de Ur usavam lanças apenas para colher trigo nas margens do Rio Eufrates.",
            "Que os reis não participavam do governo da cidade e viviam escondidos em cavernas frias.",
            "Que a cidade foi abandonada pelos moradores antes da invenção de qualquer tipo de metal."
        ],
        "B",
        "**Etapa 1:** O Estandarte de Ur retrata em painéis artísticos de madrepérola e lápis-lazúli cenas de guerra (soldados e carruagens) e de paz (banquete real).\n- **Etapa 2:** A iconografia materializa visualmente a estratificação social do Estado arcaico: a elite sacerdotal/real no topo, guardada por forças militares profissionais."
    ),
    # q60 - Gab C
    (
        "Considere a conclusão de um estudo antropológico: 'O Estado não é natural ao ser humano, mas uma construção histórica'. Qual argumento sustenta essa afirmação?",
        [
            "Porque os seres humanos nascem com leis escritas e carteiras de identidade impressas no corpo.",
            "Porque o Estado foi criado por seres que vieram de outros mundos no início da Pré-História.",
            "Porque a humanidade viveu a maior parte de sua existência sem governos centralizados ou tributos.",
            "Porque todas as florestas e rios do planeta Terra foram plantados por reis da Mesopotâmia.",
            "Porque o Estado deixou de existir em todo o mundo contemporâneo após a invenção da internet."
        ],
        "C",
        "**Etapa 1:** O gênero Homo sapiens possui cerca de 300 mil anos de existência, enquanto as primeiras estruturas estatais surgiram há apenas cerca de 5 mil anos.\n- **Etapa 2:** A vigência de milhares de gerações humanas em sociedades tribais, clânicas e caçadoras comprova que o Estado é uma invenção histórica contingente."
    ),
]

def formatar_questao(num, enunciado, alts, gab, resolucao, nivel):
    tag = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: {nivel} | objeto: {slug_objeto} -->"
    linhas = [tag, f"### Questão {num}", enunciado, ""]
    letras = ["A", "B", "C", "D", "E"]
    for l, texto in zip(letras, alts):
        linhas.append(f"- ({l}) {texto}")
    linhas.append("")
    if nivel == "dificil":
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        for line in resolucao.split("\n"):
            linhas.append(f"> {line}" if line else ">")
    else:
        linhas.append(f"> **Gabarito:** Alternativa ({gab}). {resolucao}")
    linhas.append("")
    return "\n".join(linhas)

def gerar_conteudo():
    linhas = []
    # Frontmatter
    linhas.append("---")
    linhas.append('série: "5º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "História"')
    linhas.append('unidade_temática: "Povos e culturas: meu lugar no mundo e meu grupo social"')
    linhas.append('objeto_de_conhecimento: "As formas de organização social e política: a noção de Estado"')
    linhas.append('habilidades: "EF05HI02"')
    linhas.append('ebook_fonte: "content/fundamental-1/5-ano/historia/cap-02-organizacao-social-politica-nocao-estado/ebooks/ef05hi02.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["Estado", "Poder Político", "Hierarquia Social", "Teocracia", "Tributos", "Código de Hamurabi", "Sociedades sem Estado"]')
    linhas.append('fonte_bibliografica: "Bobbio (2000), Clastres (2003), Finley (1989), Pinsky (2011), Brasil/MEC - BNCC (2018)"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios Homologada: As Formas de Organização Social e Política — A Noção de Estado\n")

    linhas.append("## Nível Básico (Questões 01-20)\n")
    for idx, (enun, alts, gab, res) in enumerate(q_basicas, 1):
        linhas.append(formatar_questao(idx, enun, alts, gab, res, "basico"))

    linhas.append("## Nível Intermediário (Questões 21-40)\n")
    for idx, (enun, alts, gab, res) in enumerate(q_intermediarias, 21):
        linhas.append(formatar_questao(idx, enun, alts, gab, res, "intermediario"))

    linhas.append("## Nível Difícil (Questões 41-60)\n")
    for idx, (enun, alts, gab, res) in enumerate(q_dificeis, 41):
        linhas.append(formatar_questao(idx, enun, alts, gab, res, "dificil"))

    linhas.append("## Referências Bibliográficas\n")
    linhas.append("- BOBBIO, Norberto. Estado, Governo, Sociedade: Por uma teoria geral da política. 8. ed. Rio de Janeiro: Paz e Terra, 2000.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018.")
    linhas.append("- CLASTRES, Pierre. A Sociedade contra o Estado: Pesquisas de antropologia política. 1. ed. São Paulo: Cosac Naify, 2003.")
    linhas.append("- FINLEY, Moses I. A Economia Antiga. 2. ed. Porto: Afrontamento, 1989.")
    linhas.append("- PINSKY, Jaime. As Primeiras Civilizações. 25. ed. São Paulo: Contexto, 2011.\n")

    return "\n".join(linhas)

def testar_e_validar():
    conteudo = gerar_conteudo()
    
    # Validação prévia de guardrails
    gabs = [g.upper() for g in re.findall(r'\*\*Gabarito:\*\*\s*(?:Alternativa\s*)?\(?([A-Ea-e])\)?', conteudo)]
    print(f"Total de gabaritos encontrados: {len(gabs)}")
    contagem = Counter(gabs)
    print(f"Distribuição de gabaritos: {contagem}")
    assert len(gabs) == 60, f"Erro: esperava 60 gabaritos, encontrou {len(gabs)}"
    for letra in ['A', 'B', 'C', 'D', 'E']:
        assert 8 <= contagem[letra] <= 16, f"Desbalanceamento na letra {letra}: {contagem[letra]}"
    
    # Streak check
    streak = 1
    max_streak = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 1
    print(f"Maior repetição consecutiva de gabarito: {max_streak}")
    assert max_streak <= 3, f"Erro: streak maior que 3 ({max_streak})"

    # Caracteres
    blocos = re.split(r'### Questão \d+', conteudo)[1:]
    for i, bloco in enumerate(blocos, 1):
        bloco_sem_tag = re.sub(r'<!--.*?-->', '', bloco, flags=re.DOTALL).strip()
        match_enun = re.search(r'^(.*?)(?=\n\s*(?:\*\*|-)?\s*\(?[aA][\)\.])', bloco_sem_tag, re.DOTALL)
        enun = match_enun.group(1).strip() if match_enun else bloco_sem_tag.split('\n\n')[0].strip()
        if len(enun) > 340:
            print(f"[ALERTA] Enunciado q{i:02d} longo: {len(enun)} chars: {enun}")
            assert len(enun) <= 340
        alts = re.findall(r'^\s*(?:\*\*|-)?\s*\(?[a-eA-E][\)\.]\)?\*?\*?\s*(.+)$', bloco_sem_tag, re.MULTILINE)
        for idx_alt, alt in enumerate(alts[:5]):
            if len(alt.strip()) > 150:
                print(f"[ALERTA] Alt q{i:02d} ({idx_alt}) longa: {len(alt.strip())} chars: {alt}")
                assert len(alt.strip()) <= 150

    dir_base = os.path.dirname(os.path.abspath(__file__))
    caminho_validador = os.path.join(dir_base, "validador_educamob.py")
    caminho_temp_abs = os.path.join(dir_base, arquivo_temporario)
    caminho_dest_abs = os.path.join(dir_base, caminho_final)

    with open(caminho_temp_abs, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho temporário gravado.")

    cmd = ["python", caminho_validador, caminho_temp_abs, caminho_dest_abs]
    print(f"Executando validador oficial...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=dir_base)
    print("SAÍDA DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"FALHA NO VALIDADOR: exit code {res.returncode}")
    print("Sucesso absoluto na validação e homologação do Capítulo 02!")

if __name__ == "__main__":
    testar_e_validar()

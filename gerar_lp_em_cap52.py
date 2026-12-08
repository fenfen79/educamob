# -*- coding: utf-8 -*-
"""
Script de Geração e Validação das 60 Questões de Língua Portuguesa - Ensino Médio
Capítulo 52: A Segunda Fase do Modernismo: A Poesia de 30 e a Consciência Crítica do Mundo
Objeto: em-lp-c52-obj1-poesia-de-30-drummond-mendes-meireles-vinicius
"""

import os
import re
import subprocess
import collections

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

QUESTOES_RAW = [
    # ==========================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # ==========================================
    {
        "id": "q01",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A Segunda Fase do Modernismo brasileiro (1930–1945), também denominada Fase de Consolidação, distingue-se da geração de 1922 por:",
        "alternativas": {
            "a": "Substituir a iconoclastia destruidora pela maturidade reflexiva, densidade filosófica e engajamento ético e social.",
            "b": "Retornar compulsoriamente às regras métricas do classicismo quinhentista e prosas bucólicas pastoris.",
            "c": "Restringir a literatura ao relato jocoso de anedotas urbanas sem qualquer reflexão sobre a conjuntura histórica.",
            "d": "Exigir o abandono definitivo da língua portuguesa em favor do uso exclusivo do esperanto nos jornais.",
            "e": "Proibir a publicação de poesias líricas para investir unicamente em manuais de contabilidade bancária."
        },
        "gabarito": "a",
        "resolucao": "Superada a necessidade da destruição dos cânones parnasianos de 1922, a Geração de 30 aprofundou a meditação sobre as tragédias do homem contemporâneo e o compromisso ético."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No cenário histórico internacional, a produção poética da década de 1930 foi profundamente marcada por acontecimentos dramáticos como:",
        "alternativas": {
            "a": "A Grande Depressão econômica de 1929, a ascensão do totalitarismo nazi-fascista e a Segunda Guerra Mundial.",
            "b": "A expansão pacífica do comércio colonial português pelas costas do continente asiático.",
            "c": "A unificação das monarquias absolutistas europeias sob a tutela política do papa em Roma.",
            "d": "A assinatura de tratados internacionais que extinguiram para sempre os exércitos regulares no mundo.",
            "e": "O isolamento pacífico de todas as potências ocidentais que fecharam suas fronteiras para guerras."
        },
        "gabarito": "a",
        "resolucao": "Os poetas de 30 viveram a crise do liberalismo, o horror dos regimes totalitários e os massacres da Segunda Guerra Mundial, que impuseram um tom grave e angustiado à lírica."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No plano histórico brasileiro, o ambiente político que coincidiu com a afirmação da Poesia de 30 foi caracterizado por:",
        "alternativas": {
            "a": "A Revolução de 1930, a subida de Getúlio Vargas ao poder e a censura imposta pela ditadura do Estado Novo (DIP).",
            "b": "A estabilidade democrática ininterrupta liderada pelas oligarquias cafeeiras do interior fluminense.",
            "c": "O retorno da família real portuguesa para governar a capital colonial da cidade de Salvador.",
            "d": "A fundação de um regime parlamentarista comandado pelos barões de açúcar de Pernambuco.",
            "e": "A abolição dos partidos políticos republicanos para reinstaurar capitanias hereditárias feudais."
        },
        "gabarito": "a",
        "resolucao": "A Era Vargas encerrou a hegemonia cafeeira e instaurou, a partir de 1937, o Estado Novo, sufocando as liberdades públicas por meio do Departamento de Imprensa e Propaganda (DIP)."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No livro inaugural 'Alguma Poesia' (1930), de Carlos Drummond de Andrade, o verso 'Vai, Carlos! ser gauche na vida' define:",
        "alternativas": {
            "a": "O sentimento de desajuste existencial, timidez e inconformismo com os consensos hipócritas da sociedade burguesa.",
            "b": "A determinação do autor de mudar de nacionalidade para ingressar na carreira diplomática francesa.",
            "c": "O conselho divino para que o poeta se dedicasse exclusivamente a lucros no mercado imobiliário da corte.",
            "d": "A exigência médica de repouso absoluto em estações termais para tratar dores musculares crônicas.",
            "e": "A promessa de que o escritor se tornaria general de infantaria durante os combates marítimos do Atlântico."
        },
        "gabarito": "a",
        "resolucao": "Ser 'gauche' (torto, desajeitado) é a marca identitária do eu drummondiano: aquele que olha a vida de forma oblíqua, crítica e dissidente em relação à mediocridade ao redor."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O célebre poema 'No meio do caminho' ('No meio do caminho tinha uma pedra...'), de Drummond, simboliza no plano existencial:",
        "alternativas": {
            "a": "Os obstáculos inarredáveis, as perdas e as dificuldades que paralisam a retina e definem a condição humana.",
            "b": "Uma anedota cômica de trânsito ocorrida durante a construção de ferrovias na serra de Itabira.",
            "c": "O desinteresse de tropeiros coloniais em pavimentar as estradas de terra do Vale do Paraíba.",
            "d": "A descoberta de jazidas de diamantes brutos por mineradores clandestinos na província mineira.",
            "e": "Um manual técnico de engenharia civil para desobstrução de encostas após temporais de verão."
        },
        "gabarito": "a",
        "resolucao": "A 'pedra' não é piada sem sentido: é o símbolo filosófico do entrave existencial, da dor, da morte e da imperfeição com que a consciência humana inevitavelmente se depara."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No livro 'Sentimento do Mundo' (1940), Carlos Drummond de Andrade marca uma virada em sua poética ao assumir:",
        "alternativas": {
            "a": "A dor e o sofrimento coletivo da humanidade como horizonte ético, superando o isolamento individualista.",
            "b": "O escapismo bucólico em florestas intocadas longe de qualquer notícia sobre conflitos mundiais.",
            "c": "A apologia irrestrita às máquinas de guerra e ao bombardeio aéreo de cidades desarmadas.",
            "d": "O culto formal aos sonetos herméticos do parnasianismo francês sem referências à realidade.",
            "e": "A celebração ufanista dos banquetes diplomáticos oferecidos pelas autoridades do Estado Novo."
        },
        "gabarito": "a",
        "resolucao": "Em 'Sentimento do Mundo', Drummond proclama: 'Tenho apenas duas mãos e o sentimento do mundo', unindo sua voz à aflição coletiva de um planeta dilacerado pela guerra e pela ditadura."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "Na obra-prima 'A Rosa do Povo' (1945), a flor que nasce do asfalto no poema 'A flor e a náusea' simboliza:",
        "alternativas": {
            "a": "A resistência frágil, porém invencível, da esperança e da beleza poética contra a feiura e a opressão social.",
            "b": "O sucesso de políticas públicas municipais de jardinagem na Avenida Presidente Vargas da capital.",
            "c": "A superioridade da agricultura de exportação de flores sobre a indústria mecânica automobilística.",
            "d": "A ilusão tola de moradores suburbanos que acreditavam em milagres mágicos em tempos de peste.",
            "e": "O castigo dos céus enviado aos pecadores que desobedeciam às determinações das autoridades policiais."
        },
        "gabarito": "a",
        "resolucao": "A flor feia e desbotada que 'ilude a polícia e rompe o asfalto' é o símbolo supremo da poesia engajada de Drummond: um ato de coragem e sobrevivência moral no meio da barbárie."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "Em 'Claro Enigma' (1951), a poética de Drummond ingressa em uma nova etapa lírica caracterizada por:",
        "alternativas": {
            "a": "Desencanto com as utopias políticas, reflexão sobre a finitude e retorno ao rigor formal do soneto clássico.",
            "b": "Adesão entusiástica a slogans partidários revolucionários com apelos à violência proletária.",
            "c": "Publicação exclusiva de canções carnavalescas para animação de clubes suburbanos da zona norte.",
            "d": "Criação de romances policiais de mistério ambientados em navios a vapor no Mar Mediterrâneo.",
            "e": "Elogio à propaganda governamental que prometia enriquecimento fácil por meio do plantio de café."
        },
        "gabarito": "a",
        "resolucao": "'Claro Enigma' expressa a maturidade cética e reflexiva do poeta, que se desilude das certezas ideológicas e contempla o mistério da existência com rigor formal neoclássico."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A poética de Cecília Meireles na Geração de 30 vincula-se a uma vertente lírica marcada prioritariamente por:",
        "alternativas": {
            "a": "Espiritualismo, herança neossimbolista, reflexão sobre a transitoriedade do tempo e refinada musicalidade.",
            "b": "Engajamento partidário em assembleias sindicais fabris com poemas panfletários de protesto.",
            "c": "Desejo de destruir os monumentos históricos coloniais para construir shopping centers modernos.",
            "d": "Culto obsessivo ao trocadilho cômico e à piada telegráfica do primeiro modernismo paulista.",
            "e": "Submissão total aos tratados de retórica eclesiástica tridentina do século dezessete ibérico."
        },
        "gabarito": "a",
        "resolucao": "Cecília Meireles construiu uma lírica autônoma de grande pureza melódica, explorando a fugacidade dos instantes, a desilusão com o mundo material e a leveza do vento e das águas."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No célebre poema autorretrato 'Motivo', de Cecília Meireles, a voz lírica define seu ofício afirmando:",
        "alternativas": {
            "a": "'Eu canto porque o instante existe / e a minha vida está completa. / Não sou alegre nem sou triste: / sou poeta.'",
            "b": "'Canto as glórias da pátria amada / que marcha invicta pelos campos de batalha...'",
            "c": "'Minha pena serve aos poderosos / que financiam meus versos de ouro e prata...'",
            "d": "'Quero que a máquina fabril substitua / o coração do homem na fumaça do progresso...'",
            "e": "'Renuncio à poesia para viver / na obscuridade tranquila dos conventos de clausura...'"
        },
        "gabarito": "a",
        "resolucao": "Em 'Motivo' (do livro 'Viagem'), Cecília declara a soberania desinteressada de sua arte: a poesia existe pelo próprio valor do instante transitório e breve, imune às oscilações superficiais da tristeza ou da euforia."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A obra-prima histórica de Cecília Meireles, 'Romanceiro da Inconfidência' (1953), é uma narrativa poética centrada em:",
        "alternativas": {
            "a": "A Inconfidência Mineira de 1789, o sacrifício de Tiradentes e a sede universal humana de liberdade.",
            "b": "A invasão holandesa no Recife e os combates navais liderados por Maurício de Nassau no litoral.",
            "c": "A Revolta da Armada e os confrontos de canhoneiras na Baía de Guanabara contra Floriano Peixoto.",
            "d": "A Guerra de Canudos e o massacre da comunidade sertaneja comandada pelo beato Antônio Conselheiro.",
            "e": "A Revolução Farroupilha e a proclamação da República Rio-Grandense nas fronteiras do sul."
        },
        "gabarito": "a",
        "resolucao": "O 'Romanceiro da Inconfidência' reconstitui com rigor documental e profunda compaixão lírica a tragédia dos poetas conspiradores mineiros e o enforcamento do alferes Tiradentes."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "Murilo Mendes e Jorge de Lima destacaram-se na Segunda Fase do Modernismo brasileiro por inaugurar a vertente:",
        "alternativas": {
            "a": "Místico-religiosa e cósmica de inclinação surrealista, buscando a restauração da poesia em Cristo.",
            "b": "Militante anarquista que propunha a extinção compulsória de todas as ordens religiosas da capital.",
            "c": "Ufanista oficial que compunha odes cívicas celebrando o plano de obras públicas da ditadura.",
            "d": "Bucólica clássica que imitava a linguagem pastoral das éclogas do poeta latino Virgílio.",
            "e": "Cientificista estrita que transformava teses de medicina cirúrgica em redondilhas populares."
        },
        "gabarito": "a",
        "resolucao": "Em 'Tempo e Eternidade' (1935), Murilo e Jorge uniram as técnicas vanguardistas da simultaneidade e do sonho à urgência da salvação espiritual diante do apocalipse moral da guerra."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No antológico poema 'Essa Negra Fulô', do livro 'Poemas Negros' (1947), o poeta alagoano Jorge de Lima:",
        "alternativas": {
            "a": "Denuncia a exploração doméstica, patriarcal e sexual da mulher escravizada nas casas-grandes senhoriais.",
            "b": "Celebra a harmonia pacífica entre senhores e escravos em fazendas canavieiras do Recôncavo.",
            "c": "Compõe um hino militar em homenagem à cavalaria do imperador Dom Pedro II no Paraguai.",
            "d": "Exalta o progresso trazido pelas usinas hidrelétricas construídas no interior do Nordeste.",
            "e": "Critica os operários fabris do Sul do país por realizarem greves em defesa da cidadania."
        },
        "gabarito": "a",
        "resolucao": "'Essa Negra Fulô' expõe com ironia rítmica as violências e o abuso cotidiano sofrido pela escrava às mãos da sinhá e do senhor, desmascarando a crueldade da sociedade patriarcal."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A obra-prima épica e transcendental de Jorge de Lima, publicada em 1952 e composta em dez cantos, intitula-se:",
        "alternativas": {
            "a": "'Invenção de Orfeu'.",
            "b": "'Macunaíma'.",
            "c": "'Pauliceia Desvairada'.",
            "d": "'A Rosa do Povo'.",
            "e": "'Romanceiro da Inconfidência'."
        },
        "gabarito": "a",
        "resolucao": "'Invenção de Orfeu' é considerada uma das maiores epopeias cósmicas da literatura em língua portuguesa, fundindo mitologias clássicas, religiosidade e imagens visionárias de rara beleza."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP52",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A evolução lírica de Vinicius de Moraes ao longo de sua trajetória poética caracteriza-se pela passagem de:",
        "alternativas": {
            "a": "Um misticismo religioso angustiado e abstrato para a celebração carnal, sensual e terrena do amor humano.",
            "b": "Uma poética de exaltação patriótica monárquica para o cultivo de tratados jurídicos em latim.",
            "c": "Um engajamento militar belicista para a fundação de ordens monásticas de voto perpétuo de silêncio.",
            "d": "Uma escrita devotada a dados botânicos para crônicas financeiras da bolsa de valores da corte.",
            "e": "Uma admiração pelo Parnasianismo lusitano para o isolamento em cabanas do sertão amazônico."
        },
        "gabarito": "a",
        "resolucao": "Vinicius partiu de poemas místicos e bíblicos de juventude para consagrar-se como o grande poeta da paixão carnal, da mulher amada e da ternura mundana nos sonetos da maturidade."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP52",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No famoso 'Soneto de Fidelidade', Vinicius de Moraes conclui seus versos definindo o sentimento amoroso com a célebre frase:",
        "alternativas": {
            "a": "'Que não seja imortal, posto que é chama / Mas que seja infinito enquanto dure.'",
            "b": "'Que seja eterno como as pirâmides de pedra / E frio como a neve que cai nos cumes.'",
            "c": "'Que sirva de instrumento para acumular riquezas / E honrar os antepassados nobres da família.'",
            "d": "'Que termine sem dor quando soarem as trombetas / Do juízo final anunciado pelos profetas.'",
            "e": "'Que seja submetido às leis severas do Estado / E à censura vigilante dos tribunais civis.'"
        },
        "gabarito": "a",
        "resolucao": "Vinicius desmonta a ilusão romântica da imortalidade impossível, resgatando a intensidade total do amor terreno: não é eterno porque é chama viva, mas é infinito enquanto existir."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP52",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No poema 'A Rosa de Hiroshima', de Vinicius de Moraes, a metáfora da flor associa-se com horror a:",
        "alternativas": {
            "a": "O cogumelo de fogo e poeira radioativa provocado pela explosão da bomba atômica sobre a cidade japonesa.",
            "b": "O desabrochar das cerejeiras na primavera que anunciava a celebração do festival imperial da paz.",
            "c": "A oferenda pacífica levada por navegadores portugueses aos monges dos mosteiros da Ásia.",
            "d": "A vitória das forças aliadas que restaurou a monarquia tradicional em ilhas desérticas do Pacífico.",
            "e": "O jardim cultivado no Palácio do Catete em comemoração ao término das campanhas do café."
        },
        "gabarito": "a",
        "resolucao": "Vinicius inverte o símbolo lírico da rosa: ela agora é o cogumelo atômico, a 'anti-rosa fosca / sem cor sem perfume', geradora de doenças radioativas e terror para a humanidade."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "Em relação à forma poética, os escritores da Geração de 30 demonstraram maturidade artística ao:",
        "alternativas": {
            "a": "Utilizar o verso livre como conquista definitiva, alternando-o livremente com sonetos e formas clássicas bem estruturadas.",
            "b": "Proibir terminantemente o emprego de qualquer rima ou estrofe regular em livros de circulação nacional.",
            "c": "Restabelecer a censura gramatical lusitana que multava poetas que escrevessem orações coloquiais.",
            "d": "Exigir que todos os autores memorizassem as regras da prosódia latina antes de publicar folhetins.",
            "e": "Adotar exclusivamente poemas sem palavras formados unicamente por números arábicos e traços geométricos."
        },
        "gabarito": "a",
        "resolucao": "A poesia de 30 não transformou o verso livre em dogma cego: poetas como Drummond, Vinicius e Cecília transitaram com maestria tanto pelo ritmo livre quanto pela tradição dos sonetos."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O poema 'José' ('E agora, José? / A festa acabou, / a luz apagou...'), de Drummond, tornou-se clássico por retratar:",
        "alternativas": {
            "a": "O desamparo, a solidão e o beco sem saída do homem comum urbano em meio ao vazio existencial e social.",
            "b": "A euforia comemorativa de moradores do interior após vencerem eleições municipais para a prefeitura.",
            "c": "O convite generoso para um baile de gala no iate clube oferecido por diplomatas internacionais.",
            "d": "A alegria incondicional de operários que recebiam aumentos salariais automáticos da diretoria fabril.",
            "e": "A convocação patriótica para que os jovens da capital se alistassem na infantaria do Exército."
        },
        "gabarito": "a",
        "resolucao": "José é a síntese do homem moderno desorientado: sozinho na escuridão, sem amigos, sem esperança mágica, sem cavalo para fugir, tendo de encarar a nudez de seu destino sem ilusões."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A atuação do Departamento de Imprensa e Propaganda (DIP) durante o Estado Novo varguista exigiu dos poetas de 30:",
        "alternativas": {
            "a": "O emprego de metáforas, alegorias e camadas polissêmicas de sentido para expressar críticas ao autoritarismo sem serem censurados.",
            "b": "A suspensão total da produção artística e o recolhimento voluntário em mosteiros beneditinos da serra.",
            "c": "A assinatura compulsória de manifestos de apoio incondicional à anexação militar de países vizinhos.",
            "d": "A destruição manual de todas as máquinas impressoras das gráficas comerciais do Rio de Janeiro.",
            "e": "O alistamento de todos os escritores como delegados especiais encarregados de torturar opositores políticos."
        },
        "gabarito": "a",
        "resolucao": "Sob a vigilância do DIP, a crítica ao arbítrio precisou se refugiar em figuras de linguagem densas e alusões indiretas, como a náusea, o homem partido e a noite asfixiante dos poemas de Drummond."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # ==========================================
    {
        "id": "q21",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A desilusão política que marca a passagem de 'A Rosa do Povo' (1945) para 'Claro Enigma' (1951) em Drummond revela que:",
        "alternativas": {
            "a": "O entusiasmo da militância contra o nazi-fascismo deu lugar ao desencanto com os rumos do autoritarismo soviético e a Guerra Fria.",
            "b": "O poeta converteu-se ao monarquismo absolutista e defendeu a extinção de todas as leis trabalhistas do país.",
            "c": "A derrocada dos governos europeus convenceu o autor de que as guerras mundiais haviam sido causadas por excesso de poesia lírica.",
            "d": "O escritor renunciou à língua portuguesa por considerá-la inadequada para o debate de questões existenciais profundas.",
            "e": "A censura varguista confiscou todos os seus bens e obrigou-o a trabalhar compulsoriamente em plantações de seringa no Norte."
        },
        "gabarito": "a",
        "resolucao": "Após a esperança libertária de 1945, Drummond testemunhou o autoritarismo do estalinismo e a polarização hostil do pós-guerra, recolhendo-se a um ceticismo existencial e filosófico em 'Claro Enigma'."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No poema 'A Máquina do Mundo', presente em 'Claro Enigma', o encontro do viajante solitário com o mecanismo cósmico revela:",
        "alternativas": {
            "a": "A recusa lúcida do sujeito em aceitar uma revelação transcendente fácil, mantendo-se fiel à sua finitude terrena e ao silêncio.",
            "b": "A adesão imediata do protagonista às promessas miraculosas de salvação eterna trazidas por naves espaciais futuristas.",
            "c": "A celebração ingênua da eletricidade que permitiu a iluminação pública de todas as estradas vicinais de Minas Gerais.",
            "d": "O desespero de um funcionário aposentado que não conseguiu comprar passagens de trem para a capital federal.",
            "e": "O triunfo definitivo das teorias da física quântica sobre os princípios religiosos do catolicismo tradicional."
        },
        "gabarito": "a",
        "resolucao": "Diante da totalidade do universo que se abre na estrada de terra, o viajante drummondiano baixa os olhos e segue sua marcha no escuro, ciente de que o homem contemporâneo já não pode crer em deuses redentores."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No 'Romanceiro da Inconfidência', Cecília Meireles transcende a frieza do relato documental ao:",
        "alternativas": {
            "a": "Dar voz poética à dor dos mártires, ao remorso dos traidores e à reflexão ética universal sobre o custo humano da liberdade.",
            "b": "Limitar os versos à transcrição literal dos autos de devassa jurídica sem nenhuma intervenção estética ou emocional.",
            "c": "Defender que a Inconfidência Mineira foi um crime abominável contra a coroa portuguesa que merecia punições mais sangrentas.",
            "d": "Substituir a figura histórica de Tiradentes por seres mitológicos do panteão nórdico e deusas da floresta germânica.",
            "e": "Negar qualquer relevância histórica aos acontecimentos de Vila Rica para concentrar a narrativa em festas da corte lisboeta."
        },
        "gabarito": "a",
        "resolucao": "Cecília faz do drama de Minas Gerais uma epopeia lírica sobre a condição humana: a ganância do ouro, o sacrifício cívico e a palavra 'liberdade' que alimenta os sonhos dos homens em qualquer época."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A reiteração de elementos como o vento, a água, as nuvens e a fumaça nos versos líricos de Cecília Meireles constrói uma atmosfera de:",
        "alternativas": {
            "a": "Impermanência, transitoriedade da matéria terrena e desapego espiritual perante as ambições materiais transitórias.",
            "b": "Obsessão por fenômenos climáticos severos para alertar a defesa civil contra desabamentos de terra na serra.",
            "c": "Elogio ao poder de destruição de incêndios florestais provocados por queimadas agrícolas nas pastagens.",
            "d": "Celebração do vapor industrial gerado pelas locomotivas da Estrada de Ferro Central do Brasil nos subúrbios.",
            "e": "Reivindicação de leis severas que punissem pescadores que lançassem redes em rios de correntes rápidas."
        },
        "gabarito": "a",
        "resolucao": "As substâncias fluídas e etéreas simbolizam a própria poética ceciliana: nada no mundo dura para sempre; a sabedoria lírica reside em fluir com o vento e aceitar a passagem dos instantes com serenidade."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O livro manifesto 'Tempo e Eternidade' (1935), publicado em coautoria por Murilo Mendes e Jorge de Lima, sustentava a proposta de:",
        "alternativas": {
            "a": "'Restaurar a poesia em Cristo', aliando a liberdade das formas modernas à busca de transcendência e salvação católica.",
            "b": "Destruir todos os templos religiosos da capital federal em benefício da construção de quartéis da Marinha.",
            "c": "Proibir que autores católicos utilizassem versos livres para obrigá-los a compor hinos sacros em latim arcaico.",
            "d": "Negar a existência de qualquer plano espiritual para afirmar que a matéria física é a única verdade científica.",
            "e": "Instituir a censura eclesiástica sobre todas as livrarias para impedir a entrada de romances traduzidos da Europa."
        },
        "gabarito": "a",
        "resolucao": "Os dois poetas lideraram a renovação espiritualista do Modernismo: em vez de ver na fé um retorno ao passado, colocaram a forma viva e arrojada da vanguarda a serviço da mística cristã."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A imaginação visionária e surrealista presente na lírica de Murilo Mendes caracteriza-se pelo emprego de:",
        "alternativas": {
            "a": "Justaposições insólitas, descontinuidade cronológica, metamorfoses da matéria e choque imagético provocador.",
            "b": "Fórmulas matemáticas para determinar o número exato de substantivos abstratos em estrofes de redondilha maior.",
            "c": "Descrições minuciosas de transações financeiras na bolsa de mercadorias para instruir corretores da corte.",
            "d": "Compêndios de jurisprudência canônica compilados para a formação de juízes de paz no interior fluminense.",
            "e": "Manuais militares prussianos com ordens de marcha e posicionamento de baterias de artilharia pesada."
        },
        "gabarito": "a",
        "resolucao": "Murilo Mendes rompe a lógica linear e a perspectiva burguesa: corpos transformam-se em astros, o passado funde-se ao futuro e o choque de imagens revela o mistério cósmico por trás do real."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP52",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "Em 'A Rosa de Hiroshima', Vinicius de Moraes cria um vigoroso contraste ético e estético ao definir a bomba como a:",
        "alternativas": {
            "a": "'Anti-rosa fosca / sem cor sem perfume / sem rosa sem nada', que corrompe a pureza da vida com a chaga radioativa.",
            "b": "'Flor de ouro imperial' que inaugurou a época dourada da prosperidade econômica nas cidades do Japão.",
            "c": "'Planta sagrada milagrosa' cujas cinzas curavam moléstias tropicais em hospitais filantrópicos da corte.",
            "d": "'Estátua de bronze perpétua' erguida para homenagear os inventores dos primeiros aparelhos telegráficos.",
            "e": "'Rosa de seda reluzente' utilizada pelas damas da corte em banquetes comemorativos do fim da escravidão."
        },
        "gabarito": "a",
        "resolucao": "Vinicius esvazia o símbolo tradicional da rosa de qualquer beleza e afeto: a arma atômica é a negação da natureza e da vida, um monstro radioativo estéril que mancha a história com o absurdo da aniquilação."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O conceito de 'náusea' presente na poesia social de Drummond dos anos 1940 dialoga conceitualmente com:",
        "alternativas": {
            "a": "A filosofia existencialista de Jean-Paul Sartre, expressando o desconforto perante a mediocridade burguesa e o apelo ao engajamento.",
            "b": "Os tratados higienistas da medicina naval sobre o enjoo provocado por viagens em paquetes a vapor no oceano.",
            "c": "O tédio romântico de Álvares de Azevedo que desejava morrer de tuberculose no quarto de dormir.",
            "d": "A teologia escolástica medieval que considerava as doenças digestivas como punições por pecados de gula.",
            "e": "O determinismo zoológico dos romances naturalistas de Aluísio Azevedo sobre cortiços insalubres da capital."
        },
        "gabarito": "a",
        "resolucao": "A náusea drummondiana não é física: é a recusa ética do mundo das convenções hipócritas ('A náusea com que engulo este tempo'), que empurra o sujeito para o compromisso ativo com a transformação da história."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP52",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No 'Soneto de Separação' ('De repente do riso fez-se o pranto / Silencioso e branco como a bruma...'), Vinicius de Moraes destaca-se por:",
        "alternativas": {
            "a": "Unir a arquitetura rigorosa do soneto clássico petrarquiano à mais comovente e direta sensibilidade afetiva moderna.",
            "b": "Destruir a sintaxe clássica em favor de versos pontuados unicamente por símbolos tipográficos futuristas.",
            "c": "Afirmar que a dor do rompimento conjugal era uma ilusão tola criada por folhetins de baixa categoria.",
            "d": "Propor a cobrança de multas indenizatórias nas paróquias para qualquer casal que decidisse se separar.",
            "e": "Compor um hino burocrático de louvor aos cartórios e tabelionatos responsáveis pelo registro civil de bodas."
        },
        "gabarito": "a",
        "resolucao": "Vinicius demonstra pleno domínio da forma do soneto clássico, preenchendo o molde dos decassílabos com a verdade crua do fim do amor, sem arcaísmos pedantes ou floreios acadêmicos."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A memória da cidade natal, Itabira do Mato Dentro, na poética de Carlos Drummond de Andrade representa:",
        "alternativas": {
            "a": "A raiz provinciana profunda, a perda da inocência e a consciência do ferro que asfixia a alma e o solo.",
            "b": "Um balneário aristocrático cosmopolita habitado por banqueiros estrangeiros e príncipes imperiais.",
            "c": "Uma floresta tropical virgem onde os indígenas viviam isolados sem contato com a civilização branca.",
            "d": "A capital administrativa federal onde o autor exerceu mandatos consecutivos como presidente do Senado.",
            "e": "Uma colônia penal militarizada construída para abrigar prisioneiros capturados na Revolta da Armada."
        },
        "gabarito": "a",
        "resolucao": "Itabira é a matriz afetiva e existencial de Drummond ('Itabira é apenas uma fotografia na parede. Mas como dói!'): a cidade do ferro da mineradora e da solidão familiar que o poeta carrega para sempre na memória."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A atitude dos poetas da Segunda Fase perante a herança da geração de 1922 foi de:",
        "alternativas": {
            "a": "Incorporar com naturalidade o verso livre e a liberdade vocabular conquistados, aprofundando a densidade temática humana.",
            "b": "Repudiar com violência todo o legado modernista para restaurar a supremacia de Olavo Bilac e dos parnasianos.",
            "c": "Exigir o fuzilamento dos organizadores da Semana de 1922 sob a acusação de lesa-pátria cultural.",
            "d": "Negar que a Primeira Fase tivesse exercido qualquer impacto sobre o vocabulário poético brasileiro.",
            "e": "Copiar servilmente os manifestos Pau-Brasil e Antropófago sem alterar nenhuma vírgula ou procedimento lírico."
        },
        "gabarito": "a",
        "resolucao": "A Geração de 30 herdou o terreno desbravado por 1922: já não precisava combater o Parnasianismo com piadas e escândalos; podia agora usar a liberdade expressiva para tratar dos temas mais graves da existência."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "Em 'A Poesia em Pânico' (1937), Murilo Mendes mobiliza o termo 'pânico' para expressar poeticamente:",
        "alternativas": {
            "a": "O terror cósmico e ético diante da marcha implacável do mundo em direção à guerra e à destruição espiritual.",
            "b": "O medo infantil de tempestades tropicais em fazendas isoladas no interior da serra mineira.",
            "c": "A histeria coletiva de especuladores da bolsa que perderam títulos públicos em cassinos da corte.",
            "d": "A revolta de comerciantes urbanos contra a cobrança de impostos sobre importação de sedas francesas.",
            "e": "O susto de pedestres suburbanos diante da passagem veloz dos novos automóveis da capital."
        },
        "gabarito": "a",
        "resolucao": "O pânico de Murilo é a comoção de um homem de profunda fé diante do abismo civilizatório dos anos 1930: o ódio fascista, o fratricídio na Espanha e a iminência da aniquilação bélica do mundo."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No 'Romanceiro da Inconfidência', a reflexão 'Liberdade, essa palavra / que o sonho humano alimenta...' ganha universalidade porque:",
        "alternativas": {
            "a": "Transforma a aspiração dos conspiradores do século XVIII em clamor ético perpétuo contra qualquer forma de tirania.",
            "b": "Limita o anseio emancipatório à exigência de isenção de taxas aduaneiras sobre o sal e o fumo colonial.",
            "c": "Defende que a liberdade é um privilégio exclusivo de embaixadores e generais das forças armadas regulares.",
            "d": "Afirma que os escravizados africanos não deveriam ser beneficiados por ideias de emancipação cidadã.",
            "e": "Comprova que o conceito de liberdade era incompreensível para as massas iletradas da capitania de Minas."
        },
        "gabarito": "a",
        "resolucao": "A estrofe ceciliana converte o sonho de Tiradentes e de seus companheiros em patrimônio de toda a humanidade: a liberdade é o alimento supremo do espírito que nenhum algoz consegue aniquilar."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O poema 'Carta a Stalingrado', publicado em 'A Rosa do Povo' (1945), demonstra o engajamento de Drummond ao:",
        "alternativas": {
            "a": "Celebrar a resistência heroica da cidade soviética contra as hordas invasoras do nazismo na Segunda Guerra Mundial.",
            "b": "Exigir que todos os soldados brasileiros fossem desarmados e entregues às forças militares alemãs.",
            "c": "Propor a rendição incondicional dos povos do leste europeu aos impérios absolutistas da Ásia.",
            "d": "Criticar os operários russos por não dedicarem suas vidas à contemplação mística dos mosteiros.",
            "e": "Compor uma marcha fúnebre zombando dos civis que morreram sob os escombros dos bombardeios aéreos."
        },
        "gabarito": "a",
        "resolucao": "A batalha de Stalingrado foi o ponto de inflexão contra o nazi-fascismo; Drummond dedica seus versos épicos à coragem dos que lutavam na neve e no ferro, transformando a poesia em arma de solidariedade histórica."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP52",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A transição de Vinicius de Moraes para o universo da canção popular e do samba nas décadas seguintes demonstra que:",
        "alternativas": {
            "a": "A melhor lírica moderna soube derramar-se na música popular sem perder seu refinamento formal e riqueza afetiva.",
            "b": "O poeta fora expulso dos círculos intelectuais por incapacidade de redigir versos decassílabos regulares.",
            "c": "As academias de literatura declararam o samba como atividade criminosa incompatível com a poesia culta.",
            "d": "Os compositores populares proibiam que diplomatas participassem de parcerias com violonistas suburbanos.",
            "e": "A poesia escrita em livros perdeu completamente a capacidade de expressar sentimentos românticos sinceros."
        },
        "gabarito": "a",
        "resolucao": "Vinicius operou a fusão mais radiosa da cultura brasileira: levou a excelência poética do Modernismo para o choro, o samba-canção e a Bossa Nova, democratizando a poesia na voz do povo."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No poema 'Mãos Dadas' ('Não serei o poeta de um mundo caduco...'), Carlos Drummond de Andrade estabelece como pacto poético:",
        "alternativas": {
            "a": "Viver o presente em solidariedade com os seres vivos contemporâneos, recusando saudosismos mortos e utopias abstratas.",
            "b": "Compor versos exclusivamente para as gerações de leitores que nascerão no século vinte e três.",
            "c": "Isolar-se em uma propriedade rural nas montanhas para nunca mais tomar conhecimento das dores de seu tempo.",
            "d": "Celebrar as glórias da cavalaria medieval espanhola como modelo supremo de conduta moral burguesa.",
            "e": "Escrever sob pseudônimos estrangeiros para ocultar suas opiniões políticas dos amigos de infância."
        },
        "gabarito": "a",
        "resolucao": "Em 'Mãos Dadas', Drummond proclama: 'O tempo é a minha matéria, o tempo presente, os homens presentes, a vida presente', assumindo o dever de caminhar lado a lado com seus semelhantes na construção do agora."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O poema 'Cântico VI' ou poemas dedicados ao mar em Cecília Meireles ('Mar Absoluto') exploram a água como símbolo de:",
        "alternativas": {
            "a": "Infinito, dissolução do ego individual, pureza primordial e fusão da alma com o cosmos.",
            "b": "Via comercial exclusiva para transporte de cargas agrícolas pesadas em navios a vapor ingleses.",
            "c": "Território de guerra contínua disputado por corsários e contrabandistas franceses de pau-brasil.",
            "d": "Barreira geográfica intransponível que impedia a comunicação pacífica entre os continentes.",
            "e": "Depósito de resíduos poluentes gerados pelas refinarias de petróleo instaladas no litoral."
        },
        "gabarito": "a",
        "resolucao": "O mar ceciliano é a metáfora do Absoluto: água profunda, sem margens fixas e em perpétuo movimento, onde a alma cansada das vaidades terrenas encontra refúgio, silêncio e purificação."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "No poema 'Essa Negra Fulô', o refrão repetitivo e cadenciado ('Ó Fulô! Ó Fulô!') exerce a função poética de:",
        "alternativas": {
            "a": "Mimetizar a voz autoritária e incessante da sinhá cobrando afazeres servis e desumanizando a escrava.",
            "b": "Compor uma cantiga de ninar serena destinada a embalar crianças brancas no berço da sala.",
            "c": "Celebrar a libertação pacífica e voluntária de todos os trabalhadores rurais da zona da mata.",
            "d": "Imitar o som dos motores a vapor instalados nas modernas tecelagens industriais da capital.",
            "e": "Prestar homenagem cívica aos generais monarquistas responsáveis pela defesa das fronteiras."
        },
        "gabarito": "a",
        "resolucao": "O chamado insistente da patroa expõe a servidão cotidiana da mulher negra na casa-grande: a Fulô não tem repouso, identidade ou vontade própria; é um objeto submetido ao capricho contínuo dos senhores."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O confronto entre o eu lírico e o seu tempo histórico nos versos de 'Nosso Tempo' ('Este é tempo de partido, tempo de homens partidos...'), de Drummond, diagnostica:",
        "alternativas": {
            "a": "A fratura moral, psicológica e social do sujeito contemporâneo sob a engrenagem asfixiante do totalitarismo e da guerra.",
            "b": "O sucesso absoluto da distribuição igualitária de terras promovida pelos governadores da época colonial.",
            "c": "A união fraterna e pacífica de todas as nações ocidentais sob a égide dos ideais humanistas iluministas.",
            "d": "A superação de todas as doenças infecciosas graças aos avanços farmacêuticos da penicilina industrial.",
            "e": "A necessidade de banir a poesia lírica para dar lugar a competições esportivas nas escolas secundárias."
        },
        "gabarito": "a",
        "resolucao": "Os 'homens partidos' são os seres humanos mutilados pela opressão fascista, pelo medo, pela polarização cega e pela desumanização, vivendo em um mundo onde os corpos e as consciências foram divididos."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A diversidade interna da Geração de 30 na poesia brasileira demonstra que:",
        "alternativas": {
            "a": "O Modernismo amadureceu em múltiplas vertentes expressivas (social, intimista, mística e clássico-sensual), sem se limitar a um único modelo formal.",
            "b": "Todos os poetas do período foram obrigados a seguir uma cartilha unificada redigida por Mário de Andrade.",
            "c": "A poesia do entreguerras fracassou ao abandonar as fórmulas consagradas das rimas ricas do Parnasianismo.",
            "d": "Os escritores de 1930 recusavam o diálogo com as ciências humanas e com os dilemas políticos de seu tempo.",
            "e": "A literatura brasileira permaneceu isolada e alheia às grandes catástrofes mundiais que ocorreram na Europa."
        },
        "gabarito": "a",
        "resolucao": "A grandeza da Poesia de 30 reside em sua rica polifonia: Drummond encarna o social e o cético; Cecília, o lírico-metafísico; Murilo e Jorge, o cósmico-religioso; Vinicius, o amor mundano e musical."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # ==========================================
    {
        "id": "q41",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A evolução dialética da poética de Carlos Drummond de Andrade, de 1930 a 1951, estrutura-se em duas etapas interpretativas:",
        "alternativas": {
            "a": "Transita do desajuste individualista e provinciano para o engajamento coletivo na Segunda Guerra e encerra-se no ceticismo existencial de Claro Enigma.",
            "b": "Começa com o culto ufanista dos generais do café e conclui-se com o isolamento em ordens religiosas contemplativas da serra mineira.",
            "c": "Inicia-se com a recusa total das letras clássicas e finaliza-se com a redação de tratados gramaticais em língua francesa pura.",
            "d": "Parte da defesa armada do regime monárquico e desemboca na nomeação perpétua para a presidência de tribunais alfandegários.",
            "e": "Origina-se da cópia dos manifestos futuristas italianos e termina na destruição manual de todos os seus livros impressos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a travessia do 'Eu' para o 'Nós': o jovem de 'Alguma Poesia' fechado em suas manias provincianas e no humor gauche percebe a dor do mundo em 1940 e deságua na explosão solidária e combativa de 'A Rosa do Povo' (1945).\n- **Etapa 2:** Evidenciar o mergulho no enigma da existência: desiludido com os autoritarismos ideológicos do pós-guerra, o poeta atinge em 'Claro Enigma' (1951) uma meditação metafísica serena e desolada, onde o rigor dos sonetos traduz a perplexidade diante do silêncio cósmico."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A tensão entre fragilidade física e responsabilidade histórica em 'Sentimento do Mundo' analisa-se em duas etapas reflexivas:",
        "alternativas": {
            "a": "Opõe a precariedade dos limites do corpo individual ao peso descomunal do sofrimento coletivo e faz da poesia instrumento de sustentação moral.",
            "b": "Afirma a capacidade do poeta de solucionar os conflitos mundiais por meio de intervenções militares diretas nos países europeus.",
            "c": "Demonstra a decisão do sujeito de abandonar a vida urbana para cultivar flores tropicais em ilhas desérticas do Atlântico Sul.",
            "d": "Comprova que o sentimento de angústia resultava exclusivamente de desavenças patrimoniais familiares no interior de Minas.",
            "e": "Sustenta que as guerras mundiais foram planejadas por escritores de vanguarda para dinamizar o mercado de livros raros."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a desproporção inicial: ter 'apenas duas mãos' confrontado com o 'sentimento do mundo' coloca em relevo a fraqueza do intelectual desarmado perante as tragédias do nazi-fascismo e do Estado Novo.\n- **Etapa 2:** Construir a saída ética: recusando a capitulação e o choro estéril, o poeta afirma sua marcha na 'terra escura' apoiado na 'esperança dos outros', provando que a literatura não pode ser covarde diante do sofrimento social."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O simbolismo da flor que rompe o asfalto em 'A flor e a náusea' desdobra-se em duas etapas de sentido poético e social:",
        "alternativas": {
            "a": "Confronta a brutalidade inerte da cidade opressiva com o milagre frágil da vida e afirma o papel da poesia como ato de resistência contra a desumanização.",
            "b": "Critica as falhas no asfaltamento das avenidas cariocas e sugere a contratação de empreiteiras estrangeiras para obras viárias.",
            "c": "Demonstra que a vegetação tropical cresce espontaneamente sem necessidade de cuidados botânicos em calçadas públicas.",
            "d": "Comprova que a náusea do sujeito lírico decorre de infecções bacterianas causadas pela poluição dos automóveis da capital.",
            "e": "Afirma a inutilidade de qualquer ato de resistência humana diante das determinações fatais da ordem econômica capitalista."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Descrever o cenário da asfixia: o asfalto, o rio de aço do tráfego urbano, a polícia e o desespero simbolizam a opressão do tempo fascista e a tirania do lucro sobre o homem comum.\n- **Etapa 2:** Revelar a força do milagre lírico: a flor que nasce feia e desbotada, mas viva, impõe uma pausa solene no mundo burguês ('façam completo silêncio, paralisem os negócios'), demonstrando que a semente da liberdade e da beleza nunca pode ser totalmente enterrada."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A concepção do fazer poético em 'Motivo', de Cecília Meireles, desdobra-se em duas etapas de fundamentação filosófica:",
        "alternativas": {
            "a": "Desvincula a arte da busca por recompensas materiais ou oscilações emocionais mundanas e ancora o ato poético na sacralidade pura do instante passageiro.",
            "b": "Exige que toda poesia sirva como peça de propaganda governamental para incentivar o recrutamento militar durante conflitos armados.",
            "c": "Afirma que o ofício do escritor depende da herança financeira de antepassados nobres para garantir a tranquilidade dos estudos.",
            "d": "Propõe a interdição de temas tristes nos livros líricos para preservar a moral conservadora das famílias da corte.",
            "e": "Sustenta que as composições poéticas devem seguir rigorosamente as regras da matemática euclidiana e da física newtoniana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Afastar as paixões egoístas: a recusa do 'gozo' e do 'tormento' e a afirmação 'não sou alegre nem sou triste: sou poeta' desnudam a poesia da vaidade burguesa e da psicologia melodramática.\n- **Etapa 2:** Estabelecer a fidelidade ao transitório: ao se definir como 'irmão das coisas fugidias' que viaja no vento, a autora entende que o dever do poeta é capturar a transcendência do momento que nasce e morre, sem rancor pela finitude."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A arquitetura polifônica do 'Romanceiro da Inconfidência' articula-se em duas etapas de análise estética e histórica:",
        "alternativas": {
            "a": "Reconstitui os eventos da conjuração mineira com rigor factual documental e transfigura os fatos em reflexão dramática universal sobre a traição e a liberdade.",
            "b": "Condena os poetas inconfidentes por terem lido autores iluministas franceses proibidos pela censura monárquica.",
            "c": "Demonstra que a exploração do ouro em Minas Gerais produziu enriquecimento distributivo pacífico para toda a população da colônia.",
            "d": "Limita o texto à narração linear dos julgamentos eclesiásticos sem conceder voz aos réus e condenados ao degredo.",
            "e": "Afirma que o enforcamento de Tiradentes foi uma encenação farsesca organizada para divertir nobres embaixadores europeus."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Fundamentar a narrativa no arquivo histórico: Cecília Meireles estuda exaustivamente os Autos da Devassa, resgatando nomes de ruas, datas, valores fiscais e documentos reais de Vila Rica com fidelidade historiográfica impecável.\n- **Etapa 2:** Elevar a história à estatura mítica e moral: por meio dos romances e cenários, a poeta orquestra os lamentos de Gonzaga, o desespero de Cláudio e o sacrifício de Tiradentes, transformando a derrota militar dos conspiradores em um triunfo eterno da sede de justiça do povo."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O projeto estético e espiritual de 'Tempo e Eternidade' (Murilo Mendes e Jorge de Lima) analisa-se em duas etapas:",
        "alternativas": {
            "a": "Mobiliza as rupturas formais da vanguarda surrealista contra o materialismo mecanicista e conclama à regeneração moral e cósmica da humanidade pelo cristianismo.",
            "b": "Defende o retorno compulsório aos dogmas da Inquisição espanhola medieval com a perseguição pública a pintores de vanguarda.",
            "c": "Proíbe a leitura de textos bíblicos nos seminários católicos para impor o estudo exclusivo de teorias comunistas revolucionárias.",
            "d": "Comprova que o desenvolvimento industrial do século XX solucionou todos os dilemas existenciais e espirituais do homem contemporâneo.",
            "e": "Sustenta que as manifestações religiosas populares do interior do país devem ser extintas em benefício da ciência pura."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Recusar a ilusão do progresso mecanicista: os autores viram que a civilização técnica descambara nas trincheiras e nos regimes sanguinários, desmascarando a autossuficiência do homem sem Deus.\n- **Etapa 2:** Proclamar a fé através da audácia formal: em vez de escrever poemas piedosos e convencionais, eles explodiram a sintaxe com metáforas visionárias e justaposições oníricas, provando que a transcendência cristã exige uma linguagem viva, vertiginosa e moderna."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A denúncia social em 'Essa Negra Fulô', de Jorge de Lima, estrutura-se em duas etapas de leitura crítica:",
        "alternativas": {
            "a": "Utiliza o ritmo hipnótico e sedutor dos versos populares para expor a crueldade sistemática e a exploração sexual da mulher escravizada no patriarcado.",
            "b": "Elogia as relações afetuosas e desinteressadas existentes entre sinhazinhas e mucamas nos engenhos de cana de açúcar.",
            "c": "Comprova que a servidão doméstica era uma escolha voluntária e bem remunerada pelas famílias ricas do Nordeste.",
            "d": "Demonstra que a abolição da escravidão foi uma concessão generosa outorgada pela bondade dos senhores de terras.",
            "e": "Afirma a superioridade moral das instituições escravistas sobre qualquer modalidade de contrato de trabalho livre moderno."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Subverter o tom da cantiga de roda: com versos curtos, repetições musicais e humor aparente, o poema parece à primeira vista uma cena doméstica engraçada ou uma cantiga folclórica inofensiva.\n- **Etapa 2:** Revelar a violência crua: o refrão expõe o roubo contínuo do corpo e da vida da mulher negra — ela faz a cama, ela lava o chão, ela tira os sapatos, ela apanha da sinhá e é abusada sexualmente pelo sinhô —, desmascarando a perversidade da ordem colonial escravista."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP52",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A desconstrução poética em 'A Rosa de Hiroshima', de Vinicius de Moraes, opera-se em duas etapas de impacto humanista:",
        "alternativas": {
            "a": "Ressignifica a tradição secular da rosa lírica como metáfora do cogumelo atômico mortífero e conclama os leitores ao dever moral de repudiar a barbárie armamentista.",
            "b": "Exalta o poder destrutivo das bombas radioativas como prova irrefutável da supremacia tecnológica das potências ocidentais.",
            "c": "Convoca os cientistas nucleares para acelerarem o desenvolvimento de armas biológicas de combate em florestas tropicais.",
            "d": "Comprova que as cinzas da fissão do urânio trouxeram fertilidade espontânea e riqueza agrícola para as províncias do Japão.",
            "e": "Sustenta que as artes líricas devem abster-se de julgar acontecimentos militares ocorridos fora do continente americano."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Dessacralizar o símbolo da beleza: ao transformar a rosa na 'anti-rosa radioativa / estúpida e inválida', o poeta arranca o leitor da contemplação lírica passiva e o confronta com a mutação horrível infligida aos corpos das crianças.\n- **Etapa 2:** Erigir o tribunal da memória: através dos versos anafóricos ('Pensem nas crianças / Pensem nas meninas / Mas oh não se esqueçam'), o poema institui um dever de memória inadiável para que a humanidade jamais normalize o apocalipse nuclear."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O poema 'O Elefante', presente em 'A Rosa do Povo' (1945), desdobra-se em duas etapas de leitura alegórica:",
        "alternativas": {
            "a": "Constrói a figura de um elefante frágil e desajeitado feito de pedaços de papel que busca o afeto e a comunicação humana em um mundo indiferente e hostil.",
            "b": "Descreve expedições cinegéticas realizadas por aristocratas europeus nas savanas da África meridional durante o século dezenove.",
            "c": "Propõe a importação de animais de grande porte para auxiliar no transporte de cana-de-açúcar pelas serras fluminenses.",
            "d": "Critica a extinção de mamíferos selvagens provocada pelo avanço das fábricas metalúrgicas no interior do estado de São Paulo.",
            "e": "Afirma a superioridade da força muscular dos animais de carga sobre a inteligência lógica dos trabalhadores assalariados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Fabricar a criatura poética: o eu lírico fabrica um elefante com poucos recursos (cola, panos velhos, folhas de jornal amassadas), representando a própria criação do poema em um tempo de desespero e penúria.\n- **Etapa 2:** Sofrer a rejeição e perseverar: o animal desajeitado sai pelas ruas escuras da cidade procurando amor, mas as portas se fecham e os homens fogem assustados; a despeito da indiferença do mundo, a poesia recusa calar-se e reconstrói a sua marcha solitária."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP52",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A singularidade do lirismo erótico e amoroso de Vinicius de Moraes nos sonetos decassílabos analisa-se em duas etapas:",
        "alternativas": {
            "a": "Rompe com o platonismo e a culpa religiosa abstrata para abraçar a plenitude do desejo corporal e consagra o instante terreno como a única eternidade acessível ao homem.",
            "b": "Retorna à condenação medieval do corpo humano como fonte exclusiva de pecado demoníaco e danação eterna.",
            "c": "Defende que os casamentos civis devem ser abolidos e substituídos por contratos financeiros temporários com prazo de noventa dias.",
            "d": "Comprova que o amor romântico só pode ser vivenciado por cortesãos aristocráticos diplomados em academias europeias.",
            "e": "Exige a interdição de qualquer manifestação de carinho físico entre os parceiros para preservar a pureza metafísica dos versos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmistificar o amor platônico: Vinicius afasta a figura da amada inatingível e etérea do Romantismo; seu amor tem carne, saliva, lágrimas, perfume, abraço e presença concreta na cama e na rua.\n- **Etapa 2:** Fundar a ética da intensidade: ao admitir que a paixão é passageira ('chama que se apaga'), ele não se desespera: afirma a infinitude do afeto enquanto ele dura, concedendo à experiência amorosa mundana a mais alta dignidade moral e lírica."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A meditação sobre a matéria do ferro e o esgotamento do solo em 'Confidência do Itabirano' (Drummond) estrutura-se em duas etapas:",
        "alternativas": {
            "a": "Associa a extração implacável da riqueza mineral de sua terra à formação de uma personalidade pétrea, seca e resistente ao sentimentalismo fácil.",
            "b": "Comemora o crescimento dos lucros das empresas multinacionais de mineração como triunfo incontestável da fraternidade humana.",
            "c": "Propõe a transformação de todas as serras de Minas Gerais em represas de águas termais para atrair turistas estrangeiros.",
            "d": "Demonstra que a poesia de Itabira foi escrita exclusivamente para orientar os maquinistas no transporte de vagões de carga.",
            "e": "Afirma a superioridade do minério de carvão importado da Inglaterra sobre os recursos metalúrgicos do território nacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar a mutilação da paisagem: a serra de Itabira que fornecia minério de ferro para as siderúrgicas do mundo deixava para trás apenas crateras, poeira e silêncio na cidade esvaziada.\n- **Etapa 2:** Interiorizar a dureza do mineral: o poeta afirma com lucidez cortante: 'De Itabira trouxe prendas diversas que ora vos ofereço: / noventa por cento de ferro nas calçadas / oitenta por cento de ferro nas almas'; a secura de sua dicção poética decorre do próprio metal entranhado em sua formação afetiva."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A abordagem da morte e da perda na lírica de Cecília Meireles em 'Mar Absoluto' articula-se em duas etapas de depuração poética:",
        "alternativas": {
            "a": "Supera o desespero e o lamento lacrimoso burguês ao compreender o perecimento individual como retorno harmonioso da matéria ao ciclo eterno do cosmos.",
            "b": "Prega a vingança sangrenta contra os médicos e boticários que não conseguiram curar epidemias que assolaram o litoral fluminense.",
            "c": "Afirma que a memória dos falecidos deve ser apagada das lápides funerárias para evitar perturbações espirituais aos vivos.",
            "d": "Comprova que o terror do túmulo pode ser superado mediante o pagamento de indulgências perpétuas nos cartórios de notas.",
            "e": "Sustenta que as almas dos marinheiros mortos em naufrágios permanecem presas para sempre às rochas pontiagudas dos recifes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Recusar o melodrama da dor: Cecília não escreve versos de autoflagelação histérica; a perda de entes queridos é acolhida com uma tristeza translúcida, sem gritos e sem rebeldia estéril.\n- **Etapa 2:** Integrar-se ao Absoluto: a morte é vista como dissolução serena da gota de água no oceano infinito; ao cantar o mar, a voz poética desfaz os limites do corpo e repousa na vastidão atemporal do universo."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A grandiosidade da arquitetura de 'Invenção de Orfeu' (Jorge de Lima) analisa-se em duas etapas de realização épico-mística:",
        "alternativas": {
            "a": "Funde matrizes camonianas, dantescas e bíblicas a mitos nordestinos e afro-indígenas em uma catedral verbal polifônica sobre a redenção do homem.",
            "b": "Limita o texto a uma paródia cômica de folhetins de capa e espada franceses publicados em jornais matutinos da capital.",
            "c": "Proíbe a utilização de metáforas cósmicas para registrar unicamente boletins meteorológicos da costa do litoral alagoano.",
            "d": "Comprova a tese de que a literatura épica em língua portuguesa encerrou-se definitivamente com o falecimento de Luís de Camões.",
            "e": "Sustenta que as obras de poesia devem ser redigidas por comissões de generais para garantir a exatidão das ordens de batalha."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Articular o cânone ocidental: Jorge de Lima domina as oitavas reais dantescas e os ecos de Camões, mobilizando a figura clássica do poeta Orfeu que desce aos infernos para resgatar a beleza e o sentido da vida.\n- **Etapa 2:** Enraizar o mito na terra brasileira: a epopeia transcende a erudição livresca ao incorporar o barro dos rios de Alagoas, as dores da escravidão, o canto das lavadeiras e as visões proféticas cristãs, erguendo um monumento linguístico único e visionário."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A ironia trágica presente no poema 'Elegia 1938' ('Trabalhas sem alegria para um mundo caduco...'), de Drummond, desdobra-se em duas etapas críticas:",
        "alternativas": {
            "a": "Desmascara a alienação da rotina burocrática dos cidadãos que sustentam regimes decadentes e convoca a consciência para a iminência de rupturas históricas necessárias.",
            "b": "Comemora o crescimento das exportações de tecidos finos e defende o aumento da jornada de trabalho nas fábricas têxteis da corte.",
            "c": "Afirma que os funcionários públicos de escalões modestos devem ser condecorados com honras militares por sua abnegação patriótica.",
            "d": "Propõe a queima compulsória de jornais sindicais para que a população tome conhecimento dos fatos apenas por meio da transmissão de rádio oficial.",
            "e": "Sustenta que as crises internacionais eram passageiras e seriam resolvidas com acordos de cavalheiros firmados em chancelarias diplomáticas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desvelar a hipocrisia do cotidiano: o homem comum trabalha, come, dorme e assina papéis como se tudo estivesse bem, mas está apenas mantendo as engrenagens de um 'mundo caduco' que apodrece por dentro sob a sombra do fascismo.\n- **Etapa 2:** Despertar a lucidez moral: o poema atua como um choque elétrico contra a conformidade covarde; não há salvação individual possível quando a estrutura inteira da civilização está à beira do desabamento."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A presença do tema da Inconfidência Mineira no 'Romanceiro' de Cecília Meireles dialoga com o contexto de 1953 em duas etapas de alcance cívico:",
        "alternativas": {
            "a": "Resgata a memória do sacrifício em favor da democracia no pós-Estado Novo e reafirma que a sede de liberdade renasce em qualquer época de tirania.",
            "b": "Defende a restauração imediata do regime colonial e o pagamento de impostos atrasados ao erário da monarquia lusitana.",
            "c": "Critica a figura de Tiradentes por ter desafiado a autoridade legal das cortes imperiais portuguesas em solo americano.",
            "d": "Comprova que o conflito de 1789 resultou de disputas mesquinhas de contrabandistas de aguardente sem relevância histórica.",
            "e": "Sustenta que a poesia de cunho histórico deve evitar reflexões sobre a liberdade para manter a neutralidade partidária."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contextualizar a publicação no pós-ditadura: publicado nos anos 1950, após a experiência traumática do Estado Novo varguista e no horizonte da Guerra Fria, o livro atualiza a luta contra a repressão de Estado na voz dos inconfidentes mártires.\n- **Etapa 2:** Proclamar o imperativo ético universal: o martírio de Tiradentes e a dor de Cláudio Manuel da Costa tornam-se faróis permanentes: o sonho da liberdade humana não envelhece nem pode ser destruído por cordas, forcas ou decretos de governantes tiranos."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O poema 'O Sobrevivente', de Carlos Drummond de Andrade, desdobra-se em duas etapas de sentido ético perante o massacre da guerra:",
        "alternativas": {
            "a": "Interroga a culpa de ter permanecido vivo enquanto milhões de seres humanos pereciam nas trincheiras e conclama à responsabilidade moral dos que restaram.",
            "b": "Celebra a sorte individual dos que escaparam dos bombardeios como prova de superioridade biológica sobre os combatentes mortos.",
            "c": "Propõe a realização de festas triunfais com queima de fogos de artifício nas praças públicas da capital federal.",
            "d": "Comprova que a neutralidade política durante as guerras mundiais foi a atitude mais nobre e virtuosa adotada pelos governantes.",
            "e": "Exige a concessão de pensões militares vitalícias a todos os intelectuais que redigiram crônicas sobre os combates no exterior."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o fardo da sobrevivência: escapar vivo da hecatombe planetária não é motivo de festa egoísta; é uma ferida psicológica profunda ('Impossível esquecer. Há um cheiro de cadáver no ar').\n- **Etapa 2:** Assumir o testemunho cívico: o sobrevivente carrega sobre os ombros a obrigação de contar a verdade aos pósteros, impedindo que o sacrifício dos que caíram seja apagado pelo esquecimento complacente dos que continuam lucrando com o mundo."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP52",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A eficácia antibélica de 'A Rosa de Hiroshima' (Vinicius de Moraes) analisa-se em duas etapas de construção retórica imperativa:",
        "alternativas": {
            "a": "Reitera a fórmula anafórica que obriga o leitor a contemplar a mutilação física dos inocentes e esvazia a flor de toda substância para desmascarar o crime atômico.",
            "b": "Utiliza versos satíricos ligeiros para divertir marinheiros que retornavam das expedições bélicas no Oceano Pacífico.",
            "c": "Elogia o progresso trazido pelas usinas de enriquecimento de urânio para o desenvolvimento de automóveis elétricos.",
            "d": "Demonstra que a destruição de Hiroshima foi um acidente geológico natural provocado por erupções vulcânicas submarinas.",
            "e": "Afirma a superioridade militar das potências aliadas que utilizaram as bombas para demonstrar coragem e bravura aos inimigos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Convocar a atenção ética: o verbo 'Pensem' repetido insistentemente ('Pensem nas crianças / Pensem nas meninas / Pensem nas mulheres') impede o leitor de desviar o olhar do horror humano das queimaduras e da cegueira provocadas pela radiação.\n- **Etapa 2:** Esvaziar o poema no niilismo da anti-rosa: a sequência final 'a anti-rosa fosca / sem cor sem perfume / sem rosa sem nada' sintetiza o vazio monstruoso da destruição atômica, desmascarando a ilusão de vitória de qualquer guerra moderna."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A superação do pitoresco regionalista tradicional em 'Poemas Negros', de Jorge de Lima, analisa-se em duas etapas:",
        "alternativas": {
            "a": "Ultrapassa o folclorismo exótico superficial e erige a dor e a resistência afro-brasileira à condição de matéria épica e trágica fundadora da identidade nacional.",
            "b": "Limita o texto à transcrição de receitas culinárias baianas sem qualquer menção aos conflitos sociais do cativeiro.",
            "c": "Defende o branqueamento compulsório da população através da concessão de incentivos fiscais a imigrantes europeus.",
            "d": "Comprova que as danças de terreiro eram manifestações cômicas criadas para entretenimento de capatazes e feitores.",
            "e": "Afirma que os escravizados do Nordeste aceitavam os castigos corporais como demonstrações de afeto familiar dos senhores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Rejeitar a caricatura exótica: Jorge de Lima não olha a cultura afro-brasileira como mera curiosidade de salão ou atração turística pitoresca para divertir as elites burguesas.\n- **Etapa 2:** Monumentalizar a resistência negra: o autor confere densidade trágica ao cativeiro, captando as raízes africanas, o batuque, a memória dos orixás e a voz sufocada dos deserdados como o coração pulsante da grandeza cultural do Brasil."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "O retorno ao rigor do soneto em 'Claro Enigma' (1951), de Carlos Drummond de Andrade, fundamenta-se em duas etapas de evolução estética:",
        "alternativas": {
            "a": "Emprega a disciplina métrica tradicional como couraça intelectual para conter a desolação metafísica diante da perda das certezas históricas e ideológicas.",
            "b": "Renega toda a poesia modernista anterior por considerá-la um erro de juventude que precisava ser punido pela Academia Brasileira de Letras.",
            "c": "Busca agradar aos generais da ditadura do Estado Novo para obter cargos diplomáticos remunerados nas embaixadas do exterior.",
            "d": "Comprova a incapacidade do verso livre de expressar sentimentos líricos genuínos na literatura moderna contemporânea.",
            "e": "Afirma a necessidade de proibir a publicação de livros poéticos que não utilizem rimas ricas em decassílabos heroicos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Descartar a apologia ao passado acadêmico: o soneto de 'Claro Enigma' não é uma cópia servil do Parnasianismo oitocentista; é uma forma tensa, moderna e amarga que carrega a desilusão pós-guerra.\n- **Etapa 2:** Usar a forma como barreira contra o caos: diante da desintegração das utopias políticas e da consciência da morte inevitável, o poeta refugia-se na disciplina severa da forma clássica para lapidar o enigma existencial do homem com rigor e dignidade suprema."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "poesia-de-30-drummond-mendes-meireles-vinicius",
        "enunciado": "A perenidade e atualidade da Poesia de 30 para o leitor do século XXI fundamenta-se em duas etapas de reflexão crítica:",
        "alternativas": {
            "a": "Consolida a consciência de que a arte não pode alienar-se perante o autoritarismo e a barbárie social e oferece ferramentas líricas imperecíveis de defesa da dignidade humana.",
            "b": "Demonstra que todos os conflitos bélicos e desigualdades econômicas do mundo moderno foram superados após a Segunda Guerra Mundial.",
            "c": "Comprova que a poesia deve limitar-se à reprodução burocrática de normas jurídicas aprovadas pelos parlamentos nacionais.",
            "d": "Revela que os poetas do modernismo foram esquecidos e não exercem qualquer influência sobre os autores contemporâneos.",
            "e": "Afirma a superioridade das máquinas mecânicas sobre quaisquer formas de sensibilidade moral ou criação estética."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a continuidade das ameaças históricas: as divisões da sociedade, a violência do Estado, a indiferença perante os oprimidos e a ameaça de aniquilação bélica continuam assombrando o presente, tornando textos como 'A flor e a náusea' e 'A Rosa de Hiroshima' dolorosamente contemporâneos.\n- **Etapa 2:** Oferecer a poesia como abrigo da dignidade: ao ensinar que no meio da noite escura há 'a esperança dos outros' e que a palavra poética pode desafiar a tirania, a Geração de 30 entrega a cada nova geração um mapa de coragem e sobrevivência espiritual."
    }
]

def balancear_questoes():
    distribuicao = collections.Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 52: {dict(distribuicao)}")
    
    questoes_finais = []
    letras = ['a', 'b', 'c', 'd', 'e']
    
    for i, q in enumerate(QUESTOES_RAW):
        alvo = GABARITO_ALVO[i]
        alt_original = q["alternativas"]
        correta_texto = alt_original[q["gabarito"]]
        
        incorretas = [alt_original[k] for k in letras if k != q["gabarito"]]
        
        novas_alts = {}
        idx_incorretas = 0
        for l in letras:
            if l == alvo:
                novas_alts[l] = correta_texto
            else:
                novas_alts[l] = incorretas[idx_incorretas]
                idx_incorretas += 1
                
        nova_q = {
            "id": q["id"],
            "habilidade": q["habilidade"],
            "dificuldade": q["dificuldade"],
            "objeto": q["objeto"],
            "enunciado": q["enunciado"],
            "alternativas": novas_alts,
            "gabarito": alvo,
            "resolucao": q["resolucao"]
        }
        questoes_finais.append(nova_q)
        
    return questoes_finais

def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "A Poesia de 30 (Carlos Drummond de Andrade, Cecília Meireles, Murilo Mendes, Jorge de Lima e Vinicius de Moraes)"')
    md.append('ebook_fonte: "em-lp-c52-obj1-poesia-de-30-drummond-mendes-meireles-vinicius.md"')
    md.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    md.append('total_exercicios: 60')
    md.append('distribuicao:')
    md.append('  basico: 20')
    md.append('  intermediario: 20')
    md.append('  dificil: 20')
    md.append("---\n")
    
    md.append("# Exercícios: A Poesia de 30: Consciência Crítica e Maturidade Lírica\n")
    
    # Bloco Básico
    md.append("## Nível Básico (Questões 1-20)\n")
    for q in questoes[:20]:
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**{int(q['id'][1:])}.** {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append(f"\n**Gabarito:** {q['gabarito'].upper()}")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Bloco Intermediário
    md.append("## Nível Intermediário (Questões 21-40)\n")
    for q in questoes[20:40]:
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**{int(q['id'][1:])}.** {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append(f"\n**Gabarito:** {q['gabarito'].upper()}")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Bloco Difícil
    md.append("## Nível Difícil (Questões 41-60)\n")
    for q in questoes[40:]:
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**{int(q['id'][1:])}.** {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append(f"\n**Gabarito:** {q['gabarito'].upper()}")
        md.append(f"**Resolução:**\n{q['resolucao']}\n")
        
    md.append("## Referências Bibliográficas\n")
    md.append("- ANDRADE, Carlos Drummond de. *Sentimento do mundo*. Rio de Janeiro: José Olympio, 1940. Edição comemorativa: São Paulo: Companhia das Letras, 2012.")
    md.append("- ANDRADE, Carlos Drummond de. *A rosa do povo*. Rio de Janeiro: José Olympio, 1945. Edição comemorativa: São Paulo: Companhia das Letras, 2012.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *Inconfidência de Cecília Meireles*. In: *Vários escritos*. 4. ed. São Paulo: Duas Cidades, 2004.")
    md.append("- CANDIDO, Antonio. *Inquietudes na poesia de Drummond*. In: *Vários escritos*. 4. ed. São Paulo: Duas Cidades, 2004.")
    md.append("- LIMA, Jorge de. *Invenção de Orfeu*. Rio de Janeiro: Livraria São José, 1952.")
    md.append("- MEIRELES, Cecília. *Romanceiro da Inconfidência*. Rio de Janeiro: Livros de Portugal, 1953. Edição crítica: São Paulo: Global, 2013.")
    md.append("- MENDES, Murilo. *A poesia em pânico*. Rio de Janeiro: Pongetti, 1937.")
    md.append("- MORAES, Vinicius de. *Antologia poética*. Rio de Janeiro: A Noite, 1954. Edição crítica: São Paulo: Companhia das Letras, 2009.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = balancear_questoes()
    conteudo = gerar_markdown(questoes)
    
    # 1. Filtro Preventivo de Blacklist
    blacklist = [
        r'\bsupracitad\w*\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se que a assertiva\b',
        r'\bassertiva\w*\b', r'\bmormente\b', r'\bno tocante a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind[ií]ve\w*\b', r'\binexor[aá]ve\w*\b',
        r'\bidiossincrasia\w*\b', r'\ban[aá]tema\w*\b', r'\bprerrogativa\w*\b',
        r'\bcorrobor\w*\b', r'\bintr[ií]nsec\w*\b', r'\bextr[ií]nsec\w*\b',
        r'\bdicotomia\w*\b', r'\bsubjacente\w*\b', r'\bef[eê]mer\w*\b',
        r'\bmitigar\w*\b', r'\bfomentar\w*\b', r'\bhegem[oô]nic\w*\b',
        r'\bepistemol[oó]gic\w*\b', r'\bontol[oó]gic\w*\b', r'\baxiol[oó]gic\w*\b',
        r'\bteleol[oó]gic\w*\b', r'\bhermen[eê]utic\w*\b', r'\bproped[eê]utic\w*\b',
        r'\bvern[aá]cul\w*\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b', r'\baqueloutro\w*\b'
    ]
    for termo in blacklist:
        matches = re.findall(termo, conteudo, re.IGNORECASE)
        if matches:
            raise ValueError(f"ERRO: Detectado termo proibido da Blacklist: '{matches[0]}'")
            
    # 2. Filtro de Cifrão R$
    if "R$" in conteudo:
        raise ValueError("ERRO: Detectada menção proibida a 'R$'. Use 'reais' ou 'centavos'.")
        
    # 3. Filtro de Diversidade de Abertura de Enunciados
    prefixos = []
    for q in questoes:
        words = q["enunciado"].strip().split()
        prefixo = " ".join(words[:3]).lower()
        prefixos.append(prefixo)
    contagem_prefixos = collections.Counter(prefixos)
    for pref, count in contagem_prefixos.items():
        if count > 6:
            raise ValueError(f"ERRO: Prefixo de enunciado '{pref}' repete-se {count} vezes (limite máximo é 6)!")

    # 4. Salvar Rascunho Temporário
    draft_path = "temp_draft_lp_em_c52.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # 5. Executar o Validador Oficial da Educamob
    target_path = "content/medio/volume-unico/lingua-portuguesa/cap-52-modernismo-2-fase-poesia-30/ebooks/em-lp-c52-obj1-poesia-de-30-drummond-mendes-meireles-vinicius-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_path, target_path]
    print(f"Executando validador: {' '.join(cmd)}")
    
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:\n", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 52 validado e salvo com sucesso em {target_path}!")

if __name__ == "__main__":
    validar_e_gerar()

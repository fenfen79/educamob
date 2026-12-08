# -*- coding: utf-8 -*-
"""
Script de construção e validação da lista de exercícios:
Capítulo 15 - O Sistema de Plantation e o Tráfico Transatlântico: A Escravidão Negra Moderna
História - Ensino Médio - Volume Único - Eixo II: Trabalho, Modos de Produção e Relações de Classe
60 Questões (20 Básicas, 20 Intermediárias, 20 Difíceis)
Gabaritos: 12 A, 12 B, 12 C, 12 D, 12 E (Streak max 1)
Destino: content/medio/volume-unico/historia/eixo-2-trabalho-producao/cap-15-plantation-trafico-transatlantico-escravidao-africana/ebooks/em-his-c15-plantation-trafico-transatlantico-escravidao-africana-exercicios.md
"""

import os
import sys
import subprocess
from collections import Counter

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-2-trabalho-producao\cap-15-plantation-trafico-transatlantico-escravidao-africana\ebooks\em-his-c15-plantation-trafico-transatlantico-escravidao-africana-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c15.md")

slug_objeto = "plantation-trafico-transatlantico-escravidao-africana-moderna"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS102",
        "O modelo produtivo colonial conhecido como 'plantation', amplamente implantado nas colônias tropicais da América a partir do século XVI, estruturava-se no tripé formado por:",
        [
            "Pequena propriedade camponesa familiar, policultura voltada ao mercado interno e trabalho cooperativo de imigrantes europeus assalariados.",
            "Indústria siderúrgica pesada, mineração mecanizada de carvão e emprego de operários protegidos por leis sindicais trabalhistas.",
            "Fazendas coletivas comunais de subsistência administradas por assembleias populares de pescadores ribeirinhos da costa litorânea.",
            "Propriedades estatais de criação de ovelhas administradas diretamente por monges beneditinos com proibição de exportação comercial.",
            "Grande propriedade territorial (latifúndio), monocultura voltada à exportação mercantil e exploração massiva do trabalho escravo."
        ],
        "E",
        "O sistema de plantation combinava latifúndio, monocultura especializada em produtos tropicais de alto valor e trabalho escravo mercantil."
    ),
    # q02 - Gab A
    (
        "EM13CHS201",
        "Na monumental obra 'O Trato dos Viventes', o historiador Luiz Felipe de Alencastro sustenta que a formação histórica do Brasil no período colonial caracterizou-se pelo fato de que:",
        [
            "O território colonial brasileiro e os entrepostos da costa ocidental africana (como Luanda e Benguela) formavam um espaço econômico e social bilateral integrado no Atlântico Sul.",
            "A economia colonial brasileira dependia do comércio de peles de animais selvagens importadas exclusivamente dos portos fluviais da Sibéria russa.",
            "Os proprietários de engenho do Nordeste recusavam a compra de cativos africanos, preferindo contratar marinheiros de frotas mercantes inglesas.",
            "A administração colonial foi transferida compulsoriamente para mosteiros de clausura instalados nas encostas da cordilheira dos Andes.",
            "O tráfico de escravizados foi uma atividade comercial deficitária mantida unicamente por caridade religiosa de bispos da diocese de Salvador."
        ],
        "A",
        "Alencastro demonstra que o Brasil colonial completava-se do outro lado do oceano: a engrenagem produtiva dependia do tráfico operado no Atlântico Sul."
    ),
    # q03 - Gab B
    (
        "EM13CHS401",
        "No vocabulário mercantil e fiscal do tráfico transatlântico de escravizados, a expressão 'Peça da Índia' era utilizada pelos traficantes para designar:",
        [
            "Uma moeda de prata cunhada em entrepostos comerciais de Goa para pagar tributos alfandegários devidos à coroa portuguesa.",
            "A unidade padrão de mercadoria humana representada por um africano adulto jovem, saudável e sem defeitos físicos visíveis.",
            "Um tecido bordado de seda oriental utilizado exclusivamente na confecção de toalhas de altares de catedrais da metrópole.",
            "A licença de navegação concedida a capitães de caravelas que transportavam especiarias através do estreito de Malaca.",
            "O título de nobreza monárquica atribuído aos grandes senhores de engenho que batiam recordes de exportação de açúcar branco."
        ],
        "B",
        "A expressão desumanizadora 'peça da Índia' transformava o ser humano em unidade métrica de contabilidade contábil e fiscal nos livros dos navios."
    ),
    # q04 - Gab C
    (
        "EM13CHS503",
        "Os navios negreiros que realizavam a travessia do oceano Atlântico transportando cativos africanos ficaram historicamente conhecidos no Brasil como 'tumbeiros' porque:",
        [
            "Transportavam cargas maciças de pedras de mármore destinadas à construção de mausoléus e sepulturas de nobres eclesiásticos em Lisboa.",
            "Eram embarcações blindadas com grossas placas de chumbo utilizadas exclusivamente no resgate de marinheiros náufragos em mares austrais.",
            "Apresentavam altíssima taxa de mortalidade durante a viagem decorrente de asfixia nos porões, fome, desidratação, escorbuto e epidemias virulentas.",
            "Eram comandados por sacerdotes franciscanos que realizavam cortejos fúnebres marítimos em homenagem a pescadores da costa do Algarve.",
            "Tinham a missão diplomática de recolher os restos mortais de governadores gerais falecidos nas feitorias da Ásia Menor."
        ],
        "C",
        "O termo 'tumbeiro' refletia a realidade aterradora dos navios: verdadeiras tumbas flutuantes onde até um quarto dos cativos morria antes de avistar o porto."
    ),
    # q05 - Gab D
    (
        "EM13CHS102",
        "No complexo produtivo do engenho de açúcar do Brasil colonial, a etapa da 'moenda' era considerada o espaço mais perigoso e temido pelos escravizados porque:",
        [
            "Exigia que os trabalhadores manuseassem substâncias radioativas sem proteção corporal adequada em ambientes fechados.",
            "Ocorria em galerias subterrâneas de mineração de calcário desprovidas de qualquer sistema de ventilação mecânica.",
            "Obrigava os operários a caminharem descalços sobre brasas ardentes durante as celebrações festivas da padroeira do engenho.",
            "Os pesados rolos cilíndricos de ferro ou madeira trituravam a cana em movimento contínuo, causando frequentes mutilações e mortes de trabalhadores.",
            "Os cativos eram coagidos a permanecerem deitados na terra úmida por três dias consecutivos para verificar o ponto de cristalização da garapa."
        ],
        "D",
        "A moenda era uma engrenagem implacável: se a mão do cativo prendesse nos cilindros, um machado ficava ao lado para decepar o braço antes que o corpo fosse triturado."
    ),
    # q06 - Gab E
    (
        "EM13CHS401",
        "Segundo estudos de demografia histórica sobre a escravidão açucareira colonial (como os trabalhos de Stuart Schwartz), a expectativa de vida útil de um africano escravizado no eito era de:",
        [
            "Aproximadamente cinquenta anos de trabalho ininterrupto com direito a descanso semanal remunerado aos domingos.",
            "Mais de quarenta anos de produtividade máxima garantida por alimentação farta e atendimento em hospitais especializados da corte.",
            "Cerca de trinta e cinco anos de atividade laboral com posterior aposentadoria compulsória paga por ordens terceiras da diocese.",
            "Pelo menos vinte e cinco anos de serviços gerais graças ao uso de equipamentos de proteção individual fornecidos pelos senhores.",
            "Apenas sete a dez anos de trabalho após a chegada à colônia, em virtude do esgotamento físico extremo, má alimentação e castigos brutais."
        ],
        "E",
        "O cálculo econômico senhorial preferia moer a vida do cativo em poucos anos de jornadas desumanas de 18 horas e recomprar novos escravos no tráfico atlântico."
    ),
    # q07 - Gab A
    (
        "EM13CHS401",
        "Entre os instrumentos de suplício e disciplina senhorial amplamente utilizados nos engenhos coloniais para punir e aterrorizar os escravizados, destacava-se:",
        [
            "O tronco e o pelourinho, acompanhados de chicotadas, gargalheiras de ferro com pontas e a máscara de folha de Flandres.",
            "A imposição de leitura obrigatória de sonetos renascentistas de Luís de Camões sob vigilância de mestres de caligrafia da corte.",
            "A cobrança de multas monetárias descontadas da folha de pagamento quinzenal de serviços agrícolas executados na safra.",
            "O confisco de ações e títulos imobiliários de bancos de investimentos guardados em cofres de ordens religiosas de Olinda.",
            "A transferência compulsória do cativo para cursos de graduação em direito canônico na Universidade de Coimbra em Portugal."
        ],
        "A",
        "A violência corporal era o pilar da dominação colonial: troncos, correntes, ferro em brasa e açoites públicos visavam quebrar a dignidade e a rebeldia do cativo."
    ),
    # q08 - Gab B
    (
        "EM13CHS503",
        "Na formulação do filósofo contemporâneo Achille Mbembe, a 'necropolítica' aplica-se com precisão à escravidão de plantation moderna porque:",
        [
            "Os governantes das metrópoles europeias proibiram qualquer punição corporal contra escravizados em todas as colônias tropicais da América.",
            "O sistema colonial instituía zonas de morte onde a soberania exercia-se pelo poder de ditar quem podia viver e quem devia morrer no interesse do capital.",
            "Os proprietários de engenho transferiam a administração de suas fazendas para congregações religiosas comprometidas com a paz universal.",
            "A escravidão era uma instituição democrática em que senhores e escravos partilhavam os lucros da produção açucareira em igualdade.",
            "O Estado colonial proibia o comércio marítimo de cativos para priorizar a conservação ambiental das florestas litorâneas nativas."
        ],
        "B",
        "Mbembe define a plantation como laboratório pioneiro da necropolítica: o escravizado era desumanizado e mantido vivo no limite entre a vida e a morte para gerar lucro."
    ),
    # q09 - Gab C
    (
        "EM13CHS601",
        "O Quilombo dos Palmares, que resistiu por quase um século na Serra da Barriga (atual estado de Alagoas), constituiu-se historicamente como:",
        [
            "Um acampamento temporário de contrabandistas de ouro e diamantes chefiado por marinheiros desertores de frotas inglesas e holandesas.",
            "Uma colônia agrícola fundada pela coroa portuguesa para produzir alimentos destinados a tropas de cavalaria da guarda colonial.",
            "Uma complexa confederação autônoma de mocambos que reuniu milhares de negros fugidos, indígenas e camponeses pobres em resistência ao escravismo.",
            "Um mosteiro jesuítico fortificado onde os cativos realizavam votos perpétuos de clausura religiosa sob supervisão de bispos de Salvador.",
            "Uma guarnição militar holandesa instalada nas montanhas para vigiar os canais de navegação da foz do rio São Francisco."
        ],
        "C",
        "Palmares foi uma autêntica república de mocambos, com economia policultora diversificada e defesa militar sofisticada contra expedições paulistas e coloniais."
    ),
    # q10 - Gab D
    (
        "EM13CHS503",
        "Na reflexão sociológica de Lélia Gonzalez, o conceito de 'Amefricanidade' foi formulado para valorizar:",
        [
            "A superioridade cultural e militar dos navegadores ibéricos que introduziram os canhões de fogo e a navegação oceânica no continente.",
            "A subordinação definitiva das línguas e costumes das populações africanas e indígenas aos cânones estéticos clássicos da Europa Ocidental.",
            "A criação de um mercado comum aduaneiro unificado ligando exclusivamente as colônias inglesas do norte às capitais do império britânico.",
            "A experiência histórica, a resistência cultural e a reinvenção civilizatória compartilhada por africanos e povos originários na diáspora das Américas.",
            "A recusa dos movimentos negros contemporâneos em participarem de debates políticos sobre igualdade racial em universidades brasileiras."
        ],
        "D",
        "Lélia Gonzalez cunhou 'Amefricanidade' para expressar a identidade afrodiaspórica viva e indômita que teceu a cultura, a linguagem e as lutas do continente."
    ),
    # q11 - Gab E
    (
        "EM13CHS503",
        "No poema abolicionista 'O Navio Negreiro', publicado em 'Os Escravos', o poeta brasileiro Antônio de Castro Alves utilizou a poesia social para denunciar:",
        [
            "A cobrança de tarifas aduaneiras elevadas sobre a importação de peças mecânicas de relógios suíços em portos do Sudeste.",
            "A falta de iluminação noturna nos cais de desembarque de sacas de farinha de trigo na comarca litorânea de Santos.",
            "A concorrência comercial desleal exercida por companhias de caravelas francesas contra os estaleiros de construção naval da Bahia.",
            "A proibição do consumo de aguardente de cana entre os soldados que compunham as guarnições militares das fortalezas da barra.",
            "A barbárie desumana do tráfico negreiro, retratando o sofrimento atroz, a loucura e a morte de africanos encarcerados nos porões dos tumbeiros."
        ],
        "E",
        "Com imagens líricas lancinantes, Castro Alves ecoou o clamor de denúncia ('Era um sonho dantesco... o tombadilho que das luzernas avermelha o brilho...'), sacudindo o país."
    ),
    # q12 - Gab A
    (
        "EM13CHS102",
        "A tese econômica desenvolvida pelo historiador caribenho Eric Williams em 'Capitalismo e Escravidão' estabelece que:",
        [
            "Os lucros astronômicos auferidos com o tráfico transatlântico de escravizados e a produção da plantation financiaram a acumulação de capital da Revolução Industrial britânica.",
            "A escravidão nas colônias americanas foi um acidente histórico deficitário que atrasou o desenvolvimento dos bancos comerciais de Londres.",
            "As companhias de comércio da Inglaterra libertaram os escravizados do Caribe por motivos estritamente humanitários e altruístas da coroa.",
            "A produção açucareira colonial dependia de empréstimos concedidos por corporações sindicais de artesãos de cidades alemãs do Báltico.",
            "O trabalho escravo era incompatível com o comércio de mercadorias, mantendo as colônias isoladas de qualquer contato com o mercado europeu."
        ],
        "A",
        "Williams demonstrou que o sangue do trabalho escravo e o comércio triangular financiaram a arrancada do capitalismo fabril britânico no século XVIII."
    ),
    # q13 - Gab B
    (
        "EM13CHS401",
        "A cerimônia do batismo forçado, imposta pela Igreja Católica e pelas autoridades coloniais aos africanos antes do embarque nos portos da costa africana, visava:",
        [
            "Conceder imediatamente a liberdade civil e o retorno dos indivíduos cativos às suas famílias nas aldeias do interior do continente.",
            "Legitimar espiritualmente a desumanização e a escravização dos cativos, apagando suas identidades ancestrais e impondo a submissão aos senhores cristãos.",
            "Permitir que os prisioneiros assumissem a chefia de expedições de comércio naval pelo oceano Índico com remuneração em moedas de ouro.",
            "Proibir o trabalho braçal de todos os batizados em lavouras de cana de açúcar e nas caldeiras dos engenhos coloniais do Nordeste.",
            "Transferir a custódia dos cativos para conselhos de filósofos humanistas de faculdades universitárias da Península Itálica."
        ],
        "B",
        "O batismo em massa nas praias africanas despojava o cativo de seu nome original, chancelando teologicamente o cativeiro com a promessa de 'salvação da alma'."
    ),
    # q14 - Gab C
    (
        "EM13CHS401",
        "No complexo da sociedade açucareira colonial brasileira, a 'casa de purgar' desempenhava uma função técnica essencial no processo de produção ao:",
        [
            "Realizar o julgamento sumário e a execução pública de escravizados acusados de feitiçaria ou conspiração contra o feitor do engenho.",
            "Armazenar a pólvora e as armas de fogo utilizadas pela guarda particular do senhor de engenho em incursões nas matas circunvizinhas.",
            "Separar o melaço impuro do açúcar bruto colocado em formas cônicas de barro, permitindo a obtenção do açúcar branco de alto valor no mercado europeu.",
            "Hospedar os diplomatas e mercadores estrangeiros que visitavam as comarcas açucareiras durante as festividades solenes do período pascoal.",
            "Guardar as ferramentas manuais de colheita e os arreios de couro utilizados pelos tropeiros no transporte de mantimentos para o litoral."
        ],
        "C",
        "Na casa de purgar, a garapa cozida descansava em fôrmas com camadas de argila úmida para branquear o açúcar, separando o melaço do produto fino exportável."
    ),
    # q15 - Gab D
    (
        "EM13CHS401",
        "A prática de queimar com ferro em brasa marcas e símbolos na pele dos cativos recém-desembarcados (a chamada 'carimbagem') tinha como objetivo primordial:",
        [
            "Prestar homenagens religiosas aos santos padroeiros das ordens monásticas encarregadas da catequese nas capitanias do Sul.",
            "Identificar os trabalhadores que possuíam formação técnica em navegação e astronomia para promovê-los a contramestres de caravelas.",
            "Conceder imunidade tributária às famílias dos cativos perante os tribunais aduaneiros da mesa de inspeção do porto de Salvador.",
            "Atestar o pagamento dos impostos alfandegários devidos à coroa e comprovar a propriedade privada do senhor sobre a mercadoria humana.",
            "Garantir a preservação da memória das linhagens dinásticas dos reis africanos que governavam reinos do litoral da Guiné."
        ],
        "D",
        "A marcação a ferro quente gravava no corpo do cativo a chancela fiscal da coroa (*marca real*) e as iniciais do senhorio, atestando a posse jurídica da coisa."
    ),
    # q16 - Gab E
    (
        "EM13CHS601",
        "Além da fuga para os quilombos, a resistência escrava no cotidiano das propriedades açucareiras manifestava-se através de formas sofisticadas de luta, como:",
        [
            "A apresentação de recursos jurídicos formais com sustentação oral de advogados cativos perante o Tribunal da Relação da Bahia.",
            "O alistamento voluntário em regimentos de fuzileiros da marinha real portuguesa para lutar em guerras territoriais no canal da Mancha.",
            "A realização de greves de operários fabris convocadas por delegados sindicais em portos exportadores de aguardente e fumo.",
            "A compra de lotes de terras agricultáveis por meio de financiamentos bancários subsidiados concedidos pelo Banco Real de Lisboa.",
            "O banzo (depressão profunda e recusa em alimentar-se), envenenamento de feitores, quebra deliberada de maquinários da moenda e manutenção do candomblé."
        ],
        "E",
        "A resistência combinava confronto violento com táticas de sobrevivência psíquica: sabotagem de caldeiras, suicídio/banzo, abortos e recriação religiosa nos terreiros."
    ),
    # q17 - Gab A
    (
        "EM13CHS102",
        "O impacto demográfico do tráfico transatlântico sobre o continente africano ao longo de mais de três séculos foi catastrófico porque:",
        [
            "Retirou compulsoriamente mais de doze milhões de africanos em plena idade produtiva e reprodutiva, gerando despovoamento, guerras internas e desestruturação social.",
            "Provocou o enriquecimento maciço de todos os camponeses da África subsaariana através de remessas monetárias em ouro enviadas pelos portos da Bahia.",
            "Eliminou completamente as divisões étnicas e linguísticas do continente africano, unificando todos os povos sob uma mesma dinastia monárquica.",
            "Estimulou a mecanização imediata de todas as lavouras agrícolas africanas por meio de doações tecnológicas enviadas por cortes europeias.",
            "Determinou o isolamento comercial total da África, proibindo qualquer tipo de contato marítimo com os mercados do Mediterrâneo e do Índico."
        ],
        "A",
        "O dreno de mais de 12 milhões de jovens e adultos desarticulou sistemas agrícolas tradicionais na África, alimentando guerras predatórias por novos cativos."
    ),
    # q18 - Gab B
    (
        "EM13CHS401",
        "O papel das irmandades religiosas de homens pretos (como a Irmandade de Nossa Senhora do Rosário dos Homens Pretos) na América portuguesa destacou-se por:",
        [
            "Defender o fechamento de todas as igrejas e conventos coloniais para impor o culto monoteísta trazido do extremo oriente da Ásia.",
            "Constituir espaços de solidariedade mútua, proteção comunitária, preservação de tradições africanas sob capa cristã e arrecadação de fundos para alforrias.",
            "Treinar regimentos armados de cavalaria pesada para invadir e saquear as comarcas mineradoras de diamantes em Minas Gerais.",
            "Exigir que todos os associados queimassem seus instrumentos musicais e atabaques em praça pública diante de tribunais episcopais.",
            "Proibir terminantemente que qualquer africano escravizado pudesse comprar sua carta de alforria ou acumular bens pecuniários pessoais."
        ],
        "B",
        "As irmandades leigas eram trincheiras de sociabilidade e resistência: organizavam funerais dignos, juntavam economias para comprar liberdades e celebravam o rei do congo."
    ),
    # q19 - Gab C
    (
        "EM13CHS201",
        "Ao examinar a ideologia jurídica e teológica que legitimou a escravidão africana na Idade Moderna, constata-se a utilização deliberada do mito bíblico da:",
        [
            "Torre de Babel, utilizado para justificar que todos os povos deveriam falar obrigatoriamente a língua portuguesa arcaica da metrópole.",
            "Arca de Noé, utilizada para proibir a navegação marítima de caravelas comerciais durante os períodos de tempestades tropicais de verão.",
            "'Maldição de Cam', que apresentava os povos negros como descendentes amaldiçoados de Canaã destinados por Deus à servidão eterna perante os brancos.",
            "Criação de Eva a partir da costela de Adão, utilizada para impedir que mulheres cativas trabalhassem em lavouras de cana de açúcar.",
            "Passagem do Mar Vermelho por Moisés, utilizada para exigir a fuga imediata de todos os operários para florestas densas da bacia amazônica."
        ],
        "C",
        "A leitura distorcida do relato bíblico de Cam (Gênesis 9) foi cinicamente instrumentalizada por teólogos e juristas para justificar a inferioridade biológica e o cativeiro negro."
    ),
    # q20 - Gab D
    (
        "EM13CHS401",
        "No complexo da plantation canavieira, a função da figura do 'senhor de engenho' ia além da condição de empresário rural, constituindo-se como:",
        [
            "Um funcionário assalariado nomeado por concurso público com mandato bienal temporário fiscalizado por câmaras de vereadores provinciais.",
            "Um diplomata estrangeiro encarregado de negociar tratados aduaneiros secretos com o imperador da corte russa em Moscou.",
            "Um sacerdote beneditino que renunciava ao casamento e à riqueza material para viver em celas de oração nos canaviais.",
            "O patriarca absoluto de uma extensa rede de parentesco, compadrio, dependentes livres agregados e escravizados, exercendo autoridade quase soberana no feudo colonial.",
            "Um líder militar popular eleito democraticamente por aclamação de lavradores camponeses e trabalhadores braçais da aldeia."
        ],
        "D",
        "O senhor de engenho personificava o patriarcalismo colonial: exercia poder de vida e morte sobre a senzala, apadrinhava colonos livres e mandava na política local."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS102",
        "A dinâmica do chamado 'comércio triangular' no Atlântico Norte e Sul durante os séculos XVII e XVIII operava por meio da articulação entre:",
        [
            "O comércio exclusivo de cavalos de guerra entre a Inglaterra, os reinos da Escandinávia e os portos de pesca do mar de Barents.",
            "A exportação de café e trigo das colônias norte-americanas para abastecer feiras medievais de tecidos no norte da Itália.",
            "A troca direta de manufaturas mecânicas fabricadas na América do Sul por especiarias cultivadas em plantações da Austrália.",
            "A doação compulsória de moedas de ouro cunhadas nas capitanias do interior para custear expedições arqueológicas no Egito.",
            "A troca de manufaturas e armas europeias na costa africana por escravizados, que produziam matérias-primas na América para abastecer as metrópoles."
        ],
        "E",
        "O comércio triangular integrava três continentes: bens manufaturados (armas, pólvora, aguardente) compravam cativos na África, que geravam açúcar e tabaco nas Américas."
    ),
    # q22 - Gab A
    (
        "EM13CHS401",
        "A diferenciação interna da força de trabalho escravizada no Brasil colonial expressava-se na oposição entre os 'escravos do eito' e os 'escravos domésticos', na qual:",
        [
            "Os escravos do eito sofriam a mais extenuante e desumanizadora rotina no canavial sob o chicote do feitor, enquanto os domésticos atuavam na casa-grande sob vigilância íntima.",
            "Os escravos do eito recebiam salários pagos em moedas de prata e tinham o direito de adquirir terras públicas nos arredores da vila colonial.",
            "Os escravos domésticos trabalhavam exclusivamente na mineração subterrânea de diamantes e carvão mineral em comarcas das montanhas.",
            "Os escravos do eito eram todos alforriados automaticamente após cinco safras agrícolas completas por força de alvarás da coroa.",
            "Os escravos domésticos tinham assento permanente nas sessões das Câmaras Municipais para votar leis que regulavam o preço da carne."
        ],
        "A",
        "Embora todos fossem cativos sujeitos à violência senhorial, os escravos do eito viviam em condições biológicas degradantes, enquanto os domésticos sofriam controle psicológico asfixiante."
    ),
    # q23 - Gab B
    (
        "EM13CHS201",
        "Ao analisar a transição da mão de obra indígena para a escravidão africana na América portuguesa a partir de meados do século XVI, historiadores ressaltam que:",
        [
            "Os povos indígenas recusavam terminantemente qualquer tipo de trabalho manual por seguirem ensinamentos de filósofos pacifistas gregos.",
            "A alta mortalidade indígena por epidemias, a oposição dos jesuítas à escravização dos aldeados e a alta lucratividade do tráfico negreiro impulsionaram o cativo africano.",
            "A coroa portuguesa aprovou leis que proibiram a exportação de açúcar para qualquer mercado europeu que utilizasse trabalho cativo.",
            "Os governadores gerais foram proibidos pelo papa de comprar cativos africanos em cumprimento a bulas de condenação do comércio mercantil.",
            "Os fazendeiros coloniais consideravam a compra de escravizados africanos como um investimento financeiro de alto prejuízo econômico."
        ],
        "B",
        "O tráfico negreiro era em si um dos negócios mais rentáveis da coroa e dos mercadores portugueses, gerando receitas fiscais e suprindo o massacre epidemiológico dos indígenas."
    ),
    # q24 - Gab C
    (
        "EM13CHS401",
        "A figura do 'feitor' (*capataz*) na engrenagem cotidiana da grande lavoura escravista representava o braço armado da disciplina senhorial porque:",
        [
            "Era um magistrado togado de carreira indicado pelo Supremo Tribunal de Lisboa para administrar a concessão de alforrias em juízo.",
            "Exercia suas funções desarmado, aplicando apenas sermões de fraternidade cristã aos trabalhadores que descumprissem ordens da casa-grande.",
            "Vigiava os cativos no campo, marcava o ritmo desumano das tarefas e aplicava castigos corporais imediatos para sufocar qualquer indisciplina.",
            "Recebia comissões em ouro proporcionais ao número de escravizados que libertasse e enviasse para terras de posse livre no sertão.",
            "Subordinava-se à assembleia de moradores da senzala, acatando as decisões coletivas sobre horários de início e término da moagem."
        ],
        "C",
        "O feitor era o agente executor do terror senhorial: armado de chicote, bacalhau e armas de fogo, garantia com vigilância e medo a produtividade do canavial."
    ),
    # q25 - Gab D
    (
        "EM13CHS503",
        "O fenômeno do 'banzo', frequentemente registrado por cronistas e médicos coloniais nos séculos XVII e XVIII, descrevia uma reação dos escravizados caracterizada por:",
        [
            "Uma celebração festiva com danças e cantos realizada semanalmente nos portos de mar para comemorar a chegada de navios mercantes.",
            "Uma insurreição militar com armas de cerco pesadas voltada a queimar as igrejas paroquiais e os palácios de governadores provinciais.",
            "A criação de cooperativas agrícolas familiares que vendiam hortaliças orgânicas nos mercados de abastecimento urbano das capitais.",
            "Um estado de profunda prostração psicológica, tristeza lancinante e apatia que levava o cativo a recusar comida até a morte por inanição.",
            "Um contrato trabalhista temporário que garantia aos marinheiros africanos o pagamento de aposentadorias por invalidez na velhice."
        ],
        "D",
        "O banzo era a dor incurável do desenraizamento e da desumanização: uma forma extrema de recusa íntima ao cativeiro através da morte voluntária pela tristeza e fome."
    ),
    # q26 - Gab E
    (
        "EM13CHS401",
        "A estrutura física e arquitetônica da 'senzala' nos engenhos coloniais do Nordeste refletia a lógica da contenção e controle ao constituir-se como:",
        [
            "Aposentos amplos e ventilados com jardins particulares individuais desenhados para o repouso saudável de casais de trabalhadores.",
            "Bibliotecas públicas equipadas com obras clássicas de literatura renascentista para instrução dos filhos dos cativos em idade escolar.",
            "Salas de cirurgia médica dotadas de instrumentos esterilizados para garantir a saúde preventiva de todos os operários da lavoura.",
            "Oficinas mecânicas autônomas operadas por conselhos de operários que decidiam o ritmo de confecção de peças de ferro fundido.",
            "Alojamentos coletivos precários, escuros, sem ventilação adequada e trancados pelo lado de fora à noite para impedir fugas e conspirações."
        ],
        "E",
        "A senzala era projetada como um depósito humano de vigilância: sem janelas, superlotada, insalubre e trancada a ferrolho para evitar a fuga noturna."
    ),
    # q27 - Gab A
    (
        "EM13CHS401",
        "Ao examinar a dieta alimentar fornecida aos escravizados nas grandes propriedades açucareiras, historiadores nutricionais apontam que a alimentação caracterizava-se por:",
        [
            "Extrema monotonia calórica e severa carência proteica e vitamínica, assentada na farinha de mandioca, feijão, restos de carne-seca ou peixe salgado.",
            "Banquete variado com consumo abundante de carnes nobres de caça, vinhos finos europeus e frutas cristalizadas importadas do Mediterrâneo.",
            "Cardápio elaborado por nutricionistas formados na corte de Versalhes para garantir a longevidade centenária da força de trabalho.",
            "Proibição do consumo de água potável em benefício do consumo exclusivo de leite de ovelha pasteurizado em tonéis de carvalho.",
            "Refeições fornecidas em restaurantes públicos municipais financiados pelos orçamentos das câmaras de vereadores provinciais."
        ],
        "A",
        "A dieta pobre e desequilibrada (quase só mandioca e feijão) mantinha os cativos cronicamente desnutridos, suscetíveis a verminoses, beribéri e morte prematura."
    ),
    # q28 - Gab B
    (
        "EM13CHS601",
        "A célebre liderança de Zumbi dos Palmares no final do século XVII destacou-se no cenário da resistência antiescravista ao:",
        [
            "Assinar um tratado de paz com o governador colonial aceitando a devolução de todos os negros fugidos em troca de uma medalha de ouro.",
            "Recusar o acordo conciliador proposto pelo governador Aires de Saldanha (que previa libertar apenas os nascidos em Palmares) e lutar até a morte pela liberdade plena.",
            "Determinar a conversão forçada de todos os habitantes de mocambos ao catolicismo romano sob a autoridade dos bispos de Olinda.",
            "Ordenar que os guerreiros palmarinos abandonassem as serras e se entregassem compulsoriamente como colonos nas lavouras do Recôncavo.",
            "Exigir que todas as mulheres quilombolas fossem enviadas para estudar artes plásticas em academias de pintura na cidade de Lisboa."
        ],
        "B",
        "Zumbi rompeu com Ganga Zumba, que aceitara um acordo que entregava cativos fugidos de volta aos engenhos, consagrando o princípio inegociável da liberdade coletiva."
    ),
    # q29 - Gab C
    (
        "EM13CHS102",
        "A concessão de monopólios régios de tráfico e exploração colonial através de companhias de comércio privilegiadas (como a Companhia Geral do Comércio do Brasil) visava:",
        [
            "Permitir que qualquer marinheiro pobre comprasse navios para vender açúcar diretamente aos consumidores do porto de Hamburgo.",
            "Estimular a concorrência comercial irrestrita entre todas as casas comerciais da colônia com eliminação de tarifas aduaneiras.",
            "Garantir à coroa e a um grupo seleto de grandes mercadores metropolitanos o controle exclusivo das compras coloniais e dos suprimentos de cativos.",
            "Proibir o embarque de africanos nos portos de Angola e Moçambique para proteger os negócios de pescadores de bacalhau do Atlântico Norte.",
            "Transferir o patrimônio do tesouro público de Portugal para cooperativas de tecelões autônomos da cidade do Porto."
        ],
        "C",
        "As companhias monopolistas fechavam o exclusivo metropolitano, controlando preços de compra do açúcar na colônia e vendendo cativos a preços extorsivos."
    ),
    # q30 - Gab D
    (
        "EM13CHS401",
        "A 'brecha camponesa' no sistema escravista colonial, conceito amplamente debatido na historiografia brasileira (como nas teses de Ciro Flamarion Cardoso), consistia na:",
        [
            "Abertura de crateras no solo das senzalas para permitir que os cativos se escondessem durante as inspeções de fiscais da coroa portuguesa.",
            "Concessão governamental de passaportes diplomáticos que autorizavam os escravizados a viajar aos fins de semana para cidades vizinhas.",
            "Obrigatoriedade de que todos os proprietários de terras doassem cinquenta por cento dos canaviais aos filhos dos trabalhadores manuais.",
            "Permissão senhorial para que os escravizados cultivassem pequenas roças familiares em dias de descanso, vendendo o excedente para comprar a alforria.",
            "Criação de tribunais trabalhistas rurais encarregados de homologar contratos de trabalho assalariado entre senhores e libertos."
        ],
        "D",
        "A roça autônoma aos domingos e feriados permitia ao cativo melhorar sua dieta e acumular pecúlio (dinheiro), embora fortalecesse a sua fixação ao engenho."
    ),
    # q31 - Gab E
    (
        "EM13CHS201",
        "A perseguição cultural e religiosa sistemática movida pelas autoridades coloniais e pela Inquisição contra os saberes e crenças dos africanos escravizados visava:",
        [
            "Incentivar o aprendizado de línguas e dialetos da África Ocidental em escolas públicas primárias das capitanias do Nordeste.",
            "Garantir a preservação dos cultos aos orixás nos pátios das câmaras de vereadores durante as sessões de aprovação de orçamentos.",
            "Conceder títulos de cavaleiros de ordens militares aos sacerdotes de religiões tradicionais de matriz africana que habitassem os burgos.",
            "Subordinar a nomeação de governadores de capitania à autoridade religiosa de rainhas e reis tradicionais dos reinos iorubás.",
            "Destruir a coesão identitária das comunidades negras, criminalizando seus rituais como 'feitiçaria' e impondo a vigilância ideológica da fé católica."
        ],
        "E",
        "Rotular as religiões e línguas africanas como feitiçaria e heresia era estratégia de desestruturação cultural necessária para manter o domínio sobre os cativos."
    ),
    # q32 - Gab A
    (
        "EM13CHS503",
        "O papel pioneiro da intelectual e ativista negra Lélia Gonzalez nos estudos sobre a formação social brasileira caracterizou-se pela formulação de que:",
        [
            "O racismo no Brasil opera de forma sofisticada e dissimulada sob o mito da democracia racial, articulando a exploração de raça, classe e gênero de mulheres negras.",
            "A sociedade brasileira nunca conheceu qualquer tipo de preconceito racial em razão da convivência pacífica e igualitária celebrada na casa-grande.",
            "A cultura africana não exerceu qualquer influência linguística ou culinária sobre a formação dos costumes e da identidade nacional brasileira.",
            "As mulheres negras ocupavam os mais altos postos diplomáticos e ministeriais nas cortes coloniais da dinastia de Bragança.",
            "O combate às desigualdades raciais deve ser substituído pela defesa da restauração da monarquia absolutista imperial no Brasil."
        ],
        "A",
        "Lélia Gonzalez desmascarou o mito da democracia racial, mostrando como a mulata e a doméstica expressam a dupla opressão de raça e gênero herdada da escravidão."
    ),
    # q33 - Gab B
    (
        "EM13CHS401",
        "No complexo das caldeiras do engenho de açúcar, as condições extremas de trabalho dos 'caldeireiros' e 'mexedores' caracterizavam-se por:",
        [
            "Salas com ar condicionado artificial mantidas por aparelhos elétricos importados de companhias mecânicas alemãs.",
            "Calor asfixiante próximo ao fogo, inalação constante de fumaça tóxica, risco de queimaduras fatais por garapa fervente e turnos extenuantes de safra.",
            "Jornadas de trabalho de quatro horas diárias com intervalos obrigatórios para descanso em redes montadas à beira dos rios.",
            "Proibição do uso de lenha nativa para preservar a integridade florestal de reservas ambientais protegidas por leis municipais.",
            "Uso de vestimentas de seda e luvas de proteção confeccionadas em couro de animais marinhos importados da Islândia."
        ],
        "B",
        "A casa das caldeiras era um ambiente infernal: cativos sem camisa trabalhavam diante de fornalhas a centenas de graus, com queimaduras frequentes por calda fervente."
    ),
    # q34 - Gab C
    (
        "EM13CHS102",
        "A relação de dependência mútua entre as economias do açúcar no Nordeste e as comarcas pecuaristas do Sertão nordestino no século XVII estruturava-se pelo fato de que:",
        [
            "O sertão produzia açúcar refinado para competir diretamente com as exportações dos engenhos das capitanias do litoral.",
            "Os senhores de engenho transferiam toda a sua mão de obra cativa para cuidar de rebanhos de camelos trazidos do deserto do Saara.",
            "A pecuária sertaneja (com mão de obra vaqueira livre e mestiça) fornecia animais de tração para as moendas, carne-seca e couro indispensáveis ao litoral açucareiro.",
            "As fazendas de gado do interior eram proibidas de vender carnes para as cidades litorâneas por portarias fiscais do conselho ultramarino.",
            "Os tropeiros do interior compravam cana de açúcar para alimentar rebanhos de vacas holandesas em pastos artificiais do semiárido."
        ],
        "C",
        "A pecuária extensiva no sertão (*currais*) complementava a plantation: fornecia bois de tração para a moenda e carne-de-sol para alimentar a senzala."
    ),
    # q35 - Gab D
    (
        "EM13CHS401",
        "O instituto da 'carta de alforria' na sociedade colonial brasileira representava um documento de libertação que, no entanto, frequentemente:",
        [
            "Era distribuído gratuitamente a todos os escravizados recém-chegados nos portos antes do início de qualquer trabalho nas lavouras.",
            "Garantia ao liberto a posse imediata da casa-grande e de todas as joias e carruagens pertencentes à família do antigo senhorio.",
            "Subordinava o antigo escravo à autoridade soberana de conselhos comunitários operados exclusivamente por sacerdotes franciscanos.",
            "Impunha cláusulas condicionais de prestação de serviços continuados ao senhor até a morte deste, podendo ser revogada por 'ingratidão'.",
            "Exigia que o liberto fosse deportado compulsoriamente para nações do hemisfério norte com proibição de residir no Brasil."
        ],
        "D",
        "A alforria não era um direito absoluto: muitas cartas eram pagas a peso de ouro pelo cativo e traziam cláusulas de serviços vitalícios até a morte do dominus."
    ),
    # q36 - Gab E
    (
        "EM13CHS503",
        "A poesia social de Castro Alves insere-se no movimento do Romantismo brasileiro (na sua chamada terceira geração ou condoreira) com a marca singular de:",
        [
            "Celebrar o isolamento melancólico do poeta em quartos fechados sem qualquer contato com os dramas da sociedade de sua época.",
            "Exaltar a autoridade absolutista dos monarcas da dinastia de Bragança e apoiar a ampliação do comércio de escravizados no Atlântico.",
            "Recomendar aos trabalhadores da terra que aceitem a submissão aos nobres como dever sagrado de penitência religiosa espiritual.",
            "Compor versos épicos que descreviam batalhas medievais de cavaleiros templários em cruzadas territoriais no leste europeu.",
            "Usar a retórica grandiloquente e arrebatadora da denúncia cívica para clamar pela abolição da escravidão e pela dignidade dos cativos negros."
        ],
        "E",
        "Castro Alves foi 'o poeta dos escravos': sua oratória lírica colocou a poesia a serviço da indignação cívica e da luta abolicionista intransigente."
    ),
    # q37 - Gab A
    (
        "EM13CHS401",
        "A presença de escravizados africanos no meio urbano colonial (os chamados 'escravos de ganho') adquiriu relevância comercial e cultural ao permitir que:",
        [
            "Trabalhassem como carregadores, barbeiros, sapateiros e vendedeiras de rua, entregando uma cota diária ao senhor e retendo o excedente para comprar a alforria.",
            "Assumissem o comando de navios de guerra de patrulha da costa brasileira com remuneração em títulos de crédito emitidos pelo tesouro da corte.",
            "Fossem dispensados de qualquer vínculo jurídico com seus proprietários, vivendo como cidadãos com plenos direitos de voto nas eleições municipais.",
            "Ocupassem com exclusividade os cargos de tabeliães e escrivães nos cartórios judiciais das capitanias do Rio de Janeiro e de Salvador.",
            "Cobrassem tributos alfandegários sobre o desembarque de mercadorias estrangeiras em benefício de irmandades de ordens religiosas."
        ],
        "A",
        "O escravo de ganho circulava pelas ruas vendendo serviços e quitutes; após pagar o jornal ao senhor, guardava as sobras que permitiram a compra de muitas alforrias."
    ),
    # q38 - Gab B
    (
        "EM13CHS201",
        "O impacto da invasão holandesa no Nordeste brasileiro (1630–1654), sob a administração do conde Maurício de Nassau, sobre o sistema escravista caracterizou-se por:",
        [
            "Decretar a libertação imediata e incondicional de todos os escravizados africanos que trabalhassem em lavouras de Pernambuco e da Paraíba.",
            "Manter e reorganizar a produção açucareira escravista, concedendo créditos a senhores luso-brasileiros e intensificando o tráfico transatlântico de cativos.",
            "Substituir todos os trabalhadores escravos por operários assalariados contratados em comarcas marítimas das Províncias Unidas da Holanda.",
            "Transferir a capital da colônia para as montanhas de Palmares para selar uma aliança armada com os líderes dos grandes mocambos.",
            "Proibir o refino e o consumo de açúcar em todo o território da América do Sul por considerá-lo mercadoria contrária à fé calvinista."
        ],
        "B",
        "Nassau não questionou a escravidão: refinanciou os senhores de engenho pernambucanos e tomou portos em Angola (São Paulo de Luanda) para abastecer a colônia de escravizados."
    ),
    # q39 - Gab C
    (
        "EM13CHS401",
        "A resistência armada camponesa e a organização dos quilombos desafiavam o pacto colonial mercantil porque:",
        [
            "Os quilombolas exigiam o pagamento de tributos aduaneiros em ouro de todos os navios que navegassem no mar Mediterrâneo ocidental.",
            "A liderança dos mocambos apoiava com entusiasmo o monopólio comercial exercido pelas companhias privilegiadas da corte metropolitana.",
            "Demonstravam na prática a viabilidade de uma sociedade autônoma, policultora e livre fora do controle senhorial, ameaçando a segurança da ordem escravista.",
            "Os habitantes de Palmares recusavam qualquer tipo de atividade agrícola para dedicar-se exclusivamente à confecção de tecidos de seda de luxo.",
            "Os mocambos eram financiados diretamente por embaixadas diplomáticas de governos monárquicos da Europa Central."
        ],
        "C",
        "O quilombo era uma afronta viva ao latifúndio: provava que era possível viver em liberdade, com agricultura de subsistência diversificada sem chicote."
    ),
    # q40 - Gab D
    (
        "EM13CHS102",
        "Na análise de Caio Prado Júnior em 'Formação do Brasil Contemporâneo', o sentido da colonização brasileira foi definido como:",
        [
            "A criação de uma sociedade de povoamento voltada a garantir a prosperidade cívica, a igualdade social e o bem-estar da população residente.",
            "A implantação de uma rede de pequenas oficinas industriais para exportar artigos mecânicos e sapatos para mercados do oriente médio.",
            "A fundação de comunas autárquicas florestais dedicadas à preservação das línguas ancestrais indígenas sob a tutela dos bispos católicos.",
            "O fornecimento sistemático de produtos tropicais e minerais de alto valor comercial para o enriquecimento da metrópole e do comércio europeu.",
            "A formação de uma confederação de cidades-Estado autônomas nos moldes da Grécia antiga com assembleias populares abertas a todos os cidadãos."
        ],
        "D",
        "Caio Prado Júnior formulou a célebre tese: o Brasil foi moldado para funcionar como uma empresa mercantil extensiva que fornecia matérias-primas ao capitalismo europeu."
    )
]

# 20 Difíceis (q41-q60) - Resoluções em 3 etapas obrigatórias
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS102",
        "Ao examinar a inserção da escravidão atlântica moderna na gênese do capitalismo global, historiadores contemporâneos apontam um aparente paradoxo em que:",
        [
            "O trabalho compulsório foi abolido na Europa Ocidental para ser reintroduzido exclusivamente em mosteiros e conventos de clausura da Itália.",
            "As companhias de comércio colonial utilizavam unicamente mão de obra operária assalariada livre protegida por convenções coletivas de trabalho.",
            "Os senhores de engenho recusavam o uso de moedas metálicas nas suas transações comerciais com as frotas de navegação da metrópole.",
            "A produção açucareira colonial dependia de empréstimos bancários concedidos por corporações de sapateiros de cidades alemãs do Báltico.",
            "O capitalismo moderno, fundado na retórica liberal da liberdade individual e de mercado, ergueu suas bases materiais sobre a mais violenta forma de trabalho compulsório arcaico."
        ],
        "E",
        "- **Etapa 1:** Compreender a tese historiográfica: a escravidão moderna não foi um resquício medieval isolado, mas engrenagem vital do capitalismo mercantil em expansão.\n- **Etapa 2:** Analisar como os mercados financeiros, seguradoras navais e indústrias manufatureiras de Londres, Amsterdã e Lisboa lucravam diretamente com a mercadoria humana.\n- **Etapa 3:** Concluir que a acumulação primitiva de capital e a modernidade ocidental foram viabilizadas pela violência sistemática da plantation escravista nas Américas."
    ),
    # q42 - Gab A
    (
        "EM13CHS503",
        "Na teorização da 'Necropolítica' formulada por Achille Mbembe, a condição do escravizado na plantation colonial americana é caracterizada como uma 'morte social' porque:",
        [
            "O escravo sofre a perda de sua personalidade jurídica, de seu pertencimento territorial ancestral e da soberania sobre seu próprio corpo, existindo como um 'morto-vivo'.",
            "Os cativos eram sepultados vivos em cerimônias religiosas celebradas por magistrados municipais da comarca colonial no dia de seu desembarque.",
            "O proprietário rural era obrigado por leis da coroa a pagar salários mensais aos herdeiros dos trabalhadores que falecessem nos canaviais.",
            "A Igreja Católica proibia que indivíduos cativos fossem batizados ou sepultados em cemitérios paroquiais sob pena de excomunhão dos bispos.",
            "As famílias escravizadas tinham autorização legal para herdar propriedades imobiliárias urbanas sem pagar tributos de sucessão hereditária."
        ],
        "A",
        "- **Etapa 1:** Analisar o conceito sociológico de 'morte social' formulado por Orlando Patterson e retomado por Achille Mbembe.\n- **Etapa 2:** Observar a tríplice perda sofrida pelo cativo: perda de lar ancestral, perda de status cívico perante a lei e perda do controle sobre o próprio corpo e filhos.\n- **Etapa 3:** Concluir que o escravizado habitava uma fronteira existencial de violência permanente, reduzido a uma ferramenta animada descartável para produção de lucro."
    ),
    # q43 - Gab B
    (
        "EM13CHS201",
        "A tese de Luiz Felipe de Alencastro em 'O Trato dos Viventes' sobre o Atlântico Sul revoluciona a historiografia colonial brasileira ao demonstrar que:",
        [
            "O Brasil foi colonizado primordialmente por camponeses franceses que introduziram técnicas industriais de produção têxtil mecanizada na Amazônia.",
            "A reprodução da força de trabalho no Brasil colonial não dependia da natalidade interna, mas do controle português das rotas marítimas e feitorias em Angola.",
            "As expedições bandeirantes paulistas conseguiram suprir toda a demanda de mão de obra dos engenhos nordestinos sem necessidade de tráfico africano.",
            "A administração colonial portuguesa proibia terminantemente a entrada de navios mercantes nos portos de Luanda e São Tomé a partir de 1600.",
            "A colônia brasileira produzia apenas para o consumo doméstico, recusando-se a vender açúcar e tabaco para mercadores sediados na Europa."
        ],
        "B",
        "- **Etapa 1:** Romper com a visão de que a colônia portuguesa no Brasil era um espaço geográfico autônomo fechado em seu próprio litoral.\n- **Etapa 2:** Analisar a bipolaridade do Atlântico Sul: o polo produtor (Brasil) dependia do polo reprodutor da força de trabalho (Angola e África Centro-Ocidental).\n- **Etapa 3:** Concluir com Alencastro que 'o Brasil colonial nasceu fora de si mesmo', sendo o tráfico transatlântico a verdadeira artéria que estruturava a sociedade colonial."
    ),
    # q44 - Gab C
    (
        "EM13CHS503",
        "Ao formular a categoria da 'Amefricanidade', a teórica Lélia Gonzalez confronta tanto o eurocentrismo quanto os modelos teóricos importados do racismo norte-americano ao destacar que:",
        [
            "A cultura dos povos das Américas foi preservada intacta sem qualquer tipo de assimilação ou resistência por parte das populações indígenas.",
            "O preconceito racial na América Latina foi plenamente superado no período colonial devido à difusão de casamentos inter-raciais na casa-grande.",
            "A Amefricanidade expressa o protagonismo histórico e a matriz civilizatória afro-ameríndia que moldou as linguagens, músicas e resistências de todo o continente.",
            "Os movimentos sociais contemporâneos devem abdicar de suas lutas contra o racismo estrutural para defender as tradições monárquicas ibéricas.",
            "A língua portuguesa falada no Brasil permaneceu idêntica à do século dezesseis sem sofrer qualquer alteração semântica ou rítmica de matriz africana."
        ],
        "C",
        "- **Etapa 1:** Compreender a crítica de Lélia Gonzalez ao colonialismo intelectual: a América Latina foi forjada por mãos negras e indígenas e não apenas europeias.\n- **Etapa 2:** Analisar a criação do 'pretuguês': a marca indelével da presença africana na sintaxe, ritmo e vocabulário do português brasileiro falado.\n- **Etapa 3:** Concluir que a Amefricanidade redefine nossa identidade continental a partir da resistência anticolonial e da afirmação da matriz civilizatória afrodiaspórica."
    ),
    # q45 - Gab D
    (
        "EM13CHS401",
        "A análise da racionalidade contábil dos senhores de engenho no Brasil colonial revela que a opção econômica por não permitir a reprodução biológica da família escrava apoiava-se no:",
        [
            "Receio de que as crianças escravizadas fossem batizadas com nomes inspirados na mitologia grega clássica por sacerdotes diocesanos.",
            "Custo elevado das mensalidades cobradas por escolas e academias de artes plásticas mantidas pela coroa portuguesa em Olinda e Salvador.",
            "Impedimento legal estabelecido pelo Código Civil português que proibia que cativos menores de idade residissem nas fazendas de cana.",
            "Cálculo utilitário de que era financeiramente mais barato comprar homens adultos prontos no tráfico atlântico do que arcar com os custos de gestação e criação até a idade produtiva.",
            "Dever cívico de libertar todas as mulheres escravizadas que dessem à luz nas dependências das enfermarias coloniais da capitania."
        ],
        "D",
        "- **Etapa 1:** Analisar o custo da reprodução familiar no cativeiro: alimentar a mãe gestante, perder jornadas de trabalho e sustentar a criança por 12 a 14 anos improdutivos.\n- **Etapa 2:** Observar a oferta no tráfico atlântico: cativos masculinos jovens chegavam em fluxo contínuo a preços que amortizavam o investimento em poucos anos de safra.\n- **Etapa 3:** Concluir que a fria lógica mercantil capitalista colonial optava pelo desgaste precoce e reposição externa contínua, inviabilizando a estabilidade familiar escrava."
    ),
    # q46 - Gab E
    (
        "EM13CHS503",
        "No poema 'Vozes d'África', Castro Alves expressa a tragédia histórica da diáspora africana através de uma personificação lírica na qual o continente africano interpela a Deus indagando:",
        [
            "Por que os comerciantes europeus utilizavam navios movidos a vapor em vez de caravelas de pano nas rotas do oceano Índico.",
            "Qual o motivo da proibição de exportação de diamantes brutos extraídos das montanhas do Cabo das Tormentas no sul da África.",
            "Por que os generais dos exércitos metrópoles recusavam a celebração de tratados de paz com imperadores da dinastia chinesa Ming.",
            "Se as colheitas de trigo e cevada continuariam a ser destruídas por enxames de gafanhotos nas planícies do norte do Saara.",
            "'Deus! ó Deus! onde estás que não respondes? / Em que mundo, em qu'estrela tu t'escondes / Embuçado nos céus?' diante do suplício infindável de seus filhos escravizados."
        ],
        "E",
        "- **Etapa 1:** Analisar a estrutura dramática do poema: Castro Alves dá voz e consciência trágica ao próprio continente africano desolado pela barbárie do tráfico.\n- **Etapa 2:** Observar a interpelação teológica: o continente pergunta aos céus a razão de séculos de tormento e sangue nos porões e canaviais sem que a justiça divina intervenha.\n- **Etapa 3:** Concluir que o poema desmantela a justificação cristã da escravidão, apresentando o tráfico atlântico como uma monstruosidade moral e civilizatória imperdoável."
    ),
    # q47 - Gab A
    (
        "EM13CHS102",
        "Ao contrastar o sistema de plantation colonial americano com o latifúndio escravista da Roma Antiga, historiadores da economia destacam que a plantation moderna diferenciava-se por:",
        [
            "Estar inserida na divisão internacional do trabalho do capitalismo mercantil nascente, operando como empresa agroindustrial voltada a mercados mundiais globalizados.",
            "Recusar terminantemente o uso de castigos corporais e violência disciplinar para manter a ordem nas tarefas diárias de colheita.",
            "Utilizar apenas trabalhadores assalariados livres contratados por meio de convenções trabalhistas sindicais celebradas perante juizados civis.",
            "Produzir exclusivamente alimentos de subsistência para abastecer pequenas aldeias situadas a poucas léguas da propriedade rural.",
            "Proibir o comércio de seus produtos agrícolas com comerciantes e frotas de navegação que tivessem sede em nações europeias."
        ],
        "A",
        "- **Etapa 1:** Compreender a Roma Antiga: produzia para o mercado imperial mediterrânico interno em uma economia pré-capitalista de integração regional.\n- **Etapa 2:** Analisar a plantation moderna: articulava três continentes (Europa, África e América), com capitais financeiros avançados, seguro marítimo e cotações globais.\n- **Etapa 3:** Identificar que a plantation funcionou como uma fábrica a céu aberto pioneira do capitalismo mundial, combinando produção em massa e trabalho escravo mercantil."
    ),
    # q48 - Gab B
    (
        "EM13CHS601",
        "A expedição de destruição final de Palmares comandada pelo bandeirante paulista Domingos Jorge Velho em 1694 revelou o interesse das elites coloniais em:",
        [
            "Conceder títulos de nobreza patrícia e propriedades urbanas a todos os guerreiros negros que aceitassem prestar serviços de guarda militar.",
            "Eliminar pela força militar uma sociedade livre que ameaçava o suprimento de mão de obra e recuperar terras férteis para a expansão da pecuária senhorial.",
            "Fundar uma universidade pública federal na Serra da Barriga para ensinar técnicas de fundição de armas de ferro aos indígenas da região.",
            "Proibir terminantemente que qualquer soldado das tropas paulistas utilizasse armas de fogo ou cães de caça durante incursões no sertão.",
            "Subordinar a governança de Olinda e Recife a generais mercenários contratados no território das províncias unidas da Holanda."
        ],
        "B",
        "- **Etapa 1:** Compreender a contratação do bandeirante paulista: as milícias locais e as tropas regulares haviam fracassado repetidamente contra Palmares.\n- **Etapa 2:** Analisar os interesses em jogo: Domingos Jorge Velho exigiu terras e prisioneiros para escravizar; os governadores exigiam a destruição do mau exemplo libertário.\n- **Etapa 3:** Concluir que o massacre da Cerca Real dos Macacos (1694) visava restabelecer o terror senhorial e abrir as serras férteis à expansão dos currais de gado."
    ),
    # q49 - Gab C
    (
        "EM13CHS401",
        "A instituição da 'manumissão onerosa' (compra da alforria pelo próprio escravizado com o acúmulo de pecúlio) cumpria uma função de controle social para a ordem escravista ao:",
        [
            "Permitir que os cativos tomassem de assalto os palácios de governadores provinciais e confiscassem as armas de fogo das guarnições da barra.",
            "Obrigar todos os senhores de engenho a fecharem suas propriedades e transferirem seus bens patrimoniais para mosteiros beneditinos da capital.",
            "Canalizar a resistência individual para o trabalho disciplinado e a poupança pacífica dentro da ordem legal, desestimulando revoltas violentas e fugas coletivas.",
            "Garantir a aposentadoria compulsória de todos os trabalhadores rurais com mais de trinta anos de idade com vencimentos pagos pela coroa.",
            "Proibir que os filhos de mães escravizadas continuassem trabalhando nas dependências da casa de purgar e nos canaviais do engenho."
        ],
        "C",
        "- **Etapa 1:** Analisar o pecúlio e a alforria comprada: o cativo trabalhava incansavelmente nos raros momentos livres para juntar moedas de prata e ouro.\n- **Etapa 2:** Observar a eficácia da ferramenta: ao oferecer a miragem da libertação individual negociada, o sistema cooptava os cativos mais produtivos e disciplinados.\n- **Etapa 3:** Concluir que a alforria onerosa não enfraquecia o escravismo; ao contrário, reforçava a disciplina, injetava dinheiro no bolso do senhor e desmobilizava insurreições coletivas."
    ),
    # q50 - Gab D
    (
        "EM13CHS201",
        "No plano do direito canônico e da teologia dos jesuítas na América portuguesa (como nos sermões do Padre Antônio Vieira), a justificação da escravidão africana fundamentava-se na ideia de que:",
        [
            "O trabalho forçado nos engenhos constituía um crime nefando contra a humanidade que acarretava a condenação eterna de qualquer senhor de escravos.",
            "Os africanos escravizados eram seres desprovidos de alma imortal e, portanto, equiparados a animais irracionais de carga e tração de carretas.",
            "Os monarcas da dinastia de Bragança deveriam ser depostos por tropas papais caso não assinassem a abolição imediata do comércio marítimo negreiro.",
            "O cativeiro temporal do corpo no engenho era o preço penoso, porém indispensável, para livrar a alma pagã do inferno e conceder-lhe a salvação eterna cristã.",
            "Os cativos tinham a missão divina de fundar monarquias absolutistas sagradas nas comarcas do interior das capitanias do Sul do Brasil."
        ],
        "D",
        "- **Etapa 1:** Estudar os sermões do Padre Vieira (em especial o Sermão XIV da Primeira Parte de Maria Rosa Mystica, pregado aos escravos de um engenho).\n- **Etapa 2:** Analisar a analogia teológica de Vieira: ele compara o sofrimento do cativo no engenho à Paixão de Cristo ('imitação de Cristo na cruz').\n- **Etapa 3:** Identificar a sofisticada ideologia clerical: pregava a resignação e a obediência aos escravos e a moderação aos senhores, legitimando a escravidão com a promessa do paraíso."
    ),
    # q51 - Gab E
    (
        "EM13CHS102",
        "No debate historiográfico sobre as origens da Revolução Industrial, a contribuição das rotas negreiras para o desenvolvimento da economia britânica manifestou-se na medida em que:",
        [
            "Determinou o encerramento do comércio de manufacturas têxteis e a desativação de teares hidráulicos nas cidades portuárias de Flandres.",
            "Eliminou completamente o uso de moedas correntes metálicas de prata e ouro em todas as praças de compensação financeira de Amsterdã.",
            "Obrigou os monarcas da França e da Espanha a declararem a moratória de todas as suas dívidas públicas perante o Banco Central de Londres.",
            "Impediu que os bancos privados da Inglaterra realizassem operações de seguro marítimo de cargas comerciais em alto-mar.",
            "Gerou lucros extraordinários com a venda de mercadorias humanas, estimulou a indústria naval e forneceu commodities baratas que alavancaram o capitalismo industrial."
        ],
        "E",
        "- **Etapa 1:** Analisar o papel do tráfico atlântico na economia mercantil: demandava manufaturas europeias (armas, pólvora, tecidos, ferro) para serem trocadas por cativos na África.\n- **Etapa 2:** Observar a geração de excedente: o açúcar, fumo, algodão e café produzidos pelos escravizados barateavam a reprodução da força de trabalho nas cidades europeias.\n- **Etapa 3:** Concluir que a 'acumulação primitiva' decorrente do sistema atlântico irrigou o sistema financeiro e industrial inglês, propiciando o advento da fábrica moderna."
    ),
    # q52 - Gab A
    (
        "EM13CHS503",
        "Ao investigar as estratégias de sobrevivência cultural dos povos africanos escravizados no Brasil, sociólogos e antropólogos destacam o fenômeno do 'sincretismo religioso' como:",
        [
            "Uma tática consciente de camuflagem na qual divindades ancestrais africanas (orixás, inquices e voduns) foram associadas a santos católicos para contornar a repressão e manter a fé viva.",
            "A conversão voluntária e imediata de todos os líderes de mocambos às doutrinas teológicas formuladas por concílios luteranos na Alemanha.",
            "A renúncia absoluta de qualquer rito, dança, cântico ou toque de atabaque em benefício exclusivo de composições de música barroca sacra portuguesa.",
            "A exigência de que todos os sacerdotes de cultos de matriz africana realizassem exames de latim clássico em academias eclesiásticas de Salvador.",
            "A proibição de cultos domésticos nos terreiros e o confinamento de toda a espiritualidade dos libertos em capelas privadas da casa-grande senhorial."
        ],
        "A",
        "- **Etapa 1:** Compreender a violência da repressão colonial: o Estado e a Igreja criminalizavam os rituais africanos sob o rótulo de feitiçaria diabólica.\n- **Etapa 2:** Analisar a resposta de camuflagem cultural: associar Ogum a São Jorge, Iansã a Santa Bárbara, Oxum a Nossa Senhora da Conceição, permitindo rezar ao orixá diante do altar católico.\n- **Etapa 3:** Concluir que o sincretismo não foi submissão passiva, mas uma engenhosa trincheira de resistência que garantiu a continuidade das cosmovisões africanas nas Américas."
    ),
    # q53 - Gab B
    (
        "EM13CHS401",
        "A extrema letalidade fabril do engenho de açúcar colonial brasileiro, demonstrada pela alta taxa de acidentes graves na moenda e nas caldeiras, explica-se por:",
        [
            "Obrigatoriedade de que todos os maquinários fossem operados exclusivamente durante tempestades elétricas tropicais nas praias litorâneas.",
            "Jornadas noturnas ininterruptas na época da safra (*safra de 18 horas*), sono dos trabalhadores exaustos, iluminação precária com tochas e ausência de dispositivos de segurança mecânica.",
            "Uso exclusivo de ferramentas cortantes fabricadas em vidro transparente importado de manufaturas venezianas da ilha de Murano.",
            "Presença constante de animais selvagens carnívoros no interior das dependências da casa de purgar durante os períodos de moagem da cana.",
            "Determinação senhorial de que apenas crianças com menos de sete anos de idade pudessem alimentar os cilindros mecânicos da moenda de madeira."
        ],
        "B",
        "- **Etapa 1:** Observar o ritmo contínuo do engenho durante a safra: a colheita e a moagem não podiam parar, sob risco de a cana azedar no pátio.\n- **Etapa 2:** Analisar a rotina dos cativos da moenda: operando à luz de velas e tochas, com sono acumulado e exaustão física, um segundo de distração prendia a mão nos cilindros.\n- **Etapa 3:** Identificar que a tecnologia rudimentar associada à pressão desumana por velocidade e produtividade transformava o engenho em uma máquina mortífera de corpos negros."
    ),
    # q54 - Gab C
    (
        "EM13CHS601",
        "A análise da diversidade étnica dos africanos escravizados desembarcados no Brasil colonial revela que os colonizadores utilizavam intencionalmente a heterogeneidade cultural para:",
        [
            "Incentivar o diálogo multilíngue pacífico e a criação de academias literárias comunitárias nas senzalas dos engenhos açucareiros.",
            "Promover casamentos formais entre prisioneiros de reinos rivais para selar alianças diplomáticas internacionais reconhecidas por cortes europeias.",
            "Misturar indivíduos de etnias, línguas e tradições distintas (bantos, iorubás, fons) em uma mesma propriedade para dificultar a comunicação e prevenir revoltas conjuntas.",
            "Proibir o embarque de africanos que falassem idiomas originários da bacia do rio Congo nos portos comerciais do litoral da metrópole.",
            "Exigir que todos os cativos adotassem o francês como idioma padrão de trabalho nas lavouras e nas oficinas mecânicas do litoral."
        ],
        "C",
        "- **Etapa 1:** Compreender a vasta diversidade africana: centenas de nações, línguas e religiões distintas no continente (povos bantos da África Central e povos sudaneses da África Ocidental).\n- **Etapa 2:** Analisar a tática senhorial do 'dividir para governar': os proprietários compravam escravizados de 'nações' diferentes para que não se entendessem linguisticamente.\n- **Etapa 3:** Concluir que essa dispersão programada buscava impedir a solidariedade de classe e a conspiração armada, embora a opressão comum gerasse novas alianças de resistência."
    ),
    # q55 - Gab D
    (
        "EM13CHS401",
        "A transição do modelo do engenho de açúcar tradicional para as grandes 'usinas' a vapor no século XIX manteve traços estruturais da ordem colonial ao:",
        [
            "Subordinar a gestão das indústrias agroquímicas à fiscalização direta de comitês autônomos de operários têxteis da capital.",
            "Abolir a grande propriedade fundiária e partilhar todos os canaviais em pequenos lotes familiares entregues a camponeses livres pobres.",
            "Transferir a propriedade das fábricas açucareiras para cooperativas camponesas formadas exclusivamente por indígenas de etnias locais.",
            "Preservar a extrema concentração fundiária do latifúndio e a exploração violenta da mão de obra despossuída, agora submetida ao assalariamento precário sem terra.",
            "Eliminar completamente o consumo doméstico de açúcar para transformar todo o canavial em parques florestais de conservação ambiental permanente."
        ],
        "D",
        "- **Etapa 1:** Observar a modernização tecnológica do século XIX: a introdução da máquina a vapor, centrífugas e ferrovias nos canaviais substituiu o velho engenho banguê pela usina.\n- **Etapa 2:** Analisar a continuidade das relações sociais: a terra permaneceu monopólio da mesma oligarquia rural (*barões do açúcar*).\n- **Etapa 3:** Concluir que a abolição da escravidão não alterou a estrutura da plantation: o ex-escravizado foi transformado em trabalhador rural despossuído (*bóia-fria* ou morador de condição)."
    ),
    # q56 - Gab E
    (
        "EM13CHS102",
        "Ao examinar a obra clássica de Caio Prado Júnior sobre a 'empresa colonial', conclui-se que o caráter subordinado da economia brasileira à divisão internacional do trabalho expressou-se na:",
        [
            "Capacidade soberana de a colônia ditar os preços mundiais do açúcar refinado e dos metais preciosos em bolsas internacionais de mercadorias.",
            "Autonomia tecnológica das fundições e forjas locais que supriam cem por cento da demanda colonial por maquinários pesados de navegação.",
            "Criação de um mercado consumidor doméstico vigoroso e bem remunerado assentado na partilha equitativa de rendas entre os produtores agrícolas.",
            "Proibição do transporte de artigos manufaturados em embarcações mercantes que tivessem sido construídas em estaleiros do reino português.",
            "Vulnerabilidade crônica às flutuações e crises dos preços internacionais e na drenagem contínua do excedente econômico para os centros metropolitanos do comércio mundial."
        ],
        "E",
        "- **Etapa 1:** Analisar o conceito pradiano de 'sentido da colonização': a colônia como feitoria agroexportadora que existe em função das necessidades de acumulação da metrópole.\n- **Etapa 2:** Observar a debilidade interna: sem mercado interno, sem indústria de base e assentada no trabalho escravo desprovido de renda, a economia ficava à mercê das cotações externas.\n- **Etapa 3:** Concluir que essa dependência originária amarrou a história do Brasil a ciclos predatórios de commodities, gerando subdesenvolvimento crônico e desigualdade abissal."
    ),
    # q57 - Gab A
    (
        "EM13CHS503",
        "A atuação corajosa de intelectuais abolicionistas negros no final do século XIX no Brasil (como Luiz Gama, José do Patrocínio e André Rebouças) caracterizou-se por:",
        [
            "Articular a luta jurídica e a oratória parlamentar com a mobilização de massas nas ruas, desconstruindo a legitimidade do cativeiro e exigindo liberdade imediata sem indenização aos senhores.",
            "Defender o adiamento indefinido da libertação dos escravizados para garantir o pagamento de indenizações financeiras nominais aos grandes fazendeiros de café.",
            "Exigir que todos os libertos fossem deportados compulsoriamente para territórios coloniais controlados pela coroa imperial britânica na Ásia.",
            "Apoiar o fechamento dos jornais diários abolicionistas e a prisão dos advogados que impetrassem habeas corpus em favor de cativos em fuga.",
            "Propor a restauração de tratados absolutistas que permitissem aos proprietários rurais aplicarem a pena de crucificação pública nas praças das vilas."
        ],
        "A",
        "- **Etapa 1:** Reconhecer o protagonismo negro no abolicionismo brasileiro: longe de ser uma concessão paternal da Princesa Isabel, a liberdade foi arrancada por luta política.\n- **Etapa 2:** Analisar as estratégias: Luiz Gama libertou mais de 500 escravos nos tribunais provando a ilegalidade de suas chegadas pós-1831; Patrocínio incendiou a imprensa e a praça.\n- **Etapa 3:** Concluir que esses intelectuais desmascararam a imoralidade do cativeiro e articularam a abolição com projetos pioneiros de reforma agrária e cidadania popular (Rebouças)."
    ),
    # q58 - Gab B
    (
        "EM13CHS401",
        "O impacto da Lei Eusébio de Queirós (1850), que proibiu definitivamente o tráfico transatlântico de escravizados para o Brasil, sobre a dinâmica econômica do país manifestou-se na:",
        [
            "Imediata erradicação da escravidão em todas as províncias brasileiras e a concessão de títulos de propriedade de terras aos libertos pelo imperador Pedro II.",
            "Intensificação do tráfico interprovincial de cativos (do decadente Nordeste açucareiro para o próspero Oeste paulista cafeeiro) e liberação de capitais para infraestrutura urbana.",
            "Falência generalizada de todas as casas bancárias e estaleiros de navegação da praça financeira da cidade do Rio de Janeiro.",
            "Obrigatoriedade de que todos os proprietários de escravos libertassem anualmente vinte por cento de seus trabalhadores sob pena de prisão civil.",
            "Criação de companhias de caravelas estatais para importar milhões de camponeses assalariados da costa ocidental dos Estados Unidos."
        ],
        "B",
        "- **Etapa 1:** Analisar a eficácia da Lei de 1850: sob pressão naval britânica (Bill Aberdeen), o tráfico transatlântico foi finalmente estancado.\n- **Etapa 2:** Observar a reação dos cafeicultores: sem novos africanos desembarcando, compraram escravizados dos engenhos decadentes do Nordeste (*tráfico interno/interprovincial*).\n- **Etapa 3:** Identificar a liberação financeira: os milhões de libras antes enterrados na compra de cativos migraram para ferrovias, portos, bancos e telégrafos (era Mauá)."
    ),
    # q59 - Gab C
    (
        "EM13CHS503",
        "Ao investigar a relação entre a abolição da escravidão em 1888 e a Lei de Terras de 1850 no Brasil, historiadores e sociólogos concluem que houve uma manobra das elites para:",
        [
            "Garantir a entrega de lotes de terras agrícolas férteis a todos os escravizados alforriados como compensação histórica por séculos de cativeiro.",
            "Proibir o comércio de café e cana de açúcar nos mercados mundiais em cumprimento a tratados bilaterais firmados com a coroa britânica.",
            "Impedir o acesso dos libertos e camponeses pobres à propriedade da terra através da exigência de compra em dinheiro vivo, forçando-os a permanecerem como mão de obra assalariada dependente.",
            "Determinar que todas as terras devolutas da nação fossem transformadas em reservas indígenas protegidas por conselhos tribais comunitários.",
            "Exigir que todos os grandes fazendeiros subdividissem suas propriedades rurais em pequenas chácaras comunitárias de policultura orgânica."
        ],
        "C",
        "- **Etapa 1:** Estudar a Lei de Terras (Lei nº 601/1850): aprovada duas semanas após a proibição do tráfico, pôs fim à aquisição de terras por posse ou sesmaria.\n- **Etapa 2:** Analisar a armadilha jurídica: a partir de 1850, terras públicas só podiam ser adquiridas mediante compra em dinheiro vivo ao Estado.\n- **Etapa 3:** Concluir que essa blindagem fundiária garantiu que o trabalhador negro liberto em 1888, sem recursos para comprar terra, ficasse condenado a trabalhar por salários de miséria no latifúndio."
    ),
    # q60 - Gab D
    (
        "EM13CHS102",
        "Em síntese histórica de longa duração, as marcas estruturais deixadas pelo sistema de plantation escravista na formação social brasileira contemporânea expressam-se em:",
        [
            "Um modelo distributivo pioneiro caracterizado pela perfeita igualdade de renda e pela ausência de qualquer forma de violência policial nas cidades.",
            "Uma sociedade totalmente industrializada e urbana desprovida de qualquer influência do latifúndio exportador de commodities minerais e agrícolas.",
            "Um sistema político no qual o poder executivo é governado exclusivamente por conselhos de líderes quilombolas de comarcas sertanejas.",
            "Profundas disparidades socioeconômicas, concentração de terras secular, persistência do racismo estrutural e precarização do trabalho que atingem predominantemente a população negra.",
            "A erradicação definitiva da miséria material e a elevação de todos os descendentes de escravizados aos mais altos postos das carreiras diplomáticas da federação."
        ],
        "D",
        "- **Etapa 1:** Compreender que 350 anos de escravismo e apenas um século de liberdade formal moldaram as bases da sociedade brasileira contemporânea.\n- **Etapa 2:** Observar os reflexos materiais: a abolição em 1888 ocorreu sem reforma agrária, sem indenização e sem escolas públicas, abandonando a população negra à própria sorte nas periferias e favelas.\n- **Etapa 3:** Concluir que a herança da plantation permanece viva nas pirâmides de renda, na violência estatal seletiva, na concentração fundiária e nas lutas diárias pela igualdade substantiva de direitos."
    )
]

def validar_e_gerar():
    todas_questoes = basicas + intermediarias + dificeis
    assert len(todas_questoes) == 60, f"Total incorreto: {len(todas_questoes)}"
    print(f"Total de questões: {len(todas_questoes)}")

    # Conferir contagem de gabaritos
    gabs = [q[3] for q in todas_questoes]
    contagem = Counter(gabs)
    print("Contagem de gabaritos:", contagem)
    for letra in ["A", "B", "C", "D", "E"]:
        assert contagem[letra] == 12, f"Gabarito {letra} possui {contagem[letra]} ocorrências (deve ter exatamente 12)!"

    # Conferir repetições consecutivas
    max_rep = 1
    rep_atual = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            rep_atual += 1
            if rep_atual > max_rep:
                max_rep = rep_atual
        else:
            rep_atual = 1
    print(f"Maior repetição consecutiva: {max_rep}")
    assert max_rep <= 3, f"Repetição consecutiva excessiva: {max_rep}"

    # Validação prévia de palavras pedantes universais
    import re
    padroes_pedantes_universais = [
        r'\bsupracitad[oa]s?\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprecípu[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se\s+que\s+a\s+assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno\s+tocante\s+a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor\w*\b', r'\bidiossincra\w*\b',
        r'\banátema\b', r'\bprerrogativa\w*\b', r'\bcorrobor\w*\b', r'\bintrínsec[oa]s?\b',
        r'\bextrínsec[oa]s?\b', r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\befêmer[oa]s?\b',
        r'\bmitigar\b', r'\bfomentar\b', r'\bhegemônic\w*\b', r'\bepistemológic\w*\b',
        r'\bontológic\w*\b', r'\baxiológic\w*\b', r'\bteleológic\w*\b', r'\bhermenêutic\w*\b',
        r'\bpropedêutic\w*\b', r'\bvernáculo\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b',
        r'\baqueloutro\w*\b'
    ]
    for idx, q in enumerate(todas_questoes, 1):
        texto_q = q[1] + " " + " ".join(q[2]) + " " + q[4]
        for pat in padroes_pedantes_universais:
            m = re.search(pat, texto_q.lower())
            if m:
                print(f"ERRO: Palavra pedante detectada na Questão {idx}: '{m.group(0)}'")
                sys.exit(1)

    # Montar o arquivo Markdown
    linhas = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "A Gênese do Capitalismo Mercantil e a Reintrodução da Escravidão em Escala Global: A Racionalidade Econômica da Plantation (Latifúndio, Monocultura Exportadora e Mão de Obra Escravizada); O Tráfico Transatlântico como Grande Negócio Mercantil: As Rotas do Atlântico Sul, Os Navios Negreiros (Tumbeiros), As Feitorias na Costa Africana e a Transformação dos Africanos em Mercadoria (Peças da Índia); O Impacto Demográfico e Social na África; A Rotina de Trabalho no Engenho de Açúcar, Castigos Físicos e Expectativa de Vida Reduzida."',
        'ebook_fonte: "em-his-c15-plantation-trafico-transatlantico-escravidao-africana.md"',
        'habilidades: "EM13CHS102, EM13CHS201, EM13CHS401, EM13CHS503, EM13CHS601"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — O Sistema de Plantation e o Tráfico Transatlântico: A Escravidão Negra Moderna",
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
    linhas.append("- ALENCASTRO, Luiz Felipe de. **O Trato dos Viventes: formação do Brasil no Atlântico Sul (séculos XVI e XVII)**. São Paulo: Companhia das Letras, 2000.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CASTRO ALVES, Antônio de. **Os Escravos**. Edição crítica. São Paulo: Martins Fontes, 2002.")
    linhas.append("- GONZALEZ, Lélia. **Por um Feminismo Afro-Latino-Americano: ensaios, intervenções e diálogos**. Rio de Janeiro: Zahar, 2020.")
    linhas.append("- MARX, Karl. **O Capital: crítica da economia política (Livro I: O processo de produção do capital)**. São Paulo: Boitempo, 2013.")
    linhas.append("- MBEMBE, Achille. **Crítica da Razão Negra**. Tradução de Marta Lança. Lisboa: Antígona, 2014.")
    linhas.append("- MBEMBE, Achille. **Necropolítica**. Tradução de Renata Santini. 3. ed. São Paulo: N-1 Edições, 2018.")
    linhas.append("- PRADO JÚNIOR, Caio. **Formação do Brasil Contemporâneo: colônia**. São Paulo: Companhia das Letras, 2011.")
    linhas.append("- SCHWARTZ, Stuart B. **Segredos Internos: engenhos e escravos na sociedade colonial (1550–1835)**. São Paulo: Companhia das Letras, 1988.")
    linhas.append("- WILLIAMS, Eric. **Capitalismo e Escravidão**. Tradução de Denise Bottmann. São Paulo: Companhia das Letras, 2012.")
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
        print("Sucesso absoluto! Capítulo 15 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

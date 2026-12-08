# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 7º Ano - Capítulo 09
Habilidade: EF07CI10
Objeto: Sistema imunitário, mecanismo de ação das vacinas e saúde pública
Destino: content/fundamental-2/7-ano/ciencias/cap-09-sistema-imune-vacinacao/ebooks/ef07ci10-exercicios.md
"""

import os
import subprocess
import re

questoes_basicas = [
    (
        "Como a imunidade inata (inespecífica) do corpo humano se caracteriza fundamentalmente perante infecções biológicas?",
        [
            "Constitui a primeira linha natural de defesa com a qual o organismo já nasce, reagindo rapidamente contra invasores sem gerar memória biológica duradoura.",
            "Produz anticorpos de alta afinidade exclusivamente após duas semanas de contato com o antígeno viral.",
            "Depende exclusivamente do aprendizado adquirido após a administração de antibióticos de amplo espectro.",
            "Manifesta-se apenas na vida adulta após a regressão completa do timo e da medula óssea vermelha.",
            "Destrói unicamente vírus com genoma de RNA mensageiro sem interagir com bactérias ou fungos."
        ],
        "A",
        "A imunidade inata opera de forma imediata e generalista por meio de barreiras físicas (pele/mucosas), secreções químicas ácidas/enzimáticas e células fagocitárias, desprovida de memória imunológica específica."
    ),
    (
        "Qual barreira física e química da imunidade inata impede mecanicamente a penetração da grande maioria dos microrganismos na corrente sanguínea?",
        [
            "A pele íntegra recoberta por camadas córneas queratinizadas e manto hidrolipídico ácido.",
            "A cartilagem hialina articular presente no interior de cápsulas sinoviais de grandes articulações.",
            "O tecido ósseo esponjoso repleto de trabéculas minerais de hidroxiapatita de cálcio.",
            "A mielina fosfolipídica que envolve os axônios no sistema nervoso periférico.",
            "O esmalte dentário enriquecido com sais minerais de fluoreto de cálcio."
        ],
        "A",
        "A epiderme queratinizada forma uma barreira física contínua e seca, reforçada por ácidos graxos bactericidas do sebo e suor, impedindo a passagem de patógenos para tecidos estéreis."
    ),
    (
        "Durante o processo de fagocitose realizado por macrófagos e neutrófilos, qual estrutura celular digere ativamente as bactérias englobadas?",
        [
            "Os lisossomos repletos de enzimas hidrolíticas digestivas e intermediários reativos de oxigênio.",
            "Os complexos de Golgi que cristalizam o DNA bacteriano em grãos de amido.",
            "As mitocôndrias que utilizam o oxigênio celular para desidratar a parede microbiana.",
            "Os centríolos que atraem o invasor para fora da célula por forças magnéticas.",
            "Os ribossomos livres que sintetizam celulose sobre a membrana plasmática bacteriana."
        ],
        "A",
        "Após o englobamento por pseudópodes, o fagossomo funde-se aos lisossomos primários, cujas enzimas digestivas ácidas destroem e degradam os componentes do microrganismo."
    ),
    (
        "Quais são os sinais clínicos clássicos observados localmente durante o desenvolvimento de uma reação inflamatória aguda?",
        [
            "Calor, rubor (vermelhidão), edema (inchaço) e dor decorrentes de alterações vasculares e liberação de mediadores químicos.",
            "Palidez extrema, resfriamento localizado da pele, insensibilidade tátil e atrofia muscular imediata.",
            "Descamação óssea, paralisia de nervos motores espinhais e hemorragia retiniana bilateral.",
            "Formação de cristais de ácido úrico nas cartilagens articulares sem dilatação dos vasos.",
            "Queda repentina da frequência cardíaca basal associada a broncodilatação assintomática."
        ],
        "A",
        "A histamina e outras citocinas provocam vasodilatação (calor e rubor) e extravasamento de plasma com diapedese de neutrófilos (edema e compressão de terminações nervosas gerando dor)."
    ),
    (
        "Em imunologia médica, qual é o conceito rigoroso atribuído ao termo antígeno?",
        [
            "Qualquer substância estranha capaz de ser reconhecida especificamente pelos receptores do sistema imune e deflagrar resposta adaptativa.",
            "Uma proteína em forma de Y sintetizada por plasmócitos para neutralizar toxinas bacterianas circulantes.",
            "Uma vitamina lipossolúvel essencial absorvida exclusivamente pelas vilosidades do intestino delgado.",
            "Um medicamento sintético industrializado que substitui a ação fagocitária dos leucócitos no sangue.",
            "Um hormônio esteroide produzido pelas glândulas suprarrenais durante episódios de choque anafilático."
        ],
        "A",
        "Antígeno é qualquer molécula ou fragmento molecular estranho ao hospedeiro (como proteínas de capsídeos virais ou polissacarídeos bacterianos) que induz a produção de anticorpos ou a ativação de linfócitos T."
    ),
    (
        "Como os anticorpos (imunoglobulinas) atuam especificamente na neutralização de patógenos e suas toxinas?",
        [
            "Ligam-se aos epítopos dos antígenos pelo princípio de complementaridade molecular chave-fechadura, bloqueando sua ação infecciosa.",
            "Englobam os microrganismos através da projeção de pseudópodes e digestão lisossômica intracelular.",
            "Atravessam as paredes celulares para transcrever fitas de RNA mensageiro mutagênico nos ribossomos dos vírus.",
            "Aquecem o plasma sanguíneo a mais de sessenta graus Celsius provocando a coagulação das proteínas bacterianas.",
            "Substituem os glóbulos vermelhos no transporte respiratório de gases entre os alvéolos e os tecidos periféricos."
        ],
        "A",
        "Os anticorpos possuem sítios hipervariáveis que se acoplam com extrema precisão aos antígenos, impedindo a invasão celular e facilitando a fagocitose por opsonização ou aglutinação."
    ),
    (
        "Qual linhagem celular é encarregada da síntese e secreção maciça de anticorpos circulantes no sangue e na linfa?",
        [
            "Os plasmócitos, resultantes da proliferação e diferenciação clonal de linfócitos B ativados.",
            "Os eritrócitos maduros anucleados presentes em suspensão nos capilares periféricos.",
            "As plaquetas sanguíneas envolvidas na cascata de hemostasia secundária e coagulação.",
            "Os osteoclastos responsáveis pela reabsorção contínua da matriz óssea mineralizada.",
            "Os neurônios sensitivos motores do córtex cerebral que conduzem impulsos eferentes."
        ],
        "A",
        "Quando os linfócitos B reconhecem antígenos específicos, diferenciam-se em plasmócitos dotados de retículo endoplasmático rugoso hipertrofiado, que secretam milhares de anticorpos por segundo."
    ),
    (
        "Onde os linfócitos T se desenvolvem e sofrem o rigoroso processo biológico de maturação e seleção tímica?",
        [
            "Originam-se na medula óssea vermelha e migram para o timo, onde completam sua diferenciação e seleção funcional.",
            "Formam-se diretamente na luz da vesícula biliar sob estímulo de sais biliares conjugados.",
            "Desenvolvem-se no interior do tecido muscular cardíaco ao longo dos ciclos de sístole atrial.",
            "Surgem a partir da descamação contínua de células mortas do estrato córneo da pele dos braços.",
            "Maturam-se exclusivamente no interior das glândulas salivares parótidas estimulados pela amilase."
        ],
        "A",
        "Os precursores linfoides T saem da medula óssea e colonizam o timo (órgão linfoide primário), onde aprendem a reconhecer antígenos sem atacar as proteínas do próprio corpo (autotolerância)."
    ),
    (
        "Qual é a função desempenhada pelos linfócitos T citotóxicos (CD8+) na contenção de infecções intracelulares?",
        [
            "Identificar e destruir células do próprio hospedeiro que foram invadidas por vírus ou que sofreram transformação tumoral maligna.",
            "Secretar anticorpos da classe IgA na superfície externa de mucosas urogenitais e salivares.",
            "Transportar moléculas de colesterol de baixa densidade para o interior das células hepáticas.",
            "Produzir insulina e glucagon nas ilhotas pancreáticas para regulação da glicemia pós-prandial.",
            "Engolir grãos de areia inalados pelas vias aéreas superiores expelindo-os na tosse produtiva."
        ],
        "A",
        "Linfócitos CD8+ reconhecem peptídeos estranhos apresentados na membrana de células doentes e liberam perfurinas e granzimas que induzem a morte programada (apoptose) da célula infectada."
    ),
    (
        "No que consiste a chamada resposta imunológica secundária após um segundo contato com o mesmo agente infeccioso?",
        [
            "Uma resposta muito mais rápida, potente e duradoura orquestrada por células de memória imunológica preexistentes.",
            "Um processo alérgico generalizado que paralisa totalmente a produção de qualquer glóbulo branco no sangue.",
            "A destruição definitiva de todos os linfócitos B circulantes provocando imunodeficiência severa.",
            "Uma reação inflamatória exclusivamente cutânea desprovida de elevação de títulos de anticorpos plasmáticos.",
            "Um período de latência de dois meses em que o indivíduo permanece sem defesas imunológicas adaptativas."
        ],
        "A",
        "Graças aos linfócitos B e T de memória formados no contato inicial (ou vacina), a reexposição desencadeia proliferação instantânea com altos títulos de IgG, impedindo a instalação de sintomas."
    ),
    (
        "Como atuam as vacinas formuladas a partir de microrganismos vivos atenuados?",
        [
            "Utilizam patógenos enfraquecidos em laboratório que mantêm a capacidade de estimular o sistema imune sem causar a doença em indivíduos sadios.",
            "Injetam venenos letais purificados de serpentes para forçar o organismo a congelar as sinapses nervosas.",
            "Empregam bactérias mortas por congelamento criogênico que não apresentam nenhum antígeno reconhecível na membrana.",
            "Transferem anticorpos prontos colhidos do soro de cavalos para fornecer proteção imediata de poucas horas.",
            "Destroem quimicamente a medula óssea forçando o fígado a produzir novas linhagens de plaquetas antivirais."
        ],
        "A",
        "A atenuação reduz a virulência do patógeno por passagens em culturas, permitindo replicação limitada e estímulo antigênico amplo e duradouro similar ao de uma infecção natural branda."
    ),
    (
        "Qual é a característica essencial das vacinas inativadas formuladas pela indústria biotecnológica?",
        [
            "Contêm agentes infecciosos mortos por agentes químicos ou físicos que preservam sua integridade antigênica mas não podem se multiplicar.",
            "Possuem parasitas multicelulares vivos inteiros capazes de colonizar o lúmen intestinal de forma permanente.",
            "São administradas exclusivamente por via inalatória na forma de fumaça aromática de plantas medicinais.",
            "Exigem a inoculação concomitante de venenos de escorpião para ativar o timo de pessoas idosas.",
            "Modificam o código genético nuclear das células musculares humanas integrando DNA bacteriano ao genoma."
        ],
        "A",
        "As vacinas inativadas utilizam vírus ou bactérias inativados (por calor ou formaldeído); como não se replicam, são extremamente seguras, exigindo frequentemente doses de reforço para manter a imunidade."
    ),
    (
        "O que são os toxoides utilizados em vacinas como a antitetânica e a antidiftérica?",
        [
            "Toxinas bacterianas modificadas quimicamente que perdem seu poder tóxico mas mantêm a capacidade imunogênica protetora.",
            "Fragmentos de ossos de cavalos triturados e esterilizados para fortalecimento da cartilagem articular.",
            "Vírus inteiros altamente virulentos colhidos diretamente de lesões ativas de pacientes terminais.",
            "Soluções puras de ácido clorídrico concentrado diluídas em soro fisiológico a noventa por cento.",
            "Anticorpos artificiais fabricados em impressoras tridimensionais a partir de polímeros plásticos solúveis."
        ],
        "A",
        "O toxoide tetânico e o diftérico são exotoxinas tratadas com formaldeído que perdem a toxicidade clínica, mas mantêm a conformação espacial que estimula a produção de anticorpos antitoxina protetores."
    ),
    (
        "Qual é a principal distinção biológica entre a imunização ativa proporcionada por uma vacina e a imunização passiva conferida por um soro terapêutico?",
        [
            "A vacina inocula antígenos induzindo o organismo a produzir seus próprios anticorpos e memória; o soro introduz anticorpos prontos para ação curativa imediata sem gerar memória.",
            "A vacina cura envenenamentos por serpentes em minutos; o soro requer meses para agir e protege contra viroses futuras.",
            "A vacina é administrada exclusivamente após a instalação da doença; o soro é aplicado rotineiramente em bebês sadios no nascimento.",
            "A vacina destrói os glóbulos brancos do paciente; o soro multiplica a massa muscular esquelética das extremidades.",
            "Ambos possuem a mesma composição exata e podem ser trocados sem qualquer consequência clínica para o paciente."
        ],
        "A",
        "A vacinação induz imunização ativa (lenta, duradoura e preventiva com memória imunológica), enquanto o soroterapia promove imunização passiva (rápida, efêmera e curativa em emergências agudas)."
    ),
    (
        "Em qual situação clínica de emergência médica a administração de soro terapêutico heterólogo é indispensável?",
        [
            "Em acidentes por picadas de serpentes peçonhentas (como jararaca e cascavel) ou escorpiões com inoculação de veneno.",
            "No tratamento preventivo de rotina contra sarampo em crianças que ingressarão na creche municipal.",
            "No controle ambulatorial de cáries dentárias infantis decorrentes da falta de escovação noturna.",
            "Na correção cirúrgica de fraturas ósseas expostas provocadas por quedas de bicicleta no trânsito.",
            "Na prevenção anual de resfriados sazonais provocados por adenovírus em trabalhadores de escritórios."
        ],
        "A",
        "Venenos ofídicos e escorpiônicos demandam neutralização química instantânea antes que lesem rins e tecidos; a vacina demoraria semanas para produzir anticorpos, levando o paciente a óbito."
    ),
    (
        "Como os soros antiofídicos e antitetânicos são rotineiramente produzidos no Brasil por instituições como o Instituto Butantan?",
        [
            "Inoculam-se pequenas doses do veneno ou toxina em cavalos saudáveis, que produzem anticorpos purificados a partir de seu plasma.",
            "Cultivam-se fungos microscópicos em folhas de eucalipto que secretam anticorpos humanos em meio de cultura aquoso.",
            "Sintetizam-se anticorpos exclusivamente por clonagem de células vegetais de soja transgênica resistente a herbicidas.",
            "Extrai-se o sangue de serpentes peçonhentas adultas centrifugando-o para separar plaquetas de hemácias venenosas.",
            "Fervem-se cascas de árvores da Caatinga com água da chuva coletada em reservatórios de cimento amianto."
        ],
        "A",
        "Equinos saudáveis recebem doses subletais de antígenos, produzindo altos títulos de imunoglobulinas; o plasma é colhido, fracionado e purificado para remover frações alergênicas antes do envasamento médico."
    ),
    (
        "O que define cientificamente o fenômeno epidemiológico conhecido como imunidade coletiva (imunidade de rebanho)?",
        [
            "A proteção indireta conferida a indivíduos não vacinados ou suscetíveis quando uma alta proporção da comunidade está imunizada, barrando a transmissão.",
            "A transmissão compulsória de vírus vacinais pelas fezes de animais de fazenda para toda a população de cidades vizinhas.",
            "A imunização natural obtida pelo consumo exclusivo de carne e leite de gado criado em pastagens nativas.",
            "O isolamento compulsório de todos os cidadãos em abrigos subterrâneos durante o inverno meteorológico.",
            "A erradicação espontânea de bactérias pela elevação da radiação solar durante os meses de verão."
        ],
        "A",
        "Quando uma cobertura vacinal elevada (acima de 90% a 95%) é atingida, indivíduos imunes agem como barreira, diminuindo a circulação do patógeno e resguardando pessoas com contraindicações médicas."
    ),
    (
        "Qual marco científico e sanitário histórico representou o experimento realizado pelo médico britânico Edward Jenner em 1796?",
        [
            "A criação da primeira vacina da história humana ao demonstrar que a inoculação de varíola bovina (cowpox) protegia contra a letal varíola humana.",
            "A síntese do primeiro antibiótico penicilina a partir de culturas puras de bolor filamentoso do pão de centeio.",
            "A comprovação microscópica de que o cólera era disseminado por protozoários flagelados do trato intestinal.",
            "A formulação da primeira lei de trânsito sanitário exigindo uso de máscaras de tecido em teatros londrinos.",
            "A descoberta da estrutura helicoidal em dupla fita da molécula de DNA em células embrionárias de sapos."
        ],
        "A",
        "Jenner comprovou que o contato com o vírus da varíola bovina conferia imunidade cruzada protetora contra a varíola humana, estabelecendo as bases científicas universais da imunização ativa preventiva."
    ),
    (
        "Qual doença infecciosa devastadora da história humana foi declarada oficialmente erradicada em todo o planeta pela OMS em 1980 devido à vacinação?",
        [
            "A varíola humana (smallpox).",
            "A malária cerebral por Plasmodium falciparum.",
            "A tuberculose pulmonar multirresistente.",
            "A dengue hemorrágica transmitida pelo Aedes.",
            "A esquistossomose mansônica endêmica."
        ],
        "A",
        "Graças a um esforço cooperativo global coordenado pela OMS com imunizações maciças e vigilância epidemiológica, a varíola foi erradicada em 1980, sendo o primeiro patógeno humano extinto pela ciência."
    ),
    (
        "Qual é o principal risco epidemiológico decorrente da queda das taxas de cobertura vacinal infantil abaixo das metas preconizadas pelo Ministério da Saúde?",
        [
            "A reemergência de surtos graves de doenças anteriormente controladas ou eliminadas, como o sarampo e a poliomielite.",
            "A proliferação desenfreada de baratas e ratos nas redes de esgoto pluvial de capitais costeiras.",
            "O aumento da acidez do solo em pastagens agrícolas reduzindo a produtividade de grãos transgênicos.",
            "A redução imediata da expectativa de vida média de animais domésticos de estimação em apartamentos.",
            "A substituição espontânea de bactérias patogênicas por protozoários fotossintetizantes no ar ambiente."
        ],
        "A",
        "A diminuição da cobertura vacinal rompe a barreira da imunidade de rebanho, permitindo que vírus altamente infecciosos (como o vírus do sarampo) voltem a circular livremente e provoquem surtos e mortes evitáveis."
    )
]

questoes_intermediarias = [
    (
        "Considere a cinética temporal da resposta imunológica primária e secundária. Por que uma pessoa que recebe uma dose de vacina não fica imediatamente protegida no dia seguinte à injeção?",
        [
            "Porque o organismo necessita de um intervalo de latência de 10 a 14 dias para seleção clonal, proliferação e diferenciação de linfócitos virgens em plasmócitos secretores.",
            "Porque o antígeno vacinal precisa ser destruído pelos ácidos estomacais antes de ser absorvido pela veia porta-hepática.",
            "Porque os anticorpos injetados na vacina precisam perder peso molecular por filtração nos glomérulos renais antes de circular.",
            "Porque a medula óssea vermelha interrompe a produção de glóbulos brancos durante a primeira semana após qualquer injeção intramuscular.",
            "Porque a vacina atua apenas estimulando a queratinização da pele sem interferir nos linfócitos do sangue."
        ],
        "A",
        "A resposta primária demanda tempo para que os macrófagos apresentem antígenos, ativem linfócitos T CD4+ e estes estimulem os raros clones de linfócitos B virgens a proliferar e produzir anticorpos."
    ),
    (
        "Um paciente internado com COVID-19 grave apresentou níveis séricos de anticorpos IgG elevados e IgM negativos, enquanto outro paciente recém-infectado apresentou IgM positivo e IgG negativo. Como a imunologia clínica interpreta esses achados sorológicos?",
        [
            "O primeiro paciente possui infecção em fase tardia ou contato imune prévio (IgG de memória), enquanto o segundo encontra-se na fase aguda inicial da infecção (IgM primário).",
            "O primeiro paciente está curado e imune a todas as variantes futuras; o segundo nunca teve nenhum tipo de vírus respiratório.",
            "O primeiro paciente apresenta alergia congênita a medicamentos; o segundo está com falência renal crônica descompensada.",
            "Ambos os resultados são absolutamente idênticos e decorrem de erros aleatórios de calibração do aparelho de leitura sorológica.",
            "O primeiro paciente contraiu uma infecção bacteriana do trato urinário; o segundo desenvolveu tolerância imunológica permanente."
        ],
        "A",
        "Na resposta humoral, a imunoglobulina IgM é a primeira a ser secretada (indicador de fase aguda recente); posteriormente ocorre a troca de classe (switch isotípico) para IgG, que confere proteção sustentada e memória."
    ),
    (
        "Por que as vacinas de RNA mensageiro (como as desenvolvidas contra a COVID-19) representam uma inovação segura e não alteram o material genético (DNA) humano?",
        [
            "Porque o RNAm sintético permanece no citoplasma para tradução ribossômica e é degradado rapidamente por enzimas celulares sem penetrar no núcleo nem integrar-se ao DNA.",
            "Porque o RNAm possui filamentos de chumbo mineral que impedem seu contato com qualquer enzima ou organela do hospedeiro.",
            "Porque a molécula de RNAm se converte instantaneamente em gordura subcutânea inofensiva que é expelida pela transpiração das axilas.",
            "Porque os ribossomos humanos recusam a tradução de moléculas sintéticas expelindo o RNAm diretamente para os vasos linfáticos.",
            "Porque a vacina contém enzimas de restrição que cortam os cromossomos humanos impedindo qualquer recombinação genética."
        ],
        "A",
        "O RNA mensageiro atua temporariamente nos ribossomos citoplasmáticos para sintetizar a proteína antigênica (Spike); ele não possui enzimas transcriptases reversas e é destruído em poucas horas por ribonucleases."
    ),
    (
        "Durante a Revolta da Vacina de 1904 no Rio de Janeiro, a imposição da vacinação compulsória contra a varíola liderada por Oswaldo Cruz deflagrou forte sublevação social. Quais fatores socioeconômicos e comunicacionais alimentaram essa rebelião popular?",
        [
            "A falta de esclarecimento sobre a eficácia da vacina, a invasão truculenta de lares por agentes sanitários e a insatisfação com demolições de cortiços pelo bota-abaixo.",
            "O aumento exagerado do preço das vacinas vendidas obrigatoriamente pelos correios às famílias de operários fabris.",
            "A exigência de que os cidadãos ingerissem diariamente comprimidos de antibióticos com sabor amargo importados da França.",
            "A proibição do banho de mar nas praias de Copacabana e a demolição forçada de hospitais públicos do centro urbano.",
            "A descoberta comprovada de que a vacina contra a varíola causava transmissão hereditária de peste bubônica aos filhos."
        ],
        "A",
        "A revolta decorreu da conjunção entre a violência policial na fiscalização sanitária, o descontentamento das camadas populares expulsas de habitações centrais pelas reformas urbanas e o desconhecimento científico sobre o funcionamento das vacinas."
    ),
    (
        "Um indivíduo que sofreu queimadura extensa e profunda contaminada com terra foi admitido em pronto-socorro. O médico constatou que o paciente nunca havia tomado nenhuma vacina na vida. Qual conduta terapêutica de urgência previne o tétano de forma eficaz?",
        [
            "Administração imediata do Soro Antitetânico (ou Imunoglobulina Antitetânica) associada à primeira dose da Vacina Antitetânica (toxoide) em locais anatômicos distintos.",
            "Aplicação exclusiva da vacina antitetânica e alta hospitalar sem higienização da ferida ou antibióticos.",
            "Prescrição exclusiva de repouso absoluto no escuro e inalação de vapores de eucalipto por sete dias consecutivos.",
            "Administração de soro antiofídico polivalente na veia femoral para cicatrização das queimaduras dérmicas.",
            "Proibição do uso de qualquer imunobiológico sob a justificativa de que a ferida já desenvolveu anticorpos naturais."
        ],
        "A",
        "O paciente desprovido de imunidade prévia precisa de anticorpos prontos imediatos (soro antitetânico) para neutralizar a tetanospasmina circulante, juntamente com a vacina para iniciar sua própria imunização ativa de longo prazo."
    ),
    (
        "Em pessoas que vivem com HIV sem tratamento antirretroviral, a destruição progressiva dos linfócitos T auxiliares (CD4+) provoca a Síndrome da Imunodeficiência Adquirida (AIDS). Qual é a consequência biológica direta da escassez desses linfócitos?",
        [
            "O colapso da coordenação da imunidade adaptativa, inviabilizando a ativação eficiente de linfócitos B e citotóxicos e predispondo a infecções oportunistas.",
            "A proliferação desordenada de eritrócitos gigantes que provocam o entupimento mecânico das artérias coronárias.",
            "A hipertrofia acelerada do timo gerando secreção descontrolada de hormônios do crescimento e acromegalia.",
            "A conversão espontânea de todos os neutrófilos do sangue em macrófagos hepáticos secretores de bile verde.",
            "A incapacidade permanente de coagulação sanguínea em pequenos cortes superficiais da derme papilar."
        ],
        "A",
        "Os linfócitos T CD4+ são os mestres orquestradores da resposta imune, liberando citocinas (como IL-2 e IFN-gama) que ativam tanto a produção de anticorpos por linfócitos B quanto a ação citolítica dos linfócitos T CD8+."
    ),
    (
        "Por que as pessoas imunodeprimidas (como transplantados em uso de imunossupressores ou pacientes oncológicos em quimioterapia intensa) apresentam contraindicação formal a vacinas de microrganismos vivos atenuados?",
        [
            "Porque o patógeno enfraquecido pode replicar-se de modo descontrolado em um organismo desprovido de defesas eficazes, causando a própria enfermidade grave.",
            "Porque os imunossupressores transformam os vírus atenuados em bactérias filamentosas resistentes ao calor.",
            "Porque as vacinas atenuadas induzem a cicatrização prematura de ossos longos impedindo o crescimento esquelético.",
            "Porque essas pessoas já produzem excesso patológico de anticorpos contra todos os vírus conhecidos pela medicina.",
            "Porque as vacinas atenuadas reagem com os medicamentos oncológicos precipitando cristais de açúcar nos olhos."
        ],
        "A",
        "Em indivíduos sadios, o sistema imune controla com facilidade a replicação limitada do vírus atenuado; em imunossuprimidos, contudo, a ausência de vigilância linfocítica pode permitir multiplicação desordenada do agente vacinal."
    ),
    (
        "Um bebê recém-nascido saudável alimenta-se exclusivamente de leite materno durante os seis primeiros meses de vida. Em termos imunológicos, que tipo de proteção ele adquire por meio da amamentação?",
        [
            "Imunização passiva natural pela transferência de anticorpos maternos prontos (especialmente IgA secretória no colostro e leite).",
            "Imunização ativa artificial decorrente da síntese acelerada de linfócitos B induzida pela lactose do leite.",
            "Imunização inata adquirida pela ingestão contínua de bactérias patogênicas que treinam os macrófagos.",
            "Imunização humoral permanente que elimina a necessidade de tomar qualquer vacina ao longo de toda a infância.",
            "Imunização citotóxica que impede mutações cancerosas em todas as células do trato gastrointestinal."
        ],
        "A",
        "O aleitamento materno transfere anticorpos da classe IgA já sintetizados pela mãe, que revestem a mucosa intestinal e respiratória do lactente contra patógenos invasores (imunização passiva natural temporária)."
    ),
    (
        "O Programa Nacional de Imunizações (PNI) do Brasil utiliza a vacina tríplice bacteriana (DTP) para imunizar crianças na primeira infância. Contra quais agentes e doenças essa vacina confere proteção simultânea?",
        [
            "Difteria (Corynebacterium diphtheriae), Tétano (Clostridium tetani) e Coqueluche (Bordetella pertussis).",
            "Dengue, Tuberculose pulmonar e Paralisia infantil por poliovírus selvagem.",
            "Diarreia por rotavírus, Toxoplasmose congênita e Peste bubônica urbana.",
            "Doença de Chagas, Tifo epidêmico e Febre amarela silvestre.",
            "Diabetes mellitus tipo 1, Trombose venosa profunda e Pneumonia viral."
        ],
        "A",
        "A vacina DTP combina os toxoides diftérico e tetânico purificados com antígenos inativados da bactéria Bordetella pertussis (causadora da coqueluche ou tosse comprida), prevenindo três infecções graves com uma única injeção."
    ),
    (
        "Por que as campanhas de vacinação contra a gripe (influenza) precisam ser repetidas anualmente com formulações reformuladas, ao contrário de vacinas como a do sarampo?",
        [
            "Porque o vírus influenza apresenta alta taxa de mutações em suas proteínas de superfície (hemaglutinina e neuraminidase), alterando os antígenos reconhecidos pelos anticorpos prévios.",
            "Porque a vacina da gripe perde totalmente seu valor calórico dentro do músculo após doze semanas.",
            "Porque o organismo humano destrói todos os linfócitos de memória a cada mudança de estação meteorológica.",
            "Porque o sarampo é causado por um protozoário gigante que nunca sofre recombinação genética celular.",
            "Porque a vacina da gripe é formulada exclusivamente com anticorpos colhidos de cavalos que duram apenas um ano."
        ],
        "A",
        "O fenômeno da deriva antigênica (antigenic drift) faz com que as cepas circulantes de influenza sofram mutações contínuas em seus epítopos, demandando atualização anual da composição vacinal recomendada pela OMS."
    ),
    (
        "Qual é o papel biológico dos adjuvantes químicos (como os sais de alumínio) incluídos na formulação de diversas vacinas inativadas e de subunidades?",
        [
            "Intensificar a resposta imune inata local, atraindo macrófagos e células dendríticas e prolongando a liberação do antígeno.",
            "Eliminar completamente a dor da picada anestesiando as terminações nervosas sensoriais do braço.",
            "Permitir que a vacina seja conservada em temperatura ambiente sob o calor escaldante do verão sem refrigeração.",
            "Conferir coloração azulada ao imunobiológico para facilitar a identificação visual por enfermeiros.",
            "Transformar os antígenos virais em nutrientes vitamínicos absorvíveis pelas fibras musculares esqueléticas."
        ],
        "A",
        "Antígenos purificados ou inativados são pouco imunogênicos isoladamente; adjuvantes criam um depósito no sítio de injeção e geram inflamação branda que recruta células apresentadoras de antígeno, potencializando a imunização."
    ),
    (
        "Em um surto de sarampo em uma comunidade com baixa cobertura vacinal, uma criança de dois anos contrai o vírus. Qual mecanismo biológico explica por que o sarampo pode causar a chamada 'amnésia imunológica' temporária?",
        [
            "O vírus do sarampo infecta diretamente linfócitos B e T de memória, destruindo parte expressiva das células que guardavam memória imune contra outras doenças previamente contraídas.",
            "O vírus migra para o hipocampo cerebral apagando as lembranças infantis de nomes e rostos de familiares.",
            "A infecção induz a calcificação precoce das artérias pulmonares impedindo a oxigenação dos glóbulos brancos.",
            "O sarampo faz com que o estômago passe a digerir os próprios anticorpos circulantes na saliva.",
            "O vírus obriga os macrófagos a engolirem os ossos do crânio provocando deformidades permanentes na face."
        ],
        "A",
        "O vírus do sarampo tem tropismo por receptores CD150 em linfócitos B e T de memória; ao matá-los, a criança perde anticorpos contra outros patógenos aos quais já era imune, tornando-se vulnerável a pneumonias secundárias."
    ),
    (
        "Qual é a função desempenhada pelas células dendríticas na ponte entre a imunidade inata e a imunidade adaptativa?",
        [
            "Fagocitam antígenos nos tecidos periféricos, migram para os linfonodos e os apresentam aos linfócitos T virgens via moléculas de MHC.",
            "Produzem histamina em larga escala para provocar fechamento das vias respiratórias inferiores durante a digestão.",
            "Injetam toxinas nas membranas dos eritrócitos para aumentar a viscosidade do plasma sanguíneo periférico.",
            "Sintetizam os filamentos de queratina que compõem o estrato lúcido e córneo da pele do tórax.",
            "Filtram o excesso de glicose urinária devolvendo os íons sódio para o interior do túbulo contorcido distal."
        ],
        "A",
        "As células dendríticas são as mais eficientes células apresentadoras de antígeno (APCs), processando fragmentos peptídicos e migrando aos órgãos linfoides para ativar linfócitos T auxiliares específicos."
    ),
    (
        "Por que as fake news e a hesitação vacinal são consideradas pela OMS como uma das dez maiores ameaças à saúde global contemporânea?",
        [
            "Porque promovem a queda das taxas de vacinação coletiva, erodindo a barreira de rebanho e provocando o retorno trágico de epidemias mortíferas evitáveis.",
            "Porque sobrecarregam os servidores de internet municipais com mensagens de texto sem conteúdo científico.",
            "Porque diminuem o consumo de energia elétrica em postos de saúde que dependem de luz solar para manter refrigeradores.",
            "Porque estimulam as pessoas a consumirem mais água filtrada e alimentos naturais frescos no almoço.",
            "Porque provocam o fechamento definitivo de todas as faculdades de medicina em países da América Latina."
        ],
        "A",
        "A recusa e a hesitação vacinal decorrentes de mitos infundados abrem brechas de suscetibilidade na pirâmide etária, permitindo que patógenos letais voltem a circular e matem recém-nascidos e imunodeprimidos."
    ),
    (
        "Qual é a importância da 'cadeia de frio' na logística de transporte e conservação dos imunobiológicos distribuídos pelo SUS?",
        [
            "Manter as vacinas rigorosamente refrigeradas entre +2°C e +8°C (ou congeladas para certas tecnologias) preservando a estabilidade molecular de seus antígenos.",
            "Garantir que as seringas plásticas fiquem congeladas para diminuir o desconforto da punção intramuscular.",
            "Evitar que o álcool utilizado na higienização da pele evapore antes da chegada do paciente à sala de vacina.",
            "Transformar as proteínas dos vírus atenuados em cristais de gelo que agem como anticorpos artificiais no músculo.",
            "Manter as embalagens de papelão externas intactas contra ataques de traças e cupins nos depósitos municipais."
        ],
        "A",
        "Proteínas e ácidos nucleicos presentes em vacinas sofrem desnaturação térmica irreversível se expostos ao calor ambiente, perdendo sua capacidade antigênica protetora e tornando a dose ineficaz."
    ),
    (
        "Como a vacina contra o Papilomavírus Humano (HPV), ofertada gratuitamente pelo SUS a adolescentes, atua na prevenção oncológica primária?",
        [
            "Induz anticorpos que neutralizam os subtipos oncogênicos mais comuns do HPV, prevenindo infecções crônicas que originam o câncer do colo do útero e outras neoplasias.",
            "Destrói células cancerosas instaladas no estômago através de feixes de radiação gama liberados pelas nanopartículas.",
            "Bloqueia a síntese de testosterona em meninos adolescentes impedindo o desenvolvimento de barba e pelos corporais.",
            "Elimina a necessidade de exames preventivos ginecológicos na vida adulta e substitui o uso de preservativos.",
            "Provoca a atrofia benigna dos ovários impedindo a produção de óvulos viáveis durante o ciclo fértil."
        ],
        "A",
        "O HPV é o agente etiológico de mais de 90% dos casos de câncer de colo de útero; a imunização prévia na adolescência impede a fixação do vírus no epitélio cervical, prevenindo lesões pré-malignas décadas antes de surgirem."
    ),
    (
        "Por que as mucosas respiratórias e digestórias utilizam predominantemente anticorpos da classe IgA em vez de anticorpos da classe IgE ou IgG?",
        [
            "Porque a IgA secretória é especializada em atuar em secreções externas e fluidos luminais, neutralizando patógenos antes que penetrem no epitélio.",
            "Porque a IgA é a única molécula imune capaz de perfurar a cartilagem óssea sem perder oxigênio dissolvido.",
            "Porque a IgE é produzida exclusivamente por bactérias benéficas que habitam a vesícula biliar de indivíduos obesos.",
            "Porque a IgG perde sua conformação tridimensional em contato com a saliva e transforma-se em gordura trans insaturada.",
            "Porque as mucosas não possuem irrigação sanguínea necessitando de anticorpos transportados por difusão de ar."
        ],
        "A",
        "A IgA dimérica possui a peça secretora que resiste à degradação enzimática presente nos sucos digestivos e muco respiratório, agindo como barreira de neutralização superficial nos portais de entrada biológicos."
    ),
    (
        "Em um ensaio clínico de fase 3 de uma nova vacina candidata contra a dengue, o grupo vacinado apresentou eficácia global de 80% contra formas sintomáticas. O que esse valor de eficácia expressa do ponto de vista epidemiológico?",
        [
            "Que a incidência da doença foi 80% menor no grupo que recebeu a vacina em comparação com o grupo controle que recebeu placebo.",
            "Que exatamente 80 pessoas em cada 100 vacinadas apresentaram reações adversas graves de febre alta prolongada.",
            "Que a vacina só protege pessoas que já possuam 80 anos completos de idade no momento da imunização.",
            "Que o imunobiológico perde sua validade terapêutica oitenta dias após a fabricação industrial no laboratório.",
            "Que 80% dos indivíduos vacinados transmitem anticorpos pela saliva para parentes que compartilham a mesma residência."
        ],
        "A",
        "Eficácia vacinal é a redução proporcional do risco de adoecimento no grupo vacinado em relação ao grupo não vacinado exposto sob as mesmas condições epidemiológicas controladas."
    ),
    (
        "Um paciente alérgico a picadas de abelha sofreu choque anafilático após um acidente no campo. A anafilaxia é um tipo de resposta imune exacerbada associada a qual classe de anticorpo e mediador químico?",
        [
            "Anticorpos da classe IgE ligados à superfície de mastócitos e basófilos, que liberam descargas maciças de histamina provocando broncoespasmo e hipotensão severa.",
            "Anticorpos da classe IgM que atacam as células da retina causando cegueira instantânea temporária.",
            "Anticorpos IgG que removem o excesso de glicose do sangue gerando hiperglicemia reativa e coma cetônico.",
            "Complexos de IgA que formam cálculos biliares no ducto colédoco impedindo o fluxo digestório normal.",
            "Linfócitos CD8 que destroem a pele do antebraço sem afetar o calibre dos vasos sanguíneos arteriais."
        ],
        "A",
        "Na hipersensibilidade do tipo I, o alérgeno liga-se a moléculas de IgE aderidas aos receptores de mastócitos, deflagrando degranulação imediata com extravasamento de histamina, vasodilatação sistêmica e colapso circulatório."
    ),
    (
        "Por que as vacinas conjugadas (como a vacina contra Haemophilus influenzae tipo b e contra o pneumococo) ligam antígenos polissacarídicos a uma proteína carreadora inofensiva?",
        [
            "Porque crianças menores de dois anos não respondem bem a açúcares puros; a proteína carreadora converte a resposta em dependente de linfócitos T, gerando memória duradoura.",
            "Porque os polissacarídeos bacterianos evaporam rapidamente se não forem envoltos em camadas espessas de colágeno bovino.",
            "Porque a proteína carreadora atua como corante que permite acompanhar a rota da vacina no raio X torácico.",
            "Porque os açúcares puros provocam cáries nas gengivas de bebês durante o ato da punção intramuscular.",
            "Porque a proteína carreadora substitui a necessidade de manter as ampolas de vacina dentro de geladeiras térmicas."
        ],
        "A",
        "Crianças pequenas não possuem o sistema imune maduro para gerar resposta robusta a antígenos T-independentes (polissacarídeos); a ligação química a uma proteína permite a ativação de linfócitos T auxiliares e induz memória imunológica protetora."
    )
]

questoes_dificeis = [
    (
        "Em um município de $50.000 \\text{ habitantes}$, a incidência de infecções graves por sarampo foi investigada durante um surto epidemiológico em uma área escolar. O sarampo possui um número básico de reprodução estimado em $R_0 = 15$ (cada indivíduo infectado transmite o vírus em média para 15 pessoas suscetíveis em uma população totalmente desprotegida). A fórmula clássica da epidemiologia matemática para calcular o limiar crítico de cobertura vacinal necessário para atingir a imunidade de rebanho e bloquear a circulação do vírus é: $V_c = 1 - \\frac{1}{R_0}$. Calcule o valor exato desse limiar crítico percentual ($V_c$) e o número mínimo de moradores que devem estar imunizados no município para resguardar a coletividade:",
        [
            "Limiar crítico de cobertura vacinal de 93,33% (exigindo que pelo menos 46.667 moradores estejam efetivamente imunizados para interromper a transmissão comunitária do sarampo).",
            "Limiar crítico de 80,00% e mínimo de 40.000 moradores imunizados.",
            "Limiar crítico de 50,00% e mínimo de 25.000 moradores imunizados.",
            "Limiar crítico de 99,00% e mínimo de 49.500 moradores imunizados.",
            "Limiar crítico de 85,00% e mínimo de 42.500 moradores imunizados."
        ],
        "A",
        r"**Etapa 1: Cálculo do limiar crítico de cobertura vacinal ($V_c$).**" + "\n" + r"Aplicando a equação com $R_0 = 15$:" + "\n" + r"$$V_c = 1 - \frac{1}{R_0} = 1 - \frac{1}{15} = 1 - 0{,}06667 = 0{,}93333 \implies 93{,}33\%$$",
        r"**Etapa 2: Determinação da população mínima imunizada no município.**" + "\n" + r"População total: $N = 50.000 \text{ habitantes}$." + "\n" + r"População protegida necessária:" + "\n" + r"$$N_{\text{imune}} = 50.000 \times 0{,}93333 \approx 46.667 \text{ pessoas}$$" + "\n" + r"Devido à altíssima contagiosidade do sarampo ($R_0 \ge 15$), qualquer queda na cobertura para menos de $93{,}3\%$ a $95\%$ quebra o escudo biológico coletivo, deflagrando surtos que vitimam crianças desprotegidas."
    ),
    (
        "Um ensaio clínico de fase 3 de uma nova vacina de subunidade contra a meningite bacteriana envolveu $40.000 \\text{ voluntários}$ acompanhados durante 12 meses sob condições epidemiológicas idênticas. Os voluntários foram divididos aleatoriamente em dois grupos de $20.000 \\text{ indivíduos}$: o Grupo A recebeu duas doses da vacina e o Grupo B recebeu placebo (solução salina inócua). Ao final de um ano, registraram-se $4 \\text{ casos}$ confirmados de meningite no Grupo A vacinado e $40 \\text{ casos}$ no Grupo B placebo. Calcule a taxa de incidência anual em cada grupo por 10.000 habitantes e a Eficácia Vacinal ($EV$) expressa pela fórmula $EV = (1 - \\frac{I_{\\text{vac}}}{I_{\\text{plac}}}) \\times 100\\%$:",
        [
            "Taxa de incidência de 2 casos por 10.000 no grupo vacinado, 20 casos por 10.000 no grupo placebo e Eficácia Vacinal de 90,0% contra a infecção meningocócica.",
            "Taxa de 4 casos por 10.000 no vacinado, 40 no placebo e Eficácia Vacinal de 50,0%.",
            "Taxa de 1 caso por 10.000 no vacinado, 10 no placebo e Eficácia Vacinal de 99,0%.",
            "Taxa de 10 casos por 10.000 no vacinado, 20 no placebo e Eficácia Vacinal de 75,0%.",
            "Taxa de 0,5 caso por 10.000 no vacinado, 5 no placebo e Eficácia Vacinal de 80,0%."
        ],
        "A",
        r"**Etapa 1: Cálculo das taxas de incidência padronizadas por 10.000 habitantes.**" + "\n" + r"Incidência no grupo vacinado ($I_{\text{vac}}$):" + "\n" + r"$$I_{\text{vac}} = \frac{4}{20.000} \times 10.000 = 2{,}0 \text{ casos por 10.000 hab/ano}$$" + "\n" + r"Incidência no grupo placebo ($I_{\text{plac}}$):" + "\n" + r"$$I_{\text{plac}} = \frac{40}{20.000} \times 10.000 = 20{,}0 \text{ casos por 10.000 hab/ano}$$",
        r"**Etapa 2: Cálculo da Eficácia Vacinal ($EV$).**" + "\n" + r"$$EV = \left(1 - \frac{2{,}0}{20{,}0}\right) \times 100\% = (1 - 0{,}10) \times 100\% = 0{,}90 \times 100\% = 90{,}0\%$$" + "\n" + r"A vacina confere proteção robusta de $90\%$, reduzindo em nove décimos a probabilidade de desenvolver a enfermidade entre os indivíduos adequadamente imunizados."
    ),
    (
        "Um adulto pesando $70 \\text{ kg}$ foi admitido em unidade hospitalar de referência após ser picado por uma serpente jararaca (*Bothrops*). O protocolo de envenenamento botrópico grave do Ministério da Saúde preconiza a administração intravenosa imediata de $10 \\text{ ampolas}$ de soro antibotrópico heterólogo. Cada ampola contém $10 \\text{ mL}$ de solução de imunoglobulinas purificadas, sendo capaz de neutralizar no mínimo $5{,}0 \\text{ mg de veneno botrópico de referência}$ por ampola. Se a serpente inoculou uma carga estimada de $35 \\text{ mg}$ de veneno bruto na perna do paciente, calcule o volume total de soro administrado em mililitros e a capacidade máxima total de neutralização de veneno conferida pelas 10 ampolas:",
        [
            "Volume total administrado de 100 mL de soro, conferindo capacidade de neutralização de até 50 mg de veneno bruto (assegurando ampla margem de segurança contra os 35 mg inoculados).",
            "Volume total de 50 mL de soro e neutralização de 25 mg de veneno.",
            "Volume total de 500 mL de soro e neutralização de 250 mg de veneno.",
            "Volume total de 10 mL de soro e neutralização de 5 mg de veneno.",
            "Volume total de 200 mL de soro e neutralização de 100 mg de veneno."
        ],
        "A",
        r"**Etapa 1: Cálculo do volume total de soro terapêutico infundido.**" + "\n" + r"Volume total ($V$):" + "\n" + r"$$V = 10 \text{ ampolas} \times 10 \text{ mL/ampola} = 100 \text{ mL de soro antibotrópico}$$",
        r"**Etapa 2: Determinação da capacidade neutralizante total do tratamento.**" + "\n" + r"Capacidade total de neutralização de veneno:" + "\n" + r"$$\text{Capacidade} = 10 \text{ ampolas} \times 5{,}0 \text{ mg/ampola} = 50{,}0 \text{ mg de veneno neutralizável}$$" + "\n" + r"Como os 50 mg de potência neutralizante do soro superam com folga os 35 mg inoculados pela serpente, as toxinas circulantes são bloqueadas antes de provocarem insuficiência renal aguda ou coagulopatia irreversível."
    ),
    (
        "Durante a resposta imunológica humoral em um adulto vacinado, um clone de linfócitos B ativados sofre expansão clonal intensa, duplicando sua população celular por mitose a cada 12 horas durante 4 dias consecutivos. Ao final do 4º dia (96 horas), todas as células filhas diferenciam-se em plasmócitos maduros, e cada plasmócito passa a secretar ativamente $2.000 \\text{ moléculas de anticorpos IgG por segundo}$. Sabendo que o clone partiu de uma única célula B virgem ativada ($N_0 = 1$), calcule o número total de plasmócitos formados após 8 ciclos mitóticos e a taxa de produção total de anticorpos por segundo pelo clone:",
        [
            "Total de 256 plasmócitos maduros gerados, capazes de sintetizar e secretar juntos 512.000 moléculas de anticorpos por segundo no plasma sanguíneo.",
            "Total de 64 plasmócitos maduros e secreção de 128.000 anticorpos por segundo.",
            "Total de 512 plasmócitos maduros e secreção de 1.024.000 anticorpos por segundo.",
            "Total de 128 plasmócitos maduros e secreção de 256.000 anticorpos por segundo.",
            "Total de 1.024 plasmócitos maduros e secreção de 2.048.000 anticorpos por segundo."
        ],
        "A",
        r"**Etapa 1: Determinação do número de gerações celulares e população de plasmócitos.**" + "\n" + r"Tempo total: $96 \text{ horas}$. Intervalo de divisão: $12 \text{ horas}$." + "\n" + r"Número de divisões mitóticas: $n = \frac{96}{12} = 8 \text{ gerações}$." + "\n" + r"Número final de células filhas ($N$):" + "\n" + r"$$N = N_0 \times 2^n = 1 \times 2^8 = 256 \text{ plasmócitos}$$",
        r"**Etapa 2: Cálculo da capacidade secretória coletiva de imunoglobulinas.**" + "\n" + r"Taxa secretória individual: $2.000 \text{ anticorpos/segundo/célula}$." + "\n" + r"Taxa total do clone:" + "\n" + r"$$\text{Taxa}_{\text{total}} = 256 \text{ plasmócitos} \times 2.000 \text{ Ac/s} = 512.000 \text{ moléculas de IgG por segundo}$$" + "\n" + r"Essa multiplicação exponencial ilustra como poucos linfócitos B de alta afinidade geram rapidamente uma barreira humoral de centenas de milhares de anticorpos neutralizantes por segundo na linfa."
    ),
    (
        "Em uma maternidade municipal com $2.400 \\text{ partos anuais}$, todos os recém-nascidos devem receber a vacina BCG intradérmica (contra as formas graves de tuberculose) e a primeira dose da vacina contra hepatite B nas primeiras 12 horas de vida. Sabendo que cada frasco multidoses da vacina BCG contém liofilizado com 10 doses pediátricas e apresenta perda técnica inevitável de $20\\%$ de sobras ao término de 6 horas de abertura, calcule o número mínimo de frascos de BCG que a farmácia hospitalar precisa requisitar anualmente para garantir a imunização universal de todos os 2.400 bebês:",
        [
            "Necessidade de 300 frascos multidoses de BCG por ano (considerando aproveitamento útil de 8 doses por frasco após as perdas técnicas de bancada).",
            "Necessidade de 240 frascos de BCG por ano.",
            "Necessidade de 480 frascos de BCG por ano.",
            "Necessidade de 120 frascos de BCG por ano.",
            "Necessidade de 600 frascos de BCG por ano."
        ],
        "A",
        r"**Etapa 1: Determinação do número de doses úteis aproveitáveis por frasco.**" + "\n" + r"Cada frasco contém 10 doses nominais. Com perda técnica de $20\%$ ($0{,}20$):" + "\n" + r"$$\text{Doses úteis/frasco} = 10 \times (1 - 0{,}20) = 10 \times 0{,}80 = 8 \text{ doses pediátricas úteis}$$",
        r"**Etapa 2: Cálculo do número anual de frascos a serem requisitados.**" + "\n" + r"Total de recém-nascidos a imunizar: $2.400 \text{ bebês}$." + "\n" + r"$$\text{Número de frascos} = \frac{2.400 \text{ doses}}{8 \text{ doses/frasco}} = 300 \text{ frascos anuais}$$" + "\n" + r"Esse dimensionamento logístico previne o desabastecimento em salas de vacina hospitalares, assegurando a cobertura de 100% da BCG na infância precoce."
    ),
    (
        "Uma vacina inovadora contra arboviroses de RNA mensageiro contém $30 \\ \mu\\text{g}$ de fita de RNAm encapsulada em nanopartículas lipídicas em cada dose de $0{,}30 \\text{ mL}$. Sabendo que a massa molar média de uma fita de RNAm vacinal com $1.500 \\text{ nucleotídeos}$ é de aproximadamente $5{,}0 \\times 10^5 \\text{ g/mol}$ e que a constante de Avogadro é de $6{,}0 \\times 10^{23} \\text{ moléculas/mol}$, calcule a quantidade de matéria em moles e o número aproximado de moléculas de RNAm injetadas no músculo deltoide em uma única aplicação vacinal:",
        [
            "Quantidade de 6,0 x 10⁻¹¹ mol, correspondendo a aproximadamente 3,6 x 10¹³ moléculas de RNAm prontas para tradução ribossômica celular.",
            "Quantidade de 6,0 x 10⁻⁸ mol e 3,6 x 10¹⁶ moléculas de RNAm.",
            "Quantidade de 1,5 x 10⁻¹¹ mol e 9,0 x 10¹² moléculas de RNAm.",
            "Quantidade de 3,0 x 10⁻¹² mol e 1,8 x 10¹² moléculas de RNAm.",
            "Quantidade de 6,0 x 10⁻¹⁴ mol e 3,6 x 10¹⁰ moléculas de RNAm."
        ],
        "A",
        r"**Etapa 1: Determinação da quantidade de matéria em moles de RNAm por dose.**" + "\n" + r"Massa de RNAm por aplicação: $m = 30 \ \mu\text{g} = 30 \times 10^{-6} \text{ g} = 3{,}0 \times 10^{-5} \text{ g}$." + "\n" + r"Massa molar: $M = 5{,}0 \times 10^5 \text{ g/mol}$." + "\n" + r"$$n = \frac{m}{M} = \frac{3{,}0 \times 10^{-5} \text{ g}}{5{,}0 \times 10^5 \text{ g/mol}} = 6{,}0 \times 10^{-11} \text{ mol}$$",
        r"**Etapa 2: Cálculo do número absoluto de moléculas ativas de RNAm.**" + "\n" + r"$$N_{\text{moléculas}} = n \times N_A = 6{,}0 \times 10^{-11} \text{ mol} \times 6{,}0 \times 10^{23} \text{ moléculas/mol} = 36 \times 10^{12} = 3{,}6 \times 10^{13} \text{ moléculas}$$" + "\n" + r"Cada dose introduz dezenas de trilhões de moldes genéticos temporários nos miócitos, garantindo síntese copiosa de antígenos e resposta imune adaptativa potente sem riscos de infecção real."
    ),
    (
        "Um estudo de farmacoeconomia em saúde pública avaliou o custo-efetividade da ampliação da cobertura vacinal infantil contra a poliomielite em uma região com $200.000 \\text{ crianças}$. O custo governamental de aquisição e aplicação do esquema completo de vacinação infantil (três doses de VIP e dois reforços de VOP) é de 40,00 reais por criança. Em um cenário sem vacina com reintrodução do vírus, estimou-se que $0{,}10\\%$ das crianças ($200 \\text{ indivíduos}$) desenvolveriam sequelas paralisantes graves permanentes, cujo custo médio de reabilitação fisioterápica, cirurgias e próteses ao longo da vida atinge 300.000,00 reais por indivíduo sequelado. Calcule o custo total da campanha de vacinação em reais e a economia financeira direta aos cofres públicos em despesas evitadas de reabilitação:",
        [
            "Custo total da vacinação de 8.000.000,00 reais e gastos de reabilitação evitados de 60.000.000,00 reais, gerando saldo econômico positivo líquido de 52.000.000,00 reais ao SUS além das vidas salvas.",
            "Custo de 4.000.000,00 reais e economia de 30.000.000,00 reais.",
            "Custo de 8.000.000,00 reais e economia de 8.000.000,00 reais (retorno neutro).",
            "Custo de 2.000.000,00 reais e economia de 15.000.000,00 reais.",
            "Custo de 16.000.000,00 reais e economia de 120.000.000,00 reais."
        ],
        "A",
        r"**Etapa 1: Cálculo do investimento orçamentário público na vacinação universal.**" + "\n" + r"População-alvo: $200.000 \text{ crianças}$." + "\n" + r"Custo por esquema completo: 40,00 reais." + "\n" + r"$$\text{Investimento} = 200.000 \times 40{,}00 \text{ reais} = 8.000.000{,}00 \text{ reais}$$",
        r"**Etapa 2: Cálculo dos custos assistenciais evitados e balanço econômico.**" + "\n" + r"Indivíduos que teriam paralisia sem vacina: $200.000 \times 0{,}0010 = 200 \text{ pacientes}$." + "\n" + r"Custo total de tratamento evitado:" + "\n" + r"$$\text{Gastos evitados} = 200 \times 300.000{,}00 \text{ reais} = 60.000.000{,}00 \text{ reais}$$" + "\n" + r"Saldo líquido positivo:" + "\n" + r"$$\text{Economia Líquida} = 60.000.000{,}00 - 8.000.000{,}00 = 52.000.000{,}00 \text{ reais}$$" + "\n" + r"A vacinação constitui a política de intervenção em saúde coletiva mais custo-efetiva da história da medicina preventiva."
    ),
    (
        "Em uma investigação sorológica de titulação de anticorpos séricos protetores contra a hepatite B em profissionais de saúde recém-admitidos, mediu-se o título de anticorpos anti-HBs por ensaio imunoenzimático (ELISA). O limiar protetor internacionalmente aceito é de $\\text{anti-HBs} \\ge 10 \\text{ mUI/mL}$. Um médico vacinado há 10 anos apresentou título de $250 \\text{ mUI/mL}$, enquanto um técnico de enfermagem não vacinado apresentou título indetectável ($< 1 \\text{ mUI/mL}$). Sabendo que o título decai exponencialmente segundo a cinética $C(t) = C_0 \\cdot e^{-0{,}15 t}$ (onde $t$ é o tempo em anos e $0{,}15 \\text{ ano}^{-1}$ é a taxa de decaimento biológico), calcule em quantos anos aproximadamente o título do médico atingiria o limiar crítico protetor de 10 mUI/mL caso não ocorressem reestimulações antigênicas (dado: $\\ln(25) \\approx 3{,}22$):",
        [
            "O título atingiria o limiar protetor de 10 mUI/mL em aproximadamente 21,5 anos após a medição (demonstrando a extrema longevidade da memória imune da vacina da hepatite B).",
            "O título atingiria o limiar em 5 anos.",
            "O título atingiria o limiar em 1 ano.",
            "O título atingiria o limiar em 50 anos.",
            "O título atinge o limiar em apenas 6 meses."
        ],
        "A",
        r"**Etapa 1: Equacionamento do decaimento exponencial dos títulos de anticorpos.**" + "\n" + r"Condição final: $C(t) = 10 \text{ mUI/mL}$, com $C_0 = 250 \text{ mUI/mL}$:" + "\n" + r"$$10 = 250 \cdot e^{-0{,}15 t} \implies \frac{250}{10} = e^{0{,}15 t} \implies 25 = e^{0{,}15 t}$$",
        r"**Etapa 2: Resolução temporal logarítmica.**" + "\n" + r"Aplicando logaritmo natural em ambos os membros:" + "\n" + r"$$\ln(25) = 0{,}15 t \implies 3{,}22 = 0{,}15 t \implies t = \frac{3{,}22}{0{,}15} \approx 21{,}47 \approx 21{,}5 \text{ anos}$$" + "\n" + r"Mesmo após duas décadas, títulos protetores mantêm-se viáveis; além disso, a presença de linfócitos B de memória garante resposta anamnética fulminante em caso de acidente com material pérfuro-cortante biológico."
    ),
    (
        "Em um município de $80.000 \\text{ habitantes}$, a cobertura vacinal contra febre amarela era de $85\\%$ ($68.000 \\text{ imunizados}$). Diante da confirmação de epizootias de febre amarela em bugios (*Alouatta*) em florestas de transição locais, a vigilância epidemiológica convocou uma campanha de reforço para elevar a cobertura a $95\\%$ e evitar a circulação viral urbana. Se cada sala de vacinação do município possui capacidade operacional máxima de vacinar $200 \\text{ pessoas por dia}$, calcule quantas pessoas adicionais precisam ser vacinadas para atingir a meta e em quantos dias úteis 8 salas municipais atingirão essa meta trabalhando em capacidade plena:",
        [
            "Necessidade de vacinar 8.000 pessoas adicionais, meta alcançada em exatamente 5 dias úteis de campanha por 8 salas de vacinação em capacidade plena.",
            "Necessidade de vacinar 12.000 pessoas adicionais em 10 dias úteis.",
            "Necessidade de vacinar 4.000 pessoas adicionais em 2 dias úteis.",
            "Necessidade de vacinar 16.000 pessoas adicionais em 8 dias úteis.",
            "Necessidade de vacinar 800 pessoas adicionais em 1 dia útil."
        ],
        "A",
        r"**Etapa 1: Determinação da população adicional a ser vacinada para atingir 95%.**" + "\n" + r"Meta de $95\%$ de 80.000 habitantes:" + "\n" + r"$$N_{\text{meta}} = 80.000 \times 0{,}95 = 76.000 \text{ habitantes imunizados}$$" + "\n" + r"População atualmente imunizada: $68.000$." + "\n" + r"Déficit a vacinar:" + "\n" + r"$$\Delta N = 76.000 - 68.000 = 8.000 \text{ pessoas}$$",
        r"**Etapa 2: Cálculo do tempo operacional em dias úteis.**" + "\n" + r"Capacidade diária combinada das 8 salas:" + "\n" + r"$$\text{Capacidade}_{\text{dia}} = 8 \text{ salas} \times 200 \text{ aplicações/sala/dia} = 1.600 \text{ pessoas/dia}$$" + "\n" + r"Tempo necessário:" + "\n" + r"$$\text{Tempo} = \frac{8.000 \text{ pessoas}}{1.600 \text{ pessoas/dia}} = 5 \text{ dias úteis}$$" + "\n" + r"Em apenas uma semana útil de mobilização coordenada, a barreira imunológica de 95% é reestabelecida, bloqueando o risco de urbanização da febre amarela."
    ),
    (
        "Um estudo com cavalos hiperimunizados no Instituto Butantan utiliza injeções escalonadas de veneno de cascavel (*Crotalus durissus*) para produção de soro anticrotálico. Um cavalo adulto de $500 \\text{ kg}$ recebe uma dose subletal inicial de $0{,}050 \\text{ mg de veneno por kg de peso corporal}$. Ao final de um ciclo de três meses de hiperimunização com estímulos graduais, o título de anticorpos plasmáticos atinge o pico e realiza-se uma sangria terapêutica controlada colhendo-se $6{,}0 \\text{ litros de sangue total}$. Sabendo que o sangue equino é composto por $60\\%$ de plasma e que o processo industrial de purificação enzimática com pepsina e precipitação gera rendimento de $75\\%$ de anticorpos $F(ab')_2$ ativos concentrados a $50 \\text{ mg/mL}$, calcule o volume de plasma colhido e o volume final de soro hiperimune purificado obtido em litros:",
        [
            "Volume de 3,60 litros de plasma bruto equino colhido e volume final de aproximadamente 2,70 litros de solução concentrada de soro hiperimune purificado.",
            "Volume de 6,00 litros de plasma e 4,50 litros de soro.",
            "Volume de 1,80 litro de plasma e 1,35 litro de soro.",
            "Volume de 3,00 litros de plasma e 2,25 litros de soro.",
            "Volume de 4,00 litros de plasma e 3,00 litros de soro."
        ],
        "A",
        r"**Etapa 1: Cálculo do volume de plasma sanguíneo obtido do cavalo.**" + "\n" + r"Volume de sangue total colhido: $6{,}0 \text{ litros}$." + "\n" + r"Fração plasmática de $60\%$ ($0{,}60$):" + "\n" + r"$$V_{\text{plasma}} = 6{,}0 \text{ L} \times 0{,}60 = 3{,}60 \text{ litros de plasma equino}$$",
        r"**Etapa 2: Determinação do volume de soro purificado após beneficiamento.**" + "\n" + r"Rendimento do processamento industrial de $75\%$ ($0{,}75$):" + "\n" + r"$$V_{\text{soro}} = 3{,}60 \text{ L} \times 0{,}75 = 2{,}70 \text{ litros de soro anticrotálico concentrado}$$" + "\n" + r"A partir desse volume de 2,7 litros envasam-se centenas de ampolas padronizadas que neutralizam as neurotoxinas e miotoxinas da cascavel, salvando trabalhadores acidentados no campo."
    ),
    (
        "Em uma população isolada de $10.000 \\text{ habitantes}$, a taxa básica de reprodução de uma variante viral respiratória é $R_0 = 4{,}0$. Pelo teorema da imunidade de rebanho, a fração mínima de indivíduos imunes deve ser $V_c = 1 - \\frac{1}{R_0} = 0{,}75$ ($75\\%$, ou $7.500 \\text{ pessoas}$). Contudo, a vacina disponível possui eficácia biológica de $E = 80\\%$ ($0{,}80$) na prevenção da transmissão viral. Para compensar essa eficácia inferior a 100%, a cobertura vacinal real da população ($C$) deve satisfazer a equação: $C \\times E = V_c \\implies C = \\frac{V_c}{E}$. Calcule a cobertura vacinal real ($C$) que precisa ser atingida e o número de cidadãos que devem receber a vacina:",
        [
            "Cobertura vacinal real requerida de 93,75% (demandando a imunização de 9.375 pessoas para compensar a eficácia de 80% e atingir o escudo de rebanho de 75%).",
            "Cobertura de 75,00% e 7.500 pessoas vacinadas.",
            "Cobertura de 80,00% e 8.000 pessoas vacinadas.",
            "Cobertura de 85,00% e 8.500 pessoas vacinadas.",
            "Cobertura de 100,00% e 10.000 pessoas vacinadas."
        ],
        "A",
        r"**Etapa 1: Equacionamento da cobertura vacinal compensada pela eficácia.**" + "\n" + r"Limiar teórico necessário: $V_c = 0{,}75$." + "\n" + r"Eficácia da vacina: $E = 0{,}80$." + "\n" + r"$$C = \frac{V_c}{E} = \frac{0{,}75}{0{,}80} = 0{,}9375 \implies 93{,}75\%$$",
        r"**Etapa 2: Cálculo da população a ser vacinada.**" + "\n" + r"População total: $10.000 \text{ habitantes}$." + "\n" + r"$$N_{\text{vacinados}} = 10.000 \times 0{,}9375 = 9.375 \text{ pessoas}$$" + "\n" + r"Quando a vacina não impede $100\%$ da transmissão, a cobertura populacional deve ser proporcionalmente mais agressiva para compensar as falhas imunes residuais e garantir a proteção de indivíduos frágeis."
    ),
    (
        "Um estudo de cinética de fagocitose in vitro avaliou macrófagos alveolares humanos incubados com suspensão de bactérias *Streptococcus pneumoniae*. Um macrófago sadio engloba e digere em média $8 \\text{ bactérias por hora}$. Quando a suspensão bacteriana é previamente opsonizada com anticorpos IgG específicos anti-cápsula polissacarídica e frações ativadas do sistema complemento (C3b), a velocidade de ligação e fagocitose do macrófago salta para $48 \\text{ bactérias por hora}$. Calcule a razão de aumento na taxa de clareamento bacteriano conferida pela opsonização humoral e a porcentagem de ganho de eficiência fagocitária:",
        [
            "Aumento de 6,0 vezes na taxa de fagocitose bacteriana, correspondendo a um ganho de 500% na eficiência de destruição do patógeno pelos macrófagos.",
            "Aumento de 4,0 vezes e ganho de 300%.",
            "Aumento de 8,0 vezes e ganho de 700%.",
            "Aumento de 2,0 vezes e ganho de 100%.",
            "Aumento de 10,0 vezes e ganho de 900%."
        ],
        "A",
        r"**Etapa 1: Cálculo da razão de incremento na taxa de fagocitose.**" + "\n" + r"Taxa basal sem opsonização: $T_0 = 8 \text{ bactérias/h}$." + "\n" + r"Taxa com opsonização por anticorpos e complemento: $T_1 = 48 \text{ bactérias/h}$." + "\n" + r"$$\text{Razão} = \frac{T_1}{T_0} = \frac{48}{8} = 6{,}0 \text{ vezes}$$",
        r"**Etapa 2: Determinação do ganho percentual de eficiência.**" + "\n" + r"$$\text{Ganho (\%)} = \frac{48 - 8}{8} \times 100 = \frac{40}{8} \times 100 = 5 \times 100 = 500\%$$" + "\n" + r"Os receptores Fc de macrófagos ligam-se avidamente à porção constante dos anticorpos IgG aderidos à cápsula bacteriana, acelerando exponencialmente a fagocitose e contenção de pneumonias bacterianas."
    ),
    (
        "Durante a fabricação de vacinas recombinantes contra a hepatite B utilizando leveduras geneticamente modificadas (*Saccharomyces cerevisiae*), cada litro de meio de cultura em biorreator produz $40 \\text{ mg de antígeno de superfície HBsAg}$ puro após purificação cromatográfica. Cada dose pediátrica da vacina formulada contém exatamente $10 \\ \mu\\text{g de HBsAg}$ adsorvido em hidróxido de alumínio. Calcule o número de doses pediátricas da vacina contra hepatite B obtidas a partir de um lote industrial processado em um fermentador de $500 \\text{ litros}$ de meio de cultura:",
        [
            "Rendimento industrial de 2.000.000 de doses pediátricas da vacina contra a hepatite B a partir de um único lote de 500 litros de fermentação.",
            "Rendimento de 200.000 doses pediátricas.",
            "Rendimento de 500.000 doses pediátricas.",
            "Rendimento de 20.000.000 de doses pediátricas.",
            "Rendimento de 50.000 doses pediátricas."
        ],
        "A",
        r"**Etapa 1: Determinação da massa total de antígeno purificado gerada no biorreator.**" + "\n" + r"Volume do fermentador: $500 \text{ litros}$." + "\n" + r"Concentração por litro: $40 \text{ mg/L}$." + "\n" + r"$$M_{\text{total}} = 500 \text{ L} \times 40 \text{ mg/L} = 20.000 \text{ mg} = 20 \text{ gramas de HBsAg}$$",
        r"**Etapa 2: Cálculo do número de doses pediátricas unitárias formuladas.**" + "\n" + r"Massa unitária por dose: $10 \ \mu\text{g} = 10 \times 10^{-3} \text{ mg} = 0{,}010 \text{ mg}$." + "\n" + r"$$\text{Doses} = \frac{20.000 \text{ mg}}{0{,}010 \text{ mg/dose}} = 2.000.000 \text{ de doses pediátricas}$$" + "\n" + r"A biotecnologia de recombinação em leveduras viabiliza a produção segura em larga escala de antígenos puros sem contato com sangue humano, erradicando a transmissão de hepatite B infantil."
    ),
    (
        "Em um laboratório de imunologia celular, pesquisadores avaliaram a citotoxicidade de linfócitos T CD8+ específicos sobre células neoplásicas de melanoma marcadas com cromo radioativo. Em uma placa de ensaio com $10.000 \\text{ células tumorais}$, a adição de uma proporção efetora de $5 \\text{ linfócitos CD8+ por célula tumoral}$ ($50.000 \\text{ linfócitos}$) resultou na lise osmótica e apoptose de $8.500 \\text{ células tumorais}$ em 4 horas. Calcule o percentual de citotoxicidade específica obtido e a média de células tumorais aniquiladas por linfócito T ativado:",
        [
            "Citotoxicidade específica de 85,0% e razão média de lise de 0,17 célula tumoral destruída por linfócito CD8+ no ensaio agudo.",
            "Citotoxicidade de 50,0% e razão de 0,50 célula por linfócito.",
            "Citotoxicidade de 99,0% e razão de 1,00 célula por linfócito.",
            "Citotoxicidade de 70,0% e razão de 0,10 célula por linfócito.",
            "Citotoxicidade de 30,0% e razão de 0,05 célula por linfócito."
        ],
        "A",
        r"**Etapa 1: Determinação do percentual de lise citotóxica tumoral.**" + "\n" + r"Total de alvos tumorais: $10.000 \text{ células}$." + "\n" + r"Células destruídas: $8.500$." + "\n" + r"$$\text{Citotoxicidade (\%)} = \frac{8.500}{10.000} \times 100 = 85{,}0\%$$",
        r"**Etapa 2: Cálculo da razão lítica média por efetor imune.**" + "\n" + r"Total de linfócitos T CD8+: $50.000$." + "\n" + r"$$\text{Razão} = \frac{8.500 \text{ alvos lisados}}{50.000 \text{ linfócitos}} = 0{,}17 \text{ célula tumoral por linfócito}$$" + "\n" + r"Esse mecanismo de perforinas e granzimas que induz apoptose em alvos específicos forma a base da imunoterapia contra o câncer e vacinas terapêuticas antitumorais contemporâneas."
    ),
    (
        "Um estudo epidemiológico analisou a história natural de um surto de caxumba em uma escola com $500 \\text{ alunos}$. Inicialmente, $400 \\text{ alunos}$ possuíam esquema vacinal completo com a vacina tríplice viral (duas doses com eficácia de $88\\%$), enquanto $100 \\text{ alunos}$ não eram vacinados (eficácia zero). Uma criança infectada introduziu o vírus na escola durante um festival. Sabendo que a taxa de ataque do vírus da caxumba em indivíduos totalmente suscetíveis desprotegidos é de $60\\%$, calcule o número de infectados esperado entre os 100 alunos não vacinados e entre os 400 alunos vacinados (considerando que $12\\%$ dos vacinados são suscetíveis por falha primária):",
        [
            "Previsão de 60 casos de caxumba entre os 100 alunos não vacinados e de apenas 29 casos entre os 400 alunos vacinados (demonstrando que o grupo sem vacina concentra risco cinco vezes superior).",
            "Previsão de 10 casos no grupo não vacinado e 100 no vacinado.",
            "Previsão de 50 casos no grupo não vacinado e 50 no vacinado.",
            "Previsão de 80 casos no grupo não vacinado e 10 no vacinado.",
            "Previsão de 30 casos no grupo não vacinado e 60 no vacinado."
        ],
        "A",
        r"**Etapa 1: Cálculo de casos esperados no grupo de não vacinados.**" + "\n" + r"População suscetível direta: 100 alunos." + "\n" + r"Taxa de ataque: $60\%$ ($0{,}60$)." + "\n" + r"$$\text{Casos}_{\text{não vacinados}} = 100 \times 0{,}60 = 60 \text{ alunos doentes}$$",
        r"**Etapa 2: Cálculo de casos esperados no grupo de vacinados com falha biológica.**" + "\n" + r"Como a vacina protege $88\%$, a taxa de suscetibilidade residual é de $12\%$ ($0{,}12$):" + "\n" + r"$$\text{Suscetíveis}_{\text{vacinados}} = 400 \times 0{,}12 = 48 \text{ alunos}$$" + "\n" + r"Casos esperados aplicando a taxa de ataque de $60\%$ sobre os suscetíveis residuais:" + "\n" + r"$$\text{Casos}_{\text{vacinados}} = 48 \times 0{,}60 = 28{,}8 \approx 29 \text{ alunos doentes}$$" + "\n" + r"A taxa de ataque nos não vacinados é de $60\%$, enquanto nos vacinados é de apenas $\frac{29}{400} \approx 7{,}25\%$, comprovando o efeito protetor da vacina tríplice viral."
    ),
    (
        "Em um refrigerador especializado de conservação de vacinas em uma Unidade Básica de Saúde, a temperatura interna deve ser rigorosamente mantida entre $+2{,}0^\\circ\\text{C}$ e $+8{,}0^\\circ\\text{C}$. Um termohigrômetro digital de máxima e mínima registra as temperaturas a cada 1 hora. Durante uma queda de energia elétrica na madrugada de sábado, o sistema de baterias sustentou o resfriamento por 6 horas, mas a temperatura subiu linearmente de $+4{,}0^\\circ\\text{C}$ a uma taxa de $+0{,}80^\\circ\\text{C}$ por hora durante as 8 horas seguintes até o restabelecimento da luz. Calcule a temperatura máxima atingida no interior da câmara e determine o tempo decorrido até que o limite superior de segurança (+8,0°C) fosse ultrapassado:",
        [
            "Temperatura máxima atingida de +10,4°C e tempo de 5,0 horas após o início do aquecimento para que o limite crítico de segurança (+8,0°C) fosse violado.",
            "Temperatura máxima de +8,0°C e o limite nunca foi violado.",
            "Temperatura máxima de +12,0°C e tempo de 2,0 horas.",
            "Temperatura máxima de +9,5°C e tempo de 8,0 horas.",
            "Temperatura máxima de +15,0°C e tempo de 1,0 hora."
        ],
        "A",
        r"**Etapa 1: Cálculo da temperatura máxima no final das 8 horas de aquecimento.**" + "\n" + r"Temperatura inicial: $T_0 = +4{,}0^\circ\text{C}$." + "\n" + r"Taxa de aquecimento: $\frac{\Delta T}{\Delta t} = +0{,}80^\circ\text{C/h}$." + "\n" + r"$$T_{\text{máx}} = T_0 + \left(\frac{\Delta T}{\Delta t}\right) \times \Delta t = 4{,}0 + (0{,}80 \times 8) = 4{,}0 + 6{,}4 = +10{,}4^\circ\text{C}$$",
        r"**Etapa 2: Determinação do momento de violação do padrão normativo de segurança (+8,0°C).**" + "\n" + r"Elevação permitida até o limiar: $\Delta T_{\text{limite}} = 8{,}0 - 4{,}0 = 4{,}0^\circ\text{C}$." + "\n" + r"$$t = \frac{4{,}0^\circ\text{C}}{0{,}80^\circ\text{C/h}} = 5{,}0 \text{ horas}$$" + "\n" + r"Como a câmara permaneceu 3 horas acima de $+8{,}0^\circ\text{C}$, o protocolo da Anvisa e do Ministério da Saúde exige a retenção do lote de imunobiológicos para avaliação de termoestabilidade e potencial descarte para evitar doses ineficazes."
    ),
    (
        "Um indivíduo pesando $80 \\text{ kg}$ foi acidentalmente exposto ao vírus da raiva humana após mordedura profunda no rosto provocada por um morcego hematófago infectado. O protocolo de profilaxia antirrábica pós-exposição grave preconiza a infiltração de Soro Antirrábico Humano (SARH) na dose de $20 \\text{ UI por kg de peso corporal}$ no leito da ferida e por via intramuscular profunda, associada a quatro doses da vacina antirrábica celular nos dias 0, 3, 7 e 14. Se o frasco de SARH disponível possui concentração de $150 \\text{ UI/mL}$ em ampolas de $5{,}0 \\text{ mL}$, calcule a dose total necessária em Unidades Internacionais (UI), o volume total em mililitros e o número de frascos a serem requisitados:",
        [
            "Dose total prescrita de 1.600 UI de SARH, volume de aproximadamente 10,67 mL e requisição de 3 frascos multidoses de 5 mL.",
            "Dose de 800 UI, volume de 5,33 mL e requisição de 2 frascos.",
            "Dose de 3.200 UI, volume de 21,33 mL e requisição de 5 frascos.",
            "Dose de 1.600 UI, volume de 20,0 mL e requisição de 4 frascos.",
            "Dose de 500 UI, volume de 3,33 mL e requisição de 1 frasco."
        ],
        "A",
        r"**Etapa 1: Cálculo da dose total prescrita de SARH com base na massa corpórea.**" + "\n" + r"Massa: $80 \text{ kg}$. Posologia: $20 \text{ UI/kg}$." + "\n" + r"$$\text{Dose}_{\text{total}} = 80 \text{ kg} \times 20 \text{ UI/kg} = 1.600 \text{ UI de imunoglobulina antirrábica}$$",
        r"**Etapa 2: Determinação do volume em mL e frascos necessários.**" + "\n" + r"Concentração do imunobiológico: $150 \text{ UI/mL}$." + "\n" + r"$$V = \frac{1.600 \text{ UI}}{150 \text{ UI/mL}} \approx 10{,}67 \text{ mL}$$" + "\n" + r"Como cada frasco contém $5{,}0 \text{ mL}$ ($750 \text{ UI}$):" + "\n" + r"$$\text{Frascos} = \frac{10{,}67 \text{ mL}}{5{,}0 \text{ mL/frasco}} \approx 2{,}13 \implies 3 \text{ frascos}$$" + "\n" + r"Como a raiva tem letalidade de quase 100%, os anticorpos prontos do soro neutralizam o vírus no sítio de inoculação enquanto a vacina estimula a resposta adaptativa a tempo."
    ),
    (
        "Em uma investigação de bioequivalência entre duas plataformas de vacinas contra influenza, mediu-se a concentração sérica de anticorpos neutralizantes da classe IgG aos 30 dias pós-vacinação. A Plataforma A (vírus inativado tradicional) induziu média de $320 \\text{ títulos geométricos}$ (GMT), enquanto a Plataforma B (nanopartícula de hemaglutinina recombinante com adjuvante esqualeno) induziu média de $1.280 \\text{ títulos geométricos}$. Calcule a razão de potência entre as plataformas e a variação logarítmica de títulos em base 2 (número de dobras de diluição ganhas):",
        [
            "Razão de potência de 4,0 vezes superior na Plataforma B em relação à Plataforma A, correspondendo a um ganho de 2 dobras logarítmicas de diluição sorológica protetora.",
            "Razão de 2,0 vezes e ganho de 1 dobra.",
            "Razão de 8,0 vezes e ganho de 3 dobras.",
            "Razão de 10,0 vezes e ganho de 4 dobras.",
            "Razão de 1,5 vez e ganho de 0,5 dobra."
        ],
        "A",
        r"**Etapa 1: Cálculo da razão direta de potência de títulos neutralizantes.**" + "\n" + r"Título da Plataforma A: $GMT_A = 320$." + "\n" + r"Título da Plataforma B: $GMT_B = 1.280$." + "\n" + r"$$\text{Razão} = \frac{GMT_B}{GMT_A} = \frac{1.280}{320} = 4{,}0$$",
        r"**Etapa 2: Determinação do ganho de dobras de diluição em base 2.**" + "\n" + r"Como os ensaios sorológicos operam por diluições sucessivas de fator 2 (1:2, 1:4, 1:8, etc.):" + "\n" + r"$$\Delta \text{Dobras} = \log_2\left(\frac{GMT_B}{GMT_A}\right) = \log_2(4{,}0) = 2 \text{ dobras de diluição}$$" + "\n" + r"O ganho de 2 dobras (quatro vezes mais anticorpos) confere proteção cruzada estendida contra cepas variantes de influenza que sofram deriva antigênica parcial."
    ),
    (
        "Um ensaio de controle de qualidade biológica no laboratório produtor avalia a pureza de um lote de imunoglobulina humana intravenosa (IGIV) colhida de doadores de plasma. Em uma amostra de $100 \\text{ mL}$ de solução a $10\\%$ em massa de proteínas totais ($100 \\text{ mg/mL}$), a espectrometria de massas e eletroforese capilar revelaram que $96\\%$ das proteínas correspondem a IgG monomérica pura, $3\\%$ a dímeros de IgA e $1\\%$ a fragmentos proteicos degradados residuais. Calcule a massa total de anticorpos IgG funcionais presentes no frasco de 100 mL em gramas e determine a razão de conformidade perante a farmacopeia que exige pureza de IgG superior a $95\\%$:",
        [
            "Massa de 9,60 gramas de anticorpos IgG pura no frasco, atingindo 96% de pureza e atendendo plenamente à especificação da farmacopeia (> 95%).",
            "Massa de 5,00 gramas de IgG e pureza de 50%.",
            "Massa de 10,00 gramas de IgG e pureza de 100%.",
            "Massa de 8,00 gramas de IgG e pureza de 80%.",
            "Massa de 0,96 grama de IgG e pureza de 9,6%."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa total de proteínas e fração de IgG monomérica.**" + "\n" + r"Concentração proteica: $100 \text{ mg/mL}$ em $100 \text{ mL} \implies M_{\text{proteínas}} = 100 \times 100 = 10.000 \text{ mg} = 10{,}0 \text{ gramas}$." + "\n" + r"Fração de IgG pura de $96\%$ ($0{,}96$):" + "\n" + r"$$M_{\text{IgG}} = 10{,}0 \text{ g} \times 0{,}96 = 9{,}60 \text{ gramas de IgG pura}$$",
        r"**Etapa 2: Avaliação da conformidade com os padrões farmacopeicos.**" + "\n" + r"Como $96\% > 95\%$, o produto é aprovado para uso em pacientes com imunodeficiências primárias congênitas, fornecendo anticorpos protetores com segurança contra reações anafilactoides decorrentes de impurezas."
    ),
    (
        "Em um município de $120.000 \\text{ habitantes}$, a campanha de imunização contra o papilomavírus humano (HPV) tem como público-alvo $10.000 \\text{ adolescentes de 9 a 14 anos}$ (ambos os sexos). Cada adolescente deve receber duas doses da vacina com intervalo de 6 meses. Sabendo que na primeira dose a adesão foi de $85\\%$ ($8.500 \\text{ adolescentes}$) e que na segunda dose houve um abandono (evasão vacinal) de $20\\%$ dos que tomaram a primeira dose, calcule o número total de adolescentes que completaram o esquema com as duas doses e a taxa de cobertura final de esquema completo em relação à população-alvo de 10.000 jovens:",
        [
            "Total de 6.800 adolescentes com esquema vacinal completo de duas doses, correspondendo a uma taxa de cobertura final de 68,0% do público-alvo.",
            "Total de 8.500 adolescentes e cobertura final de 85,0%.",
            "Total de 5.000 adolescentes e cobertura final de 50,0%.",
            "Total de 7.500 adolescentes e cobertura final de 75,0%.",
            "Total de 4.250 adolescentes e cobertura final de 42,5%."
        ],
        "A",
        r"**Etapa 1: Determinação do número de adolescentes que completaram a 2ª dose.**" + "\n" + r"Adolescentes que tomaram a 1ª dose: $8.500$." + "\n" + r"Com taxa de evasão de $20\%$ ($0{,}20$), a taxa de retorno para a 2ª dose foi de $80\%$ ($0{,}80$):" + "\n" + r"$$N_{\text{esquema completo}} = 8.500 \times 0{,}80 = 6.800 \text{ adolescentes}$$",
        r"**Etapa 2: Cálculo da cobertura vacinal completa perante a população-alvo.**" + "\n" + r"População-alvo: $10.000 \text{ adolescentes}$." + "\n" + r"$$\text{Cobertura (\%)} = \frac{6.800}{10.000} \times 100 = 68{,}0\%$$" + "\n" + r"A perda de adesão entre doses evidencia a necessidade da vacinação nas escolas pelo Programa Saúde na Escola (PSE), garantindo o esquema completo indispensável para a imunização duradoura contra o câncer genital."
    )
]

def gerar_lista():
    caminho_final = "content/fundamental-2/7-ano/ciencias/cap-09-sistema-imune-vacinacao/ebooks/ef07ci10-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Sistema imunitário, mecanismo de ação das vacinas e saúde pública"')
    linhas.append('habilidades: "EF07CI10"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-09-sistema-imune-vacinacao/ebooks/ef07ci10.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["sistema imunológico", "antígenos e anticorpos", "memória imunológica", "vacinas e soros", "imunidade de rebanho", "PNI"]')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Imunologia Celular e Molecular (Abbas et al., 2019); PNI 50 Anos (MS, 2023); Vaccines (Plotkin et al., 2018); Epidemiologia & Saúde (Rouquayrol & Gurgel, 2018)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Sistema Imunitário, Mecanismo de Ação das Vacinas e Saúde Pública (EF07CI10)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI10 | dificuldade: basico | objeto: Sistema imunitário, mecanismo de ação das vacinas e saúde pública -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI10 | dificuldade: intermediario | objeto: Sistema imunitário, mecanismo de ação das vacinas e saúde pública -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(questoes_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI10 | dificuldade: dificil | objeto: Sistema imunitário, mecanismo de ação das vacinas e saúde pública -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- ABBAS, Abul K.; LICHTMAN, Andrew H.; PILLAI, Shiv. Imunologia Celular e Molecular. 9. ed. Rio de Janeiro: Elsevier, 2019.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- BRASIL. Ministério da Saúde. Programa Nacional de Imunizações: 50 Anos de Sucesso. Brasília: Ministério da Saúde, 2023.")
    linhas.append("- PLOTKIN, Stanley A.; ORENSTEIN, Walter A.; OFFIT, Paul A. Vaccines. 7. ed. Philadelphia: Elsevier, 2018.")
    linhas.append("- ROUQUAYROL, Maria Zélia; GURGEL, Marcelo. Epidemiologia & Saúde. 8. ed. Rio de Janeiro: MedBook, 2018.\n")

    conteudo_final = "\n".join(linhas)

    print(f"Básicas: {len(questoes_basicas)}, Intermediárias: {len(questoes_intermediarias)}, Difíceis: {len(questoes_dificeis)}")

    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em {arquivo_temporario}. Total de questões escritas: {len(questoes_basicas) + len(questoes_intermediarias) + len(questoes_dificeis)}")

    cmd = ["python", "validador_educamob.py", arquivo_temporario, caminho_final]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"Validador falhou com código {res.returncode}")

if __name__ == "__main__":
    gerar_lista()

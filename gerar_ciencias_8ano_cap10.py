# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 8º Ano
Capítulo 10: Infecções Sexualmente Transmissíveis (ISTs)
Código BNCC: EF08CI10
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import os
import random
import re
import subprocess

questoes_basicas = [
    (
        "Por que a área da saúde pública e a comunidade científica substituíram a sigla DST (Doença Sexualmente Transmissível) por IST (Infecção Sexualmente Transmissível)?",
        [
            "Porque uma pessoa pode estar infectada por um patógeno e transmiti-lo sem necessariamente apresentar sinais ou sintomas visíveis de doença.",
            "Porque as infecções só atingem pessoas idosas e as doenças atingem apenas crianças.",
            "Porque a palavra 'doença' foi proibida nos dicionários de língua portuguesa.",
            "Porque os vírus deixaram de existir e foram todos substituídos por fungos.",
            "Porque as ISTs só podem ser transmitidas através do contato com a água da chuva."
        ],
        "A",
        "Conceito de IST versus DST: A denominação IST destaca a possibilidade de infecções assintomáticas (como ocorre frequentemente com HPV, clamídia e HIV em fases iniciais), permitindo que o indivíduo transmita o agente sem saber que o porta."
    ),
    (
        "Qual microrganismo patogênico é o agente etiológico responsável pela sífilis?",
        [
            "A bactéria espiroqueta Treponema pallidum.",
            "O protozoário flagelado Giardia lamblia.",
            "O vírus envelopado da gripe Influenza A.",
            "O fungo filamentoso Candida albicans.",
            "O verme nematódeo Ascaris lumbricoides."
        ],
        "A",
        "Agente da sífilis: A sífilis é uma infecção bacteriana sistêmica exclusiva do ser humano causada pela bactéria espiroqueta Treponema pallidum."
    ),
    (
        "Qual é a manifestação clínica característica da sífilis primária no local de inoculação bacteriana?",
        [
            "Uma lesão ulcerada única e indolor de bordas endurecidas chamada cancro duro, que cicatriza espontaneamente mesmo sem tratamento.",
            "Uma mancha verde no couro cabeludo que causa coceira intensa nas costas.",
            "Uma febre súbita de quarenta graus acompanhada de sangramento nasal contínuo.",
            "O crescimento imediato de dentes extras na mandíbula.",
            "A paralisia total dos músculos dos braços durante as refeições."
        ],
        "A",
        "Cancro duro na sífilis primária: Surge no ponto de contato genital cerca de 10 a 90 dias após a infecção; por ser indolor e desaparecer espontaneamente, muitas vezes passa despercebido, embora a bactéria continue se multiplicando no organismo."
    ),
    (
        "Qual é o agente infeccioso causador da gonorreia e qual sintoma agudo é frequentemente observado em homens infectados?",
        [
            "A bactéria Neisseria gonorrhoeae, manifestando-se por dor ou ardor intenso ao urinar e secreção uretral purulenta (amarelada ou esverdeada).",
            "O vírus da catapora, manifestando-se por manchas roxas nas bochechas e perda do olfato.",
            "O protozoário Entamoeba histolytica, manifestando-se por dor de garganta crônica.",
            "A bactéria Clostridium tetani, manifestando-se por espasmos musculares nos dedos do pé.",
            "O fungo Aspergillus, manifestando-se por tosse com sangue e fraqueza nos joelhos."
        ],
        "A",
        "Gonorreia masculina: A Neisseria gonorrhoeae (gonococo) coloniza a mucosa da uretra masculina, desencadeando uretrite exsudativa aguda com queimação miccional e descarga abundante de pus."
    ),
    (
        "Por que as infecções genitais causadas por clamídia (Chlamydia trachomatis) e gonorreia em mulheres são consideradas clinicamente perigosas quando não tratadas precocemente?",
        [
            "Porque são predominantemente assintomáticas e podem ascender para o útero e tubas uterinas, causando Doença Inflamatória Pélvica (DIP), infertilidade e risco de gravidez ectópica.",
            "Porque transformam o sangue da mulher em água pura em menos de vinte e quatro horas.",
            "Porque fazem os ossos dos braços quebrarem espontaneamente durante o sono.",
            "Porque impedem o cérebro de absorver glicose dos alimentos consumidos.",
            "Porque causam a perda imediata de todos os cabelos e unhas da paciente."
        ],
        "A",
        "Doença Inflamatória Pélvica (DIP): A infecção bacteriana ascendente silenciosa gera salpingite e fibrose nas tubas uterinas, ocluindo o lúmen tubário e impedindo a descida do óvulo ou a fertilização normal."
    ),
    (
        "O Papilomavírus Humano (HPV) está associado ao desenvolvimento de verrugas genitais e de determinados tipos de câncer. Qual tipo de câncer tem a esmagadora maioria de seus casos diretamente atribuída à infecção persistente por subtipos oncogênicos de HPV?",
        [
            "Câncer de colo do útero (colo uterino).",
            "Câncer dos ossos das pernas (osteossarcoma).",
            "Câncer de retina nos olhos (retinoblastoma).",
            "Câncer de cartilagem do nariz.",
            "Câncer de medula espinhal lombar."
        ],
        "A",
        "HPV e câncer cervical: Os subtipos oncogênicos de alto risco do HPV (notadamente os tipos 16 e 18) são os principais agentes causadores de lesões precursoras e carcinomas cervicais invasivos."
    ),
    (
        "Qual é a principal medida de prevenção primária disponibilizada gratuitamente pelo SUS para proteger crianças e adolescentes contra os subtipos mais perigosos de HPV?",
        [
            "A vacina quadrivalente contra o HPV, administrada gratuitamente na faixa etária recomendada para meninas e meninos.",
            "A ingestão diária de antibióticos orais fortes durante todo o ano letivo escolar.",
            "O banho diário com sabonete antisséptico contendo álcool a noventa por cento.",
            "O isolamento total em quarentena sem sair de casa durante a adolescência.",
            "A aplicação de pomadas de enxofre em todo o corpo uma vez por semana."
        ],
        "A",
        "Vacinação contra o HPV: A vacina recombinante do SUS induz anticorpos neutralizantes antes do início da exposição sexual, prevenindo condilomas acuminados e neoplasias associadas aos tipos 6, 11, 16 e 18."
    ),
    (
        "Qual é a diferença biológica e clínica fundamental entre estar infectado pelo vírus HIV e ter desenvolvido o quadro de AIDS?",
        [
            "Uma pessoa com HIV possui o vírus no corpo e pode viver anos saudável (assintomática); a AIDS é o estágio avançado em que o vírus destruiu o sistema imunológico, permitindo o surgimento de infecções oportunistas graves.",
            "O HIV é uma bactéria transmitida por alimentos estragados e a AIDS é uma intoxicação causada por remédios.",
            "A AIDS é transmitida apenas pelo ar respirado e o HIV ocorre exclusivamente em animais marinhos.",
            "Ter HIV significa que a pessoa já está curada e a AIDS significa que ela nunca teve o vírus.",
            "Não existe nenhuma diferença médica ou científica, sendo duas palavras para a mesma dor de dente."
        ],
        "A",
        "Diferença entre HIV e AIDS: O HIV (Vírus da Imunodeficiência Humana) ataca linfócitos T CD4+; a AIDS (Síndrome da Imunodeficiência Adquirida) surge quando a imunodepressão severa propicia infecções e neoplasias oportunistas."
    ),
    (
        "Qual é o significado científico da fórmula I=I (Indetectável = Intransmissível) consolidada pela OMS e Ministério da Saúde no contexto do tratamento do HIV?",
        [
            "Uma pessoa que vive com HIV e mantém sua carga viral indetectável no sangue há pelo menos seis meses com a medicação não transmite o vírus por via sexual.",
            "Pessoas indetectáveis não precisam mais se alimentar porque o remédio fornece calorias puras.",
            "O vírus se transformou em uma vitamina essencial que previne o envelhecimento do corpo.",
            "A medicação faz com que o vírus se torne visível a olho nu na superfície da pele.",
            "A pessoa não pode doar sangue nem realizar tarefas de trabalho no computador."
        ],
        "A",
        "Conceito I=I: A terapia antirretroviral (TARV) suprime a replicação do vírus a níveis tão baixos que o torna intransmissível em relações sexuais, transformando a vida de quem vive com HIV e reduzindo o preconceito social."
    ),
    (
        "Qual exame preventivo de rotina é fundamental para o rastreamento precoce de lesões celulares causadas pelo HPV no colo uterino antes que se transformem em câncer?",
        [
            "O exame citopatológico de colo de útero (conhecido popularmente como Papanicolau).",
            "A radiografia dos pulmões e do tórax.",
            "O teste da pisada esportiva e medição do arco do pé.",
            "A ressonância magnética dos dentes caninos.",
            "O exame de audiometria em câmara acústica."
        ],
        "A",
        "Exame de Papanicolau: Coleta células da ectocérvice e endocérvice para detecção de atipias celulares e neoplasias intraepiteliais cervicais (NIC), permitindo tratamento ambulatorial curativo precoce."
    ),
    (
        "O que é a Profilaxia Pós-Exposição (PEP) e em qual período máximo ela deve ser iniciada após uma situação de risco de transmissão do HIV?",
        [
            "Uso de medicamentos antirretrovirais por 28 dias após uma situação de risco (como sexo desprotegido ou violência sexual), devendo ser iniciada em até 72 horas (idealmente nas primeiras 2 horas).",
            "Uma cirurgia de remoção da pele genital realizada em até trinta dias após o ato sexual.",
            "A ingestão de dez comprimidos de vitamina C em até um ano após o contato íntimo.",
            "Um teste de urina realizado exclusivamente cinco anos após a relação desprotegida.",
            "Uma vacina definitiva que cura qualquer infecção viral em menos de dez minutos."
        ],
        "A",
        "PEP no SUS: Intervenção biomédica emergencial com antirretrovirais que impede que o HIV se replique e se estabeleça no organismo do indivíduo exposto; sua eficácia é tempo-dependente (máximo 72h)."
    ),
    (
        "O que é a Profilaxia Pré-Exposição (PrEP) disponibilizada pelo SUS para prevenção da infecção pelo HIV?",
        [
            "O uso programado e contínuo (ou sob demanda) de medicamentos antirretrovirais por pessoas não infectadas que possuem risco aumentado de contrair o vírus, impedindo que o HIV se instale no corpo caso ocorra exposição.",
            "Uma injeção de quimioterapia administrada em pessoas que já possuem o vírus da gripe.",
            "O isolamento compulsório de indivíduos em hospitais psiquiátricos por tempo indeterminado.",
            "Um medicamento natural à base de casca de árvore que substitui o uso de sabonetes.",
            "Um colírio que previne a infecção por vírus transmitidos pela poeira das cidades."
        ],
        "A",
        "PrEP no SUS: Tecnologia biomédica profilática que consiste na combinação de tenofovir + entricitabina; confere proteção superior a 99% contra aquisição do HIV por via sexual quando tomada com adesão correta."
    ),
    (
        "Como a sífilis congênita é transmitida e como ela pode ser evitada?",
        [
            "É transmitida da gestante não tratada para o feto através da placenta durante a gravidez; pode ser evitada com o diagnóstico precoce e tratamento adequado da mãe com penicilina durante o pré-natal.",
            "É transmitida pelo leite de vaca pasteurizado consumido pela criança após os dois anos de idade.",
            "É transmitida pelo contato com brinquedos de plástico na creche e evitada com água fervida.",
            "É transmitida por picada de pernilongo e evitada com o uso de repelentes de insetos.",
            "É uma condição genética herdada que não tem nenhuma relação com bactérias ou pré-natal."
        ],
        "A",
        "Prevenção da sífilis congênita: A testagem rápida de sífilis no 1º trimestre, início do 3º trimestre e no parto garante que gestantes infectadas sejam tratadas com penicilina benzatina, curando a mãe e prevenindo abortos, natimortos ou malformações graves."
    ),
    (
        "Qual das seguintes práticas NÃO transmite o vírus HIV, constituindo um mito comum que deve ser combatido para erradicar o preconceito?",
        [
            "Abraçar, beijar no rosto, apertar a mão, compartilhar copos, talheres ou sentar no mesmo vaso sanitário.",
            "Relação sexual vaginal, anal ou oral sem preservativo com pessoa com carga viral detectável.",
            "Compartilhamento de agulhas e seringas contaminadas no uso de drogas injetáveis.",
            "Transfusão de sangue infectado não testado.",
            "Transmissão vertical da mãe para o bebê durante o parto ou pela amamentação sem tratamento profilático."
        ],
        "A",
        "Vias de não transmissão do HIV: O HIV não sobrevive fora do corpo e não é transmitido por saliva, suor, lágrimas, tosse, contato social comum ou fômites; o estigma e a discriminação nascem da desinformação científica."
    ),
    (
        "Qual é o principal meio de proteção contra a transmissão de ISTs transmitidas por fluidos e contato mucoso durante as relações sexuais?",
        [
            "O uso correto e consistente de preservativos masculinos ou femininos em todas as relações sexuais.",
            "O consumo de suplementos vitamínicos de zinco e magnésio após o jantar.",
            "A ingestão diária de dois litros de água com limão espremido pela manhã.",
            "A prática de exercícios físicos de corrida de velocidade antes do ato sexual.",
            "O uso de roupas de algodão branco durante o período diurno."
        ],
        "A",
        "Barreira dos preservativos: O látex ou poliuretano impermeabiliza a troca de secreções uretrais e vaginais, impedindo o trânsito de patógenos microscópicos entre os parceiros."
    ),
    (
        "Qual é o tratamento padrão-ouro, eficaz e disponibilizado gratuitamente pelo SUS para a cura da sífilis em qualquer de suas fases?",
        [
            "Injeções intramusculares do antibiótico Penicilina Benzatina na dosagem correta conforme o estágio clínico.",
            "Ingestão de chá de camomila morno com açúcar mascavo durante sete dias consecutivos.",
            "Tratamento cirúrgico de remoção dos rins e do estômago.",
            "Aplicação de pomadas hidratantes sobre a pele dos braços e das pernas.",
            "Sessões de acupuntura nas orelhas para restaurar a circulação de energia corporal."
        ],
        "A",
        "Tratamento da sífilis com penicilina: O Treponema pallidum permanece altamente sensível à penicilina benzatina, que é o único fármaco com eficácia comprovada para curar a infecção e atravessar a barreira placentária na gestação."
    ),
    (
        "Qual IST de etiologia viral pode causar pequenas vesículas dolorosas agrupadas que se rompem formando úlceras superficiais na região genital, tendendo a recidivar periodicamente?",
        [
            "Herpes genital (vírus Herpes simplex - HSV).",
            "Cólera (bactéria Vibrio cholerae).",
            "Tétano (bactéria Clostridium tetani).",
            "Febre amarela (arbovírus da família Flaviviridae).",
            "Dengue (vírus transmitido por mosquitos Aedes aegypti)."
        ],
        "A",
        "Herpes genital: Causado principalmente pelo HSV-2 (e também HSV-1), o vírus permanece latente nos gânglios sensitivos sacrais da medula espinhal, reativando-se em episódios de baixa imunidade, estresse ou febre."
    ),
    (
        "O que é a 'janela imunológica' no diagnóstico laboratorial do HIV e de outras ISTs?",
        [
            "O intervalo de tempo entre o contato com o patógeno e a produção de anticorpos pelo organismo em quantidade suficiente para ser detectada pelos exames laboratoriais.",
            "O horário do dia em que o paciente deve obrigatoriamente abrir as janelas de seu quarto para ventilar.",
            "O tempo em que a pessoa permanece imune a todas as doenças conhecidas após contrair uma infecção.",
            "A data de vencimento dos tubos de plástico utilizados para colher amostras de sangue.",
            "O período de cinco minutos em que o paciente deve permanecer em repouso antes de medir a pressão."
        ],
        "A",
        "Janela imunológica: Se o teste for realizado antes desse intervalo (que nos testes rápidos de 4ª geração é de cerca de 15 a 30 dias), o resultado pode ser falsamente negativo, necessitando de retestagem após 30 dias."
    ),
    (
        "Como a Hepatite B pode ser transmitida e qual é a melhor forma de prevenção disponível para toda a população brasileira?",
        [
            "É transmitida por vias sexuais, sangue e de mãe para filho no parto; a melhor prevenção é a vacina contra a Hepatite B, disponível gratuitamente no calendário básico de vacinação do SUS.",
            "É transmitida pela poeira do ar e evitada com o uso de protetor solar com fator trinta.",
            "É transmitida pelo consumo de chocolate e evitada bebendo suco de maracujá gelado.",
            "É transmitida por ondas de rádio de telefonia celular e evitada desligando os aparelhos à noite.",
            "É uma intoxicação bacteriana da pele que se cura lavando as mãos com vinagre branco."
        ],
        "A",
        "Hepatite B e vacinação: O HBV é um vírus altamente infeccioso transmitido por contato sexual desprotegido e sangue; a vacina em 3 doses confere imunidade duradoura superior a 95% e previne cirrose hepática e hepatocarcinoma."
    ),
    (
        "No Sistema Único de Saúde (SUS), qual serviço especializado e gratuito oferece acolhimento, orientação, testagem rápida e distribuição de insumos para prevenção de ISTs?",
        [
            "Centro de Testagem e Aconselhamento (CTA) e Unidades Básicas de Saúde (UBS).",
            "Delegacias de polícia civil e batalhões de corpo de bombeiros.",
            "Agências bancárias federais e postos de pedágio de rodovias.",
            "Lojas de material de construção e oficinas mecânicas de automóveis.",
            "Tribunais de justiça militar e cartórios de registro civil de imóveis."
        ],
        "A",
        "Rede de atenção do SUS: Os CTAs e as UBS oferecem testagem rápida e sigilosa para HIV, sífilis e hepatites B e C (com resultado em cerca de 30 minutos), aconselhamento humanizado e fornecimento de preservativos e profilaxias."
    )
]

questoes_intermediarias = [
    (
        "Durante a evolução clínica da sífilis não tratada, manifestações dermatológicas exuberantes (como roséolas sifilíticas nas palmas das mãos e solas dos pés) e micropoliadenopatia generalizada marcam uma fase específica da doença. Qual é essa fase e qual é o seu mecanismo fisiopatológico?",
        [
            "Sífilis secundária, decorrente da disseminação hematogênica e linfática sistêmica do Treponema pallidum por todos os tecidos do corpo humano.",
            "Sífilis primária, decorrente da infecção localizada nos folículos capilares da face.",
            "Sífilis terciária, decorrente da destruição exclusiva dos neurônios do córtex motor.",
            "Sífilis congênita tardia, decorrente da ingestão de água contaminada na fase adulta.",
            "Fase de cura espontânea, indicando que a bactéria foi totalmente destruída pela saliva."
        ],
        "A",
        "Fisiopatologia da sífilis secundária: Ocorre entre 6 semanas e 6 meses após a cicatrização do cancro duro primário; os treponemas multiplicam-se nos capilares e na derme, provocando exantema maculopapular descamativo palmo-plantar e placas mucosas altamente contagiosas."
    ),
    (
        "A Doença Inflamatória Pélvica (DIP) é uma síndrome clínica grave resultante da ascensão de patógenos do trato genital inferior para o útero, tubas uterinas e ovários. Qual complicação anatômica tardia pode resultar em dor pélvica crônica e infertilidade mecânica em mulheres que tiveram DIP?",
        [
            "Salpingite crônica com formação de sinéquias, hidrossalpinge e aderências cicatriciais fibrosas na pelve (como as aderências peri-hepáticas da Síndrome de Fitz-Hugh-Curtis).",
            "Proliferação de placas de gordura calcificada no interior da bexiga urinária.",
            "Crescimento de tecido ósseo no interior dos grandes lábios vaginais.",
            "Atrofia completa das costelas inferiores que comprimem os pulmões.",
            "Destruição do pâncreas por enzimas digestivas secretadas pela mucosa uterina."
        ],
        "A",
        "Complicações sequelares da DIP: O processo inflamatório purulento danifica o epitélio ciliar das tubas e induz fibrose cicatricial com pontes aderenciais (síndrome de Fitz-Hugh-Curtis e aderências tubo-ovarianas), bloqueando o trânsito do ovócito e gerando dor pélvica intratável."
    ),
    (
        "O conceito moderno de 'Prevenção Combinada' contra o HIV e outras ISTs, estruturado pelo Ministério da Saúde e UNAIDS, baseia-se na Mandala da Prevenção. O que compõe as três dimensões integradas dessa abordagem profilática?",
        [
            "Intervenções biomédicas (como vacinas, PrEP, PEP e tratamento como prevenção), intervenções comportamentais (uso de preservativos, testagem regular e redução de danos) e intervenções estruturais (combate ao preconceito, direitos humanos e ampliação do acesso à saúde).",
            "Uso simultâneo de cinco marcas de preservativos, jejum alimentar de 48 horas e orações diárias.",
            "Isolamento físico em cidades fechadas, vacinação anual contra a raiva e cirurgia de laqueadura obrigatória.",
            "Ingestão diária de três tipos de antibióticos por via oral, sem necessidade de preservativos.",
            "Substituição de todas as relações interpessoais por conversas exclusivas por aplicativos de celular."
        ],
        "A",
        "Mandala da Prevenção Combinada: Supera o foco exclusivo no preservativo ao articular medidas biomédicas de alta tecnologia (PrEP/PEP/TARV), escolhas e informações comportamentais e enfrentamento das vulnerabilidades sociais e estigma (barreiras estruturais)."
    ),
    (
        "Os testes rápidos (TR) para HIV, sífilis e hepatites virais baseiam-se em princípios imunocromatográficos. Como funciona o princípio técnico básico do teste rápido de fluxo lateral para detecção de anticorpos contra o HIV?",
        [
            "Uma gota de sangue total (ou fluido oral) migra por capilaridade em uma fita de nitrocelulose contendo antígenos virais fixados; se o sangue contiver anticorpos específicos contra o vírus, eles se ligam aos antígenos gerando uma banda colorida visível de reação positiva.",
            "O sangue do paciente é colocado em um forno micro-ondas hospitalar para que o vírus seja carbonizado e pesado em balança analítica.",
            "O teste analisa a cor dos glóbulos brancos através de um telescópio óptico acoplado ao microscópio eletrônico.",
            "Uma corrente elétrica de alta voltagem atravessa a gota de sangue medindo a quantidade de ferro nos anticorpos.",
            "O sangue é misturado com ácido muriático para dissolver todos os vírus existentes em cinco segundos."
        ],
        "A",
        "Imunocromatografia de fluxo lateral: O conjugado de antígenos do HIV adsorvidos em partículas de ouro coloidal liga-se aos anticorpos anti-HIV da amostra, formando um imunocomplexo que é capturado na linha de teste (T), evidenciando a presença de anticorpos reagentes em 15 a 30 minutos."
    ),
    (
        "O HPV dos tipos 16 e 18 expressa duas oncoproteínas virais essenciais que interferem no ciclo celular humano e desencadeiam a transformação maligna das células epiteliais cervicais. Quais são essas oncoproteínas e quais genes supressores de tumor humanos elas inativam?",
        [
            "As proteínas virais E6 e E7, que inativam, respectivamente, os supressores tumorais humanos p53 (levando à apoptose defeituosa) e pRb (proteína do retinoblastoma, liberando o fator E2F e promovendo proliferação celular descontrolada).",
            "As enzimas amilase e lipase, que quebram as reservas de gordura e amido do núcleo celular.",
            "As proteínas hemoglobina e mioglobina, que esgotam as reservas de oxigênio do colo uterino.",
            "Os hormônios insulina e glucagon, que alteram a concentração de glicose nas células musculares da pelve.",
            "As moléculas de queratina e elastina, que endurecem as artérias do útero tornando-as quebradiças."
        ],
        "A",
        "Oncogênese induzida por HPV de alto risco: A oncoproteína E6 liga-se à ubiquitina-ligase E6AP promovendo degradação proteassômica de p53; a oncoproteína E7 liga-se a pRb fosforilada, liberando fatores E2F que impulsionam a célula na fase S do ciclo sem checagem de danos no DNA."
    ),
    (
        "Na infecção pelo HIV, a destruição progressiva de qual linhagem celular específica do sistema imunológico humano leva ao colapso da imunidade mediada por células e ao diagnóstico de AIDS?",
        [
            "Linfócitos T auxiliares que expressam a molécula de superfície CD4 (células T CD4+).",
            "Hemácias anucleadas responsáveis pelo transporte de gás oxigênio no sangue.",
            "Plaquetas sanguíneas envolvidas na coagulação primária dos vasos.",
            "Células epiteliais queratinizadas da epiderme externa das mãos.",
            "Neurônios motores da medula espinhal envolvidos na contração das pernas."
        ],
        "A",
        "Tropismo e depleção de linfócitos CD4+: A glicoproteína gp120 do envelope do HIV liga-se ao receptor CD4 e aos correceptores CCR5 ou CXCR4 na membrana do linfócito T auxiliar; a replicação viral crônica causa lise celular direta, sincícios e apoptose imune, esgotando a coordenação imunitária adaptativa."
    ),
    (
        "A sífilis terciária é uma manifestação tardia e destrutiva que pode surgir de 2 a 30 anos após a infecção primária não tratada. Qual das seguintes alterações representa uma complicação cardiovascular ou neurológica clássica da sífilis terciária?",
        [
            "Aneurisma sacular da aorta ascendente por aortite sifilítica (com destruição da camada média) e tabes dorsalis (desmielinização dos cordões posteriores da medula espinhal gerando ataxia e perda de propriocepção).",
            "Fratura espontânea de todas as vértebras cervicais decorrente de acúmulo de cálcio nas amígdalas.",
            "Proliferação de bactérias dentro dos olhos que devoram o cristalino em menos de quarenta e oito horas.",
            "Hipertrofia das cartilagens das orelhas fazendo-as crescer indefinidamente.",
            "Paralisia permanente dos dentes incisivos impedindo a mastigação de alimentos sólidos."
        ],
        "A",
        "Neurossífilis e sífilis cardiovascular: O Treponema pallidum invade a vasa vasorum da aorta torácica causando endarterite obliterante e necrose medial (aneurisma aórtico); no sistema nervoso central, ataca meninges, córtex (paralisia geral progressiva) e cordões posteriores medulares (tabes dorsalis)."
    ),
    (
        "O tratamento da gonorreia enfrenta atualmente um dos maiores desafios de saúde pública global devido à crescente resistência antimicrobiana da Neisseria gonorrhoeae. Qual é a estratégia terapêutica preconizada pelos protocolos do Ministério da Saúde para o tratamento da uretrite gonocócica não complicada?",
        [
            "Terapia combinada empírica com uma dose de ceftriaxona intramuscular associada a um macrolídeo oral (como azitromicina), cobrindo simultaneamente o gonococo e uma provável coinfecção por Chlamydia trachomatis.",
            "Prescrição isolada de penicilina oral em pastilhas mastigáveis por três meses.",
            "Tratamento cirúrgico com cauterização a laser de toda a extensão da uretra masculina.",
            "Uso exclusivo de xaropes expectorantes e repouso absoluto na cama por trinta dias.",
            "Aplicação de compressas de água com sal na virilha sem uso de nenhum antibiótico."
        ],
        "A",
        "Tratamento duplo da uretrite infecciosa: Diante das taxas alarmantes de resistência bacteriana a quinolonas e penicilinas, adota-se ceftriaxona (cefalosporina de 3ª geração); a cobertura com azitromicina trata a coinfecção concomitante por Chlamydia trachomatis (presente em 30-50% dos casos)."
    ),
    (
        "A transmissão vertical do HIV de mãe para filho pode ocorrer durante a gestação, no momento do parto ou durante a amamentação. Qual conduta clínica e de alimentação infantil é recomendada no Brasil para mães que vivem com HIV a fim de zerar o risco de transmissão pós-parto?",
        [
            "A amamentação cruzada ou biológica é contraindicada, devendo a mãe receber inibidores de lactação e a criança ser alimentada exclusivamente com fórmula láctea infantil fornecida gratuitamente pelo SUS.",
            "A mãe deve amamentar exclusivamente ao peito durante os primeiros dois anos sem nenhuma restrição.",
            "O bebê deve ser alimentado apenas com água de coco natural sem consumir nenhum leite.",
            "A criança deve receber transfusões de sangue diárias para neutralizar o leite materno.",
            "O leite materno deve ser fervido no micro-ondas e reintroduzido na mama por injeção."
        ],
        "A",
        "Contraindicação formal de amamentação no HIV: No Brasil e países desenvolvidos, o vírus é transmitido pelo leite materno; assim, a amamentação é proscrita, cabendo ao SUS fornecer fórmula infantil até pelo menos os 6 meses (ou mais), enquanto o recém-nascido recebe xarope profilático de zidovudina (AZT)."
    ),
    (
        "O teste não treponêmico VDRL (Venereal Disease Research Laboratory) e os testes treponêmicos (como FTA-ABS e Teste Rápido) são complementares na investigação diagnóstica da sífilis. Qual é a utilidade específica do exame de VDRL no manejo clínico do paciente após o tratamento com penicilina?",
        [
            "Monitorar a resposta terapêutica e a cura através da queda progressiva dos títulos séricos (por exemplo, de 1:64 para 1:4 ou menos), enquanto os testes treponêmicos geralmente permanecem positivos para o resto da vida (cicatriz sorológica).",
            "Medir a quantidade de cálcio presente nos ossos das mãos após a cicatrização do cancro.",
            "Identificar se o paciente possui anemia ferropriva ou deficiência de vitamina D no organismo.",
            "Descobrir se o indivíduo é imune a todas as espécies de bactérias marinhas.",
            "Substituir a necessidade de colher amostras de sangue por meio de exame da saliva."
        ],
        "A",
        "Monitoramento sorológico do VDRL: Anticorpos anticardiolipina (não treponêmicos) titulam a atividade da doença; uma queda de pelo menos 2 titulações (ou 4 vezes, ex: de 1:32 para 1:8) em 6 a 12 meses atesta sucesso terapêutico; já os testes treponêmicos formam cicatriz imunológica duradoura."
    ),
    (
        "O Linfogranuloma Venéreo (LGV) é uma IST de distribuição global causada por cepas invasivas de uma bactéria comum. Qual é o agente causador e qual quadro clínico clássico caracteriza o segundo estágio do LGV?",
        [
            "Sorotipos L1, L2 e L3 de Chlamydia trachomatis, manifestando-se no segundo estágio por linfadenite inguinal dolorosa unilateral com bubão volumoso que pode fistulizar por múltiplos orifícios (sinal do bueiro).",
            "Vírus da raiva humana, manifestando-se por inflamação dos músculos das costas e convulsões.",
            "Bactéria Escherichia coli, manifestando-se por diarreia com sangue e vômitos verdes contínuos.",
            "Protozoário Trichomonas vaginalis, manifestando-se por queda de dentes e cegueira temporária.",
            "Fungo Histoplasma capsulatum, manifestando-se por manchas escuras na sola dos pés sem dor."
        ],
        "A",
        "Etiologia e clínica do LGV: As cepas invasivas L1-L3 de C. trachomatis penetram a barreira epitelial e invadem os vasos linfáticos regionais, produzindo adenopatia inguinal inflamatória coalescente (bubão) que amolece e drena secreção purulenta por fístulas cutâneas múltiplas."
    ),
    (
        "A tricomoníase é uma infecção sexualmente transmissível causada pelo protozoário flagelado Trichomonas vaginalis. Quais são os sinais e sintomas característicos da vulvovaginite por tricomoníase no exame ginecológico?",
        [
            "Corrimento vaginal abundante, amarelo-esverdeado, bolhoso e com odor fétido, associado a prurido vulvar intenso, disúria e colo uterino com aspecto de morango (colpite em framboesa).",
            "Descamação seca e indolor da pele das orelhas sem alteração do muco vaginal.",
            "Presença de sangramento contínuo pelos olhos e queda das unhas dos pés.",
            "Crescimento de pelos grossos no interior da bexiga urinária.",
            "Ausência total de secreção com endurecimento ósseo das paredes vaginais."
        ],
        "A",
        "Quadro clínico da tricomoníase: O protozoário flagelado coloniza o epitélio escamoso genital, causando resposta neutrofílica intensa que gera corrimento espumoso/bolhoso, hiperemia microvesicular e petéquias no colo ('colo em framboesa' ou em morango)."
    ),
    (
        "A infecção crônica pelo vírus da Hepatite C (HCV) pode ser transmitida por via sexual e pelo contato com sangue contaminado. Qual é o principal desfecho a longo prazo da infecção crônica por HCV quando não diagnosticada e tratada precocemente?",
        [
            "Desenvolvimento silencioso de cirrose hepática progressiva com insuficiência de síntese do fígado e carcinoma hepatocelular (câncer primário de fígado).",
            "Destruição imediata dos dentes caninos com inflamação das glândulas salivares.",
            "Formação de pedras de chumbo no interior das artérias coronárias do coração.",
            "Crescimento excessivo de cartilagem nas pálpebras dos olhos provocando cegueira noturna.",
            "Perda total da sensibilidade térmica da pele dos pés em menos de cinco minutos."
        ],
        "A",
        "História natural da Hepatite C crônica: Cerca de 70% a 85% dos infectados cronificam a infecção pelo HCV; a resposta inflamatória crônica ao longo de 20 a 30 anos gera fibrose tecidual progressiva, culminando em cirrose hepática descompensada e alto risco de hepatocarcinoma."
    ),
    (
        "Qual é o impacto clínico da infecção persistente pelos tipos de HPV de baixo risco oncogênico (subtipos 6 e 11) no trato anogenital masculino e feminino?",
        [
            "Desenvolvimento de condilomas acuminados (verrugas genitais benignas com aspecto de couve-flor ou crista de galo) na vulva, pênis, ânus e períneo, sem evolução para lesões malignas invasivas.",
            "Necrose isquêmica e gangrena total dos órgãos genitais externos em menos de 24 horas.",
            "Metástase acelerada para o tecido ósseo das pernas provocando fraturas.",
            "Transformação do tecido muscular da bexiga em cartilagem dura não elástica.",
            "Inibição permanente da produção de saliva pelas glândulas parótidas."
        ],
        "A",
        "Subtipos 6 e 11 de baixo risco: Ao contrário dos tipos 16 e 18, os subtipos 6 e 11 não integram rotineiramente seu DNA ao genoma celular do hospedeiro nem desregulam severamente p53 e pRb; causam hiperplasia epitelial benigna exuberante (verrugas condilomatosas) de alto impacto estético e psicossocial."
    ),
    (
        "Por que pessoas com ISTs ulcerativas ativas (como sífilis primária com cancro duro ou herpes genital ativo) apresentam risco consideravelmente maior de contrair ou transmitir o vírus HIV durante uma relação sexual desprotegida?",
        [
            "Porque a presença de úlceras rompe a integridade da barreira epitelial e recruta intensa infiltração de linfócitos T CD4+ ativados e macrófagos para a lesão, fornecendo alvos celulares diretos e porta de entrada vascular para o HIV.",
            "Porque as úlceras produzem enzimas que aceleram a velocidade dos espermatozoides até dez vezes.",
            "Porque a bactéria da sífilis se funde com o vírus HIV criando uma nova espécie de fungo contagioso.",
            "Porque o herpes transforma os glóbulos brancos em moléculas de gordura que dissolvem o sangue.",
            "Porque as feridas emitem calor que atrai os vírus presentes na atmosfera das cidades."
        ],
        "A",
        "Cofator biológico de transmissão do HIV: A descontinuidade da mucosa combinada ao influxo maciço de células com receptores CD4/CCR5 recrutadas pelo processo inflamatório local multiplica a suscetibilidade à infecção pelo HIV em até 3 a 5 vezes por ato desprotegido."
    ),
    (
        "Em relação à PrEP (Profilaxia Pré-Exposição) para o HIV, qual rotina de acompanhamento clínico-laboratorial deve ser rigorosamente realizada a cada 3 meses nos serviços de saúde?",
        [
            "Realização obrigatória de testes rápidos anti-HIV (para confirmar que o usuário permanece não infectado), além de avaliação periódica da função renal (creatinina/clearance) e testagem para outras ISTs e hepatites virais.",
            "Exame de radiografia de todos os dentes da boca e contagem de plaquetas na medula óssea.",
            "Teste de corrida em esteira ergométrica e análise do suor da testa.",
            "Biópsia cirúrgica do fígado e lavagem estomacal completa com água estéril.",
            "Avaliação da espessura dos ossos do quadril através de punção com agulha grossa."
        ],
        "A",
        "Protocolo clínico de monitoramento da PrEP: É indispensável atestar soronegatividade para HIV antes de cada dispensação de antirretrovirais (evitando seleção de cepas resistentes caso o paciente tenha adquirido o vírus durante pausas na medicação) e monitorar a nefrotoxicidade tubular renal do tenofovir."
    ),
    (
        "O cancro mole (cancróide) é uma IST bacteriana que precisa ser diferenciada da sífilis primária na rotina médica. Qual é o agente etiológico do cancro mole e quais características diferenciam sua lesão do cancro duro da sífilis?",
        [
            "Causado pela bactéria Haemophilus ducreyi; suas lesões são múltiplas, com base purulenta e bordas irregulares, sendo extremamente dolorosas ao toque (diferente da lesão única e indolor da sífilis primária).",
            "Causado pelo vírus da rubéola; suas lesões são manchas secas e sem dor localizadas apenas nos cotovelos.",
            "Causado pelo bacilo de Koch; manifesta-se por tosse noturna com sangue sem nenhum sintoma genital.",
            "Causado pelo fungo Candida; caracteriza-se por placas de cera dura localizadas nas unhas das mãos.",
            "Causado por protozoários da malária; manifesta-se por febre diária sem nenhuma ferida ou alteração na pele."
        ],
        "A",
        "Diagnóstico diferencial entre cancro mole e cancro duro: O cancroide (Haemophilus ducreyi) apresenta lesões genitais múltiplas, rasas, com fundo amarelado necrosado e dor lancinante espontânea e à palpação, frequentemente acompanhadas de adenite inguinal fistulizante por orifício único."
    ),
    (
        "O que estabelece a legislação brasileira e os tratados bioéticos internacionais sobre o dever de sigilo do médico ou profissional de saúde em relação ao diagnóstico de IST ou HIV de um paciente adolescente?",
        [
            "O profissional de saúde deve manter o sigilo absoluto da consulta e dos resultados de exames, não podendo revelar as informações aos responsáveis legais sem a concordância do jovem, salvo se houver incapacidade de juízo ou risco iminente de morte.",
            "O médico é legalmente obrigado a convocar os pais e parentes do paciente em praça pública para anunciar o diagnóstico.",
            "O resultado do exame deve ser fixado na entrada da escola do jovem para que todos os colegas tomem conhecimento.",
            "O profissional deve encaminhar uma cópia do exame para a polícia militar registrar um boletim de ocorrência compulsório.",
            "O adolescente perde imediatamente todos os seus direitos constitucionais e deve ser afastado da sociedade."
        ],
        "A",
        "Garantia de sigilo médico ao adolescente: O Código de Ética Médica e o Estatuto da Criança e do Adolescente resguardam o direito à intimidade e à confidencialidade das informações em saúde; violar o sigilo afasta os adolescentes dos serviços preventivos, agravando o risco sanitário e violando direitos humanos."
    ),
    (
        "A infecção congênita por citomegalovírus (CMV), embora frequentemente transmitida por fluidos corporais em contatos estreitos, também possui transmissão sexual relevante. Qual é a principal complicação neurossensorial crônica em recém-nascidos que contraíram CMV congênito?",
        [
            "Perda auditiva neurossensorial progressiva (surdez congênita), microcefalia e coriorretinite com deficiência visual.",
            "Crescimento acelerado dos dentes de leite que perfuram a língua durante o nascimento.",
            "Fratura de ossos longos causada por perda instantânea de hemácias no cordão umbilical.",
            "Perda da capacidade de transpirar água pelos poros das mãos e dos pés.",
            "Desenvolvimento de asas cartilaginosas nas costas do bebê logo após o parto."
        ],
        "A",
        "Sequelas da infecção congênita por CMV: O citomegalovírus humano (herpesvírus) é a principal causa infecciosa congênita não genética de perda auditiva neurossensorial em crianças, além de ocasionar calcificações periventriculares encefálicas e retardo no desenvolvimento neuropsicomotor."
    ),
    (
        "Como a erradicação do estigma social e da discriminação contra populações historicamente marginalizadas (como pessoas LGBTQIA+, trabalhadores do sexo e pessoas usuárias de drogas) atua diretamente como fator eficaz de controle epidemiológico das ISTs?",
        [
            "Ambientes livres de preconceito e discriminação encorajam as pessoas a buscar informações preventivas, retirar preservativos, realizar testagem regular precoce e manter a adesão contínua aos tratamentos de saúde sem medo de julgamentos morais.",
            "O estigma faz com que os vírus se multipliquem cem vezes mais rápido dentro do organismo humano.",
            "A discriminação social é recomendada pela OMS como método eficaz de quarentena preventiva nas cidades.",
            "Pessoas que sofrem preconceito se tornam biologicamente imunes a todas as bactérias infecciosas.",
            "A igualdade social elimina automaticamente a necessidade de produzir vacinas e medicamentos antibióticos."
        ],
        "A",
        "Determinação social da saúde e controle de epidemias: O medo de estigmatização, julgamento ou violência gera barreiras institucionais que afastam indivíduos vulnerabilizados dos serviços de saúde; acolhimento integral e garantia de direitos constituem intervenções estruturais vitais para o controle sanitário das ISTs."
    )
]

questoes_dificeis = [
    (
        "O ciclo replicativo do Vírus da Imunodeficiência Humana (HIV-1) envolve etapas enzimáticas de precisão molecular que representam alvos farmacológicos estratégicos para a Terapia Antirretroviral (TARV). Desde a fixação da partícula viral na membrana do linfócito T CD4+ até a liberação e maturação de novos vírions infectantes, qual é a sequência cronológica rigorosa das ações das três enzimas virais clássicas do HIV?",
        [
            "A Transcriptase Reversa sintetiza uma fita dupla de DNA proviral a partir do genoma viral de RNA; a Integrase catalisa a inserção do DNA proviral no genoma cromossômico da célula hospedeira; por fim, a Protease cliva poliproteínas estruturais precursoras durante e após o brotamento, permitindo a maturação estrutural do vírion infectante.",
            "A Protease quebra o DNA celular para permitir a entrada do vírus; a Integrase sintetiza proteínas de envelope a partir de lipídios da membrana; a Transcriptase Reversa reconstrói as mitocôndrias da célula infectada.",
            "A Integrase digere o núcleo do linfócito; a Protease quebra a glicose do citoplasma para gerar ATP; a Transcriptase Reversa transforma água em RNA mensageiro.",
            "A Amilase viral digere o RNA da célula; a Polimerase bacteriana duplica o colesterol da membrana; a Transcriptase Reversa neutraliza os anticorpos circulantes.",
            "As três enzimas agem simultaneamente fora da célula no plasma sanguíneo para destruir os glóbulos vermelhos antes da invasão viral."
        ],
        "A",
        "Biologia molecular das enzimas do HIV: A transcriptase reversa (alvo dos ITRNs e ITRNNs) transcreve o RNA viral em cDNA proviral e degrada a fita molde via ribonuclease H; a integrase (alvo dos INIs como dolutegravir) processa as extremidades 3' do cDNA e liga covalentemente o DNA viral à cromatina do hospedeiro.",
        "Papel da protease e maturação do capsídeo: A protease aspártica do HIV (alvo dos IPs) processa as poliproteínas precursoras Gag e Gag-Pol em proteínas funcionais (matriz p17, capsídeo p24 e nucleocapsídeo p7); sem essa clivagem proteolítica pós-brotamento, os vírions permanecem morfologicamente imaturos e não infectantes."
    ),
    (
        "A dinâmica imunológica e virológica que caracteriza a fase aguda da infecção pelo HIV envolve uma intensa tempestade de citocinas inflamatórias e um colapso celular desproporcional em tecidos linfoides mucosos periféricos. Em qual compartimento anatômico do organismo humano ocorre a maior e mais precoce depleção irreversível de linfócitos T CD4+ de memória durante as primeiras semanas da infecção primária por HIV?",
        [
            "No tecido linfoide associado ao trato gastrointestinal (GALT - Gut-Associated Lymphoid Tissue), especialmente na lâmina própria intestinal, onde o vírus destrói maciçamente as células CD4+ expressando o correceptor CCR5, comprometendo a integridade da barreira mucosa e deflagrando translocação bacteriana crônica.",
            "Na medula óssea dos ossos do crânio, onde o vírus impede permanentemente a calcificação do cérebro.",
            "Nas glândulas salivares da língua, provocando necrose estéril dos receptores gustativos gustatórios.",
            "No interior do cristalino dos olhos, esgotando os linfócitos que mantêm a transparência da visão.",
            "Na derme profunda da planta dos pés, onde as células imunitárias se transformam em queratina morta."
        ],
        "A",
        "Patogênese precoce do HIV no GALT: A mucosa intestinal abriga o maior reservatório de células T CD4+ de memória ativadas do corpo, predominantemente fenotipadas como CCR5+; durante a viremia primária maciça (semanas 2 a 4), o HIV dizima até 60% a 80% dessa população por infecção produtiva direta e apoptose.",
        "Translocação microbiana e ativação imune sustentada: O dano estrutural à barreira epitelial intestinal permite que lipopolissacarídeos (LPS) e fragmentos de bactérias comensais penetrem na circulação portal e sistêmica; essa endotoxemia subclínica perpetua um estado inflamatório e de hiperativação imune que consome o sistema imunológico ao longo dos anos."
    ),
    (
        "A sífilis gestacional exige protocolo estrito de tratamento e seguimento para evitar o desfecho trágico da sífilis congênita. No manejo de uma gestante no 2º trimestre com teste treponêmico reagente e VDRL 1:32 sem histórico de tratamento prévio (sífilis de duração indeterminada ou latente tardia), qual é o esquema terapêutico preconizado e o critério laboratorial de cura aceito pelo Ministério da Saúde?",
        [
            "Tratamento com Penicilina G Benzatina na dose de 2,4 milhões de UI por via intramuscular a cada semana por três semanas consecutivas (total de 7,2 milhões de UI), considerando-se resposta terapêutica adequada a queda do título do VDRL em pelo menos duas titulações (ou quatro vezes) após 3 a 6 meses de acompanhamento.",
            "Tratamento com amoxicilina oral por três dias, considerando-se curada se a paciente não apresentar tosse.",
            "Realização de cirurgia de cesariana de emergência com esterilização química da placenta.",
            "Prescrição de pomada dermatológica nas mãos com repouso absoluto até o dia do parto.",
            "Aplicação de uma dose única de soro antiofídico associada a banhos de sol ao meio-dia."
        ],
        "A",
        "Esquema para sífilis tardia ou indeterminada na gestação: O protocolo padrão exige três doses semanais de 2,4 milhões de UI de penicilina benzatina (intervalo estrito de 7 dias entre as doses; se ultrapassar 9 a 14 dias, o esquema deve ser reiniciado do zero).",
        "Critérios de sucesso e profilaxia fetal: A penicilina benzatina é o único antimicrobiano capaz de atravessar a barreira transplacentária em níveis bactericidas para tratar simultaneamente a mãe e o feto; o seguimento mensal com VDRL até o parto monitora a titulação descendente, assegurando ausência de reinfecção."
    ),
    (
        "A patogênese da infecção persistente pelo Papilomavírus Humano (HPV) e sua progressão neoplásica no colo do útero ocorrem preferencialmente em uma região histológica muito bem delimitada do epitélio cervical. Qual é o nome dessa região anatômica e por que ela é singularmente vulnerável à infecção e transformação maligna pelo HPV?",
        [
            "Zona de Transformação (ZT) ou Junção Escamo-Colunar (JEC), onde ocorre metaplasia celular fisiológica ativa entre o epitélio pavimentoso estratificado da ectocérvice e o epitélio colunar simples da endocérvice, expondo células de reserva basais imaturas à integração do DNA viral.",
            "Camada muscular profunda do miométrio, onde as fibras de actina atraem o capsídeo do vírus por afinidade magnética.",
            "Peritônio parietal do fundo de saco de Douglas, que carece de oxigênio permitindo a fermentação viral anaeróbia.",
            "Gordura periuretral externa, onde os vírus se alimentam de resíduos de urina concentrada.",
            "Endométrio fúngico apical, onde o sangue menstrual é transformado em tecido ósseo por bactérias."
        ],
        "A",
        "Histologia da Junção Escamo-Colunar (JEC): A área de transição entre a mucosa glandular produtora de muco e o epitélio escamoso protetor passa por constante renovação metaplásica sob flutuações hormonais e pH vaginal ácido.",
        "Acesso às células basais e transformação: O HPV necessita infectar as células-tronco epiteliais da camada basal para estabelecer replicação episomal sustentada; na JEC, as microfissuras e a imaturidade celular favorecem o acesso físico do vírus às integrinas basais, onde a persistência das oncoproteínas E6/E7 pode induzir displasias de alto grau (NIC II/III) e carcinoma invasivo."
    ),
    (
        "A Reação de Jarisch-Herxheimer é um fenômeno imunofisiológico agudo que pode ocorrer nas primeiras 24 horas após o início do tratamento antimicrobiano adequado em pacientes com sífilis (especialmente na fase secundária). Qual mecanismo fisiopatológico desencadeia essa reação clínica e qual é a conduta médica indicada?",
        [
            "A lise maciça e rápida de espiroquetas pela penicilina libera grandes quantidades de endotoxinas, lipoproteínas treponêmicas e fragmentos celulares na corrente sanguínea, deflagrando uma onda inflamatória aguda de citocinas (TNF-α, IL-6 e IL-8) com febre, calafrios e exacerbação de lesões; a conduta é sintomática com antitérmicos e analgésicos, sem interrupção do tratamento com penicilina.",
            "Uma intoxicação alimentar grave causada por bactérias da flora da pele que contaminaram a seringa plástica; exige lavagem do estômago.",
            "Uma alergia anafilática letal à água destilada do diluente; exige interrupção definitiva de qualquer medicamento para sempre.",
            "A transformação do Treponema pallidum em protozoários gigantes que devoram os pulmões; exige transfusão total de sangue.",
            "Uma lesão neurológica irreversível da medula óssea causada pela agulha da injeção; exige cirurgia craniana de descompressão."
        ],
        "A",
        "Bases moleculares da Reação de Jarisch-Herxheimer: A morte massiva dos treponemas satura os macrófagos e receptores do tipo Toll (TLR2), provocando disparo sistêmico de pirógenos e mediadores vasodilatadores transitórios.",
        "Diferenciação clínica com hipersensibilidade: A reação é benigna e autolimitada (cessando em 12 a 24 horas); não configura alergia à penicilina e não deve motivar suspensão da antibioticoterapia; em gestantes, requer monitoramento clínico pela possibilidade transitória de contrações uterinas ou sofrimento fetal."
    ),
    (
        "A infecção congênita por Toxoplasma gondii, Treponema pallidum, Rubéola, Citomegalovírus e Herpes simplex compõe a clássica síndrome TORCH. Em relação às manifestações fenotípicas tardias da sífilis congênita não tratada em crianças maiores de 2 anos, qual é a tríade clínica diagnóstica descrita por Jonathan Hutchinson?",
        [
            "Dentes incisivos medianos deformados com chanfradura central (dentes de Hutchinson), ceratite intersticial ocular (podendo levar à cegueira) e surdez neurossensorial labiríntica por lesão do oitavo par de nervos cranianos.",
            "Fratura de fêmur bilateral, unhas azuis e perda do paladar para substâncias doces.",
            "Crescimento de dentes pontiagudos nos calcanhares, microcefalia e ausência de sangue na retina.",
            "Queda de todos os cabelos da cabeça, manchas amarelas no estômago e hipertensão arterial grave.",
            "Endurecimento cartilaginoso das pálpebras, ausência de reflexos nos joelhos e perda de salivação."
        ],
        "A",
        "Tríade de Hutchinson na sífilis congênita tardia: Representa o acometimento histológico inflamatório crônico destrutivo em dentes permanentes (morfologia em chave de fenda com hipoplasia de esmalte), córnea (ceratite vascular progressiva) e nervo vestibulococlear.",
        "Outros estigmas ósseos e faciais: Frequentemente associam-se à tíbia em lâmina de sabre, fronte olímpica, nariz em sela (por necrose de cartilagem nasal) e molares em amora de Fournier, espelhando osteocondrite e periostite crônica intrauterina não tratada."
    ),
    (
        "A utilização de testes diagnósticos de 4ª geração para o HIV (testes imunoenzimáticos que combinam a detecção simultânea de anticorpos e de um antígeno viral específico) permitiu reduzir substancialmente a janela imunológica diagnóstica. Qual antígeno estrutural do core do HIV é mensurado nesses ensaios de 4ª geração e em que momento ele atinge seu pico sérico na infecção aguda?",
        [
            "O antígeno do capsídeo viral p24, que atinge concentrações detectáveis no plasma durante a fase de viremia inicial (cerca de 14 a 20 dias pós-infecção), antes mesmo que o organismo tenha produzido títulos mensuráveis de anticorpos anti-HIV.",
            "O antígeno da hemoglobina fetal recombinante, que surge apenas após o terceiro ano de infecção silenciosa.",
            "A enzima lactase intestinal humana, que é secretada pelas células gástricas após contato com o vírus.",
            "O antígeno de superfície HBsAg, que pertence ao vírus da gripe aviária transmitida por aves silvestres.",
            "A proteína miosina dos músculos esqueléticos, que se rompe durante a penetração da mucosa genital."
        ],
        "A",
        "Fundamento dos imunoensaios de 4ª geração: Ensaios do tipo ELISA ou quimioluminescência de 4ª geração identificam simultaneamente anticorpos séricos (IgM e IgG) e o antígeno p24 (proteína principal do capsídeo viral).",
        "Cinética do antígeno p24 na janela precoce: Durante a replicação exponencial antes da resposta imune adaptativa humoral, o p24 circula livre em altos títulos; à medida que os anticorpos anti-p24 são sintetizados, formam-se imunocomplexos que reduzem a fração livre de p24, mas os anticorpos assumem a positividade sorológica perene."
    ),
    (
        "Na farmacologia da Terapia Antirretroviral (TARV), os Inibidores da Transcriptase Reversa Não Nucleosídeos (ITRNNs, como efavirenz e nevirapina) diferem profundamente dos Inibidores da Transcriptase Reversa Análogos de Nucleosídeos/Nucleotídeos (ITRNs, como tenofovir, lamivudina e zidovudina) em seu sítio e mecanismo cinético de inibição. Como os ITRNNs exercem seu efeito bloqueador sobre a síntese do cDNA viral?",
        [
            "Ligam-se alostericamente a um sítio hidrofóbico adjacente ao sítio catalítico ativo da transcriptase reversa, induzindo uma alteração conformacional na enzima que reduz drasticamente sua velocidade catalítica sem competir diretamente com os desoxirribonucleotídeos trifosfatados (dNTPs).",
            "Mimetizam quimicamente uma base nitrogenada natural, sendo incorporados na fita de DNA em crescimento e encerrando prematuramente a cadeia de replicação por ausência de hidroxila 3'-OH.",
            "Digerem a membrana plasmática das hemácias liberando oxigênio tóxico que destrói o vírus no sangue.",
            "Bloqueiam os canais de sódio dos neurônios cerebrais impedindo a passagem dos sinais elétricos do HIV.",
            "Fundem-se aos ribossomos da célula hospedeira impedindo a tradução de todas as proteínas musculares."
        ],
        "A",
        "Inibição alostérica não competitiva dos ITRNNs: Moléculas como o efavirenz encaixam-se na 'bolsa' alostérica da subunidade p66 da transcriptase reversa, distorcendo a geometria catalítica dos resíduos de aspartato essenciais à polimerização do DNA.",
        "Contraste com os ITRNs: Enquanto os ITRNs necessitam de fosforilação celular para competir com os dNTPs e atuar como terminadores obrigatórios de cadeia (bloqueando a ligação fosfodiéster pela falta do grupo 3'-OH), os ITRNNs atuam de forma direta sem necessitar de bioativação celular intracelular prévia."
    ),
    (
        "A profilaxia pós-exposição (PEP) para o HIV baseia-se na administração de três fármacos antirretrovirais por 28 dias consecutivos. Atualmente, o esquema preferencial recomendado pelo Ministério da Saúde do Brasil para adultos e adolescentes combina Tenofovir (TDF) + Lamivudina (3TC) associados ao Dolutegravir (DTG). Qual é o mecanismo de ação da classe farmacológica do Dolutegravir e qual é sua principal barreira genética à resistência?",
        [
            "É um Inibidor da Transferência de Fita da Integrase (INSTI), que se liga quelando íons magnésio (Mg²⁺) no sítio ativo da integrase viral e impede a inserção do cDNA proviral no genoma humano; apresenta altíssima barreira genética à resistência e rápida supressão da carga viral.",
            "É um inibidor de protease que impede a absorção de glicose pelos linfócitos através de canais de cloro.",
            "É uma vacina viva atenuada que destrói os receptores de membrana das células intestinais em dez minutos.",
            "É um análogo de nucleosídeo que substitui a timina do RNA viral por uma molécula de cobre metálico estéril.",
            "É um anticorpo monoclonal que quebra a membrana externa dos glóbulos vermelhos na circulação esplênica."
        ],
        "A",
        "Mecanismo dos Inibidores da Integrase (INSTI): O dolutegravir liga-se com extrema afinidade ao complexo de pré-integração viral, bloqueando a etapa de 'transferência de fita' (strand transfer) indispensável para a costura do genoma do HIV no DNA cromossômico humano.",
        "Farmacocinética e alta barreira genética: Sua dissociação ultralenta do sítio catalítico enzimático confere-lhe potência antiviral superior e dificulta que mutações isoladas confiram resistência clínica, tornando o regime TDF/3TC/DTG a primeira linha terapêutica de alta tolerabilidade e eficácia comprovada."
    ),
    (
        "A coinfecção entre o vírus da Hepatite B (HBV) e o vírus da Hepatite D (HDV - vírus Delta) resulta nos quadros clínicos mais severos de hepatopatia viral aguda e crônica. Qual é a dependência virológica biológica única e obrigatória que o HDV possui em relação ao HBV para conseguir estabelecer uma infecção produtiva?",
        [
            "O HDV é um vírus defectivo de RNA viroide que necessita das proteínas de envelope do HBV (antígeno de superfície HBsAg) para revestir seu próprio capsídeo ribonucleoproteico e formar partículas virais maduras capazes de infectar novos hepatócitos.",
            "O HDV utiliza o núcleo do HBV como alimento calórico para sintetizar suas enzimas mitocondriais no estômago.",
            "O HDV só consegue infectar indivíduos que possuem imunidade total contra o HBV após tomar três doses de vacina.",
            "O vírus Delta transforma as bactérias intestinais em cópias do HBV através de trocas de plasmídeos bacterianos.",
            "O HDV é transmitido exclusivamente por mosquitos que picam pessoas infectadas pelo vírus da febre amarela."
        ],
        "A",
        "Natureza defectiva do vírus Delta (HDV): O genoma do HDV codifica apenas o antígeno delta (HDAg); para brotar e ser liberado como vírion infeccioso esférico de 36 nm, ele é envelopado pelo HBsAg sintetizado pelo vírus da Hepatite B auxiliar.",
        "Superinfecção versus coinfecção: Na coinfecção primária simultânea por HBV e HDV, o quadro assemelha-se a uma hepatite B aguda grave; já na superinfecção do vírus Delta sobre um portador crônico prévio de HBV, ocorre rápida aceleração para cirrose hepática precoce e falência hepática fulminante em até 70-80% dos casos."
    ),
    (
        "O Linfogranuloma Venéreo (LGV), causado pelos genovares L1-L3 de Chlamydia trachomatis, e o Cancro Mole, causado por Haemophilus ducreyi, podem apresentar acometimento dos linfonodos inguinais com evolução para bubão. Qual característica anatômica do sulco inguinal (ligamento de Poupart) produz o clássico 'sinal do duplo sulco' ou 'sinal da ranhura' de Greenblatt no LGV?",
        [
            "O aumento coalescente dos linfonodos da cadeia inguinal superficial (acima do ligamento inguinal) e da cadeia crural/femoral profunda (abaixo do ligamento) é comprimido e dividido transversalmente pela firmeza fibrosa do ligamento de Poupart, gerando uma depressão longitudinal que separa os dois grupos ganglionares tumefeitos.",
            "A perfuração de todos os vasos sanguíneos da coxa pela toxina bacteriana que divide o fêmur em duas metades ósseas.",
            "O surgimento de duas cicatrizes paralelas na pele causadas por arranhões intensos durante a noite.",
            "A calcificação da cartilagem da bacia que empurra a bexiga urinária para fora da cavidade pélvica.",
            "A fusão das artérias femorais em um canal único que impede a passagem de sangue para as pernas."
        ],
        "A",
        "Anatomia topográfica do sinal do sulco no LGV: O ligamento inguinal de Poupart atua como uma fáscia inextensível e rígida; à medida que os linfonodos acima e abaixo do ligamento sofrem hipertrofia inflamatória maciça, o tecido mole projeta-se para o exterior, sendo constrito centralmente pelo ligamento.",
        "Valor semiótico e clínico: Essa conformação em ampulheta com sulco fibroso intermediário é patognomônica do LGV, auxiliando na diferenciação com o bubão unilocular e não constrito do cancro mole (que geralmente acomete um único nódulo inguinal superior)."
    ),
    (
        "A profilaxia antirretroviral pré-exposição (PrEP) na modalidade 'sob demanda' (event-driven) tem eficácia comprovada cientificamente e aprovação em diretrizes para homens que fazem sexo com homens (HSH) e pessoas trans não submetidas a hormonioterapia à base de estradiol. Qual é o protocolo posológico temporal ('regime 2 + 1 + 1') que o usuário deve cumprir com rigor absoluto?",
        [
            "Ingerir 2 comprimidos de TDF/3TC juntos entre 2 a 24 horas ANTES da relação sexual, seguidos de 1 comprimido 24 horas após a primeira dose e mais 1 comprimido 24 horas após a segunda dose.",
            "Ingerir 2 comprimidos no primeiro dia do ano e 1 comprimido a cada aniversário de casamento.",
            "Tomar 1 comprimido por via retal durante o ato e 2 comprimidos dissolvidos na água de beber no dia seguinte.",
            "Tomar 4 comprimidos simultâneos exatamente trinta minutos após a ejaculação sem nenhuma dose prévia.",
            "Ingerir meio comprimido a cada dez minutos durante todo o período em que estiver acordado."
        ],
        "A",
        "Farmacocinética do esquema PrEP 2+1+1: A dose de ataque com dois comprimidos 2 a 24 horas antes do coito garante concentrações intracelulares protetoras de tenofovir-difosfato e lamivudina-trifosfato na mucosa retal antes da inoculação do vírus.",
        "Janela de cobertura e limitações teciduais: As doses de manutenção (24h e 48h após a primeira dose) sustentam os níveis terapêuticos até a depuração de eventuais vírions inoculados; esse regime não é indicado para exposição vaginal exclusiva devido à saturação mais lenta dos fármacos no epitélio vaginal (que exige PrEP diária contínua por 7 dias)."
    ),
    (
        "A transmissão do papilomavírus humano (HPV) pode ocorrer mesmo quando os indivíduos utilizam preservativos masculinos em todas as relações sexuais com penetração. Qual fundamento biofísico e dermatológico explica essa suscetibilidade residual?",
        [
            "O HPV é transmitido por contato direto pele com pele e mucosa com mucosa em toda a região genital externa, de modo que áreas corporais desprotegidas pelo preservativo (como base peniana, escroto, vulva externa, região pubiana e perianal) mantêm carga viral ativa e sofrerão microabrasões durante o coito.",
            "O látex dos preservativos possui poros microscópicos que se abrem exclusivamente para a passagem de vírus do HPV.",
            "O vírus do HPV é capaz de voar distâncias de até dois metros pelo ar ambiente das salas fechadas.",
            "O HPV não é um vírus, mas uma substância química que atravessa o plástico da camisinha por osmose reversa.",
            "O preservativo masculino é desenhado pelos fabricantes para permitir propositalmente a passagem do HPV."
        ],
        "A",
        "Epidemiologia do contato cutâneo no HPV: Diferente de patógenos restritos a fluidos uretrais ou vaginais (como gonococo e HIV), o HPV replica-se nos queratinócitos da epiderme escamosa anogenital.",
        "Importância da vacinação e redução de danos: Embora o preservativo reduza expressivamente a probabilidade de transmissão do HPV (redução de 70% na incidência de lesões cervicais), ele não confere blindagem de 100% nas áreas descobertas, ratificando a vacinação precoce na infância/adolescência como intervenção de proteção definitiva."
    ),
    (
        "A Donovanose (Granuloma Inguinal) é uma IST crônica, destrutiva e pouco frequente causada por uma bactéria Gram-negativa intracelular. Qual é o agente etiológico da donovanose e qual aspecto microscópico clássico em lâmina com coloração de Giemsa confirma o diagnóstico laboratorial?",
        [
            "Klebsiella granulomatis (anteriormente Calymmatobacterium granulomatis); identificação microscópica de 'corpúsculos de Donovan' (bactérias em forma de bastonetes fechados com coloração bipolar em aspecto de alfinete de segurança) no citoplasma de macrófagos volumosos.",
            "Mycobacterium tuberculosis; identificação microscópica de ovos de helmintos com opérculo calcificado.",
            "Streptococcus pyogenes; presença de cadeias de cocos azuis no interior de hemácias rompidas.",
            "Staphylococcus epidermidis; ausência total de glóbulos brancos e presença de cristais de colesterol puro.",
            "Treponema carateum; observação direta de espiroquetas fluorescentes verdes que brilham no escuro."
        ],
        "A",
        "Microbiologia da Klebsiella granulomatis: Bactéria pleomórfica de difícil cultivo in vitro que parasita histiócitos; a coloração de Giemsa ou Leishman revela os corpúsculos de Donovan com impregnação cromática mais densa nos polos ('alfinete de fralda').",
        "Quadro clínico ulceroso indolor: As lesões são úlceras vegetantes, ricas em tecido de granulação vermelho-vivo (aspecto de carne crua), com bordas elevadas e sangramento fácil ao toque, que progridem lentamente sem adenopatia verdadeira (pseudobubões subcutâneos)."
    ),
    (
        "Durante a progressão da infecção crônica pelo HIV sem tratamento antirretroviral, a contagem de linfócitos T CD4+ abaixo de 200 células/mm³ marca a transição imunológica para a fase clínica de AIDS. Qual das seguintes patologias oportunistas é considerada definidora de AIDS e é causada por um fungo atípico que causa pneumonia intersticial grave?",
        [
            "Pneumonia por Pneumocystis jirovecii (Pneumocistose), caracterizada clinicamente por tosse seca persistente, febre subaguda, dispneia progressiva aos esforços e hipoxemia desproporcional aos achados auscultatórios.",
            "Meningite meningocócica aguda por Neisseria meningitidis transmitida por gotículas respiratórias.",
            "Gastroenterite hemorrágica por rotavírus transmitido por ingestão de frutos do mar contaminados.",
            "Hepatite alcoólica aguda decorrente da metabolização de etanol pelas células de Kupffer hepáticas.",
            "Sinusite alérgica sazonal desencadeada pela inalação de pólen de flores na primavera."
        ],
        "A",
        "Pneumocistose como doença oportunista definidora: O Pneumocystis jirovecii é um patógeno fúngico oportunista estrito do parênquima pulmonar humano que infecta indivíduos sadios assintomaticamente mas prolifera na ausência de imunidade celular.",
        "Manejo profilático com sulfametoxazol-trimetoprima: Pacientes com contagem de CD4 < 200 células/mm³ (ou com candidíase oral) devem iniciar profilaxia primária obrigatória com sulfametoxazol-trimetoprima (SMX-TMP) para prevenir crises de hipoxemia aguda e insuficiência respiratória fatal."
    ),
    (
        "A Doença de Chagas congênita e a sífilis congênita apresentam mecanismos fisiopatológicos de infecção fetal mediados pela invasão e transporte transplacentário. No caso do Treponema pallidum, a partir de qual idade gestacional a bactéria é capaz de atravessar a barreira placentária e deflagrar resposta inflamatória grave no feto?",
        [
            "Embora a passagem do treponema pela barreira sinciotrofoblástica possa ocorrer teoricamente em qualquer idade gestacional, é a partir da 14ª a 16ª semana de gestação que a resposta imunológica e inflamatória do feto amadurece, manifestando lesões histopatológicas graves e risco de aborto tardio ou hidropisia fetal.",
            "O treponema só consegue atravessar a placenta três minutos antes da expulsão da cabeça do feto no parto.",
            "A espiroqueta só é transmitida após o nascimento através do corte do cordão umbilical com tesoura sem corte.",
            "O feto é completamente protegido e impermeável até o nono mês, quando a placenta se desfaz espontaneamente.",
            "A sífilis não pode ser transmitida por vias placentárias sob nenhuma condição biológica."
        ],
        "A",
        "Barreira placentária e resposta imunológica fetal: Estudos histológicos refutaram o dogma antigo de que a placenta bloqueava o treponema antes do 4º mês por espessura da camada de Langhans; o treponema penetra precocemente os vilos coriais.",
        "Gravidade da reação inflamatória imune: A expressão clínica e a destruição tecidual fetal dependem da imunocompetência do feto em desenvolvimento; a partir do 2º trimestre, a imunidade mediada por células deflagra osteocondrite, hepatomegalia maciça com anemia, hidropisia e fibrose placentária obstrutiva."
    ),
    (
        "O diagnóstico da gonorreia em homens com corrimento uretral purulento agudo pode ser realizado de forma rápida e com alta sensibilidade no próprio consultório através da bacterioscopia direta da secreção pelo método de Gram. Qual é o achado microscópico clássico confirmatório?",
        [
            "Presença de diplococos Gram-negativos intracelulares (com morfologia reniforme, em aspecto de grão de café) no interior do citoplasma de leucócitos polimorfonucleares (neutrófilos).",
            "Presença de longos bacilos Gram-positivos isolados que realizam movimentos de flagelo no soro fisiológico.",
            "Presença de hifas septadas ramificadas em ângulo reto no interior de hemácias maduras.",
            "Presença de espiroquetas cilíndricas coradas em azul-escuro na superfície das células epiteliais mortas.",
            "Ausência absoluta de qualquer célula de defesa com abundância de cristais de urato de sódio."
        ],
        "A",
        "Bacterioscopia de Gram na uretrite gonocócica masculina: O gonococo (Neisseria gonorrhoeae) apresenta-se aos pares (diplococos), Gram-negativos (corados em rosa/vermelho pela fucsina/safranina), com faces achatadas adjacentes.",
        "Sensibilidade diagnóstica imediata: Em pacientes masculinos sintomáticos com corrimento purulento, a visualização desses diplococos intracelulares em neutrófilos possui especificidade e sensibilidade superiores a 95%, permitindo instituição imediata da antibioticoterapia de dose única."
    ),
    (
        "A coinfecção crônica entre o vírus do HIV e o vírus da Hepatite B (HBV) é frequente devido às vias compartilhadas de transmissão parenteral e sexual. No planejamento do regime antirretroviral para indivíduos coinfectados HIV/HBV, qual fármaco da classe dos ITRNs deve ser obrigatoriamente incluído no esquema por possuir potente atividade antiviral dupla contra ambos os vírus?",
        [
            "Tenofovir (na forma de Fumarato de Tenofovir Desoxila - TDF ou Tenofovir Alafenamida - TAF), associado à Lamivudina (3TC) ou Entricitabina (FTC).",
            "Efavirenz em doses dobradas sem nenhuma associação antimicrobiana adicional.",
            "Zidovudina (AZT) associada exclusivamente a comprimidos de vitamina B12.",
            "Nevirapina em doses matinais para inibir a síntese de albumina pelo fígado.",
            "Rifampicina em altas doses para eliminar os capsídeos de ambos os agentes."
        ],
        "A",
        "Ação dupla do Tenofovir sobre a polimerase do HBV e transcriptase reversa do HIV: O tenofovir atua como análogo nucleotídico competitivo de adenosina-monofosfato inibindo tanto a transcriptase reversa do HIV quanto a DNA-polimerase/transcriptase reversa do HBV.",
        "Risco de hepatite de rebote na suspensão: A interrupção inadvertida do tenofovir em pacientes coinfectados pode deflagrar replicação explosiva do HBV com flare hepático e insuficiência hepática fulminante; por isso, a terapia para HIV e HBV deve ser rigidamente mantida de forma combinada."
    ),
    (
        "Em pacientes vivendo com HIV/AIDS com contagem de linfócitos T CD4+ criticamente deprimida (< 50 células/mm³), o surgimento de lesões exsudativas retinianas necrotizantes ('em queijo com ketchup') associadas à perda rápida e irreversível da visão caracteriza a principal causa de cegueira oportunista nessa população. Qual é o agente etiológico e qual fármaco antiviral específico é utilizado no tratamento dessa emergência oftalmológica?",
        [
            "Citomegalovírus humano (CMV - Retinite por CMV); tratado com urgência com Ganciclovir intravenoso (ou implante intravítreo/Valganciclovir oral).",
            "Toxoplasma gondii; tratado com doses maciças de amoxicilina e ácido clavulânico.",
            "Vírus da Hepatite A; tratado com ingestão de sucos ácidos de frutas cítricas.",
            "Haemophilus ducreyi; tratado exclusivamente com colírios lubrificantes à base de soro estéril.",
            "Treponema pallidum; tratado com pomada de enxofre aplicada sobre as pálpebras fechadas."
        ],
        "A",
        "Patogenia da retinite por CMV: Nos estados terminais de imunodepressão (CD4 < 50/mm³), o CMV reativa-se a partir da vasculatura retiniana, gerando vasculite necrosante progressiva de espessura total com hemorragias e exsudatos brancacentos.",
        "Urgência terapêutica com análogos de nucleosídeos: O ganciclovir fosforilado inibe competitivamente a DNA-polimerase do CMV; o atraso no início do tratamento farmacológico resulta em descolamento de retina e atrofia do nervo óptico com amaurose definitiva."
    ),
    (
        "A adesão terapêutica contínua à Terapia Antirretroviral (TARV) é determinante para alcançar a supressão virológica e impedir a emergência de mutações de resistência viral. Em uma perspectiva epidemiológica e de saúde pública internacional (alinhada às metas 95-95-95 do UNAIDS para o ano de 2030), qual é o significado de cada um desses três pilares de 95%?",
        [
            "95% de todas as pessoas vivendo com HIV diagnosticadas; 95% das pessoas diagnosticadas em uso contínuo de TARV; e 95% das pessoas em tratamento com carga viral indetectável (suprimida e intransmissível).",
            "95% da população mundial imunizada com vacinas genéticas; 95% de vacinas produzidas no Brasil; e 95% de redução no preço de todos os preservativos.",
            "95% de redução no número de hospitais gerais; 95% de aumento nos impostos sobre medicamentos; e 95% dos pacientes isolados em quarentena.",
            "95% das pessoas curadas de forma definitiva sem remédios; 95% das farmácias fechadas; e 95% dos exames realizados sem coleta de sangue.",
            "95% das crianças sem acesso a informações preventivas; 95% dos atendimentos sem sigilo; e 95% de descontinuidade nos tratamentos do SUS."
        ],
        "A",
        "Metas 95-95-95 da ONU/UNAIDS: Constituem o roteiro epidemiológico para controlar a pandemia de AIDS até 2030, focando no diagnóstico precoce em massa (testagem), vinculação/início imediato da TARV (tratamento) e alcance da supressão virológica contínua (prevenção secundária e I=I).",
        "Impacto na quebra da cadeia de transmissão: Ao garantir que 95% dos indivíduos em TARV estejam indetectáveis, a transmissão populacional do HIV por via sexual é virtualmente interrompida, reduzindo a incidência de novos casos a níveis residuais."
    )
]

def embaralhar_alternativas(questoes):
    questoes_embaralhadas = []
    letras = ["A", "B", "C", "D", "E"]
    for q in questoes:
        enunciado = q[0]
        alternativas = list(q[1])
        alt_correta = alternativas[0] # a primeira era a A original
        explicacao = q[3]
        etapa2 = q[4] if len(q) > 4 else None
        
        # shuffle alternatives
        random.shuffle(alternativas)
        novo_idx = alternativas.index(alt_correta)
        nova_letra = letras[novo_idx]
        
        if etapa2:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao, etapa2))
        else:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao))
            
    return questoes_embaralhadas

def gerar_lista():
    random.seed(42) # reprodutibilidade
    q_basicas = embaralhar_alternativas(questoes_basicas)
    q_intermediarias = embaralhar_alternativas(questoes_intermediarias)
    q_dificeis = embaralhar_alternativas(questoes_dificeis)

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-10-infeccoes-sexualmente-transmissiveis/ebooks/ef08ci10-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Infecções Sexualmente Transmissíveis (ISTs)"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI10"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-10-infeccoes-sexualmente-transmissiveis/ebooks/ef08ci10.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "ISTs"')
    linhas.append('  - "HIV e AIDS"')
    linhas.append('  - "sífilis"')
    linhas.append('  - "HPV"')
    linhas.append('  - "gonorreia e clamídia"')
    linhas.append('  - "prevenção combinada"')
    linhas.append('  - "PrEP e PEP"')
    linhas.append('  - "saúde pública"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), Ministério da Saúde e OMS"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Infecções Sexualmente Transmissíveis (ISTs), Prevenção Combinada e Saúde Pública\n")

    # Básicas (1 a 20)
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for idx, q in enumerate(q_basicas, start=1):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI10 | dificuldade: basico | objeto: Infecções Sexualmente Transmissíveis (ISTs) -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Intermediárias (21 a 40)
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for idx, q in enumerate(q_intermediarias, start=21):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI10 | dificuldade: intermediario | objeto: Infecções Sexualmente Transmissíveis (ISTs) -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Difíceis (41 a 60)
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for idx, q in enumerate(q_dificeis, start=41):
        i = idx
        enunciado, alts, gab, etapa1, etapa2 = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI10 | dificuldade: dificil | objeto: Infecções Sexualmente Transmissíveis (ISTs) -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- BRASIL. Ministério da Saúde. Protocolo Clínico e Diretrizes Terapêuticas para Atenção Integral às Pessoas com Infecções Sexualmente Transmissíveis (PCDT-IST). Brasília: Ministério da Saúde, 2022.")
    linhas.append("- ORGANIZAÇÃO MUNDIAL DA SAÚDE (OMS). Global Health Sector Strategies on, Respectively, HIV, Viral Hepatitis and Sexually Transmitted Infections 2022-2030. Genebra: OMS, 2022.")
    linhas.append("- UNAIDS. Global AIDS Update 2023: The Path That Ends AIDS. Genebra: UNAIDS, 2023.")
    linhas.append("- VERONESI, Ricardo; FOCACCIA, Roberto. Tratado de Infectologia. 5. ed. São Paulo: Atheneu, 2015.\n")

    conteudo_final = "\n".join(linhas)

    print(f"Básicas: {len(q_basicas)}, Intermediárias: {len(q_intermediarias)}, Difíceis: {len(q_dificeis)}")

    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em {arquivo_temporario}. Total de questões escritas: {len(q_basicas) + len(q_intermediarias) + len(q_dificeis)}")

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

# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 7º Ano - Capítulo 10
Habilidade: EF07CI11
Objeto: Tecnologia, sociedade e qualidade de vida
Destino: content/fundamental-2/7-ano/ciencias/cap-10-tecnologia-qualidade-vida/ebooks/ef07ci11-exercicios.md
"""

import os
import subprocess
import re

questoes_basicas = [
    (
        "Sob a perspectiva antropológica e científica ampla, como se define o conceito de tecnologia?",
        [
            "O conjunto articulado de saberes práticos, métodos, ferramentas e processos materiais criados para resolver problemas concretos e transformar o ambiente.",
            "Exclusivamente os aparelhos eletrônicos digitais conectados à internet e munidos de telas sensíveis ao toque.",
            "A capacidade inata de certos mamíferos silvestres de realizar a fotossíntese celular no inverno.",
            "Um conjunto de medicamentos alopáticos industrializados vendidos exclusivamente sob prescrição médica.",
            "Qualquer fenômeno climático extremo provocado por tempestades solares na alta atmosfera terrestre."
        ],
        "A",
        "Tecnologia engloba desde ferramentas líticas primitivas, o domínio do fogo e a roda até computadores e inteligência artificial, sendo qualquer método ou instrumento criado pela inteligência humana para solucionar desafios práticos."
    ),
    (
        "Qual inovação tecnológica do período Neolítico viabilizou a transição das sociedades humanas do nomadismo caçador-coletor para o sedentarismo urbano?",
        [
            "O desenvolvimento da agricultura, a domesticação de sementes e a invenção do arado e da roda.",
            "A criação dos primeiros cabos submarinos transoceânicos de telegrafia elétrica.",
            "A montagem de satélites espaciais para monitoramento de rotas migratórias de mamutes.",
            "A invenção de microscópios eletrônicos de varredura para análise de bactérias do solo.",
            "A síntese em laboratório de antibióticos de amplo espectro a partir de petróleo cru."
        ],
        "A",
        "A agricultura e a domesticação de animais no Neolítico possibilitaram o cultivo estável de alimentos e estoques contínuos de grãos, permitindo a fixação das comunidades em vilarejos permanentes."
    ),
    (
        "No diagnóstico médico por imagem, qual é o princípio físico que diferencia a Ressonância Magnética Nuclear (RMN) da Tomografia Computadorizada (TC)?",
        [
            "A RMN utiliza campos magnéticos e ondas de rádio para excitar núcleos de hidrogênio sem radiação ionizante, enquanto a TC emprega feixes de raios X ionizantes.",
            "A RMN emite feixes contínuos de raios gama letais, enquanto a TC emprega apenas ondas sonoras audíveis.",
            "A RMN funciona exclusivamente pela injeção intravenosa de corantes fluorescentes derivados do petróleo.",
            "A TC não consome nenhuma energia elétrica funcionando unicamente pela força de gravidade dos ímãs.",
            "Ambas utilizam exatamente o mesmo mecanismo de queima térmica de células para visualização óssea."
        ],
        "A",
        "A ressonância magnética alinha o spin magnético de prótons de hidrogênio dos tecidos corporais com ímãs potentes e radiofrequência, não expondo o paciente aos riscos biológicos cumulativos dos raios X da tomografia."
    ),
    (
        "Qual tecnologia de ondas mecânicas inaudíveis permite acompanhar em tempo real o desenvolvimento do feto durante o pré-natal sem nenhum risco de mutação genética?",
        [
            "A ultrassonografia convencional baseada no eco de pulsos acústicos de alta frequência refletidos pelos tecidos.",
            "A radiografia com contraste baritado de alta absorção de elétrons livres.",
            "A cintilografia com iodo radioativo emissor de pósitrons nucleares.",
            "A termografia de infravermelho de longo alcance que aquece a pele a sessenta graus Celsius.",
            "O microscópio cirúrgico de luz ultravioleta germicida de onda curta."
        ],
        "A",
        "O ultrassom utiliza ondas mecânicas longitudinais sonoras (acima de 20 kHz) emitidas por cristais piezoelétricos; os ecos teciduais formam a imagem na tela sem empregar radiações ionizantes nocivas ao feto."
    ),
    (
        "Como a telemedicina contribui para a democratização da saúde pública em um país de dimensões continentais como o Brasil?",
        [
            "Possibilita que médicos especialistas em grandes centros emitam laudos e realizem teleconsultas para comunidades ribeirinhas e rurais isoladas.",
            "Substitui completamente a necessidade de qualquer exame físico ou procedimento de enfermagem presencial no SUS.",
            "Obriga todas as famílias de baixa renda a adquirirem robôs cirúrgicos particulares para cirurgias caseiras.",
            "Elimina a necessidade de vacinas e antibióticos substituindo-os por mensagens de texto automatizadas.",
            "Impede que pacientes com sintomas graves procurem hospitais de pronto-socorro municipal."
        ],
        "A",
        "Ao conectar postos de saúde de municípios remotos a hospitais de excelência por internet segura, a telemedicina permite laudos rápidos de eletrocardiogramas e suporte clínico, superando vazios assistenciais históricos."
    ),
    (
        "Qual é a principal vantagem clínica das cirurgias realizadas com o auxílio de plataformas robóticas multiarticuladas de alta precisão?",
        [
            "Incisões mínimas, visão tridimensional ampliada, redução expressiva de sangramentos e recuperação pós-operatória acelerada.",
            "A realização de cirurgias sem anestesia geral por meio de comandos mentais transmitidos pelo paciente.",
            "A dispensa total de cirurgiões humanos durante a totalidade do procedimento operatório.",
            "A possibilidade de transformar tecidos cancerosos em cartilagem óssea sadia de forma espontânea.",
            "A multiplicação do tempo de internação hospitalar para garantir o monitoramento bacteriano prolongado."
        ],
        "A",
        "A cirurgia robótica oferece precisão milimétrica com instrumentos de filtro anti-tremor mecânico inseridos por pequenas punções, resultando em menor trauma tecidual e retorno mais precoce às atividades cotidianas."
    ),
    (
        "O que caracteriza o fenômeno sociotécnico conhecido como 'fosso digital' (ou exclusão digital) em uma sociedade conectada?",
        [
            "A desigualdade no acesso à internet de qualidade, a equipamentos de informática e às habilidades necessárias para o uso pleno da tecnologia.",
            "A velocidade com que os vírus de computador infectam cabos elétricos de residências de alto padrão.",
            "O descarte indevido de placas de vídeo e processadores em aterros sanitários municipais.",
            "A preferência exclusiva de adolescentes pelo consumo de livros impressos em papel em vez de vídeos na internet.",
            "A substituição do ensino escolar tradicional por aulas ministradas unicamente por drones voadores."
        ],
        "A",
        "O fosso digital reflete as disparidades socioeconômicas entre quem possui banda larga rápida e computadores para estudar e trabalhar e quem dispõe apenas de conexões instáveis ou nenhum acesso, perpetuando desvantagens sociais."
    ),
    (
        "Como os sistemas de sensoriamento remoto por satélites espaciais (como o PRODES e o DETER do INPE) auxiliam na gestão ambiental brasileira?",
        [
            "Monitoram a cobertura florestal capturando imagens ópticas e de radar que detectam desmatamentos e queimadas em tempo quase real.",
            "Lançam jatos de água e espuma química do espaço sobre qualquer fogueira detectada na floresta.",
            "Capturam animais silvestres em risco de extinção transportando-os automaticamente para reservas zoológicas.",
            "Impedem a evaporação da água de grandes rios durante os períodos de estiagem prolongada.",
            "Substituem o trabalho dos fiscais de campo do IBAMA aplicando multas fiscais sem checagem de coordenadas."
        ],
        "A",
        "Os satélites orbitais registram continuamente a assinatura espectral da vegetação; alterações abruptas indicam corte raso ou focos de calor, enviando coordenadas geográficas para ações fiscais imediatas em terra."
    ),
    (
        "No contexto da agropecuária moderna, qual é o princípio da 'agricultura de precisão' proporcionada por sensores, drones e telemetria GPS?",
        [
            "Aplicar fertilizantes e defensivos químicos de forma localizada e milimétrica apenas onde há real necessidade agronômica.",
            "Pulverizar venenos agrícolas de forma idêntica e homogênea sobre toda a bacia hidrográfica regional.",
            "Substituir todo o cultivo de grãos por plantas artificiais de plástico reciclado imunes a pragas.",
            "Proibir o uso de qualquer trator ou maquinário mecânico na colheita de lavouras de exportação.",
            "Irrigar plantações exclusivamente com água destilada enriquecida com açúcares refinados."
        ],
        "A",
        "A agricultura de precisão emprega mapas de fertilidade e sensores multiespectrais para intervir pontualmente metro a metro, poupando insumos químicos, reduzindo custos e mitigando a contaminação de lençóis freáticos."
    ),
    (
        "Em engenharia industrial e marketing, o que define a prática da obsolescência programada?",
        [
            "O planejamento deliberado da vida útil de um produto para que ele se torne prematuramente disfuncional ou obsoleto, forçando nova compra.",
            "A fabricação de aparelhos com peças indestrutíveis projetadas para durar séculos sem manutenção.",
            "A reciclagem gratuita e obrigatória de todos os componentes plásticos na própria fábrica de origem.",
            "O aumento progressivo da resistência física de telas de celulares contra quedas e impactos mecânicos.",
            "A concessão de garantias estendidas vitalícias sem cobrança adicional para qualquer consumidor."
        ],
        "A",
        "A obsolescência programada concebe produtos para falharem ou perderem suporte técnico em curto prazo (por baterias não removíveis, atualizações bloqueadas ou apelo da moda), induzindo o consumo contínuo e descartável."
    ),
    (
        "Qual modalidade de obsolescência programada ocorre quando uma empresa lança atualizações de software que tornam aparelhos antigos lentos ou incompatíveis?",
        [
            "Obsolescência de software (ou sistêmica).",
            "Obsolescência mineral geográfica.",
            "Obsolescência biológica natural.",
            "Obsolescência magnética reversa.",
            "Obsolescência osmótica de membrana."
        ],
        "A",
        "A obsolescência sistêmica ou de software descontinua o suporte operacional ou satura o processamento de aparelhos perfeitamente funcionais fisicamente, inviabilizando o uso de aplicativos básicos e forçando a troca do hardware."
    ),
    (
        "Por que o descarte inadequado de lixo eletrônico (e-waste) em lixões a céu aberto representa uma grave ameaça toxicológica?",
        [
            "Porque placas e baterias contêm metais pesados tóxicos como chumbo, mercúrio e cádmio que contaminam o solo e a água subterrânea.",
            "Porque os fios de cobre atraem raios atmosféricos durante tempestades aumentando a temperatura da crosta terrestre.",
            "Porque o vidro das telas se decompõe liberando gás metano inflamável que destrói a camada de ozônio em minutos.",
            "Porque os circuitos eletrônicos continuam emitindo ondas de internet sem fio que provocam mutações imediatas em formigas.",
            "Porque o plástico dos teclados dissolve o calcário dos lençóis freáticos transformando rios em lagos de água com sal."
        ],
        "A",
        "Resíduos eletrônicos abrigam substâncias ecotóxicas severas em soldas e baterias (como cádmio, chumbo e mercúrio) que percolam no chorume, acumulando-se nas cadeias tróficas e causando patologias renais e neurológicas."
    ),
    (
        "Qual princípio estabelecido pela Política Nacional de Resíduos Sólidos (Lei Federal nº 12.305/2010) responsabiliza fabricantes pelo recolhimento de eletrônicos descartados?",
        [
            "A Logística Reversa.",
            "A Obsolescência Obrigatória.",
            "A Mineração Subterrânea Irrestrita.",
            "O Descarte em Cavas Abertas.",
            "A Tributação sobre Consumo de Banda Larga."
        ],
        "A",
        "A logística reversa obriga fabricantes, importadores e distribuidores a estruturarem pontos de coleta e canais de retorno de produtos e embalagens pós-consumo, garantindo a reciclagem ou destinação ecológica adequada."
    ),
    (
        "Como a exposição prolongada à luz azul de telas de smartphones e tablets no período noturno prejudica a fisiologia do sono humano?",
        [
            "Inibe a secreção de melatonina pela glândula pineal, desregulando o ciclo circadiano e atrasando o início do sono profundo.",
            "Acelera a produção de insulina pelo pâncreas gerando hipoglicemia aguda e desmaios imediatos.",
            "Destrói as papilas gustativas da língua impedindo a percepção de sabores salgados e amargos.",
            "Estimula a fusão das pálpebras por cicatrização acelerada da córnea ocular.",
            "Bloqueia a absorção de oxigênio pelos alvéolos pulmonares durante o estado de repouso."
        ],
        "A",
        "Células ganglionares retinianas intrinsecamente fotossensíveis captam a luz azul e sinalizam ao núcleo supraquiasmático que ainda é dia, bloqueando a síntese de melatonina e fragmentando a arquitetura do sono restaurador."
    ),
    (
        "Qual mecanismo neuropsicológico é amplamente explorado pelos algoritmos de redes sociais digitais para reter a atenção contínua dos usuários?",
        [
            "O sistema de recompensa cerebral dopaminérgico acionado por reforço intermitente e notificações imprevisíveis.",
            "A emissão de ultrassons audíveis unicamente por crianças que induzem o fechamento das mãos sobre o aparelho.",
            "A hipnose química transmitida pela queima de gases tóxicos na superfície vítrea das telas de toque.",
            "O esfriamento térmico gradual do aparelho celular forçando a pessoa a mantê-lo pressionado contra o peito.",
            "A absorção passiva de vitamina C através do contato das pontas dos dedos com o teclado virtual."
        ],
        "A",
        "Curtidas, comentários e feeds infinitos operam como reforço intermitente dopaminérgico (similar a caça-níqueis de cassinos), liberando picos transitórios de dopamina que induzem checagens compulsivas e dependência comportamental."
    ),
    (
        "O que são as chamadas 'bolhas epistêmicas' (ou bolhas de filtro) geradas por algoritmos de recomendação em plataformas digitais?",
        [
            "Ambientes informacionais fechados onde o usuário recebe apenas conteúdos que confirmam suas crenças prévias, isolando-o de pontos de vista divergentes.",
            "Recintos infláveis de plástico transparente utilizados para proteger computadores contra umidade em data centers.",
            "Programas antivírus que impedem a entrada de mensagens de texto com figuras animadas em conversas privadas.",
            "Câmaras cirúrgicas estéreis utilizadas para realizar exames de ressonância magnética em fetos prematuros.",
            "Dispositivos que filtram o excesso de luz solar impedindo a visibilidade de satélites orbitais a olho nu."
        ],
        "A",
        "Algoritmos maximizam o engajamento priorizando conteúdos que geram reações emocionais e afinidade ideológica; com isso, confinam os indivíduos em ecossistemas de informação polarizados que fomentam a desinformação."
    ),
    (
        "Por que é incorreto supor que a tecnologia digital em nuvem possui pegada ecológica nula e não consome recursos naturais?",
        [
            "Porque os gigantescos data centers que sustentam a nuvem demandam imensa quantidade de energia elétrica contínua e milhões de litros de água para resfriamento.",
            "Porque a nuvem atmosférica real é formada por vapor de mercúrio liberado pelos motores de busca da internet.",
            "Porque as telas de computadores necessitam queimar carvão vegetal moído no interior de suas carcaças plásticas.",
            "Porque a navegação em sites de busca desidrata a atmosfera causando chuvas ácidas imediatas sobre oceanos.",
            "Porque os satélites de telecomunicações consomem todo o oxigênio da camada de ozônio em sua órbita."
        ],
        "A",
        "A computação em nuvem apoia-se em gigantescas instalações físicas de servidores (data centers) que consomem mais de 2% de toda a energia elétrica mundial e demandam água de arrefecimento, gerando impactos ambientais reais."
    ),
    (
        "Qual é a finalidade precípua da Lei Geral de Proteção de Dados Pessoais (LGPD - Lei nº 13.709/2018) em vigor no Brasil?",
        [
            "Regulamentar o tratamento ético de dados pessoais de cidadãos por órgãos públicos e empresas privadas, garantindo privacidade e autodeterminação informativa.",
            "Obrigar todas as pessoas com mais de doze anos a cadastrarem senhas bancárias em murais escolares comunitários.",
            "Proibir terminantemente o uso de computadores e aparelhos celulares em estabelecimentos de saúde e hospitais.",
            "Determinar que todas as mensagens trocadas em aplicativos de conversa sejam lidas e publicadas em diários oficiais.",
            "Tributar a criação de contas de e-mail gratuitas em provedores de serviços educacionais governamentais."
        ],
        "A",
        "A LGPD estabelece parâmetros claros de transparência, consentimento do titular e segurança digital, conferindo direitos de acesso, retificação e exclusão de dados pessoais para conter o uso abusivo de bancos de dados."
    ),
    (
        "O que propõe o paradigma da 'Economia Circular' em oposição ao modelo linear de produção e consumo de bens eletroeletrônicos?",
        [
            "O desenho de produtos duráveis, modulares e facilmente desmontáveis para reparo, reuso e reinserção integral de materiais no ciclo produtivo.",
            "A extração acelerada de minérios raros sem nenhuma preocupação com o esgotamento físico de jazidas naturais.",
            "O envio de todo o lixo tecnológico de países ricos para aterros a céu aberto em nações do continente africano.",
            "A queima de todos os aparelhos eletrônicos velhos em fornos abertos para eliminação rápida de resíduos plásticos.",
            "A proibição do conserto de qualquer aparelho quebrado, exigindo a compra de novos itens a cada seis meses."
        ],
        "A",
        "Diferente do modelo linear (extrair-produzir-descartar), a economia circular baseia-se no princípio 'do berço ao berço' (cradle to cradle), priorizando o ecodesign, a intercambialidade de módulos e a reciclagem completa de componentes."
    ),
    (
        "Qual hábito individual contribui diretamente para a redução dos impactos socioambientais da era digital e para a preservação de recursos minerais?",
        [
            "Prolongar a vida útil de smartphones e notebooks através de capas protetoras, manutenção preventiva e descarte em pontos de entrega voluntária credenciados.",
            "Trocar de aparelho celular anualmente sempre que uma nova versão cosmética for veiculada na propaganda comercial.",
            "Jogar baterias de lítio inchadas e fones de ouvido quebrados na lixeira de resíduos orgânicos domiciliares.",
            "Comprar produtos eletrônicos falsificados importados que não possuem selo de conformidade da Anatel ou Inmetro.",
            "Imprimir em papel sulfite todas as páginas da internet consultadas durante a preparação de pesquisas escolares."
        ],
        "A",
        "A extensão da vida útil de aparelhos retarda a demanda por mineração agressiva de minerais raros (como cobalto e lítio) e reduz o volume de lixo tóxico descartado, enquanto a entrega em PEVs viabiliza a reciclagem formal."
    )
]

questoes_intermediarias = [
    (
        "Durante a avaliação de um paciente idoso com queixa de perda de força motora no braço e desvio de rima labial, a equipe de neurologia optou pela realização emergencial de uma Tomografia Computadorizada de Crânio sem contraste. Qual é a principal justificativa clínica para a escolha prioritária da TC nesse cenário agudo?",
        [
            "Permite diferenciar com extrema rapidez (em poucos minutos) um Acidente Vascular Cerebral Isquêmico de um AVC Hemorrágico, orientando a trombólise imediata.",
            "Apresenta custo de aquisição nulo e funciona mesmo sem nenhuma conexão com a rede de distribuição de energia elétrica.",
            "Elimina a necessidade de exames de sangue ou de aferição contínua da pressão arterial sistêmica na sala de choque.",
            "Aplica ondas de calor que dissolvem espontaneamente qualquer coágulo no interior da artéria cerebral média.",
            "Garante a cura definitiva do paciente sem necessidade de internação hospitalar ou acompanhamento clínico futuro."
        ],
        "A",
        "A TC de crânio é o padrão ouro na urgência vascular aguda pela rapidez na detecção de sangue (sangramentos agudos aparecem hiperdensos e brancos), permitindo ao médico intervir com trombolíticos em tempo hábil caso o AVC seja isquêmico."
    ),
    (
        "Em uma comunidade isolada do interior do Amazonas, um ribeirinho apresentou dor torácica opressiva irradiada para a mandíbula. O posto de saúde municipal realizou um eletrocardiograma digital e acionou a central de telemedicina do Hospital Universitário a 800 km de distância. Em 8 minutos, o cardiologista emitiu o laudo confirmando Infarto Agudo do Miocárdio e orientou a infusão de trombolítico. Que princípio doutrinário do SUS essa intervenção tecnológica materializou?",
        [
            "O Princípio da Equidade e da Universalidade, rompendo barreiras geográficas e garantindo assistência especializada qualificada a populações distantes.",
            "A Privatização seletiva dos leitos hospitalares com repasse de cobranças financeiras aos moradores ribeirinhos.",
            "A Centralização dos serviços de saúde apenas nas grandes capitais com desativação de postos municipais rurais.",
            "A Substituição da atenção primária por inteligência artificial desprovida de qualquer supervisão médica humana.",
            "A Focalização exclusiva em atendimentos paliativos sem oferta de intervenções terapêuticas resolutivas."
        ],
        "A",
        "A telecardiologia leva a perícia médica especializada até as áreas mais desprovidas de infraestrutura, reduzindo assimetrias regionais e assegurando atendimento oportuno segundo as necessidades reais do cidadão (equidade e universalidade)."
    ),
    (
        "O sistema DETER (Detecção de Desmatamento em Tempo Real) do INPE utiliza imagens de sensores orbitais para emitir alertas diários com resolução espacial de 60 metros. Em períodos chuvosos na Amazônia, a cobertura contínua de nuvens limita sensores ópticos convencionais. Qual tecnologia de sensoriamento remoto supera essa limitação atmosférica?",
        [
            "Satélites equipados com Radar de Abertura Sintética (SAR), cujas micro-ondas transpassam a camada de nuvens e névoas dia e noite.",
            "Telescópios espaciais posicionados fora da órbita da Terra que fotografam a floresta através da ionosfera estelar.",
            "Balões meteorológicos inflados com hidrogênio que capturam imagens exclusivamente na faixa da luz verde visível.",
            "Câmeras de infravermelho instaladas nos cascos de embarcações fluviais que navegam pelos igarapés menores.",
            "Drones movidos a energia solar que sobrevoam apenas acima das nuvens sem contato visual com o solo vegetal."
        ],
        "A",
        "As micro-ondas emitidas pelo radar possuem comprimentos de onda milimétricos e centimétricos que não são espalhados pelas gotículas de água das nuvens, permitindo a geração de imagens da superfície terrestre sob qualquer condição meteorológica."
    ),
    (
        "Um produtor de soja em Rio Verde (GO) adotou o uso de drones com sensores multiespectrais para calcular o Índice de Vegetação por Diferença Normalizada (NDVI). Ao mapear uma lavoura de 1.000 hectares, o software identificou que apenas 50 hectares apresentavam estresse hídrico e ataque inicial de lagartas. Qual é o ganho ecológico e produtivo da aplicação orientada por esse diagnóstico?",
        [
            "Redução substancial de defensivos químicos e água, evitando a contaminação de 95% da lavoura e prevenindo o envenenamento de mananciais vizinhos.",
            "Eliminação definitiva de todas as espécies de aves e mamíferos que habitam os bosques ciliares da bacia hidrográfica.",
            "Aumento da taxa de evapotranspiração do solo acelerando a erosão laminar em áreas de encostas íngremes.",
            "Necessidade de queimar toda a palhada remanescente da lavoura para eliminação de pragas por calor intenso.",
            "Aumento de dez vezes no volume total de fertilizantes sintéticos aplicados por aviação agrícola."
        ],
        "A",
        "Ao identificar e georreferenciar com exatidão a mancha de 50 hectares afetada (5% da área), o produtor aplica insumos apenas onde necessário, reduzindo em 95% o volume de agroquímicos descartados no ambiente circundante."
    ),
    (
        "A indústria de smartphones tem sido alvo de debates legislativos globais sobre o movimento 'Right to Repair' (Direito ao Reparo). Quais barreiras técnicas deliberadamente impostas por fabricantes dificultam o conserto de aparelhos por oficinas independentes?",
        [
            "Uso de parafusos com desenhos proprietários exclusivos, colagem química de baterias ao chassi e bloqueio eletrônico de peças substituídas por software.",
            "Disponibilização pública de manuais técnicos detalhados e esquemas de circuitos em sites abertos de acesso irrestrito.",
            "Padronização universal de conectores elétricos e uso exclusivo de baterias encaixáveis sem cola ou ferramentas especiais.",
            "Venda direta de telas e botões de reposição a preços de custo para qualquer usuário consumidor interessado.",
            "Garantia de atualização gratuita de sistemas operacionais durante o período mínimo de vinte anos consecutivos."
        ],
        "A",
        "Fabricantes frequentemente empregam fixação adesiva permanente de acumuladores de energia e ferramentas exclusivas, além de exigir pareamento digital de números de série de peças por software, inviabilizando reparos autônomos acessíveis."
    ),
    (
        "Em uma investigação toxicológica em uma vila periférica próxima a um depósito ilegal de carcaças eletrônicas, constatou-se que crianças apresentavam déficit de aprendizado e anemia associados a níveis elevados de chumbo no sangue. De quais componentes do lixo eletrônico esse metal pesado é tradicionalmente originário?",
        [
            "Das ligas de solda metálica utilizadas para fixar componentes nas placas de circuito impresso e de vidros de tubos de raios catódicos antigos.",
            "Das folhas de papelão celulósico utilizadas para embalar as carcaças externas de teclados plásticos.",
            "Dos cabos de fibra óptica de sílica pura empregados na conexão de internet de alta velocidade doméstica.",
            "Das capas protetoras de borracha de silicone vulcanizada utilizadas em fones de ouvido portáteis.",
            "Dos ímãs permanentes de neodímio instalados nos pequenos alto-falantes de microfones digitais."
        ],
        "A",
        "A solda tradicional em eletrônica é uma liga estanhada rica em chumbo ($\text{Pb}$); quando os componentes são expostos a queimadas ou à acidez do chorume, o chumbo percola e atinge a água de consumo, exercendo efeitos neurotóxicos irreversíveis."
    ),
    (
        "Um estudo de neurociência avaliou adolescentes que utilizavam smartphones por mais de 6 horas diárias, comparando-os com jovens que limitavam o uso recreativo a 1 hora diária. O grupo de uso excessivo apresentou redução no volume de substância cinzenta no córtex pré-frontal e escores elevados de ansiedade social. Que função cognitiva superior é primariamente afetada por essas alterações no córtex pré-frontal?",
        [
            "O controle inibitório de impulsos, a capacidade de foco atencional sustentado, o planejamento de metas e a regulação emocional.",
            "A condução mecânica de impulsos elétricos nos nervos ciáticos que coordenam o reflexo patelar nas pernas.",
            "A capacidade das papilas dérmicas da palma da mão de sintetizar pigmentos de melanina protetores contra queimaduras.",
            "A secreção de enzimas clorídricas pelas glândulas gástricas durante a digestão de alimentos ricos em amido.",
            "A velocidade de regeneração celular das unhas dos pés após episódios de traumas físicos contundentes."
        ],
        "A",
        "O córtex pré-frontal é o centro executivo do cérebro, responsável pelo autocontrole, concentração deliberada e modulação de respostas afetivas; a sobrecarga de estímulos rápidos e dopaminérgicos compromete a maturação dessas funções executivas."
    ),
    (
        "As plataformas de entrega rápida e transporte de passageiros mediadas por aplicativos utilizam o termo 'gamificação' e algoritmos de gerenciamento de mão de obra. Sob a ótica da sociologia do trabalho, quais impactos essa tecnologia gera sobre as condições de trabalho desses profissionais?",
        [
            "Transferência dos riscos operacionais para o trabalhador, ausência de vínculo formal de proteção social e incentivo a jornadas exaustivas sob metas opacas.",
            "Garantia automática de plano de carreira executiva com estabilidade financeira e aposentadoria integral precoce aos vinte anos.",
            "Redução compulsória da jornada semanal para o limite máximo de quinze horas com manutenção de renda salarial elevada.",
            "Distribuição igualitária dos lucros societários da empresa multinacional de tecnologia entre todos os entregadores cadastrados.",
            "Proibição do uso de motocicletas e bicicletas incentivando exclusivamente o deslocamento a pé com limites de peso."
        ],
        "A",
        "A chamada 'uberização' utiliza pontuações e algoritmos para gerenciar o trabalhador sem estabelecer garantias da legislação trabalhista (como descanso semanal remunerado e seguro de acidentes), resultando em jornadas extenuantes e vulnerabilidade social."
    ),
    (
        "Em um hospital metropolitano, uma cirurgia oncológica de retirada de próstata foi realizada por via laparoscópica assistida pelo robô cirúrgico Da Vinci. O cirurgião operou os instrumentos através de joysticks e pedais ergonômicos em um console a três metros da mesa do paciente. Qual mecanismo tecnológico confere segurança motora à pinça cirúrgica dentro do paciente?",
        [
            "Filtros de software que eliminam o tremor fisiológico da mão humana e escalam os movimentos manuais em proporções micrométricas precisas.",
            "Sensores térmicos que cauterizam automaticamente qualquer vaso sanguíneo sem autorização do cirurgião operador.",
            "Motores a combustão interna integrados nas extremidades das pinças que giram brocas de diamante em alta rotação.",
            "Cabos pneumáticos que impedem que a luz da sala cirúrgica incida sobre os órgãos internos do paciente em anestesia.",
            "Algoritmos que decidem de forma autônoma quais órgãos devem ser extirpados sem intervenção do médico especialista."
        ],
        "A",
        "O console cirúrgico robótico processa os gestos manuais do cirurgião através de filtros digitais anti-tremor e reduz a escala de movimento (ex: 5 cm na mão do cirurgião traduzem-se em 1 cm na pinça intracavitária), maximizando a precisão anatômica."
    ),
    (
        "Por que as chamadas 'terras raras' (como neodímio, disprósio e európio) e minerais estratégicos como o cobalto e o lítio são considerados insumos de alta vulnerabilidade geopolítica e socioambiental na cadeia de transição tecnológica?",
        [
            "Porque sua mineração é altamente concentrada em poucos países, frequentemente atrelada a passivos ecológicos severos e conflitos humanos em jazidas.",
            "Porque são compostos sintéticos produzidos exclusivamente por algas marinhas em cultivo de águas profundas no Ártico.",
            "Porque esses minerais perdem suas propriedades químicas condutoras de eletricidade quando expostos ao ar atmosférico seco.",
            "Porque são os únicos materiais capazes de substituir a água potável no resfriamento de turbinas de usinas nucleares.",
            "Porque sua extração é proibida por tratados globais da ONU sob a justificativa de que são elementos radioativos emissores de antimatéria."
        ],
        "A",
        "Baterias e ímãs de alta performance de turbinas eólicas e carros elétricos exigem elementos cuja extração gera grande degradação de paisagens e lençóis hídricos, além de forte dependência geopolítica de rotas de fornecimento restritas."
    ),
    (
        "Em um município de médio porte, a implantação de uma plataforma de Prontuário Eletrônico do Cidadão (PEC) integrada em todas as Unidades Básicas de Saúde (UBS) eliminou as fichas de papel. Como essa transição digital aprimora a qualidade da assistência e a vigilância epidemiológica?",
        [
            "Permite o acesso instantâneo ao histórico vacinal, exames e medicamentos de cada usuário em qualquer unidade, agilizando notificações sanitárias automáticas.",
            "Obriga a equipe de enfermagem a duplicar todas as informações clínicas manualmente em cadernos físicos de capa dura.",
            "Impede que pacientes portadores de doenças crônicas retirem medicamentos gratuitos na farmácia municipal de saúde.",
            "Substitui as consultas médicas de rotina por questionários automatizados respondidos sem avaliação de sinais vitais.",
            "Apaga os dados cadastrais dos moradores a cada noventa dias para poupar espaço em discos rígidos locais."
        ],
        "A",
        "O prontuário eletrônico unificado integra o histórico longitudinal de saúde do paciente, evitando duplicação de exames caros, interações medicamentosas perigosas e alertando a vigilância sanitária em tempo real sobre surtos de endemias."
    ),
    (
        "Qual é o impacto da proliferação de 'deepfakes' (vídeos e áudios sintéticos hiper-realistas gerados por inteligência artificial) sobre a confiança pública e a saúde coletiva?",
        [
            "Pode simular falsamente autoridades médicas e científicas recomendando tratamentos ineficazes ou desestimulando a vacinação, comprometendo a saúde pública.",
            "Aumenta a velocidade de conexão da internet de banda larga em regiões montanhosas com relevo acidentado.",
            "Reduz os custos de fabricação de computadores quânticos por meio da simplificação de algoritmos de decodificação.",
            "Substitui com perfeição os exames de biópsia patológica em tecidos tumorais suspeitos de malignidade.",
            "Permite que pacientes com paralisia motora recuperem a função dos membros inferiores instantaneamente."
        ],
        "A",
        "Ao forjar declarações de cientistas ou figuras públicas com realismo audiovisual indistinguível a olho nu, os deepfakes minam a credibilidade das instituições sanitárias e amplificam a hesitação vacinal e a automedicação prejudicial."
    ),
    (
        "Durante a pandemia de COVID-19, o fechamento temporário de escolas físicas destacou as limitações da educação remota emergencial. Qual aspecto pedagógico insubstituível da escola física demonstrou ser de difícil reprodução exclusiva pelas telas digitais?",
        [
            "A socialização interpessoal presencial, o desenvolvimento socioemocional entre pares e a mediação pedagógica com equidade de estímulos e merenda escolar.",
            "A velocidade de digitação em teclados mecânicos durante a realização de testes padronizados de múltipla escolha.",
            "A capacidade de armazenar arquivos em formato PDF em pastas virtuais compartilhadas em nuvem comercial.",
            "O acesso a plataformas de jogos eletrônicos que estimulam reflexos motores em disputas esportivas digitais.",
            "A eliminação do cansaço visual através da leitura de textos em telas de cristal líquido sob iluminação fluorescente."
        ],
        "A",
        "A escola física é um espaço de convivência democrática, apoio emocional, segurança alimentar e interação humana direta; a tecnologia apoia o aprendizado, mas não substitui a riqueza socializadora e humanizadora do ambiente escolar."
    ),
    (
        "Um município implantou lâmpadas de iluminação pública inteligentes com sensores de movimento e comunicação sem fio em posteamento viário. O sistema reduz a potência luminosa em 70% na ausência de pedestres e veículos, voltando à potência máxima ao detectar aproximação. Quais benefícios integrados essa tecnologia de 'cidade inteligente' (smart city) proporciona?",
        [
            "Economia substancial de energia elétrica pública, redução de emissões indiretas e preservação da segurança pública dos cidadãos.",
            "Aumento em cinco vezes no valor das contas de iluminação pagas por famílias inscritas em programas sociais.",
            "Atração deliberada de insetos vetores de doenças para o interior de dormitórios residenciais vizinhos.",
            "Desativação de todos os semáforos de trânsito em cruzamentos perigosos da malha viária central.",
            "Proibição do tráfego de pedestres no período noturno em calçadas monitoradas pelos sensores."
        ],
        "A",
        "A automação inteligente da iluminação racionaliza o consumo energético municipal, reduz custos operacionais da prefeitura e diminui a poluição luminosa sem comprometer a vigilância e a segurança de transeuntes."
    ),
    (
        "Como a reciclagem hidrometalúrgica de placas de circuito impresso de computadores e smartphones contribui para a sustentabilidade da mineração global?",
        [
            "Permite recuperar com alta pureza ouro, prata, cobre e paládio de fontes secundárias, reduzindo a necessidade de abertura de novas lavras minerais predatórias.",
            "Exige a queima de toneladas de lenha de matas nativas para fundir os plásticos das carcaças externas.",
            "Transforma os metais pesados em gases nobres leves que são liberados diretamente na estratosfera terrestre.",
            "Elimina a condutividade elétrica dos metais reciclados tornando-os utilizáveis apenas na fabricação de tintas.",
            "Provoca a esterilização definitiva de todos os aquíferos subterrâneos localizados em um raio de cem quilômetros."
        ],
        "A",
        "Uma tonelada de placas eletrônicas velhas pode conter dezenas de vezes mais ouro e cobre por unidade de massa do que uma tonelada de minério extraído de jazidas naturais; reciclá-las poupa energia, água e paisagens naturais."
    ),
    (
        "Em um centro de diagnóstico, um paciente com prótese metálica ferromagnética antiga no fêmur foi contraindicado para realizar Ressonância Magnética. Qual é o perigo físico real associado à realização de RMN nesse paciente?",
        [
            "O campo magnético ultrapotente do aparelho pode exercer forças de tração mecânica e aquecimento induzido sobre a peça metálica, provocando lesões teciduais graves.",
            "O feixe de raios gama emitido pela bobina de RMN pode desintegrar o titânio da prótese transformando-o em vapor tóxico.",
            "A prótese pode sofrer corrosão química imediata pelo contato com a luz fluorescente da sala de exames.",
            "O exame de RMN fará com que o paciente perca todos os dentes naturais por descalcificação óssea espontânea.",
            "O aparelho de ressonância sofrerá curto-circuito explodindo todo o edifício hospitalar em segundos."
        ],
        "A",
        "O campo magnético principal da RMN (de 1,5 a 3,0 Tesla) comporta-se como um imã colossal que atrai materiais ferromagnéticos com extrema violência mecânica e pode induzir correntes de Foucault térmicas, gerando queimaduras internas severas."
    ),
    (
        "Qual é o impacto da 'infodemia' (excesso descontrolado de informações, boatos e desinformação na internet) sobre as decisões de saúde de famílias durante epidemias infecciosas?",
        [
            "Gera sobrecarga cognitiva, confusão e desconfiança em orientações de autoridades sanitárias, levando à recusa de vacinas e adoção de práticas perigosas.",
            "Aumenta a precisão das buscas bibliográficas em bibliotecas virtuais de medicina baseada em evidências.",
            "Estimula as pessoas a consultarem exclusivamente manuais de infectologia publicados por sociedades científicas renomadas.",
            "Elimina a propagação de bactérias na água através da emissão contínua de ondas de alta frequência por roteadores Wi-Fi.",
            "Diminui os índices de estresse emocional em gestantes e idosos ao fornecer respostas mágicas e fáceis para problemas complexos."
        ],
        "A",
        "A infodemia dificulta a distinção entre fontes confiáveis e fake news manipuladoras; diante do excesso de ruído e teorias da conspiração, muitas pessoas abandonam precauções científicas comprovadas, agravando a transmissão comunitária."
    ),
    (
        "O uso de inteligência artificial generativa em pesquisas escolares oferece apoio à elaboração de resumos e esclarecimento de dúvidas. Contudo, qual cuidado metodológico indispensável o estudante deve adotar ao utilizar essas ferramentas?",
        [
            "Checar criticamente os fatos em fontes bibliográficas confiáveis e referências oficiais, prevenindo a aceitação de alucinações e erros factuais dos modelos.",
            "Copiar e colar o texto gerado integralmente sem leitura prévia ou citação da ferramenta utilizada.",
            "Considerar que qualquer resposta emitida por um modelo de IA é uma verdade científica inquestionável e imutável.",
            "Evitar ler livros impressos ou artigos acadêmicos sob a justificativa de que a IA substitui a capacidade de pensar.",
            "Acreditar que os modelos computacionais possuem sentimentos humanos e consciência moral autônoma."
        ],
        "A",
        "Modelos de linguagem estatísticos operam por predição probabilística de palavras e podem produzir informações aparentemente verossímeis, mas factualmente falsas (alucinações), exigindo espírito crítico e conferência em fontes primárias."
    ),
    (
        "Por que as chamadas baterias de íon de lítio de celulares e notebooks não devem ser descartadas em lixeiras convencionais nem compactadas em caminhões de lixo doméstico?",
        [
            "Porque o rompimento mecânico ou perfuração da bateria pode provocar curto-circuito interno, fuga térmica e incêndios espontâneos graves com liberação de gases tóxicos.",
            "Porque o lítio metálico em contato com cascas de frutas se transforma em fertilizante nitrogenado de alta absorção.",
            "Porque os caminhões de lixo possuem ímãs que descarregam a energia elétrica das baterias para movimentar seus motores.",
            "Porque a presença de baterias na água do chorume acelera a digestão anaeróbia eliminando todos os odores da decomposição.",
            "Porque as baterias emitem radiação alfa que desintegra as rodas de borracha dos veículos coletores urbanos."
        ],
        "A",
        "Baterias de lítio contêm solventes inflamáveis e eletrólitos instáveis; ao sofrerem compressão mecânica ou esmagamento na prensa de caminhões de lixo ou aterros, entram em combustão violenta, provocando incêndios difíceis de controlar."
    ),
    (
        "Em um projeto de intervenção ambiental escolar, alunos propuseram a instalação de um Ponto de Entrega Voluntária (PEV) para lixo eletrônico na escola e organizaram oficinas de conserto de cabos e periféricos. Qual competência geral da BNCC essa ação pedagógica materializa diretamente?",
        [
            "O exercício da cidadania, do pensamento crítico, da responsabilidade socioambiental e do consumo consciente por meio da resolução colaborativa de problemas locais.",
            "A preparação de mão de obra fabril para linhas de montagem industrial sem pensamento reflexivo.",
            "A comercialização com fins lucrativos de sucatas metálicas para financiamento de festas estudantis particulares.",
            "A substituição do currículo acadêmico científico por treinamento mecânico de soldagem com estanho sem segurança.",
            "A renúncia ao uso de qualquer dispositivo eletrônico digital por toda a comunidade escolar para o resto da vida."
        ],
        "A",
        "A iniciativa articula ciência aplicada, sustentabilidade, ecologia industrial e compromisso social, capacitando os estudantes a atuarem de forma protagonista no enfrentamento dos desafios contemporâneos da sociedade tecnológica."
    )
]

questoes_dificeis = [
    (
        "Em um município de $60.000 \\text{ habitantes}$, a vigilância ambiental estimou que a geração média per capita de lixo eletrônico (REEE) é de $8{,}0 \\text{ kg por habitante ao ano}$. Atualmente, apenas $15\\%$ desse material é descartado em Pontos de Entrega Voluntária (PEV) e reciclado pela logística reversa, enquanto o restante ($85\\%$) acaba incorretamente em lixões ou aterros comuns. Sabendo que cada tonelada de circuitos e componentes eletrônicos descartados contém em média $120 \\text{ gramas de ouro puro}$, $1{,}50 \\text{ kg de prata}$ e $250 \\text{ kg de cobre}$, calcule a massa total anual de resíduos eletrônicos desviada da reciclagem e a massa de ouro e cobre que deixa de ser recuperada pelo município a cada ano:",
        [
            "Massa de 408 toneladas de e-waste descartadas incorretamente por ano, resultando na perda anual de 48,96 kg de ouro puro e 102 toneladas de cobre de alto valor estratégico.",
            "Massa de 480 toneladas de e-waste e perda de 57,6 kg de ouro e 120 toneladas de cobre.",
            "Massa de 72 toneladas de e-waste e perda de 8,64 kg de ouro e 18 toneladas de cobre.",
            "Massa de 204 toneladas de e-waste e perda de 24,48 kg de ouro e 51 toneladas de cobre.",
            "Massa de 40,8 toneladas de e-waste e perda de 4,89 kg de ouro e 10,2 toneladas de cobre."
        ],
        "A",
        r"**Etapa 1: Determinação da massa de resíduos eletrônicos perdida sem reciclagem.**" + "\n" + r"Geração anual total: $60.000 \text{ hab} \times 8{,}0 \text{ kg/hab/ano} = 480.000 \text{ kg/ano} = 480 \text{ toneladas/ano}$." + "\n" + r"Fração não reciclada ($85\%$):" + "\n" + r"$$M_{\text{perdida}} = 480 \text{ toneladas} \times 0{,}85 = 408 \text{ toneladas de e-waste descartadas no lixo comum}$$",
        r"**Etapa 2: Cálculo dos metais preciosos e industriais desperdiçados.**" + "\n" + r"Massa de ouro puro não recuperada:" + "\n" + r"$$M_{\text{ouro}} = 408 \text{ toneladas} \times 120 \text{ g/tonelada} = 48.960 \text{ gramas} = 48{,}96 \text{ kg de ouro}$$" + "\n" + r"Massa de cobre:" + "\n" + r"$$M_{\text{cobre}} = 408 \text{ toneladas} \times 250 \text{ kg/tonelada} = 102.000 \text{ kg} = 102{,}0 \text{ toneladas de cobre}$$" + "\n" + r"A ausência de logística reversa eficiente desperdiça quase 49 kg de ouro e 102 toneladas de cobre anualmente em uma cidade média, além de contaminar o solo com ligas de solda tóxicas."
    ),
    (
        "Um data center de médio porte que hospeda serviços em nuvem opera com $2.000 \\text{ servidores}$ de alta performance consumindo uma potência elétrica contínua de $800 \\text{ W por servidor}$. O sistema de refrigeração e infraestrutura consome energia adicional equivalente a um índice PUE (*Power Usage Effectiveness*) de $1{,}50$ (ou seja, para cada 1,00 W consumido pelos computadores, consome-se $1{,}50 \\text{ W de energia total}$ na instalação). O sistema de arrefecimento evaporativo consome em média $2{,}0 \\text{ litros de água pura}$ para cada $1 \\text{ kWh}$ de energia total consumida. Calcule o consumo total diário de energia elétrica do data center em megawatts-hora (MWh/dia) e o volume diário de água evaporada em metros cúbicos (m³/dia):",
        [
            "Consumo total de 57,6 MWh de energia elétrica por dia e evaporação diária de 115,2 metros cúbicos de água (115.200 litros/dia) nos sistemas de resfriamento térmico.",
            "Consumo de 38,4 MWh por dia e evaporação de 76,8 metros cúbicos de água.",
            "Consumo de 115,2 MWh por dia e evaporação de 230,4 metros cúbicos de água.",
            "Consumo de 28,8 MWh por dia e evaporação de 57,6 metros cúbicos de água.",
            "Consumo de 5,76 MWh por dia e evaporação de 11,52 metros cúbicos de água."
        ],
        "A",
        r"**Etapa 1: Cálculo da potência total do data center e da energia consumida em 24 horas.**" + "\n" + r"Potência dos servidores: $P_{\text{TI}} = 2.000 \times 800 \text{ W} = 1.600.000 \text{ W} = 1.600 \text{ kW} = 1{,}60 \text{ MW}$." + "\n" + r"Com PUE de $1{,}50$, a potência total requerida pela instalação é:" + "\n" + r"$$P_{\text{total}} = 1{,}60 \text{ MW} \times 1{,}50 = 2{,}40 \text{ MW}$$" + "\n" + r"Energia elétrica diária ($24 \text{ horas}$):" + "\n" + r"$$E_{\text{dia}} = 2{,}40 \text{ MW} \times 24 \text{ h} = 57{,}6 \text{ MWh/dia} = 57.600 \text{ kWh/dia}$$",
        r"**Etapa 2: Determinação do consumo volumétrico diário de água de refrigeração.**" + "\n" + r"$$V_{\text{água}} = 57.600 \text{ kWh} \times 2{,}0 \text{ L/kWh} = 115.200 \text{ litros/dia} = 115{,}2 \text{ m}^3\text{/dia}$$" + "\n" + r"Esse cálculo desmistifica a crença de que a tecnologia digital é imaterial: a infraestrutura em nuvem gera pegadas hídricas e elétricas massivas que exigem eficiência energética e energias renováveis."
    ),
    (
        "Em um hospital regional, o setor de radiologia realiza exames de tomografia computadorizada (TC) de tórax com dose média de radiação efetiva de $7{,}0 \\text{ mSv}$ (milissevertt) por exame, enquanto uma radiografia de tórax convencional simples emite apenas $0{,}070 \\text{ mSv}$. Sabendo que a radiação ionizante natural de fundo que um ser humano recebe do ambiente (raios cósmicos e solo) é de cerca de $2{,}40 \\text{ mSv ao ano}$, calcule a razão de dose entre uma única tomografia e uma radiografia simples, e a quantos anos de radiação natural de fundo equivale a realização de uma única TC de tórax:",
        [
            "A TC emite dose 100 vezes superior à radiografia simples e equivale a aproximadamente 2,92 anos de radiação ambiental natural acumulada.",
            "A TC emite dose 10 vezes superior e equivale a 1 ano de radiação natural.",
            "A TC emite dose 1.000 vezes superior e equivale a 29,2 anos de radiação natural.",
            "A TC emite dose 50 vezes superior e equivale a 5 anos de radiação natural.",
            "A TC emite dose idêntica e equivale a 0,5 ano de radiação natural."
        ],
        "A",
        r"**Etapa 1: Comparação direta entre a dose de TC e a radiografia convencional.**" + "\n" + r"Dose da Tomografia: $D_{\text{TC}} = 7{,}0 \text{ mSv}$." + "\n" + r"Dose da Radiografia simples: $D_{\text{RX}} = 0{,}070 \text{ mSv}$." + "\n" + r"$$\text{Razão} = \frac{7{,}0 \text{ mSv}}{0{,}070 \text{ mSv}} = 100 \text{ vezes}$$",
        r"**Etapa 2: Comparação com a radiação cósmico-geológica de fundo anual.**" + "\n" + r"Taxa natural anual: $2{,}40 \text{ mSv/ano}$." + "\n" + r"$$\text{Equivalência} = \frac{7{,}0 \text{ mSv}}{2{,}40 \text{ mSv/ano}} \approx 2{,}917 \approx 2{,}92 \text{ anos de exposição natural}$$" + "\n" + r"Embora a TC seja uma tecnologia diagnóstica salvadora em emergências, seu uso deve ser pautado no princípio da justificação médica e radioproteção (ALARA), evitando exposições ionizantes desnecessárias."
    ),
    (
        "Um satélite de monitoramento ambiental do INPE equipado com sensor de alta resolução orbita a Terra a uma altitude de $700 \\text{ km}$ com velocidade orbital constante de $v = 7{,}50 \\text{ km/s}$ ($27.000 \\text{ km/h}$). O sensor cobre uma faixa contínua de varredura terrestre de largura $L = 60 \\text{ km}$ capturando imagens com resolução espectral de desmatamento. Calcule a área territorial escaneada pelo satélite a cada segundo em quilômetros quadrados (km²/s) e a área total monitorada em um único minuto de passagem contínua em hectares (sabendo que $1 \\text{ km}^2 = 100 \\text{ hectares}$):",
        [
            "Taxa de varredura de 450 km² por segundo, monitorando uma área total de 27.000 km² (2.700.000 hectares) em apenas 1 minuto de sobrevoo orbital contínuo.",
            "Taxa de 45 km² por segundo e área de 270.000 hectares em 1 minuto.",
            "Taxa de 900 km² por segundo e área de 5.400.000 hectares em 1 minuto.",
            "Taxa de 150 km² por segundo e área de 900.000 hectares em 1 minuto.",
            "Taxa de 60 km² por segundo e área de 360.000 hectares em 1 minuto."
        ],
        "A",
        r"**Etapa 1: Cálculo da taxa de varredura superficial por segundo.**" + "\n" + r"Largura da faixa: $L = 60 \text{ km}$." + "\n" + r"Deslocamento linear por segundo: $\Delta s = 7{,}50 \text{ km}$." + "\n" + r"$$\text{Área/segundo} = L \times \Delta s = 60 \text{ km} \times 7{,}50 \text{ km/s} = 450 \text{ km}^2\text{/s}$$",
        r"**Etapa 2: Determinação da área total varrida em 1 minuto (60 segundos).**" + "\n" + r"Área em km²:" + "\n" + r"$$A = 450 \text{ km}^2\text{/s} \times 60 \text{ s} = 27.000 \text{ km}^2$$" + "\n" + r"Convertendo para hectares ($1 \text{ km}^2 = 100 \text{ ha}$):" + "\n" + r"$$A_{\text{ha}} = 27.000 \times 100 = 2.700.000 \text{ hectares em 60 segundos}$$" + "\n" + r"A alta velocidade orbital combinada à óptica de precisão possibilita fiscalizar biomas continentais inteiros em poucos dias de trânsito orbital."
    ),
    (
        "Na análise econômica de uma fazenda de grãos de $2.000 \\text{ hectares}$, a pulverização convencional de defensivos agrícolas por avião sem telemetria custava em média 120,00 reais por hectare a cada aplicação, com 5 pulverizações anuais preventivas homogêneas em toda a área. A fazenda investiu 300.000,00 reais na aquisição de drones agrícolas com câmeras multiespectrais e pulverização localizada por inteligência artificial, que reduziu o uso de agrotóxicos em $70\\%$ nos anos seguintes. Calcule o custo operacional anual antigo e o novo custo com a tecnologia, e determine em quantos anos a economia gerada amortiza integralmente o investimento inicial:",
        [
            "Custo antigo de 1.200.000,00 reais/ano, novo custo de 360.000,00 reais/ano (economia de 840.000,00 reais/ano) amortizando o investimento em menos de 5 meses (0,36 ano).",
            "Custo antigo de 600.000,00 reais e novo de 300.000,00 reais, amortizando em 1 ano.",
            "Custo antigo de 2.400.000,00 reais e novo de 720.000,00 reais, amortizando em 2 anos.",
            "Custo antigo de 1.200.000,00 reais e novo de 600.000,00 reais, amortizando em 6 meses.",
            "Custo antigo de 500.000,00 reais e novo de 150.000,00 reais, amortizando em 1,5 ano."
        ],
        "A",
        r"**Etapa 1: Cálculo dos custos anuais antes e após a agricultura de precisão.**" + "\n" + r"Custo convencional prévio:" + "\n" + r"$$\text{Custo}_0 = 2.000 \text{ ha} \times 120{,}00 \text{ reais/ha} \times 5 \text{ aplicações} = 1.200.000{,}00 \text{ reais/ano}$$" + "\n" + r"Com redução de $70\%$ no consumo de químicos pela aplicação em alvos precisos:" + "\n" + r"$$\text{Custo}_1 = 1.200.000{,}00 \times (1 - 0{,}70) = 1.200.000{,}00 \times 0{,}30 = 360.000{,}00 \text{ reais/ano}$$" + "\n" + r"Economia anual:" + "\n" + r"$$\Delta C = 1.200.000{,}00 - 360.000{,}00 = 840.000{,}00 \text{ reais economizados/ano}$$",
        r"**Etapa 2: Determinação do tempo de amortização do investimento (Payback).**" + "\n" + r"Investimento: 300.000,00 reais." + "\n" + r"$$\text{Payback} = \frac{300.000{,}00 \text{ reais}}{840.000{,}00 \text{ reais/ano}} \approx 0{,}357 \text{ ano} \approx 4{,}3 \text{ meses}$$" + "\n" + r"A tecnologia alinha sustentabilidade ecológica à rentabilidade econômica rápida, reduzindo drasticamente o aporte de poluentes organossintéticos na bacia hidrográfica."
    ),
    (
        "Um estudo de telemedicina cardiológica avaliou o atendimento de $500 \\text{ pacientes}$ com suspeita de infarto em cidades pequenas sem cardiologistas residentes. Antes da telemedicina, todos os 500 pacientes eram transferidos de ambulância para o hospital da capital a um custo de transporte de 800,00 reais por viagem e tempo médio de transferência de $4{,}0 \\text{ horas}$. Com o eletrocardiograma digital laudado em 10 minutos por telemedicina, confirmou-se que apenas $60 \\text{ pacientes}$ tinham realmente infarto agudo e necessitavam de transferência urgente, enquanto $440 \\text{ pacientes}$ foram tratados com segurança na própria UBS local. Calcule o custo anterior de transporte de todos os pacientes e o novo custo com a triagem por telemedicina, determinando a economia financeira bruta obtida:",
        [
            "Custo anterior de 400.000,00 reais, novo custo de 48.000,00 reais e economia financeira de 352.000,00 reais gerada aos cofres públicos municipais.",
            "Custo anterior de 200.000,00 reais, novo de 24.000,00 reais e economia de 176.000,00 reais.",
            "Custo anterior de 500.000,00 reais, novo de 60.000,00 reais e economia de 440.000,00 reais.",
            "Custo anterior de 400.000,00 reais, novo de 100.000,00 reais e economia de 300.000,00 reais.",
            "Custo anterior de 80.000,00 reais, novo de 4.800,00 reais e economia de 75.200,00 reais."
        ],
        "A",
        r"**Etapa 1: Comparação dos custos de transporte assistencial.**" + "\n" + r"Custo anterior (500 transferências de ambulância):" + "\n" + r"$$\text{Custo}_0 = 500 \times 800{,}00 \text{ reais} = 400.000{,}00 \text{ reais}$$" + "\n" + r"Novo custo (apenas 60 transferências justificadas clinicamente):" + "\n" + r"$$\text{Custo}_1 = 60 \times 800{,}00 \text{ reais} = 48.000{,}00 \text{ reais}$$",
        r"**Etapa 2: Determinação da economia orçamentária para a saúde.**" + "\n" + r"$$\text{Economia} = 400.000{,}00 - 48.000{,}00 = 352.000{,}00 \text{ reais}$$" + "\n" + r"Além da expressiva economia financeira de 352 mil reais, o diagnóstico rápido poupou 440 pacientes do desgaste físico de viagens penosas e permitiu aos 60 infartados receberem medicação trombolítica imediata."
    ),
    (
        "Em um teste de vida útil acelerada de baterias de íon de lítio de smartphones de $4.000 \\text{ mAh}$ de capacidade nominal, o fabricante projetou a bateria selada para suportar 500 ciclos completos de carga e descarga até que sua capacidade máxima caia para $80\\%$ ($3.200 \\text{ mAh}$). Um usuário típico realiza em média $1{,}25 \\text{ ciclo de carga ao dia}$. Calcule o número de dias e o tempo estimado em anos até que a bateria atinja o limiar de degradação de 80%, forçando a substituição do aparelho caso o fabricante recuse a troca modular da bateria:",
        [
            "Tempo útil de 400 dias (aproximadamente 1,1 ano de uso cotidiano contínuo até a degradação significativa da autonomia energética).",
            "Tempo útil de 500 dias (aproximadamente 1,37 ano).",
            "Tempo útil de 625 dias (aproximadamente 1,71 ano).",
            "Tempo útil de 250 dias (aproximadamente 0,68 ano).",
            "Tempo útil de 800 dias (aproximadamente 2,19 anos)."
        ],
        "A",
        r"**Etapa 1: Cálculo do tempo operacional em dias até 500 ciclos.**" + "\n" + r"Ciclos nominais úteis: $500 \text{ ciclos}$." + "\n" + r"Taxa de uso diário: $1{,}25 \text{ ciclo/dia}$." + "\n" + r"$$t_{\text{dias}} = \frac{500 \text{ ciclos}}{1{,}25 \text{ ciclo/dia}} = 400 \text{ dias}$$",
        r"**Etapa 2: Conversão em anos de uso.**" + "\n" + r"$$t_{\text{anos}} = \frac{400 \text{ dias}}{365 \text{ dias/ano}} \approx 1{,}096 \approx 1{,}1 \text{ ano}$$" + "\n" + r"A selagem adesiva de baterias com vida útil curta de pouco mais de um ano é um clássico exemplo de obsolescência programada técnica, gerando descarte precoce de aparelhos cujos demais circuitos permanecem intactos."
    ),
    (
        "Um estudo sobre a exclusão digital avaliou o desempenho escolar de $1.200 \\text{ estudantes}$ do 7º ano de uma rede municipal durante um semestre de ensino híbrido. Constatou-se que $720 \\text{ alunos}$ possuíam computador próprio e banda larga rápida em casa (Grupo Conectado), enquanto $480 \\text{ alunos}$ não possuíam computador nem acesso à rede domiciliar estável (Grupo Desconectado). Ao término do semestre, $648 \\text{ alunos}$ do Grupo Conectado atingiram nota superior a 7,0, enquanto apenas $144 \\text{ alunos}$ do Grupo Desconectado alcançaram essa nota. Calcule a taxa percentual de sucesso acadêmico em cada grupo e a razão de probabilidade de alto desempenho associada ao acesso digital:",
        [
            "Taxa de sucesso de 90,0% no grupo conectado, 30,0% no grupo desconectado e razão de probabilidade de 3,0 vezes superior para alunos com acesso digital adequado.",
            "Taxa de sucesso de 80,0% no conectado, 40,0% no desconectado e razão de 2,0 vezes.",
            "Taxa de sucesso de 95,0% no conectado, 10,0% no desconectado e razão de 9,5 vezes.",
            "Taxa de sucesso de 70,0% no conectado, 50,0% no desconectado e razão de 1,4 vez.",
            "Taxa de sucesso de 60,0% no conectado, 20,0% no desconectado e razão de 3,0 vezes."
        ],
        "A",
        r"**Etapa 1: Cálculo das taxas de sucesso acadêmico em cada estrato de conectividade.**" + "\n" + r"Grupo Conectado ($N_1 = 720$):" + "\n" + r"$$\text{Sucesso}_1 = \frac{648}{720} \times 100 = 0{,}90 \times 100 = 90{,}0\%$$" + "\n" + r"Grupo Desconectado ($N_2 = 480$):" + "\n" + r"$$\text{Sucesso}_2 = \frac{144}{480} \times 100 = 0{,}30 \times 100 = 30{,}0\%$$",
        r"**Etapa 2: Determinação da razão de chances acadêmicas.**" + "\n" + r"$$\text{Razão} = \frac{90{,}0\%}{30{,}0\%} = 3{,}0$$" + "\n" + r"Alunos com acesso pleno à tecnologia e internet rápida tiveram probabilidade três vezes maior de alto rendimento escolar, demonstrando que a exclusão digital atua como motor de perpetuação da desigualdade educacional."
    ),
    (
        "Em um hospital geral com 10 salas cirúrgicas, a substituição gradual de cirurgias abertas convencionais de hérnia e vesícula biliar por videolaparoscopia e cirurgia robótica minimamente invasiva foi avaliada em $1.000 \\text{ procedimentos anuais}$. Na cirurgia aberta, o tempo médio de internação pós-operatória era de $5{,}0 \\text{ dias}$, com taxa de infecção de sítio cirúrgico de $8{,}0\\%$. Na técnica minimamente invasiva, o tempo de internação caiu para $1{,}50 \\text{ dia}$ e a taxa de infecção despencou para $1{,}0\\%$. Calcule o total de leitos-dia poupados no hospital em um ano e o número de infecções hospitalares evitadas por essa tecnologia:",
        [
            "Total de 3.500 leitos-dia hospitalares desocupados por ano e 70 infecções graves de sítio cirúrgico evitadas com as técnicas minimamente invasivas.",
            "Total de 1.500 leitos-dia e 50 infecções evitadas.",
            "Total de 5.000 leitos-dia e 80 infecções evitadas.",
            "Total de 2.000 leitos-dia e 35 infecções evitadas.",
            "Total de 700 leitos-dia e 7 infecções evitadas."
        ],
        "A",
        r"**Etapa 1: Cálculo da redução no consumo de diárias hospitalares (leitos-dia).**" + "\n" + r"Dias de internação na técnica aberta: $1.000 \times 5{,}0 = 5.000 \text{ leitos-dia}$." + "\n" + r"Dias de internação na técnica laparoscópica/robótica: $1.000 \times 1{,}50 = 1.500 \text{ leitos-dia}$." + "\n" + r"$$\Delta \text{Leitos-dia} = 5.000 - 1.500 = 3.500 \text{ leitos-dia poupados anualmente}$$",
        r"**Etapa 2: Determinação das infecções pós-operatórias evitadas.**" + "\n" + r"Infecções na cirurgia aberta: $1.000 \times 0{,}08 = 80 \text{ pacientes}$." + "\n" + r"Infecções na técnica minimamente invasiva: $1.000 \times 0{,}01 = 10 \text{ pacientes}$." + "\n" + r"$$\Delta \text{Infecções} = 80 - 10 = 70 \text{ infecções hospitalares evitadas}$$" + "\n" + r"A tecnologia cirúrgica moderna desonera o sistema de saúde, liberando leitos para outras patologias e reduzindo o sofrimento e o uso de antibióticos pós-operatórios."
    ),
    (
        "Durante medições da qualidade da água em um córrego próximo a uma cooperativa de reciclagem informal de baterias e televisores velhos, detectou-se concentração de chumbo solúvel de $0{,}25 \\text{ mg/L}$, enquanto a Resolução CONAMA nº 357 fixa o limite máximo permissível de chumbo para corpos hídricos de Classe 2 em $0{,}010 \\text{ mg/L}$. Se o córrego possui vazão constante de $Q = 200 \\text{ litros por segundo}$, calcule a razão pela qual a contaminação supera o padrão de segurança ambiental e a massa total de chumbo carreada pelas águas poluidoras a cada dia em quilogramas:",
        [
            "Concentração de chumbo 25 vezes superior ao padrão regulatório seguro e massa diária de 4,32 kg de chumbo tóxico despejada no corpo hídrico.",
            "Concentração 10 vezes superior e massa diária de 2,00 kg de chumbo.",
            "Concentração 50 vezes superior e massa diária de 8,64 kg de chumbo.",
            "Concentração 2,5 vezes superior e massa diária de 0,43 kg de chumbo.",
            "Concentração 100 vezes superior e massa diária de 17,28 kg de chumbo."
        ],
        "A",
        r"**Etapa 1: Comparação regulatória do nível de contaminação por chumbo.**" + "\n" + r"Concentração medida: $0{,}25 \text{ mg/L}$." + "\n" + r"Padrão máximo CONAMA: $0{,}010 \text{ mg/L}$." + "\n" + r"$$\text{Razão} = \frac{0{,}25 \text{ mg/L}}{0{,}010 \text{ mg/L}} = 25 \text{ vezes o limite máximo permitido}$$",
        r"**Etapa 2: Determinação da massa diária de metal pesado carreada.**" + "\n" + r"Volume diário de escoamento:" + "\n" + r"$$V = 200 \text{ L/s} \times 86.400 \text{ s/dia} = 17.280.000 \text{ litros/dia}$$" + "\n" + r"Massa diária de chumbo carreado:" + "\n" + r"$$M_{\text{chumbo}} = 17.280.000 \text{ L} \times 0{,}25 \text{ mg/L} = 4.320.000 \text{ mg} = 4{,}32 \text{ kg de chumbo/dia}$$" + "\n" + r"Mais de 4 kg de chumbo puro dissolvidos por dia contaminam a ictiofauna e poços artesianos a jusante, exigindo interdição imediata e remediação do sítio contaminado."
    ),
    (
        "Um estudo de ergonomia cognitiva avaliou 100 adolescentes do 7º ano que utilizavam redes sociais no smartphone antes de dormir. O grupo que cessava o uso de telas 2 horas antes de deitar (50 alunos) dormia em média $8{,}0 \\text{ horas por noite}$ com latência média para adormecer de 15 minutos. Já o grupo que mantinha o celular na cama até o momento de dormir (50 alunos) sofria com latência de adormecimento de 75 minutos e dormia em média apenas $5{,}5 \\text{ horas por noite}$. Calcule a perda acumulada de horas de sono por aluno do grupo de uso noturno ao longo de um ano letivo de 200 dias escolares e determine o déficit total de sono acumulado pelo grupo de 50 alunos:",
        [
            "Déficit individual de 500 horas de sono por aluno ao ano e déficit total acumulado de 25.000 horas de sono perdidas pelo grupo em um ano letivo.",
            "Déficit individual de 250 horas e déficit total de 12.500 horas.",
            "Déficit individual de 100 horas e déficit total de 5.000 horas.",
            "Déficit individual de 750 horas e déficit total de 37.500 horas.",
            "Déficit individual de 50 horas e déficit total de 2.500 horas."
        ],
        "A",
        r"**Etapa 1: Cálculo da privação diária e anual de sono por estudante.**" + "\n" + r"Privação individual diária: $\Delta H = 8{,}0 \text{ h} - 5{,}5 \text{ h} = 2{,}5 \text{ horas de sono perdidas/dia}$." + "\n" + r"Perda individual em 200 dias letivos:" + "\n" + r"$$H_{\text{individual}} = 200 \text{ dias} \times 2{,}5 \text{ h/dia} = 500 \text{ horas de sono a menos por aluno/ano}$$",
        r"**Etapa 2: Cálculo da perda acumulada para os 50 alunos do grupo.**" + "\n" + r"$$H_{\text{total}} = 50 \text{ alunos} \times 500 \text{ h} = 25.000 \text{ horas de sono suprimidas}$$" + "\n" + r"Essa privação crônica maciça de sono induzida por telas noturnas compromete a consolidação da memória de longo prazo, deprime a imunidade e desregula o humor e o metabolismo corporal."
    ),
    (
        "Em um parque eólico com 50 aerogeradores de última geração, cada turbina utiliza um gerador síncrono de ímãs permanentes que consome $500 \\text{ kg de ímãs de neodímio-ferro-boro (NdFeB)}$, dos quais $30\\%$ em massa é neodímio puro (terra rara). Sabendo que a extração e refino de cada $1{,}0 \\text{ kg de neodímio puro}$ a partir de minérios de monazita gera em média $1.200 \\text{ kg de rejeitos de mineração ácidos}$ com elementos químicos pesados, calcule a massa de neodímio puro empregada no parque eólico e a massa total de rejeitos de mineração gerados para obter esse material em toneladas:",
        [
            "Massa de 7.500 kg de neodímio puro (7,5 toneladas) empregada no parque, cuja extração primária originou 9.000 toneladas de rejeitos de mineração.",
            "Massa de 15.000 kg de neodímio e 18.000 toneladas de rejeitos.",
            "Massa de 2.500 kg de neodímio e 3.000 toneladas de rejeitos.",
            "Massa de 750 kg de neodímio e 900 toneladas de rejeitos.",
            "Massa de 5.000 kg de neodímio e 6.000 toneladas de rejeitos."
        ],
        "A",
        r"**Etapa 1: Determinação da massa total de neodímio puro utilizada.**" + "\n" + r"Total de ímãs no parque: $50 \text{ turbinas} \times 500 \text{ kg} = 25.000 \text{ kg de ímãs NdFeB}$." + "\n" + r"Fração de neodímio ($30\%$):" + "\n" + r"$$M_{\text{neodímio}} = 25.000 \text{ kg} \times 0{,}30 = 7.500 \text{ kg de neodímio puro}$$",
        r"**Etapa 2: Cálculo da massa de rejeitos de mineração gerados.**" + "\n" + r"Rejeitos gerados: $1.200 \text{ kg de rejeito por kg de neodímio}$." + "\n" + r"$$M_{\text{rejeitos}} = 7.500 \text{ kg} \times 1.200 \text{ kg/kg} = 9.000.000 \text{ kg} = 9.000 \text{ toneladas de rejeitos}$$" + "\n" + r"Essa correlação demonstra a importância vital da reciclagem de ímãs permanentes em economia circular para evitar a geração de milhares de toneladas de passivos minerários na transição energética."
    ),
    (
        "Um projeto municipal de iluminação pública inteligente com lâmpadas LED conectadas substituiu 10.000 luminárias antigas de vapor de sódio de $250 \\text{ W}$ que ficavam ligadas 12 horas por noite por luminárias LED de $70 \\text{ W}$ com dimerização automática (redução de potência para $35 \\text{ W}$ nas 6 horas da madrugada de baixo tráfego). Calcule a energia elétrica consumida por noite no sistema antigo e no novo sistema inteligente em megawatts-hora (MWh/noite), e determine a redução percentual no consumo de energia obtida:",
        [
            "Consumo antigo de 30,0 MWh/noite, novo consumo de 6,30 MWh/noite e redução de 79,0% no consumo de energia elétrica de iluminação pública.",
            "Consumo antigo de 25,0 MWh/noite, novo de 10,0 MWh/noite e redução de 60,0%.",
            "Consumo antigo de 30,0 MWh/noite, novo de 15,0 MWh/noite e redução de 50,0%.",
            "Consumo antigo de 12,0 MWh/noite, novo de 2,4 MWh/noite e redução de 80,0%.",
            "Consumo antigo de 50,0 MWh/noite, novo de 10,5 MWh/noite e redução de 79,0%."
        ],
        "A",
        r"**Etapa 1: Cálculo do consumo de energia no sistema tradicional de vapor de sódio.**" + "\n" + r"Potência total antiga: $10.000 \times 250 \text{ W} = 2.500.000 \text{ W} = 2{,}50 \text{ MW}$." + "\n" + r"$$E_{\text{antiga}} = 2{,}50 \text{ MW} \times 12 \text{ h} = 30{,}0 \text{ MWh por noite}$$",
        r"**Etapa 2: Cálculo do consumo com luminárias LED inteligentes dimerizadas.**" + "\n" + r"Primeiras 6 horas a $70 \text{ W}$: $10.000 \times 70 \text{ W} = 700 \text{ kW} = 0{,}70 \text{ MW} \implies E_A = 0{,}70 \times 6 = 4{,}20 \text{ MWh}$." + "\n" + r"Madrugada (6 horas a $35 \text{ W}$): $10.000 \times 35 \text{ W} = 350 \text{ kW} = 0{,}35 \text{ MW} \implies E_B = 0{,}35 \times 6 = 2{,}10 \text{ MWh}$." + "\n" + r"$$E_{\text{nova}} = 4{,}20 + 2{,}10 = 6{,}30 \text{ MWh por noite}$$" + "\n" + r"Redução percentual alcançada:" + "\n" + r"$$\text{Redução (\%)} = \frac{30{,}0 - 6{,}30}{30{,}0} \times 100 = \frac{23{,}70}{30{,}0} \times 100 = 79{,}0\%$$" + "\n" + r"A tecnologia LED inteligente reduz quase $80\%$ da conta de energia elétrica do município, liberando recursos fiscais para investimentos em saneamento e escolas."
    ),
    (
        "Em um laboratório de toxicologia ocupacional, avaliou-se a emissão de vapores de mercúrio metálico durante a queima clandestina de placas de circuito impresso para recuperação de ouro em um ferro-velho sem proteção. O analisador de ar registrou concentração de mercúrio de $0{,}20 \\text{ mg/m}^3$ no galpão, enquanto a Norma Regulamentadora (NR-15) estabelece o limite de tolerância ocupacional para vapores de mercúrio em $0{,}040 \\text{ mg/m}^3$. Calcule a razão pela qual a exposição excede o limite legal de segurança e a massa de mercúrio inalada por um trabalhador que respira $6{,}0 \\text{ m}^3$ de ar contaminado durante uma jornada diária de 8 horas em miligramas:",
        [
            "Concentração 5,0 vezes superior ao limite legal de tolerância e inalação de 1,20 mg de mercúrio metálico altamente neurotóxico por jornada de trabalho.",
            "Concentração 2,0 vezes superior e inalação de 0,50 mg de mercúrio.",
            "Concentração 10,0 vezes superior e inalação de 2,40 mg de mercúrio.",
            "Concentração 4,0 vezes superior e inalação de 0,80 mg de mercúrio.",
            "Concentração 20,0 vezes superior e inalação de 4,80 mg de mercúrio."
        ],
        "A",
        r"**Etapa 1: Comparação normativa de exposição ocupacional ao mercúrio.**" + "\n" + r"Concentração medida: $0{,}20 \text{ mg/m}^3$." + "\n" + r"Limite NR-15: $0{,}040 \text{ mg/m}^3$." + "\n" + r"$$\text{Razão} = \frac{0{,}20 \text{ mg/m}^3}{0{,}040 \text{ mg/m}^3} = 5{,}0 \text{ vezes o limite máximo permitido}$$",
        r"**Etapa 2: Determinação da massa de contaminante inalada pelo trabalhador.**" + "\n" + r"Volume de ar ventilado na jornada: $6{,}0 \text{ m}^3$." + "\n" + r"$$M_{\text{inalada}} = 0{,}20 \text{ mg/m}^3 \times 6{,}0 \text{ m}^3 = 1{,}20 \text{ mg de mercúrio vaporizado}$$" + "\n" + r"A queima informal de e-waste expõe trabalhadores a concentrações perigosas de mercúrio, causando tremores musculares, perda de memória e insuficiência renal, ressaltando a urgência da reciclagem industrial formal regulamentada."
    ),
    (
        "Um estudo comparativo avaliou a pegada de carbono da realização de 1.000 reuniões corporativas de trabalho presenciais versus por videoconferência digital. Cada reunião presencial envolvia o deslocamento de carro de 4 participantes percorrendo ida e volta $30 \\text{ km}$ cada um (total de $120 \\text{ km rodados por reunião}$), emitindo $150 \\text{ gramas de CO}_2 \\text{ por km}$. A reunião por videoconferência com duração de 1 hora consumia $0{,}20 \\text{ kWh}$ de eletricidade total nos computadores e servidores, com fator de emissão da rede elétrica de $0{,}10 \\text{ kg de CO}_2\\text{/kWh}$. Calcule as emissões de dióxido de carbono totais geradas pelas 1.000 reuniões no formato presencial e no formato digital em quilogramas (kg CO₂), determinando a redução percentual obtida:",
        [
            "Emissões de 18.000 kg de CO₂ no modelo presencial versus apenas 20 kg de CO₂ no modelo de videoconferência digital, correspondendo a uma redução de 99,89% na pegada de carbono.",
            "Emissões de 12.000 kg no presencial versus 200 kg no digital (redução de 98,33%).",
            "Emissões de 18.000 kg no presencial versus 1.800 kg no digital (redução de 90,00%).",
            "Emissões de 9.000 kg no presencial versus 10 kg no digital (redução de 99,89%).",
            "Emissões de 36.000 kg no presencial versus 40 kg no digital (redução de 99,89%)."
        ],
        "A",
        r"**Etapa 1: Cálculo das emissões na modalidade presencial com transporte veicular.**" + "\n" + r"Distância total por reunião: $120 \text{ km}$. Emissão unitária: $0{,}150 \text{ kg CO}_2\text{/km}$." + "\n" + r"$$\text{Emissões}_{\text{presencial}} = 1.000 \text{ reuniões} \times 120 \text{ km} \times 0{,}150 \text{ kg/km} = 18.000 \text{ kg de CO}_2$$",
        r"**Etapa 2: Cálculo das emissões na modalidade digital remota e mitigação.**" + "\n" + r"Energia total: $1.000 \times 0{,}20 \text{ kWh} = 200 \text{ kWh}$." + "\n" + r"$$\text{Emissões}_{\text{digital}} = 200 \text{ kWh} \times 0{,}10 \text{ kg CO}_2\text{/kWh} = 20 \text{ kg de CO}_2$$" + "\n" + r"Redução percentual de emissões:" + "\n" + r"$$\text{Redução (\%)} = \frac{18.000 - 20}{18.000} \times 100 = \frac{17.980}{18.000} \times 100 \approx 99{,}89\%$$" + "\n" + r"O teletrabalho e a colaboração digital evitam a queima desnecessária de combustíveis fósseis no trânsito urbano, mitigando emissões de gases de efeito estufa e melhorando a qualidade do ar nas metrópoles."
    ),
    (
        "Em um município de $100.000 \\text{ habitantes}$, a rede municipal de saúde implantou um aplicativo de agendamento digital de consultas e exames preventivos pelo SUS. Antes do aplicativo, a taxa de absenteísmo (pacientes que marcavam consulta mas não compareciam) era de $35\\%$ em um total de $120.000 \\text{ consultas anuais agendadas}$. Com o envio de lembretes automáticos gratuitos por mensagem no aplicativo 48 horas antes da consulta, a taxa de faltas caiu para $10\\%$. Calcule o número de consultas perdidas anualmente antes e depois da tecnologia e o número de atendimentos médicos resgatados e aproveitados por ano:",
        [
            "Total de 42.000 consultas perdidas antes versus 12.000 consultas perdidas após o aplicativo, resgatando 30.000 atendimentos médicos úteis por ano para a população.",
            "Total de 35.000 consultas perdidas antes versus 10.000 depois, resgatando 25.000 atendimentos.",
            "Total de 42.000 consultas perdidas antes versus 21.000 depois, resgatando 21.000 atendimentos.",
            "Total de 24.000 consultas perdidas antes versus 6.000 depois, resgatando 18.000 atendimentos.",
            "Total de 50.000 consultas perdidas antes versus 15.000 depois, resgatando 35.000 atendimentos."
        ],
        "A",
        r"**Etapa 1: Determinação do número de consultas perdidas em cada cenário.**" + "\n" + r"Total de agendamentos anuais: $120.000$." + "\n" + r"Faltas prévias ($35\%$):" + "\n" + r"$$F_0 = 120.000 \times 0{,}35 = 42.000 \text{ consultas desperdiçadas por ano}$$" + "\n" + r"Faltas posteriores ($10\%$):" + "\n" + r"$$F_1 = 120.000 \times 0{,}10 = 12.000 \text{ consultas desperdiçadas por ano}$$",
        r"**Etapa 2: Cálculo dos atendimentos médicos recuperados.**" + "\n" + r"$$\Delta F = 42.000 - 12.000 = 30.000 \text{ atendimentos resgatados anualmente}$$" + "\n" + r"Uma tecnologia de comunicação digital simples e de baixo custo reduziu filas de espera e permitiu que 30 mil cidadãos a mais recebessem cuidados preventivos sem acréscimo no quadro de médicos do município."
    ),
    (
        "Um projeto de inclusão digital e alfabetização algorítmica foi implantado em uma escola pública com 400 estudantes do Ensino Fundamental. Antes da oficina, um questionário avaliou a capacidade de reconhecer notícias falsas (*fake news*) na internet, constatando que apenas $20\\%$ dos alunos sabiam checar fontes e distinguir fatos científicos de boatos. Após 3 meses de oficinas práticas de verificação em agências de checagem, a taxa de acerto subiu para $85\\%$. Calcule o número de estudantes capacitados criticamente antes e depois da intervenção e o ganho absoluto no contingente de cidadãos digitalmente conscientes:",
        [
            "Total de 80 alunos capacitados antes versus 340 alunos após a oficina, correspondendo a um ganho absoluto de 260 estudantes conscientizados contra a desinformação.",
            "Total de 100 alunos antes versus 300 depois, ganho de 200 alunos.",
            "Total de 50 alunos antes versus 350 depois, ganho de 300 alunos.",
            "Total de 80 alunos antes versus 240 depois, ganho de 160 alunos.",
            "Total de 40 alunos antes versus 340 depois, ganho de 300 alunos."
        ],
        "A",
        r"**Etapa 1: Cálculo do contingente de estudantes críticos em cada etapa.**" + "\n" + r"População total escolar: 400 alunos." + "\n" + r"Capacitados inicialmente ($20\%$): $400 \times 0{,}20 = 80 \text{ alunos}$." + "\n" + r"Capacitados pós-oficina ($85\%$): $400 \times 0{,}85 = 340 \text{ alunos}$." + "\n" + r"$$\text{Ganho Absoluto} = 340 - 80 = 260 \text{ estudantes}$$",
        r"**Etapa 2: Significado pedagógico da alfabetização digital.**" + "\n" + r"A educação midiática e científica desenvolve o senso crítico, capacitando os jovens a atuarem como defensores da verdade factual e da ciência contra a proliferação viral de desinformação na sociedade."
    ),
    (
        "Na linha de desmontagem mecânica de uma indústria recicladora de computadores licenciada, cada operador desmonta manualmente $15 \\text{ gabinetes de computador por hora}$, separando com precisão aço zincado, alumínio, fios de cobre, fontes de alimentação e placas eletrônicas. Sabendo que uma indústria opera com 8 operários em turno de 8 horas diárias durante 22 dias úteis no mês, calcule o número total de computadores desmontados e reciclados por mês e a massa de aço recuperada considerando que cada gabinete rende $4{,}50 \\text{ kg de chapas de aço}$ limpas:",
        [
            "Total de 21.120 computadores reciclados por mês e massa de 95,04 toneladas de aço recuperada para siderurgia.",
            "Total de 10.560 computadores e 47,52 toneladas de aço.",
            "Total de 42.240 computadores e 190,08 toneladas de aço.",
            "Total de 5.280 computadores e 23,76 toneladas de aço.",
            "Total de 2.640 computadores e 11,88 toneladas de aço."
        ],
        "A",
        r"**Etapa 1: Cálculo da capacidade operacional mensal de desmontagem.**" + "\n" + r"Desmontagens por hora de toda a equipe: $8 \text{ operários} \times 15 \text{ computadores/h/operário} = 120 \text{ computadores/hora}$." + "\n" + r"Total mensal de computadores processados ($8 \text{ horas/dia} \times 22 \text{ dias} = 176 \text{ horas}$):" + "\n" + r"$$N = 120 \text{ computadores/h} \times 176 \text{ h} = 21.120 \text{ computadores/mês}$$",
        r"**Etapa 2: Determinação da massa de aço reciclada.**" + "\n" + r"$$M_{\text{aço}} = 21.120 \times 4{,}50 \text{ kg} = 95.040 \text{ kg} = 95{,}04 \text{ toneladas de aço/mês}$$" + "\n" + r"A logística reversa formal gera empregos verdes técnicos e devolve quase 100 toneladas de aço limpo às siderúrgicas por mês, reduzindo a mineração de ferro e emissões de alto-forno."
    ),
    (
        "Um estudo de segurança digital avaliou a resistência de senhas criadas por usuários de serviços bancários e redes sociais. Uma senha fraca de apenas 6 dígitos puramente numéricos possui $10^6 = 1.000.000$ de combinações possíveis, sendo quebrada por softwares de força bruta em apenas $0{,}0010 \\text{ segundo}$. Já uma senha forte de 12 caracteres combinando letras maiúsculas, minúsculas, números e símbolos especiais ($94 \\text{ caracteres possíveis}$) possui $94^{12} \approx 4{,}76 \\times 10^{23}$ combinações. Sabendo que um supercomputador testa $10^{10} \\text{ combinações por segundo}$, calcule em quantos segundos e anos esse mesmo supercomputador levaria para testar todas as combinações da senha forte de 12 caracteres:",
        [
            "O supercomputador levaria aproximadamente 4,76 x 10¹³ segundos, o que equivale a mais de 1,5 milhão de anos para quebrar a senha forte por força bruta.",
            "Levaria 476 segundos (menos de 8 minutos).",
            "Levaria 47.600 segundos (cerca de 13 horas).",
            "Levaria 1.000 anos.",
            "Levaria 100 anos."
        ],
        "A",
        r"**Etapa 1: Cálculo do tempo de processamento em segundos.**" + "\n" + r"Número de combinações: $C = 4{,}76 \times 10^{23}$." + "\n" + r"Taxa de teste: $10^{10} \text{ tentativas/s}$." + "\n" + r"$$t_{\text{segundos}} = \frac{4{,}76 \times 10^{23}}{10^{10}} = 4{,}76 \times 10^{13} \text{ segundos}$$",
        r"**Etapa 2: Conversão em anos ($1 \text{ ano} = 365 \times 86.400 = 31.536.000 \text{ s} \approx 3{,}15 \times 10^7 \text{ s}$).**" + "\n" + r"$$t_{\text{anos}} = \frac{4{,}76 \times 10^{13} \text{ s}}{3{,}15 \times 10^7 \text{ s/ano}} \approx 1{,}51 \times 10^6 \approx 1{,}5 \text{ milhão de anos}$$" + "\n" + r"A matemática combinatória comprova como a adoção de hábitos básicos de higiene cibernética (senhas longas e diversificadas) garante a privacidade e segurança de dados pessoais contra ataques automatizados."
    ),
    (
        "Em um condomínio residencial sustentável com 200 apartamentos, os moradores implantaram uma central de compostagem para os resíduos orgânicos e uma central de coleta seletiva para resíduos secos e eletrônicos. No primeiro ano de operação, os moradores desviaram $120 \\text{ toneladas de resíduos orgânicos}$ para compostagem gerando adubo fértil e $40 \\text{ toneladas de recicláveis}$ para cooperativas. A prefeitura cobra uma tarifa de destinação de lixo em aterro de 180,00 reais por tonelada transportada. Calcule a massa total de resíduos impedida de saturar o aterro municipal e a economia financeira direta na taxa pública de lixo obtida pelo condomínio em reais:",
        [
            "Total de 160 toneladas de resíduos desviadas do aterro municipal, gerando uma economia financeira direta de 28.800,00 reais ao condomínio no ano.",
            "Total de 80 toneladas desviadas e economia de 14.400,00 reais.",
            "Total de 160 toneladas desviadas e economia de 16.000,00 reais.",
            "Total de 200 toneladas desviadas e economia de 36.000,00 reais.",
            "Total de 120 toneladas desviadas e economia de 21.600,00 reais."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa total de resíduos não enviados ao aterro sanitário.**" + "\n" + r"Massa orgânica compostada: 120 toneladas." + "\n" + r"Massa de materiais secos e eletrônicos reciclados: 40 toneladas." + "\n" + r"$$M_{\text{total}} = 120 + 40 = 160 \text{ toneladas desviadas/ano}$$",
        r"**Etapa 2: Determinação da economia tarifária obtida.**" + "\n" + r"Tarifa municipal: 180,00 reais por tonelada." + "\n" + r"$$\text{Economia} = 160 \text{ toneladas} \times 180{,}00 \text{ reais/tonelada} = 28.800{,}00 \text{ reais}$$" + "\n" + r"A iniciativa condominial une sustentabilidade ecológica e benefício financeiro palpável, prolongando a vida útil do aterro sanitário público e alimentando hortas comunitárias com adubo orgânico."
    )
]

def gerar_lista():
    caminho_final = "content/fundamental-2/7-ano/ciencias/cap-10-tecnologia-qualidade-vida/ebooks/ef07ci11-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Tecnologia, sociedade e qualidade de vida"')
    linhas.append('habilidades: "EF07CI11"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-10-tecnologia-qualidade-vida/ebooks/ef07ci11.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["tecnologia digital", "qualidade de vida", "sensoriamento remoto", "telemedicina", "obsolescência programada", "e-waste", "inclusão digital"]')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); A Sociedade em Rede (Castells, 2002); Cibercultura (Lévy, 2010); Estratégia Global sobre Saúde Digital (OMS, 2021); A Quarta Revolução Industrial (Schwab, 2016)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Tecnologia, Sociedade e Qualidade de Vida (EF07CI11)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI11 | dificuldade: basico | objeto: Tecnologia, sociedade e qualidade de vida -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI11 | dificuldade: intermediario | objeto: Tecnologia, sociedade e qualidade de vida -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(questoes_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI11 | dificuldade: dificil | objeto: Tecnologia, sociedade e qualidade de vida -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- CASTELLS, Manuel. A Sociedade em Rede. 6. ed. São Paulo: Paz e Terra, 2002.")
    linhas.append("- LEVY, Pierre. Cibercultura. 3. ed. São Paulo: Editora 34, 2010.")
    linhas.append("- ORGANIZAÇÃO MUNDIAL DA SAÚDE (OMS). Estratégia Global sobre Saúde Digital 2020-2025. Genebra: OMS, 2021.")
    linhas.append("- SCHWAB, Klaus. A Quarta Revolução Industrial. São Paulo: Edipro, 2016.\n")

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

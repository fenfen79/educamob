# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 7º Ano - Capítulo 08
Habilidade: EF07CI09
Objeto: Programas e indicadores de saúde pública e saneamento básico
Destino: content/fundamental-2/7-ano/ciencias/cap-08-indicadores-saude-saneamento/ebooks/ef07ci09-exercicios.md
"""

import os
import subprocess
import re

questoes_basicas = [
    (
        "De acordo com a definição oficial da Organização Mundial da Saúde (OMS) estabelecida em 1946, qual é o conceito contemporâneo de saúde?",
        [
            "Um estado de completo bem-estar físico, mental e social, e não meramente a ausência de afecções ou enfermidades.",
            "A capacidade estritamente biológica de resistir a infecções bacterianas e virais sem necessidade de medicamentos.",
            "A ausência temporária de febre, dores corporais ou sintomas clínicos diagnosticáveis em exames laboratoriais.",
            "A condição física atlética proporcionada exclusivamente pela prática diária de exercícios físicos e dietas restritivas.",
            "O acesso irrestrito a hospitais de alta complexidade e tratamentos cirúrgicos particulares."
        ],
        "A",
        "A OMS define saúde de modo holístico e ampliado como um estado dinâmico de pleno bem-estar físico, psicológico e social, superando o modelo biomédico tradicional que reduzia a saúde à mera inexistência de doenças clinicamente manifestas."
    ),
    (
        "Como é calculada a Taxa de Mortalidade Infantil (TMI), indicador sanitário amplamente utilizado para avaliar a qualidade de vida populacional?",
        [
            "Pela razão entre o número de óbitos de crianças com menos de 1 ano de vida e o total de nascidos vivos no mesmo local e período, multiplicada por 1.000.",
            "Pelo número de mortes de crianças de até 5 anos dividido pelo total de habitantes idosos de um município.",
            "Pela quantidade de partos cesáreos realizados em hospitais públicos multiplicada por 100.",
            "Pela média de idade em que as pessoas falecem em um determinado país ao longo de um século.",
            "Pelo total de internações pediátricas por viroses respiratórias registradas a cada 100 mil nascidos vivos."
        ],
        "A",
        "A TMI representa o número de óbitos de crianças menores de 1 ano por mil nascidos vivos em determinada região durante um ano civil, constituindo o termômetro social mais sensível das condições de saneamento e atenção primária."
    ),
    (
        "No contexto da demografia sanitária, o que expressa o indicador denominado Esperança de Vida ao Nascer (Expectativa de Vida)?",
        [
            "A média estimada de anos que um recém-nascido viveria se mantidas constantes as taxas de mortalidade vigentes no ano de seu nascimento.",
            "A idade mínima que um cidadão precisa atingir para ter direito aos serviços de atenção especializada do SUS.",
            "O número máximo de anos registrado pelo indivíduo mais longevo de um país em censos decenais.",
            "A probabilidade de uma pessoa viver sem contrair nenhuma infecção de veiculação hídrica até a fase adulta.",
            "O tempo médio de internação hospitalar de pacientes idosos em unidades de terapia intensiva."
        ],
        "A",
        "A expectativa de vida ao nascer é uma estimativa demográfica atuarial que sintetiza as condições globais de saúde, nutrição e infraestrutura ambiental enfrentadas por uma geração ao longo de sua trajetória vital."
    ),
    (
        "Quais são os três pilares analíticos que compõem o Índice de Desenvolvimento Humano (IDH) criado pela ONU?",
        [
            "Saúde e longevidade, educação e conhecimento, e padrão de vida digno avaliado pela renda.",
            "Consumo de energia elétrica, taxa de natalidade e número de leitos hospitalares privados.",
            "Quantidade de indústrias químicas, extensão territorial e arrecadação de impostos federais.",
            "Produção agrícola de grãos, balança comercial externa e volume de investimentos em rodovias.",
            "Gastos militares com segurança pública, índice de urbanização e acesso à telefonia móvel."
        ],
        "A",
        "O IDH foi concebido para medir o desenvolvimento para além das métricas monetárias puras, combinando a esperança de vida ao nascer (saúde), a escolaridade média e esperada (educação) e a renda per capita corrigida pelo poder de compra."
    ),
    (
        "Segundo o Marco Legal do Saneamento Básico no Brasil (Lei Federal nº 11.445/2007), quais são os quatro serviços públicos interdependentes que estruturam o saneamento?",
        [
            "Abastecimento de água potável, esgotamento sanitário, limpeza urbana/manejo de resíduos sólidos e drenagem/manejo das águas pluviais.",
            "Pavimentação de calçadas, iluminação pública por LED, policiamento comunitário e monitoramento por câmeras.",
            "Construção de postos de saúde, distribuição de remédios tarja preta, transporte coletivo e coleta seletiva de baterias.",
            "Controle de fronteiras biológicas, vacinação antirrábica canina, distribuição de cestas básicas e fiscalização trabalhista.",
            "Canalização de córregos com concreto, dedetização domiciliar trimestral, asfaltamento de estradas e poda de árvores."
        ],
        "A",
        "A legislação sanitária brasileira define com precisão os quatro componentes essenciais do saneamento universal: água tratada, redes de esgoto com tratamento, coleta e destinação ecológica do lixo e sistemas de drenagem de águas de chuva."
    ),
    (
        "Em uma Estação de Tratamento de Água (ETA), qual é o objetivo específico da adição inicial de substâncias coagulantes, como o sulfato de alumínio?",
        [
            "Neutralizar as cargas elétricas das micropartículas de argila e impurezas suspensas para permitir sua aglutinação posterior.",
            "Eliminar instantaneamente todos os vírus entéricos por meio da fervura química da massa líquida.",
            "Adicionar sabor mineral agradável à água e torná-la doce para evitar a recusa do consumo infantil.",
            "Remover gases dissolvidos que diminuem a turbidez da água bruta captada em mananciais profundos.",
            "Acidificar a água para que ela corroa as incrustações ferruginosas das tubulações públicas de distribuição."
        ],
        "A",
        "A coagulação desestabiliza as cargas eletrostáticas negativas das partículas coloidais microscópicas em suspensão, possibilitando que colidam e formem flocos densos na etapa subsequente de floculação."
    ),
    (
        "Durante o processo de purificação em uma ETA, em que consiste a etapa mecânica de filtração?",
        [
            "Na passagem da água clarificada através de leitos porosos de carvão antracito, areia e cascalho para reter impurezas residuais e microrganismos.",
            "No aquecimento da água a temperaturas superiores a cem graus Celsius para evaporação e condensação forçada.",
            "No uso de centrífugas de alta rotação que separam as moléculas de oxigênio das bactérias patogênicas.",
            "Na injeção sob alta pressão de bolhas de ar ozonizado para dissolver plásticos e fragmentos vegetais.",
            "No repouso prolongado do líquido em tanques rasos para absorção direta de raios ultravioleta do Sol."
        ],
        "A",
        "A filtração utiliza meios granulares estratificados (antracito, areia de granulometrias distintas e cascalho) que retêm fisicamente os flocos remanescentes da decantação, reduzindo drasticamente a turbidez e os cistos de protozoários."
    ),
    (
        "Qual é a função primordial da cloração (desinfecção) realizada nas fases finais de uma Estação de Tratamento de Água?",
        [
            "Destruir microrganismos patogênicos bacterianos e virais por meio da oxidação celular e garantir cloro residual na rede de distribuição.",
            "Promover a floculação de metais pesados tóxicos depositando-os no fundo dos canos domiciliares.",
            "Tornar a água visualmente transparente através da remoção química de todo o oxigênio dissolvido.",
            "Enriquecer nutricionalmente a água fornecendo íons cloreto essenciais para a tireoide humana.",
            "Neutralizar a turbidez mineral causada pela presença de sais de cálcio e magnésio."
        ],
        "A",
        "A cloração utiliza cloro ou derivados clorados para oxidar enzimas vitais e ácidos nucleicos de agentes infecciosos, mantendo um teor de cloro residual protetor que impede a recontaminação da água nas tubulações até a torneira do consumidor."
    ),
    (
        "Por qual motivo sanitário a fluoretação da água potável é adotada compulsoriamente como política pública em redes de abastecimento brasileiras?",
        [
            "Fortalecer a hidroxiapatita do esmalte dentário da população infantil, prevenindo de forma massiva a cárie dentária.",
            "Acelerar o processo de decantação de impurezas orgânicas nos reservatórios municipais de concreto.",
            "Evitar que a água acumule fungos filamentosos nas paredes internas das caixas d'água residenciais.",
            "Reduzir o teor de sódio na dieta de indivíduos com hipertensão arterial crônica.",
            "Substituir o cloro gasoso na eliminação de cistos de parasitas intestinais anaeróbios."
        ],
        "A",
        "A adição controlada de compostos de flúor (como ácido fluossilícico) reduz a solubilidade ácida do esmalte dentário em formação, propiciando queda superior a 60% na incidência de cáries na infância e adolescência."
    ),
    (
        "Sob o ponto de vista da engenharia sanitária e ambiental, qual é a diferença crucial entre uma ETA e uma ETE?",
        [
            "A ETA trata a água bruta dos rios para torná-la potável ao consumo humano, enquanto a ETE purifica os esgotos gerados pela cidade antes do descarte ambiental.",
            "A ETA lida exclusivamente com águas de chuva em bueiros urbanos, enquanto a ETE produz água destilada para centros cirúrgicos.",
            "A ETA funciona por meio de bactérias anaeróbias decompositoras, enquanto a ETE usa apenas filtros de areia e coagulantes químicos.",
            "A ETA armazena o lixo seco domiciliar, enquanto a ETE queima os resíduos hospitalares contaminados.",
            "Ambas desempenham a mesma função exata de fornecer água para cozinhar e tomar banho nas cidades."
        ],
        "A",
        "A Estação de Tratamento de Água (ETA) higieniza a água crua para as residências, ao passo que a Estação de Tratamento de Esgoto (ETE) remove os contaminantes orgânicos e patogênicos dos efluentes sanitários urbanos antes de devolvê-los aos rios."
    ),
    (
        "Qual é o principal processo que ocorre na fase secundária (biológica) de uma Estação de Tratamento de Esgoto (ETE)?",
        [
            "Bactérias e microrganismos decompõem e consomem a matéria orgânica dissolvida, transformando poluentes em biomassa sedimentável e água depurada.",
            "Aquecimento dos resíduos por resistências elétricas para carbonização total dos dejetos fecais.",
            "Adição de corantes químicos industriais para clarear os efluentes e disfarçar odores desagradáveis.",
            "Filtração por mantas de teflon impermeáveis que impedem a saída de qualquer gota de líquido aos mananciais.",
            "Adição maciça de antibióticos de amplo espectro para esterilizar os tanques de decantação primária."
        ],
        "A",
        "O tratamento biológico secundário baseia-se na digestão biológica promovida por microrganismos (aeróbios ou anaeróbios) que transformam a matéria orgânica carreada no esgoto em compostos inertes, água e gases."
    ),
    (
        "Por que o descarte de resíduos sólidos em lixões a céu aberto representa uma grave ameaça à saúde pública e ao meio ambiente?",
        [
            "Porque gera chorume que infiltra no solo contaminando lençóis freáticos, libera gases tóxicos e prolifera vetores de doenças.",
            "Porque reduz a temperatura média da atmosfera municipal impedindo a fotossíntese de plantas frutíferas.",
            "Porque impede a reprodução de bactérias decompositoras naturais que dependem da ausência total de terra.",
            "Porque resseca o solo excessivamente, transformando planícies alagáveis em desertos arenosos estéreis.",
            "Porque atrai exclusivamente pássaros frugívoros que concorrem com a produção comercial de alimentos."
        ],
        "A",
        "Lixões a céu aberto expõem dejetos às chuvas, gerando chorume altamente tóxico que polui mananciais subterrâneos, além de atrair ratos, moscas e baratas transmissores de graves patologias."
    ),
    (
        "Quais elementos técnicos caracterizam a estrutura impermeabilizada de um aterro sanitário projetado segundo as normas de engenharia?",
        [
            "Base forrada com geomembranas de polietileno de alta densidade (PEAD), drenagem de chorume para lagoas de tratamento e captação de biogás.",
            "Cava aberta em contato direto com areia fofa para rápida infiltração natural dos líquidos gerados no aquífero.",
            "Despejo contínuo de lixo em encostas íngremes sem cobertura de terra para acelerar a queima espontânea pelo sol.",
            "Paredes de vidro temperado que refletem a radiação solar e eliminam a necessidade de compactação mecânica.",
            "Lançamento de todos os tipos de solventes e agrotóxicos em covas rasas sem controle topográfico."
        ],
        "A",
        "Aterros sanitários modernos utilizam mantas impermeáveis de PEAD e camadas de argila compactada para isolar o lixo do subsolo, aliadas a sistemas de drenagem e queima controlada de metano e tratamento do chorume."
    ),
    (
        "Qual é o agente etiológico causador e a via primária de contágio da cólera humana?",
        [
            "A bactéria Vibrio cholerae, transmitida pela ingestão de água ou alimentos contaminados com fezes humanas contendo a bactéria.",
            "O vírus da gripe sazonal, transmitido por gotículas de saliva dispersas no ar condicionado de salas de aula.",
            "O fungo filamentoso Candida albicans, transmitido pelo contato da pele com folhas secas de árvores do Cerrado.",
            "O protozoário Toxoplasma gondii, transmitido unicamente pela inalação de pó de giz e fuligem industrial.",
            "O nematódeo Ascaris lumbricoides, transmitido pela picada de percevejos hematófagos noturnos."
        ],
        "A",
        "A cólera é uma enteropatia aguda provocada pelo bacilo Vibrio cholerae, cuja via de infecção fecal-oral ocorre pela ingestão de água não tratada ou alimentos manipulados com higiene precária."
    ),
    (
        "Durante o ciclo biológico do Schistosoma mansoni, causador da esquistossomose, qual organismo atua como hospedeiro intermediário indispensável?",
        [
            "Caramujos pulmonados de água doce pertencentes ao gênero Biomphalaria.",
            "Mosquitos fêmeas hematófagas da espécie Culex quinquefasciatus.",
            "Peixes carnívoros fluviais da família dos caracídeos como piranhas e dourados.",
            "Roedores sinantrópicos urbanos como ratazanas e ratos de esgoto.",
            "Larvas de libélulas predadoras que habitam riachos de corredeira montanhosa."
        ],
        "A",
        "O miracídio (larva liberada pelo ovo do Schistosoma) infecta obrigatoriamente caramujos do gênero Biomphalaria, nos quais se multiplica e origina as cercárias natatórias que penetram na pele humana."
    ),
    (
        "Como a leptospirose é usualmente transmitida aos seres humanos em áreas urbanas desprovidas de microdrenagem pluvial eficiente?",
        [
            "Pelo contato da pele lesionada ou mucosas com águas de enchentes contaminadas com urina de ratos infectados pela bactéria Leptospira.",
            "Pela picada dolorosa da mosca-dos-estábulos durante o repouso diurno em varandas domiciliares.",
            "Pela aspiração de partículas de pólen seco de gramíneas exóticas introduzidas em praças esportivas.",
            "Pelo consumo de leite pasteurizado e queijos envelhecidos armazenados fora de geladeiras.",
            "Pela mordedura acidental de morcegos hematófagos em cavernas calcárias inexploradas."
        ],
        "A",
        "Em alagamentos e inundações urbanas, a urina de ratos que vivem em galerias subterrâneas espalha a Leptospira interrogans na lama, que penetra ativamente na pele humana macerada pela água."
    ),
    (
        "Qual é o papel biológico desempenhado pelo mosquito Aedes aegypti na transmissão da dengue, febre de zika e chikungunya?",
        [
            "Ele atua como vetor biológico invertebrado, transportando o vírus patogênico de uma pessoa infectada para uma saudável ao picar.",
            "Ele é o parasita celular causador direto da febre e da dor retro-orbitária em humanos.",
            "Ele produz naturalmente anticorpos neutralizantes que curam os indivíduos após a deposição de ovos.",
            "Ele atua como predador de bactérias intestinais humanas reduzindo a absorção de nutrientes nas vilosidades.",
            "Ele secreta um veneno químico hemolítico semelhante ao veneno de escorpiões amarelos."
        ],
        "A",
        "O Aedes aegypti não é o causador (agente etiológico) da dengue, mas sim o hospedeiro intermediário e vetor mecânico/biológico do vírus DENV, transmitindo-o durante a hematofagia de fêmeas adultas."
    ),
    (
        "Qual medida emergencial simples e de baixo custo deve ser realizada em domicílios que não dispõem de água encanada tratada antes do consumo de água de poço?",
        [
            "Ferver vigorosamente a água por pelo menos cinco minutos ou adicionar duas gotas de hipoclorito de sódio a 2,5% por litro de água.",
            "Adicionar uma colher de sabão em pó para decantar micro-organismos antes de filtrar em tecido fino.",
            "Deixar a água descansar exposta ao sol em recipientes abertos para evaporação dos sais minerais.",
            "Misturar álcool etílico combustível na proporção de dez por cento para queima de impurezas coloidais.",
            "Armazenar a água em garrafas plásticas transparentes dentro do congelador por exatamente trinta minutos."
        ],
        "A",
        "A fervura sustentada ou a cloração caseira com hipoclorito de sódio constituem os métodos físicos e químicos mais eficazes recomendados pela vigilância sanitária para esterilização de água imprópria em comunidades vulneráveis."
    ),
    (
        "Quais são os três princípios doutrinários fundamentais que orientam o Sistema Único de Saúde (SUS) no Brasil segundo a Constituição de 1988?",
        [
            "Universalidade, Integralidade e Equidade.",
            "Privatização seletiva, Lucratividade hospitalar e Copagamento obrigatório.",
            "Restrição regional, Centralização financeira e Atendimento exclusivo aos assalariados.",
            "Focalização na alta complexidade, Redução do saneamento e Extinção da vacinação gratuita.",
            "Tributação individual de consultas, Terceirização irrestrita e Imunização eletiva paga."
        ],
        "A",
        "O SUS alicerça-se na Universalidade (acesso garantido a todos), Integralidade (ações integradas de prevenção, cura e reabilitação) e Equidade (priorização de investimentos conforme o grau de vulnerabilidade social)."
    ),
    (
        "Qual é a função estratégica exercida pelos Agentes Comunitários de Saúde (ACS) na Estratégia de Saúde da Família do SUS?",
        [
            "Realizar visitas domiciliares regulares para monitorar a saúde da família, fiscalizar criadouros de mosquitos e orientar prevenções.",
            "Efetuar procedimentos cirúrgicos complexos de emergência nas cozinhas dos moradores atendidos.",
            "Cobrar mensalidades comunitárias compulsórias para subsidiar as despesas farmacêuticas municipais.",
            "Substituir o trabalho dos médicos prescrevendo antibióticos controlados sem avaliação ambulatorial prévia.",
            "Emitir laudos radiológicos digitais e realizar exames de ressonância magnética nos domicílios."
        ],
        "A",
        "Os ACS vivem na própria localidade e constituem o elo vital entre a população e as Unidades Básicas de Saúde, atuando na prevenção de endemias, na vigilância da caderneta vacinal e na promoção da higiene doméstica."
    )
]

questoes_intermediarias = [
    (
        "Um estudo epidemiológico comparou dois municípios de uma mesma região metropolitana: o Município A possui 98% de cobertura de esgoto tratado, enquanto o Município B possui apenas 15% de esgotamento coletado e nenhum tratamento. Que desfecho nos indicadores de saúde pública é matematicamente esperado para o Município B?",
        [
            "Taxa de mortalidade infantil pós-neonatal significativamente mais alta, impulsionada por internações frequentes de lactentes por desidratação e gastrenterites.",
            "Expectativa de vida ao nascer superior em dez anos em decorrência do desenvolvimento precoce de imunidade cruzada coletiva.",
            "Ausência completa de casos de helmintíases e esquistossomose pela eliminação natural de vetores aquáticos.",
            "Redução substancial dos custos hospitalares com atendimentos de urgência pediátrica no pronto-socorro.",
            "Índice de Desenvolvimento Humano Municipal (IDH-M) mais elevado em virtude da ausência de taxas tarifárias de esgoto."
        ],
        "A",
        "A privação de esgotamento sanitário afeta diretamente a mortalidade pós-neonatal (óbitos entre 28 dias e 1 ano de vida), cujas principais causas são gastroenterites agudas e desidratação infantil causadas pela ingestão acidental de patógenos entéricos."
    ),
    (
        "No município de Londrina, durante o período letivo, agentes sanitários constataram aumento expressivo de crianças com dores abdominais crônicas, retardo de crescimento e anemia ferropriva grave. O diagnóstico laboratorial apontou infecção massiva por Ancylostoma duodenale. Qual medida de saneamento e educação em saúde rompe definitivamente esse elo epidemiológico?",
        [
            "Implantação de saneamento com eliminação de defecação ao ar livre e uso constante de calçados fechados pela população.",
            "Aplicação de inseticidas termonebulizadores (fumacê) para eliminação de moscas varejeiras no pátio escolar.",
            "Instalação de telas de nylon milimétricas nas janelas das residências para impedir a entrada de maruins.",
            "Distribuição de filtros de carvão ativado sem necessidade de calçar os pés ou construir banheiros domiciliares.",
            "Proibição do banho de chuveiro diário em crianças menores de dez anos para preservar a microbiota da pele."
        ],
        "A",
        "O ancilóstomo penetra ativamente através da pele nua em contato com solos contaminados por fezes humanas ricas em larvas filarioides. A instalação de vasos sanitários ligados à rede coletora e o uso de sapatos barram a via de penetração tegumentar."
    ),
    (
        "Em 1854, o médico britânico John Snow confrontou a teoria miasmática durante um surto letal de cólera em Londres. Qual foi o método epidemiológico inovador utilizado por Snow para identificar a fonte de infecção?",
        [
            "Mapeamento georreferenciado dos óbitos domiciliares e correlação espacial da mortalidade com a proximidade da bomba d'água da Broad Street.",
            "Isolamento em microscópio eletrônico de alta resolução da toxina bacteriana presente em amostras do ar nebuloso.",
            "Coleta de sangue de todos os moradores do bairro para contagem de glóbulos brancos em câmaras de Neubauer.",
            "Realização de autópsias pulmonares para demonstrar que o pulmão continha fuligem de carvão mineral de lareiras.",
            "Criação da primeira vacina de RNA mensageiro contra o bacilo colérico aplicada em voluntários da cervejaria local."
        ],
        "A",
        "Snow desenhou um mapa epidemiológico pioneiro demonstrando que a densidade de mortes decrescia conforme a distância da bomba manual de água da Broad Street, revelando que a água contaminada por infiltração de esgoto era o veículo transmissor."
    ),
    (
        "A Terapia de Reidratação Oral (TRO), consagrada pelo uso do soro caseiro ou de sais padronizados pela OMS, fundamenta-se em qual princípio fisiológico do transporte celular no epitélio intestinal?",
        [
            "No funcionamento preservado do cotransportador simporte de sódio-glicose (SGLT-1), que transporta água passivamente para o sangue por arrasto osmótico.",
            "Na ativação de canais de cloro dependentes de ATP que expulsam toxinas bacterianas pela urina concentrada.",
            "Na paralisia transitória da motilidade gástrica impedindo que o estômago transfira o bolo fecal para o ceco.",
            "Na absorção estritamente passiva de água por microporos da mucosa sem necessidade de solutos iônicos.",
            "Na destruição lítica das cápsulas lipídicas das bactérias invasoras promovida pela alta alcalinidade da glicose."
        ],
        "A",
        "A toxina colérica inibe a absorção regular de sódio, mas não afeta o cotransportador SGLT-1. Quando glicose e sódio entram juntos na proporção estequiométrica correta, criam um gradiente osmótico que força a reabsorção de água pelo organismo."
    ),
    (
        "Em uma Estação de Tratamento de Esgoto do tipo lodos ativados convencionais, o operador observa queda acentuada da concentração de oxigênio dissolvido nos reatores aeróbios. Qual consequência operacional e ambiental decorre diretamente dessa falha?",
        [
            "Morte da microbiota aeróbia depuradora, provocando decomposição anaeróbia indesejada, mau odor e efluente final com alta Demanda Bioquímica de Oxigênio (DBO).",
            "Aumento da taxa de potabilidade do efluente permitindo seu envasamento comercial como água mineral de mesa.",
            "Crescimento acelerado de algas diatomáceas que transformam o lodo residual em biocombustível de aviação.",
            "Esterilização completa de todos os vírus entéricos devido à ausência total de pressão gasosa atmosférica.",
            "Solidificação imediata de todo o volume hídrico em placas de gelo seco no interior das tubulações coletoras."
        ],
        "A",
        "O sistema de lodos ativados depende de insuflação constante de oxigênio para manter as bactérias aeróbias ativas na degradação da matéria orgânica. Sem aeração, o processo colapsa e o efluente lançado no rio continuará poluente e anóxico."
    ),
    (
        "Durante uma inspeção técnica a um lixão desativado, ambientalistas detectaram percolação de líquido negro com forte odor amoniacal e metais pesados atingindo uma lagoa vizinha. Que substância é essa e qual é o seu mecanismo de formação?",
        [
            "Chorume, formado pela lixiviação das águas pluviais combinada à decomposição biológica e solubilização de compostos do lixo orgânico acumulado.",
            "Biogás liqüefeito, condensado pelo esfriamento da atmosfera noturna sobre as camadas de argila expandida.",
            "Lodo ativado excedente, expelido pelas raízes de árvores leguminosas que colonizaram a superfície do entulho.",
            "Ácido fluossilícico puro, precipitado a partir de reações espontâneas entre garrafas de vidro e latas de alumínio.",
            "Sulfato de alumínio anidro, derivado da evaporação de reservatórios de decantação de águas pluviais."
        ],
        "A",
        "O chorume (ou lixiviado) resulta da infiltração da água da chuva através da massa de detritos em decomposição anaeróbia, extraindo toxinas, ácidos graxos voláteis e metais solúveis que contaminam gravemente o lençol freático se não houver impermeabilização."
    ),
    (
        "Um agente de endemias vistoriou um condomínio fechado de alto padrão e constatou índices alarmantes de larvas de Aedes aegypti em recipientes ornamentais de bromélias e pratos de vasos. O que esse fato demonstra sobre a epidemiologia das arboviroses?",
        [
            "Que a ocorrência de criadouros de mosquitos vetores não depende exclusivamente da renda familiar, mas sim de hábitos cotidianos de manejo hídrico.",
            "Que as bromélias e plantas tropicais atraem apenas fêmeas estéreis incapazes de transmitir as variantes virais da dengue.",
            "Que o Aedes aegypti prefere águas poluídas de esgotos a céu aberto em vez de água límpida acumulada da chuva.",
            "Que a transmissão de vírus respiratórios em condomínios é mediada unicamente por insetos polinizadores diurnos.",
            "Que o poder aquisitivo elevado confere imunidade humoral celular contra a picada de dípteros culicídeos."
        ],
        "A",
        "O mosquito transmissor da dengue adapta-se a depósitos artificiais com água limpa acumulada independentemente do padrão socioeconômico da moradia, tornando a educação sanitária e a vigilância entomológica indispensáveis em todos os estratos urbanos."
    ),
    (
        "A febre amarela apresenta dois ciclos epidemiológicos distintos no Brasil: o silvestre e o urbano. Embora o agente etiológico seja rigorosamente o mesmo vírus flavivírus, como se diferenciam esses dois ciclos?",
        [
            "No ciclo silvestre os vetores são mosquitos dos gêneros Haemagogus e Sabethes e os primatas são hospedeiros; no urbano o vetor é o Aedes aegypti e o homem é hospedeiro.",
            "No ciclo silvestre a transmissão ocorre pelo consumo de frutos caídos; no urbano dá-se pela inalação de gotículas respiratórias de tosse.",
            "No ciclo silvestre a infecção restringe-se a répteis escamados; no ciclo urbano atinge apenas cães e gatos sem coleira repelente.",
            "No ciclo silvestre o vírus ataca o tecido muscular estriado; no urbano penetra exclusivamente no córtex cerebral occipital.",
            "No ciclo silvestre a vacina é contraindicada; no ciclo urbano a vacina perde a eficácia por causa da poluição automotiva."
        ],
        "A",
        "No ambiente florestal brasileiro, primatas não humanos atuam como reservatórios primários e mosquitos copícolas (Haemagogus/Sabethes) como vetores. Já o ciclo urbano, erradicado no país desde 1942, teria como vetor o Aedes aegypti e o ser humano como fonte."
    ),
    (
        "Uma cidade litorânea sofreu fortes ressacas marítimas que inundaram o sistema de drenagem pluvial, provocando refluxo de água e alagamento em áreas baixas habitadas por roedores. Dias após, dezenas de moradores procuraram o hospital com icterícia, mialgia intensa nas panturrilhas e oligúria. Qual hipótese diagnóstica e medida profilática são mais adequadas?",
        [
            "Leptospirose grave (Síndrome de Weil); a profilaxia requer drenagem urbana adequada, controle de roedores e evitar contato com águas de inundação.",
            "Esquistossomose mansônica hiperaguda; a profilaxia exige aplicação massiva de cloro em pó na beira do oceano.",
            "Malária falciparum cerebral; a profilaxia consiste no uso coletivo de mosquiteiros impregnados com inseticida em quartos de hotel.",
            "Toxoplasmose congênita; a profilaxia requer o isolamento hospitalar de pombos urbanos que pousam em telhados de hospitais.",
            "Doença de Chagas aguda; a profilaxia baseia-se na demolição preventiva de todas as construções de alvenaria próximas à praia."
        ],
        "A",
        "A presença de icterícia associada a mialgia aguda nas panturrilhas e histórico de imersão em água de alagamento é o quadro clássico da Síndrome de Weil (leptospirose grave), exigindo antibioticoterapia precoce e controle mecânico de roedores de esgoto."
    ),
    (
        "Por que as doenças diarreicas e verminoses intestinais são classificadas pela epidemiologia contemporânea como Doenças Tropicais Negligenciadas (DTNs) e marcadores de desigualdade social?",
        [
            "Porque afetam desproporcionalmente populações em extrema vulnerabilidade socioeconômica, desprovidas de saneamento e negligenciadas pela indústria farmacêutica global.",
            "Porque são causadas exclusivamente por parasitas mutantes resistentes a todos os antimicrobianos já sintetizados em laboratório.",
            "Porque acometem apenas indivíduos com anomalias genéticas raras na síntese de anticorpos secretórios da classe imunoglobulina E.",
            "Porque deixaram de existir em todo o continente americano após a descoberta e popularização do sabão em barra glicerinado.",
            "Porque são transmitidas exclusivamente por animais exóticos introduzidos ilegalmente no comércio clandestino de zoológicos."
        ],
        "A",
        "As DTNs mantêm forte correlação com a privação sanitária, a falta de moradia digna e a escassez de investimentos farmacêuticos em fármacos acessíveis, perpetuando quadros de anemia, absenteísmo escolar e estagnação socioeconômica em comunidades vulneráveis."
    ),
    (
        "Um gestor municipal de saúde precisa escolher onde alocar uma verba orçamentária suplementar: na compra de um tomógrafo computadorizado de última geração para o pronto-socorro central ou na extensão de rede de esgoto para um bairro periférico onde a mortalidade infantil é de 35 por mil. Sob a perspectiva da Atenção Primária e Saúde Coletiva, qual é a escolha de maior impacto epidemiológico?",
        [
            "Na expansão da rede de esgoto e água potável, pois atua nos determinantes sociais prevenindo óbitos infantis e internações antes de sua manifestação clínica.",
            "Na compra do tomógrafo, pois permite diagnosticar diarreias bacterianas com precisão de imagens tridimensionais do intestino.",
            "Na compra de equipamentos hospitalares sofisticados para aumentar o faturamento financeiro de médicos especialistas terceirizados.",
            "Na contratação de publicidade em emissoras de televisão sobre hábitos de higiene sem construir infraestrutura física sanitária.",
            "Na reserva do dinheiro em contas de investimento financeiro sem aplicação em nenhuma política pública de saúde comunitária."
        ],
        "A",
        "Estudos do Banco Mundial e da OMS indicam que cada unidade monetária aplicada em saneamento poupa múltiplos recursos hospitalares posteriores, erradicando a etiologia básica da desidratação e da verminose infantil nos territórios mais desprovidos."
    ),
    (
        "Qual é a relação direta entre o ciclo de vida da Taenia solium e da Taenia saginata e as deficiências de saneamento básico e inspeção veterinária?",
        [
            "A ingestão de ovos ou cisticercos em carnes de porco ou boi contaminadas decorre de criações que entram em contato com fezes humanas sem sanitários.",
            "Os vermes adultos produzem esporos que viajam quilômetros pela corrente de ar atmosférico e infectam o gado por inalação.",
            "A contaminação de bovinos e suínos acontece exclusivamente pela picada de percevejos hematófagos das pastagens.",
            "As tênias necessitam de caramujos de água doce para transformar seus embriões em larvas flageladas resistentes ao frio.",
            "O consumo de legumes lavados com água com cloro atua como gatilho hormonal para a postura de ovos nos músculos animais."
        ],
        "A",
        "A teníase e a cisticercose ocorrem quando o gado tem acesso a pastos ou água contaminados por dejetos humanos contendo proglotes com ovos, evidenciando como a ausência de esgotamento doméstico perpetua zoonoses parasitárias no campo."
    ),
    (
        "Em um município com frequentes surtos sazonais de gastroenterite infecciosa após fortes chuvas, a equipe técnica da vigilância sanitária coletou amostras de água de cisternas comunitárias e encontrou contagens elevadas de Escherichia coli. O que a detecção dessa bactéria indica especificamente?",
        [
            "Contaminação fecal recente da água por dejetos de animais de sangue quente ou seres humanos, sinalizando risco iminente de patógenos entéricos.",
            "Presença natural e inofensiva de microrganismos que aceleram a digestão celulósica e purificam mananciais profundos.",
            "Que a água foi superclorada na estação de tratamento e perdeu sua capacidade de dissolver minerais essenciais.",
            "Evolução autotrófica de algas verdes unicelulares indicando que o manancial é puríssimo e mineralmente balanceado.",
            "Ausência completa de qualquer perigo biológico, pois a referida espécie bacteriana sintetiza vitaminas protetoras no estômago."
        ],
        "A",
        "A Escherichia coli integra a microbiota do trato digestório humano e de endotermos, atuando como o mais confiável indicador biológico de contaminação fecal e de risco de veiculação de patógenos como Salmonella, Shigella e vírus entéricos."
    ),
    (
        "Qual é a importância epidemiológica do Princípio da Equidade no Sistema Único de Saúde (SUS) diante da heterogeneidade espacial do saneamento nas capitais brasileiras?",
        [
            "Direcionar proporcionalmente mais recursos e equipes de saúde da família para áreas periféricas com piores índices sanitários e maior vulnerabilidade.",
            "Cobrar impostos municipais mais elevados de famílias que moram em palafitas sem saneamento para financiar hospitais centrais.",
            "Garantir exatamente os mesmos recursos orçamentários per capita a todos os bairros sem levar em conta carências pré-existentes.",
            "Permitir que hospitais públicos recusem o atendimento de imigrantes e populações em situação de rua desprovidas de domicílio fixo.",
            "Incentivar o fechamento definitivo de unidades básicas de saúde em bairros periféricos para concentrar investimentos em consultórios privados."
        ],
        "A",
        "A equidade doutrinária do SUS prevê tratar desigualmente os desiguais, alocando maior atenção e investimentos sanitários nos bolsões de exclusão onde o risco biológico e a ausência de infraestrutura urbana são críticos."
    ),
    (
        "Como a vacinação em massa contra o rotavírus humano, introduzida no Programa Nacional de Imunizações (PNI) do Brasil em 2006, modificou o perfil das internações pediátricas por diarreia?",
        [
            "Provocou queda vertiginosa nas internações e óbitos de lactentes por desidratação decorrente de diarreias virais graves em todo o país.",
            "Aumentou a incidência de infecções bacterianas hospitalares pelo enfraquecimento artificial do sistema fagocítico.",
            "Eliminou a necessidade de tratamento de água e coleta de esgoto nas cidades brasileiras com mais de cem mil habitantes.",
            "Substituiu integralmente a resposta imunitária celular conferida pelo aleitamento materno exclusivo durante os dois primeiros anos.",
            "Teve eficácia restrita a adultos idosos sem alterar as estatísticas de mortalidade neonatal e pós-neonatal."
        ],
        "A",
        "A imunização oral com a vacina contra rotavírus reduziu em mais de 40% as hospitalizações por diarreia severa em crianças menores de um ano no Brasil, demonstrando a sinergia entre imunizações públicas e saneamento ambiental."
    ),
    (
        "Em uma Estação de Tratamento de Água convencional, a etapa de floculação requer velocidade de agitação mecânica significativamente menor do que a da coagulação. Qual é a justificativa técnica dessa redução na velocidade das pás?",
        [
            "Permitir o contato suave entre as partículas desestabilizadas para que cresçam em tamanho sem que os flocos gelatinosos já formados se rompam.",
            "Evitar que a água ferva espontaneamente em virtude do atrito gerado pelos eixos de aço inoxidável em movimento rápido.",
            "Impedir que o oxigênio atmosférico se dissolva na água, pois o gás oxigênio inibe a precipitação do hidróxido de alumínio.",
            "Facilitar a proliferação biológica de cianobactérias filtradoras que se alimentam de resíduos orgânicos pesados.",
            "Economizar energia elétrica de modo que os motores trabalhem desligados durante a maior parte do ciclo de limpeza."
        ],
        "A",
        "Enquanto a coagulação exige agitação rápida e violenta para dispersar o coagulante em segundos, a floculação demanda movimentação lenta e gradativa; caso as pás girem velozmente, os choques mecânicos quebram os flocos em formação."
    ),
    (
        "Por que as populações ribeirinhas da bacia Amazônica e do Pantanal, mesmo cercadas por abundantes corpos d'água superficiais, apresentam elevada prevalência de parasitoses intestinais?",
        [
            "Porque os rios recebem dejetos sanitários brutos e a ausência de infraestrutura local de tratamento torna o consumo direto da água um vetor de transmissão.",
            "Porque a água dos rios amazônicos possui teores naturais de sais minerais incompatíveis com a integridade das células estomacais humanas.",
            "Porque a vegetação de floresta equatorial libera esporos tóxicos que transformam o oxigênio da água em ácido cianídrico volátil.",
            "Porque a insolação intensa dos trópicos destrói os leucócitos dos ribeirinhos impedindo a resposta adaptativa a qualquer antígeno.",
            "Porque essas comunidades alimentam-se unicamente de peixes crus de cativeiro alimentados com rações industriais infectadas."
        ],
        "A",
        "A disponibilidade volumétrica de água bruta não equivale a acesso à água potável; em comunidades isoladas ribeirinhas sem saneamento, o mesmo rio que abastece os lares recebe dejetos humanos, estabelecendo ciclos ininterruptos de veiculação hídrica."
    ),
    (
        "Um trabalhador da construção civil contraiu tétano acidentalmente após perfurar a planta do pé com um prego oxidado enterrado no solo de um canteiro de obras. Em termos epidemiológicos e preventivos, como o tétano se classifica?",
        [
            "Uma doença infecciosa não contagiosa provocada pela exotoxina da bactéria Clostridium tetani, prevenível universalmente pela vacina antitetânica.",
            "Uma zoonose de veiculação hídrica fecal-oral transmitida pela ingestão involuntária de larvas de nematódeos aquáticos.",
            "Uma arbovirose urbana transmitida pela saliva infectada de dípteros flebotomíneos que se reproduzem em pregos velhos.",
            "Uma virose respiratória aguda que se propaga pela inalação de gotículas liberadas por portadores assintomáticos em obras.",
            "Uma intoxicação alimentar aguda provocada pela ingestão de conservas vegetais caseiras mal esterilizadas."
        ],
        "A",
        "O tétano decorre da germinação dos esporos anaeróbios do Clostridium tetani em feridas profundas desprovidas de oxigênio, produzindo tetanospasmina. Não passa de pessoa para pessoa e sua prevenção baseia-se na vacina do tétano com reforços decenais."
    ),
    (
        "Qual é o impacto epidemiológico positivo da coleta seletiva e da reciclagem formal de resíduos sólidos sobre o manejo e a vida útil dos aterros sanitários municipais?",
        [
            "Desvia materiais recicláveis secos (plásticos, vidros e metais) da destinação final, diminuindo o volume compactado e estendendo a longevidade do aterro em anos.",
            "Elimina completamente a geração de chorume e biogás na massa de resíduos orgânicos residuais enterrada.",
            "Permite transformar o chorume bruto em água potável instantaneamente sem necessidade de lagoas de aeração.",
            "Esteriliza os resíduos hospitalares infecciosos antes que eles cheguem aos fornos de incineração autorizados.",
            "Torna desnecessária a compactação mecânica diária e a aplicação de geomembranas protetoras sobre o solo."
        ],
        "A",
        "Ao retirar materiais de decomposição lentíssima do fluxo de resíduos que entra no aterro sanitário, a reciclagem economiza volume útil nas células de disposição, reduzindo o custo público com novas desapropriações de terra."
    ),
    (
        "Nas periferias urbanas brasileiras desprovidas de pavimentação asfáltica e drenagem de bueiros, a formação de poças de esgoto em valas a céu aberto atua de que forma sobre a incidência de infecções parasitárias em crianças em idade escolar?",
        [
            "Cria ambientes ideais para proliferação de vetores mecânicos e contato tegumentar direto com ovos e larvas de helmintos durante o lazer na rua.",
            "Estimula a síntese cutânea de vitamina D impedindo que as crianças manifestem quadros alérgicos respiratórios.",
            "Bloqueia a transmissão de vírus respiratórios em virtude da evaporação rápida de compostos de enxofre esterilizantes.",
            "Reduz a absorção de nutrientes no estômago mas compensa aumentando a resistência física e imunológica das crianças.",
            "Não interfere na saúde das crianças, visto que a epiderme humana é totalmente impermeável a bactérias e parasitas aquáticos."
        ],
        "A",
        "Valas de esgoto expostas propiciam contato cutâneo acidental de pés descalços com fezes ricas em helmintos e bactérias entéricas, além de atrair moscas que transportam patógenos até os pratos de comida nas casas."
    )
]

questoes_dificeis = [
    (
        "Em um município brasileiro do semiárido com população de $40.000 \\text{ habitantes}$, nasceram vivos $800 \\text{ bebês}$ ao longo do ano civil de 2024. No mesmo período, o sistema de vigilância epidemiológica municipal registrou o óbito de $24 \\text{ crianças menores de 1 ano de vida}$, das quais $8 \\text{ faleceram antes do 28º dia}$ (período neonatal) e $16 \\text{ faleceram entre o 28º dia e 1 ano de vida}$ (período pós-neonatal) devido a diarreias agudas e desidratação decorrentes da ausência de água tratada. Calcule a Taxa de Mortalidade Infantil (TMI) total por mil nascidos vivos e a taxa de mortalidade pós-neonatal correspondente:",
        [
            "TMI total de 30,0 óbitos por mil nascidos vivos e taxa de mortalidade pós-neonatal de 20,0 óbitos por mil nascidos vivos (revelando grave carência sanitária evitável).",
            "TMI total de 12,0 óbitos por mil nascidos vivos e pós-neonatal de 4,0 óbitos por mil nascidos vivos.",
            "TMI total de 60,0 óbitos por mil nascidos vivos e pós-neonatal de 40,0 óbitos por mil nascidos vivos.",
            "TMI total de 8,0 óbitos por mil nascidos vivos e pós-neonatal de 16,0 óbitos por mil nascidos vivos.",
            "TMI total de 24,0 óbitos por mil nascidos vivos e pós-neonatal de 8,0 óbitos por mil nascidos vivos."
        ],
        "A",
        r"**Etapa 1: Cálculo da Taxa de Mortalidade Infantil (TMI) total.**" + "\n" + r"A TMI total é a razão entre o total de óbitos infantis em menores de 1 ano e os nascidos vivos, multiplicada por 1.000:" + "\n" + r"$$\text{TMI} = \frac{\text{Óbitos totais } < 1 \text{ ano}}{\text{Nascidos Vivos}} \times 1.000 = \frac{24}{800} \times 1.000 = 0{,}030 \times 1.000 = 30{,}0 \text{ óbitos/1.000 NV}$$",
        r"**Etapa 2: Cálculo da taxa de mortalidade infantil pós-neonatal.**" + "\n" + r"Considerando apenas os 16 óbitos tardios (28 dias a menores de 1 ano):" + "\n" + r"$$\text{TMI}_{\text{pós-neonatal}} = \frac{16}{800} \times 1.000 = 0{,}020 \times 1.000 = 20{,}0 \text{ óbitos/1.000 NV}$$" + "\n" + r"A taxa pós-neonatal responde por dois terços (66,7%) de todas as perdas infantis locais, o que atesta que a maioria absoluta dos óbitos decorre de causas hidrossanitárias integralmente preveníveis por saneamento básico e hidratação oral."
    ),
    (
        "Uma Estação de Tratamento de Água (ETA) municipal capta uma vazão constante de $Q = 200 \\text{ litros por segundo}$ ($0{,}20 \\text{ m}^3\\text{/s}$) de água bruta em uma represa eutrofizada. Para assegurar a desinfecção microbiológica e atender ao padrão sanitário de potabilidade da Portaria GM/MS nº 888, a dosagem de cloro aplicada na câmara de contato deve ser de $3{,}0 \\text{ mg de Cl}_2 \\text{ por litro de água}$. Calcule a massa total de cloro puro consumida em um dia inteiro de operação contínua (24 horas) em quilogramas (kg) e a massa de hipoclorito de sódio comercial em solução a $12\\%$ em massa necessária:",
        [
            "Consumo diário de 51,84 kg de cloro puro, demandando 432 kg da solução comercial de hipoclorito a 12% por dia.",
            "Consumo diário de 5,18 kg de cloro puro e 43,2 kg de solução a 12%.",
            "Consumo diário de 518,4 kg de cloro puro e 4.320 kg de solução a 12%.",
            "Consumo diário de 24,0 kg de cloro puro e 200 kg de solução a 12%.",
            "Consumo diário de 60,0 kg de cloro puro e 500 kg de solução a 12%."
        ],
        "A",
        r"**Etapa 1: Determinação do volume diário de água tratada e da massa de cloro puro.**" + "\n" + r"Volume diário em litros ($V$):" + "\n" + r"$$V = 200 \text{ L/s} \times 3.600 \text{ s/h} \times 24 \text{ h} = 17.280.000 \text{ litros de água/dia}$$" + "\n" + r"Massa de cloro puro necessária ($M_{\text{cloro}}$):" + "\n" + r"$$M_{\text{cloro}} = 17.280.000 \text{ L} \times 3{,}0 \text{ mg/L} = 51.840.000 \text{ mg} = 51{,}84 \text{ kg de Cl}_2\text{/dia}$$",
        r"**Etapa 2: Dimensionamento da massa da solução comercial a 12%.**" + "\n" + r"Como a solução contém apenas $12\%$ ($0{,}12$) de princípio ativo útil em massa:" + "\n" + r"$$M_{\text{solução}} = \frac{51{,}84 \text{ kg}}{0{,}12} = 432{,}0 \text{ kg de solução/dia}$$" + "\n" + r"Esse cálculo dimensiona a logística de fornecimento de reagentes químicos essenciais para garantir o residual bactericida na rede de tubulações urbanas."
    ),
    (
        "Em um bairro de periferia sem saneamento com $5.000 \\text{ habitantes}$, a incidência de parasitoses intestinais por *Giardia lamblia* atinge alarmantes $1.200 \\text{ casos anuais}$ ($24\\%$ da população). O município implantou obras de extensão da rede de água tratada e esgotamento com investimento financiado. Dois anos após a entrega da infraestrutura sanitária, o número de casos anuais despencou para $120 \\text{ casos anuais}$. Calcule a taxa de redução percentual na morbidade por giardíase e a nova taxa de incidência anual de casos a cada 1.000 habitantes:",
        [
            "Redução percentual de 90% na morbidade e nova taxa de incidência de 24 casos por mil habitantes ao ano.",
            "Redução percentual de 50% na morbidade e nova taxa de incidência de 120 casos por mil habitantes ao ano.",
            "Redução percentual de 99% na morbidade e nova taxa de incidência de 5 casos por mil habitantes ao ano.",
            "Redução percentual de 75% na morbidade e nova taxa de incidência de 50 casos por mil habitantes ao ano.",
            "Redução percentual de 10% na morbidade e nova taxa de incidência de 200 casos por mil habitantes ao ano."
        ],
        "A",
        r"**Etapa 1: Cálculo da redução percentual de casos de giardíase.**" + "\n" + r"Variação absoluta de casos: $\Delta C = 1.200 - 120 = 1.080 \text{ casos evitados}$." + "\n" + r"Redução percentual relativa:" + "\n" + r"$$\text{Redução (\%)} = \frac{1.080}{1.200} \times 100 = 0{,}90 \times 100 = 90{,}0\%$$",
        r"**Etapa 2: Cálculo da taxa de incidência padronizada por mil habitantes.**" + "\n" + r"Incidência posterior à intervenção sanitária:" + "\n" + r"$$\text{Incidência} = \frac{120 \text{ casos}}{5.000 \text{ hab}} \times 1.000 = 0{,}024 \times 1.000 = 24{,}0 \text{ casos por 1.000 hab/ano}$$" + "\n" + r"Antes da obra, a incidência era de $\frac{1.200}{5.000} \times 1.000 = 240 \text{ casos/1.000 hab}$, demonstrando o impacto transformador do saneamento no controle de protozooses entéricas."
    ),
    (
        "Um estudo econométrico de saúde pública avaliou os custos hospitalares diretos associados a internações por doenças diarreicas agudas infantis em um estado da federação. A cada internação pediátrica evitada, o SUS economiza em média 1.500,00 reais em diárias hospitalares e antibióticos. A prefeitura investiu 3.000.000,00 reais na pavimentação de valas e implantação de rede coletora de esgoto em três favelas, evitando 3.200 internações pediátricas ao longo de três anos. Calcule a economia financeira bruta gerada ao SUS em reais e a razão de retorno do investimento sobre o valor aplicado:",
        [
            "Economia bruta de 4.800.000,00 reais gerada ao SUS, resultando em uma razão de retorno de 1,60 real economizado em saúde hospitalar para cada 1 real investido diretamente na infraestrutura.",
            "Economia bruta de 3.200.000,00 reais e razão de retorno de 0,50 real economizado por real investido.",
            "Economia bruta de 1.500.000,00 reais e razão de retorno de 1,00 real economizado por real investido.",
            "Economia bruta de 10.000.000,00 reais e razão de retorno de 5,00 reais economizados por real investido.",
            "Economia bruta de 480.000,00 reais e razão de retorno de 0,16 real economizado por real investido."
        ],
        "A",
        r"**Etapa 1: Cálculo da economia bruta hospitalar gerada ao erário público.**" + "\n" + r"Economia total em reais decorrente das internações infantis evitadas:" + "\n" + r"$$\text{Economia} = 3.200 \text{ internações} \times 1.500{,}00 \text{ reais} = 4.800.000{,}00 \text{ reais}$$",
        r"**Etapa 2: Determinação da razão benefício-custo do investimento sanitário.**" + "\n" + r"Razão de retorno econômico:" + "\n" + r"$$\text{Razão} = \frac{4.800.000{,}00 \text{ reais}}{3.000.000{,}00 \text{ reais}} = 1{,}60$$" + "\n" + r"Apenas em custos hospitalares imediatos, a intervenção de saneamento pagou integralmente seu investimento e gerou 60% de excedente financeiro líquido aos cofres públicos, corroborando as diretrizes da OMS."
    ),
    (
        "Uma criança com gastroenterite e desidratação aguda moderada de $10 \\text{ kg}$ de peso corpóreo necessita receber Terapia de Reidratação Oral (TRO). A recomendação médica pediátrica dita a administração de $75 \\text{ mL de soro de reidratação oral por kg de peso}$ nas primeiras 4 horas de tratamento ambulatorial supervisionado na Unidade Básica de Saúde. Se a solução for administrada em doses fracionadas com copo medidor de $50 \\text{ mL}$ a cada 20 minutos, calcule o volume total prescrito em mililitros e o número de doses de 50 mL a serem ingeridas:",
        [
            "Volume total prescrito de 750 mL de solução oral, administrado em exatamente 15 doses fracionadas de 50 mL ao longo das 4 horas.",
            "Volume total de 1.500 mL administrado em 30 doses de 50 mL.",
            "Volume total de 500 mL administrado em 10 doses de 50 mL.",
            "Volume total de 300 mL administrado em 6 doses de 50 mL.",
            "Volume total de 2.000 mL administrado em 40 doses de 50 mL."
        ],
        "A",
        r"**Etapa 1: Cálculo do volume hídrico total prescrito para reidratação rápida.**" + "\n" + r"Volume total requerido ($V_{\text{total}}$):" + "\n" + r"$$V_{\text{total}} = 10 \text{ kg} \times 75 \text{ mL/kg} = 750 \text{ mL de soro}$$",
        r"**Etapa 2: Determinação do fracionamento de administração das doses.**" + "\n" + r"Como o tempo total é de $4 \text{ horas} = 240 \text{ minutos}$ e o intervalo entre administrações é de 20 minutos:" + "\n" + r"$$\text{Número de doses} = \frac{240 \text{ min}}{20 \text{ min}} = 12 \text{ intervalos} \implies \text{Volume por dose} = \frac{750 \text{ mL}}{15 \text{ doses}} = 50 \text{ mL/dose}$$" + "\n" + r"O fracionamento em pequenos volumes de 50 mL evita o reflexo de vômito e saturação gástrica, viabilizando a absorção transepitelial intestinal ótima via carreadores SGLT-1."
    ),
    (
        "Uma cidade de $100.000 \\text{ habitantes}$ gera em média $150 \\text{ litros de esgoto sanitário bruto por pessoa ao dia}$, com concentração média de matéria orgânica medida como Demanda Bioquímica de Oxigênio de $\\text{DBO} = 300 \\text{ mg/L}$. Esse esgoto é canalizado para uma Estação de Tratamento de Esgoto (ETE) com sistema de lodos ativados de alta eficiência com remoção de $92\\%$ da DBO solúvel. Calcule a carga total diária de DBO gerada pela população em quilogramas (kg DBO/dia) e a massa de DBO residual lançada no rio receptor após o tratamento:",
        [
            "Carga gerada de 4.500 kg DBO/dia e carga residual remanescente lançada no corpo hídrico de apenas 360 kg DBO/dia.",
            "Carga gerada de 45.000 kg DBO/dia e residual de 3.600 kg DBO/dia.",
            "Carga gerada de 1.500 kg DBO/dia e residual de 120 kg DBO/dia.",
            "Carga gerada de 450 kg DBO/dia e residual de 36 kg DBO/dia.",
            "Carga gerada de 30.000 kg DBO/dia e residual de 2.400 kg DBO/dia."
        ],
        "A",
        r"**Etapa 1: Cálculo do volume total de esgoto e da carga diária gerada de DBO.**" + "\n" + r"Vazão volumétrica diária de esgoto ($Q$):" + "\n" + r"$$Q = 100.000 \text{ hab} \times 150 \text{ L/hab/dia} = 15.000.000 \text{ L/dia} = 15.000 \text{ m}^3\text{/dia}$$" + "\n" + r"Carga diária de DBO afluente:" + "\n" + r"$$\text{Carga}_{\text{gerada}} = 15.000.000 \text{ L} \times 300 \text{ mg/L} = 4.500.000.000 \text{ mg} = 4.500 \text{ kg DBO/dia}$$",
        r"**Etapa 2: Cálculo da carga poluente efluente lançada após 92% de remoção.**" + "\n" + r"A carga residual remanescente equivale a $8\%$ ($0{,}08$) do total:" + "\n" + r"$$\text{Carga}_{\text{efluente}} = 4.500 \text{ kg} \times (1 - 0{,}92) = 4.500 \times 0{,}08 = 360 \text{ kg DBO/dia}$$" + "\n" + r"A remoção biológica de 4.140 kg de DBO por dia impede o colapso por anoxia do rio receptor, preservando a vida aquática e a segurança sanitária de populações a jusante."
    ),
    (
        "Um aterro sanitário projetado para um município metropolitano recebe diariamente $500 \\text{ toneladas de resíduos sólidos urbanos}$. Sabendo que a massa de lixo após espalhamento e compactação mecânica com tratores atinge uma massa específica aparente de $\\rho = 0{,}80 \\text{ t/m}^3$ e que o material de recobrimento diário com solo argiloso consome $20\\%$ de volume adicional em relação ao volume de lixo compactado, calcule o volume total diário consumido nas células de aterro em metros cúbicos (m³/dia) e a área de célula consumida em um ano com profundidade útil média de $5{,}0 \\text{ metros}$:",
        [
            "Volume diário consumido de 750 metros cúbicos por dia e área territorial anual requerida de aproximadamente 54.750 metros quadrados (5,475 hectares).",
            "Volume diário de 625 metros cúbicos por dia e área anual de 45.000 metros quadrados.",
            "Volume diário de 1.500 metros cúbicos por dia e área anual de 109.500 metros quadrados.",
            "Volume diário de 400 metros cúbicos por dia e área anual de 29.200 metros quadrados.",
            "Volume diário de 800 metros cúbicos por dia e área anual de 58.400 metros quadrados."
        ],
        "A",
        r"**Etapa 1: Determinação do volume diário de lixo compactado e solo de cobertura.**" + "\n" + r"Volume de resíduos compactados ($V_{\text{lixo}}$):" + "\n" + r"$$V_{\text{lixo}} = \frac{500 \text{ toneladas}}{0{,}80 \text{ t/m}^3} = 625 \text{ m}^3\text{/dia}$$" + "\n" + r"Volume total incluindo $20\%$ de solo de cobertura argilosa:" + "\n" + r"$$V_{\text{total/dia}} = 625 \text{ m}^3 \times 1{,}20 = 750 \text{ m}^3\text{/dia}$$",
        r"**Etapa 2: Cálculo do consumo de volume e área superficial em um ano.**" + "\n" + r"Volume anual acumulado:" + "\n" + r"$$V_{\text{anual}} = 750 \text{ m}^3\text{/dia} \times 365 \text{ dias} = 273.750 \text{ m}^3\text{/ano}$$" + "\n" + r"Área de solo requerida com profundidade média de $h = 5{,}0 \text{ m}$:" + "\n" + r"$$A = \frac{V_{\text{anual}}}{h} = \frac{273.750 \text{ m}^3}{5{,}0 \text{ m}} = 54.750 \text{ m}^2 = 5{,}475 \text{ hectares/ano}$$" + "\n" + r"Esse dimensionamento evidencia a necessidade de políticas agressivas de compostagem e reciclagem para retardar a saturação física do aterro sanitário."
    ),
    (
        "Na análise epidemiológica de uma investigação de surto em uma escola rural com 200 alunos e 20 professores, 44 pessoas manifestaram febre alta súbita, cólicas e diarreia profusa com sangue 48 horas após um piquenique. A investigação revelou que a maionese caseira servida foi feita com ovos crus de galinhas criadas soltas e água de poço sem cloração. Sabendo que 160 indivíduos comeram a maionese e 60 não comeram, e que dos 160 que comeram, 40 adoeceram, enquanto dos 60 que não comeram, apenas 4 adoeceram, calcule a Taxa de Ataque nos expostos e nos não expostos, e a Razão de Risco (Risco Relativo):",
        [
            "Taxa de ataque de 25% nos expostos, 6,67% nos não expostos e Risco Relativo de 3,75 (comprovando forte associação causal com o consumo da maionese contaminada).",
            "Taxa de ataque de 50% nos expostos, 10% nos não expostos e Risco Relativo de 5,00.",
            "Taxa de ataque de 20% nos expostos, 20% nos não expostos e Risco Relativo de 1,00.",
            "Taxa de ataque de 80% nos expostos, 2% nos não expostos e Risco Relativo de 40,0.",
            "Taxa de ataque de 10% nos expostos, 40% nos não expostos e Risco Relativo de 0,25."
        ],
        "A",
        r"**Etapa 1: Cálculo das taxas de ataque nos grupos exposto e não exposto.**" + "\n" + r"Taxa de ataque nos alunos e professores que consumiram a maionese ($TA_{\text{expostos}}$):" + "\n" + r"$$TA_{\text{expostos}} = \frac{40}{160} = 0{,}25 \implies 25{,}0\%$$" + "\n" + r"Taxa de ataque no grupo que não consumiu o alimento suspeito ($TA_{\text{não expostos}}$):" + "\n" + r"$$TA_{\text{não expostos}} = \frac{4}{60} = 0{,}0667 \implies 6{,}67\%$$",
        r"**Etapa 2: Determinação do Risco Relativo (RR) e inferência epidemiológica.**" + "\n" + r"Razão de risco epidemiológico:" + "\n" + r"$$RR = \frac{TA_{\text{expostos}}}{TA_{\text{não expostos}}} = \frac{0{,}25}{0{,}0667} = 3{,}75$$" + "\n" + r"Quem consumiu a maionese contaminada teve probabilidade quase 4 vezes maior de adoecer, demonstrando a importância das boas práticas na manipulação de alimentos e potabilidade da água na prevenção de toxiinfecções bacterianas (como salmonelose)."
    ),
    (
        "Um reservatório de água potável de concreto armado de uma escola municipal possui formato cúbico com dimensões internas de $4{,}0 \\text{ metros de comprimento}$, $3{,}0 \\text{ metros de largura}$ e $2{,}0 \\text{ metros de altura útil}$. A direção precisa realizar a desinfecção semestral preventiva das paredes e da água utilizando solução de hipoclorito de sódio comercial com concentração de cloro ativo de $2{,}5\\%$ ($25.000 \\text{ mg/L}$). Para desinfetar o reservatório cheio a uma concentração de choque de $5{,}0 \\text{ mg de cloro por litro de água}$, calcule o volume total de água armazenada em litros e o volume de hipoclorito a 2,5% a ser adicionado:",
        [
            "Volume total de 24.000 litros de água e volume de 4,80 litros da solução de hipoclorito a 2,5%.",
            "Volume total de 240.000 litros de água e volume de 48,0 litros de hipoclorito a 2,5%.",
            "Volume total de 12.000 litros de água e volume de 2,40 litros de hipoclorito a 2,5%.",
            "Volume total de 24.000 litros de água e volume de 0,48 litro de hipoclorito a 2,5%.",
            "Volume total de 48.000 litros de água e volume de 9,60 litros de hipoclorito a 2,5%."
        ],
        "A",
        r"**Etapa 1: Cálculo do volume geométrico útil do reservatório escolar.**" + "\n" + r"Volume em metros cúbicos ($V_{\text{m}^3}$):" + "\n" + r"$$V = 4{,}0 \text{ m} \times 3{,}0 \text{ m} \times 2{,}0 \text{ m} = 24{,}0 \text{ m}^3$$" + "\n" + r"Convertendo para litros ($1 \text{ m}^3 = 1.000 \text{ L}$):" + "\n" + r"$$V = 24{,}0 \times 1.000 = 24.000 \text{ litros de água}$$",
        r"**Etapa 2: Cálculo da massa de cloro e do volume de hipoclorito comercial.**" + "\n" + r"Massa de cloro ativo puro necessária para atingir $5{,}0 \text{ mg/L}$:" + "\n" + r"$$M_{\text{cloro}} = 24.000 \text{ L} \times 5{,}0 \text{ mg/L} = 120.000 \text{ mg} = 120 \text{ gramas de Cl}_2$$" + "\n" + r"Volume da solução de hipoclorito de sódio a $25.000 \text{ mg/L}$:" + "\n" + r"$$V_{\text{solução}} = \frac{120.000 \text{ mg}}{25.000 \text{ mg/L}} = 4{,}80 \text{ litros}$$" + "\n" + r"A aplicação precisa de 4,8 litros de água sanitária desinfeta eficazmente caixas d'água escolares, assegurando água biologicamente segura para as refeições escolares."
    ),
    (
        "Em um município de $50.000 \\text{ habitantes}$, o Índice de Desenvolvimento Humano Municipal (IDH-M) passou por reavaliação censitária decenal. A dimensão Longevidade é calculada a partir da esperança de vida ao nascer ($E$) pela fórmula da ONU: $I_L = \\frac{E - 20}{85 - 20}$. Se a expectativa de vida da população subiu de $69{,}5 \\text{ anos}$ para $76{,}0 \\text{ anos}$ após a universalização do saneamento e a erradicação de valas de esgoto, calcule o índice de longevidade inicial e final e o ganho absoluto obtido no indicador dimensional:",
        [
            "Índice inicial de 0,762, índice final de 0,862 e ganho absoluto de +0,100 na dimensão longevidade do IDH-M.",
            "Índice inicial de 0,500, índice final de 0,700 e ganho absoluto de +0,200.",
            "Índice inicial de 0,695, índice final de 0,760 e ganho absoluto de +0,065.",
            "Índice inicial de 0,800, índice final de 0,900 e ganho absoluto de +0,100.",
            "Índice inicial de 0,450, índice final de 0,550 e ganho absoluto de +0,100."
        ],
        "A",
        r"**Etapa 1: Cálculo do índice de longevidade inicial.**" + "\n" + r"Aplicando a equação com $E_0 = 69{,}5 \text{ anos}$:" + "\n" + r"$$I_{L0} = \frac{69{,}5 - 20}{85 - 20} = \frac{49{,}5}{65} \approx 0{,}7615 \approx 0{,}762$$",
        r"**Etapa 2: Cálculo do índice final e variação dimensional.**" + "\n" + r"Com $E_1 = 76{,}0 \text{ anos}$:" + "\n" + r"$$I_{L1} = \frac{76{,}0 - 20}{85 - 20} = \frac{56{,}0}{65} \approx 0{,}8615 \approx 0{,}862$$" + "\n" + r"Variação no índice de longevidade:" + "\n" + r"$$\Delta I_L = 0{,}862 - 0{,}762 = +0{,}100$$" + "\n" + r"Esse aumento de 0,100 eleva o município para o patamar de 'Muito Alto Desenvolvimento Humano' na dimensão saúde, refletindo a sobrevida direta decorrente da contenção de infecções hidrossanitárias."
    ),
    (
        "Durante medições limnológicas em um rio urbano receptor de esgoto sem tratamento, pesquisadores determinaram que a concentração de Oxigênio Dissolvido (OD) antes da área urbana era de $8{,}0 \\text{ mg/L}$ (saturação de $100\\%$ a $25^\\circ\\text{C}$). No ponto de descarga de $10.000 \\text{ m}^3\\text{/dia}$ de dejetos orgânicos brutos, o OD despencou para $0{,}50 \\text{ mg/L}$, provocando a mortandade em massa de peixes nativos. Sabendo que o padrão ambiental mínimo para manutenção da ictiofauna é de $5{,}0 \\text{ mg/L}$ e que a vazão do rio é de $1{,}0 \\text{ m}^3\\text{/s}$, calcule a deficiência de oxigênio em relação ao padrão ecológico seguro e a razão de depleção gasosa sofrida:",
        [
            "Déficit de 4,50 mg/L em relação ao padrão seguro e depleção de 93,75% no teor inicial de oxigênio dissolvido no rio.",
            "Déficit de 2,00 mg/L e depleção de 50,0%.",
            "Déficit de 7,50 mg/L e depleção de 25,0%.",
            "Déficit de 1,00 mg/L e depleção de 80,0%.",
            "Déficit de 5,00 mg/L e depleção de 100,0%."
        ],
        "A",
        r"**Etapa 1: Determinação da deficiência de oxigênio perante o limiar ecológico.**" + "\n" + r"Teor medido no ponto crítico de impacto: $OD = 0{,}50 \text{ mg/L}$." + "\n" + r"Padrão normativo mínimo do CONAMA para preservação aquática: $OD_{\text{mín}} = 5{,}0 \text{ mg/L}$." + "\n" + r"Déficit ecológico:" + "\n" + r"$$\Delta OD = 5{,}0 - 0{,}50 = 4{,}50 \text{ mg/L abaixo do padrão de segurança}$$",
        r"**Etapa 2: Cálculo da taxa de depleção do oxigênio dissolvido.**" + "\n" + r"Percentual de queda em relação ao ponto limpo pré-urbano ($8{,}0 \text{ mg/L}$):" + "\n" + r"$$\text{Depleção (\%)} = \frac{8{,}0 - 0{,}50}{8{,}0} \times 100 = \frac{7{,}50}{8{,}0} \times 100 = 0{,}9375 \times 100 = 93{,}75\%$$" + "\n" + r"A decomposição bacteriana aeróbia da matéria orgânica fecal esgota quase $94\%$ do oxigênio do rio em poucos quilômetros, asfixiando peixes e demandando implantação urgente de tratamento de esgotos."
    ),
    (
        "Em um município de $60.000 \\text{ habitantes}$ endêmico para esquistossomose mansônica, um censo parasitológico de fezes pelo método Kato-Katz testou $3.000 \\text{ escolares}$ e detectou ovos viáveis de *Schistosoma mansoni* em $450 \\text{ amostras}$ ($15\\%$ de positividade). A Secretaria Municipal de Saúde instituiu um plano integrado: tratamento medicamentoso coletivo com praziquantel na dose de $50 \\text{ mg/kg}$ de peso corpóreo para os positivos e saneamento básico nas margens das lagoas. Calcule a massa total de praziquantel puro consumida para tratar os 450 infectados considerando peso médio corporal de $40 \\text{ kg}$ e a redução esperada de miracídios nas águas locais:",
        [
            "Massa total de 900 gramas de praziquantel puro (0,90 kg) consumida, interrompendo a eliminação de centenas de milhares de ovos viáveis nos mananciais aquáticos.",
            "Massa total de 90 gramas de praziquantel e eliminação restrita a hospedeiros intermediários.",
            "Massa total de 9.000 gramas de praziquantel e redução nula de ovos nas fezes.",
            "Massa total de 450 gramas de praziquantel e persistência inalterada da cercária.",
            "Massa total de 180 gramas de praziquantel e imunização ativa permanente."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa farmacológica de praziquantel necessária.**" + "\n" + r"Dose unitária por escolar ($m_{\text{ind}}$):" + "\n" + r"$$m_{\text{ind}} = 40 \text{ kg} \times 50 \text{ mg/kg} = 2.000 \text{ mg} = 2{,}0 \text{ gramas por escolar}$$" + "\n" + r"Massa total para os 450 escolares positivados:" + "\n" + r"$$M_{\text{total}} = 450 \times 2{,}0 \text{ g} = 900 \text{ gramas} = 0{,}90 \text{ kg de princípio ativo}$$",
        r"**Etapa 2: Análise epidemiológica da quebra do ciclo biológico.**" + "\n" + r"O praziquantel possui eficácia parasitológica de cura superior a $85\%$ a $90\%$, eliminando os vermes adultos das veias mesentéricas em menos de 48 horas. Ao cessar a postura de ovos com fezes nas proximidades das coleções hídricas com caramujos *Biomphalaria*, o ciclo de transmissão é quebrado na fonte."
    ),
    (
        "Ao projetar uma Estação de Tratamento de Esgoto por reatores anaeróbios de fluxo ascendente (UASB) para $80.000 \\text{ habitantes}$, sabe-se que a digestão anaeróbia da matéria orgânica fecal produz em média $0{,}020 \\text{ m}^3$ de gás metano ($\text{CH}_4$) puro por habitante ao dia nas condições de temperatura local. Sabendo que o poder calorífico inferior do biometano é de $36 \\text{ MJ/m}^3$ e que uma microturbina a gás converte essa energia em eletricidade com rendimento térmico de $30\\%$, calcule a produção diária de metano em metros cúbicos e a energia elétrica diária gerada em megajoules (MJ) e quilowatts-hora (kWh), considerando que $1 \\text{ kWh} = 3{,}6 \\text{ MJ}$:",
        [
            "Produção diária de 1.600 metros cúbicos de metano e geração de 17.280 MJ de energia elétrica (equivalente a 4.800 kWh/dia de energia limpa aproveitável na própria estação).",
            "Produção de 160 metros cúbicos de metano e geração de 1.728 MJ (480 kWh/dia).",
            "Produção de 16.000 metros cúbicos de metano e geração de 172.800 MJ (48.000 kWh/dia).",
            "Produção de 800 metros cúbicos de metano e geração de 8.640 MJ (2.400 kWh/dia).",
            "Produção de 3.200 metros cúbicos de metano e geração de 34.560 MJ (9.600 kWh/dia)."
        ],
        "A",
        r"**Etapa 1: Determinação da produção diária de biometano e energia térmica primária.**" + "\n" + r"Volume de metano gerado ($V_{\text{metano}}$):" + "\n" + r"$$V_{\text{metano}} = 80.000 \text{ hab} \times 0{,}020 \text{ m}^3\text{/hab/dia} = 1.600 \text{ m}^3\text{ de CH}_4\text{/dia}$$" + "\n" + r"Energia calorífica química total:" + "\n" + r"$$E_{\text{química}} = 1.600 \text{ m}^3 \times 36 \text{ MJ/m}^3 = 57.600 \text{ MJ/dia}$$",
        r"**Etapa 2: Conversão em eletricidade líquida com rendimento de 30%.**" + "\n" + r"Energia elétrica em megajoules:" + "\n" + r"$$E_{\text{elétrica}} = 57.600 \text{ MJ} \times 0{,}30 = 17.280 \text{ MJ/dia}$$" + "\n" + r"Convertendo para kWh ($1 \text{ kWh} = 3{,}6 \text{ MJ}$):" + "\n" + r"$$E_{\text{kWh}} = \frac{17.280 \text{ MJ}}{3{,}6 \text{ MJ/kWh}} = 4.800 \text{ kWh/dia}$$" + "\n" + r"Essa geração de eletricidade supre parcela substantiva do consumo de bombeamento e iluminação da ETE, transformando um passivo poluidor de esgoto em bioenergia sustentável."
    ),
    (
        "Em uma investigação epidemiológica de mortalidade infantil de uma macrorregião com $1.200.000 \\text{ habitantes}$, ocorreram $18.000 \\text{ nascidos vivos}$ em um ano civil. Os registros de óbito apontaram 108 mortes neonatais (0 a 27 dias) e 162 mortes pós-neonatais (28 dias a 364 dias). Calcule a TMI neonatal, a TMI pós-neonatal e a TMI total da macrorregião por mil nascidos vivos, e analise qual intervenção prioritária reverte a mortalidade pós-neonatal:",
        [
            "TMI neonatal de 6,0 por mil NV, pós-neonatal de 9,0 por mil NV e TMI total de 15,0 por mil NV; a redução pós-neonatal exige água tratada, esgotamento e ampliação de vacinas.",
            "TMI neonatal de 10,0 por mil NV, pós-neonatal de 5,0 por mil NV e TMI total de 15,0 por mil NV; exige apenas hospitais cirúrgicos terciários.",
            "TMI neonatal de 18,0 por mil NV, pós-neonatal de 27,0 por mil NV e TMI total de 45,0 por mil NV; exige proibição do aleitamento materno.",
            "TMI neonatal de 3,0 por mil NV, pós-neonatal de 4,5 por mil NV e TMI total de 7,5 por mil NV; exige importação de remédios experimentais.",
            "TMI neonatal de 12,0 por mil NV, pós-neonatal de 18,0 por mil NV e TMI total de 30,0 por mil NV; exige distribuição de fórmulas lácteas com açúcar."
        ],
        "A",
        r"**Etapa 1: Cálculo das taxas de mortalidade infantil específicas por mil nascidos vivos.**" + "\n" + r"TMI Neonatal:" + "\n" + r"$$\text{TMI}_{\text{neonatal}} = \frac{108}{18.000} \times 1.000 = 0{,}006 \times 1.000 = 6{,}0 \text{ óbitos/1.000 NV}$$" + "\n" + r"TMI Pós-Neonatal:" + "\n" + r"$$\text{TMI}_{\text{pós-neonatal}} = \frac{162}{18.000} \times 1.000 = 0{,}009 \times 1.000 = 9{,}0 \text{ óbitos/1.000 NV}$$",
        r"**Etapa 2: Cálculo da TMI global e avaliação epidemiológica.**" + "\n" + r"$$\text{TMI}_{\text{total}} = 6{,}0 + 9{,}0 = 15{,}0 \text{ óbitos/1.000 NV}$$" + "\n" + r"Enquanto a mortalidade neonatal demanda assistência pré-natal obstétrica qualificada e leitos de UTI neonatal, a mortalidade pós-neonatal (responsável por 60% dos óbitos) depende crucialmente do saneamento ambiental básico e da imunização primária para ser extinta."
    ),
    (
        "Um município com $30.000 \\text{ moradores}$ possui rede pública de água que capta de poços profundos com água contendo $0{,}10 \\text{ mg de flúor natural por litro}$. Para cumprir a recomendação odontológica do Ministério da Saúde que fixa a concentração ótima de íon fluoreto em $0{,}70 \\text{ mg/L}$ para prevenção da cárie infantil, a estação precisa suplementar a diferença. Se a vazão média de água distribuída é de $60 \\text{ litros por segundo}$, calcule a massa de íon fluoreto a ser dosada continuamente por dia em gramas e em quilogramas:",
        [
            "Massa diária a ser suplementada de 3.110,4 gramas (aproximadamente 3,11 kg de íon fluoreto puro por dia).",
            "Massa diária de 311,04 gramas (0,31 kg de fluoreto).",
            "Massa diária de 31.104 gramas (31,1 kg de fluoreto).",
            "Massa diária de 600,0 gramas (0,60 kg de fluoreto).",
            "Massa diária de 1.500 gramas (1,50 kg de fluoreto)."
        ],
        "A",
        r"**Etapa 1: Determinação do volume diário de água e da concentração de suplementação necessária.**" + "\n" + r"Concentração a ser adicionada:" + "\n" + r"$$\Delta C_{\text{F}} = 0{,}70 \text{ mg/L} - 0{,}10 \text{ mg/L} = 0{,}60 \text{ mg/L}$$" + "\n" + r"Volume diário de água tratada:" + "\n" + r"$$V = 60 \text{ L/s} \times 86.400 \text{ s/dia} = 5.184.000 \text{ litros/dia}$$",
        r"**Etapa 2: Cálculo da massa total de fluoreto diária.**" + "\n" + r"$$M_{\text{F}} = 5.184.000 \text{ L} \times 0{,}60 \text{ mg/L} = 3.110.400 \text{ mg} = 3.110{,}4 \text{ gramas} \approx 3{,}11 \text{ kg/dia}$$" + "\n" + r"A adição contínua de 3,11 kg de flúor mineral confere proteção sistêmica coletiva a milhares de dentes decíduos e permanentes de crianças sem custo individual direto aos usuários."
    ),
    (
        "Em uma comunidade quilombola desprovida de saneamento central, uma ONG sanitária instalou 50 fossas sépticas biodigestoras com sumidouros para tratar os efluentes sanitários de 250 pessoas (5 pessoas por domicílio). Sabendo que a produção média diária de dejetos fecais e urinários por pessoa é de $1{,}50 \\text{ kg}$ e que o biodigestor anaeróbio reduz em $80\\%$ a carga de patógenos bacterianos e em $70\\%$ a matéria orgânica sólida acumulada em 90 dias de retenção, calcule a massa de dejetos retidos e tratados por fossa séptica a cada ciclo trimestral de 90 dias em quilogramas:",
        [
            "Massa de 675 kg de dejetos gerados por domicílio em 90 dias, dos quais 472,5 kg de matéria orgânica são digeridos anaerobicamente, impedindo contaminação de lençóis rasos.",
            "Massa de 150 kg de dejetos gerados e 100 kg digeridos.",
            "Massa de 6.750 kg de dejetos gerados e 4.725 kg digeridos.",
            "Massa de 300 kg de dejetos gerados e 210 kg digeridos.",
            "Massa de 1.350 kg de dejetos gerados e 945 kg digeridos."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa de efluente bruto gerada por família em 90 dias.**" + "\n" + r"População por fossa: 5 habitantes." + "\n" + r"Massa diária por domicílio: $5 \text{ hab} \times 1{,}50 \text{ kg/hab/dia} = 7{,}50 \text{ kg/dia}$." + "\n" + r"Massa acumulada no trimestre (90 dias):" + "\n" + r"$$M_{\text{trimestral}} = 7{,}50 \text{ kg/dia} \times 90 \text{ dias} = 675{,}0 \text{ kg por fossa}$$",
        r"**Etapa 2: Determinação da fração orgânica degradada biologicamente.**" + "\n" + r"Com taxa de digestão anaeróbia de $70\%$ ($0{,}70$):" + "\n" + r"$$M_{\text{digerida}} = 675{,}0 \text{ kg} \times 0{,}70 = 472{,}5 \text{ kg}$$" + "\n" + r"A fossa biodigestora impede que quase meia tonelada de fezes e coliformes brutos por residência infiltre diretamente no aquífero freatário, quebrando o ciclo de giardíase e amebíase na comunidade."
    ),
    (
        "Um bairro habitado por $10.000 \\text{ pessoas}$ acumula $8{,}0 \\text{ toneladas de lixo doméstico ao dia}$. Atualmente, esse lixo é descartado ilegalmente em um lixão a céu aberto, onde cada tonelada de lixo úmido exposto às chuvas gera cerca de $250 \\text{ litros de chorume tóxico}$ que percola para o lençol freático. Se o município fechar o lixão e destinar os resíduos a um aterro sanitário licenciado com drenagem e tratamento físico-químico do chorume, calcule o volume de chorume diário e anual impedido de contaminar os mananciais subterrâneos em metros cúbicos (m³):",
        [
            "Volume diário de 2,0 metros cúbicos (2.000 litros) e volume anual de 730 metros cúbicos de chorume retidos e tratados com segurança ambiental.",
            "Volume diário de 20 metros cúbicos e anual de 7.300 metros cúbicos.",
            "Volume diário de 0,2 metro cúbico e anual de 73 metros cúbicos.",
            "Volume diário de 5,0 metros cúbicos e anual de 1.825 metros cúbicos.",
            "Volume diário de 10 metros cúbicos e anual de 3.650 metros cúbicos."
        ],
        "A",
        r"**Etapa 1: Cálculo do volume de chorume gerado diariamente.**" + "\n" + r"Volume diário em litros:" + "\n" + r"$$V_{\text{dia}} = 8{,}0 \text{ toneladas} \times 250 \text{ L/tonelada} = 2.000 \text{ litros/dia} = 2{,}0 \text{ m}^3\text{/dia}$$",
        r"**Etapa 2: Determinação do volume anual de chorume protegido.**" + "\n" + r"Volume anual em metros cúbicos:" + "\n" + r"$$V_{\text{anual}} = 2{,}0 \text{ m}^3\text{/dia} \times 365 \text{ dias} = 730{,}0 \text{ m}^3\text{/ano}$$" + "\n" + r"Ao interceptar 730 mil litros de efluente altamente tóxico e com metais pesados por ano, a engenharia do aterro sanitário resguarda poços artesianos e previne a contaminação crônica de famílias vizinhas."
    ),
    (
        "Em um hospital regional de doenças infecciosas, 50 leitos pediátricos eram permanentemente ocupados por crianças com desidratação e cólicas severas causadas por rotavírus e cólera, com tempo médio de internação de 4 dias por paciente. Com a introdução combinada da vacina oral contra rotavírus no posto de saúde e a fluoretação/cloração universal da água, o número de internações despencou de 450 internados por ano para 45 internados por ano. Calcule a quantidade de leitos-dia hospitalares desocupados ao longo de um ano em virtude das intervenções preventivas:",
        [
            "Total de 1.620 leitos-dia hospitalares liberados por ano para atendimento de outras especialidades médicas pediátricas.",
            "Total de 405 leitos-dia liberados por ano.",
            "Total de 3.240 leitos-dia liberados por ano.",
            "Total de 810 leitos-dia liberados por ano.",
            "Total de 162 leitos-dia liberados por ano."
        ],
        "A",
        r"**Etapa 1: Determinação do número de internações evitadas no período.**" + "\n" + r"Internações pediátricas evitadas anualmente:" + "\n" + r"$$\Delta I = 450 - 45 = 405 \text{ internações anuais evitadas}$$",
        r"**Etapa 2: Cálculo dos leitos-dia liberados na rede hospitalar.**" + "\n" + r"Considerando o tempo médio de permanência hospitalar de 4 dias por criança:" + "\n" + r"$$\text{Leitos-dia liberados} = 405 \text{ internações} \times 4 \text{ dias/internação} = 1.620 \text{ leitos-dia/ano}$$" + "\n" + r"A imunização e a água potável desoneram o sistema de saúde, transferindo leitos hospitalares outrora saturados por doenças infecciosas evitáveis para crianças portadoras de patologias congênitas ou traumas graves."
    ),
    (
        "Uma equipe de Agentes Comunitários de Saúde (ACS) atua em um território adscrito com $4.000 \\text{ moradores}$ divididos em 4 microáreas. Em uma das microáreas com $1.000 \\text{ habitantes}$, o ACS realizou busca ativa e identificou 30 crianças menores de 2 anos com o esquema vacinal atrasado e 40 caixas d'água sem tampa com larvas de dípteros. Sabendo que cada ACS deve realizar 150 visitas domiciliares por mês e que a intervenção eliminou todos os 40 focos de mosquito e vacinou as 30 crianças em 60 dias, calcule a taxa de regularização vacinal infantil na microárea e a redução percentual dos focos de arbovirose:",
        [
            "Taxa de regularização vacinal de 100% das crianças identificadas e eliminação de 100% dos focos domiciliares de mosquitos na microárea.",
            "Taxa de regularização de 50% e eliminação de 40% dos focos.",
            "Taxa de regularização de 75% e eliminação de 80% dos focos.",
            "Taxa de regularização de 30% e eliminação de 100% dos focos.",
            "Taxa de regularização de 10% e eliminação de 10% dos focos."
        ],
        "A",
        r"**Etapa 1: Análise do desfecho da busca ativa vacinal.**" + "\n" + r"Total de crianças em atraso identificadas: 30." + "\n" + r"Crianças vacinadas após a orientação do ACS: 30." + "\n" + r"Taxa de cobertura alcançada: $\frac{30}{30} \times 100 = 100{,}0\%$",
        r"**Etapa 2: Análise da eficácia no controle vetorial mecânico.**" + "\n" + r"Focos de mosquitos com larvas eliminados mediante tampamento e vedação de caixas d'água: 40 em 40 focos ($100{,}0\%$ de eliminação)." + "\n" + r"Essa atuação demonstra o papel do ACS na Atenção Primária à Saúde, bloqueando simultaneamente epidemias de sarampo/poliomielite e surtos de dengue na escala microterritorial."
    ),
    (
        "Em um estudo transversal sobre determinantes socioambientais e absenteísmo escolar em uma rede municipal com $10.000 \\text{ alunos}$, constatou-se que alunos que moram em ruas sem coleta de esgoto faltam em média $18 \\text{ dias letivos por ano}$ devido a episódios diarreicos e parasitoses, enquanto alunos de bairros saneados faltam em média apenas $3 \\text{ dias letivos por ano}$. Sabendo que $3.000 \\text{ alunos}$ vivem nas áreas sem esgoto e $7.000 \\text{ alunos}$ nas áreas saneadas, calcule o total de dias de aula perdidos anualmente pelos alunos do grupo não saneado e o excesso de faltas decorrente da precariedade sanitária:",
        [
            "Total de 54.000 dias de aula perdidos no grupo não saneado, correspondendo a um excesso de 45.000 dias de aula perdidos exclusivamente por falta de saneamento.",
            "Total de 18.000 dias de aula perdidos e excesso de 15.000 dias.",
            "Total de 5.400 dias de aula perdidos e excesso de 4.500 dias.",
            "Total de 90.000 dias de aula perdidos e excesso de 75.000 dias.",
            "Total de 36.000 dias de aula perdidos e excesso de 30.000 dias."
        ],
        "A",
        r"**Etapa 1: Cálculo das faltas acumuladas no grupo de vulnerabilidade sanitária.**" + "\n" + r"Dias de aula perdidos pelos 3.000 alunos em áreas sem esgoto:" + "\n" + r"$$\text{Faltas}_{\text{não saneado}} = 3.000 \text{ alunos} \times 18 \text{ dias/aluno} = 54.000 \text{ dias-aluno/ano}$$",
        r"**Etapa 2: Determinação do excesso de absenteísmo atribuível à falta de saneamento.**" + "\n" + r"Se esses 3.000 alunos tivessem o mesmo padrão dos colegas de bairros saneados (3 faltas/ano), teriam perdido apenas $3.000 \times 3 = 9.000 \text{ dias}$." + "\n" + r"Excesso líquido de faltas escolares decorrente da insalubridade:" + "\n" + r"$$\Delta \text{Faltas} = 54.000 - 9.000 = 45.000 \text{ dias de aula perdidos por ano}$$" + "\n" + r"A falta de saneamento compromete o rendimento escolar, perpetuando o ciclo crônico de pobreza intergeracional e atraso educacional."
    )
]

def gerar_lista():
    caminho_final = "content/fundamental-2/7-ano/ciencias/cap-08-indicadores-saude-saneamento/ebooks/ef07ci09-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Programas e indicadores de saúde pública e saneamento básico"')
    linhas.append('habilidades: "EF07CI09"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-08-indicadores-saude-saneamento/ebooks/ef07ci09.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["saúde pública", "indicadores de saúde", "mortalidade infantil", "IDH", "saneamento básico", "doenças de veiculação hídrica", "SUS"]')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Guia de Vigilância em Saúde (MS, 2021); Constituição da OMS (1946); Epidemiologia & Saúde (Rouquayrol & Gurgel, 2018); Introdução à Qualidade das Águas e Tratamento de Esgotos (Von Sperling, 2014)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Programas e Indicadores de Saúde Pública e Saneamento Básico (EF07CI09)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI09 | dificuldade: basico | objeto: Programas e indicadores de saúde pública e saneamento básico -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI09 | dificuldade: intermediario | objeto: Programas e indicadores de saúde pública e saneamento básico -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(questoes_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI09 | dificuldade: dificil | objeto: Programas e indicadores de saúde pública e saneamento básico -->")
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
    linhas.append("- BRASIL. Ministério da Saúde. Guia de Vigilância em Saúde. 5. ed. Brasília: Ministério da Saúde, 2021.")
    linhas.append("- ORGANIZAÇÃO MUNDIAL DA SAÚDE (OMS). Constituição da Organização Mundial da Saúde. Genebra: OMS, 1946.")
    linhas.append("- ROUQUAYROL, Maria Zélia; GURGEL, Marcelo. Epidemiologia & Saúde. 8. ed. Rio de Janeiro: MedBook, 2018.")
    linhas.append("- VON SPERLING, Marcos. Introdução à Qualidade das Águas e ao Tratamento de Esgotos. 4. ed. Belo Horizonte: Editora UFMG, 2014.\n")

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

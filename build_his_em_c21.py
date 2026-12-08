import re
import collections
import subprocess
import os

basic_list = [
    # Q01 (A)
    (
        "A Segunda Revolução Industrial, desenvolvida a partir de 1870, caracterizou-se pela emergência de novas fontes energéticas e setores de ponta. Entre as inovações centrais dessa fase, destacam-se:",
        [
            "A eletricidade, os derivados do petróleo e a siderurgia do aço estrutural.",
            "A máquina a vapor rústica alimentada unicamente por lenha de carvalho.",
            "O tear manual de madeira e o ferro forjado das ferrarias medievais.",
            "A energia eólica dos moinhos holandeses e as embarcações a remo.",
            "A biotecnologia digital e a energia de fusão nuclear pura."
        ],
        "A",
        "A Segunda Revolução Industrial teve como pilares o aço (conversores Bessemer e Siemens-Martin), a eletricidade (iluminação e motores) e o petróleo com motores de combustão interna."
    ),
    # Q02 (B)
    (
        "Ao contrário da Primeira Revolução Industrial, concentrada nas ilhas britânicas, a Segunda Revolução Industrial teve como potências industriais pioneiras e líderes:",
        [
            "Portugal e Espanha.",
            "Estados Unidos e Alemanha.",
            "Grécia e Império Otomano.",
            "Brasil e Argentina.",
            "Rússia czarista e Egito."
        ],
        "B",
        "A liderança da Segunda Revolução Industrial deslocou-se para os Estados Unidos e a Alemanha, que investiram pesadamente em siderurgia pesada, indústria química e eletricidade."
    ),
    # Q03 (C)
    (
        "A forma de concentração capitalista caracterizada por acordos comerciais entre empresas independentes do mesmo setor para combinar preços e dividir cotas de produção é o:",
        [
            "Holding.",
            "Truste horizontal.",
            "Cartel.",
            "Colonato.",
            "Falanstério."
        ],
        "C",
        "O cartel é uma aliança entre empresas formalmente independentes que combinam preços idênticos e repartem o mercado consumidor, eliminando a concorrência direta entre si."
    ),
    # Q04 (D)
    (
        "A fusão corporativa de várias empresas do mesmo ramo ou de etapas complementares da cadeia produtiva, que perdem sua autonomia jurídica sob uma diretoria única, chama-se:",
        [
            "Guilda.",
            "Comuna.",
            "Sindicato de ofício.",
            "Truste.",
            "Oficina artesanal."
        ],
        "D",
        "O truste é uma megafusão em que empresas concorrentes se dissolvem e unificam seu patrimônio e comando administrativo, buscando o monopólio de um setor econômico."
    ),
    # Q05 (E)
    (
        "Uma sociedade puramente financeira que não produz mercadorias diretamente, mas controla dezenas de indústrias mediante a posse majoritária de suas ações, é denominada:",
        [
            "Faisqueira.",
            "Cooperativa de consumo.",
            "Manufatura mista.",
            "Empresa familiar artesanal.",
            "Holding."
        ],
        "E",
        "A holding é uma corporação financeira central que gerencia conglomerados empresariais por meio da posse de blocos majoritários de ações de diversas subsidiárias."
    ),
    # Q06 (A)
    (
        "O método de 'Administração Científica' desenvolvido pelo engenheiro norte-americano Frederick Winslow Taylor no início do século XX tinha como objetivo prioritário:",
        [
            "Eliminar tempos mortos e disciplinar o corpo do operário por meio da cronometragem rigorosa de cada movimento.",
            "Transferir o planejamento do processo produtivo para assembleias soberanas de trabalhadores do chão de fábrica.",
            "Estimular a autonomia dos artesãos para que determinassem seus próprios horários e ritmos de descanso.",
            "Reduzir o uso de máquinas nas fábricas e restabelecer o artesanato doméstico tradicional.",
            "Proibir o pagamento de salários por peça ou bônus de rendimento nas oficinas industriais."
        ],
        "A",
        "O Taylorismo utilizou o estudo de tempos e movimentos com cronômetro para decompor tarefas em gestos simples e padronizados, eliminando pausas e maximizando a produtividade operária."
    ),
    # Q07 (B)
    (
        "Um dos pilares conceituais do Taylorismo consistiu na separação radical no ambiente de trabalho entre:",
        [
            "O comércio atacadista e as feiras livres municipais.",
            "A concepção intelectual (planejamento no escritório) e a execução mecânica no chão de fábrica.",
            "A agricultura de subsistência e a exploração de jazidas de petróleo leve.",
            "O transporte marítimo por navios a vapor e o transporte ferroviário de passageiros.",
            "A produção de ferramentas manuais e a fiação doméstica da lã."
        ],
        "B",
        "Taylor expropriou o saber do operário qualificado, transferindo o planejamento, cálculo e controle para os gabinetes de engenharia, restando aos operários a mera execução motora repetitiva."
    ),
    # Q08 (C)
    (
        "A grande inovação técnica introduzida por Henry Ford em suas fábricas de automóveis em 1913, revolucionando a produção em série, foi a:",
        [
            "Máquina a vapor de baixa pressão de Newcomen.",
            "Bateia cônica de centrifugação de cascalho.",
            "Linha de montagem móvel com esteira mecânica contínua.",
            "Roda de fiar hidráulica do setor algodoeiro.",
            "Prensa manual de tipos móveis de madeira."
        ],
        "C",
        "Ford introduziu a esteira rolante contínua em Highland Park para montar o Ford Modelo T, fazendo o produto viajar até o operário fixo, que repetia uma tarefa padronizada em segundos."
    ),
    # Q09 (D)
    (
        "Qual aforismo célebre de Henry Ford sintetizou a busca radical pela padronização e redução de custos operacionais na fabricação do automóvel Modelo T?",
        [
            "'A imaginação do trabalhador é a única medida de seu rendimento'.",
            "'A beleza da máquina está na variedade infinita de suas cores'.",
            "'O operário deve ser o dono de todas as ferramentas da oficina'.",
            "'O cliente pode ter o carro da cor que quiser, desde que seja preto'.",
            "'A produção deve ser guiada pelas escolhas artísticas de cada mecânico'."
        ],
        "D",
        "A padronização extrema exigia uma única cor de secagem rápida e baixo custo (a tinta preta), permitindo produzir milhões de unidades idênticas com economia de escala."
    ),
    # Q10 (E)
    (
        "A política de Henry Ford adotada em 1914 de pagar 5 dólares diários por uma jornada de oito horas (Five-Dollar Day) tinha como motivação fundamental:",
        [
            "Distribuir todo o lucro líquido da companhia com instituições beneficentes da Igreja.",
            "Cumprir exigências revolucionárias formuladas por sindicatos anarquistas internacionais.",
            "Estimular os operários a abandonar as cidades fabris para adquirir terras rurais no oeste.",
            "Substituir todos os motores a combustão interna por carretas puxadas por cavalos.",
            "Conter a rotatividade brutal de operários e gerar um mercado de consumo de massas solvente."
        ],
        "E",
        "O Five-Dollar Day visava estancar a deserção em massa de trabalhadores (turnover de mais de 370%) esgotados pela esteira e capacitar os operários a comprar os próprios carros que montavam."
    ),
    # Q11 (A)
    (
        "A crise econômica que assolou o capitalismo mundial entre 1873 e 1896, acelerando a falência de pequenas firmas e a concentração monopolista, foi uma típica crise de:",
        [
            "Superprodução industrial e deflação, decorrente da expansão produtiva superior à capacidade de consumo dos mercados.",
            "Escassez absoluta de alimentos provocada pelo congelamento perpétuo das lavouras europeias.",
            "Falta total de carvão mineral e petróleo nos poços de extração de todo o planeta.",
            "Invasão armada de potências asiáticas contra os portos comerciais dos Estados Unidos.",
            "Destruição de todas as linhas de telégrafo submarino por terremotos no oceano Atlântico."
        ],
        "A",
        "A Grande Depressão de 1873–1896 decorreu da superprodução: as fábricas modernas inundaram os mercados com produtos em excesso, gerando queda de preços, quebra de bancos e desemprego."
    ),
    # Q12 (B)
    (
        "Qual cineasta e ator imortalizou a crítica contundente contra a desumanização fabril e o ritmo alucinante da esteira rolante no clássico filme 'Tempos Modernos' (1936)?",
        [
            "Orson Welles.",
            "Charles Chaplin.",
            "Buster Keaton.",
            "Fritz Lang.",
            "Georges Méliès."
        ],
        "B",
        "Charles Chaplin protagonizou Carlitos em 'Tempos Modernos', denunciando satiricamente a alienação, a cronometragem e o massacre psicofísico impostos pelo fordismo e pelo taylorismo."
    ),
    # Q13 (C)
    (
        "A transformação do perfil do trabalhador na fábrica fordista, que deixou de exigir qualificação artesanal para empregar massas de imigrantes treinados em poucas horas, gerou a figura do:",
        [
            "Mestre de corporação medieval.",
            "Artesão polivalente de ofício.",
            "Operário-massa desqualificado.",
            "Servo camponês hereditário.",
            "Engenheiro chefe de gabinete."
        ],
        "C",
        "O fordismo deu origem ao 'operário-massa', trabalhador sem necessidade de formação técnica prévia que executava movimentos mecânicos ultra-simplificados na linha de montagem."
    ),
    # Q14 (D)
    (
        "O setor criado por Henry Ford em 1914 para espionar a vida privada dos operários, fiscalizando higiene doméstica, consumo de álcool e conduta moral, foi o:",
        [
            "Conselho Comunal de Montmartre.",
            "Comitê de Vigilância Sindical.",
            "Tribunal de Arbitragem Trabalhista.",
            "Departamento Sociológico da Ford.",
            "Sindicato dos Metalúrgicos de Detroit."
        ],
        "D",
        "O Departamento Sociológico da Ford investigava as residências dos operários, condicionando o pagamento do salário de cinco dólares à aprovação em testes de moralidade, sobriedade e poupança."
    ),
    # Q15 (E)
    (
        "A fusão orgânica entre o capital bancário e o capital industrial nas últimas décadas do século XIX deu origem a uma nova fração de classe dominante, denominada por Lênin e Hilferding como:",
        [
            "Aristocracia feudal rural.",
            "Burguesia manufatureira mercantil.",
            "Nobreza togada cortesã.",
            "Corporação de artesãos livres.",
            "Capital financeiro (ou oligarquia financeira)."
        ],
        "E",
        "O capital financeiro resultou da fusão entre bancos e indústrias: os grandes bancos tornaram-se acionistas controladores dos complexos industriais, dominando a economia global."
    ),
    # Q16 (A)
    (
        "Na 'Guerra das Correntes' ocorrida no final do século XIX nos Estados Unidos pela liderança da eletrificação pública, a tecnologia vencedora que viabilizou o transporte de energia a longas distâncias foi a:",
        [
            "Corrente alternada, desenvolvida por Nikola Tesla e promovida por George Westinghouse.",
            "Corrente contínua pura, patenteada exclusivamente por Thomas Edison.",
            "Energia motriz a vapor comprimido de caldeiras móveis sobre trilhos.",
            "Geração térmica a queima direta de pólvora negra sem condutores metálicos.",
            "Transmissão sem fios por canais de mercúrio líquido subterrâneo."
        ],
        "A",
        "A corrente alternada de Tesla e Westinghouse superou a corrente contínua de Edison pela capacidade de ser transmitida a altíssima voltagem por longas distâncias com perdas mínimas de calor."
    ),
    # Q17 (B)
    (
        "A partilha imperialista da África e da Ásia pelas potências europeias no final do século XIX, consagrada na Conferência de Berlim (1884–1885), esteve diretamente vinculada à Segunda Revolução Industrial pela necessidade de:",
        [
            "Garantir a emigração de camponeses asiáticos para assumir o comando de fábricas na Alemanha.",
            "Controlar fontes estratégicas de matérias-primas (cobre, borracha, minérios, petróleo) e mercados consumidores cativos.",
            "Promover a desindustrialização de todas as metrópoles europeias em benefício de feitorias africanas.",
            "Restabelecer a rota da seda terrestre e extinguir a navegação a vapor nos oceanos.",
            "Distribuir gratuitamente ferramentas elétricas para as comunidades tribais tradicionais."
        ],
        "B",
        "O capitalismo monopolista impulsionou o neocolonialismo para assegurar insumos vitais para a indústria moderna (borracha para pneus, cobre para fiação elétrica, petróleo) e escoar produtos industriais."
    ),
    # Q18 (C)
    (
        "O conversor Bessemer e o forno Siemens-Martin representaram avanços metalúrgicos decisivos da Segunda Revolução Industrial porque viabilizaram:",
        [
            "A substituição do metal por cerâmicas de barro na fabricação de locomotivas a vapor.",
            "A produção artesanal de armas de fogo em forjas caseiras do interior da Inglaterra.",
            "A produção em larga escala de aço com grande velocidade, baixo custo e elevada resistência mecânica.",
            "O retorno ao uso exclusivo de barras de bronze nos trilhos de trens urbanos.",
            "A eliminação do emprego de minério de ferro em construções civis e pontes."
        ],
        "C",
        "Os novos processos siderúrgicos baratearam radicalmente a obtenção do aço, material muito superior ao ferro fundido em dureza e elasticidade, permitindo arranha-céus, ferrovias pesadas e navios de guerra."
    ),
    # Q19 (D)
    (
        "A teoria sociológica de Harry Braverman em 'Trabalho e Capital Monopolista' (1974) define a consequência central do taylorismo e do fordismo para o trabalhador com o conceito de:",
        [
            "Valorização do saber tácito.",
            "Autogestão de fábrica.",
            "Solidariedade corporativa.",
            "Desqualificação do trabalho (deskilling).",
            "Humanização das rotinas fabris."
        ],
        "D",
        "Braverman demonstrou que a gerência científica retirou o conhecimento e a autonomia do operário ('deskilling'), transformando-o em peça facilmente descartável e barata no mercado."
    ),
    # Q20 (E)
    (
        "O pensador italiano Antonio Gramsci, em suas reflexões nos 'Cadernos do Cárcere' sobre o 'Americanismo e Fordismo', interpretou o fordismo como:",
        [
            "Um retorno anacrônico ao modelo das oficinas artesanais da Roma antiga.",
            "Uma forma de cooperativismo socialista voluntário sem exploração de mais-valia.",
            "Uma teoria religiosa derivada de monges puritanos voltada para o isolamento rural.",
            "Um método de fabricação de carros sem relevância para a vida cultural da sociedade.",
            "Uma tentativa da burguesia de forjar um novo tipo humano, disciplinando hábitos morais, sexuais e de consumo para a produção mecânica."
        ],
        "E",
        "Gramsci percebeu que o fordismo não era apenas técnica fabril, mas um projeto civilizatório: disciplinava o corpo no trabalho e domesticava a vida íntima e moral do operário para servir à esteira."
    )
]

inter_list = [
    # Q21 (A)
    (
        "Ao examinar a transição do capitalismo concorrencial clássico para o capitalismo monopolista no final do século XIX, historiadores da economia destacam que a formação de trustes e cartéis representou:",
        [
            "A negação prática dos dogmas do liberalismo concorrencial de Adam Smith em favor do controle concentrado de mercados e preços administrados.",
            "O triunfo pacífico da economia camponesa medieval sobre os banqueiros das praças financeiras de Londres.",
            "A extinção definitiva das grandes corporações privadas e a entrega das fábricas para a autogestão de sindicatos.",
            "A proibição de cobrança de juros bancários por determinação de tribunais eclesiásticos europeus.",
            "O retorno generalizado ao protecionismo mercantilista absolutista do século XVI sem uso de máquinas elétricas."
        ],
        "A",
        "O capitalismo monopolista superou a concorrência atomizada: grandes conglomerados impuseram preços cartelizados e liquidaram pequenas firmas, exigindo a intervenção protecionista do Estado para garantir lucros."
    ),
    # Q22 (B)
    (
        "Embora compartilhem a busca pela intensificação do ritmo de produção e a separação entre planejamento e execução, Taylorismo e Fordismo possuem diferenças operacionais cruciais. A distinção reside no fato de que:",
        [
            "Taylor utilizava a esteira rolante automatizada, enquanto Ford dependia da contagem mental de horas feita pelos próprios operários.",
            "O Taylorismo foca no controle cronometrado do tempo e movimento do corpo do trabalhador, enquanto o Fordismo materializa a cadência na esteira mecânica contínua articulada à produção em massa.",
            "O Taylorismo defendia o aumento da remuneração de operários que lessem obras de filosofia nos galpões.",
            "O Fordismo rejeitava a padronização das peças e incentivava que cada carro fosse desenhado individualmente pelo comprador.",
            "O Taylorismo foi aplicado unicamente na agricultura de algodão, ao passo que o Fordismo restringiu-se a pequenas ferramentarias manuais."
        ],
        "B",
        "Taylor organizou a gerência com cronômetros e vigilância de capatazes; Ford incorporou essa lógica e a transferiu para a própria esteira rolante, eliminando a circulação do operário e unindo montagem seriada a consumo de massas."
    ),
    # Q23 (C)
    (
        "A cena de abertura de 'Tempos Modernos' de Charles Chaplin, na qual um rebanho de ovelhas marchando para o matadouro é justaposto por fusão cinematográfica a uma multidão de operários saindo do metrô rumo à fábrica, expressa simbolicamente:",
        [
            "O apreço poético do diretor pela harmonia bucólica entre a vida campestre e as máquinas a vapor industriais.",
            "A celebração entusiástica das teorias eugênicas que defendiam a seleção natural dos operários nas metrópoles.",
            "A crítica contundente à desumanização e à perda da singularidade humana, onde a classe trabalhadora é reduzida a gado dócil guiado para a moagem da esteira capitalista.",
            "A defesa da ampliação das jornadas de trabalho nas fábricas de aço para fortalecer o patriotismo nacional.",
            "A demonstração de que a tecnologia elétrica eliminou qualquer tipo de esforço físico no chão de fábrica."
        ],
        "C",
        "A metáfora visual de Chaplin denuncia a coisificação do trabalhador: o operário na era do taylorismo-fordismo é despojado de individualidade e tratado como massa biológica dócil conduzida à exaustão física e psíquica."
    ),
    # Q24 (D)
    (
        "Na análise de Frederick Taylor em 'Princípios de Administração Científica' (1911), o combate ao que ele denominava de 'vadiagem sistemática' (*systematic soldiering*) justificava-se porque:",
        [
            "Os operários utilizavam seu tempo livre nos galpões para fabricar brinquedos de madeira para os órfãos da paróquia.",
            "A direção das empresas desejava que os trabalhadores dedicassem metade do expediente ao estudo da literatura clássica.",
            "Os trabalhadores ingleses se recusavam a aceitar qualquer remuneração monetária em razão de suas convicções morais.",
            "Os operários de ofício controlavam deliberadamente o ritmo de produção para evitar o esgotamento físico e impedir que a patronal rebaixasse o valor das tarifas por peça.",
            "Os capatazes fabris incentivavam greves gerais clandestinas para derrubar as diretorias das companhias siderúrgicas."
        ],
        "D",
        "Taylor identificou que os artesãos e operários qualificados mantinham um pacto informal de desaceleração ('soldiering') para proteger empregos e salários; seu método científico visava quebrar essa autonomia operária."
    ),
    # Q25 (E)
    (
        "A estratégia de Henry Ford em baratear o custo unitário do automóvel Modelo T até torná-lo acessível à classe média e aos próprios operários apoiava-se economicamente no princípio de que:",
        [
            "O governo norte-americano financiava cem por cento da compra de cada veículo com a emissão de títulos de dívida externa.",
            "Os carros eram construídos com madeira reflorestada recolhida gratuitamente nas florestas do Canadá.",
            "A empresa não visava nenhum lucro financeiro, funcionando como uma entidade de assistência social filantrópica.",
            "A produção deveria ser reduzida anualmente para manter os preços elevados e os estoques de peças esvaziados.",
            "Ganhos brutais de escala obtidos pela extrema padronização e velocidade da linha contínua permitiam derrubar a margem unitária de lucro e multiplicar o volume total de vendas."
        ],
        "E",
        "A economia de escala fordista permitiu cortar o tempo de montagem de mais de doze horas para 93 minutos, barateando o carro de 850 para menos de 300 dólares e inaugurando o consumo massivo moderno de bens duráveis."
    ),
    # Q26 (A)
    (
        "O impacto da Segunda Revolução Industrial sobre as redes de transporte marítimo e terrestre alterou profundamente a economia global entre 1870 e 1914. Esse fenômeno caracterizou-se por:",
        [
            "A integração vertiginosa dos mercados mundiais por ferrovias transcontinentais de aço e navios a vapor rápidos, barateando fretes e viabilizando o transporte de grãos e carnes perecíveis por refrigeração mecânica.",
            "O fechamento de todos os canais marítimos interoceânicos devido à proibição de trânsito de embarcações metálicas.",
            "O abandono completo do uso de combustíveis fósseis nas rotas de comércio internacional da bacia do Pacífico.",
            "A decadência definitiva de cidades portuárias como Nova York, Hamburgo e Santos em virtude da ausência de cargas agrícolas.",
            "O retorno das tropas de mulas e carretas de madeira como principais condutores de trigo das planícies norte-americanas."
        ],
        "A",
        "A siderurgia do aço e os motores a vapor e diesel multiplicaram a tonelagem e velocidade de cargueiros e trens, unindo continentes e criando o primeiro mercado verdadeiramente global de commodities e manufaturas."
    ),
    # Q27 (B)
    (
        "Em relação à atuação do 'Departamento Sociológico da Ford', qual era a razão pela qual uma empresa capitalista investia recursos na vigilância moral, higiênica e doméstica de seus trabalhadores?",
        [
            "Garantir que os operários utilizassem seus salários para financiar revoluções socialistas na Europa central.",
            "Moldar um padrão de vida disciplinado, sóbrio e sem desperdícios, reduzindo o absenteísmo, o alcoolismo e garantindo a reprodução estável da força de trabalho fordista.",
            "Obrigar todos os trabalhadores estrangeiros a abandonar as fábricas de Detroit para se tornarem fazendeiros de algodão.",
            "Estimular a leitura de manifestos revolucionários do sindicato IWW dentro dos dormitórios da colônia operária.",
            "Assegurar a conversão compulsória de todos os engenheiros fabris às ordens monásticas de mosteiros trapistas."
        ],
        "B",
        "Ford compreendeu que a esteira exigia um trabalhador descansado, pontual e sem ressacas; a vigilância moral doméstica garantia hábitos regrados, estabilidade familiar e afastamento de militâncias sindicais rebeldes."
    ),
    # Q28 (C)
    (
        "A chamada 'Segunda Revolução Industrial' impulsionou a indústria química alemã a um nível de proeminência global inigualável. Uma das maiores inovações com impacto direto na agricultura mundial foi:",
        [
            "A descoberta da dinamite para a destruição de pragas agrícolas em lavouras de arroz.",
            "O uso exclusivo de águas termais enriquecidas com sal marinho na irrigação de vinhedos.",
            "A síntese do amoníaco pelo processo Haber-Bosch, viabilizando a produção industrial de fertilizantes nitrogenados em larga escala.",
            "A proibição do uso de qualquer composto mineral nos solos produtivos da Europa Ocidental.",
            "A substituição de tratores agrícolas por ferramentas manuais de pedra polida pré-históricas."
        ],
        "C",
        "O processo Haber-Bosch (fixação do nitrogênio do ar em amônia) permitiu criar fertilizantes sintéticos industriais, multiplicando a produtividade agrícola global e fornecendo insumos para a indústria de explosivos."
    ),
    # Q29 (D)
    (
        "No filme 'Tempos Modernos', a invenção da cômica 'máquina de alimentar operários', que alimenta Carlitos na própria bancada sem que ele precise parar de trabalhar, ridiculariza qual obsessão do capitalismo fabril?",
        [
            "A preocupação humanitária dos patrões em garantir refeições nutritivas com receitas da alta gastronomia francesa.",
            "O empenho das diretorias em financiar estudos de literatura romântica durante os intervalos de trabalho.",
            "A política governamental de fornecer alimentos gratuitos a toda a população de desempregados durante a crise de 1929.",
            "A busca frenética pela eliminação de qualquer pausa ou 'tempo morto', subordinando a necessidade fisiológica humana à continuidade ininterrupta da produção.",
            "A intenção dos industriais em treinar os operários para atuarem como chefs de cozinha em navios transatlânticos."
        ],
        "D",
        "A sátira de Chaplin expõe a tirania do tempo capitalista: o almoço do operário era encarado pela gerência como tempo perdido que reduzia os lucros; mecanizar a alimentação simbolizava o delírio da produtividade total."
    ),
    # Q30 (E)
    (
        "A passagem da manufatura do século XVIII para o complexo fabril fordista do século XX implicou uma transformação decisiva no equilíbrio de forças no chão de fábrica. Essa mudança manifestou-se na:",
        [
            "Entrega do controle das patentes tecnológicas industriais às federações dos artesãos de ferro.",
            "Exigência de que os proprietários das indústrias realizassem trabalhos manuais nas esteiras três dias por semana.",
            "Restauração do prestígio social e dos altos salários dos mestres carpinteiros e ferreiros tradicionais.",
            "Eliminação das hierarquias administrativas e equiparação salarial entre operários e membros do conselho diretor.",
            "Perda do monopólio do saber técnico que pertencia aos trabalhadores de ofício, tornando o operário facilmente substituível e enfraquecendo sua capacidade de resistência individual."
        ],
        "E",
        "O fordismo destruiu o poder dos artesãos especializados (*deskilling*): ao transferir a habilidade para a máquina e para os manuais de montagem, a patronal pôde demitir rebeldes e contratar novos operários sem custos de treinamento."
    ),
    # Q31 (A)
    (
        "A 'Standard Oil Company', fundada por John D. Rockefeller nos Estados Unidos, converteu-se no arquétipo histórico do truste monopolista vertical e horizontal. O poder dessa corporação assentava-se em:",
        [
            "Controlar desde a extração nos poços de petróleo, os oleodutos e vagões-tanque de transporte, até mais de noventa por cento de todo o refino de querosene do país.",
            "Distribuir petróleo gratuitamente a todas as escolas e hospitais das pequenas cidades do interior norte-americano.",
            "Proibir o refino de petróleo e incentivar o uso exclusivo de óleo de baleia em todas as lâmpadas residenciais.",
            "Subordinar suas refinarias à administração direta do sindicato dos trabalhadores petroleiros de Cleveland.",
            "Renunciar a qualquer acordo secreto de abatimento de fretes com as companhias ferroviárias dos Estados Unidos."
        ],
        "A",
        "A Standard Oil liquidou concorrentes combinando monopólio horizontal (controle de 90% das refinarias) e integração vertical (oleodutos, vagões ferroviários e poços), forçando ferrovias a conceder tarifas privilegiadas ilegais."
    ),
    # Q32 (B)
    (
        "Na obra 'O Capital Financeiro' (1910), o economista austríaco Rudolf Hilferding analisou a simbiose entre bancos e indústrias na virada para o século XX. O autor demonstra que o capital financeiro caracteriza-se por:",
        [
            "Um modelo cooperativo sem cobrança de juros administrado por camponeses em aldeias rurais.",
            "O capital bancário que se transformou em capital industrial, controlando as decisões estratégicas das grandes corporações através de participações acionárias e assentos nos conselhos de administração.",
            "O fim de qualquer tipo de transação monetária e a volta ao escambo de trigo e ferramentas manuais.",
            "A subordinação absoluta de todos os bancos do mundo à soberania das ordens religiosas jesuíticas de Coimbra.",
            "A proibição legal de emissão de ações e debêntures por companhias siderúrgicas e ferroviárias."
        ],
        "B",
        "Hilferding define o capital financeiro como a fusão do capital dos bancos com o capital da indústria: os bancos tornaram-se os controladores acionários e estrategistas das corporações monopolistas."
    ),
    # Q33 (C)
    (
        "O impacto da eletrificação sobre o espaço fabril representou um salto qualitativo gigantesco em relação à era do vapor. Nos galpões industriais modernos da virada para o século XX, a eletricidade permitiu:",
        [
            "Substituir todos os operários de carne e osso por androides mecânicos falantes controlados por rádio.",
            "Trabalhar exclusivamente com iluminação solar natural, proibindo o funcionamento das fábricas após o pôr do sol.",
            "Instalar motores elétricos fracionados individuais em cada máquina ferramenta, eliminando as correias de transmissão perigosas e viabilizando a reorganização espacial dos fluxos de trabalho.",
            "Abolir a divisão social do trabalho e restabelecer a confecção manual de relógios em oficinas domésticas.",
            "Eliminar completamente o consumo de aço e borracha na construção de máquinas industriais pesadas."
        ],
        "C",
        "Os motores elétricos fracionados deram autonomia a cada máquina operatriz, livrando os galpões das florestas de eixos rotativos suspensos da era do vapor e permitindo alinhar as máquinas no trajeto contínuo da esteira rolante."
    ),
    # Q34 (D)
    (
        "A introdução do motor a combustão interna desenvolvido com base nos ciclos termodinâmicos de Nikolaus Otto e Rudolf Diesel revolucionou o sistema de transportes global porque:",
        [
            "Exigia o uso exclusivo de carvão mineral de baixa qualidade importado de minas das ilhas britânicas.",
            "Impossibilitava a locomoção de veículos terrestres em estradas pavimentadas ou trilhos de ferro.",
            "Funcionava unicamente a vapor d'água sob pressão atmosférica estática em temperaturas polares.",
            "Oferecia elevada densidade energética, peso reduzido e facilidade de partida imediata, viabilizando o transporte automotivo individual, caminhões de carga e a aviação moderna.",
            "Eliminou completamente o consumo de derivados de petróleo em todas as nações industrializadas do planeta."
        ],
        "D",
        "Os motores térmicos a combustão interna alimentados por gasolina ou óleo diesel eram muito mais compactos e potentes que os motores a vapor, abrindo caminho para a civilização do automóvel, do transporte rodoviário e da aviação."
    ),
    # Q35 (E)
    (
        "A respeito das causas históricas da Primeira Guerra Mundial (1914–1918), historiadores como Eric Hobsbawm apontam a íntima conexão entre o capitalismo monopolista da Segunda Revolução Industrial e o conflito bélico. Essa ligação decorreu:",
        [
            "Do desarmamento unilateral de todas as potências imperialistas europeias em conferências de paz na Suíça.",
            "Da recusa dos industriais de carvão e aço alemães em fabricar canhões e couraçados militares de guerra.",
            "Do fechamento de todas as fronteiras comerciais e da extinção das frotas mercantis transatlânticas.",
            "De acordos diplomáticos secretos celebrados exclusivamente entre líderes operários anarquistas da Espanha.",
            "Da disputa acirrada entre os conglomerados industriais e financeiros das potências imperialistas por mercados coloniais, matérias-primas e zonas de influência geopolítica exclusivas."
        ],
        "E",
        "A saturação dos mercados nacionais e a busca predatória por fontes de ferro, petróleo e mercados cativos geraram atritos imperialistas irreconciliáveis entre o poder consolidado britânico e o ímpeto da indústria alemã, desembocando na guerra."
    ),
    # Q36 (A)
    (
        "Ao analisar a obra de Frederick Winslow Taylor, sociólogos do trabalho apontam que a chamada 'Administração Científica' não possuía neutralidade técnica. Essa constatação fundamenta-se no fato de que o método taylorista:",
        [
            "Constituiu uma ferramenta de apropriação patronal do saber operário e de intensificação disciplinar da exploração, visando anular o poder de barganha coletiva da classe trabalhadora no chão de fábrica.",
            "Tinha como meta prioritária a transformação das indústrias em cooperativas comunitárias administradas por sindicatos.",
            "Foi desenhado para garantir que os operários trabalhassem apenas quatro horas por dia com repouso remunerado integral.",
            "Preconizava a entrega gratuita de ações das companhias siderúrgicas a todos os trabalhadores braçais da oficina.",
            "Rejeitava o uso de cronômetros e determinava que os operários escolhessem livremente o ritmo de suas ferramentas."
        ],
        "A",
        "O método taylorista desfez a autonomia técnica do operário de ofício, codificando seu saber em normas patronais para quebrar a resistência de classe e impor o ritmo máximo de extração de mais-valia relativa."
    ),
    # Q37 (B)
    (
        "A aprovação da Lei Antitruste Sherman (Sherman Antitrust Act) pelo Congresso dos Estados Unidos em 1890 refletiu as tensões geradas pelo avanço do capitalismo monopolista. O propósito formal dessa legislação foi:",
        [
            "Obrigar todas as indústrias norte-americanas a adotar o modelo do socialismo científico de Karl Marx.",
            "Proibir monopólios, cartéis e combinações corporativas que restringissem o comércio e sufocassem a concorrência mercantil livre.",
            "Determinar o fechamento de todas as ferrovias transcontinentais construídas por empresas privadas de transporte.",
            "Exigir a doação das refinarias de petróleo aos pequenos produtores rurais de trigo do meio-oeste.",
            "Proibir o funcionamento de bancos de investimento em qualquer cidade localizada na costa leste do país."
        ],
        "B",
        "O Sherman Act de 1890 visava conter o poder avassalador de megatrustes como a Standard Oil e monopólios ferroviários que esmagavam pequenos concorrentes e impunham preços abusivos aos agricultores e consumidores."
    ),
    # Q38 (C)
    (
        "Na fábrica de River Rouge construída por Henry Ford na década de 1920, a empresa alcançou o ápice da integração vertical corporativa. Essa arquitetura produtiva caracterizava-se por:",
        [
            "Comprar todas as peças prontas de pequenas oficinas artesanais localizadas na América Latina.",
            "Depender de importações exclusivas de carvão mineral trazido de minas clandestinas da Rússia czarista.",
            "Controlar em um mesmo complexo fabril desde o desembarque de minério de ferro e carvão em docas próprias, coqueria, altos-fornos, aciaria, fundição de vidros, até a saída do automóvel concluído na esteira.",
            "Proibir o uso de qualquer motor elétrico ou combustão interna nas linhas de transporte de cargas da fábrica.",
            "Distribuir os postos de montagem em fazendas agrícolas isoladas para que os operários cultivassem soja."
        ],
        "C",
        "River Rouge foi o maior complexo industrial integrado do mundo: recebia minério de ferro de suas próprias minas e transformava matéria-prima bruta em automóveis acabados no mesmo espaço em poucas horas."
    ),
    # Q39 (D)
    (
        "O conceito sociológico de 'patologias ocupacionais do fordismo' refere-se ao surgimento de agravos à saúde física e mental dos trabalhadores provocados pela linha de montagem. Esses agravos manifestavam-se prioritariamente como:",
        [
            "Doenças respiratórias causadas unicamente pela inalação de fumaça de lenha em fornos medievais caseiros.",
            "Epidemias de malária e febre amarela transmitidas por mosquitos que se reproduziam em depósitos de trigo.",
            "Queimaduras de frio extremo decorrentes da manipulação de barras de gelo nas câmaras frigoríficas fluviais.",
            "Lesões por esforço repetitivo (LER/DORT), deformações osteomusculares e colapsos neuropsíquicos decorrentes da cadência mecânica acelerada e hipnótica da esteira.",
            "Perda total de apetite provocada pela abundância excessiva de chocolates e doces distribuídos pelos diretores fabris."
        ],
        "D",
        "A esteira exigia gestos hiper-repetitivos em fração de segundos sem pausas, gerando inflamações crônicas nos tendões, bursites, desgastes vertebrais precoces e crises de ansiedade e neurose no chão de fábrica."
    ),
    # Q40 (E)
    (
        "Qual a relação entre o modelo fordista de produção e consumo de massa consolidado nas primeiras décadas do século XX e o estilo de vida norte-americano conhecido como 'American Way of Life'?",
        [
            "O fordismo incentivou o isolamento camponês comunitário e a rejeição ao consumo de qualquer aparelho eletrodoméstico.",
            "A esteira de montagem aboliu o uso de veículos particulares, tornando o transporte público gratuito universal.",
            "O modelo impediu a comercialização de bens de consumo duráveis nos centros urbanos dos Estados Unidos.",
            "A produção em série levou à falência imediata das agências de publicidade e dos departamentos de marketing empresarial.",
            "A fabricação seriada em grande escala barateou bens duráveis (carros, rádios, geladeiras), forjando uma sociedade orientada para o consumo contínuo e a padronização cultural de massas."
        ],
        "E",
        "O fordismo sustentou a cultura do consumo de massas dos anos 1920: produção massiva padronizada combinada com salários maiores e crédito ao consumidor, transformando carros e eletrodomésticos em símbolos de prosperidade."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Considere a seguinte análise de Harry Braverman em 'Trabalho e Capital Monopolista' (1974) sobre a racionalização científica do trabalho:\n\n'A gerência científica de Taylor não foi uma técnica de engenharia neutra voltada para a eficiência da sociedade como um todo; foi a forma mais acabada da luta de classes travada pela patronal no interior da fábrica. Seu princípio supremo consistiu na dissociação entre a concepção do trabalho e a execução material. Ao confiscar o saber empírico que pertencia aos artesãos qualificados e codificá-lo nos manuais do gabinete de engenharia, o capital operou a desqualificação sistemática (deskilling) da classe operária, convertendo o trabalhador em apêndice intercambiável da máquina e liquidando seu poder de barganha.'\n(BRAVERMAN, Harry. Trabalho e Capital Monopolista. Adaptado).\n\nA partir da análise crítica de Braverman, o processo de racionalização taylorista representou estruturalmente:",
        [
            "Um projeto político de expropriação do saber operário pelo capital, no qual a separação entre planejamento intelectual e execução física desqualificou o trabalhador e quebrou sua capacidade de controle e resistência no chão de fábrica.",
            "Uma reforma pedagógica voluntária idealizada para promover a emancipação intelectual de todos os operários manuais através de cursos universitários gratuitos.",
            "Um movimento pacifista inspirado em princípios de harmonia comunitária que unificou harmonicamente os interesses de industriais e sindicatos anarquistas.",
            "Uma tentativa fracassada de restabelecer o modelo de produção artesanal das corporações de ofício medievais nas grandes indústrias automotivas.",
            "A vitória incontestável dos mestres mecânicos qualificados sobre os gabinetes de engenharia e a eliminação do controle cronometrado do tempo fabril."
        ],
        "A",
        "- **Etapa 1:** Compreender a tese sociológica de Braverman: a técnica capitalista não é socialmente neutra, mas expressa a relação de dominação do capital sobre o trabalho.\n- **Etapa 2:** Analisar o mecanismo de expropriação: o confisco do saber prático dos artesãos especializados e sua codificação pela gerência de engenharia ('deskilling' ou desqualificação).\n- **Etapa 3:** Concluir que essa divisão técnica despojou o operário de sua autonomia e de seu poder de barganha coletiva, tornando-o facilmente substituível por trabalhadores desqualificados e mal remunerados."
    ),
    # Q42 (B)
    (
        "Examine o texto de Antonio Gramsci nos 'Cadernos do Cárcere' a respeito do fenômeno histórico do 'Americanismo e Fordismo':\n\n'O fordismo exige uma disciplina psicofísica sem precedentes na história do trabalho humano. A mecanização de movimentos na esteira contínua não se apoia apenas na força coercitiva do feitor; ela exige a moldagem de um novo tipo humano, cujos impulsos sexuais, hábitos de lazer e consumo de álcool sejam estritamente regulados. O moralismo puritano de Ford e as visitas de seus fiscais às casas dos operários não eram caprichos religiosos de um milionário: eram a condição técnica indispensável para garantir que o corpo do operário não entrasse em colapso na esteira às sete da manhã.'\n(GRAMSCI, Antonio. Cadernos do Cárcere, v. 4. Adaptado).\n\nA reflexão de Gramsci desvela a dimensão civilizatória e dominante do fordismo ao evidenciar que o método fordista de produção:",
        [
            "Limitou-se exclusivamente à invenção mecânica de esteiras rolantes sem exercer nenhuma influência sobre os costumes e a vida privada dos trabalhadores fora da fábrica.",
            "Articulou a coerção mecânica no chão de fábrica com a domesticação moral e psicológica na vida íntima do proletariado, forjando uma nova subjetividade adequada aos imperativos de estabilidade e consumo de massa.",
            "Teve como meta principal incentivar o ócio criativo e a boêmia artística dos operários nos fins de semana para combater as neuroses industriais.",
            "Provocou a falência dos grandes bancos financeiros norte-americanos devido ao excesso de despesas com a fiscalização moral de residências operárias.",
            "Restabeleceu a autoridade eclesiástica medieval da Igreja Católica sobre os tribunais civis das cidades industriais dos Estados Unidos."
        ],
        "B",
        "- **Etapa 1:** Compreender a originalidade do conceito gramsciano de 'hegemonia' aplicado à fábrica: a dominação não opera apenas pela força bruta, mas pela introjeção de hábitos e valores.\n- **Etapa 2:** Analisar a invasão da vida privada pelo fordismo: o controle da sobriedade, da monogamia e da poupança pelo Departamento Sociológico para garantir corpos saudáveis e regulares na esteira.\n- **Etapa 3:** Concluir que o fordismo transcendeu o aspecto técnico da engenharia automotiva para constituir um modo de vida integral, subordinando a totalidade da existência humana às necessidades de reprodução do capital monopolista."
    ),
    # Q43 (C)
    (
        "Considere a análise da crise econômica de 1873 formulada por Eric Hobsbawm em 'A Era dos Impérios' (1875–1914):\n\n'A grande depressão que se iniciou em 1873 não foi uma crise de escassez, mas de abundância asfixiante. A capacidade produtiva impulsionada pelo vapor, pelo aço e pelas ferrovias despejou nos mercados uma torrente de mercadorias que superava de longe a capacidade de compra das populações. Os preços despencaram, os lucros minguaram e as velhas certezas do liberalismo clássico ruíram. A resposta burguesa a esse impasse foi dupla: a concentração monopolista nos cartéis e trustes e a partilha imperialista das regiões ultramarinas.'\n(HOBSBAWM, Eric J. A Era dos Impérios. Adaptado).\n\nCom base na dinâmica da Grande Depressão de 1873 descrita pelo autor, a passagem da livre concorrência para o capitalismo monopolista decorreu de:",
        [
            "Uma imposição dos tratados de desarmamento naval assinados entre os governos da Grã-Bretanha e da França napoleônica.",
            "Um fenômeno biológico de envelhecimento populacional que reduziu a taxa de natalidade nas áreas rurais da Europa oriental.",
            "Uma contradição estrutural de superprodução capitalista, em que a busca desenfreada por lucros levou à cartelização corporativa interna e à expansão imperialista neocolonial externa para garantir mercados cativos e matérias-primas exclusivas.",
            "Um acordo internacional de solidariedade trabalhista que transferiu a propriedade de todas as ferrovias para comitês operários autogeridos.",
            "A escassez definitiva de carvão mineral e ferro nas bacias geológicas das grandes potências do hemisfério norte."
        ],
        "C",
        "- **Etapa 1:** Identificar a natureza da crise de 1873-1896: crise de superacumulação e superprodução de mercadorias, com queda brusca das taxas médias de lucro da indústria.\n- **Etapa 2:** Observar a falência do modelo de livre concorrência liberal clássico: pequenas e médias empresas não suportaram a deflação de preços e faliram ou foram absorvidas.\n- **Etapa 3:** Concluir que a saída encontrada pela grande burguesia foi a centralização monopolista (trustes e cartéis) para fixar preços e a agressão imperialista (partilha da África e Ásia) para escoar capitais e mercadorias excedentes."
    ),
    # Q44 (D)
    (
        "Analise a cena antológica de 'Tempos Modernos' de Charles Chaplin em que o operário Carlitos, após horas consecutivas apertando parafusos em ritmo acelerado na esteira rolante da Electro Steel Corporation, sofre um ataque nervoso e sai pelas ruas apertando os botões das roupas femininas e as maçanetas das portas com suas chaves inglesas:\n\nA sátira chapliniana expõe criticamente o fenômeno sociológico e psíquico da:",
        [
            "Conversão voluntária do operário fabril em um ativista pacífico da preservação de monumentos arquitetônicos urbanos.",
            "Superação definitiva da alienação fabril através da celebração alegre do progresso tecnológico e do consumo de massa.",
            "Incapacidade inata da classe trabalhadora em compreender o funcionamento mecânico de engrenagens de aço e motores a vapor.",
            "Alienação e robotização psicofísica profunda do trabalhador, na qual o ritmo mecânico e repetitivo imposto pela esteira aprisiona a mente e coloniza os reflexos motores corporais mesmo fora do espaço da fábrica.",
            "Adesão entusiástica do proletariado aos manuais de conduta e sobriedade distribuídos pelas diretorias industriais de Detroit."
        ],
        "D",
        "- **Etapa 1:** Analisar a linguagem visual e cômica do cinema de Chaplin: o riso como instrumento de denúncia da barbárie e da exploração do trabalho moderno.\n- **Etapa 2:** Observar o efeito neuropsíquico da esteira contínua: a repetição hipnótica e alucinada de um mesmo micromo-vimento condiciona os reflexos corporais e aliena a mente humana de forma patológica.\n- **Etapa 3:** Concluir que o ataque nervoso de Carlitos personifica a tragédia da alienação fabril fordista, na qual o corpo do trabalhador é mutilado psicologicamente e transformado em autômato subordinado aos ditames da máquina."
    ),
    # Q45 (E)
    (
        "Considere o texto a respeito da política salarial de Henry Ford em 1914:\n\n'O anúncio de que a Ford pagaria cinco dólares por oito horas de trabalho chocou o mundo corporativo e foi tachado de loucura ou comunismo pelos industriais concorrentes. Mas Henry Ford não era um socialista; era o mais astuto calculista da acumulação capitalista. Ele percebeu que a rotatividade operária de 370% ao ano custava mais caro do que dobrar os salários, e que a produção monumental de carros em série exigia a invenção simultânea de uma massa de consumidores capazes de comprar o produto acabado.'\n(CORIAT, Benjamin. O Cronômetro e o Chicote. Adaptado).\n\nA análise de Benjamin Coriat explicita que o 'compromisso fordista' articulou produção e consumo de massa por meio de:",
        [
            "Um modelo econômico filantrópico no qual os operários recebiam veículos gratuitos sem necessidade de desembolso financeiro.",
            "Uma política tributária aprovada pelo Congresso que proibia os industriais de obter lucros monetários sobre a venda de automóveis.",
            "A concessão de férias anuais remuneradas de seis meses para que todos os operários viajassem para as praias da Flórida.",
            "A substituição do trabalho assalariado pela servidão por dívidas idêntica ao sistema de parceria das fazendas de café paulistas.",
            "Uma estratégia pragmática que estancou a deserção da mão de obra exausta pela esteira e elevou o poder aquisitivo dos trabalhadores, transformando a classe operária no próprio mercado consumidor dos bens duráveis que produzia."
        ],
        "E",
        "- **Etapa 1:** Desmistificar a lenda da 'filantropia' de Ford: a fábrica de Highland Park enfrentava um colapso operacional devido à fuga massiva de operários que não aguentavam o ritmo desumano da linha de montagem.\n- **Etapa 2:** Analisar a racionalidade do 'Five-Dollar Day': estancar o custo astronômico de recrutar e treinar milhares de trabalhadores toda semana e exigir disciplina absoluta e pontualidade férrea.\n- **Etapa 3:** Compreender a dimensão macroeconômica do fordismo: a produção em série só se sustenta se houver consumo em massa, o que exigia a criação de uma classe média e operária com salários suficientes para comprar automóveis e eletrodomésticos."
    ),
    # Q46 (A)
    (
        "Analise a seguinte reflexão teórica sobre o modelo de organização do trabalho no Taylorismo:\n\n'Taylor partiu de uma constatação empírica: no sistema de oficinas tradicionais, o operário qualificado sabia mais sobre o processo de produção do que o gerente ou o proprietário da fábrica. Enquanto o trabalhador detivesse esse monopólio cognitivo, a patronal jamais ditaria a velocidade real da jornada. Para quebrar a soberania operária, era imperativo expropriar o saber prático e codificá-lo cientificamente fora do alcance do trabalhador.'\n(CORIAT, Benjamin. O Cronômetro e o Chicote. Adaptado).\n\nA partir da análise do autor, a 'Administração Científica' de Taylor deve ser compreendida politicamente como:",
        [
            "Um instrumento gerencial de desapropriação do conhecimento e do saber operário, transferindo o comando técnico integral para a engenharia patronal a fim de quebrar a resistência de classe e maximizar a extração da mais-valia.",
            "Um projeto cooperativo voluntário elaborado conjuntamente por líderes sindicais e associações beneficentes de ajuda mútua.",
            "Uma técnica neutra e puramente matemática voltada para assegurar o descanso físico e o lazer contínuo dos trabalhadores industriais.",
            "A consolidação definitiva da liderança dos mestres de ofício artesanais sobre as diretorias financeiras dos grandes complexos siderúrgicos.",
            "Uma iniciativa governamental destinada a proibir o uso de máquinas modernas a vapor em todos os estabelecimentos industriais."
        ],
        "A",
        "- **Etapa 1:** Identificar o ponto de partida de Taylor: a identificação do 'saber operário' como a principal barreira contra a aceleração patronal da produção.\n- **Etapa 2:** Observar a mecânica da desapropriação cognitiva: cronometrar, decompor, calcular e transformar o saber empírico em manuais e procedimentos rígidos elaborados no escritório de planejamento.\n- **Etapa 3:** Concluir que o Taylorismo foi essencialmente uma ofensiva de classe do capital para retirar o controle do chão de fábrica das mãos dos operários e estabelecer a supremacia gerencial indiscutível da burguesia."
    ),
    # Q47 (B)
    (
        "Considere o texto a seguir sobre o avanço dos monopólios industriais na virada para o século XX:\n\n'A era da livre concorrência dos pequenos fabricantes familiares pertence ao passado. A usina siderúrgica do século XX exige investimentos colossais em altos-fornos, aciarias, ferrovias e laboratórios de pesquisa química que nenhuma fortuna individual pode financiar. A fábrica moderna é filha do casamento do capital industrial com o capital bancário, e seu objetivo natural é a liquidação da concorrência e o domínio exclusivo do mercado.'\n(HILFERDING, Rudolf. O Capital Financeiro. Adaptado).\n\nA correlação entre o salto tecnológico da Segunda Revolução Industrial e a concentração monopolista reside no fato de que:",
        [
            "A introdução do motor elétrico tornou desnecessário qualquer investimento de capital em fábricas e minas de carvão mineral.",
            "A escala gigantesca e o custo proibitivo da infraestrutura tecnológica pesada (aço, química, eletricidade) elevaram as barreiras à entrada de novas firmas, inviabilizando a pequena empresa e impondo a centralização monopolista sob tutela financeira.",
            "As companhias siderúrgicas e ferroviárias foram estatizadas e entregues democraticamente à administração exclusiva dos operários manuais.",
            "O comércio internacional abandonou as transações marítimas para apoiar-se exclusivamente no escambo de produtos artesanais familiares.",
            "As potências imperialistas europeias aboliram todos os impostos de exportação para restabelecer a igualdade de preços em todos os continentes."
        ],
        "B",
        "- **Etapa 1:** Analisar a barreira tecnológica e financeira da Segunda Revolução Industrial: montar uma usina siderúrgica moderna com conversores Bessemer ou uma indústria química exigia milhões de dólares em capital constante.\n- **Etapa 2:** Observar o declínio da pequena firma: empresas familiares não possuíam recursos para adquirir a nova maquinaria pesada, sendo engolidas ou cartelizadas por grandes conglomerados.\n- **Etapa 3:** Concluir que a própria complexidade tecnológica acelerou a centralização dos capitais, demandando a atuação de grandes bancos emissores de ações e gerando o capitalismo monopolista financeiro."
    ),
    # Q48 (C)
    (
        "Analise a seguinte passagem de Eric Hobsbawm sobre a divisão internacional do trabalho no auge da Segunda Revolução Industrial:\n\n'O planeta cindiu-se irremediavelmente em dois mundos desiguais: de um lado, um punhado de nações imperialistas avançadas que concentravam o aço, a eletricidade, as ferrovias, as fábricas e o comando financeiro do mundo; de outro, uma vasta periferia colonial e semicolonial fornecedora de matérias-primas agrícolas e minerais e consumidora compulsória dos manufaturados das metrópoles.'\n(HOBSBAWM, Eric J. A Era dos Impérios. Adaptado).\n\nA assimetria geopolítica da economia mundial no final do século XIX expressava uma divisão internacional do trabalho caracterizada por:",
        [
            "Uma relação pacífica e equilibrada na qual todos os países do hemisfério sul tornaram-se os principais produtores de aço e automóveis do planeta.",
            "A proibição imposta pelo parlamento britânico contra a extração de matérias-primas nos territórios da África e da América Latina.",
            "Uma relação de subordinação e dependência estrutural, em que os países industrializados monopolizavam a tecnologia de ponta e drenavam os recursos naturais e matérias-primas estratégicas das regiões periféricas sob dominação neocolonial.",
            "A distribuição equitativa de todos os lucros gerados pela indústria automobilística norte-americana entre as populações camponesas da Índia.",
            "A extinção definitiva das barreiras tarifárias alfandegárias em todas as nações da Europa e da América do Norte."
        ],
        "C",
        "- **Etapa 1:** Interpretar a cartografia da dominação imperialista pós-1870: o mundo dividido entre o centro industrializador avançado (Europa Ocidental, EUA, Japão) e a periferia primário-exportadora subordinada.\n- **Etapa 2:** Identificar a dinâmica da troca desigual: matérias-primas e minérios eram extraídos a baixo custo das colônias e repassados às metrópoles, que revendiam manufaturados com altíssimo valor agregado.\n- **Etapa 3:** Concluir que a Segunda Revolução Industrial e a partilha colonial consolidaram o abismo econômico e tecnológico entre o Norte desenvolvido e o Sul global, legando estruturas de dependência histórica profundas."
    ),
    # Q49 (D)
    (
        "Considere o texto a respeito da invenção da linha de montagem fordista e a desarticulação da resistência operária:\n\n'Na fábrica tradicional, se os operários quisessem paralisar a produção para exigir aumentos de salários, bastava cruzar os braços ou diminuir o ritmo das tarefas. Na fábrica fordista de River Rouge, contudo, a esteira rolante impunha a tirania do fluxo contínuo. Quem parasse por dez segundos criava um engavetamento mecânico imediato de peças; a máquina tornou-se o mais impiedoso e incorruptível capataz que o capital já conheceu.'\n(CORIAT, Benjamin. O Cronômetro e o Chicote. Adaptado).\n\nA transferência do controle da velocidade do trabalho do corpo do operário para a esteira mecânica contínua teve como repercussão social:",
        [
            "A redução espontânea das jornadas fabris para apenas duas horas semanais com pagamento integral em ouro.",
            "O retorno voluntário de milhões de operários automotivos para as lavouras rurais tradicionais da Europa.",
            "A entrega da propriedade das ações das indústrias automotivas às associações de defesa dos direitos das mulheres.",
            "A subordinação física e mecânica direta do trabalhador à cadência ininterrupta da máquina, dificultando a resistência individual cotidiana e forçando a busca de novas formas sindicais de luta coletiva.",
            "A extinção de qualquer fiscalização disciplinar nos galpões fabris em virtude da cooperação pacífica entre operários e gerentes."
        ],
        "D",
        "- **Etapa 1:** Compreender a evolução do controle gerencial: do capataz empírico da manufatura para o cronômetro decimal de Taylor e, finalmente, para a velocidade mecânica fixa da esteira de Ford.\n- **Etapa 2:** Observar a rigidez do fluxo contínuo: o operário não pode acelerar ou desacelerar individualmente; a linha de montagem compele o ritmo biológico a se amoldar ao ritmo mecânico da eletricidade.\n- **Etapa 3:** Concluir que essa mecanização da disciplina neutralizou as táticas antigas de resistência individual ('soldiering'), exigindo da classe trabalhadora a organização de sindicatos massivos por indústria (como o UAW nos EUA) capazes de paralisar a fábrica inteira por meio de greves de ocupação."
    ),
    # Q50 (E)
    (
        "Considere o legado histórico e teórico da Segunda Revolução Industrial para o entendimento do mundo contemporâneo:\n\n'O século XX foi o século de Ford e de Taylor. Eles não transformaram apenas as indústrias automotivas; eles legaram o modelo que colonizou os hospitais, as redes de fast-food, os escritórios de teleatendimento e, na era digital, os algoritmos e plataformas de entrega da uberização. Quando um entregador de aplicativo é monitorado por GPS e um atendente tem seus segundos cronometrados na tela do computador, é a sombra centenária do cronômetro de Taylor e da esteira de Ford que continua a ditar a exploração do trabalho humano.'\n(BRAVERMAN, Harry. Trabalho e Capital Monopolista. Adaptado).\n\nA permanência contemporânea da lógica do Taylorismo e do Fordismo manifesta-se nos seguintes traços do capitalismo atual:",
        [
            "A erradicação definitiva de qualquer controle patronal sobre a velocidade das atividades de trabalhadores de escritório e entregadores.",
            "A extinção do uso de computadores e algoritmos no planejamento logístico de grandes empresas multinacionais.",
            "O retorno generalizado das sociedades urbanas ao modelo de produção agrícola de subsistência e ao escambo medieval.",
            "A concessão de salários idênticos a todos os cidadãos do planeta independentemente de sua função ou produtividade.",
            "A fragmentação milimétrica de tarefas, a vigilância algorítmica contínua sobre o tempo do trabalhador e a contínua separação entre planejamento executivo e execução subordinada nas plataformas digitais contemporâneas."
        ],
        "E",
        "- **Etapa 1:** Analisar a sobrevida dos paradigmas produtivos clássicos na era pós-industrial e digital: o taylorismo e o fordismo não morreram, mas foram reprogramados digitalmente.\n- **Etapa 2:** Observar os setores contemporâneos: redes de fast-food (operações hiper-padronizadas cronometradas em segundos), telemarketing (scripts rígidos e pausas de banheiro controladas no sistema) e plataformas de aplicativos (vigilância algorítmica contínua por GPS e metas de entrega).\n- **Etapa 3:** Concluir que a matriz disciplinar de decomposição, apropriação do saber e tirania do tempo forjada na Segunda Revolução Industrial permanece como o núcleo estruturante das formas mais precarizadas de trabalho no século XXI."
    ),
    # Q51 (A)
    (
        "Analise a seguinte reflexão crítica sobre a padronização e o consumo no fordismo:\n\n'O fordismo instituiu a democracia das mercadorias idênticas. Qualquer cidadão podia possuir um automóvel, desde que fosse o mesmo modelo preto, com o mesmo motor e as mesmas peças que o de seu vizinho. A individualidade estética foi sacrificada no altar da velocidade da esteira, fundando a cultura da uniformização em massa da sociedade ocidental.'\n(HOBSBAWM, Eric J. A Era dos Impérios. Adaptado).\n\nA homogeneização cultural e material promovida pelo modelo fordista esteve fundamentada na:",
        [
            "Necessidade técnica e econômica da produção em série contínua, que exigia tolerâncias mecânicas idênticas e peças rigorosamente intercambiáveis para baratear custos e inundar o mercado com produtos padronizados.",
            "Imposição de decretos governamentais nos Estados Unidos que proibiam as pessoas de usar roupas de cores diferentes aos domingos.",
            "Recusa dos engenheiros mecânicos da Ford em aprender novas técnicas de fundição de chapas de alumínio e cobre.",
            "Decisão unânime de todas as famílias operárias de rejeitar produtos inovadores para preservar as tradições artesanais do século XVIII.",
            "Proibição da venda de automóveis particulares para qualquer pessoa que não pertencesse às forças armadas do país."
        ],
        "A",
        "- **Etapa 1:** Compreender a exigência técnica da linha de montagem móvel: as peças precisavam encaixar-se perfeitamente sem necessidade de limagem ou ajuste manual por torneiros mecânicos qualificados.\n- **Etapa 2:** Analisar a consequência produtiva da intercambialidade: padronização geométrica e química absoluta dos insumos e do produto final.\n- **Etapa 3:** Concluir que essa exigência industrial formatou a sociedade de consumo do século XX, onde o acesso democrático aos bens materiais assentou-se sobre a uniformização estética e o consumo em massa de produtos idênticos."
    ),
    # Q52 (B)
    (
        "Considere o texto a seguir sobre o impacto da química pesada na Segunda Revolução Industrial:\n\n'A Alemanha de Bismarck não possuía o vasto império colonial da Grã-Bretanha, mas possuía os melhores laboratórios universitários e a mais avançada simbiose entre ciência e indústria. Ao sintetizar corantes artificiais a partir do alcatrão de carvão, a indústria química alemã destruiu o secular monopólio colonial britânico sobre o anil e a garança, provando que a ciência moderna tornara-se a força produtiva suprema do capital.'\n(HOBSBAWM, Eric J. Da Revolução Industrial Inglesa ao Imperialismo. Adaptado).\n\nA ascensão da indústria química pesada na Alemanha no final do século XIX demonstra que a liderança econômica global passou a depender de:",
        [
            "Trabalho forçado de escravizados africanos importados clandestinamente para as oficinas de Berlim.",
            "Integração sistemática entre pesquisa científica universitária, grandes laboratórios corporativos e capital financeiro, superando o empirismo mecânico da fase inicial inglesa.",
            "Exclusão total das máquinas elétricas das linhas de produção de corantes e fertilizantes agrícolas.",
            "Monopólio papal concedido às companhias alemãs para explorar com exclusividade as florestas tropicais da bacia do Congo.",
            "Abandono das estradas de ferro e retorno da navegação em canoas a remo pelos rios Reno e Elba."
        ],
        "B",
        "- **Etapa 1:** Analisar o modelo inovador da Segunda Revolução Industrial: a passagem do empirismo prático de inventores autodidatas (como Kay e Watt) para a pesquisa laboratorial científica metódica.\n- **Etapa 2:** Observar a liderança alemã: gigantes como Bayer e BASF financiavam doutores em química e laboratórios corporativos de pesquisa e desenvolvimento (P&D).\n- **Etapa 3:** Concluir que a ciência pura converteu-se na principal força produtiva material do capitalismo moderno, permitindo que a Alemanha superasse a hegemonia industrial pioneira britânica."
    ),
    # Q53 (C)
    (
        "Examine o texto histórico a respeito da repressão aos sindicatos nas fábricas de Henry Ford:\n\n'Henry Ford era idolatrado pela imprensa conservadora como o patrono dos altos salários, mas dentro de suas usinas o terror patronal era implacável. Para conter a penetração dos sindicatos de resistência (como a UAW e a IWW), Ford criou o infame \"Serviço Interno da Ford\" (Ford Service Department), comandado pelo ex-boxeador Harry Bennett. Tratava-se de um exército privado de três mil espiões, capangas armados e ex-detentos que espancavam qualquer operário suspeito de portar folhetos sindicais.'\n(CORIAT, Benjamin. O Cronômetro e o Chicote. Adaptado).\n\nA convivência entre a política salarial dos cinco dólares e a violência paramilitar privada do 'Serviço da Ford' comprova que o compromisso fordista:",
        [
            "Baseava-se em um acordo voluntário e democrático no qual os operários gerenciavam o ritmo da esteira e elegiam os diretores da empresa.",
            "Tinha como finalidade principal transformar a fábrica de Highland Park em um quartel do Exército norte-americano para combater no Pacífico.",
            "Combinava concessões materiais calculadas (salários mais altos para conter a deserção e garantir o consumo) com o mais violento combate à organização sindical independente da classe trabalhadora.",
            "Foi um modelo rejeitado por todos os industriais dos Estados Unidos por ser considerado excessivamente generoso com os sindicatos operários.",
            "Incentivava assembleias operárias diárias no pátio para que os trabalhadores decidissem o valor de suas próprias tarifas de trabalho."
        ],
        "C",
        "- **Etapa 1:** Romper com a mitologia da harmonia de classes na fábrica fordista: a convivência do alto salário relativo com a violência anti-sindical mais brutal da história norte-americana.\n- **Etapa 2:** Identificar os mecanismos do 'Serviço Interno da Ford': uso de milícias privadas, listas negras, infiltrações e espancamentos de grevistas (como o Massacre do Viaduto Miller em 1937).\n- **Etapa 3:** Concluir que a patronal fordista aceitava pagar salários mais altos unicamente sob a condição de desarticular os sindicatos autônomos e manter o operariado atomizado, dócil e submisso à autoridade gerencial absoluta."
    ),
    # Q54 (D)
    (
        "Considere a hipótese teórica formulada sobre a superação do liberalismo econômico clássico pelo capitalismo monopolista:\n\n'No capitalismo concorrencial do século XIX, se uma empresa aumentasse abusivamente o preço de suas mercadorias, ela perdia fregueses para os competidores vizinhos. No capitalismo monopolista do século XX, com o mercado dominado por três ou quatro megacorporações associadas em cartéis e trustes, a concorrência de preços foi liquidada. Os preços passaram a ser decididos nos conselhos de administração das holdings, e a intervenção protecionista do Estado tornou-se indispensável para blindar os lucros extraordinários do capital financeiro.'\n(HILFERDING, Rudolf. O Capital Financeiro. Adaptado).\n\nA partir da análise do autor, a transformação fundamental ocorrida no regime de preços da economia capitalista no século XX consistiu em:",
        [
            "Subordinar a fixação dos preços dos automóveis exclusivamente às decisões dos conselhos comunitários de bairro.",
            "Abolir a moeda e retornar ao sistema de trocas diretas entre pequenos agricultores e industriais.",
            "Entregar o controle de todas as refinarias de petróleo aos governos socialistas da União Soviética.",
            "Substituir o livre jogo das forças de mercado atomizado por 'preços administrados' estipulados por oligopólios e trustes com o respaldo de barreiras alfandegárias estatais.",
            "Garantir a total igualdade de preços em todas as nações do mundo através de tratados assinados na Liga das Nações."
        ],
        "D",
        "- **Etapa 1:** Compreender o funcionamento do livre mercado concorrencial clássico: os preços oscilam de acordo com a oferta e a procura entre inúmeros produtores atomizados.\n- **Etapa 2:** Analisar a quebra dessa regra no capitalismo monopolista: trustes e cartéis concentram a produção e combinam 'preços administrados' artificialmente elevados sem medo de concorrência interna.\n- **Etapa 3:** Concluir que o grande capital passou a exigir o apoio ativo do Estado (leis protecionistas, subsídios e diplomacia armada de canhoneiras) para garantir lucros de monopólio e sufocar a entrada de competidores estrangeiros."
    ),
    # Q55 (E)
    (
        "Analise o quadro comparativo sobre a evolução dos métodos de gestão e controle fabril no capitalismo:\n\n| Fase Histórica | Paradigma de Gestão | Mecanismo de Controle | Sujeito do Trabalho |\n| :--- | :--- | :--- | :--- |\n| Século XVIII/XIX | Manufatura Clássica | Coerção física, vigilância de capataz e multas | Artesão de ofício qualificado |\n| Início Século XX | Taylorismo | Estudo de tempos e movimentos com cronômetro | Operário com tarefa parcelada |\n| Década de 1910/20 | Fordismo | Linha de montagem contínua com esteira mecânica | Operário-massa desqualificado |\n\nA progressão exposta no quadro evidencia que a história da organização do trabalho no capitalismo é marcada por:",
        [
            "Uma tendência ininterrupta de devolução da autonomia e do controle criativo do processo de trabalho para a classe operária.",
            "A progressiva eliminação das máquinas e o retorno dos operários industriais para o cultivo de hortas comunitárias familiares.",
            "A abolição de qualquer tipo de cronometragem ou vigilância nas modernas fábricas de automóveis dos países centrais.",
            "A subordinação irrestrita de todas as indústrias automotivas à liderança dos bispos da Igreja Católica romana.",
            "A crescente incorporação da disciplina nas engrenagens mecânicas e automáticas da produção, desqualificando o saber operário e submetendo o organismo humano a ritmos ditados pelo capital."
        ],
        "E",
        "- **Etapa 1:** Analisar a trajetória histórica: da vigilância externa e física de capatazes na manufatura ao controle milimétrico e cronometrado do tempo no taylorismo e, finalmente, à incorporação do ritmo na própria tecnologia da esteira mecânica fordista.\n- **Etapa 2:** Observar o impacto sobre o trabalhador: perda contínua do saber prático autônomo, substituição do artesão pelo 'operário-massa' e alienação do processo de concepção.\n- **Etapa 3:** Concluir que a tecnologia sob a égide capitalista evoluiu historicamente não para libertar o ser humano do esforço penoso, mas como um mecanismo de controle e intensificação máxima da exploração do trabalho vivo."
    ),
    # Q56 (A)
    (
        "Considere o texto a respeito do processo de urbanização vertical nas metrópoles da Segunda Revolução Industrial:\n\n'Sem o aço de Bessemer e sem o motor elétrico dos elevadores de Otis, as cidades norte-americanas teriam permanecido horizontais como vilarejos ingleses. O arranha-céu de Chicago e Nova York foi o monumento de concreto e ferro erguido pela nova fase do capitalismo: a terra urbana tornou-se caríssima pela especulação, e o capital precisou crescer para o céu para concentrar em um mesmo edifício milhares de escritórios de bancos, holdings e diretorias de trustes corporativos.'\n(HOBSBAWM, Eric J. A Era dos Impérios. Adaptado).\n\nA transformação urbanística vertical descrita pelo historiador expressou a convergência técnica e financeira da Segunda Revolução Industrial ao demonstrar que:",
        [
            "As inovações do aço estrutural e dos elevadores elétricos viabilizaram a concentração espacial e administrativa das megacorporações monopolistas nas áreas centrais das grandes metrópoles contemporâneas.",
            "Os trabalhadores das esteiras rolantes exigiam morar nos últimos andares dos edifícios mais altos para fugir do calor das cidades.",
            "A arquitetura moderna baniu completamente o uso de cimento e ferro fundido em construções residenciais.",
            "As companhias de eletricidade norte-americanas foram forçadas a fechar seus escritórios nas cidades para instalá-los em aldeias indígenas.",
            "A verticalização urbana foi financiada unicamente por cooperativas de pescadores artesanais da costa atlântica."
        ],
        "A",
        "- **Etapa 1:** Analisar os pilares técnicos do arranha-céu moderno: a estrutura de vigas de aço laminado (que suporta o peso sem paredes mestras grossas) e o elevador elétrico de passageiros de alta velocidade.\n- **Etapa 2:** Identificar a necessidade econômica: a especulação imobiliária no centro financeiro de Chicago e Manhattan e a demanda das holdings por concentrar milhares de funcionários administrativos burocráticos no mesmo local.\n- **Etapa 3:** Concluir que a paisagem vertical das metrópoles industriais foi a materialização espacial e arquitetônica da supremacia do grande capital financeiro e corporativo do século XX."
    ),
    # Q57 (B)
    (
        "Considere o seguinte trecho da obra 'Princípios de Administração Científica' de Frederick Winslow Taylor:\n\n'Um dos primeiros requisitos para um homem que seja apto a manejar ferro-gusa como ocupação diária é que ele seja tão estúpido e fleumático que se assemelhe a um boi de carga. O homem inteligente e alerta é, por essa mesma razão, inteiramente impróprio para esse trabalho por causa da monotonia terrível de uma tarefa tão uniforme. Aquele que for mentalmente alerta deve ser transferido para o escritório; o chão da fábrica exige apenas docilidade muscular e estrita obediência mecânica.'\n(TAYLOR, Frederick Winslow. Princípios de Administração Científica, 1911. Adaptado).\n\nA declaração brutal do fundador da Administração Científica explicita a lógica desumanizadora do Taylorismo ao postular que:",
        [
            "O ambiente industrial moderno exigia que todos os operários do chão de fábrica possuíssem títulos acadêmicos de doutorado em física quântica.",
            "A eficiência da produção capitalista demandava a mutilação cognitiva do trabalhador manual, reservando a capacidade de pensar para a gerência patronal e tratando o operário como mera força de tração animal descartável.",
            "O trabalho mecânico em indústrias siderúrgicas promovia a libertação espiritual e a plenitude artística de cada trabalhador.",
            "As empresas norte-americanas deveriam substituir o pagamento de salários pela doação de rebanhos de bois aos seus funcionários.",
            "Os engenheiros de gabinete deveriam se submeter às ordens técnicas emanadas das assembleias de trabalhadores das fundições."
        ],
        "B",
        "- **Etapa 1:** Analisar as palavras explícitas do próprio Taylor: a desumanização deliberada como requisito técnico do processo de trabalho capitalista racionalizado.\n- **Etapa 2:** Observar a separação social do trabalho: o operário não deve pensar, criticar ou sugerir; seu corpo deve funcionar como engrenagem dócil e mecânica idêntica à de um boi de tração.\n- **Etapa 3:** Concluir que o Taylorismo elevou a alienação à doutrina de gestão, institucionalizando a expropriação da inteligência operária como condição para o controle total do processo de acumulação."
    ),
    # Q58 (C)
    (
        "Analise a relação entre o surgimento dos motores a combustão interna e a geopolítica do petróleo no século XX. A substituição gradual do carvão pelo petróleo nos transportes navais e militares teve como desdobramento internacional:",
        [
            "O isolamento militar da Grã-Bretanha e a desativação de todas as refinarias de combustível na costa da América do Norte.",
            "A decisão unânime de todas as marinhas de guerra do mundo de restabelecer caravelas a vela para proteger o meio ambiente.",
            "A conversão do petróleo em recurso energético de valor geoestratégico primordial para a segurança das potências industriais, impulsionando intervenções diplomáticas e militares imperialistas no Oriente Médio e na América Latina.",
            "A devolução das reservas petrolíferas dos Estados Unidos para a soberania das comunidades indígenas nativas.",
            "A erradicação de qualquer disputa diplomática entre as companhias mineradoras e os bancos de investimento da Europa."
        ],
        "C",
        "- **Etapa 1:** Compreender a superioridade militar e logística do petróleo: navios de guerra a óleo combustível abasteciam no mar, eram mais velozes e exigiam menos carvoeiros do que os navios a carvão mineral (decisão de Winston Churchill na Marinha Real britânica em 1912).\n- **Etapa 2:** Analisar a dependência geopolítica das potências: a Europa e o Japão não possuíam grandes reservas de petróleo em seus territórios metropolitanos.\n- **Etapa 3:** Concluir que a disputa pelo controle de jazidas petrolíferas na Pérsia (Irã), Mesopotâmia (Iraque) e América Latina (México e Venezuela) tornou-se o eixo condutor das guerras imperialistas e intervenções neocoloniais do século XX."
    ),
    # Q59 (D)
    (
        "A respeito das greves de ocupação de fábrica (*sit-down strikes*) realizadas pelos trabalhadores da indústria automotiva norte-americana na década de 1930 (com destaque para a célebre Greve de Flint em 1936–1937 contra a General Motors), historiadores do trabalho afirmam que a tática de ocupar o interior dos galpões decorreu da necessidade de:",
        [
            "Permitir que os diretores executivos da montadora pudessem dormir tranquilamente em suas mansões sem serem incomodados.",
            "Garantir a continuidade da montagem de veículos de passeio durante a noite para não prejudicar as vendas aos consumidores.",
            "Impedir que os industriais contratassem trabalhadores substitutos (fura-greves) e evitar que a polícia atacasse as fábricas com medo de destruir a caríssima maquinaria instalada no chão fabril.",
            "Doar todos os automóveis prontos da montadora para a frota de carruagens da família real da Inglaterra.",
            "Exigir a abolição da eletricidade nas indústrias e o retorno do trabalho manual com ferramentas de cobre."
        ],
        "D",
        "- **Etapa 1:** Compreender a vulnerabilidade da greve tradicional do fordismo: os piquetes de rua na porta da fábrica eram facilmente rompidos por policiais e gangues armadas que escoltavam levas de fura-greves desempregados pela Grande Depressão.\n- **Etapa 2:** Analisar a eficácia da tática de ocupação interna (*sit-down strike*): ao sentar-se ao lado das máquinas e dormir dentro da fábrica, os operários impediam a entrada de substitutos e paralisavam o fluxo contínuo.\n- **Etapa 3:** Concluir que a polícia e a milícia privada patronal hesitaram em bombardear as fábricas com gás e armas de fogo para não destruir os milhões de dólares investidos em maquinário de alta precisão, garantindo a vitória histórica do sindicato UAW."
    ),
    # Q60 (E)
    (
        "Considere a hipótese histórica sobre o esgotamento do modelo fordista clássico no final do século XX e a transição para a acumulação flexível:\n\n'O fordismo triunfou enquanto o mundo pôde absorver montanhas de produtos idênticos e o petróleo permaneceu baratíssimo nos mercados. Mas quando os estoques gigantescos encalharam nas crises mundiais da década de 1970 e os trabalhadores rebelaram-se contra a monotonia imbecilizante da esteira, o capital precisou inventar um novo paradigma: a fábrica flexível, enxuta, conectada à eletrônica e sem estoques parados — o Toyotismo.'\n(HARVEY, David. A Condição Pós-Moderna. Adaptado).\n\nA crise do fordismo na década de 1970 e a emergência de novos modelos produtivos estiveram relacionadas a:",
        [
            "O fim de qualquer exigência de produtividade nas indústrias e a entrega das fábricas para a autogestão camponesa em escala global.",
            "A proibição do uso de computadores e robôs industriais em montadoras de automóveis no Japão e na Alemanha.",
            "O retorno imediato ao trabalho manual não mecanizado e o abandono de todas as usinas hidrelétricas do planeta.",
            "A decisão unânime das grandes montadoras mundiais de extinguir a fabricação de automóveis particulares de passageiros.",
            "O aumento dos custos energéticos (crises do petróleo de 1973 e 1979), a rigidez dos estoques massivos da esteira mecânica perante mercados saturados e a resistência operária contra a alienação, forçando a transição para a automação flexível e a produção sob demanda."
        ],
        "E",
        "- **Etapa 1:** Identificar os limites estruturais do modelo fordista clássico nos anos 1970: rigidez dos contratos salariais, estoques gigantescos e caros, saturação do mercado consumidor por bens idênticos e choque dos preços do petróleo.\n- **Etapa 2:** Observar a rebelião subjetiva contra a disciplina da esteira: greves selvagens, sabotagens operárias e altas taxas de absenteísmo nas montadoras ocidentais.\n- **Etapa 3:** Concluir que esse impasse histórico impulsionou a Terceira Revolução Industrial e a adoção da automação microeletrônica, da produção flexível 'just-in-time' e da terceirização toyotista que moldaram o capitalismo neoliberal contemporâneo."
    )
]

def generate_full_markdown():
    all_questions = basic_list + inter_list + diff_list
    assert len(all_questions) == 60, f"Total deve ser 60, temos {len(all_questions)}"
    
    gabaritos = [q[2] for q in all_questions]
    counts = collections.Counter(gabaritos)
    print("Total de questões:", len(all_questions))
    print("Contagem de gabaritos:", counts)
    
    max_streak = 1
    cur_streak = 1
    for i in range(1, len(gabaritos)):
        if gabaritos[i] == gabaritos[i-1]:
            cur_streak += 1
            if cur_streak > max_streak:
                max_streak = cur_streak
        else:
            cur_streak = 1
    print("Maior repetição consecutiva:", max_streak)
    assert max_streak <= 1, f"Streak máximo violado: {max_streak}"
    assert all(counts[k] == 12 for k in 'ABCDE'), f"Desbalanceamento de gabarito: {counts}"
    
    pedant_patterns = [
        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor\w*\b', r'\bidiossincra\w*\b',
        r'\banátema\b', r'\bprerrogativa\w*\b', r'\bcorrobor\w*\b', r'\bintrínsec[oa]s?\b',
        r'\bextrínsec[oa]s?\b', r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\befêmer[oa]s?\b',
        r'\bmitigar\b', r'\bfomentar\b', r'\bhegemônic\w*\b', r'\bepistemológic\w*\b',
        r'\bontológic\w*\b', r'\baxiológic\w*\b', r'\bteleológic\w*\b', r'\bhermenêutic\w*\b',
        r'\bpropedêutic\w*\b', r'\bvernáculo\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b',
        r'\baqueloutro\w*\b', r'\bprecípu[oa]s?\b', r'\bdestarte\b', r'\bsupracitad[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bassertiva\w*\b', r'\bmormente\b',
        r'\bno tocante a\b', r'\bdirimir\b', r'\bensejar\b', r'\bauferir\b'
    ]
    for q_idx, (enun, opts, gab, resol) in enumerate(all_questions, 1):
        full_text = f"{enun} {' '.join(opts)} {resol}"
        for pat in pedant_patterns:
            m = re.search(pat, full_text, re.IGNORECASE)
            if m:
                raise ValueError(f"ERRO: Palavra pedante detectada na Questão {q_idx}: '{m.group(0)}'")
                
    slug_objeto = "em-his-c21-segunda-revolucao-industrial-taylorismo-fordismo-capitalismo-monopolista"
    
    lines = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "A Segunda Onda Tecnológica do Capitalismo: Eletricidade, Química Pesada, Aço e Motores a Combustão Interna; A Passagem da Livre Concorrência para o Capitalismo Monopolista Financeiro (Trustes, Cartéis, Holdings e Fusão Bancária); Os Novos Métodos de Organização Racional do Trabalho Fabril: O Taylorismo (Cronometragem de Movimentos, Eliminação de Tempos Mortos) e o Fordismo (A Esteira Rolante, Padronização Extrema da Produção em Série e o Operário-Massa); O Impacto Psicossocial da Alienação Fabril (Tempos Modernos de Charles Chaplin)."',
        'ebook_fonte: "em-his-c21-segunda-revolucao-industrial-taylorismo-fordismo-capitalismo-monopolista.md"',
        'habilidades: "EM13CHS202, EM13CHS401, EM13CHS402, EM13CHS403"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — Segunda Revolução Industrial e a Gestão Científica: Taylorismo, Fordismo e Capitalismo Monopolista",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    letras = ["a", "b", "c", "d", "e"]
    
    # Nível Básico
    for i, (enun, opts, gab, resol) in enumerate(basic_list, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: basico | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
    
    # Nível Intermediário
    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(inter_list, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS401 | dificuldade: intermediario | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Difícil
    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(diff_list, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS402 | dificuldade: dificil | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução Detalhada:**")
        lines.append(resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- BRAVERMAN, Harry. *Trabalho e Capital Monopolista: A Degradação do Trabalho no Século XX*. Rio de Janeiro: Zahar, 1977.")
    lines.append("- CORIAT, Benjamin. *O Cronômetro e o Chicote: O Processo de Trabalho e a Organização Operária*. Rio de Janeiro: Graal, 1985.")
    lines.append("- FORD, Henry. *Minha Vida e Minha Obra*. Rio de Janeiro: Editora Nacional, 1967.")
    lines.append("- GRAMSCI, Antonio. *Americanismo e Fordismo*. Cadernos do Cárcere, v. 4. Rio de Janeiro: Civilização Brasileira, 2001.")
    lines.append("- HILFERDING, Rudolf. *O Capital Financeiro*. São Paulo: Nova Cultural, 1985.")
    lines.append("- HOBSBAWM, Eric J. *A Era dos Impérios: 1875-1914*. Rio de Janeiro: Paz e Terra, 1988.")
    lines.append("- MARX, Karl. *Manuscritos Econômico-Filosóficos de 1844*. São Paulo: Boitempo, 2004.")
    lines.append("- TAYLOR, Frederick Winslow. *Princípios de Administração Científica*. São Paulo: Atlas, 1990.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c21.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Rascunho gravado em: {draft_path}")
    
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-2-trabalho-producao\cap-21-segunda-revolucao-industrial-taylorismo-fordismo-capitalismo-monopolista\ebooks\em-his-c21-segunda-revolucao-industrial-taylorismo-fordismo-capitalismo-monopolista-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 21 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)

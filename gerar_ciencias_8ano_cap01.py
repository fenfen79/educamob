# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 8º Ano - Capítulo 01
Habilidade: EF08CI01
Objeto: Fontes e tipos de energia
Destino: content/fundamental-2/8-ano/ciencias/cap-01-fontes-tipos-energia/ebooks/ef08ci01-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Como a Física define formalmente a grandeza escalar denominada 'energia'?",
        [
            "A capacidade que um sistema físico possui de realizar trabalho mecânico ou de transferir calor.",
            "A quantidade de matéria homogênea sólida acumulada no interior de um recipiente hermético.",
            "A força magnética atrativa que atua exclusivamente sobre ligas de ferro e níquel na praia.",
            "O tempo em segundos necessário para que um raio de luz solar atravesse a atmosfera terrestre.",
            "A pressão hidrostática exercida pelo oxigênio líquido sobre o leito marinho abissal."
        ],
        "A",
        "Na física, a energia é conceituada como a capacidade de realizar trabalho (deslocar um corpo aplicando uma força) ou de transferir calor entre corpos com temperaturas distintas."
    ),
    (
        "Qual é a unidade padrão de mensuração de energia adotada oficialmente pelo Sistema Internacional de Unidades (SI)?",
        [
            "O Joule (J).",
            "O Quilômetro (km).",
            "O Volt por metro (V/m).",
            "O Grau Celsius (°C).",
            "O Pascal por segundo (Pa/s)."
        ],
        "A",
        "A unidade padrão de energia e trabalho no SI é o Joule (J), definido como o trabalho realizado por uma força de 1 Newton ao longo de um deslocamento de 1 metro na direção da força."
    ),
    (
        "O que estabelece o Princípio da Conservação da Energia (Primeira Lei da Termodinâmica)?",
        [
            "A energia não pode ser criada nem destruída, apenas transformada de uma modalidade em outra ou transferida entre sistemas.",
            "A energia pode ser fabricada do nada caso se utilize um ímã de neodímio em rotação perpétua.",
            "A quantidade total de energia do universo diminui pela metade a cada cem anos solares.",
            "A energia desaparece definitivamente sempre que um corpo para de se mover por atrito com o ar.",
            "A energia mecânica converte-se em matéria cósmica fria nos polos da Terra durante a noite."
        ],
        "A",
        "O Princípio da Conservação da Energia dita que em um sistema termodinamicamente isolado, a energia total é constante: ela não surge do nada nem é aniquilada, apenas muda de forma."
    ),
    (
        "Qual modalidade de energia está associada diretamente ao estado de movimento de um corpo dotado de massa?",
        [
            "Energia cinética.",
            "Energia potencial gravitacional.",
            "Energia química endotérmica.",
            "Energia nuclear de fissão.",
            "Energia potencial elástica comprimida."
        ],
        "A",
        "A energia cinética é a energia que um corpo adquire em virtude de sua velocidade, calculada classicamente por Ec = (m·v²)/2."
    ),
    (
        "Uma pedra de 5 kg posicionada imóvel no topo de uma colina a 50 metros de altura armazena qual modalidade primária de energia mecânica?",
        [
            "Energia potencial gravitacional.",
            "Energia cinética pura de rotação.",
            "Energia sonora de alta frequência.",
            "Energia radiante visível.",
            "Energia térmica dissipativa."
        ],
        "A",
        "A energia potencial gravitacional decorre da posição relativa de um corpo em um campo gravitacional, expressa por Ep = m·g·h em relação a um referencial no solo."
    ),
    (
        "A energia acumulada nas ligações químicas covalentes e iônicas entre átomos em moléculas de combustíveis e alimentos é classificada como:",
        [
            "Energia química.",
            "Energia magnética estática.",
            "Energia nuclear de fusão.",
            "Energia cinética linear.",
            "Energia mecânica pura."
        ],
        "A",
        "A energia química é uma forma de energia potencial armazenada nos elétrons de valência das ligações químicas de compostos como glicose, etanol, gasolina e gás metano, liberada em reações de combustão ou metabolismo."
    ),
    (
        "Qual é a forma de energia associada ao movimento microscópico aleatório e vibracional de átomos e moléculas no interior de uma substância?",
        [
            "Energia térmica (calor em trânsito).",
            "Energia gravitacional cósmica.",
            "Energia luminosa fotônica pura.",
            "Energia elástica de molas.",
            "Energia sonora ultrassônica."
        ],
        "A",
        "A energia térmica representa a energia cinética microscópica interna dos constituintes da matéria; quanto maior a temperatura de um corpo, maior a agitação térmica de suas moléculas."
    ),
    (
        "O que distingue fundamentalmente uma fonte de energia 'renovável' de uma fonte 'não renovável'?",
        [
            "As fontes renováveis regeneram-se naturalmente em escala de tempo humana, enquanto as não renováveis esgotam-se com o uso e demandam milhões de anos geológicos para se formarem.",
            "As renováveis são todas artificiais criadas em laboratório e as não renováveis existem prontas na natureza.",
            "As fontes não renováveis geram energia elétrica sem nenhum tipo de resíduo ou custo financeiro.",
            "As renováveis funcionam apenas durante a noite e as não renováveis dependem exclusivamente da luz solar.",
            "Fontes renováveis não realizam trabalho mecânico e servem apenas para aquecer a água do mar."
        ],
        "A",
        "Recursos energéticos renováveis (como sol, vento, água corrente e biomassa) são reabastecidos por ciclos biogeoquímicos contínuos na escala de tempo humana; já os não renováveis (petróleo, carvão mineral, gás natural e urânio) possuem reservas finitas na crosta."
    ),
    (
        "Qual das seguintes opções apresenta exclusivamente fontes de energia primárias classificadas como renováveis?",
        [
            "Energia solar, energia eólica e biomassa de cana-de-açúcar.",
            "Petróleo bruto, gás natural fóssil e carvão mineral de hulha.",
            "Energia nuclear de urânio, óleo diesel e gasolina de aviação.",
            "Carvão de turfa, xisto betuminoso e gás liquefeito de petróleo.",
            "Gás metano fóssil, óleo combustível pesado e coque metalúrgico."
        ],
        "A",
        "Radiação solar, ventos atmosféricos (eólica) e biomassa vegetal cultivada renovam-se continuamente através dos ciclos da biosfera, constituindo fontes renováveis clássicas."
    ),
    (
        "Como se formaram ao longo de centenas de milhões de anos os depósitos geológicos de petróleo bruto e gás natural que a humanidade extrai na atualidade?",
        [
            "Pelo soterramento e decomposição anaeróbia de fitoplâncton e matéria orgânica marinha sob elevadas pressões e temperaturas em bacias sedimentares.",
            "Pela solidificação de magma basáltico vulcânico ejetado do manto no leito oceânico durante tempestades solares.",
            "Pela condensação direta do vapor de água das nuvens que penetrou nas fissuras das rochas graníticas.",
            "Pelo acúmulo de poeiras cósmicas ricas em ferro caídas de meteoritos interplanetários no início da Terra.",
            "Pela reação química espontânea entre a água salgada do mar e as raízes das árvores manguezais costeiras."
        ],
        "A",
        "O petróleo e o gás fóssil originaram-se da deposição de micro-organismos aquáticos em bacias anóxicas, soterrados por sedimentos e transformados termicamente em querogênio e hidrocarbonetos ao longo de milhões de anos geológicos."
    ),
    (
        "Qual forma de energia mecânica potencial encontra-se armazenada no interior de uma mola de aço comprimida ou de um elástico esticado?",
        [
            "Energia potencial elástica.",
            "Energia nuclear de desintegração gama.",
            "Energia magnética toroidal estática.",
            "Energia radiante luminosa ultravioleta.",
            "Energia térmica latente de fusão mineral."
        ],
        "A",
        "A energia potencial elástica resulta da deformação reversível de um corpo sujeito a forças restauradoras internas de acordo com a Lei de Hooke, expressa pela fórmula Ep = (k·x²)/2."
    ),
    (
        "Qual é a diferença conceitual entre 'Matriz Energética' e 'Matriz Elétrica'?",
        [
            "A matriz energética contempla todas as fontes de energia para todas as finalidades humanas, enquanto a matriz elétrica é o subconjunto de fontes utilizado estritamente para a geração de energia elétrica.",
            "A matriz elétrica inclui o petróleo dos caminhões e a energética calcula apenas as baterias de relógio de pulso.",
            "Ambas são expressões perfeitamente idênticas que medem apenas a quantidade de chuveiros elétricos ligados.",
            "A matriz energética existe apenas no Brasil e a matriz elétrica é utilizada com exclusividade na Europa.",
            "A matriz elétrica mede a temperatura dos fios de cobre e a energética calcula o peso do carvão mineral."
        ],
        "A",
        "A matriz elétrica é uma fração específica da matriz energética global; por exemplo, queimar óleo diesel no motor de um caminhão faz parte da matriz energética, mas não da matriz elétrica."
    ),
    (
        "Por que a matriz elétrica brasileira é internacionalmente reconhecida como uma das mais limpas e renováveis do mundo?",
        [
            "Porque mais de 80% da eletricidade gerada no Brasil provém de fontes renováveis, com destaque maciço para a hidreletricidade, complementada por biomassa, eólica e solar.",
            "Porque o Brasil baniu por lei internacional o uso de qualquer motor elétrico em fábricas e residências.",
            "Porque 100% da eletricidade do país é gerada por usinas nucleares submarinas localizadas no Rio Amazonas.",
            "Porque o país não utiliza postes nem fios de cobre, transmitindo eletricidade por ondas sonoras inaudíveis.",
            "Porque os brasileiros consomem exclusivamente energia de pilhas alcalinas descartáveis recicláveis."
        ],
        "A",
        "Enquanto a média mundial de geração elétrica renovável gira em torno de 28% a 30%, o Brasil gera rotineiramente mais de 80% a 85% de sua eletricidade a partir de fontes limpas e renováveis (hidrelétricas, parques eólicos, solares e biomassa de cana)."
    ),
    (
        "Qual é a principal fonte de geração elétrica na matriz mundial contemporânea, sendo uma das maiores emissoras globais de gases de efeito estufa?",
        [
            "O carvão mineral queimado em usinas termelétricas convencionais.",
            "A energia maremotriz captada nos litorais congelados da Groenlândia.",
            "A luz solar captada por painéis fotovoltaicos flexíveis em desertos.",
            "A energia geotérmica extraída de caldeiras de vulcões ativos da Islândia.",
            "A lenha de árvores frutíferas cultivadas em estufas agrícolas fechadas."
        ],
        "A",
        "No mundo, o carvão mineral ainda é responsável por mais de 35% de toda a geração de eletricidade global (com peso maciço na China, Índia e outros países), sendo o maior emissor de CO₂ por quilowatt-hora gerado."
    ),
    (
        "Em uma usina hidrelétrica, qual é a sequência física fundamental de transformação de energia que culmina na geração de eletricidade?",
        [
            "Energia potencial gravitacional da água represada → Energia cinética da água em escoamento → Energia mecânica de rotação da turbina → Energia elétrica no gerador eletromagnético.",
            "Energia nuclear de fusão de hidrogênio → Energia luminosa estroboscópica → Energia elétrica na fiação.",
            "Energia química da água salgada → Energia térmica de combustão da areia → Energia elétrica pura.",
            "Energia elástica de molas de ferro → Energia acústica audível de cachoeiras → Energia elétrica no transformador.",
            "Energia radiante solar direta → Energia estática de relâmpagos → Energia elétrica nas tomadas residenciais."
        ],
        "A",
        "A água represada em grande altitude possui energia potencial gravitacional (Ep); ao descer pelos dutos forçados, acelera ganhando energia cinética (Ec), que gira as pás da turbina (energia mecânica), acionando o rotor do gerador eletromagnético para produzir eletricidade por indução de Faraday."
    ),
    (
        "Como a energia solar fotovoltaica converte diretamente a radiação eletromagnética do Sol em eletricidade utilizável?",
        [
            "Por meio do Efeito Fotovoltaico, no qual fótons de luz atingem materiais semicondutores (como o silício), liberando elétrons e criando uma corrente elétrica contínua.",
            "Pela queima direta da luz solar que ferve a água interna dos painéis gerando vapor sob altíssima pressão.",
            "Pela atração gravitacional que o Sol exerce sobre os elétrons de cobre puxando-os pelos cabos até as baterias.",
            "Pela transformação do silício sólido em oxigênio líquido que escorre por canaletas plásticas transparentes.",
            "Pela reflexão de espelhos que direcionam raios de calor para queimar pedras de carvão no telhado das casas."
        ],
        "A",
        "O efeito fotovoltaico ocorre quando a energia dos fótons incidentes supera a banda proibida (bandgap) do semicondutor dopado de silício, promovendo elétrons para a banda de condução e gerando diferença de potencial e corrente elétrica."
    ),
    (
        "Qual recurso natural renovável é captado pelos aerogeradores em parques eólicos para a produção de energia elétrica?",
        [
            "A energia cinética das massas de ar atmosférico em movimento contínuo (ventos).",
            "A energia térmica emitida pelo solo quente das praias arenosas durante a madrugada.",
            "A energia potencial gravitacional de nuvens carregadas de chuva ácida pesada.",
            "A radiação infravermelha noturna refletida pelas penas de aves marinhas migratórias.",
            "O som dos trovões durante tempestades elétricas tropicais no litoral nordestino."
        ],
        "A",
        "As pás dos aerogeradores funcionam como aerofólios que extraem energia cinética dos ventos, convertendo-a em torque mecânico no eixo do gerador para produzir eletricidade."
    ),
    (
        "Qual subproduto agrícola da colheita e moagem da cana-de-açúcar é amplamente queimado em caldeiras termelétricas no Centro-Sul brasileiro para a cogeração de energia elétrica e vapor industrial?",
        [
            "O bagaço da cana-de-açúcar.",
            "A casca de amendoim torrado.",
            "O óleo de palma refinado puro.",
            "O caroço de açaí desidratado.",
            "A semente de girassol oleosa."
        ],
        "A",
        "O bagaço de cana é uma biomassa vegetal residual que, queimada em caldeiras de alta pressão nas usinas sucroalcooleiras, produz vapor para movimentar turbogeradores, gerando eletricidade limpa durante o período de safra (que coincide com a estiagem nos rios das hidrelétricas)."
    ),
    (
        "Qual é a matéria-prima mineral físsil mais utilizada como combustível primário no interior dos reatores nucleares comerciais em todo o mundo?",
        [
            "O Urânio (especialmente o isótopo Urânio-235).",
            "O Chumbo metálico puro.",
            "O Ouro de aluvião nativo.",
            "O Alumínio bauxítico refinado.",
            "O Silício monocristalino puro."
        ],
        "A",
        "Reatores nucleares de água pressurizada utilizam pastilhas de dióxido de urânio enriquecido no isótopo físsil U-235, cujos núcleos atômicos sofrem fissão nuclear controlada ao serem bombardeados por nêutrons térmicos, liberando colossal calor."
    ),
    (
        "No contexto da transição energética global contra as mudanças climáticas, o que significa descarbonizar a matriz energética?",
        [
            "Substituir gradualmente os combustíveis fósseis emissores de CO₂ por fontes limpas, renováveis e de baixas emissões de gases de efeito estufa.",
            "Remover manualmente todas as partículas de carvão das minas subterrâneas com água sanitária diluída.",
            "Proibir o consumo de alimentos que contenham moléculas de carbono na nutrição de animais domésticos.",
            "Pintar todos os carros, navios e aviões com tintas brancas refletoras que repelem a poluição urbana.",
            "Congelar as chaminés industriais com gelo polar para que a fumaça saia em estado sólido inerte."
        ],
        "A",
        "Descarbonizar a matriz consiste em migrar da dependência de combustíveis fósseis (carvão, petróleo e gás fóssil) para fontes renováveis e limpas (solar, eólica, biomassa sustentável, hidrelétrica e hidrogênio verde), reduzindo a emissão de carbono para frear o aquecimento global."
    )
]

questoes_intermediarias = [
    (
        "Um ciclista de 70 kg desce uma ladeira íngreme sem pedalar. No topo da ladeira, a sua energia potencial gravitacional em relação à base é de 14.000 Joules e sua velocidade é nula. Ao atingir a base da ladeira, um velocímetro marca que sua energia cinética real é de 11.200 Joules. Com base no Princípio da Conservação da Energia, como se explica a diferença de 2.800 Joules?",
        [
            "A fração de 2.800 Joules foi dissipada na forma de energia térmica e sonora por atrito mecânico das rodas com o asfalto e resistência aerodinâmica do ar.",
            "A energia de 2.800 Joules foi totalmente destruída no vácuo, violando as leis da termodinâmica clássica.",
            "Os 2.800 Joules converteram-se espontaneamente em ouro mineral no interior das câmaras de ar dos pneus.",
            "A gravidade da Terra perdeu força na descida, diminuindo a quantidade de energia total do universo.",
            "O ciclista absorveu essa energia na forma de glicose estocada em seu fígado por respiração celular."
        ],
        "A",
        "Em sistemas reais não conservativos, a energia mecânica total diminui porque parte do trabalho mecânico é realizado por forças dissipativas (atrito dos pneus, rolamentos e arrasto aerodinâmico), transformando energia mecânica útil em calor e ondas sonoras: Emec,inicial = Emec,final + Edissipada (14.000 J = 11.200 J + 2.800 J)."
    ),
    (
        "Considere as seguintes afirmativas sobre as formas de energia e sua conservação:\nI. A energia radiante emitida pelo Sol é gerada no seu núcleo por reações contínuas de fusão termonuclear de átomos de hidrogênio em hélio.\nII. Em uma lâmpada incandescente tradicional, a quase totalidade da energia elétrica é convertida em luz visível útil com menos de 5% de calor.\nIII. A energia potencial elástica armazenada em um arco esticado é transferida como energia cinética para a flecha ao ser disparada.\nEstá correto o que se afirma em:",
        [
            "I e III, apenas.",
            "I, II e III.",
            "II, apenas.",
            "II e III, apenas.",
            "Nenhuma das afirmativas."
        ],
        "A",
        "A afirmativa II está incorreta porque lâmpadas incandescentes são altamente ineficientes: mais de 90% a 95% da energia elétrica é dissipada como calor (efeito Joule) e menos de 5% a 10% vira luz visível. I e III são plenamente verdadeiras."
    ),
    (
        "O Brasil possui uma expressiva produção de etanol a partir do caldo fermentado da cana-de-açúcar. Sob a perspectiva do ciclo global do carbono, por que o etanol de cana é considerado um combustível de baixo impacto para o efeito estufa em comparação com a gasolina de petróleo?",
        [
            "Porque o CO₂ liberado na combustão do etanol nos motores foi previamente absorvido e fixado da atmosfera pelos canaviais durante o crescimento da planta por fotossíntese (ciclo fechado de carbono neutro).",
            "Porque a combustão do etanol produz apenas oxigênio puro e água doce destilada, sem qualquer traço de carbono.",
            "Porque os motores a álcool não realizam combustão química, funcionando por atração magnética das velas de ignição.",
            "Porque a cana-de-açúcar absorve nitrogênio mineral e destrói o gás carbônico do ar de forma definitiva.",
            "Porque o etanol congela a fumaça no escapamento impedindo que os gases alcancem a atmosfera."
        ],
        "A",
        "A queima de biocombustíveis integra o ciclo biológico de curto prazo do carbono: as emissões da combustão devolvem à atmosfera o carbono que a safra de cana havia retirado via fotossíntese nos meses anteriores (balanço neutro). A queima de derivados de petróleo, por outro lado, injeta carbono fóssil que estava soterrado há milhões de anos, elevando o teor de CO₂ atmosférico."
    ),
    (
        "O que distingue fundamentalmente a 'Fissão Nuclear' (utilizada nas usinas nucleares atuais como Angra 1 e 2) da 'Fusão Nuclear' (que ocorre no núcleo do Sol e em reatores experimentais como o ITER)?",
        [
            "A fissão quebra núcleos atômicos pesados instáveis (como urânio-235) em núcleos menores liberando nêutrons e energia; a fusão une núcleos atômicos leves (como isótopos de hidrogênio deutério e trítio) para formar núcleos mais pesados sob temperaturas extremas.",
            "A fissão ocorre em temperaturas de zero absoluto e a fusão necessita de nitrogênio líquido em estado sólido.",
            "A fissão produz carvão vegetal enriquecido e a fusão fabrica petróleo refinado no interior das turbinas.",
            "A fissão não gera nenhum tipo de radiação ionizante e a fusão explode espontaneamente em contato com a água doce.",
            "Ambas são reações químicas convencionais de transferência de elétrons na camada de valência dos átomos."
        ],
        "A",
        "Fissão nuclear é o processo de divisão de um núcleo pesado instável em fragmentos menores; fusão nuclear é a aglutinação termonuclear de dois núcleos atômicos leves para formar um núcleo mais pesado, liberando energia ordens de magnitude maior por unidade de massa sem geração de rejeitos actinídeos de longa meia-vida."
    ),
    (
        "Por que as usinas hidrelétricas com reservatórios de acumulação desempenham um papel estratégico indispensável de estabilidade para a rede elétrica integrada brasileira (Sistema Interligado Nacional - SIN)?",
        [
            "Porque seus reservatórios funcionam como gigantescas 'baterias hídricas gravitacionais' de despacho rápido, que compensam com agilidade a intermitência natural da geração eólica e solar em horários de pico.",
            "Porque elas produzem carvão mineral artificial que pode ser estocado para o abastecimento de caminhões de carga.",
            "Porque a água parada nas represas impede que a atmosfera sofra tempestades de granizo durante o inverno.",
            "Porque elas geram eletricidade apenas quando a luz solar incide perpendicularmente sobre a crista da barragem de concreto.",
            "Porque o concreto dos diques atrai campos gravitacionais lunares diminuindo o consumo de energia dos aparelhos elétricos."
        ],
        "A",
        "Ao contrário das usinas eólicas e solares fotovoltaicas (cuja geração depende da velocidade do vento ou do sol do momento - fontes intermitentes não despacháveis), as hidrelétricas com reservatórios podem abrir ou fechar comportas em minutos, modulando a potência instantânea para manter a frequência (60 Hz) e a estabilidade de todo o sistema elétrico nacional."
    ),
    (
        "Qual é o impacto ambiental e socioeconômico frequentemente associado à construção de megaprojetos hidrelétricos com grandes reservatórios em regiões de planície (como na Amazônia brasileira)?",
        [
            "O alagamento de extensas áreas de floresta nativa com perda de biodiversidade, emissões iniciais de metano (CH₄) por decomposição anaeróbia da vegetação submersa e deslocamento compulsório de comunidades ribeirinhas e indígenas.",
            "A transformação do clima regional em deserto árido com temperaturas congelantes abaixo de zero grau permanente.",
            "A contaminação da bacia fluvial por radiação nuclear de urânio enriquecido vazado das turbinas de ferro.",
            "A destruição definitiva da camada de ozônio na estratosfera equatorial por atrito mecânico das águas correntes.",
            "O aumento da salinidade da água doce até valores idênticos aos das águas do Mar Morto na Ásia."
        ],
        "A",
        "A inundação de grandes florestas tropicais provoca a morte e decomposição biológica da biomassa sob a lâmina d'água anóxica, liberando metano (potente gás de efeito estufa), além de interromper a conectividade biológica de peixes migratórios e provocar graves impactos sociais e territoriais sobre povos tradicionais."
    ),
    (
        "Como funciona a geração de energia 'geotérmica' e por que ela é economicamente muito vantajosa em países como a Islândia, Nova Zelândia e Itália, mas pouco viável no território continental brasileiro?",
        [
            "Ela aproveita o vapor e a água superaquecidos por câmaras magmáticas e gradientes térmicos anômalos rasos em bordas de placas tectônicas ativas; no Brasil, situado no centro estável de uma placa cratônica espessa, o gradiente térmico superficial é muito baixo para geração comercial direta de eletricidade.",
            "Ela congela as rochas da crosta com nitrogênio do ar; na Islândia o ar é frio e no Brasil o clima é tropical quente.",
            "Ela depende da queima de florestas boreais que não existem no relevo dos cerrados e caatingas do Brasil.",
            "Ela necessita de marés oceânicas de vinte metros de altura que não ocorrem na costa atlântica brasileira.",
            "A energia geotérmica só pode ser extraída onde o solo é formado por placas de gelo polar permanente."
        ],
        "A",
        "A energia geotérmica requer fontes térmicas mantélicas ou magmáticas muito próximas da superfície (comuns em zonas de contato de placas tectônicas e vulcanismo ativo, como na Islândia). No Brasil, por se situar no centro estável da Placa Sul-Americana com crosta antiga e fria, os aquíferos profundos atingem temperaturas amenas (aquíferos termais como Caldas Novas), adequadas ao turismo, mas insuficientes para turbinas a vapor de alta pressão."
    ),
    (
        "Em relação à 'Energia Maremotriz' (ou tidal energy), qual é o fenômeno astrofísico e geofísico primário que fornece o fluxo contínuo de energia captado pelas turbinas submersas nos estuários costeiros?",
        [
            "A atração gravitacional combinada da Lua e do Sol exercida sobre as massas líquidas oceânicas em rotação com a Terra, gerando a subida e descida periódica das marés.",
            "O calor geotérmico dos vulcões submarinos que evapora a água salgada gerando jatos de alta velocidade.",
            "A atração magnética exercida pelo núcleo de ferro da Terra sobre o sal dissolvido nas praias.",
            "A radiação cósmica de fundo emitida por galáxias distantes que movimenta as ondas do mar.",
            "A eletricidade estática acumulada pelo atrito das conchas marinhas com os grãos de quartzo da areia."
        ],
        "A",
        "A energia maremotriz aproveita o desnível e as correntes formadas pelas marés oceânicas, originadas pelas forças diferenciais de atração gravitacional que a Lua (principalmente) e o Sol exercem sobre os oceanos terrestres combinadas à rotação da Terra."
    ),
    (
        "A queima de combustíveis fósseis ricos em impurezas de enxofre (como o carvão mineral de baixa qualidade e o óleo combustível pesado) em usinas termelétricas industriais desprovidas de dessulfurizadores de gases é a principal causadora de qual fenômeno ambiental atmosférico regional?",
        [
            "A formação de Chuva Ácida por emissão de dióxido de enxofre (SO₂), que reage com a água do ar formando ácido sulfúrico (H₂SO₄).",
            "A destruição total da gravidade regional que faz os automóveis flutuarem no ar em direção ao espaço.",
            "A proliferação descontrolada de plantas carnívoras gigantes nas margens das rodovias asfaltadas.",
            "A conversão de todo o oxigênio troposférico em nitrogênio líquido congelado ao nível do solo.",
            "O congelamento instantâneo de rios e lagos tropicais devido à perda de energia térmica do ar."
        ],
        "A",
        "O enxofre presente no carvão e óleo queima formando SO₂ gasoso. Na atmosfera, esse gás oxida-se a SO₃ e reage com o vapor de água (H₂O), formando gotículas de ácido sulfúrico (H₂SO₄) que precipitam na chuva com pH inferior a 4,5, acidificando solos, rios, matando peixes e corroendo monumentos e estruturas metálicas."
    ),
    (
        "O que caracteriza o conceito de 'Cogeração de Energia' em instalações industriais modernas e por que ela representa um expressivo salto em eficiência termodinâmica?",
        [
            "A produção simultânea e integrada de duas formas úteis de energia (eletricidade e calor para processos industriais) a partir de uma única fonte de combustível primário, aproveitando calor que de outra forma seria desperdiçado.",
            "A utilização de dois combustíveis fósseis inflamáveis ao mesmo tempo para duplicar as emissões de fuligem preta.",
            "O consumo de eletricidade exclusivamente durante as noites de lua cheia para economizar a fiação da fábrica.",
            "A substituição de motores elétricos por escravos mecânicos de corda que giram manivelas de ferro puro.",
            "A duplicação automática das contas de energia elétrica enviadas mensalmente aos consumidores residenciais."
        ],
        "A",
        "Em usinas comuns, até 60% a 70% da energia do combustível dissipa-se como calor na atmosfera. Na cogeração (usada em indústrias químicas, sucroalcooleiras e têxteis), o calor do vapor que sai das turbinas elétricas é reaproveitado para cozinhar, secar ou aquecer os reatores da fábrica, elevando a eficiência térmica global de 35% para até 80% ou mais."
    ),
    (
        "Qual é a função básica do chamado 'Inversor Solar' em um sistema fotovoltaico conectado à rede elétrica convencional (sistema on-grid)?",
        [
            "Converter a corrente elétrica contínua (CC) gerada pelos módulos solares em corrente elétrica alternada (CA) compatível com os padrões da rede de distribuição pública e dos aparelhos elétricos.",
            "Girar os painéis solares para o lado oposto da Terra quando a noite escura tem início nos trópicos.",
            "Esfriar os telhados das casas jogando água gelada sobre a fiação de alta tensão dos transformadores.",
            "Multiplicar a quantidade de oxigênio presente na sala de estar por meio de descargas de ar comprimido.",
            "Filtrar a luz visível solar transformando os fótons solares em diamantes sintéticos industriais."
        ],
        "A",
        "Os módulos fotovoltaicos produzem corrente contínua (CC, fluxo unidirecional de cargas). Como os aparelhos domésticos e a rede elétrica operam em corrente alternada senoidal (CA, 60 Hz no Brasil), o inversor desempenha o papel vital de conversão eletrônica e sincronização de fase e tensão."
    ),
    (
        "Por que as chamadas usinas nucleares modernas de fissão são frequentemente consideradas por cientistas como uma peça importante no cardápio de mitigação das mudanças climáticas, a despeito das preocupações com o lixo radioativo e a segurança operacional?",
        [
            "Porque durante a sua operação normal de geração de eletricidade em regime de carga básica contínua, elas apresentam emissões praticamente nulas de gases de efeito estufa (como CO₂ e metano).",
            "Porque elas produzem combustível fóssil líquido que pode abastecer todos os veículos automotores do mundo.",
            "Porque a radiação do reator neutraliza instantaneamente a poluição do ar gerada por queimadas na Amazônia.",
            "Porque o concreto dos reatores é transparente e permite a passagem da luz solar para aquecer o solo noturno.",
            "Porque elas não necessitam de água fria para o resfriamento de seus condensadores secundários."
        ],
        "A",
        "A reação de fissão nuclear nos reatores nucleares não envolve combustão química; portanto, uma usina nuclear operando a plena potência gera grandes volumes de eletricidade constante (fator de capacidade acima de 90%) com pegada de carbono de ciclo de vida comparável à das usinas eólicas e solares."
    ),
    (
        "O que expressa a grandeza física 'Densidade Energética' de um combustível e por que os derivados de petróleo (como diesel e querosene de aviação) continuam sendo amplamente utilizados no setor de transportes pesados e aéreos?",
        [
            "Ela mede a quantidade de energia útil liberada por unidade de massa ou de volume de combustível; os derivados de petróleo possuem altíssima densidade energética, armazenando muita energia em pouco peso e espaço físico.",
            "Ela calcula o peso específico da água do mar utilizada para lavar o tanque dos caminhões após as viagens.",
            "Ela mede a quantidade de fumaça preta que sai pelo escapamento a cada dez segundos de aceleração.",
            "Ela determina a temperatura máxima com que o pneu de borracha encosta no asfalto quente da estrada.",
            "Ela indica que o petróleo é formado puramente por gases nobres que não queimam na presença de faíscas."
        ],
        "A",
        "A densidade energética da gasolina/diesel (~44 a 46 MJ/kg) é extraordinariamente superior à das melhores baterias eletroquímicas de íon de lítio contemporâneas (~0,9 a 1,0 MJ/kg). Por isso, para aeronaves comerciais e navios cargueiros que precisam percorrer milhares de quilômetros sem sobrepeso colossal, os combustíveis líquidos densos continuam sendo de difícil substituição a curto prazo."
    ),
    (
        "O hidrogênio é frequentemente apontado como o 'vetor energético do futuro'. Por que os físicos e químicos o classificam formalmente como um 'vetor de energia' e não como uma 'fonte primária de energia'?",
        [
            "Porque o hidrogênio molecular puro (H₂) não existe livre e acumulado em depósitos naturais acessíveis na Terra; ele precisa ser produzido artificialmente consumindo energia primária de outra fonte para ser sintetizado.",
            "Porque ele é um elemento químico imaginário que não possui prótons nem elétrons em sua eletrosfera atômica.",
            "Porque o hidrogênio só funciona em motores quando misturado com pedras de granito moídas a vapor.",
            "Porque ele não pode ser transportado por tubulações de metal devido ao seu peso molecular superior ao do chumbo.",
            "Porque o hidrogênio é um combustível que emite fumaça de enxofre tóxico quando queima na presença de oxigênio."
        ],
        "A",
        "Uma fonte primária é encontrada pronta na natureza (petróleo, vento, radiação solar). O hidrogênio (H₂) na Terra está quimicamente combinado na água (H₂O) e em hidrocarbonetos; para utilizá-lo, é obrigatório gastar energia prévia (por eletrólise ou reforma), atuando o H₂ como um acumulador/transportador (vetor) de energia, análogo a uma bateria recarregável."
    ),
    (
        "O que distingue o chamado 'Hidrogênio Verde' do 'Hidrogênio Cinza' e do 'Hidrogênio Azul' na taxonomia moderna da transição energética?",
        [
            "O Hidrogênio Verde é produzido por eletrólise da água utilizando exclusivamente eletricidade de fontes renováveis (solar, eólica), com zero emissões diretas de carbono; o Cinza provém da reforma a vapor do gás metano fóssil liberando CO₂; e o Azul utiliza gás fóssil, mas captura e estoca o carbono subterraneamente.",
            "O Hidrogênio Verde é extraído de folhas de alface fresca; o Cinza vem de cinzas vulcânicas; e o Azul da água do mar salgada.",
            "O Verde é utilizado apenas em aviões militares; o Cinza em fogões domésticos; e o Azul em usinas termelétricas a carvão.",
            "O Hidrogênio Verde é tóxico e radioativo; o Cinza é inflamável suave; e o Azul não pega fogo na presença de ar.",
            "A cor refere-se apenas ao corante plástico adicionado às garrafas de gás para identificar a marca do fabricante."
        ],
        "A",
        "A 'cor' do hidrogênio indica a pegada ecológica de sua produção: cinza (reforma de metano fóssil poluente), azul (reforma de metano fóssil com captura e sequestro de carbono - CCS) e verde (produzido por eletrólise da água usando eletricidade 100% renovável, sem qualquer emissão fóssil)."
    ),
    (
        "Na análise do ciclo termodinâmico de uma usina termelétrica convencional a carvão ou a gás fóssil, qual é a função primordial da 'Torre de Resfriamento' ou do condensador de água fria?",
        [
            "Condensar o vapor d'água que já realizou trabalho na turbina de volta ao estado líquido, estabelecendo a fonte fria necessária do ciclo termodinâmico para que a água possa ser bombeada de volta à caldeira.",
            "Armazenar a eletricidade excedente da usina antes de sua transmissão pelos postes das rodovias.",
            "Filtrar as cinzas do carvão transformando os resíduos minerais em açúcar cristalino doce.",
            "Aquecer a atmosfera das cidades vizinhas para evitar geadas durante as noites de primavera.",
            "Gerar relâmpagos artificiais que atraem a gravidade da Lua para acelerar as pás das turbinas."
        ],
        "A",
        "Pela Segunda Lei da Termodinâmica, nenhuma máquina térmica pode converter integralmente calor em trabalho mecânico; é indispensável rejeitar calor para uma fonte fria. O condensador/torre de resfriamento dissipa o calor residual do vapor despressurizado, transformando-o novamente em água líquida para ser reinjetada na caldeira em circuito fechado."
    ),
    (
        "Em relação à geração eólica no litoral do Nordeste brasileiro, qual característica meteorológica e física torna os ventos da região excepcionalmente atrativos para a produção energética global?",
        [
            "A atuação contínua dos ventos alísios com alta velocidade média unidirecional, baixa turbulência e alta constância de fluxo (fator de capacidade médio que ultrapassa 50% a 60% em vários parques).",
            "A ocorrência diária de furacões de categoria 5 que quebram as pás dos aerogeradores acelerando o sistema.",
            "A rotação inversa dos ventos que sopram do oceano diretamente para o centro da Terra a cada três horas.",
            "A ausência absoluta de oxigênio no ar costeiro que evita o enferrujamento das torres metálicas.",
            "A presença de correntes de ar polar congeladas que resfriam os geradores elétricos até zero absoluto."
        ],
        "A",
        "Os ventos alísios que sopram do Atlântico Tropical em direção à costa do Nordeste são estáveis, homogêneos e unidirecionais. O fator de capacidade dos parques eólicos nordestinos atinge frequentemente marcas entre 50% e 65%, enquanto a média global gira em torno de 25% a 35%, conferindo alta produtividade e baixo custo por MWh."
    ),
    (
        "Como a utilização de resíduos sólidos orgânicos urbanos em aterros sanitários e de efluentes da suinocultura pode ser aproveitada para a geração de energia renovável descentralizada?",
        [
            "Pela digestão anaeróbia bacteriana da matéria orgânica em biodigestores, produzindo biogás rico em metano (CH₄) que pode ser queimado em geradores elétricos ou purificado em biometano para substituir o gás fóssil.",
            "Pelo congelamento dos resíduos com ar polar transformando o lixo em blocos de gelo combustível inodoro.",
            "Pela secagem do chorume ao sol transformando os líquidos em gasolina de aviação sem necessidade de refino.",
            "Pela queima direta do lixo em praça pública gerando fumaça que move as hélices dos helicópteros de resgate.",
            "Pela dissolução de todo o plástico do aterro sanitário com água da torneira para produzir álcool etílico puro."
        ],
        "A",
        "Bactérias metanogênicas fermentam anaerobiamente esterco animal e lixo orgânico em biodigestores. O biogás resultante contém de 55% a 70% de metano (CH₄), que aciona motores geradores de eletricidade local, evita a liberação descontrolada de metano na atmosfera e ainda gera biofertilizante de alta qualidade."
    ),
    (
        "Por que as chamadas usinas hidrelétricas 'a fio d'água' (como Belo Monte no Rio Xingu e Santo Antônio no Rio Madeira) possuem impactos de alagamento territorial menores do que as usinas com grandes reservatórios, mas sofrem maior vulnerabilidade sazonal à estiagem dos rios?",
        [
            "Porque elas operam utilizando a vazão natural corrente do leito fluvial com reservatórios mínimos ou nulos, gerando máxima eletricidade nas cheias e despencando sua produção nas secas pela incapacidade de estocar água de um mês para outro.",
            "Porque suas barragens são feitas de plástico inflável que afunda no leito arenoso durante o verão.",
            "Porque elas produzem eletricidade exclusivamente durante as noites de tempestade fluvial intensa.",
            "Porque a água dos rios da Amazônia congela completamente no inverno interrompendo o giro das pás.",
            "Porque os peixes fluviais nadam contra as turbinas paralisando os motores elétricos durante a reprodução."
        ],
        "A",
        "Usinas a fio d'água não acumulam estoques plurimensais de água, minimizando a área de terra inundada; em contrapartida, tornam-se reféns diretas do regime pluviométrico hidrológico da bacia: quando a estiagem sazonal chega, a vazão do rio cai bruscamente e a usina gera apenas uma fração ínfima de sua capacidade instalada."
    ),
    (
        "O que estabelece a meta global de eficiência energética preconizada pelo Objetivo de Desenvolvimento Sustentável 7 (ODS 7) da Organização das Nações Unidas (ONU)?",
        [
            "Assegurar o acesso universal, confiável, moderno e a preços acessíveis à energia limpa para todas as pessoas, duplicando a taxa global de melhoria da eficiência energética e expandindo as renováveis.",
            "Proibir terminantemente o uso de qualquer lâmpada ou aparelho eletrodoméstico em residências de classe média.",
            "Obrigar todos os seres humanos a construírem usinas nucleares caseiras no quintal de suas residências.",
            "Substituir todos os meios de transporte ferroviários e rodoviários por carroças puxadas por cavalos rurais.",
            "Desligar a rede de energia elétrica mundial durante dez horas diárias para resfriar a estratosfera da Terra."
        ],
        "A",
        "O ODS 7 da Agenda 2030 da ONU visa universalizar o acesso a serviços de energia modernos e acessíveis, aumentar substancialmente a participação das energias renováveis na matriz global e dobrar a taxa global de melhoria da eficiência energética."
    )
]

questoes_dificeis = [
    (
        "Em um sistema de geração eólico-solar integrado a uma bateria industrial de íon de lítio de armazenamento de energia (BESS - Battery Energy Storage System), avalia-se o ciclo de carga e descarga para suprir uma carga crítica de 500 kW durante um blecaute na rede. O sistema BESS recebe 1.000 kWh de energia elétrica dos painéis solares para carregar sua capacidade total. Durante a descarga subsequente de 2 horas para suprir a carga, o sistema entrega 860 kWh de energia útil à rede local. Com base nos princípios da termodinâmica eletroquímica e balanço de potência, qual análise técnica quantifica a eficiência de ida e volta (Round-Trip Efficiency) e elucida o destino da energia não recuperada?",
        [
            "A eficiência Round-Trip do sistema é de 86% (860 kWh / 1.000 kWh), e a fração residual de 140 kWh (14%) foi irreversivelmente convertida em calor por perdas ôhmicas internas (Efeito Joule por resistência interna dos módulos e células), perdas de conversão eletrônica no inversor bidirecional e consumo de energia do sistema de gerenciamento térmico (HVAC/arrefecimento).",
            "A eficiência é de 100% porque a eletricidade não sofre perdas térmicas no interior de baterias químicas alcalinas.",
            "O sistema perdeu 500 kWh por fuga gravitacional de elétrons em direção ao polo magnético sul da Terra.",
            "A energia não entregue transformou-se espontaneamente em ouro mineral sólido dentro do eletrólito das baterias.",
            "A bateria consumiu toda a energia para resfriar o ambiente a zero absoluto, violando a Primeira Lei da Termodinâmica."
        ],
        "A",
        "Cálculo e interpretação da métrica de eficiência energética de ciclo completo (Round-Trip Efficiency: η = E_descarga / E_carga = 860/1.000 = 0,86 ou 86%).",
        "Identificação termodinâmica e física dos mecanismos dissipativos: a energia excedente (140 kWh) dissipa-se inevitavelmente sob a forma de calor devido à resistência ôhmica interna das células eletroquímicas (I²·R), sobrepotenciais de ativação e transporte de massa nos eletrodos, perdas de chaveamento de semicondutores nos conversores CA/CC e potência parasitária auxiliar dos sistemas de controle térmico ativo."
    ),
    (
        "Um engenheiro elétrico calcula a energia potencial gravitacional armazenada em um reservatório de usina hidrelétrica. O lago possui volume útil acumulado de V = 2,0 × 10⁹ m³ de água doce (densidade ρ = 1.000 kg/m³). O centro de gravidade do reservatório situa-se a uma queda líquida média de h = 120 metros acima das turbinas Francis. A usina opera com rendimento global mecânico-elétrico de 85% (η = 0,85). Adotando a aceleração da gravidade g = 9,8 m/s², qual é a energia elétrica total que essa usina é capaz de injetar no Sistema Interligado Nacional ao turbinar integralmente o volume útil armazenado?",
        [
            "Aproximadamente 1,999 × 10¹⁵ Joules (ou cerca de 555 GWh de eletricidade), demonstrando a colossal densidade de energia acumulada em grandes desníveis topográficos associados a massas hídricas colossais.",
            "Apenas 240 Joules, energia suficiente apenas para acender uma pequena lâmpada LED durante dez minutos.",
            "Exatamente 120.000 GWh, suprindo todo o consumo energético da humanidade durante cinquenta anos consecutivos.",
            "Zero Joules, pois a água doce parada não possui massa nem capacidade de realizar trabalho mecânico.",
            "Menos de 10 quilocalorias, sendo consumida integralmente pelo atrito da água com as pedras do fundo do rio."
        ],
        "A",
        "Cálculo estequiométrico e cinemático da energia mecânica potencial: Massa m = ρ·V = 1.000 kg/m³ × 2,0 × 10⁹ m³ = 2,0 × 10¹² kg; Energia bruta Ep = m·g·h = 2,0 × 10¹² kg × 9,8 m/s² × 120 m = 2,352 × 10¹⁵ J.",
        "Aplicação do rendimento eletromecânico real: E_elétrica = η × Ep = 0,85 × 2,352 × 10¹⁵ J = 1,9992 × 10¹⁵ J; convertendo para GWh (1 GWh = 3,6 × 10¹² J): E = 1,9992 × 10¹⁵ / (3,6 × 10¹²) ≈ 555,3 GWh, confirmando a magnitude do reservatório como acumulador eletromecânico estratégico."
    ),
    (
        "Em estudos termodinâmicos comparativos de ciclos de potência, o Ciclo Combinado a Gás Natural (CCGT - Combined Cycle Gas Turbine) atinge eficiências térmicas líquidas superiores a 60% a 62%, enquanto usinas termelétricas a carvão mineral operando em ciclo Rankine subcrítico convencional raramente superam 33% a 35%. Qual fundamentação da Segunda Lei da Termodinâmica e da integração de ciclos explica a superioridade de rendimento do Ciclo Combinado?",
        [
            "O ciclo integrado acopla um ciclo Brayton superior operando a altíssima temperatura de combustão (>1.300°C) com um ciclo Rankine inferior a vapor que reaproveita o calor entálpico residual dos gases de exaustão da turbina a gás, dilatando a diferença de temperatura global entre a fonte quente e a fonte fria no Teorema de Carnot.",
            "O ciclo combinado queima carvão e gelo seco ao mesmo tempo diminuindo a entropia do universo a zero.",
            "A turbina a gás funciona sem atrito mecânico porque os gases giram no vácuo atômico da câmara magnética.",
            "O ciclo Rankine inferior absorve calor dos relâmpagos noturnos dispensando qualquer queima de combustível.",
            "A eficiência superior decorre do fato de o gás natural ser um elemento sintético que viola a Primeira Lei da Termodinâmica."
        ],
        "A",
        "Aplicação direta do Teorema de Carnot para rendimento térmico máximo teórico (η_max = 1 - T_fria / T_quente): a elevação da temperatura de admissão na turbina a gás (ciclo Brayton) maximiza T_quente inicial.",
        "Integração em cascata entálpica: os gases de escape da turbina a gás saem a cerca de 550°C a 600°C; em vez de serem jogados na atmosfera, entram em uma Caldeira de Recuperação de Calor a Vapor (HRSG), gerando vapor de alta pressão que aciona uma segunda turbina (ciclo Rankine), convertendo calor residual em trabalho mecânico adicional sem queimar uma única molécula a mais de combustível."
    ),
    (
        "Considere as curvas de potência instantânea de uma microrrede isolada híbrida em uma comunidade ribeirinha na Amazônia, equipada com geração solar fotovoltaica, banco de baterias e um grupo gerador a diesel de apoio. Ao meio-dia ensolarado, a geração solar supera a demanda da vila em 40 kW. Às 21h, a demanda atinge o pico de 60 kW com radiação solar nula. Qual estratégia de gerenciamento e despacho do Sistema de Gestão de Energia (EMS) maximiza a sustentabilidade econômica e minimiza as emissões de carbono?",
        [
            "Armazenar os 40 kW excedentes do meio-dia no banco de baterias até a carga plena; no pico noturno, descarregar as baterias até o limite seguro de profundidade de descarga (DoD), acionando o gerador a diesel apenas no ponto ótimo de carga térmica do motor para cobrir a demanda residual e recarregar a margem de reserva.",
            "Desligar imediatamente os painéis solares ao meio-dia para evitar que o excesso de eletricidade queime as linhas de transmissão da vila.",
            "Manter o gerador a diesel funcionando em carga máxima de 100% durante 24 horas consecutivas jogando a energia solar excedente no rio.",
            "Descarregar as baterias até zero absoluto ao meio-dia para permitir que os elétrons solares descansem antes da noite.",
            "Substituir os fios de cobre da comunidade por cordas de algodão cru que absorvem o excesso de voltagem gerado pelos painéis."
        ],
        "A",
        "Análise operacional de sistemas híbridos com controle inteligente de carga (Energy Management System - EMS): o objetivo econômico e ambiental primário é minimizar o consumo específico de diesel (litros/kWh) e evitar que o gerador opere em regimes de baixa carga (<30-40%), onde a queima é incompleta e o desgaste mecânico é severo.",
        "Maximização da penetração renovável: o armazenamento do excedente solar diurno associado à modulação da bateria durante o pico noturno otimiza o ciclo de vida do acumulador (respeitando o State of Charge - SoC e a Profundidade de Descarga - DoD), reduzindo as horas de operação e o custo com combustível fóssil transportado por via fluvial."
    ),
    (
        "O conceito de 'Retorno de Energia sobre o Investimento' (EROI ou EROEI - Energy Return on Energy Invested) quantifica a razão entre a quantidade de energia útil entregue por um determinado processo de extração energética e a quantidade de energia consumida para construir, operar e descomissionar essa infraestrutura ao longo de sua vida útil (EROEI = E_entregue / E_investida). O petróleo convencional de poços jorrantes na década de 1930 apresentava EROEI superior a 100:1. Na atualidade, poços de águas ultraprofundas e areias betuminosas apresentam EROEI na faixa de 5:1 a 15:1. Qual dedução termodinâmica e socioeconômica decorre da queda histórica dessa razão?",
        [
            "Uma fração progressivamente maior da energia total produzida pela sociedade precisa ser reinvestida na própria cadeia de extração e refino de combustíveis fósseis cada vez mais difíceis e complexos, reduzindo a energia líquida disponível para sustentar os demais setores da economia humana.",
            "A queda do EROEI indica que os poços de petróleo estão se tornando mais fáceis de perfurar exigindo menos maquinário e aço.",
            "O decréscimo do EROEI prova que o petróleo está sendo produzido em laboratório a partir da luz da Lua com custo energético nulo.",
            "O valor de 5:1 significa que cada barril de petróleo gera cinco vezes mais energia do que a massa do Sol.",
            "A métrica de EROEI não possui fundamentação física, sendo uma taxa de juros bancária cobrada por cartões de crédito."
        ],
        "A",
        "Compreensão analítica do conceito de EROEI como indicador biofísico de produtividade energética líquida (Net Energy): quanto menor o EROEI, maior a proporção da matriz energética devorada pelo próprio setor de suprimento de energia para manter a produção.",
        "Implicação na transição energética: fontes com EROEI inferior a determinado limiar crítico (tipicamente em torno de 5:1 a 8:1) são insuficientes para sustentar a complexidade de civilizações industriais modernas com saúde, educação e transporte, exigindo que a transição para renováveis priorize tecnologias com balanço energético líquido robusto e sustentável."
    ),
    (
        "Em um reator nuclear de potência de água pressurizada (PWR), o moderador de nêutrons desempenha um papel físico crítico para a manutenção da reação em cadeia controlada. Por que a água leve (H₂O) comum atua simultaneamente como refrigerante do núcleo e como moderador, e por que a moderação é necessária para sustentar a fissão do Urânio-235?",
        [
            "Os nêutrons liberados na fissão nascem com alta energia cinética (nêutrons rápidos, ~2 MeV); colisões elásticas com os núcleos de hidrogênio da água reduzem sua velocidade para níveis de energia térmica (~0,025 eV), aumentando drasticamente a probabilidade quântica (seção de choque de fissão) de serem capturados por novos núcleos de U-235.",
            "O moderador serve para acelerar os nêutrons até a velocidade da luz para que eles atravessem as paredes de concreto do reator.",
            "A água leve absorve todos os nêutrons transformando o urânio radioativo em barras de chumbo mineral inerte em segundos.",
            "A função da água é congelar o urânio impedindo qualquer transferência de calor para o gerador de vapor da usina.",
            "A moderação serve exclusivamente para impedir que a água salgada do mar entre em contato com o ar da atmosfera."
        ],
        "A",
        "Fundamentação da física quântica e nuclear de reatores: a seção de choque de fissão induzida por nêutrons no U-235 é inversamente proporcional à velocidade do nêutron incidente (Lei 1/v).",
        "Mecânica das colisões: nêutrons de fissão rápida possuem baixa probabilidade de deflagrar novas fissões antes de escaparem ou serem capturados parasitariamente pelo U-238. Como a massa do próton do núcleo de hidrogênio (H) é praticamente idêntica à massa do nêutron, a colisão elástica frontal transfere a fração máxima de momento linear e energia cinética (análogo a duas bolas de bilhar de massas iguais), termalizando o nêutron com extrema eficácia."
    ),
    (
        "A Equação de Betz, deduzida pelo físico alemão Albert Betz em 1919 com base nas leis de conservação de massa e momento linear em fluidos em movimento, estabelece o limite teórico superior absoluto de aproveitamento da energia cinética do vento por um rotor eólico. Qual é o valor numérico desse Limite de Betz e por que é fisicamente impossível que um aerogerador com lâminas convencionais atinja 100% de eficiência?",
        [
            "O Limite de Betz é de 16/27 (aproximadamente 59,3%); é impossível extrair 100% da energia cinética porque o ar precisa reter uma fração de velocidade residual para desocupar o espaço à jusante do rotor, caso contrário o ar pararia completamente logo atrás das pás (velocidade zero), bloqueando mecanicamente a passagem de novos fluxos de ar através do aerogerador.",
            "O limite é de 99,9%, e os aerogeradores modernos só não o atingem por causa do atrito do vento com as penas dos pássaros.",
            "O Limite de Betz é de 10%, pois o vento é uma onda eletromagnética invisível que não possui massa nem energia mecânica.",
            "O valor é igual a 100%, mas as empresas petrolíferas instalam freios magnéticos nas turbinas para evitar a geração excessiva.",
            "A equação de Betz foi revogada pela física quântica demonstrando que turbinas podem produzir energia perpétua sem vento."
        ],
        "A",
        "Demonstração aerodinâmica e mecânica dos fluidos: a taxa de massa de ar que atravessa o disco atuador depende da velocidade média entre a montante (v₁) e a jusante (v₂).",
        "Interpretação do Teorema de Betz: a máxima potência útil extraída ocorre exatamente quando a velocidade do ar após o rotor é desacelerada para um terço da velocidade incidente (v₂ = v₁ / 3). Nesse ponto ótimo, o coeficiente de potência atinge C_p = 16/27 ≈ 0,593. Rotores eólicos comerciais operam com coeficientes reais entre 40% e 50%, aproximando-se da barreira teórica inultrapassável de Betz."
    ),
    (
        "A combustão completa de 1 mol de gás metano (CH₄ + 2 O₂ → CO₂ + 2 H₂O) libera uma entalpia de combustão de aproximadamente ΔH = -890 kJ/mol. Sabendo que a massa molar do CH₄ é de 16 g/mol, qual é o 'Poder Calorífico Superior' (PCS) aproximado desse combustível em termos de densidade de energia por massa (em MJ/kg)?",
        [
            "Aproximadamente 55,6 MJ/kg (890 kJ / 0,016 kg ≈ 55.625 kJ/kg = 55,6 MJ/kg), conferindo ao gás natural uma das maiores densidades energéticas gravimétricas entre todos os combustíveis de hidrocarbonetos.",
            "Apenas 0,89 MJ/kg, tornando o gás metano menos energético do que a serragem de madeira úmida.",
            "Cerca de 890.000 MJ/kg, energia equivalente à explosão de dez bombas termonucleares de hidrogênio puro.",
            "Exatamente zero MJ/kg, pois o metano não reage com o oxigênio diatômico na presença de faíscas ou calor.",
            "Menos de 1 Joule por tonelada de gás, exigindo o transporte em caminhões de chumbo pressurizados."
        ],
        "A",
        "Cálculo estequiométrico e termoquímico da densidade gravimétrica de energia: Poder Calorífico = |ΔH| / Massa Molar = (890.000 J/mol) / (0,016 kg/mol) = 55.625.000 J/kg ≈ 55,6 MJ/kg.",
        "Comparação analítica de combustíveis: a alta proporção atômica H/C (4:1) do metano faz com que sua densidade de energia por massa supere a da gasolina (~44 MJ/kg), do diesel (~43 MJ/kg) e do carvão mineral (~25-30 MJ/kg), resultando na menor taxa de emissão de CO₂ por unidade de calor liberado entre os combustíveis fósseis."
    ),
    (
        "Na análise de ciclo de vida (LCA - Life Cycle Assessment) de painéis solares fotovoltaicos de silício cristalino, o conceito de 'Tempo de Retorno Energético' (Energy Payback Time - EPBT) mensura o tempo de operação necessário para que o painel gere uma quantidade de eletricidade equivalente a toda a energia consumida em sua cadeia de fabricação (mineração de quartzo, purificação do silício grau solar a 1.400°C, corte de wafers, montagem de módulos e transporte). Em regiões com alta irradiação solar como o Nordeste brasileiro, qual é a faixa típica de EPBT para módulos de silício contemporâneos com vida útil de 25 a 30 anos?",
        [
            "Entre 1,0 e 1,5 ano de geração, o que significa que durante os mais de 24 a 28 anos restantes de sua vida operacional o painel produz eletricidade limpa líquida e sustentável com balanço altamente positivo.",
            "Mais de 50 anos, comprovando que o painel solar consome mais energia para ser fabricado do que é capaz de gerar na vida inteira.",
            "Exatamente dez segundos de luz solar em dias de verão escaldante sem nuvens na praia.",
            "Cerca de duzentos anos, inviabilizando a energia solar como alternativa científica ecológica séria.",
            "O EPBT é zero porque o silício é um vegetal cultivado na terra que cresce sem gasto de energia elétrica."
        ],
        "A",
        "Compreensão analítica da métrica de Energy Payback Time (EPBT): o refino do silício metalúrgico para silício policristalino e monocristalino puro pelo processo Siemens é intensivo em eletricidade térmica.",
        "Avaliação do saldo ecológico: mesmo com a alta intensidade energética de fabricação, os ganhos de eficiência dos módulos fotovoltaicos e as linhas de produção automatizadas reduziram o EPBT para cerca de 12 a 18 meses sob o regime de irradiação solar brasileiro (>1.800 a 2.200 kWh/m²/ano). Assim, o painel devolve a energia investida de 15 a 20 vezes ao longo de suas três décadas de operação garantida."
    ),
    (
        "O fenômeno da 'Curva da Pato' (Duck Curve), identificado originalmente pelo operador do sistema elétrico da Califórnia (CAISO) e cada vez mais evidente em sistemas com alta penetração de energia solar fotovoltaica (inclusive no Brasil), expressa um desafio operacional grave para o operador da rede. Como se caracteriza o comportamento da Curva da Pato e qual risco ele impõe à estabilidade do sistema de potência?",
        [
            "Durante as horas ensolaradas do meio-dia, a maciça geração fotovoltaica distribuída derruba a demanda líquida atendida pelas usinas despacháveis convencionais (a 'barriga do pato'); ao entardecer, quando a geração solar colapsa rapidamente no mesmo momento em que o consumo residencial explode (o 'pescoço do pato'), a rede exige uma rampa ascendente de geração ultrarrápida que pode desestabilizar o sistema se não houver térmicas flexíveis, hidrelétricas ou baterias suficientes.",
            "A curva refere-se à rota de migração de patos selvagens que colidem contra as torres de transmissão de alta tensão.",
            "Ela retrata a queda instantânea da velocidade da luz solar devido ao peso do oxigênio nos meses de inverno.",
            "A curva demonstra que a energia solar deixa de funcionar quando o valor financeiro da tarifa é reajustado.",
            "O fenômeno ocorre porque as placas solares atraem aves aquáticas que cobrem os módulos com dejetos espessos."
        ],
        "A",
        "Caracterização da demanda líquida (Carga total - Geração solar não despachável): no meio-dia ensolarado, a geração distribuída e centralizada supre a maior parte da carga, gerando riscos de sobregeração (overgeneration), redução excessiva de despacho de usinas de base e necessidade de corte (curtailment) de renováveis.",
        "Análise do pescoço do pato (rampa de fim de tarde): entre 17h e 19h, a geração solar desce verticalmente a zero enquanto os consumidores ligam chuveiros, iluminação e climatizadores. A necessidade de despachar dezenas de gigawatts em menos de 60 a 90 minutos impõe estresse operacional extremo aos geradores hidrelétricos e termelétricos convencionais, evidenciando a urgência de armazenamento de energia (baterias, usinas reversíveis e resposta da demanda)."
    ),
    (
        "Em um projeto de cogeração termelétrica em usina sucroalcooleira, o bagaço de cana com teor de umidade de 50% é alimentado em uma caldeira aquatubular operando a 65 bar e 480°C. A biomassa úmida possui Poder Calorífico Inferior (PCI) de 7.500 kJ/kg, enquanto o bagaço seco a 0% de umidade atinge PCI de 18.000 kJ/kg. Qual processo físico-químico fundamental explica a drástica penalidade de rendimento térmico provocada pela umidade no combustível?",
        [
            "Uma fração expressiva da energia liberada na combustão é consumida como calor latente de vaporização da água líquida presente nos tecidos vegetais (cerca de 2.260 kJ por quilo de água evaporada), calor que sai pela chaminé na forma de vapor d'água superaquecido sem ser aproveitado para gerar vapor de alta pressão para as turbinas.",
            "A água da umidade funde o ferro das paredes da caldeira transformando as tubulações em vidro líquido.",
            "A umidade atrai campos eletrostáticos do ar que extinguem as chamas por sucção pneumática de nêutrons.",
            "O bagaço úmido entra em combustão nuclear liberando radiação gama que esfria as serpentinas de vapor.",
            "A presença de água impede o oxigênio de entrar em contato com os elétrons de valência do carbono molecular."
        ],
        "A",
        "Aplicação da distinção termodinâmica entre Poder Calorífico Superior (PCS) e Poder Calorífico Inferior (PCI): a diferença reside precisamente no calor latente de condensação/vaporização da água (ΔH_vap ≈ 2.260 kJ/kg a 100°C).",
        "Análise do balanço térmico de caldeiras: na biomassa com 50% de umidade, metade do peso que entra na fornalha é água pura. Cada quilo de água requer calor sensível para atingir a ebulição e calor latente de mudança de fase, roubando energia útil que deveria superaquecer o vapor de acionamento das turbinas e aumentando o volume e a velocidade dos gases de exaustão na chaminé."
    ),
    (
        "A tecnologia de 'Usinas Hidrelétricas Reversíveis' (Pumped-Storage Hydropower - PSH) representa atualmente mais de 90% de toda a capacidade global de armazenamento de energia em larga escala na rede elétrica. Como funciona o ciclo operacional de uma usina reversível e qual é a sua lógica econômica em mercados elétricos com tarifas diferenciadas por horário?",
        [
            "Nos períodos de baixa demanda e sobra de eletricidade barata na rede (madrugada ou meio-dia com excesso de solar/eólica), as turbinas funcionam em modo de bomba acionadas por motores elétricos, bombeando água de um reservatório inferior para um reservatório superior; nos horários de pico e alta demanda com energia cara, a água desce do reservatório superior acionando as turbinas Francis reversíveis para gerar eletricidade valiosa de alta potência.",
            "A usina bombeia petróleo cru do fundo do mar para o topo das serras para abastecer aviões supersônicos.",
            "Ela faz a água do rio girar no sentido anti-horário para diminuir o atrito dos peixes durante a piracema.",
            "A usina funciona sem necessidade de água doce, operando exclusivamente com ar comprimido aquecido pelo Sol.",
            "Ela utiliza a gravidade da Lua para erguer a água até a estratosfera sem consumo de qualquer eletricidade."
        ],
        "A",
        "Mecanismo termodinâmico e hidrostático de acumulação: a usina reversível converte energia elétrica exógena em energia potencial gravitacional (bombeamento ascendente) e a reconverte em eletricidade útil quando demandada (geração descendente turbinada), operando com rendimento de ciclo fechado entre 70% e 80%.",
        "Arbitragem de preço e flexibilidade do sistema: o sistema absorve os excedentes de geração intermitente a custo marginal zero ou negativo e injeta potência despachável imediata nas horas de maior estresse da rede (pico de demanda), assegurando estabilidade de tensão, controle de frequência e segurança energética sem emissões de carbono."
    ),
    (
        "Em um veículo elétrico a bateria (BEV - Battery Electric Vehicle), o sistema de 'Frenagem Regenerativa' recupera energia durante a desaceleração e descida de ladeiras. Qual princípio de eletromagnetismo clássico fundamenta a operação do motor elétrico síncrono de ímãs permanentes nesse processo?",
        [
            "O Princípio da Indução Eletromagnética de Faraday-Lenz: ao desacelerar, o fluxo de potência mecânica inverte-se; as rodas do automóvel forçam a rotação do rotor dentro do estator, fazendo o motor atuar como um gerador elétrico que produz uma força contraeletromotriz frenante nas rodas e recarrega a bateria de alta voltagem.",
            "A Lei da Gravitação Universal de Newton, que inverte a massa do veículo fazendo-o flutuar sem atrito.",
            "A dilatação temporal da teoria da relatividade restrita que congela os freios mecânicos das rodas.",
            "A atração eletrostática entre o para-choque de plástico e o asfalto seco da pista de corrida.",
            "O motor queima óleo mineral estocado nos pneus para criar vácuo pneumático nos discos de freio."
        ],
        "A",
        "Reversibilidade das máquinas elétricas girantes: uma máquina síncrona ou de indução opera nos quatro quadrantes do plano torque-velocidade. No modo tração, a bateria fornece corrente elétrica e o motor entrega torque mecânico positivo às rodas.",
        "Dinâmica da regeneração de energia: quando o condutor alivia o acelerador ou pisa no freio elétrico, os inversores modulam a frequência e a fase das correntes estatóricas de modo que o torque torne-se negativo (oposto ao sentido de rotação). O enrolamento do estator passa a induzir corrente alternada (Lei de Faraday), que é retificada pelo inversor e enviada como corrente contínua para carregar a bateria química, desacelerando o carro enquanto recupera até 60% a 70% da energia cinética de frenagem."
    ),
    (
        "A biomassa vegetal é considerada um recurso renovável, mas seu uso inadequado ou não sustentável pode gerar pegadas ecológicas e climáticas altamente negativas. Qual cenário exemplifica uma situação em que o uso da biomassa para energia NÃO atende aos critérios de sustentabilidade socioambiental?",
        [
            "O desmatamento ilegal e a queima de florestas primárias tropicais nativas com alta densidade de carbono para a produção de carvão vegetal siderúrgico ou para a expansão predatória de monoculturas agrícolas sem manejo florestal sustentável.",
            "O uso de casca de arroz residual da colheita agrícola para abastecer uma caldeira de secagem de grãos.",
            "A digestão de esterco bovino em biodigestores rurais para iluminação de currais comunitários.",
            "A poda controlada de árvores urbanas de vias públicas enviada para trituração e compostagem florestal.",
            "O aproveitamento de cavacos de madeira de florestas plantadas de eucalipto certificadas pelo FSC."
        ],
        "A",
        "Conceito de neutralidade condicional do carbono na bioenergia: a queima de biomassa só é neutra ou benéfica em emissões se o ciclo de replantio absorver o carbono no mesmo ritmo da emissão e se a colheita não provocar destruição de reservatórios primários de carbono no solo e na vegetação.",
        "Impacto da mudança no uso da terra (ILUC - Indirect Land Use Change): quando florestas nativas ou savanas ricas em biodiversidade são derrubadas para dar lugar à biomassa energética, o 'débito de carbono' (carbon debt) acumulado leva décadas ou séculos para ser compensado, desqualificando a atividade como solução sustentável de mitigação climática."
    ),
    (
        "O conceito de 'Pegada de Carbono de Ciclo de Vida' (LCA Carbon Footprint) de fontes de energia avalia as emissões de gases de efeito estufa expressas em gramas de dióxido de carbono equivalente por quilowatt-hora gerado (g CO₂eq / kWh). De acordo com os relatórios do IPCC, usinas termelétricas a carvão mineral emitem cerca de 800 a 1.000 g CO₂eq / kWh, e usinas a gás natural em ciclo aberto emitem cerca de 450 a 500 g CO₂eq / kWh. Em contrapartida, as usinas eólicas terrestres (onshore) e solares fotovoltaicas registram pegadas típicas de:",
        [
            "Entre 10 e 45 g CO₂eq / kWh, emissões originadas quase exclusivamente das fases industriais de mineração, fabricação e instalação dos equipamentos, com emissões diretas operacionais estritamente nulas.",
            "Mais de 5.000 g CO₂eq / kWh, poluindo o ar mais do que dez usinas termelétricas a carvão juntas.",
            "Exatamente zero absoluto em todas as etapas, desde a extração do minério de ferro até o descarte.",
            "Cerca de 10.000 g CO₂eq / kWh porque as pás das turbinas liberam gases tóxicos ao girarem no ar.",
            "A mesma pegada das usinas a carvão mineral, sem qualquer benefício ecológico comprovado."
        ],
        "A",
        "Análise comparativa quantitativa de emissões de ciclo de vida (IPCC Working Group III): fontes renováveis não realizam combustão durante a fase de geração (emissões de escopo 1 nulas).",
        "Demonstração da pegada incorporada (embodied carbon): a pegada de 10 a 12 g CO₂eq/kWh para energia eólica e de 20 a 45 g CO₂eq/kWh para energia solar fotovoltaica decorre da energia consumida na mineração, purificação e transporte dos componentes. Ao longo de 25 a 30 anos de operação, sua intensidade de emissão é 20 a 50 vezes menor do que a das fontes fósseis convencionais."
    ),
    (
        "Em estudos de transição energética em indústrias de alta temperatura (como siderurgia de aço primário, fornos de clínquer para cimento e petroquímica de base), a eletrificação direta por bombas de calor ou resistências elétricas enfrenta severas barreiras termodinâmicas e operacionais (os chamados 'setores de difícil descarbonização' ou hard-to-abate sectors). Qual rota tecnológica baseada em energias renováveis desponta como a principal alternativa para descarbonizar a produção de aço primário nesses setores?",
        [
            "A substituição do coque de carvão fóssil por hidrogênio verde no processo de Redução Direta do Minério de Ferro (DRI - Direct Reduced Iron), gerando ferro esponja puro e liberando apenas vapor de água (H₂O) como subproduto reacional.",
            "A queima de pneus velhos de borracha sintética nas caldeiras dos altos-fornos siderúrgicos.",
            "A adição de pedras de gelo seco no aço fundido para reduzir a temperatura das vigas sem consumo de energia.",
            "A substituição do aço por vigas de madeira verde de manguezal sem qualquer tratamento químico.",
            "A utilização de lâmpadas fluorescentes para iluminar os fornos industriais sem produzir calor."
        ],
        "A",
        "Compreensão das barreiras energéticas nos setores industriais pesados (Hard-to-Abate): processos siderúrgicos exigem agentes redutores químicos para remover o oxigênio do minério de ferro (Fe₂O₃) a temperaturas superiores a 1.000°C.",
        "Fundamentação da metalurgia do hidrogênio verde: a rota convencional de alto-forno baseia-se em coque fóssil (Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂), emitindo cerca de 1,8 a 2,0 toneladas de CO₂ por tonelada de aço produzido. Na rota de redução direta por hidrogênio (DRI: Fe₂O₃ + 3 H₂ → 2 Fe + 3 H₂O), o agente redutor é o H₂ limpo, e a reação com o minério gera vapor de água puro, permitindo zerar as emissões de processo quando acoplada a fornos elétricos a arco alimentados por eletricidade 100% renovável."
    ),
    (
        "Um técnico analisa a viabilidade de instalar um sistema de energia solar térmica (aquecedor solar de água com coletores planos e reservatório térmico boiler) em uma residência que consome grande volume de água quente para banhos. Como a instalação desse sistema afeta a demanda de energia elétrica residencial e a curva de carga da distribuidora local?",
        [
            "Ele substitui o uso do chuveiro elétrico de alta potência (5.500 W a 7.500 W) nos horários de pico noturno pelo calor previamente estocado no boiler térmico aquecido pelo Sol ao longo do dia, reduzindo substancialmente o consumo em kWh e aliviando a demanda máxima no transformador de rua.",
            "Ele converte toda a água do chuveiro em eletricidade que é vendida diretamente para as fábricas da cidade.",
            "Ele aumenta o consumo de energia elétrica em 400% porque as placas solares consomem energia da tomada para esquentar o Sol.",
            "Ele obriga os moradores a tomarem banho exclusivamente à meia-noite para que a água atinja a temperatura de fervura.",
            "Ele impede que a residência utilize qualquer outro aparelho elétrico devido à incompatibilidade do cobre."
        ],
        "A",
        "Análise da eficiência exergética e termodinâmica: o chuveiro elétrico é um dos aparelhos de maior potência nominal em residências brasileiras (5 a 7,5 kW), coincidindo historicamente com o horário de pico do sistema de distribuição (18h às 21h).",
        "Benefício na curva de carga e conservação de energia: aquecer água diretamente pela radiação térmica solar (coletores de placa plana com efeito estufa envidraçado e isolamento térmico em poliuretano) converte calor solar com rendimento térmico superior a 70%, retirando das linhas de transmissão uma pesada carga resistiva e reduzindo os picos de demanda que sobrecarregam transformadores de distribuição."
    ),
    (
        "O conceito de 'Smart Grid' (Rede Elétrica Inteligente) integra tecnologia da informação e comunicação digital bidirecional, sensores e automação avançada à infraestrutura de geração, transmissão e distribuição de energia elétrica. Qual é a importância das Smart Grids para viabilizar a transição energética moderna com alta penetração de Recursos Energéticos Distribuídos (DERs)?",
        [
            "Elas permitem o monitoramento e equilíbrio dinâmico em tempo real de fluxos bidirecionais de potência e informação entre milhares de pequenos geradores solares distribuídos (prosumers), veículos elétricos e baterias, garantindo a estabilidade da tensão, detecção automática de falhas e despacho ótimo da rede descentralizada.",
            "Elas servem para desligar a energia de residências de forma aleatória sem aviso prévio para reduzir as contas públicas.",
            "Elas funcionam através de cabos de borracha isolante que impedem a passagem de corrente elétrica nas cidades.",
            "Elas substituem a eletricidade por sinais de fumaça digitais transmitidos por antenas de rádio amador.",
            "Elas exigem que toda a geração elétrica seja concentrada em uma única usina a carvão localizada no Polo Sul."
        ],
        "A",
        "Superação do modelo unidirecional tradicional (usina centralizada → linhas de transmissão → consumidor passivo): com a explosão da geração distribuída fotovoltaica em telhados residenciais e comerciais, os consumidores transformaram-se em produtores-consumidores ('prosumidores'), injetando excedentes na rede e invertendo os fluxos de potência.",
        "Operação dinâmica e resiliência: a infraestrutura de medição avançada (AMI), sensores IoT nos alimentadores e algoritmos preditivos de aprendizado de máquina das Smart Grids coordenam a resposta da demanda (demand response), o carregamento inteligente de carros elétricos (V2G - Vehicle-to-Grid) e o isolamento automático de trechos em pane (self-healing), viabilizando uma rede descarbonizada, descentralizada e digitalizada."
    ),
    (
        "Analise criticamente as duas asserções a seguir e a relação proposta entre elas:\nI. A transição energética global em direção à descarbonização profunda da economia não pode ser alcançada apenas aumentando a capacidade instalada de geração solar e eólica, demandando obrigatoriamente a expansão massiva de tecnologias de armazenamento de energia e modernização das redes elétricas.\nPORQUE\nII. As fontes de energia solar fotovoltaica e eólica apresentam caráter naturalmente intermitente e não despachável, dependendo de ciclos circadianos e regimes meteorológicos dinâmicos que não coincidem necessariamente com as curvas de demanda e consumo das sociedades modernas.\nA respeito dessas asserções, assinale a alternativa correta:",
        [
            "As asserções I e II são proposições verdadeiras, e a II é uma justificativa correta da I.",
            "A asserção I é uma proposição verdadeira, e a II é uma proposição falsa.",
            "A asserção I é uma proposição falsa, e a II é uma proposição verdadeira.",
            "As asserções I e II são proposições falsas sem comprovação nos sistemas elétricos reais.",
            "As asserções I e II são proposições verdadeiras, mas a II não é uma justificativa correta da I."
        ],
        "A",
        "Avaliação sistêmica da engenharia de potência e planejamento energético: a descarbonização não é um mero problema de geração isolada de megawatt-hora, mas um desafio complexo de confiabilidade, flexibilidade e estabilidade do balanço instantâneo entre carga e geração (reserva de potência operativa).",
        "Validação da relação lógica de causalidade: como o vento e o Sol não atendem ao comando humano (intermitência estocástica), a sua penetração em larga escala sem armazenamento (baterias, usinas hidrelétricas reversíveis, hidrogênio) ou sem linhas de interconexão robustas leva ao corte forçado de renováveis (curtailment) e ao risco de colapso de estabilidade da rede, tornando a asserção II a justificativa física e técnica perfeita da asserção I."
    ),
    (
        "A Segunda Lei da Termodinâmica impõe restrições severas sobre a conversão de energia, estabelecendo que a entropia de um sistema isolado sempre tende a aumentar em processos espontâneos e que nenhuma máquina térmica cíclica pode atingir 100% de rendimento térmico. Sob essa perspectiva física fundamental, por que as ideias de 'Moto Perpétuo de Segunda Espécie' (máquinas que pretendem gerar trabalho mecânico infinito sem rejeitar calor para uma fonte fria) são formalmente impossíveis na natureza?",
        [
            "Porque violam o Princípio de Kelvin-Planck e de Clausius da Segunda Lei da Termodinâmica, segundo o qual é fisicamente impossível construir um dispositivo que opere em ciclo e produza como único efeito a extração de calor de um reservatório térmico e sua conversão integral em trabalho mecânico equivalente sem qualquer dissipação de calor.",
            "Porque as leis de trânsito municipais proíbem a circulação de motores que funcionem sem gasolina refinada.",
            "Porque o atrito das engrenagens com o ar atmosférico atrai poeira lunar que trava os rolamentos de ferro.",
            "Porque o calor dos motores faz a gravidade da Terra diminuir até o motor flutuar no vácuo espacial.",
            "Porque os inventores dessas máquinas se recusam a registrar patentes industriais nos órgãos governamentais."
        ],
        "A",
        "Enunciado formal de Kelvin-Planck da Segunda Lei da Termodinâmica: todo ciclo termodinâmico gerador de trabalho requer obrigatoriamente a transferência de calor entre pelo menos duas fontes térmicas em temperaturas distintas (fonte quente a T_quente e fonte fria a T_fria).",
        "Refutação do moto perpétuo de segunda espécie: mesmo que a Primeira Lei (conservação da energia) não seja violada (a energia total seria constante), a Segunda Lei dita que a qualidade da energia se degrada e que a geração de entropia em ciclos reais irreversíveis impede a conversão completa de calor em trabalho (η < 1), tornando qualquer máquina de movimento perpétuo uma impossibilidade física inegociável."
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
        
        if etapa2 is not None:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao, etapa2))
        else:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao))
            
    return questoes_embaralhadas

def gerar_lista():
    random.seed(42) # reprodutibilidade
    q_basicas = embaralhar_alternativas(questoes_basicas)
    q_intermediarias = embaralhar_alternativas(questoes_intermediarias)
    q_dificeis = embaralhar_alternativas(questoes_dificeis)

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-01-fontes-tipos-energia/ebooks/ef08ci01-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Fontes e tipos de energia"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI01"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-01-fontes-tipos-energia/ebooks/ef08ci01.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "fontes de energia"')
    linhas.append('  - "tipos de energia"')
    linhas.append('  - "matriz energética e elétrica"')
    linhas.append('  - "conservação da energia"')
    linhas.append('  - "sustentabilidade"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Balanço Energético Nacional (EPE, 2023); Energia, Meio Ambiente e Desenvolvimento (Goldemberg & Lucon, 2012); Fundamentos de Física (Halliday et al., 2016); Energia e Meio Ambiente (Hinrichs et al., 2014)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Fontes e Tipos de Energia (EF08CI01)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI01 | dificuldade: basico | objeto: Fontes e tipos de energia -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI01 | dificuldade: intermediario | objeto: Fontes e tipos de energia -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI01 | dificuldade: dificil | objeto: Fontes e tipos de energia -->")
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
    linhas.append("- EPE. Empresa de Pesquisa Energética. Balanço Energético Nacional 2023: Ano base 2022. Rio de Janeiro: EPE, 2023.")
    linhas.append("- GOLDEMBERG, José; LUCON, Oswaldo. Energia, Meio Ambiente e Desenvolvimento. 3. ed. São Paulo: Edusp, 2012.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016. v. 2.")
    linhas.append("- HINRICHS, Roger A.; KLEINBACH, Merlin; REIS, Lineu Belico dos. Energia e Meio Ambiente. 5. ed. São Paulo: Cengage Learning, 2014.\n")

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

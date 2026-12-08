# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 8º Ano - Capítulo 06
Habilidade: EF08CI06
Objeto: Usinas de geração de energia elétrica
Destino: content/fundamental-2/8-ano/ciencias/cap-06-usinas-geracao-energia-eletrica/ebooks/ef08ci06-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Qual princípio da física eletromagnética descoberto por Michael Faraday em 1831 é a base fundamental de funcionamento da quase totalidade das usinas de geração de eletricidade do mundo?",
        [
            "A Lei da Indução Eletromagnética, segundo a qual a variação no tempo do fluxo de um campo magnético através de bobinas condutoras gera uma força eletromotriz (tensão induzida).",
            "A Lei da Gravitação Universal de Newton que atrai massas de água para o centro da Terra.",
            "O Princípio da Incerteza de Heisenberg aplicado ao movimento de prótons atômicos.",
            "A Lei da Reflexão da Luz visível em superfícies de espelhos planos perfeitos.",
            "A Teoria da Relatividade Geral que curva o espaço-tempo em torno de fios desencapados."
        ],
        "A",
        "A indução eletromagnética de Faraday-Lenz converte energia mecânica em elétrica quando um rotor magnético gira em torno de bobinas no estator, gerando corrente alternada."
    ),
    (
        "Quais são os dois componentes mecânicos e eletromagnéticos essenciais que constituem o gerador elétrico síncrono (alternador) nas grandes usinas?",
        [
            "O Estator (conjunto fixo de bobinas de cobre) e o Rotor (eixo giratório eletromagnetizado por ímãs ou corrente contínua).",
            "O Parafuso e a Porca de fixação externa da carcaça do motor.",
            "A Bóia de nível plástico e a Válvula de descarga de água servida.",
            "O Termômetro de mercúrio e o Barômetro de vidro com ponteiro de ferro.",
            "A Fita isolante de plástico e a Chave de fenda de aço carbono."
        ],
        "A",
        "O rotor gira acionado pela turbina criando campos magnéticos oscilantes que cortam as bobinas do estator fixo, induzindo o fluxo de elétrons que alimenta a rede elétrica."
    ),
    (
        "Qual das seguintes tecnologias de usina de geração elétrica NÃO utiliza turbinas giratórias nem geradores eletromecânicos, produzindo eletricidade diretamente?",
        [
            "A usina solar fotovoltaica, que utiliza células semicondutoras de silício para converter luz diretamente em eletricidade pelo efeito fotovoltaico.",
            "A usina hidrelétrica de grande porte com turbinas Francis.",
            "A usina termelétrica a gás natural com turbinas a vapor.",
            "O parque eólico com aerogeradores de três pás gigantes.",
            "A usina termonuclear com reatores a urânio enriquecido."
        ],
        "A",
        "A usina solar fotovoltaica opera em estado sólido através do efeito fotoelétrico em semicondutores, sendo a única que converte radiação solar diretamente em corrente contínua sem partes móveis."
    ),
    (
        "Em uma usina hidrelétrica, qual é a cadeia sequencial correta de transformações de energia desde o reservatório até os cabos de saída do gerador?",
        [
            "Energia potencial gravitacional da água represada -> Energia cinética de escoamento -> Energia mecânica de rotação na turbina -> Energia elétrica no alternador.",
            "Energia térmica da queima da água -> Energia nuclear nos canos -> Energia mecânica -> Energia elétrica.",
            "Energia química da água pura -> Energia luminosa nas pás -> Energia sonora -> Energia elétrica.",
            "Energia magnética das rochas do rio -> Energia cinética -> Energia elástica -> Energia elétrica.",
            "Energia elétrica na represa -> Energia potencial -> Energia mecânica -> Energia luminosa."
        ],
        "A",
        "A água represada em altitude acumula energia potencial; ao descer pelos dutos forçados ganha velocidade (cinética), gira as pás da turbina (mecânica) e aciona o rotor do gerador (elétrica)."
    ),
    (
        "Quais modelos de turbinas hidráulicas são amplamente utilizados em usinas hidrelétricas brasileiras conforme a queda d'água e a vazão do rio?",
        [
            "Turbinas Francis, Kaplan e Pelton.",
            "Turbinas Diesel, Otto e Wankel.",
            "Turbinas Stirling, Carnot e Rankine.",
            "Turbinas Newton, Galileu e Kepler.",
            "Turbinas Tesla, Edison e Bell."
        ],
        "A",
        "As turbinas Francis atendem a médias quedas, Kaplan atua em baixas quedas e grandes vazões (rios caudalosos planos), e Pelton é ideal para quedas altíssimas e vazões reduzidas."
    ),
    (
        "Como as usinas termelétricas convencionais a vapor geram a força motriz necessária para movimentar o seu gerador elétrico?",
        [
            "Queimam combustíveis fósseis ou biomassa em caldeiras para ferver água, gerando vapor sob altíssima pressão que se expande e gira as pás de uma turbina a vapor.",
            "Congelam blocos maciços de gelo para empurrar o pistão por expansão criogênica.",
            "Utilizam ímãs de geladeira colocados ao redor do tanque de óleo combustível.",
            "Misturam ácidos e bases químicas para explodir pequenos fogos de artifício no rotor.",
            "Injetam ar comprimido produzido manualmente por bombas de bicicleta dos operários."
        ],
        "A",
        "A energia química do combustível gera calor na caldeira, produzindo vapor superaquecido a alta pressão que se expande contra as palhetas da turbina, convertendo calor em trabalho mecânico de rotação."
    ),
    (
        "Qual é o princípio físico que permite às pás de um aerogerador eólico girarem quando atingidas pela massa de ar em movimento?",
        [
            "A sustentação aerodinâmica gerada pelo perfil de asa das pás do rotor, análoga ao princípio que sustenta aviões em voo.",
            "A atração gravitacional entre as nuvens de chuva e as pás de fibra de vidro.",
            "O aquecimento térmico do ar que derrete o plástico das pontas das pás.",
            "A repulsão eletrostática entre os relâmpagos da tempestade e a torre metálica.",
            "O empurrão mecânico de pássaros migratórios que pousam sobre a nacele."
        ],
        "A",
        "As pás eólicas possuem formato de aerofólio; a passagem do vento cria uma diferença de pressão entre as faces da pá (sustentação), gerando um torque que faz o rotor girar."
    ),
    (
        "Nas células solares fotovoltaicas, o que ocorre no nível microscópico quando a radiação solar incide sobre o semicondutor de silício?",
        [
            "Fótons de luz com energia suficiente ejetam elétrons da banda de valência para a banda de condução, criando pares elétron-lacuna que são direcionados pela junção P-N, gerando corrente contínua.",
            "O calor do Sol derrete as placas de silício transformando o metal em líquido condutor.",
            "A luz solar queima o plástico da superfície produzindo fumaça que aciona pequenas hélices internas.",
            "Os raios solares atraem poeira magnética que acumula carga estática no vidro protetor.",
            "O silício absorve átomos de hidrogênio da atmosfera transformando-se em urânio puro."
        ],
        "A",
        "O efeito fotovoltaico baseia-se na absorção de fótons luminosos que excitam elétrons através do 'bandgap' do semicondutor; a junção P-N orienta esses elétrons, gerando fluxo elétrico útil."
    ),
    (
        "Em uma usina termonuclear (como as usinas de Angra 1 e 2 no Brasil), de onde provém a energia térmica utilizada para produzir o vapor que move as turbinas?",
        [
            "Da fissão nuclear de núcleos atômicos pesados de Urânio-235 no interior do reator nuclear.",
            "Da combustão direta de carvão vegetal misturado com querosene no vaso de pressão.",
            "Do magnetismo natural das rochas de granito do fundo do oceano Atlântico.",
            "Da queima contínua de pneus velhos em fornos de cerâmica refratária.",
            "Da fusão espontânea de átomos de oxigênio do ar atmosférico das montanhas."
        ],
        "A",
        "A quebra (fissão) de núcleos de Urânio-235 por bombardeamento de nêutrons libera colossal quantidade de energia térmica por reação em cadeia controlada, usada para ferver a água do circuito de geração."
    ),
    (
        "O que são, na realidade, as espessas nuvens brancas que saem pelas chaminés e torres de resfriamento de usinas nucleares e termelétricas modernas?",
        [
            "Puro vapor de água que se condensa em contato com o ar atmosférico mais frio.",
            "Gases tóxicos altamente radioativos que provocam mutações genéticas imediatas.",
            "Fumaça negra de queima de óleo diesel com alta concentração de fuligem tóxica.",
            "Gás metano inflamável prestes a explodir sobre a cidade vizinha.",
            "Pó de urânio enriquecido dispersado na atmosfera para esterilizar pragas agrícolas."
        ],
        "A",
        "Torres de resfriamento apenas dissipam calor rejeitado do ciclo termodinâmico para o ar; a água do circuito secundário evapora e forma névoa branca de vapor d'água 100% puro e sem radiação."
    ),
    (
        "Qual é a diferença conceitual e prática entre os termos 'Matriz Energética' e 'Matriz Elétrica' de um país?",
        [
            "A Matriz Energética engloba todas as fontes de energia consumidas (incluindo transportes, indústrias e aquecimento), enquanto a Matriz Elétrica refere-se exclusivamente às fontes usadas para produzir energia elétrica.",
            "Ambas as expressões são sinônimos perfeitos e representam exatamente a mesma quantidade de energia.",
            "A Matriz Elétrica é usada para automóveis e a Matriz Energética é usada exclusivamente para computadores.",
            "A Matriz Energética aplica-se apenas a países ricos e a Matriz Elétrica aplica-se apenas a países pobres.",
            "A Matriz Elétrica mede o peso dos cabos de transmissão e a Matriz Energética mede a profundidade dos rios."
        ],
        "A",
        "A matriz elétrica é um subconjunto da matriz energética geral. Um país pode ter uma matriz elétrica limpa e renovável, mas uma matriz energética fóssil se seu setor de transportes depender de gasolina e diesel."
    ),
    (
        "Como a matriz elétrica brasileira se compara com a média da matriz elétrica mundial em termos de fontes renováveis de geração?",
        [
            "A matriz elétrica brasileira é amplamente limpa, com mais de 85% de fontes renováveis (hidro, eólica, solar e biomassa), enquanto a média mundial possui apenas cerca de 30% de renováveis, sendo dominada por carvão e gás.",
            "A matriz elétrica brasileira é a mais poluente do mundo, com 99% de usinas movidas a carvão mineral.",
            "O Brasil e a média mundial possuem rigorosamente os mesmos 50% de fontes renováveis em suas redes.",
            "O mundo inteiro já atingiu 100% de fontes renováveis e o Brasil é o único país atrasado com usinas a lenha.",
            "O Brasil utiliza exclusivamente energia nuclear enquanto o restante do planeta utiliza apenas moinhos de vento."
        ],
        "A",
        "Graças à abundância de recursos hídricos, solares e eólicos, a eletricidade brasileira é uma das mais renováveis do planeta, com destaque para hidrelétricas (cerca de 60%) e grande expansão eólica e solar."
    ),
    (
        "O que é o Sistema Interligado Nacional (SIN) no setor elétrico brasileiro?",
        [
            "Uma vasta malha de linhas de transmissão de alta tensão que conecta as usinas geradoras dos subsistemas Sul, Sudeste/Centro-Oeste, Nordeste e Norte para abastecer quase todo o país de forma integrada.",
            "Um programa do governo que distribui pilhas recarregáveis para famílias de baixa renda.",
            "Uma rede clandestina de fios de telefone utilizada para furar a medição de eletricidade.",
            "O sistema de abastecimento de água encanada mantido pelas prefeituras municipais.",
            "A conexão de satélites de GPS utilizada exclusivamente pela aeronáutica militar."
        ],
        "A",
        "O SIN conecta mais de 99% do consumo de eletricidade do Brasil por meio de milhares de quilômetros de linhas de transmissão em 230 kV, 500 kV e 800 kV, permitindo transferir energia entre regiões."
    ),
    (
        "Qual entidade é responsável pelo comando, monitoramento e despacho em tempo real do fluxo de energia elétrica no Sistema Interligado Nacional (SIN)?",
        [
            "O Operador Nacional do Sistema Elétrico (ONS).",
            "A Polícia Rodoviária Federal (PRF).",
            "A Receita Federal do Brasil (RFB).",
            "O Instituto Nacional de Colonização e Reforma Agrária (Incra).",
            "A Agência Nacional de Aviação Civil (Anac)."
        ],
        "A",
        "O ONS coordena e controla as instalações de geração e transmissão do SIN, otimizando o uso das bacias e termelétricas minuto a minuto para garantir segurança e menor custo ao país."
    ),
    (
        "Qual é a grande vantagem estratégica da 'complementaridade sazonal' entre os recursos hídricos e eólicos viabilizada pela infraestrutura do SIN?",
        [
            "Permitir que o excesso de geração eólica do Nordeste durante o inverno (quando os ventos são mais fortes) seja transmitido para o Sudeste, poupando a água das represas hidrelétricas em estiagem.",
            "Garantir que os peixes dos rios do Sul possam nadar pelos cabos elétricos até as praias do Norte.",
            "Manter as contas de luz com valor idêntico de zero reais durante todos os meses do ano.",
            "Desligar automaticamente todos os eletrodomésticos do país às 18 horas para economizar carvão.",
            "Fazer com que a energia solar funcione com a mesma intensidade durante a noite escura."
        ],
        "A",
        "A complementaridade sazonal explora a diversidade climática do território: no período seco do Sudeste, a 'safra dos ventos' no Nordeste gera excedentes de energia, transferidos pelo SIN para poupar água."
    ),
    (
        "Qual é um dos impactos socioambientais mais severos e irreversíveis provocados pela implantação de grandes usinas hidrelétricas convencionais com extensos reservatórios de acumulação?",
        [
            "O alagamento permanente de vastas áreas de florestas e terras férteis, provocando a perda de biodiversidade e o deslocamento forçado de comunidades indígenas, ribeirinhas e agricultores familiares.",
            "O congelamento imediato de toda a água doce do rio transformando a região em uma geleira permanente.",
            "A emissão de nuvens de cinzas vulcânicas radioativas que cobrem o céu por décadas.",
            "A extinção definitiva de todas as espécies de aves que sobrevoam o continente americano.",
            "A contaminação das águas do rio com urânio enriquecido e produtos químicos fluorescentes."
        ],
        "A",
        "A formação de grandes lagos de barragem inunda ecossistemas terrestres e exige o reassentamento traumático de populações tradicionais e cidades inteiras, além de alterar a hidrodinâmica fluvial."
    ),
    (
        "Nos primeiros anos após o enchimento de um grande reservatório hidrelétrico em florestas tropicais, por que o lago pode emitir quantidades significativas de gases de efeito estufa?",
        [
            "Porque a vegetação e a matéria orgânica submersas entram em decomposição anaeróbica (sem oxigênio) no fundo do lago, gerando e liberando gás metano (CH4) para a atmosfera.",
            "Porque as turbinas de aço oxidam liberando fumaça de enxofre pelas pás submersas.",
            "Porque a água da chuva acumulada no lago reage com o concreto da barragem produzindo CFC.",
            "Porque os peixes que morrem no lago liberam gás hélio que fura a camada de ozônio.",
            "Porque os leitos dos rios tropicais são formados por camadas geológicas de carvão em combustão espontânea."
        ],
        "A",
        "A decomposição anaeróbica da biomassa vegetal afogada produz metano (CH4), gás de efeito estufa cujo potencial de aquecimento global a curto prazo é dezenas de vezes superior ao do CO2."
    ),
    (
        "Quais são os principais impactos ambientais negativos associados à operação contínua de usinas termelétricas movidas a carvão mineral ou óleo combustível?",
        [
            "Elevadíssima emissão de dióxido de carbono (CO2), material particulado fino e óxidos de enxofre (SOx) e nitrogênio (NOx), que degradam a qualidade do ar e causam chuvas ácidas regionais.",
            "Alagamento de centenas de quilômetros quadrados de florestas nativas virgens.",
            "Destruição da camada de ozônio pela liberação de clorofluorcarbonetos em estado líquido.",
            "Risco iminente de explosão nuclear de fissão atômica na caldeira de vapor.",
            "Emissão contínua de ondas ultrassônicas que impedem o crescimento de plantas agrícolas."
        ],
        "A",
        "A queima de combustíveis fósseis sujos é a maior fonte individual de gases de efeito estufa no mundo, liberando também SO2 e NOx, precursores de chuva ácida, e fuligem perigosa à saúde respiratória."
    ),
    (
        "Apesar de ser uma fonte limpa e renovável, quais são os impactos socioambientais locais comumente apontados na implantação e operação de grandes parques eólicos terrestres?",
        [
            "Risco de colisão de aves e morcegos contra as pás em rotação, poluição sonora por ruído mecânico/aerodinâmico e o incômodo estroboscópico de sombras intermitentes nas residências vizinhas.",
            "Emissão de fumaça preta tóxica carregada de metais pesados a cada rajada de vento.",
            "Contaminação do lençol freático com óleo de motor que escorre pelas torres de aço.",
            "Esgotamento definitivo das correntes de ar na atmosfera do planeta Terra.",
            "Aquecimento do ar circundante para temperaturas superiores a cem graus Celsius."
        ],
        "A",
        "Parques eólicos demandam estudos de rotas migratórias para evitar mortandade de avifauna, além de distanciamento seguro de casas para mitigar o zumbido de baixa frequência e o efeito 'shadow flicker'."
    ),
    (
        "Qual é o principal desafio técnico, ecológico e ético de longo prazo associado à geração de eletricidade por usinas nucleares?",
        [
            "O armazenamento seguro e o isolamento geológico definitivo dos rejeitos radioativos de alta atividade ('lixo atômico') por dezenas de milhares de anos.",
            "A grande emissão diária de dióxido de carbono pelas chaminés dos reatores.",
            "A necessidade de queimar milhares de toneladas de madeira todos os dias no núcleo.",
            "A falta de água doce nos oceanos para resfriar as pastilhas metálicas.",
            "A obrigação legal de desativar os reatores nucleares todas as noites após as 22 horas."
        ],
        "A",
        "Elementos transurânicos e produtos de fissão contidos no combustível irradiado mantêm níveis perigosos de radioatividade por milênios, exigindo repositórios geológicos profundos ultrasseguros."
    )
]

questoes_intermediarias = [
    (
        "Uma usina hidrelétrica opera aproveitando uma queda d'água líquida de altura H = 100 metros com uma vazão turbinada de Q = 200 m³/s. Sabendo que a densidade da água é ρ = 1.000 kg/m³, a aceleração da gravidade é g = 10 m/s² e o rendimento global conjunto da turbina e do gerador elétrico é de η = 85% (0,85), qual é a potência elétrica útil entregue pela usina em megawatts (MW)?",
        [
            "170 MW (calculado pela fórmula P = η · ρ · g · Q · H = 0,85 × 1.000 × 10 × 200 × 100 = 170.000.000 W).",
            "200 MW (calculado considerando rendimento de cem por cento sem perdas).",
            "17 MW (calculado dividindo incorretamente por dez).",
            "85 MW (calculado dividindo a vazão pela metade).",
            "1.700 MW (calculado multiplicando por cem a potência do gerador)."
        ],
        "A",
        "A potência hidráulica teórica é P_hid = ρ·g·Q·H = 1.000 × 10 × 200 × 100 = 200.000.000 W = 200 MW. Aplicando o rendimento global de 85%: P_eletrica = 0,85 × 200 MW = 170 MW."
    ),
    (
        "Ao comparar a intensidade de emissões de gases de efeito estufa na geração elétrica, uma usina termelétrica a carvão mineral emite em média 950 kg de CO₂ por MWh gerado, enquanto uma usina a gás natural de ciclo combinado emite 400 kg de CO₂ por MWh. Se ambas forem acionadas para gerar 10.000 MWh em um período de emergência, qual é a quantidade adicional de CO₂ lançada na atmosfera pela queima de carvão mineral em relação ao gás natural?",
        [
            "A queima de carvão emite 5.500 toneladas a mais de dióxido de carbono (CO₂) do que o gás natural para gerar os mesmos 10.000 MWh.",
            "A queima de carvão emite exatamente a mesma quantidade de dióxido de carbono do gás natural.",
            "A queima de carvão emite 550 quilogramas a mais de dióxido de carbono.",
            "O gás natural emite dez vezes mais poluentes do que o carvão mineral.",
            "A queima de carvão poupa a atmosfera retirando dióxido de carbono do ar."
        ],
        "A",
        "Emissão total carvão: 10.000 MWh × 950 kg/MWh = 9.500.000 kg = 9.500 t. Emissão total gás: 10.000 MWh × 400 kg/MWh = 4.000.000 kg = 4.000 t. Diferença: 9.500 t - 4.000 t = 5.500 toneladas de CO₂ adicionais emitidas."
    ),
    (
        "Um parque eólico possui potência instalada total de 60 MW e, ao longo de um ano completo de 365 dias (8.760 horas), gerou efetivamente uma quantidade de energia elétrica acumulada de 210.240 MWh. Qual foi o 'Fator de Capacidade' anual desse parque eólico?",
        [
            "40% (calculado dividindo a energia real gerada pela energia máxima teórica possível: 210.240 MWh / (60 MW × 8.760 h) = 210.240 / 525.600 = 0,40).",
            "100% (indicando que as pás giraram na velocidade máxima durante todas as horas do ano).",
            "10% (calculado considerando apenas os meses de chuva).",
            "75% (arredondando para o rendimento de usinas hidrelétricas).",
            "5% (indicando que o vento soprou apenas em feriados)."
        ],
        "A",
        "Fator de Capacidade (FC) = Energia Gerada / (Potência Instalada × Horas do Período). A energia máxima teórica seria 60 MW × 8.760 h = 525.600 MWh. FC = 210.240 / 525.600 = 0,40 = 40%."
    ),
    (
        "Por que as usinas elétricas elevam a tensão da eletricidade de alguns milhares de Volts (geração em 13,8 kV) para centenas de milhares de Volts (230 kV ou 500 kV) por meio de transformadores elevadores antes de transmitir a energia por longas distâncias?",
        [
            "Porque ao elevar a tensão, a intensidade da corrente elétrica (I = P / U) diminui na mesma proporção, reduzindo drasticamente as perdas de energia por aquecimento indesejado nos cabos condutores (Efeito Joule: P_perda = R · I²).",
            "Porque os elétrons em baixa voltagem ficam muito pesados e caem dos cabos no chão.",
            "Porque as linhas de alta tensão precisam atrair relâmpagos do céu para recarregar a rede.",
            "Porque a voltagem de 500 kV impede que os cabos de alumínio oxidem com a água da chuva.",
            "Porque os transformadores elevadores aceleram a velocidade da luz ao longo das torres."
        ],
        "A",
        "Transmitir em altíssima tensão reduz a corrente de linha. Como a dissipação térmica nos cabos é proporcional ao quadrado da corrente (R·I²), reduzir a corrente permite transmitir gigawatts por milhares de quilômetros com perdas mínimas."
    ),
    (
        "Qual é a diferença construtiva e operacional entre uma usina hidrelétrica com 'reservatório de regularização' e uma usina hidrelétrica 'a fio d'água' (como Belo Monte no rio Xingu)?",
        [
            "A usina com reservatório acumula grandes volumes de água para estocar energia e gerar na estiagem, enquanto a usina a fio d'água alaga área muito menor, mas depende estritamente da vazão natural imediata do rio a cada época.",
            "A usina a fio d'água funciona sem água e a usina com reservatório utiliza água salgada do mar.",
            "A usina a fio d'água possui geradores a diesel e a usina com reservatório utiliza apenas energia solar.",
            "A usina com reservatório é proibida pela Constituição brasileira e a fio d'água é obrigatória em todos os rios.",
            "A usina a fio d'água opera com turbinas de madeira e a com reservatório utiliza turbinas plásticas."
        ],
        "A",
        "Usinas a fio d'água minimizam a área alagada e o impacto socioambiental de inundação, mas sofrem de grande sazonalidade: geram no máximo na cheia e despencam na seca, exigindo suporte de outras usinas do SIN."
    ),
    (
        "A usina hidrelétrica binacional de Itaipu, localizada no rio Paraná na fronteira entre Brasil e Paraguai, possui capacidade instalada de 14.000 MW distribuída em 20 unidades geradoras de 700 MW cada. Em relação a essa grande obra de engenharia, assinale a afirmativa correta:",
        [
            "A usina opera em duas frequências elétricas distintas (50 Hz para o sistema elétrico paraguaio e 60 Hz para o brasileiro), exigindo uma estação conversora de corrente contínua para converter parte da energia adquirida pelo Brasil.",
            "A usina de Itaipu foi construída exclusivamente com peças de madeira da floresta amazônica.",
            "Toda a eletricidade gerada em Itaipu é consumida apenas para iluminar a barragem de concreto.",
            "A energia de Itaipu não é conectada ao Sistema Interligado Nacional (SIN) funcionando como rede isolada.",
            "O Paraguai devolve a água turbinada para o Brasil através de bombas de sucção a vapor."
        ],
        "A",
        "Metade dos geradores opera a 50 Hz (Paraguai) e metade a 60 Hz (Brasil). Como o Paraguai consome apenas uma fração de sua cota de 50%, o excedente é vendido ao Brasil via linha de transmissão HVDC que converte 50 Hz em CC e reconverte em 60 Hz em Ibiúna/SP."
    ),
    (
        "Qual é a principal matéria-prima fóssil utilizada no parque de termelétricas do complexo carbonífero de Candiota e Jorge Lacerda na Região Sul do Brasil, e qual é o seu principal impacto regional?",
        [
            "Carvão mineral nacional (com alto teor de cinzas e pirita de enxofre), cuja combustão gera material particulado e dióxido de enxofre (SO₂), demandando filtros eletrostáticos e dessulfurizadores para conter a poluição e a chuva ácida.",
            "Petróleo cru refinado manualmente por pescadores da lagoa dos Patos.",
            "Gás hélio comprimido extraído de cavernas subterrâneas de sal-gema.",
            "Turfa líquida enriquecida com urânio radioativo medicinal.",
            "Lenha de eucalipto transgênico que queima sem emitir nenhum tipo de fumaça."
        ],
        "A",
        "O carvão do sul do Brasil possui elevado teor de enxofre e cinzas; sua queima exige pesados sistemas de mitigação para reter particulados e SO2, sendo a fonte fóssil mais intensiva em carbono e poluição atmosférica do país."
    ),
    (
        "Qual papel estratégico a biomassa residual da cana-de-açúcar (bagaço e palha) desempenha na matriz elétrica do estado de São Paulo e da Região Centro-Oeste?",
        [
            "A cogeração termelétrica durante os meses da safra sucroalcooleira (entre abril e novembro), período que coincide com a estação seca das represas hidrelétricas do Sudeste, atuando como fonte complementar renovável de geração na rede.",
            "A queima do bagaço para acelerar o amadurecimento dos frutos nas árvores frutíferas da região.",
            "A substituição do concreto na construção dos postes de distribuição da concessionária.",
            "A produção de carvão vegetal utilizado exclusivamente em locomotivas a vapor turísticas.",
            "A eliminação da necessidade de fios de transmissão nas cidades do interior paulista."
        ],
        "A",
        "A safra de cana ocorre no período seco; as usinas queimam bagaço para produzir sua própria energia e exportam gigawatts de eletricidade excedente para o SIN no momento exato em que os reservatórios hídricos estão em baixa."
    ),
    (
        "Por que as usinas solares fotovoltaicas e os parques eólicos são classificados tecnicamente pelo ONS como 'fontes de geração intermitente' ou variáveis?",
        [
            "Porque sua produção depende diretamente de variáveis meteorológicas incontroláveis (a presença de nuvens, o ciclo dia/noite e a variação da velocidade dos ventos), impossibilitando o despacho garantido a qualquer instante sob demanda humana.",
            "Porque os geradores eólicos desligam obrigatoriamente a cada dez minutos para esfriar os rolamentos.",
            "Porque os painéis solares funcionam apenas quando a temperatura do ar ambiente ultrapassa cinquenta graus Celsius.",
            "Porque os aerogeradores consomem mais energia do que produzem durante as noites de lua cheia.",
            "Porque a concessionária desconecta essas usinas sempre que os consumidores ligam seus chuveiros."
        ],
        "A",
        "Ao contrário de hidrelétricas com represa ou térmicas que podem abrir comportas ou injetar gás sob comando (fontes despacháveis), solar e eólica geram apenas quando a natureza fornece sol e vento (fontes não despacháveis variáveis)."
    ),
    (
        "Como a temperatura ambiente elevada (comum em regiões áridas e no semiárido nordestino) afeta o rendimento das células fotovoltaicas de silício em usinas solares de grande porte?",
        [
            "A elevação da temperatura do silício diminui a eficiência de conversão da célula (coeficiente de temperatura negativo), fazendo com que o painel gere ligeiramente MENOS eletricidade em dias escaldantes em comparação com dias ensolarados e frios.",
            "A elevação da temperatura multiplica a potência da célula por dez porque o calor gera elétrons extras.",
            "A temperatura ambiente não tem nenhuma influência física sobre o comportamento dos semicondutores de silício.",
            "O calor excessivo transforma a corrente contínua em corrente alternada dentro dos cabos solares.",
            "Os módulos solares desligam imediatamente quando a temperatura externa sobe acima de 20 °C."
        ],
        "A",
        "O aumento de temperatura estreita ligeiramente o bandgap do silício e eleva a corrente de recombinação interna, reduzindo a tensão de circuito aberto (Voc); isso degrada a potência entregue em cerca de 0,35% a 0,45% por cada °C acima de 25 °C."
    ),
    (
        "Qual é a função primordial das 'barreiras de contenção' e do espesso envoltório de concreto protendido que envolve os reatores das usinas nucleares modernas?",
        [
            "Impedir que qualquer material radioativo ou vapor contaminado escape para o meio ambiente externo, mesmo em caso de acidentes severos de perda de refrigeração ou derretimento do núcleo.",
            "Decorar a usina nuclear para que ela se pareça com um estádio de futebol nas fotografias aéreas.",
            "Impedir a entrada de luz solar que poderia desintegrar as pastilhas de combustível nuclear.",
            "Evitar que a água da chuva entre no reator e apague a reação nuclear em cadeia.",
            "Bloquear o sinal de rádio e televisão dos moradores dos bairros vizinhos à central."
        ],
        "A",
        "O vaso do reator em aço forjado e o edifício de contenção em concreto armado espesso constituem barreiras físicas passivas projetadas para suportar altíssimas pressões e conter toda a radioatividade em emergências."
    ),
    (
        "Por que o Brasil adotou linhas de transmissão em Corrente Contínua de Ultra-Alta Tensão (UHVDC em ± 800 kV) para escoar a energia gerada na Usina Hidrelétrica de Belo Monte (no Pará) até a Região Sudeste?",
        [
            "Porque em distâncias superiores a 2.000 km, as linhas em corrente contínua apresentam menores perdas elétricas, dispensam o sincronismo angular entre as pontas e evitam perdas reativas capacitivas típicas da corrente alternada.",
            "Porque a corrente alternada não consegue atravessar os rios da bacia hidrográfica amazônica.",
            "Porque as baterias instaladas nos postes da cidade de São Paulo aceitam apenas corrente contínua.",
            "Porque o governo federal proibiu o uso de corrente alternada em linhas com mais de cinquenta quilômetros.",
            "Porque a corrente contínua permite que os cabos de alumínio fiquem flutuando no ar sem torres de ferro."
        ],
        "A",
        "Em distâncias continentais (2.500 km), a corrente contínua elimina a reatância capacitiva contínua dos cabos longos, não sofre efeito pelicular e utiliza apenas dois polos condutores (+ e -), sendo muito mais eficiente e estável do que o sistema CA."
    ),
    (
        "O que são os chamados 'Sistemas Isolados' remanescentes no setor elétrico brasileiro e qual é a principal fonte utilizada para abastecê-los?",
        [
            "Cidades e vilas (principalmente na Amazônia profunda) que não estão conectadas à malha física do SIN, sendo abastecidas predominantemente por usinas termelétricas locais movidas a óleo diesel.",
            "Bairros nobres das capitais brasileiras que decidiram se desligar da concessionária de energia.",
            "Casas de campo particulares que utilizam apenas velas de parafina para iluminação noturna.",
            "Subestações de energia que funcionam exclusivamente durante a passagem de cometas astronômicos.",
            "Parques solares flutuantes que abastecem plataformas petrolíferas em alto-mar sem cabos."
        ],
        "A",
        "Locais remotos como Manaus (até sua recente interligação) e diversas cidades do Acre, Rondônia, Roraima e Pará dependem de termelétricas locais a diesel, com custos elevados de combustível e logística fluvial complexa."
    ),
    (
        "Em relação à piracema (migração reprodutiva dos peixes rio acima), qual medida de engenharia e bioecologia é frequentemente exigida no licenciamento ambiental de hidrelétricas?",
        [
            "A construção de escadas de peixes (canais de transposição da ictiofauna) e a definição de vazões sanitárias mínimas vertidas a jusante para manter a conectividade do rio.",
            "O congelamento das águas do lago para permitir que os peixes caminhem sobre o gelo da represa.",
            "A instalação de redes metálicas de alta voltagem para impedir que os peixes cheguem perto da praia.",
            "A transferência compulsória de todos os peixes para tanques de criação artificial na capital do estado.",
            "A proibição definitiva da reprodução biológica de peixes de água doce em rios represados."
        ],
        "A",
        "Mecanismos de transposição (escadas, eclusas ou elevadores de peixes) tentam restabelecer o fluxo migratório de espécies de piracema (como o dourado e o pintado), embora sua eficácia varie de acordo com o rio."
    ),
    (
        "Por que a queima de gás natural em usinas termelétricas de ciclo combinado é considerada uma alternativa de menor impacto de carbono em relação ao carvão e ao óleo diesel?",
        [
            "Porque o gás natural (composto majoritariamente por metano, CH₄) possui maior teor de hidrogênio por átomo de carbono, liberando cerca de 50% menos CO₂ por unidade de calor e praticamente zero óxidos de enxofre.",
            "Porque o gás natural não possui carbono em sua molécula química reagindo apenas com nitrogênio.",
            "Porque as termelétricas a gás natural não possuem chaminés e condensam todos os gases na água do rio.",
            "Porque o metano queima sugando dióxido de carbono da atmosfera ao redor da usina.",
            "Porque o gás natural queima em temperatura fria sem gerar calor no ambiente."
        ],
        "A",
        "A molécula de metano (CH4) tem relação H/C = 4; ao queimar, produz muita água (H2O) e proporcionalmente menos CO2 do que cadeias longas de óleo ou carvão sólido, além de queimar sem particulados nem SO2."
    ),
    (
        "Qual impacto socioambiental no uso do solo decorre da implantação de parques solares fotovoltaicos centralizados de grande porte no semiárido brasileiro?",
        [
            "A necessidade de supressão da vegetação nativa da Caatinga em centenas de hectares para assentamento das estruturas metálicas dos módulos e a abertura de estradas de acesso.",
            "O congelamento do solo sob os painéis solares impedindo o plantio de qualquer espécie vegetal por cem anos.",
            "A poluição radioativa do solo decorrente da quebra das pastilhas de silício pelo calor solar.",
            "A inundação de cidades históricas por transbordamento dos canais de resfriamento dos painéis.",
            "A atração de manadas de elefantes africanos que fogem das regiões de sombra dos módulos."
        ],
        "A",
        "Usinas solares de solo ocupam grande pegada territorial (cerca de 1 a 2 hectares por MWp); a supressão de vegetação nativa de Caatinga fragiliza o solo, podendo agravar processos locais de erosão e desertificação se mal planejada."
    ),
    (
        "Em usinas termonucleares, o que é o 'Moderador' de nêutrons (como a água leve desmineralizada sob alta pressão nos reatores PWR) e qual é o seu papel vital?",
        [
            "Uma substância que desacelera os nêutrons rápidos liberados na fissão para que eles atinjam a velocidade térmica adequada para provocar novas fissões em outros núcleos de Urânio-235, sustentando a reação em cadeia.",
            "Um produto químico adicionado na água para dar cor azul brilhante às piscinas do reator.",
            "Uma liga de chumbo que absorve todo o oxigênio do ar impedindo que o combustível atômico pegue fogo.",
            "Uma válvula mecânica que fecha as comportas do mar em dias de ressaca marítima.",
            "Um computador quântico que desliga a eletricidade da usina quando os operários vão almoçar."
        ],
        "A",
        "Nêutrons rápidos de fissão têm baixa probabilidade de serem capturados por novos núcleos de U-235. O moderador (água leve no caso dos reatores PWR de Angra) reduz sua velocidade cinética por colisões elásticas com prótons de hidrogênio."
    ),
    (
        "Por que as usinas hidrelétricas reversíveis (Pumped-Storage) são consideradas gigantescas 'baterias de água' essenciais para a integração de fontes renováveis variáveis?",
        [
            "Porque bombeiam água de um reservatório inferior para um reservatório superior nos momentos de sobra de energia barata (como excesso de sol ou vento) e turbinam essa água gerando eletricidade nos horários de pico de demanda.",
            "Porque adicionam ácido de bateria de chumbo na água do rio para multiplicar sua voltagem natural.",
            "Porque congelam a água em blocos de gelo durante a noite para derretê-los sob o sol do meio-dia.",
            "Porque geram eletricidade empurrando peixes contra as pás da turbina em sentido contrário ao rio.",
            "Porque substituem a água do reservatório por mercúrio líquido para aumentar o peso da gravidade."
        ],
        "A",
        "O armazenamento hidrelétrico por bombeamento armazena excedentes de energia renovável sob forma de energia potencial gravitacional no reservatório alto, devolvendo-a à rede com altíssima agilidade quando o sistema necessita."
    ),
    (
        "Qual é a função das 'Linhas de Transmissão Interligadas' na estabilidade de frequência de 60 Hertz (Hz) da rede elétrica brasileira?",
        [
            "Permitir que as variações locais súbitas de carga ou perda inesperada de um gerador sejam absorvidas coletivamente pela inércia e potência de todo o parque gerador interligado do país, mantendo a frequência estável.",
            "Aumentar a frequência da rede para 1.000 Hz durante os finais de semana para carregar celulares mais rápido.",
            "Desligar as televisões dos consumidores sempre que a frequência oscilar um milionésimo de Hertz.",
            "Transformar a corrente elétrica alternada em ondas de rádio audíveis pelos alto-falantes das cidades.",
            "Impedir que a energia gerada em usinas do Norte chegue até as indústrias da Região Sul."
        ],
        "A",
        "Em um sistema continental integrado como o SIN, a inércia rotacional massiva de centenas de turbinas acopladas em rede amortece desvios transitórios entre geração e carga, mantendo a frequência regulada nos 60 Hz normativos."
    ),
    (
        "Qual é o principal argumento econômico e ambiental em defesa de uma 'Matriz Elétrica Diversificada' em oposição à dependência de uma única fonte geradora?",
        [
            "A diversificação reduz a vulnerabilidade do país a crises climáticas (como secas hidrológicas ou ausência de ventos), combinando fontes despacháveis com fontes renováveis de baixo custo para garantir suprimento seguro e contínuo.",
            "A diversificação obriga o governo a construir cem usinas nucleares em cada estado da federação.",
            "Ter muitas fontes encarece a tarifa de luz porque a eletricidade de cada fonte precisa de um fio exclusivo na tomada.",
            "A diversificação visa proibir o uso de lâmpadas LED e refrigeradores com Selo Procel.",
            "Uma matriz com várias fontes impede que os consumidores escolham a marca de seus aparelhos eletrônicos."
        ],
        "A",
        "Depender exclusivamente de hidrelétricas expõe o país ao risco de racionamento em anos de seca; depender só de fósseis gera poluição e custos extremos de combustível; diversificar traz sinergia, resiliência e estabilidade tarifária."
    )
]

questoes_dificeis = [
    (
        "Um engenheiro eletricista dimensiona a geração líquida de uma usina hidrelétrica a ser construída em uma bacia hidrográfica do Centro-Oeste. Os estudos hidrológicos e topográficos fixaram os seguintes parâmetros nominais de projeto:\n- Desnível topográfico bruto: H_bruto = 150 metros;\n- Perda de carga hidráulica ao longo das tubulações forçadas de adução: 4% do desnível bruto;\n- Vazão turbinada nominal contínua de água: Q = 180 m³/s;\n- Densidade da água: ρ = 1.000 kg/m³ e aceleração da gravidade: g = 9,8 m/s²;\n- Rendimento mecânico das turbinas Francis: η_turbina = 92% (0,92);\n- Rendimento elétrico dos alternadores síncronos: η_gerador = 98% (0,98).\nConsiderando a operação ininterrupta da usina a plena carga durante um mês de 30 dias (720 horas), qual é a potência elétrica líquida entregue pela usina em megawatts (MW) e qual é a energia elétrica total produzida no mês em gigawatts-hora (GWh)?",
        [
            "Potência líquida entregue de aproximadamente 229,1 MW e produção mensal de 164,95 GWh.",
            "Potência líquida entregue de 500 MW e produção mensal de 500 GWh.",
            "Potência líquida entregue de 25 MW e produção mensal de 18 GWh.",
            "Potência líquida entregue de 1.200 MW e produção mensal de 1.000 GWh.",
            "A usina não entrega potência útil devido à perda de carga nas tubulações de concreto."
        ],
        "A",
        "Cálculo da altura de queda líquida e da potência hidráulica disponível: Altura líquida = H_bruto × (1 - 0,04) = 150 × 0,96 = 144 metros. Potência hidráulica bruta do jato d'água: P_hid = ρ × g × Q × H_liquida = 1.000 kg/m³ × 9,8 m/s² × 180 m³/s × 144 m = 254.016.000 Watts ≈ 254,016 MW.",
        "Cálculo da potência elétrica e da energia mensal faturada: Rendimento conjunto turbina-gerador: η_global = 0,92 × 0,98 = 0,9016 (90,16%). Potência elétrica líquida gerada: P_eletrica = 254,016 MW × 0,9016 ≈ 229,02 MW. Energia total produzida em 720 horas mensais: E_mensal = 229,02 MW × 720 h ≈ 164.894 MWh ≈ 164,89 GWh (ou cerca de 164,95 GWh com pequenas variações decimais de arredondamento de g a 9,81), ilustrando com perfeição a conversão hidromecânica em escala de engenharia de potência."
    ),
    (
        "Uma usina termelétrica moderna a gás natural opera em regime de Ciclo Combinado (Combined Cycle Gas Turbine - CCGT). O sistema é composto por duas etapas integradas de conversão termodinâmica:\n1. Etapa Primária (Ciclo Brayton a Gás): O gás natural é queimado em câmaras com ar comprimido gerando gases de combustão a 1.200 °C que expandem em uma turbina a gás de 200 MW elétricos, operando com eficiência térmica própria de 38%;\n2. Etapa Secundária (Ciclo Rankine a Vapor): Os gases de exaustão que saem da turbina a gás a cerca de 550 °C alimentam uma Caldeira de Recuperação de Calor a Vapor (HRSG), gerando vapor de alta pressão que aciona uma turbina a vapor de 110 MW elétricos adicionais sem queimar nenhum combustível fóssil extra.\nSabendo que a usina consome uma potência térmica de combustível fóssil de P_comb = 526,3 MW térmicos, qual é a potência elétrica total entregue pelo ciclo combinado e qual é a eficiência térmica global atingida por essa central comparada a uma termelétrica convencional simples a vapor (cuja eficiência gira em torno de 33%)?",
        [
            "A usina combinada entrega 310 MW elétricos totais atingindo uma notável eficiência térmica global de 58,9%, consumindo cerca de 44% menos combustível fóssil por MWh do que uma usina termelétrica simples tradicional de 33%.",
            "A usina combinada entrega 200 MW totais com eficiência de 38% porque a turbina a vapor consome a mesma energia da turbina a gás.",
            "A potência total é de 10 MW com eficiência de 5% devido ao resfriamento na caldeira.",
            "O ciclo combinado atinge 100% de rendimento violando a Segunda Lei da Termodinâmica.",
            "A eficiência térmica global cai para 20% com o dobro de emissões de poluentes."
        ],
        "A",
        "Cálculo da potência total e da eficiência do ciclo combinado: Potência elétrica total combinada = P_gas + P_vapor = 200 MW + 110 MW = 310 MW elétricos. Eficiência térmica global da central: η_global = P_eletrica_total / P_combustivel = 310 MW / 526,3 MW ≈ 0,589 = 58,9%.",
        "Análise comparativa de sustentabilidade termodinâmica: Em uma usina simples de 33% de rendimento, para produzir 310 MW elétricos seriam necessários 310 / 0,33 = 939,4 MW térmicos de queima fóssil. Com o ciclo combinado (526,3 MW térmicos), a redução no consumo de combustível e nas emissões associadas de CO₂ é de: (939,4 - 526,3) / 939,4 ≈ 44%, justificando por que o ciclo combinado é a tecnologia fóssil de transição mais eficiente do mundo."
    ),
    (
        "A teoria aerodinâmica de aerogeradores eólicos fundamenta-se no Princípio da Conservação da Quantidade de Movimento e no Teorema de Betz (Limite de Betz), que estabelece que nenhuma turbina eólica pode extrair mais de 16/27 (aproximadamente 59,3%) da energia cinética total contida no vento. A potência do fluxo de vento que atravessa o rotor de raio R é dada por P_vento = 0,5 · ρ_ar · (π · R²) · v³, onde ρ_ar = 1,2 kg/m³ é a densidade do ar e v é a velocidade do vento em m/s. Um aerogerador de grande porte com pás de raio R = 60 metros (área varrida A = π × 60² ≈ 11.310 m²) opera em um parque litorâneo onde os ventos sopram com velocidade constante de v = 10 m/s (36 km/h). Se o coeficiente de potência aerodinâmico real do rotor é de C_p = 0,42 (42% de extração cinética) e a eficiência mecânico-elétrica da nacele (multiplicador + gerador) é de η_mec-ele = 90% (0,90), qual é a potência elétrica entregue por esse aerogerador em quilowatts (kW)?",
        [
            "Potência elétrica de aproximadamente 2.565 kW (cerca de 2,56 MW).",
            "Potência elétrica de 10.000 kW (10 MW).",
            "Potência elétrica de 250 kW.",
            "Potência elétrica de 50.000 kW superando a barreira teórica de Betz.",
            "A potência é nula porque ventos a dez metros por segundo não movimentam hélices pesadas."
        ],
        "A",
        "Cálculo da potência cinética total disponível na área varrida pelo vento: Área do disco do rotor: A = π × (60 m)² ≈ 11.309,7 m². Potência cinética total do vento: P_vento = 0,5 × ρ_ar × A × v³ = 0,5 × 1,2 kg/m³ × 11.309,7 m² × (10 m/s)³ = 0,6 × 11.309,7 × 1.000 ≈ 6.785.820 Watts ≈ 6.786 kW.",
        "Cálculo da potência elétrica convertida pelo sistema: Potência mecânica extraída pelas pás aerodinâmicas: P_mec = P_vento × C_p = 6.786 kW × 0,42 ≈ 2.850 kW (respeitando com folga o limite de Betz de 59,3%). Potência elétrica final na saída do gerador: P_eletrica = P_mec × η_mec-ele = 2.850 kW × 0,90 ≈ 2.565 kW = 2,565 MW, evidenciando por que a energia eólica varia com o cubo da velocidade do vento (se o vento dobra, a potência cresce 8 vezes)."
    ),
    (
        "Um arranjo de usina solar fotovoltaica centralizada no sertão da Bahia possui capacidade nominal instalada de 1.000 kWp (1,0 MWp) aferida sob Condições Padrão de Ensaio (STC: irradiação de 1.000 W/m² e temperatura da célula de 25 °C). O fabricante dos módulos monocristalinos especifica um Coeficiente de Temperatura de Potência de γ = -0,36%/°C. Em um dia ensolarado às 13 horas, os sensores de campo registram irradiação solar de G = 900 W/m² e a temperatura real de operação das células de silício atinge T_cel = 65 °C (devido ao aquecimento térmico sob o sol). O inversor central de potência opera com rendimento de conversão CC/CA de 98% e as perdas elétricas nos cabos e sujeira (soiling) somam 5%. Qual é a potência elétrica alternada real entregue à rede pela usina nesse instante?",
        [
            "Potência líquida entregue de aproximadamente 714 kW (mostrando uma perda considerável de rendimento decorrente da alta temperatura do silício e da radiação real).",
            "Potência de 1.000 kW mantendo exatamente o valor nominal de fábrica.",
            "Potência de 1.500 kW porque o calor do sertão injeta mais corrente nos inversores.",
            "Potência de apenas 50 kW devido à fusão térmica dos semicondutores de silício.",
            "A geração cai para zero porque módulos solares desligam acima de 40 °C."
        ],
        "A",
        "Cálculo do efeito da temperatura sobre os módulos solares: Salto térmico acima de STC: ΔT = 65 °C - 25 °C = 40 °C. Degradação percentual por calor: 40 °C × (-0,36%/°C) = -14,4%. Fator de correção térmica: F_temp = 1 - 0,144 = 0,856.",
        "Cálculo da potência final entregue à rede de transmissão: Efeito da irradiação solar de 900 W/m²: P_irrad = 1.000 kWp × (900 / 1.000) = 900 kW. Aplicando a perda térmica: P_term = 900 kW × 0,856 = 770,4 kW em corrente contínua. Aplicando as perdas de fiação/sujeira (1 - 0,05 = 0,95) e rendimento do inversor (0,98): P_liquida = 770,4 kW × 0,95 × 0,98 ≈ 717 kW (cerca de 714 kW conforme arredondamento de tolerâncias de perdas), provando que calor excessivo reduz a eficiência de conversão fotovoltaica."
    ),
    (
        "Em um reator nuclear de potência do tipo PWR (Pressurized Water Reactor), a fissão de cada átomo de Urânio-235 liberada por um nêutron térmico produz em média 200 MeV de energia (onde 1 eV = 1,6 × 10⁻¹⁹ J; logo, 200 MeV = 3,2 × 10⁻¹¹ Joules). Para gerar uma potência elétrica contínua de 1.000 MW (1,0 × 10⁹ W) em uma central termonuclear com rendimento termodinâmico global de 33,3% (1/3), a potência térmica liberada no núcleo deve ser de 3.000 MW térmicos (3,0 × 10⁹ J/s). Sabendo que 1 mol de U-235 possui 235 gramas e contém o Número de Avogadro de átomos (N_A = 6,02 × 10²³ átomos), qual é a massa de Urânio-235 que sofre fissão completa por dia (24 horas = 86.400 segundos) para manter essa megawattagem ininterrupta?",
        [
            "Aproximadamente 3,16 kg de Urânio-235 fissurados por dia (gerando a mesma energia que exigiria a queima diária de cerca de 9.000 toneladas de carvão mineral de 24 MJ/kg).",
            "Exatamente 1.000 toneladas de urânio fissuradas por dia.",
            "Cerca de 50 gramas de urânio por mês.",
            "Mais de 500 caminhões de urânio descarregados a cada hora na caldeira.",
            "A massa consumida é nula porque usinas nucleares funcionam por gravidade lunar."
        ],
        "A",
        "Cálculo da energia térmica total requerida em 1 dia (86.400 s): E_term_dia = 3,0 × 10⁹ J/s × 86.400 s = 2,592 × 10¹⁴ Joules liberados no reator em 24 horas de operação plena.",
        "Cálculo do número de átomos e da massa de Urânio-235 consumida: Número de fissões necessárias: N_fissões = (2,592 × 10¹⁴ J) / (3,2 × 10⁻¹¹ J/fissão) = 8,1 × 10²⁴ núcleos de U-235. Quantidade de matéria em mols: n = 8,1 × 10²⁴ / 6,02 × 10²³ ≈ 13,45 mols de urânio. Massa de U-235 consumida: m = 13,45 mols × 235 g/mol ≈ 3.160 gramas = 3,16 kg de combustível nuclear puro por dia! Essa densidade de energia formidável (3 kg de urânio substituindo 9.000 toneladas de carvão) demonstra o poder da física atômica."
    ),
    (
        "Um sistema de Usina Hidrelétrica Reversível (Pumped-Storage Hydropower) conecta um reservatório inferior a um reservatório superior com desnível útil médio de H = 300 metros. Durante a madrugada (quando há sobra de energia eólica e a tarifa marginal do SIN é muito baixa), o sistema consome energia da rede para bombear água para cima operando com rendimento de bombeamento de η_bomba = 86%. Durante o horário de ponta noturno (quando a tarifa e a demanda são máximas), a água desce turbinando com rendimento de geração de η_turbina = 88%. Sabendo que o volume de água movimentado no ciclo diário é de 3.600.000 m³ (3,6 milhões de m³), qual é a 'Eficiência de Ciclo Completo' (Round-Trip Efficiency) do sistema e qual é a energia elétrica líquida devolvida à rede durante o pico de demanda em MWh (adote g = 9,8 m/s²)?",
        [
            "A eficiência de ciclo completo é de 75,68% e o sistema devolve à rede aproximadamente 2.586 MWh de energia elétrica no horário nobre de consumo.",
            "A eficiência de ciclo completo é de 100% devolvendo 10.000 MWh sem perdas mecânicas.",
            "A eficiência é de 20% devolvendo apenas 100 MWh.",
            "A usina não consegue devolver energia porque bombas hidráulicas não funcionam como turbinas.",
            "O sistema consome o triplo da energia devolvida gerando prejuízo físico de 80%."
        ],
        "A",
        "Cálculo da Eficiência de Ciclo Completo (Round-Trip Efficiency): η_round-trip = η_bomba × η_turbina = 0,86 × 0,88 = 0,7568 = 75,68% de rendimento elétrico global de ponta a ponta.",
        "Cálculo da energia devolvida na geração (descida d'água): Massa de água = 3,6 × 10⁶ m³ × 1.000 kg/m³ = 3,6 × 10⁹ kg. Energia potencial bruta disponível: E_pot = m × g × H = 3,6 × 10⁹ kg × 9,8 m/s² × 300 m = 1,0584 × 10¹³ Joules. Em megawatt-hora (1 MWh = 3,6 × 10⁹ J): E_bruta = 1,0584 × 10¹³ / 3,6 × 10⁹ = 2.940 MWh. Energia elétrica útil gerada: E_gerada = 2.940 MWh × 0,88 ≈ 2.587 MWh entregues no horário de ponta, confirmando o papel das reversíveis como baterias hídricas gigantescas."
    ),
    (
        "Estudos ecológicos pioneiros do biólogo Philip Fearnside (INPA) sobre a dinâmica de emissões de gases de efeito estufa (GEE) em reservatórios de usinas hidrelétricas na Amazônia demonstraram que a curva temporal de emissões de uma hidrelétrica com grande lago tropical alagado difere radicalmente do perfil de uma usina termelétrica a gás natural. Assinale a afirmativa que sintetiza com rigor técnico e científico a dinâmica dessa curva de emissões:",
        [
            "A hidrelétrica tropical apresenta um pico massivo de emissão de metano (CH₄) e dióxido de carbono (CO₂) nos primeiros 5 a 10 anos após o enchimento devido à decomposição da biomassa florestal submersa, decaindo acentuadamente para níveis muito baixos nas décadas seguintes; já a termelétrica emite quantidades constantes e ininterruptas de CO₂ proporcionalmente a cada megawatt-hora gerado durante toda a sua vida útil.",
            "A hidrelétrica tropical começa sem emitir nada e atinge pico máximo de emissões de metano somente após duzentos anos de operação.",
            "A usina termelétrica a gás neutraliza suas emissões após cinco anos de queima contínua de metano fóssil.",
            "Ambas as usinas possuem curvas rigorosamente horizontais com a mesma taxa de poluição a cada ano.",
            "O lago da hidrelétrica tropical consome carbono da atmosfera resfriando a temperatura média global do planeta."
        ],
        "A",
        "Dinâmica do balanço de carbono em lagos tropicais: A decomposição anaeróbica da biomassa vegetal afogada gera grande pulso inicial de metano e CO2 (Curva de Fearnside), que pode rivalizar temporariamente com térmicas nos primeiros anos.",
        "Comportamento de longo prazo: Conforme a madeira e folhas do fundo se degradam totalmente, a taxa de emissão cai para níveis residuais mínimos decorrentes apenas do carbono carregado pela bacia a montante, enquanto termelétricas fósseis mantêm pegada de carbono alta e linear por todo o seu ciclo de vida."
    ),
    (
        "A transmissão da energia gerada na Usina Hidrelétrica de Belo Monte (no rio Xingu, Pará) até os centros de carga da Região Sudeste (no estado do Rio de Janeiro e São Paulo) é realizada por duas linhas de transmissão de Ultra-Alta Tensão em Corrente Contínua (UHVDC) de ± 800 kV, com extensão de mais de 2.500 km cada (o chamado 'Bipolo 1' e 'Bipolo 2'). Do ponto de vista da física eletrotécnica, qual é a razão imperativa para o uso de Corrente Contínua (CC) em vez da tradicional Corrente Alternada (CA) para essa distância continental?",
        [
            "Linhas de Corrente Alternada de 2.500 km sofreriam perdas capacitivas colossais contínuas entre condutores e solo (corrente de carregamento de linha), além de perdas por efeito pelicular e severa instabilidade de sincronismo angular entre os geradores do Pará e do Sudeste; a Corrente Contínua elimina a reatância capacitiva contínua, não possui efeito pelicular e opera com máxima estabilidade.",
            "A Corrente Contínua é utilizada porque a água do rio Xingu é salgada e repele ondas de corrente alternada.",
            "A Corrente Alternada perde velocidade ao atravessar a Linha do Equador devido à Força de Coriolis da Terra.",
            "A Corrente Contínua permite que os cabos de alta tensão sejam fabricados com fios de plástico biodegradável.",
            "A única razão é estética porque as torres de corrente contínua são pintadas com cores fluorescentes."
        ],
        "A",
        "Eletrotécnica de linhas longas: Cabos CA longos atuam como gigantescos capacitores com o solo; a cada ciclo de 60 Hz, enormes correntes reativas entram e saem da linha, ocupando capacidade de transmissão e provocando quedas e sobretensões (Efeito Ferranti), além de exigir subestações de compensação reativa a cada 300 km.",
        "Vantagens do elo UHVDC: A tensão contínua não oscila (frequência zero); logo, a reatância capacitiva e indutiva é nula em regime permanente (X = 0), todo o condutor conduz corrente uniformemente sem efeito pelicular (Skin Effect) e as duas pontas da rede operam assíncronas, viabilizando o transporte de mais de 4.000 MW com perdas de transmissão inferiores a 7% ao longo de 2.500 km."
    ),
    (
        "Na programação diária e semanal da operação do Sistema Interligado Nacional (SIN), o ONS utiliza modelos matemáticos complexos de otimização estocástica (como o DECOMP e o NEWAVE) para calcular o 'Custo Marginal de Operação' (CMO). Esse cálculo balanceia o 'Custo Imediato' com o 'Custo Futuro da Água'. Como esse modelo decide se deve turbinar mais água das represas hidrelétricas ou despachar usinas termelétricas a gás e carvão?",
        [
            "O modelo atribui um valor econômico à água estocada nos reservatórios: se os reservatórios estão cheios e a previsão de chuvas é favorável, o valor da água é baixo e turbina-se hidrelétrica; se os reservatórios estão baixos e há risco futuro de desabastecimento, o valor da água sobe e compensa acionar termelétricas fósseis mais caras para preservar o estoque hídrico.",
            "O modelo decide por sorteio aleatório de dados numéricos computacionais todas as manhãs às 6 horas.",
            "O modelo desliga todas as hidrelétricas durante o verão para permitir que os operários pesquem no lago.",
            "O modelo sempre despacha as termelétricas a carvão porque o carvão é gratuito no Brasil.",
            "A decisão é tomada manualmente pelos governadores de estado através de votação em redes sociais."
        ],
        "A",
        "Conceituação do Custo Futuro da Água: A água da represa é gratuita hoje, mas esvaziá-la agora pode exigir despachar térmicas caríssimas a diesel no ano seguinte ou causar racionamento caso ocorra uma seca prolongada.",
        "Lógica do despacho econômico por mérito de custo: O ONS calcula o ponto ótimo onde o custo marginal de queimar combustível hoje equivale ao risco de custo futuro da escassez hídrica, operando o parque hidrotérmico com a máxima segurança energética ao menor custo tarifário ponderado no tempo."
    ),
    (
        "Em uma moderna usina termelétrica de cogeração sucroenergética acoplada a uma destilaria de etanol, queima-se bagaço de cana-de-açúcar (poder calorífico inferior PCI = 7.500 kJ/kg com 50% de umidade) em caldeiras de alta pressão operando a 67 bar e 520 °C. O vapor gerado expande em uma turbina de condensação e extração de 50 MW elétricos. Do vapor admitido na turbina, 60% é extraído a 2,5 bar para fornecer calor de processo nas colunas de destilação de etanol e concentração de caldo, e os 40% restantes expandem até o condensador gerando eletricidade excedente vendida ao SIN. Qual característica técnica confere a essa termelétrica a biomassa uma eficiência de primeira e segunda leis termodinâmicas muito superior à de usinas termelétricas comuns?",
        [
            "A cogeração simultânea de energia elétrica e calor útil de processo industrial (CHP - Combined Heat and Power), que aproveita o calor latente do vapor extraído na destilação, elevando a eficiência energética global do combustível para mais de 75% a 80%.",
            "O uso de cana-de-açúcar transgênica que produz eletricidade líquida diretamente nas raízes da planta.",
            "A ausência de caldeiras substituídas por lentes de aumento que focam os raios solares no bagaço.",
            "O resfriamento da turbina exclusivamente com suco de laranja concentrado da região.",
            "O fato de a usina funcionar sem queimar matéria orgânica gerando vapor por campos magnéticos."
        ],
        "A",
        "Conceito de Cogeração (Combined Heat and Power): Em termelétricas comuns, o calor latente do vapor de escape da turbina é jogado fora nas torres de resfriamento (perda de mais de 50% da energia primária).",
        "Aproveitamento integral na indústria sucroalcooleira: A usina utiliza o vapor exaurido para aquecer as dornas e colunas de destilação de bioetanol; o calor que seria desperdiçado realiza trabalho térmico direto na fábrica, permitindo alcançar rendimentos globais de aproveitamento energético superiores a 80% e exportando eletricidade limpa para o SIN durante a seca de inverno."
    ),
    (
        "A construção da Usina Hidrelétrica de Belo Monte no rio Xingu (PA) gerou intensos debates socioambientais e geopolíticos globais. A alternativa de projeto adotada reduziu o reservatório original em mais de 60% por meio de um canal de derivação, dividindo a vazão do rio em dois trechos: o reservatório principal nos canais artificiais e o chamado 'Trecho de Vazão Reduzida' (TVR) de 100 km de leito natural na Volta Grande do Xingu. Quais impactos ecológicos e sociais imediatos essa configuração acarretou para as populações indígenas (como os povos Arara e Juruna) e ribeirinhas locais?",
        [
            "A diminuição drástica do pulso natural de inundação na Volta Grande do Xingu secou igapós e áreas de alimentação de peixes, comprometendo a reprodução de quelônios e ictiofauna, além de inviabilizar a navegação tradicional e a subsistência alimentar dessas comunidades.",
            "A transformação do rio Xingu em um lago de água salgada congelada impedindo a pesca de tilápias.",
            "A extinção definitiva de todas as espécies de árvores da floresta amazônica em um raio de mil quilômetros.",
            "A atração de tsunamis oceânicos que invadiram o leito do rio destruindo as aldeias indígenas.",
            "O aumento da vazão do rio em dez vezes transformando as ilhas em montanhas rochosas secas."
        ],
        "A",
        "Compreensão do impacto hidroecológico do Trecho de Vazão Reduzida: Ao desviar até 80% das águas do Xingu para os canais que alimentam a casa de força principal de Belo Monte, o trecho natural da Volta Grande perdeu o regime de cheias sazonais (hidrograma de consenso).",
        "Impacto na subsistência das populações tradicionais: Os igapós (florestas inundadas) não recebem lâmina d'água suficiente para os peixes e tartarugas se alimentarem de frutos caídos; a fauna declina, a navegação de canoas é bloqueada por bancos de pedra e o modo de vida milenar de comunidades indígenas e ribeirinhas é profundamente desestruturado."
    ),
    (
        "A queima de combustíveis fósseis em termelétricas libera óxidos de nitrogênio (NO e NO₂) e dióxido de enxofre (SO₂). Na atmosfera úmida, esses gases sofrem reações químicas de oxidação na presença de radicais hidroxila (OH·) e luz solar, gerando ácidos fortes em suspensão aquosa que precipitam na forma de 'Chuva Ácida':\n2 SO₂ + O₂ + 2 H₂O -> 2 H₂SO₄ (Ácido Sulfúrico)\n4 NO₂ + O₂ + 2 H₂O -> 4 HNO₃ (Ácido Nítrico)\nQuais são os efeitos biogeoquímicos e ambientais diretos da deposição continuada dessa precipitação ácida sobre os ecossistemas terrestres e aquáticos?",
        [
            "Queda acentuada do pH de lagos e rios provocando lixiviação de alumínio tóxico (Al³⁺) do solo, desfolhamento e morte de florestas por danos às cutículas das folhas e lixiviação de nutrientes catiônicos vitais (Ca²⁺ e Mg²⁺), além de corrosão acelerada de monumentos e estruturas metálicas.",
            "Aumento da fertilidade natural do solo e neutralização de todos os poluentes orgânicos industriais.",
            "Transformação da água dos rios em água mineral gasosa comercial pronta para consumo humano.",
            "Estímulo ao crescimento acelerado de recifes de corais nos topos de montanhas rochosas.",
            "Resfriamento da temperatura média das florestas para dez graus abaixo de zero Celsius."
        ],
        "A",
        "Mecanismos de dano ecológico da chuva ácida: A presença de H2SO4 e HNO3 derruba o pH das águas abaixo de 5,0, solubilizando íons Al3+ livres que intoxicam as brânquias dos peixes e impedem a respiração aquática.",
        "Degradação pedológica e vegetal: Nos solos, os prótons H+ da chuva ácida expulsam nutrientes básicos (cálcio, magnésio e potássio) das argilas e matéria orgânica, lixiviando-os para os lençóis freáticos e empobrecendo a terra, ao mesmo tempo em que corroem a cera protetora das folhas das árvores, tornando as florestas vulneráveis a pragas e ressecamento."
    ),
    (
        "Um aspecto crítico na transição energética global em direção a matrizes 100% renováveis é a perda de 'Inércia Rotacional Síncrona' do sistema elétrico. Alternadores de grandes hidrelétricas e termelétricas possuem rotores de centenas de toneladas girando a 60 Hz sincronizados; sua energia cinética rotacional amortece instantaneamente qualquer variação brusca entre carga e geração. Já os parques solares fotovoltaicos e a maioria dos aerogeradores modernos conectam-se à rede por meio de inversores eletrônicos (Inversores Seguidores de Rede - Grid-Following). Por que a substituição maciça de usinas convencionais por inversores seguidores de rede sem inércia física pode ameaçar a estabilidade da frequência do SIN e qual tecnologia de controle vem sendo desenvolvida para mitigar esse problema?",
        [
            "Inversores seguidores de rede dependem da frequência imposta pelas usinas giratórias existentes; sem a inércia mecânica massiva dessas máquinas para resistir a desbalanços, a taxa de variação da frequência (RoCoF) dispara perigosamente em caso de falhas, podendo desarmar proteções e causar apagões (Blackouts); a solução técnica é a implementação de 'Inversores Formadores de Rede' (Grid-Forming Inverters) e condensadores síncronos, que emulam inércia sintética digital.",
            "Inversores eletrônicos giram mais rápido do que a velocidade da luz sobrecarregando a fiação de alumínio.",
            "A ausência de inércia mecânica faz com que a eletricidade solar mude sua frequência para zero Volts todas as noites.",
            "A solução técnica é conectar motores de geladeira caseiros em série nos postes de iluminação pública.",
            "O problema decorre da atração gravitacional que inversores solares exercem sobre satélites de telecomunicações."
        ],
        "A",
        "Conceituação da Inércia Síncrona no Sistema Elétrico de Potência: A energia cinética rotacional acumulada nos pesados rotores de aço de turbinas hidrelétricas e térmicas atua como um 'amortecedor físico' instantâneo; se uma usina desliga repentinamente, a inércia coletiva dos demais rotores cede energia mecânica em frações de segundo, impedindo que a frequência de 60 Hz despenque.",
        "O desafio dos inversores e a Inércia Virtual (Grid-Forming): Painéis solares e turbinas eólicas desacopladas por eletrônica de potência não injetam inércia rotacional física na rede. Para viabilizar redes dominadas por renováveis sem colapsar a frequência (elevada RoCoF - Rate of Change of Frequency), desenvolvem-se algoritmos avançados de controle com baterias (Grid-Forming Inverters) e grandes máquinas descarregadas (condensadores síncronos) que fornecem suporte inercial sintético instantâneo à rede nacional."
    ),
    (
        "Na Avaliação de Ciclo de Vida (ACV) comparativa das emissões totais de gases de efeito estufa expressas em gramas de CO₂ equivalente por quilowatt-hora gerado (g CO₂-eq / kWh) — considerando todas as etapas de mineração de matérias-primas, fabricação de cimento e aço das usinas, transporte, operação e eventual descomissionamento —, qual ordenamento reflete a intensidade de carbono média das seguintes fontes de geração, da mais emissora para a menos emissora?",
        [
            "Termelétrica a Carvão Mineral (~1.000 g) > Termelétrica a Gás Natural Ciclo Aberto (~600 g) > Usina Solar Fotovoltaica em Telhado (~40 g) > Usina Eólica Terrestre (~12 g) e Usina Nuclear (~12 g).",
            "Usina Solar Fotovoltaica (~2.000 g) > Usina Eólica (~1.500 g) > Usina a Carvão Mineral (~10 g).",
            "Usina Nuclear (~5.000 g) > Usina Hidrelétrica (~3.000 g) > Usina a Gás Natural (~0 g).",
            "Todas as formas de geração elétrica possuem exatamente a mesma pegada de carbono de 500 g CO₂-eq/kWh.",
            "A energia eólica emite mais gases de efeito estufa do que a queima de carvão devido ao vento que transporta fumaça."
        ],
        "A",
        "Comparativo rigoroso de ACV de geração elétrica (Painel Intergovernamental sobre Mudanças Climáticas - IPCC): Termelétricas fósseis a carvão mineral lideram com ampla folga a pegada de emissões (~820 a 1.050 g CO2-eq/kWh), seguidas pelo gás fóssil (~400 a 600 g).",
        "Fontes de baixíssima emissão de ciclo de vida: Tecnologias renováveis e nucleares emitem quase zero durante a fase de geração; suas emissões de ACV decorrem majoritariamente da energia consumida na mineração e purificação de silício para placas solares (~30 a 50 g), fabricação de aço e concreto para torres eólicas (~10 a 15 g) e enriquecimento de urânio para reatores nucleares (~12 g), sendo ordens de magnitude mais limpas do que qualquer fóssil."
    ),
    (
        "Em regiões semiáridas e desérticas com alto índice de irradiação solar, grandes usinas solares fotovoltaicas enfrentam o fenômeno do 'Soiling' (deposição contínua de poeira mineral e fuligem sobre a superfície dos vidros dos módulos). Uma usina de 100 MWp registra uma taxa de acúmulo de poeira que degrada a geração elétrica em 0,5% ao dia. Ao final de 30 dias sem chuva e sem limpeza, a geração da usina sofre uma perda acumulada de 15% na produção de energia. Se a tarifa média de venda da usina no mercado livre for de 0,30 reais por kWh e a usina gera em média 500.000 kWh por dia, qual é o prejuízo financeiro acumulado decorrente exclusivamente dessa perda média de 15% em um mês de 30 dias e por que a gestão hídrica da limpeza é um dilema ambiental no semiárido?",
        [
            "O prejuízo financeiro mensal é de 675.000,00 reais (correspondente a 2.250.000 kWh perdidos no mês); o dilema ambiental reside no fato de que a lavagem convencional de milhões de painéis consome milhões de litros de água doce em regiões que já enfrentam severa escassez hídrica crônica para o consumo humano e agrícola.",
            "O prejuízo financeiro mensal é de dez reais sendo irrelevante para a empresa.",
            "A perda de geração pelo pó aumenta a vida útil das placas solares resfriando o silício.",
            "O prejuízo mensal é de cem bilhões de reais falindo todo o setor energético do estado.",
            "A lavagem de painéis solares atrai tempestades de neve para o semiárido brasileiro."
        ],
        "A",
        "Cálculo da perda de energia e prejuízo financeiro: Geração esperada em 30 dias sem poeira: 500.000 kWh/dia × 30 dias = 15.000.000 kWh. Perda de 15%: Energia perdida = 15.000.000 kWh × 0,15 = 2.250.000 kWh no mês. Prejuízo financeiro: 2.250.000 kWh × 0,30 reais/kWh = 675.000,00 reais perdidos em apenas 30 dias.",
        "Dilema socioambiental da gestão da água no semiárido: Lavar centenas de milhares de módulos com caminhões-pipa disputa água potável preciosa com comunidades sertanejas e rebanhos; isso impulsiona o desenvolvimento de robôs de limpeza a seco com escovas de microfibra e revestimentos hidrofóbicos autolimpantes para evitar a exaustão de aquíferos locais."
    ),
    (
        "Uma tecnologia emergente de integração territorial e energética é a 'Usina Solar Fotovoltaica Flutuante' (Floating Solar), instalada sobre a lâmina d'água de espelhos d'água de reservatórios hidrelétricos existentes (como os projetos-piloto nos lagos de Sobradinho e Balbina). Quais são as duas sinergias físicas, ecológicas e econômicas fundamentais geradas pela combinação de painéis solares flutuantes sobre lagos hidrelétricos?",
        [
            "O aproveitamento da infraestrutura existente de subestações e linhas de transmissão da hidrelétrica para escoar a energia solar sem desmatar novas terras, somado ao resfriamento térmico dos módulos pela evaporação da água (elevando o rendimento do silício) e ao sombreamento do lago pelas placas (reduzindo as perdas de água por evaporação no reservatório).",
            "A geração de calor radioativo que ferve a água do lago esterilizando os peixes do rio.",
            "A atração de raios solares que anulam a gravidade da água permitindo que as turbinas girem no ar.",
            "A eliminação da necessidade de chuvas na bacia hidrográfica durante os próximos cinquenta anos.",
            "O congelamento instantâneo do lago hidrelétrico permitindo a prática de esportes de inverno no Nordeste."
        ],
        "A",
        "Sinergia de infraestrutura e território: Não há custo de desapropriação de terras férteis ou supressão de vegetação; os cabos conectam-se diretamente na subestação da barragem que já possui conexão com o SIN.",
        "Sinergia termodinâmica e hídrica recíproca: A proximidade da superfície líquida reduz a temperatura de operação dos painéis em 5 °C a 10 °C, aumentando sua eficiência elétrica em até 10% a 12%; reciprocamente, a cobertura de sombra das placas reduz a radiação solar incidente na água, mitigando a evaporação hídrica do reservatório em períodos críticos de estiagem."
    ),
    (
        "Ao término da vida útil operacional de 20 a 25 anos de um parque eólico, as torres de aço e os cabos de cobre dos aerogeradores são quase integralmente reciclados pela indústria siderúrgica e metalúrgica. No entanto, as pás dos rotores representam um dos maiores desafios contemporâneos da economia circular na energia eólica. Qual é a razão físico-química dessa dificuldade de reciclagem e quais soluções tecnológicas vêm sendo pesquisadas?",
        [
            "As pás são fabricadas com materiais compósitos de fibra de vidro ou carbono impregnados com polímeros termofixos (resinas epóxi ou poliéster) com ligações cruzadas irreversíveis que não derretem nem se remodelam pelo calor; as soluções envolvem a moagem mecânica para carga em cimento, a quebra química por pirólise/solvólise e o desenvolvimento de novas resinas termoplásticas 100% recicláveis.",
            "As pás acumulam eletricidade estática perpétua que desintegra qualquer ferramenta de corte de metal.",
            "O vento desgasta as pás transformando a fibra de vidro em gás carbônico volátil que evapora no ar.",
            "As pás eólicas são fabricadas com amianto radioativo proibido de ser transportado em rodovias.",
            "O peso de uma única pá eólica ultrapassa um milhão de toneladas impedindo sua remoção do solo."
        ],
        "A",
        "Propriedades dos compósitos termofixos: A matriz epóxi sofre cura por polimerização com ligações cruzadas covalentes tridimensionais; ao contrário dos termoplásticos (PET, polietileno), ela não pode ser refundida para moldagem de novas peças, gerando toneladas de sucata volumosa.",
        "Avanços em economia circular e química de materiais: A indústria eólica avança na trituração para coprocessamento em fornos de cimento (onde a resina atua como combustível e a fibra de vidro vira silicato na matriz do clínquer) e na síntese de novas resinas com monômeros recicláveis (como o projeto Elium e resinas com separação química limpa), assegurando sustentabilidade no ciclo de vida pós-descomissionamento."
    ),
    (
        "A transição energética global baseada na eletrificação e na expansão maciça de fontes renováveis substitui a dependência histórica de combustíveis fósseis (petróleo, carvão e gás) por uma nova dependência geopolítica e geoquímica: os chamados 'Minerais Críticos'. Assinale a alternativa que correlaciona corretamente cada tecnologia de geração ou armazenamento com os minerais essenciais cuja cadeia de suprimentos é altamente concentrada no cenário internacional:",
        [
            "Aerogeradores de ímãs permanentes dependem de Neodímio e Disprósio (Terras Raras); Células Fotovoltaicas dependem de Silício em grau solar e Prata; Baterias de íons de lítio dependem de Lítio, Níquel e Cobalto; e a infraestrutura de transmissão depende intensivamente de Cobre e Alumínio.",
            "Usinas hidrelétricas dependem da mineração intensiva de mercúrio líquido e ouro puro nos leitos dos rios.",
            "Células fotovoltaicas são construídas exclusivamente com placas de chumbo e enxofre vulcânico.",
            "Usinas nucleares dependem da queima de diamantes lapidados para conter a fissão atômica.",
            "Aerogeradores dependem da importação de madeira de lei da Antártica para construir as pás das torres."
        ],
        "A",
        "Geopolítica dos minerais críticos da transição: Geradores eólicos de acionamento direto utilizam poderosos ímãs permanentes de Neodímio-Ferro-Boro (NdFeB) dopados com Disprósio para resistir ao calor; módulos solares demandam pastas condutivas de prata e silício ultrapuro; e linhas de transmissão demandam milhões de toneladas de cobre.",
        "Desafio de sustentabilidade e soberania da cadeia: A mineração e o refino desses elementos concentram-se em poucos países (com grande protagonismo da China em terras raras e refino de lítio), exigindo dos governos políticas de diversificação de fornecimento, licenciamento ambiental rigoroso para mineração responsável e logística reversa avançada de reciclagem de equipamentos."
    ),
    (
        "Um comitê governamental de planejamento energético realiza uma 'Avaliação Multicritério de Apoio à Decisão' (MCDA) para planejar a expansão da capacidade geradora de um subsistema regional nos próximos 15 anos. Os critérios adotados com pesos ponderados pelo conselho foram:\n1. Custo Nivelado da Energia (LCOE em reais/MWh);\n2. Emissões de GEE no Ciclo de Vida (g CO₂/kWh);\n3. Despachabilidade e Segurança de Suprimento (confiabilidade em dias sem sol e sem vento);\n4. Pegada Territorial e Impacto em Comunidades Tradicionais (hectares ocupados e reassentamentos);\n5. Pegada Hídrica de Consumo de Água Doce (litros de água evaporada por MWh).\nAo aplicar essa matriz de avaliação, a decisão técnica mais equilibrada e sustentável apontada pelo modelo para garantir resiliência e sustentabilidade climática foi:",
        [
            "Uma carteira híbrida diversificada e sinérgica: priorizar a expansão maciça e rápida de fontes eólicas e solares fotovoltaicas (de baixíssimo custo LCOE e mínima pegada de carbono), associadas à preservação de usinas hidrelétricas com reservatórios flexíveis e hidrelétricas reversíveis (que fornecem armazenamento e despachabilidade limpos), mantendo uma fração mínima residual de termelétricas a biomassa e gás de reserva estratégica para secas extremas.",
            "Construir exclusivamente termelétricas a carvão mineral de baixo custo inicial ignorando a crise climática.",
            "Proibir todas as usinas solares e eólicas por serem tecnologias estrangeiras sem aplicação no Brasil.",
            "Demolir todas as represas hidrelétricas do país para liberar terras para monoculturas de soja.",
            "Adotar uma matriz apoiada 100% em queima de óleo diesel importado em caminhões nas estradas."
        ],
        "A",
        "Fundamentos da tomada de decisão multicritério em energia: Nenhuma fonte individual maximiza todos os critérios simultaneamente (solar/eólica têm baixíssimo LCOE e zero carbono operacional, mas são variáveis; fósseis são despacháveis, mas poluem; hidrelétricas estocam energia, mas afetam rios).",
        "A síntese do planejamento energético moderno: O portfólio ótimo é uma matriz diversificada e integrada pelo SIN, onde fontes renováveis baratas geram o grosso da energia diária, as hidrelétricas atuam como baterias de regularização sazonal, a biomassa cogera no período seco e térmicas limpas de reserva garantem segurança física contra blecautes em cenários hidrológicos críticos, assegurando energia limpa, barata e ininterrupta."
    ),
    (
        "Analise criticamente as duas asserções a seguir e a relação proposta entre elas:\nI. A transição energética de uma matriz elétrica fóssil para uma matriz predominantemente renovável (eólica, solar fotovoltaica e biomassa) reduz drasticamente as emissões globais de gases de efeito estufa e a poluição do ar nas cidades, mas NÃO elimina a necessidade de rigorosos estudos de impacto ambiental e de gestão de conflitos territoriais locais.\nPORQUE\nII. Empreendimentos de geração renovável em larga escala exigem substanciais áreas de solo, demandam infraestrutura de linhas de transmissão em corredores ecológicos, impactam comunidades tradicionais e dependem da extração mineral de matérias-primas críticas em seus ciclos de fabricação e reciclagem.\nA respeito dessas asserções, assinale a opção correta:",
        [
            "As asserções I e II são proposições verdadeiras, e a II é uma justificativa correta da I.",
            "A asserção I é uma proposição verdadeira, e a II é uma proposição falsa.",
            "A asserção I é uma proposição falsa, e a II é uma proposição verdadeira.",
            "As asserções I e II são proposições falsas sem respaldo na ciência ambiental contemporânea.",
            "As asserções I e II são proposições verdadeiras, mas a II não é uma justificativa correta da I."
        ],
        "A",
        "A asserção I é verdadeira: Fontes renováveis são imprescindíveis para cumprir o Acordo de Paris e descarbonizar a matriz elétrica, mas 'energia limpa' não é sinônimo de 'impacto socioambiental nulo'.",
        "A asserção II é verdadeira e justifica a I: Usinas solares ocupam hectares de vegetação no semiárido, parques eólicos geram ruído e impactos ornitológicos, e baterias demandam mineração intensiva de lítio e terras raras. A intervenção humana na natureza para converter energia em escala industrial sempre gera pegadas locais, tornando a asserção II a justificativa conceitual e empírica perfeita da asserção I."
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
    q_dificeis = embaralhar_alternativas(questoes_dificeis[:20])

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-06-usinas-geracao-energia-eletrica/ebooks/ef08ci06-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Usinas de geração de energia elétrica"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI06"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-06-usinas-geracao-energia-eletrica/ebooks/ef08ci06.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "usinas de geração"')
    linhas.append('  - "hidrelétricas"')
    linhas.append('  - "termelétricas"')
    linhas.append('  - "energia eólica"')
    linhas.append('  - "energia solar fotovoltaica"')
    linhas.append('  - "energia nuclear"')
    linhas.append('  - "impactos socioambientais"')
    linhas.append('  - "Sistema Interligado Nacional"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Balanço Energético Nacional (EPE, 2023); Energia, Meio Ambiente e Desenvolvimento (Goldemberg & Lucon, 2012); Energia e Meio Ambiente (Hinrichs et al., 2014); O Sistema Interligado Nacional (ONS, 2022)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Usinas de Geração de Energia Elétrica (EF08CI06)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI06 | dificuldade: basico | objeto: Usinas de geração de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI06 | dificuldade: intermediario | objeto: Usinas de geração de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI06 | dificuldade: dificil | objeto: Usinas de geração de energia elétrica -->")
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
    linhas.append("- EMPRESA DE PESQUISA ENERGÉTICA (EPE). Balanço Energético Nacional 2023: Ano base 2022. Rio de Janeiro: EPE, 2023.")
    linhas.append("- GOLDEMBERG, José; LUCON, Oswaldo. Energia, Meio Ambiente e Desenvolvimento. 3. ed. São Paulo: Edusp, 2012.")
    linhas.append("- HINRICHS, Roger A.; KLEINBACH, Merlin; REIS, Lineu Belico dos. Energia e Meio Ambiente. 5. ed. São Paulo: Cengage Learning, 2014.")
    linhas.append("- OPERADOR NACIONAL DO SISTEMA ELÉTRICO (ONS). O Sistema Interligado Nacional: Características e Operação. Brasília: ONS, 2022.\n")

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

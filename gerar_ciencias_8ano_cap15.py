# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 8º Ano
Capítulo 15: Previsão do Tempo e Variáveis Meteorológicas
Código BNCC: EF08CI15
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import os
import random
import re
import subprocess

questoes_basicas = [
    (
        "Qual é a diferença conceitual fundamental entre 'tempo meteorológico' e 'clima'?",
        [
            "Tempo meteorológico é o estado momentâneo da atmosfera em um local e instante específicos; clima é o padrão médio do comportamento do tempo analisado ao longo de pelo menos 30 anos de observações.",
            "Tempo meteorológico refere-se ao calor do verão e clima refere-se exclusivamente ao frio do inverno.",
            "Tempo é a hora marcada pelo relógio e clima é a quantidade de chuva que cai em um balde.",
            "Não existe nenhuma diferença entre os dois termos, sendo rigorosamente sinônimos na física.",
            "Tempo meteorológico só existe nos continentes e o clima ocorre apenas sobre os oceanos."
        ],
        "A",
        "Tempo versus Clima: O tempo atmosférico é dinâmico e varia a cada hora ou dia (ex: 'hoje está chovendo e frio em Curitiba'); o clima expressa a síntese estatística das variáveis meteorológicas ao longo de décadas (normais climatológicas da OMM)."
    ),
    (
        "Qual instrumento meteorológico é utilizado para medir a pressão atmosférica do ar?",
        [
            "Barômetro.",
            "Anemômetro.",
            "Pluviômetro.",
            "Termômetro de máxima e mínima.",
            "Heliógrafo."
        ],
        "A",
        "Barômetro: Inventado por Evangelista Torricelli em 1643, mede a força exercida pelo peso da coluna de ar atmosférico por unidade de área, expressa em hectopascais (hPa) ou milímetros de mercúrio (mmHg)."
    ),
    (
        "O que indica a ocorrência de uma queda contínua e acentuada na pressão atmosférica (tendência barométrica de queda) em uma estação meteorológica?",
        [
            "A aproximação de um centro de baixa pressão, como uma frente meteorológica ou tempestade, indicando provável piora nas condições do tempo com chuvas e ventos.",
            "A chegada garantida de tempo firme, ensolarado e sem nenhuma nuvem no céu.",
            "A paralisação definitiva da rotação do planeta Terra ao redor do Sol.",
            "O congelamento imediato de todos os rios da região em menos de dez minutos.",
            "A ausência total de ar na atmosfera local impedindo a respiração humana."
        ],
        "A",
        "Tendência barométrica: Centros de baixa pressão convergem ar quente e úmido que sobe e condensa; quedas bruscas de pressão antecipam a chegada de instabilidades, frentes frias ou tempestades."
    ),
    (
        "Em monitoramentos meteorológicos aeroportuários e de defesa civil, os técnicos necessitam mensurar a velocidade de deslocamento horizontal dos fluxos de ar para prevenir acidentes com rajadas severas. Qual equipamento com três conchas semiesféricas rotativas instaladas sobre um eixo vertical cumpre essa função?",
        [
            "Anemômetro de Robinson.",
            "Piranômetro de radiação global.",
            "Tubo de Pitot estático.",
            "Sensor óptico de ponto de orvalho.",
            "Nefoscópio de espelho refletor."
        ],
        "A",
        "Anemômetro de Robinson: Instrumento mecânico constituído por pás ou conchas hemisféricas dispostas simetricamente que giram com velocidade angular proporcional à rapidez do vento, registrando valores em nós (knots) ou m/s."
    ),
    (
        "Em meteorologia, o que significa a medida de '1 milímetro (1 mm) de chuva' registrada por um pluviômetro?",
        [
            "Equivale ao volume de exatamente 1 litro de água de chuva acumulado sobre uma superfície plana horizontal de 1 metro quadrado de área.",
            "Significa que a água do mar subiu um metro de altura em todas as praias do país.",
            "Representa a quantidade de água que evapora de uma chaleira fervente em um segundo.",
            "Equivale a dez mil litros de água de chuva por centímetro quadrado de solo.",
            "Significa que caiu apenas uma única gota microscópica de água em toda a cidade."
        ],
        "A",
        "Cálculo volumétrico da precipitação: Uma lâmina de água de 1 mm de espessura (10⁻³ m) sobre uma área de 1 m² corresponde a um volume de V = 1 m² * 10⁻³ m = 10⁻³ m³ = 1 decímetro cúbico = 1 litro de água."
    ),
    (
        "O que representa a 'Umidade Relativa do Ar' (UR)?",
        [
            "A razão percentual entre a quantidade real de vapor d'água presente no ar e a quantidade máxima que o ar conseguiria reter na mesma temperatura antes de atingir a saturação (100%).",
            "A quantidade de água líquida que escorre pelos canos de abastecimento das cidades.",
            "O percentual de oxigênio presente na água da chuva coletada pelas estações.",
            "O número de nuvens observadas no céu dividido pelo número de dias da semana.",
            "A temperatura máxima da água dos oceanos medida ao meio-dia."
        ],
        "A",
        "Conceito de Umidade Relativa: Expressa quão próximo o ar está da saturação; quando atinge 100%, o ar não consegue mais reter vapor na forma gasosa sob aquela temperatura, iniciando a condensação (nevoeiro, orvalho ou chuva)."
    ),
    (
        "O que é o 'Ponto de Orvalho' (temperatura do ponto de orvalho) na física atmosférica?",
        [
            "A temperatura para a qual o ar precisa ser resfriado, sob pressão constante, para que atinja a saturação completa (100% de umidade relativa) e inicie a condensação de vapor d'água.",
            "A temperatura em que o óleo de cozinha se transforma em sólido no congelador.",
            "O horário em que os pássaros começam a cantar nas árvores ao amanhecer.",
            "A velocidade máxima com que as gotas de orvalho caem das folhas das árvores.",
            "A temperatura em que a água da chuva atinge a fervura espontânea no solo."
        ],
        "A",
        "Temperatura do Ponto de Orvalho (T_d): Medida direta do conteúdo real de vapor d'água no ar; quando a temperatura do ar (T) cai até igualar-se a T_d, ocorre a saturação, formando nevoeiro ou condensando orvalho sobre superfícies resfriadas."
    ),
    (
        "Qual massa de ar que atua sobre o território brasileiro é responsável por episódios de quedas bruscas de temperatura no inverno (as chamadas 'friagens' na Amazônia e geadas no Sul)?",
        [
            "Massa Polar Atlântica (mPa).",
            "Massa Equatorial Continental (mEc).",
            "Massa Tropical Continental (mTc).",
            "Massa Equatorial Atlântica (mEa).",
            "Massa Desértica Africana (mDa)."
        ],
        "A",
        "Massa Polar Atlântica (mPa): Origina-se nas águas subantárticas do Atlântico Sul; no inverno avança pelo interior da bacia do Paraná e planícies centrais, canalizando ar frio até Rondônia, Acre e sul do Amazonas (fenômeno da friagem)."
    ),
    (
        "Qual é a característica marcante da Massa Equatorial Continental (mEc) que se forma sobre a bacia amazônica?",
        [
            "É uma massa de ar quente e extremamente úmida, responsável por gerar chuvas convectivas quase diárias e abastecer o regime chuvoso de grande parte do Brasil no verão.",
            "É uma massa de ar extremamente fria e seca que provoca nevascas no estado do Pará.",
            "É uma massa de ar congelada que se origina sobre as geleiras da Cordilheira dos Andes.",
            "É uma massa de ar sem oxigênio que impede a formação de qualquer tipo de nuvem.",
            "É uma massa de ar formada exclusivamente por poluentes industriais das grandes cidades."
        ],
        "A",
        "Massa Equatorial Continental (mEc): Embora continental, é excepcionalmente úmida devido à colossal evapotranspiração da floresta amazônica e aos rios caudalosos; no verão expande-se sobre o Centro-Oeste e Sudeste, deflagrando a estação chuvosa."
    ),
    (
        "Nas cartas sinóticas de previsão do tempo, como são chamadas as linhas contínuas que unem pontos de mesma pressão atmosférica ao nível do mar?",
        [
            "Isóbaras.",
            "Isotermas.",
            "Isoietas.",
            "Isóbatas.",
            "Isolíneas magnéticas."
        ],
        "A",
        "Isóbaras: Linhas traçadas nos mapas meteorológicos conectando locais com idêntica pressão atmosférica reduzida ao nível do mar (geralmente traçadas em intervalos de 2 ou 4 hPa), permitindo identificar centros de alta e baixa pressão."
    ),
    (
        "O que representa a letra 'B' (ou 'L' de Low) no centro de um sistema de isóbaras fechadas em uma carta sinótica?",
        [
            "Um centro de Baixa Pressão atmosférica (ciclone), associado a ar convergente ascendente, formação de nuvens e instabilidade do tempo.",
            "Um centro de Bom tempo permanente com céu limpo e ausência de ventos.",
            "Uma região onde a temperatura do solo é rigorosamente igual a zero grau.",
            "Um ponto onde os aviões comerciais são proibidos de sobrevoar.",
            "Um banco de areia no meio do oceano onde a água do mar evaporou."
        ],
        "A",
        "Centros de Baixa Pressão (B/L): Zonas ciclônicas onde a pressão é menor que a das áreas vizinhas; o ar converge para o centro e sobe (movimento ascendente), sofrendo resfriamento adiabático e condensação, propiciando nebulosidade e chuva."
    ),
    (
        "Durante o período de estiagem no Brasil Central, observa-se frequentemente o predomínio de uma ampla massa de ar estável ligada a um anticiclone. Qual mecanismo termodinâmico dos centros de alta pressão atmosférica inibe a condensação de vapor e assegura dias seguidos de céu limpo?",
        [
            "O movimento de subsidência do ar, no qual massas descendentes experimentam compressão adiabática e elevação de temperatura, afastando o ar do ponto de saturação e dissipando nuvens.",
            "A perda total de gravidade na troposfera superior, que arremessa as gotas condensadas em direção à ionosfera.",
            "O congelamento imediato do vapor em contato com raios cósmicos de alta frequência.",
            "A absorção química do oxigênio atmosférico por compostos emitidos exclusivamente pela vegetação do cerrado.",
            "A convergência violenta de ventos superficiais que aprisiona as nuvens junto à lâmina d'água dos rios."
        ],
        "A",
        "Subsidência anticiclônica: Em centros de alta pressão atmosférica, o ar descende lentamente em direção à superfície. À medida que desce, sofre compressão e aquecimento adiabático, reduzindo drasticamente a umidade relativa do ar e impedindo o desenvolvimento de convecção ou nuvens de chuva."
    ),
    (
        "Como uma 'Frente Fria' é representada graficamente nas cartas sinóticas meteorológicas convencionais?",
        [
            "Por uma linha azul contendo triângulos pontiagudos voltados para a direção em que a frente está avançando.",
            "Por uma linha vermelha com círculos cheios voltados para trás.",
            "Por uma linha tracejada amarela com estrelas de cinco pontas.",
            "Por uma faixa verde larga preenchida com quadrados pretos.",
            "Por uma seta dupla marrom que aponta simultaneamente para o norte e para o sul."
        ],
        "A",
        "Simbologia da frente fria: A convenção internacional da Organização Meteorológica Mundial (OMM) representa a frente fria por uma linha azul com pequenos triângulos que apontam no sentido de propagação da massa de ar frio."
    ),
    (
        "O que é o 'psicrômetro' e como ele funciona na medição da umidade do ar?",
        [
            "Um aparelho composto por dois termômetros idênticos (um de bulbo seco e outro de bulbo úmido com gaze molhada); a evaporação da água no bulbo úmido retira calor e reduz sua temperatura, permitindo calcular a umidade pela diferença entre as duas leituras.",
            "Um microscópio utilizado para contar a quantidade de bactérias presentes na poeira do vento.",
            "Uma balança eletrônica que pesa a massa das nuvens de chuva que passam sobre a estação.",
            "Um satélite meteorológico artificial que mede a velocidade das ondas do mar por laser.",
            "Um sensor que mede a pressão do sangue dos meteorologistas durante tempestades."
        ],
        "A",
        "Psicrometria: Quanto mais seco o ar ambiente, maior a taxa de evaporação da água na gaze do bulbo úmido e maior o resfriamento latente registrado (maior depressão psicrométrica: T_seco - T_úmido); em ar saturado (UR = 100%), não há evaporação e as duas temperaturas são iguais."
    ),
    (
        "Qual é a função do 'Abrigo Meteorológico' (tela de Stevenson) instalado nas estações meteorológicas de superfície?",
        [
            "Proteger os instrumentos sensíveis (termômetros, higrômetros) da radiação solar direta e da chuva, mantendo ventilação livre e sombra para garantir a medição fidedigna da temperatura real do ar.",
            "Servir como casa de descanso para os funcionários da estação durante a noite.",
            "Impedir que pássaros e insetos entrem em contato com o solo da estação.",
            "Armazenar a água da chuva coletada para consumo dos animais da região.",
            "Aquecer os termômetros com lâmpadas elétricas para evitar o congelamento dos aparelhos."
        ],
        "A",
        "Abrigo de Stevenson: Caixa de madeira pintada de branco com venezianas duplas e piso vazado instalada a 1,5 a 2 metros do solo; reflete a radiação solar e impede o aquecimento radiativo direto dos sensores, garantindo a medição precisa da temperatura à sombra do ar livre."
    ),
    (
        "O que são os 'radares meteorológicos' e qual é a sua principal utilidade na previsão de tempo de curto prazo (nowcasting)?",
        [
            "Emitem pulsos de micro-ondas eletromagnéticas que são refletidos pelas gotas de chuva e granizo nas nuvens, permitindo detectar em tempo real a localização, a intensidade, o deslocamento e o risco de tempestades severas.",
            "Medem a velocidade dos automóveis que trafegam nas rodovias próximas da estação.",
            "Fotografam as estrelas à noite para calcular a rotação dos planetas vizinhos.",
            "Enviam sinais de rádio para furar as nuvens e impedir a ocorrência de chuvas.",
            "Servem apenas para medir a profundidade dos poços artesianos de água potável."
        ],
        "A",
        "Radar meteorológico Doppler: Mede a refletividade (fator Z, indicando tamanho e concentração das hidrometeoros) e o efeito Doppler (velocidade radial do vento dentro da nuvem), permitindo emitir alertas antecipados de vendavais, tempestades severas e granizo com minutos de antecedência."
    ),
    (
        "Como as imagens de satélites meteorológicos no 'canal infravermelho' (IR) auxiliam na identificação de nuvens de tempestade perigosas (como cumulonimbus)?",
        [
            "Mede a temperatura do topo das nuvens; como nuvens de tempestade são muito altas (atingindo a tropopausa), seus topos são extremamente frios (temperaturas abaixo de -50 °C a -70 °C), aparecendo com realce colorido nas imagens.",
            "Registram apenas nuvens quentes localizadas a menos de dez metros acima do solo.",
            "Funcionam apenas durante o dia, pois precisam da luz visível do Sol para captar imagens.",
            "Identificam a presença de relâmpagos através do som do trovão captado por microfones.",
            "Medem a espessura da casca das árvores da floresta durante as queimadas."
        ],
        "A",
        "Sensoriamento remoto infravermelho: Como a temperatura na troposfera decresce com a altitude, topos de nuvens muito frios revelam grande desenvolvimento vertical (nuvens convectivas severas); o canal IR opera continuamente de dia e de noite, pois mede a emissão térmica própria da Terra e das nuvens."
    ),
    (
        "Qual é o papel dos supercomputadores e dos 'modelos numéricos de previsão de tempo' (NWP - Numerical Weather Prediction) nos centros de meteorologia modernos?",
        [
            "Resolvem numericamente equações matemáticas complexas da física e da hidrodinâmica que governam a atmosfera, simulando a evolução futura das variáveis meteorológicas para os dias subsequentes.",
            "Substituem completamente a necessidade de coletar dados reais em estações de superfície.",
            "Controlam o clima do mundo acionando aquecedores e ventiladores gigantes no espaço.",
            "Calculam exclusivamente o preço das mercadorias agrícolas nas bolsas de valores.",
            "Geram previsões meteorológicas perfeitas com cem por cento de certeza para os próximos dez anos."
        ],
        "A",
        "Modelagem Numérica da Atmosfera (NWP): Centros como o CPTEC/INPE e o ECMWF utilizam as equações primitivas da mecânica dos fluidos e termodinâmica discretizadas em malhas tridimensionais globais para projetar o estado futuro do tempo atmosférico."
    ),
    (
        "O que é uma 'Frente Estacionária'?",
        [
            "Uma zona de transição entre duas massas de ar com temperaturas e densidades distintas que apresenta deslocamento muito lento ou praticamente nulo por vários dias consecutivos, gerando tempo nublado e chuvas contínuas.",
            "Uma frente fria que se move a mais de duzentos quilômetros por hora destruindo estradas.",
            "Uma tempestade de areia que atinge apenas aeroportos e estações ferroviárias.",
            "Uma linha imaginária desenhada nos mapas que representa a fronteira entre países.",
            "Um ciclone tropical que para de girar e se transforma em uma montanha de pedra."
        ],
        "A",
        "Frente estacionária: Ocorre quando nenhuma das duas massas de ar adjacentes possui força dinâmica suficiente para empurrar a outra; representada por triângulos azuis de um lado e semicírculos vermelhos do outro na mesma linha, costuma manter precipitações intermitentes por longos períodos."
    ),
    (
        "Por que as previsões do tempo para 24 a 48 horas possuem índice de acerto muito maior do que previsões para 15 ou 30 dias?",
        [
            "Porque a atmosfera é um sistema dinâmico não linear e caótico (o chamado 'Efeito Borboleta'), onde pequenas incertezas inevitáveis nas condições iniciais de medição crescem exponencialmente ao longo do tempo de simulação.",
            "Porque os meteorologistas só trabalham dois dias por semana e esquecem de atualizar os computadores.",
            "Porque a rotação da Terra se torna imprevisível após mais de quarenta e oito horas de translação.",
            "Porque os satélites meteorológicos são desligados aos finais de semana para manutenção de rotina.",
            "Porque a atmosfera é um sistema estático perfeito que só muda de comportamento a cada mês."
        ],
        "A",
        "Teoria do Caos e determinismo meteorológico: Descoberto por Edward Lorenz em 1963; como a atmosfera é um sistema físico altamente sensível às condições iniciais, erros microscópicos de medição amplificam-se nos modelos matemáticos, limitando a previsibilidade determinística útil a cerca de 7 a 10 dias."
    )
]

questoes_intermediarias = [
    (
        "Em uma estação meteorológica convencional, o psicrômetro registra a temperatura do bulbo seco em 20 °C e a temperatura do bulbo úmido também em 20 °C (depressão psicrométrica nula). O que essa igualdade de temperaturas indica sobre o estado da umidade relativa do ar?",
        [
            "O ar atmosférico está 100% saturado de vapor d'água (umidade relativa de 100%), impossibilitando a evaporação da água da gaze do bulbo úmido e indicando ocorrência de nevoeiro ou chuva.",
            "O ar está completamente seco com umidade relativa de zero por cento.",
            "A velocidade do vento é de trezentos quilômetros por hora em direção ao solo.",
            "A pressão atmosférica caiu para zero absoluto impedindo a respiração humana.",
            "O termômetro de bulbo úmido quebrou e deve ser descartado imediatamente."
        ],
        "A",
        "Depressão psicrométrica nula: A evaporação da água é um processo endotérmico; quando o ar atinge a saturação (UR = 100%), a taxa líquida de evaporação cessa, de modo que o bulbo úmido não sofre resfriamento evaporativo, igualando-se ao bulbo seco."
    ),
    (
        "Qual é a utilidade específica do instrumento meteorológico denominado 'Barógrafo' em relação ao barômetro convencional de leitura pontual?",
        [
            "Registra graficamente e de forma contínua a variação da pressão atmosférica ao longo do tempo sobre uma fita graduada, permitindo acompanhar a tendência barométrica horária.",
            "Mede a profundidade das crateras da Lua durante as noites de quarto crescente.",
            "Pesa a massa total das nuvens de chuva que passam sobre a cidade.",
            "Fotografa os relâmpagos e mede a voltagem elétrica de cada raio no solo.",
            "Calcula a velocidade com que a água dos rios deságua no oceano Atlântico."
        ],
        "A",
        "Função do barógrafo: Ao traçar a curva contínua da pressão (barograma), revela a aproximação de sistemas frontais por quedas de pressão sustentadas e passagens frontais por subidas abruptas (saltos de pressão)."
    ),
    (
        "Ao consultar uma biruta instalada em um aeródromo, um piloto observa que o cone de tecido inflado aponta diretamente para o NORTE. De acordo com a convenção meteorológica internacional, qual é a direção e o nome desse vento?",
        [
            "Vento Sul (pois os ventos são sempre nomeados a partir da direção de ONDE ELES SOPRAM em direção a onde vão; se a biruta aponta para o norte, o ar vem do sul).",
            "Vento Norte (pois o vento sopra na mesma direção para onde a ponta da biruta está apontando).",
            "Vento Leste (pois a rotação da Terra empurra a biruta para o leste automaticamente).",
            "Vento Oeste (pois todos os ventos do Brasil sopram exclusivamente de oeste para leste).",
            "Vento Nulo, indicando ausência total de movimento de ar no aeroporto."
        ],
        "A",
        "Convenção de direção do vento: Em meteorologia, o vento é categorizado pela direção de sua procedência geográfica; um 'vento sul' origina-se no quadrante sul e desloca-se para o norte, soprando a biruta nessa mesma direção."
    ),
    (
        "Qual instrumento meteorológico tradicional utiliza uma esfera de vidro maciço transparente que atua como lente convergente para queimar uma tira de papel graduada ao longo do dia, medindo o número de horas de brilho solar direto?",
        [
            "Heliógrafo de Campbell-Stokes.",
            "Anemômetro de pás giratórias.",
            "Piranômetro eletrônico digital.",
            "Pluviógrafo de sifão basculante.",
            "Termômetro de máxima e mínima de Six."
        ],
        "A",
        "Heliógrafo de Campbell-Stokes: A esfera de vidro focaliza os raios solares em um ponto de calor que queima a fita de papel (heliograma); a extensão total das linhas queimadas quantifica a insolação efetiva diária em horas e décimos."
    ),
    (
        "O 'Piranômetro' é um instrumento fundamental instalado no topo de estações agrometeorológicas. Qual grandeza física radiativa ele mede com precisão?",
        [
            "A irradiância solar global (radiação solar direta somada à radiação solar difusa) que atinge uma superfície plana horizontal, expressa em Watts por metro quadrado (W/m²).",
            "A quantidade de oxigênio consumido pelas queimadas na floresta amazônica.",
            "A velocidade do som no interior das nuvens de tempestade cumulonimbus.",
            "A pressão da água no fundo dos oceanos mais profundos da Terra.",
            "O peso em gramas do vapor d'água que evapora dos açudes do semiárido."
        ],
        "A",
        "Função do piranômetro: Dotado de sensores termoelétricos (termopilhas) sob cúpula de quartzo, quantifica a densidade de fluxo de energia solar hemisférica total em onda curta (0,3 a 3,0 µm), parâmetro chave para estimar evapotranspiração de lavouras e potencial de energia fotovoltaica."
    ),
    (
        "Na leitura de um barômetro de mercúrio padrão instalado em uma estação de altitude, por que o meteorologista precisa aplicar correções de temperatura, de gravidade e de altitude para calcular a 'Pressão Reduzida ao Nível do Mar' (QNH / PNM)?",
        [
            "Para eliminar o efeito da altitude e da dilatação do mercúrio, permitindo que pressões de estações situadas em altitudes diferentes possam ser comparadas diretamente e traçadas em cartas sinóticas de superfície.",
            "Para fazer com que a leitura seja sempre idêntica à pressão de 1000 atmosferas.",
            "Porque o mercúrio evapora a altas temperaturas e contamina as leituras com água pura.",
            "Para transformar o barômetro de mercúrio em um termômetro de máxima e mínima.",
            "Porque as leis da física deixam de funcionar em locais situados acima do nível do mar."
        ],
        "A",
        "Redução da pressão ao nível do mar: A pressão atmosférica decresce naturalmente com a altitude (~1 hPa a cada 8 a 10 metros); sem essa redução matemática pela fórmula hipsométrica, cidades serranas pareceriam eternos centros de baixa pressão, distorcendo a análise sinótica dos gradientes barométricos reais."
    ),
    (
        "Qual é a diferença climática e geográfica fundamental entre a Massa Tropical Atlântica (mTa) e a Massa Tropical Continental (mTc) que atuam no Brasil?",
        [
            "A mTa é quente e úmida, originando-se no oceano Atlântico subtropical; enquanto a mTc é quente e extremamente seca, originando-se na depressão do Chaco boliviano e paraguaio, provocando tempo seco e ondas de calor no Centro-Oeste e Sudeste.",
            "A mTa é congelada e a mTc é formada exclusivamente por ar polar ártico.",
            "A mTc é a mais úmida do planeta e provoca chuvas torrenciais diárias em Brasília no inverno.",
            "Ambas as massas são frias e secas, originando-se sobre as geleiras da Patagônia.",
            "A mTa não atua no Brasil, restringindo-se exclusivamente ao continente europeu."
        ],
        "A",
        "Comparação entre mTa e mTc: A mTa aporta umidade marinha ao litoral e escarpas da Serra do Mar (chuvas orográficas); a mTc atua no outono/inverno sobre o interior da América do Sul, sustentando bloqueios atmosféricos com ar seco e altas temperaturas (veranicos)."
    ),
    (
        "Qual massa de ar quente e úmida tem seu centro de ação localizado no oceano Atlântico Norte e equatorial, avançando sobre a costa norte e nordeste do Brasil nos primeiros meses do ano e impulsionando os ventos alísios de nordeste?",
        [
            "Massa Equatorial Atlântica (mEa).",
            "Massa Polar Atlântica (mPa).",
            "Massa Tropical Continental (mTc).",
            "Massa Antártica Continental (mAc).",
            "Massa Ártica Marítima (mAm)."
        ],
        "A",
        "Massa Equatorial Atlântica (mEa): Quente e úmida, atua no litoral dos estados do Maranhão, Ceará, Rio Grande do Norte e Paraíba; sua dinâmica correlaciona-se com a descida meridional da ZCIT no verão e outono."
    ),
    (
        "O que caracteriza a passagem de uma 'Frente Quente' em uma região de latitudes médias?",
        [
            "O avanço de uma massa de ar quente e menos densa que sobe lentamente sobre uma massa de ar frio em recuo, gerando uma rampa frontal suave de grande extensão com nuvens estratiformes (cirrus, altostratus e nimbostratus) e chuvas contínuas e fracas por várias horas.",
            "O avanço repentino de uma massa de gelo que destrói as árvores com ventos huracanados.",
            "A queda imediata da temperatura para dez graus negativos em menos de dois segundos.",
            "O desaparecimento total de qualquer nuvem com céu perfeitamente azul e sem vento.",
            "A descida de ar seco que congela a água dos rios e seca todas as lagoas da região."
        ],
        "A",
        "Dinâmica da frente quente: A inclinação da rampa frontal quente é muito suave (1:150 a 1:200); o ar quente desliza suavemente sobre a cunha fria, anunciando sua chegada com nuvens altas cirriformes com halo solar/lunar, seguidas de nuvens médias e precipitação leve e persistente (nimbostratus)."
    ),
    (
        "Como se forma uma 'Frente Oclusa' (oclusão) na evolução do ciclo de vida de um ciclone extratropical?",
        [
            "Quando a frente fria do sistema ciclonico, deslocando-se com maior velocidade, alcança a frente quente e eleva completamente o ar quente do setor quente acima do solo, retirando-o do contato com a superfície.",
            "Quando duas frentes quentes colidem no oceano e se transformam em um vulcão submarino.",
            "Quando o vento para de soprar e a pressão atmosférica atinge cem atmosferas no centro da baixa.",
            "Quando uma massa de ar seco queima a umidade das nuvens transformando-as em areia.",
            "Quando o ciclone atinge a linha do Equador e para de girar por falta de gravidade."
        ],
        "A",
        "Processo de oclusão frontal: O ar frio pós-frontal é mais veloz que o ar frio pré-frontal; ao fechar a pinça, a frente fria ergue a língua de ar quente (Warm Conveyor Belt) para a média troposfera (formando o trowal); representada por triângulos e semicírculos na mesma linha roxa, marca a fase de maturidade e início de dissipação do ciclone."
    ),
    (
        "O que é uma 'Linha de Instabilidade' (Squall Line) e qual é o seu risco meteorológico associado?",
        [
            "Uma faixa estreita e alongada de tempestades convectivas severas interligadas que avança rapidamente, frequentemente à frente de uma frente fria, provocando rajadas violentas de vento (vendavais), chuvas torrenciais e granizo.",
            "Uma linha de alta pressão estática onde o céu permanece limpo por trinta dias consecutivos.",
            "Um canal de navegação oceânico por onde os navios viajam sem enfrentar ondas do mar.",
            "Uma falha geológica na crosta terrestre que emite vapor d'água aquecido por vulcões.",
            "Uma onda de frio polar que atinge apenas as cidades localizadas no litoral do Nordeste."
        ],
        "A",
        "Linhas de instabilidade pré-frontais: Formam-se no setor quente à frente de frentes frias vigorosas devido à convergência de umidade e fortes correntes de jato de baixos níveis; organizam tempestades severas em arco (bow echoes) com risco elevado de microexplosões e granizo."
    ),
    (
        "Ao comparar imagens de satélite meteorológico nos canais 'Visível' (VIS) e 'Infravermelho' (IR), qual é a principal limitação operacional do canal Visível?",
        [
            "O canal Visível só consegue gerar imagens úteis durante o período diurno com luz solar, tornando-se completamente escuro e inoperante durante a noite.",
            "O canal Visível mede apenas a temperatura do solo e não consegue enxergar nenhuma nuvem.",
            "O canal Visível opera exclusivamente em preto e branco com atraso de dez dias de transmissão.",
            "O canal Visível não pode ser captado por antenas parabólicas instaladas em terra firme.",
            "O canal Visível queima os sensores da câmera se for apontado para o oceano Atlântico."
        ],
        "A",
        "Limitação do canal visível: Como depende da reflexão da luz solar pelas nuvens e superfície (albedo), o canal VIS fica cego à noite; o canal IR (que detecta a emissão térmica própria dos corpos) é contínuo 24 horas por dia."
    ),
    (
        "Para que serve o canal de satélite meteorológico de 'Vapor d'Água' (WV - Water Vapor, centrado em torno de 6,7 micrometros)?",
        [
            "Para monitorar a distribuição de umidade e os padrões de circulação na média e alta troposfera (entre 300 e 600 hPa), permitindo identificar correntes de jato, cavados e ar seco subsidente mesmo em regiões onde não há nuvens condensadas.",
            "Para medir a quantidade de sal mineral dissolvido nas águas da Baía de Guanabara.",
            "Para fotografar navios de carga que navegam no oceano Atlântico durante tempestades.",
            "Para calcular o volume de água dos reservatórios das usinas hidrelétricas municipais.",
            "Para medir a profundidade dos poços de petróleo na camada pré-sal da costa brasileira."
        ],
        "A",
        "Sensoriamento remoto em Vapor d'Água: A banda de 6,7 µm corresponde a uma forte faixa de absorção e reemissão pela molécula de H₂O; áreas escuras no canal WV representam ar subsidente extremamente seco em altitude, enquanto áreas brilhantes representam plumas de umidade profunda e jatos divergentes."
    ),
    (
        "Como são obtidos os dados da atmosfera em altitude (pressão, temperatura, umidade e ventos em diferentes cotas verticais) utilizados para alimentar os modelos globais de previsão de tempo?",
        [
            "Através de Radiossondagens diárias lançadas por balões meteorológicos com gás hélio ou hidrogênio, que sobem até cerca de 30 km de altitude transmitindo dados via rádio em horários padronizados internacionalmente (00Z e 12Z).",
            "Através de pipas de papel equipadas com termômetros comuns empinadas por meteorologistas.",
            "Por meio de mergulhadores profissionais que nadam até o fundo dos oceanos mais profundos.",
            "Exclusivamente por observação visual de astronautas a bordo da Lua.",
            "Através de termômetros fixados nas copas das árvores mais altas da floresta amazônica."
        ],
        "A",
        "Rede de radiossondagens mundiais da OMM: Lançadas simultaneamente em milhares de estações às 00:00 e 12:00 UTC (tempo sinótico padrão); a sonda mede o perfil vertical da coluna e é rastreada por GPS para deduzir o cisalhamento do vento com a altitude, alimentando as grades numéricas dos supercomputadores."
    ),
    (
        "O fenômeno da 'Chuva Orográfica' (ou chuva de relevo) é muito frequente na Serra do Mar no litoral paulista e paranaense. Como a interação entre o relevo montanhoso e a Massa Tropical Atlântica (mTa) gera acumulados pluviométricos superiores a 3.000 mm ao ano em localidades serranas?",
        [
            "A massa de ar oceânica quente e carregada de umidade marítima é empurrada pelos ventos contra o paredão rochoso da serra; ao subir forçadamente a encosta (barlavento), ela resfria adiabaticamente, satura e condensa seu vapor em chuvas persistentes e volumosas.",
            "As montanhas emitem vapores de enxofre que condensam o oxigênio atmosférico em água líquida.",
            "O atrito da rocha contra as nuvens quebra as gotas de água em pedaços menores que caem no solo.",
            "A altitude das montanhas atrai raios cósmicos que liquefazem o ar seco em poucos segundos.",
            "As chuvas orográficas ocorrem apenas durante a noite quando a temperatura da serra cai a zero grau."
        ],
        "A",
        "Pluviometria orográfica da Serra do Mar: A escarpa montanhosa vertical de mais de 800 a 1.200 metros força a ascensão orográfica mecânica ininterrupta dos ventos úmidos de leste e sudeste (mTa); isso torna a encosta atlântica (como em Paranapiacaba/Itapanhaú) um dos pontos mais chuvosos de todo o Brasil."
    ),
    (
        "Qual é a diferença física entre o 'Nevoeiro de Radiação' e o 'Nevoeiro de Advecção'?",
        [
            "O nevoeiro de radiação forma-se em noites de céu limpo e vento calmo pelo intenso resfriamento radiativo do solo; o nevoeiro de advecção forma-se quando uma massa de ar quente e úmida desloca-se horizontalmente sobre uma superfície terrestre ou marítima significativamente mais fria.",
            "O nevoeiro de radiação é composto de fumaça atômica e o de advecção de vapor de água salgada.",
            "O nevoeiro de radiação ocorre apenas nos polos e o de advecção ocorre apenas no deserto do Saara.",
            "O nevoeiro de advecção ocorre exclusivamente dentro de cavernas subterrâneas profundas.",
            "Ambos são formados pelo choque entre dois furacões de alta velocidade no oceano."
        ],
        "A",
        "Mecanismos de formação de nevoeiros: Nevoeiros de radiação ocorrem tipicamente em vales fluviais no outono/inverno em madrugadas calmas e dissipam-se com o sol matutino; nevoeiros de advecção ocorrem em costas e mares onde correntes frias resfriam ar úmido advectado, sendo mais densos e persistentes."
    ),
    (
        "Como se comportam a circulação horizontal do vento e o movimento vertical do ar em um Ciclone Extratropical (centro de baixa pressão) no Hemisfério Sul?",
        [
            "O vento sopra em sentido HORÁRIO com convergência em superfície, acompanhado de ar que sobe (movimento vertical ascendente) no centro do sistema, favorecendo a formação de nuvens e chuva.",
            "O vento sopra em sentido anti-horário e o ar desce em linha reta secando a atmosfera.",
            "O vento sopra em círculos verticais perfeitos sem nenhuma movimentação na horizontal.",
            "O ar permanece perfeitamente imóvel e a temperatura atinge cem graus Celsius.",
            "O ciclone no Hemisfério Sul não possui vento, sendo caracterizado por calmaria absoluta."
        ],
        "A",
        "Dinâmica ciclônica no Hemisfério Sul: A força de Coriolis no HS desvia o ar convergente para a esquerda, gerando escoamento em vórtice no sentido dos ponteiros do relógio (horário); a convergência de massa na base obriga o ar a subir pelo centro, resfriando adiabaticamente e condensando nebulosidade frontal."
    ),
    (
        "A célebre 'Lei de Buys-Ballot' (1857) estabelece uma regra mnemônica simples para marinheiros e meteorologistas localizarem centros de alta e baixa pressão a partir do vento em superfície. No Hemisfério Sul, se um observador se posicionar de costas para o vento, onde estarão localizados os centros de Baixa e de Alta pressão?",
        [
            "O centro de Baixa Pressão estará à sua DIREITA e o centro de Alta Pressão estará à sua ESQUERDA (ligeiramente deslocado para a frente).",
            "A Baixa Pressão estará exatamente à sua frente e a Alta Pressão atrás das suas costas.",
            "A Baixa Pressão estará à sua esquerda e a Alta Pressão à sua direita, igual ao hemisfério Norte.",
            "Ambos os centros de pressão estarão localizados exatamente abaixo dos pés do observador.",
            "A Lei de Buys-Ballot afirma que não existem diferenças de pressão na superfície terrestre."
        ],
        "A",
        "Lei de Buys-Ballot para o Hemisfério Sul: Devido à inversão da deflexão de Coriolis no HS, o vento geostrófico sopra com a baixa pressão à sua direita; considerando o atrito de superfície que cruza as isóbaras em ~20-30° em direção à baixa, um observador de costas para o vento avista a baixa pressão à sua direita."
    ),
    (
        "Na modelagem numérica de previsão do tempo, qual é a vantagem fundamental de um 'Modelo Regional de Mesoescala' (como o WRF ou BRAMS) em relação a um 'Modelo Global' (como o GFS ou ECMWF)?",
        [
            "O modelo regional opera em uma grade espacial de altíssima resolução sobre uma área geográfica restrita, permitindo detalhar o efeito de serras, relevo complexo, uso do solo e convecção de tempestades que modelos globais não conseguem resolver.",
            "O modelo regional funciona sem necessidade de computadores, utilizando apenas réguas de madeira.",
            "O modelo regional tem a capacidade de prever o tempo com precisão absoluta para cinquenta anos futuros.",
            "O modelo regional altera o clima real da cidade de acordo com a programação do usuário.",
            "O modelo regional não utiliza equações da física, baseando-se exclusivamente em previsões astrológicas."
        ],
        "A",
        "Resolução de grade em modelos regionais: Modelos globais rodam com malhas de 9 a 25 km; modelos de mesoescala (LAM - Limited Area Models) concentram poder computacional em malhas refinadas de 1 a 3 km, permitindo resolver explicitamente a dinâmica de nuvens convectivas e a circulação orográfica refinada."
    ),
    (
        "O fenômeno da 'Friagem' no Brasil meridional e ocidental é decorrente da penetração continental da Massa Polar Atlântica (mPa). Como a topografia sul-americana canaliza essa massa de ar frio até estados do norte como Rondônia e Acre?",
        [
            "A planície central do Chaco e do Pantanal, comprimida entre a Cordilheira dos Andes a oeste e o Planalto Central a leste, atua como um 'corredor topográfico' sem barreiras orográficas transversais, permitindo que a cunha densa de ar polar avance rapidamente até o sul da Amazônia.",
            "A Cordilheira dos Andes derrete no inverno e atrai o ar frio por magnetismo polar.",
            "O ar frio é empurrado por ventiladores artificiais instalados nas usinas hidrelétricas do Sul.",
            "As árvores da Amazônia perdem suas folhas e atraem frentes frias do polo norte.",
            "A friagem é provocada por correntes marítimas que sobem pelo leito do rio Madeira."
        ],
        "A",
        "Geografia física da friagem amazônica: A ausência de serras orientadas leste-oeste no interior sul-americano cria uma pista livre para o escoamento meridional de baixos níveis; a mPa avança em cunha rápida, derrubando a temperatura em Vilhena (RO) e Rio Branco (AC) de mais de 30 °C para 12-14 °C em poucas horas."
    )
]

questoes_dificeis = [
    (
        "A equação do vento geostrófico expressa o equilíbrio exato entre a força do gradiente de pressão horizontal (PGF) e a força aparente de Coriolis (CF) em escoamentos livres de atrito na média e alta troposfera: v_g = (1 / (ρ * f)) * (k x ∇_p p), onde f = 2Ω sen φ. Em uma carta sinótica de 500 hPa sobre a América do Sul (latitude média φ = -30° S, onde f ≈ -7,29 x 10⁻⁵ s⁻¹), as isóbaras apresentam-se retilíneas e orientadas no sentido leste-oeste, com pressão diminuindo em direção ao polo sul (∇p apontando para o norte). Qual é a direção e o sentido do vento geostrófico resultante?",
        [
            "O vento sopra de OESTE para LESTE (vento zonal de oeste), pois no Hemisfério Sul a força de Coriolis desvia o ar para a esquerda do gradiente de pressão até que o equilíbrio geostrófico seja atingido paralelamente às isóbaras com a baixa pressão à direita do fluxo.",
            "O vento sopra em direção vertical subindo para o espaço sideral com velocidade constante.",
            "O vento sopra perpendicularmente às isóbaras cruzando diretamente da alta para a baixa pressão sem sofrer desvio.",
            "O vento sopra de leste para oeste soprando ar quente em direção ao oceano Pacífico.",
            "O vento geostrófico é rigorosamente nulo porque a pressão atmosférica não varia no hemisfério Sul."
        ],
        "A",
        "Equilíbrio geostrófico no Hemisfério Sul: A força do gradiente de pressão (-∇p / ρ) aponta para o sul (em direção à baixa pressão polar); no início do movimento para o sul, a aceleração de Coriolis no HS atua para a esquerda (leste).",
        "Orientação final do fluxo paralelo: O equilíbrio dinâmico é alcançado quando Coriolis (-f v k x) equilibra exatamente o gradiente de pressão; o vetor resultante sopra paralelo às isóbaras de Oeste para Leste (West to East), mantendo a baixa pressão à direita do sentido do movimento (Lei de Buys-Ballot para o Hemisfério Sul)."
    ),
    (
        "A umidade específica de saturação do ar (q_s) é governada pela equação termodinâmica de Clausius-Clapeyron, que descreve a pressão de saturação do vapor d'água (e_s) em função da temperatura absoluta (T): d(ln e_s) / dT = L_v / (R_v * T²), onde L_v é o calor latente de vaporização e R_v é a constante de gás do vapor. Qual consequência física não linear decorre da equação de Clausius-Clapeyron para a capacidade de retenção de umidade do ar atmosférico conforme a temperatura se eleva?",
        [
            "A capacidade da atmosfera de reter vapor d'água cresce exponencialmente com o aumento da temperatura (a uma taxa aproximada de 7% por grau Celsius de aquecimento), fazendo com que massas de ar quentes consigam armazenar volumes exponencialmente maiores de umidade do que massas de ar frias, alimentando tempestades de precipitação extrema.",
            "A capacidade de retenção de vapor d'água diminui para zero quando a temperatura ultrapassa vinte graus Celsius.",
            "A pressão de vapor independe da temperatura, variando exclusivamente em função da velocidade dos ventos.",
            "O calor latente de vaporização transforma o vapor d'água em pedras sólidas de gelo quando o ar é aquecido.",
            "A equação de Clausius-Clapeyron estabelece que o ar quente é incapaz de conter qualquer quantidade de vapor."
        ],
        "A",
        "Bases físico-químicas de Clausius-Clapeyron: Como L_v / (R_v T²) é estritamente positivo, a integração fornece a relação exponencial e_s(T) ≈ 6,11 * exp[ (17,27 * T) / (T + 237,3) ]; cada aumento de 1 °C na temperatura do ar eleva e_s em cerca de 6% a 7%.",
        "Implicação na severidade meteorológica: Em climas quentes de verão, massas de ar a 30 °C comportam uma pressão de vapor de saturação (e_s ≈ 42 hPa) quatro vezes superior à do ar a 10 °C (e_s ≈ 12 hPa); quando essa gigantesca reserva de água precipita em eventos convectivos, descarrega volumes pluviométricos extremos por metro quadrado."
    ),
    (
        "O índice CAPE (Convective Available Potential Energy / Energia Potencial Convectiva Disponível) é o parâmetro termodinâmico padrão utilizado pelos meteorologistas para quantificar a instabilidade da coluna atmosférica e o potencial para tempestades severas. Matematicamente, CAPE = ∫ [ g * ( (T_vp - T_va) / T_va ) ] dz, integrado do Nível de Convecção Livre (LFC) até o Nível de Equilíbrio (EL). Em um radiossondagem atmosférica sobre o estado de São Paulo, o CAPE calculado registra o valor extremo de 3.200 J/kg. Qual é a interpretação física desse valor e qual é a velocidade vertical máxima teórica (w_max) que a corrente ascendente (updraft) de uma tempestade pode atingir?",
        [
            "Indica instabilidade atmosférica extrema e altíssimo potencial para tempestades severas e granizo volumoso; a velocidade máxima teórica da corrente ascendente é w_max = √(2 * CAPE) = √(2 * 3200) = √6400 = 80 m/s (cerca de 288 km/h).",
            "Indica que a atmosfera está 100% estável e que não haverá formação de nenhuma nuvem por trinta dias.",
            "A velocidade máxima teórica da corrente ascendente será de apenas um milímetro por hora.",
            "O valor de 3200 J/kg indica que o ar atmosférico perdeu sua massa e se transformou em vácuo puro.",
            "O índice CAPE mede exclusivamente a temperatura do asfalto das rodovias durante o verão."
        ],
        "A",
        "Significado físico do CAPE: Representa o trabalho positivo líquido realizado pela força de empuxo hidrostático sobre uma parcela de ar que sobe livremente sendo mais quente e menos densa que o ambiente circundante entre o LFC e o EL.",
        "Cálculo da corrente ascendente máxima teórica: Pela conservação da energia mecânica: (1/2) w_max² = CAPE => w_max = √(2 * CAPE); para 3.200 J/kg, w_max ≈ 80 m/s; embora o atrito viscoso e o peso da água reduzam o valor real para cerca de metade (~40 m/s), essa velocidade extrema sustenta pedras de granizo de grandes dimensões no interior de supercélulas."
    ),
    (
        "Na análise de sondagens termodinâmicas em diagramas termodinâmicos padrão (como o diagrama Skew-T / Log-P), a ocorrência de uma 'Inversão Térmica de Subsidência' é frequentemente identificada em regiões sob domínio de anticiclones subtropicais. Qual assinatura clássica de temperatura e ponto de orvalho caracteriza uma inversão de subsidência em altitude no Skew-T?",
        [
            "A curva de temperatura ambiente exibe uma camada em que a temperatura AUMENTA com a altitude (gradiente térmico positivo), acompanhada por um afastamento abrupto e acentuado da curva do ponto de orvalho (depressão do ponto de orvalho elevadíssima), caracterizando uma camada de ar extremamente seca e quente sobre ar de superfície mais úmido e fresco.",
            "A temperatura ambiente cai instantaneamente para duzentos graus negativos com umidade de 100%.",
            "As duas curvas tornam-se retas horizontais perfeitas e paralelas ao nível do mar.",
            "A temperatura e o ponto de orvalho fundem-se em uma única linha indicando chuva contínua.",
            "O diagrama Skew-T apaga todas as informações indicando ausência de gravidade terrestre."
        ],
        "A",
        "Estrutura vertical da inversão de subsidência: O ar descendente do centro anticiclônico é comprimido pelo aumento da pressão barométrica, aquecendo adiabaticamente à taxa seca (~9,8 °C/km); como esse ar não recebe vapor, sua umidade relativa despenca.",
        "Papel como 'tampa' atmosférica (Capping Inversion): A camada invertida atua como uma barreira de flutuabilidade negativa extrema que bloqueia a convecção vertical; poluentes e umidade ficam aprisionados na camada limite superficial, gerando névoa seca, alta concentração de material particulado e aridez sobre cidades sob bloqueio atmosférico."
    ),
    (
        "Em modelos de previsão numérica de tempo baseados em 'Previsão por Conjunto' (Ensemble Forecasting), os centros meteorológicos internacionais executam dezenas de simulações numéricas simultâneas do mesmo modelo físico introduzindo perturbações microscópicas nas condições iniciais observadas. Qual é o objetivo metodológico do Ensemble e o que significa quando os múltiplos membros do modelo apresentam alta concordância ('espalhamento' baixo)?",
        [
            "Permite quantificar a incerteza inerente à atmosfera caótica e calcular a probabilidade estatística de diferentes cenários futuros; um baixo espalhamento (spread pequeno) entre os membros indica alta previsibilidade e confiança elevada na previsão meteorológica para aquele período.",
            "Serve apenas para que os computadores não fiquem ociosos durante o horário noturno de trabalho.",
            "O objetivo é escolher a previsão mais agradável para a população e descartar as previsões de chuva.",
            "O baixo espalhamento indica que a atmosfera foi destruída por erros de cálculo numérico.",
            "O método Ensemble substitui a física da atmosfera por sorteios aleatórios de dados de loteria."
        ],
        "A",
        "Fundamentos da Previsão por Conjunto (Ensemble): Como o estado inicial da atmosfera nunca pode ser conhecido com precisão infinita, perturbações calculadas (via vetores singulares ou Breeding Vectors) amostram a função de densidade de probabilidade (PDF) do atrator atmosférico.",
        "Interpretação do spread versus skill: A dispersão entre os membros (spread) fornece uma medida direta da estabilidade dinâmica do escoamento; quando as trajetórias divergem fortemente (alto spread), a previsibilidade é baixa; quando convergem agrupadas (baixo spread), a confiabilidade meteorológica é alta."
    ),
    (
        "A equação da vorticidade em coordenadas isobáricas decompõe as taxas de variação da vorticidade absoluta de uma coluna de ar em termos dinâmicos: ∂(ζ + f) / ∂t = -v · ∇(ζ + f) - (ζ + f)(∇ · v) - (∂ω/∂x ∂v/∂p - ∂ω/∂y ∂u/∂p). Qual é o papel do 'Termo de Divergência' [-(ζ + f)(∇ · v)] na intensificação de um ciclone de superfície?",
        [
            "Em baixos níveis, onde há convergência de massa (∇ · v < 0), o termo de divergência atua com sinal positivo, esticando verticalmente a coluna de ar ('vortex stretching') e concentrando o momento angular, o que amplifica fortemente a rotação ciclônica (aumento de ζ).",
            "O termo de divergência anula a rotação da Terra e faz o ciclone desaparecer em dois segundos.",
            "O termo faz com que o vento se transforme em ondas de calor puro que evaporam os oceanos.",
            "Em baixos níveis o termo de divergência congela a água das chuvas transformando-as em areia seca.",
            "O termo atua apenas em tornados que ocorrem no vácuo do espaço sideral."
        ],
        "A",
        "Física do estiramento de vórtice (Vortex Stretching): Análogo ao efeito do patinador que fecha os braços para girar mais rápido; a convergência horizontal de massa (∇ · v < 0) em superfície força o estiramento vertical da coluna de ar.",
        "Amplificação da vorticidade ciclônica: Pela equação, -(ζ + f)(∇ · v) torna-se positivo; a vorticidade absoluta da parcela cresce rapidamente, aprofundando a depressão barométrica central e acelerando os ventos tangenciais do ciclone extratropical em desenvolvimento."
    ),
    (
        "O fenômeno do 'Jato de Baixos Níveis' (JBN) a leste dos Andes exibe uma pronunciada oscilação diurna de velocidade, atingindo seu pico máximo de intensidade durante a noite e a madrugada. Qual teoria da dinâmica da camada limite atmosférica proposta por Alfred Blackadar (1957) explica a aceleração noturna do JBN como uma 'oscilação inercial'?",
        [
            "Ao pôr do sol, o resfriamento radiativo da superfície cria uma inversão térmica estável que desacopla a camada de ar imediatamente acima (cerca de 1.000 a 1.500 m) do atrito turbulento com o solo; livre do atrito, o escoamento passa a ser acelerado pelo desbalanço entre o gradiente de pressão e a força de Coriolis, executando uma oscilação inercial supergeostrófica noturna.",
            "A gravidade da Lua puxa o ar da Amazônia para o sul exclusivamente entre meia-noite e três da manhã.",
            "As árvores da floresta liberam calor atômico durante a noite que empurra os ventos para a Argentina.",
            "O JBN acelera à noite porque a densidade do ar desaparece na ausência da luz do Sol.",
            "A aceleração é provocada pelo tráfego de caminhões nas rodovias federais durante a madrugada."
        ],
        "A",
        "Mecanismo de Blackadar e oscilação inercial noturna: Durante o dia, a turbulência térmica na camada de mistura acopla o ar ao atrito da superfície, mantendo a velocidade subgeostrófica; ao entardecer, a estratificação térmica estável estanca a turbulência vertical.",
        "Velocidade supergeostrófica: A ausência súbita de atrito deixa a parcela de ar fora do equilíbrio geostrófico; o vetor vento descreve uma espiral inercial com frequência f (período 2π/f ≈ 24h a 48h dependendo da latitude), atingindo velocidades que superam o vento geostrófico de fundo em 50% a 100% durante a madrugada."
    ),
    (
        "A 'Temperatura Potencial Equivalente' (θ_e) é uma variável termodinâmica conservada durante processos adiabáticos secos e úmidos (com condensação e precipitação) na atmosfera. Como os meteorologistas utilizam perfis verticais de θ_e para diagnosticar a presença de 'Instabilidade Convectiva' (ou instabilidade potencial) em uma massa de ar?",
        [
            "Uma camada atmosférica apresenta instabilidade convectiva se a temperatura potencial equivalente diminuir com a altitude (∂θ_e / ∂z < 0); se essa camada inteira for forçada a subir (por relevo ou frente), sua base saturará antes do topo, desestabilizando dramaticamente a coluna e deflagrando convecção violenta.",
            "A instabilidade convectiva ocorre apenas quando θ_e atinge valores superiores a dez mil Kelvin.",
            "A diminuição de θ_e indica que a atmosfera está totalmente congelada e sem vapor d'água.",
            "A camada é estável se θ_e for negativa e instável se θ_e for multiplicada pela massa do Sol.",
            "A temperatura potencial equivalente não varia com a altitude em nenhuma condição meteorológica."
        ],
        "A",
        "Critério de instabilidade potencial (∂θ_e / ∂z < 0): Se o ar da base da camada é quente e muito úmido enquanto o ar do topo da camada é seco, a base atinge a saturação (LCL) rapidamente durante a ascensão e passa a resfriar-se pela taxa adiabática úmida (lenta); o topo, ainda seco, continua resfriando-se pela taxa seca (rápida).",
        "Liberação de instabilidade latente: Essa discrepância acentua violentamente o gradiente vertical de temperatura (o topo resfria muito mais rápido que a base); a camada inteira torna-se super-adiabática e instável, gerando convecção maciça e tempestades multicelulares explosivas."
    ),
    (
        "A 'Equação Quase-Geostrófica Omega' (QG Omega Equation) deduzida por J. G. Charney é a ferramenta teórica central da meteorologia sinótica clássica para diagnosticar movimentos verticais ascendentes (ω < 0) e descendentes (ω > 0) de grande escala. Quais são os dois termos forçantes do lado direito da Equação Omega quase-geostrófica padrão?",
        [
            "Diferencial vertical da advecção de vorticidade absoluta [∂(-v_g · ∇(ζ_g + f)) / ∂p] e o laplaciano horizontal da advecção de temperatura [-(R/p) * ∇²(-v_g · ∇T)].",
            "Aceleração da gravidade multiplicada pela velocidade do som e a densidade da água da chuva.",
            "Evaporação da água dos rios e o atrito dos pneus de automóveis nas ruas asfaltadas.",
            "Pressão da luz solar no topo da atmosfera e o magnetismo do núcleo terrestre.",
            "A taxa de crescimento das árvores e a migração de pássaros aquáticos no inverno."
        ],
        "A",
        "Termos forçantes da Equação Omega: O primeiro termo indica que advecção ciclônica de vorticidade que aumenta com a altitude induz forçante de ascensão dinâmica vertical (ω < 0); o segundo termo expressa que a advecção de ar quente induz levantamento de grande escala.",
        "Diagnóstico sinótico de tempo chuvoso: A jusante de um cavado em 500 hPa, a advecção de vorticidade ciclônica é máxima em altos níveis, forçando ar a subir na média troposfera; se associada a advecção de ar quente em baixos níveis (como no setor quente pré-frontal), o acoplamento dos dois termos produz forte levantamento vertical, nebulosidade estratificada e ciclogênese."
    ),
    (
        "Em radar meteorológico polarimétrico de dupla polarização, além da refletividade horizontal convencional (Z_H), utilizam-se parâmetros avançados como a 'Refletividade Diferencial' (Z_DR) e o 'Coeficiente de Correlação' (ρ_hv). Qual assinatura radar polarimétrica típica identifica inequivocamente a presença de pedras grandes de granizo no interior de uma nuvem de tempestade severa?",
        [
            "Refletividade Z_H extremamente elevada (> 60 a 65 dBZ) acompanhada de Z_DR próximo de zero dB (ou ligeiramente negativo) e queda acentuada no Coeficiente de Correlação (ρ_hv < 0,90), indicando partículas grandes, irregulares e sem orientação preferencial em queda desordenada.",
            "Refletividade nula de zero dBZ com coeficiente de correlação igual a um número infinito.",
            "Z_DR superior a cinquenta dB indicando que as partículas são fios de cabelo puro flutuando no ar.",
            "Ausência total de sinal no radar porque o granizo é transparente às micro-ondas eletromagnéticas.",
            "O radar desliga espontaneamente quando detecta qualquer pedra de gelo na atmosfera."
        ],
        "A",
        "Assinatura polarimétrica de granizo severo: Gotas grandes de chuva achatam-se em discos oblatos pelo atrito com o ar, exibindo Z_DR muito positivo (2 a 4 dB); pedras de granizo, por tombarem desordenadamente durante a queda (tumbling), comportam-se isotropicamente para a radiação polarizada, resultando em Z_DR ≈ 0 dB mesmo com Z_H > 60 dBZ.",
        "Queda do coeficiente de correlação (ρ_hv): A coexistência desordenada de pedras de gelo gigantes, água líquida e formatos espiculados degrada a correlação entre os ecos horizontais e verticais (ρ_hv cai de > 0,98 para valores entre 0,80 e 0,92), caracterizando com precisão a assinatura de granizo destrutivo."
    ),
    (
        "A 'Linha de Instabilidade' (Squall Line) e o 'Sistema Convectivo de Mesoescala' (SCM) desenvolvem uma circulação de retorno característica após a passagem do bordo de ataque convectivo. Qual é a estrutura e o mecanismo formador da corrente descendente de retaguarda (Rear Inflow Jet - RIJ) que frequentemente alimenta vendavais destrutivos em superfície (downbursts)?",
        [
            "O ar seco de médios níveis entra pela retaguarda do sistema atraído pelo núcleo de baixa pressão mesoescala gerado sob a bigorna estratiforme; a evaporação da chuva resfria intensamente esse ar que afunda adiabaticamente por empuxo negativo acelerando em direção ao solo.",
            "O calor das queimadas florestais empurra o ar para baixo com a força de um pistão mecânico.",
            "A gravidade da Lua puxa o topo da nuvem cumulonimbus em direção ao solo.",
            "O vento alísio de nordeste é refletido pelo solo e ricocheteia de volta para as nuvens.",
            "O ar do jato é formado por vapor de gasolina liberado por aviões comerciais que sobrevoam a tempestade."
        ],
        "A",
        "Dinâmica do Rear Inflow Jet (RIJ) em SCMs: A inclinação para trás da corrente ascendente deposita precipitação sobre a média troposfera; a evaporação da chuva no ar seco ambiental esfria a massa de ar; por resfriamento e conservação de momento, um jato veloz de ar de médios níveis é sugado pela retaguarda.",
        "Impacto em vendavais de superfície (Bow Echo): Ao descer impulsionado por empuxo térmico negativo (negative buoyancy), o RIJ transfere momento linear horizontal direto para o solo; ao atingir a superfície, espalha-se como uma microexplosão (derecho / downburst), gerando rajadas de vento em linha reta que superam 100 a 140 km/h."
    ),
    (
        "O fenômeno do 'Bloqueio Atmosférico' (Atmospheric Blocking) nas latitudes médias altera profundamente as estações do ano ao impedir a progressão zonal normal das ondas de Rossby por semanas seguidas. Qual configuração sinótica de alta pressão em altos níveis (como o bloqueio tipo Ômega - Ω ou dipolo de Rex) caracteriza um bloqueio atmosférico persistente sobre o centro-sul do Brasil?",
        [
            "Um anticiclone dinâmico de grande escala em médios e altos níveis quase-estacionário, flanqueado por cavados a oeste e a leste, que desvia as frentes frias para o oceano Atlântico e aprisiona ar quente e seco sobre a região bloqueada, gerando ondas de calor históricas e estiagens críticas.",
            "Uma camada de nuvens baixas que cobre o continente impedindo a passagem da luz do Sol por vinte anos.",
            "Um canal de vácuo onde o ar se move a duzentos quilômetros por hora em direção ao polo norte.",
            "Um conjunto de cinco furacões simultâneos que giram sobre a cidade de Brasília sem parar.",
            "A paralisação da evaporação da água de todos os rios da bacia hidrográfica do Paraná."
        ],
        "A",
        "Geometria e dinâmica de bloqueios atmosféricos: Na carta de 500 hPa, o escoamento zonal meandra em um grande anticiclone em forma de letra grega Ômega (Ω); o jato polar é forçado a bifurcar-se para o sul e para o norte da crista estacionária.",
        "Consequências climáticas extremas: No Brasil Central e Sudeste, o anticiclone de bloqueio impõe subsidência contínua de ar seco; sistemas frontais oceânicos são desviados prematuramente para o alto mar ao largo da costa do Rio Grande do Sul, sustentando semanas consecutivas de céu sem nuvens, baixa umidade relativa (< 20%), calor extremo fora de época e estagnação da poluição urbana."
    ),
    (
        "A 'Espessura Geopotencial' (Geopotential Thickness / ΔZ) entre dois níveis de pressão atmosférica (como a espessura da camada 1000 - 500 hPa) é deduzida diretamente a partir da equação hidrostática e da lei dos gases ideais (Equação Hipsométrica): ΔZ = (R_d * T_v_média / g_0) * ln(p_1 / p_2). Qual é a aplicação prática direta do cálculo da espessura geopotencial na previsão de precipitação invernal sólida (chuva versus neve)?",
        [
            "Como a espessura é estritamente proporcional à temperatura virtual média da camada de ar, valores de espessura 1000-500 hPa abaixo do limiar crítico de cerca de 5.400 metros geométricos indicam uma coluna atmosférica suficientemente fria para que a precipitação atinja a superfície na forma de neve em vez de chuva.",
            "A espessura mede o tamanho físico das gotas de chuva que caem dos telhados das residências.",
            "Valores altos de espessura indicam que a gravidade da Terra diminuiu na cidade da previsão.",
            "A espessura geopotencial serve apenas para calcular a profundidade das crateras lunares.",
            "A equação hipsométrica indica que a neve só se forma se a pressão do ar for rigorosamente igual a zero."
        ],
        "A",
        "Equação Hipsométrica e temperatura média da camada: ΔZ = (R_d / g₀) ln(1000/500) * T_v ≈ 20,3 * T_v; a espessura geopotencial é um termômetro volumétrico integrado de toda a metade inferior da troposfera.",
        "Regra clássica da cota crítica de 5.400 m: Em meteorologia de latitudes médias e altas, o limiar de 5.400 m (540 dam) é o marcador empírico padrão da isoterma de 0 °C em baixos níveis; espessuras inferiores a 5.400 m atestam que a camada atmosférica inferior é gélida o bastante para que os cristais de gelo não sofram fusão antes de atingir o solo, viabilizando precipitação nivosa nas serras do Sul do Brasil."
    ),
    (
        "A 'Camada Limite Planetária' (PBL - Planetary Boundary Layer) é a porção da troposfera diretamente influenciada pelo contato e atrito com a superfície da Terra, respondendo a forçantes superficiais em escalas de tempo de uma hora ou menos. Como o ciclo diurno de estabilidade térmica altera a altura da PBL entre uma tarde ensolarada e uma madrugada de céu limpo?",
        [
            "À tarde, a convecção turbulenta gerada pelo aquecimento da superfície expande a PBL para alturas de 1.500 a 3.000 metros (Camada Limite Convectiva bem misturada); na madrugada, o resfriamento radiativo do solo colapsa a turbulência, confinando a camada limite em uma camada estável superficial rasa de apenas 100 a 300 metros encimada por uma camada residual.",
            "A PBL tem altura constante e idêntica de dez quilômetros em todos os minutos do dia e da noite.",
            "À tarde a PBL desaparece e na madrugada ela atinge a órbita da Estação Espacial Internacional.",
            "A altura da PBL depende exclusivamente da fase em que a Lua se encontra no espaço.",
            "A camada limite planetária só existe durante tempestades de neve nos polos da Terra."
        ],
        "A",
        "Evolução diurna da Camada Limite Planetária: De dia, o fluxo de calor sensível de superfície dispara plumas térmicas turbulentas que homogeneízam o ar, elevando a cúpula da camada de mistura convectiva (Convective Boundary Layer - CBL) até a base da inversão de topo (1 a 3 km).",
        "Colapso noturno e Camada Residual (RL): Com o cessar da insolação ao pôr do sol, o resfriamento da superfície gera uma camada superficial estável (Stable Boundary Layer - SBL) fria e rasa (100-300 m); o ar misturado do dia anterior permanece desacoplado acima como camada residual, retendo poluentes em suspensão que não se misturam com o solo até o amanhecer seguinte."
    ),
    (
        "Em análise de massas de ar e processos de condensação, a 'Equação de Conservação de Energia da Parcela em Ascensão Saturada' define a taxa adiabática pseudoadiabática úmida (Γ_w = -dT/dz). Por que a taxa de resfriamento adiabático do ar saturado (Γ_w ≈ 4 a 6 °C/km) é significativamente MENOR do que a taxa adiabática do ar seco (Γ_d ≈ 9,8 °C/km)?",
        [
            "Porque, à medida que a parcela de ar saturada sobe e resfria, o vapor d'água condensa-se continuamente, liberando uma quantidade colossal de calor latente de condensação (L_v ≈ 2,5 x 10⁶ J/kg) que aquece internamente a parcela e compensa parcialmente o resfriamento por expansão mecânica.",
            "Porque o ar saturado não sofre expansão mecânica de volume durante a subida na atmosfera.",
            "Porque as gotas de chuva absorvem oxigênio frio e o transformam em calor nuclear espontâneo.",
            "Porque a gravidade terrestre diminui de intensidade dentro das nuvens de chuva.",
            "Porque a taxa adiabática seca foi calculada com erros de trigonometria por cientistas antigos."
        ],
        "A",
        "Termodinâmica da liberação de calor latente de condensação: Pela Primeira Lei da Termodinâmica para ar saturado: c_p dT - α dp = -L_v dq_s; a condensação de água atua como uma fonte interna contínua de entalpia.",
        "Diferença entre Γ_d e Γ_w: No ar seco (sem condensação), Γ_d = g / c_p = 9,8 °C/km; no ar saturado, o calor latente devolvido amortece a perda térmica para Γ_w = Γ_d * [ (1 + (L_v q_s)/(R_d T)) / (1 + (L_v² q_s)/(c_p R_v T²)) ]; em ar tropical quente e úmido onde q_s é alta, Γ_w atinge valores tão baixos quanto 4 °C/km, conferindo enorme empuxo positivo e alimentando correntes ascendentes em cumulonimbus."
    ),
    (
        "A 'Vorticidade Relativa' (ζ = ∂v/∂x - ∂u/∂y) mede a rotação do escoamento do ar em relação à superfície da Terra. Em uma carta sinótica do Hemisfério Sul, qual é o sinal matemático convencional atribuído à vorticidade ciclônica (rotação horária) e à vorticidade anticiclônica (rotação anti-horária)?",
        [
            "No Hemisfério Sul, a rotação horária (ciclônica, associada a centros de baixa pressão) possui convenção matemática de sinal NEGATIVO (ζ < 0), enquanto a rotação anti-horária (anticiclônica, associada a altas pressões) possui sinal POSITIVO (ζ > 0), invertendo a convenção de sinais do Hemisfério Norte.",
            "No Hemisfério Sul todas as vorticidades são nulas porque os ventos sopram em linha reta.",
            "Ambas as rotações possuem sempre sinal positivo em todos os pontos do planeta Terra.",
            "A rotação ciclônica possui sinal infinito e a anticiclônica é igual a raiz quadrada de dois.",
            "A convenção de sinais é alterada a cada minuto de acordo com a direção da bússola."
        ],
        "A",
        "Convenção de sinais da vorticidade no Hemisfério Sul: Pela regra da mão direita no plano cartesiano tridimensional (com o eixo z apontando para cima), o sentido anti-horário é algebricamente positivo e o horário é negativo.",
        "Inversão hemisférica da dinâmica de rotação: No HN, ciclones giram no sentido anti-horário (ζ > 0) e anticiclones no sentido horário (ζ < 0); no HS, a força de Coriolis deflete o fluxo convergente para a esquerda, forçando ciclones a girar no sentido horário (logo, ζ < 0 no HS) e anticiclones no sentido anti-horário (ζ > 0), aspecto fundamental na leitura de produtos de modelos meteorológicos."
    ),
    (
        "Na identificação de frentes meteorológicas por imagens de satélite e dados de superfície, o fenômeno da 'Frontogênese' refere-se ao processo dinâmico e termodinâmico de intensificação do gradiente horizontal de temperatura da frente ao longo do tempo (d|∇T|/dt > 0). Qual padrão de deformação do campo de vento de grande escala é o mais eficaz em promover a frontogênese?",
        [
            "O campo de deformação por confluência (escoamento confluente onde o eixo de dilatação é paralelo às isotermas), que aproxima parcelas de ar com temperaturas contrastantes, estreitando a distância horizontal entre as isotermas e intensificando o gradiente frontal.",
            "O escoamento puramente rotacional uniforme que gira em torno de si mesmo sem deformação.",
            "Ventos fracos que sopram paralelamente ao gradiente térmico sem aproximação de massas de ar.",
            "A ausência total de movimento do ar em todo o hemisfério durante o período de medição.",
            "O vento vertical descendente que afunda as nuvens em direção ao solo arenoso."
        ],
        "A",
        "Função de Frontogênese de Petterssen: F = (1/2) |∇T| * (D_c cos(2θ) - D_h), onde D_c é a deformação confluente e D_h é a divergência horizontal.",
        "Mecanismo de confluência térmica: Quando o campo de escoamento possui confluência com o eixo de estiramento alinhado ao longo das isotermas, o fluxo atua mecanicamente como uma prensa que comprime o espaçamento entre as linhas isotérmicas; a taxa de variação espacial da temperatura atinge valores abruptos (ex: salto térmico de mais de 10 °C em 50 km), consolidando uma frente fria ativa e violenta."
    ),
    (
        "A 'Corrente de Jato Subtropical' (STJ) localiza-se na borda polar da Célula de Hadley em altitudes de cerca de 12 km (200 hPa). Qual é o mecanismo de conservação dinâmica que gera a Corrente de Jato Subtropical e por que ela se diferencia geneticamente da Corrente de Jato Polar (PFJ)?",
        [
            "A STJ é gerada primariamente pela conservação do momento angular do ar equatorial que se desloca para o polo na Célula de Hadley; enquanto a PFJ é gerada primariamente pelo forte gradiente térmico horizontal concentrado na frente polar através do vento térmico na média troposfera.",
            "A STJ é produzida pelo atrito das copas das árvores da floresta amazônica contra as nuvens.",
            "A PFJ é gerada pela gravidade da Lua e a STJ é gerada pela queima de combustíveis fósseis.",
            "Ambos os jatos são formados pela mesma reação química de fusão nuclear que ocorre no ar.",
            "Não existe diferença genética, sendo o mesmo jato que muda de nome a cada estação do ano."
        ],
        "A",
        "Origem e distinção dinâmica dos jatos: O Jato Subtropical (STJ) ancora-se no topo do ramo descendente da Célula de Hadley (~30° de latitude); como o ar ascende no equador com alta velocidade angular e converge para o eixo da Terra ao rumar para os trópicos, a conservação de momento angular (M = Ω r² + u r) impulsiona o vento zonal de oeste a altitudes de ~200 hPa.",
        "Contraste com o Jato da Frente Polar: O Jato Polar (PFJ) ancora-se em latitudes médias e altas (~50-60° de latitude) e em cotas ligeiramente mais baixas (~300 hPa); sua física depende estritamente do choque térmico de massas de ar (baroclinia) traduzido em vento térmico vertical, meandrando intensamente com as ondas de Rossby."
    ),
    (
        "A 'Advecção de Temperatura' [-v · ∇T = -(u ∂T/∂x + v ∂T/∂y)] é uma das variáveis mais analisadas na previsão de curto e médio prazo. Se em uma camada de 850 hPa sobre o Rio Grande do Sul o vento sopra do quadrante Norte com velocidade de 20 m/s e a temperatura aumenta em direção ao norte (gradiente meridional ∂T/∂y > 0), qual processo térmico está ocorrendo sobre o estado e qual impacto na pressão de superfície?",
        [
            "Ocorre intensa Advecção de Ar Quente (WAA - Warm Air Advection), que atua aquecendo a camada troposférica e, por dilatação hidrostática e queda da densidade do ar na coluna, induz queda na pressão atmosférica à superfície e favorece o levantamento de ar.",
            "Ocorre Advecção de Ar Frio imediata com formação instantânea de gelo em todo o estado.",
            "A temperatura do ar congela no zero absoluto e a pressão da superfície duplica de valor.",
            "A velocidade do vento anula a temperatura e o ar para de se mover na horizontal.",
            "O processo térmico não produz nenhuma alteração na pressão por ser um escoamento adiabático."
        ],
        "A",
        "Cálculo e sinal da advecção térmica: Vento do norte tem componente meridional v < 0 (soprando para o sul); como ∂T/∂y > 0 (mais quente ao norte), a advecção é -v * (∂T/∂y) = -(-20) * (+∂T/∂y) > 0; o resultado positivo atesta Advecção Quente (WAA).",
        "Impacto na coluna de espessura e pressão: A injeção contínua de ar mais quente expande a espessura geopotencial da camada de acordo com a equação hipsométrica; a coluna de ar torna-se mais leve (menos densa), promovendo queda da pressão barométrica à superfície (ciclogênese térmica) e desestabilizando o perfil atmosférico pré-frontal."
    ),
    (
        "O fenômeno meteorológico de 'Geleira de Radiação' (ou Geada Negra) difere física e visualmente da 'Geada Branca' tradicional de inverno. O que caracteriza a ocorrência de uma Geada Negra e por que ela é tão devastadora para as lavouras de café e agricultura no Sul e Sudeste do Brasil?",
        [
            "Ocorre quando uma massa de ar polar extremamente fria e com umidade relativa muito baixa invade a região com vento moderado a forte; a temperatura cai abaixo de zero grau sem que o ponto de orvalho seja atingido (não ocorre congelamento de vapor d'água na superfície da planta), congelando a seiva no interior dos tecidos vegetais e provocando necrose interna e escurecimento imediato das folhas.",
            "Ocorre quando cinzas de queimadas vulcânicas caem sobre as plantações de café queimando as sementes.",
            "Ocorre quando a Lua cheia projeta uma sombra escura que queima as folhas por radiação ultravioleta.",
            "É uma tempestade de granizo negro composto de carvão mineral puro que quebra os galhos.",
            "A geada negra é um mito popular que não produz nenhum tipo de dano na agricultura brasileira."
        ],
        "A",
        "Fisiopatologia da Geada Negra (Advective Frost): Na geada branca (radiativa), o resfriamento noturno calmo atinge o ponto de orvalho negativo; o vapor d'água sublima na superfície da folha como cristais brancos de gelo (processo exotérmico que libera calor latente de fusão e protege temporariamente o interior da célula).",
        "Morte celular por dessecação e congelamento intracelular: Na geada negra (advectiva), a temperatura do ar cai abaixo de 0 °C mas o ar está tão seco que T > T_d; sem a camada externa de orvalho congelado protetor, a seiva intracelular congela em cristais pontiagudos que dilaceram as membranas plasmáticas; com a morte e necrose dos tecidos, a planta colapsa e adquire aspecto queimado e escurecido (daí o termo 'geada negra')."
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

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-15-previsao-do-tempo-variaveis-meteorologicas/ebooks/ef08ci15-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Terra e Universo"')
    linhas.append('objeto_de_conhecimento: "Previsão do tempo e variáveis meteorológicas"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI15"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-15-previsao-do-tempo-variaveis-meteorologicas/ebooks/ef08ci15.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "previsão do tempo"')
    linhas.append('  - "variáveis meteorológicas"')
    linhas.append('  - "pressão atmosférica e barômetro"')
    linhas.append('  - "umidade relativa e ponto de orvalho"')
    linhas.append('  - "massas de ar no Brasil"')
    linhas.append('  - "cartas sinóticas e frentes"')
    linhas.append('  - "isóbaras e ciclones"')
    linhas.append('  - "modelagem numérica"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), INMET e CPTEC/INPE"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Previsão do Tempo: Variáveis Físicas, Instrumentação e Análise Sinótica\n")

    # Básicas (1 a 20)
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for idx, q in enumerate(q_basicas, start=1):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI15 | dificuldade: basico | objeto: Previsão do tempo e variáveis meteorológicas -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI15 | dificuldade: intermediario | objeto: Previsão do tempo e variáveis meteorológicas -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI15 | dificuldade: dificil | objeto: Previsão do tempo e variáveis meteorológicas -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- HOLTON, James R.; HAKIM, Gregory J. An Introduction to Dynamic Meteorology. 5. ed. Amsterdã: Academic Press, 2013.")
    linhas.append("- INSTITUTO NACIONAL DE METEOROLOGIA (INMET). Normais Climatológicas do Brasil. Brasília: INMET, 2020.")
    linhas.append("- VAREJÃO-SILVA, M. A. Meteorologia e Climatologia. Versão Digital 2. Recife: [s.n.], 2006.")
    linhas.append("- WALLACE, John M.; HOBBS, Peter V. Atmospheric Science: An Introductory Survey. 2. ed. Burlington: Academic Press, 2006.\n")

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

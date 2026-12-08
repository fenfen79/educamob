# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 16: Alterações Climáticas e Equilíbrio Socioambiental
Habilidade: EF08CI16
Série: 8º Ano do Ensino Fundamental
"""

import subprocess
import sys

DESTINO_FINAL = "content/fundamental-2/8-ano/ciencias/cap-16-alteracoes-climaticas-iniciativas-equilibrio/ebooks/ef08ci16-exercicios.md"
HABILIDADE = "EF08CI16"
OBJETO = "Alterações climáticas e equilíbrio socioambiental"

# 20 Questões Básicas (q01 a q20)
basicas = [
    (
        "Qual é a função vital desempenhada pelo 'efeito estufa natural' para a manutenção da vida na Terra?",
        [
            "Reter parte da radiação térmica infravermelha emitida pela superfície terrestre, mantendo a temperatura média global em torno de 15 °C favorável à água líquida e aos seres vivos.",
            "Refletir toda a luz visível do Sol de volta para o cosmos, garantindo que o planeta permaneça em escuridão constante.",
            "Eliminar completamente o oxigênio da troposfera para impedir a queima espontânea das florestas.",
            "Congelar a superfície dos oceanos para evitar que os continentes afundem no manto rochoso.",
            "Atrair meteoritos incandescentes para aquecer artificialmente as camadas altas da atmosfera."
        ],
        "A",
        "Efeito estufa natural: Sem esse aprisionamento térmico molecular natural, a Terra irradiaria todo o seu calor para o espaço e apresentaria uma temperatura média superficial congelante de cerca de -18 °C."
    ),
    (
        "Qual é a diferença conceitual e física primordial entre o fenômeno do 'Efeito Estufa' e a 'Camada de Ozônio'?",
        [
            "O efeito estufa atua na troposfera retendo calor infravermelho emitido pelo solo terrestre aquecido; já a camada de ozônio situa-se na estratosfera e atua filtrando os raios ultravioleta prejudiciais emitidos pelo Sol.",
            "O efeito estufa ocorre exclusivamente dentro de plantações agrícolas fechadas e a camada de ozônio existe apenas sobre os polos da Terra.",
            "A camada de ozônio aquece o fundo dos oceanos e o efeito estufa congela os gases da atmosfera superior.",
            "Ambos são exatamente a mesma molécula de gás operando na mesma altitude e com idêntica função biológica.",
            "O efeito estufa destrói a água potável dos rios e a camada de ozônio é responsável pela formação das dunas de areia."
        ],
        "A",
        "Efeito estufa versus Camada de ozônio: Gases estufa (como CO2 e CH4) retêm fótons térmicos infravermelhos na troposfera (até ~12 km); o ozônio estratosférico (O3, entre 15 e 35 km) absorve a radiação ionizante solar ultravioleta (UV-B e UV-C)."
    ),
    (
        "Qual é o principal gás de efeito estufa antrópico em volume cumulativo emitido pelas sociedades industriais contemporâneas?",
        [
            "Dióxido de carbono (CO2), derivado principalmente da combustão de combustíveis fósseis e do desmatamento.",
            "Gás hélio (He), liberado exclusivamente durante o enchimento de balões de festa infantil.",
            "Gás argônio (Ar), resultante do funcionamento de lâmpadas incandescentes antigas.",
            "Monóxido de cloro (ClO), produzido pela respiração das plantas durante o período noturno.",
            "Criptônio puro (Kr), gerado pela evaporação natural da água mineral dos riachos."
        ],
        "A",
        "Dióxido de carbono (CO2): Sua concentração global saltou de ~280 ppm na era pré-industrial para mais de 420 ppm na atualidade, apresentando tempo de permanência atmosférica de centenas de anos."
    ),
    (
        "Sobre o gás metano (CH4), qual alternativa retrata com precisão seu impacto termodinâmico comparado ao CO2 e suas fontes geradoras?",
        [
            "Apresenta um Potencial de Aquecimento Global cerca de 28 a 30 vezes superior ao do CO2 em horizonte centenário, tendo na fermentação entérica pecuária e nos aterros sanitários expressivas fontes antrópicas.",
            "Não exerce nenhuma retenção de calor na troposfera, sendo completamente inerte no balanço radiativo do planeta.",
            "Possui capacidade de resfriar a estratosfera, revertendo de imediato todo o calor do solo urbano.",
            "Origina-se unicamente da fotossíntese de algas marinhas microscópicas em águas polares profundas.",
            "É o principal gás emitido pelo escape de bicicletas e veículos movidos a pedal."
        ],
        "A",
        "Potencial do Metano (CH4): Embora de menor volume atmosférico que o dióxido de carbono, o metano retém calor com muito maior eficiência intermolecular, sendo emitido por ruminantes, decomposição anaeróbica de resíduos orgânicos e vazamentos de combustíveis fósseis."
    ),
    (
        "No Brasil, qual setor de atividades econômicas desponta historicamente como o maior emissor de gases de efeito estufa (quase metade do total nacional)?",
        [
            "Mudança de Uso da Terra e Florestas, impulsionada pelo desmatamento e queimadas na Amazônia e no Cerrado.",
            "Queima maciça de carvão mineral em usinas termelétricas situadas no litoral.",
            "Geração termonuclear de energia atômica nas usinas da costa sudeste.",
            "Emissão por aquecimento residencial a óleo diesel durante invernos rigorosos.",
            "Fabricação exclusiva de baterias alcalinas para brinquedos eletrônicos."
        ],
        "A",
        "Perfil nacional de emissões: Ao contrário de nações industrializadas do norte que emitem majoritariamente via transporte fóssil e matriz térmica, o Brasil concentra a liderança de suas emissões na conversão florestal predatória (desmatamento ilegal para abertura de pastagens)."
    ),
    (
        "O que estabeleceu o histórico 'Acordo de Paris' aprovado no âmbito da ONU em 2015 como compromisso global central?",
        [
            "Limitar o aquecimento global médio bem abaixo de 2 °C acima dos níveis pré-industriais, buscando esforços contínuos para conter o aumento em 1,5 °C.",
            "Obrigar todas as nações a suspenderem o uso de eletricidade durante dez anos consecutivos.",
            "Permitir o aumento irrestrito da temperatura até atingir 10 °C no próximo século.",
            "Proibir a navegação marítima e o comércio de alimentos frescos entre os continentes.",
            "Exigir a destruição de todos os painéis solares e turbinas eólicas já instalados no mundo."
        ],
        "A",
        "Acordo de Paris (2015): Tratado multilateral pelo qual quase 200 países pactuaram metas voluntárias juridicamente balizadas (NDCs) visando descarbonizar suas matrizes até meados do século para estabilizar o sistema climático planetário."
    ),
    (
        "Qual processo físico-químico marinho é desencadeado quando os oceanos absorvem frações expressivas do CO2 liberado na atmosfera?",
        [
            "Acidificação oceânica, decorrente da formação de ácido carbônico e aumento de íons hidrogênio livres que degradam estruturas de calcita e aragonita.",
            "Aumento violento do pH marinho, tornando a água extremamente alcalina e transformando o sal em açúcar.",
            "Congelamento imediato das zonas equatoriais dos mares em profundidades abissais.",
            "Multiplicação espontânea do oxigênio líquido dissolvido que impede a respiração de tubarões.",
            "Solidificação instantânea de toda a areia das praias continentais em rochas de granito."
        ],
        "A",
        "Acidificação oceânica: A reação CO2 + H2O <-> H2CO3 <-> H+ + HCO3- gera íons H+ livres que reagem com íons carbonato (CO3^2-), inviabilizando a síntese de carbonato de cálcio por corais e organismos bivalves."
    ),
    (
        "Por quais dois fatores físicos conjugados ocorre a elevação contínua do nível médio das águas marinhas globais sob o aquecimento planetário?",
        [
            "Aporte de água doce do degelo de geleiras continentais emersas e expansão térmica do volume das moléculas de água oceânica aquecidas.",
            "Queda acelerada de chuva ácida sobre vulcões e evaporação de rios subterrâneos.",
            "Redução do peso da atmosfera e criação espontânea de novas fontes termais no fundo das fossas.",
            "Acúmulo de poeira cósmica no fundo dos mares e decaimento radioativo da areia das dunas.",
            "Proliferação de grandes cetáceos que ocupam espaço volumétrico excessivo nas bacias."
        ],
        "A",
        "Mecanismos de subida dos mares: O degelo de gelo assentado sobre terras continentais (Groenlândia, Antártica, geleiras alpinas) adiciona massa líquida, enquanto o aquecimento da coluna d'água promove expansão volumétrica de suas moléculas."
    ),
    (
        "O que caracteriza o microclima urbano conhecido como 'Ilha de Calor' nas grandes metrópoles contemporâneas?",
        [
            "Elevação expressiva da temperatura em zonas urbanas densamente impermeabilizadas e pavimentadas em relação às áreas rurais e vegetadas circunvizinhas.",
            "Resfriamento polar dos bairros residenciais provocado pela sombra contínua dos edifícios.",
            "Formação de bancos de gelo flutuante no centro de avenidas asfaltadas no horário de verão.",
            "Surgimento de correntes marinhas salgadas nos túneis das linhas de metrô urbano.",
            "Desaparecimento total da gravidade em praças arborizadas durante tempestades noturnas."
        ],
        "A",
        "Ilha de calor urbana: Causada pelo baixo albedo de asfaltos e telhados escuros (que acumulam radiação solar), calor residual de motores e aparelhos de refrigeração e ausência de evapotranspiração arbórea."
    ),
    (
        "Por que o plantio massivo e a conservação de florestas nativas são considerados valiosos 'sumidouros naturais de carbono'?",
        [
            "Porque os vegetais realizam fotossíntese, retirando CO2 atmosférico e incorporando os átomos de carbono nas moléculas de celulose e biomassa de seus tecidos.",
            "Porque as raízes das árvores liberam metano no solo para eliminar as rochas calcárias.",
            "Porque as folhas atuam como espelhos que refletem a gravidade da Terra de volta ao Sol.",
            "Porque as plantas queimam oxigênio para resfriar as nuvens carregadas de relâmpagos.",
            "Porque a copa das árvores impede que os raios de luz solar cheguem ao topo da atmosfera."
        ],
        "A",
        "Sequestro biológico de carbono: Na fotossíntese (6 CO2 + 6 H2O -> C6H12O6 + 6 O2), o carbono é fixado na matéria orgânica sólida vegetal (madeira, caules, raízes), retirando-o da circulação gasosa aquecedora."
    ),
    (
        "Ao escutar que 'fez frio de 4 °C nesta madrugada na serra, logo o aquecimento global acabou', qual erro de interpretação científica se comete?",
        [
            "Confunde-se a flutuação pontual e momentânea do tempo meteorológico com a tendência estatística de longo prazo do clima global.",
            "Ignora-se que a serra gaúcha não pertence ao planeta Terra nem à sua atmosfera.",
            "Esquece-se que os termômetros manuais são proibidos de registrar temperaturas positivas.",
            "Desconsidera-se que o gelo não possui relação termodinâmica com a energia térmica.",
            "Supõe-se falsamente que a Lua é a única causadora das correntes de vento do país."
        ],
        "A",
        "Tempo versus Clima: Episódios locais de frio invernal retratam a dinâmica instantânea de massas de ar polar transitórias, sem refutar a elevação sistemática da temperatura média calculada na escala climática planetária multidecenal."
    ),
    (
        "Em termos de sustentabilidade no campo, qual prática preconizada pelo Plano ABC+ (Agricultura de Baixo Carbono) preserva a umidade do solo e sequestra carbono?",
        [
            "Plantio direto na palha associado à rotação de culturas e manutenção de cobertura orgânica constante sobre o terreno.",
            "Queimada anual sistemática da vegetação nativa para enriquecer a terra com cinzas voláteis.",
            "Aração profunda diária com tombamento contínuo da terra exposta ao sol tórrido.",
            "Uso irrestrito de adubos sintéticos nitrogenados diluídos nos mananciais de abastecimento.",
            "Drenagem e dessecação de nascentes para ampliar áreas planas de pastoreio exaustivo."
        ],
        "A",
        "Plantio direto: Evita a perturbação mecânica da terra, diminui a oxidação da matéria orgânica acumulada, protege contra erosão hídrica/eólica e estoca carbono de maneira estável no solo agrícola."
    ),
    (
        "Como a substituição de combustíveis derivados de petróleo por fontes elétricas em frotas de transporte público reduz o aquecimento global?",
        [
            "Diminui a queima de diesel nas ruas, mitigando o lançamento de CO2 fóssil na atmosfera, sobretudo quando a matriz de eletricidade é renovável.",
            "Impede que os ônibus circulem em alta velocidade, diminuindo o atrito dos pneus com as nuvens.",
            "Faz com que os veículos emitam vapor de cloro que limpa os gases tóxicos da atmosfera superior.",
            "Converte o dióxido de carbono dos passageiros em barras de ferro reaproveitáveis.",
            "Elimina a gravidade urbana ao redor dos corredores de tráfego expressos."
        ],
        "A",
        "Eletrificação veicular: Substitui motores a combustão interna (que queimam hidrocarbonetos fósseis emitindo CO2 e fuligem) por motores elétricos eficientes abastecidos preferencialmente por fontes limpas (hidrelétrica, eólica, solar)."
    ),
    (
        "Qual é a consequência do aumento das temperaturas médias das superfícies oceânicas sobre os ciclones tropicais e furacões?",
        [
            "Fornece maior aporte de energia térmica e vapor de água latente, intensificando o potencial destrutivo, a força dos ventos e os volumes pluviométricos desses sistemas.",
            "Elimina de forma permanente qualquer formação de nuvens ou ventos em todo o planeta.",
            "Provoca a desaceleração das marés oceânicas até sua completa imobilização no litoral.",
            "Faz com que os ventos tempestuosos girem apenas no sentido inverso da gravidade local.",
            "Transforma as águas tropicais mornas em blocos sólidos de gelo durante o auge do verão."
        ],
        "A",
        "Termodinâmica de tempestades: Águas marinhas com temperaturas elevadas (acima de 26,5 °C) aceleram as taxas de evaporação e condensação ascendente, alimentando ciclones com maior poder energético e destrutividade."
    ),
    (
        "O que representa o fenômeno do 'branqueamento de corais' registrado com frequência crescente em ecossistemas de recifes?",
        [
            "A expulsão das microalgas simbiontes (zooxantelas) pelos pólipos de coral em decorrência do estresse térmico por águas anormalmente quentes.",
            "O acúmulo de pó de giz marinho sobre a carcaça de peixes herbívoros.",
            "A pintura artificial realizada por mergulhadores para proteger os animais da luz solar.",
            "O congelamento imediato dos pólipos marinhos pela passagem de icebergs tropicais.",
            "A multiplicação saudável de exoesqueletos que aumenta a expectativa de vida dos corais."
        ],
        "A",
        "Branqueamento de corais: Diante de anomalias térmicas positivas prolongadas no mar, os corais expelem as zooxantelas que lhes conferiam coloração e nutrientes fotossintéticos; privados de alimento e imunidade, tornam-se esbranquiçados e correm risco severo de morte em massa."
    ),
    (
        "Qual estratégia de urbanismo sustentável contribui diretamente para atenuar as ilhas de calor e melhorar a drenagem de águas de chuva em metrópoles?",
        [
            "Implantação de parques urbanos, telhados verdes, arborização viária e pisos permeáveis com jardins de chuva.",
            "Asfaltamento integral de todas as praças públicas e canalização fechada de cursos d'água.",
            "Derrubada sistemática de árvores antigas para facilitar a incidência de radiação direta sobre o solo.",
            "Instalação de espelhos gigantes voltados para o centro financeiro durante o meio-dia.",
            "Proibição de qualquer tipo de vegetação ou gramado em condomínios residenciais."
        ],
        "A",
        "Infraestrutura verde urbana: A cobertura vegetal promove sombra, resfriamento microclimático por evapotranspiração contínua e recarga natural do lençol freático, aliviando o estresse térmico de ilhas de calor."
    ),
    (
        "Por que o óxido nitroso (N2O) é um gás estufa monitorado com tanta seriedade nos relatórios de inventários climáticos?",
        [
            "Apresenta alto potencial de aquecimento global (quase 300 vezes superior ao do CO2) e decorre fundamentalmente do manejo intensivo de fertilizantes nitrogenados agrícolas.",
            "Trata-se de um gás inofensivo que destrói naturalmente todas as moléculas de metano do ar.",
            "É o principal gás respirado pelos peixes de água doce em represas de usinas.",
            "Origina-se exclusivamente da decomposição de ferro metálico em galpões industriais secos.",
            "Não absorve nenhuma fração de radiação infravermelha, agindo apenas na formação de areia."
        ],
        "A",
        "Óxido nitroso (N2O): Liberado por processos bacterianos de desnitrificação em solos que recebem adubação nitrogenada em excesso, esse composto retém calor de forma extremamente potente e degrada a camada de ozônio."
    ),
    (
        "O que significa a expressão 'pegada de carbono' (carbon footprint) associada ao consumo de um indivíduo ou produto?",
        [
            "A mensuração do volume total de emissões diretas e indiretas de gases de efeito estufa geradas ao longo do ciclo de vida daquela atividade ou mercadoria.",
            "O tamanho em centímetros do sapato utilizado por trabalhadores de minas de carvão.",
            "A quantidade de fuligem visível deixada pela sola do calçado em pistas de aeroportos.",
            "O peso em toneladas de carvão mineral comprado anualmente por uma família no supermercado.",
            "A profundidade da perfuração de petróleo necessária para encontrar combustível fóssil."
        ],
        "A",
        "Pegada de carbono: Indicador socioambiental que contabiliza em equivalentes de dióxido de carbono (CO2e) o forçamento gerado por ações humanas individuais, industriais ou logísticas desde a matéria-prima até o descarte."
    ),
    (
        "Por que as populações de baixa renda e comunidades que habitam encostas de morros ou margens de córregos sofrem desproporcionalmente mais com as alterações climáticas?",
        [
            "Devido à vulnerabilidade socioambiental e carência de infraestrutura resiliente, saneamento e contenção de encostas frente a chuvas extremas e ondas de calor.",
            "Porque essas famílias possuem maior quantidade de veículos movidos a combustível fóssil que as classes ricas.",
            "Porque o ar sobre áreas de menor renda não contém moléculas de nitrogênio nem de oxigênio.",
            "Porque a gravidade atua com o dobro de força sobre terrenos onde residem trabalhadores braçais.",
            "Porque as nuvens de tempestade são atraídas exclusivamente por habitações comunitárias populares."
        ],
        "A",
        "Justiça climática e vulnerabilidade: Grupos socialmente vulnerabilizados enfrentam desvantagens habitacionais críticas (risco geológico de deslizamentos e inundações periódicas), sofrendo impactos mais severos embora historicamente tenham contribuído menos com emissões industriais."
    ),
    (
        "Qual é o objetivo primordial da 'transição energética' preconizada por acordos ambientais internacionais?",
        [
            "Migrar progressivamente a matriz de energia primária baseada em combustíveis fósseis para fontes renováveis, limpas e de baixa emissão de carbono.",
            "Obrigar a humanidade a viver sem iluminação pública nem hospitais elétricos modernos.",
            "Ampliar em dez vezes a construção de termelétricas a carvão mineral mineralizado.",
            "Substituir todos os geradores eólicos do planeta por motores a óleo pesado não refinado.",
            "Interromper o ciclo hidrológico mundial para reter água nas cabeceiras fluviais."
        ],
        "A",
        "Transição energética: Processo de descarbonização global focado em expandir solar fotovoltaica, eólica, hidrogênio verde e biocombustíveis sustentáveis, substituindo carvão, petróleo e gás na geração energética."
    )
]

# 20 Questões Intermediárias (q21 a q40)
intermediarias = [
    (
        "No mecanismo do efeito estufa planetário, qual é a transformação de comprimento de onda sofrida pela energia solar ao interagir com a superfície terrestre?",
        [
            "A radiação incidente de ondas curtas (luz visível e ultravioleta) é absorvida pelo solo e reemitida para a atmosfera sob a forma de radiação de ondas longas (infravermelho térmico).",
            "A radiação de micro-ondas vinda do espaço é comprimida em raios gama ultraconcentrados pelo asfalto das cidades.",
            "A luz solar é transformada em ondas sonoras audíveis que fazem vibrar as moléculas de gás carbônico.",
            "A energia solar incidente é convertida em campos magnéticos estáticos que repelem o oxigênio troposférico.",
            "Os raios solares transformam-se em partículas de chumbo pesado que permanecem retidas na crosta basáltica."
        ],
        "A",
        "Balanço de ondas eletromagnéticas: A radiação solar de alta energia (ondas curtas) atravessa livremente os gases atmosféricos sem aquecê-los diretamente; a superfície rochosa e líquida a absorve e devolve calor sob forma de radiação infravermelha térmica (ondas longas), que é absorvida pelos gases estufa."
    ),
    (
        "O climatologista Carlos Nobre e colaboradores alertam para o risco iminente de 'savanização' da Amazônia caso o desmatamento atinja um limiar crítico (tipping point). Qual é o mecanismo biofísico desse colapso?",
        [
            "A perda contínua de cobertura florestal reduz drasticamente a reciclagem de umidade pelos 'rios voadores', enfraquecendo as chuvas a ponto de inviabilizar a regeneração da floresta tropical úmida.",
            "A retirada das árvores faz com que a bacia amazônica congele instantaneamente em virtude da ausência de matéria orgânica.",
            "O desmatamento faz com que o solo amazônico afunde quinhentos metros no manto da crosta da Terra.",
            "A ausência de copas impede a rotação do eixo da Terra na altura da linha do Equador.",
            "O solo sem árvores passa a absorver todo o nitrogênio da atmosfera, tornando impossível a formação de orvalho."
        ],
        "A",
        "Ponto de não retorno amazônico: A floresta gera cerca de metade de sua própria precipitação por evapotranspiração contínua; ultrapassado o patamar de 20% a 25% de supressão vegetal, a perda de umidade atmosférica estiola o ecossistema úmido, convertendo-o irreversivelmente em uma savana degradada."
    ),
    (
        "Analise o equilíbrio químico dos oceanos submetidos ao excesso de CO2 atmosférico: CO2 + H2O <-> H2CO3 <-> H+ + HCO3-. Por que esse processo prejudica corais e moluscos?",
        [
            "O aumento da concentração de H+ reduz o pH marinho e reage com os íons carbonato (CO3^2-), diminuindo sua disponibilidade para a síntese biológica de carbonato de cálcio (CaCO3).",
            "O ácido carbônico dissolve o sal marinho, transformando a água dos oceanos em água mineral gasosa estéril.",
            "A reação consome todo o oxigênio e nitrogênio dos oceanos, impedindo que os animais nadem até as praias.",
            "Os íons bicarbonato formados acumulam-se no estômago dos peixes, impedindo a digestão de fitoplâncton.",
            "A acidificação faz com que as conchas dos moluscos aumentem de peso até perfurarem o assoalho basáltico."
        ],
        "A",
        "Bioquímica da calcificação: Os organismos construtores dependem da saturação de íons carbonato livres (CO3^2-) para unirem-se a íons cálcio (Ca^2+) formando CaCO3; o excesso de H+ sequestra o carbonato formando bicarbonato (HCO3^-), solubilizando ou impedindo a formação de recifes e conchas."
    ),
    (
        "De que maneira o fenômeno de retroalimentação positiva (positive feedback loop) associado ao vapor de água intensifica o aquecimento global antropogênico?",
        [
            "O aumento da temperatura troposférica inicial promovido pelo CO2 amplia a taxa de evaporação dos oceanos; como o vapor de água é um gás estufa, ele aprisiona ainda mais calor, elevando a temperatura adicionalmente.",
            "O vapor de água que sobe para o espaço condensa-se e empurra a Terra para mais perto do Sol a cada século.",
            "A maior umidade do ar impede a ocorrência de qualquer processo de precipitação sobre o planeta.",
            "O calor excessivo transforma o vapor em gás nobre inerte que dissipa instantaneamente a camada de ozônio.",
            "A evaporação consome o calor dos continentes, provocando invernos permanentes em zonas desérticas."
        ],
        "A",
        "Retroalimentação pelo vapor d'água: A atmosfera aquecida retém exponencialmente mais vapor d'água (relação descrita pela equação de Clausius-Clapeyron); o excesso de vapor intensifica o forçamento radiativo estufa de fundo, multiplicando o aquecimento deflagrado originalmente pelas emissões fósseis."
    ),
    (
        "Qual é o impacto das queimadas florestais na Amazônia e no Pantanal sobre o balanço de radiação e a dinâmica hídrica regional?",
        [
            "Liberam gigantescas quantidades de CO2 e fuligem (black carbon), que além do forçamento estufa, depositam aerossóis escuros que absorvem calor solar e alteram o regime de condensação das nuvens.",
            "A fuligem das queimadas limpa o ar atmosférico, eliminando os gases que retêm calor na troposfera.",
            "A queima da madeira cria um escudo reflexivo no solo que resfria a bacia hidrográfica em 10 °C no mesmo instante.",
            "O fogo das florestas impede que os ventos alísios atravessem a linha imaginária do Equador.",
            "As cinzas emitidas congelam os rios locais transformando as várzeas em pistas de gelo seco permanente."
        ],
        "A",
        "Impacto radiativo e hídrico de queimadas: A combustão de biomassa não apenas devolve carbono estocado na vegetação para o ar como CO2, mas injeta aerossóis de carbono negro (black carbon) que alteram os núcleos de condensação de nuvens e aceleram o aquecimento atmosférico local."
    ),
    (
        "Por que as pastagens degradadas no território brasileiro representam simultaneamente um passivo ambiental e uma oportunidade climática quando recuperadas?",
        [
            "Terras degradadas têm baixa produtividade e perdem carbono do solo; quando regeneradas com manejo sustentável e ILPF, estocam grandes volumes de carbono e evitam nova pressão de desmatamento.",
            "Pastagens secas produzem petróleo espontâneo em suas raízes quando expostas a secas moderadas.",
            "A erosão de pastagens transforma a terra em fertilizante natural que resfria a troposfera em nível global.",
            "Áreas desmatadas absorvem mais água de chuva do que florestas tropicais primárias densas.",
            "Recuperar pastagens exige a erradicação de qualquer espécie vegetal nativa das redondezas."
        ],
        "A",
        "Recuperação de pastagens e mitigação: O Brasil possui milhões de hectares de pastos com baixa lotação bovina; sua recuperação intensiva (adubação verde, rotação, sistemas silvipastoris) sequestra carbono na matéria orgânica do solo e dobra a produtividade, poupando florestas nativas."
    ),
    (
        "No contexto das negociações multilaterais da ONU sobre o clima, o que representam as NDCs (Contribuições Nacionalmente Determinadas)?",
        [
            "Planos e compromissos formais voluntários assumidos por cada país signatário do Acordo de Paris, estipulando suas metas decenais de corte de emissões de gases estufa.",
            "Tratados bélicos que autorizam o bombardeio naval de nações que utilizem petróleo.",
            "Cobranças em ouro realizadas pela ONU de todos os cidadãos do hemisfério sul.",
            "Permissões internacionais para que indústrias queimem carvão mineral sem nenhum limite.",
            "Documentos que transferem a soberania sobre as florestas tropicais para empresas privadas estrangeiras."
        ],
        "A",
        "Conceito de NDC: Instrumento cerne da arquitetura do Acordo de Paris; cada nação detalha suas metas e cronogramas de descarbonização (ex: metas de desmatamento zero, transição da matriz elétrica, conservação florestal), revisadas periodicamente a cada cinco anos com princípio de progressão."
    ),
    (
        "Como a perda de massa de gelo marinho no oceano Ártico desencadeia uma retroalimentação de 'albedo superficial' que acelera o aquecimento polar?",
        [
            "O gelo branco possui alto albedo (reflete cerca de 80% da luz solar); ao derreter, expõe a água do mar escura que tem baixo albedo (absorve 90% da radiação), intensificando o aquecimento polar.",
            "A perda de gelo faz com que o oceano Ártico reflita todos os raios solares para fora da galáxia.",
            "O derretimento do gelo marinho no Ártico eleva de imediato o nível dos mares em vinte metros no litoral de Santos.",
            "A exposição da água marinha faz a temperatura do Polo Norte cair instantaneamente para 70 graus negativos.",
            "As geleiras marítimas flutuantes bloqueiam a rotação do planeta, forçando a Terra a girar de ponta-cabeça."
        ],
        "A",
        "Retroalimentação do albedo no Ártico: O recuo da banquisa polar substitui superfícies altamente reflexivas por águas oceânicas escuras de alta absortividade térmica, retendo calor e promovendo a chamada amplificação polar (aquecimento no Ártico a taxas 3 vezes superiores à média global)."
    ),
    (
        "Qual é o impacto do descongelamento do permafrost (camada de solo permanentemente congelado das tundras siberianas e canadenses) no sistema climático?",
        [
            "Permite a atividade microbiana de decomposição de matéria orgânica antiga acumulada, liberando volumes colossais de metano (CH4) e CO2 anteriormente retidos no gelo.",
            "Congela os rios de água doce da Europa meridional e anula as correntes oceânicas de mares tropicais.",
            "Cria uma camada de asfalto natural que protege a atmosfera contra erupções vulcânicas.",
            "Absorve todo o carbono da atmosfera do hemisfério norte, resfriando o planeta de imediato.",
            "Impede a germinação de musgos e liquens em toda a extensão do continente asiático."
        ],
        "A",
        "Liberação de metano por permafrost: O permafrost contém o dobro de carbono atualmente presente na atmosfera inteira; seu degelo constitui um dos mais temidos pontos de inflexão bioclimáticos, retroalimentando descontroladamente o aquecimento antrópico."
    ),
    (
        "Por que as metas de transição energética global exigem cautela socioambiental na extração mineral de matérias-primas críticas (como lítio, cobalto e níquel)?",
        [
            "Porque embora essenciais para a fabricação de baterias elétricas e células solares, a lavra mineral desordenada pode causar contaminação hídrica, conflitos fundiários e perda de biodiversidade local.",
            "Porque esses metais emitem gases de efeito estufa espontâneos quando expostos ao ar livre sem proteção.",
            "Porque o lítio e o cobalto são compostos radioativos que explodem espontaneamente em contato com água doce.",
            "Porque os veículos elétricos precisam consumir dez toneladas desses metais a cada viagem rodoviária de rotina.",
            "Porque a presença desses elementos químicos no subsolo anula a força do campo magnético terrestre."
        ],
        "A",
        "Minerais críticos e sustentabilidade: A descarbonização da mobilidade exige mineração responsável com rigorosas salvaguardas sociais e ambientais, circularidade produtiva e reciclagem de baterias para não reproduzir práticas predatórias nas regiões mineradoras."
    ),
    (
        "Em estudos microclimáticos sobre 'Ilhas de Frescor Urbanas', qual mecanismo biológico de árvores nativas é o principal responsável por reduzir o calor local?",
        [
            "Evapotranspiração foliar combinada ao sombreamento físico da copa, que consome calor sensível do ar ambiente na transição de fase da água líquida para vapor.",
            "Expulsão mecânica de correntes de ar polar geradas pelas raízes subterrâneas.",
            "Emissão contínua de moléculas sólidas de gelo microscópico pelos estômatos ao meio-dia.",
            "Absorção de toda a gravidade do solo asfaltado sob a projeção dos galhos centrais.",
            "Reflexão de ondas sonoras que desacelera a velocidade térmica dos veículos em trânsito."
        ],
        "A",
        "Resfriamento evaporativo urbano: Ao absorver calor do ambiente para evaporar água através dos estômatos (calor latente de vaporização), a vegetação atua como climatizador biológico natural, reduzindo a temperatura do ar local em até 3 °C a 5 °C comparada a vias totalmente impermeabilizadas."
    ),
    (
        "Qual é a relação existente entre os episódios de enchentes extremas registradas recentemente no Brasil e o aumento da temperatura média global?",
        [
            "O aquecimento da atmosfera amplia a capacidade de retenção de vapor d'água (cerca de 7% a cada 1 °C adicional), alimentando tempestades convectivas com acumulados pluviométricos severos em curtos intervalos.",
            "O ar mais quente comprime as gotas de chuva transformando-as em blocos gigantes de granito que entopem bueiros.",
            "O aumento da temperatura faz com que a água dos oceanos suba instantaneamente até o topo da Serra do Mar.",
            "As temperaturas altas atraem furacões das latitudes polares diretamente para o vale do rio Amazonas.",
            "O aquecimento global desliga os centros de baixa pressão, impedindo que as nuvens se desloquem com o vento."
        ],
        "A",
        "Lei de Clausius-Clapeyron e extremos pluviométricos: Ar mais quente suporta maior teor de umidade antes da saturação; quando ocorrem frentes ou convecções, toda essa umidade concentrada precipita torrencialmente, provocando inundações devastadoras em áreas com drenagem precária."
    ),
    (
        "Por que as nações insulares de baixa altitude no oceano Pacífico (como Tuvalu, Kiribati e Maldivas) são consideradas símbolos trágicos da 'injustiça climática'?",
        [
            "Porque embora tenham emissões de carbono praticamente irrisórias na escala histórica global, enfrentam ameaça existencial de submersão de seus territórios pela elevação dos mares.",
            "Porque são os países que mais constroem usinas termelétricas a carvão no mundo contemporâneo.",
            "Porque os governos dessas ilhas se recusam a aceitar qualquer tipo de tecnologia solar ou eólica.",
            "Porque essas ilhas geram metade de todo o metano emitido por rebanhos bovinos do planeta.",
            "Porque seus habitantes decidiram afundar voluntariamente os atóis de coral para construir cidades marinhas."
        ],
        "A",
        "Injustiça climática global: Os pequenos Estados insulares em desenvolvimento (SIDS) contribuem com menos de 1% das emissões históricas mundiais de GEE, mas sofrem de imediato com intrusão salina em lençóis freáticos, erosão praiana crônica e risco iminente de perda integral de sua soberania territorial territorial."
    ),
    (
        "No setor agrícola, de que forma o sistema de integração Lavoura-Pecuária-Floresta (ILPF) atua na mitigação de mudanças climáticas?",
        [
            "Combina árvores nativas ou plantadas com cultivo agrícola e pastoreio na mesma área, diversificando a renda, promovendo conforto térmico ao gado e sequestrando carbono na madeira e no solo.",
            "Exige a queima de toda a biomassa do terreno a cada seis meses para acelerar a rotação de culturas.",
            "Substitui completamente o uso de luz solar por iluminação artificial potente movida a óleo diesel.",
            "Impede a respiração dos animais da fazenda para evitar a liberação de qualquer traço de dióxido de carbono.",
            "Erradica todas as espécies vegetais arbóreas para evitar a queda de folhas sobre o pasto."
        ],
        "A",
        "Benefícios do ILPF: Os componentes arbóreos fixam toneladas de carbono por hectare ao longo dos anos, amenizam o estresse térmico dos animais (reduzindo a intensidade das emissões de metano por quilograma de carne produzido) e restauram a fertilidade do perfil pedológico."
    ),
    (
        "Qual é o impacto da acidificação marinha sobre as cadeias tróficas oceânicas a partir dos elos primários de fitoplâncton e zooplâncton calcário?",
        [
            "Dificulta a calcificação de carapaças de cocolitoforídeos e pterópodes, reduzindo sua sobrevivência e comprometendo a alimentação de peixes, aves marinhas e baleias que deles dependem.",
            "Provoca a multiplicação descontrolada de tubarões gigantes em todos os rios de água doce do interior.",
            "Faz com que as algas unicelulares se transformem instantaneamente em esponjas de água salgada.",
            "Aumenta a resistência mecânica das carapaças das diatomáceas, tornando-as indestrutíveis no mar.",
            "Impede a penetração da luz solar nas primeiras camadas de água da costa litorânea."
        ],
        "A",
        "Ruptura da base da teia marinha: Os pterópodes (pequenos caracóis pelágicos) e algas calcárias são esteios alimentares essenciais nos mares polares e temperados; sua dissolução por acidez reduz a biomassa basal, afetando desde o salmão até baleias de barbatana."
    ),
    (
        "Em termos de conservação da biodiversidade, como a criação de 'corredores ecológicos' entre fragmentos florestais ajuda na adaptação às mudanças climáticas?",
        [
            "Permite o fluxo gênico e a migração assistida espontânea de populações animais e sementes vegetais em busca de refúgios climáticos com temperaturas adequadas à sua fisiologia.",
            "Bloqueia fisicamente a passagem de massas de ar quente vindas de áreas desmatadas vizinhas.",
            "Impede que qualquer espécie de pássaro ou mamífero abandone o local onde nasceu.",
            "Serve para isolar completamente as reservas biológicas impedindo qualquer tipo de polinização natural.",
            "Cria trincheiras de concreto que impedem a dispersão de umidade atmosférica entre os biomas."
        ],
        "A",
        "Corredores ecológicos e clima: Com a mudança dos regimes pluviométricos e térmicos regionais, muitas espécies são forçadas a deslocar suas áreas de ocorrência para altitudes mais elevadas ou latitudes maiores; corredores contínuos viabilizam essa migração adaptativa sem perdas genéticas catastróficas."
    ),
    (
        "O que são 'Soluções Baseadas na Natureza' (NbS - Nature-based Solutions) no contexto do enfrentamento à crise climática global?",
        [
            "Ações que protegem, gerenciam de forma sustentável e restauram ecossistemas naturais ou modificados, enfrentando desafios socioambientais e gerando benefícios simultâneos ao homem e à biodiversidade.",
            "Instalações mecânicas de purificação do ar atmosférico com filtros de carvão ativado gigantes.",
            "Despejo de pó de cimento sobre o leito dos rios poluídos para acelerar o fluxo das águas correntes.",
            "Projetos de lançamento de espelhos espaciais em órbita baixa para desviar toda a radiação cósmica.",
            "Substituição integral da fauna marinha nativa por peixes robóticos com sensores eletrônicos."
        ],
        "A",
        "Conceito de NbS: Definidas pela IUCN e ONU, incluem restauração de manguezais para amortecer ressacas e estocar carbono azul, recuperação de bacias para segurança hídrica e agricultura regenerativa, aliando baixo custo de implantação a múltiplos cobenefícios ecológicos."
    ),
    (
        "Como a queima contínua de carvão mineral em usinas termelétricas afeta o sistema terrestre além da intensificação do efeito estufa?",
        [
            "Emite expressivas cargas de dióxido de enxofre (SO2) e óxidos de nitrogênio (NOx), provocando chuva ácida e contaminação do ar por particulados finos e metais pesados tóxicos como o mercúrio.",
            "Resfria as águas dos rios vizinhos a ponto de congelar os geradores elétricos das turbinas a vapor.",
            "Consome todo o oxigênio da estratosfera, abrindo furos permanentes na camada de ozônio polar.",
            "Produz resíduos sólidos puríssimos que servem como adubo alimentar imediato para o gado leiteiro.",
            "Elimina completamente as nuvens de chuva de toda a bacia hidrográfica em que está instalada."
        ],
        "A",
        "Poluição agregada do carvão: A queima do carvão mineral é uma das formas mais poluidoras de geração energética do planeta, produzindo gases precursores de chuva ácida (H2SO4 e HNO3), cinzas pesadas lixiviáveis e aerossóis cancerígenos que afetam a saúde pública pulmonar e cardiovascular."
    ),
    (
        "Qual é o papel da eficiência energética em edificações (construções sustentáveis ou green buildings) na contenção do aquecimento global?",
        [
            "Reduz a demanda global por eletricidade através de ventilação bioclimática natural, isolamento térmico, aproveitamento da luz do dia e automação de climatização, poupando a operação de termelétricas.",
            "Obriga a demolição completa de prédios comerciais construídos antes do ano dois mil.",
            "Proíbe o uso de lâmpadas elétricas e água potável em qualquer horário do dia.",
            "Faz com que as paredes externas dos edifícios absorvam todo o calor do sol sem emitir sombra.",
            "Exige o fechamento hermético de janelas impedindo a entrada de ar em ambientes residenciais."
        ],
        "A",
        "Eficiência energética predial: O setor residencial e de serviços consome grande fatia da eletricidade mundial; edificações inteligentes com arquitetura passiva reduzem o gasto de climatizadores e iluminação artificial, aliviando o estresse sobre as matrizes geradoras fósseis."
    ),
    (
        "De que modo a conservação de ecossistemas costeiros como manguezais e marismas contribui para a mitigação climática ('carbono azul')?",
        [
            "Os sedimentos anóxicos e as raízes emaranhadas dos mangues acumulam matéria orgânica sob a água por séculos com lenta decomposição, estocando até dez vezes mais carbono por hectare que florestas terrestres.",
            "Os mangues liberam vapores de enxofre que bloqueiam a radiação cósmica vinda da Lua cheia.",
            "A vegetação marinha consome os grãos de areia das praias continentais para produzir oxigênio líquido.",
            "As raízes das árvores de mangue transformam o excesso de calor marinho em sal de cozinha comestível.",
            "Esses ambientes litorâneos repelem as frentes frias impedindo tempestades em cidades da costa."
        ],
        "A",
        "Carbono azul em manguezais: Devido às condições de anoxia e saturação hídrica dos sedimentos litorâneos, a matéria orgânica rica em carbono não oxida rapidamente, permanecendo aprisionada em depósitos geológicos subterrâneos de estabilidade milenar."
    )
]

# 20 Questões Difíceis (q41 a q60) com Etapa 1 e Etapa 2
dificeis = [
    (
        "Um município litorâneo brasileiro com 400 mil habitantes planeja seu plano diretor para os próximos 30 anos frente aos cenários do IPCC (SSP2-4.5 e SSP5-8.5). Analise os impactos conjugados da elevação média do nível do mar (0,5 a 1,0 metro), subsidência urbana costeira e intensificação de marés de tempestade (ressacas violentas), apontando a intervenção mais assertiva e embasada cientificamente.",
        [
            "Implementação de infraestrutura híbrida com restauração de manguezais costeiros e dunas fixadas (soluções baseadas na natureza para dissipação da energia das ondas), associada a comportas móveis, diques com estações elevatórias e zoneamento restritivo de áreas de risco em planícies estuarinas.",
            "Aterramento maciço de todos os canais de maré e manguezais com entulho asfáltico para erguer espigões de concreto impermeáveis junto à arrebentação marinha.",
            "Construção de paredões rígidos de cimento verticais de dois metros na faixa de areia, sem nenhuma manutenção de dunas nem desobstrução de canais de drenagem urbana.",
            "Transferência total das atividades industriais e residenciais para balsas flutuantes permanentes atracadas em alto-mar sem ancoragem fixa.",
            "Perfuração profunda de poços artesianos litorâneos para sugar o excesso de água salgada e despejá-la nas bacias hidrográficas interiores."
        ],
        "A",
        "Compreensão de que a elevação eustática dos oceanos e as marés de tempestade não podem ser contidas exclusivamente por barreiras rígidas convencionais de concreto (paredões), que sofrem refluxo basal severo e aceleram a erosão das praias vizinhas.",
        "Reconhecimento da superioridade de abordagens híbridas integradas, onde os manguezais e sistemas dunares absorvem dinamicamente a força das ondas (atenuação hidrodinâmica natural), complementados por infraestrutura cinza inteligente e recuo planejado de habitações vulneráveis."
    ),
    (
        "Um estudo comparativo avaliou a queima de 1 tonelada de carvão mineral (gerando cerca de 2,4 toneladas de CO2 e SO2 residual) versus a decomposição anaeróbica de resíduos orgânicos em um lixão a céu aberto liberando 100 kg de gás metano (CH4). Considerando o Potencial de Aquecimento Global do metano em 20 anos (GWP20 ~ 84) e em 100 anos (GWP100 ~ 28), avalie a urgência da captura de biogás em aterros frente às metas de curto prazo de estabilização térmica.",
        [
            "Em uma escala de 20 anos, os 100 kg de CH4 equivalem ao impacto térmico imediato de 8,4 toneladas de CO2, superando em mais de três vezes a queima da tonelada de carvão e demonstrando que a queima ou aproveitamento energético do metano em biogás é uma prioridade emergencial para frear o aquecimento de curto prazo.",
            "O metano do lixão possui impacto ambiental nulo na escala decenal porque as bactérias anaeróbicas transformam todo o carbono gasoso em ouro puro depositado no lodo.",
            "A queima do carvão mineral tem impacto duzentas vezes menor do que qualquer atividade doméstica, de modo que suas emissões de dióxido de carbono não merecem monitoramento.",
            "O potencial de aquecimento do metano em 100 anos é inferior ao do oxigênio puro, tornando desnecessária qualquer instalação de drenos ou queimadores em aterros sanitários.",
            "Ambos os processos anulam mutuamente seus efeitos radiativos, dispensando qualquer política pública de gestão de resíduos sólidos urbanos."
        ],
        "A",
        "Aplicação quantitativa do GWP do metano: 100 kg de CH4 * 84 = 8.400 kg de CO2e (8,4 t CO2e) na janela de 20 anos, contrastando com 2,4 t emitidas pelo carvão mineral, ilustrando a extrema potência do forçamento radiativo de curto prazo do metano.",
        "Conclusão de que políticas de mitigação imediata de metano (captura de biogás, compostagem e queima controlada com geração de energia elétrica) produzem alívio rápido sobre o pico de aquecimento global esperado nas próximas décadas."
    ),
    (
        "Em uma metrópole com severa formação de ilha de calor urbana e problemas de inundações rápidas, os dados térmicos revelam temperaturas de superfície de 52 °C no asfalto central contra 29 °C em um parque florestal vizinho ao meio-dia. Projete uma intervenção de engenharia urbana e planejamento territorial que neutralize as causas físicas e termodinâmicas desse diferencial de 23 °C.",
        [
            "Substituição de coberturas escuras por telhados brancos refletivos e telhados verdes, implantação de micropavimentos drenantes de alto albedo e ampliação maciça da arborização viária consorciada com jardins de chuva e bacias de retenção vegetadas.",
            "Revestimento de todas as calçadas e fachadas com chapas de aço inoxidável espelhado voltadas para o solo e erradicação de canteiros com terra úmida.",
            "Asfaltamento de todos os córregos abertos com piche impermeabilizante de alta densidade para acelerar a evaporação de águas subterrâneas.",
            "Instalação de turbinas de ar-condicionado de alta capacidade voltadas diretamente para as ruas e calçadas públicas para resfriar os pedestres.",
            "Proibição do tráfego de bicicletas e eliminação de áreas com grama para reduzir a rugosidade aerodinâmica das vias urbanas."
        ],
        "A",
        "Identificação termodinâmica dos fatores da ilha de calor: Baixo albedo (alta absorção de radiação de ondas curtas), alta capacidade térmica de materiais asfálticos e de concreto, além de impermeabilização total que impede a perda de calor por calor latente de evapotranspiração.",
        "Proposta de mitigação integrada que atua diretamente nos fatores causadores: aumento do albedo urbano (materiais frios/refletivos) e reintrodução de superfícies permeáveis e vegetadas ativas que convertem radiação incidente em evapotranspiração benéfica."
    ),
    (
        "Considere o perfil de emissões de gases estufa do Brasil, onde o desmatamento ilegal na Amazônia responde por fração hegemônica do total nacional. Se uma área de 10.000 hectares de floresta primária (densidade média de biomassa correspondente a 150 toneladas de carbono estocadas por hectare) for desmatada e queimada, qual é o impacto no balanço biogeoquímico de carbono e qual estratégia soberana de fiscalização é mais efetiva?",
        [
            "Serão liberadas potencialmente cerca de 5,5 milhões de toneladas de CO2 na atmosfera (pois cada tonelada de C gera 3,67 toneladas de CO2); a estratégia mais assertiva combina monitoramento remoto por radar orbital diário, fiscalização presencial integrada com embargo remoto de propriedades e corte de crédito bancário aos infratores.",
            "O desmatamento dessa magnitude liberará apenas 15 toneladas de nitrogênio inerte sem qualquer consequência estufa; a fiscalização deve focar apenas na colocação de cercas de madeira nas margens dos rios.",
            "A queima da floresta transformará todo o carbono em rochas de diamante no subsolo, sequestrando gases estufa de forma permanente e benéfica.",
            "As emissões serão completamente absorvidas pelas pastagens que serão plantadas em menos de duas semanas, tornando o balanço de carbono positivo.",
            "A melhor política de fiscalização é autorizar a queima total da bacia hidrográfica para facilitar o monitoramento visual por fotografias aéreas manuais."
        ],
        "A",
        "Cálculo estequiométrico da liberação de carbono: 10.000 ha * 150 t C/ha = 1,5 * 10^6 t de carbono. Na queima completa (C + O2 -> CO2), a massa molecular salta de 12 g/mol para 44 g/mol (fator 44/12 = 3,67), gerando 1,5 * 10^6 * 3,67 = 5,5 * 10^6 toneladas de CO2.",
        "Integração de governança ambiental moderna: Uso de sensoriamento remoto com radar capaz de enxergar através de nuvens (como DETER/PRODES do INPE), cruzamento com CAR (Cadastro Ambiental Rural), responsabilização administrativa rápida e bloqueio da cadeia financeira de frigoríficos/grãos irregulares."
    ),
    (
        "Avalie a viabilidade físico-química e os desafios biogeoquímicos dos projetos de 'Geoengenharia Solar' (como o lançamento de aerossóis de sulfato na estratosfera para simular grandes erupções vulcânicas e refletir luz solar de volta ao espaço). Quais riscos sistêmicos colaterais essa tecnologia apresenta?",
        [
            "Não resolve a acidificação dos oceanos (pois o CO2 continuaria a se dissolver na água marinha), pode desestabilizar os padrões monçônicos globais de precipitação e apresenta o risco de 'choque de terminação' (hiperaquecimento abrupto se o programa for interrompido repentinamente).",
            "É uma solução definitiva e perfeita que já elimina todo o CO2 da atmosfera em menos de 24 horas sem nenhum tipo de efeito adverso no planeta.",
            "Provocaria a solidificação imediata da luz solar em partículas de enxofre respiráveis que alimentariam as plantas da floresta.",
            "Faria com que a atmosfera perdesse o oxigênio e a água evaporasse instantaneamente para fora do campo gravitacional da Terra.",
            "Tornaria os oceanos tão alcalinos que todo o sal marinho se transformaria em açúcar refinado em poucas semanas."
        ],
        "A",
        "Compreensão de que a geoengenharia solar atua somente no balanço radiativo incidente (reduzindo a irradiância solar de ondas curtas), deixando intacta a concentração química excessiva de gases estufa na troposfera e nos mares.",
        "Identificação dos perigos geopolíticos e climáticos reais: alteração drástica nas chuvas da Ásia e América do Sul, destruição residual do ozônio estratosférico e o catastrófico rebote térmico caso as injeções de aerossóis sejam suspensas por crises econômicas ou guerras."
    ),
    (
        "Um produtor rural no Cerrado decide converter 1.000 hectares de pastagem extensiva degradada em um sistema de Integração Lavoura-Pecuária-Floresta (ILPF) com linhas intercaladas de eucalipto, braquiária e soja. Avalie o impacto sobre o balanço de emissões de gases estufa, a ciclagem de nutrientes e a resiliência hídrica da propriedade.",
        [
            "As árvores sequestram carbono na biomassa lenhosa a taxas de até 20 a 30 t CO2e/ha/ano, o sombreamento mitiga o estresse calórico bovino reduzindo o ciclo de engorda (menos emissões entéricas de CH4 por arroba de carne) e a cobertura constante de palha melhora a infiltração de água e a matéria orgânica no solo.",
            "O consórcio de árvores com pastagens esgota completamente todo o lençol freático do bioma em menos de três meses, tornando o terreno um deserto estéril.",
            "A soja plantada com eucalipto emite quantidades descontroladas de gás metano puro pelas folhas, superando as emissões da pecuária intensiva.",
            "O sistema ILPF é puramente estético e não interfere em nenhuma variável biológica, física ou química de retenção de carbono no perfil pedológico.",
            "As árvores impedem a entrada de oxigênio no solo, matando todos os microrganismos decompositores e impedindo a ciclagem de nitrogênio."
        ],
        "A",
        "Análise multifatorial do sistema ILPF: O componente arbóreo acumula carbono de alta estabilidade, a rotação com leguminosas fixa nitrogênio biologicamente (reduzindo fertilizantes sintéticos de alto N2O) e o manejo do solo com plantio direto maximiza estoques orgânicos.",
        "Compreensão do bem-estar animal na termorregulação: Bovinos sob conforto térmico exibem melhor conversão alimentar e atingem o peso de abate mais jovens, diminuindo substancialmente a emissão cumulativa de metano entérico ao longo de sua vida produtiva."
    ),
    (
        "O fitoplâncton marinho é responsável por cerca de metade de toda a produção de oxigênio do planeta e pela 'bomba biológica de carbono'. Como o aquecimento global das águas superficiais dos oceanos promove a estratificação térmica e afeta essa dinâmica fotossintética e de sequestro oceânico?",
        [
            "Águas superficiais mais quentes e menos densas não se misturam facilmente com as camadas profundas e frias (aumento do gradiente da termoclina), bloqueando a ressurgência de nutrientes essenciais (como fósforo e ferro) para o fitoplâncton na zona fótica, reduzindo sua produtividade biológica.",
            "A estratificação faz com que as algas unicelulares desçam para o fundo escuro do mar e passem a queimar carvão mineral para sobreviver.",
            "O aquecimento das águas costeiras aumenta a densidade da água doce dos rios, fazendo os oceanos evaporarem em ritmo acelerado.",
            "O fitoplâncton passa a se alimentar exclusivamente de salitre, acelerando a rotação das marés polares.",
            "As águas quentes do mar impedem a penetração de ondas infravermelhas que servem de alimento para peixes pelágicos."
        ],
        "A",
        "Conceito de estratificação térmica oceânica: A barreira de densidade decorrente do forte contraste de temperatura e salinidade suprime a mistura turbulenta vertical e a circulação de ressurgência que alimenta os ecossistemas marinhos.",
        "Impacto na bomba biológica de carbono: Sem nutrientes minerais na zona eufótica, a biomassa de fitoplâncton diminui, reduzindo tanto a taxa de captura de CO2 gasoso dissolvido quanto a sedimentação de matéria orgânica para o assoalho oceânico profundo (sequestro geológico)."
    ),
    (
        "Em um debate sobre transição energética, defende-se que 'o gás natural é uma fonte limpa e verde que resolve integralmente o aquecimento global'. Diante dos relatórios do IPCC sobre emissões fugitivas de metano em toda a cadeia de extração, refino e transporte por gasodutos, desconstrua cientificamente essa afirmação.",
        [
            "Embora a queima de gás natural emita menos CO2 por unidade de energia que o carvão, vazamentos de metano (CH4) superiores a 2% a 3% ao longo da cadeia de extração (fracking) e dutos anulam completamente sua vantagem climática devido ao elevadíssimo potencial de aquecimento do metano não queimado.",
            "O gás natural é composto unicamente por oxigênio gasoso e vapor d'água, sendo 100% livre de qualquer átomo de carbono em sua fórmula molecular.",
            "A queima do gás natural em termelétricas emite gelo seco puro que resfria a troposfera em nível continental.",
            "Vazamentos de metano não exercem forçamento radiativo sobre a atmosfera porque o metano reage com a luz solar transformando-se em granito.",
            "O carvão mineral é uma fonte com emissão zero de gases e sua substituição por gás natural foi um erro impulsionado por equívocos matemáticos."
        ],
        "A",
        "Compreensão do ciclo de vida dos combustíveis fósseis: A queima estequiométrica de metano gera CO2 e H2O liberando menos CO2 que o carvão ou derivados de petróleo por megawatt-hora, gerando a falsa impressão de sustentabilidade plena.",
        "Avaliação do impacto de emissões fugitivas (leaks): O metano bruto que escapa não queimado na extração e transporte retém calor dezenas de vezes mais que o CO2; taxas mínimas de perda na infraestrutura de dutos são suficientes para tornar a matriz termelétrica a gás tão ou mais aquecedora que o carvão no curto e médio prazos."
    ),
    (
        "O branqueamento massivo e a morte de recifes de corais na Grande Barreira de Corais e no litoral tropical do Brasil foram registrados repetidamente na última década. Avalie a interação sinérgica entre anomalias térmicas marítimas (ondas de calor marinhas) e a poluição costeira por sedimentos agrícolas e esgoto não tratado.",
        [
            "O excesso de calor induz o estresse fisiológico que leva à expulsão das zooxantelas simbiontes; concomitantemente, a turbidez por sedimentos bloqueia a fotossíntese residual e os nutrientes do esgoto estimulam algas oportunistas invasoras que sufocam os corais enfraquecidos.",
            "A água quente protege os corais contra bactérias, enquanto os sedimentos de esgoto servem como alimento fortificante para os pólipos.",
            "Os corais só sofrem branqueamento se houver congelamento total das águas litorâneas por correntes da Antártica.",
            "A poluição por esgoto transforma o carbonato de cálcio dos recifes em placas metálicas indestrutíveis à erosão.",
            "As anomalias térmicas provocam a mutação de corais em plantas carnívoras terrestres que abandonam os oceanos."
        ],
        "A",
        "Identificação da sinergia destrutiva: A elevação térmica das águas costeiras rompe a simbiose metabólica entre corais e microalgas fotossintetizantes (zooxantelas), deixando o coral fragilizado e desnutrido.",
        "Agravamento por impactos antropogênicos locais: O aporte de agrotóxicos, lama de erosão e esgotamento sanitário (eutrofização) diminui a qualidade da água e favorece a proliferação de macroalgas que colonizam os esqueletos calcários vazios, impedindo o restabelecimento das larvas de coral."
    ),
    (
        "Um inventário florestal de precisão na Amazônia Central constatou que certas áreas de floresta primária intacta começaram a se comportar como fontes líquidas de carbono para a atmosfera durante secas prolongadas induzidas pelo fenômeno El Niño e anomalias do Atlântico Tropical Norte. Qual é a explicação eco-fisiológica para essa inversão de sumidouro para fonte?",
        [
            "O estresse hídrico severo e as altas temperaturas provocam o fechamento dos estômatos reduzindo a fotossíntese, enquanto a taxa de mortalidade de grandes árvores dispara e a respiração heterotrófica de microrganismos decompositores supera a assimilação vegetal.",
            "As árvores adultas passam a produzir metano espontâneo no tronco para afastar o calor de suas copas.",
            "A floresta sofre mutação genética espontânea e substitui o carbono por moléculas de mercúrio líquido.",
            "O vento forte das secas remove todo o solo das raízes, arremessando as plantas para fora do continente.",
            "A ausência de chuva faz com que as plantas da floresta comecem a queimar espontaneamente em chamas azuis subaquáticas."
        ],
        "A",
        "Dinâmica do balanço líquido de carbono em ecossistemas florestais: Sumidouro líquido ocorre quando a Produtividade Primária Líquida supera as perdas respiratórias e decompositivas (assimilação > respiração autotrófica + heterotrófica).",
        "Mecanismo de inversão em secas climáticas severas: O déficit de pressão de vapor na atmosfera força o estresse hídrico; grandes dosséis sofrem cavitação e morte de biomassa lenhosa; a decomposição massiva da madeira morta no chão da floresta emite mais CO2 do que as árvores vivas estressadas conseguem absorver."
    ),
    (
        "Em relação à mobilidade urbana e eletrificação de frotas, analise o impacto no ciclo de vida de ônibus elétricos a bateria operando em uma matriz predominantemente hidrelétrica e eólica (como a do Brasil) versus a mesma frota operando em uma matriz com predomínio de usinas termelétricas a carvão (como certas regiões da Ásia).",
        [
            "Na matriz renovável brasileira, os ônibus elétricos entregam reduções líquidas superiores a 70% a 80% nas emissões de GEE em todo o ciclo de vida (do poço à roda); já em matriz a carvão, a vantagem do veículo elétrico cai expressivamente, exigindo descarbonizar a geração antes ou paralelamente à eletrificação.",
            "O veículo elétrico tem emissão absolutamente zero em qualquer circunstância planetária, mesmo que sua energia venha da queima de piche e pneus velhos.",
            "Na matriz a carvão os ônibus elétricos consomem o dobro de combustível fóssil diretamente em seus motores do que ônibus comuns a diesel.",
            "A matriz elétrica brasileira não suporta a carga de baterias devido à ausência de rios perenes em seu território.",
            "O ciclo de vida de um motor a combustão a diesel é infinitamente mais limpo do que o de turbinas eólicas em qualquer cenário tecnológico."
        ],
        "A",
        "Avaliação do ciclo de vida (LCA - Life Cycle Assessment): O ganho ambiental do vetor elétrico depende estritamente do fator de emissão médio da matriz geradora que abastece a rede de carregamento das baterias.",
        "Comparação internacional de intensidade de carbono: No Brasil, com matriz elétrica >80% renovável, o ganho é imediato e maximizado; em países com matriz fortemente carbonizada por termelétricas a carvão, a troca do motor a combustão transfere o ponto de emissão para a chaminé da usina, exigindo descarbonização integrada da rede."
    ),
    (
        "A dessalinização de água marinha é frequentemente apontada como panaceia tecnológica para crises hídricas agravadas por secas climáticas em cidades costeiras. No entanto, quais são os dois principais passivos socioambientais e energéticos de usinas de dessalinização por osmose reversa que demandam mitigação?",
        [
            "O altíssimo consumo de energia elétrica para bombear água sob alta pressão (que pode elevar emissões de carbono se a matriz não for renovável) e o descarte de salmoura hiperconcentrada com aditivos químicos no leito marinho costeiro, impactando a fauna bentônica.",
            "A transformação da água dessalinizada em ácido sulfúrico tóxico logo após o consumo humano em residências.",
            "A criação de correntes marinhas congeladas que empurram icebergs para os canais de navegação portuários.",
            "A perda total do oxigênio gasoso dos oceanos provocada pela quebra molecular das gotas de água marinha tratadas.",
            "O acúmulo de partículas de chumbo radioativo nas praias turísticas ao redor da estação de osmose."
        ],
        "A",
        "Fator energético: O processo de osmose reversa demanda pressões osmóticas colossais (60 a 80 bar), exigindo consumo intensivo de eletricidade; se alimentado por geradores térmicos fósseis, cria-se um ciclo vicioso de mitigação que retroalimenta a crise climática.",
        "Fator ecotoxicológico e oceanográfico: A salmoura residual possui salinidade até o dobro da água marinha natural e contém anti-incrustantes e coagulantes químicos; se descartada sem difusores submarinos hidrodinamicamente adequados, decanta no fundo marinho e sufoca comunidades bentônicas vulneráveis."
    ),
    (
        "Analise a relação entre o derretimento acelerado do manto de gelo da Groenlândia e a potencial desaceleração da Circulação Termoalina do Atlântico (AMOC - Atlantic Meridional Overturning Circulation), avaliando suas repercussões climáticas globais.",
        [
            "O aporte maciço de água doce pura e menos densa reduz a salinidade no Atlântico Norte, impedindo o afundamento da água fria de superfície e enfraquecendo a circulação que transporta calor equatorial para o norte, podendo alterar regimes de monções e chuvas nos trópicos.",
            "A água doce da Groenlândia faz o oceano Atlântico esquentar instantaneamente até 90 °C em toda a sua extensão.",
            "O enfraquecimento da AMOC faz com que as correntes marinhas mudem de direção e passem a correr para o interior dos continentes.",
            "A perda de gelo na Groenlândia congela os trópicos brasileiros e torna a Amazônia uma estepe desértica polar em menos de uma semana.",
            "A salinidade do Atlântico Norte aumenta tanto que o oceano vira um bloco sólido de sal gema navegável a pé."
        ],
        "A",
        "Mecanismo termodinâmico da AMOC: A esteira transportadora global depende de águas salgadas quentes que resfriam no Ártico, tornam-se densas e afundam em direção ao sul (deep water formation).",
        "Perturbação halina pelo degelo da Groenlândia: O influxo de água de degelo doce diminui a densidade da camada superficial polar, impedindo o afundamento convectivo das massas de água e desregulando a distribuição de calor planetário, com severas repercussões na ZCIT e nas secas tropicais."
    ),
    (
        "Com a aprovação de legislações internacionais que criam mecanismos de ajuste de carbono na fronteira (como o CBAM da União Europeia), indústrias de países exportadores com alta intensidade carbônica sofrerão tarifas de importação. Como esse mecanismo econômico acelera a descarbonização das cadeias globais de suprimento?",
        [
            "Penaliza financeiramente produtos intensivos em emissões (como aço, cimento e alumínio), incentivando as indústrias exportadoras a investirem em eficiência energética, biomassa e hidrogênio verde para manter sua competitividade no comércio internacional.",
            "Obriga os países europeus a comprarem apenas mercadorias produzidas exclusivamente em usinas movidas a carvão betuminoso.",
            "Elimina a cobrança de qualquer imposto sobre produtos agrícolas fabricados em áreas de desmatamento ilegal consolidado.",
            "Proíbe o uso de embarcações marítimas no transporte de mercadorias entre continentes diferentes.",
            "Determina que todo o comércio exterior passe a ser precificado exclusivamente em barras de carvão mineral puro."
        ],
        "A",
        "Conceito do CBAM (Carbon Border Adjustment Mechanism): Mecanismo tributário que iguala o custo do carbono de produtos importados ao pago pelos fabricantes domésticos sujeitos ao sistema de comércio de emissões (ETS), evitando o chamado 'vazamento de carbono' (carbon leakage).",
        "Efeito indutor na indústria de países em desenvolvimento: Exportadores de insumos energointensivos no Brasil passam a ter incentivo direto de mercado para substituir coque de carvão fóssil por carvão vegetal certificado de reflorestamento ou hidrogênio verde, preservando mercados de alto valor agregado."
    ),
    (
        "A restauração ecológica de nascentes degradadas no Vale do Rio Doce promovida pelo Instituto Terra gerou a recuperação de mais de 2.000 nascentes e o retorno de fauna nativa. Explique cientificamente a cadeia de processos hidrológicos e microclimáticos que permitiu o ressurgimento da água em áreas outrora secas.",
        [
            "O reflorestamento com espécies nativas estruturou o solo com matéria orgânica e raízes profundas, aumentando a infiltração de água de chuva, recarregando os aquíferos freáticos e mantendo o fluxo de base contínuo nos períodos secos através de ressurgências.",
            "As árvores plantadas absorvem o sal do subsolo e o transformam em água pura por fissão nuclear biológica nas folhas.",
            "A cobertura florestal impede a queda de chuva ácida, permitindo que as pedras da propriedade derretam em água potável.",
            "O plantio atraiu icebergs subterrâneos que estavam congelados na bacia desde a época dos dinossauros.",
            "As folhas caídas no chão atuam como bombas elétricas que sugam água do centro da Terra até a superfície da fazenda."
        ],
        "A",
        "Física do solo e ciclo hidrológico: Terrenos desmatados e pastagens compactadas pelo gado exibem baixíssima permeabilidade pedológica; a água da chuva escoa rapidamente pela superfície (runoff), gerando erosão, assoreamento e impedindo a recarga das reservas hídricas subterrâneas.",
        "Papel restaurador da floresta nativa: A serapilheira e o sistema radicular arbóreo promovem macroporosidade no perfil do solo, amortecem o impacto mecânico das gotas de chuva e maximizam a infiltração lenta para os aquíferos locais, assegurando a vazão de base perene das nascentes mesmo no auge da estiagem."
    ),
    (
        "Um município do semiárido brasileiro enfrenta processos de desertificação agravados por alterações climáticas globais e sobrepastoreio caprino. Qual conjunto de intervenções integradas de 'convivência com o semiárido' é mais assertivo para restaurar o equilíbrio socioecológico local?",
        [
            "Recuperação da vegetação de Caatinga com manejo sustentável de poda e descanso de pastagens, implantação de bacias de retenção de água de chuva (barragens base-zero), cisternas de polietileno/placas para captação de água de telhados e transição para sistemas agroflorestais adaptados.",
            "Desmatamento total das espécies espinhosas da Caatinga para plantio extensivo de cana-de-açúcar irrigada por pivô central com água salobra.",
            "Canalização em tubulações fechadas de todos os açudes da região para impedir a aproximação de agricultores familiares.",
            "Queimada sistemática das capoeiras secas para exterminar todas as espécies de insetos e sementes nativas do terreno.",
            "Aplicação de asfalto impermeabilizante sobre toda a área de pastoreio para evitar o nascimento de plantas invasoras."
        ],
        "A",
        "Compreensão da desertificação: Processo de degradação da terra em terras secas resultante de intervenções antrópicas insustentáveis e variações climáticas, com perda de biodiversidade e fertilidade da camada arável.",
        "Tecnologias sociais e ecológicas de convivência: Valorização do bioma Caatinga (resiliente e adaptado), conservação de água in situ com pequenas barragens e açudagem comunitária, cisternas de captação de água pluvial e agroflorestas biodinâmicas que sustentam a economia camponesa sem exaurir os recursos naturais."
    ),
    (
        "Em um cenário de aquecimento global acelerado, os modelos climatológicos apontam para a expansão geográfica de vetores biológicos de doenças infecciosas, como o mosquito Aedes aegypti (transmissor de dengue, zika e chikungunya). Qual é a explicação fisiológica e epidemiológica para essa proliferação em latitudes e altitudes anteriormente livres dessas patologias?",
        [
            "Temperaturas médias mais elevadas reduzem o período de desenvolvimento larval e aceleram a taxa de replicação do vírus no organismo do mosquito (período de incubação extrínseca), permitindo a colonização e transmissão de doenças em regiões serranas e de clima temperado.",
            "O aquecimento global provoca mutações que transformam os mosquitos em animais aquáticos de grande porte que atacam animais em rios.",
            "O excesso de CO2 atmosférico serve como combustível respiratório que dobra o tamanho físico das asas do mosquito em voo.",
            "O calor elimina todos os sapos, lagartos e pássaros predadores do planeta em menos de dois anos.",
            "Os mosquitos passam a ser gerados espontaneamente a partir de partículas de fuligem emitidas pelas indústrias químicas."
        ],
        "A",
        "Aspecto biológico do vetor e termorregulação: Insetos são organismos ectotérmicos; elevações térmicas controladas (até limites toleráveis) aceleram suas taxas metabólicas, encurtam o ciclo de ovo a adulto e ampliam a frequência de hematofagia das fêmeas.",
        "Cinética da replicação viral (período de incubação extrínseca): O aumento da temperatura ambiente acelera a replicação do vírus do trato intestinal até as glândulas salivares do inseto, tornando o mosquito infectante mais cedo em sua vida e expandindo os limites biogeográficos da transmissão para zonas montanhosas outrora seguras pelo frio."
    ),
    (
        "Avalie a estratégia de 'Reflorestamento de Monocultura com Espécies Exóticas' (ex: vastas plantações homogêneas de eucalipto ou pinus) em comparação com a 'Restauração Ecológica com Espécies Nativas Diversificadas' sob a ótica dos serviços ecossistêmicos além do simples sequestro bruto de carbono.",
        [
            "Embora plantios de espécies exóticas acumulem madeira com rapidez para corte industrial, a restauração nativa diversificada oferece resiliência climática superior, abrigo à fauna endêmica, conservação de polinizadores, estabilidade genética e manutenção do equilíbrio hídrico da bacia.",
            "Florestas de pinus são ecossistemas muito mais ricos em biodiversidade e espécies de aves endêmicas do que a Floresta Amazônica primária.",
            "A restauração com espécies nativas é prejudicial à natureza porque as árvores nativas competem com as gramíneas de pastagens nutritivas.",
            "Plantios homogêneos de eucalipto não capturam nenhuma fração de carbono, pois suas folhas não realizam o processo da fotossíntese.",
            "Espécies nativas não conseguem se desenvolver sob luz solar direta, exigindo estufas elétricas cobertas para sobreviverem."
        ],
        "A",
        "Distinção entre silvicultura comercial e restauração ecológica: Maciços homogêneos de exóticas constituem lavouras florestais destinadas à colheita periódica de celulose ou lenha (carbono temporário de rotação curta), possuindo baixa complexidade estrutural e baixa oferta de nichos tróficos.",
        "Superioridade holística da restauração nativa: A reconstituição de comunidades clímax com múltiplos estratos botânicos proporciona serviços ecossistêmicos perenes (estocagem de carbono de longo prazo no solo e biomassa viva, purificação hídrica, contenção de encostas e sustentação da biodiversidade autóctone)."
    ),
    (
        "A pegada ecológica da pecuária bovina tradicional envolve emissões de metano entérico, conversão florestal para pastagens e pegada hídrica expressiva. No entanto, cientistas têm testado a inclusão de certas macroalgas marinhas (como Asparagopsis taxiformis) na dieta dos ruminantes. Qual é o fundamento bioquímico dessa inovação?",
        [
            "Compostos halogenados bioativos presentes na alga (como o bromofórmio) inibem enzimas de arqueas metanogênicas no rúmen, reduzindo drasticamente a produção de metano entérico sem prejudicar a digestão dos nutrientes fibrosos.",
            "As algas marinhas transformam o estômago dos bois em um motor elétrico que elimina a necessidade de ingestão de água doce.",
            "O consumo de algas faz com que o rebanho pare de respirar oxigênio, eliminando todas as emissões gasosas da fazenda.",
            "A alga marinha converte todo o capim ingerido em ferro puro, duplicando o peso do animal em menos de quarenta e oito horas.",
            "Essa prática visa extinguir as arqueas do rúmen para que o boi passe a realizar fotossíntese diretamente pela pele."
        ],
        "A",
        "Bioquímica ruminal e metanogênese: A digestão de celulose por microrganismos anaeróbicos no rúmen gera hidrogênio livre (H2) e CO2; arqueas metanogênicas utilizam esses intermediários para formar metano (CO2 + 4 H2 -> CH4 + 2 H2O), expelido via eructação pelo gado.",
        "Mecanismo inibitório da macroalga: Os compostos sintetizados pela Asparagopsis bloqueiam a reação enzimática terminal catalisada pela metil-coenzima M redutase no metabolismo das arqueas, desviando os equivalentes de redução para a formação de ácido propiônico, com cortes de até 80% nas emissões entéricas de metano."
    ),
    (
        "Ao analisar a governança global do clima, constata-se a tensão entre os conceitos de 'Responsabilidades Comuns, Porém Diferenciadas' e a 'Necessidade de Ambição Universal'. Como essa dicotomia reflete o embate ético e histórico entre nações desenvolvidas e nações em desenvolvimento nas Conferências do Clima (COPs)?",
        [
            "Nações desenvolvidas acumularam histórico hegemônico de emissões de GEE desde o século XVIII para enriquecerem, cabendo-lhes a liderança financeira e tecnológica de descarbonização; enquanto países em desenvolvimento demandam espaço para erradicar a pobreza e exigem financiamento justo para sua transição energética.",
            "Os países pobres são os verdadeiros responsáveis por toda a poluição industrial histórica do planeta desde a Idade Antiga.",
            "As nações ricas já descarbonizaram 100% de suas economias e hoje funcionam unicamente à base de tração animal primitiva.",
            "A Convenção do Clima da ONU determina que os países que mais poluem recebam indenizações em dinheiro pagas pelas nações que preservam florestas.",
            "Todos os países emitiram rigorosamente a mesma cota de carbono a cada década da história humana, tornando injusta qualquer diferenciação de obrigações."
        ],
        "A",
        "Dimensão histórica da dívida climática: Países pioneiros da industrialização (EUA, Europa) são os principais responsáveis pela sobrecarga de gases estufa que atualmente ocupa a atmosfera em virtude da longa permanência do CO2 fóssil acumulado.",
        "Princípio do direito internacional ambiental (Rio-92 e Paris): Estabelece que, embora todos os Estados tenham a responsabilidade de agir contra a crise climática universal, os países industrializados devem prover transferências tecnológicas e fundos climáticos substantivos para apoiar a mitigação e a adaptação em países do Sul Global vulneráveis."
    )
]

def gerar_markdown():
    linhas = [
        "---",
        'série: "8º Ano"',
        'disciplina: "Ciências"',
        'unidade_temática: "Terra e Universo"',
        f'objeto_de_conhecimento: "{OBJETO}"',
        'habilidades:',
        f'  - "{HABILIDADE}"',
        'ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-16-alteracoes-climaticas-iniciativas-equilibrio/ebooks/ef08ci16.md"',
        'total_exercicios: 60',
        'distribuicao: "20 básicos, 20 intermediários, 20 difíceis"',
        'nivel_dificuldade: "Gradual (Básico ao Difícil)"',
        'tempo_estimado_resolucao: "120 minutos"',
        'status_de_revisao: "Homologado"',
        'palavras_chave:',
        '  - "alterações climáticas"',
        '  - "efeito estufa natural e antrópico"',
        '  - "aquecimento global"',
        '  - "gases de efeito estufa"',
        '  - "desmatamento e queimadas"',
        '  - "ilhas de calor urbanas"',
        '  - "Acordo de Paris"',
        '  - "transição energética"',
        'fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), IPCC e Artaxo et al."',
        "---\n",
        f"# Lista de Exercícios: Alterações Climáticas e Equilíbrio Socioambiental\n",
        "## Nível Básico (Questões 01 a 20)\n"
    ]
    
    total = 0
    
    # 20 Básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, start=1):
        total += 1
        linhas.append(f"<!-- id: q{total:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: basico | objeto: {OBJETO} -->")
        linhas.append(f"### Questão {total}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for idx, alt in enumerate(alts):
            linhas.append(f"- ({letras[idx]}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}). {exp}")
        linhas.append("")
        
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    
    # 20 Intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, start=1):
        total += 1
        linhas.append(f"<!-- id: q{total:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: intermediario | objeto: {OBJETO} -->")
        linhas.append(f"### Questão {total}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for idx, alt in enumerate(alts):
            linhas.append(f"- ({letras[idx]}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}). {exp}")
        linhas.append("")
        
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    
    # 20 Difíceis
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, start=1):
        total += 1
        linhas.append(f"<!-- id: q{total:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: dificil | objeto: {OBJETO} -->")
        linhas.append(f"### Questão {total}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for idx, alt in enumerate(alts):
            linhas.append(f"- ({letras[idx]}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> - **Etapa 1:** {et1}")
        linhas.append(">")
        linhas.append(f"> - **Etapa 2:** {et2}")
        linhas.append("")
        
    linhas.append("## Referências\n")
    linhas.append("- ARTAXO, Paulo et al. Mudanças climáticas e o Brasil: contextualização, impactos e caminhos para a mitigação e adaptação. Estudos Avançados, v. 34, n. 100, p. 11-26, 2020.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- IPCC. Intergovernmental Panel on Climate Change. Climate Change 2023: Synthesis Report. Contribution of Working Groups I, II and III to the Sixth Assessment Report. Geneva: IPCC, 2023.")
    linhas.append("- NOBRE, Carlos A. et al. Riscos de Mudanças Climáticas no Brasil: Análise Conjunta de Biodiversidade e Agricultura. São Paulo: Secretaria de Assuntos Estratégicos, 2019.")
    linhas.append("- SILVA DIAS, Maria Assunção Faus da; MARENGO, José Antonio. Água e Mudanças Climáticas. São Paulo: Edusp, 2021.\n")
    
    return "\n".join(linhas)

if __name__ == "__main__":
    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")
    assert len(basicas) == 20
    assert len(intermediarias) == 20
    assert len(dificeis) == 20
    
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("Rascunho salvo em temp_draft.md. Total de questões escritas: 60")
    
    cmd = ["python", "validador_educamob.py", "temp_draft.md", DESTINO_FINAL]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

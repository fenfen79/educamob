import os
import subprocess
import json
import re

def gerar_exercicios_cap05():
    basicas = [
        (
            "Antes da disseminação das máquinas a vapor na Primeira Revolução Industrial, quais eram as principais fontes de energia empregadas pelas sociedades humanas para movimentar cargas e realizar trabalho mecânico?",
            [
                "A tração muscular de animais e seres humanos, complementada pontualmente por moinhos eólicos e rodas hidráulicas.",
                "Motores elétricos trifásicos alimentados por geradores a diesel.",
                "Baterias recarregáveis de íon de lítio acopladas a painéis fotovoltaicos.",
                "Usinas termonucleares de fissão de urânio enriquecido.",
                "Turbinas a jato de querosene sintético de alta pressão."
            ],
            "A",
            "Durante a maior parte da história humana, o trabalho mecânico dependia primordialmente da força muscular (humana e animal) e de fluxos climáticos locais (moinhos de vento e rodas d'água)."
        ),
        (
            "Qual foi a fonte de energia primária fóssil responsável por impulsionar a Primeira Revolução Industrial na Grã-Bretanha a partir de meados do século XVIII?",
            [
                "O carvão mineral (hulha e antracito).",
                "O gás liquefeito de petróleo (GLP).",
                "O biocombustível etanol de segunda geração.",
                "O óleo diesel destilado de poços submarinos.",
                "A gasolina aditivada com etanol anidro."
            ],
            "A",
            "O carvão mineral, rocha sedimentar fóssil abundante no subsolo britânico, foi o combustível fundamental que alimentou os fornos e as caldeiras da Primeira Revolução Industrial."
        ),
        (
            "Qual engenheiro escocês introduziu o condensador separado em 1769, multiplicando drasticamente o rendimento térmico da máquina a vapor pioneira de Thomas Newcomen?",
            [
                "James Watt.",
                "Nikolaus Otto.",
                "Rudolf Diesel.",
                "Thomas Edison.",
                "Henry Ford."
            ],
            "A",
            "James Watt patenteou em 1769 a máquina a vapor com condensador separado, evitando o resfriamento repetido do cilindro principal e viabilizando a tração industrial e ferroviária."
        ),
        (
            "Em relação à Segunda Revolução Industrial no final do século XIX, quais foram as duas novas fontes de energia e matrizes que reconfiguraram a manufatura e os transportes globais?",
            [
                "O petróleo refinado e a eletricidade.",
                "A lenha de eucalipto e o biogás de aterro.",
                "A energia geotérmica e a biomassa de algas.",
                "O hidrogênio verde e a energia maremotriz.",
                "A energia nuclear e as células de combustível."
            ],
            "A",
            "A Segunda Revolução Industrial caracterizou-se pelo domínio do petróleo (gasolina e óleo diesel para motores de combustão) e da eletricidade (iluminação, motores elétricos e linhas de montagem)."
        ),
        (
            "Qual é a diferença funcional fundamental entre uma máquina de combustão externa (como a locomotiva a vapor) e uma de combustão interna (como o motor de automóvel a gasolina)?",
            [
                "Na combustão externa, a queima do combustível ocorre fora do cilindro (na fornalha da caldeira); na combustão interna, a queima ocorre diretamente dentro da câmara onde o pistão se move.",
                "A combustão externa não utiliza oxigênio durante a queima do carvão mineral.",
                "A combustão interna não gera calor nem variações de pressão nos gases.",
                "A máquina de combustão externa converte 100% do calor em eletricidade estática.",
                "O motor de combustão interna só pode funcionar se abastecido com vapor d'água sob pressão."
            ],
            "A",
            "Em máquinas de combustão externa (vapor), o fogo aquece um fluido intermediário em reservatório separado. Na combustão interna, os próprios gases da explosão química expandem o pistão diretamente."
        ),
        (
            "Quem desenvolveu no final do século XIX o motor a combustão que opera por ignição espontânea do combustível provocada unicamente pelo calor da alta compressão do ar, dispensando vela de faísca?",
            [
                "Rudolf Diesel.",
                "Nikolaus Otto.",
                "James Watt.",
                "Gottlieb Daimler.",
                "George Stephenson."
            ],
            "A",
            "Rudolf Diesel patenteou em 1893 o motor a diesel, no qual o ar é altamente comprimido na câmara (atingindo altas temperaturas), provocando a autoignição do óleo combustível sem centelha elétrica."
        ),
        (
            "Qual das seguintes fontes energéticas é classificada cientificamente como um combustível fóssil e não renovável na escala de tempo humana?",
            [
                "Gás natural extraído de reservatórios geológicos profundos.",
                "Etanol obtido pela fermentação da cana-de-açúcar.",
                "Biogás produzido por biodigestores anaeróbios de fezes animais.",
                "Biodiesel sintetizado a partir de óleo de soja.",
                "Briquetes de serragem de madeira reflorestada."
            ],
            "A",
            "O gás natural fóssil levou centenas de milhões de anos para se formar no subsolo terrestre e seu esgotamento ocorre em ritmo incomparavelmente mais rápido que sua reposição geológica."
        ),
        (
            "Qual combustível renovável de larga escala no Brasil é amplamente utilizado em veículos leves em substituição parcial ou total à gasolina fóssil?",
            [
                "Etanol (álcool etílico hidratado e anidro) derivado da biomassa da cana-de-açúcar e do milho.",
                "Óleo combustível pesado derivado de xisto betuminoso.",
                "Querosene fóssil purificado com carvão ativado.",
                "Metanol fóssil purificado por destilação de gás de hulha.",
                "Gás sulfídrico enriquecido sob pressão."
            ],
            "A",
            "O etanol brasileiro é um biocombustível renovável cuja queima recicla o $CO_2$ previamente absorvido pela cana-de-açúcar através da fotossíntese durante o crescimento da safra."
        ),
        (
            "O que caracteriza a reação química denominada combustão completa de um hidrocarboneto fóssil na presença de quantidade estequiométrica abundante de gás oxigênio ($O_2$)?",
            [
                "A conversão de todo o carbono em dióxido de carbono ($CO_2$) e do hidrogênio em vapor d'água ($H_2O$), com liberação de grande quantidade de energia térmica.",
                "A produção exclusiva de monóxido de carbono tóxico ($CO$) e fuligem particulada sólida.",
                "A síntese de ozônio estratosférico e ácido clorídrico concentrado.",
                "A absorção líquida de calor do ambiente, provocando o resfriamento imediato dos cilindros.",
                "A transformação do carbono combustível em grafite e diamante puro sem emissão de gases."
            ],
            "A",
            "A combustão completa oxida todo o carbono a dióxido de carbono ($CO_2$) e o hidrogênio a água ($H_2O$), maximizando a liberação de energia térmica por mol de combustível queimado."
        ),
        (
            "Quando a combustão ocorre com suprimento insuficiente de oxigênio (combustão incompleta), qual gás inodoro, incolor e altamente tóxico é formado pela oxidação parcial do carbono?",
            [
                "Monóxido de carbono (CO).",
                "Gás oxigênio (O2).",
                "Gás nitrogênio (N2).",
                "Vapor de água (H2O).",
                "Gás nobre argônio (Ar)."
            ],
            "A",
            "O monóxido de carbono ($CO$) liga-se irreversivelmente à hemoglobina sanguínea formando carboxiemoglobina, impedindo o transporte de oxigênio celular e causando asfixia química letal."
        ),
        (
            "Por qual mecanismo a automação industrial moderna e o uso de robôs com controle numérico computadorizado (CNC) e IA alteraram o padrão de emprego e a produtividade nas fábricas?",
            [
                "Substituíram tarefas manuais repetitivas e insalubres por máquinas autônomas de altíssima precisão, elevando a produtividade e demandando trabalhadores técnicos qualificados.",
                "Eliminaram o consumo de energia elétrica em 100% das linhas de montagem fabris.",
                "Forçaram as indústrias a abandonarem os computadores e retomarem a fiação manual.",
                "Tornaram os produtos industriais mais caros e inacessíveis para a população urbana.",
                "Proibiram a utilização de qualquer forma de energia mecânica nos polos industriais."
            ],
            "A",
            "A automação robótica aumenta radicalmente a produtividade, consistência e segurança fabril, deslocando a mão de obra de esforços físicos repetitivos para a programação, manutenção e supervisão técnica."
        ),
        (
            "O que significa o termo 'poder calorífico' de um combustível?",
            [
                "A quantidade de energia térmica liberada na queima completa de uma unidade de massa (ou de volume) daquele combustível sob condições padronizadas.",
                "A temperatura máxima atingida pelas paredes do tanque de armazenamento do combustível.",
                "A velocidade linear com que a chama se propaga dentro de uma tubulação de esgoto.",
                "O tempo necessário para que um galão de combustível evapore completamente ao ar livre.",
                "A pressão hidrostática que o combustível exerce no fundo do reservatório do posto."
            ],
            "A",
            "O poder calorífico quantifica a densidade de energia química armazenada por kg ou litro de combustível (geralmente expresso em $\\text{MJ/kg}$ ou $\\text{kcal/kg}$)."
        ),
        (
            "Qual dos seguintes poluentes atmosféricos resultantes da queima de carvão mineral e óleo combustível com alto teor de enxofre é o principal causador da chuva ácida regional?",
            [
                "Dióxido de enxofre (SO2).",
                "Gás oxigênio (O2).",
                "Gás argônio (Ar).",
                "Vapor de água destilada (H2O).",
                "Gás hélio (He)."
            ],
            "A",
            "O $SO_2$ reage com a água e o oxigênio atmosféricos formando ácido sulfúrico ($H_2SO_4$), provocando chuva ácida que corrói estruturas de metal/mármore e acidifica solos e rios."
        ),
        (
            "Por que os veículos com motor de combustão interna a gasolina e a diesel emitem óxidos de nitrogênio ($NO_x$), mesmo que os combustíveis praticamente não contenham nitrogênio em sua composição?",
            [
                "Porque as altíssimas temperaturas e pressões na câmara de combustão forçam a reação química entre o nitrogênio ($N_2$) e o oxigênio ($O_2$) do próprio ar atmosférico aspirado.",
                "Porque o óleo lubrificante do cárter é composto exclusivamente de ácido nítrico concentrado.",
                "Porque as velas de ignição soltam faíscas enriquecidas com sais de amônia radioativa.",
                "Porque o catalisador do escapamento sintetiza nitrogênio para resfriar os gases de escape.",
                "Porque o tanque de combustível atrai gás nitrogênio por forças magnéticas das rodas."
            ],
            "A",
            "O ar atmosférico é composto por $\\approx 78\\%$ de $N_2$. Sob temperaturas superiores a $1.300^\\circ\\text{C}$ nas câmaras de combustão, o $N_2$ e o $O_2$ reagem formando $NO$ e $NO_2$ ($NO_x$ térmico)."
        ),
        (
            "O que constitui a poluição atmosférica urbana classificada como material particulado fino ($PM_{2{,}5}$)?",
            [
                "Micropartículas sólidas e gotículas líquidas suspensas no ar com diâmetro aerodinâmico menor que 2,5 micrômetros, capazes de penetrar nos alvéolos pulmonares e na corrente sanguínea.",
                "Grandes pedras de carvão mineral que caem de caminhões de transporte nas rodovias.",
                "Gotas de chuva ácida com volume superior a dez mililitros por centímetro quadrado.",
                "Nuvens visíveis de vapor d'água descarregadas por ferros de passar roupa domésticos.",
                "Fragmentos metálicos visíveis a olho nu ejetados por correntes de bicicletas velhas."
            ],
            "A",
            "O $PM_{2.5}$ é composto por fuligem, cinzas e compostos orgânicos condensados microscópicos gerados na combustão; por serem minúsculos, penetram profundamente nos pulmões causando graves danos cardiorrespiratórios."
        ),
        (
            "Qual componente obrigatório do sistema de escapamento dos automóveis modernos tem a função de converter gases tóxicos como $CO$, $NO_x$ e hidrocarbonetos não queimados em substâncias menos nocivas ($CO_2$, $N_2$ e $H_2O$)?",
            [
                "Conversor catalítico (ou catalisador automotivo).",
                "Radiador de resfriamento de água.",
                "Filtro de ar do carburador.",
                "Bomba mecânica de combustível.",
                "Distribuidor elétrico de faísca."
            ],
            "A",
            "O catalisador de três vias utiliza metais nobres (platina, paládio e ródio) para acelerar reações redox simultâneas, oxidando $CO$ e hidrocarbonetos e reduzindo $NO_x$ a $N_2$ inofensivo."
        ),
        (
            "Por que os veículos 100% elétricos a bateria (BEV) são considerados veículos de emissão local zero de escapamento?",
            [
                "Porque não possuem motor de combustão interna nem tubo de escape, movimentando-se exclusivamente pela conversão de energia eletroquímica das baterias em trabalho mecânico nos motores elétricos.",
                "Porque utilizam gasolina que foi tratada com filtros magnéticos no posto de combustível.",
                "Porque queimam carvão mineral em câmara hermética que não descarrega gases.",
                "Porque absorvem o gás carbônico do ar e o transformam em água pura durante as frenagens.",
                "Porque operam exclusivamente em velocidades inferiores a dez quilômetros por hora."
            ],
            "A",
            "Veículos elétricos puros não realizam nenhuma queima a bordo, eliminando completamente a emissão urbana de gases de efeito estufa e poluentes tóxicos locais ($CO, NO_x, PM_{2.5}$)."
        ),
        (
            "O que é a transição energética global no contexto do combate às mudanças climáticas e à poluição do ar?",
            [
                "A substituição progressiva de fontes fósseis de energia (carvão, petróleo e gás natural) por matrizes limpas e renováveis (solar, eólica, biomassa e hidrogênio verde), associada à eletrificação e eficiência energética.",
                "A troca obrigatória de lâmpadas incandescentes por tochas de óleo de baleia nas cidades.",
                "A reativação de locomotivas a vapor para diminuir o consumo de eletricidade urbana.",
                "A proibição do uso de qualquer tipo de motor na indústria farmacêutica e alimentícia.",
                "A migração de todas as fábricas mundiais para as calotas polares do Ártico."
            ],
            "A",
            "A transição energética visa descarbonizar a matriz energética mundial, migrando dos combustíveis fósseis poluentes para fontes sustentáveis e de baixo carbono para conter o aquecimento global."
        ),
        (
            "Qual biocombustível gasoso renovável pode ser produzido diretamente a partir da decomposição biológica anaeróbia de resíduos orgânicos em estações de tratamento de esgoto e aterros sanitários?",
            [
                "Biogás (composto principalmente por metano, CH4, e gás carbônico, CO2).",
                "Gás hélio comprimido em cilindros de aço.",
                "Vapor superaquecido de ácido sulfúrico.",
                "Gás liquefeito de petróleo fóssil de poço submarino.",
                "Gás nobre criptônio purificado por criogenia."
            ],
            "A",
            "O biogás é produzido por bactérias metanogênicas na ausência de oxigênio a partir de dejetos orgânicos; purificado em biometano, substitui com vantagem o gás natural fóssil em frotas e usinas."
        ),
        (
            "Sob a ótica da saúde pública e ambiental, qual é a principal vantagem da transição para combustíveis menos poluentes nos centros urbanos conurbados?",
            [
                "A redução drástica de doenças respiratórias crônicas, acidentes cardiovasculares e mortes prematuras causadas pela inalação cotidiana de fumaça e particulados.",
                "O aumento da temperatura urbana para dispensar o uso de cobertores no inverno.",
                "A esterilização química completa das águas pluviais por ácidos fortes no ar.",
                "A eliminação da necessidade de arborização e áreas verdes em praças públicas.",
                "O clareamento artificial do céu noturno para dispensar iluminação pública nas ruas."
            ],
            "A",
            "A diminuição da queima de combustíveis fósseis reduz poluentes nocivos como $PM_{2.5}$ e $NO_2$, reduzindo internações por asma, bronquite, câncer de pulmão e infartos nas metrópoles."
        )
    ]

    intermediarias = [
        (
            "Em relação ao ciclo térmico de quatro tempos de um motor a combustão interna ciclo Otto (admissão, compressão, combustão/expansão e escape), em qual desses quatro tempos ocorre a realização de trabalho mecânico útil transmitido ao virabrequim?",
            [
                "No terceiro tempo (combustão e expansão rápida dos gases superaquecidos contra a cabeça do pistão).",
                "No primeiro tempo (admissão da mistura ar-combustível).",
                "No segundo tempo (compressão adiabática da mistura pela subida do pistão).",
                "No quarto tempo (escape e expulsão dos gases queimados pela válvula de escape).",
                "Em todos os quatro tempos exatamente com a mesma intensidade de força mecânica."
            ],
            "A",
            "Apenas o terceiro tempo (expansão) é motor: a queima rápida gera pressões colossais que empurram violentamente o pistão para baixo, convertendo calor em trabalho rotativo no virabrequim."
        ),
        (
            "O etanol combustível de cana-de-açúcar possui poder calorífico inferior de aproximadamente $21{,}0 \\text{ MJ por litro}$, enquanto a gasolina automotiva possui cerca de $32{,}0 \\text{ MJ por litro}$. Com base exclusivamente na densidade volumétrica de energia, qual é a razão de equivalência de consumo volumétrico entre etanol e gasolina em um motor flexível?",
            [
                "O etanol rende cerca de 65,6% a 70% da quilometragem da gasolina por litro, consumindo cerca de 30% a 35% mais volume de combustível para percorrer a mesma distância.",
                "O etanol rende exatamente o dobro da quilometragem da gasolina por litro.",
                "O etanol e a gasolina proporcionam exatamente a mesma autonomia por litro de combustível.",
                "O etanol gasta apenas 10% do volume da gasolina para percorrer 100 km.",
                "A gasolina consome o triplo de litros do etanol para gerar a mesma quantidade de energia."
            ],
            "A",
            "A razão $21{,}0 / 32{,}0 \\approx 0{,}656$ (cerca de $66\\%$ a $70\\%$ com otimizações de taxa de compressão). Por ter menor poder calorífico volumétrico, o motor exige maior vazão de etanol para gerar o mesmo trabalho."
        ),
        (
            "Considerando o balanço de carbono na queima de combustíveis, por que o etanol de cana-de-açúcar e o biodiesel de palma são considerados combustíveis de ciclo fechado ou neutro de carbono, ao contrário do óleo diesel e da gasolina fóssil?",
            [
                "Porque o carbono liberado na queima da biomassa foi capturado da própria atmosfera pelas plantas durante o processo fotossintético recente, recirculando no ciclo do carbono biológico.",
                "Porque os biocombustíveis não liberam dióxido de carbono ($CO_2$) quando são queimados nos motores.",
                "Porque as moléculas de biocombustíveis transformam-se em nitrogênio gasoso no escapamento.",
                "Porque a cana-de-açúcar produz energia elétrica diretamente através de suas raízes.",
                "Porque os motores a etanol não necessitam de oxigênio atmosférico para funcionar."
            ],
            "A",
            "A fotossíntese vegetal retira $CO_2$ da atmosfera durante o crescimento da safra de cana-de-açúcar. A queima do etanol devolve esse mesmo carbono, fechando o ciclo curto sem adicionar carbono fóssil milenar à biosfera."
        ),
        (
            "Na queima completa de um mol de gás metano fóssil ($CH_4 + 2O_2 \\rightarrow CO_2 + 2H_2O$), quantos gramas de dióxido de carbono ($CO_2$, massa molar de $44 \\text{ g/mol}$) são emitidos para a atmosfera a cada 16 gramas de metano consumidos (massa molar do $CH_4 = 16 \\text{ g/mol}$)?",
            [
                "São gerados exatamente 44 gramas de dióxido de carbono para cada 16 gramas de metano queimados (uma razão de 2,75 gramas de CO2 por grama de metano).",
                "São gerados apenas 16 gramas de dióxido de carbono.",
                "São gerados 8 gramas de dióxido de carbono.",
                "São gerados 100 gramas de dióxido de carbono.",
                "Zero gramas, pois o metano não possui átomos de carbono em sua estrutura molecular."
            ],
            "A",
            "Pela estequiometria: $1\\text{ mol } CH_4 (16\\text{ g}) + 2\\text{ mols } O_2 (64\\text{ g}) \\rightarrow 1\\text{ mol } CO_2 (44\\text{ g}) + 2\\text{ mols } H_2O (36\\text{ g})$. Logo, $44 / 16 = 2{,}75\\text{ g de } CO_2$ por grama de $CH_4$."
        ),
        (
            "Em relação ao rendimento de conversão de energia 'do tanque/bateria às rodas' (tank-to-wheel), como se compara a eficiência energética média de um veículo elétrico a bateria com a de um automóvel convencional com motor a combustão interna?",
            [
                "O veículo elétrico converte entre 80% e 90% da energia da bateria em movimento mecânico nas rodas, enquanto o motor a combustão interna converte apenas de 20% a 30% da energia química do combustível.",
                "O motor a combustão interna é mais eficiente, convertendo 95% da energia química em movimento.",
                "Ambos apresentam rigorosamente a mesma eficiência energética de cerca de 50%.",
                "O veículo elétrico dissipa 90% da sua energia em forma de calor na frenagem regenerativa.",
                "O automóvel a gasolina tem rendimento mecânico de 100% quando roda em rodovias planas."
            ],
            "A",
            "Motores elétricos operam com rendimentos eletromecânicos superiores a 90% e sem perdas de marcha lenta. Motores térmicos sofrem com a limitação de Carnot e atritos viscosos, perdendo 70% a 80% da energia como calor residual."
        ),
        (
            "Qual é o papel do hidrogênio verde ($H_2$ verde) na descarbonização de setores industriais pesados e transportes de longa distância (como siderurgia, navios de carga e aviação)?",
            [
                "Atuar como vetor energético limpo produzido pela eletrólise da água utilizando eletricidade renovável (solar/eólica), liberando apenas vapor d'água ($H_2O$) na sua combustão ou uso em células de combustível.",
                "Substituir o nitrogênio nas garrafas de mergulho para resfriar os oceanos.",
                "Gerar eletricidade através do consumo espontâneo de poeira lunar em fornos de carvão.",
                "Eliminar a necessidade de ligas de aço na fabricação de navios e aviões comerciais.",
                "Aumentar as emissões de dióxido de carbono para acelerar a fotossíntese de florestas tropicais."
            ],
            "A",
            "O $H_2$ verde é gerado por eletrólise aquosa alimentada por usinas eólicas/solares ($2H_2O + \\text{eletricidade} \\rightarrow 2H_2 + O_2$). Sua utilização permite descarbonizar processos industriais de altíssima temperatura e cargas pesadas."
        ),
        (
            "Em uma usina termelétrica a carvão mineral com rendimento global de $33\\%$ ($\\\\eta = 0{,}33$), se a queima do carvão mineral libera uma taxa de potência térmica de $900 \\text{ MW}$ na caldeira, qual é a potência elétrica útil fornecida à rede e qual é a taxa de calor residual descarregada no ambiente pelas torres de resfriamento?",
            [
                "Potência elétrica de 297 MW e Taxa de calor residual descarregada de 603 MW.",
                "Potência elétrica de 600 MW e Taxa de calor residual descarregada de 300 MW.",
                "Potência elétrica de 900 MW e Taxa de calor residual descarregada de 0 MW.",
                "Potência elétrica de 100 MW e Taxa de calor residual descarregada de 800 MW.",
                "Potência elétrica de 450 MW e Taxa de calor residual descarregada de 450 MW."
            ],
            "A",
            "Potência elétrica: $P_{\\text{útil}} = \\eta \\cdot P_q = 0{,}33 \\times 900\\text{ MW} = 297\\text{ MW}$. Calor residual descarregado para a fonte fria: $P_{\\text{rejeitada}} = 900 - 297 = 603\\text{ MW}$, evidenciando o gigantesco descarte térmico."
        ),
        (
            "Qual é o impacto ecológico da poluição térmica provocada pelo descarte da água quente de resfriamento de usinas termelétricas e refinarias em rios, lagos e estuários?",
            [
                "A elevação contínua da temperatura da água reduz drasticamente a concentração de oxigênio dissolvido, provocando estresse fisiológico, proliferação de bactérias patogênicas e morte em massa de peixes.",
                "A água quente acelera a formação de geleiras de gelo seco no leito dos rios.",
                "A temperatura elevada torna as águas dos rios 100% potáveis sem necessidade de tratamento.",
                "Os peixes aumentam seu tamanho em dez vezes devido à absorção direta de vapor superaquecido.",
                "O calor descarregado nos rios impede a evaporação natural da água da chuva."
            ],
            "A",
            "A água aquecida retém menos gases dissolvidos (a solubilidade do $O_2$ diminui com o aumento da temperatura) e acelera o metabolismo dos animais aquáticos, provocando asfixia e desequilíbrio na teia biológica."
        ),
        (
            "Em um motor com injeção eletrônica direta bicombustível (Flex Fuel), qual sensor eletrônico posicionado na linha de alimentação de combustível analisa instantaneamente as propriedades físico-químicas do fluido para ajustar o tempo de injeção e o ponto de ignição?",
            [
                "Sensor de teor de combustível (ou sensor de proporção de etanol/combustível e sonda lambda no escapamento).",
                "Sensor de velocidade angular da roda traseira esquerda.",
                "Sensor de luminosidade externa do para-brisa.",
                "Termômetro de mercúrio acoplado à bateria de 12V.",
                "Manômetro de pressão dos pneus de rodagem."
            ],
            "A",
            "O sistema Flex utiliza a sonda lambda (sensor de oxigênio nos gases de escape) e sensores de combustível para estimar a proporção de etanol/gasolina, recalculando instantaneamente o mapa de injeção e avanço de faísca."
        ),
        (
            "Por que a lenha vegetal proveniente do desmatamento ilegal de matas nativas NÃO é considerada uma fonte de energia limpa ou sustentável, diferentemente do eucalipto de reflorestamento certificado?",
            [
                "Porque o corte de florestas nativas destrói a biodiversidade, degrada mananciais hídricos e libera carbono fóssil acumulado há séculos no solo e biomassa sem replantio correspondente para recaptura.",
                "Porque a lenha nativa não queima quando em contato com o ar oxigenado.",
                "Porque as árvores nativas produzem radiação nuclear tóxica durante a combustão.",
                "Porque a fumaça de florestas nativas não contém dióxido de carbono nem vapor d'água.",
                "Porque a madeira nativa é mais inflamável que a pólvora preta e explode os fornos."
            ],
            "A",
            "O desmatamento de vegetação nativa representa perda líquida permanente de sumidouros de carbono, erosão de solos e colapso de habitats biológicos, ao passo que florestas plantadas recompõem o ciclo com novos plantios."
        ),
        (
            "Em relação ao uso de carvão mineral de baixa qualidade com alto teor de cinzas e pirita de ferro ($FeS_2$), que subproduto sólido e poluente se acumula nos filtros precipitadores eletrostáticos das usinas?",
            [
                "Cinzas volantes e cinzas pesadas contendo óxidos de silício, alumínio, ferro e metais pesados tóxicos como arsênio, chumbo e mercúrio.",
                "Salitre de potássio puro para fabricação de fertilizantes hidropônicos.",
                "Carbonato de cálcio puro pronto para consumo farmacêutico.",
                "Água destilada congelada em pequenos flocos brancos.",
                "Grânulos de ouro coloidal puro formados na fornalha."
            ],
            "A",
            "As cinzas da queima do carvão mineral concentram metais pesados extremamente tóxicos e lixiviáveis (arsênio, mercúrio, chumbo, cádmio), exigindo aterros industriais controlados para evitar contaminação de lençóis freáticos."
        ),
        (
            "Como a introdução de esteiras rolantes automatizadas e linhas de montagem contínuas por Henry Ford em 1913 alterou a produção e o custo unitário dos automóveis Model T?",
            [
                "Reduziu o tempo de fabricação de cada chassi de 12 horas para apenas 93 minutos, barateando massivamente o custo do veículo e popularizando o automóvel para a classe trabalhadora.",
                "Aumentou o tempo de montagem em 500% devido à falha dos motores elétricos.",
                "Eliminou totalmente o uso de máquinas térmicas nas fundições de ferro e aço.",
                "Tornou os carros dez vezes mais caros, restringindo o uso a governantes aristocratas.",
                "Paralisou as ferrovias americanas por falta de demanda de transporte de ferro."
            ],
            "A",
            "O fordismo combinou padronização de peças, esteiras transportadoras e divisão extrema do trabalho, despencando o custo de produção e o preço de venda de 850 dólares para menos de 300 dólares, inaugurando a produção de massa."
        ),
        (
            "Em relação à densidade gravimétrica de energia (energia por unidade de massa), por que os combustíveis líquidos derivados do petróleo (gasolina e diesel com $\\approx 44 \\text{ MJ/kg}$) ainda são dominantes na aviação comercial em comparação às baterias de íon de lítio atuais ($\\approx 0{,}9 \\text{ MJ/kg}$)?",
            [
                "Porque os combustíveis de aviação armazenam quase cinquenta vezes mais energia por quilo do que as melhores baterias atuais, viabilizando o voo sustentado sem sobrecarregar a aeronave com peso morto colossal.",
                "Porque as baterias elétricas não funcionam em altitudes superiores a 500 metros.",
                "Porque o querosene de aviação é mais leve que o ar e atua como gás de sustentação estática.",
                "Porque as turbinas a jato não geram empuxo se alimentadas com energia cinética.",
                "Porque o oxigênio do ar destrói os circuitos de qualquer motor elétrico moderno."
            ],
            "A",
            "A densidade energética dos hidrocarbonetos líquidos é extraordinariamente alta ($~44\\text{ MJ/kg}$). Uma bateria de peso equivalente armazena cerca de 50 vezes menos energia, tornando aviões elétricos pesados demais para voos intercontinentais."
        ),
        (
            "Qual é o princípio de funcionamento das células de combustível a hidrogênio (PEMFC) utilizadas em veículos movidos a $H_2$?",
            [
                "Recombinam eletroquimicamente o hidrogênio ($H_2$) do tanque com o oxigênio ($O_2$) do ar através de membranas poliméricas, gerando eletricidade contínua, calor e água líquida como único subproduto.",
                "Queimam o hidrogênio em fornalhas incandescentes para ferver água e mover uma miniturbina a vapor.",
                "Transformam o hidrogênio em hélio por fusão termonuclear controlada a temperatura ambiente.",
                "Consomem vapor d'água das nuvens para produzir metano líquido no escapamento.",
                "Reagem o hidrogênio com enxofre para formar ácido sulfúrico concentrado nas rodas."
            ],
            "A",
            "A célula de combustível opera como uma pilha contínua: o hidrogênio é oxidado no ânodo liberando elétrons para o motor elétrico, e os prótons atravessam a membrana reagindo com o $O_2$ no cátodo, formando água ($H_2O$)."
        ),
        (
            "O que prevê o conceito de Economia Circular aplicado aos biocombustíveis e resíduos agroindustriais (como o bagaço da cana-de-açúcar e a vinhaça)?",
            [
                "Aproveitar 100% dos resíduos e coprodutos: o bagaço é queimado em caldeiras de cogeração para produzir eletricidade limpa e a vinhaça é usada como biofertilizante líquido nos canaviais.",
                "Despejar toda a vinhaça ácida em rios para exterminar peixes carnívoros invasores.",
                "Armazenar o bagaço em aterros fechados sem nenhuma queima ou aproveitamento biológico.",
                "Queimar a palha crua nas lavouras sem colheita mecânica para aumentar a fumaça urbana.",
                "Proibir o reaproveitamento de qualquer resíduo orgânico nas usinas de açúcar e álcool."
            ],
            "A",
            "As usinas modernas operam como biorrefinarias circulares: o bagaço gera vapor e bioeletricidade exportada para o Sistema Interligado Nacional (SIN) e a vinhaça rica em potássio é reaproveitada na fertirrigação das lavouras."
        ),
        (
            "Por qual razão os motores ciclo Diesel possuem um rendimento térmico tipicamente superior (cerca de $35\\%$ a $45\\%$) ao dos motores convencionais ciclo Otto a gasolina ($25\\%$ a $30\\%$)?",
            [
                "Porque operam com taxas de compressão muito mais elevadas (de 16:1 a 22:1, contra 9:1 a 12:1 no Otto) e não sofrem perdas por estrangulamento da borboleta de aceleração no ar admitido.",
                "Porque o óleo diesel não gera atrito viscoso contra as paredes do bloco do motor.",
                "Porque o combustível diesel queima em temperaturas abaixo do zero absoluto.",
                "Porque o ciclo Diesel não rejeita calor para a fonte fria no escapamento.",
                "Porque as velas de ignição dos motores a diesel consomem o dobro da eletricidade."
            ],
            "A",
            "Pela termodinâmica dos ciclos a gás, o rendimento teórico cresce com a taxa de compressão ($r$). Como o Diesel comprime apenas ar (evitando a detonação prematura ou 'batida de pino'), atinge taxas muito maiores e melhor eficiência."
        ),
        (
            "Qual é o impacto da queima de combustíveis fósseis na amplificação do efeito estufa e na dinâmica climática global?",
            [
                "Libera anualmente bilhões de toneladas de dióxido de carbono ($CO_2$) fóssil na atmosfera, aumentando a absorção e a contra-radiação de calor infravermelho e elevando a temperatura média global da Terra.",
                "Aumenta a reflexão de luz solar nas calotas de gelo esfriando o planeta em 10°C ao ano.",
                "Destrói todas as moléculas de oxigênio do ar transformando a atmosfera em vácuo espacial.",
                "Reduz a quantidade de vapor d'água na atmosfera eliminando as tempestades e os furacões.",
                "Bloqueia a passagem da luz solar de forma irreversível provocando noites de 24 horas."
            ],
            "A",
            "O $CO_2$ liberado pela queima de carvão, petróleo e gás atua como gás de efeito estufa de longa permanência (séculos no ar), retendo mais calor no sistema planetário e desestabilizando o clima da biosfera."
        ),
        (
            "Em relação à eficiência energética na iluminação e eletrodomésticos, por que as lâmpadas de LED substituíram maciçamente as lâmpadas incandescentes tradicionais?",
            [
                "As lâmpadas incandescentes transformavam cerca de 95% da eletricidade em calor dissipado e apenas 5% em luz, enquanto o LED converte a maior parte da energia diretamente em fótons com mínima perda térmica.",
                "As lâmpadas de LED queimam carvão vegetal micronizado em seu bulbo de vidro.",
                "As lâmpadas incandescentes eram alimentadas por vapor superaquecido sob pressão.",
                "O LED emite radiação de alta energia que destrói a fiação elétrica das residências.",
                "As lâmpadas incandescentes não consumiam nenhuma energia elétrica da tomada."
            ],
            "A",
            "Lâmpadas incandescentes funcionavam por incandescência térmica de filamento de tungstênio ($> 2.500^\\circ\\text{C}$), atuando como verdadeiros aquecedores ineficientes. Os LEDs são semicondutores que emitem luz fria com consumo 85% menor."
        ),
        (
            "O que caracteriza a tecnologia denominada Captura e Armazenamento de Carbono (CCS - Carbon Capture and Storage) proposta para grandes indústrias e termelétricas a gás?",
            [
                "A separação química e captura do dióxido de carbono ($CO_2$) diretamente nos gases de chaminé, seguida de compressão e injeção geológica permanente em reservatórios profundos ou aquíferos salinos esgotados.",
                "A transformação do gás carbônico em combustível nuclear enriquecido em piscinas de resfriamento.",
                "A dispersão acelerada do gás carbônico na estratosfera através de foguetes tripulados.",
                "A reação de dióxido de carbono com água do mar para acidificar voluntariamente os arrecifes de corais.",
                "O congelamento de blocos de gelo seco de $CO_2$ no topo de montanhas tropicais."
            ],
            "A",
            "O CCS visa isolar o $CO_2$ de processos industriais concentrados e aprisioná-lo em formações geológicas estáveis a mais de 1.000 metros de profundidade, impedindo seu lançamento na atmosfera."
        ),
        (
            "Por qual razão o gás liquefeito de petróleo (GLP, o gás de cozinha), que é naturalmente inodoro e incolor, recebe a adição obrigatória de compostos sulfurados de odor marcante (como o etilmercaptano)?",
            [
                "Para que qualquer vazamento acidental em residências ou comércios seja percebido imediatamente pelo olfato humano, prevenindo explosões violentas e asfixia dos ocupantes.",
                "Para aumentar o poder calorífico do gás em cerca de 500% durante o cozimento.",
                "Para tingir as chamas do fogão de azul brilhante garantindo a queima completa.",
                "Para desinfetar as panelas de alumínio eliminando bactérias durante o preparo.",
                "Para impedir que o gás condense e vire líquido dentro do botijão de 13 kg."
            ],
            "A",
            "Por questão de segurança pública e prevenção contra incêndios, os gases combustíveis inodoros ($GLP$ e gás natural) são odorizados artificialmente com mercaptanos de odor pungente para detecção rápida de vazamentos."
        )
    ]

    dificeis = [
        (
            "Uma locomotiva a vapor histórica queima carvão mineral de poder calorífico $PC = 28{,}0 \\text{ MJ/kg}$ ($28.000 \\text{ kJ/kg}$) para acionar uma composição ferroviária de carga. A caldeira opera a uma taxa contínua de queima de $m_{\\text{carvão}} = 900 \\text{ kg de carvão por hora}$. Sabendo que a máquina térmica da locomotiva atinge um rendimento térmico global de $\\eta = 7{,}0\\%$ tracionando os vagões a uma velocidade uniforme de $v = 14{,}0 \\text{ m/s}$ ($50{,}4 \\text{ km/h}$), determine a potência mecânica útil média gerada no engate das rodas (em kW), a força média de tração exercida sobre a ferrovia (em kN) e a quantidade de calor residual descarregada no escapamento a cada hora:",
            [
                "Potência útil de 490 kW, Força de tração de 35,0 kN e Calor residual descarregado de 23.436 MJ por hora.",
                "Potência útil de 1.000 kW, Força de tração de 100,0 kN e Calor residual de 5.000 MJ por hora.",
                "Potência útil de 70 kW, Força de tração de 5,0 kN e Calor residual de 2.800 MJ por hora.",
                "Potência útil de 250 kW, Força de tração de 17,5 kN e Calor residual de 12.000 MJ por hora.",
                "Potência útil de 49 kW, Força de tração de 3,5 kN e Calor residual de 500 MJ por hora."
            ],
            "A",
            r"**Etapa 1: Determinação da taxa de energia térmica gerada e da potência útil.**" + "\n" + r"Calor liberado pelo carvão em uma hora ($3.600 \text{ segundos}$):" + "\n" + r"$$Q_{\text{quente}} = m \cdot PC = 900 \text{ kg} \times 28{,}0 \text{ MJ/kg} = 25.200 \text{ MJ/hora} = 25.200.000 \text{ kJ/h}$$" + "\n" + r"Potência térmica contínua de entrada:" + "\n" + r"$$P_q = \frac{25.200 \times 10^6 \text{ J}}{3.600 \text{ s}} = 7.000.000 \text{ Watts} = 7.000 \text{ kW} = 7{,}0 \text{ MW}$$" + "\n" + r"Potência mecânica útil gerada com rendimento de $\eta = 7{,}0\%$ ($0{,}070$):" + "\n" + r"$$P_{\text{útil}} = \eta \cdot P_q = 0{,}070 \times 7.000 \text{ kW} = 490 \text{ kW}$$",
            r"**Etapa 2: Cálculo da força de tração e do descarte de calor para o ambiente.**" + "\n" + r"Com velocidade constante $v = 14{,}0 \text{ m/s}$, a força mecânica de tração é dada por $P = F \cdot v$:" + "\n" + r"$$F = \frac{P_{\text{útil}}}{v} = \frac{490.000 \text{ W}}{14{,}0 \text{ m/s}} = 35.000 \text{ N} = 35{,}0 \text{ kN}$$" + "\n" + r"A fração de calor não convertida em trabalho mecânico é de $93\%$ ($1 - 0{,}07 = 0{,}93$):" + "\n" + r"$$Q_{\text{rejeitado}} = 0{,}93 \times 25.200 \text{ MJ} = 23.436 \text{ MJ/hora}$$" + "\n" + r"A locomotiva dissipa mais de $23$ gigajoules de calor por hora no ambiente para fornecer modestos $490 \text{ kW}$ de força útil nas ferrovias."
        ),
        (
            "Em um teste comparativo de emissões veiculares entre gasolina pura ($C_8H_{18}$, poder calorífico de $44{,}0 \\text{ MJ/kg}$, densidade de $0{,}75 \\text{ kg/L}$) e etanol hidratado ($C_2H_5OH$, poder calorífico de $27{,}0 \\text{ MJ/kg}$, densidade de $0{,}80 \\text{ kg/L}$), ambos os combustíveis são queimados com combustão estequiométrica completa. Pela estequiometria química, a queima de $1{,}0 \\text{ kg}$ de gasolina fóssil gera cerca de $3{,}09 \\text{ kg de } CO_2$ fóssil líquido. Sabendo que um veículo consome $8{,}0 \\text{ litros de gasolina}$ a cada $100 \\text{ km}$ rodados, calcule a massa total de $CO_2$ fóssil emitida por quilômetro rodado e a massa total de carbono lançada na atmosfera após uma viagem de $1.000 \\text{ km}$:",
            [
                "Emissão de aproximadamente 185,4 gramas de CO2 fóssil por quilômetro e 185,4 kg de CO2 fóssil total nos 1.000 km.",
                "Emissão de 50,0 gramas de CO2 por quilômetro e 50,0 kg no total.",
                "Emissão de 500,0 gramas de CO2 por quilômetro e 500,0 kg no total.",
                "Emissão de 10,0 gramas de CO2 por quilômetro e 10,0 kg no total.",
                "Emissão nula, pois a combustão completa não emite dióxido de carbono."
            ],
            "A",
            r"**Etapa 1: Determinação da massa de combustível consumida por quilômetro.**" + "\n" + r"Consumo volumétrico: $8{,}0 \text{ litros a cada } 100 \text{ km} \implies 0{,}080 \text{ L/km}$." + "\n" + r"Massa de gasolina por quilômetro (densidade $\rho = 0{,}75 \text{ kg/L}$):" + "\n" + r"$$m_{\text{comb/km}} = 0{,}080 \text{ L/km} \times 0{,}75 \text{ kg/L} = 0{,}060 \text{ kg/km} = 60{,}0 \text{ gramas de gasolina por km}$$",
            r"**Etapa 2: Cálculo das emissões de dióxido de carbono por km e na viagem.**" + "\n" + r"Como cada $1{,}0 \text{ kg}$ de gasolina gera $3{,}09 \text{ kg de } CO_2$:" + "\n" + r"$$m_{CO_2\text{/km}} = 0{,}060 \text{ kg/km} \times 3{,}09 \text{ kg } CO_2\text{/kg} = 0{,}1854 \text{ kg } CO_2\text{/km} = 185{,}4 \text{ g de } CO_2\text{/km}$$" + "\n" + r"Em uma viagem rodoviária de $1.000 \text{ km}$:" + "\n" + r"$$M_{\text{total } CO_2} = 0{,}1854 \text{ kg/km} \times 1.000 \text{ km} = 185{,}4 \text{ kg de } CO_2 \text{ fóssil}$$" + "\n" + r"Esse cálculo revela o impacto cumulativo do transporte rodoviário individual movido a derivados de petróleo, onde um único carro adiciona centenas de quilos de gases de efeito estufa ao ar a cada longa viagem."
        ),
        (
            "Em um automóvel elétrico moderno equipado com bateria de íon de lítio de $60{,}0 \\text{ kWh}$ úteis e motor elétrico com rendimento global de $\\eta_e = 90\\%$ na transmissão, o veículo consome $15{,}0 \\text{ kWh de eletricidade a cada } 100 \\text{ km}$ percorridos em ciclo misto. Compare a energia necessária para percorrer esses $100 \\text{ km}$ com a energia química bruta de um automóvel a combustão equivalente que consome $7{,}5 \\text{ litros de gasolina}$ ($32{,}0 \\text{ MJ/L}$, com rendimento térmico do motor de $\\eta_c = 25\\%$). Calcule o consumo energético total em Megajoules (MJ) por 100 km de cada veículo e a razão de eficiência entre eles:",
            [
                "Veículo elétrico consome 54,0 MJ a cada 100 km, enquanto o veículo a combustão consome 240,0 MJ (o elétrico gasta cerca de 4,44 vezes menos energia bruta que o a combustão).",
                "Veículo elétrico consome 200,0 MJ e o veículo a combustão consome 100,0 MJ.",
                "Ambos consomem exatamente 150,0 MJ a cada 100 km rodados.",
                "Veículo elétrico consome 10,0 MJ e o veículo a combustão consome 500,0 MJ.",
                "Veículo elétrico consome 80,0 MJ e o veículo a combustão consome 90,0 MJ."
            ],
            "A",
            r"**Etapa 1: Determinação do consumo energético bruto do veículo elétrico.**" + "\n" + r"O carro elétrico gasta $15{,}0 \text{ kWh a cada } 100 \text{ km}$." + "\n" + r"Como $1 \text{ kWh} = 3{,}6 \times 10^6 \text{ Joules} = 3{,}6 \text{ MJ}$:" + "\n" + r"$$E_{\text{elétrico}} = 15{,}0 \times 3{,}6 \text{ MJ} = 54{,}0 \text{ MJ a cada } 100 \text{ km}$$" + "\n" + r"Energia mecânica útil entregue às rodas ($\eta_e = 90\%$): $W = 54{,}0 \times 0{,}90 = 48{,}6 \text{ MJ}$.",
            r"**Etapa 2: Determinação do consumo energético bruto do veículo a combustão e comparação.**" + "\n" + r"O carro a combustão consome $7{,}5 \text{ litros de gasolina}$ com $32{,}0 \text{ MJ/L}$:" + "\n" + r"$$E_{\text{combustão}} = 7{,}5 \text{ L} \times 32{,}0 \text{ MJ/L} = 240{,}0 \text{ MJ a cada } 100 \text{ km}$$" + "\n" + r"Energia mecânica útil entregue às rodas ($\eta_c = 25\%$): $W = 240{,}0 \times 0{,}25 = 60{,}0 \text{ MJ}$ (um valor similar de trabalho mecânico útil de deslocamento)." + "\n" + r"Razão de consumo de energia bruta necessária:" + "\n" + r"$$\text{Razão} = \frac{E_{\text{combustão}}}{E_{\text{elétrico}}} = \frac{240{,}0 \text{ MJ}}{54{,}0 \text{ MJ}} \approx 4{,}44$$" + "\n" + r"O veículo elétrico é quase quatro vezes e meia mais eficiente no uso de energia primária do que o motor térmico, eliminando o colossal desperdício de calor que caracteriza os ciclos termodinâmicos convencionais."
        ),
        (
            "Em uma usina de cogeração a biomassa de cana-de-açúcar, uma caldeira de alta pressão queima $100 \\text{ toneladas de bagaço úmido por hora}$ ($PC = 9{,}0 \\text{ MJ/kg} = 9.000 \\text{ kJ/kg}$). O calor da combustão gera vapor superaquecido a $500^\\circ\\text{C}$ e alimenta uma turbina a vapor geradora que converte $22\\%$ da energia térmica em eletricidade útil exportada para a rede pública. Os gases de escape e o vapor de escape da turbina são aproveitados no processo industrial de destilação de etanol, recuperando outros $48\\%$ da energia térmica original. Calcule a potência elétrica bruta gerada em Megawatts (MW) e a eficiência térmica global de cogeração da planta sucroalcooleira:",
            [
                "Potência elétrica de 55,0 MW e Eficiência global de cogeração de 70,0%.",
                "Potência elétrica de 10,0 MW e Eficiência global de cogeração de 22,0%.",
                "Potência elétrica de 100,0 MW e Eficiência global de cogeração de 100,0%.",
                "Potência elétrica de 35,0 MW e Eficiência global de cogeração de 48,0%.",
                "Potência elétrica de 75,0 MW e Eficiência global de cogeração de 90,0%."
            ],
            "A",
            r"**Etapa 1: Determinação da taxa total de potência térmica de entrada da queima do bagaço.**" + "\n" + r"Massa de bagaço por hora: $100 \text{ toneladas} = 100.000 \text{ kg/h}$." + "\n" + r"Energia liberada por hora:" + "\n" + r"$$Q_{\text{quente}} = 100.000 \text{ kg} \times 9{,}0 \text{ MJ/kg} = 900.000 \text{ MJ/h} = 9{,}0 \times 10^{11} \text{ Joules por hora}$$" + "\n" + r"Potência térmica média contínua em $3.600 \text{ segundos}$:" + "\n" + r"$$P_{\text{térmica}} = \frac{9{,}0 \times 10^{11} \text{ J}}{3.600 \text{ s}} = 250.000.000 \text{ Watts} = 250 \text{ MW}$$",
            r"**Etapa 2: Cálculo da potência elétrica e da eficiência global de cogeração.**" + "\n" + r"Potência elétrica útil gerada na turbina ($\eta_e = 22\%$):" + "\n" + r"$$P_{\text{elétrica}} = 0{,}22 \times 250 \text{ MW} = 55{,}0 \text{ MW}$$" + "\n" + r"Aproveitamento térmico no processo industrial de destilação: $48\%$ ($0{,}48 \times 250 = 120 \text{ MW}$)." + "\n" + r"A eficiência energética global de primeiro princípio da planta de cogeração é a soma dos aproveitamentos úteis:" + "\n" + r"$$\eta_{\text{cogeração}} = \eta_{\text{elétrica}} + \eta_{\text{térmica}} = 22\% + 48\% = 70{,}0\%$$" + "\n" + r"O sistema de cogeração atinge $70\%$ de aproveitamento útil da biomassa, transformando resíduo agrícola em eletricidade limpa para mais de 200 mil residências."
        ),
        (
            "Em uma fundição de motores automotivos durante a Segunda Revolução Industrial, uma fornalha a óleo pesado opera com queima incompleta contínua devido à má regulagem do ar forçado, emitindo monóxido de carbono ($CO$) a uma concentração volumétrica perigosa de $800 \\text{ ppm}$ ($800 \\text{ partes por milhão}$, equivalente a cerca de $0{,}92 \\text{ g/m}^3$) no galpão sem ventilação de $5.000 \\text{ m}^3$ de volume. Analise a fisiopatologia toxicológica do monóxido de carbono no sangue dos operários e determine por que a hemoglobina possui afinidade mais de 200 vezes superior pelo $CO$ do que pelo gás oxigênio ($O_2$):",
            [
                "O monóxido de carbono liga-se covalentemente com altíssima afinidade ao átomo de ferro Fe²⁺ da hemoglobina formando carboxiemoglobina estável, bloqueando o transporte de O2 e impedindo a respiração mitocondrial celular, provocando anóxia tecidual rápida e inconsciência em menos de 1 hora.",
                "O monóxido de carbono destrói os pulmões congelando os brônquios por reação endotérmica.",
                "O gás reage com a pele dos operários transformando a derme em carvão mineral sólido.",
                "A hemoglobina converte o monóxido de carbono em oxigênio puro acelerando a circulação sanguínea.",
                "O monóxido de carbono atua como estimulante do sistema nervoso central aumentando a produtividade fabril."
            ],
            "A",
            r"**Etapa 1: Mecanismo de ligação molecular da carboxiemoglobina (HbCO).**" + "\n" + r"A molécula de monóxido de carbono ($CO$) possui estrutura eletrônica e geometria linear que estabelece ligação química de retrodoação eletrônica extremamente estável com o cátion $Fe^{2+}$ do grupo heme da hemoglobina." + "\n" + r"A afinidade de ligação da hemoglobina pelo $CO$ é cerca de $200$ a $250$ vezes maior do que pelo gás oxigênio ($O_2$), competindo desigualmente pelos sítios ativos proteicos.",
            r"**Etapa 2: Efeito alostérico e asfixia celular por anóxia tecidual.**" + "\n" + r"Além de ocupar os sítios de transporte, a ligação de uma única molécula de $CO$ ao tetrâmero de hemoglobina altera alostericamente sua conformação espacial, deslocando a curva de dissociação do oxigênio para a esquerda (efeito Haldane desfavorável)." + "\n" + r"Isso impede que as moléculas de $O_2$ remanescentes se desprendam nos capilares teciduais. Privadas de oxigênio para a cadeia respiratória da fosforilação oxidativa mitocondrial, as células do cérebro e coração sofrem colapso energético súbito, levando à sonolência, coma e morte por intoxicação letal."
        ),
        (
            "Em um estudo de síntese de hidrogênio verde por eletrólise de água para abastecer frotas de ônibus urbanos, a reação termodinâmica teórica de decomposição da água requer uma energia mínima de $286 \\text{ kJ por mol de } H_2$ produzido ($H_2O \\rightarrow H_2 + 1/2 O_2$, com massa molar do $H_2 = 2{,}016 \\text{ g/mol}$, correspondendo a um poder calorífico superior de cerca de $142 \\text{ MJ/kg}$). Sabendo que um eletrolisador industrial do tipo PEM opera com eficiência energética real de $70\\%$ consumindo $50{,}0 \\text{ kWh de eletricidade}$ para produzir $1{,}0 \\text{ kg de } H_2$, calcule a quantidade de energia elétrica necessária para abastecer uma frota de 20 ônibus que consome diariamente $600 \\text{ kg de } H_2$ verde e a massa de água desmineralizada pura necessária por dia:",
            [
                "Consumo elétrico diário de 30.000 kWh (30 MWh/dia) e Consumo mínimo de 5.400 kg de água pura por dia (cerca de 5.400 litros de água).",
                "Consumo de 1.000 kWh e Consumo de 100 litros de água.",
                "Consumo de 100.000 kWh e Consumo de 50.000 litros de água.",
                "Consumo de 5.000 kWh e Consumo de 1.200 litros de água.",
                "Consumo de 500 kWh e Consumo de 600 litros de água."
            ],
            "A",
            r"**Etapa 1: Cálculo da energia elétrica diária requerida para eletrólise.**" + "\n" + r"A demanda diária da frota é de $M_{H_2} = 600 \text{ kg de } H_2\text{/dia}$." + "\n" + r"Como cada quilograma de $H_2$ exige $50{,}0 \text{ kWh}$ de eletricidade renovável no eletrolisador PEM:" + "\n" + r"$$E_{\text{elétrica}} = 600 \text{ kg/dia} \times 50{,}0 \text{ kWh/kg} = 30.000 \text{ kWh/dia} = 30{,}0 \text{ MWh/dia}$$",
            r"**Etapa 2: Determinação estequiométrica da massa de água consumida.**" + "\n" + r"Pela equação da eletrólise: $2H_2O (36\text{ g}) \rightarrow 2H_2 (4\text{ g}) + O_2 (32\text{ g})$." + "\n" + r"A razão de massa é de $36 / 4 = 9{,}0 \text{ kg de água}$ para cada $1{,}0 \text{ kg de } H_2$ gerado." + "\n" + r"Massa diária de água pura consumida pela planta:" + "\n" + r"$$M_{\text{água}} = 600 \text{ kg } H_2 \times 9{,}0 \text{ kg } H_2O\text{/kg } H_2 = 5.400 \text{ kg de água por dia}$$" + "\n" + r"A frota opera com zero emissão de poluentes urbanos, consumindo cerca de $5{,}4 \text{ m}^3$ de água pura e $30 \text{ MWh}$ de geração solar/eólica por dia."
        ),
        (
            "Em uma siderúrgica moderna em transição para aço verde, a redução do minério de ferro ($Fe_2O_3$, hematita) tradicionalmente realizada em alto-forno a coque de carvão mineral ($Fe_2O_3 + 3CO \\rightarrow 2Fe + 3CO_2$, que emite cerca de $1{,}8 \\text{ tonelada de } CO_2$ por tonelada de ferro-gusa) é substituída pelo processo DRI (Direct Reduced Iron) alimentado por hidrogênio verde ($Fe_2O_3 + 3H_2 \\rightarrow 2Fe + 3H_2O$). Sabendo que a siderúrgica produz $1.000.000 \\text{ de toneladas de ferro por ano}$, calcule a quantidade de emissões de $CO_2$ fóssil evitadas por ano e o volume anual de vapor d'água puro emitido em seu lugar:",
            [
                "Evita 1.800.000 toneladas de CO2 fóssil por ano (1,8 milhão de toneladas) e emite cerca de 483.500 toneladas de água por ano.",
                "Evita 100.000 toneladas de CO2 e emite 50.000 toneladas de água.",
                "Evita 500.000 toneladas de CO2 e emite 10.000 toneladas de água.",
                "Evita 50.000 toneladas de CO2 e emite 1.000 toneladas de água.",
                "Não evita nenhuma emissão de CO2, pois o hidrogênio gera mais gás carbônico que o carvão."
            ],
            "A",
            r"**Etapa 1: Cálculo da redução total de emissões de dióxido de carbono fóssil.**" + "\n" + r"Na rota convencional a coque, o fator de emissão é de $1{,}8 \text{ t } CO_2\text{ por tonelada de ferro}$." + "\n" + r"Para uma produção anual de $1.000.000 \text{ toneladas de ferro}$:" + "\n" + r"$$\text{Emissões evitadas} = 1.000.000 \text{ t Fe} \times 1{,}8 \text{ t } CO_2\text{/t Fe} = 1.800.000 \text{ toneladas de } CO_2\text{ por ano}$$",
            r"**Etapa 2: Determinação da massa de vapor d'água produzida na reação com hidrogênio.**" + "\n" + r"Pela reação: $Fe_2O_3 + 3H_2 \rightarrow 2Fe + 3H_2O$." + "\n" + r"Massa molar do ferro: $Fe \approx 55{,}85 \text{ g/mol}$; logo, $2 \text{ mols Fe} = 111{,}7 \text{ g}$." + "\n" + r"Massa molar da água: $H_2O \approx 18{,}015 \text{ g/mol}$; logo, $3 \text{ mols } H_2O = 54{,}05 \text{ g}$." + "\n" + r"Razão estequiométrica: $54{,}05 / 111{,}7 \approx 0{,}4838 \text{ t de } H_2O\text{ por tonelada de ferro}$." + "\n" + r"Massa anual de vapor d'água puro e inofensivo emitido:" + "\n" + r"$$M_{\text{água}} = 1.000.000 \text{ t} \times 0{,}4838 \approx 483.800 \text{ toneladas de vapor d'água por ano}$$" + "\n" + r"A rota de aço verde a hidrogênio elimina quase $2$ milhões de toneladas de gases estufa por usina, revolucionando uma das indústrias mais difíceis de descarbonizar."
        ),
        (
            "Em uma análise de emissões de material particulado fino ($PM_{2{,}5}$) e óxidos de nitrogênio ($NO_x$) em uma metrópole com frota de $500.000 \\text{ automóveis a combustão}$, cada veículo roda em média $12.000 \\text{ km por ano}$ emitindo $0{,}020 \\text{ g de } PM_{2{,}5}\\text{/km}$ e $0{,}30 \\text{ g de } NO_x\\text{/km}$. Calcule a tonelagem total anual de partículas finas inaláveis e gases tóxicos precursores de ozônio troposférico lançados na bacia aérea urbana por essa frota:",
            [
                "Lançamento de 120 toneladas de PM2,5 e 1.800 toneladas de NOx na atmosfera urbana por ano.",
                "Lançamento de 10 toneladas de PM2,5 e 50 toneladas de NOx por ano.",
                "Lançamento de 500 toneladas de PM2,5 e 5.000 toneladas de NOx por ano.",
                "Lançamento de 1 tonelada de PM2,5 e 10 toneladas de NOx por ano.",
                "Lançamento nulo, pois catalisadores modernos retêm 100% de qualquer resíduo."
            ],
            "A",
            r"**Etapa 1: Cálculo da quilometragem total percorrida pela frota urbana por ano.**" + "\n" + r"Quilometragem acumulada da frota de $500.000$ carros:" + "\n" + r"$$D_{\text{total}} = 500.000 \text{ veículos} \times 12.000 \text{ km/ano} = 6{,}0 \times 10^9 \text{ km rodados por ano}$$",
            r"**Etapa 2: Determinação da massa total de poluentes em toneladas.**" + "\n" + r"Massa de material particulado fino $PM_{2.5}$:" + "\n" + r"$$M_{PM} = (6{,}0 \times 10^9 \text{ km}) \times (0{,}020 \times 10^{-6} \text{ t/km}) = 120 \text{ toneladas de } PM_{2.5}\text{/ano}$$" + "\n" + r"Massa de óxidos de nitrogênio $NO_x$:" + "\n" + r"$$M_{NO_x} = (6{,}0 \times 10^9 \text{ km}) \times (0{,}30 \times 10^{-6} \text{ t/km}) = 1.800 \text{ toneladas de } NO_x\text{/ano}$$" + "\n" + r"A frota urbana descarrega quase duas mil toneladas de substâncias nocivas diretamente nas vias públicas, agravando quadros de pneumonia e crises de asma na população."
        ),
        (
            "Um navio cargueiro porta-contêineres intercontinental de grande porte consome $120 \\text{ toneladas de óleo combustível pesado (bunker fuel)}$ por dia de navegação em velocidade de cruzeiro ($PC = 40{,}0 \\text{ MJ/kg}$). O óleo pesado contém uma concentração mássica de enxofre de $3{,}0\\%$ ($S = 0{,}030$). Sabendo que a reação de combustão oxida todo o enxofre a dióxido de enxofre ($S + O_2 \\rightarrow SO_2$, massas molares: $S = 32 \\text{ g/mol}$, $SO_2 = 64 \\text{ g/mol}$), calcule a massa de enxofre puro consumida e a massa de gás $SO_2$ emitida pelo navio na atmosfera marinha em uma travessia oceânica de 20 dias:",
            [
                "Queima de 72 toneladas de enxofre e Emissão de 144 toneladas de gás dióxido de enxofre (SO2) durante a viagem de 20 dias.",
                "Queima de 10 toneladas de enxofre e Emissão de 20 toneladas de SO2.",
                "Queima de 100 toneladas de enxofre e Emissão de 100 toneladas de SO2.",
                "Queima de 5 toneladas de enxofre e Emissão de 10 toneladas de SO2.",
                "Queima de 1 tonelada de enxofre e Emissão de 2 toneladas de SO2."
            ],
            "A",
            r"**Etapa 1: Determinação da massa total de combustível e de enxofre consumida em 20 dias.**" + "\n" + r"Consumo total de bunker fuel em 20 dias:" + "\n" + r"$$M_{\text{comb}} = 120 \text{ t/dia} \times 20 \text{ dias} = 2.400 \text{ toneladas de óleo pesado}$$" + "\n" + r"Com teor de enxofre de $3{,}0\%$ ($0{,}030$):" + "\n" + r"$$M_{\text{enxofre}} = 2.400 \text{ t} \times 0{,}030 = 72 \text{ toneladas de enxofre puro}$$",
            r"**Etapa 2: Cálculo estequiométrico das emissões de dióxido de enxofre ($SO_2$).**" + "\n" + r"A reação $S (32\text{ g}) + O_2 (32\text{ g}) \rightarrow SO_2 (64\text{ g})$ dobra a massa do enxofre oxidado:" + "\n" + r"$$\text{Razão} = \frac{64}{32} = 2{,}0 \text{ toneladas de } SO_2 \text{ por tonelada de enxofre}$$" + "\n" + r"Massa total de $SO_2$ lançada na atmosfera oceânica:" + "\n" + r"$$M_{SO_2} = 72 \text{ t} \times 2{,}0 = 144 \text{ toneladas de } SO_2$$" + "\n" + r"Uma única embarcação emite mais de uma centena de toneladas de gases precursores de chuva ácida, justificando a imposição de regras internacionais rigorosas da IMO para combustíveis de baixo enxofre e lavadores de gases marítimos."
        ),
        (
            "Em uma análise de ciclo de vida completo (Well-to-Wheel ou 'do poço à roda') de um ônibus urbano operando em São Paulo, compare duas opções: 1) ônibus a diesel fóssil padrão B12 consumindo $45 \\text{ litros a cada } 100 \\text{ km}$; 2) ônibus 100% elétrico a bateria recarregado pela matriz elétrica brasileira (predominantemente hidrelétrica, eólica e solar com emissão de apenas $0{,}060 \\text{ kg de } CO_2\\text{/kWh}$) consumindo $120 \\text{ kWh a cada } 100 \\text{ km}$. Se o diesel fóssil emite cerca de $2{,}65 \\text{ kg de } CO_2\\text{/L}$ direto mais $0{,}55 \\text{ kg } CO_2\\text{/L}$ no refino/transporte (total $3{,}20 \\text{ kg } CO_2\\text{/L}$), determine a redução percentual nas emissões de gases de efeito estufa por quilômetro proporcionada pela eletrificação:",
            [
                "O ônibus elétrico emite apenas 0,072 kg de CO2/km contra 1,44 kg de CO2/km do ônibus a diesel, alcançando uma redução de 95% nas emissões de gases de efeito estufa.",
                "O ônibus elétrico reduz apenas 10% das emissões.",
                "O ônibus a diesel emite menos carbono que o elétrico na matriz nacional.",
                "Ambos apresentam emissões exatamente idênticas de 1,00 kg de CO2 por quilômetro.",
                "A redução obtida é de cerca de 25% a 30%."
            ],
            "A",
            r"**Etapa 1: Cálculo das emissões 'do poço à roda' do ônibus a diesel fóssil.**" + "\n" + r"Consumo de diesel: $45 \text{ L a cada } 100 \text{ km} = 0{,}45 \text{ L/km}$." + "\n" + r"Fator de emissão completo: $3{,}20 \text{ kg } CO_2\text{ por litro}$." + "\n" + r"Emissão por quilômetro rodado:" + "\n" + r"$$E_{\text{diesel}} = 0{,}45 \text{ L/km} \times 3{,}20 \text{ kg/L} = 1{,}44 \text{ kg de } CO_2\text{/km}$$",
            r"**Etapa 2: Cálculo das emissões do ônibus elétrico e da redução percentual obtida.**" + "\n" + r"Consumo de eletricidade: $120 \text{ kWh a cada } 100 \text{ km} = 1{,}20 \text{ kWh/km}$." + "\n" + r"Fator de emissão da rede elétrica limpa brasileira: $0{,}060 \text{ kg } CO_2\text{/kWh}$." + "\n" + r"Emissão indireta por quilômetro rodado:" + "\n" + r"$$E_{\text{elétrico}} = 1{,}20 \text{ kWh/km} \times 0{,}060 \text{ kg/kWh} = 0{,}072 \text{ kg de } CO_2\text{/km}$$" + "\n" + r"Redução percentual nas emissões:" + "\n" + r"$$\text{Redução} = \frac{1{,}44 - 0{,}072}{1{,}44} \times 100\% = \frac{1{,}368}{1{,}44} \times 100\% = 95{,}0\%$$" + "\n" + r"A eletrificação do transporte público com matriz renovável derruba as emissões de carbono em $95\%$, despoluindo as metrópoles e combatendo o colapso climático."
        ),
        (
            "Em um biodigestor anaeróbio termofílico instalado em uma granja de suínos com $10.000 \\text{ animais}$, os dejetos líquidos produzem diariamente $2.400 \\text{ m}^3 \\text{ de biogás}$ bruto com composição molar de $65\\%$ de gás metano ($CH_4$) e $35\\%$ de gás carbônico ($CO_2$). O poder calorífico inferior do metano puro é $PC = 36{,}0 \\text{ MJ/m}^3$. O biogás alimenta um motogerador de ciclo Otto a gás com rendimento elétrico de $\\eta_e = 35\\%$. Calcule o volume diário de metano puro gerado, a energia elétrica útil gerada diariamente em quilowatts-hora (kWh/dia) e a potência elétrica média do gerador em operação contínua:",
            [
                "Volume de 1.560 m³ de metano puro por dia, Geração elétrica de aproximadamente 5.460 kWh/dia e Potência contínua de aproximadamente 227,5 kW.",
                "Volume de 500 m³ de metano, Geração de 1.000 kWh/dia e Potência de 50 kW.",
                "Volume de 2.400 m³ de metano, Geração de 20.000 kWh/dia e Potência de 1.000 kW.",
                "Volume de 100 m³ de metano, Geração de 500 kWh/dia e Potência de 20 kW.",
                "Volume de 1.000 m³ de metano, Geração de 3.000 kWh/dia e Potência de 125 kW."
            ],
            "A",
            r"**Etapa 1: Determinação do volume de metano e da energia térmica total disponível.**" + "\n" + r"Volume de metano puro no biogás ($65\%$ de $2.400 \text{ m}^3$):" + "\n" + r"$$V_{CH_4} = 0{,}65 \times 2.400 \text{ m}^3 = 1.560 \text{ m}^3 \text{ de } CH_4\text{/dia}$$" + "\n" + r"Energia térmica diária liberada na combustão do metano:" + "\n" + r"$$Q = 1.560 \text{ m}^3 \times 36{,}0 \text{ MJ/m}^3 = 56.160 \text{ MJ/dia} = 56.160.000 \text{ kJ/dia}$$",
            r"**Etapa 2: Cálculo da energia elétrica e potência contínua do motogerador.**" + "\n" + r"Como $1 \text{ kWh} = 3{,}6 \text{ MJ}$, a energia térmica equivale a $56.160 / 3{,}6 = 15.600 \text{ kWh térmicos/dia}$." + "\n" + r"Com rendimento elétrico do motogerador de $\eta_e = 35\%$ ($0{,}35$):" + "\n" + r"$$E_{\text{elétrica}} = 0{,}35 \times 15.600 \text{ kWh/dia} = 5.460 \text{ kWh elétricos por dia}$$" + "\n" + r"Potência média do gerador operando 24 horas por dia:" + "\n" + r"$$P = \frac{5.460 \text{ kWh}}{24 \text{ h}} = 227{,}5 \text{ kW}$$" + "\n" + r"O biodigestor converte um resíduo poluidor com risco biológico em eletricidade contínua suficiente para abastecer centenas de propriedades rurais."
        ),
        (
            "Em uma refinaria de petróleo que processa petróleo pesado do pré-sal brasileiro, uma unidade de craqueamento catalítico fluido (FCC) quebra frações pesadas de gasóleo de vácuo em cadeias menores para maximizar a produção de gasolina e gás liquefeito de petróleo (GLP). A reação ocorre a $520^\\circ\\text{C}$ na presença de zeólitas sintéticas microporosas. Analise a química do refino de petróleo e explique por que a quebra de ligações carbono-carbono requer catalisadores ácidos para direcionar a seletividade e reduzir a energia de ativação:",
            [
                "Os catalisadores de zeólita possuem sítios ácidos de Brønsted que protonam as olefinas gerando carbocátions instáveis, que sofrem cisão beta formando hidrocarbonetos menores de alto índice de octanagem a temperaturas viáveis sem coqueificação excessiva.",
                "O catalisador atua resfriando o petróleo a -50°C para congelar o carbono desnecessário.",
                "A zeólita destrói átomos de hidrogênio transformando o óleo bruto em água mineral límpida.",
                "O craqueamento catalítico ocorre sem absorção ou liberação de nenhuma forma de energia térmica.",
                "O processo utiliza magnetismo estático para atrair as moléculas de gasolina para fora do óleo."
            ],
            "A",
            r"**Etapa 1: Mecanismo de geração de carbocátions em sítios ácidos de zeólitas.**" + "\n" + r"As frações pesadas do petróleo possuem cadeias hidrocarbônicas longas ($C_{20}$ a $C_{50}$) com alto ponto de ebulição e baixa volatilidade." + "\n" + r"As zeólitas fornecem sítios ácidos que doam prótons para as moléculas, formando carbocátions altamente reativos que sofrem rearranjos moleculares e isomerização.",
            r"**Etapa 2: Cisão beta e aumento do índice de octanagem da gasolina.**" + "\n" + r"Os carbocátions sofrem ruptura de ligações $C-C$ adjacentes (cisão beta), fracionando moléculas gigantes em fragmentos médios ramificados e aromáticos da faixa da gasolina ($C_5$ a $C_{12}$) e GLP ($C_3-C_4$)." + "\n" + r"O catalisador diminui drasticamente a energia de ativação térmica e direciona a reação para combustíveis de alto valor agregado e alta resistência à detonação precoce."
        ),
        (
            "Em uma análise microeconômica e ambiental de transição de frota de táxis urbanos em uma metrópole, compare dois modelos ao longo de 5 anos e $250.000 \\text{ km}$ rodados: 1) Táxi a gasolina convencional (consumo de 10 km/litro, gasolina custando 5,80 reais por litro, manutenção de 0,20 reais/km); 2) Táxi 100% elétrico (consumo de 6 km/kWh, eletricidade custando 0,80 reais por kWh, manutenção de 0,08 reais/km). Calcule o custo operacional total de combustível e manutenção de cada veículo ao final dos 250.000 km e a economia líquida gerada pelo modelo elétrico em reais:",
            [
                "Táxi a gasolina com custo operacional de 195.000 reais, Táxi elétrico com 53.333 reais, gerando uma economia operacional líquida de aproximadamente 141.667 reais para o motorista.",
                "Táxi a gasolina com 100.000 reais e Táxi elétrico com 90.000 reais, economizando 10.000 reais.",
                "Táxi a gasolina com 500.000 reais e Táxi elétrico com 250.000 reais, economizando 250.000 reais.",
                "Táxi a gasolina com 50.000 reais e Táxi elétrico com 45.000 reais, economizando 5.000 reais.",
                "Ambos os modelos apresentam custos operacionais idênticos de 150.000 reais."
            ],
            "A",
            r"**Etapa 1: Cálculo do custo operacional do táxi a gasolina.**" + "\n" + r"Litros de gasolina consumidos em $250.000 \text{ km}$: $250.000 / 10 = 25.000 \text{ litros}$." + "\n" + r"Gasto com combustível a 5,80 reais por litro: $25.000 \times 5{,}80 = 145.000 \text{ reais}$." + "\n" + r"Gasto com manutenção a 0,20 reais por km: $250.000 \times 0{,}20 = 50.000 \text{ reais}$." + "\n" + r"Custo operacional total da gasolina: $145.000 + 50.000 = 195.000 \text{ reais}$.",
            r"**Etapa 2: Cálculo do custo operacional do táxi elétrico e da economia líquida.**" + "\n" + r"Eletricidade consumida: $250.000 / 6 \approx 41.666{,}67 \text{ kWh}$." + "\n" + r"Gasto com recarga a 0,80 reais por kWh: $41.666{,}67 \times 0{,}80 \approx 33.333{,}33 \text{ reais}$." + "\n" + r"Gasto com manutenção a 0,08 reais por km: $250.000 \times 0{,}08 = 20.000 \text{ reais}$." + "\n" + r"Custo operacional total do elétrico: $33.333{,}33 + 20.000 = 53.333{,}33 \text{ reais}$." + "\n" + r"Economia líquida acumulada em 5 anos:" + "\n" + r"$$\text{Economia} = 195.000 - 53.333{,}33 \approx 141.666{,}67 \text{ reais} \approx 141.667 \text{ reais}$$" + "\n" + r"A expressiva economia de mais de $140.000 \text{ reais}$ compensa com folga o investimento inicial superior do veículo elétrico, tornando-o altamente vantajoso para frotas de alta quilometragem."
        ),
        (
            "Em um motor flex fuel operando no ciclo Otto, a central eletrônica de injeção ajusta a taxa de avanço de ignição de acordo com o combustível detectado. Se o motor é abastecido com etanol hidratado (índice de octanagem RON 110) em vez de gasolina comum (índice de octanagem RON 92), a central pode adiantar o ponto de ignição em vários graus antes do Ponto Morto Superior (PMS) sem ocorrência de detonação espontânea ('batida de pino'). Por qual razão físico-química o etanol permite esse avanço de faísca e qual o efeito sobre o rendimento termodinâmico do motor?",
            [
                "A alta octanagem do etanol e seu elevado calor latente de vaporização resfriam a mistura admitida e retardam a cinética de pré-ignição, permitindo que o pico de pressão da combustão ocorra no ângulo ótimo do virabrequim, aumentando o torque e o rendimento mecânico.",
                "O etanol impede a faísca da vela de queimar o combustível, forçando a compressão a frio.",
                "A gasolina explode mais lentamente que o etanol devido à presença de água destilada.",
                "O adiantamento de faísca com etanol resfria o escapamento até o zero absoluto.",
                "A octanagem mede a quantidade de chumbo tóxico dissolvido no combustível automotivo."
            ],
            "A",
            r"**Etapa 1: Propriedades antidetonantes e calor latente do etanol.**" + "\n" + r"O etanol possui índice de octanagem muito superior à gasolina (RON 110 vs RON 92) e calor de vaporização quatro vezes maior ($L_v \approx 900 \text{ kJ/kg}$ vs $~250 \text{ kJ/kg}$)." + "\n" + r"Ao evaporar no coletor ou cilindro, o etanol reduz a temperatura da carga fresca de ar, inibindo a formação de radicais livres precursores da autoignição espontânea descontrolada.",
            r"**Etapa 2: Otimização do ângulo de queima e ganho de rendimento mecânico.**" + "\n" + r"Sem risco de detonação precoce, a ECU adianta a faísca para que o pico de pressão dos gases ocorra exatamente entre $12^\circ$ e $15^\circ$ após o Ponto Morto Superior." + "\n" + r"Essa sincronização ótima maximiza o braço de alavanca sobre a biela no virabrequim, convertendo uma fração maior de energia térmica em trabalho mecânico e aumentando o torque do motor."
        ),
        (
            "Em uma usina termelétrica a gás natural de ciclo combinado (CCGT), uma turbina a gás (ciclo Brayton) opera com temperatura de entrada dos gases de $T_{q1} = 1.673\\text{ K}$ ($1.400^\\circ\\text{C}$) e descarrega gases de escape a $T_{f1} = 873\\text{ K}$ ($600^\\circ\\text{C}$) com potência de $400 \\text{ MW}$ e rendimento de $\\eta_1 = 40\\%$. Esses gases de escape aquecem uma caldeira de recuperação de calor que aciona uma turbina a vapor (ciclo Rankine) operando entre $T_{q2} = 823\\text{ K}$ ($550^\\circ\\text{C}$) e condensador a $T_{f2} = 300\\text{ K}$ ($27^\\circ\\text{C}$), com rendimento de $\\eta_2 = 35\\%$. Calcule a potência elétrica adicional gerada pela turbina a vapor aproveitando o calor residual da primeira turbina e o rendimento global combinado da usina:",
            [
                "Potência adicional de 210 MW e Rendimento global combinado de 61,0%.",
                "Potência adicional de 100 MW e Rendimento global combinado de 50,0%.",
                "Potência adicional de 400 MW e Rendimento global combinado de 80,0%.",
                "Potência adicional de 50 MW e Rendimento global combinado de 45,0%.",
                "Potência adicional de 300 MW e Rendimento global combinado de 70,0%."
            ],
            "A",
            r"**Etapa 1: Determinação do calor residual disponível nos gases da turbina a gás.**" + "\n" + r"A turbina a gás gera $P_1 = 400 \text{ MW}$ com rendimento $\eta_1 = 0{,}40$." + "\n" + r"Potência térmica total fornecida pelo combustível gás natural:" + "\n" + r"$$Q_{\text{combustível}} = \frac{P_1}{\eta_1} = \frac{400 \text{ MW}}{0{,}40} = 1.000 \text{ MW}$$" + "\n" + r"Calor residual descarregado nos gases de escape a $600^\circ\text{C}$:" + "\n" + r"$$Q_{\text{residual}} = Q_{\text{combustível}} - P_1 = 1.000 - 400 = 600 \text{ MW}$$",
            r"**Etapa 2: Cálculo da potência da turbina a vapor e do rendimento combinado.**" + "\n" + r"A turbina a vapor aproveita esse calor residual com rendimento $\eta_2 = 35\%$ ($0{,}35$):" + "\n" + r"$$P_2 = \eta_2 \cdot Q_{\text{residual}} = 0{,}35 \times 600 \text{ MW} = 210 \text{ MW}$$" + "\n" + r"Potência elétrica útil total gerada pela usina combinada:" + "\n" + r"$$P_{\text{total}} = P_1 + P_2 = 400 + 210 = 610 \text{ MW}$$" + "\n" + r"Rendimento térmico global combinado da usina CCGT:" + "\n" + r"$$\eta_{\text{combinado}} = \frac{P_{\text{total}}}{Q_{\text{combustível}}} = \frac{610 \text{ MW}}{1.000 \text{ MW}} = 0{,}610 = 61{,}0\%$$" + "\n" + r"Graças ao ciclo combinado, a eficiência salta de $40\%$ para $61\%$, reduzindo dramaticamente o consumo de gás e as emissões de carbono por megawatt-hora gerado."
        ),
        (
            "Em uma planta de biometano para injeção na rede de gasodutos da Comgás, o biogás bruto de aterro sanitário contém $55\\%$ de metano ($CH_4$), $42\\%$ de dióxido de carbono ($CO_2$), $2\\%$ de nitrogênio ($N_2$) e $1\\%$ de sulfeto de hidrogênio corrosivo ($H_2S$, cerca de $10.000 \\text{ ppm}$). A tecnologia de purificação por adsorção com modulação de pressão (PSA) associada a dessulfurização biológica remove $99\\%$ do $CO_2$ e $99{,}9\\%$ do $H_2S$, elevando a pureza do metano para $98\\%$. Por qual razão técnica a remoção quase total do $H_2S$ e do $CO_2$ é estritamente exigida pelas normas da Agência Nacional do Petróleo (ANP) antes da injeção no gasoduto?",
            [
                "O H2S é altamente corrosivo para tubulações de aço e compressores e gera dióxido de enxofre tóxico na queima, enquanto o CO2 dilui o poder calorífico do gás e aumenta o custo de bombeamento, exigindo conformidade de poder calorífico e segurança operacional.",
                "O gás sulfídrico reage com o oxigênio congelando os dutos subterrâneos.",
                "O dióxido de carbono transforma o gás em combustível líquido explosivo a temperatura ambiente.",
                "A ANP proíbe o uso de metano de aterro por razões exclusivamente estéticas de odor.",
                "O H2S absorve micro-ondas de satélites desativando o sinal de internet nas cidades."
            ],
            "A",
            r"**Etapa 1: Riscos químicos de corrosão e toxicidade do ácido sulfídrico ($H_2S$).**" + "\n" + r"O sulfeto de hidrogênio ($H_2S$) é um gás extremamente corrosivo: em contato com traços de umidade nos tubos de aço, forma ácido sulfídrico e sulfetos de ferro, deflagrando corrosão por pite e fragilização por hidrogênio." + "\n" + r"Além disso, quando queimado nos aparelhos dos consumidores, o $H_2S$ oxida-se em $SO_2$ e $SO_3$, poluentes extremamente nocivos à saúde humana e geradores de chuva ácida.",
            r"**Etapa 2: Diluição térmica do dióxido de carbono e conformidade de queima.**" + "\n" + r"O dióxido de carbono ($CO_2$) é um gás inerte que não queima; sua presença em $42\%$ reduziria o poder calorífico do biogás para menos de $20 \text{ MJ/m}^3$, instabilizando as chamas de queimadores industriais calibrados para gás natural padrão ($> 36 \text{ MJ/m}^3$)." + "\n" + r"A purificação a $98\%$ de $CH_4$ garante poder calorífico idêntico ao gás fóssil e neutralidade química para trânsito seguro em redes de distribuição de alta pressão."
        ),
        (
            "Em um estudo de ecoeficiência de frotas de entrega urbana de última milha (last-mile delivery) em Curitiba, uma empresa de comércio eletrônico substitui 50 furgões a diesel (consumo de 8 km/L, emitindo $330 \\text{ g de } CO_2\\text{/km}$) por 50 furgões elétricos a bateria (consumo de 0,30 kWh/km, emitindo $18 \\text{ g de } CO_2\\text{/km}$ na matriz nacional). Cada furgão percorre $30.000 \\text{ km por ano}$. Calcule a redução anual total nas emissões de gases de efeito estufa da frota em toneladas de $CO_2$ e o volume de óleo diesel economizado a cada ano em litros:",
            [
                "Redução anual de 468 toneladas de CO2 fóssil e Economia de 187.500 litros de óleo diesel por ano.",
                "Redução de 50 toneladas de CO2 e Economia de 10.000 litros de diesel.",
                "Redução de 1.000 toneladas de CO2 e Economia de 500.000 litros de diesel.",
                "Redução de 100 toneladas de CO2 e Economia de 25.000 litros de diesel.",
                "Redução nula de CO2 e Economia de 50.000 litros de diesel."
            ],
            "A",
            r"**Etapa 1: Cálculo do volume total de diesel economizado anualmente.**" + "\n" + r"Quilometragem total da frota de 50 furgões: $50 \times 30.000 \text{ km} = 1.500.000 \text{ km rodados por ano}$." + "\n" + r"Com consumo de $8 \text{ km por litro}$ no furgão a diesel:" + "\n" + r"$$V_{\text{diesel}} = \frac{1.500.000 \text{ km}}{8 \text{ km/L}} = 187.500 \text{ litros de óleo diesel por ano}$$",
            r"**Etapa 2: Determinação da redução nas emissões de dióxido de carbono.**" + "\n" + r"Emissão da frota a diesel original:" + "\n" + r"$$E_{\text{diesel}} = (1.500.000 \text{ km}) \times (0{,}330 \text{ kg } CO_2\text{/km}) = 495.000 \text{ kg } CO_2 = 495 \text{ toneladas de } CO_2\text{/ano}$$" + "\n" + r"Emissão da frota elétrica recarregada na rede:" + "\n" + r"$$E_{\text{elétrica}} = (1.500.000 \text{ km}) \times (0{,}018 \text{ kg } CO_2\text{/km}) = 27.000 \text{ kg } CO_2 = 27 \text{ toneladas de } CO_2\text{/ano}$$" + "\n" + r"Redução anual líquida de emissões de carbono:" + "\n" + r"$$\Delta E = 495 - 27 = 468 \text{ toneladas de } CO_2 \text{ evitadas por ano}$$" + "\n" + r"A conversão de apenas 50 veículos comerciais de entrega poupa quase meio milhão de quilos de $CO_2$ atmosférico e quase duzentos mil litros de combustível fóssil anualmente."
        ),
        (
            "Em uma análise geoestratégica e termodinâmica da Primeira Revolução Industrial na Inglaterra do século XVIII, por que a transição energética da queima de lenha vegetal para a queima de carvão mineral (hulha) foi o divisor de águas que evitou o colapso ecológico das ilhas britânicas e viabilizou a expansão ilimitada da manufatura e metalurgia?",
            [
                "A Inglaterra enfrentava escassez crítica de madeira e desmatamento severo para fundição de ferro; o carvão mineral libertou a economia do teto de produtividade das terras florestais, oferecendo densidade de energia incomparavelmente superior e jazidas fósseis colossais acumuladas por milhões de anos no subsolo.",
                "A lenha inglesa não continha carbono orgânico capaz de queimar na presença de oxigênio.",
                "O carvão mineral emitia vapor de oxigênio puro que limpava a atmosfera das minas de estanho.",
                "As árvores britânicas entraram em extinção biológica instantânea no ano de 1750.",
                "A máquina a vapor de Watt foi projetada exclusivamente para operar com pó de granito derretido."
            ],
            "A",
            r"**Etapa 1: Crise ecológica florestal britânica no início do século XVIII.**" + "\n" + r"A metalurgia tradicional e o aquecimento doméstico na Grã-Bretanha dependiam de carvão vegetal obtido de florestas." + "\n" + r"A taxa de corte superava em muito a regeneração biológica, provocando desmatamento agudo e escalada inflacionária nos preços da lenha, impondo um limite severo ao crescimento populacional e produtivo.",
            r"**Etapa 2: A hulha mineral como acúmulo de energia solar fóssil pré-histórica.**" + "\n" + r"Ao aprender a utilizar o carvão mineral (e coque de hulha) na fundição de ferro e nas máquinas a vapor de Newcomen e Watt, a civilização humana rompeu os limites de biomassa contemporânea." + "\n" + r"A humanidade passou a explorar a energia solar pré-histórica estocada ao longo de centenas de milhões de anos no subsolo, multiplicando a disponibilidade energética e fundando o sistema industrial moderno."
        ),
        (
            "Em um aerogerador moderno de energia eólica offshore de grande porte com potência nominal de $12{,}0 \\text{ MW}$ e diâmetro de rotor de $220 \\text{ metros}$, as pás convertem a energia cinética do vento em eletricidade limpa para descarbonizar a matriz de geração. Sabendo que o limite físico teórico máximo de extração de energia cinética de um fluxo de ar pelo disco do rotor é governado pelo Limite de Betz ($C_{p,\\text{máx}} = 16/27 \\approx 59{,}3\\%$) e a densidade do ar marinho é $\\rho = 1{,}225 \\text{ kg/m}^3$, determine a potência cinética total do vento que atravessa a área varrida do rotor a uma velocidade de vento de $v = 11{,}0 \\text{ m/s}$ e a potência máxima teoricamente extraível pelo Teorema de Betz:",
            [
                "Potência total do fluxo de vento de aproximadamente 31,0 MW e Potência máxima teórica de Betz de aproximadamente 18,4 MW.",
                "Potência total de 50,0 MW e Potência máxima de Betz de 40,0 MW.",
                "Potência total de 12,0 MW e Potência máxima de Betz de 12,0 MW.",
                "Potência total de 10,0 MW e Potência máxima de Betz de 5,0 MW.",
                "Potência total de 100,0 MW e Potência máxima de Betz de 59,3 MW."
            ],
            "A",
            r"**Etapa 1: Cálculo da área varrida pelo rotor e da potência cinética bruta do vento.**" + "\n" + r"Raio do rotor: $R = 220 / 2 = 110 \text{ metros}$." + "\n" + r"Área de secção varrida pelo disco: $A = \pi R^2 = 3{,}14159 \times (110)^2 \approx 38.013{,}3 \text{ m}^2$." + "\n" + r"Fluxo contínuo de energia cinética do vento ($P_{\text{cin}} = \frac{1}{2} \rho A v^3$ com $\rho = 1{,}225 \text{ kg/m}^3$ e $v = 11{,}0 \text{ m/s}$):" + "\n" + r"$$v^3 = (11{,}0)^3 = 1.331 \text{ m}^3\text{/s}^3$$" + "\n" + r"$$P_{\text{vento}} = \frac{1}{2} \times 1{,}225 \times 38.013{,}3 \times 1.331 \approx 0{,}6125 \times 50.595.700 \approx 30.989.866 \text{ Watts} \approx 31{,}0 \text{ MW}$$",
            r"**Etapa 2: Aplicação do Limite de Betz para máxima extração aerodinâmica.**" + "\n" + r"Pela Lei de Betz, as pás não podem frear o ar a zero sem bloquear o fluxo incidente; o rendimento aerodinâmico máximo teórico é $C_p = 16/27 \approx 0{,}5926$ ($59{,}3\%$):" + "\n" + r"$$P_{\text{Betz}} = C_p \cdot P_{\text{vento}} = 0{,}5926 \times 30{,}99 \text{ MW} \approx 18{,}36 \text{ MW} \approx 18{,}4 \text{ MW}$$" + "\n" + r"Considerando eficiências de pás ($~80\%$ de Betz) e do gerador síncrono ($~95\%$), a turbina entrega confortavelmente sua potência nominal de $12{,}0 \text{ MW}$ na rede a ventos de cruzeiro de $11 \text{ m/s}$."
        ),
        (
            "Em uma análise abrangente dos impactos ambientais globais da mineração de carvão mineral por métodos a céu aberto em larga escala, analise as consequências da exposição de camadas de sulfetos de ferro (pirita) ao oxigênio e à água pluvial. Explique o fenômeno geoquímico denominado Drenagem Ácida de Mina (DAM) e seus efeitos catastróficos sobre a vida aquática e a segurança hídrica regional:",
            [
                "A oxidação da pirita e sulfetos por bactérias quimiotróficas gera ácido sulfúrico concentrado e solubiliza metais pesados altamente tóxicos, contaminando bacias hidrográficas com pH inferior a 3 e exterminando fauna e flora bentônica por décadas.",
                "A pirita dissolve-se formando carbonato de sódio alcalino que desinfeta a água potável dos municípios vizinhos.",
                "A drenagem ácida atua fertilizando o solo com fósforo e nitrogênio e multiplicando os peixes nos rios.",
                "A quebra das rochas gera vapor de água pura que precipita como geada límpida nos campos agrícolas.",
                "A mineração de carvão a céu aberto não interfere na química da água nem libera resíduos metálicos."
            ],
            "A",
            r"**Etapa 1: Mecanismo geoquímico de oxidação bacteriana da pirita.**" + "\n" + r"Camadas profundas de carvão contêm pirita de ferro ($FeS_2$) isolada do ar sob condições anóxicas." + "\n" + r"Ao serem escavadas e expostas ao ar e à chuva, a pirita sofre oxidação química acelerada por bactérias quimioautotróficas (como *Acidithiobacillus ferrooxidans*):" + "\n" + r"$$2FeS_2 + 7O_2 + 2H_2O \rightarrow 2Fe^{2+} + 4SO_4^{2-} + 4H^+$$" + "\n" + r"Essa reação libera grandes quantidades de íons hidrogênio ($H^+$), gerando ácido sulfúrico livre e derrubando o pH das águas de escoamento para valores extremamente ácidos ($pH < 2{,}5$).",
            r"**Etapa 2: Solubilização de metais pesados e toxicidade aquática crônica.**" + "\n" + r"O efluente hiperácido lixivia e solubiliza metais pesados letais contidos nas rochas circundantes, incluindo alumínio, manganês, arsênio, cádmio e chumbo." + "\n" + r"Ao desaguar em riachos e rios, o pH letal e os metais livres provocam coagulação de muco nas brânquias dos peixes, morte celular generalizada de algas e macroinvertebrados e contaminação irreversível de aquíferos e reservatórios de abastecimento humano por séculos."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")
    assert len(basicas) == 20
    assert len(intermediarias) == 20
    assert len(dificeis) == 20

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "História dos combustíveis, máquinas térmicas e evolução tecnológica"')
    linhas.append('habilidades: "EF07CI05, EF07CI06"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-05-combustiveis-maquinas-termicas/ebooks/ef07ci05-ef07ci06.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["máquinas térmicas", "combustíveis fósseis", "biocombustíveis", "Revolução Industrial", "automação", "transição energética", "eficiência energética", "impactos socioambientais"]')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Goldemberg & Lucon, Energia e Meio Ambiente (Edusp, 2012); Halliday & Resnick, Fundamentos de Física (LTC, 2016); Hobsbawm, Da Revolução Industrial Inglesa ao Imperialismo (Forense, 2011); Tipler & Mosca, Física (LTC, 2019)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: História dos Combustíveis, Máquinas Térmicas e Evolução Tecnológica\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI05, EF07CI06 | dificuldade: basico | objeto: História dos combustíveis, máquinas térmicas e evolução tecnológica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI05, EF07CI06 | dificuldade: intermediario | objeto: História dos combustíveis, máquinas térmicas e evolução tecnológica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI05, EF07CI06 | dificuldade: dificil | objeto: História dos combustíveis, máquinas térmicas e evolução tecnológica -->")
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
    linhas.append("- GOLDEMBERG, José; LUCON, Oswaldo. Energia, Meio Ambiente e Desenvolvimento. 3. ed. São Paulo: Edusp, 2012.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016. v. 2.")
    linhas.append("- HOBSBAWM, Eric J. Da Revolução Industrial Inglesa ao Imperialismo. 5. ed. Rio de Janeiro: Forense Universitária, 2011.")
    linhas.append("- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros. 6. ed. Rio de Janeiro: LTC, 2019. v. 1.\n")

    conteudo_final = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em temp_draft.md. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

    destino = "content/fundamental-2/7-ano/ciencias/cap-05-combustiveis-maquinas-termicas/ebooks/ef07ci05-ef07ci06-exercicios.md"
    cmd = ["python", "validador_educamob.py", "temp_draft.md", destino]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("ERRO:")
        print(res.stderr)
    print("Exit code:", res.returncode)

if __name__ == "__main__":
    gerar_exercicios_cap05()

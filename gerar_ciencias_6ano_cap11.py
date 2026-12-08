import os
import subprocess
import random

def create_cap11_questions():
    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('unidade_temática: "Terra e Universo"')
    lines.append('objeto_de_conhecimento: "Tipos de rochas (ígneas, metamórficas, sedimentares) e registro fóssil"')
    lines.append('habilidades: "EF06CI12"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-11-rochas-registro-fossil/ebooks/ef06ci12.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    lines.append('tempo_estimado_resolucao: "120 minutos"')
    lines.append('status_de_revisao: "Homologado"')
    lines.append('palavras_chave: ["Tipos de Rochas", "Rochas Ígneas", "Rochas Sedimentares", "Rochas Metamórficas", "Ciclo das Rochas", "Fósseis", "Fossilização", "Paleontologia"]')
    lines.append('fonte_bibliografica: "Teixeira et al. (2009), Press et al. (2006), Benton (2008), Klein & Dutrow (2012), Brasil/MEC - BNCC (2018)"')
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios Homologada: Tipos de Rochas e Registro Fóssil")
    lines.append("")
    lines.append("## Nível Básico (Questões 01-20)")
    lines.append("")

    basicas = [
        (
            "Na geologia e na mineralogia, como se define tecnicamente uma rocha encontrada na crosta terrestre?",
            [
                "Um agregado natural sólido e coerente composto por um ou mais minerais.",
                "Uma substância artificial fabricada pelo homem a partir de cimento e areia molhada.",
                "Um bloco fóssil de gelo puro formado exclusivamente nas calotas polares.",
                "Uma mistura puramente líquida de hidrocarbonetos e água salgada subterrânea.",
                "Um cristal monominerálico transparente desprovido de qualquer impureza atômica."
            ],
            "A",
            "Uma rocha é um agregado natural consolidado formado pela união de um único tipo de mineral (monominerálica, como o calcário) ou por múltiplos minerais distintos (poliminerálica, como o granito)."
        ),
        (
            "As rochas que se originam diretamente do resfriamento e solidificação do magma no interior da crosta ou da lava na superfície são classificadas como:",
            [
                "Rochas Ígneas (ou magmáticas).",
                "Rochas Sedimentares clásticas.",
                "Rochas Metamórficas foliadas.",
                "Rochas Orgânicas fósseis.",
                "Rochas Hidrotermais brandas."
            ],
            "A",
            "As rochas ígneas (magmáticas) decorrem da cristalização do magma quando resfriado lentamente em profundidade (intrusivas) ou rapidamente na superfície terrestre após erupção (extrusivas)."
        ),
        (
            "Qual é o exemplo mais clássico de rocha ígnea intrusiva (plutônica), amplamente utilizada na construção civil em bancadas, pisos e monumentos públicos por exibir cristais visíveis de quartzo, feldspato e mica?",
            [
                "Granito.",
                "Basalto escuro.",
                "Calcário fóssil.",
                "Mármore branco.",
                "Ardósia cinza."
            ],
            "A",
            "O granito é uma rocha magmática intrusiva formada pelo resfriamento lento do magma em profundidade, o que possibilita o crescimento de grandes cristais visíveis a olho nu."
        ),
        (
            "O basalto é uma rocha ígnea extrusiva escura que forma o assoalho dos oceanos e grandes derrames continentais. Por que o basalto apresenta cristais minerais microscópicos quase invisíveis a olho nu?",
            [
                "Porque o magma extravasou como lava na superfície e resfriou-se rapidamente em contato com o ar ou a água.",
                "Porque a lava passou milhares de anos esquentando dentro do núcleo interno da Terra.",
                "Porque o basalto não é uma rocha, mas sim um tipo de plástico vegetal petrificado.",
                "Porque os minerais foram completamente dissolvidos pela chuva ácida durante a erupção.",
                "Porque os cristais de ferro foram consumidos por bactérias do solo antes da solidificação."
            ],
            "A",
            "Nas rochas vulcânicas extrusivas como o basalto, a rápida dissipação de calor na superfície impede o crescimento organizado dos cristais, resultando em uma matriz de grãos ultrafinos (textura afanítica)."
        ),
        (
            "Qual rocha vulcânica vesicular ultraleve é formada pela espuma de lava rica em gases que solidifica bruscamente, contendo tantos poros microscópicos que consegue flutuar na água?",
            [
                "Pedra-pomes.",
                "Gnaisse bandado.",
                "Obsidiana lisa.",
                "Carvão mineral.",
                "Quartzito compacto."
            ],
            "A",
            "A pedra-pomes é uma rocha ígnea extrusiva esponjosa e vítrea formada pelo escape violento de gases durante o rápido resfriamento da lava félsica, conferindo-lhe densidade inferior à da água."
        ),
        (
            "As rochas que cobrem a maior parte da superfície continental e originam-se pela deposição, compactação e cimentação de fragmentos de outras rochas ao longo de milhões de anos são as:",
            [
                "Rochas Sedimentares.",
                "Rochas Ígneas plutônicas.",
                "Rochas Metamórficas de alta pressão.",
                "Rochas Magmáticas intrusivas.",
                "Rochas Meteoríticas sideríticas."
            ],
            "A",
            "As rochas sedimentares formam-se na superfície do planeta pela desagregação (intemperismo), transporte e acúmulo de partículas sólidas em camadas sucessivas, sofrendo litificação ao longo do tempo geológico."
        ),
        (
            "O arenito é uma rocha sedimentar extremamente comum formada pela cimentação natural de grãos de qual material detrítico?",
            [
                "Grãos de areia (predominantemente partículas de quartzo).",
                "Grandes blocos de ferro fundido.",
                "Lâminas puras de folhas secas carbonizadas.",
                "Gotículas de petróleo líquido endurecido.",
                "Cinzas vulcânicas radioativas incandescentes."
            ],
            "A",
            "O arenito é uma rocha sedimentar clástica resultante da compactação e cimentação (por sílica, óxidos de ferro ou calcita) de grãos de areia quartzosa depositados em ambientes fluviais, eólicos ou costeiros."
        ),
        (
            "Qual rocha sedimentar biogênica é formada principalmente pelo acúmulo e consolidação de carapaças, conchas de moluscos e esqueletos de corais compostos por carbonato de cálcio?",
            [
                "Calcário.",
                "Basalto.",
                "Ardósia.",
                "Granito.",
                "Gnaisse."
            ],
            "A",
            "O calcário é uma rocha sedimentar química ou orgânica constituída predominantemente pelo mineral calcita ($CaCO_3$), frequentemente formada pela deposição marinha de restos esqueléticos carbonáticos."
        ),
        (
            "Como se denominam as rochas que resultam da transformação de rochas preexistentes submetidas a altíssimas temperaturas e pressões no interior da crosta, sem que ocorra a fusão do material?",
            [
                "Rochas Metamórficas.",
                "Rochas Ígneas extrusivas.",
                "Rochas Sedimentares evaporíticas.",
                "Rochas Magmáticas vulcânicas.",
                "Lavas basálticas fluidas."
            ],
            "A",
            "Rochas metamórficas surgem da recristalização mineralógica e reorganização textural no estado sólido de rochas prévias (protólitos) sujeitas a calor e pressão litostática elevados."
        ),
        (
            "Quando uma rocha sedimentar de calcário sofre intenso metamorfismo térmico e de pressão nas profundezas da crosta, ela recristaliza-se e transforma-se em qual rocha metamórfica nobre?",
            [
                "Mármore.",
                "Granito.",
                "Basalto.",
                "Arenito.",
                "Hulha mineral."
            ],
            "A",
            "O mármore é o produto metamórfico do calcário; seus microfósseis e grãos de carbonato originais fundem-se no estado sólido em um mosaico entrelaçado de cristais visíveis de calcita."
        ),
        (
            "O Pão de Açúcar e o Corcovado, cartões-postais famosos do Rio de Janeiro, são monumentais maciços rochosos formados predominantemente por qual rocha metamórfica com belas faixas claras e escuras alternadas?",
            [
                "Gnaisse.",
                "Argilito.",
                "Sal gema.",
                "Pedra-pomes.",
                "Basalto."
            ],
            "A",
            "O gnaisse é uma rocha metamórfica de alto grau que exibe bandamento composicional (faixas alternadas de quartzo/feldspato claros e biotita/anfibólio escuros), originada do metamorfismo de granitos."
        ),
        (
            "A ardósia é uma rocha metamórfica muito utilizada em pisos, bancadas e telhados por se quebrar facilmente em placas planas finas e regulares. Qual foi a rocha sedimentar original (protólito) que originou a ardósia?",
            [
                "Folhelho (ou argilito).",
                "Arenito eólico grosso.",
                "Basalto vesicular poroso.",
                "Carvão mineral antracito.",
                "Sal gema evaporítico."
            ],
            "A",
            "A ardósia forma-se pelo metamorfismo de baixo grau de rochas sedimentares argilosas (folhelhos), desenvolvendo clivagem ardosiana perfeitamente paralela que permite sua partição em finas placas."
        ),
        (
            "O conceito geológico de que as rochas não são eternas, mas transformam-se continuamente ao longo de milhões de anos passando de ígneas a sedimentares, metamórficas e fundindo-se novamente em magma, é conhecido como:",
            [
                "Ciclo das Rochas (ou Ciclo Litoquímico).",
                "Efeito Estufa troposférico.",
                "Deriva magnética do núcleo.",
                "Subducção atmosférica solar.",
                "Metamorfismo solar extrativo."
            ],
            "A",
            "O Ciclo das Rochas descreve as transições dinâmicas contínuas através do tempo geológico pelas quais os três grandes grupos de rochas se reciclam por intemperismo, litificação, metamorfismo e fusão ígnea."
        ),
        (
            "O que é formalmente um fóssil para a Paleontologia?",
            [
                "Restos ou vestígios preservados de organismos que viveram no passado geológico da Terra há mais de 10.000 anos.",
                "Qualquer pedra esférica polida pela água dos rios modernos sem restos biológicos.",
                "Uma escultura de barro produzida por seres humanos nas civilizações do século passado.",
                "Um mineral de diamante lapidado no interior de uma mina subterrânea em operação.",
                "Um fragmento metálico de ferro e níquel caído recentemente de um meteorito."
            ],
            "A",
            "Fósseis são evidências materiais diretas (ossos, conchas, dentes) ou indiretas (pegadas, rastros, tocas, coprólitos) de organismos pré-históricos preservadas em rochas e sedimentos geológicos."
        ),
        (
            "Em qual dos três grandes grupos de rochas da Terra os fósseis são encontrados quase que exclusivamente por paleontólogos e geólogos?",
            [
                "Nas Rochas Sedimentares.",
                "Nas Rochas Ígneas plutônicas profundas.",
                "Nas Rochas Magmáticas vulcânicas incandescentes.",
                "Nas Rochas Metamórficas de altíssima temperatura.",
                "Exclusivamente nas lavas basálticas em resfriamento."
            ],
            "A",
            "Rochas sedimentares formam-se sob condições brandas de pressão e temperatura e pelo soterramento gradual por lamas e areias, preservando carcaças biológicas que seriam destruídas pelo calor ígneo ou metamórfico."
        ),
        (
            "Por que fósseis de animais como dinossauros ou peixes primitivos nunca sobrevivem dentro de uma rocha ígnea formada a partir de um rio de lava vulcânica?",
            [
                "Porque as temperaturas extremas do magma fundido (superiores a 1000 °C) queimam, vaporizam e calcinam instantaneamente a matéria orgânica e mineral do osso.",
                "Porque os dinossauros tinham medo de vulcões e nunca se aproximavam de áreas montanhosas.",
                "Porque o magma é composto exclusivamente por água doce que dissolve os ossos sem calor.",
                "Porque as rochas ígneas só existem no espaço sideral e nunca se formam na crosta terrestre.",
                "Porque as ondas sísmicas destroem qualquer fóssil que toque no basalto oceânico."
            ],
            "A",
            "O magma e a lava atingem temperaturas entre 700 °C e 1.200 °C. Qualquer organismo aprisionado nessa massa incandescente é imediatamente consumido por pirólise térmica e dissolvido no fundido rochoso."
        ),
        (
            "Além de partes duras como ossos e conchas, os seres vivos pré-históricos deixaram vestígios de suas atividades biológicas no solo. Como se denominam os excrementos (fezes) fossilizados de animais do passado que auxiliam na reconstrução de sua dieta?",
            [
                "Coprólitos.",
                "Estromatólitos.",
                "Gastrolitos.",
                "Trilobitas.",
                "Ammonites."
            ],
            "A",
            "Coprólitos são fezes fossilizadas por permineralização mineral; seu estudo paleontológico permite identificar a alimentação, parasitas intestinais e hábitos ecológicos dos organismos extintos."
        ),
        (
            "Quando um inseto ou pequeno aracnídeo pré-histórico ficava preso na resina vegetal pegajosa de uma árvore antiga e a resina endurecia e fossilizava ao longo de milhões de anos, formava-se um fóssil preservado em:",
            [
                "Âmbar.",
                "Mármore.",
                "Ardósia.",
                "Basalto.",
                "Granito."
            ],
            "A",
            "O âmbar é a resina vegetal fóssil polimerizada que encerra corpos inteiros de pequenos animais com preservação excepcional de tecidos moles e exoesqueletos quitinosos em três dimensões."
        ),
        (
            "Ao pingar uma gota de ácido clorídrico diluído ($\text{HCl}$) sobre uma amostra de rocha calcária ou mármore, observa-se uma vigorosa efervescência com liberação imediata de bolhas de qual gás?",
            [
                "Dióxido de carbono ($\text{CO}_2$).",
                "Gás oxigênio puro ($\text{O}_2$).",
                "Gás nitrogênio atmosférico ($\text{N}_2$).",
                "Gás hidrogênio inflamável ($\text{H}_2$).",
                "Gás metano explosivo ($\text{CH}_4$)."
            ],
            "A",
            "O ácido clorídrico reage com o mineral calcita ($CaCO_3$) presente no calcário e no mármore, produzindo cloreto de cálcio, água e desprendimento efervescente de gás carbônico ($CO_2$)."
        ),
        (
            "Qual é o combustível fóssil sólido originado a partir do soterramento, compactação e fossilização anaeróbia de imensas florestas de samambaias arborescentes (pteridófitas) ocorridas no Período Carbonífero?",
            [
                "Carvão mineral.",
                "Petróleo bruto marinho.",
                "Gás natural liquefeito.",
                "Etanol celulósico fóssil.",
                "Biodiesel mineral."
            ],
            "A",
            "O carvão mineral (turfa, linhito, hulha e antracito) é uma rocha sedimentar organógena originada da decomposição lenta e diagênese anaeróbia de grande volume de biomassa vegetal terrestre sob pressão e calor."
        )
    ]

    intermediarias = [
        (
            "Em relação à mineralogia descritiva, qual é a diferença científica rigorosa existente entre um mineral e uma rocha?",
            [
                "O mineral é um composto inorgânico natural com fórmula química definida e rede cristalina ordenada; a rocha é um agregado natural formado por um ou mais minerais.",
                "O mineral é sempre líquido e a rocha é sempre um gás inflamável pressurizado.",
                "Minerais são sintetizados exclusivamente em laboratório e as rochas caem da atmosfera em tempestades.",
                "Toda rocha possui uma fórmula química exata invariável, enquanto os minerais mudam de composição diariamente.",
                "Não há distinção científica, sendo os dois termos sinônimos exatos para qualquer pedaço de matéria sólida."
            ],
            "A",
            "Um mineral possui estrutura química homogênea definida por uma rede atômica cristalina geométrica e fórmula estequiométrica (como quartzo, $\\text{SiO}_2$). Já a rocha é um agregado heterogêneo de grãos de minerais unidos por processos litoquímicos."
        ),
        (
            "O processo de formação de rochas sedimentares clásticas a partir de sedimentos soltos envolve o fenômeno da diagênese e litificação. Quais são os dois mecanismos físicos e físico-químicos fundamentais dessa etapa?",
            [
                "Compactação mecânica (expulsão de água sob o peso das camadas superiores) e Cimentação química (precipitação de minerais como calcita e sílica nos poros entre os grãos).",
                "Fusão total das rochas a 2000 °C seguida por evaporação dos silicatos em vapor de ferro.",
                "Metamorfismo térmico explosivo associado à quebra de núcleos atômicos de urânio.",
                "Desintegração de todos os minerais por ação exclusiva da fotossíntese de fungos do solo.",
                "Solidificação supersônica de magma viscoso exposto ao oxigênio gasoso dos polos."
            ],
            "A",
            "A litificação transforma sedimentos moles em rochas consolidadas por compactação mecânica (aproximação dos grãos e redução drástica da porosidade pelo peso das sobrecargas) e cimentação química (cristalização de sais dissolvidos nas águas intersticiais)."
        ),
        (
            "No Ciclo das Rochas, por que o metamorfismo regional que converte granito em gnaisse ou folhelho em ardósia precisa ocorrer estritamente no estado sólido, sem atingir o ponto de fusão da rocha?",
            [
                "Porque caso a temperatura ultrapasse a linha do solidus e a rocha se funda em magma líquido, o resfriamento posterior originará uma rocha ígnea, e não mais uma rocha metamórfica.",
                "Porque o oxigênio atmosférico impede que as rochas profundas atinjam temperaturas quentes.",
                "Porque rochas em estado líquido flutuam instantaneamente para fora do planeta Terra pelo vácuo.",
                "Porque a pressão litostática transforma o magma líquido em água mineral pura em segundos.",
                "Porque os minerais metamórficos perdem todos os seus elétrons se tocarem em rochas fundidas."
            ],
            "A",
            "O metamorfismo define-se como uma transformação mineralógica e textural sub-solidus (no estado sólido). Caso haja fusão parcial avançada ou total (anatéxia), o fundido gerado dará origem, ao cristalizar, a rochas magmáticas/ígneas."
        ),
        (
            "Em regiões de orogênese (colisão de placas tectônicas), as rochas metamórficas frequentemente adquirem uma textura planar conspícua denominada 'foliação' (ou xistosidade). O que causa fisicamente a foliação em uma rocha metamórfica?",
            [
                "A ação de tensões diferenciais direcionais (pressão dirigida) que forçam minerais lamelares e prismáticos (como micas e anfibólios) a girar e recristalizar em planos paralelos perpendiculares à força compressiva máxima.",
                "O escorrimento de água de chuva que escava canaletas microscópicas na superfície do mármore exposto.",
                "O congelamento de vapor de água que quebra a rocha em folhas simétricas em noites de inverno.",
                "A atração gravitacional exclusiva do Sol que estica os cristais de quartzo em direção ao zênite.",
                "O ataque bacteriano anaeróbio que digere os minerais escuros em faixas geométricas perfeitas."
            ],
            "A",
            "Sob pressão confinante não hidrostática (tensão diferencial tectônica), os cristais minerais sofrem dissolução por pressão e recristalização orientada, alinhando seus eixos planares em planos de clivagem perpendiculares à direção da compressão tectônica principal."
        ),
        (
            "A terra roxa, solo avermelhado de altíssima fertilidade agrícola amplamente distribuído pelo interior dos estados de São Paulo e Paraná, originou-se do intemperismo químico de qual rocha vulcânica?",
            [
                "Basalto (rico em ferro e magnésio dos derrames vulcânicos da Bacia do Paraná).",
                "Granito granoblástico claro da Serra do Mar litorânea.",
                "Calcário sedimentar puro da Bacia Potiguar.",
                "Mármore estatuário importado da península itálica.",
                "Ardósia cinzenta da Formação Bambuí."
            ],
            "A",
            "A terra roxa (do italiano *terra rossa*, terra vermelha) deriva da alteração e intemperismo químico de rochas ígneas vulcânicas máficas (basaltos e diabásios ricos em piroxênios e plagioclásios cálcicos) da Bacia do Paraná, liberando ferro e nutrientes minerais que enriquecem os latossolos."
        ),
        (
            "Na paleontologia, o processo de fossilização denominado 'permineralização' (ou petrificação molecular) preserva a estrutura óssea com fidelidade microscópica fantástica. Como ocorre a permineralização?",
            [
                "Águas subterrâneas ricas em minerais dissolvidos (como sílica e carbonato de cálcio) infiltram-se pelos poros microscópicos do osso enterrado e precipitam cristais inorgânicos que preenchem as cavidades celulares.",
                "O osso é mergulhado em petróleo e queima em fogo lento até transformar-se em diamante puro.",
                "A matéria óssea vira gás carbônico instantaneamente e evapora deixando apenas o ar no formato do animal.",
                "Cientistas injetam resina plástica nas montanhas para endurecer os esqueletos de dinossauros recentes.",
                "O osso congela a 200 graus abaixo de zero e multiplica suas células de fosfato de cálcio vivo."
            ],
            "A",
            "Na permineralização, fluidos subterrâneos contendo íons minerais solúveis percolam através da matriz trabecular e dos canais de Havers do osso soterrado, precipitando minerais nas lacunas vazias e preservando a arquitetura histológica original com reforço mineral maciço."
        ),
        (
            "Por que o soterramento rápido do corpo de um organismo sob sedimentos finos (como argilas lacustres ou lamas de enchentes) é uma condição ecológica e tafonômica quase indispensável para que ocorra fossilização?",
            [
                "Porque isola rapidamente a carcaça do contato com o oxigênio atmosférico, da ação destrutiva de necrófagos (carniceiros) e da decomposição bacteriana aeróbia acelerada.",
                "Porque os sedimentos finos contêm fertilizantes químicos que mantêm a pele do animal viva para sempre.",
                "Porque a lama atrai raios cósmicos que convertem os ossos do organismo em aço inoxidável.",
                "Para que o fóssil possa flutuar até o topo das nuvens durante as tempestades de granizo.",
                "Porque animais soterrados em areia grossa se transformam espontaneamente em lava vulcânica."
            ],
            "A",
            "A tafonomia comprova que a maior barreira à fossilização é a decomposição biológica e a oxidação. O soterramento rápido e anóxico sob sedimentos impermeáveis de baixa granulação protege o organismo contra a dessecação, o pisoteio, carniceiros e bactérias oxidativas, viabilizando a lenta mineralização."
        ),
        (
            "Um fóssil do tipo 'impressão' (ou molde) é comumente formado quando uma folha de planta antiga cai sobre uma camada de lama fina e é coberta por outros sedimentos. O que acontece com a matéria orgânica original da folha nesse tipo de fossilização?",
            [
                "A matéria vegetal decompõe-se gradualmente ao longo do tempo, deixando para trás apenas a marca tridimensional exata de suas nervuras e contornos gravada na matriz rochosa.",
                "A folha transforma-se em um inseto pré-histórico vivo aprisionado dentro da pedra de gnaisse.",
                "A folha vira lava incandescente que queima o arenito ao redor formando uma esfera oca de ferro.",
                "A matéria vegetal multiplica-se indefinidamente gerando novas plantas dentro da rocha selada.",
                "A folha sofre metamorfismo espontâneo transformando-se em placas metálicas de ouro e prata."
            ],
            "A",
            "Na formação de impressões e moldes fósseis, a matéria orgânica volátil é consumida ou evaporada sob a diagênese sedimentar, mas o sedimento consolidado ao redor retém o relevo negativo fiel da morfologia superficial externa (nervuras, contornos, escamas ou estrias)."
        ),
        (
            "Em relação ao tempo geológico e à estratigrafia das rochas sedimentares, o Princípio da Superposição das Camadas formulado por Nicolas Steno estabelece que:",
            [
                "Em uma sucessão de estratos sedimentares indeformados, a camada mais antiga localiza-se na base e as camadas sucessivamente mais jovens posicionam-se no topo.",
                "As camadas mais profundas de uma bacia sedimentar são sempre as mais novas e recém-formadas pelo vento.",
                "Todas as rochas da Terra possuem exatamente a mesma idade geológica de 4,5 bilhões de anos.",
                "Os fósseis mais complexos surgem obrigatoriamente na camada mais profunda de qualquer montanha.",
                "As rochas metamórficas depositam-se sempre sobre as nuvens atmosféricas antes de descerem ao solo."
            ],
            "A",
            "A Lei de Steno da superposição estratigráfica é o pilar da cronologia relativa: como novos sedimentos são depositados por gravidade sobre superfícies preexistentes, qualquer estrato inferior não perturbado foi depositado antes dos estratos que o sobrepõem."
        ),
        (
            "O que são 'Fósseis-Guia' (ou fósseis de índice) e qual é a sua imensa utilidade para a datação relativa de camadas rochosas ao redor do mundo?",
            [
                "São fósseis de organismos que tiveram ampla distribuição geográfica global, evolução biológica rápida e existiram por um curto intervalo de tempo geológico, permitindo correlacionar a idade de rochas em diferentes continentes.",
                "São ossos de animais gigantescos que brilham no escuro guiando os paleontólogos durante escavações noturnas.",
                "São ferramentas mecânicas de pedra lascada fabricadas pelos primeiros seres humanos primitivos.",
                "São fragmentos de meteoritos metálicos que indicam o caminho para jazidas subterrâneas de diamantes.",
                "São fósseis de espécies que sobreviveram intactas por mais de quatro bilhões de anos sem nenhuma alteração."
            ],
            "A",
            "Fósseis-guia (como os trilobitas no Paleozoico ou as amonites no Mesozoico) caracterizam horizontes bioestratigráficos estreitos: sua presença em uma rocha sedimentar fornece uma datação relativa precisa da época em que aquele estrato foi acumulado."
        ),
        (
            "A obsidiana é uma rocha ígnea de cor negra espelhada e brilhante conhecida como 'vidro vulcânico'. Por que a obsidiana não possui cristais minerais em sua estrutura interna, quebrando-se com fraturas conchoidais extremamente afiadas?",
            [
                "Porque o magma félsico extremamente rico em sílica resfriou-se de forma tão instantânea que os átomos não tiveram tempo de se organizar em uma rede cristalina periódica, congelando em um estado amorfo desordenado.",
                "Porque ela é produzida pela queima de petróleo fóssil dentro de fábricas de garrafas de vidro.",
                "Porque o oxigênio da atmosfera poliu a rocha até dissolver todos os seus átomos de silício.",
                "Porque os minerais cristalinos foram sugados pelo campo magnético da Terra antes do endurecimento.",
                "Porque a lava era fria demais para que as moléculas se movessem durante a erupção do vulcão."
            ],
            "A",
            "A viscosidade elevadíssima de lavas ricas em sílica associada ao resfriamento abrupto ao ar impede a nucleação e o crescimento de redes cristalinas; a matéria endurece como um líquido super-resfriado amorfo (vidro natural)."
        ),
        (
            "Em uma bacia sedimentar lacustre antiga, os paleontólogos encontram trilhas de pegadas preservadas de uma manada de dinossauros saurópodes gravadas na rocha. Esse tipo de registro fóssil é classificado como:",
            [
                "Icnofóssil (ou vestígio fóssil da atividade comportamental do organismo).",
                "Somatofóssil de partes moles preservadas em formol natural.",
                "Permineralização óssea completa de fêmur e bacia.",
                "Rocha metamórfica ígnea por deformação tectônica pura.",
                "Mineral autigênico de diamante e ouro puro aluvial."
            ],
            "A",
            "Icnofósseis são vestígios geológicos da atividade biológica e locomoção de organismos pretéritos (pegadas, pistas, tocas, túneis de bioerosão, coprólitos) preservados na matriz sedimentar, sem envolver os restos corporais do indivíduo."
        ),
        (
            "O quartzito é uma rocha metamórfica não foliada de extrema dureza e resistência mecânica e química. Qual foi o processo petrológico que transformou o arenito sedimentar em quartzito?",
            [
                "O calor e a pressão profunda provocaram a recristalização completa dos grãos de areia de quartzo originais e do cimento silicoso, fundindo-os em um mosaico entrelaçado e contínuo de cristais de quartzo.",
                "O arenito foi dissolvido em ácido clorídrico por vulcões subterrâneos virando calcário líquido.",
                "As bactérias do manto consumiram todo o silício transformando a rocha em basalto puro.",
                "O arenito foi submetido a congelamento absoluto em uma câmara magmática desativada.",
                "A areia solta foi unida por cola vegetal secretada por raízes de árvores arborescentes."
            ],
            "A",
            "No metamorfismo do arenito quartzozo, os grãos individuais de areia e o cimento intersticial sofrem recristalização por dissolução sob pressão no estado sólido, coalescendo em uma massa homogênea de cristais interdigitados de quartzo puro (quartzito)."
        ),
        (
            "Por que o mármore é uma rocha inadequada para ser utilizada em bancadas de cozinhas residenciais onde se manipulam alimentos ácidos como limão e vinagre, ao passo que o granito resiste perfeitamente?",
            [
                "Porque o mármore é constituído pelo mineral calcita ($\text{CaCO}_3$), que é quimicamente atacado e corroído por ácidos orgânicos fracos sofrendo manchas e perda de brilho; o granito é rico em quartzo e feldspato silicatados, altamente inertes e resistentes a ácidos.",
                "Porque o mármore se incendeia espontaneamente em chamas quando entra em contato com vinagre líquido.",
                "Porque o granito é feito de borracha sintética e não possui nenhum poro em sua superfície polida.",
                "Porque o limão derrete o quartzo do granito transformando-o em vidro fosco transparente.",
                "Porque o mármore evapora em gás nitrogênio quando exposto à temperatura ambiente de uma cozinha."
            ],
            "A",
            "A calcita ($CaCO_3$) do mármore é vulnerável à lixiviação ácida: substâncias cotidianas ácidas (ácido cítrico do limão, ácido acético do vinagre) reagem quimicamente com o carbonato, despolindo e manchando a pedra. O granito, por ser composto por silicatos poliminerálicos (quartzo e feldspatos), exibe inércia química superior."
        ),
        (
            "O sal gema (halita, $\text{NaCl}$) e o gesso ($\text{CaSO}_4 \\cdot 2\\text{H}_2\\text{O}$) são classificados como rochas sedimentares químicas de qual subclasse genética específica?",
            [
                "Evaporitos (formadas pela evaporação contínua de corpos d'água hipersalinos confinados).",
                "Rochas piroclásticas de erupções explosivas vulcânicas.",
                "Rochas magmáticas plutônicas de resfriamento subaquático.",
                "Carvões minerais grafitosos por metamorfismo de contato.",
                "Icnofósseis biogênicos marinhos de algas microscópicas."
            ],
            "A",
            "Os evaporitos são rochas sedimentares de precipitação química inorgânica geradas em lagos salinos ou mares rasos isolados em climas áridos: a intensa evaporação hídrica satura a salmoura, provocando a cristalização e deposição sucessiva de sais como gesso, halita e anidrita."
        ),
        (
            "Em relação à escala de tempo geológico, a extinção dos grandes dinossauros não avianos ocorreu há cerca de 66 milhões de anos, no limite entre quais períodos geológicos marcados por uma fina camada global rica no metal irídio?",
            [
                "Limite Cretáceo-Paleógeno (Limite K-Pg).",
                "Limite Cambriano-Ordoviciano inicial.",
                "Limite Carbonífero-Permiano equatorial.",
                "Limite Quaternário-Holoceno recente.",
                "Limite Pré-Cambriano arcaico primordial."
            ],
            "A",
            "O evento de extinção em massa do final do Cretáceo (limite K-Pg, 66 Ma) coincide com a colisão do asteroide de Chicxulub no México, registrado no estrato sedimentar mundial por uma fina camada de argila anômala enriquecida em irídio (elemento siderófilo raro na crosta terrestre, mas abundante em meteoritos)."
        ),
        (
            "Qual é o papel ecológico e científico desempenhado pelos 'estromatólitos' fósseis preservados em rochas sedimentares carbonáticas com mais de 3,5 bilhões de anos de idade (como as da Austrália e do Brasil)?",
            [
                "Representam as mais antigas evidências de vida fóssil conhecidas na Terra, formadas pela atividade biológica de esteiras microbianas de cianobactérias fotossintetizantes.",
                "São fósseis de esqueletos de baleias primitivas que viviam fora da água antes dos oceanos existirem.",
                "Comprovam que o planeta Terra era habitado exclusivamente por dinossauros inteligentes alados.",
                "Demonstram que as rochas sedimentares não sofrem intemperismo nem erosão em mares salgados.",
                "São ferramentas esculpidas por astronautas que visitaram a crosta arcaica antes da atmosfera surgir."
            ],
            "A",
            "Estromatólitos são bioconstruções sedimentares organossedimentares laminares geradas pela captura, precipitação e aglutinação de sedimentos carbonáticos por esteiras de colônias de cianobactérias, constituindo os registros fósseis mais antigos da vida na Terra arcaica."
        ),
        (
            "Em qual condição tectônica regional uma rocha sedimentar ou ígnea é metamorfoseada pelo calor intenso dissipado por uma intrusão de magma incandescente que penetra nas rochas vizinhas, gerando uma 'auréola de metamorfismo'?",
            [
                "Metamorfismo de contato (ou térmico).",
                "Metamorfismo regional dinâmico de placas continentais.",
                "Metamorfismo de impacto por asteroide gigante.",
                "Intemperismo biológico superficial por líquens.",
                "Diagênese halomórfica de evaporitos lagunares."
            ],
            "A",
            "O metamorfismo de contato ocorre nas rochas encaixantes ao redor de corpos magmáticos intrusivos (plútons). O calor transmitido por condução térmica 'assa' as rochas adjacentes sem grandes pressões direcionadas, gerando rochas maciças e densas (como os corneanos ou hornfels)."
        ),
        (
            "O petróleo é um recurso energético fóssil de imensa relevância econômica global. A partir da decomposição anaeróbia de qual tipo de matéria orgânica fóssil o petróleo é gerado em bacias sedimentares marinhas ou lacustres?",
            [
                "Fitoplâncton e zooplâncton microscópicos acumulados no fundo de mares calmos e lagos anóxicos ao longo de milhões de anos.",
                "Carcaças inteiras de grandes dinossauros soterrados no meio de desertos de dunas secas.",
                "Troncos grossos de árvores coníferas soterradas em pântanos de água doce glacial.",
                "Ossos de mamutes lanosos congelados na tundra siberiana recente.",
                "Camadas de folhas de eucaliptos modernos caídas em cavernas calcárias profundas."
            ],
            "A",
            "O petróleo não provém de dinossauros, mas sim de imensas massas de micro-organismos aquáticos (fitoplâncton e zooplâncton marinho e lacustre) soterrados rapidamente em sedimentos argilosos anóxicos, transformando-se em querogênio sob pressão e calor moderados (janela do petróleo)."
        ),
        (
            "A 'Chapa de Congonhas' e monumentos barrocos de Aleijadinho em Minas Gerais foram esculpidos predominantemente em qual rocha metamórfica de textura macia, composta pelo mineral talco e facilmente trabalhável com ferramentas manuais?",
            [
                "Pedra-sabão (esteatito).",
                "Granito róseo ornamental.",
                "Basalto vesicular escuro.",
                "Carvão antracito puro.",
                "Quartzito compacto translúcido."
            ],
            "A",
            "A pedra-sabão (esteatito) é uma rocha metamórfica rica em talco ($\text{Mg}_3\text{Si}_4\text{O}_{10}(\text{OH})_2$), conferindo-lhe baixíssima dureza (grau 1 na escala de Mohs) e toque untuoso, permitindo sua escultura artística com cinzéis simples no barroco mineiro."
        )
    ]

    dificeis = [
        (
            "Considere a Série de Reações de Bowen, que descreve a sequência termodinâmica de cristalização fracionada dos minerais a partir do resfriamento progressivo de um magma basáltico homogêneo de alta temperatura (cerca de $1200^\\circ\\text{C}$). A série compreende um ramo descontínuo (olivina $\\rightarrow$ piroxênio $\\rightarrow$ anfibólio $\\rightarrow$ biotita) e um ramo contínuo (plagioclásio cálcico rico em anortita $\\rightarrow$ plagioclásio sódico rico em albita), convergindo para quartzo, muscovita e feldspato potássico a temperaturas mais baixas ($600^\\circ\\text{C}$). Explique fisicamente por que minerais formados a altíssimas temperaturas (como a olivina) são os primeiros a sofrer intemperismo químico e decompor-se na superfície da Terra, enquanto o quartzo é extremamente resistente e abundante nas praias:",
            [
                "Pela Regra de Estabilidade de Goldich: minerais cristalizados sob altas temperaturas e pressões no manto estão mais distantes das condições termodinâmicas brandas da superfície e são quimicamente instáveis; o quartzo cristalizou a baixas temperaturas sob condições mais próximas às da superfície, sendo quimicamente inerte e persistindo como grãos de areia.",
                "Porque a olivina é feita de sal de cozinha que dissolve instantaneamente na água da chuva.",
                "Porque o quartzo atrai raios cósmicos que o tornam imune à gravidade e ao vento litorâneo.",
                "Porque os animais marinhos comem todos os minerais escuros e cospem apenas o quartzo nas praias.",
                "Porque a olivina é radioativa e explode espontaneamente quando toca no oxigênio da troposfera."
            ],
            "A",
            r"**Etapa 1: A Série de Cristalização Fracionada de Bowen e a estabilidade mineral.**" + "\n" + r"A Série de Bowen demonstra que os minerais formam-se em patamares térmicos decrescentes:" + "\n" + r"- Minerais máficos de alta temperatura (como a olivina, $\approx 1200^\circ\text{C}$) consolidam-se em redes isoladas de tetraedros de silicato ($\text{SiO}_4^{4-}$) unidos por cátions $\text{Mg}^{2+}$ e $\text{Fe}^{2+}$." + "\n" + r"- O quartzo ($\text{SiO}_2$) cristaliza no final da série ($\approx 600-700^\circ\text{C}$), estruturado em um arcabouço tridimensional contínuo (tectossilicato) onde todos os oxigênios são compartilhados covalentemente entre átomos de silício adjacentes.",
            "**Etapa 2: A Série de Dissolução de Goldich e a termodinâmica de superfície.**\nA estabilidade de um mineral na superfície terrestre obedece à regra de Samuel Goldich: quanto maior a diferença entre as condições termodinâmicas em que o mineral cristalizou (temperatura e pressão do magma profundo) e as condições da superfície terrestre ($25^\\circ\\text{C}$, $1 \\text{ atm}$, presença de água e oxigênio), maior será sua instabilidade química termodinâmica ($\\Delta G < 0$ para a hidrólise e oxidação). A olivina intemperiza-se rapidamente na superfície, oxidando seus íons de ferro e liberando magnésio solúvel. Já o quartzo, com suas fortes ligações covalentes Si-O e tendo cristalizado nas menores temperaturas ígneas, possui mínima reatividade com ácidos naturais fracos, sobrevivendo ao transporte mecânico de rios e concentrando-se como a areia quase pura das praias fluviais e marinhas."
        ),
        (
            "A datação radiométrica absoluta de rochas ígneas e metamórficas baseia-se na lei do decaimento radioativo de isótopos instáveis presentes em minerais como o zircão ($\text{ZrSiO}_4$). O isótopo de Urânio-235 ($^{235}\\text{U}$) decai para Chumbo-207 ($^{207}\\text{Pb}$) com uma meia-vida de $T_{1/2} = 704 \\text{ milhões de anos}$. Um paleontólogo coleta uma cinza vulcânica estratificada (rocha ígnea piroclástica) situada imediatamente acima do estrato sedimentar que contém o fóssil de um dinossauro carnívoro inédito. A análise em espectrômetro de massa revela que a razão entre átomos filhos de $^{207}\\text{Pb}$ e átomos pais de $^{235}\\text{U}$ no zircão da cinza vulcânica é exatamente $\\frac{N_{\\text{Pb}}}{N_{\\text{U}}} = 3$ (ou seja, $75\\%$ do urânio inicial já decaiu em chumbo). Calcule a idade absoluta da cinza vulcânica e deduza a idade mínima do fóssil do dinossauro subjacente:",
            [
                "A cinza vulcânica possui 1.408 milhões de anos (1,408 bilhão de anos); logo, o estrato fóssil subjacente possui idade mínima igual ou superior a 1.408 milhões de anos pelo princípio da superposição.",
                "A cinza vulcânica possui 704 milhões de anos; o dinossauro viveu há exatamente 50 anos.",
                "A cinza vulcânica possui 10 mil anos; os dinossauros viveram durante a Idade Média humana.",
                "A cinza vulcânica possui 2.816 milhões de anos; os fósseis são formados instantaneamente pela chuva.",
                "A cinza vulcânica possui idade zero, pois os zircões perdem todo o chumbo a cada anoitecer."
            ],
            "A",
            "**Etapa 1: Aplicação da lei do decaimento radiométrico para cálculo do número de meias-vidas.**\nSeja $N_0$ o número inicial de átomos radioativos pais de $^{235}\\text{U}$ no momento da cristalização do zircão na erupção vulcânica. O número remanescente de átomos pais é $N_{\\text{U}}$, e o número de átomos filhos radiogênicos formados é $N_{\\text{Pb}} = N_0 - N_{\\text{U}}$.\nFoi dada a razão:\n$$\\frac{N_{\\text{Pb}}}{N_{\\text{U}}} = 3 \\implies \\frac{N_0 - N_{\\text{U}}}{N_{\\text{U}}} = 3 \\implies \\frac{N_0}{N_{\\text{U}}} - 1 = 3 \\implies \\frac{N_0}{N_{\\text{U}}} = 4$$\nIsso significa que restou apenas um quarto ($1/4$) da quantidade original de urânio:\n$$\\frac{N_{\\text{U}}}{N_0} = \\frac{1}{4} = \\left(\\frac{1}{2}\\right)^2$$\nDecorreram exatamente $n = 2$ meias-vidas completas.",
            "**Etapa 2: Cálculo da idade absoluta e correlação estratigráfica relativa.**\nMultiplicando o número de meias-vidas pelo período de meia-vida do $^{235}\\text{U}$:\n$$t = n \\times T_{1/2} = 2 \\times 704 \\text{ milhões de anos} = 1.408 \\text{ milhões de anos} \\text{ (1,408 bilhão de anos)}$$\nPelo Princípio da Superposição dos Estratos Sedimentares de Steno, o estrato sedimentar que abriga o fóssil está fisicamente posicionado abaixo da camada de cinza vulcânica. Portanto, a rocha sedimentar fossilífera foi depositada antes do evento vulcânico: o fóssil possui idade estritamente superior a $1.408$ milhões de anos (pertencente ao Éon Proterozoico)."
        ),
        (
            "Em um ensaio de petrologia experimental com calcário de alta pureza ($\text{CaCO}_3$, massa molar de $100 \\text{ g/mol}$), uma amostra de rocha com massa de $500 \\text{ gramas}$ é completamente atacada com excesso de ácido clorídrico diluído ($\text{HCl}$), segundo a reação esteoquimétrica $\\text{CaCO}_3(s) + 2\\,\\text{HCl}(aq) \\rightarrow \\text{CaCl}_2(aq) + \\text{H}_2\\text{O}(l) + \\text{CO}_2(g)\\uparrow$. Considerando que todo o gás carbônico produzido foi recolhido em um gasômetro laboratorial sob condições normais de temperatura e pressão (CNTP: $T = 273{,}15 \\text{ K}$, $P = 1{,}0 \\text{ atm}$, onde o volume molar de gás ideal é de $22{,}4 \\text{ litros/mol}$), determine o volume total de gás carbônico liberado pela efervescência da rocha:",
            [
                "112 litros de gás carbônico.",
                "22,4 litros de gás carbônico.",
                "500 litros de gás carbônico.",
                "11,2 litros de gás carbônico.",
                "2.240 litros de gás carbônico."
            ],
            "A",
            "**Etapa 1: Determinação do número de mols de carbonato de cálcio atacado.**\nA massa molar do $\\text{CaCO}_3$ é calculada pelas massas atômicas ($Ca = 40$, $C = 12$, $O = 16 \\times 3 = 48$):\n$$M_{\\text{CaCO}_3} = 40 + 12 + 48 = 100 \\text{ g/mol}$$\nO número de mols presente em 500 g de calcário puro é:\n$$n_{\\text{CaCO}_3} = \\frac{m}{M} = \\frac{500 \\text{ g}}{100 \\text{ g/mol}} = 5{,}0 \\text{ mols}$$",
            "**Etapa 2: Cálculo estequiométrico do volume gasoso nas CNTP.**\nPela estequiometria balanceada da reação química, $1 \\text{ mol}$ de $\\text{CaCO}_3$ reage gerando exatamente $1 \\text{ mol}$ de gás carbônico ($\\text{CO}_2$):\n$$n_{\\text{CO}_2} = n_{\\text{CaCO}_3} = 5{,}0 \\text{ mols}$$\nComo nas CNTP cada mol de qualquer gás ideal ocupa o volume fixo de $22{,}4 \\text{ litros}$:\n$$V_{\\text{CO}_2} = n \\times V_m = 5{,}0 \\text{ mols} \\times 22{,}4 \\text{ L/mol} = 112 \\text{ litros}$$\nAssim, o ensaio ácido em 500 g de calcário desprende 112 litros de gás carbônico em vigorosa efervescência."
        ),
        (
            "Em uma bacia sedimentar lacustre do Cretáceo Inferior na Chapada do Araripe (Ceará, Brasil), são encontrados peixes fósseis perfeitamente intactos encerrados em nódulos ou concreções carbonáticas da Formação Santana. Em microscópio eletrônico, paleontólogos constatam a preservação estombante não apenas dos esqueletos ósseos, mas inclusive de fibras musculares estriadas individuais, vasos sanguíneos e filamentos branquiais (fossilização de tecidos moles por fosfatização). Descreva as condições geoquímicas, biológicas e tafonômicas excepcionais que permitiram esse nível de preservação celular milagrosa:",
            [
                "Morte em massa em águas de fundo hipersalinas e anóxicas sem necrófagos, seguida de soterramento rápido sob lamas finas e atividade de bactérias anaeróbias que induziram queda brusca de pH e precipitação ultrarrápida de apatita (fosfato de cálcio) sobre os tecidos moles antes de sua autólise.",
                "Congelamento imediato dos peixes a 100 graus negativos pela passagem de cometas no Ceará.",
                "Transformação dos peixes em granito vulcânico por erupções submarinas de lavas incandescentes.",
                "Infiltração de plástico sintético derretido por dinossauros que embalsamavam animais marinhos.",
                "Secagem dos peixes ao sol em desertos abertos expostos ao ar livre por séculos."
            ],
            "A",
            "**Etapa 1: Ambiente anóxico e supressão da degradação biofísica.**\nNa Formação Santana, estratificações salinas em paleolagunas criaram corpos de água de fundo hipersalinos e rigorosamente desprovidos de oxigênio dissolvido (anóxia com presença de gás sulfídrico, $\text{H}_2\text{S}$). Esse meio hostil impediu a colonização por animais bentônicos e peixes necrófagos que pudessem desmembrar as carcaças e inibiu as bactérias decompositoras aeróbias.",
            "**Etapa 2: A 'Janela Mineral de Medusa' e a fosfatização precoce.**\nSob decomposição anaeróbia restrita por bactérias redutoras de sulfato, os tecidos moles liberaram fósforo e íons amônio, criando um microambiente ácido e super-saturado em fosfatos e cálcio em torno do corpo do peixe. Em questão de semanas (antes que a autólise celular destruísse os sarcômeros), ocorreu a precipitação epitaxial de microcristais de carbonato-fluorapatita (francolita) substituindo as membranas celulares molécula por molécula. A formação rápida de um nódulo calcário rígido selou o fóssil contra o esmagamento mecânico da sobrecarga tectônica, preservando a ultraestrutura muscular em 3D para os dias atuais."
        ),
        (
            "Um bloco cúbico de arenito sedimentar com aresta de $10 \\text{ cm}$ ($0{,}10 \\text{ m}$) e volume de $1 \\text{ litro}$ ($1.000 \\text{ cm}^3$ ou $0{,}001 \\text{ m}^3$) possui porosidade efetiva de $\\phi = 20\\%$ ($0{,}20$). Isso significa que vinte por cento de seu volume interno é constituído por vazios e poros interconectados entre os grãos de quartzo. Se esse bloco for imerso em água subterrânea até saturação completa de todos os seus poros, determine a massa de água aprisionada no interior da rocha e discuta por que as rochas sedimentares porosas operam como os principais aquíferos de água doce e reservatórios de hidrocarbonetos do planeta:",
            [
                "200 gramas de água; os poros interconectados conferem alta permeabilidade, transformando formações de arenito em gigantescas esponjas naturais subterrâneas capazes de armazenar e transmitir grandes vazões de fluidos.",
                "20 gramas de água; a água evapora instantaneamente em contato com os cristais de quartzo.",
                "1.000 gramas de água; a rocha dissolve-se completamente virando lama líquida em segundos.",
                "Zero gramas; rochas sólidas não possuem nenhum poro microscópico em sua estrutura.",
                "5.000 gramas de água; a gravidade comprime a água até quintuplicar sua densidade."
            ],
            "A",
            "**Etapa 1: Cálculo do volume de poros e da massa de água saturada.**\nO volume de poros vazios ($V_{\\text{poros}}$) no bloco de arenito é dado pelo produto do volume total pela porosidade efetiva:\n$$V_{\\text{poros}} = \\phi \\times V_{\\text{total}} = 0{,}20 \\times 1.000 \\text{ cm}^3 = 200 \\text{ cm}^3 = 0{,}20 \\text{ litros}$$\nComo a densidade da água é $\\rho_{\\text{água}} = 1{,}0 \\text{ g/cm}^3$, a massa de água absorvida é:\n$$m_{\\text{água}} = \\rho \\times V_{\\text{poros}} = 1{,}0 \\text{ g/cm}^3 \\times 200 \\text{ cm}^3 = 200 \\text{ gramas}$$",
            "**Etapa 2: Relevância hidrológica e econômica dos aquíferos sedimentares.**\nAo contrário de rochas ígneas e metamórficas compactas (onde a água só circula por raras fraturas mecânicas secundárias), as rochas sedimentares clásticas (arenitos e conglomerados) possuem porosidade primária intergranular de alta conectividade (permeabilidade Darcy). Camadas sedimentares permeáveis confinadas por folhelhos impermeáveis funcionam como monumentais reservatórios naturais de recarga e armazenamento de água potável (como o monumental Sistema Aquífero Guarani na América do Sul) e reservatórios de gás natural e petróleo acumulados sob trapas geológicas."
        ),
        (
            "Em relação à escala de dureza de Mohs (proposta em 1812 pelo mineralogista Friedrich Mohs), analise os dez minerais padrões em ordem crescente de dureza: 1-Talco, 2-Gipsita, 3-Calcita, 4-Fluorita, 5-Apatita, 6-Ortoclásio, 7-Quartzo, 8-Topázio, 9-Coríndon e 10-Diamante. Se um estudante tenta riscar uma lâmina de canivete de aço comum (dureza de Mohs de aproximadamente 5,5) com fragmentos de calcita, fluorita e quartzo, quais serão os resultados experimentais observados e por que o diamante é o mineral mais duro conhecido?",
            [
                "A calcita (3) e a fluorita (4) não riscam a lâmina de aço (são riscadas por ela), enquanto o quartzo (7) risca a lâmina facilmente; o diamante possui dureza 10 porque todos os seus átomos de carbono estão unidos por fortes ligações covalentes sp³ orientadas em tetraedros perfeitos em rede tridimensional densa.",
                "A calcita risca todos os metais conhecidos e o diamante é riscado por qualquer unha humana.",
                "Nenhum dos minerais risca a lâmina de aço porque o ferro é invulnerável a qualquer rocha.",
                "O quartzo quebra em água e a fluorita evapora sob luz visível sem poder riscar o aço.",
                "O diamante é o mais mole de todos por ser formado de grafite de lápis macio."
            ],
            "A",
            "**Etapa 1: Aplicação do princípio empírico do ensaio de risco de Mohs.**\nNa escala de dureza relativa de Mohs, um mineral risca qualquer material de dureza inferior e é riscado por qualquer um de dureza superior:\n- A lâmina de aço possui dureza $\\approx 5{,}5$.\n- A Calcita (dureza 3) e a Fluorita (dureza 4) possuem dureza menor que 5,5: portanto, são incapazes de riscar a lâmina de aço e são riscadas por ela.\n- O Quartzo (dureza 7) possui dureza substancialmente superior à da lâmina: risca facilmente o aço, produzindo um sulco permanente.",
            "**Etapa 2: A física do retículo cristalino do diamante.**\nO diamante situa-se no topo absoluto da escala (dureza 10). Sua resistência mecânica extrema à abrasão superficial decorre de sua química cristalina: cada átomo de carbono encontra-se em hibridização $sp^3$, compartilhando pares de elétrons em quatro ligações covalentes sigma de comprimentos ultra-curtos ($1{,}54 \\text{ Å}$) e elevadíssima energia de ligação ($347 \\text{ kJ/mol}$), dispostas em geometria tetraédrica regular interconectada em uma rede cúbica contínua sem planos de fraqueza fáceis."
        ),
        (
            "Em uma análise estratigráfica, geólogos encontram uma discordância erosiva angular onde camadas de rochas sedimentares marinhas inclinadas a 45 graus estão truncadas em sua superfície superior e cobertas por camadas de arenito perfeitamente horizontais. Aplique os princípios geológicos fundamentais de Steno e James Hutton (Horizontabilidade Original, Deformação Tectônica e Discordância Geológica) para reconstruir a sequência histórica de eventos que gerou essa estrutura:",
            [
                "1) Deposição horizontal original das camadas marinhas mais antigas; 2) Litificação e deformação tectônica (dobramento/inclinação das camadas a 45°); 3) Soerguimento acima do nível do mar e erosão prolongada nivelando o topo; 4) Nova subsidência sob água e deposição horizontal das camadas jovens de arenito sobre a superfície de erosão.",
                "Todas as camadas foram criadas simultaneamente inclinadas em um único dia por meteoritos gigantes.",
                "A gravidade da Terra inverteu-se no Polo Norte entortando as rochas sedimentares sem forças tectônicas.",
                "As camadas de baixo são mais novas que as de cima e foram injetadas de baixo para cima como magma.",
                "O arenito de cima caiu intacto do espaço sideral pousando suavemente sobre a montanha marinha."
            ],
            "A",
            "**Etapa 1: Os princípios fundamentais da estratigrafia clássica.**\n- Pelo Princípio da Horizontabilidade Original de Nicolas Steno, os sedimentos depositam-se sob ação gravitacional em lâminas essencialmente horizontais paralelas à superfície de deposição.\n- Camadas que hoje se encontram inclinadas a $45^\\circ$ não foram depositadas nessa posição: sofreram necessariamente deformação plástica ou basculamento pós-deposicional por tensões tectônicas compressivas ou extensionais.",
            "**Etapa 2: Reconstrução cronológica da discordância angular.**\nA sucessão cronológica dos eventos é:\n1. Sedimentação horizontal dos estratos marinhos inferiores no fundo de uma bacia antiga;\n2. Diagênese das rochas e episódio de orogênese/deformação tectônica que basculou os estratos a $45^\\circ$;\n3. Soerguimento crustal regional e longo período de exposição subaérea, onde intemperismo e erosão aplainaram as bordas inclinadas (formação da superfície de discordância);\n4. Subsidência geológica da região e início de um novo ciclo sedimentar, com deposição horizontal dos arenitos superiores sobre a superfície truncada de erosão. Essa estrutura confirma a imensidão do tempo geológico profundo (*Deep Time*)."
        ),
        (
            "Considere que um bloco de carvão mineral do tipo hulha (rocha sedimentar orgânica fóssil) possui uma densidade aparente de $\\rho = 1{,}35 \\text{ g/cm}^3$ e poder calorífico de $30 \\text{ MJ/kg}$ (megajoules por quilograma). Estime a quantidade total de energia térmica liberada pela queima completa de um volume de $2 \\text{ metros cúbicos}$ ($2 \\text{ m}^3$) desse carvão mineral em uma caldeira termelétrica industrial:",
            [
                "81.000 Megajoules (81 Gigajoules).",
                "2.700 Megajoules.",
                "60 Megajoules.",
                "15.000 Megajoules.",
                "810.000 Gigajoules."
            ],
            "A",
            "**Etapa 1: Conversão da densidade e determinação da massa do carvão.**\nConvertendo a densidade de $\\text{g/cm}^3$ para unidades do Sistema Internacional (SI, $\\text{kg/m}^3$):\n$$\\rho = 1{,}35 \\text{ g/cm}^3 = 1.350 \\text{ kg/m}^3$$\nA massa contida em um volume de $V = 2{,}0 \\text{ m}^3$ de carvão é:\n$$m = \\rho \\times V = 1.350 \\text{ kg/m}^3 \\times 2{,}0 \\text{ m}^3 = 2.700 \\text{ kg}$$",
            "**Etapa 2: Cálculo da energia térmica total liberada.**\nMultiplicando a massa do carvão fóssil pelo seu poder calorífico específico ($P_C = 30 \\text{ MJ/kg}$):\n$$E = m \\times P_C = 2.700 \\text{ kg} \\times 30 \\text{ MJ/kg} = 81.000 \\text{ Megajoules} = 81 \\text{ Gigajoules} = 8{,}1 \\times 10^{10} \\text{ Joules}$$\nEssa energia colossal é fruto da energia solar química capturada pela fotossíntese de florestas tropicais de samambaias soterradas há mais de 300 milhões de anos no Período Carbonífero."
        ),
        (
            "O fenômeno da 'diagênese' mineral em folhelhos ricos em matéria orgânica expostos a temperaturas entre $60^\\circ\\text{C}$ e $150^\\circ\\text{C}$ no interior da crosta terrestre transforma o querogênio em hidrocarbonetos líquidos (a chamada 'Janela de Geração de Petróleo'). Se a bacia for soterrada ainda mais profundamente e a temperatura ultrapassar $150^\\circ\\text{C}$ a $200^\\circ\\text{C}$, qual é a transformação química sofrida pelo óleo e qual recurso energético fóssil passa a ser gerado predominantemente?",
            [
                "As longas cadeias de carbono do petróleo sofrem craqueamento térmico quebrando-se em moléculas leves e voláteis, gerando predominantemente gás natural (metano, $\\text{CH}_4$).",
                "O petróleo solidifica-se em blocos de mármore branco cristalino.",
                "O óleo transforma-se em ouro líquido e escorre para as praias oceânicas.",
                "A matéria orgânica vira vapor de água doce desativando o ciclo das rochas.",
                "O petróleo volta a ser fotossíntese viva transformando-se em árvores de carvalho."
            ],
            "A",
            "**Etapa 1: A Janela de Óleo e a cinética do querogênio.**\nEntre cerca de $60^\\circ\\text{C}$ e $120^\\circ\\text{C}$ (profundidades de 2 a 4 km no gradiente geotérmico médio), a matéria orgânica sedimentar (querogênio dos tipos I e II) atinge a maturação térmica ótima, quebrando macromoléculas em hidrocarbonetos líquidos de cadeia média e longa (óleo cru / petróleo líquido).",
            "**Etapa 2: A Janela de Gás e o craqueamento térmico.**\nCom o aumento do soterramento tectônico acima de 4 km e temperaturas superiores a $150^\\circ\\text{C}$, a energia cinética térmica quebra as ligações carbono-carbono das cadeias líquidas pesadas (craqueamento térmico secundário). Os compostos líquidos fragmentam-se em moléculas orgânicas curtas e altamente estáveis, essencialmente hidrocarbonetos gasosos leves dominados pelo gás metano ($\text{CH}_4$), caracterizando a 'Janela de Gás Seco'."
        ),
        (
            "Em regiões de vulcanismo ativo (como no Havaí ou na Islândia), as lavas basálticas fluidas de baixa viscosidade podem escorrer formando superfícies encordoadas e contorcidas como cordas entrelaçadas, ou blocos quebradiços e angulosos de alta rugosidade. Na vulcanologia internacional, como são denominadas essas duas formas clássicas de escoamento superficial de lavas basálticas?",
            [
                "Lava Pahoehoe (superfície lisa e encordoada) e Lava Aa (superfície áspera, blocosa e espinhosa).",
                "Lava Granítica e Lava Mármore.",
                "Lava Gnaisse e Lava Argila.",
                "Lava Sedimentar e Lava Metamórfica.",
                "Lava Hidrotermal e Lava Fóssil."
            ],
            "A",
            "**Etapa 1: Definição e dinâmica da Lava Pahoehoe.**\nPahoehoe (termo havaiano) caracteriza derrames de lavas basálticas muito quentes ($> 1100^\\circ\\text{C}$) e extremamente fluidas. Conforme a superfície externa resfria-se formando uma fina película elástica e plástica, a lava líquida subjacente continua a fluir, enrugando e retorcendo a casca superior em dobras curvilíneas semelhantes a cordas trançadas ou tripas lisas.",
            "**Etapa 2: Definição e dinâmica da Lava Aa.**\nÀ medida que o fluxo basáltico perde calor, resfria-se e perde gases dissolvidos, sua viscosidade cresce consideravelmente. O movimento contínuo da lava pastosa interna quebra e esmaga a crosta endurecida superficial em blocos pontiagudos, ásperos e denteados (brecha de fluxo), gerando a textura fragmentária rugosa conhecida internacionalmente pelo termo polinésio 'Aa'."
        ),
        (
            "A extinção do Permiano-Triássico (há cerca de 252 milhões de anos), conhecida como 'A Grande Agonia' (*The Great Dying*), foi a mais devastadora de toda a história biológica da Terra, dizimando mais de 90% de todas as espécies marinhas e 70% das espécies terrestres. Qual fenômeno magmático e vulcânico colossal ocorrido no continente asiático é amplamente apontado como a causa primária desse colapso da biosfera registrado nas rochas sedimentares globais?",
            [
                "A erupção dos Trapps Siberianos: gigantescos derrames continentais de basalto que queimaram extensas jazidas de carvão e evaporitos, liberando trilhões de toneladas de $\\text{CO}_2$ e metano, desencadeando aquecimento global catastrófico, chuva ácida severa e anóxia oceânica generalizada.",
                "A queda de um satélite artificial soviético no centro da cidade de Moscou.",
                "O congelamento instantâneo de todos os vulcões do mundo pela queda da Lua nos trópicos.",
                "A transformação de toda a água salgada dos oceanos em granito maciço em 24 horas.",
                "A ausência completa de luz solar causada por uma tempestade de areia na Bacia do Paraná."
            ],
            "A",
            "**Etapa 1: A escala astronômica do magmatismo dos Trapps da Sibéria.**\nNo final do Permiano, uma superpluma mantélica irrompeu na crosta da Sibéria, expelindo mais de 3 a 5 milhões de quilômetros cúbicos de lavas basálticas por fissuras vulcânicas ao longo de centenas de milhares de anos (as Grandes Províncias Ígneas / LIPs).",
            "**Etapa 2: Cascata biogeoquímica de extinção em massa.**\nO magma incandescente atravessou e calcinou ricas bacias sedimentares contendo espessas camadas de carvão mineral, folhelhos e evaporitos, volatilizando e injetando quantidades monumentais de dióxido de carbono, metano e dióxido de enxofre na atmosfera. Essa forçante climática provocou aquecimento global brutal ($> 8-10^\\circ\\text{C}$), chuvas ácidas sulfúricas globais, acidificação dos mares e estagnação da circulação termoalina com desoxigenação severa das águas profundas (euxinia por gás sulfídrico), colapsando a biosfera marinha e terrestre em escala planetária."
        ),
        (
            "Em relação ao metamorfismo de alta pressão e baixa temperatura característico de zonas de subducção oceânica profunda, qual rocha metamórfica de coloração azulada exuberante (composta pelo anfibólio sódico glaucofano) serve como 'fóssil geodinâmico' comprovando a existência de antigas trincheiras de colisão oceânica?",
            [
                "Xisto Azul (facies xisto azul).",
                "Granito róseo fanerítico.",
                "Mármore dolomítico branco.",
                "Arenito eólico amarelo.",
                "Basalto vesicular escuro."
            ],
            "A",
            "**Etapa 1: O gradiente termobarométrico anômalo de subducção.**\nNas zonas de subducção, a placa oceânica fria e hidratada mergulha rapidamente para as profundezas do manto. Como as rochas conduzem calor lentamente, a rocha atinge pressões esmagadoras (0,8 a 1,5 GPa, profundidades de 25 a 50 km) antes de ter tempo de aquecer-se, gerando uma trajetória metamórfica exclusiva de altíssima pressão e baixa temperatura ($200-450^\\circ\\text{C}$).",
            "**Etapa 2: Cristalização do glaucofano e a rocha Xisto Azul.**\nSob essas condições geotérmicas extremas, minerais hidratados máficos do basalto da crosta oceânica recristalizam-se na presença de sódio, formando o mineral glaucofano (um anfibólio de cor azul intensa) e lawsonita, originando a rocha denominada Xisto Azul. Sua presença em cordilheiras montanhosas (como nos Alpes ou nas cordilheiras do Pacífico) constitui a prova cabal da ocorrência de subducção oceânica pretérita com posterior exumação tectônica."
        ),
        (
            "O âmbar fóssil com insetos perfeitamente preservados ocorre em diversas bacias sedimentares do mundo, com destaque para a região do Mar Báltico e da República Dominicana. Sob o ponto de vista químico e molecular, qual é a transformação que a resina vegetal fluida sofre para se transformar em âmbar insolúvel rígido ao longo de dezenas de milhões de anos?",
            [
                "Polimerização radicalar em cadeia e reticulação cruzada contínua de terpenos e ácidos carboxílicos da resina vegetal, expulsando compostos voláteis e formando uma matriz macromolecular tridimensional insolúvel em solventes orgânicos comuns.",
                "Fusão da resina em magma basáltico a 1500 graus Celsius sob vácuo lunar.",
                "Transformação da seiva vegetal em vidro de quartzo inorgânico de dióxido de silício puro.",
                "Dissolução total da resina em água salgada restando apenas o exoesqueleto de ferro do inseto.",
                "Ação de bactérias aeróbias que cobrem a resina com gesso de calcita sedimentar."
            ],
            "A",
            "**Etapa 1: A química dos terpenos na resina vegetal original.**\nÁrvores coníferas e leguminosas ancestrais secretavam resinas líquidas viscosas como mecanismo de defesa contra insetos e fungos, formadas por misturas complexas de hidrocarbonetos terpênicos monoméricos, diterpenos e sesquiterpenos com ligações duplas reativas.",
            "**Etapa 2: Polimerização e maturação em âmbar geológico.**\nAo longo de milhões de anos soterrada em sedimentos finos anóxicos, a resina passa pelo estágio intermediário de copal. Sob calor e pressão geotérmicos brandos contínuos, os monômeros terpênicos sofrem polimerização oxidativa lenta e formação de ligações cruzadas intramoleculares extensas (reticulação covalente), convertendo o material em uma rede polimérica de altíssima massa molecular, termicamente estável, insolúvel e infusível: o âmbar fóssil autêntico."
        ),
        (
            "Em um perfil geológico de campo, um geólogo identifica que uma rocha sedimentar arenosa foi cortada verticalmente por um filão ou dique reto de basalto escuro. Posteriormente, uma falha geológica de cisalhamento cortou tanto o arenito quanto o dique basáltico, deslocando as metades por 5 metros. Utilizando o Princípio das Relações de Corte e Intersecção da Estratigrafia, estabeleça a cronologia relativa rigorosa dos três eventos geológicos:",
            [
                "1º Evento (mais antigo): Deposição e litificação do arenito sedimentar; 2º Evento: Intrusão magmática ígnea do dique de basalto cortando o arenito; 3º Evento (mais recente): Ativação da falha tectônica que cortou e deslocou conjuntamente o arenito e o dique basáltico.",
                "1º Evento: A falha tectônica ocorreu no ar vazio; 2º Evento: O basalto formou-se antes de qualquer rocha existir; 3º Evento: O arenito foi depositado em volta da falha.",
                "Todos os três eventos ocorreram simultaneamente no mesmo segundo durante um terremoto cretáceo.",
                "1º Evento: O dique de basalto surgiu primeiro flutuando no mar; 2º Evento: O arenito brotou do solo; 3º Evento: A falha sumiu com as rochas.",
                "A idade relativa não pode ser determinada, pois a geologia exige datação radiométrica por satélites para qualquer tipo de falha."
            ],
            "A",
            "**Etapa 1: O Princípio das Relações de Corte formulado por James Hutton e Charles Lyell.**\nO princípio estratigráfico do corte postula que qualquer feição geológica que corta, trunca ou deforma outra estrutura geológica é necessariamente mais jovem do que a feição que foi cortada. Uma rocha ou estrutura precisa existir fisicamente antes de poder ser atravessada ou deslocada.",
            "**Etapa 2: Dedução da sequência temporal passo a passo.**\n1. O arenito é cortado pelo dique basáltico: portanto, o arenito sedimentar teve que ser depositado e consolidado primeiro (é a estrutura mais antiga do conjunto);\n2. O magma do dique de basalto ascendeu em uma fissura vertical, cortando e termometamorfoseando a borda do arenito: o dique é mais jovem que o arenito;\n3. A falha geológica corta e desloca tanto o estrato de arenito quanto o próprio corpo do dique basáltico por 5 metros: logo, a movimentação da falha é o evento mais recente de todos, tendo ocorrido após a solidificação completa do dique."
        ),
        (
            "Qual é o significado biológico e evolutivo dos chamados 'Fósseis de Transição' no registro fóssil das rochas sedimentares, com exemplos célebres como o *Archaeopteryx lithographica* (do Jurássico da Alemanha) e o *Tiktaalik roseae* (do Devoniano do Canadá)?",
            [
                "Apresentam uma combinação de características anatômicas ancestrais e derivadas entre dois grandes grupos biológicos distintos, fornecendo evidência direta empírica da evolução biológica e das transições macroevolutivas (como a transição de peixes sarcopterígeos para tetrápodes e de dinossauros terópodes para aves).",
                "Comprovam que todas as espécies de animais atuais surgiram de uma única vez em rochas ígneas sem ancestrais.",
                "São fósseis de animais artificiais que foram enterrados por paleontólogos para enganar o público.",
                "Demonstram que as aves surgiram de baleias marinhas soterradas em geleiras polares.",
                "São fósseis de organismos que sofreram mutações espontâneas por raios laser na estratosfera."
            ],
            "A",
            "**Etapa 1: Definição morfológica e cladística de um táxon de transição.**\nNa biologia evolutiva e paleontologia, um fóssil de transição (ou forma intermediária) exibe uma constelação em mosaico de caracteres morfológicos primitivos (plesiomórficos) compartilhados com seu grupo ancestral e caracteres novos (apomórficos) compartilhados com seu grupo descendente.",
            "**Etapa 2: Análise dos exemplos clássicos de transição anatômica.**\n- O *Archaeopteryx lithographica* (150 Ma, Jurássico de Solnhofen): exibe dentes afiados em alvéolos, cauda óssea longa com vértebras e garras nos dedos anteriores (típicos de dinossauros terópodes dromeossaurídeos), combinados com asas aerodinâmicas bem desenvolvidas com penas de voo assimétricas e fúrcula (caracteres de aves modernas), comprovando a origem terópode das aves.\n- O *Tiktaalik roseae* (375 Ma, Devoniano): possui escamas e brânquias de peixe, mas apresenta pescoço articulado móvel livre dos ombros, costelas de suporte pulmonar e ossos homólogos no membro anterior (úmero, rádio, ulna e proto-punho capaz de sustentar peso), documentando a conquista pioneira do meio terrestre pelos vertebrados tetrápodes."
        ),
        (
            "O fenômeno do intemperismo esferoidal (ou 'disjunção concêntrica'), muito frequente em maciços de granito e diabásio expostos em climas tropicais úmidos como no Brasil, esculpe grandes matacões arredondados na paisagem. Qual é a física e a química desse processo de desgaste geológico?",
            [
                "A água da chuva e os ácidos orgânicos infiltram-se por uma rede tridimensional de fraturas ortogonais (diaclases) da rocha; como as quinas e arestas dos blocos possuem maior área superficial exposta por volume, elas intemperizam-se quimicamente duas a três vezes mais rápido que as faces planas, arredondando gradativamente os blocos em esferas.",
                "O granito amolece com a luz solar e rola pelas montanhas como uma bola de neve mineral.",
                "Os pássaros bicam os cantos afiados das pedras para afiar seus bicos até deixá-las redondas.",
                "A gravidade da Terra atrai as arestas dos blocos puxando os cantos para o núcleo líquido.",
                "As rochas arredondadas caíram intactas do cinturão de asteroides como esferas prontas."
            ],
            "A",
            "**Etapa 1: Geometria de ataque químico e relação área/volume.**\nQuando uma rocha ígnea maciça é aliviada de sua sobrecarga litostática por erosão, ela sofre fraturamento mecânico por expansão elástica formando diaclases que dividem a rocha em blocos cúbicos ou paralelepipédicos. Em um cubo, as quinas e arestas oferecem uma proporção substancialmente maior de área superficial de contato exposta à água intersticial por unidade de massa do que as faces planas.",
            "**Etapa 2: O processo esferoidal contínuo.**\nA hidrólise e oxidação dos feldspatos e biotitas atuam preferencialmente e com maior velocidade nas esquinas e bordas, convertendo minerais primários em argilominerais expansivos que descamam concavamente em camadas sucessivas (como as cascas de uma cebola). Com o avanço do tempo geológico, o perfil geométrico cúbico é sistematicamente suavizado e aplainado até a formação dos clássicos matacões esféricos isolados encontrados em topos de morros e campos de tômbolos tropicais."
        ),
        (
            "A técnica analítica de paleontologia molecular denominada 'Tempo de Degradação Térmica do DNA' estabelece que a molécula de ácido desoxirribonucleico (DNA) possui uma meia-vida química máxima de aproximadamente 521 anos sob temperatura de $13{,}1^\\circ\\text{C}$. Mesmo mantido em congelamento ótimo contínuo no permafrost (a $-5^\\circ\\text{C}$), todas as ligações fosfodiéster do DNA quebram-se e degradam-se completamente em fragmentos ilegíveis em menos de 6,8 milhões de anos. Com base nessa fronteira biológica e molecular fundamental, discuta a impossibilidade científica de clonar dinossauros fósseis a partir de sangue fossilizado preservado em mosquitos em âmbar do Cretáceo (extintos há mais de 66 milhões de anos):",
            [
                "Os fósseis de dinossauros possuem mais de 66 milhões de anos, idade cerca de dez vezes superior ao limite físico de estabilidade química das ligações do DNA; portanto, qualquer molécula de DNA original foi inteiramente destruída por hidrólise e radiação de fundo, restando apenas polímeros minerais e traços químicos desprovidos de código genético.",
                "Dinossauros não possuíam DNA em suas células, mas sim cristais de basalto que não se reproduzem.",
                "O âmbar destrói o DNA no primeiro minuto de contato por ser um ácido sulfúrico vegetal concentrado.",
                "A clonagem só é impossível porque não existem microscópios com aumento suficiente para enxergar um dinossauro.",
                "O sangue fossilizado se transforma em mercúrio líquido venenoso que impede a leitura genética moderna."
            ],
            "A",
            "**Etapa 1: A instabilidade termodinâmica espontânea da macromolécula de DNA.**\nAo contrário de minerais de fosfato de cálcio que persistem por centenas de milhões de anos por cristalização inorgânica, os polímeros biológicos de ácidos nucleicos estão sujeitos à degradação pós-morte espontânea: hidrólise contínua das ligações fosfodiéster do esqueleto açúcar-fosfato, despurinação espontânea e danos cumulativos induzidos pela radiação cósmica e gama natural das rochas sedimentares circundantes.",
            "**Etapa 2: A barreira temporal intransponível do limite Cretáceo.**\nExperimentos rigorosos de cinemática química fóssil (como os de Allentoft et al., 2012) demonstram que, mesmo nas condições geológicas mais ideais possíveis de anóxia e preservação em âmbar ou gelo, o DNA decompõe-se em nucleotídeos isolados e oligômeros irreconhecíveis em no máximo algumas centenas de milhares a alguns milhões de anos (limite absoluto teórico inferior a 6,8 Ma). Como os dinossauros não avianos extinguiram-se há 66 milhões de anos (uma escala de tempo quase dez vezes maior que o limite biofísico de sobrevivência do DNA), é biologicamente impossível recuperar genomas funcionais para clonagem, confirmando que *Jurassic Park* é ficção científica pura."
        ),
        (
            "Em relação à exploração de combustíveis fósseis no litoral brasileiro, a monumental província geológica do 'Pré-Sal' (localizada nas Bacias de Santos e Campos a milhares de metros abaixo do nível do mar) apresenta uma sequência estratigráfica singular. Qual é o papel litológico desempenhado pela espessa camada de 'sal' (rocha sedimentar evaporítica) que permitiu o aprisionamento e preservação de volumes gigantescos de petróleo em rochas calcárias subjacentes?",
            [
                "A camada de sal atua como uma rocha selante (ou trapa) impermeável perfeita com comportamento plástico que se deforma sem fraturar, bloqueando a ascensão vertical do petróleo e impedindo seu escape para a água do oceano.",
                "O sal produziu o petróleo por fotossíntese subterrânea na escuridão do fundo do mar.",
                "A camada de sal é uma rocha vulcânica incandescente que mantém o petróleo em ebulição contínua.",
                "O sal dissolveu a água do mar para abrir um túnel seco de ar até o centro do planeta.",
                "A camada de sal atua atraindo magneticamente o carbono do petróleo através de íons de sódio puro."
            ],
            "A",
            "**Etapa 1: A arquitetura de um sistema petrolífero completo.**\nPara a acumulação econômica de hidrocarbonetos, é indispensável a convergência temporal de quatro elementos geológicos:\n1. Rocha geradora (folhelhos lacustres ricos em matéria orgânica);\n2. Rocha reservatório (calcários microbianos porosos com alta permeabilidade);\n3. Rocha selante impermeável;\n4. Trapa estrutural ou estratigráfica que confine os fluidos sob pressão.",
            "**Etapa 2: As propriedades selantes extraordinárias das rochas evaporíticas.**\nDurante a abertura do Oceano Atlântico no Cretáceo, mares rasos confinados sob evaporação extrema depositaram uma camada colossal de evaporitos (halita e anidrita) com mais de 2.000 metros de espessura. Sob as altas pressões e temperaturas do fundo marinho, as rochas salinas exibem reologia plástica (fluência dúctil): deformam-se e fluem sob tensão sem abrir fraturas permeáveis abertas, comportando-se como uma selagem hermética incomparável que reteve o petróleo leve e gás aprisionados nos carbonatos microbianos por mais de 100 milhões de anos."
        ),
        (
            "Durante a Era Mesozoica, grandes bacias continentais na América do Sul e na África registraram extensos desertos de dunas com clima hiperárido. O arenito de dunas eólicas (como o Arenito Botucatu, no Brasil) exibe uma estrutura sedimentar diagnóstica muito característica denominada 'Estratificação Cruzada de Grande Porte'. Explique como o deslocamento de dunas eólicas sob a ação dos ventos pretéritos gerou essas camadas inclinadas truncadas preservadas nas rochas:",
            [
                "Os grãos de areia transportados por saltação pelo vento sobem pela face de barlavento suave da duna e deslizam por gravidade pela face de sotavento íngreme (ângulo de repouso de 30° a 34°); a migração sucessiva das dunas soterra as bases dessas lâminas inclinadas, originando leques de estratos entrecruzados.",
                "O vento escavava túneis retos dentro das pedras de basalto que se enchiam de poeira de carvão.",
                "A água da chuva congelava em placas verticais que derretiam deixando apenas o sal mineral.",
                "Os dinossauros cavavam tocas geométricas em formato de X que endureciam em quartzito puro.",
                "O campo magnético da Terra dobrava os grãos de ferro fazendo a rocha crescer em espiral vertical."
            ],
            "A",
            "**Etapa 1: Cinemática do transporte eólico e o ângulo de repouso.**\nEm um ambiente desértico, a força de arraste do vento impulsiona os grãos de areia quartzoza por saltação ao longo da encosta suave voltada contra o vento (face de barlavento). Ao atingirem a crista da duna, os grãos caem e acumulam-se na face protegida do vento (face de sotavento), formando lâminas inclinadas instáveis no ângulo de atrito interno crítico da areia seca (ângulo de repouso de cerca de $30^\circ$ a $34^\circ$).",
            "**Etapa 2: Migração e preservação estratigráfica em estratos cruzados.**\nConforme o vento continua soprando na mesma direção predominante, as dunas avançam e migram lateralmente sobre suas próprias bases. A passagem de dunas sucessivas erode o topo da duna anterior e deposita novos pacotes inclinados sobre a superfície de corte erosivo. O resultado preservado na rocha sedimentar consolidada são monumentais pacotes de lâminas de arenito inclinadas que truncam e intersectam outras lâminas em ângulos contrastantes (estratificação cruzada acanalada ou planar de grande porte), permitindo aos geólogos reconstruir a direção exata e a intensidade dos paleoventos que sopravam no planeta há 130 milhões de anos."
        ),
        (
            "Em relação à extinção dos dinossauros no final do Cretáceo (limite K-Pg, 66 Ma), uma das evidências físicas mais contundentes do impacto de um asteroide extraterrestre na cratera de Chicxulub (Península de Yucatán, México) encontrada nas camadas sedimentares de todo o mundo é a presença de 'Quartzo de Choque' (*Shocked Quartz*) e microtéctitos (esférulas de vidro). Sob a perspectiva da mineralogia de deformação extrema, o que é o quartzo de choque e por que ele não pode ser produzido por vulcanismo comum ou falhas tectônicas terrestres?",
            [
                "São grãos de quartzo microscópicos contendo múltiplos conjuntos de lamelas de deformação planar paralelas extremamente finas (PDFs) geradas exclusivamente por pressões de choque de ondas de choque de impacto de hipervelocidade superiores a 10 a 30 Gigapascais (incompatíveis com o vulcanismo normal).",
                "São cristais de quartzo que explodem sozinhos ao entrar em contato com a água salgada do mar.",
                "São pedras de quartzo que foram cozidas por bactérias de solo para produzir ácido desoxirribonucleico.",
                "São cristais de diamante que perderam seus átomos de carbono virando sílica comum transparente.",
                "São fragmentos de vidro fabricados por povos antigos que habitavam as cavernas cretáceas."
            ],
            "A",
            "**Etapa 1: A física das ondas de choque em impactos cósmicos de hipervelocidade.**\nQuando um asteroide com cerca de 10 a 15 km de diâmetro atinge a Terra a mais de $20 \\text{ km/s}$ ($72.000 \\text{ km/h}$), sua energia cinética monumental é dissipada instantaneamente na forma de uma onda de choque de pressão compressiva transitória colossal ($> 10 \\text{ a } 50 \\text{ GPa}$, ou seja, centenas de milhares de atmosferas em fração de microsegundos).",
            "**Etapa 2: As Lamelas de Deformação Planar (PDFs) no quartzo.**\nO quartzo comum não possui planos de clivagem fáceis. Sob a passagem dessa colossal onda de choque de hipervelocidade, a rede cristalina do quartzo sofre fraturamento e amorfização vítrea plástica em múltiplos conjuntos de planos cristalográficos paralelos e interdigitados rigorosamente alinhados com espaçamento submicrométrico (as *Planar Deformation Features* ou PDFs). As pressões máximas geradas por processos magmáticos e erupções vulcânicas explosivas normais da Terra não ultrapassam alguns décimos de GPa, sendo termodinamicamente incapazes de criar quartzo de choque com múltiplos conjuntos de PDFs. A presença universal desse mineral nas argilas do limite K-Pg é o selo irrefutável de colisão cósmica extraterrestre."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")

    # Geração das questões
    # Nível Básico
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI12 | dificuldade: basico | objeto: tipos-de-rochas-registro-fossil -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")

    # Nível Intermediário
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI12 | dificuldade: intermediario | objeto: tipos-de-rochas-registro-fossil -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")

    # Nível Difícil
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI12 | dificuldade: dificil | objeto: tipos-de-rochas-registro-fossil -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append("- **Etapa 1:** " + et1)
        lines.append("- **Etapa 2:** " + et2)
        lines.append("")

    lines.append("## Referências")
    lines.append("- BENTON, Michael J. Paleontologia dos Vertebrados. 3. ed. São Paulo: Atheneu, 2008.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- KLEIN, Cornelis; DUTROW, Barbara. Manual de Ciência dos Minerais. 23. ed. Porto Alegre: Bookman, 2012.")
    lines.append("- PRESS, Frank; SIEVER, Raymond; GROTZINGER, John; JORDAN, Thomas H. Para Entender a Terra. 4. ed. Porto Alegre: Bookman, 2006.")
    lines.append("- TEIXEIRA, Wilson; FAIRCHILD, Thomas Rich; TOLEDO, Maria Cristina Motta de; TAIOLI, Fabio. Decifrando a Terra. 2. ed. São Paulo: Companhia Editora Nacional, 2009.")
    lines.append("")

    # Salva no arquivo temporário
    draft_path = "temp_draft.md"
    content = "\n".join(lines) + "\n"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Rascunho salvo em {draft_path}. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

    # Executa o validador oficial Educamob
    target_path = "content/fundamental-2/6-ano/ciencias/cap-11-rochas-registro-fossil/ebooks/ef06ci12-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_path, target_path]
    print(f"Executando validador: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print("OUTPUT DO VALIDADOR:")
    print(result.stdout)
    if result.stderr:
        print("ERRO / STDERR:")
        print(result.stderr)
        
    print(f"Exit code: {result.returncode}")
    return result.returncode

if __name__ == "__main__":
    create_cap11_questions()

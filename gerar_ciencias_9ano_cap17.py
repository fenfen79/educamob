# -*- coding: utf-8 -*-
"""
Script de geração da Lista de Exercícios para Ciências - 9º Ano - Cap 17:
Astronomia cultural e vida fora da Terra (EF09CI17)
60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis em duas etapas)
"""

hab = "EF09CI17"
obj = "Astronomia cultural e vida fora da Terra"
ebook_rel = "content/fundamental-2/9-ano/ciencias/cap-17-astronomia-cultura-vida-fora-da-terra/ebooks/ef09ci17.md"

basicas = [
    (
        "Ao investigar a relação histórica e antropológica entre a humanidade e o cosmos, os pesquisadores estudam como povos originários interpretavam o firmamento para organizar seus calendários agrícolas e rituais. Como se denomina o ramo interdisciplinar da ciência que investiga essas práticas?",
        "Astrologia zodiacal contemporânea.",
        "Astronomia cultural (ou Etnoastronomia).",
        "Geofísica de prospecção petrolífera.",
        "Cosmologia quântica de cordas.",
        "B",
        "A astronomia cultural ou etnoastronomia estuda o conhecimento astronômico, mitos celestes e usos práticos do céu por diferentes povos e civilizações tradicionais ao longo da história."
    ),
    (
        "Diferente da tradição ocidental greco-romana que desenhava constelações conectando apenas pontos brilhantes de estrelas, os povos indígenas brasileiros, notadamente os Tupi-Guarani, destacavam-se por qual singularidade observacional?",
        "Desenhavam figuras geométricas exclusivamente nos polos celestes invisíveis.",
        "Utilizavam tanto estrelas quanto as impressionantes manchas escuras de poeira interestelar da Via Láctea para delinear suas constelações.",
        "Proibiam qualquer observação noturna do céu por motivos religiosos.",
        "Identificavam apenas as luas de Júpiter por meio de telescópios de bambu.",
        "B",
        "A astronomia tupi-guarani reconhecia magníficas constelações formadas pelas nebulosas escuras de absorção da Via Láctea, como a monumental Constelação da Ema (Guyra Nhandu)."
    ),
    (
        "Na tradição astronômica tupi-guarani, o surgimento da monumental Constelação da Ema (Guyra Nhandu) a leste no início da noite durante a segunda quinzena de junho é um marcador sazonal fundamental. Qual estação do ano seu aparecimento anuncia para os povos do sul e sudeste do Brasil?",
        "O início da primavera chuvosa.",
        "O início do inverno (estação de seca e frio no centro-sul).",
        "O auge do verão tropical úmido.",
        "O período de degelo das calotas polares terrestres.",
        "B",
        "O surgimento da Ema no horizonte leste ao anoitecer em meados de junho anunciava para os indígenas a chegada do solstício de inverno e o início da estação de estiagem no centro-sul brasileiro."
    ),
    (
        "Qual constelação indígena tupi-guarani surge no horizonte leste ao anoitecer em meados de dezembro, marcando para os povos nativos o início do verão e a chegada da estação das chuvas?",
        "Constelação do Escorpião Celeste.",
        "Constelação do Homem Velho (Tuilhu).",
        "Constelação da Anta do Norte.",
        "Constelação do Beija-Flor Astral.",
        "B",
        "A Constelação do Homem Velho (formada pelas estrelas de Órion e Touro) surge a leste em dezembro, sinalizando o início do verão no sul e a estação chuvosa no norte brasileiro."
    ),
    (
        "A ciência multidisciplinar contemporânea que investiga a origem, evolução, distribuição espacial e o futuro da vida no Universo, tanto na Terra quanto fora dela, é denominada:",
        "Astrobiologia (ou Exobiologia).",
        "Geologia isotópica submarina.",
        "Física nuclear de altas energias.",
        "Antropologia forense aplicada.",
        "A",
        "A astrobiologia integra biologia, química, física, astronomia e geociências para compreender os limites da vida e buscar bioassinaturas em outros mundos."
    ),
    (
        "Ao buscar planetas rochosos capazes de abrigar vida semelhante à terrestre, os astrônomos priorizam a presença de uma substância fundamental em estado líquido na superfície. Qual é essa substância solvente?",
        "Metano líquido concentrado.",
        "Água líquida.",
        "Ácido sulfúrico anidro.",
        "Mercúrio metálico puro.",
        "B",
        "A água líquida é considerada o solvente universal essencial para a bioquímica conhecida, facilitando reações químicas complexas devido à sua polaridade e ampla faixa de temperatura estável."
    ),
    (
        "O que representa o conceito de 'Zona Habitável' (ou Zona de Habitabilidade Circunstelar) em torno de uma estrela hospedeira?",
        "A área ao redor de um telescópio espacial onde os astronautas podem caminhar em segurança.",
        "A faixa orbital ao redor da estrela onde as temperaturas permitem a existência de água líquida na superfície de um planeta rochoso com atmosfera.",
        "O limite exterior da galáxia onde a gravidade solar impede o surgimento de cometas.",
        "A região equatorial da Lua onde a radiação cósmica é totalmente bloqueada.",
        "B",
        "A Zona Habitável é a região orbital onde a irradiação da estrela central é adequada para que um planeta com atmosfera sustente água líquida em sua superfície sem congelar ou evaporar completamente."
    ),
    (
        "Planetas que orbitam outras estrelas situadas fora do nosso próprio Sistema Solar são classificados na astronomia moderna como:",
        "Planetas telúricos primordiais.",
        "Exoplanetas (ou planetas extrassolares).",
        "Meteoroides de longo período.",
        "Cometas errantes hiperbólicos.",
        "B",
        "Exoplanetas são quaisquer planetas que orbitam estrelas diferentes do Sol, com milhares já confirmados por missões espaciais como Kepler e TESS."
    ),
    (
        "Qual método observacional de detecção de exoplanetas baseia-se na medição da minúscula e periódica diminuição no brilho aparente de uma estrela quando um planeta passa na frente de seu disco luminoso?",
        "Método da Imagem Direta com coronógrafo.",
        "Método do Trânsito Planetário.",
        "Método da Microlente Gravitacional de Einstein.",
        "Método da Velocidade Radial por Efeito Doppler.",
        "B",
        "O método do trânsito registra a sutil queda de luminosidade (curva de luz) causada pelo bloqueio parcial da luz estelar quando o exoplaneta transita entre a estrela e o observador."
    ),
    (
        "Microrganismos terrestres capazes de sobreviver, proliferar e completar seus ciclos metabólicos em condições ambientais extremas de temperatura, acidez, salinidade ou radiação são denominados:",
        "Organismos mesófilos comuns.",
        "Extremófilos.",
        "Parasitas intracelulares obrigatórios.",
        "Protozoários saprófitos terrestres.",
        "B",
        "Extremófilos (termófilos, halófilos, acidófilos, etc.) fornecem modelos fundamentais na astrobiologia, comprovando que a vida pode prosperar em nichos ambientais outrora considerados inóspitos."
    ),
    (
        "A lua Europa, que orbita o gigante gasoso Júpiter, é considerada um dos locais mais promissores na busca por vida microbiana extraterrestre no Sistema Solar porque possui:",
        "Florestas fossilizadas de silicato na superfície externa.",
        "Um imenso oceano global de água líquida oculto sob uma espessa crosta de gelo superficial.",
        "Camadas de ozônio que bloqueiam integralmente os raios cósmicos de Júpiter.",
        "Vulcões de lava basáltica quente com rios de hidrocarbonetos líquidos.",
        "B",
        "Europa abriga um oceano subsuperficial com mais água líquida que todos os oceanos da Terra combinados, aquecido internamente por marés gravitacionais geradas por Júpiter."
    ),
    (
        "Qual lua do planeta Saturno exibe espetaculares gêiseres criovulcânicos no polo sul que expelem vapor de água, sais minerais e moléculas orgânicas simples diretamente para o espaço?",
        "Mimas.",
        "Encélado.",
        "Fobos.",
        "Tritão.",
        "B",
        "A sonda Cassini confirmou que Encélado possui um oceano subglacial salgado e fontes hidrotermais ativas, cujas plumas de vapor de água e compostos orgânicos são ejetadas por fraturas no polo sul."
    ),
    (
        "No estudo de atmosferas de exoplanetas distantes, os astrônomos buscam assinaturas espectroscópicas de gases cuja presença combinada possa indicar atividade biológica. Como esses marcadores atmosféricos são chamados?",
        "Tecnossinaturas de rádio amador.",
        "Bioassinaturas.",
        "Linhas de Fraunhofer de absorção de ferro.",
        "Radiações síncrotron de magnetosfera.",
        "B",
        "Bioassinaturas são substâncias, elementos ou fenômenos químicos (como a coexistência anômala de oxigênio e metano) que fornecem evidências científicas sólidas de processos biológicos passados ou presentes."
    ),
    (
        "A bactéria terrestre *Deinococcus radiodurans* é amplamente estudada em experimentos de astrobiologia e sobrevivência no espaço exterior por qual habilidade extraordinária?",
        "Por produzir oxigênio através de fusão nuclear em seu citoplasma.",
        "Por suportar doses extremas de radiação ionizante e dessecação quase total, reparando seu DNA fragmentado em poucas horas.",
        "Por nadar em lagos de ácido sulfúrico concentrado acima de 500 °C.",
        "Por se alimentar exclusivamente de rochas lunares basálticas ricas em titânio.",
        "B",
        "*Deinococcus radiodurans* suporta milhares de vezes a dose letal de radiação humana e o vácuo espacial graças a enzimas ultraeficientes de reparo de quebras duplas em seu genoma, sendo modelo para estudos de panspermia."
    ),
    (
        "Qual elemento químico é a espinha dorsal de todas as moléculas orgânicas vitais da bioquímica terrestre devido à sua notável capacidade de formar quatro ligações covalentes estáveis?",
        "Silício metálico.",
        "Carbono.",
        "Enxofre inorgânico.",
        "Hélio gasoso nobre.",
        "B",
        "O carbono é a base da vida conhecida devido à sua tetravalência, permitindo construir longas cadeias, anéis aromáticos e estruturas tridimensionais complexas como DNA, proteínas e carboidratos."
    ),
    (
        "O projeto científico internacional denominado SETI (Search for Extraterrestrial Intelligence) concentra seus esforços observacionais em qual estratégia de busca?",
        "Na captura de naves alienígenas por meio de radares militares terrestres.",
        "No monitoramento sistemático de frequências de rádio e pulsos de laser óptico no espaço em busca de sinais artificiais tecnológicos.",
        "No envio de astronautas em viagens interestelares de ida para o centro galáctico.",
        "Na análise microscópica de amostras de solo coletadas no fundo da Fossa das Marianas.",
        "B",
        "O SETI utiliza radiotelescópios e observatórios ópticos para vasculhar o espectro eletromagnético em busca de emissões não-naturais (tecnossinaturas) transmitidas por civilizações tecnologicamente desenvolvidas."
    ),
    (
        "Em 1961, o astrônomo Frank Drake formulou uma célebre equação probabilística com múltiplos fatores multiplicativos (taxa de formação estelar, fração de planetas, fração habitável, etc.). Qual era o objetivo central da Equação de Drake?",
        "Calcular a massa exata do núcleo atômico do urânio radioativo.",
        "Estimar o número de civilizações inteligentes comunicativas ativas na nossa galáxia, a Via Láctea.",
        "Prever o dia exato da colisão da Terra com a Lua.",
        "Medir a velocidade da luz em meios materiais dielétricos.",
        "B",
        "A Equação de Drake é um instrumento analítico fundamental que estrutura as incertezas e probabilidades envolvidas na estimativa do número de civilizações tecnológicas capazes de emitir sinais na Via Láctea."
    ),
    (
        "O satélite Titã, a maior lua do planeta Saturno, atrai profundo interesse astrobiológico por sua densa atmosfera e rios e lagos estáveis em sua superfície compostos não por água, mas por:",
        "Dióxido de carbono supercrítico fervente.",
        "Hidrocarbonetos líquidos (principalmente metano e etano).",
        "Ácido nítrico concentrado e enxofre líquido.",
        "Amônia pura exposta a altas temperaturas.",
        "B",
        "Titã possui um ciclo hidrológico exótico a -180 °C baseado em hidrocarbonetos, onde nuvens de metano precipitam chuvas que abastecem rios, deltas e mares de metano e etano líquidos."
    ),
    (
        "A constelação do Cruzeiro do Sul foi utilizada ao longo de milênios tanto pelos navegadores ocidentais quanto por diversos povos indígenas das Américas. Qual função astronômica prática fundamental ela desempenhava?",
        "Prever erupções solares de classe coronal com dias de antecedência.",
        "Servir como relógio noturno e bússola natural para a identificação do Polo Sul Celeste e das estações.",
        "Indicar a direção exata da linha do Equador terrestre em todas as estações.",
        "Avisar a aproximação de cometas periódicos no periélio orbital.",
        "B",
        "O Cruzeiro do Sul permite determinar o Polo Sul geográfico (prolongando o braço maior cerca de 4,5 vezes) e servia como indicador estacional da colheita e caça para povos nativos."
    ),
    (
        "O paradoxo formulado pelo físico Enrico Fermi na década de 1950, que questiona a aparente contradição entre as altas estimativas de probabilidade de vida inteligente e a falta absoluta de evidências ou contato, é conhecido como:",
        "Paradoxo dos Gêmeos de Einstein.",
        "Paradoxo de Fermi ('Onde está todo mundo?').",
        "Paradoxo de Olbers sobre o céu escuro.",
        "Paradoxo de Schrödinger do gato quântico.",
        "B",
        "O Paradoxo de Fermi indaga: dada a idade avançada da galáxia e a abundância de estrelas e planetas habitáveis, por que a humanidade ainda não detectou nenhuma evidência inequívoca de civilizações extraterrestres?"
    )
]

intermediarios = [
    (
        "Na etnoastronomia dos povos Guarani, o mito da Constelação da Ema (Guyra Nhandu) possui uma rica narrativa cosmológica sobre a preservação da água e da vida na Terra. Segundo a cosmogonia nativa, o que ocorreria se a Ema conseguisse erguer totalmente a cabeça e engolir as duas estrelas que tenta alcançar (as patas da ema ou 'ovos da ema' - Alfa e Beta do Centauro)?",
        "A Terra seria envolvida por chamas vulcânicas de ferro derretido.",
        "A Terra mergulharia em uma seca devastadora porque a Ema beberia toda a água dos rios e lagoas do mundo.",
        "A Lua cairia sobre as florestas tropicais da América do Sul.",
        "Todas as estrelas da Via Láctea se transformariam em anãs brancas imediatamente.",
        "B",
        "No mito Guarani, a Ema é voraz e busca beber as águas da Terra; se ela conseguir se libertar e engolir as duas estrelas de apoio (as 'duas joias' ou ovos que a prendem), todas as águas terrestres secariam em uma seca global."
    ),
    (
        "Ao buscar exoplanetas habitáveis na Zona Habitável de estrelas Anãs Vermelhas (estrelas de tipo espectral M, muito abundantes na galáxia), os astrobiólogos identificam graves desafios para o surgimento de vida avançada. Qual é o principal obstáculo enfrentado por planetas na zona habitável dessas estrelas menores?",
        "A ausência absoluta de campos gravitacionais no sistema estelar.",
        "A extrema proximidade com a estrela hospedeira, que induz acoplamento de maré (rotação síncrona com um lado eternamente calcinado e outro congelado) e exposição a violentas erupções solares de raios X e vento estelar.",
        "A temperatura superficial da estrela ser de zero Kelvin absoluto.",
        "A presença obrigatória de anéis de gelo que colidem semanalmente com os planetas.",
        "B",
        "Como a anã vermelha é fria, sua zona habitável fica muito próxima (0,05 a 0,2 UA). Nessa distância, as forças de maré travam a rotação do planeta (lado diurno eterno e lado noturno glacial) e potentes flares estelares podem erodir sua atmosfera."
    ),
    (
        "A hipótese astrobiológica da 'Panspermia' propõe que sementes de vida microbiana podem viajar através do espaço interestelar e semear novos mundos. Qual evidência física e laboratorial contemporânea fornece plausibilidade científica a essa teoria?",
        "A descoberta de fósseis de dinossauros intactos no interior da cratera lunar Tycho.",
        "A comprovação de que esporos de bactérias e liquens terrestres sobrevivem meses ao vácuo e à radiação no exterior da ISS, somada à detecção de compostos orgânicos e aminoácidos em meteoritos condritos carbonáceos (ex: Murchison).",
        "A detecção de sinais de televisão transmitidos espontaneamente por meteoros.",
        "A confirmação de que bactérias realizam fotossíntese alimentando-se de radiação gama de pulsares.",
        "B",
        "Experimentos na Estação Espacial Internacional (como a missão EXPOSE) provaram que microrganismos extremófilos protegidos em regolito suportam as agruras do espaço, enquanto a presença de aminoácidos em meteoritos prova que blocos construtores da vida cruzam o meio interplanetário."
    ),
    (
        "No estudo espectroscópico de atmosferas de exoplanetas, os astrônomos utilizam a chamada 'espectroscopia de transmissão' durante os trânsitos planetários. Como esse método refinado permite identificar a composição química do envelope atmosférico do mundo distante?",
        "Ao disparar raios laser da Terra que perfuram as nuvens do exoplaneta gerando faíscas ópticas.",
        "Ao medir a fração da luz da estrela-mãe que atravessa a borda gasosa da atmosfera do planeta; os átomos e moléculas do ar absorvem comprimentos de onda específicos, gravando linhas de absorção características no espectro observado.",
        "Ao capturar astronautas alienígenas com redes gravitacionais de telescópios de rádio.",
        "Ao pesar a massa das sombras do planeta com balanças ópticas de torção quântica.",
        "B",
        "Quando o exoplaneta passa em frente à sua estrela, uma pequeníssima fração da luz estelar transita através das camadas superiores da atmosfera planetária; ao subtrair o espectro da estrela pura, restam as 'impressões digitais' químicas dos gases presentes."
    ),
    (
        "O Telescópio Espacial James Webb (JWST) detectou em 2023 indícios da molécula de sulfeto de dimetila (DMS) na atmosfera do exoplaneta K2-18b, situado na zona habitável de uma anã vermelha. Por que a possível presença de DMS gerou grande excitação na comunidade científica?",
        "Porque o DMS é uma substância que evapora em ouro puro quando exposta ao oxigênio.",
        "Porque na Terra o sulfeto de dimetila é produzido quase que exclusivamente por organismos vivos (fitoplâncton marinho), tornando-o uma candidata promissora a bioassinatura atmosférica.",
        "Porque o DMS prova que o planeta é artificial e construído em fibra de carbono.",
        "Porque o DMS é o combustível utilizado por motores de fusão de naves humanas.",
        "B",
        "Na Terra, mais de 99% do DMS atmosférico provém da atividade biológica marinha. Embora a detecção em K2-18b demande confirmações adicionais e estudos de possíveis rotas abióticas, sua busca ilustra o refinamento da astrobiologia de bioassinaturas."
    ),
    (
        "A descoberta das fontes hidrotermais submarinas nos assoalhos oceânicos da Terra na década de 1970 revolucionou a biologia e expandiu radicalmente os horizontes da busca por vida extraterrestre porque:",
        "Comprovou que os peixes do fundo do mar descendem diretamente de meteoritos marcianos.",
        "Demonstrou que ecossistemas complexos e produtivos podem prosperar na ausência total de luz solar, sustentados por bactérias quimiossintetizantes que extraem energia de minerais sulfetados e calor geotérmico.",
        "Evidenciou que a água do mar do fundo é composta inteiramente por hidrogênio molecular congelado.",
        "Provou que vulcões submarinos extinguiram todos os extremófilos do planeta Terra.",
        "B",
        "Fontes hidrotermais (fumarolas negras) quebraram o paradigma de que toda a vida complexa depende da fotossíntese solar; ecossistemas inteiros de vermes tubulares, camarões e caranguejos vivem da quimiossíntese, abrindo a possibilidade de vida em oceanos escuros sob o gelo de Europa e Encélado."
    ),
    (
        "Em 2000, o paleontólogo Peter Ward e o astrônomo Donald Brownlee publicaram uma tese que confrontou o otimismo tradicional sobre a abundância de seres inteligentes no espaço. Qual é a proposição central da hipótese da 'Terra Rara' em oposição ao Princípio da Mediocridade?",
        "Afirma que a vida microbiana simples é proibida em todas as galáxias espirais conhecidas.",
        "Propõe que, embora a vida microbiana simples possa ser comum no cosmos, o surgimento e a manutenção contínua de vida complexa e inteligente dependem de uma combinação extraordinariamente improvável de fatores astronômicos e geológicos (placas tectônicas, Lua massiva estabilizadora, blindagem de Júpiter, etc.).",
        "Sustenta que a Terra é o centro estático do Universo e que os outros planetas são hologramas.",
        "Argumenta que todos os exoplanetas possuem civilizações mais avançadas que a humana.",
        "B",
        "A hipótese da Terra Rara argumenta que condições para vida simples podem ser frequentes, mas a evolução até seres multicelulares complexos exige uma confluência rara de parâmetros (zona habitável contínua, órbita circular estável, geodínamo protetor, tectônica de placas reguladora do clima e uma lua grande)."
    ),
    (
        "No método da Velocidade Radial (ou Efeito Doppler espectroscópico) utilizado para detectar planetas extrassolares, o que os astrônomos medem na estrela hospedeira?",
        "A alteração no raio físico do planeta quando ele se aquece ao meio-dia.",
        "A minúscula oscilação periódica na velocidade da estrela ao longo da linha de visada (desvios alternados para o vermelho e para o azul em suas linhas espectrais), causada pelo puxão gravitacional mútuo com o planeta em órbita.",
        "O eco de ondas sonoras refletidas na ionosfera estelar.",
        "O impacto direto de asteroides que caem nas manchas solares da estrela.",
        "B",
        "Planeta e estrela orbitam o centro de massa comum (baricentro); o movimento reflexo da estrela gera variações periódicas de velocidade radial mensuráveis por efeito Doppler no espectro da estrela, permitindo estimar a massa mínima do planeta."
    ),
    (
        "Ao analisar os povos indígenas da família linguística Jê (como os Kanela e Craô), antropólogos registraram que o ritual das corridas de toras de buriti e festas de iniciação estavam rigorosamente sincronizados com:",
        "O trânsito de cometas interestelares invisíveis a olho nu.",
        "As posições no céu do aglomerado das Plêiades (Seichu) e os movimentos do Sol nos solstícios, regulando a transição entre estação seca e chuvosa.",
        "O ciclo de manchas solares de onze anos documentado em tablets de argila.",
        "A rotação retrógrada do planeta Vênus observada através de fumaça ritual.",
        "B",
        "Para diversos povos indígenas do cerrado e do Brasil central, o nascer helíaco do aglomerado estelar das Plêiades marcava o início da estação seca e o momento propício para o plantio e celebrações rituais com corridas de tora."
    ),
    (
        "O que representa a 'Zona Habitável Galáctica' (GHZ) e quais regiões da Via Láctea oferecem as condições mais seguras para o desenvolvimento contínuo da biosfera ao longo de bilhões de anos?",
        "O centro galáctico imediato, onde a densidade de buracos negros fornece calor perpétuo.",
        "Um anel intermediário no disco galáctico (entre cerca de 23.000 e 30.000 anos-luz do centro), distante das radiações letais e supernovas densas do núcleo e com metalicidade suficiente para a formação de mundos rochosos.",
        "O halo esférico exterior, onde a ausência de elementos pesados protege contra tempestades de poeira.",
        "O interior de aglomerados globulares densos onde as estrelas colidem diariamente.",
        "B",
        "Muito perto do centro galáctico, supernovas frequentes e a atividade do buraco negro Sagittarius A* esterilizam biosferas com radiação cósmica; muito longe na borda, a metalicidade é muito baixa para formar planetas rochosos. O Sol reside na faixa segura intermediária da Zona Habitável Galáctica."
    ),
    (
        "O rover Perseverance da NASA pousou na cratera Jezero em Marte em 2021 com uma missão astrobiológica explícita. Por que essa cratera específica foi selecionada para a coleta de amostras geológicas prioritárias?",
        "Porque Jezero possui uma mina de diamantes industriais a céu aberto.",
        "Porque preserva a estrutura fóssil de um antigo delta fluvial onde um rio desaguava em um lago estável há bilhões de anos, ambiente ideal para concentrar e preservar bioassinaturas microbianas fósseis em sedimentos argilosos.",
        "Porque é o único local de Marte onde a temperatura média permanece em +35 °C o ano todo.",
        "Em razão de abrigar as ruínas arqueológicas de pirâmides marcianas extintas.",
        "B",
        "Na Terra, deltas de rios que desembocam em lagos são excelentes depositadores de argilas finas (lamas) que aprisionam matéria orgânica e fósseis microbianos; Jezero preserva esse relevo hidrológico intocado desde a era noachiana de Marte."
    ),
    (
        "A molécula de metano (CH4) foi detectada em quantidades variáveis e pulsos sazonais na atmosfera marciana por sondas orbitais e pelo rover Curiosity. Por que o metano é considerado um gás de alto interesse astrobiológico em Marte?",
        "Porque o metano é um gás que só pode ser manufaturado por usinas petroquímicas humanas.",
        "Porque a radiação ultravioleta solar destrói o metano em cerca de 300 anos; logo, sua presença contínua exige uma fonte ativa contemporânea, que pode ser tanto geoquímica (serpentinização) quanto biogênica (microrganismos metanogênicos no subsolo).",
        "Porque o metano substitui o oxigênio permitindo que seres humanos respirem livremente em Marte.",
        "Em razão de ser o único gás marciano que congela a temperaturas acima de 100 °C.",
        "B",
        "Por ter uma meia-vida atmosférica curta sob a fotólise solar, o metano em Marte deve estar sendo ativamente reabastecido hoje; discernir se a fonte é biológica (micróbios anaeróbios) ou inorgânica (interação água-rocha) é um dos maiores debates da astrobiologia contemporânea."
    ),
    (
        "Por que o elemento químico Silício, embora possua a mesma tetravalência do Carbono e pertença à mesma família na tabela periódica, é considerado muito menos favorável como base universal para a vida biológica?",
        "Porque o silício não existe em abundância em planetas rochosos como a Terra.",
        "Porque as ligações Si-Si são muito mais frágeis que as C-C, suas cadeias longas decompõem-se facilmente na presença de água e seu óxido resultante (SiO2 - sílica/quartzo) é um sólido insolúvel rígido, inviabilizando o metabolismo respiratório de trocas gasosas.",
        "Porque o silício sofre fissão nuclear espontânea em contato com o nitrogênio.",
        "Em razão de o silício atrair radiação gama estelar com força magnética irresistível.",
        "B",
        "Enquanto o CO2 é um gás solúvel e facilmente transportado em fluidos biológicos para fotossíntese e respiração, o dióxido de silício (SiO2) é areia/pedra sólida insolúvel; além disso, ligações Si-O são fortes demais e Si-Si fracas demais para formar a rica diversidade química flexível do carbono."
    ),
    (
        "Diante da ausência de sinais de megastruturas espaciais ou sondas von Neumann de civilizações avançadas na Via Láctea, teóricos da astrobiologia analisam possíveis barreiras evolutivas intransponíveis. De acordo com a formulação conceitual do 'Grande Filtro' (proposta por Robin Hanson), o que essa barreira probabilística representa na história das civilizações?",
        "Todas as civilizações alienígenas utilizam filtros de café de titânio espacial.",
        "Existe uma barreira probabilística evolutiva ou tecnológica extremamente improvável e difícil de superar em algum ponto entre a matéria inanimada e uma civilização interestelar duradoura.",
        "A poeira cósmica filtra os sinais de rádio impedindo que alcancem o Sistema Solar.",
        "Os buracos negros funcionam como filtros de gravidade que absorvem galáxias inteiras a cada ano.",
        "B",
        "O Grande Filtro postula que ou o surgimento da vida/inteligência é um milagre quase impossível (o Filtro está no nosso passado, o que torna a Terra única), ou civilizações tecnológicas invariavelmente se destroem por suas próprias tecnologias (o Filtro está no nosso futuro)."
    ),
    (
        "A famosa 'Mensagem de Arecibo', transmitida em 1974 em direção ao aglomerado globular M13 pelo radiotelescópio de Porto Rico, foi codificada utilizando qual formato matemático padronizado para facilitar a decodificação por inteligências extraterrestres?",
        "Texto corrido em língua inglesa e latim arcaico.",
        "Um mapa binário bidimensional composto por um número semiprimo de bits (1.679 bits = 23 colunas por 73 linhas), contendo números de 1 a 10, estrutura do DNA, figura humana e o radiotelescópio.",
        "Arquivos de áudio comprimidos em formato MP3 de músicas folclóricas terrestres.",
        "Equações químicas impressas em ondas de raio X de alta intensidade.",
        "B",
        "Frank Drake e Carl Sagan projetaram a mensagem em 1.679 pulsos binários; como 1.679 é o produto de dois números primos (23 e 73), qualquer civilização matemática intuitivamente organizaria os bits em uma matriz retangular 23x73 gerando o pictograma visual."
    ),
    (
        "O 'Paradoxo da Água Líquida em Marte' refere-se ao fato geológico de que a superfície marciana exibe vales fluviais e redes de drenagem ramificadas antigas (há ~3,8 bilhões de anos), época em que o Sol jovem era cerca de 25% a 30% menos luminoso que hoje. Qual modelo atmosférico resolve esse paradoxo climatológico?",
        "Marte possuía uma atmosfera primitiva muito mais densa e enriquecida por potentes gases de efeito estufa (CO2 e possivelmente H2 ou CH4 liberados por vulcanismo), mantendo a superfície aquecida acima do ponto de congelamento.",
        "A Terra e Marte estavam colados um ao outro compartilhando o calor do manto terrestre.",
        "Oceanos marcianos eram compostos de metanol puro que não congela a baixas temperaturas.",
        "Marte não possuía gravidade, o que permitia à água flutuar sem congelar.",
        "A",
        "Embora o Sol jovem fosse mais fraco, um denso envelope atmosférico marciano com centenas de milibares a bares de CO2 e vapor d'água gerou efeito estufa robusto e pressão suficiente para estabilizar corpos hídricos perenes antes da erosão atmosférica."
    ),
    (
        "O que são 'tecnossinaturas' na astrobiologia contemporânea e quais exemplos de artefatos ou emissões artificiais os astrônomos buscam ativamente com instrumentos modernos?",
        "Fósseis microscópicos de bactérias encontradas em meteoritos lunares.",
        "Indícios observáveis de tecnologia avançada, como emissões de rádio ou laser de banda estreita, poluição atmosférica artificial (ex: clorofluorcarbonetos - CFCs) e megastruturas em trânsito (esferas de Dyson).",
        "Tempestades magnéticas causadas por manchas no polo norte do Sol.",
        "Cometas que alteram sua cauda por reflexão de luz zodiacal.",
        "B",
        "Diferente de bioassinaturas que detectam processos metabólicos simples, tecnossinaturas procuram sinais inequívocos de tecnologia de civilizações, como gases poluentes industriais que não ocorrem na natureza (CFCs, NO2 em excesso) ou modulações eletromagnéticas coerentes."
    ),
    (
        "Na etnoastronomia dos povos originários do Pantanal e da Amazônia, a observação dos ciclos da Lua exercia papel preponderante sobre quais atividades essenciais de subsistência comunitária?",
        "Na navegação de submarinos em rios de alta correnteza.",
        "No ritmo da pesca tradicional (comportamento das marés fluviais e atividade dos cardumes), no corte de madeira para construção e na colheita de tubérculos.",
        "Na previsão de eclipses solares transmitidos por sinais de rádio transatlânticos.",
        "Na medição do peso atômico da argila usada em cerâmicas rituais.",
        "B",
        "Povos ribeirinhos e indígenas correlacionavam as fases da Lua com a luminosidade noturna na floresta, a atração gravitacional sobre o comportamento reprodutivo dos peixes e a umidade retida nos tecidos vegetais para cortes de madeira sem brocas."
    ),
    (
        "A missão espacial Kepler da NASA descobriu milhares de exoplanetas e revelou que os tipos de planetas mais abundantes na galáxia são categorias que simplesmente NÃO existem no nosso próprio Sistema Solar. Quais são essas duas classes planetárias predominantes?",
        "Júpiteres de ferro sólido e anãs brancas planetárias.",
        "Super-Terras (planetas rochosos maiores que a Terra e menores que Netuno) e Mini-Netunos (planetas com espessos envelopes gasosos menores que Urano).",
        "Cometas do tamanho do Sol e planetas ocos de quartzo.",
        "Mundos constituídos exclusivamente por antimatéria condensada.",
        "B",
        "Surpreendentemente, a demografia galáctica da Kepler revelou que planetas com raios entre 1,5 e 3 raios terrestres (Super-Terras e Sub-Netunos) são os mais comuns na Via Láctea, preenchendo a lacuna existente no Sistema Solar entre a Terra (1 R_Terra) e Netuno (3,9 R_Terra)."
    ),
    (
        "A chamada 'Equação de Drake' possui um termo crucial designado pela letra 'L', que representa o tempo médio de longevidade de uma civilização comunicativa no cosmos. Por que astrofísicos como Carl Sagan consideravam o termo 'L' o fator mais crítico e incerto para o sucesso da busca por sinais extraterrestres?",
        "Porque se civilizações autodestruírem-se por armas de destruição em massa ou colapso ecológico logo após desenvolverem tecnologia de rádio, a probabilidade de sincronia temporal entre duas civilizações transmissoras torna-se virtualmente nula.",
        "Porque o valor de L define a velocidade com que a Terra orbita o centro da Via Láctea.",
        "Porque o termo L mede a quantidade de água congelada nas calotas de Titã.",
        "Em razão de L ser uma constante invariante igual a exatamente dez anos em todo o Universo.",
        "A",
        "Se uma civilização comunicativa durar apenas 100 ou 200 anos (uma fração infinitesimal na história de 13 bilhões de anos da galáxia), suas transmissões serão pulsos efêmeros no vácuo; somente se L for de milhões de anos haverá civilizações coexistindo no mesmo período temporal para dialogar."
    )
]

dificeis = [
    (
        "Em astrobiologia exoplanetária, a fronteira da Zona Habitável Circumestelar de uma estrela é calculada pelo balanço radiativo entre a irradiação estelar incidente e a emissão térmica do planeta. O limite interno é governado pelo efeito estufa descontrolado (runaway greenhouse), enquanto o limite externo é estabelecido pela condensação máxima de CO2 (maximum greenhouse). Explique a termodinâmica desses dois limites críticos e correlacione com os destinos de Vênus e Marte no Sistema Solar.",
        "O limite interno ocorre onde a gravidade atrai cometas de gelo, e o externo onde a fotosfera solar esfria.",
        "No limite interno, a insolação intensa evapora os oceanos, acumulando vapor d'água na atmosfera que intensifica o efeito estufa até a perda total da água por fotodissociação (caso de Vênus); no limite externo, o CO2 atmosférico condensa na superfície como gelo seco, reduzindo o efeito estufa e congelando o planeta em uma glaciação perpétua (caso de Marte sem atmosfera espessa).",
        "Ambos os limites dependem unicamente da presença de vegetação florestal em latitudes equatoriais.",
        "Os limites interno e externo são idênticos em todas as estrelas independentemente de sua classe espectral.",
        "B",
        "Analisar o limite interno de estufa descontrolada: se o planeta recebe radiação estelar excessiva, a taxa de evaporação oceânica supera a capacidade de resfriamento radiativo; o vapor d'água (potente gás de estufa) eleva as temperaturas até que os oceanos fervam, e na alta atmosfera a radiação UV cinde H2O, permitindo a fuga do hidrogênio para o espaço (destino de Vênus).",
        "Analisar o limite externo de condensação: além de uma distância crítica, o acréscimo de CO2 gasoso não consegue mais aquecer o planeta porque o gás começa a congelar em gelo seco no solo e as nuvens de gelo de CO2 aumentam o albedo refletivo, precipitando o congelamento global irreversível (como ocorreu no afastado e pequeno Marte)."
    ),
    (
        "Durante o trânsito de um exoplaneta rochoso através do disco de sua estrela hospedeira, a fração de luz bloqueada (profundidade do trânsito Delta F / F) é proporcional à razão entre as áreas geométricas dos discos: Delta F / F = (R_p / R_estrela)². Se uma estrela anã semelhante ao Sol possui raio R_estrela = 700.000 km e um exoplaneta semelhante à Terra possui raio R_p = 7.000 km, calcule a variação percentual de brilho detectada pelos fotômetros espaciais e avalie a precisão requerida.",
        "A queda no brilho é de 10%, facilmente detectável a olho nu a partir do solo terrestre.",
        "A queda no brilho é de exatamente 0,01% (ou 100 partes por milhão - ppm), exigindo telescópios espaciais com fotometria ultraestável imunes à cintilação da atmosfera da Terra.",
        "A queda no brilho é de 1%, equivalente ao eclipse parcial da Lua.",
        "Não ocorre queda de brilho porque os planetas rochosos são transparentes à luz estelar.",
        "B",
        "Calcular a razão de raios: R_p / R_estrela = 7.000 km / 700.000 km = 1 / 100 = 10^-2.",
        "Calcular a profundidade de trânsito em área: Delta F / F = (10^-2)² = 10^-4 = 0,0001, o que equivale a 0,01% ou 100 ppm (partes por milhão). Como a atmosfera da Terra oscila fotometricamente em ~1% devido à turbulência térmica (seeing), detectar planetas do tamanho da Terra via trânsito só se tornou factível com missões espaciais (Kepler, CoRoT, PLATO) livres do ruído atmosférico."
    ),
    (
        "Considere a busca por bioassinaturas atmosféricas combinadas em exoplanetas habitáveis. Por que a detecção simultânea de Oxigênio molecular (O2) / Ozônio (O3) e Metano (CH4) em concentrações significativas é considerada uma das 'armas fumegantes' (smoking guns) mais robustas para a presença de biosferas ativas?",
        "Porque o metano e o oxigênio reagem violentamente entre si formando chuva de ácido clorídrico.",
        "Porque o oxigênio e o metano são quimicamente incompatíveis e reagem rapidamente na presença de luz solar oxidando o CH4 em CO2 e H2O; portanto, sua coexistência persistente em desequilíbrio termodinâmico extremo requer fontes ativas contínuas e simultâneas operando em escala global, característica típica da biosfera terrestre.",
        "Porque os dois gases só se formam em reações vulcânicas de núcleos estelares colapsados.",
        "Porque a mistura desses gases transforma a atmosfera em plasma condutor impenetrável.",
        "B",
        "Compreender o conceito de desequilíbrio fotoquímico e termodinâmico: o metano é um gás redutor e o oxigênio é um potente oxidante; ao interagirem sob a radiação ultravioleta, o metano é destruído em poucas décadas transformando-se em CO2 e água.",
        "Concluir sobre a necessidade de produção biológica sustentada: para que ambos os gases coexistam em níveis mensuráveis em uma atmosfera planetária, deve haver uma taxa descomunal de reposição de metano (como por micróbios metanogênicos e vida) e de oxigênio (por fotossíntese oxigênica contínua), constituindo a bioassinatura clássica de desequilíbrio de Lovelock."
    ),
    (
        "A velocidade de oscilação reflexa (semi-amplitude de velocidade radial K) induzida por um planeta de massa M_p em sua estrela de massa M_estrela em uma órbita circular de período P é descrita por K proportional to M_p . M_estrela^(-2/3) . P^(-1/3). Compare a facilidade de detectar um planeta gigante 'Júpiter Quente' (massa similar à de Júpiter, período de 3 dias terrestres) versus um análogo da Terra (massa terrestre, período de 365 dias) ao redor de uma estrela tipo solar.",
        "Um análogo da Terra é muito mais fácil de detectar porque seu período longo amplifica a velocidade estelar.",
        "O Júpiter Quente é milhares de vezes mais fácil de detectar, pois induz uma oscilação estelar de dezenas a centenas de metros por segundo (m/s), enquanto a Terra induz na estrela solar uma oscilação microscópica de apenas cerca de 9 centímetros por segundo (0,09 m/s), no limite técnico dos espectrógrafos mais modernos.",
        "Ambos induzem exatamente a mesma amplitude de oscilação devido à conservação de momento linear.",
        "O método Doppler só consegue medir planetas sem massa que viajam na velocidade da luz.",
        "B",
        "Avaliar o impacto da massa e período: a velocidade estelar K cresce linearmente com a massa do planeta M_p e decresce com a raiz cúbica do período P. Júpiter possui 318 massas terrestres e, em órbita de 3 dias, exerce um torque gravitacional imenso gerando K ≈ 100 a 150 m/s (detectável desde os anos 1990).",
        "Contrastar com a Terra: a Terra possui massa minúscula e órbita de 1 ano; sua atração faz o Sol oscilar a apenas ~9 cm/s (a velocidade de uma tartaruga caminhando), exigindo espectrógrafos ultraestáveis de última geração (como ESPRESSO no VLT) calibrados por pentes de frequência laser."
    ),
    (
        "Analise a etnoastronomia como um sistema sofisticado de tecnologia empírica e sobrevivência biocultural. Como a observação combinada dos ciclos celestes (estrelas e nebulosas escuras da Via Láctea), aliada ao conhecimento dos ciclos biológicos de flora e fauna, permitia aos povos Tupi-Guarani planejar o manejo sustentável dos recursos florestais sem a necessidade de instrumentos ópticos modernos?",
        "Eles dependiam de cartas celestes importadas de navegadores europeus para construir abrigos.",
        "Ao correlacionar o nascer helíaco e trânsito zenital de constelações com indicadores ambientais terrestres (pássaros nidificando, piracema de peixes, florescimento de árvores como o ipê, épocas de geada e cheias), os indígenas criaram um calendário ecológico integrado e de alta precisão adaptativa.",
        "Eles utilizavam rituais para alterar magneticamente o eixo de rotação da Terra.",
        "Eles utilizavam as constelações unicamente para fins estéticos sem qualquer conexão com a agricultura ou caça.",
        "B",
        "Compreender a integração astronômica-ecológica dos povos originários: o céu funcionava como um gigantesco relógio ecológico e almanaque sazonal compartilhado; quando a Ema surgia no horizonte noturno, coincidia precisamente com a queda de temperatura, estiagem e período ótimo para a queima controlada e caça.",
        "Valorizar a epistemologia tradicional: esse saber refinado, acumulado por milênios de observação fenológica e astronômica empírica, permitia prever com exatidão momentos críticos de plantio da mandioca, coleta de frutos nativos e reprodução de cardumes, constituindo ciência de observação biocultural de alto valor."
    ),
    (
        "Na modelagem astrobiológica de exoplanetas oceânicos ('Mundos Aquáticos' ou Ocean Worlds) com dezenas de vezes mais água que a Terra e oceanos com centenas de quilômetros de profundidade, surge um obstáculo geofísico severo para o ciclo geoquímico do carbono: o surgimento de camadas de gelos de alta pressão no fundo oceânico. Explique como a física do diagrama de fases da água afeta a habitabilidade desses mundos.",
        "A água ferve instantaneamente a 0 Kelvin no fundo do mar devido à pressão gravitacional.",
        "Em pressões ultraelevadas (acima de centenas de megapascais), a água solidifica-se em formas exóticas de gelo denso (como Gelo V, VI e VII) mesmo em temperaturas mornas, formando uma barreira sólida impermeável que desconecta o oceano líquido do manto rochoso inferior e bloqueia fontes hidrotermais e a ciclagem mineral necessária à vida.",
        "O fundo oceânico transforma-se em diamante líquido que repele qualquer tipo de carbono.",
        "Os oceanos profundos deixam de exercer gravidade, permitindo que a água flutue para o espaço.",
        "B",
        "Analisar o diagrama de fases em pressões extremas: em profundidades superiores a 50-100 km sob colossais colunas de água, a pressão de empacotamento intermolecular força as moléculas de H2O a cristalizarem em fases densas e não-flutuantes de gelo quente (Gelo VI, VII).",
        "Conectar à habitabilidade bioquímica: essa camada de gelo basal isola o assoalho rochoso dos oceanos líquidos superiores, impedindo reações água-rocha (serpentinização, fontes hidrotermais) que fornecem nutrientes minerais essenciais (fósforo, ferro, sulfetos), tornando tais oceanos quimicamente estéreis e carentes de energia livre para a vida."
    ),
    (
        "A Equação de Drake é expressa por N = R* . f_p . n_e . f_l . f_i . f_c . L. Se considerarmos dados contemporâneos fornecidos pelas missões espaciais (R* ≈ 2 estrelas/ano, f_p ≈ 1, n_e ≈ 0,2 planetas habitáveis por sistema) e atribuirmos valores hipotéticos moderados de f_l = 0,5, f_i = 0,1 e f_c = 0,1, calcule o valor de N em função da longevidade média da civilização comunicativa L e interprete o resultado.",
        "N = 100 * L, indicando que o número de civilizações independe da sobrevivência das espécies.",
        "N = 0,002 * L; o que demonstra que se a vida útil comunicativa de uma civilização for de apenas L = 100 anos, N ≈ 0,2 (muito provavelmente estamos sós no tempo presente); para termos N = 1.000 civilizações simultâneas na galáxia, a longevidade média L precisaria atingir meio milhão de anos (500.000 anos).",
        "N = L², revelando um crescimento exponencial incontrolável de alienígenas em todos os planetas.",
        "N = 0 para qualquer valor de L, pois a vida é fisicamente proibida pela teoria do caos.",
        "B",
        "Multiplicar os coeficientes astronômicos e biológicos: Produto = 2 * 1 * 0,2 * 0,5 * 0,1 * 0,1 = 2 * 0,2 * 0,005 = 0,002. Logo, a equação simplifica-se para N = 0,002 * L.",
        "Interpretar o peso decisivo da longevidade tecnológica: se civilizações se autodestruírem em poucas gerações (L = 100 anos), N = 0,2, indicando que janelas temporais de transmissão raramente se sobrepõem no espaço galáctico vasto; a sustentabilidade e paz civilizatória de longo prazo (alto L) é a variável determinante para o contato cósmico."
    ),
    (
        "O satélite Titã apresenta temperatura superficial de cerca de 94 Kelvin (-179 °C), na qual a água é dura e inerte como rocha de granito. No entanto, teóricos da astrobiologia propõem a hipótese da 'vida azotosomal' em solventes não-aquosos. O que seria essa hipotética bioquímica baseada em metano líquido?",
        "Bactérias feitas de ferro radioativo que respiram gás hélio através de guelras.",
        "Sistemas moleculares que utilizam metano e etano líquidos não-polares como solvente biológico, onde membranas celulares flexíveis seriam compostas por compostos orgânicos nitrogenados (como azanitrilos/azotossomos) estáveis a temperaturas criogênicas.",
        "Plantas que realizam fotossíntese utilizando radiação infravermelha de Saturno para fundir hidrogênio.",
        "Formas de vida idênticas aos mamíferos terrestres que bebem gasolina líquida do solo.",
        "B",
        "Compreender a diversidade de solventes alternativos: em ambientes criogênicos onde a água é rocha congelada, solventes não-polares como metano líquido permanecem fluidos.",
        "Analisar membranas celulares sem fosfolipídios: simulações de dinâmica molecular demonstram que moléculas contendo nitrogênio, carbono e hidrogênio (como a acrilonitrila detectada em Titã) podem auto-organizar-se em vesículas estáveis chamadas 'azotossomos', funcionando como membranas celulares em temperaturas criogênicas extremas."
    ),
    (
        "No contexto do Paradoxo de Fermi e da busca por tecnossinaturas, o astrofísico Nikolai Kardashev propôs em 1964 uma escala para classificar o nível de desenvolvimento tecnológico de civilizações cósmicas com base no consumo energético. Quais são as características das civilizações Tipo I, Tipo II e Tipo III nessa escala?",
        "Tipo I consome lenha; Tipo II consome carvão mineral; Tipo III consome petróleo bruto.",
        "Tipo I domina e consome toda a energia disponível em seu planeta natal (~10^16 W); Tipo II capta a energia integral emitida por sua estrela hospedeira (~10^26 W, via esfera de Dyson); Tipo III aproveita a energia total produzida por toda a sua galáxia (~10^37 W).",
        "Tipo I vive no espaço; Tipo II vive no centro do Sol; Tipo III viaja entre universos paralelos.",
        "Tipo I utiliza sinais de rádio; Tipo II proíbe a física quântica; Tipo III transforma estrelas em ouro.",
        "B",
        "Compreender a Escala de Kardashev: a civilização Tipo I aproveita toda a radiação solar e energia geotérmica/eólica que incide em seu planeta (a Terra contemporânea está em ~0,73 nessa escala).",
        "Caracterizar os tipos estelar e galáctico: a civilização Tipo II constrói megastruturas em escala astronômica (envoltórios estelares / esferas de Dyson) absorvendo a potência total da estrela; a Tipo III é capaz de manipular a energia e o movimento estelar em escala galáctica completa."
    ),
    (
        "A descoberta de exoplanetas do tipo 'Júpiter Quente' (gigantes gasosos orbitando a centésimos de Unidade Astronômica de suas estrelas em períodos de poucos dias) forçou uma profunda reformulação dos modelos clássicos de formação planetária que haviam sido calibrados apenas com base no Sistema Solar. Qual mecanismo dinâmico explica a presença desses gigantes tão perto de suas estrelas?",
        "Eles nasceram exatamente no local onde estão hoje por condensação espontânea de ferro puro.",
        "Eles formaram-se além da linha de gelo (onde havia abundante material volátil e núcleos massivos de acreção) e subsequentemente migraram para o interior devido a torques e interações gravitacionais viscosas com o disco de gás protoplanetário primitivo.",
        "Eles foram arremessados por explosões de supernovas vizinhas em linha reta contra a estrela.",
        "Eles são na verdade estrelas anãs brancas que perderam sua fusão nuclear.",
        "B",
        "Reconhecer a inviabilidade de formação in situ: dentro da linha de gelo, a temperatura nebular era quente demais e o reservatório de massa de gás era pequeno demais para permitir o crescimento rápido de um núcleo de 10 massas terrestres antes da dissipação do gás.",
        "Compreender a migração planetária tipo I e II: o planeta gigante troca momento angular com os braços espirais de densidade que ele mesmo gera no disco de gás circundante; essa fricção gravitacional viscosa drena energia orbital, forçando o gigante a espiralar para dentro em direção à estrela."
    ),
    (
        "A atmosfera da Terra primitiva (era Arqueana, há ~3,5 a 2,5 bilhões de anos) era anóxica e dominada por N2, CO2 e CH4, com céus possivelmente alaranjados por névoas fotoquímicas de hidrocarbonetos semelhantes às de Titã. No entanto, micróbios fósseis (estromatólitos) já prosperavam. O que a história geobiológica da Terra primitiva ensina aos astrobiólogos sobre a busca por bioassinaturas em exoplanetas habitáveis?",
        "Que a presença de oxigênio abundante é um pré-requisito indispensável e universal para qualquer tipo de vida.",
        "Que o oxigênio atmosférico não é um pré-requisito mandatório para a vida (a Terra abrigou vida rica por mais de um bilhão de anos antes do Grande Evento de Oxigenação); biosferas alienígenas podem operar em regimes puramente anaeróbios e exibir bioassinaturas sem oxigênio livre.",
        "Que todos os seres vivos do Arqueano foram trazidos à Terra por sondas robóticas alienígenas.",
        "Que a vida não pode sobreviver em ambientes ricos em dióxido de carbono e água salgada.",
        "B",
        "Desconstruir o viés antropocêntrico: embora o oxigênio e o ozônio sejam as bioassinaturas mais fáceis de detectar na Terra moderna, a maior parte da história evolutiva da vida terrestre ocorreu sob atmosfera anóxica operada por bactérias metanogênicas e fotossintetizadores anoxigênicos de enxofre.",
        "Expandir o espectro de bioassinaturas: astrobiólogos modelam bioassinaturas de 'Terras Arqueanas', onde o desequilíbrio é gerado por altas proporções de CH4 com CO2 e ausência de CO (devido ao consumo biológico), guiando a interpretação espectral de mundos jovens observados pelo JWST."
    ),
    (
        "No fenômeno de microlente gravitacional astronômica (gravitational microlensing) predito pela relatividade geral, o campo gravitacional de uma estrela em primeiro plano curva e amplifica a luz de uma estrela de fundo. Como a presença de um exoplaneta orbitando a estrela lente é revelada na curva de luz?",
        "Pela explosão imediata da estrela de fundo em supernova termonuclear.",
        "Pelo surgimento de uma breve e aguda anomalia secundária de brilho (um 'pico' ou assimetria estreita) superposta à curva suave de amplificação simétrica da estrela principal.",
        "Pelo desaparecimento permanente de todas as estrelas da galáxia de fundo.",
        "Pela reflexão de luz solar nas calotas de gelo do polo sul do planeta.",
        "B",
        "Compreender a amplificação relativística por lente gravitacional: a estrela em primeiro plano curva o espaço-tempo de acordo com a relatividade geral, gerando uma curva de amplificação simétrica e contínua (curva de Paczynski) da estrela remota.",
        "Identificar a assinatura planetária: se um planeta orbitar a estrela-lente e cruzar uma linha cáustica, sua própria gravidade introduz uma perturbação pontual e breve na deflexão luminosa, gerando um pico secundário estreito de algumas horas ou dias na curva fotométrica, permitindo detectar planetas até a massas terrestres em grandes distâncias galácticas."
    ),
    (
        "A radiotolerância extrema de extremófilos como o tardígrado (*Hypsibius exemplaris*) e a bactéria *Deinococcus radiodurans* permite que sobrevivam a milhares de Grays de radiação gama, muito embora a radiação natural na superfície da Terra nunca tenha atingido tais níveis na história geológica. Qual hipótese evolutiva explica a aquisição dessa tolerância colossal sem que tenha havido seleção direta por radiação na Terra?",
        "A seleção por gravidade zero nos oceanos profundos da Fossa das Marianas.",
        "A radiorresistência é um subproduto evolutivo adaptativo (exaptação) da resistência extrema à dessecação e anidrobiose; os danos moleculares provocados pela perda quase total de água (quebras duplas na cadeia de DNA e estresse oxidativo proteico) são idênticos aos provocados por radiação ionizante.",
        "Eles sofreram mutações induzidas por campos eletromagnéticos artificiais durante o período Jurássico.",
        "Eles possuem cascas de chumbo metálico sintetizadas no interior de suas mitocôndrias.",
        "B",
        "Compreender a exaptação evolutiva na astrobiologia: secar completamente (dessecação) fragmenta o DNA e gera radicais livres oxidativos maciços exatamente como a radiação gama ionizante.",
        "Conectar os mecanismos de reparo: organismos que evoluíram mecanismos prodigiosos de proteção de proteínas e reparo de DNA para sobreviver em musgos que secam ciclicamente adquiriram acidentalmente imunidade à radiação ionizante e ao vácuo espacial, fornecendo modelos robustos de sobrevivência em viagens interplanetárias por panspermia litológica."
    ),
    (
        "No cálculo da habitabilidade climática global, a retroalimentação gelo-albedo (ice-albedo feedback) constitui uma das mais perigosas instabilidades para planetas rochosos com oceanos. Descreva a dinâmica termodinâmica dessa realimentação positiva e como ela pode precipitar uma catástrofe de 'Terra Bola de Neve' (Snowball Earth).",
        "O gelo absorve calor da atmosfera e o transfere para o núcleo terrestre, evaporando os continentes.",
        "À medida que o planeta esfria, calotas de gelo e neve expandem-se em direção aos trópicos; como o gelo possui albedo muito mais elevado que o solo ou o oceano (reflete ~60% a 80% da luz solar), a absorção de calor planetário diminui drasticamente, esfriando ainda mais o clima e acelerando o avanço das geleiras até que o planeta congele por completo.",
        "O gelo atrai meteoritos magnéticos que bloqueiam a rotação do planeta.",
        "A retroalimentação faz com que o gelo sublime instantaneamente em plasma aquecido a milhares de graus.",
        "B",
        "Analisar o circuito de realimentação positiva: Resfriamento -> Expansão do manto de gelo -> Aumento do albedo global (refletividade) -> Menor retenção de energia solar -> Mais resfriamento.",
        "Conectar ao limiar crítico de instabilidade: modelos climáticos mostram que se as calotas de gelo ultrapassarem cerca de 30° de latitude em direção ao equador, a perda reflexiva de radiação supera qualquer dissipação térmica; os oceanos equatoriais congelam e o planeta ingressa no estado estável alternativo de Snowball Earth, só libertável após milhões de anos de acúmulo de CO2 vulcânico sem intemperismo silicatado."
    ),
    (
        "A composição isotópica do hidrogênio (razão Deutério/Hidrogênio, D/H) na atmosfera de Vênus é mais de 100 vezes maior do que a observada nos oceanos da Terra. O que esse desvio isotópico extremo comprova sobre a história climática e oceânica de Vênus?",
        "Que Vênus formou-se a partir de restos congelados de um cometa de chumbo.",
        "Que Vênus possuiu no passado um volume substancial de água líquida (possivelmente um oceano raso primordial); sob o efeito estufa descontrolado, a água evaporou e foi fotodissociada na alta atmosfera, onde o hidrogênio comum (mais leve) escapou com maior facilidade para o espaço do que o deutério (duas vezes mais pesado), enriquecendo a atmosfera no isótopo residual mais pesado.",
        "Que civilizações venusianas antigas produziam bombas de hidrogênio em escala global.",
        "Que o planeta captura deutério puro do vento solar através de anéis magnéticos.",
        "B",
        "Compreender o fracionamento isotópico de escape atmosférico (fuga hidrodinâmica/Jeans): o átomo de hidrogênio comum (próton + elétron) possui velocidade térmica média maior que o deutério (próton + nêutron + elétron).",
        "Interpretar a razão D/H de Vênus como prova de perda de oceanos: na perda maciça de água por fotólise de UV, o hidrogênio leve escapa preferencialmente para o vácuo espacial, deixando para trás o deutério residual concentrado; o fator de enriquecimento de >100 vezes atesta a perda de centenas de metros equivalentes de um oceano global de água líquida em Vênus."
    ),
    (
        "A hipótese do 'Zoológico Cósmico' (proposta por John Ball em 1973 como uma das soluções elegantes para o Paradoxo de Fermi) sugere que:",
        "Os animais terrestres foram criados em laboratórios genéticos na Lua por alienígenas.",
        "Civilizações extraterrestres superavançadas sabem da existência da humanidade, mas optam deliberadamente por não interferir nem fazer contato aberto, mantendo a Terra em uma espécie de reserva natural protegida ou santuário para permitir nosso desenvolvimento autônomo e não-contaminado.",
        "A Via Láctea é um imenso parque temático construído por buracos negros artificiais.",
        "Todos os astronautas que viajam ao espaço são capturados e colocados em jaulas gravitacionais.",
        "B",
        "Compreender a hipótese da não-interferência: similar à 'Primeira Diretriz' da ficção científica (Star Trek), civilizações éticas avançadas tratariam biossistemas emergentes como santuários invioláveis para evitar colapso cultural ou destruição de uma civilização jovem.",
        "Correlacionar com o Paradoxo de Fermi: essa conjectura explica a ausência de sinais óbvios não pela inexistência de civilizações, mas por um consenso ou tratado interestelar que impõe silêncio de contato até que alcancemos maturidade tecnológica ou ética."
    ),
    (
        "Ao buscar vida na subsuperfície de mundos gelados como Encélado e Europa, a disponibilidade de oxidantes é frequentemente citada como um fator crítico limitante para a sustentação de ecossistemas complexos. De onde podem provir os oxidantes necessários em oceanos subglaciais desprovidos de fotossíntese e isolados por quilômetros de gelo?",
        "Da combustão direta de nitrogênio líquido em fendas magnéticas.",
        "Da radiólise do gelo superficial superficial por partículas energéticas da magnetosfera e radiação cósmica (que quebra moléculas de água gerando O2, H2O2 e sulfatos), os quais são lentamente transportados para o oceano profundo através da subducção ou convecção dinâmica do gelo da crosta.",
        "Do consumo contínuo de rochas por vermes subterrâneos radioativos.",
        "De feixes de laser infravermelho disparados pela fotosfera de Saturno.",
        "B",
        "Compreender a radiólise no topo da crosta: partículas carregadas presas no campo magnético de Júpiter bombardeiam o gelo de Europa, quebrando H2O em radicais livres que recombinam em O2 e H2O2.",
        "Conectar ao transporte vertical tectônico criogênico: a subducção de placas de gelo fraturadas pode carrear esses oxidantes superficiais para o oceano líquido escuro, onde encontram redutores hidrotermais (H2, H2S) alimentando metabolismos quimiotróficos eficientes."
    ),
    (
        "O conceito de 'Índice de Similaridade com a Terra' (Earth Similarity Index - ESI) é uma métrica quantitativa padronizada que varia de 0 (nenhuma similaridade) a 1 (idêntico à Terra). Quais quatro parâmetros físicos fundamentais de um exoplaneta são ponderados no cálculo padrão do ESI?",
        "Velocidade das marés lunares, quantidade de oxigênio em gramas, número de vulcões ativos e presença de florestas equatoriais.",
        "Raio médio planetário, densidade volumétrica aparente, velocidade de escape superficial e temperatura de equilíbrio na superfície.",
        "Distância até a estrela Polaris, espessura dos anéis gasosos, cor do céu e frequência de auroras boreais.",
        "Número de luas em órbita, intensidade de raios gama incidentes, massa de titânio na crosta e profundidade de crateras de impacto.",
        "B",
        "Compreender a formulação do ESI (Schulze-Makuch et al.): o índice baseia-se em quatro propriedades fundamentais normalizadas em relação à Terra: raio médio (R), densidade média aparente (rho), velocidade de escape (v_esc) e temperatura de equilíbrio superficial (T_eq).",
        "Interpretar a aplicabilidade astrobiológica: planetas com ESI > 0,8 (como Marte com ~0,70, ou exoplanetas como Kepler-452b e TRAPPIST-1e com ~0,85 a 0,90) reúnem condições geofísicas preliminares estruturalmente comparáveis às do nosso planeta natal."
    ),
    (
        "A constelação indígena brasileira da 'Anta do Norte' (Tupinambá/Guarani), situada na Via Láctea próxima à constelação ocidental do Cisne e da Lira, foi documentada pelo missionário capuchinho francês Claude d'Abbeville no Maranhão em 1612. Qual é a importância histórica e etnográfica desse registro pioneiro para a história da ciência astronômica no Brasil?",
        "Provou que os indígenas brasileiros inventaram a relatividade geral antes de Isaac Newton.",
        "Constitui o mais antigo e detalhado documento etnoastronômico escrito sobre as constelações indígenas das Américas, comprovando que os nativos brasileiros possuíam um catálogo celeste autônomo, rigoroso e integrado às variações de marés e ventos da costa equatorial.",
        "Demonstrou que os indígenas acreditavam que a Terra era plana e sustentada por tartarugas voadoras.",
        "Comprovou que os franceses instalaram telescópios ópticos gigantes na Amazônia no século XVII.",
        "B",
        "Reconhecer o marco histórico de Claude d'Abbeville em 'História da Missão dos Padres Capuchinhos na Ilha do Maranhão' (1614): foi o primeiro cronista a detalhar como os Tupinambás nomeavam as estrelas, identificavam as nebulosas da Via Láctea e organizavam um calendário de navegação e marés superior aos conhecimentos de muitos navegadores europeus da época.",
        "Validar o patrimônio científico indígena: desfaz a visão eurocêntrica equivocada de que os povos originários eram desprovidos de ciência celeste, revelando que a astronomia cultural brasileira é um patrimônio imaterial de extraordinária profundidade empírica."
    ),
    (
        "Ao sintetizar a busca contemporânea por vida fora da Terra sob a perspectiva do método científico e da epistemologia, qual é a principal advertência formulada pelo astrofísico Carl Sagan sintetizada no aforismo 'alegações extraordinárias exigem evidências extraordinárias'?",
        "Qualquer relato de testemunha ocular sobre luzes noturnas no céu deve ser aceito como prova científica de contato extraterrestre imediato.",
        "A comprovação definitiva de vida fora da Terra não pode apoiar-se em sinais ambíguos, dados limítrofes ou explicações de conveniência; ela requer múltiplas linhas de evidência independentes, replicação empírica rigorosa e o esgotamento cabal de todas as hipóteses geológicas, fotoquímicas e instrumentais abióticas concorrentes antes da validação final.",
        "Cientistas devem proibir qualquer pesquisa astronômica que busque bioassinaturas fora do Sistema Solar.",
        "Todas as teorias astrobiológicas devem ser aprovadas por votação popular em redes sociais antes de serem publicadas.",
        "B",
        "Compreender o princípio epistemológico de Carl Sagan e Marcello Truzzi: a descoberta de vida extraterrestre seria uma das maiores transformações intelectuais e filosóficas de toda a história humana; por essa razão, o limiar de rigor probatório deve ser incomensuravelmente mais elevado que o de reivindicações cotidianas.",
        "Concluir sobre a integridade metodológica da astrobiologia: para evitar falsos positivos (como ocorreu historicamente com os supostos canais marcianos de Schiaparelli ou no debate do meteorito ALH84001), cada candidato a bioassinatura deve sobreviver ao escrutínio cético rigoroso, calibrações independentes e eliminação exaustiva de processos puramente físico-químicos inorgânicos."
    )
]

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(f"""---
série: "9º Ano"
disciplina: "Ciências"
unidade_temática: "Terra e Universo"
objeto_de_conhecimento: "{obj}"
habilidades:
  - "{hab}"
ebook_fonte: "{ebook_rel}"
total_exercicios: 60
distribuicao: "20 básicos, 20 intermediários, 20 difíceis"
nivel_dificuldade: "Gradual (Básico ao Difícil)"
tempo_estimado_resolucao: "120 minutos"
status_de_revisao: "Homologado"
palavras_chave:
  - "astronomia cultural"
  - "constelações indígenas brasileiras"
  - "astronomia tupi-guarani"
  - "astrobiologia"
  - "exoplanetas"
  - "zona habitável"
  - "bioassinaturas"
fonte_bibliografica:
  - "AFONSO, Germano Bruno. Mitos e Estações no Céu Tupi-Guarani. Scientific American Brasil, Edição Especial Etnoastronomia, n. 14, p. 46-55, 2006."
  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018."
  - "CANALLE, João Batista Garcia. Olimpíada Brasileira de Astronomia e Astronáutica (OBA): Manual do Professor. Rio de Janeiro: UERJ/OBA, 2021."
  - "LIMA, Flavia Pedroza; CARDOSO, Walmir Thomazi. Astronomia Cultural nos Livros Didáticos de Ciências. Revista Latino-Americana de Educação em Astronomia, n. 28, p. 7-30, 2019."
  - "PAULINO-LIMA, Ivan Gláucio; LAGE, Celso de Mello. Astrobiologia: Uma Ciência Emergente. Rio de Janeiro: E-Papers, 2010."
---

# Lista de Exercícios: {obj}

## Nível Básico (Questões 01 a 20)

""")

    for i, q in enumerate(basicas, 1):
        enunc, a, b, c, d, gab, exp = q
        f.write(f"""### Questão {i:02d}
<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {obj} -->
{enunc}

- (A) {a}
- (B) {b}
- (C) {c}
- (D) {d}

> **Gabarito:** Alternativa ({gab}).
> - **Justificativa:** {exp}

---

""")

    f.write("## Nível Intermediário (Questões 21 a 40)\n\n")

    for i, q in enumerate(intermediarios, 21):
        enunc, a, b, c, d, gab, exp = q
        f.write(f"""### Questão {i:02d}
<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {obj} -->
{enunc}

- (A) {a}
- (B) {b}
- (C) {c}
- (D) {d}

> **Gabarito:** Alternativa ({gab}).
> - **Justificativa:** {exp}

---

""")

    f.write("## Nível Difícil (Questões 41 a 60)\n\n")

    for i, q in enumerate(dificeis, 41):
        enunc, a, b, c, d, gab, et1, et2 = q
        f.write(f"""### Questão {i:02d}
<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {obj} -->
{enunc}

- (A) {a}
- (B) {b}
- (C) {c}
- (D) {d}

> **Gabarito:** Alternativa ({gab}).
> - **Etapa 1:** {et1}
> - **Etapa 2:** {et2}

---

""")

    f.write("""## Referências

- AFONSO, Germano Bruno. Mitos e Estações no Céu Tupi-Guarani. Scientific American Brasil, Edição Especial Etnoastronomia, n. 14, p. 46-55, 2006.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018.
- CANALLE, João Batista Garcia. Olimpíada Brasileira de Astronomia e Astronáutica (OBA): Manual do Professor. Rio de Janeiro: UERJ/OBA, 2021.
- LIMA, Flavia Pedroza; CARDOSO, Walmir Thomazi. Astronomia Cultural nos Livros Didáticos de Ciências. Revista Latino-Americana de Educação em Astronomia, n. 28, p. 7-30, 2019.
- PAULINO-LIMA, Ivan Gláucio; LAGE, Celso de Mello. Astrobiologia: Uma Ciência Emergente. Rio de Janeiro: E-Papers, 2010.
""")

print("temp_draft.md gerado com sucesso para o Cap 17!")

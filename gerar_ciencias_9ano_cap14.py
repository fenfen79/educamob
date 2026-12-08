# -*- coding: utf-8 -*-
"""
Script de geração da Lista de Exercícios para Ciências - 9º Ano - Cap 14:
Composição, estrutura e localização do Sistema Solar (EF09CI14)
60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis em duas etapas)
"""

hab = "EF09CI14"
obj = "Composição, estrutura e localização do Sistema Solar"
ebook_rel = "content/fundamental-2/9-ano/ciencias/cap-14-composicao-estrutura-sistema-solar/ebooks/ef09ci14.md"

basicas = [
    (
        "No centro do nosso sistema planetário encontra-se uma estrela anã amarela de classe espectral G2V cuja força gravitacional mantém todos os planetas em órbitas elípticas fechadas. Qual astro concentra mais de 99,8% de toda a massa do Sistema Solar e exerce o domínio gravitacional dominante sobre os demais corpos?",
        "Júpiter, devido ao seu imenso volume gasoso.",
        "O Sol, estrela central ao redor da qual orbitam todos os corpos do sistema.",
        "A Terra, por apresentar maior densidade média entre os planetas telúricos.",
        "Saturno, em razão do anel de poeira e rochas que circunda o equador.",
        "B",
        "O Sol concentra aproximadamente 99,86% da massa total do Sistema Solar, mantendo todos os planetas, asteroides e cometas ligados gravitacionalmente em suas respectivas órbitas."
    ),
    (
        "Com base na composição mineralógica interna, distâncias ao Sol e densidade média elevada, quatro corpos formam a região interior do sistema. Quais planetas compõem o grupo denominado planetas rochosos ou telúricos, situados na porção interna do Sistema Solar?",
        "Júpiter, Saturno, Urano e Netuno.",
        "Mercúrio, Vênus, Terra e Marte.",
        "Marte, Júpiter, Saturno e Plutão.",
        "Vênus, Terra, Júpiter e Urano.",
        "B",
        "Os quatro planetas rochosos ou telúricos mais próximos do Sol são Mercúrio, Vênus, Terra e Marte, caracterizados por crostas e mantos silicatados e alta densidade."
    ),
    (
        "Uma extensa faixa de detritos e planetesimais que não conseguiram se fundir em um único planeta divide as famílias dos planetas telúricos e jovianos. Entre quais órbitas planetárias localiza-se a maior concentração de corpos rochosos do Cinturão Principal de Asteroides?",
        "Entre a Terra e Marte.",
        "Entre Marte e Júpiter.",
        "Entre Júpiter e Saturno.",
        "Entre Saturno e Urano.",
        "B",
        "O Cinturão Principal de Asteroides está posicionado na lacuna orbital entre Marte e Júpiter, contendo centenas de milhares de corpos rochosos remanescentes da formação planetária."
    ),
    (
        "Com mais de duas vezes e meia a massa de todos os outros planetas reunidos, este gigante joviano possui intensa atividade atmosférica turbulenta. Qual é o maior planeta do Sistema Solar, notável pela Grande Mancha Vermelha e por dezenas de luas conhecidas?",
        "Saturno.",
        "Urano.",
        "Júpiter.",
        "Netuno.",
        "C",
        "Júpiter é o maior planeta do Sistema Solar, superando a massa de todos os outros planetas somados e apresentando tempestades gigantescas como a Grande Mancha Vermelha."
    ),
    (
        "Embora não seja o planeta mais próximo do Sol, este mundo vizinho da Terra apresenta condições térmicas superficiais capazes de derreter chumbo. Em razão de qual propriedade atmosférica o planeta Vênus atinge as maiores temperaturas superficiais médias de todo o Sistema Solar?",
        "Pela queima constante de combustíveis fósseis em sua crosta vulcânica.",
        "Por causa do intenso efeito estufa gerado por uma atmosfera espessa dominada por dióxido de carbono.",
        "Pela sua extrema proximidade com o Sol, situando-se mais perto que Mercúrio.",
        "Em virtude de fissuras no núcleo que expelem lava líquida em escala global contínua.",
        "B",
        "Embora Mercúrio esteja mais próximo do Sol, Vênus atinge cerca de 465 °C devido a um efeito estufa descontrolado causado por uma densa atmosfera composta por mais de 96% de gás carbônico."
    ),
    (
        "A composição interna dos mundos exteriores distantes levou a astrofísica contemporânea a separar os gigantes em dois grupos distintos. Como são classificados Urano e Netuno na moderna astronomia planetária, distinguindo-os dos gigantes gasosos Júpiter e Saturno?",
        "Planetas anões de primeira grandeza.",
        "Gigantes de gelo, ricos em água, amônia e metano congelados sobre núcleos rochosos.",
        "Planetas telúricos periféricos de crosta basáltica.",
        "Planetas errantes capturados pela gravidade do Cinturão de Kuiper.",
        "B",
        "Urano e Netuno são categorizados como gigantes de gelo porque grande parte de sua massa é composta por elementos voláteis mais pesados que hidrogênio e hélio, como gelos de água, amônia e metano."
    ),
    (
        "Muitas pessoas avistam traços brilhantes cruzando o céu noturno durante poucos segundos e chamam popularmente o evento de 'estrela cadente'. Qual é a denominação atribuída ao rastro luminoso gerado quando um pequeno fragmento espacial penetra na atmosfera da Terra e entra em combustão/incandescência por atrito?",
        "Meteoroide.",
        "Meteoro.",
        "Meteorito.",
        "Cometa.",
        "B",
        "Meteoro é o fenômeno luminoso ('estrela cadente') que ocorre no atrito do meteoroide com a atmosfera; o fragmento antes da entrada chama-se meteoroide e o que atinge o solo é o meteorito."
    ),
    (
        "Em expedições a desertos e mantos de gelo na Antártida, equipes de geólogos buscam rochas extraterrestres de alto valor científico. Quando um fragmento de rocha espacial atravessa a atmosfera terrestre, sobrevive à queima atmosférica e colide com o solo, ele é chamado de:",
        "Asteroide primário.",
        "Bólido ionosférico.",
        "Meteorito.",
        "Microcometa.",
        "C",
        "Meteorito é a designação científica precisa conferida à porção remanescente do meteoroide que efetivamente atinge a superfície terrestre."
    ),
    (
        "Ao se aproximar do ponto de maior aproximação com o Sol (periélio), um cometa desenvolve impressionantes estruturas brilhantes de gás e poeira. A cauda luminosa de um cometa em aproximação ao periélio aponta sempre em qual orientação em relação ao Sol?",
        "Sempre na direção exata de aproximação do núcleo solar.",
        "Em direção oposta ao Sol, empurrada pela pressão de radiação e pelo vento solar.",
        "Alinhada paralelamente ao plano da órbita do cometa para trás do movimento.",
        "Direcionada perpendicularmente ao polo magnético de Júpiter.",
        "B",
        "A pressão de radiação solar e o vento solar sopram os gases sublimados e poeiras do cometa para longe da estrela, de modo que a cauda aponta no sentido contrário ao Sol."
    ),
    (
        "Descoberto em 1801 pelo astrônomo Giuseppe Piazzi, este corpo esferoidal foi classificado sucessivamente como planeta, asteroide e, finalmente, planeta anão em 2006. O planeta anão Ceres está localizado em qual setor específico do Sistema Solar?",
        "No Cinturão de Kuiper, além da órbita de Netuno.",
        "Na Nuvem de Oort, no limite gravitacional do sistema.",
        "No Cinturão Principal de Asteroides, entre Marte e Júpiter.",
        "Orbitando entre o Sol e Mercúrio.",
        "C",
        "Ceres é o maior corpo e único planeta anão situado no Cinturão Principal de Asteroides, entre as órbitas de Marte e Júpiter."
    ),
    (
        "A composição química elementar dos maiores planetas do sistema solar assemelha-se fortemente à constituição da matéria primordial que deu origem à própria estrela central. Qual elemento químico compõe a maior parcela volumétrica do núcleo e da atmosfera dos gigantes Júpiter e Saturno?",
        "Oxigênio molecular.",
        "Hidrogênio e hélio.",
        "Dióxido de carbono e enxofre.",
        "Nitrogênio líquido.",
        "B",
        "Assim como a composição estelar primitiva, Júpiter e Saturno são compostos predominantemente por hidrogênio e hélio em variados estados físicos conforme a profundidade."
    ),
    (
        "O planeta mais próximo do Sol possui temperaturas superficiais que oscilam brutalmente entre o período diurno e noturno. Qual é a principal justificativa astronômica para que Mercúrio sofra variações térmicas diárias extremas (de -180 °C a mais de 430 °C)?",
        "A grande distância orbital em relação ao Sol durante o afélio.",
        "A ausência de uma atmosfera significativa para reter o calor e regular o equilíbrio térmico.",
        "A presença de oceanos de mercúrio líquido que refletem os raios solares.",
        "O campo gravitacional instável gerado pela proximidade de Vênus.",
        "B",
        "Mercúrio praticamente não possui atmosfera protetora (apenas uma tênue exosfera), de modo que o lado iluminado esquenta intensamente enquanto o lado escuro dissipa calor rapidamente para o vácuo."
    ),
    (
        "Nas fronteiras exteriores frias além da órbita do último planeta gigante, estende-se um imenso disco toroidal povoado por objetos gélidos remanescentes da nebulosa primordial. Em qual região situada além da órbita de Netuno encontram-se corpos como Plutão, Haumea e Makemake?",
        "Cinturão de Asteroides Troianos.",
        "Cinturão de Kuiper.",
        "Esfera de Hill Solar.",
        "Fosso de Van Allen.",
        "B",
        "O Cinturão de Kuiper é um disco circunstelar populoso que se estende de cerca de 30 a 50 unidades astronômicas do Sol, abrigando corpos congelados e planetas anões."
    ),
    (
        "O quarto planeta a partir do Sol é historicamente conhecido como o Planeta Vermelho devido ao seu brilho característico no céu noturno. O planeta Marte exibe tonalidade avermelhada característica em sua superfície devido à presença dominante de qual composto mineral?",
        "Sulfeto de zinco.",
        "Óxido de ferro (ferrugem).",
        "Cloreto de sódio iodado.",
        "Nitrato de potássio.",
        "B",
        "A poeira marciana é rica em óxidos de ferro (em especial hematita e magnetita oxidada), o que confere a Marte a clássica coloração avermelhada visível até a olho nu."
    ),
    (
        "Observado detalhadamente pela sonda Cassini-Huygens, este planeta atrai admiração universal pela complexidade de suas estruturas equatoriais brilhantes. Qual planeta do Sistema Solar apresenta um sistema de anéis proeminente e brilhante composto principalmente por fragmentos de gelo de água e rocha?",
        "Netuno.",
        "Saturno.",
        "Urano.",
        "Júpiter.",
        "B",
        "Embora todos os quatro gigantes possuam anéis, Saturno detém o sistema mais espetacular, denso e reflexivo, constituído preponderantemente por pedras e blocos de gelo de água."
    ),
    (
        "A astrofísica estuda a evolução cósmica que conduziu ao colapso de uma nuvem molecular fria há cerca de 4,6 bilhões de anos. Qual hipótese cosmológica descreve a formação do Sistema Solar a partir do colapso gravitacional de uma vasta nuvem de gás e poeira?",
        "Hipótese do Estado Estacionário Local.",
        "Hipótese Nebular (ou Nebulosa Protosolar).",
        "Teoria da Fissão Lunar Primitiva.",
        "Modelo Geocêntrico Aristotélico.",
        "B",
        "A hipótese nebular, formulada originalmente por Kant e Laplace e aprimorada pela astrofísica moderna, sustenta que o Sol e os planetas condensaram-se a partir de uma nebulosa primordial em rotação."
    ),
    (
        "Examinando a natureza física de corpos menores do Sistema Solar sob a perspectiva da espectroscopia e atividade periélica, o que distingue fundamentalmente um cometa de um asteroide típico?",
        "O asteroide é uma estrela morta, enquanto o cometa é uma massa de hidrogênio gasoso ionizado.",
        "O cometa é rico em substâncias voláteis congeladas (gelos de água, metano e CO2), enquanto o asteroide é prioritariamente rochoso ou metálico.",
        "O cometa orbita exclusivamente fora da Via Láctea, penetrando no Sistema Solar apenas uma vez.",
        "O asteroide sempre possui luas e anéis, ao passo que o cometa não suporta gravidade própria.",
        "B",
        "Cometas são compostos por gelos voláteis e poeira ('bolas de gelo sujo'), que sublimam perto do Sol gerando cauda; asteroides são fragmentos rochosos e metálicos com baixo teor volátil."
    ),
    (
        "Um dos gigantes de gelo exibe um padrão estacional sem paralelos, girando com seu eixo quase paralelo ao plano de sua translação orbital ao redor do Sol. Qual planeta apresenta uma inclinação em seu eixo de rotação de quase 98 graus, orbitando o Sol praticamente 'deitado'?",
        "Mercúrio.",
        "Vênus.",
        "Urano.",
        "Netuno.",
        "C",
        "Urano tem inclinação axial extrema de aproximadamente 97,8°, provavelmente resultante de um colossal impacto com um protoplaneta durante o início de sua evolução."
    ),
    (
        "Nos confins mais longínquos onde a gravidade solar ainda é capaz de reter corpos celestes antes do espaço interestelar, astrônomos postulam um vasto halo esférico. A Nuvem de Oort é conceituada na astronomia como:",
        "Um anel fino de poeira entre as órbitas de Mercúrio e o Sol.",
        "Uma imensa casca esférica hipotética de corpos gelados no extremo limite gravitacional do Sistema Solar.",
        "Uma tempestade de areia permanente localizada no hemisfério sul de Marte.",
        "A zona de convergência magnética que envolve a magnetosfera de Júpiter.",
        "B",
        "A Nuvem de Oort é uma vasta nuvem esférica que envolve todo o Sistema Solar em distâncias de até milhares de UA, sendo o reservatório de cometas de longo período."
    ),
    (
        "Após amplos debates científicos ocorridos na XXVI Assembleia Geral da comunidade astronômica internacional em Praga, estabeleceram-se novos parâmetros taxonômicos. Quantos planetas principais compõem o Sistema Solar de acordo com a resolução oficial da União Astronômica Internacional (UAI) em vigor desde 2006?",
        "Nove planetas.",
        "Oito planetas.",
        "Dez planetas.",
        "Sete planetas.",
        "B",
        "Desde a reclassificação de Plutão para a categoria de planeta anão em 2006, o Sistema Solar é reconhecido oficialmente com oito planetas principais."
    )
]

intermediarios = [
    (
        "A descoberta de corpos celestes de grande porte além da órbita de Netuno no início dos anos 2000 forçou a comunidade astronômica global a revisar seus conceitos taxonômicos tradicionais. Em 2006, a União Astronômica Internacional (UAI) redefiniu o conceito de planeta. Qual critério Plutão deixou de cumprir, passando à categoria de planeta anão?",
        "Não possuir massa suficiente para atingir equilíbrio hidrostático (forma quase esférica).",
        "Não ter dominância gravitacional capaz de limpar a vizinhança ao redor de sua órbita.",
        "Não orbitar diretamente ao redor do Sol, orbitando Caronte como satélite.",
        "Apresentar composição puramente gasosa sem nenhum núcleo rochoso detectável.",
        "B",
        "Para ser planeta, o corpo deve orbitar o Sol, ser esférico por gravidade própria e ter limpado sua vizinhança orbital. Plutão compartilha sua região no Cinturão de Kuiper com milhares de outros corpos."
    ),
    (
        "Durante os primórdios da evolução do disco de acreção protoplanetário, bilhões de planetesimais rochosos colidiam constantemente na região interna do sistema. Por qual mecanismo físico o planeta Júpiter impediu que os materiais rochosos do Cinturão de Asteroides se aglutinassem para formar um nono planeta rochoso?",
        "Pela atração eletrostática de suas tempestades atmosféricas superficiais.",
        "Por ressonâncias gravitacionais e perturbações orbitais contínuas que aceleraram os planetesimais, gerando colisões destrutivas.",
        "Pela emissão de ventos solares secundários a partir de seu núcleo radioativo.",
        "Pelo congelamento instantâneo do silício sob temperaturas próximas ao zero absoluto.",
        "B",
        "A enorme força gravitacional de Júpiter impôs fortes ressonâncias orbitais que perturbaram a velocidade relativa dos corpos, fazendo com que as colisões fossem fragmentadoras em vez de agregadoras."
    ),
    (
        "Com um diâmetro maior que o do planeta Mercúrio, esta gigantesca lua saturnina revelou rios, deltas e mares estáveis mapeados pelo radar da sonda Cassini. O satélite natural Titã, que orbita Saturno, desperta grande interesse astrobiológico por possuir qual característica excepcional?",
        "Oceanos rasos de água oxigenada expostos a temperaturas acima de 50 °C.",
        "Densa atmosfera composta principalmente por nitrogênio e ciclo hidrológico baseado em metano e etano líquidos.",
        "Superfície totalmente recoberta por florestas fósseis de carbono amorfo.",
        "Campo magnético dipolar mil vezes superior ao do próprio planeta Saturno.",
        "B",
        "Titã é a única lua do Sistema Solar com atmosfera substancial (rica em N2) e lagos/rios estáveis de hidrocarbonetos líquidos (metano e etano) em sua superfície."
    ),
    (
        "Diferente da maioria dos planetas que giram no mesmo sentido anti-horário em que orbitam o Sol, o segundo planeta telúrico apresenta um comportamento dinâmico surpreendente. A rotação de Vênus apresenta uma peculiaridade fundamental em relação à maioria esmagadora dos planetas do Sistema Solar. Trata-se de uma rotação:",
        "Síncrona perfeita com a Lua terrestre.",
        "Retrógrada, girando de leste para oeste em ritmo extraordinariamente lento.",
        "Caótica e hiper-acelerada, completando uma volta a cada trinta minutos terrestres.",
        "Inclinada em exatamente zero graus sem qualquer oscilação precessional.",
        "B",
        "Vênus gira em sentido retrógrado (horário quando visto do polo norte cósmico), durando 243 dias terrestres para completar um giro sobre si mesmo, período maior que seu próprio ano (225 dias)."
    ),
    (
        "A distribuição espacial dos tipos de planetas no Sistema Solar reflete diretamente as condições termodinâmicas presentes na época da condensação da nebulosa primordial. Qual é a causa física fundamental para que os planetas internos sejam pequenos e rochosos, enquanto os planetas externos retiveram gigantescas camadas de gases leves?",
        "A gravidade da Terra atraiu todo o hidrogênio dos outros planetas durante o primeiro milhão de anos.",
        "O gradiente térmico da nebulosa solar: perto do Sol, apenas materiais refratários (rochas e metais) condensavam, enquanto compostos voláteis só congelaram além da linha de gelo.",
        "A colisão com cometas de antimatéria que desintegraram os gases nos planetas telúricos.",
        "A perda de massa dos planetas internos para buracos negros microscópicos residuais.",
        "B",
        "Dentro da 'linha de congelamento', o calor solar impedia a condensação de água, metano e amônia, permitindo apenas a aglutinação de silicatos e metais; além da linha, os gelos formaram núcleos massivos que atraíram hidrogênio e hélio."
    ),
    (
        "O estudo de ambientes habitáveis fora da Terra expandiu-se com a descoberta de que luas geladas distantes podem abrigar condições favoráveis à vida microbiana. A lua Europa, de Júpiter, e Encélado, de Saturno, são alvos prioritários na busca por bioassinaturas no Sistema Solar devido à presença de:",
        "Vulcões ativos que expelem lava rica em aminoácidos aromáticos.",
        "Oceanos globais de água líquida sob crostas de gelo mantidos aquecidos por aquecimento de maré gravitacional.",
        "Atmosferas hiperoxigenadas sustentadas por fotossíntese de liquens alienígenas.",
        "Camadas superficiais de ozônio protetor contra a radiação solar ultravioleta.",
        "B",
        "As forças de maré geradas pelas interações orbitais flexionam o interior dessas luas, gerando calor geotérmico suficiente para manter vastos oceanos subsuperficiais líquidos com fontes hidrotermais."
    ),
    (
        "Ao calcular a relação entre a massa total e o volume ocupado pelos planetas gigantes, os astrônomos deparam-se com um valor surpreendentemente baixo para o senhor dos anéis. Em relação à densidade média, Saturno possui uma singularidade física notável no Sistema Solar. Qual é ela?",
        "É o planeta mais denso, superando a densidade do chumbo maciço.",
        "Sua densidade média é inferior à da água líquida (aproximadamente 0,69 g/cm³).",
        "A densidade é exatamente idêntica à do manto terrestre em todas as camadas.",
        "Possui densidade nula devido ao vácuo interno criado por seus anéis.",
        "B",
        "Saturno é o único planeta cuja densidade média calculada (0,69 g/cm³) é menor que a da água (1,0 g/cm³); teoricamente, se houvesse um oceano suficientemente vasto, ele flutuaria."
    ),
    (
        "Na mecânica orbital de corpos celestes em sistemas de três corpos, certas posições geométricas permitem que pequenos asteroides orbitem em sincronia estável com um planeta gigante. O que são os asteroides denominados 'Troianos' no contexto da mecânica celeste do Sistema Solar?",
        "Asteroides que viajam em trajetórias hiperbólicas fora do plano da eclíptica.",
        "Corpos rochosos aprisionados nos pontos de Lagrange estáveis (L4 e L5) que compartilham a órbita de um planeta, notadamente Júpiter.",
        "Fragmentos ejetados da crosta lunar que colidem sistematicamente com a Terra.",
        "Cometas que perderam completamente a cauda após cruzar o afélio.",
        "B",
        "Os asteroides Troianos estão gravitacionalmente presos nos pontos de equilíbrio de Lagrange L4 e L5 (60 graus à frente e 60 graus atrás do planeta em sua órbita ao redor do Sol)."
    ),
    (
        "Fotografias de cometas obtidas por telescópios espaciais e amadores frequentemente revelam dois prolongamentos brilhantes com colorações e curvaturas distintas no espaço. A formação das duas caudas distintas em um cometa ativo — a cauda de poeira e a cauda de íons — decorre de diferentes interações com o meio solar. Como elas diferem?",
        "A cauda de poeira segue fielmente o campo magnético do cometa, enquanto a cauda iônica cai em direção ao Sol.",
        "A cauda iônica (gás ionizado) interage fortemente com o vento solar e aponta quase em linha reta oposta ao Sol; a de poeira é empurrada pela pressão de radiação e curva-se ao longo da órbita.",
        "Ambas são idênticas em composição, mas a cauda de poeira só é visível em cometas periódicos curtos.",
        "A cauda iônica é formada por vapor de ferro e aponta para o polo sul do Sol.",
        "B",
        "A cauda de plasma/íons interage diretamente com o campo magnético e vento solar, ficando rigidamente alinhada na direção antissolar; as partículas de poeira sofrem pressão de radiação mais suave e mantêm inércia orbital."
    ),
    (
        "Diferentes populações de cometas exibem características orbitais distintas, refletindo suas origens em reservatórios separados nos confins do sistema. Qual é o principal reservatório de onde se originam a maior parte dos cometas de curto período (períodos orbitais inferiores a 200 anos), como o cometa Halley?",
        "O Cinturão Principal de Asteroides.",
        "O Cinturão de Kuiper e o disco disperso.",
        "A alta atmosfera de Vênus.",
        "A galáxia vizinha de Andrômeda.",
        "B",
        "Os cometas de curto período originam-se predominantemente no Cinturão de Kuiper e no disco disperso, cujas órbitas estão mais próximas do plano da eclíptica."
    ),
    (
        "No planalto vulcânico de Tharsis ergue-se uma colossal montanha de lava basáltica que ultrapassa em quase três vezes a altitude do Monte Everest na Terra. A maior estrutura vulcânica conhecida no Sistema Solar é o Monte Olimpo (Olympus Mons). Em qual planeta ela está situada e por que atingiu proporções tão monumentais?",
        "Em Vênus, devido à ausência de gravidade.",
        "Em Marte; sua altura monumental (mais de 21 km) decorre da baixa gravidade e da ausência de tectônica de placas móvel, acumulando lava no mesmo ponto.",
        "Na Lua, formada pela colisão com um asteroide de ferro puro.",
        "Em Mercúrio, pelo esmagamento do manto provocado pela contração térmica do núcleo.",
        "B",
        "Como Marte não possui placas tectônicas em deriva, as plumas de magma expeliram lava sobre o mesmo local da crosta por centenas de milhões de anos sob baixa gravidade, erguendo um vulcão colossal."
    ),
    (
        "A estabilidade dinâmica de luas e anéis ao redor de planetas massivos é governada pelo balanço entre forças de atração gravitacional e forças diferenciais de maré. O que representa o 'Limite de Roche' na astrofísica planetária, crucial para explicar a existência e permanência dos anéis planetários?",
        "A distância mínima na qual a fotossíntese de plantas espaciais é permitida.",
        "A distância orbital crítica dentro da qual as forças de maré de um planeta superam a coesão gravitacional de um satélite, despedaçando-o em pequenos fragmentos.",
        "A fronteira exata onde termina a atração gravitacional do Sol e inicia a de Alfa Centauri.",
        "A profundidade oceânica máxima suportada pelas sondas espaciais robóticas.",
        "B",
        "Quando um corpo celeste mantido por gravidade própria se aproxima de um planeta além do Limite de Roche, as tensões diferenciais de maré o desintegram, gerando sistemas de anéis."
    ),
    (
        "A superfície desta lua jupiteriana exibe dezenas de caldeiras ativas, lagos de enxofre líquido e plumas vulcânicas que se erguem a centenas de quilômetros no vácuo. Qual fenômeno explica a manutenção do calor interno e vulcanismo extremo na lua Io, o corpo vulcanicamente mais ativo do Sistema Solar?",
        "Fusão nuclear ativa de urânio em sua crosta superficial.",
        "Forças de maré contínuas provocadas pela atração gravitacional combinada de Júpiter e das luas vizinhas Europa e Ganimedes em ressonância orbital.",
        "Efeito estufa intenso alimentado por oceanos de nitrogênio gasoso.",
        "Constante bombardeamento de partículas solares na ausência de campos elétricos.",
        "B",
        "A órbita excêntrica de Io, sustentada por ressonância orbital de Laplace com Europa e Ganimedes, causa distorções gravitacionais periódicas em seu interior (marés terrestres de mais de 100 m), fundindo seu manto."
    ),
    (
        "A análise mineralógica e isotópica de fragmentos rochosos caídos do espaço revela a história térmica e química dos corpos parentais do Sistema Solar. Os meteoritos são classificados em três grandes grupos petrológicos com base em sua constituição mineral. Quais são eles?",
        "Gasosos, plasmáticos e hidrostáticos.",
        "Rochosos (aerólitos/condritos/acondritos), metálicos (sideritos) e mistos (siderólitos).",
        "Basálticos, vulcânicos e sedimentares calcários.",
        "Fósseis, radioativos e diamânticos.",
        "B",
        "A classificação clássica divide os meteoritos em rochosos (silicatos, subdivididos em condritos e acondritos), metálicos (liga ferro-níquel) e mistos/siderólitos (matriz metálica com silicatos)."
    ),
    (
        "Ao comparar imagens de satélite da Terra com mapas fotográficos de outros mundos rochosos, nota-se uma discrepância gritante na densidade de marcas de colisões cósmicas. Por que as crateras de impacto preservam-se quase intactas por bilhões de anos na superfície de Mercúrio e da Lua, enquanto na Terra são raras e erodidas?",
        "Porque a Terra é protegida por campos de força gravitacionais gerados pelo manto superior.",
        "Porque a Terra possui atividade geológica contínua (tectônica de placas, vulcanismo) e atmosfera dinâmica causadora de intemperismo e erosão, que apagam as crateras.",
        "Porque asteroides nunca colidiram com o planeta Terra na história geológica.",
        "Em razão do aumento de massa da Terra, que engoliu as crateras antigas.",
        "B",
        "Corpos sem atmosfera substancial e sem vulcanismo ativo (como a Lua e Mercúrio) não sofrem erosão eólica, fluvial ou renovação crustal tectônica, mantendo cicatrizes de impactos primitivos intactas."
    ),
    (
        "A sonda Voyager 2 registrou rajadas atmosféricas inacreditavelmente rápidas cruzando as nuvens escuras do planeta mais distante do Sol. Qual é a característica marcante do vento na atmosfera superior de Netuno que desafia os modelos meteorológicos de gigantes gelados?",
        "A ausência absoluta de correntes aéreas, permanecendo em calmaria estática perpétua.",
        "A ocorrência das velocidades de vento mais elevadas do Sistema Solar, ultrapassando 2.000 km/h em sentido contrário à rotação do planeta.",
        "Ventos formados exclusivamente por oxigênio puro a temperaturas de fusão do ferro.",
        "Correntes circulares que atraem meteoritos em espiral até o polo norte do astro.",
        "B",
        "A atmosfera de Netuno abriga os ventos mais violentos do Sistema Solar, alcançando velocidades supersônicas superiores a 2.000 km/h, movidos por um potente calor interno residual e baixa fricção."
    ),
    (
        "A astronomia do século XXI viveu uma verdadeira revolução conceitual quando telescópios em Monte Palomar detectaram um corpo de grande massa além de Netuno. O planeta anão Éris, descoberto em 2005 no disco disperso além do Cinturão de Kuiper, desempenhou papel histórico crucial na astronomia moderna porque:",
        "Comprovou a presença de alienígenas inteligentes nas bordas do sistema.",
        "Por ter massa comparável ou superior à de Plutão, precipitou a necessidade formal de a UAI definir criteriosamente o que constitui um planeta.",
        "Desviou a trajetória de Urano, alterando a duração das estações terrestres.",
        "Colidiu com Netuno, gerando a tempestade da Pequena Mancha Escura.",
        "B",
        "A detecção de Éris (com dimensões e massa comparáveis às de Plutão) evidenciou que centenas de corpos similares existiam nos confins do sistema, forçando a UAI a estabelecer a definição formal de 2006."
    ),
    (
        "Instrumentos a bordo de sondas interplanetárias de longo alcance registraram uma abrupta queda no fluxo de partículas de baixa energia oriundas do Sol e um aumento de raios cósmicos galácticos. O que representa a 'heliopausa', fronteira recentemente cruzada pelas sondas espaciais Voyager 1 e Voyager 2?",
        "O ponto exato onde a gravidade do Sol deixa de atuar sobre qualquer corpo celeste.",
        "O limite onde a pressão do vento solar não é mais capaz de repelir o meio interestelar de nossa galáxia, marcando o fim da heliosfera.",
        "O local onde todos os planetas ficam alinhados a cada ciclo solar de onze anos.",
        "A camada da atmosfera solar onde ocorrem as erupções solares de classe X.",
        "B",
        "A heliopausa é a borda externa da bolha magnética protetora gerada pelo vento solar (heliosfera); além dela, domina o fluxo de partículas e radiação cósmica do espaço interestelar."
    ),
    (
        "Em certas épocas do ano, observadores em todo o planeta voltam seus olhares para o céu noturno para admirar dezenas de meteoros cruzando o firmamento por hora. Qual propriedade físico-química dos cometas gera as periódicas 'chuvas de meteoros' observadas regularmente a partir da Terra?",
        "A ejeção de lava fervente que viaja em linha reta rumo à atmosfera terrestre.",
        "A dispersão de grãos de poeira e detritos sólidos ao longo da órbita do cometa quando ele se aproxima do Sol; ao cruzar essa trilha, a Terra atrai tais partículas.",
        "A colisão do cometa com a Lua gerando estilhaços de solo lunar que caem no equador.",
        "A ionização de nuvens de vapor de mercúrio liberadas pelas calotas polares de Marte.",
        "B",
        "Ao sublimar, os cometas deixam uma esteira de fragmentos sólidos ao longo de sua trajetória orbital. Quando a Terra atravessa esses rastros de poeira, milhares de partículas entram na atmosfera gerando chuvas de meteoros anuais (ex: Perseidas, Leonídeos)."
    ),
    (
        "O estudo das fases da matéria em condições de vácuo profundo demonstra por que corpos sem atmosfera não conseguem sustentar corpos hídricos perenes. Por que as superfícies de Mercúrio e da Lua são desprovidas de mares de água líquida, mesmo possuindo gelo preservado em certas regiões polares?",
        "Porque a água ferve e desintegra-se em plasma instantaneamente devido ao campo magnético.",
        "Porque a ausência de pressão atmosférica suficiente faz com que a água sublima diretamente (passando de sólido para vapor) sem permanecer no estado líquido na superfície.",
        "Porque todo o oxigênio desses corpos reagiu com titânio formando ligas metálicas impermeáveis.",
        "Porque a radiação cósmica transforma qualquer hidrogênio líquido em ouro maciço.",
        "B",
        "Pelo diagrama de fases da água, em pressões extremamente baixas como o vácuo espacial, a fase líquida é termodinamicamente instável; o gelo protegido nas sombras eternas de crateras polares sublima se aquecido."
    )
]

dificeis = [
    (
        "Um estudante de astronomia avalia duas afirmações sobre a formação e estrutura do Sistema Solar: I. Todos os planetas rochosos possuem atmosferas densas primordiais capturadas da nebulosa solar. II. A atração gravitacional do Sol diminui com o quadrado da distância, mas seu alcance teórico é infinito. Avalie a validade dessas proposições e o papel da linha de gelo.",
        "I é verdadeira e II é falsa, pois a gravidade cessa no Cinturão de Kuiper.",
        "I é falsa e II é verdadeira, pois os telúricos perderam suas atmosferas primordiais leves e desenvolveram atmosferas secundárias por desgaseificação e cometas.",
        "Ambas são absolutamente falsas segundo as leis da gravitação universal e termodinâmica.",
        "Ambas são verdadeiras, pois os planetas internos mantiveram hidrogênio nebular intacto.",
        "B",
        "Analisar a origem atmosférica dos planetas telúricos: devido à baixa massa e proximidade do Sol, Mercúrio, Vênus, Terra e Marte não conseguiram reter o hidrogênio nebular primordial leve, dissipando-o para o espaço; suas atmosferas posteriores (secundárias) surgiram do vulcanismo e de bombardeios cometários.",
        "Verificar a lei da gravitação de Newton e o papel das distâncias: a força gravitacional obedece a F = G(Mm)/r², decrescendo com o inverso do quadrado da distância sem atingir zero abruptamente; logo, I é falsa e II é verdadeira."
    ),
    (
        "Considere a Terceira Lei de Kepler (T² = a³, para período T em anos terrestres e semi-eixo maior 'a' em UA). Se um asteroide recém-descoberto no Cinturão Principal orbita a uma distância média de 4 UA do Sol, qual é o seu período orbital e como isso se relaciona com a dinâmica do cinturão?",
        "T = 2 anos terrestres, indicando que ele gira mais rápido que a Terra.",
        "T = 8 anos terrestres, revelando o aumento progressivo do ano planetário com a distância ao astro-rei.",
        "T = 16 anos terrestres, comprovando a desaceleração magnética de corpos sem atmosfera.",
        "T = 64 anos terrestres, evidenciando o efeito de maré imposto por Júpiter.",
        "B",
        "Aplicar a Terceira Lei de Kepler: T² = a³. Sabendo que o raio orbital médio a = 4 UA, calculamos a³ = 4³ = 64. Portanto, T = raiz quadrada de 64 = 8 anos terrestres.",
        "Interpretar fisicamente o resultado: quanto mais afastado do centro de atração gravitacional do Sol, menor a velocidade orbital e maior o perímetro da elipse, resultando em períodos de translação consideravelmente mais longos."
    ),
    (
        "Analise o equilíbrio hidrostático no interior do Sol. O que mantém a estrela estável sem sofrer colapso gravitacional catastrófico nem explodir para o espaço interestelar?",
        "A rotação hiperbólica da coroa solar que dissipa ondas sísmicas magnéticas.",
        "O equilíbrio exato entre a pressão de radiação e térmica gerada pelas reações de fusão nuclear no núcleo e a força de atração gravitacional exercida por toda a sua massa.",
        "A atração repulsiva dos elétrons livres que repelem os prótons por força gravitacional inversa.",
        "A presença de uma casca de ferro sólido na fotosfera que impede a expansão dos gases.",
        "B",
        "Compreender as forças em oposição no plasma estelar: a gravidade puxa continuamente toda a colossal massa solar (99,86% do sistema) em direção ao centro de gravidade, tendendo ao colapso.",
        "Identificar o mecanismo de sustentação: as reações de fusão no núcleo transformam hidrogênio em hélio gerando imensa pressão térmica e de radiação voltada para fora; o equilíbrio hidrostático é a perfeita equivalência entre essas duas forças antagônicas."
    ),
    (
        "Durante a reentrada atmosférica de um meteoroide, qual é o principal fenômeno físico responsável pela elevação extrema de temperatura e incandescência do ar ao redor do bólido?",
        "A combustão espontânea provocada pela reação química do silício com nitrogênio gasoso.",
        "A compressão adiabática violenta do ar à frente do corpo hipersônico (choque hidrodinâmico), somada ao atrito superficial.",
        "A fissão nuclear espontânea dos núcleos pesados contidos no mineral estelar.",
        "A atração elétrica de relâmpagos ionosféricos que descarregam no meteoro.",
        "B",
        "Identificar o regime hipersônico da entrada atmosférica: ao penetrar na atmosfera a velocidades entre 11 km/s e 72 km/s, o ar em frente ao corpo não tem tempo de se dispersar.",
        "Diferenciar atrito simples de compressão de choque: a compressão do gás é tão abrupta e extrema que sua temperatura sobe a milhares de graus Kelvin por compressão adiabática, gerando uma onda de choque de plasma que vaporiza o meteoroide e brilha como meteoro."
    ),
    (
        "Compare os perfis geodinâmicos de Vênus e da Terra. Ambos possuem dimensões, massas e composições médias bastante semelhantes, mas Vênus não apresenta placas tectônicas ativas. Qual é a principal consequência geofísica dessa diferença na liberação do calor interno venusiano?",
        "Vênus resfriou-se completamente e possui um núcleo rochoso totalmente inerte e congelado.",
        "O calor interno fica retido sob a litosfera espessa e rígida por longos períodos, culminando em eventos periódicos catastróficos de renovação vulcânica global da crosta.",
        "Vênus expele seu calor por ejeções massivas de gelo de amônia através de gêiseres polares.",
        "A crosta venusiana afunda continuadamente em fossas oceânicas preenchidas por ácido sulfúrico.",
        "B",
        "Reconhecer o mecanismo de transporte de calor térmico planetário: na Terra, a tectônica de placas atua como um radiador contínuo liberando calor interno nas dorsais meso-oceânicas e vulcões de subducção.",
        "Analisar o modelo de tampa estagnada (stagnant lid) de Vênus: sem placas móveis e ressecada pela ausência de água, a litosfera acumula calor do manto até que ocorrem surtos globais de recapeamento vulcânico há centenas de milhões de anos."
    ),
    (
        "Na análise espectral de cometas, por que a cauda de íons apresenta tonalidade tipicamente azulada enquanto a cauda de poeira reflete coloração branco-amarelada?",
        "Porque a cauda de íons absorve luz infravermelha e emite radiação gama secundária.",
        "A cauda iônica brilha por emissão fluorescente estimulada de íons excitados (como CO⁺), emitindo fótons azuis; a cauda de poeira apenas dispersa e reflete a luz solar contínua.",
        "A cauda de poeira é formada por diamantes que dispersam luz verde em prismas refratários.",
        "A coloração azulada é uma ilusão de óptica provocada pelo efeito Doppler relativístico.",
        "B",
        "Compreender a emissão atômica/molecular de gases ionizados: o monóxido de carbono ionizado (CO+) fluoresce intensamente ao ser excitado pela radiação ultravioleta solar, emitindo transições no comprimento de onda azul.",
        "Analisar a dispersão de luz em grãos sólidos: partículas sólidas microscópicas de silicatos e carbono dispersam passivamente a luz do espectro solar por espalhamento de Mie e reflexão, preservando a cor solar original."
    ),
    (
        "Avalie a estabilidade orbital dos planetas exteriores segundo as leis de Newton. Se a massa de Júpiter fosse subitamente reduzida à metade, qual seria a consequência gravitacional mais imediata para as órbitas dos asteroides e cometas do Sistema Solar?",
        "Todos os corpos do Sistema Solar escapariam imediatamente para o espaço extragaláctico.",
        "Muitas ressonâncias orbitais seriam alteradas, desestabilizando o equilíbrio orbital no Cinturão de Asteroides e defletindo fluxos de corpos menores em novas trajetórias excêntricas.",
        "A órbita da Terra se expandiria instantaneamente para além da órbita de Marte.",
        "O Sol deixaria de realizar fusão nuclear em virtude da queda na pressão bariocêntrica.",
        "B",
        "Compreender a função de Júpiter como 'escudo gravitacional' e regulador dinâmico: o campo gravitacional colossal de Júpiter organiza as lacunas de Kirkwood e ancora as ressonâncias no cinturão.",
        "Prever os efeitos perturbadores: a redução da massa jupiteriana romperia os equilíbrios de ressonância 2:1, 3:1 e 5:2, lançando milhões de corpos em órbitas cruzadoras de planetas internos ou ejetando-os."
    ),
    (
        "O planeta anão Plutão possui uma órbita com excentricidade considerável (e ≈ 0,25) e inclinação de mais de 17 graus em relação à eclíptica, chegando periodicamente a ficar mais próximo do Sol que Netuno. Por que Plutão e Netuno nunca colidem?",
        "Porque Netuno emite feixes de laser gravitacionais que afastam Plutão a cada aproximação.",
        "Devido a uma estável ressonância orbital de movimento médio de 3:2, além de órbitas inclinadas que nunca se interceptam no espaço tridimensional.",
        "Porque Plutão desloca-se a uma velocidade superior à da luz quando cruza a órbita de Netuno.",
        "Em razão de Plutão orbitar no sentido horário enquanto Netuno orbita no sentido anti-horário.",
        "B",
        "Avaliar a ressonância de movimento médio: para cada três órbitas que Netuno completa ao redor do Sol, Plutão completa exatamente duas (ressonância 3:2), mantendo-os sempre angularmente distanciados no periélio.",
        "Analisar a geometria espacial 3D: a órbita de Plutão é muito inclinada; quando está na distância correspondente à de Netuno, encontra-se centenas de milhões de quilômetros acima do plano orbital deste."
    ),
    (
        "Sobre a atmosfera de Marte, sabe-se que sua pressão superficial é de apenas ~0,6% da pressão terrestre. Qual fator evolutivo foi determinante para que Marte perdesse a maior parte de sua atmosfera primitiva densa?",
        "O bombardeio de raios gama emitidos por Saturno durante a era de gelo marciana.",
        "O resfriamento precoce de seu núcleo metálico menor, levando à extinção do campo magnético intrínseco e à subsequente erosão atmosférica contínua pelo vento solar.",
        "O consumo de todo o nitrogênio e oxigênio por densas florestas de fungos anaeróbios fósseis.",
        "A rotação hiperbólica que centrifugou os gases atmosféricos para os polos solares.",
        "B",
        "Compreender a geodinâmica e o tamanho planetário: por possuir apenas cerca de metade do raio da Terra e 11% de sua massa, o núcleo marciano resfriou-se mais depressa, cessando a convecção da geodínamo.",
        "Conectar a perda do campo magnético à erosão pelo vento solar: sem magnetosfera global para defletir o vento solar ionizado, as partículas de alta energia do Sol varreram lentamente grande parte da atmosfera marciana ao longo de bilhões de anos."
    ),
    (
        "A sonda New Horizons revelou que a superfície de Plutão exibe planícies de nitrogênio congelado (como Sputnik Planitia) quase sem crateras de impacto e com montanhas de gelo de água flutuantes. O que essa observação comprova sobre o astro?",
        "Que Plutão foi formado há menos de dez mil anos por colisão entre dois asteroides.",
        "Que Plutão possui atividade geológica recente e dinâmica de convecção térmica crustal, refutando a ideia de que corpos distantes são mundos geologicamente mortos.",
        "Que oceanos de magma basáltico quente cobrem o polo sul do planeta anão.",
        "Que o gelo de água é menos denso que o vapor de nitrogênio em temperaturas criogênicas.",
        "B",
        "Interpretar a ausência de crateras de impacto: crateras preservam-se indefinidamente em mundos mortos; a ausência delas indica que a superfície foi remodelada e renovada geologicamente há menos de 100 milhões de anos.",
        "Compreender a criogeologia de corpos transnetunianos: o calor residual do núcleo e o decaimento radioativo alimentam convecção lenta em camadas de gelos voláteis (nitrogênio, metano), fazendo blocos de gelo de água flutuarem como icebergs."
    ),
    (
        "Considere a massa e o raio dos planetas. Júpiter possui volume aproximadamente 1.300 vezes maior que o da Terra, mas sua massa é de cerca de 318 massas terrestres. O que esses dados revelam sobre a densidade e composição interna de Júpiter?",
        "Júpiter é feito de pedras metálicas maciças hipercomprimidas em estado sólido.",
        "Júpiter tem densidade média substancialmente menor que a da Terra (cerca de 1,33 g/cm³ versus 5,51 g/cm³), evidenciando sua constituição predominantemente gasosa de baixa massa atômica.",
        "A massa e o volume são incompatíveis, demonstrando erro de medição astronômica.",
        "Júpiter é oco por dentro e sustentado apenas por cascas eletrostáticas rotativas.",
        "B",
        "Calcular e correlacionar grandezas físicas básicas: densidade = massa / volume. Se o volume cresce 1.300 vezes e a massa cresce apenas 318 vezes, a densidade de Júpiter é menos de um quarto da densidade média terrestre.",
        "Relacionar densidade e constituição química: corpos de alta densidade (como a Terra, 5,5 g/cm³) são rochosos/metálicos; densidades próximas de 1,3 g/cm³ denunciam composição esmagadoramente dominada por hidrogênio e hélio."
    ),
    (
        "A magnetosfera da Terra atua como uma barreira de deflexão fundamental para a biosfera. Qual mecanismo no interior do planeta gera esse escudo contra as partículas do vento solar?",
        "A fricção mecânica das placas oceânicas durante terremotos de grande magnitude.",
        "A convecção turbulenta do ferro e níquel líquidos no núcleo externo terrestre, combinada com a rotação do planeta (efeito dínamo).",
        "A reflexão da luz solar pela camada de ozônio na estratosfera equatorial.",
        "A presença de minerais de quartzo piezoelétrico no assoalho da crosta continental.",
        "B",
        "Identificar os ingredientes físicos da geodínamo: um fluido condutor elétrico (ferro-níquel líquido no núcleo externo), calor suficiente para impulsionar a convecção térmica/composicional e rotação do planeta gerando força de Coriolis.",
        "Compreender a proteção da vida: esse dínamo auto-sustentado gera linhas de campo magnético dipolar que canalizam partículas cósmicas ionizadas para os polos (auroras), impedindo que desintegrem a camada atmosférica."
    ),
    (
        "Ao examinar um meteorito em laboratório geológico, cientistas identificam pequenas esferas milimétricas de silicatos denominadas 'côndrulos'. O que a presença de côndrulos revela sobre a história desse espécime?",
        "Trata-se de um fragmento ejetado recentemente por um vulcão ativo na superfície de Marte.",
        "Trata-se de um condrito primitivo, material não diferenciado que preserva amostras diretas da poeira condensada na nebulosa solar inicial sem ter sofrido fusão em um protoplaneta.",
        "É uma rocha sintética manufaturada por impacto de mísseis balísticos na alta atmosfera.",
        "Representa um pedaço do núcleo metálico diferenciado de um asteroide desintegrado.",
        "B",
        "Compreender o conceito de meteorito primitivo (condrito): os côndrulos são gotículas de rocha que se fundiram e resfriaram rapidamente no disco protoplanetário antes da aglutinação dos planetas.",
        "Diferenciar corpos diferenciados de não-diferenciados: rochas que integraram grandes corpos sofreram diferenciação magmática e perderam os côndrulos; logo, os condritos representam o fóssil material mais primitivo da formação do Sistema Solar."
    ),
    (
        "A atmosfera de Vênus apresenta ventos de super-rotação na alta atmosfera que circulam o planeta em apenas 4 dias terrestres, enquanto a superfície sólida gira em 243 dias. Qual parâmetro explica a brutal retenção de energia térmica na superfície desse mundo?",
        "O albedo extremamente baixo da atmosfera que absorve 100% da luz solar incidente.",
        "A extrema opacidade ao infravermelho de sua densa atmosfera (92 bar), associada a espessas nuvens de ácido sulfúrico que bloqueiam a radiação térmica emitida pelo solo.",
        "A fissão nuclear espontânea de urânio exposto em planícies de vidro vulcânico.",
        "A queima de compostos de nitrogênio por raios ionizantes que emanam de Mercúrio.",
        "B",
        "Analisar o balanço radiativo: as nuvens de Vênus têm alto albedo (refletem ~70% da luz visível solar), mas a fração de luz solar que penetra até o solo é convertida em radiação infravermelha.",
        "Compreender a opacidade térmica: com 92 atmosferas de pressão dominadas por CO2 e gotículas de H2SO4, os fótons infravermelhos sofrem incontáveis absorções e reemissões, aprisionando calor até o equilíbrio a 465 °C."
    ),
    (
        "Na exploração de corpos celestes gelados, define-se 'criovulcanismo' como o processo geológico no qual:",
        "Lava de basalto fundido é expelida sob tempestades de granizo glacial.",
        "Materiais voláteis como água, amônia e metano são expelidos no estado líquido ou vapor em ambientes de baixíssimas temperaturas, congelando rapidamente na superfície.",
        "O gelo é evaporado por lasers orbitais para perfuração científica de amostras.",
        "Fragmentos de ferro estelar sofrem combustão em contato com o nitrogênio sólido.",
        "B",
        "Definir criovulcanismo conceitualmente: em mundos externos gelados onde as rochas são de gelo de água duro como granito, o 'magma' é formado por substâncias de baixo ponto de fusão (água líquida, amônia, metano).",
        "Identificar ocorrências reais: o criovulcanismo foi observado em Encélado (gêiseres polares do polo sul alimentando o anel E de Saturno) e em Tritão (gêiseres de nitrogênio), impulsionado por gradientes térmicos internos."
    ),
    (
        "Por que as partículas do vento solar não colidem diretamente com a superfície da Terra, mas bombardeiam livremente a superfície da Lua?",
        "Porque a Lua é mais densa e atrai o vento solar por gravidade quântica.",
        "Porque a Terra possui uma magnetosfera global gerada pelo núcleo externo e uma atmosfera densa, enquanto a Lua não possui campo magnético global nem atmosfera protetora.",
        "Porque o vento solar é emitido exclusivamente no plano orbital da Lua.",
        "Em razão de a Terra ser oca e absorver as partículas em seus polos magnéticos.",
        "B",
        "Avaliar os escudos planetários: o campo geomagnético terrestre curva e deflete as partículas carregadas (prótons e elétrons solares) por força de Lorentz na magnetopausa.",
        "Contrastar com a Lua: desprovida de campo magnético significativo e sem envelope atmosférico, o regolito lunar recebe diretamente a radiação cósmica, implantando íons solares diretamente em suas rochas."
    ),
    (
        "Qual é a importância astronômica de objetos transnetunianos (TNOs) como Sedna, cuja órbita extremamente alongada (afélio superior a 900 UA) não é perturbada significativamente pela gravidade dos planetas gigantes conhecidos?",
        "Eles comprovam que o Sistema Solar está em rota de colisão com o centro da Via Láctea.",
        "Sua orientação orbital peculiar sugere a possível existência de um corpo massivo ainda não detectado (hipotético Planeta Nove) ou perturbações da nuvem molecular de nascimento do Sol.",
        "Demonstram que a teoria da gravidade de Newton não se aplica fora da órbita de Netuno.",
        "Indicam que o Sol captura planetas de outras estrelas a cada cem anos terrestres.",
        "B",
        "Analisar anomalias orbitais de TNOs distantes: Sedna, 2012 VP113 e outros corpos têm órbitas muito excêntricas com periélios além do alcance gravitacional de Netuno, agrupadas em direções específicas.",
        "Formular hipóteses científicas contemporâneas: o alinhamento orbital desses corpos extremos fomenta a hipótese astrofísica da perturbação gravitacional de um corpo massivo nos confins do sistema ou resquícios de encontros estelares primordiais."
    ),
    (
        "O modelo Nice de evolução dinâmica planetária sugere que, centenas de milhões de anos após a formação do Sistema Solar, ocorreu um período de migração planetária massiva. Qual evento marcante na história da craterização lunar e dos planetas internos está associado a essa instabilidade dinâmica?",
        "A extinção em massa do período Cretáceo.",
        "O Grande Bombardeamento Tardio (Late Heavy Bombardment), desencadeado pelo cruzamento de ressonâncias orbitais entre Júpiter e Saturno que desestabilizou o cinturão e o disco de planetesimais.",
        "A formação do efeito estufa em Vênus devido à colisão com cometas de metano.",
        "A fragmentação do planeta Terra que deu origem aos oceanos primitivos.",
        "B",
        "Compreender a migração planetária inicial: os gigantes gasosos formaram-se em configurações mais compactas; interações com planetesimais forçaram Saturno, Urano e Netuno para fora e Júpiter levemente para dentro.",
        "Relacionar ao Grande Bombardeamento: ao cruzarem a ressonância 2:1, as órbitas dos gigantes tornaram-se excêntricas, arremessando bilhões de asteroides e cometas em direção ao Sistema Solar interno e gravando crateras na Lua e nos telúricos."
    ),
    (
        "Por que a composição dos cometas é considerada o 'Santo Graal' para a compreensão da química pré-biótica e da origem dos oceanos terrestres?",
        "Porque os cometas são compostos inteiramente por bactérias fossilizadas em gelo seco.",
        "Porque eles preservam material primordial inalterado desde a formação da nebulosa solar e contêm água, monóxido de carbono e moléculas orgânicas complexas como aminoácidos (ex: glicina).",
        "Porque provam que a água da Terra veio do derretimento instantâneo dos anéis de Saturno.",
        "Em razão de todos os cometas possuírem núcleos de ouro puro rodeados por oxigênio gasoso.",
        "B",
        "Analisar o estado de preservação dos cometas: permanecendo nas profundezas criogênicas da Nuvem de Oort e Cinturão de Kuiper a ~30 K, os cometas sofreram alterações químicas mínimas desde há 4,6 bilhões de anos.",
        "Identificar descobertas de sondas (ex: Rosetta no cometa 67P): missões detectaram compostos orgânicos complexos, fósforo e o aminoácido glicina, apoiando teorias de entrega exógena de ingredientes pré-bióticos à Terra primitiva."
    ),
    (
        "A velocidade de escape de um corpo celeste depende de sua massa e raio (v = raiz quadrada de 2GM/R). Relacione esse conceito físico com a retenção de gases leves (hidrogênio e hélio) na atmosfera de Júpiter em oposição à Terra.",
        "A Terra tem velocidade de escape maior que Júpiter, mas o oxigênio expulsou o hidrogênio.",
        "A velocidade de escape de Júpiter (~60 km/s) é muito superior à da Terra (~11,2 km/s), superando com folga a velocidade térmica média das moléculas de hidrogênio e impedindo que escapem para o espaço.",
        "A velocidade de escape não afeta a retenção de gases, dependendo apenas do magnetismo lunar.",
        "O hidrogênio só escapa de planetas que possuem vulcões de rochas silicatadas.",
        "B",
        "Calcular a velocidade térmica dos gases: moléculas de hidrogênio gasoso em temperatura ambiente possuem velocidades médias de 1 a 2 km/s, com frações da cauda de Maxwell-Boltzmann atingindo mais de 10 km/s.",
        "Concluir sobre o aprisionamento gravitacional: na Terra (v_esc = 11,2 km/s), o hidrogênio molecular atinge velocidade de escape e se dissipa gradualmente (fuga hidrodinâmica/Jeans); em Júpiter (v_esc ≈ 60 km/s), o imenso poço de gravidade retém até os átomos e moléculas mais velozes."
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
  - "Sistema Solar"
  - "planetas rochosos"
  - "planetas gasosos"
  - "planetas anões"
  - "Cinturão de Asteroides"
  - "Cinturão de Kuiper e Nuvem de Oort"
  - "cometas e meteoroides"
fonte_bibliografica:
  - "BOCZKO, Roberto. Conceitos de Astronomia. São Paulo: Edgard Blücher, 1984."
  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018."
  - "CANALLE, João Batista Garcia. Olimpíada Brasileira de Astronomia e Astronáutica (OBA): Manual do Professor. Rio de Janeiro: UERJ/OBA, 2021."
  - "CHAISSON, Eric; MCMILLAN, Steve. Astronomy Today. 9. ed. Boston: Pearson, 2018."
  - "OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 4. ed. São Paulo: Livraria da Física, 2017."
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

- BOCZKO, Roberto. Conceitos de Astronomia. São Paulo: Edgard Blücher, 1984.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018.
- CANALLE, João Batista Garcia. Olimpíada Brasileira de Astronomia e Astronáutica (OBA): Manual do Professor. Rio de Janeiro: UERJ/OBA, 2021.
- CHAISSON, Eric; MCMILLAN, Steve. Astronomy Today. 9. ed. Boston: Pearson, 2018.
- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 4. ed. São Paulo: Livraria da Física, 2017.
""")

print("temp_draft.md gerado com sucesso para o Cap 14!")

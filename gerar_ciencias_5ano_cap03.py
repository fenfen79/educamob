# -*- coding: utf-8 -*-
import os
import subprocess
import sys

def main():
    dest = r"content/fundamental-1/5-ano/ciencias/cap-03-cobertura-vegetal-solos/ebooks/ef05ci03-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "5º Ano"',
        'disciplina: "Ciências"',
        'objeto_de_conhecimento: "Cobertura Vegetal, Conservação dos Solos e Qualidade das Águas"',
        'ebook_fonte: "ef05ci03.md"',
        'habilidades: "EF05CI03"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — Cobertura Vegetal, Conservação dos Solos e Qualidade das Águas",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    # 20 Questões Básicas (q01-q20)
    basicas = [
        (
            "Em Ciências Naturais, como podemos definir corretamente o solo?",
            [
                "Uma camada puramente inerte de pó de pedra sem qualquer forma de vida.",
                "Um sistema biofísico dinâmico e poroso, formado por minerais, matéria orgânica, água, ar e organismos vivos.",
                "Um plástico sintético fabricado por indústrias químicas para plantar flores.",
                "Uma rocha maciça impermeável que impede a passagem de qualquer líquido.",
                "Uma substância gasosa invisível que flutua acima da atmosfera terrestre."
            ],
            "B",
            "O solo é um ecossistema complexo e vivo resultante do intemperismo das rochas combinado à matéria orgânica decomposta e à atividade biológica."
        ),
        (
            "O que acontece quando uma gota de chuva atinge com alta velocidade um solo totalmente desprovido de vegetação (solo exposto)?",
            [
                "A gota transforma a terra em ouro mineral instantaneamente.",
                "O impacto mecânico quebra os agregados de terra em partículas finas que entopem os poros do solo (efeito de salpicamento).",
                "O solo fica dez vezes mais poroso e macio como uma esponja de banho.",
                "A água da chuva evapora em menos de um milissegundo gerando labaredas.",
                "A terra congela espontaneamente formando uma placa de mármore."
            ],
            "B",
            "Sem vegetação, a energia cinética do impacto da gota (splash effect) desagrega a terra, selando os microporos superficiais e impedindo a infiltração da água."
        ),
        (
            "Como a cobertura vegetal protege o solo contra a violência mecânica das chuvas torrenciais?",
            [
                "As folhas e copas funcionam como um 'guarda-chuva natural', interceptando as gotas e dissipando sua energia cinética.",
                "As árvores sugam as nuvens para longe do terreno impedindo qualquer precipitação.",
                "As folhas aquecem as gotas de chuva até virarem gelo seco antes de tocarem a terra.",
                "A vegetação cria um campo elétrico que repele a água de volta para o espaço sideral.",
                "As plantas queimam o solo de propósito para torná-lo resistente como aço."
            ],
            "A",
            "O dossel vegetal intercepta as gotas de chuva, que perdem velocidade e gotejam suavemente, protegendo a estrutura física dos agregados do solo."
        ),
        (
            "Qual é o papel desempenhado pela rede de raízes das plantas na estabilidade das encostas e morros?",
            [
                "As raízes lubrificam a terra com óleo mineral para que os morros escorreguem mais rápido.",
                "As raízes entrelaçam e amarram as partículas de terra, aumentando a coesão mecânica do solo contra deslizamentos.",
                "As raízes cortam o solo em blocos soltos para facilitar a erosão pelo vento.",
                "As plantas usam as raízes apenas para segurar pedras preciosas no subsolo.",
                "A malha radicular não exerce nenhuma função física ou mecânica no terreno."
            ],
            "B",
            "A trama radicular forma uma verdadeira malha de sustentação biológica que costura o perfil do solo, prevenindo deslizamentos e desmoronamentos de terra."
        ),
        (
            "O processo de lavagem e desgaste da camada fértil superior do solo provocado pela força das enxurradas e ventos chama-se:",
            [
                "Erosão.",
                "Floculação.",
                "Digestão mecânica.",
                "Fotossíntese profunda.",
                "Filtração osmótica."
            ],
            "A",
            "Erosão é o processo de desagregação, transporte e deposição de partículas de solo provocado por agentes dinâmicos como a água corrente e o vento."
        ),
        (
            "A camada de folhas secas, cascas de árvores e galhos caídos que forra o chão de uma floresta preservada é chamada de:",
            [
                "Serapilheira.",
                "Magma vulcânico.",
                "Asfalto vegetal.",
                "Lodo industrial.",
                "Granito poroso."
            ],
            "A",
            "A serapilheira é a camada orgânica que cobre o solo florestal, atuando como isolante térmico, barreira física contra o impacto da chuva e fonte de húmus."
        ),
        (
            "Como se denominam as faixas de vegetação nativa preservadas ao longo das margens de rios, córregos, nascentes e lagos?",
            [
                "Matas ciliares (ou florestas ripárias).",
                "Desertos costeiros.",
                "Monoculturas transgênicas.",
                "Cercas vivas artificiais de plástico.",
                "Dunas móveis de praia."
            ],
            "A",
            "As matas ciliares recebem esse nome em analogia aos cílios dos olhos, pois protegem as bordas dos cursos d'água contra o assoreamento e a degradação ambiental."
        ),
        (
            "O acúmulo excessivo de terra, areia e sedimentos erodidos no fundo do leito de um rio, tornando-o raso e propenso a transbordamentos, é chamado de:",
            [
                "Assoreamento.",
                "Evapotranspiração.",
                "Eutrofização térmica.",
                "Condensação freática.",
                "Cristalização magmática."
            ],
            "A",
            "O assoreamento ocorre quando sedimentos carregados pela enxurrada se depositam na calha fluvial, reduzindo sua profundidade e sua capacidade de escoamento."
        ),
        (
            "Por qual motivo um solo rico em vegetação e húmus consegue infiltrar muito mais água da chuva do que um terreno de terra batida e nua?",
            [
                "Porque a atividade biológica de raízes e animais como minhocas cria macroporos e canais que conduzem a água para o subsolo.",
                "Porque as plantas transformam a terra em metal poroso através de fotossíntese.",
                "Porque o solo sem plantas é feito de borracha sintética que repele a água.",
                "Porque as folhas secas bebem 100% da água antes que ela toque o chão.",
                "Porque a gravidade só funciona sobre terrenos que possuem árvores altas."
            ],
            "A",
            "A matéria orgânica e a bioturbação promovida por raízes e invertebrados estruturam o solo em agregados porosos que facilitam a drenagem e infiltração de água."
        ),
        (
            "Qual é o impacto imediato das queimadas frequentes sobre a vida microscópica e a fertilidade biológica do solo?",
            [
                "O calor queima a matéria orgânica viva e mata fungos e bactérias benéficos que nutrem as plantas.",
                "O fogo multiplica os microrganismos úteis tornando o solo dez vezes mais produtivo para sempre.",
                "As cinzas transformam a terra em um adubo químico eterno que dispensa novas chuvas.",
                "A queimada refrigera o solo permitindo o nascimento instantâneo de novas florestas.",
                "O fogo não tem nenhum efeito sobre a biologia do solo, pois atinge apenas o ar."
            ],
            "A",
            "O fogo destrói o húmus superficial e calcina microrganismos essenciais para a ciclagem de nutrientes (como bactérias fixadoras de nitrogênio e fungos micorrízicos)."
        ),
        (
            "Através de qual processo biológico as plantas absorvem dióxido de carbono ($CO_2$) da atmosfera e auxiliam na redução do efeito estufa planetário?",
            [
                "Fotossíntese.",
                "Transpiração cuticular.",
                "Digestão anaeróbia.",
                "Lixiviação.",
                "Salinização."
            ],
            "A",
            "Pela fotossíntese, as plantas retiram $CO_2$ do ar e utilizam a energia solar para produzir matéria orgânica (celulose e glicose), estocando carbono em sua biomassa."
        ),
        (
            "Como as folhas e galhos das árvores urbanas contribuem para purificar o ar que respiramos nas cidades movimentadas?",
            [
                "As superfícies cerosas e os pelos microscópicos das folhas retêm poeira, fuligem e partículas poluentes suspensas no ar.",
                "As árvores aspiram todo o oxigênio da rua e soltam fumaça industrial limpa.",
                "As plantas produzem vento artificial com força de furacão que empurra os carros.",
                "As folhas fabricam uma cúpula de vidro transparente sobre o bairro todo.",
                "A vegetação queima os escapamentos dos veículos através de magnetismo foliar."
            ],
            "A",
            "A superfície das folhas atua como um filtro físico mecânico que intercepta e fixa partículas de fuligem e poeira ($PM_{10}$ e $PM_{2{,}5}$), que depois são lavadas pela chuva."
        ),
        (
            "As grandes cidades com muito asfalto e poucos parques costumam ser mais quentes e secas que as áreas rurais vizinhas. Esse fenômeno climático urbano é denominado:",
            [
                "Ilha de calor urbana.",
                "Efeito estufa polar.",
                "Inversão magnética de rua.",
                "Brisa marítima reversa.",
                "Tornado de poeira asfáltica."
            ],
            "A",
            "As ilhas de calor decorrem da concentração de materiais que absorvem e retêm muito calor (asfalto e concreto) associada à escassez de vegetação e áreas úmidas."
        ),
        (
            "Qual é a função da sombra projetada pelas árvores da mata ciliar sobre a água de riachos e ribeirões?",
            [
                "Evitar o aquecimento excessivo da água, garantindo níveis adequados de oxigênio dissolvido para a respiração dos peixes.",
                "Fazer com que a água do rio congele mesmo no auge do verão tropical.",
                "Impedir que os peixes enxerguem a luz do Sol para que não fiquem cegos.",
                "Tornar o rio escuro e invisível para proteger a água de turistas.",
                "Destruir as algas microscópicas que servem de alimento para a fauna aquática."
            ],
            "A",
            "Água fria retém mais oxigênio dissolvido que água aquecida. A sombra das copas ciliares modera a temperatura hídrica, permitindo a sobrevivência da fauna aquática nativa."
        ),
        (
            "Quando a enxurrada arrasta o adubo químico (rico em nitrogênio e fósforo) de uma plantação sem mata ciliar para dentro de uma represa, ocorre a:",
            [
                "Eutrofização das águas.",
                "Purificação mineral instantânea.",
                "Vaporização completa do lago.",
                "Solidificação da água em pedra calcária.",
                "Dessalinização biológica forçada."
            ],
            "A",
            "O excesso de fertilizantes na água provoca a proliferação explosiva de algas superficiais (eutrofização), que bloqueiam a luz e esgotam o oxigênio ao morrerem."
        ),
        (
            "Em uma encosta de morro, a formação de fendas e buracos gigantescos provocados pela erosão hídrica descontrolada após o desmatamento recebe o nome de:",
            [
                "Voçoroca (ou boçoroca).",
                "Cratera de meteoro.",
                "Lençol freático exposto.",
                "Câmara de vácuo geológico.",
                "Duna fóssil."
            ],
            "A",
            "Voçorocas são grandes incisões erosivas no solo provocadas pelo escoamento concentrado e pelo solapamento do lençol freático, destruindo o relevo e terrenos agrícolas."
        ),
        (
            "O Código Florestal Brasileiro classifica as matas ciliares como APPs. O que significa a sigla APP na legislação ambiental?",
            [
                "Área de Preservação Permanente.",
                "Associação de Produtores de Petróleo.",
                "Área de Pavimentação Pública.",
                "Aplicação de Produtos Perigosos.",
                "Assoreamento Parcial Provisório."
            ],
            "A",
            "APP significa Área de Preservação Permanente, uma faixa de terra com função ambiental protegida por lei onde não é permitido desmatar nem edificar livremente."
        ),
        (
            "Por qual razão o plantio em curvas de nível (linhas curvas que seguem a mesma altitude do morro) é recomendado para a agricultura?",
            [
                "Porque freia a velocidade da enxurrada descendo o morro, facilitando a infiltração de água e impedindo a erosão.",
                "Porque faz as sementes germinarem em formato espiral decorativo.",
                "Para que o agricultor não precise utilizar tratores nem colheitadeiras.",
                "Porque as curvas atraem nuvens de chuva por magnetismo gravitacional.",
                "Apenas por razões de estética para fotografias aéreas da fazenda."
            ],
            "A",
            "As curvas de nível atuam como pequenas barreiras em degraus que quebram a velocidade da água que escorre encosta abaixo, retendo o solo fértil e promovendo a infiltração."
        ),
        (
            "A técnica agrícola conservacionista na qual as sementes são plantadas diretamente sobre os restos da colheita anterior, sem arar a terra, chama-se:",
            [
                "Plantio direto na palha.",
                "Queimada controlada periódica.",
                "Lavagem de solo por aspersão.",
                "Monocultura contínua de solo exposto.",
                "Despejo de cinzas industriais."
            ],
            "A",
            "O plantio direto mantém o solo coberto por matéria orgânica e palhada o ano todo, conservando a umidade, alimentando a biologia do solo e zerando a erosão hídrica e eólica."
        ),
        (
            "O que acontece com as nascentes de água doce de uma propriedade rural quando todo o topo do morro e a mata ao redor são desmatados?",
            [
                "A infiltração diminui drasticamente, o lençol freático rebaixa e as nascentes secam durante o período de estiagem.",
                "As nascentes passam a jorrar o triplo de água com vazão inabalável.",
                "A água das nascentes se transforma em refrigerante mineral com gás.",
                "As nascentes sobem até o topo do morro criando cascatas monumentais.",
                "O desmatamento não causa qualquer alteração na vazão de nascentes."
            ],
            "A",
            "Sem árvores para interceptar a chuva e facilitar a recarga profunda do lençol freático, a água escorre na superfície e as nascentes perdem o fluxo de alimentação no estio."
        )
    ]
    
    # 20 Questões Intermediárias (q21-q40)
    intermediarias = [
        (
            "No famoso experimento escolar das três garrafas plásticas cortadas em canaletas (Canaleta A com grama viva enraizada, Canaleta B com folhas secas e Canaleta C com terra solta nua), despeja-se 500 mL de água sobre cada uma. O que se observa na água recolhida no recipiente da Canaleta C?",
            [
                "A água sai rapidamente em grande quantidade, muito escura e turva, carregada de lama e sedimentos arrancados do solo desprotegido.",
                "A água sai perfeitamente transparente e cristalina, sem um único grão de terra.",
                "Toda a água é absorvida pela terra nua e nenhuma gota escapa pelo gargalo.",
                "A água escorre lentamente na forma de cubos de gelo cristalino.",
                "A terra da garrafa evapora no ar deixando a garrafa completamente vazia."
            ],
            "A",
            "No solo nu sem cobertura (Canaleta C), a energia da água arranca partículas desagregadas e as carreia em forma de enxurrada barrenta, evidenciando o poder destrutivo da erosão laminar."
        ),
        (
            "Comparando os resultados da Canaleta A (grama enraizada) com a Canaleta B (apenas folhas secas) no mesmo experimento, nota-se que ambas evitaram o carreamento de lama. No entanto, qual vantagem estrutural exclusiva a grama enraizada oferece na natureza?",
            [
                "A rede tridimensional de raízes vivas amarra o solo em profundidade, prevenindo deslizamentos e erosão em camadas profundas que a palha solta não segura.",
                "A grama viva consome toda a chuva impedindo que qualquer gota chegue ao lençol freático.",
                "As folhas secas são melhores porque atraem relâmpagos fertilizantes para o solo.",
                "A grama enraizada expulsa os nutrientes da terra tornando o solo infértil.",
                "Não existe nenhuma diferença entre raízes vivas e folhas mortas caídas na superfície."
            ],
            "A",
            "A serapilheira protege muito bem contra o impacto direto da chuva na superfície, mas apenas a rede densa de raízes vivas fornece ancoragem e coesão mecânica ao perfil profundo do terreno."
        ),
        (
            "Em um estudo de campo realizado em uma rodovia com tráfego intenso de caminhões a diesel, sensores mediram 80 microgramas por metro cúbico de material particulado ($PM_{10}$) no ar. Após a implantação de um parque linear arborizado de 40 metros de largura com árvores de folhas largas e pilosas, o índice caiu para 49 microgramas nas casas vizinhas. Esse benefício comprova que:",
            [
                "A vegetação urbana funciona como uma barreira física e um biofiltro mecânico que captura poluentes do ar por deposição foliar, protegendo a saúde respiratória humana.",
                "As árvores consomem a fumaça de caminhão e a transformam em óleo diesel limpo.",
                "O parque linear afastou os caminhões da rodovia através de forças magnéticas vegetais.",
                "As folhas das árvores produzem poeira tóxica que neutraliza os gases automotivos.",
                "A presença de árvores não teve relação com a melhora do ar, sendo apenas uma coincidência temporal."
            ],
            "A",
            "A barreira vegetal desacelera o vento e oferece imensa área superficial foliar onde micropartículas de fuligem se depositam, sendo retidas até a lavagem pelas chuvas."
        ),
        (
            "Uma represa hidrelétrica que recebia águas de um rio cujas margens foram totalmente desmatadas teve sua vida útil reduzida de 80 para 30 anos. A causa técnica primordial dessa redução foi:",
            [
                "O intenso assoreamento provocado pela erosão das margens desprotegidas, preenchendo o reservatório de lama e diminuindo o volume útil de água para geração de energia.",
                "O consumo excessivo de eletricidade pelas árvores que foram cortadas ao redor da represa.",
                "A transformação da água doce da represa em sal marinho por ação dos raios solares.",
                "O surgimento de peixes gigantes que comeram o concreto da parede da barragem.",
                "A perda da força gravitacional sobre as turbinas geradoras instaladas na usina."
            ],
            "A",
            "Sem a mata ciliar para reter os sedimentos da bacia, milhões de toneladas de terra erodida se depositam no fundo do reservatório, assoreando a represa e inutilizando as turbinas."
        ),
        (
            "Por que os fazendeiros que preservam faixas de mata nativa ao redor de suas lavouras registram menor incidência de pragas agrícolas e gastam menos com agrotóxicos químicos?",
            [
                "A mata nativa abriga predadores naturais (pássaros, morcegos, joaninhas, vespas) que controlam biologicamente as populações de pragas da lavoura.",
                "As árvores nativas produzem um veneno gasoso letal que mata todos os insetos do continente.",
                "A floresta atrai as pragas para que elas vivam felizes comendo apenas madeira podre.",
                "Os insetos têm medo de florestas escuras e fogem para países vizinhos.",
                "As plantas nativas constroem teias de aranha gigantescas que cobrem a lavoura inteira."
            ],
            "A",
            "A vegetação nativa fornece habitat, abrigo e alimento alternativo para agentes de controle biológico natural (inimigos naturais das pragas), prestando um serviço ecossistêmico de regulação."
        ),
        (
            "Em regiões de relevo serrano, como a Região Serrana do Rio de Janeiro, eventos de chuvas de verão de 200 mm em poucas horas frequentemente causam tragédias de deslizamento de terra. Nas encostas onde a mata nativa da Mata Atlântica foi substituída por pastagem rala ou construções irregulares, os desabamentos foram dez vezes mais frequentes. Isso ocorre porque:",
            [
                "A grama rala não possui raízes profundas para ancorar o solo, e a falta de árvores impede a interceptação da chuva, saturando rapidamente a terra e provocando escorregamento por peso.",
                "A Mata Atlântica é feita de árvores de ferro que pesam tanto que seguram a montanha no chão.",
                "A grama atrai tempestades com raios gravitacionais que empurram os morros para baixo.",
                "As casas das encostas derretem com a água da chuva transformando-se em sabão escorregadio.",
                "A água da chuva na cidade pesa o dobro da água que cai sobre a floresta nativa."
            ],
            "A",
            "A floresta madura possui raízes pivotantes profundas que ancoram as camadas de solo na rocha mãe e retira grandes volumes de água por evapotranspiração, mantendo a encosta estável."
        ),
        (
            "Durante um projeto numa bacia leiteira, um pecuarista resolveu cercar as margens do córrego de sua fazenda para impedir o acesso direto do gado à água, instalando bebedouros longe do rio. Em três anos, a mata ciliar regenerou espontaneamente. O que aconteceu com a qualidade da água do córrego?",
            [
                "A água ficou mais limpa e pura, cessou o pisoteio que destruía as margens e diminuiu a contaminação fecal por bactérias coliformes nascentes do estrume.",
                "A água do córrego secou completamente porque o gado parou de nadar no leito.",
                "O rio transbordou e inundou a sede da fazenda com água fervente sulfurosa.",
                "As vacas ficaram doentes porque a água de bebedouro limpo não possui lama medicinal.",
                "A cerca de arame atraiu ímãs subterrâneos que salinizaram as águas do ribeirão."
            ],
            "A",
            "Ao isolar o gado, evita-se a erosão das margens provocada pelos cascos, a turbidez da água cai e cessa a introdução direta de fezes animais ricas em patógenos bacterianos no manancial."
        ),
        (
            "Em áreas de cana-de-açúcar onde se aboliu a queimada da palha antes da colheita e adotou-se a colheita mecanizada de cana-crua, uma grossa camada de palha passa a cobrir o solo após a safra. Essa prática conservacionista resulta em:",
            [
                "Proteção contra a erosão pluvial, retenção de umidade no solo e eliminação da emissão de fumaça e fuligem que poluem o ar das cidades vizinhas.",
                "Destruição imediata da fertilidade do solo pelo apodrecimento tóxico da palha.",
                "Aumento das internações de crianças por bronquite asmática decorrente do cheiro da palha.",
                "Esgotamento de todas as fontes de água doce do estado de São Paulo.",
                "Necessidade de regar a plantação vinte vezes por dia com água potável engarrafada."
            ],
            "A",
            "A colheita crua conserva a umidade edáfica, recicla matéria orgânica no perfil do solo, bloqueia o nascimento de plantas daninhas e zera a poluição atmosférica por queimadas agrícolas."
        ),
        (
            "Em um bairro residencial planejado, a prefeitura substituiu calçadas de concreto impermeável por pisos drenantes intertravados e jardins de chuva arborizados. Durante temporais torrenciais de verão, a principal melhoria observada no sistema de microdrenagem foi:",
            [
                "A redução drástica do volume de enxurrada na rua, pois o piso permeável permite que a água infiltre no solo alimentando o lençol freático em vez de alagar as esquinas.",
                "A proliferação de jacarés e piranhas carnívoras nos canteiros das calçadas.",
                "O congelamento imediato dos bueiros transformando as ruas em pistas de esqui.",
                "O aumento da velocidade da enxurrada para mais de oitenta quilômetros por hora.",
                "A destruição dos pneus de todos os veículos que estacionam sobre o piso permeável."
            ],
            "A",
            "Pisos drenantes e jardins de chuva atuam como infraestrutura verde urbana, retendo a água de chuva na fonte e devolvendo-a ao ciclo hidrológico por infiltração e evapotranspiração."
        ),
        (
            "Por qual motivo a temperatura da água de um lago rodeado por floresta preservada é até 5 graus Celsius mais baixa do que a de um lago vizinho cercado por pastagem sem nenhuma árvore nas bordas?",
            [
                "A copa das árvores bloqueia a incidência direta da radiação solar térmica sobre o espelho d'água e a brisa fresca da evapotranspiração arrefece o ar circundante.",
                "As árvores jogam pedras de gelo natural na água durante as horas mais quentes do dia.",
                "A pastagem possui fornos subterrâneos que aquecem a água do lago por convecção nuclear.",
                "O lago desmatado contém água salgada pesada que ferve espontaneamente com o vento.",
                "Os peixes do lago florestado sopram ar frio da Antártica para se refrescarem."
            ],
            "A",
            "O sombreamento contínuo fornecido pelas árvores impede a absorção maciça de calor radiante solar na coluna d'água, mantendo o equilíbrio térmico essencial aos seres aquáticos."
        ),
        (
            "Em regiões de Cerrado e Caatinga, a substituição da vegetação nativa de raízes profundas por pastagens exóticas mal manejadas provoca, após alguns anos de uso contínuo, a 'Arenização' ou 'Desertificação' do solo. O mecanismo físico-químico causador desse processo é:",
            [
                "A exposição do solo ao sol escaldante oxida a matéria orgânica, a chuva lixivia os nutrientes e o vento remove as partículas finas de argila, deixando apenas areia estéril na superfície.",
                "O solo do Cerrado é feito de açúcar que derrete em contato com a respiração do gado.",
                "A Caatinga atrai o calor do núcleo da Terra quando perde suas plantas nativas espinhosas.",
                "O gado bebe os átomos de oxigênio do solo transformando a terra em areia de praia salgada.",
                "As plantas nativas cortadas se transformam em fogo subterrâneo que queima a terra por baixo."
            ],
            "A",
            "Sem a proteção das plantas nativas, o solo sofre perda de húmus por insolação intensa, desagregação da estrutura argilosa e arraste seletivo dos componentes finos pelo vento e enxurrada, restando uma matriz arenosa infértil."
        ),
        (
            "Num manancial hidrográfico que abastece um milhão de pessoas, qual é o impacto econômico e ecológico direto do assoreamento do rio formador da represa de captação?",
            [
                "A capacidade de armazenamento de água potável diminui ano a ano e a companhia de saneamento é obrigada a gastar milhões de reais em dragagem de lama e produtos químicos para tratar a água turva.",
                "A água da represa se transforma em ouro puro que enriquece os habitantes da metrópole.",
                "O custo do tratamento de água cai para zero porque a lama filtra todas as impurezas biológicas.",
                "A represa passa a gerar energia nuclear limpa sem precisar de combustível fóssil.",
                "Não ocorre nenhum impacto, pois rios assoreados transportam mais água do que rios profundos."
            ],
            "A",
            "O assoreamento reduz a reserva hídrica contra secas e eleva a turbidez da água bruta captada, encarecendo brutalmente os custos operacionais com sulfato de alumínio, cloro e dragagem mecânica."
        ),
        (
            "Em um experimento de feira de ciências sobre retenção de água, colocou-se 200 gramas de solo arenoso sem matéria orgânica em um funil com filtro de papel e 200 gramas de solo de mata rico em húmus em outro funil idêntico. Verteu-se 200 mL de água em cada um. O que os alunos observaram ao medir o líquido retido em cada amostra?",
            [
                "O solo de mata rico em húmus reteve mais de 120 mL de água em sua estrutura esponjosa, enquanto o solo arenoso deixou passar quase toda a água imediatamente.",
                "O solo arenoso reteve 100% da água transformando-se em uma rocha impermeável de mármore.",
                "Ambos os solos deixaram passar exatamente a mesma quantidade de água no mesmo segundo.",
                "O solo com húmus evaporou instantaneamente com a água sem deixar resíduo sólido no funil.",
                "A água do solo arenoso transformou-se em óleo lubrificante de motor de trator."
            ],
            "A",
            "O húmus e a matéria orgânica possuem extraordinária capacidade de retenção de água (capacidade de campo), agindo como uma esponja coloidal que retém umidade para as raízes e recarga gradual."
        ),
        (
            "Em áreas industriais que emitem dióxido de enxofre ($SO_2$) e óxidos de nitrogênio ($NO_x$), a presença de cinturões florestais no entorno das fábricas atenua os impactos da poluição porque:",
            [
                "As folhas das árvores absorvem frações desses gases poluentes através dos estômatos e metabolizam certos compostos em suas células vegetais com segurança biológica.",
                "As árvores queimam os gases tóxicos com fogo produzido nas copas à noite.",
                "A vegetação cria uma barreira magnética que desvia os ventos industriais para outros planetas.",
                "As árvores transformam o dióxido de enxofre em ouro líquido que escorre pelos troncos.",
                "A presença de árvores não exerce qualquer influência sobre a concentração de gases industriais."
            ],
            "A",
            "Muitas espécies vegetais tolerantes possuem mecanismos fisiológicos capazes de absorver e imobilizar gases ácidos e aerossóis poluentes em concentrações moderadas, melhorando o ar local."
        ),
        (
            "Um grupo de estudantes visitou uma horta comunitária e observou que entre as fileiras de alface e cenoura havia canteiros com flores de girassol e manjericão. O agrônomo explicou que essa técnica de consórcio vegetal e policultivo serve para:",
            [
                "Aumentar a biodiversidade local, repelir pragas agrícolas pelo aroma natural e atrair abelhas e polinizadores benéficos para as hortaliças.",
                "Gastar mais água de irrigação para esgotar as reservas hídricas do município.",
                "Fazer com que as cenouras fiquem com gosto de girassol doce e amarelo.",
                "Impedir que a luz do sol toque a terra da horta durante todo o dia.",
                "Atrair formigas cortadeiras gigantescas para que limpem os canteiros."
            ],
            "A",
            "A diversificação vegetal com plantas aromáticas e floríferas confunde pragas herbívoras por estímulos olfativos, atrai polinizadores e sustenta uma teia alimentar biológica equilibrada."
        ),
        (
            "Nas encostas da Serra do Mar por onde passam rodovias e ferrovias, equipes de engenharia ambiental utilizam a técnica de 'Hidrossemeadura' em taludes recém-cortados. Essa técnica consiste em:",
            [
                "Jatear sob pressão uma mistura aquosa de sementes de gramíneas, fertilizantes, mulch de celulose e fixadores para criar uma cobertura vegetal rápida que segure a terra contra a chuva.",
                "Pintar o barranco com tinta verde sintética para simular uma floresta sem precisar de plantas.",
                "Cobrir toda a encosta com placas maciças de aço inoxidável parafusadas na rocha.",
                "Jogar sal de cozinha na terra para que nenhuma planta cresça e estrague a estrada.",
                "Lançar água fervente sob pressão para queimar todas as raízes nativas da serra."
            ],
            "A",
            "A hidrossemeadura estabelece uma cobertura vegetal protetora de rápida germinação e crescimento sobre cortes de terra expostos, estancando a erosão laminar antes do primeiro temporal."
        ),
        (
            "Analisando a bacia hidrográfica regional, qual é a relação direta entre o estado de conservação da cobertura florestal das montanhas e a regularidade do fornecimento de energia elétrica nas residências do país?",
            [
                "A floresta preservada regula a vazão dos rios ao longo do ano por infiltração contínua, garantindo água nos reservatórios das hidrelétricas mesmo nos meses de estiagem.",
                "As árvores da montanha geram eletricidade estática nas folhas que é canalizada para a tomada das casas.",
                "Sem árvores na serra, os postes de luz de madeira da cidade apodrecem em dois dias.",
                "A floresta atrai relâmpagos que recarregam as turbinas elétricas da hidrelétrica a frio.",
                "Não existe nenhuma relação entre florestas de montanha e geração de energia elétrica."
            ],
            "A",
            "As florestas atuam como reguladores hidrológicos de bacia: ao transformar chuvas torrenciais em fluxo subterrâneo de base perene, mantêm rios com água suficiente para mover turbinas no inverno seco."
        ),
        (
            "Em regiões de planície aluvial que sofrem com cheias periódicas de rios, a impermeabilização das margens com muros de arrimo verticais de concreto e canalização do rio costuma transferir o problema da enchente para as cidades vizinhas situadas rio abaixo porque:",
            [
                "A calha lisa de concreto elimina o atrito com as margens e acelera a enxurrada, despejando um volume colossal de água em velocidade máxima sobre as áreas a jusante.",
                "O concreto fabrica água adicional através de reações exotérmicas com o ar úmido.",
                "As cidades vizinhas atraem as águas por magnetismo hidrostático de alta frequência.",
                "A canalização fecha o rio e força a água a correr por cima dos prédios da cidade.",
                "Os muros de concreto impedem que a água evapore para o céu durante o temporal."
            ],
            "A",
            "Canalizações retificadas aumentam a declividade e diminuem a rugosidade hidráulica, encurtando o tempo de concentração da bacia e empurrando picos de cheia violentos para as cidades a jusante."
        ),
        (
            "A prática agrícola da 'Rotação de Culturas' consiste em alternar no mesmo terreno, em diferentes épocas do ano, culturas exigentes em nutrientes (como o milho) com plantas leguminosas (como a soja ou o feijão). Essa prática preserva o solo porque as leguminosas:",
            [
                "Possuem bactérias simbióticas em suas raízes que fixam o nitrogênio do ar no solo, restaurando a fertilidade química natural da terra sem esgotar seus minerais.",
                "Eliminam completamente a necessidade de chuva na fazenda durante toda a safra.",
                "Consomem as pedras do solo transformando-as em argila fértil e macia.",
                "Impedem que a gravidade atue sobre as folhas do milho na safra seguinte.",
                "Fabricam água subterrânea através da quebra molecular de rochas profundas."
            ],
            "A",
            "As leguminosas estabelecem simbiose com bactérias do gênero Rhizobium que convertem $N_2$ atmosférico em compostos assimiláveis pelas plantas, enriquecendo o solo naturalmente."
        ),
        (
            "Em parques urbanos arborizados de grandes metrópoles, as medições de umidade relativa do ar no meio da tarde costumam ser de 20% a 30% maiores do que nas avenidas movimentadas sem árvores a 500 metros dali. A justificativa científica para essa diferença microclimática é:",
            [
                "A contínua evapotranspiração realizada pelas copas das árvores injeta vapor d'água no ar ambiente, enquanto o asfalto seco da avenida apenas aquece e resseca o ar circundante.",
                "Os parques possuem torneiras gigantescas que ficam ligadas o dia inteiro jogando água no céu.",
                "As árvores atraem nuvens de chuva para dentro do parque através de ímãs de neodímio foliares.",
                "O asfalto das avenidas bebe todo o vapor de água da atmosfera transformando-o em fumaça preta.",
                "A umidade do parque provém de geleiras subterrâneas que derretem no verão da cidade."
            ],
            "A",
            "Cada grande árvore urbana bombeia e evapotranspira centenas de litros de água por dia no ar, funcionando como climatizador evaporativo natural que eleva a umidade e amortece o calor sensível."
        )
    ]
    
    # 20 Questões Difíceis (q41-q60)
    dificeis = [
        (
            "Em uma encosta íngreme de 35 graus de inclinação na Serra do Mar, um trecho de mata nativa densa foi completamente suprimido para a implantação de uma pastagem com solo exposto. Em um evento meteorológico extremo associado a uma frente fria quase estacionária, precipitou-se um total acumulado de 220 mm de chuva em um intervalo de 18 horas. Sob a ótica da mecânica dos solos e da estabilidade de taludes, qual é a cadeia física de causalidade que deflagra o deslizamento catastrófico de terra na encosta desmatada?",
            [
                "A ausência de copas para dissipar a energia das gotas causa selamento superficial do solo; com a perda da ancoragem profunda das raízes e o aumento brutal do peso da terra saturada por infiltração tardia em trincas, a pressão neutra da água anula o atrito interno entre partículas de solo, superando a tensão de cisalhamento e rompendo a encosta.",
                "O deslizamento ocorre porque a pastagem atrai a força gravitacional da Lua com força três vezes maior do que a floresta de Mata Atlântica nativa.",
                "A terra da encosta escorrega porque a água da chuva dissolveu todas as rochas graníticas transformando o morro em petróleo líquido.",
                "A encosta desmorona porque as vacas da pastagem empurraram a montanha com seus chifres durante o temporal noturno.",
                "O solo escorrega porque a água fria da chuva congela instantaneamente no subsolo formando blocos de gelo que empurram o morro."
            ],
            "A",
            "Mecânica de encostas e perda de reforço radicular: A rede tridimensional de raízes lenhosas da floresta atua como microestacas de ancoragem mecânica, conferindo coesão aparente adicional ($c'$) ao perfil do solo e amarrando a camada inconsolidada de solo à rocha matriz subjacente.",
            "Pressão neutra e colapso de cisalhamento (Critério de Mohr-Coulomb): Conforme a chuva infiltra sem o controle da vegetação, a água preenche todos os poros do solo, gerando elevação extrema da poro-pressão (pressão neutra $u$). Essa pressão de água entre as partículas afasta os grãos minerais, reduzindo drasticamente a tensão efetiva ($\\\\sigma' = \\\\sigma - u$) e a resistência ao atrito interno. O peso monumental da massa de terra encharcada supera a resistência residual de cisalhamento, deflagrando escorregamentos translacionais devastadores de solo e rocha encosta abaixo."
        ),
        (
            "Ao longo de uma bacia hidrográfica de 500 km² de relevo suave-ondulado no interior de Minas Gerais, a retirada total da mata ciliar ao longo de 60 km do rio principal resultou em severa erosão laminar e em sulcos nas pastagens lindeiras. Levantamentos batimétricos apontam que o rio carreador descarrega anualmente cerca de 450.000 toneladas de sedimentos sólidos no reservatório da hidrelétrica local. Explique a cascata de impactos hidrológicos, biológicos e econômicos que esse assoreamento massivo produz sobre o ecossistema e sobre a sociedade humana.",
            [
                "O acúmulo de sedimentos diminui a profundidade e a lâmina de retenção de cheias da calha fluvial, acelera inundações catastróficas a montante, reduz a vida útil e a capacidade de reserva de água do reservatório para geração elétrica e encarece o tratamento de água pela turbidez excessiva.",
                "O assoreamento transforma a lama da represa em pó de diamante de altíssimo valor que enriquece os pescadores ribeirinhos.",
                "A chegada de 450.000 toneladas de sedimentos triplica a capacidade de geração de energia da hidrelétrica porque a lama empurra as turbinas com mais força.",
                "O rio assoreado se torna um canal de água mineral gaseificada pronta para o consumo sem necessidade de filtros ou cloro.",
                "A deposição de terra no fundo do rio impede que a gravidade atue sobre os peixes, que passam a voar sobre as cidades vizinhas."
            ],
            "A",
            "Morfodinâmica fluvial e transporte de sedimentos: A ausência da barreira filtrante da mata ciliar permite que a enxurrada carreie terra fértil diretamente para a calha do rio. Os sedimentos mais grossos sedimentam nos trechos de menor declividade e no remanso da represa, diminuindo a seção de escoamento e provocando extravasamentos rápidos mesmo em chuvas moderadas.",
            "Degradação da infraestrutura energética e de saneamento: O reservatório sofre colmatação contínua de seu volume útil morto e ativo, reduzindo a reserva estratégica contra secas plurianuais. A abrasão provocada por partículas de quartzo erodidas desgasta as pás das turbinas geradoras, e a turbidez de centenas de NTU exige gastos exorbitantes de coagulantes químicos pelas concessionárias públicas de saneamento para tornar a água tratável."
        ),
        (
            "Em uma pesquisa interdisciplinar de climatologia urbana e saúde coletiva, monitorou-se duas avenidas paralelas de 2 km de extensão com fluxo idêntico de 40.000 veículos por dia em uma metrópole. A Avenida 1 possui canteiro central estreito de asfalto cinza e ausência total de árvores; a Avenida 2 possui canteiro largo e calçadas com dossel contínuo de árvores frondosas (ficus, sibipirunas e ipês). Sensores registraram temperatura média do ar 4,8 °C menor e concentração de fuligem diesel ($PM_{2{,}5}$) 32% inferior na Avenida 2. Qual é a correlação biofísica entre a arborização urbana e a mitigação desses vetores de estresse ambiental?",
            [
                "A arborização substitui a conversão de radiação solar em calor sensível pelo consumo de energia latente de evapotranspiração, enquanto a grande área foliar atua como biofiltro que captura material particulado fino nos tricomas e estômatos, protegendo o trato respiratório dos moradores.",
                "As árvores da Avenida 2 emitem um campo eletromagnético que desvia a luz do Sol de volta para o espaço sideral sem aquecer a rua.",
                "A diferença ocorre porque os motoristas da Avenida 2 desligam os motores de seus carros para ouvir o canto dos pássaros nas árvores.",
                "As sibipirunas consomem o asfalto da rua e o transformam em terra fértil macia que não esquenta ao meio-dia.",
                "O calor e a fumaça da Avenida 1 são provocados por vulcões invisíveis que nascem sob calçadas de concreto desprovidas de plantas."
            ],
            "A",
            "Balanço micrometeorológico de energia: Na avenida sem vegetação, as superfícies minerais com alto calor específico e baixo albedo absorvem radiação de ondas curtas e a reemitem como radiação infravermelha de ondas longas e calor sensível ($H$), aquecendo violentamente a camada limite urbana e ressecando o ar. Na avenida arborizada, as copas absorvem radiação fotossinteticamente ativa e utilizam o calor para vaporizar água na transpiração foliar (fluxo de calor latente $\\\\lambda E$), refrigerando o microclima.",
            "Dinâmica de deposição e captura de aerossóis tóxicos: As partículas inaláveis finas de queima de diesel ($PM_{2{,}5}$), associadas a doenças cardiovasculares e câncer pulmonar, colidem por difusão browniana e sedimentação seca contra as folhas cerosas e pilosas da vegetação. As partículas ficam adsorvidas na camada de cera epicuticular até a ocorrência de chuvas, que as carreiam suavemente para os canteiros, funcionando como um eficiente escudo de saúde pública."
        ),
        (
            "Um grupo de biólogos e químicos aquáticos monitorou a ecologia de dois riachos de cabeceira adjacentes durante o mês mais quente do verão: o Riacho Verde (margens 100% florestadas com mata ciliar contínua) e o Riacho Claro (margens desmatadas com pastagem até a borda d'água). No Riacho Verde, a temperatura da água manteve-se em estáveis 19 °C e a concentração de oxigênio dissolvido em 8,5 mg/L. No Riacho Claro, a temperatura da água atingiu 29 °C ao meio-dia e o oxigênio despencou para 4,2 mg/L, culminando em estresse respiratório e desaparecimento de larvas de insetos aquáticos exigentes (efemerópteros e plecópteros). Explique a relação físico-química entre a temperatura da água e a solubilidade dos gases.",
            [
                "A solubilidade de gases em líquidos é um processo exotérmico governado pela Lei de Henry, diminuindo com o aumento da temperatura; logo, a insolação direta sobre águas desmatadas aquece o rio, reduz a oxigenação e eleva a demanda metabólica dos animais aquáticos até o colapso respiratório.",
                "O oxigênio da água desmatada evapora e se transforma em gás carbônico radioativo que queima as brânquias dos peixes.",
                "As árvores do Riacho Verde produzem oxigênio líquido puro em suas raízes e o injetam diretamente no fundo das pedras do rio.",
                "No Riacho Claro a água fica mais quente porque as piranhas carnívoras aquecem o leito através de atrito mecânico ao nadar.",
                "A temperatura da água não tem qualquer relação com o oxigênio, sendo o desaparecimento de insetos causado por cometas."
            ],
            "A",
            "Termodinâmica de solubilidade gasosa em matriz aquosa: Ao contrário de sólidos que geralmente aumentam a solubilidade com o calor, a dissolução de gases apolares como o oxigênio ($O_2$) em água líquida envolve calor de solvatação negativo ($\\\\Delta H_{\\\\text{sol}} < 0$). Com o aquecimento do riacho pela radiação solar direta desobstruída (ausência de copa ciliar), a energia cinética das moléculas de gás supera as fracas forças intermoleculares de dispersão com a água, expulsando o oxigênio dissolvido para a atmosfera.",
            "Estresse ecofisiológico de bioindicadores sensíveis: Simultaneamente à queda na disponibilidade estequiométrica de $O_2$ (de 8,5 para 4,2 mg/L), a elevação da temperatura em 10 °C duplica a taxa metabólica basal dos invertebrados pecilotérmicos (efeito $Q_{10}$), elevando seu consumo de oxigênio justamente quando o meio está desoxigenado, dizimando as populações de macroinvertebrados bioindicadores de águas pristinas."
        ),
        (
            "Durante um projeto de restauração florestal em uma fazenda de gado degradada no Vale do Paraíba, o solo encontrava-se severamente compactado nos primeiros 20 cm de profundidade, com densidade do solo de 1,65 g/cm³ (comparada a 1,10 g/cm³ na mata nativa adjacente). Os testes de infiltrômetro de anel concêntrico revelaram taxa de infiltração básica de míseros 4 mm/h na pastagem, contra 120 mm/h na floresta. Qual foi a estratégia agronômica de descompactação e regeneração biofísica empregada para restabelecer o ciclo hidrológico?",
            [
                "Subsolagem mecânica profunda para romper a camada compactada, seguida do plantio consorciado de adubos verdes de raízes agressivas e pivotantes (guandu e crotalária) e enriquecimento com serapilheira para restabelecer macroporos e matéria orgânica.",
                "Aplicação de dez toneladas de cal de parede para endurecer o solo até virar pedra sólida permanente.",
                "Inundação do terreno com água salgada do mar para dissolver os minerais argilosos da fazenda.",
                "Colocação de mais quinhentas cabeças de gado pesado para pisar o solo até que a terra vire pó fino.",
                "Queima anual repetida da vegetação com lança-chamas para queimar o excesso de matéria orgânica do subsolo."
            ],
            "A",
            "Diagnóstico físico edáfico da compactação: O pisoteio contínuo do gado sob carga excessiva e a dessecação solar colapsam a estrutura de agregados granulares, esmagando os macroporos responsáveis pela condutividade hidráulica saturada ($K_{\\text{sat}}$) e gerando um horizonte impermeável subsuperficial (pé-de-grade biológico).",
            "Engenharia biológica de restauração de agregados: A subsolagem mecânica rompe fisicamente o horizonte adensado sem inverter as camadas do solo. A semeadura densa de espécies de adubação verde com sistemas radiculares profundos e vigorosos (bioperfuração por raízes agressivas de leguminosas) penetra as fendas, deixando canais biogênicos estáveis quando as raízes se decompõem. A deposição de biomassa superficial alimenta a fauna edáfica (minhocas e fungos formadores de glomalina), reduzindo a densidade para valores próximos de 1,1 g/cm³ e elevando a capacidade de infiltração em dezenas de vezes."
        ),
        (
            "Na foz de uma bacia hidrográfica costeira, a conversão predatória de 70% da vegetação nativa da bacia em áreas urbanas asfaltadas e loteamentos sem infraestrutura pluvial modificou drasticamente o hidrograma de resposta a uma chuva torrencial de 80 mm. Em comparação com o hidrograma histórico da bacia preservada, quais alterações morfológicas na curva de vazão (tempo vs vazão) caracterizam a bacia urbanizada degradada?",
            [
                "Uma elevação explosiva e estreita do pico de cheia (vazão máxima até cinco vezes maior) associada a uma redução drástica do tempo de pico (tempo de concentração muito mais curto), seguida de queda abrupta para vazão de base quase nula no período seco.",
                "Uma curva totalmente plana e estável onde a vazão não sofre nenhuma variação mesmo durante temporais furiosos.",
                "A vazão do rio passa a correr em sentido oposto subindo as montanhas em direção às nuvens.",
                "O tempo de pico passa de duas horas para sessenta dias de espera até a chegada da primeira gota d'água.",
                "A bacia urbanizada para de escoar água porque o asfalto bebe toda a chuva que cai sobre as ruas."
            ],
            "A",
            "Hidrologia clássica de bacias florestadas: Em uma bacia preservada, a interceptação vegetal, a retenção na serapilheira e a alta taxa de infiltração nos macroporos do solo amortecem a onda de cheia, resultando em um hidrograma com curva achatada, pico de vazão baixo e longo tempo de retardo (tempo de concentração elevado), alimentando o fluxo de base subterrâneo por meses.",
            "Efeito da urbanização e impermeabilização no hidrograma: A perda da cobertura vegetal e a pavimentação em asfalto e concreto reduzem a infiltração para perto de zero e aceleram o escoamento através de galerias pluviais lisas. O coeficiente de escoamento superficial (coeficiente de *runoff* $C$) salta de 0,15 para 0,85+. O hidrograma exibe um comportamento 'em dente de serra' ou 'flashy': a vazão de pico atinge magnitudes monumentais em minutos, inundando várzeas a jusante, enquanto no período de estiagem o rio seca por completo pela ausência de recarga do lençol freático."
        ),
        (
            "Em zonas agrícolas de plantio extensivo de soja e milho sob relevo ondulado, a erosão hídrica em áreas sem conservação do solo pode carregar mais de 25 toneladas de solo fértil por hectare a cada ano. Qual é a perda agronômica e ecológica invisível associada a esse arraste de solo arável pela enxurrada?",
            [
                "A perda da fração coloidal mais rica do solo (argila e húmus), que concentra nutrientes vitais adsorvidos (cátions trocáveis de cálcio, magnésio, potássio e fósforo), empobrecendo a fertilidade da lavoura e assoreando mananciais.",
                "A destruição dos átomos de ferro da rocha mãe gerando radioatividade no subsolo.",
                "A criação de minas de ouro no meio da plantação que inviabilizam a passagem de tratores agrícolas.",
                "A perda exclusiva de ar atmosférico inútil que não tem qualquer função para o crescimento vegetal.",
                "O enriquecimento espontâneo dos rios que passam a produzir adubo líquido engarrafado de graça."
            ],
            "A",
            "Dinâmica de arraste seletivo da erosão laminar: A enxurrada superficial não arrasta o solo homogeneamente; ela carreia preferencialmente as frações de granulometria fina e baixa densidade (argilas e matéria orgânica humificada).",
            "Esgotamento da Capacidade de Troca Catiônica (CTC): Como são justamente as argilas e o húmus que possuem cargas elétricas negativas na superfície responsáveis por reter e disponibilizar cátions nutrientes essenciais ($Ca^{2+}$, $Mg^{2+}$, $K^+$) e fixar o fósforo assimilável, a erosão remove o 'coração químico' do solo. O agricultor é forçado a injetar doses massivas e crescentes de adubos minerais solúveis caros para compensar o empobrecimento químico, enquanto as partículas lixiviadas poluem e assoreiam os rios vizinhos."
        ),
        (
            "Em estudos de ecologia de paisagens fragmentadas, pesquisadores analisam a função dos 'Corredores Ecológicos' — faixas contínuas de mata nativa (geralmente estruturadas sobre matas ciliares ao longo de cursos d'água) que conectam fragmentos florestais isolados. Sob a ótica da conservação da biodiversidade e dos serviços ecossistêmicos, por que esses corredores ripários são vitais?",
            [
                "Permitem o trânsito seguro de animais silvestres, o fluxo gênico entre populações isoladas de plantas e animais, a dispersão de sementes e a manutenção simultânea da qualidade das águas da bacia.",
                "Servem apenas para que caçadores ilegais construam estradas de asfalto no meio da mata fechada.",
                "Impedem que os animais bebam água dos rios forçando-os a morrer de sede na floresta.",
                "Funcionam como barreiras de arame farpado vegetal que proíbem o crescimento de novas mudas nativas.",
                "Os corredores ecológicos não exercem qualquer impacto positivo sobre a fauna ou a flora da região."
            ],
            "A",
            "Genética de populações e efeito de borda em fragmentos florestais: Fragmentos florestais pequenos e ilhados sofrem depressão por endogamia, perda de variabilidade genética e susceptibilidade a eventos estocásticos de extinção local, além de forte dessecação pelo vento e invasão de espécies exóticas nas bordas.",
            "Conectividade estrutural e funcional das APPs ripárias: A interligação de fragmentos através de matas ciliares preservadas restabelece o fluxo gênico por meio da movimentação segura da mastofauna e avifauna dispersora de propágulos botânicos. Esse arranjo espacial não apenas salva populações da extinção genética, mas também blinda as bacias hidrográficas contra a erosão, demonstrando a perfeita sinergia entre preservação biológica e hídrica."
        ),
        (
            "Em um experimento agronômico de longa duração (20 anos) comparando três sistemas de manejo do solo no bioma Cerrado — Sistema 1: Plantio convencional com aração pesada e gradagem anual; Sistema 2: Plantio direto com rotação de culturas e palhada contínua; Sistema 3: Cerrado nativo preservado —, avaliaram-se o teor de carbono orgânico total do solo (COT) e a taxa de respiração microbiana. Os resultados atestaram que o Plantio Direto consolidado aproximou seus indicadores em mais de 85% dos níveis do Cerrado nativo, enquanto o Plantio Convencional perdeu 60% do carbono original. Explique a fundamentação físico-química dessa conservação de carbono.",
            [
                "A ausência de revolvimento mecânico do solo no plantio direto protege a matéria orgânica dentro dos macroagregados contra a oxidação microbiana acelerada, mantendo o solo protegido por resíduos e promovendo o sequestro contínuo de carbono no perfil.",
                "A aração do solo convencional é melhor porque enterra o carbono no núcleo de magma da Terra.",
                "O plantio direto perde carbono porque as raízes da soja consomem o solo transformando-o em vapor.",
                "A terra arada não precisa de carbono porque as plantas respiram exclusivamente nitrogênio líquido.",
                "O Cerrado nativo não possui carbono orgânico, sendo formado apenas por cinzas minerais estéreis."
            ],
            "A",
            "Mecanismos de estabilização do carbono no solo: A matéria orgânica edáfica é estabilizada fisicamente pela oclusão no interior de micro e macroagregados de solo, e quimicamente pela associação organomineral com superfícies de óxidos de ferro e alumínio e argilas.",
            "Impacto oxidativo do revolvimento mecânico convencional: A aração e a gradagem quebram mecanicamente os agregados protetores, expondo o húmus antigo ao oxigênio e ao aquecimento solar intenso. Essa aeração explosiva estimula bactérias e fungos heterotróficos a oxidarem a matéria orgânica em $CO_2$ gasoso (mineralização relâmpago), exaurindo o estoque de carbono. O plantio direto, ao eliminar a perturbação mecânica e manter constante aporte de palha e raízes, reestabelece a agregação e sequestra carbono no solo, mitigando as mudanças climáticas."
        ),
        (
            "As voçorocas constituem a forma mais severa e destrutiva de erosão hídrica continental acelerada por ação antrópica. Em muitas regiões de expansão urbana e agrícola desordenada, pequenas ravinas superficiais de enxurrada aprofundam-se até atingirem o lençol freático, provocando o colapso estrutural das paredes e crateras de dezenas de metros de largura e centenas de metros de comprimento. Qual é o papel das forças hidrodinâmicas e da vegetação no controle e na estabilização de voçorocas ativas?",
            [
                "O controle exige o desvio mecânico das enxurradas superficiais a montante, suavização dos taludes e plantio denso de espécies pioneiras com raízes profundas e bambus para frear o solapamento da base e restabelecer a estabilidade geotécnica.",
                "Para controlar uma voçoroca deve-se queimar todo o fundo da cratera com gasolina e óleo diesel.",
                "As voçorocas se fecham sozinhas em poucos dias quando o agricultor remove todas as cercas da fazenda.",
                "A única solução técnica é encher o buraco da voçoroca com lixo hospitalar e pneus velhos inflamáveis.",
                "A água subterrânea das voçorocas deve ser bombeada para o céu para que a terra seque e vire pedra indestrutível."
            ],
            "A",
            "Mecanismo de evolução regressiva de voçorocas: Além do arraste superficial promovido pela concentração de enxurradas mal drenadas (erosão pluvial concentrada), a voçoroca é escavada de baixo para cima pelo fenômeno de *piping* (erosão tubular subterrânea) e pelo solapamento da base pelo lençol freático aflorante, gerando o colapso gravitacional em blocos das margens verticais.",
            "Engenharia biológica e contenção integrada: A remediação exige intervenções integradas: 1) Obras de drenagem superficial a montante (canais de desvio e bacias de contenção) para impedir a entrada de água na cabeceira da voçoroca; 2) Retaludamento mecânico das paredes íngremes; 3) Construção de paliçadas de madeira e diques de pedras no fundo da vala para reter sedimentos e dissipar energia; 4) Reflorestamento maciço com gramíneas fixadoras, leguminosas arbustivas e árvores de enraizamento profundo, restabelecendo a coesão do solo e cicatrizando o relevo degradado."
        ),
        (
            "Em florestas tropicais maduras da Amazônia e da Mata Atlântica, a biomassa vegetal aérea e subterrânea estoca em média de 150 a 300 toneladas de carbono por hectare. Quando ocorre a conversão dessa floresta por corte raso e fogo para implantação de pastagem de baixa produtividade, a maior parte dessa biomassa é convertida em gases atmosféricos. Sob o ponto de vista biogeoquímico planetário, analise as implicações desse processo sobre o ciclo global do carbono e o balanço radiativo da Terra.",
            [
                "A combustão da madeira e a decomposição acelerada oxidam o carbono estocado na biomassa e no solo, liberando gigatoneladas de dióxido de carbono ($CO_2$) e metano ($CH_4$), gases de efeito estufa que retêm radiação infravermelha e aceleram o aquecimento global.",
                "A queima da floresta resfria o planeta Terra instantaneamente porque a fumaça bloqueia todo o calor do Sol para sempre.",
                "O carbono liberado na queima de florestas se transforma em água mineral pura nas nuvens da atmosfera.",
                "A queima de árvores remove os gases de efeito estufa do ar limpando a atmosfera em menos de 24 horas.",
                "O desmatamento não afeta o balanço de carbono porque o ar da Terra é um sistema aberto infinito que joga gases no espaço."
            ],
            "A",
            "Dinâmica do reservatório biológico de carbono: As florestas tropicais atuam como um dos maiores sumidouros terrestres de carbono da biosfera através da fotossíntese contínua de árvores centenárias que acumulam celulose, lignina e compostos húmicos no solo.",
            "Oxidação antrópica e forçamento radiativo: A queima rompe bruscamente esse reservatório vivo. Em poucas horas de fogo, reações de combustão completa e incompleta oxidam a biomassa em $CO_2$, monóxido de carbono ($CO$) e fuligem (aerossol de carbono negro). A perda do dossel acelera ainda a decomposição da matéria orgânica edáfica. O acúmulo desses gases na atmosfera intensifica a absorção da radiação infravermelha termal reemitida pela superfície terrestre, gerando um forçamento radiativo positivo que desregula os padrões climáticos globais."
        ),
        (
            "Em bacias hidrográficas agrícolas sujeitas a períodos de chuvas intensas, agricultores utilizam a técnica conservacionista de 'Barraginhas' (pequenas bacias de contenção escavadas no terreno em curvas de nível ao longo das estradas rurais e encostas). Qual é a contribuição biofísica dessas estruturas no controle de erosão e na recarga hidrológica?",
            [
                "As barraginhas interceptam as enxurradas lamacentas antes que ganhem velocidade, retendo os sedimentos e forçando a infiltração lenta da água retida para recarregar o lençol freático e perenizar nascentes.",
                "As barraginhas servem unicamente como piscinas térmicas de lazer para o gado nos dias frios de inverno.",
                "As pequenas bacias secam o lençol freático porque evaporam toda a água da chuva instantaneamente.",
                "A escavação de barraginhas enfraquece o centro de gravidade da Terra provocando terremotos locais.",
                "As barraginhas aumentam a velocidade das enxurradas para que a lama atinja as cidades vizinhas em segundos."
            ],
            "A",
            "Mecânica hidráulica da contenção pontual de enxurradas: Estradas rurais desprovidas de manejo atuam como verdadeiros canais artificiais de drenagem rápida de enxurradas, acelerando torrentes destrutivas que rompem encostas e assoreiam rios de cabeceira.",
            "Recarga hidrológica e desaceleração cinética: As bacias de retenção (barraginhas) interceptam e segmentam a lâmina d'água superficial em volumes manejáveis. Ao estancar a velocidade da torrente, os sedimentos erodidos decantam no fundo da bacia (desassoreando a jusante) e a lâmina líquida armazenada infiltra por gravidade nos horizontes permeáveis do solo ao longo de vários dias, elevando o nível piezométrico do lençol freático e mantendo as nascentes com água límpida durante o período de estiagem."
        ),
        (
            "Em áreas periurbanas de expansão imobiliária, a retirada indiscriminada da vegetação nativa para abertura de loteamentos frequentemente desrespeita os limites das 'Matas de Topo de Morro' e das APPs de bordas de tabuleiros. Sob a legislação ambiental e a geomorfologia de bacias, qual é o risco sistêmico dessa supressão na estabilidade ambiental da região?",
            [
                "Os topos de morro funcionam como áreas críticas de recarga hídrica e dispersão de águas; sua desnudação acelera o escoamento superficial encosta abaixo, intensificando a erosão, ravinamentos nas vertentes e enchentes devastadoras nos fundos de vale.",
                "A retirada da vegetação de topo de morro permite que a cidade receba luz solar durante a noite sem gastar energia.",
                "Os morros sem árvores ficam mais leves e flutuam sobre as nuvens da cidade.",
                "A supressão vegetal de topos de morro transforma o solo em mármore impermeável imune a enxurradas.",
                "Não existe nenhum risco ecológico, pois a água da chuva que cai no topo de morros desaparece por evaporação quântica."
            ],
            "A",
            "Papel geomorfológico das áreas de interflúvio e topos de morro: O topo dos divisores de água de uma bacia hidrográfica recebe a precipitação pluvial primária. Sendo áreas de máxima cota altimétrica, a integridade da cobertura vegetal garante que a água infiltre verticalmente, recarregando os aquíferos profundos que alimentam a rede de drenagem de toda a bacia.",
            "Degradação em cascata pelas encostas: Ao suprimir a vegetação do cume e asfaltar os divisores, a água da chuva é repelida pela crosta impermeabilizada e escoa superficialmente com imensa energia potencial gravitacional convertida em energia cinética. Ao descer pelas encostas em velocidade vertiginosa, a torrente escava ravinas, solapa taludes residenciais e afoga as comunidades localizadas nos fundos de vale em inundações e lamaçais catastróficos."
        ),
        (
            "Em plantações florestais comerciais de eucalipto ou pinus no Brasil, o manejo sustentável moderno proíbe o plantio contínuo em áreas contíguas infinitas, impondo o conceito de 'Mosaicos Florestais', intercalando talhões de espécies comerciais com amplas faixas de floresta nativa preservada e matas ciliares. Qual é a justificativa ambiental e hidrológica dessa arquitetura em mosaico?",
            [
                "A intercalação de matas nativas preserva corredores biológicos, modera o consumo hídrico da bacia, mantém a fauna controladora de pragas e protege os mananciais contra a exaustão provocada pelo crescimento acelerado da monocultura exótica.",
                "O mosaico é feito apenas para que a floresta de eucalipto pareça bonita em mapas turísticos coloridos.",
                "As matas nativas são plantadas para produzir madeira podre que alimente térmites destructores de casas.",
                "A mistura de espécies faz com que o eucalipto produza frutos comestíveis como mangas e laranjas doces.",
                "Os mosaicos florestais impedem que o oxigênio circule pela fazenda comercial."
            ],
            "A",
            "Hidrodinâmica e ecofisiologia de monoculturas florestais de rotação rápida: Espécies comerciais como o eucalipto possuem crescimento ultra-rápido com taxa de evapotranspiração elevada durante os primeiros anos de vida, o que em plantios homogêneos contínuos de milhares de hectares pode rebaixar o lençol freático local e secar pequenos cursos d'água de cabeceira.",
            "Equilíbrio ecossistêmico e sustentabilidade de bacia em mosaico: Ao estruturar a paisagem em mosaicos com faixas expressivas de vegetação nativa diversificada nas APPs e reservas legais, a bacia preserva sua capacidade de recarga hídrica subterrânea, reduz a velocidade do vento, atenua a pressão sobre os recursos hídricos compartilhados e abriga predadores e parasitoides que suprimem surtos de lagartas e besouros desfolhadores nos talhões produtivos."
        ),
        (
            "Em uma região costeira degradada, o governo estadual implementou o programa de 'Pagamento por Serviços Ambientais' (PSA Hídrico), remunerando financeiramente produtores rurais que conservam ou recuperam florestas nativas e matas ciliares em suas propriedades. Sob a perspectiva da economia ecológica e da engenharia ambiental, qual é a justificativa para remunerar quem preserva árvores na beira dos rios?",
            [
                "A preservação florestal gera 'serviços ecossistêmicos' valiosos (água limpa e regular, controle de enchentes, retenção de sedimentos) que reduzem os custos públicos com dragagem e tratamento de água nas cidades a jusante, tornando o pagamento justo e economicamente vantajoso para a sociedade.",
                "O pagamento é realizado porque as árvores produzem cédulas de papel-moeda em suas folhas durante a primavera.",
                "Os fazendeiros recebem dinheiro para comprar motosserras elétricas e derrubar mais florestas nativas.",
                "O governo paga os proprietários para que eles fechem os rios impedindo a água de chegar às torneiras da população urbana.",
                "Não há justificativa econômica racional, sendo apenas uma doação governamental desprovida de benefícios coletivos."
            ],
            "A",
            "Internalização de externalidades ecológicas positivas: Na economia convencional, o proprietário rural é incentivado a desmatar até a margem do rio para produzir grãos ou carne, transferindo os custos da degradação (assoreamento, contaminação de mananciais, enchentes) para as companhias de saneamento e para a população urbana que vive a jusante.",
            "Racionalidade econômica do PSA Hídrico: A preservação e restauração florestal produzem serviços ambientais tangíveis e mensuráveis: retenção de milhões de toneladas de sedimentos que assoreariam reservatórios, purificação natural da água por biofiltração e amortecimento de cheias torrenciais. O custo financeiro de remunerar os agricultores (PSA) representa uma fração ínfima da economia gerada na operação das estações de tratamento de água (menor dosagem de produtos químicos) e na dragagem de represas, configurando um investimento com alto retorno socioeconômico e ecológico."
        ),
        (
            "Em regiões de manguezal e florestas estuarinas ao longo da costa brasileira, a vegetação possui raízes escoras e pneumatóforos (raízes respiratórias que emergem verticalmente da lama). Quando tempestades oceânicas violentas e ressacas marinhas atingem o litoral, os manguezais preservados protegem as cidades costeiras da destruição. Explique a física da dissipação de energia das ondas pelos manguezais.",
            [
                "A complexa e densa malha aérea e radicular dos manguezais funciona como um labirinto hidráulico de alto atrito que dissipa a energia cinética das ondas e ressacas marinhas, prevenindo a erosão costeira e protegendo a infraestrutura das cidades.",
                "As árvores de mangue produzem ondas magnéticas que empurram os oceanos para longe do continente.",
                "O manguezal aquece a água do mar até congelar as ondas em gigantescas geleiras litorâneas instantâneas.",
                "As raízes de mangue sugam o oceano inteiro para o subterrâneo quando surge uma tempestade no mar.",
                "A presença de manguezais atrai ressacas com o triplo de altura e violência destruindo os portos marítimos."
            ],
            "A",
            "Hidrodinâmica de ondas em estuários vegetados: As ondas marítimas e marés de tempestade carregam imensa quantidade de energia cinética e quantidade de movimento mecânico ($\\\\frac{1}{2} m v^2$), com potencial devastador sobre orlas urbanizadas desprovidas de amortecedores naturais.",
            "Dissipação por turbulência e retenção de lama sedimentar: A floresta de mangue é adaptada a solos inconsolidados e anóxicos, desenvolvendo uma rede tridimensional intrincada de raízes suporte arqueadas (raízes escoras da *Rhizophora mangle*) e pneumatóforos verticais densos (*Avicennia schaueriana*). Essa malha densa impõe elevadíssima resistência por arraste hidrodinâmico ao avanço da lâmina líquida, forçando a quebra prematura das ondas por atrito e dissipação viscosa de energia, além de reter os sedimentos lamosos e proteger as cidades litorâneas contra a erosão costeira e o avanço do nível do mar."
        ),
        (
            "Em projetos de recuperação de nascentes degradadas no interior do Brasil, ambientalistas isolam a área ao redor do 'olho d'água' com cerca protetora em um raio mínimo de 50 metros e realizam o plantio adensado de espécies nativas hidrófilas (como embaúbas, ingás e sangras-d'água). Após três anos de isolamento e manejo, a nascente que antes secava no inverno passa a verter água límpida durante os 365 dias do ano. Qual é a explicação hidrológica para essa perenização?",
            [
                "A eliminação do pisoteio do gado descompacta o solo, a matéria orgânica e a trama radicular aumentam a porosidade e a infiltração de água da chuva na área de recarga, alimentando continuamente o lençol freático que verte na nascente.",
                "As árvores hidrófilas fabricam água no laboratório de suas folhas utilizando energia solar e sal mineral.",
                "A cerca de arame farpado impede que a gravidade atue sobre a água da nascente deixando-a líquida o ano todo.",
                "A presença de embaúbas faz com que chova todos os dias exatamente sobre o olho d'água mesmo no auge do inverno seco.",
                "A nascente passa a jorrar água porque as raízes das árvores perfuram o núcleo de magma da Terra."
            ],
            "A",
            "Etiologia da dessecação de nascentes em áreas degradadas: O olho d'água representa a interseção física onde o lençol freático subterrâneo aflora na superfície do terreno. Com o desmatamento e o pisoteio animal contínuo, a taxa de infiltração na bacia de contribuição é drasticamente deprimida, e as águas pluviais escoam em enxurradas rápidas, impedindo a recarga profunda; na estiagem, o lençol freático rebaixa abaixo da cota da nascente, e o córrego seca.",
            "Restauração do fluxo de base hidrológico: O isolamento biológico da APP e o plantio de espécies pioneiras hidrófilas cessam o distúrbio mecânico. As raízes nativas promovem a bioperfuração de macroporos estáveis e a deposição contínua de serapilheira humificada regenera a capacidade de infiltração do terreno. Toda a chuva é absorvida e retida como reserva subterrânea nos horizontes permeáveis, elevando o nível piezométrico do lençol de modo sustentável, garantindo vazão perene e água límpida de alta qualidade ao longo de todo o ano hidrológico."
        ),
        (
            "Em áreas degradadas pela mineração de ferro ou bauxita a céu aberto, onde toda a cobertura vegetal e o horizonte fértil de solo foram completamente removidos deixando apenas estéreis de rocha e rejeitos minerais nus, os agrônomos utilizam a técnica de 'Transposição de Serapilheira e Topsoil'. Essa técnica consiste em:",
            [
                "Retirar a camada superficial fértil de solo (topsoil) e as folhas secas de uma área vizinha autorizada para supressão e espalhá-la sobre o rejeito minerado, transferindo sementes nativas, fungos micorrízicos e nutrientes para acelerar a regeneração natural.",
                "Lançar cimento e concreto líquido sobre a mina para que o rejeito mineral não entre em contato com a chuva.",
                "Pintar as pedras de ferro com cal verde para enganar os animais silvestres e atraí-los para a área.",
                "Queimar os rejeitos com fogo químico a 2.000 graus Celsius para fundir as rochas em placas de vidro impermeável.",
                "Inundar toda a cava de mineração com ácido sulfúrico concentrado para dissolver os minerais pesados."
            ],
            "A",
            "Déficit biológico e edáfico em cavas de mineração: A remoção do solo vegetal elimina o banco de sementes nativas, a microfauna e a biota fúngica essencial à nutrição mineral das plantas, deixando um substrato inerte, hipercompactado e desprovido de matéria orgânica onde a colonização espontânea levaria séculos.",
            "Mecânica ecológica da inoculação de topsoil: Ao resgatar e transpor a camada superior de 20 a 30 cm de solo orgânico (topsoil) e a serapilheira de áreas recém-suprimidas, inocula-se no substrato degradado uma rica herança ecológica: milhares de propágulos e sementes florestais viáveis, hifas e esporos de fungos micorrízicos arbusculares (que auxiliam na absorção de fósforo em solos pobres), nódulos bacterianos fixadores de nitrogênio e matéria orgânica coloidal. Essa inoculação biológica acelera em décadas a sucessão ecológica pioneira e reestabelece a proteção contra erosão em curto prazo."
        ),
        (
            "Em áreas agrícolas sujeitas à erosão eólica severa (como faixas arenosas do interior do Rio Grande do Sul e do Nordeste), agricultores implementam os chamados 'Quebra-Ventos' (cortinas densas de árvores de porte alto e médio plantadas perpendicularmente à direção dos ventos dominantes). Qual é o princípio mecânico de conservação do solo fornecido pelos quebra-ventos?",
            [
                "As árvores reduzem a velocidade e a turbulência do vento rente à superfície do solo, mantendo a velocidade abaixo da velocidade de cisalhamento crítica capaz de arrancar e transportar partículas de solo fértil (saltação e suspensão eólica).",
                "As árvores atraem o vento para o interior de seus troncos e o transformam em água mineral subterrânea.",
                "A cortina de árvores impede que a luz do sol toque a plantação durante as 24 horas do dia.",
                "Os quebra-ventos funcionam como ímãs gigantescos que atraem furacões marítimos propositalmente.",
                "As árvores produzem um muro invisível de chumbo atômico que proíbe o ar de respirar na fazenda."
            ],
            "A",
            "Mecânica da erosão eólica e velocidade de limiar: O vento exerce uma força de cisalhamento aerodinâmico sobre o solo seco e desprotegido. Quando a velocidade do ar supera a velocidade de atrito de limiar ($u_{*t}$), os grãos de areia e agregados finos entram em movimento por rastejamento superficial, saltação mecânica violenta e suspensão atmosférica, desértificando o terreno e destruindo plântulas jovens por abrasão mecânica.",
            "Aerodinâmica de barreiras vegetais semipermeáveis: A cortina florestal de quebra-vento semipermeável (com cerca de 40% a 50% de porosidade óptica) obriga a massa de ar em movimento a subir e filtrar-se suavemente por entre as copas, eliminando turbilhões destrutivos a sotavento. A velocidade do vento rente ao solo é deprimida em até 70% por uma distância equivalente a 15 a 20 vezes a altura das árvores, blindando o solo fértil contra a perda eólica e conservando a umidade do ar na cultura protegida."
        ),
        (
            "Num território hidrográfico periurbano de 100 km² sujeito a enchentes catastróficas, o plano diretor municipal optou pela implementação de 'Soluções Baseadas na Natureza' (SbN), restaurando 800 hectares de várzeas e planícies aluviais com vegetação nativa em vez de canalizar o rio em concreto armado. Engenheiros atestaram que a área restaurada absorveu o impacto de cheias com economia de centenas de milhões de reais em obras civis. Qual é a dinâmica hidrológica que fundamenta a eficácia das planícies de inundação naturais?",
            [
                "As várzeas florestadas funcionam como gigantescos 'pulmões hídricos' e bacias naturais de amortecimento temporário de cheias, onde a rugosidade da vegetação desacelera a correnteza, armazena volumes colossais de água e devolve a vazão suavemente após o temporal.",
                "As várzeas florestadas canalizam o rio com paredes de vidro invisíveis acelerando a água até o mar.",
                "A vegetação das várzeas consome a água da enchente transformando-a em pedras de calcário sólido.",
                "As plantas nativas das várzeas atraem tempestades exclusivas para o centro da floresta sem molhar a cidade vizinha.",
                "A restauração de várzeas impede que a chuva caia sobre o município através de gravidade reversa."
            ],
            "A",
            "Morfologia de planícies de inundação como amortecedores de cheia: Em seu estado biogeomorfológico equilibrado, rios meândricos comunicam-se naturalmente com suas planícies de inundação (várzeas) durante picos de cheia extraordinários. A planície de inundação atua como uma colossal câmara de expansão volumétrica natural.",
            "Retenção temporária e dissipação de pico no hidrograma: Quando as águas transbordam sobre a várzea florestada, a alta rugosidade hidráulica (coeficiente de Manning elevado) exercida pelos caules e serapilheira desacelera drasticamente a velocidade da correnteza. Milhões de metros cúbicos de água são temporariamente retidos na lâmina aluvial como em um reservatório gigante, infiltrando no solo e sendo devolvidos à calha principal ao longo de vários dias após o cessamento da chuva. Esse amortecimento natural achata o hidrograma de cheia a jusante e protege as cidades contra inundações fatais, a uma fração do custo de canalizações de concreto caras, perigosas e ambientalmente nefastas."
        )
    ]
    
    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI03 | dificuldade: basico | objeto: cobertura-vegetal-conservacao-solos-aguas -->")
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
    
    # Processa as 20 questões intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI03 | dificuldade: intermediario | objeto: cobertura-vegetal-conservacao-solos-aguas -->")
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
    
    # Processa as 20 questões difíceis
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI03 | dificuldade: dificil | objeto: cobertura-vegetal-conservacao-solos-aguas -->")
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
    lines.append("- BRADY, Nyle C.; WEIL, Ray R. Elementos da Natureza e Propriedades dos Solos. 3. ed. Porto Alegre: Bookman, 2013.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- ODUM, Eugene P.; BARRETT, Gary W. Fundamentos de Ecologia. 5. ed. São Paulo: Cengage Learning, 2007.")
    lines.append("- PRIMACK, Richard B.; RODRIGUES, Efraim. Biologia da Conservação. Londrina: E. Rodrigues, 2001.")
    lines.append("- RICKLEFS, Robert E. A Economia da Natureza. 6. ed. Rio de Janeiro: Guanabara Koogan, 2010.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Executando validador...")

    cmd = [sys.executable, "validador_educamob.py", tmp, dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()

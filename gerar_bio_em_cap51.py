# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 51: Origem da Vida e Teorias Evolutivas - Lamarckismo e Darwinismo
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess
import difflib

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo
    # =========================================================================
    {
        "enunciado": "A corrente de pensamento biológico dominante até o início do século XIX que sustentava que as espécies biológicas foram criadas imutáveis e perfeitas é o:",
        "correta": "Fixismo (ou criacionismo fixista).",
        "distratores": [
            "Darwinismo social.",
            "Neodarwinismo moderno.",
            "Uniformitarianismo geológico.",
            "Lamarckismo transformista."
        ],
        "res": "O fixismo postulava que as espécies eram formas estáticas, imutáveis desde a sua criação divina, não sofrendo modificações anatômicas ou fisiológicas ao longo das eras."
    },
    {
        "enunciado": "A teoria proposta por Jean-Baptiste de Lamarck em sua obra Filosofia Zoológica (1809) baseava-se fundamentalmente em duas leis gerais:",
        "correta": "A lei do uso e desuso e a lei da herança dos caracteres adquiridos.",
        "distratores": [
            "A lei da segregação independente e a lei da dominância genética.",
            "A lei da seleção natural e a lei da sobrevivência do mais forte.",
            "A lei da biogênese celular e a lei da conservação das massas.",
            "A lei da recombinação meiótica e a lei da deriva genética."
        ],
        "res": "O modelo lamarckista apoiava-se na premissa de que o uso desenvolve órgãos e o desuso os atrofia, sendo tais modificações somáticas transmitidas aos descendentes."
    },
    {
        "enunciado": "Segundo a explicação de Lamarck, o longo pescoço das girafas atuais surgiu historicamente porque:",
        "correta": "O esforço contínuo dos ancestrais para alcançar folhas altas esticou o pescoço, característica transmitida à prole.",
        "distratores": [
            "Mutações aleatórias no código genético criaram girafas com pescoço longo de forma súbita.",
            "Apenas girafas portadoras de alelos dominantes sobreviveram a secas prolongadas na savana.",
            "Cruzamentos entre antílopes e camelos deram origem a indivíduos com pescoço alongado.",
            "A predação por leões eliminou as girafas que possuíam membros torácicos mais compridos."
        ],
        "res": "Para Lamarck, a necessidade imposta pelo ambiente induzia o esforço de esticar o pescoço (uso), e esse alongamento adquirido em vida era passado de geração em geração."
    },
    {
        "enunciado": "O naturalista Charles Darwin formulou sua teoria da evolução por seleção natural fundamentando-se primordialmente no conceito de:",
        "correta": "Sobrevivência e reprodução diferencial de indivíduos portadores de variações favoráveis pré-existentes no ambiente.",
        "distratores": [
            "Modificação intencional do corpo induzida pela vontade dos indivíduos de se adaptar ao meio.",
            "Transmissão hereditária de atrofias musculares provocadas pelo desuso continuado.",
            "Herança direta de mutações induzidas pela ingestão de folhas tóxicas de acácias.",
            "Criação contínua e espontânea de novas espécies a partir de matéria inanimada."
        ],
        "res": "Na teoria de Darwin, existe variabilidade prévia na população; o meio atua selecionando os indivíduos mais bem adaptados, que deixam maior número de descendentes."
    },
    {
        "enunciado": "Qual cientista britânico chegou de forma independente a conclusões similares às de Darwin sobre a seleção natural, motivando a publicação conjunta em 1858?",
        "correta": "Alfred Russel Wallace.",
        "distratores": [
            "Georges Cuvier.",
            "Gregor Mendel.",
            "August Weismann.",
            "Thomas Malthus."
        ],
        "res": "Alfred Russel Wallace enviou uma carta a Darwin da Malásia com a mesma tese da seleção natural, o que levou à apresentação conjunta dos trabalhos na Linnean Society."
    },
    {
        "enunciado": "A obra de Thomas Malthus sobre a população exerceu influência decisiva sobre Darwin ao argumentar que:",
        "correta": "As populações crescem em progressão geométrica, enquanto a produção de alimentos cresce em progressão aritmética, gerando escassez e disputa.",
        "distratores": [
            "Todas as espécies compartilham o mesmo código genético de vinte aminoácidos.",
            "Os fósseis mais profundos representam organismos mais complexos e recentes.",
            "O cruzamento consanguíneo enfraquece a resistência a parasitas celulares.",
            "O planeta Terra possui menos de seis mil anos de idade cronológica."
        ],
        "res": "Malthus apontou que a taxa reprodutiva supera a capacidade de suporte do meio, levando à escassez de recursos; Darwin transpôs essa ideia para a natureza como 'luta pela sobrevivência'."
    },
    {
        "enunciado": "Durante sua expedição ao redor do mundo no navio HMS Beagle, Darwin observou no arquipélago de Galápagos:",
        "correta": "Diferentes espécies de tentilhões em cada ilha com bicos adaptados aos tipos particulares de alimento disponível.",
        "distratores": [
            "Fósseis humanos coexistindo com esqueletos de grandes dinossauros carnívoros.",
            "Ausência completa de variação fenotípica entre as tartarugas gigantes das ilhas.",
            "Plantas que realizavam respiração celular apenas durante os períodos noturnos.",
            "Animais marinhos que não apresentavam órgãos vestigiais nem homologia óssea."
        ],
        "res": "Os tentilhões de Galápagos exibiam clara radiação adaptativa: bicos robustos para quebrar sementes duras, bicos finos para capturar insetos, adaptados a cada nicho ecológico."
    },
    {
        "enunciado": "O experimento realizado por August Weismann, no qual caudas de camundongos foram cortadas por várias gerações sucessivas sem produzir filhotes sem cauda, refutou:",
        "correta": "A hipótese lamarckista da herança dos caracteres adquiridos.",
        "distratores": [
            "A teoria da seleção natural proposta por Charles Darwin.",
            "A existência de fósseis como registros de espécies extintas.",
            "O modelo de replicação semiconservativa do DNA celular.",
            "A ocorrência de crossing-over durante a divisão meiótica."
        ],
        "res": "Weismann provou que alterações no somatoplasma (células somáticas, como a amputação da cauda) não são transmitidas ao germoplasma (gametas), refutando a herança de caracteres adquiridos."
    },
    {
        "enunciado": "A principal limitação científica da teoria original de Darwin, publicada em A Origem das Espécies (1859), consistia em:",
        "correta": "Desconhecer os mecanismos biológicos geradores da variabilidade e as leis da herança genética.",
        "distratores": [
            "Ignorar a existência de fósseis de animais extintos nos estratos geológicos.",
            "Negar a influência do meio ambiente sobre a sobrevivência dos indivíduos na natureza.",
            "Rejeitar a ideia de que todas as espécies descendem de ancestrais comuns no passado.",
            "Desconsiderar a importância da reprodução sexuada na continuidade das linhagens."
        ],
        "res": "Darwin não pôde explicar a origem das variações nem como elas eram transmitidas, pois as leis de Mendel e o conceito de mutação gênica ainda eram desconhecidos pela ciência da época."
    },
    {
        "enunciado": "No contexto da teoria darwinista, a adaptação evolutiva é definida como:",
        "correta": "Uma característica herdável que confere maior chance de sobrevivência e reprodução no ambiente específico.",
        "distratores": [
            "Uma modificação voluntária desenvolvida por um animal durante seu crescimento.",
            "Uma atrofia de órgãos provocada pela ausência prolongada de luz solar.",
            "O processo pelo qual o indivíduo altera seu DNA para combater um predador.",
            "A fusão forçada de gametas de duas espécies diferentes em cativeiro."
        ],
        "res": "Adaptação é o resultado da seleção natural operando sobre a variabilidade existente: traços favoráveis tornam-se mais frequentes porque seus portadores deixam mais prole viável."
    },
    {
        "enunciado": "O geólogo Charles Lyell influenciou o pensamento de Darwin ao defender o uniformitarianismo, que propunha:",
        "correta": "As transformações geológicas da Terra ocorrem de forma lenta, gradual e contínua pelas mesmas forças que agem no presente.",
        "distratores": [
            "Grandes catástrofes planetárias criaram todas as montanhas e rios em poucas horas.",
            "A crosta terrestre permanece perfeitamente estática desde a formação do Universo.",
            "O relevo terrestre é remodelado anualmente por dilúvios cósmicos de meteoros.",
            "Os fósseis foram depositados uniformemente em uma única camada de basalto vulcânico."
        ],
        "res": "Lyell propôs que a Terra era imensamente antiga e moldada por processos graduais (erosão, sedimentação), fornecendo a Darwin o tempo geológico profundo necessário para a evolução biológica."
    },
    {
        "enunciado": "No clássico caso do melanismo industrial na Inglaterra, o aumento na frequência de mariposas escuras (Biston betularia) ocorreu porque:",
        "correta": "A poluição por fuligem escureceu os troncos das árvores, camuflando as mariposas escuras contra pássaros predadores.",
        "distratores": [
            "A fuligem das chaminés induziu mutações químicas tornando claras as mariposas que eram escuras.",
            "As mariposas claras decidiram cobrir seu corpo com carvão mineral para se proteger do frio.",
            "O calor das fábricas acelerou a síntese compulsiva de quitina nos élitros dos insetos adultos.",
            "As mariposas escuras absorveram genes vegetais que lhes conferiram resistência à fumaça."
        ],
        "res": "As mariposas escuras pré-existiam em baixa frequência. Quando a fuligem cobriu os líquens claros dos troncos, as mariposas claras tornaram-se visíveis aos pássaros e foram predadas preferencialmente."
    },
    {
        "enunciado": "A explicação moderna e darwinista para a rápida evolução da resistência de bactérias a antibióticos é que:",
        "correta": "O antibiótico atua como agente seletivo, eliminando as bactérias sensíveis e preservando as já resistentes.",
        "distratores": [
            "O medicamento 'ensina' as bactérias a modificar seu código genético para neutralizar a droga.",
            "As bactérias desenvolvem resistência por esforço fisiológico de seus ribossomos em jejum.",
            "O antibiótico se transforma em alimento nutritivo digerido pela parede celular de peptidoglicano.",
            "A resistência surge pelo desuso prolongado das enzimas de replicação semiconservativa."
        ],
        "res": "O antibiótico não cria a resistência; ele seleciona as bactérias que já possuíam mutações ou plasmídeos de resistência pré-existentes, que sobrevivem e proliferam."
    },
    {
        "enunciado": "Georges Cuvier explicava o desaparecimento de espécies extintas encontradas no registro fóssil por meio da teoria do:",
        "correta": "Catastrofismo.",
        "distratores": [
            "Lamarckismo.",
            "Gradualismo filético.",
            "Equilíbrio pontuado.",
            "Panspermia cósmica."
        ],
        "res": "Cuvier defendia que sucessivas catástrofes naturais locais (como inundações repentinas) extinguiam faunas inteiras, sendo as regiões repovoadas por espécies vindas de outras áreas (ou novas criações)."
    },
    {
        "enunciado": "A ideia de 'árvore da vida' (filogenia) desenhada por Darwin em seus cadernos de anotações ilustra graficamente o princípio da:",
        "correta": "Descendência comum com modificação a partir de um ancestral ancestral compartilhado.",
        "distratores": [
            "Geração espontânea contínua de vermes a partir de folhas em decomposição.",
            "Criação isolada de cada família zoológica sem qualquer parentesco evolutivo.",
            "Evolução linear estrita que culmina na perfeição inevitável da espécie humana.",
            "Separação definitiva dos seres vivos em reinos que não compartilham DNA."
        ],
        "res": "A metáfora da árvore com ramos bifurcados representa linhagens que divergem de ancestrais comuns, conectando todos os seres vivos por laços genealógicos profundos."
    },
    {
        "enunciado": "Qual dos seguintes exemplos ilustra tipicamente uma explicação lamarckista equivocada?",
        "correta": "'As aves aquáticas desenvolveram membranas entre os dedos porque precisavam nadar para obter peixes'.",
        "distratores": [
            "'As aves que já possuíam membranas interdigitais nadavam melhor e deixaram mais descendentes viáveis'.",
            "'A seleção natural favoreceu os indivíduos com maior área natatória em ambientes lacustres'.",
            "'Variações genéticas favoráveis foram selecionadas diferencialmente pela disponibilidade de presas aquáticas'.",
            "'Aves sem membranas sofreram maior taxa de predação por peixes carnívoros no fundo dos lagos'."
        ],
        "res": "A afirmação atribui a origem da estrutura à 'necessidade' e ao 'esforço' de nadar (caráter finalista lamarckista), em vez de reconhecer a seleção sobre variações pré-existentes."
    },
    {
        "enunciado": "Em contrapartida, sob a ótica da seleção natural darwinista, a explicação correta para o mesmo exemplo das aves aquáticas é:",
        "correta": "Aves com variações pré-existentes que aumentavam a área entre os dedos nadavam com mais eficiência, sobrevivendo e deixando mais prole.",
        "distratores": [
            "O hábito de remar na água esticou continuamente a pele dos dedos durante a vida da ave adulta.",
            "A água fria dos lagos induziu mutações químicas que adicionaram membranas celulares nos pés.",
            "O desuso das asas fez com que os ossos dos membros superiores migrassem para as patas traseiras.",
            "As aves decidiram conscientemente alterar seu fenótipo para fugir da seca dos continentes."
        ],
        "res": "Darwin postula a existência prévia de variações aleatórias na população; indivíduos com membranas mais largas tiveram vantagem adaptativa na locomoção aquática e deixaram mais descendentes."
    },
    {
        "enunciado": "A extrapolação errônea e ideológica dos conceitos da seleção natural para justificar o imperialismo, o racismo e desigualdades sociais no século XIX denominou-se:",
        "correta": "Darwinismo social.",
        "distratores": [
            "Neolamarckismo ortogenético.",
            "Positivismo experimental.",
            "Criacionismo científico.",
            "Materialismo dialético."
        ],
        "res": "O darwinismo social (popularizado por Herbert Spencer) distorceu a biologia ao aplicar a 'sobrevivência do mais apto' para justificar a dominação de povos e a opressão social, violando a bioética."
    },
    {
        "enunciado": "Qual conceito fundamental diferencia a seleção natural de Darwin da seleção artificial praticada por criadores e agricultores?",
        "correta": "Na seleção artificial o ser humano escolhe deliberadamente os fenótipos desejados, enquanto na natural o ambiente seleciona os mais adaptados.",
        "distratores": [
            "A seleção artificial altera o código genético de vinte aminoácidos e a natural mantém o código intacto.",
            "A seleção artificial atua apenas em bactérias e a seleção natural restringe-se a animais vertebrados.",
            "A seleção artificial dispensa a hereditariedade e a seleção natural depende de reprodução assexuada.",
            "A seleção artificial ocorre ao longo de eras geológicas e a natural ocorre em frações de segundo."
        ],
        "res": "Darwin usou a analogia da seleção artificial (onde o homem escolhe plantas ou animais com características úteis para reproduzir) para explicar como o meio ambiente faz essa triagem na natureza."
    },
    {
        "enunciado": "O conceito darwinista de 'luta pela existência' abrange não apenas a luta física direta entre indivíduos, mas principalmente:",
        "correta": "A capacidade dos organismos de superar desafios ambientais e garantir sucesso no número de descendentes férteis gerados.",
        "distratores": [
            "Combates mortais obrigatórios entre machos da mesma espécie antes de qualquer cópula.",
            "A destruição sistemática de todas as plantas carnívoras presentes no ecossistema florestal.",
            "A migração compulsória de manadas inteiras em direção aos polos terrestres a cada inverno.",
            "O consumo compulsivo de água do mar para acelerar o processo de osmorregulação renal."
        ],
        "res": "Para Darwin, a 'luta pela sobrevivência' é metafórica: envolve a eficiência em obter alimento, resistir a doenças e intempéries e, acima de tudo, deixar descendência viável (sucesso reprodutivo)."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Considere duas hipóteses para explicar por que os tamanduás possuem línguas tão longas e pegajosas: Hipótese 1: Tamanduás precisavam alcançar formigas em buracos fundos e, de tanto esticar a língua, ela cresceu. Hipótese 2: Tamanduás ancestrais com línguas ligeiramente mais compridas capturavam mais alimento e geravam mais descendentes. Essas hipóteses correspondem, respectivamente, a:",
        "correta": "Lamarckismo e Darwinismo.",
        "distratores": [
            "Darwinismo e Fixismo.",
            "Neodarwinismo e Lamarckismo.",
            "Criacionismo e Uniformitarianismo.",
            "Darwinismo e Catastrofismo."
        ],
        "res": "A Hipótese 1 reflete a visão finalista lamarckista (necessidade gera o uso, que modifica o órgão e é herdado); a Hipótese 2 reflete a seleção natural darwinista (vantagem pré-existente e reprodução diferencial)."
    },
    {
        "enunciado": "Se um fisiculturista desenvolve intensa hipertrofia muscular decorrente de anos de treinamento físico pesado com pesos na academia, o que a biologia celular prevê sobre a musculatura de seus filhos recém-nascidos?",
        "correta": "Nascerão com musculatura normal da espécie, pois a hipertrofia somática adquirida pelo pai não altera as sequências de DNA dos espermatozoides.",
        "distratores": [
            "Nascerão com hipertrofia muscular avançada, confirmando a herança de caracteres funcionais adquiridos.",
            "Nascerão com atrofia muscular severa decorrente do esgotamento metabólico das células germinativas paternas.",
            "Apresentarão mutações pontuais nos cromossomos sexuais que impedirão o desenvolvimento de bíceps normais.",
            "Herderão a hipertrofia exclusivamente se a mãe também tiver praticado musculação de alta intensidade."
        ],
        "res": "Modificações somáticas induzidas pelo exercício alteram o tamanho das fibras musculares somáticas, mas não modificam as sequências genômicas dos gametas (barreira de Weismann), não sendo hereditárias."
    },
    {
        "enunciado": "Em uma população de lagartas, a maioria dos indivíduos tem coloração verde (camuflada em folhas) e uma minoria tem coloração amarela brilhante. Uma seca prolongada mata as folhas verdes, deixando apenas galhos secos e palha amarelada no solo. Sob a perspectiva da seleção natural, o que ocorrerá nas gerações seguintes?",
        "correta": "A frequência de lagartas amarelas aumentará, pois estarão melhor camufladas no novo ambiente seco e sofrerão menor taxa de predação.",
        "distratores": [
            "Todas as lagartas verdes decidirão mudar sua cor para amarelo por esforço voluntário de pigmentação cuticular.",
            "A seca induzirá as folhas mortas a se fundirem geneticamente com os ovos de todas as lagartas verdes.",
            "As lagartas amarelas se extinguirão imediatamente por sofrerem superaquecimento causado pela luz solar.",
            "A população inteira passará a se reproduzir por partenogênese para evitar o nascimento de lagartas verdes."
        ],
        "res": "A alteração ambiental inverteu o valor adaptativo dos fenótipos: a variação amarela pré-existente tornou-se vantajosa contra predadores visuais, resultando em maior sobrevivência e propagação desse fenótipo."
    },
    {
        "enunciado": "A semelhança morfológica e anatômica entre os tentilhões das diferentes ilhas de Galápagos e os tentilhões do continente sul-americano levou Darwin a deduzir que:",
        "correta": "Todas as espécies de tentilhões de Galápagos divergiram a partir de uma população ancestral comum vinda do continente (radiação adaptativa).",
        "distratores": [
            "Cada ilha sofreu uma criação divina independente e simultânea com espécies sem parentesco genético.",
            "Os tentilhões continentais nadaram até as ilhas para escapar da predação por felinos carnívoros.",
            "O clima das ilhas induziu mutações idênticas em aves marinhas que perderam a capacidade de voar.",
            "As ilhas de Galápagos estiveram ligadas ao continente por pontes de gelo durante a última glaciação."
        ],
        "res": "Darwin percebeu que uma população fundadora colonizou o arquipélago e, ao encontrar múltiplos nichos ecológicos desocupados, diversificou-se por seleção natural em espécies com bicos especializados."
    },
    {
        "enunciado": "O naturalista francês Georges Cuvier defendia o fixismo atacando o transformismo com base na anatomia comparada, argumentando que:",
        "correta": "Os órgãos de um organismo estão tão perfeitamente integrados que qualquer modificação anatômica individual tornaria o animal inviável.",
        "distratores": [
            "Todos os seres vivos são compostos por células procarióticas que realizam fotossíntese anoxigênica.",
            "As espécies se transformavam em outras a cada década devido ao influxo de radiação cósmica nos oceanos.",
            "O DNA nuclear não resiste a temperaturas geológicas superiores a cinquenta graus Celsius na interfase.",
            "Os fósseis eram rochas inorgânicas sem qualquer relação com animais que viveram no passado da Terra."
        ],
        "res": "Cuvier formulou o princípio da correlação das partes: cada estrutura está tão ajustada às demais para o funcionamento vital que nenhuma parte poderia mudar isoladamente sem provocar a morte do ser."
    },
    {
        "enunciado": "Quando bactérias patogênicas são expostas a doses subfronteiriças de antibióticos por uso inadequado de medicamentos pelos pacientes, o desfecho evolutivo é:",
        "correta": "A eliminação apenas das bactérias altamente sensíveis, selecionando linhagens intermediárias e acelerando a evolução da multirresistência.",
        "distratores": [
            "A cura instantânea do paciente decorrente da imunização passiva adquirida pelas células de memória.",
            "A degradação química do DNA bacteriano em fragmentos de vinte pares de bases nitrogenadas livres.",
            "A conversão das bactérias sensíveis em vírus bacteriófagos inofensivos para a mucosa humana.",
            "O desligamento permanente de todas as enzimas de restrição do cromossomo principal bacteriano."
        ],
        "res": "Tratamentos incompletos ou subdoses eliminam as bactérias mais frágeis, mas deixam vivas aquelas com resistência intermediária; ao continuar o ciclo, essas proliferam e acumulam mutações protetoras."
    },
    {
        "enunciado": "A concepção finalista (crença em uma finalidade pré-determinada ou objetivo intencional na natureza) está presente em qual modelo evolutivo clássico?",
        "correta": "No Lamarckismo, que concebia a evolução como uma marcha ascendente em direção a uma maior complexidade e perfeição biológica.",
        "distratores": [
            "No Darwinismo, que postulava que a seleção natural opera sem consciência, propósito ou direção finalística.",
            "No Uniformitarianismo de Lyell, que considerava as forças da erosão intencionalmente dirigidas.",
            "No experimento de Weismann, que buscava aperfeiçoar camundongos para a vida em ambientes urbanos.",
            "No modelo da seleção artificial, no qual o ambiente natural decide de forma cega os sobreviventes."
        ],
        "res": "Lamarck via a evolução com uma tendência própria ao progresso e ao aperfeiçoamento (escala natural de complexidade); para Darwin, a evolução não tem meta ou fim, sendo puramente contingente e adaptativa."
    },
    {
        "enunciado": "Na segunda metade do século XX, com o controle da poluição do ar e a redução do uso de carvão nas indústrias inglesas, os líquens claros voltaram a cobrir os troncos das árvores. Qual foi a consequência direta observada na população de mariposas Biston betularia?",
        "correta": "A frequência de mariposas claras voltou a crescer, ultrapassando amplamente as escuras, demonstrando o caráter dinâmico e reversível da seleção natural.",
        "distratores": [
            "Todas as mariposas escuras sofreram mutações compulsórias transformando suas asas em élitros vermelhos.",
            "A população de mariposas foi extinta porque nenhuma das duas formas conseguia se camuflar nos líquens.",
            "As mariposas claras perderam a capacidade de voar e passaram a viver exclusivamente no interior do solo.",
            "A frequência de mariposas escuras manteve-se em cem por cento devido à irreversibilidade genética absoluta."
        ],
        "res": "Com a recuperação dos liquens claros, as mariposas claras voltaram a ter vantagem críptica (camuflagem), enquanto as escuras tornaram-se alvos fáceis para os pássaros, revertendo a proporção alélica."
    },
    {
        "enunciado": "Considere a afirmação: 'A girafa tem pescoço comprido para poder comer as folhas altas das árvores'. Do ponto de vista conceitual e evolutivo rigoroso, essa frase contém um erro biológico porque:",
        "correta": "Adota uma linguagem puramente finalista, confundindo a consequência adaptativa de uma estrutura com a causa de seu surgimento evolutivo.",
        "distratores": [
            "Nega que as girafas pertençam à classe dos mamíferos ungulados da fauna africana contemporânea.",
            "Afirma que as árvores savânicas realizam fotossíntese sem a utilização de pigmentos de clorofila.",
            "Considera que o pescoço das girafas possui mais vértebras cervicais que o pescoço da espécie humana.",
            "Desconsidera que as girafas se alimentam exclusivamente de raízes subterrâneas e gramíneas secas."
        ],
        "res": "A girafa não desenvolveu o pescoço *para* alcançar folhas altas (finalismo); ela consegue comer folhas altas *porque* seus ancestrais de pescoço mais longo sobreviveram melhor e deixaram mais descendentes."
    },
    {
        "enunciado": "O conceito darwinista de 'ancestralidade comum' estabelece que organismos pertencentes a grupos taxonômicos muito distintos (como baleias, morcegos e seres humanos):",
        "correta": "Compartilham um ancestral comum no passado a partir do qual divergiram, retendo homologias anatômicas básicas em seus membros anteriores.",
        "distratores": [
            "Surgiram simultaneamente por geração espontânea a partir de águas termais primitivas ricas em ureia.",
            "Apresentam o mesmo número exato de cromossomos somáticos e mitocondriais em suas células adultas.",
            "Desenvolveram asas e nadadeiras por esforço voluntário de nadar e voar contra a gravidade terrestre.",
            "Foram criados em continentes separados sem qualquer conexão filogenética ou molecular entre si."
        ],
        "res": "A arquitetura esquelética compartilhada (braço, antebraço, carpo, metacarpo e falanges) em mamíferos com funções tão diversas (nadar, voar, manipular) comprova a descendência de um ancestral comum."
    },
    {
        "enunciado": "Em uma ilha deserta vive uma população de tentilhões que se alimenta de sementes duras. Um pesquisador mede o tamanho do bico de todos os indivíduos antes e depois de um período de seca severa. Na seca, as plantas com sementes macias morrem e restam apenas sementes grossas e duras. O que ele observará na geração seguinte de filhotes?",
        "correta": "A média do tamanho e profundidade do bico dos filhotes será significativamente maior que a média da população antes da seca.",
        "distratores": [
            "Os filhotes nascerão com bicos frágeis e longos, pois o calor da seca esticou a queratina dos pais.",
            "Não haverá qualquer alteração na média do bico, pois o ambiente não exerce influência sobre populações.",
            "Os tentilhões sobreviventes perderão as asas para direcionar energia metabólica ao engrossamento do bico.",
            "Todos os ovos postos eclodirão exclusivamente fêmeas haploides por partenogênese adaptativa."
        ],
        "res": "Trata-se do clássico estudo dos Grants em Daphne Major: os tentilhões com bicos mais profundos conseguiram quebrar as sementes duras remanescentes, sobreviveram e transmitiram seus genes, aumentando a média do bico."
    },
    {
        "enunciado": "Ao comparar os embriões de peixes, aves, répteis e mamíferos em estágios muito precoces de desenvolvimento, observa-se a presença temporária de fendas branquiais faríngeas e cauda pós-anal em todos eles. Essa observação ontogenética fundamenta:",
        "correta": "A teoria da descendência com modificação a partir de um ancestral aquático compartilhado por todos os vertebrados.",
        "distratores": [
            "A lei do uso e desuso, provando que embriões humanos respiram na água durante toda a gravidez.",
            "A teoria fixista, demonstrando que peixes e mamíferos pertencem à mesma espécie biológica estática.",
            "A herança de caracteres adquiridos por nadadeiras somáticas estimuladas pelo líquido amniótico.",
            "A tese de que o desenvolvimento embrionário independe de informações genéticas contidas no DNA."
        ],
        "res": "A presença transitória de arcos e fendas faríngeas e cauda em embriões de vertebrados terrestres (embriologia comparada) reflete planos corporais herdados de ancestrais aquáticos comuns."
    },
    {
        "enunciado": "Durante a Revolução Industrial na Inglaterra, qual fator atuou como a verdadeira 'força seletiva' (agente seletivo) no clássico fenômeno do melanismo industrial?",
        "correta": "A predação visual por pássaros insetívoros que identificavam mais facilmente as mariposas contrastantes contra a casca das árvores.",
        "distratores": [
            "A toxicidade direta do gás carbônico que envenenava exclusivamente as larvas de mariposas claras.",
            "A radiação térmica das caldeiras a vapor que fundia as asas das mariposas de asas brancas.",
            "A competição por fêmeas entre mariposas que disputavam o pólen de orquídeas das florestas.",
            "O vento carregado de poeira que quebrava as antenas sensoriais dos machos adultos no inverno."
        ],
        "res": "O agente seletivo direto eram os pássaros predadores (seleção ecológica visual). A fuligem apenas alterou o fundo contra o qual as mariposas se camuflavam."
    },
    {
        "enunciado": "O conceito malthusiano de crescimento populacional adotado por Darwin estabelece que, se não houvesse fatores limitantes ambientais (como predadores, doenças e escassez alimentar):",
        "correta": "Qualquer população de seres vivos cresceria em ritmo exponencial desmedido até cobrir toda a superfície da Terra.",
        "distratores": [
            "As espécies perderiam sua capacidade reprodutiva tornando-se gradualmente estéreis em poucas décadas.",
            "Ocorreriam mutações dirigidas que reduziriam espontaneamente o número de ovos produzidos por ninho.",
            "O ambiente se adaptaria voluntariamente para produzir alimento em proporções infinitas e contínuas.",
            "A seleção natural eliminaria todos os indivíduos que apresentassem mutações de sentido trocado."
        ],
        "res": "O potencial biótico de reprodução de qualquer espécie gera crescimento geométrico/exponencial ($N = N_0 \times R^t$); os fatores de resistência ambiental impõem uma capacidade de suporte ($K$), gerando a luta pela vida."
    },
    {
        "enunciado": "A seleção natural NÃO é um processo aleatório (ao acaso), embora a fonte primária de variabilidade sobre a qual ela atua seja. Essa distinção conceitual significa que:",
        "correta": "As mutações surgem ao acaso (sem intenção adaptativa), mas a seleção favorece de forma determinística os indivíduos mais aptos.",
        "distratores": [
            "A seleção natural ocorre por sorteio genético e as mutações são produzidas pela vontade do organismo.",
            "O meio ambiente induz com precisão matemática as mutações exatas necessárias para cada espécie.",
            "As variações fenotípicas são sempre favoráveis e a seleção natural apenas acelera a divisão celular.",
            "A reprodução sexuada elimina qualquer influência das forças ecológicas sobre a sobrevivência dos filhotes."
        ],
        "res": "O surgimento de mutações e recombinações é estocástico (aleatório em relação à adaptabilidade); contudo, a filtragem ambiental exercida pela seleção natural é altamente não aleatória e orientada à sobrevivência."
    },
    {
        "enunciado": "Um criador de cães seleciona exclusivamente exemplares com focinhos achatados para reprodução ao longo de décadas, originando a raça buldogue. Anos depois, esses cães apresentam problemas respiratórios crônicos. Esse exemplo demonstra que a seleção artificial:",
        "correta": "Prioriza critérios de interesse humano estético ou utilitário, os quais frequentemente diminuem o valor adaptativo biológico na natureza.",
        "distratores": [
            "Segue as mesmas leis cegas da seleção natural buscando a sobrevivência máxima do mais apto silvestre.",
            "Elimina a barreira de Weismann permitindo a herança somática direta de caracteres adquiridos na coleira.",
            "Comprova que o ambiente urbano induz mutações químicas que impedem a respiração aeróbica normal.",
            "Transforma os animais domésticos em organismos transgênicos portadores de toxinas bacterianas Cry."
        ],
        "res": "Na seleção artificial, o homem escolhe características de seu agrado (como o focinho braquicefálico), mesmo que elas causem desvantagens biológicas graves (síndrome respiratória) que seriam eliminadas na natureza."
    },
    {
        "enunciado": "Qual dos seguintes achados paleontológicos representa o melhor exemplo de 'fóssil de transição' reforçando a teoria da evolução e a ancestralidade comum entre dinossauros répteis e aves?",
        "correta": "Archaeopteryx lithographica, que apresentava penas de ave combinadas com dentes, cauda óssea longa e garras nas asas de réptil.",
        "distratores": [
            "Trilobita fossilizado em rochas marinhas profundas do período Cambriano inicial.",
            "A ovelha Dolly mumificada em geleiras do norte da Europa durante a idade média.",
            "Bactérias termófilas fósseis incrustadas em basaltos vulcânicos sem vestígios de RNA.",
            "Folhas de ginkgo biloba permineralizadas que não apresentam nervuras condutoras de seiva."
        ],
        "res": "*Archaeopteryx* é um fóssil transicional clássico: exibe características anatômicas reptilianas (dentes nos alvéolos, cauda com vértebras livres, garras nos membros anteriores) e traços de aves (penas de voo e fúrcula)."
    },
    {
        "enunciado": "Ao comparar o modelo evolutivo de Lamarck com o de Darwin no que diz respeito ao papel do ambiente na evolução, conclui-se que:",
        "correta": "Para Lamarck o ambiente é indutor e modelador ativo das mudanças; para Darwin o ambiente é um filtro seletor de variações já existentes.",
        "distratores": [
            "Para Lamarck o ambiente seleciona o mais apto e para Darwin o ambiente força o desenvolvimento de novos órgãos.",
            "Para ambos o ambiente não exerce qualquer papel biológico na transformação das espécies da biosfera.",
            "Para Darwin o ambiente ensina as bactérias a resistir a antibióticos por uso e desuso de ribossomos.",
            "Para Lamarck as variações surgem por recombinação meiótica independente do esforço do ser vivo."
        ],
        "res": "Esta é a antítese fundamental: no lamarckismo o ambiente cria a necessidade que induz a modificação (meio ativo/indutor); no darwinismo o ambiente atua como peneira (meio passivo/seletor de variantes prévias)."
    },
    {
        "enunciado": "A presença de estruturas como o apêndice vermiforme cecal e os dentes do siso em seres humanos é interpretada pela biologia evolutiva como:",
        "correta": "Órgãos vestigiais, reminiscências atrofiadas de estruturas que eram funcionais e desenvolvidas em ancestrais herbívoros.",
        "distratores": [
            "Evidências de que a espécie humana se desenvolveu por mutações induzidas pela ingestão de carne cozida.",
            "Estruturas criadas recentemente por uso e desuso de aparelhos de mastigação odontológica moderna.",
            "Órgãos análogos resultantes de convergência adaptativa recente com aves marinhas carnívoras.",
            "Patologias congênitas decorrentes da contaminação do cariótipo por plasmídeos bacterianos."
        ],
        "res": "Órgãos vestigiais são estruturas que perderam a sua utilidade primária original ao longo da evolução divergente (como o ceco funcional para digestão de celulose em ancestrais herbívoros), atestando a ancestralidade comum."
    },
    {
        "enunciado": "Por que o conceito lamarckista de 'uso e desuso' é cientificamente válido apenas no âmbito fisiológico individual, mas falso como mecanismo de evolução das espécies?",
        "correta": "Porque a atrofia ou hipertrofia somática adquirida durante a vida individual não altera o material genético dos gametas.",
        "distratores": [
            "Porque nenhum órgão do corpo humano é capaz de sofrer alterações anatômicas por treinamento físico contínuo.",
            "Porque os ribossomos celulares se degradam espontaneamente caso o músculo esquelético seja submetido a esforço.",
            "Porque o DNA das células somáticas é totalmente transferido para os espermatozoides durante a fertilização.",
            "Porque a seleção natural impede que indivíduos realizem movimentos voluntários de esticamento corporal."
        ],
        "res": "O uso desenvolve e o desuso atrofia músculos e ossos em um indivíduo vivo (resposta plástica somática); contudo, essas alterações não são repassadas à descendência porque não atingem as células da linhagem germinativa."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3 passos cognitivos / Scaffolding
    # =========================================================================
    {
        "enunciado": "Em um lago isolado da África oriental, cientistas estudam peixes ciclídeos que se alimentam de escamas de outros peixes. Existem dois morfotipos na população: indivíduos com a boca virada para a direita (dextrais) e indivíduos com a boca virada para a esquerda (sinistrais). Sabendo que as presas aprendem a se proteger do lado onde sofrem mais ataques, qual modo de seleção natural mantém esses dois morfotipos em equilíbrio dinâmico de 50%?",
        "correta": "Seleção frequência-dependente negativa, na qual a aptidão biológica de cada morfotipo diminui à medida que ele se torna mais comum na população.",
        "distratores": [
            "Seleção artificial induzida por criadores que removem os peixes de boca alinhada para a frente.",
            "Herança lamarckista de caracteres adquiridos pelo esforço voluntário de torcer as mandíbulas dos filhotes.",
            "Fixismo geológico decorrente do congelamento periódico das águas lacustres em invernos rigorosos.",
            "Seleção direcional contínua que eliminará definitivamente os indivíduos sinistrais da bacia lacustre."
        ],
        "res": "- **Etapa 1:** Analisar a dinâmica predador-presa: quando peixes dextrais são maioria, as presas vigiam atentamente seu flanco direito; os peixes sinistrais atacam o flanco esquerdo desprotegido, obtêm mais alimento e deixam mais filhotes.\n- **Etapa 2:** Deduzir o mecanismo evolutivo: à medida que os sinistrais aumentam de frequência, as presas passam a vigiar o flanco esquerdo, favorecendo agora os dextrais; essa oscilação cíclica é a seleção frequência-dependente negativa, mantendo ambas as formas em proporções próximas a 50%."
    },
    {
        "enunciado": "Em uma caverna completamente escura e isolada há milhões de anos, vive uma espécie de peixe albino e totalmente cego (Astyanax mexicanus), cujos olhos são reduzidos a vestígios sob a pele. Como a moderna biologia evolutiva baseada na seleção natural explica a regressão e perda funcional dos olhos nessa população subterrânea?",
        "correta": "Na escuridão total a visão é inútil e olhos são órgãos metabolicamente caros de desenvolver e suscetíveis a infecções; indivíduos com olhos atrofiados economizaram energia e foram selecionados.",
        "distratores": [
            "A ausência contínua de luz solar fez com que os peixes decidissem voluntariamente não enxergar para não gastar oxigênio.",
            "O desuso dos olhos provocou a destruição mecânica dos genes visuais, sendo essa atrofia física transmitida aos óvulos.",
            "As bactérias da caverna sintetizaram toxinas Cry que clivaram as córneas e cristalinos de todos os alevinos recém-eclodidos.",
            "Ocorreu a fusão cromossômica dos genes da retina com os genes da telomerase, silenciando a mitose na cabeça."
        ],
        "res": "- **Etapa 1:** Rejeitar a premissa lamarckista: a escuridão não 'provoca' atrofia hereditária por desuso nem a cegueira decorre de esforço ou vontade do animal.\n- **Etapa 2:** Aplicar o custo-benefício seletivo darwinista: desenvolver e manter o tecido retiniano consome cerca de 15% da energia metabólica da cabeça; no escuro perene, mutações que reduzem os olhos não prejudicam a sobrevivência e poupam energia biológica escassa, sendo favorecidas pela seleção natural."
    },
    {
        "enunciado": "Um estudante afirma: 'O uso de inseticidas nas plantações agrícolas provoca o surgimento de mutações nas pragas para torná-las resistentes ao veneno'. Para corrigir o estudante segundo a teoria darwinista, qual contra-argumento conceitual e metodológico deve ser apresentado?",
        "correta": "O inseticida não induz as mutações; as mutações que conferem resistência surgem ao acaso antes da aplicação do veneno, e o inseticida atua selecionando os sobreviventes.",
        "distratores": [
            "O inseticida provoca mutações apenas nas células reprodutivas femininas, não afetando os espermatozoides dos insetos.",
            "As pragas desenvolvem resistência porque absorvem os genes da planta transgênica através da mastigação das raízes.",
            "O veneno é uma substância orgânica pura que não tem capacidade química de matar artrópodes em ambientes tropicais.",
            "A resistência das pragas decorre exclusivamente da herança epigenética de caracteres adquiridos por desuso das asas."
        ],
        "res": "- **Etapa 1:** Desconstruir a visão finalista e lamarckista: substâncias tóxicas ambientais (inseticidas, antibióticos) não direcionam mutações para fins protetores específicos.\n- **Etapa 2:** Estabelecer o princípio da pré-adaptação darwinista: mutações aleatórias preexistiam em baixíssima frequência na população; quando o inseticida é pulverizado, mata a imensa maioria suscetível, restando apenas os mutantes resistentes que proliferam."
    },
    {
        "enunciado": "Em um estudo evolutivo com lagartos da espécie Anolis introduzidos em pequenas ilhas do Caribe com vegetação exclusivamente arbustiva rasteira, biólogos observaram que, após 15 anos, o comprimento relativo dos membros posteriores dos lagartos diminuiu substancialmente. Como a teoria da seleção natural explica essa divergência morfológica rápida?",
        "correta": "Lagartos com pernas mais curtas tinham maior velocidade e equilíbrio em ramos finos, sofrendo menos quedas e deixando maior prole que os de pernas longas.",
        "distratores": [
            "O hábito de correr em arbustos finos desgastou fisicamente os ossos das pernas dos lagartos ao longo de sua vida individual.",
            "Os lagartos decidiram conscientemente reduzir suas pernas para evitar serem vistos por aves de rapina em voo alto.",
            "O clima quente das ilhas provocou a deleção química de todos os éxons envolvidos na formação do fêmur dos répteis.",
            "A vegetação arbustiva produziu pólen mutagênico que forçou a atrofia meiótica das falanges dos membros motores."
        ],
        "res": "- **Etapa 1:** Avaliar o desafio biomecânico do novo nicho: pernas compridas são ideais para troncos largos de árvores altas, mas perdem agilidade e provocam quedas frequentes em gravetos e galhos finos de arbustos.\n- **Etapa 2:** Analisar a resposta seletiva: répteis portadores de variações herdáveis com membros mais curtos moviam-se com maior estabilidade, caçavam mais insetos e escapavam melhor de predadores, deixando mais descendentes adaptados ao novo estrato vegetal."
    },
    {
        "enunciado": "August Weismann propôs a teoria da continuidade do germoplasma para separar formalmente a linhagem germinativa da linhagem somática. Essa distinção celular foi crucial para sepultar o Lamarckismo porque provou que:",
        "correta": "Informações ambientais adquiridas pelas células somáticas durante a vida do organismo não fluem de volta para o DNA dos gametas.",
        "distratores": [
            "Os gametas humanos não contêm ácidos nucleicos e se reproduzem por amitose celular no cordão umbilical.",
            "As células somáticas perdem todos os seus cromossomos nucleares durante o processo de mitose epitelial.",
            "A seleção natural só consegue atuar sobre indivíduos que se reproduzem exclusivamente por esporulação assexuada.",
            "As mutações genéticas só ocorrem quando o tecido muscular esquelético é submetido a jejum prolongado de glicose."
        ],
        "res": "- **Etapa 1:** Compreender a barreira de Weismann: há separação precoce no desenvolvimento entre as células que formam o corpo (somatoplasma) e as que originam os gametas (germoplasma).\n- **Etapa 2:** Concluir sobre a herança: como o fluxo de informação genética vai do germoplasma para o somatoplasma, qualquer modificação adquirida no soma (como cicatrizes ou hipertrofia) morre com o indivíduo e não altera a informação dos óvulos e espermatozoides."
    },
    {
        "enunciado": "Um pesquisador analisa a evolução de tentilhões em Galápagos e percebe que indivíduos de Geospiza fortis com bicos intermediários competem desvantajosamente contra espécies com bicos especializados: os de bico fino comem néctar e os de bico grosso quebram sementes duras. Qual padrão de seleção natural está atuando sobre o tamanho do bico dessa ave?",
        "correta": "Seleção disruptiva (ou diversificadora), que favorece ambos os extremos fenotípicos em detrimento da forma intermediária média.",
        "distratores": [
            "Seleção estabilizadora pura, que elimina os extremos e concentra toda a população na média original.",
            "Seleção direcional unilateral, que desloca toda a população continuamente para um único extremo morfológico.",
            "Seleção sexual intrassexual, baseada na disputa territorial entre machos albinos pela posse dos ninhos.",
            "Seleção artificial orientada, provocada pela dispersão de sementes transgênicas por turistas estrangeiros."
        ],
        "res": "- **Etapa 1:** Identificar o destino dos diferentes fenótipos: se os bicos finos (extremo 1) aproveitam o néctar e os grossos (extremo 2) aproveitam as sementes duras, os intermediários têm baixa eficiência em ambos os nichos.\n- **Etapa 2:** Classificar a pressão seletiva: a seleção que desfavorece a média e seleciona simultaneamente dois fenótipos extremos é a seleção disruptiva, podendo levar à especiação simpátrica se houver isolamento reprodutivo."
    },
    {
        "enunciado": "Em uma floresta intocada, os bebês humanos que nascem com peso muito abaixo da média (menos de 2,5 kg) têm alta mortalidade por fragilidade, e os que nascem com peso muito acima da média (mais de 4,5 kg) têm alta mortalidade materna e fetal no parto natural. Esse equilíbrio seletivo sobre o peso ao nascer exemplifica:",
        "correta": "Seleção estabilizadora, que atua favorecendo o fenótipo intermediário médio e eliminando os extremos desfavoráveis.",
        "distratores": [
            "Seleção disruptiva, que induz a divisão da população em bebês prematuros e bebês gigantes viáveis.",
            "Seleção direcional contínua, que força o aumento do peso fetal em dois quilos a cada nova geração.",
            "Herança lamarckista de peso adquirido pela dieta calórica ingerida pelo pai antes da concepção.",
            "Fixismo criacionista, que impede qualquer variação no peso de recém-nascidos da espécie humana."
        ],
        "res": "- **Etapa 1:** Analisar a curva de sobrevivência em relação ao peso neonatal: indivíduos com peso intermediário (cerca de 3,3 kg) apresentam a menor taxa de mortalidade em condições sem cesariana.\n- **Etapa 2:** Reconhecer o padrão seletivo: a pressão que poda ambos os extremos da curva de distribuição normal e estreita a variabilidade em torno da média é a seleção estabilizadora (ou normalizadora)."
    },
    {
        "enunciado": "Por que a descoberta da epigenética moderna (como a transmissão de marcas de metilação de DNA induzidas por dietas ou estresse em camundongos por uma ou duas gerações) NÃO valida a teoria evolutiva clássica de Lamarck?",
        "correta": "Porque as marcas epigenéticas são modificações temporárias e reversíveis na cromatina, sem criar novos genes ou estruturas anatômicas complexas ao longo das eras.",
        "distratores": [
            "Porque os camundongos não possuem cromossomos homólogos nem são capazes de realizar transcrição gênica.",
            "Porque a metilação do DNA transforma compulsoriamente os animais em organismos transgênicos bacterianos.",
            "Porque as marcas epigenéticas ocorrem exclusivamente no citoplasma de hemácias anucleadas de vertebrados.",
            "Porque Lamarck postulava que a evolução era dirigida pela seleção natural de códons de parada no ribossomo."
        ],
        "res": "- **Etapa 1:** Compreender a herança epigenética transitória: fatores ambientais severos podem alterar padrões de metilação no germoplasma por poucas gerações, mas essas marcas são apagadas ou revertidas nas divisões meióticas subsequentes.\n- **Etapa 2:** Distinguir da macroevolução lamarckista: a evolução exige o surgimento de novidades genéticas estáveis e complexas (asas, olhos, pescoços); marcas epigenéticas transitórias de regulação transcricional não geram novos órgãos nem direcionam o curso filogenético das espécies."
    },
    {
        "enunciado": "Em um experimento com bactérias sensíveis à estreptomicina, cientistas aplicaram a técnica de plaqueamento em réplica (de Joshua e Esther Lederberg). Colônias de bactérias crescendo em placa sem antibiótico foram transferidas com um veludo para placas contendo estreptomicina. As colônias resistentes apareceram sempre nas mesmas posições relativas das placas. Esse resultado comprovou que:",
        "correta": "As mutações que conferem resistência à estreptomicina já estavam presentes nas bactérias antes de qualquer contato com o antibiótico.",
        "distratores": [
            "O antibiótico estreptomicina induziu a síntese dirigida de genes protetores em todas as colônias tocadas pelo veludo.",
            "O tecido de veludo esterilizou as bactérias através da emissão de radiação ultravioleta no interior da estufa.",
            "As bactérias desenvolveram resistência por uso e desuso de suas paredes celulares durante o choque mecânico.",
            "A resistência bacteriana surgiu por clonagem reprodutiva de blastocistos bacterianos em meio líquido estéril."
        ],
        "res": "- **Etapa 1:** Analisar a metodologia de Lederberg: o veludo carimbou cópias idênticas da placa matriz (sem antibiótico) em múltiplas placas contendo antibiótico; as colônias sobreviventes cresceram nos mesmos pontos exatos em todas as réplicas.\n- **Etapa 2:** Deduzir o postulado darwinista: se a resistência fosse induzida pelo antibiótico ao acaso após o contato, as colônias resistentes surgiriam em posições diferentes e aleatórias em cada réplica; a coincidência exata prova que a mutação pré-existia na placa matriz original (seleção natural vs indução lamarckista)."
    },
    {
        "enunciado": "O conceito de 'exaptação' (formulado por Stephen Jay Gould e Elisabeth Vrba) descreve estruturas anatômicas que evoluíram originalmente para desempenhar uma função e, posteriormente, foram cooptadas para uma função totalmente nova. O exemplo clássico desse processo em vertebrados é:",
        "correta": "As penas das aves, que evoluíram originalmente em dinossauros terópodes para isolamento térmico e foram mais tarde cooptadas para o voo.",
        "distratores": [
            "O pescoço comprido da girafa, que surgiu para escavar tocas profundas e depois serviu para alimentação em acácias.",
            "O olho dos mamíferos, que surgiu como órgão reprodutivo e posteriormente passou a captar luz solar visível.",
            "As brânquias dos peixes, que evoluíram para permitir o voo atmosférico e depois foram usadas na natação marinha.",
            "As asas dos morcegos, que eram folhas modificadas de plantas que se fundiram ao corpo de pequenos roedores."
        ],
        "res": "- **Etapa 1:** Compreender a definição de exaptação: uma estrutura adaptada a uma pressão seletiva primitiva adquire uma utilidade secundária imprevista sob novo contexto ecológico.\n- **Etapa 2:** Exemplificar com fósseis de dinossauros com penas: pequenos dinossauros carnívoros desenvolveram proto-penas filamentosas para termorregulação (retenção de calor corporal) e exibição sexual; mais tarde, essas estruturas aerodinâmicas foram cooptadas e refinadas para a sustentação do voo ativo nas aves."
    },
    {
        "enunciado": "Ao comparar a teoria de Darwin com a de Lamarck no que tange à variabilidade entre os indivíduos de uma espécie, constata-se que para Darwin a variação é:",
        "correta": "Pré-existente e produzida independentemente das necessidades impostas pelo ambiente, servindo de matéria-prima para a seleção.",
        "distratores": [
            "Criada diretamente pelo esforço voluntário dos indivíduos para sobreviverem às mudanças climáticas.",
            "Induzida pelos alimentos consumidos pela mãe durante os períodos de gestação embrionária.",
            "Totalmente ausente na natureza, sendo os indivíduos de uma população clones idênticos.",
            "Formada exclusivamente pela atrofia somática decorrente do desuso de membros motores."
        ],
        "res": "- **Etapa 1:** Analisar a origem da variabilidade em cada modelo: para Lamarck, a variação surge em resposta direta ao meio (indução ambiental adaptativa).\n- **Etapa 2:** Concluir sob a ótica darwinista: as variações individuais ocorrem espontaneamente na população (pré-adaptação); o meio não cria a variação, mas apenas seleciona aquelas que conferem vantagem adaptativa."
    },
    {
        "enunciado": "Em uma população de plantas alpinas, indivíduos com flores roxas atraem mais abelhas polinizadoras, mas também atraem herbívoros que comem seus frutos; indivíduos com flores brancas atraem menos polinizadores, mas quase não são predados por herbívoros. O que a biologia evolutiva conclui sobre a aptidão darwiniana relativa dessas duas linhagens?",
        "correta": "A aptidão depende do balanço líquido de custos e benefícios ecológicos entre sucesso reprodutivo e sobrevivência em cada estação anual.",
        "distratores": [
            "As flores brancas serão eliminadas em poucas horas por incapacidade absoluta de realizar a meiose celular.",
            "As flores roxas mudarão voluntariamente sua cor para branca durante a noite para enganar os herbívoros famintos.",
            "A seleção natural fará com que as duas cores se fundam gerando exclusivamente flores pretas imunes a predadores.",
            "As plantas perderão seus cloroplastos transformando-se em fungos saprófitos fixadores de nitrogênio."
        ],
        "res": "- **Etapa 1:** Avaliar os compromissos evolutivos (trade-offs): a evolução raramente produz soluções perfeitas; uma característica vantajosa para a polinização (cor chamativa) traz o custo de atrair predadores.\n- **Etapa 2:** Analisar a aptidão (fitness): a aptidão relativa ($w$) não é um valor absoluto fixo; se o número de herbívoros for baixo, o morfotipo roxo tem maior sucesso; se a herbivoria for devastadora, o morfotipo branco prevalece, mantendo o polimorfismo equilibrado."
    },
    {
        "enunciado": "A hipótese da Rainha Vermelha (proposta por Leigh Van Valen a partir da obra de Lewis Carroll) descreve um cenário coevolutivo no qual as espécies competidoras ou em relação parasita-hospedeiro devem:",
        "correta": "Continuar evoluindo e se adaptando incessantemente apenas para manter sua aptidão relativa constante frente aos co-evoluidores.",
        "distratores": [
            "Cessar completamente a divisão mitótica para conservar o DNA nuclear idêntico ao dos primeiros fósseis.",
            "Eliminar a reprodução sexuada e adotar a clonagem para poupar os custos metabólicos da meiose.",
            "Transferir todos os seus genes de defesa para os parasitas através de plasmídeos bacterianos aquáticos.",
            "Atingir um ponto de perfeição estática final que encerra a seleção natural em ecossistemas maduros."
        ],
        "res": "- **Etapa 1:** Interpretar a metáfora ('é preciso correr o máximo possível apenas para permanecer no mesmo lugar'): em sistemas ecológicos interconectados, qualquer avanço adaptativo de um predador ou parasita reduz a aptidão da presa ou hospedeiro.\n- **Etapa 2:** Concluir sobre a coevolução dinâmica: a pressão mútua e perpétua força uma 'corrida armamentista evolutiva' ininterrupta, justificando evolutivamente a manutenção da reprodução sexuada para gerar variabilidade rápida contra patógenos."
    },
    {
        "enunciado": "Considere o caso dos dentes caninos gigantes dos tigres-dente-de-sabre (Smilodon). O surgimento dessa morfologia extrema decorreu da seleção direcionada para abater grandes herbívoros da megafauna. Por que essa especialização anatômica extrema contribuiu para a extinção dessa linhagem quando o clima mudou?",
        "correta": "A hiperespecialização anatômica tornou o predador incapaz de caçar presas menores e ágeis quando a megafauna colapsou no final do Pleistoceno.",
        "distratores": [
            "Os caninos gigantes cresceram tanto por uso continuado que perfuraram o próprio cérebro do felino adulto.",
            "Os tigres decidiram voluntariamente parar de caçar por desuso das mandíbulas em períodos de seca extrema.",
            "Os caninos se transformaram em estruturas de sílica inorgânica que quebravam em temperaturas tropicais.",
            "A megafauna transferiu genes de resistência à predação para os tigres através de vírus respiratórios."
        ],
        "res": "- **Etapa 1:** Compreender a armadilha da hiperespecialização: adaptações extremamente direcionadas e vantajosas em um ambiente estável reduzem a flexibilidade ecológica e comportamental da espécie.\n- **Etapa 2:** Analisar a extinção: ao fim da última era glacial, a extinção dos grandes mamíferos (mastodontes, preguiças-gigantes) deixou os caninos hipertrofiados do *Smilodon* ineficientes para perseguir e capturar presas pequenas e velozes, levando a linhagem ao colapso."
    },
    {
        "enunciado": "Em uma caverna com morcegos que caçam mariposas por ecolocalização, certas mariposas desenvolveram órgãos timpaníticos capazes de detectar o ultrassom dos morcegos e realizar manobras evasivas de voo. Em resposta, algumas espécies de morcegos passaram a emitir cliques em frequências inaudíveis para as mariposas. Esse fenômeno ecológico e evolutivo é denominado:",
        "correta": "Coevolução antagônica (corrida armamentista evolutiva).",
        "distratores": [
            "Mimetismo batesiano recíproco por convergência adaptativa.",
            "Fixismo morfológico dependente de catástrofes térmicas cíclicas.",
            "Herança lamarckista de ultrassons adquiridos por uso do tímpano.",
            "Seleção artificial orientada pela ação humana nas cavernas."
        ],
        "res": "- **Etapa 1:** Identificar a interação biológica recíproca: a pressão seletiva imposta pelos morcegos selecionou mariposas com ouvidos ultrassônicos; por sua vez, a fuga das mariposas impôs seleção sobre os morcegos com frequências furtivas.\n- **Etapa 2:** Classificar o processo evolutivo: quando duas ou mais espécies exercem pressões seletivas recíprocas e contínuas uma sobre a outra, estabelece-se a coevolução, operando como uma verdadeira corrida armamentista adaptativa."
    },
    {
        "enunciado": "A biogeografia de ilhas oceânicas vulcânicas remotas (como o Havaí e as ilhas Galápagos) revela ausência natural de anfíbios e mamíferos terrestres nativos, mas grande abundância de aves e insetos endêmicos. Como Darwin utilizou esse padrão biogeográfico para refutar o fixismo criacionista?",
        "correta": "Se as espécies tivessem sido criadas para cada ambiente, ilhas com solos e climas ideais deveriam ter sido povoadas por mamíferos e anfíbios; sua ausência prova que só colonizaram a ilha organismos capazes de cruzar o oceano.",
        "distratores": [
            "Os anfíbios foram extintos em Galápagos por catástrofes descritas na teoria geológica de Georges Cuvier.",
            "As aves decidiram por uso e desuso perder seus ovos para dar origem direta a mamíferos terrestres adaptados.",
            "A água do mar atua induzindo mutações químicas que transformam anfíbios em tartarugas gigantes em poucas horas.",
            "Os mamíferos recusam-se a viver em ilhas oceânicas devido à ausência de campos magnéticos nos vulcões."
        ],
        "res": "- **Etapa 1:** Construir a predição criacionista/fixista: se o Criador tivesse colocado cada espécie onde o ambiente era perfeito, ilhas férteis teriam sapos e mamíferos como os continentes.\n- **Etapa 2:** Analisar a evidência biogeográfica darwinista: anfíbios não toleram a salinidade da água marinha e mamíferos terrestres não cruzam milhares de quilômetros a nado; apenas animais alados (aves, morcegos, insetos) ou resistentes à dessecação (répteis em troncos à deriva) alcançaram as ilhas e sofreram radiação adaptativa."
    },
    {
        "enunciado": "O princípio da parcimônia (navalha de Ockham) é amplamente utilizado na sistemática filogenética moderna para reconstruir árvores evolutivas a partir de dados morfológicos e moleculares. De acordo com a parcimônia, a árvore filogenética mais provável é aquela que:",
        "correta": "Requer o menor número total de passos evolutivos (mutações ou transições de caracteres) para explicar a distribuição dos dados observados.",
        "distratores": [
            "Pressupõe que todas as espécies se transformaram simultaneamente no mesmo ano geológico.",
            "Exige que todos os ramos terminem em organismos com exatamente o mesmo número de cromossomos.",
            "Garante que as espécies mais antigas do registro fóssil sejam classificadas como descendentes das atuais.",
            "Rejeita o uso de sequências de DNA e baseia-se exclusivamente em desenhos históricos de naturalistas."
        ],
        "res": "- **Etapa 1:** Definir o método de parcimônia: busca a hipótese mais simples que minimize suposições ad hoc de convergências evolutivas ou reversões improváveis.\n- **Etapa 2:** Aplicar à construção de cladogramas: a topologia de árvore que postula o menor número de eventos evolutivos independentes (mudanças de estado de caráter) é selecionada como a hipótese filogenética preferencial."
    },
    {
        "enunciado": "A teoria da seleção sexual formulada por Darwin foi proposta para explicar a existência de características morfológicas extravagantes e conspícuas em machos (como a cauda exuberante do pavão) que aparentemente diminuem a sobrevivência individual contra predadores. Esse aparente paradoxo é resolvido porque:",
        "correta": "A desvantagem na sobrevivência é compensada por um aumento no sucesso reprodutivo obtido na atração e escolha de parceiras sexuais.",
        "distratores": [
            "A cauda exuberante do pavão é uma estrutura criada pelo desuso das pernas dianteiras na floresta tropical.",
            "As fêmeas de pavão são cegas e não conseguem discernir as cores ou o tamanho das penas dos machos.",
            "A cauda colorida sintetiza toxinas inseticidas que repelem tigres e outros predadores carnívoros terrestres.",
            "As penas do pavão são órgãos vestigiais que desaparecerão nas próximas três gerações da linhagem."
        ],
        "res": "- **Etapa 1:** Identificar o paradoxo da sobrevivência: penas longas e pesadas dificultam o voo e tornam o pavão visível a predadores (desvantagem na seleção ecológica de sobrevivência).\n- **Etapa 2:** Integrar a seleção sexual (escolha intersexual): machos com caudas mais exuberantes e simétricas são preferidos pelas fêmeas (sinal honesto de vigor e baixa carga parasitária), acasalando com mais fêmeas e deixando muito mais descendentes viáveis."
    },
    {
        "enunciado": "Considere o fenômeno da 'convergência evolutiva' (ou homoplasia) observado entre golfinhos (mamíferos cetáceos) e tubarões (peixes cartilaginosos condríctes). A explicação evolutiva darwinista rigorosa para esse padrão morfológico similar é:",
        "correta": "Adaptação a pressões seletivas similares do meio aquático (hidrodinâmica) atuando sobre linhagens geneticamente distantes e independentes.",
        "distratores": [
            "Descendência direta recente de um ancestral aquático exclusivo que não deixou outros descendentes fósseis.",
            "Herança lamarckista de caracteres adquiridos pelo esforço continuado de nadar velozmente em águas profundas.",
            "Hibridização meiótica entre tubarões fêmeas e golfinhos machos que produziu prole fértil com nadadeiras.",
            "Transferência horizontal maciça de plasmídeos bacterianos entre os fígados de peixes e mamíferos marinhos."
        ],
        "res": "- **Etapa 1:** Analisar a ancestralidade: tubarões são peixes com linhagem aquática contínua; golfinhos descendem de ancestrais mamíferos terrestres tetrápodes que retornaram secundariamente ao ambiente marinho.\n- **Etapa 2:** Explicar a homoplasia funcional: a vida pelágica impõe severas restrições hidrodinâmicas; a seleção natural moldou corpos fusiformes e nadadeiras estabilizadoras de forma análoga e convergente, sem parentesco imediato compartilhado."
    },
    {
        "enunciado": "Um filósofo da ciência afirma: 'A teoria da evolução de Darwin encerrou definitivamente o antropocentrismo cosmológico e biológico iniciado pela revolução copernicana'. Qual fundamento biológico sustenta essa afirmação?",
        "correta": "Demonstrou que a espécie humana não é o ápice predestinado de uma criação especial, mas um ramo contingente integrado à grande teia da vida biológica.",
        "distratores": [
            "Provou que os seres humanos não possuem células eucarióticas nem realizam respiração aeróbica com oxigênio.",
            "Afirmou que os seres humanos são cópias clonadas reprodutivamente de primatas antropoides extintos.",
            "Negou que as espécies possam se extinguir ou sofrer mutações gênicas ao longo das eras geológicas.",
            "Mostrou que o planeta Terra ocupa o centro estático do sistema solar e do universo em expansão."
        ],
        "res": "- **Etapa 1:** Contextualizar a revolução copernicana: Copérnico tirou a Terra do centro físico do universo (heliocentrismo).\n- **Etapa 2:** Integrar a revolução darwinista: Darwin tirou o ser humano do pedestal de criatura biológica à parte; a espécie humana (*Homo sapiens*) é fruto dos mesmos processos naturais de variação, herança e seleção natural que regem todas as outras espécies do planeta."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Origem da Diversidade Biológica e Teorias Evolutivas Clássicas: Fixismo, Lamarckismo, Darwinismo e Seleção Natural"')
    linhas.append('ebook_fonte: "em-bio-c51-obj1-origem-vida-teorias-evolutivas-lamarck-darwin.md"')
    linhas.append('habilidades: "EM13CNT201, EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Teorias Evolutivas Clássicas - Lamarck, Darwin e a Seleção Natural")
    linhas.append("")

    for idx, q in enumerate(raw_questoes, 1):
        if idx == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif idx == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif idx == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        if idx <= 20:
            dif = "basico"
        elif idx <= 40:
            dif = "intermediario"
        else:
            dif = "dificil"

        objeto = "Origem da Diversidade Biológica e Teorias Evolutivas: Fixismo, Lamarckismo e Darwinismo"
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT201 | dificuldade: {dif} | objeto: {objeto} -->"
        linhas.append(tag)
        linhas.append(f"### Questão {idx:02d}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")

        target_letra = letras[(idx - 1) % 5]
        target_idx = letras.index(target_letra)

        opts = [None] * 5
        opts[target_idx] = q["correta"]

        d_idx = 0
        for i in range(5):
            if i != target_idx:
                opts[i] = q["distratores"][d_idx]
                d_idx += 1

        for i, opt in enumerate(opts):
            l = letras[i].lower()
            linhas.append(f"{l}) {opt}")

        linhas.append("")
        linhas.append(f"**Gabarito:** {target_letra}")
        if idx <= 40:
            linhas.append(f"**Resolução:** {q['res']}")
        else:
            linhas.append("**Resolução Detalhada:**")
            linhas.append(q["res"])
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("1. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("3. DARWIN, Charles. *A Origem das Espécies por Meio da Seleção Natural*. São Paulo: Martin Claret, 2014.")
    linhas.append("4. FUTUYMA, Douglas J.; KIRKPATRICK, Mark. *Evolução*. 4. ed. Porto Alegre: Artmed, 2021.")
    linhas.append("5. GOULD, Stephen Jay. *A Estrutura da Teoria da Evolução*. Rio de Janeiro: Record, 2014.")
    linhas.append("6. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("7. RIDLEY, Mark. *Evolução*. 3. ed. Porto Alegre: Artmed, 2006.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c51.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-51-origem-vida-teorias-evolutivas-lamarck-darwin", "ebooks",
        "em-bio-c51-obj1-origem-vida-teorias-evolutivas-lamarck-darwin-exercicios.md"
    )

    # Verificações prévias rigorosas
    print("[INFO] Executando auditoria prévia de qualidade...")
    assert len(raw_questoes) == 60, f"Total de questões deve ser 60, obtido {len(raw_questoes)}"
    
    # 1. Checagem de tamanho de enunciados e alternativas
    for i, q in enumerate(raw_questoes, 1):
        if len(q["enunciado"]) > 500:
            print(f"[ALERTA] Enunciado Q{i} tem {len(q['enunciado'])} caracteres (> 500)!")
        if len(q["correta"]) > 250:
            print(f"[ALERTA] Correta Q{i} tem {len(q['correta'])} caracteres (> 250)!")
        for d_i, d in enumerate(q["distratores"]):
            if len(d) > 250:
                print(f"[ALERTA] Distrator {d_i+1} Q{i} tem {len(d)} caracteres (> 250)!")
        if i > 40:
            assert "- **Etapa 1:**" in q["res"] and "- **Etapa 2:**" in q["res"], f"Q{i} sem scaffolding!"

    # 2. Checagem de similaridade pairwise entre enunciados
    enunciados = [(i+1, q["enunciado"]) for i, q in enumerate(raw_questoes)]
    max_r = 0.0
    pior_par = None
    for i in range(len(enunciados)):
        for j in range(i+1, len(enunciados)):
            r = difflib.SequenceMatcher(None, enunciados[i][1], enunciados[j][1]).ratio()
            if r > max_r:
                max_r = r
                pior_par = (enunciados[i][0], enunciados[j][0], enunciados[i][1][:50], enunciados[j][1][:50])
                
    print(f"[INFO] Maior similaridade entre enunciados: {max_r:.1%} (Par Q{pior_par[0]} vs Q{pior_par[1]})")
    if max_r >= 0.60:
        print(f"[ERRO CRÍTICO] Similaridade pairwise de {max_r:.1%} excede o teto de 60%!")
        sys.exit(1)

    md_conteudo = gerar_markdown()
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(md_conteudo)

    print(f"[OK] Rascunho temporário gerado em: {draft_path}")
    print("[INFO] Executando validador_educamob.py...")

    validador_script = os.path.join(caminho_base, "validador_educamob.py")
    res = subprocess.run([sys.executable, validador_script, draft_path, dest_path], capture_output=True, text=True, encoding="utf-8")

    print(res.stdout)
    if res.stderr:
        print("[STDERR]", res.stderr)

    if res.returncode == 0:
        print("[SUCESSO] Capítulo 51 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

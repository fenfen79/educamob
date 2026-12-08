# -*- coding: utf-8 -*-
"""
Módulo Básico (Questões 1 a 20) - Capítulo 38 de Biologia:
Fisiologia Humana III: Sistema Circulatório, Ciclo Cardíaco, Hemodinâmica, Coagulação e Resposta Imunológica
Gabarito balanceado: 4 A, 4 B, 4 C, 4 D, 4 E. Sequência anti-streak: A, B, C, D, E repousada.
"""

q_basico = [
    {
        "numero": 1,
        "gabarito": "A",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "O coração humano atua como uma bomba muscular oca tetracavitária responsável por impulsionar o sangue de modo contínuo em circuito fechado. Como se organiza a circulação sanguínea no coração saudável e como as quatro cavidades impedem a mistura de sangue arterial e venoso?",
        "A": "O coração possui duas metades completamente separadas por septos: o lado direito recebe sangue venoso desoxigenado do corpo e o bombeia para os pulmões (pequena circulação), enquanto o lado esquerdo recebe sangue arterial oxigenado dos pulmões e o ejeta para todo o organismo (grande circulação), sem haver qualquer mistura entre eles.",
        "B": "O sangue venoso e o arterial misturam-se livremente no ventrículo único antes de serem distribuídos aos tecidos.",
        "C": "O lado esquerdo do coração bombeia sangue venoso para os rins e o lado direito bombeia saliva para a traqueia.",
        "D": "Os átrios realizam a digestão mecânica do sangue enquanto os ventrículos filtram a urina.",
        "E": "O coração humano possui três cavidades comunicantes idênticas às dos répteis não crocodilianos."
    },
    {
        "numero": 2,
        "gabarito": "B",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "Para assegurar que o fluxo de sangue ocorra em sentido estritamente unidirecional no interior do coração, existem aparelhos valvulares especializados que se abrem e fecham em resposta a gradientes de pressão. Quais valvas separam os átrios dos ventrículos impedindo o refluxo de sangue durante a contração ventricular?",
        "A": "Valvas semilunares aórtica e pulmonar.",
        "B": "Valvas atrioventriculares: a valva tricúspide (no lado direito) e a valva mitral ou bicúspide (no lado esquerdo).",
        "C": "Valvas ileocecal e esfíncter pilórico gástrico.",
        "D": "Valvas cartilaginosas do epitélio brônquico.",
        "E": "Valvas da trompa de Falópio e do canal medular."
    },
    {
        "numero": 3,
        "gabarito": "C",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "O coração humano é dotado de automatismo miogênico, o que significa que o estímulo elétrico inicial que deflagra o batimento cardíaco é gerado pelo próprio tecido muscular cardíaco especializado. Qual estrutura anatômica atua como o 'marcapasso natural' do coração e onde ela se localiza?",
        "A": "O feixe de Purkinje localizado no septo interventricular esquerdo.",
        "B": "O bulbo raquidiano situado na base do crânio.",
        "C": "O nó sinoatrial (ou sinusal), localizado na parede póstero-superior do átrio direito.",
        "D": "A valva aórtica situada no ápice do ventrículo esquerdo.",
        "E": "A glândula adrenal situada sobre o polo superior do rim direito."
    },
    {
        "numero": 4,
        "gabarito": "D",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "O ciclo cardíaco humano é composto por uma alternância cíclica entre duas fases mecânicas fundamentais que ocorrem em frações de segundo. Quais são essas fases e o que ocorre com os ventrículos durante cada uma delas?",
        "A": "Respiração (oxigenação do músculo) e digestão (absorção de glicose nos átrios).",
        "B": "Filtração glomerular (eliminação de ureia) e secreção tubular (absorção de potássio).",
        "C": "Mitose (duplicação dos cardiomiócitos) e meiose (formação de gametas cardíacos).",
        "D": "Sístole (fase de contração muscular e ejeção ativa do sangue para as artérias) e Diástole (fase de relaxamento muscular e enchimento ventricular com sangue vindo dos átrios).",
        "E": "Coagulação (solidificação do sangue) e fibrinólise (dissolução de hemácias)."
    },
    {
        "numero": 5,
        "gabarito": "E",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "A malha vascular sanguínea é estruturada em diferentes tipos de vasos dotados de morfologias adaptadas às suas funções hemodinâmicas. Qual é a principal diferença estrutural entre as artérias e as veias de médio e grande calibre no corpo humano?",
        "A": "As artérias não contêm sangue vivo, apenas ar sob alta pressão.",
        "B": "As veias possuem paredes musculares três vezes mais espessas que as artérias e conduzem sangue sob pressões elevadíssimas.",
        "C": "As artérias contêm válvulas unidirecionais internas e as veias possuem anéis cartilaginosos em forma de C.",
        "D": "As veias são formadas exclusivamente por tecido ósseo e as artérias por tecido conjuntivo frouxo.",
        "E": "As artérias possuem paredes espessas com túnica média rica em fibras elásticas e musculares lisas para suportar alta pressão, enquanto as veias possuem paredes mais delgadas, lúmen mais amplo e válvulas unidirecionais que impedem o refluxo sanguíneo."
    },
    {
        "numero": 6,
        "gabarito": "A",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "Os capilares sanguíneos constituem a porção mais ramificada e microscópica do sistema cardiovascular. Qual característica anatômica fundamental dos capilares possibilita que os gases respiratórios, nutrientes e excretas atravessem rapidamente suas paredes para os tecidos?",
        "A": "Sua parede é extremamente delgada, formada por uma única camada de células endoteliais pavimentosas apoiadas sobre uma fina lâmina basal, maximizando a taxa de difusão.",
        "B": "Eles possuem múltiplas camadas de músculo esquelético que esmagam o sangue contra as células.",
        "C": "São revestidos por uma carapaça de queratina impermeável que impede qualquer vazamento de fluido.",
        "D": "Apresentam anéis de cartilagem hialina que mantêm o vaso permanentemente aberto.",
        "E": "São desprovidos de células vivas, consistindo apenas em tubos de celulose inerte."
    },
    {
        "numero": 7,
        "gabarito": "B",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "O retorno do sangue venoso das pernas e pés de volta ao coração precisa vencer a força da gravidade quando estamos em posição ereta ou sentados. Qual é o principal mecanismo biomecânico que auxilia na propulsão ascendente do sangue venoso nos membros inferiores?",
        "A": "A contração voluntária dos pulmões que aspira o sangue pela boca.",
        "B": "A ação da 'bomba muscular da panturrilha' (contração dos músculos gastrocnêmio e sóleo que comprime as veias profundas), associada às válvulas venosas unidirecionais que impedem que o sangue reflua para baixo.",
        "C": "O bombeamento passivo realizado pelas unhas dos dedos dos pés ao pisar no chão.",
        "D": "A força de atração magnética exercida pelo ferro contido no cérebro.",
        "E": "A contração peristáltica contínua da musculatura lisa da veia cava superior."
    },
    {
        "numero": 8,
        "gabarito": "C",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "O sistema linfático opera como uma rede auxiliar de drenagem paralela ao sistema circulatório sanguíneo. Qual é a principal atribuição fisiológica desempenhada pelos vasos linfáticos na microcirculação tecidual?",
        "A": "Bombear sangue oxigenado do ventrículo esquerdo diretamente para o estômago.",
        "B": "Sintetizar ácido clorídrico para dissolver gorduras nos espaços articulares.",
        "C": "Coletar o excesso de líquido intersticial que extravasou dos capilares sanguíneos e não foi reabsorvido, filtrá-lo nos linfonodos e devolvê-lo à circulação sanguínea venosa sob a forma de linfa.",
        "D": "Filtrar a urina primária excretando ureia diretamente através da epiderme.",
        "E": "Armazenar todo o oxigênio corporal em pequenas vesículas linfáticas estáticas."
    },
    {
        "numero": 9,
        "gabarito": "D",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "O sangue humano é um tecido conjuntivo líquido especializado composto por uma porção acelular e elementos figurados celulares. Qual fração do sangue corresponde ao fluido extracelular límpido e amarelado no qual estão dissolvidas proteínas plasmáticas, nutrientes e eletrólitos?",
        "A": "Líquido cefalorraquidiano.",
        "B": "Suco pancreático neutro.",
        "C": "Bile hepática concentrada.",
        "D": "Plasma sanguíneo.",
        "E": "Líquido sinovial articular."
    },
    {
        "numero": 10,
        "gabarito": "E",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "As plaquetas (ou trombócitos) são elementos figurados do sangue derivados do citoplasma de grandes células da medula óssea chamadas megacariócitos. Qual é o papel inicial desempenhado pelas plaquetas quando ocorre uma lesão na parede de um vaso sanguíneo?",
        "A": "Secretam ácido clorídrico concentrado para queimar as bactérias do ferimento.",
        "B": "Produzem insulina diretamente na pele para atrair novas hemácias.",
        "C": "Dilatam o vaso sanguíneo rompido para acelerar o sangramento para fora.",
        "D": "Fagocitam as fibras de colágeno destruindo a matriz do tecido conectivo.",
        "E": "Aderem ao colágeno subendotelial exposto, ativam-se e agregam-se umas às outras formando o tampão plaquetário primário que oclui temporariamente a lesão vascular."
    },
    {
        "numero": 11,
        "gabarito": "A",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "A hemostasia secundária envolve uma cascata complexa de reações proteolíticas coordenada por diversos fatores de coagulação plasmáticos. Qual é a reação bioquímica terminal dessa cascata que transforma uma proteína plasmática solúvel em uma malha insolúvel que consolida o coágulo definitivo?",
        "A": "A enzima trombina cliva a proteína solúvel fibrinogênio, convertendo-a em filamentos insolúveis de fibrina que formam uma rede que aprisiona plaquetas e hemácias.",
        "B": "A amilase salivar cliva o amido formando placas de calcário mineral nos vasos.",
        "C": "A pepsina gástrica destrói a albumina gerando queratina impermeável.",
        "D": "A enteroquinase duodenal quebra o tripsinogênio formando glóbulos vermelhos.",
        "E": "A anidrase carbônica transforma água em cristais de colesterol insolúvel."
    },
    {
        "numero": 12,
        "gabarito": "B",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "Para que a cascata de coagulação ocorra normalmente no sangue humano, a presença de determinados cofatores inorgânicos e vitamínicos é estritamente indispensável. Quais são os dois cofatores essenciais cuja ausência acarreta graves distúrbios hemorrágicos?",
        "A": "Gás carbônico dissolvido e vitamina C ácida.",
        "B": "Íons cálcio (Fator IV) e vitamina K (lipossolúvel, essencial para a síntese hepática de fatores da coagulação).",
        "C": "Glicose pura e vitamina D solar.",
        "D": "Ácido clorídrico e vitamina B12 injetável.",
        "E": "Sal de cozinha iodado e vitamina A oftálmica."
    },
    {
        "numero": 13,
        "gabarito": "C",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "O sistema imune humano é didaticamente dividido em dois grandes braços integrados: imunidade inata (ou natural) e imunidade adaptativa (ou adquirida). Qual alternativa descreve corretamente a principal distinção biológica entre esses dois modos de defesa?",
        "A": "A imunidade inata só surge na velhice, enquanto a adaptativa está ativa exclusivamente no período embrionário.",
        "B": "A imunidade inata é altamente específica para cada patógeno e produz anticorpos monoclonais.",
        "C": "A imunidade inata age de forma imediata e inespecífica, desprovida de memória imunológica duradoura; já a imunidade adaptativa é altamente específica para cada antígeno, desenvolve-se de modo mais lento e gera memória imunológica de longo prazo.",
        "D": "A imunidade adaptativa atua exclusivamente através da acidez do suco gástrico e da queratina da pele.",
        "E": "Ambos os tipos de imunidade são constituídos apenas por hemácias que atacam bactérias."
    },
    {
        "numero": 14,
        "gabarito": "D",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "Quando ocorre uma infecção bacteriana aguda em um corte na pele, células de defesa fagocitárias são as primeiras a chegarem ao local inflamado extravasando dos capilares sanguíneos (diapedese). Quais são os leucócitos mais abundantes no sangue humano que atuam nessa linha de frente fagocitando bactérias e cuja destruição em massa forma o pus?",
        "A": "Basófilos circulantes.",
        "B": "Eosinófilos teciduais.",
        "C": "Plaquetas megacariocíticas.",
        "D": "Neutrófilos.",
        "E": "Eritrócitos anucleados."
    },
    {
        "numero": 15,
        "gabarito": "E",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "As células Natural Killer (células NK) são linfócitos pertencentes à imunidade inata que exercem vigilância imunológica contínua contra células tumorais ou infectadas por vírus. Como essas células reconhecem seus alvos anômalos e como provocam a sua destruição?",
        "A": "Elas devoram as células inteiras por pinocitose e as excretam na bile hepática.",
        "B": "Elas cobrem a célula alvo com amido salivar até que ela sofra dessecação osmótica.",
        "C": "Elas liberam anticorpos IgM diretamente na corrente sanguínea da aorta.",
        "D": "Elas injetam ácido clorídrico gástrico nas mitocôndrias vizinhas.",
        "E": "Elas reconhecem a perda ou ausência de moléculas de MHC de classe I na superfície da célula doente e liberam perforinas (que abrem poros na membrana) e granzimas (que induzem apoptose celular programada)."
    },
    {
        "numero": 16,
        "gabarito": "A",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "Os linfócitos T auxiliares (células T CD4+) são frequentemente comparados a 'generais' que orquestram toda a resposta imune adaptativa. Qual é a sua forma principal de atuação e qual patógeno viral é notório por atacá-los e destruí-los, provocando a síndrome da imunodeficiência adquirida (AIDS)?",
        "A": "Eles reconhecem antígenos apresentados via MHC-II e secretam citocinas químicas que ativam macrófagos, linfócitos T citotóxicos e linfócitos B; são o alvo celular primário do vírus da imunodeficiência humana (HIV).",
        "B": "Eles atuam produzindo bile no baço; são destruídos exclusivamente pelo vírus da gripe comum.",
        "C": "Eles realizam fagocitose de lipídios no intestino; são atacados pela bactéria da tuberculose.",
        "D": "Eles bombeiam sangue para os tecidos periféricos; são infectados pelo parasita da malária.",
        "E": "Eles fabricam esmalte dentário na mandíbula; são destruídos pelo vírus do sarampo."
    },
    {
        "numero": 17,
        "gabarito": "B",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "Os linfócitos T citotóxicos (células T CD8+) exercem a imunidade celular direta no organismo humano. Qual é o papel biológico desempenhado por esses linfócitos ao encontrarem uma célula do próprio corpo infectada por vírus ou transformada em célula neoplásica?",
        "A": "Eles nutrem a célula com glicogênio para que ela se recupere espontaneamente.",
        "B": "Eles reconhecem peptídeos estranhos apresentados na superfície celular via moléculas de MHC de classe I e induzem a célula doente à apoptose (morte celular programada).",
        "C": "Eles produzem insulina para converter os vírus em gordura de reserva subcutânea.",
        "D": "Eles transportam a célula infectada inteira para os pulmões para ser expirada no ar.",
        "E": "Eles fecham os vasos sanguíneos da região transformando o órgão em cartilagem hialina."
    },
    {
        "numero": 18,
        "gabarito": "C",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "A imunidade humoral baseia-se na produção de moléculas solúveis capazes de neutralizar antígenos extracelulares em fluidos corporais. Quais células do sistema imunológico diferenciam-se em plasmócitos capazes de sintetizar e secretar milhares de moléculas de anticorpos por segundo?",
        "A": "Hemácias anucleadas do sangue periférico.",
        "B": "Pneumócitos tipo I dos alvéolos pulmonares.",
        "C": "Linfócitos B.",
        "D": "Células parietais da mucosa gástrica.",
        "E": "Cardiomiócitos do ventrículo esquerdo."
    },
    {
        "numero": 19,
        "gabarito": "D",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "Os anticorpos (ou imunoglobulinas) são glicoproteínas com estrutura quaternária clássica em forma de 'Y', compostas por duas cadeias pesadas e duas cadeias leves idênticas unidas por pontes dissulfeto. Em qual porção da molécula do anticorpo localiza-se o sítio específico de ligação ao antígeno?",
        "A": "Na região da haste constante Fc inferior.",
        "B": "No núcleo celular dos lipídios de membrana.",
        "C": "Nas pontes de hidrogênio dos anéis cartilaginosos traqueais.",
        "D": "Nas pontas dos braços superiores do 'Y' (regiões variáveis Fab), onde a diversidade de aminoácidos determina o encaixe tridimensional específico com o epítopo do antígeno.",
        "E": "Exclusivamente nos átomos de ferro do grupo heme do anticorpo."
    },
    {
        "numero": 20,
        "gabarito": "E",
        "habilidade": "EM13CNT202",
        "dificuldade": "basico",
        "enunciado": "A distinção entre vacinas e soros heterólogos terapêuticos é um conceito central da imunobiologia e da saúde pública. Qual alternativa diferencia com exatidão os componentes e as finalidades terapêuticas desses dois produtos biológicos?",
        "A": "As vacinas contêm anticorpos prontos para tratamento de urgência e os soros contêm vírus atenuados para prevenção escolar.",
        "B": "Ambos contêm os mesmos componentes, mas a vacina é tomada por via oral e o soro por via inalatória nasal.",
        "C": "Os soros geram imunidade ativa e duradoura para toda a vida, enquanto as vacinas protegem por poucas horas.",
        "D": "As vacinas curam envenenamentos por serpentes e os soros impedem o contágio por sarampo e pólio.",
        "E": "As vacinas contêm antígenos (inativados, atenuados ou fragmentos) que induzem o próprio organismo a produzir anticorpos e células de memória (imunização ativa profilática preventiva); já os soros contêm anticorpos prontos obtidos de outros animais, conferindo proteção imediata e passageira para neutralizar venenos ou toxinas letais em emergências clínicas (imunização passiva curativa sem memória)."
    }
]
